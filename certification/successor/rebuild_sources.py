"""Rebuild every local Lean source using an explicitly supplied pinned toolchain."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--lean-bin', required=True)
    parser.add_argument('--mathlib-root', required=True)
    args = parser.parse_args()
    binary = Path(args.lean_bin).resolve()
    mathlib = Path(args.mathlib_root).resolve()
    env = os.environ.copy()
    env['PATH'] = str(binary) + os.pathsep + env.get('PATH', '')
    version = subprocess.run([str(binary/'lean.exe'), '--version'], env=env,
                             capture_output=True, text=True, check=True)
    if '4.36.0' not in version.stdout:
        raise ValueError('The original Lean 4.36.0 toolchain is required')
    path = subprocess.run([str(binary/'lake.exe'), 'env', 'printenv', 'LEAN_PATH'],
                          cwd=mathlib, env=env, capture_output=True, text=True, check=True)
    config = {'compiler': str(binary/'lean.exe'),
              'LEAN_PATH': str(HERE/'formal') + os.pathsep + path.stdout.strip(),
              'mathlib_revision': 'fc4f59e577feb1a4956671bc04ac18aaaf8cd842',
              'mathlib_source_requirement': 'Use the pinned Mathlib revision; this field records the requirement, not a source audit.'}
    (HERE/'LEAN_ENVIRONMENT.json').write_text(json.dumps(config, indent=2)+'\n')
    modules = {p.stem: p for p in (HERE/'formal').glob('*.lean')}
    pending = set(modules)
    order = []
    while pending:
        ready = [n for n in sorted(pending) if not (
            set(re.findall(r'^import\s+(\w+)', modules[n].read_text(encoding='utf-8'), re.M)) & pending)]
        if not ready:
            raise ValueError('Cyclic local Lean imports')
        order.extend(ready)
        pending.difference_update(ready)
    for name in order:
        result = subprocess.run([sys.executable, '-X', 'utf8', str(HERE/'run_lean.py'), name], env=env)
        if result.returncode:
            raise SystemExit(result.returncode)
    print('All source modules rebuilt. Run the original and expanded checkers separately.')

if __name__ == '__main__':
    main()

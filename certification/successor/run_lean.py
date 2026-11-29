"""Compile a successor module using the frozen, pinned Lean environment."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
PARENT = HERE.parent / 'whole_manuscript_frozen_certification_v0_1'

def main():
    sys.stdout.reconfigure(encoding='utf-8')
    name = sys.argv[1]
    if not name.isidentifier():
        raise ValueError('Expected a local module name')
    config_path = HERE / 'LEAN_ENVIRONMENT.json'
    if not config_path.exists():
        config_path = PARENT / 'LEAN_ENVIRONMENT.json'
    config = json.loads(config_path.read_text())
    compiler = Path(config['compiler'])
    env = os.environ.copy()
    env['PATH'] = str(compiler.parent) + os.pathsep + env.get('PATH', '')
    env['LEAN_PATH'] = str(HERE / 'formal') + os.pathsep + config['LEAN_PATH']
    source = HERE / 'formal' / (name + '.lean')
    source_digest = hashlib.sha256(source.read_bytes()).hexdigest()
    out = HERE / 'compiler_runs'
    out.mkdir(exist_ok=True)
    stamp = time.strftime('%Y%m%dT%H%M%S') + '_' + str(time.time_ns())
    prefix = out / (stamp + '_' + name)
    command = [str(compiler), '-o', str(source.with_suffix('.olean')), str(source)]
    start = time.monotonic()
    with prefix.with_suffix('.stdout').open('wb') as stdout, prefix.with_suffix('.stderr').open('wb') as stderr:
        proc = subprocess.run(command, cwd=HERE / 'formal', env=env,
                              stdout=stdout, stderr=stderr, timeout=1800)
    record = {'module': name, 'argv': command, 'exit': proc.returncode,
              'elapsed_s': time.monotonic() - start,
              'source_sha256': source_digest,
              'stdout': str(prefix.with_suffix('.stdout')),
              'stderr': str(prefix.with_suffix('.stderr'))}
    prefix.with_suffix('.json').write_text(json.dumps(record, indent=2) + '\n')
    print(prefix.with_suffix('.stdout').read_text(encoding='utf-8', errors='replace'), end='')
    print(prefix.with_suffix('.stderr').read_text(encoding='utf-8', errors='replace'), end='')
    print(json.dumps(record))
    sys.exit(proc.returncode)

if __name__ == '__main__':
    main()

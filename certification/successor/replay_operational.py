"""Replay the original eight trials with unchanged contestants and predicates.

The publication's replay function relocates its own inputs. Only its output
directory factory is rebound here; the runner, oracle, worker and field are
left intact. This does not turn the eight trials into whole-manuscript coverage.
"""
import importlib.util
import os
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
REPLAY = Path(os.environ.get('PIE_PUBLICATION_ROOT', str(ROOT / 'publication/dichotomy_of_a_multifaceted_holonomy_v0_14'))) / 'reproduce/replay.py'

def main():
    spec = importlib.util.spec_from_file_location('preserved_replay', REPLAY)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    def new_run(kind):
        out = HERE / 'operational_runs' / (time.strftime('%Y%m%dT%H%M%S') + '_' + kind)
        out.mkdir(parents=True, exist_ok=False)
        return out
    module.new_run = new_run
    module.trials()

if __name__ == '__main__':
    main()

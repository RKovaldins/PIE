"""Separate source-oracle trials for the unchanged packaged constructor.

Probe values and expected traces are computed using Fraction arithmetic in
this parent process. The worker receives its contract and actual observations,
not the hidden source or expected trace. Neither oracle uses the constructor's
SymPy/RREF code. These trials do not modify the original eight-trial field.
"""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import time
from fractions import Fraction as F

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PUB = Path(os.environ.get('PIE_PUBLICATION_ROOT', str(ROOT / 'publication/dichotomy_of_a_multifaceted_holonomy_v0_14')))
SOURCE = PUB / 'source/workspace'
WORKER = SOURCE / 'PIE_v2.0/piles/cognition_claim_certification_v0_1/colosseum/candidate_worker.py'
RUNTIME = SOURCE / 'PIE_v2.0/Fin'

def write(path, value):
    path.write_text(json.dumps(value, indent=2) + '\n', encoding='utf-8')

def bind(path):
    return {'path': str(path), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}

def rank(rows, n):
    a = [list(map(F, row)) for row in rows]
    k = 0
    for j in range(n):
        pivot = next((i for i in range(k, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[k], a[pivot] = a[pivot], a[k]
        scale = a[k][j]
        a[k] = [v/scale for v in a[k]]
        for i in range(len(a)):
            if i != k:
                scale = a[i][j]
                a[i] = [v-scale*w for v, w in zip(a[i], a[k])]
        k += 1
        if k == len(a):
            break
    return k

def dot(row, x):
    return sum((F(a)*F(b) for a, b in zip(row, x)), F(0))

def trace(contract, x, word):
    x = list(map(F, x))
    values = [str(dot(contract['queries']['task'], x))]
    for action in word:
        x = [dot(row, x) for row in contract['actions'][action]]
        values.append(str(dot(contract['queries']['task'], x)))
    return values

def cases():
    result = []
    for n in range(1, 7):
        # Cyclic and triangular laws supply noncommuting operation words,
        # signed rational coefficients and oblique output directions.
        a = [[str(F((i+1)*(j+2), 3)) if i == j else str(int(j == (i+1) % n))
              for j in range(n)] for i in range(n)]
        b = [[str(F((-1)**(i+j), 2)) if j <= i else '0'
              for j in range(n)] for i in range(n)]
        contract = {'dimension': n, 'actions': {'a': a, 'b': b},
                    'queries': {'task': [str(F((-1)**j*(j+1), 5)) for j in range(n)]}}
        result.append({'id': 'rational_noncommuting_' + str(n), 'contract': contract,
                       'source': [str(F(j*j-3*j+2, 7)) for j in range(n)],
                       'word': ['a', 'b', 'a', 'a', 'b', 'a', 'b'], 'initial_observations': []})
    result.append({'id': 'constant_task_zero_frame',
        'contract': {'dimension': 3, 'queries': {'task': ['0', '0', '0']},
                     'actions': {'a': [[1, 1, 0], [0, 1, 1], [0, 0, 1]]}},
        'source': ['2', '3', '7'], 'word': ['a']*4, 'initial_observations': []})
    result.append({'id': 'proper_quotient_and_redundant_measurements',
        'contract': {'dimension': 4, 'queries': {'task': ['1', '2', '0', '0']},
                    'actions': {'a': [[1, 1, 0, 0], [0, 1, 0, 0], [0, 0, 2, 1], [0, 0, 0, 3]]}},
        'source': ['2/3', '-5/7', '99', '-101'], 'word': ['a']*7,
        'initial_observations': [{'row': ['1', '0', '0', '0'], 'value': '2/3'},
                                 {'row': ['2', '0', '0', '0'], 'value': '4/3'}]})
    return result

def main():
    sys.stdout.reconfigure(encoding='utf-8')
    run = HERE / 'adversarial_runs' / time.strftime('%Y%m%dT%H%M%S')
    run.mkdir(parents=True, exist_ok=False)
    field = {'cases': cases(), 'runner': bind(Path(__file__)), 'worker': bind(WORKER),
             'laws': ['each chosen probe raises exact observation rank',
                      'at most carrier dimension independent probes',
                      'actual emitted-program trace equals independent rational source trace'],
             'original_trials_modified': False}
    # The entire field and predicates are written before any contestant runs.
    write(run / 'FIELD.json', field)
    env = os.environ.copy()
    env['PYTHONDONTWRITEBYTECODE'] = '1'
    vendor = PUB / 'reproduce/vendor'
    env['PYTHONPATH'] = str(vendor) + os.pathsep + env.get('PYTHONPATH', '')
    events = []
    results = []
    def call(case, observations, operation, index):
        request = {'mode': 'reconstructing', 'contract': case['contract'],
                   'observations': observations, 'operation': operation,
                   'runtime_root': str(RUNTIME), 'work': str(run / case['id']),
                   'word': case['word'], 'query': 'task'}
        prefix = run / (case['id'] + '_' + str(index) + '_' + operation)
        write(prefix.with_suffix('.request.json'), request)
        p = subprocess.run([sys.executable, '-X', 'utf8', str(WORKER)],
                           input=json.dumps(request), text=True, capture_output=True,
                           env=env, timeout=60)
        prefix.with_suffix('.stdout').write_text(p.stdout, encoding='utf-8')
        prefix.with_suffix('.stderr').write_text(p.stderr, encoding='utf-8')
        events.append({'case': case['id'], 'operation': operation, 'exit': p.returncode,
                       'stdout': bind(prefix.with_suffix('.stdout')),
                       'stderr': bind(prefix.with_suffix('.stderr'))})
        write(run / 'EXECUTOR_JOURNAL.json', events)
        if p.returncode:
            raise RuntimeError('worker execution error; not counted as withholding')
        return json.loads(p.stdout)
    for case in field['cases']:
        row = {'case': case['id'], 'passed': False, 'probe_steps': []}
        observations = list(case['initial_observations'])
        n = case['contract']['dimension']
        try:
            for k in range(n+1):
                value = call(case, observations, 'select_probe', k)
                probes = value.get('probes', [])
                if not probes:
                    break
                probe = probes[0]['row']
                before = rank([v['row'] for v in observations], n)
                after = rank([v['row'] for v in observations] + [probe], n)
                if after != before + 1:
                    raise AssertionError('selected probe does not increase exact rank')
                measured = str(dot(probe, case['source']))
                row['probe_steps'].append({'row': probe, 'measured': measured,
                                           'before_rank': before, 'after_rank': after})
                observations.append({'row': probe, 'value': measured,
                                     'origin': 'independent exact source observation'})
            else:
                raise AssertionError('did not terminate within carrier rank bound')
            actual = call(case, observations, 'execute', n+1)
            expected = trace(case['contract'], case['source'], case['word'])
            row.update({'expected': expected, 'actual': actual,
                        'passed': actual.get('status') == 'RETURNED' and actual.get('trace') == expected})
        except Exception as error:
            row['obstruction'] = type(error).__name__ + ': ' + str(error)
        results.append(row)
        write(run / 'RESULTS.json', results)
        print(json.dumps({'case': row['case'], 'passed': row['passed'],
                          'probes': len(row['probe_steps']), 'obstruction': row.get('obstruction')}), flush=True)
    summary = {'passed': sum(v['passed'] for v in results), 'total': len(results),
               'failures': [v['case'] for v in results if not v['passed']],
               'worker_calls': len(events), 'original_trials_modified': False,
               'scope': 'separate finite rational-linear constructor trials; no universal certification'}
    write(run / 'SUMMARY.json', summary)
    print(json.dumps(summary), flush=True)
    print(run, flush=True)
    if summary['failures']:
        raise SystemExit(1)

if __name__ == '__main__':
    main()

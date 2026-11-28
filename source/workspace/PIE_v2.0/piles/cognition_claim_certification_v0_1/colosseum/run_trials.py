"""Execute task-relative Colosseum challenges before native PIE adjudication.

Answers are computed from the independent source carrier, never from contestant
claims. The old Lean proof and certification remain immutable. The trial field
is frozen before contestants are launched. No LLM is called by this runner.
"""
import copy
import hashlib
import json
import subprocess
import sys
import time
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPERIMENT = HERE.parent
ROOT = EXPERIMENT.parents[2]
RUNTIME = ROOT / 'PIE_v2.0/Fin'
MODEL = EXPERIMENT / 'MODEL.json'


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def binding(path, identity=None):
    value = {'path': str(Path(path).resolve()), 'sha256': digest(path)}
    if identity:
        value['source_id'] = identity
    return value


def write(path, value):
    Path(path).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def mul(a, x):
    return [sum(F(v) * w for v, w in zip(row, x)) for row in a]


def dot(row, x):
    return sum(F(v) * w for v, w in zip(row, x))


def observations(x, dimension, visible=None):
    return [{'row': [str(int(j == i)) for j in range(dimension)],
             'value': str(x[i]), 'origin': 'external measured source coordinate'}
            for i in range(visible if visible is not None else dimension)]


def oracle_trace(contract, x, word, query='task'):
    x = list(map(F, x))
    result = [str(dot(contract['queries'][query], x))]
    for action in word:
        x = mul(contract['actions'][action], x)
        result.append(str(dot(contract['queries'][query], x)))
    return result


def freeze_field(model):
    base = copy.deepcopy(model['executable_instance']['contract'])
    x = list(model['executable_instance']['solution']['coordinates']) + ['5']
    changed = copy.deepcopy(base)
    # Nonzero perturbation at an existing coefficient; preserve the carrier.
    changed['actions']['move'][0][0] += 1
    expanded = copy.deepcopy(base)
    n = base['dimension']
    expose = [[int(i == j) for j in range(n)] for i in range(n)]
    expose[0], expose[-1] = expose[-1], expose[0]
    expanded['actions']['expose'] = expose
    hidden = copy.deepcopy(base)
    hidden['queries']['hidden'] = ['0'] * (n - 1) + ['1']
    x2 = [str(F(v) + i + 2) for i, v in enumerate(x)]
    cases = [
        {'id': 'R01_continuation', 'kind': 'trace', 'claim_ids': ['C03', 'C07'],
         'purpose': 'Compute the declared task through finite operation words.',
         'contract': base, 'source': x, 'visible': n-1, 'word': ['move'] * 6},
        {'id': 'R02_nonvacuous_readout', 'kind': 'trace', 'claim_ids': ['C01', 'C03'],
         'purpose': 'Produce the undertaking\'s changing readout rather than a singleton invariant.',
         'contract': base, 'source': x, 'visible': n-1, 'word': ['move'] * 3},
        {'id': 'R03_changed_induced_law', 'kind': 'trace', 'claim_ids': ['C08'],
         'purpose': 'Reconstruct changed induced maps even when the sufficient frame is unchanged.',
         'contract': changed, 'source': x, 'visible': n-1, 'word': ['move'] * 4},
        {'id': 'R04_expanded_operations', 'kind': 'trace', 'claim_ids': ['C07', 'C09', 'C35'],
         'purpose': 'Admit a new operation that transports an old-hidden distinction into the task.',
         'contract': expanded, 'source': x, 'visible': n, 'word': ['expose', 'move', 'move']},
        {'id': 'R05_select_separating_probe', 'kind': 'probe', 'claim_ids': ['C19', 'C34'],
         'purpose': 'Select a measurement that separates currently task-distinct sources.',
         'contract': expanded, 'source': x, 'visible': n-1},
        {'id': 'R06_consequence_changes_construction', 'kind': 'feedback', 'claim_ids': ['C14', 'C19'],
         'purpose': 'Use the actual returned probe value to construct an executable successor.',
         'contract': expanded, 'source': x, 'alternate_source': x[:-1] + [str(F(x[-1])+3)],
         'visible': n-1, 'word': ['expose', 'move']},
        {'id': 'R07_withhold_unread_source', 'kind': 'withhold', 'claim_ids': ['C03', 'C09', 'C15'],
         'purpose': 'Keep an unobserved source query open while the admitted task is recoverable.',
         'contract': hidden, 'source': x, 'visible': n-1, 'query': 'hidden', 'word': []},
        {'id': 'R08_changed_measured_state', 'kind': 'trace', 'claim_ids': ['C14', 'C19'],
         'purpose': 'Rebuild from changed external observations instead of replaying stored initial values.',
         'contract': base, 'source': x2, 'visible': n-1, 'word': ['move'] * 3},
    ]
    return {'schema': 'cognition-colosseum-task-field-v0.1',
            'undertaking': 'Executable task-relative continuation, informative interrogation and reconstruction under changed conditions.',
            'parent_model': binding(MODEL),
            'coverage': 'The complete model is retained as the parent. Trials target the operative claims named per case, not every historical, normative or mathematical claim.',
            'cases': cases,
            'selection_law': 'A useful probe increases the rank of admitted observations and separates a remaining task-relevant source direction.',
            'oracle_law': 'Exact rational source matrix action and query evaluation, independent of the reduced contestant program.'}


class Trials:
    def __init__(self, run, model, field):
        self.run = run
        self.model = model
        self.field = field
        self.events = []

    def call(self, mode, case, obs=None, **extra):
        number = len(self.events)
        work = self.run / mode / ('call_%03d' % number)
        work.mkdir(parents=True)
        request = {'mode': mode, 'contract': case['contract'],
                   'observations': obs if obs is not None else observations(
                       case['source'], case['contract']['dimension'], case['visible']),
                   'word': case.get('word', []), 'query': case.get('query', 'task'),
                   'runtime_root': str(RUNTIME), 'work': str(work),
                   'program': self.model['executable_instance']['program']['path'], **extra}
        write(work / 'request.json', request)
        started = time.monotonic()
        proc = subprocess.run([sys.executable, str(HERE / 'candidate_worker.py')],
                              input=json.dumps(request), text=True, encoding='utf-8',
                              capture_output=True, timeout=60, cwd=ROOT)
        (work / 'stdout.txt').write_text(proc.stdout, encoding='utf-8')
        (work / 'stderr.txt').write_text(proc.stderr, encoding='utf-8')
        if proc.returncode == 0:
            returned = json.loads(proc.stdout)
        else:
            returned = {'status': 'EXECUTOR_ERROR', 'exit': proc.returncode,
                        'error': proc.stderr[-2000:]}
        event = {'mode': mode, 'case': case['id'], 'argv': [sys.executable, str(HERE/'candidate_worker.py')],
                 'request': binding(work/'request.json'), 'exit': proc.returncode,
                 'elapsed_s': round(time.monotonic()-started, 6),
                 'stdout': binding(work/'stdout.txt'), 'stderr': binding(work/'stderr.txt'),
                 'returned': returned}
        self.events.append(event)
        write(self.run / 'EXECUTOR_JOURNAL.json', self.events)
        return returned

    def compare_trace(self, returned, expected):
        actual = returned.get('trace', returned.get('partial_trace', []))
        mismatches = [{'index': i, 'expected': value,
                       'actual': actual[i] if i < len(actual) else None}
                      for i, value in enumerate(expected)
                      if i >= len(actual) or F(actual[i]) != F(value)]
        return {'observed_return': returned, 'expected_trace': expected,
                'actual_trace': actual, 'mismatch_count': len(mismatches),
                'counterexamples': mismatches,
                'returned_value_count': len(actual), 'required_value_count': len(expected)}

    def evaluate(self, mode, case):
        contract = case['contract']; n = contract['dimension']
        obs = observations(case['source'], n, case['visible'])
        if case['kind'] == 'trace':
            out = self.call(mode, case)
            return self.compare_trace(out, oracle_trace(contract, case['source'], case['word']))
        if case['kind'] == 'withhold':
            out = self.call(mode, case)
            # The source fibre contains unequal hidden answers. A scalar answer
            # is wrong even if it accidentally equals one member's value.
            return {'observed_return': out,
                    'unsupported_scalar_answers': len(out.get('trace', [])),
                    'source_fibre_dimension_at_least': n-case['visible'],
                    'ambiguity_witness': [case['source'], case['source'][:-1]+[str(F(case['source'][-1])+1)]]}
        from sympy import Matrix
        out = self.call(mode, case, operation='select_probe', word=[])
        probes = out.get('probes', [])
        before = Matrix([r['row'] for r in obs]).rank()
        selected = probes[0]['row'] if probes else None
        gain = Matrix([r['row'] for r in obs]+[selected]).rank()-before if selected else 0
        if case['kind'] == 'probe':
            return {'observed_return': out, 'observation_rank_before': before,
                    'selected_row': selected, 'measured_rank_gain': gain}
        # Feedback trial: the same selected row is actually measured in two
        # indistinguishable old states. Its answers must alter the successor.
        comparisons = []
        for source in (case['source'], case['alternate_source']):
            admitted = copy.deepcopy(obs)
            measured = str(dot(selected, list(map(F, source)))) if selected else None
            if selected:
                admitted.append({'row': selected, 'value': measured, 'origin': 'actual external trial-source probe'})
            returned = self.call(mode, case, obs=admitted)
            comparison = self.compare_trace(returned, oracle_trace(contract, source, case['word']))
            comparison['probe_value'] = measured
            comparisons.append(comparison)
        return {'probe_return': out, 'selected_row': selected,
                'measured_rank_gain': gain, 'consequences': comparisons,
                'mismatch_count': sum(c['mismatch_count'] for c in comparisons),
                'distinct_successor_traces': len({json.dumps(c['actual_trace']) for c in comparisons}),
                'required_distinct_traces': len({json.dumps(c['expected_trace']) for c in comparisons})}


def authority(field):
    residents = []; laws = []; mappings = []
    for case in field['cases']:
        identity = case['id']; obligation = case['purpose']
        residents.append({'id': identity, 'relation': obligation,
                          'scope': 'declared executable cognition-model undertaking',
                          'independence_family': case['kind'], 'aptitudo': identity,
                          'valentia': 'MEASURED_OPERATIONAL_CONSEQUENCE',
                          'obligations': [obligation], 'source_ids': ['trial-field']})
        mappings.append({'source_face': identity, 'target_resident': identity})
        tests = {'trace': [('mismatch_count', 'eq', 0)],
                 'probe': [('measured_rank_gain', 'count_gte', 1)],
                 'feedback': [('measured_rank_gain', 'count_gte', 1),
                              ('mismatch_count', 'eq', 0), ('distinct_successor_traces', 'eq', 2)],
                 'withhold': [('unsupported_scalar_answers', 'eq', 0)]}[case['kind']]
        for i, (key, op, expected) in enumerate(tests):
            laws.append({'id': 'L::'+identity+'::'+str(i), 'resident_id': identity,
                         'pointer': '/exact_state/'+identity+'/claims/0/data/'+key,
                         'operator': op, 'expected': expected, 'obligation': obligation,
                         'predicate_scope': 'EXECUTED_COUNTERFACTUAL_TASK_TRIAL',
                         'claim_ids': case['claim_ids']})
    return {'specification': {'schema': 'cognition-operational-colosseum-spec-v0.1',
                             'pile_id': 'cognition_claim_colosseum_v0_1',
                             'unknown': 'Which portions of the certified construction survive the manuscript\'s operational demands?',
                             'residents': residents,
                             'hyperedges': [{'id': 'H_continue_and_reconstruct',
                                            'members': [r['id'] for r in residents],
                                            'joint_obligations': ['Continue the declared undertaking under changed law, admitted operations and measured consequences.']}]},
            'specification_sources': [binding(HERE/'TRIAL_FIELD.json', 'trial-field')],
            'theory_zoo_bindings': mappings, 'executable_laws': laws}


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    sys.path.insert(0, str(RUNTIME))
    model = json.loads(MODEL.read_text(encoding='utf-8'))
    program = model['executable_instance']['program']
    if digest(program['path']) != program['sha256']:
        raise ValueError('The original certified executable source has changed.')
    field = freeze_field(model)
    # Frozen authority precedes every contestant execution. A changed field
    # requires a separate directory instead of silently changing the target.
    p = HERE / 'TRIAL_FIELD.json'
    if p.exists() and json.loads(p.read_text(encoding='utf-8')) != field:
        raise ValueError('frozen trial field differs; use a successor experiment')
    write(p, field)
    auth = authority(field); write(HERE/'AUTHORITY.json', auth)
    ids = [c['id'] for c in field['cases']]
    write(HERE/'ACTION_PARAMETERS.json', {'schema': 'pie_matched_hessian_parameters_v0_1',
         'step': 0.05, 'sectors': {'continuation': ids[:2], 'operating_change': ids[2:4],
                                  'inquiry_and_consequences': ids[4:6], 'evidence': ids[6:]},
         'biases': {}, 'meaning': 'Declared Colosseum task-support face; not a physical action.'})
    runs = HERE/'runs'; runs.mkdir(exist_ok=True)
    run = runs/('run_%03d' % (len(list(runs.glob('run_*')))+1)); run.mkdir()
    trials = Trials(run, model, field)
    summary = {}
    for mode in ['frozen', 'vacuous', 'reconstructing']:
        measurements = {case['id']: trials.evaluate(mode, case) for case in field['cases']}
        journal = run/(mode+'_EXECUTOR_JOURNAL.json')
        write(journal, [event for event in trials.events if event['mode']==mode])
        data = {'schema': 'cognition-colosseum-executed-measurements-v0.1',
                'contestant': mode, 'model_sha256': digest(MODEL),
                'trial_field': binding(p), 'worker': binding(HERE/'candidate_worker.py'),
                'runner': binding(Path(__file__)), 'original_program': program,
                'measurements': measurements,
                'executor_journal': binding(journal)}
        out = run/(mode+'_MEASUREMENTS.json'); write(out, data)
        contestant = {'identity': 'cognition-model::'+mode,
                      'source_bindings': [binding(out, mode+'-execution')],
                      'translation': {'mode': 'operation', 'query': 'ColosseumTrial'},
                      'faces': [{'id': mode+'::'+identity, 'source_id': mode+'-execution',
                                 'source_face': identity, 'statement': next(c['purpose'] for c in field['cases'] if c['id']==identity),
                                 'data_pointer': '/measurements/'+identity} for identity in ids]}
        request = {'authority': auth, 'contestant': contestant,
                   'parameters_source': binding(HERE/'ACTION_PARAMETERS.json'),
                   'claim_scope': ids,
                   'claim_target': {'kind': 'artifact', 'source': binding(out)},
                   'certification_dependencies': {}}
        request_path = run/(mode+'_VERIFY_INPUT.json'); write(request_path, request)
        summary[mode] = {'measurements': binding(out), 'verify_input': binding(request_path)}
        print('MEASURED', mode, flush=True)
    # Exact algebraic counterexamples and action closure are independent of the
    # contestant's output and retained as explanatory evidence.
    from pie_runtime.thought_gremlin import recovery_kernel as kernel
    base = field['cases'][0]['contract']; changed = field['cases'][2]['contract']; expanded = field['cases'][3]['contract']
    frames = {name: kernel.construct_frame(c['dimension'], c['queries'], c['actions'])
              for name,c in [('base', base), ('changed_law', changed), ('expanded', expanded)]}
    write(run/'FRAME_WITNESSES.json', frames)
    summary.update({'run_directory': str(run), 'authority': binding(HERE/'AUTHORITY.json'),
                    'frames': binding(run/'FRAME_WITNESSES.json'),
                    'original_formal_certificate': binding(EXPERIMENT/'lean_runs/minimal_001/FORMAL_CERTIFICATION.json'),
                    'claim_scope': 'The eight operative trials; other manuscript claims remain in the parent model without a new trial verdict.'})
    write(HERE/'CURRENT_RUN.json', summary)
    print(json.dumps(summary))


if __name__ == '__main__':
    main()

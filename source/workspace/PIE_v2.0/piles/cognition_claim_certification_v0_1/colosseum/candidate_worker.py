"""Isolated contestants. The trial authority and its answers are not imported.

The frozen contestant executes the unchanged program printed in the paper.
The reconstructing control calls the paper's existing quotient constructor.
Both receive the same contracts and observations. Only the trial process owns
the source oracle and decides whether a returned result satisfies its task.
"""
import importlib.util
import json
import sys
from pathlib import Path


def load_program(path):
    spec = importlib.util.spec_from_file_location('contestant_program', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    request = json.loads(sys.stdin.read())
    mode = request['mode']
    contract = request['contract']
    work = Path(request['work'])
    work.mkdir(parents=True, exist_ok=True)
    construction = {}
    if mode == 'reconstructing':
        sys.path.insert(0, request['runtime_root'])
        from pie_runtime.thought_gremlin import quotient_domain as domain
        task = {'status': 'running', 'contract': contract,
                'observations': request['observations'], 'artifacts': {}}
        construction['frame'] = domain.frame(task)
        if request.get('operation') == 'select_probe':
            options = domain.candidates(task)
            probes = [p for p in options if p['kind'] == 'probe']
            print(json.dumps({'status': 'PROBE_SELECTED' if probes else 'NO_PROBE',
                              'probes': probes, 'construction': construction}))
            return
        hypothesis = domain.hypothesis(task)
        if hypothesis is None:
            print(json.dumps({'status': 'SEPARATING_OBSERVATION_REQUIRED',
                              'construction': construction}))
            return
        path = work / ('candidate_' + hypothesis['id'] + '.py')
        path.write_text(hypothesis['source'], encoding='utf-8')
        construction.update({k: hypothesis[k] for k in
                             ('id', 'source_fibre', 'contract_digest')})
    elif mode == 'frozen':
        path = Path(request['program'])
        if request.get('operation') == 'select_probe':
            print(json.dumps({'status': 'NO_PROBE_INTERFACE', 'probes': []}))
            return
    elif mode == 'vacuous':
        if request.get('operation') == 'select_probe':
            print(json.dumps({'status': 'NO_PROBE_INTERFACE', 'probes': []}))
            return
        # This program realizes the independently certified singleton quotient.
        print(json.dumps({'status': 'RETURNED', 'trace': ['0'] *
                          (len(request.get('word', [])) + 1),
                          'retained_state_dimension': 0}))
        return
    else:
        raise ValueError('unknown contestant')

    module = load_program(path)
    trace = []
    try:
        trace.append(str(module.read(request.get('query', 'task'))))
        for action in request.get('word', []):
            module.apply(action)
            trace.append(str(module.read(request.get('query', 'task'))))
        print(json.dumps({'status': 'RETURNED', 'trace': trace,
                          'program': str(path), 'construction': construction}))
    except KeyError as error:
        # An absent operation/query is a measured refusal, not an invented answer.
        print(json.dumps({'status': 'UNSUPPORTED_OPERATION_OR_QUERY',
                          'missing': str(error), 'partial_trace': trace,
                          'program': str(path), 'construction': construction}))


if __name__ == '__main__':
    main()

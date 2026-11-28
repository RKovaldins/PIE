"""Repeat the existing PIE Colosseum/Verify implementation on actual trial data.

Run run_trials.py first to obtain fresh contestant executions. This entry point
then executes the same four functions used by the installed Verify composition.
It preserves their predicate verdict and dependency boundary separately.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]


def bind(path):
    return {'path': str(path.resolve()), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}


def write(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser()
    parser.add_argument('--contestant', choices=['frozen','vacuous','reconstructing','all'], default='all')
    args = parser.parse_args()
    sys.path.insert(0, str(ROOT/'PIE_v2.0/Fin'))
    from pie_runtime import verification_path as verify
    current = json.loads((HERE/'CURRENT_RUN.json').read_text(encoding='utf-8'))
    run = Path(current['run_directory']); output = run/'local_verify'; output.mkdir(exist_ok=True)
    modes = ['frozen','vacuous','reconstructing'] if args.contestant=='all' else [args.contestant]
    summaries = []
    for mode in modes:
        request_path = Path(current[mode]['verify_input']['path'])
        if bind(request_path)['sha256'] != current[mode]['verify_input']['sha256']:
            raise ValueError('changed verification input')
        payload = json.loads(request_path.read_text(encoding='utf-8'))
        measured = payload['contestant']['source_bindings'][0]
        measured_path = Path(measured['path'])
        if bind(measured_path)['sha256'] != measured['sha256']:
            raise ValueError('changed execution measurements')
        evidence = json.loads(measured_path.read_text(encoding='utf-8'))
        for key in ['worker','runner','executor_journal']:
            source = evidence[key]
            if bind(Path(source['path']))['sha256'] != source['sha256']:
                raise ValueError('changed measured executor dependency: '+key)
        for number, operation in enumerate([verify.verification_bind, verify.verification_admit,
                                             verify.verification_trial, verify.verification_compare]):
            payload = operation(payload, root=ROOT, runtime_python=sys.executable)
            write(output/(mode+'_'+str(number)+'_'+payload['port']+'.json'), payload)
        rows = payload['trial']['comparison_scratchpad']
        summary = {'contestant':mode,'matched':sum(r['classification']=='MATCHED_AND_WITNESSED' for r in rows),
                   'failed':sum(r['classification']=='DISTORTED' for r in rows),
                   'predicate_verdict':payload['certificate']['predicate_verdict'],
                   'certificate_verdict':payload['certificate']['verdict'],
                   'unbound_obligations':payload['certificate']['unbound_obligations'],
                   'result':bind(output/(mode+'_3_VerificationResult.json'))}
        summaries.append(summary)
    write(output/'SUMMARY.json', {'implementation':bind(Path(verify.__file__)), 'contestants':summaries})
    print(json.dumps(summaries))


if __name__=='__main__':
    main()

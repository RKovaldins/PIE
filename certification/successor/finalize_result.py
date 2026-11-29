"""Adjudicate the successor from actual kernel, trial and coverage returns."""
from pathlib import Path
from finalize_coverage import HERE,PARENT,bind,load,save
import hashlib

def main():
    checks=load(HERE/'SUCCESSOR_CHECKER_RESULT.json')
    formal=all(v['accepted'] and len(v['kernel_acceptance_lines'])==3 for v in checks['results'].values())
    native=load(HERE/'VERIFICATION_RESULT.json')
    if native.get('port')!='VerificationResult' or not native.get('verification_complete'):
        raise ValueError('An actual complete VerificationResult is required')
    required={'separation','normalization','exact_state','law_trial','recoverability_exit'}
    if not required.issubset(native['trial']['stages']):raise ValueError('A required Colosseum stage is missing')
    coverage=load(HERE/'CLAIM_COVERAGE.json');implementation=load(HERE/'IMPLEMENTATION_BINDINGS.json')
    open_bindings=coverage.get('open_source_bindings',[])+[
        {'claim_id':'IMPLEMENTATION','detail':v}for v in implementation['remaining_bindings']]
    boundary=native['dependency_boundary']
    for seat in boundary['open_seats']:open_bindings.append({'claim_id':'DEPENDENCY','detail':seat})
    predicate=native['certificate']['predicate_verdict']
    all_supported=formal and not open_bindings and predicate=='SCOPED_EXECUTABLE_PREDICATES_PASSED'
    verdict='CERTIFIED_WITHIN_DECLARED_SCOPE' if all_supported else 'NEEDS_BINDINGS'
    manifest=load(PARENT/'SOURCE_MANIFEST.json')
    mismatches=[]
    for entry in manifest['files']:
        p=Path(entry['path'])
        if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=entry['sha256']:mismatches.append(str(p))
    if mismatches:raise ValueError('Frozen parent changed: '+str(mismatches))
    save(HERE/'FINAL_PARENT_PRESERVATION.json',{'checked_recorded_artifacts':len(manifest['files']),
          'mismatches':mismatches,'original_manifest_sha256':bind(PARENT/'SOURCE_MANIFEST.json')['sha256']})
    result={'schema':'whole-manuscript-certification-successor-result-v0.1',
      'status':'CERTIFICATION_RUN_COMPLETED','verdict':verdict,
      'whole_manuscript_certified':all_supported,'formal_target_accepted_all_three_kernels':formal,
      'formal_target':bind(HERE/'SUCCESSOR_TARGETS.json'),'kernel_returns':bind(HERE/'SUCCESSOR_CHECKER_RESULT.json'),
      'original_31_clause_return':bind(HERE/'ORIGINAL_CHECKER_RESULT.json'),
      'colosseum':{'predicate_verdict':predicate,'dependency_status':boundary['status'],
        'stages':sorted(required),'hessian_verdict':native['hessian'].get('verdict'),
        'result':bind(HERE/'VERIFICATION_RESULT.json'),'native_return':bind(HERE/'NATIVE_VERIFICATION.json')},
      'original_trials':load(HERE/'operational_runs/20261129T144156_trials/REPLAY_RESULT.json'),
      'independent_trials':load(HERE/'adversarial_runs/20261129T144708/SUMMARY.json'),
      'coverage':bind(HERE/'CLAIM_COVERAGE.json'),'implementation':bind(HERE/'IMPLEMENTATION_BINDINGS.json'),
      'open_bindings':open_bindings,'parent_preservation':bind(HERE/'FINAL_PARENT_PRESERVATION.json'),
      'frozen_candidate_repaired':False,'claims_weakened':False,
      't12_successor_binding':bind(HERE/'THEOREM_12_REFERENCE_BINDING.json'),
      'publication':'Authorized successor publication; Git commit/remote witness recorded separately.'}
    save(HERE/'RESULT.json',result)
    save(HERE/'STATUS.json',{'status':'CERTIFICATION_RUN_COMPLETED','verdict':verdict,
       'formal_target_accepted_all_three_kernels':formal,'whole_manuscript_certified':all_supported,
       'remaining_binding_count':len(open_bindings),'result':'RESULT.json'})
    print({'status':result['status'],'verdict':verdict,'formal':formal,'open_bindings':len(open_bindings)})

if __name__=='__main__':main()

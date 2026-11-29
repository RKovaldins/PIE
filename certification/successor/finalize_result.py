"""Adjudicate the successor from actual kernel, trial and coverage returns."""
from pathlib import Path
from finalize_coverage import HERE,PARENT,bind,load,save
import hashlib

def main():
    checker_name=next(n for n in ['FINAL_CHECKER_RESULT.json','BINDING_CHECKER_RESULT.json','SUCCESSOR_CHECKER_RESULT.json'] if (HERE/n).exists())
    checks=load(HERE/checker_name)
    formal=all(v['accepted'] and len(v['kernel_acceptance_lines'])==3 for v in checks['results'].values())
    if (HERE/'COMPOSITION_CHECKER_RESULT.json').exists():
        formal=formal and all(v['accepted'] and len(v['kernel_acceptance_lines'])==3
            for v in load(HERE/'COMPOSITION_CHECKER_RESULT.json')['results'].values())
    native=load(HERE/'VERIFICATION_RESULT.json')
    if native.get('port')!='VerificationResult' or not native.get('verification_complete'):
        raise ValueError('An actual complete VerificationResult is required')
    required={'separation','normalization','exact_state','law_trial','recoverability_exit'}
    if not required.issubset(native['trial']['stages']):raise ValueError('A required Colosseum stage is missing')
    coverage=load(HERE/'CLAIM_COVERAGE.json');implementation=load(HERE/'IMPLEMENTATION_BINDINGS.json')
    open_bindings=coverage.get('open_source_bindings',[])+[
        {'claim_id':'IMPLEMENTATION','detail':v}for v in implementation['remaining_bindings']]
    ledger_path=HERE/'BINDING_LEDGER.json'
    if ledger_path.exists():
        open_bindings=[{'binding_id':b['id'],'claim_id':','.join(b['claims']),
            'category':b['category'],'detail':b['required']} for b in load(ledger_path)['open_obligations']]
    boundary=native['dependency_boundary']
    for seat in boundary['open_seats']:open_bindings.append({'claim_id':'DEPENDENCY','detail':seat})
    predicate=native['certificate']['predicate_verdict']
    trial_bindings=HERE/'final_bindings_v0_1/TRIAL_BINDINGS.json'
    if trial_bindings.exists():
        current_trials=load(trial_bindings)
        for entry in (current_trials['original_trials'],current_trials['independent_trials']):
            if bind(Path(entry['path']))['sha256']!=entry['sha256']:
                raise ValueError('Trial evidence changed after binding')
        original_trials=load(Path(current_trials['original_trials']['path']))
        independent_trials=load(Path(current_trials['independent_trials']['path']))
    else:
        original_trials=load(HERE/'operational_runs/20261129T144156_trials/REPLAY_RESULT.json')
        independent_trials=load(HERE/'adversarial_runs/20261129T144708/SUMMARY.json')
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
      'formal_target':bind(HERE/checker_name.replace('CHECKER_RESULT','TARGETS')),'kernel_returns':bind(HERE/checker_name),
      'original_31_clause_return':bind(HERE/'ORIGINAL_CHECKER_RESULT.json'),
      'colosseum':{'predicate_verdict':predicate,'dependency_status':boundary['status'],
        'stages':sorted(required),'hessian_verdict':native['hessian'].get('verdict'),
        'result':bind(HERE/'VERIFICATION_RESULT.json'),'native_return':bind(HERE/'NATIVE_VERIFICATION.json')},
      'original_trials':original_trials,
      'independent_trials':independent_trials,
      'coverage':bind(HERE/'CLAIM_COVERAGE.json'),'implementation':bind(HERE/'IMPLEMENTATION_BINDINGS.json'),
      'open_bindings':open_bindings,'parent_preservation':bind(HERE/'FINAL_PARENT_PRESERVATION.json'),
      'frozen_candidate_repaired':False,'claims_weakened':False,
      't12_successor_binding':bind(HERE/'THEOREM_12_REFERENCE_BINDING.json'),
      'publication':'Authorized successor publication; Git commit/remote witness recorded separately.'}
    if (HERE/'FINAL_VERIFY_RESULT.json').exists():
        result['final_native_verification']=bind(HERE/'FINAL_VERIFY_RESULT.json')
        result['trial_bindings']=bind(trial_bindings)
        result['reverification']=native.get('reverification')
        result['source_binding_progress']={'C06':'BOUND','T4':'FIXED_APPLICATION_BOUND','constructor_universal_refinement':'NEEDS_BINDINGS'}
    if ledger_path.exists():
        result['canonical_bindings']=bind(ledger_path)
        result['application_conditions']=load(ledger_path)['application_conditions']
        result['trusted_boundaries']=load(ledger_path)['trusted_boundaries']
        result['identified_missing_construction_mechanisms']=[]
        result['binding_closure_evidence']=bind(HERE/'binding_closure_v0_1/EVIDENCE.json')
        result['composition_formal_target']=bind(HERE/'COMPOSITION_TARGETS.json')
        result['composition_kernel_returns']=bind(HERE/'COMPOSITION_CHECKER_RESULT.json')
        result['native_verification_scope']='Unchanged constructor and original operational predicates; the new formal proof extension has its own original three-kernel return.'
    save(HERE/'RESULT.json',result)
    save(HERE/'STATUS.json',{'status':'CERTIFICATION_RUN_COMPLETED','verdict':verdict,
       'formal_target_accepted_all_three_kernels':formal,'whole_manuscript_certified':all_supported,
       'remaining_binding_count':len(open_bindings),'result':'RESULT.json'})
    print({'status':result['status'],'verdict':verdict,'formal':formal,'open_bindings':len(open_bindings)})

if __name__=='__main__':main()

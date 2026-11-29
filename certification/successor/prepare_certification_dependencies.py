"""Bind the unchanged trial authority and the actual successor work products.

The assisted plan is an authored plan with explicit sources. It is not relabelled
as the earlier, mismatched CoreMechanismPullUp route. Build evidence is assembled
only from actual, hash-matching successful compiler returns and checker exports.
"""
import hashlib
import json
import zipfile
from pathlib import Path
from finalize_coverage import HERE,PARENT,ROOT,bind,load,save

def main():
    parent_pile=ROOT/'PIE_v2.0/piles/cognition_claim_certification_v0_1/PILE_SPEC.json'
    pile=load(parent_pile)
    pile['pile_id']='whole_manuscript_certification_successor_v0_1'
    pile['historical_parent_epoch']='Unchanged frozen whole-manuscript experiment; successor formalization and certification.'
    pile['residents']+= [
      {'id':'K_full_math','relation':'Cover the frozen mathematical statements without weakening their premises.',
       'scope':'successor certification','obligations':['Close T3 and C25 from their actual source equations.',
        'Audit all sixteen scoped translations and retain every uncovered inference.']},
      {'id':'K_actual_implementation','relation':'Bind mathematical semantics to the unchanged executable constructor.',
       'scope':'successor certification','obligations':['Distinguish actual output certificates from universal implementation refinement.',
        'Retain probe, incorporation, minimality and unresolved-direction obligations.']},
      {'id':'K_preserved_experiment','relation':'Preserve the original experiment and all claims.',
       'scope':'successor certification','obligations':['No frozen candidate repairs, no changed original trials, no weaker claims.']}
    ]
    pile['hyperedges'] += [{'id':'E_successor_full_claim','members':['K_full_math','K_actual_implementation','K_preserved_experiment'],
       'joint_obligations':['A successful proof target and finite trials do not silently discharge omitted source or implementation bindings.']}]
    pile['source_parent']=bind(parent_pile)
    save(HERE/'PILE_SPEC.json',pile)
    plan={'schema':'pie-assisted-plan-v0.1','identity':'whole-manuscript-successor-certification',
      'sources':[bind(HERE/'PILE_SPEC.json'),bind(PARENT/'RESULT.json'),bind(PARENT/'STATEMENT_INVENTORY.json')],
      'steps':[
        {'operation':'formalize','target':'T3 and C25','preserves':'Original spectral stability and timed/frozen field equations.'},
        {'operation':'audit','target':'All sixteen scoped translations and forty-nine claim records','preserves':'Kinds, original premises and unresolved bindings.'},
        {'operation':'bind','target':'Actual emitted programs and constructor semantics','preserves':'Frozen executable bytes; no algorithm repair.'},
        {'operation':'check','target':'Original and expanded mathematical targets','preserves':'Original Comparator, three kernels, permitted axioms.'},
        {'operation':'verify','target':'Original eight-trial field plus independent adversarial returns','preserves':'All five stages and matched Hessians.'},
        {'operation':'publish','target':'Successor sources, exports, receipts and actual verdict','preserves':'Original failed experiment remains unchanged.'}],
      'origin':'Explicit user completion checklist and continuation request; host-authored implementation plan.',
      'earlier_native_plan':bind(HERE/'PLAN.json'),
      'earlier_route_disposition':'CoreMechanismPullUp is not executed; it does not describe this artifact-certification task.'}
    save(HERE/'ASSISTED_PLAN.json',plan)
    receipts=[]
    for module in ['WholeMain','ExpandedMain','CovarianceDynamics','StochasticModes','NeuralJets','NeuralClock',
                   'ActualPrograms','ActualMinimality','BoundaryCountermodels','ResolutionReference',
                   'SuccessorDefs','SuccessorTarget','SuccessorComponents','SuccessorMain']:
        files=sorted((HERE/'compiler_runs').glob('*_'+module+'.json'))
        current=hashlib.sha256((HERE/'formal'/(module+'.lean')).read_bytes()).hexdigest()
        valid=[p for p in files if load(p).get('source_sha256')==current and load(p).get('exit')==0]
        if not valid:raise ValueError('No successful actual compiler return for current source: '+module)
        receipts.append({'source':bind(valid[-1]),'return':load(valid[-1])})
    checker=load(HERE/'SUCCESSOR_CHECKER_RESULT.json')
    if not all(v['accepted'] and len(v['kernel_acceptance_lines'])==3 for v in checker['results'].values()):
        raise ValueError('Expanded formal target has not passed all three original kernels')
    members=[bind(p)for p in sorted((HERE/'formal').glob('*.lean'))]
    coverage=load(HERE/'CLAIM_COVERAGE.json');implementation=load(HERE/'IMPLEMENTATION_BINDINGS.json')
    coverage_verdict='NEEDS_BINDINGS' if coverage.get('open_source_bindings') or implementation.get('remaining_bindings') else 'AWAITING_NATIVE_VERIFICATION'
    artifact={'schema':'whole-manuscript-successor-artifact-v0.1','formal_sources':members,
       'kernel_result':bind(HERE/'SUCCESSOR_CHECKER_RESULT.json'),
       'coverage':bind(HERE/'CLAIM_COVERAGE.json'),'implementation':bind(HERE/'IMPLEMENTATION_BINDINGS.json'),
       'original_trials':bind(HERE/'operational_runs/20261129T144156_trials/REPLAY_RESULT.json'),
       'independent_trials':bind(HERE/'adversarial_runs/20261129T144708/SUMMARY.json'),
       'preserves_parent':bind(HERE/'PARENT_PRESERVATION.json'),
       'coverage_verdict':coverage_verdict,'candidate_repaired':False}
    save(HERE/'ARTIFACT.json',artifact)
    archive=HERE/'CERTIFICATION_ARTIFACT.zip'
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED) as bundle:
        for path in sorted((HERE/'formal').glob('*.lean')):bundle.write(path,'formal/'+path.name)
        for name in ['ARTIFACT.json','CLAIM_COVERAGE.json','IMPLEMENTATION_BINDINGS.json',
                     'ACTUAL_PROGRAM_BINDINGS.json','ACTUAL_MINIMALITY_BINDINGS.json',
                     'SUCCESSOR_TARGETS.json','SUCCESSOR_CHECKER_RESULT.json','THEOREM_12_REFERENCE_BINDING.json']:
            bundle.write(HERE/name,name)
    target=bind(archive)
    build={'schema':'pie-executor-return-v0.1','contract_identity':'successor::pinned-Lean-compilation-and-original-Comparator',
      'passed':True,'executed_step_count':len(receipts),'actual_results':receipts,
      'produced_artifacts':[target],
      'scope':'Actual successful source compilation and checked formal target; not whole-manuscript semantic certification.',
      'checker':bind(HERE/'SUCCESSOR_CHECKER_RESULT.json'),'recorder':bind(Path(__file__))}
    save(HERE/'BUILD_RETURN.json',build)
    request=load(HERE/'operational_runs/20261129T144156_trials/reconstructing_VERIFY_INPUT.json')
    request['claim_target']={'kind':'artifact','source':target}
    request['contestant']['source_bindings'].append({**target,'source_id':'successor-artifact'})
    request['certification_dependencies']={
      'pile':{'source':bind(HERE/'PILE_SPEC.json')},'plan':{'source':bind(HERE/'ASSISTED_PLAN.json')},
      'build':{'source':bind(HERE/'BUILD_RETURN.json')},'updates':[{'source':bind(HERE/'BUILD_RETURN.json')}]}
    save(HERE/'VERIFY_INPUT.json',request)
    print(json.dumps({'target':target,'compiler_returns':len(receipts),'request':bind(HERE/'VERIFY_INPUT.json')}))

if __name__=='__main__':main()

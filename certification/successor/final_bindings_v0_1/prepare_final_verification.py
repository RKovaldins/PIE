"""Bind the actual successor artifact to the unchanged full operational field."""
import hashlib,json,zipfile
from pathlib import Path
HERE=Path(__file__).resolve().parent
SUCC=HERE.parent
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def bind(p):return {'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}

def main():
    checks=load(SUCC/'FINAL_CHECKER_RESULT.json')
    assert all(v['accepted'] and len(v['kernel_acceptance_lines'])==3 for v in checks['results'].values())
    pile=load(SUCC/'PILE_SPEC.json')
    pile['pile_id']='whole_manuscript_successor_final_bindings_v0_1'
    pile['source_binding_work']={'C06':'Exact cascade plus eleven executed interventions.',
       'T4':'Fixed Epoch-5 application with isolated commitments and explicit decoy/ghost field.',
       'constructor':'Control-flow proof added; actual foreign-operation and whole-source refinement remain open.'}
    save(HERE/'PILE_SPEC.json',pile)
    plan={'schema':'pie-assisted-plan-v0.1','identity':'remaining-three-source-bindings',
      'sources':[bind(HERE/'PILE_SPEC.json'),bind(SUCC/'BINDING_LEDGER.json')],
      'steps':[{'operation':'formalize','target':'C06 complete cascade and constructor loop',
         'actual_return':bind(SUCC/'FINAL_CHECKER_RESULT.json')},
         {'operation':'execute','target':'Original T4 fixed pack with separated receiver state',
          'actual_return':bind(HERE/'T4_EVIDENCE.json')},
         {'operation':'execute','target':'Existing ResearchDiscovery numerical construction',
          'actual_return':bind(HERE/'C06_NATIVE_WITNESS.json')},
         {'operation':'verify','target':'Original eight trials plus independent adversarial field'},
         {'operation':'publish','target':'Actual scoped verdict with the open universal implementation join'}],
      'preserves':['Frozen experiment','Original claims','Original trial authority','Original three kernels and axiom whitelist']}
    save(HERE/'ASSISTED_PLAN.json',plan)
    trials=SUCC/'operational_runs/20261129T220551_trials'
    adversarial=SUCC/'adversarial_runs/20261129T220655/SUMMARY.json'
    save(HERE/'TRIAL_BINDINGS.json',{'original_trials':bind(trials/'REPLAY_RESULT.json'),
        'independent_trials':bind(adversarial),'original_cases_changed':False})
    inputs=['BINDING_LEDGER.json','CLAIM_COVERAGE.json','IMPLEMENTATION_BINDINGS.json',
            'FINAL_TARGETS.json','FINAL_CHECKER_RESULT.json','BINDING_CHECKER_RESULT.json',
            'COMPOSITION_CHECKER_RESULT.json']
    archive=SUCC/'FINAL_CERTIFICATION_ARTIFACT.zip'
    with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED)as bundle:
        for p in sorted((SUCC/'formal').glob('*.lean')):bundle.write(p,'formal/'+p.name)
        for name in inputs:bundle.write(SUCC/name,name)
        for p in sorted(HERE.rglob('*')):
            if not p.is_file() or '__pycache__'in p.parts or 'prior_ledger'in p.parts:continue
            if p.name in ['FINAL_VERIFY_INPUT.json','BUILD_RETURN.json','FINAL_NATIVE_RETURN.json','FINAL_VERIFY_RESULT.json']:continue
            bundle.write(p,'final_bindings_v0_1/'+p.relative_to(HERE).as_posix())
    target=bind(archive)
    receipts=[]
    for module in ['NumericalCascade','ConstructorRefinement','FinalTarget','FinalMain']:
        wanted=bind(SUCC/'formal'/(module+'.lean'))['sha256']
        valid=[p for p in sorted((SUCC/'compiler_runs').glob('*_'+module+'.json'))
            if load(p).get('exit')==0 and load(p).get('source_sha256')==wanted]
        if not valid:raise ValueError('No matching successful compiler return: '+module)
        receipts.append({'source':bind(valid[-1]),'return':load(valid[-1])})
    build={'schema':'pie-executor-return-v0.1','contract_identity':'final-successor::source-compilation-original-Comparator',
       'passed':True,'executed_step_count':len(receipts),'actual_results':receipts,
       'produced_artifacts':[target],'checker':bind(SUCC/'FINAL_CHECKER_RESULT.json'),
       'scope':'Successful compilation and accepted full mathematical target; universal implementation refinement remains unproved.'}
    save(HERE/'BUILD_RETURN.json',build)
    request=load(trials/'reconstructing_VERIFY_INPUT.json')
    request['claim_target']={'kind':'artifact','source':target}
    request['contestant']['source_bindings'].append({**target,'source_id':'final-successor-artifact'})
    request['certification_dependencies']={'pile':{'source':bind(HERE/'PILE_SPEC.json')},
       'plan':{'source':bind(HERE/'ASSISTED_PLAN.json')},'build':{'source':bind(HERE/'BUILD_RETURN.json')},
       'updates':[{'source':bind(HERE/'BUILD_RETURN.json')}]}
    old=load(HERE/'prior_ledger/NATIVE_VERIFICATION.json')
    request['parent_verification']={'source':old['execution_witness'],'pointer':'/actual_results/3'}
    save(HERE/'FINAL_VERIFY_INPUT.json',request)
    print(json.dumps({'target':target,'request':bind(HERE/'FINAL_VERIFY_INPUT.json')}))

if __name__=='__main__':main()

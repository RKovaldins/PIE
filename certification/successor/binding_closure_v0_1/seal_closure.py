"""Bind current proof bytes to actual successful compiler and kernel returns."""
import hashlib,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
SUCC=HERE.parent
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def bind(p):return {'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}

def main():
    modules=['LawRecovery','FiniteProbe','BindingTarget','BindingMain','BindingChallenge',
             'LawExecution','LawExecutionMain','LawExecutionChallenge']
    records=[(p,load(p)) for p in (SUCC/'compiler_runs').glob('*.json')]
    compilers=[]
    for name in modules:
        source=bind(SUCC/'formal'/(name+'.lean'))
        matching=[(p,r) for p,r in records if r.get('module')==name and
                  r.get('source_sha256')==source['sha256'] and r.get('exit')==0]
        if not matching:raise ValueError('No matching successful compiler return: '+name)
        p,r=max(matching,key=lambda v:v[0].name)
        compilers.append({'module':name,'source':source,'actual_compiler_return':bind(p)})
    returns=[]
    for name in ['BINDING_CHECKER_RESULT.json','COMPOSITION_CHECKER_RESULT.json']:
        result=load(SUCC/name)
        if not all(v['accepted'] and len(v['kernel_acceptance_lines'])==3 for v in result['results'].values()):
            raise ValueError('Original three-kernel acceptance required: '+name)
        returns.append(bind(SUCC/name))
    evidence=load(HERE/'EVIDENCE.json')
    if not evidence['passed'] or not all(v['passed']for v in evidence['probe_cases']):
        raise ValueError('Actual finite witnesses required')
    preservation=load(SUCC/'FINAL_PARENT_PRESERVATION.json')
    if preservation['mismatches']:raise ValueError('Frozen parent changed')
    ledger=load(SUCC/'BINDING_LEDGER.json')
    if len(ledger['prior_entry_disposition'])!=ledger['prior_entries']:
        raise ValueError('A prior ledger entry lost its disposition')
    if len({b['id'] for b in ledger['open_obligations']})!=ledger['open_obligation_count']:
        raise ValueError('Duplicated canonical obligation')
    result={'schema':'T10-C34-binding-closure-v0.1','status':'COMPLETED',
        'scope':'Conditional law recovery, explicit composition semantics and stated finite probe construction.',
        'compiled_sources':compilers,'original_kernel_returns':returns,
        'finite_evidence':bind(HERE/'EVIDENCE.json'),'machinery':bind(HERE/'MACHINERY_MAP.json'),
        'canonical_ledger':bind(SUCC/'BINDING_LEDGER.json'),
        'prior_raw_entries':ledger['prior_entries'],
        'unique_open_obligations':ledger['open_obligation_count'],
        'frozen_parent_preservation':bind(SUCC/'FINAL_PARENT_PRESERVATION.json'),
        'whole_manuscript_verdict':load(SUCC/'RESULT.json')['verdict'],
        'universal_constructor_refinement_claimed':False,'existing_machinery_modified':False}
    (HERE/'CLOSURE_RESULT.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'status':result['status'],'compiled_proof_modules':len(compilers),
        'original_kernel_targets':len(returns),'unique_open_obligations':ledger['open_obligation_count'],
        'parent_mismatches':len(preservation['mismatches'])}))

if __name__=='__main__':main()

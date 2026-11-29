"""Close only witnessed source obligations; retain the universal code join."""
import json,hashlib
from pathlib import Path
HERE=Path(__file__).resolve().parent
SUCC=HERE.parent
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def bind(p):return {'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}

def reconcile():
    checks=load(SUCC/'FINAL_CHECKER_RESULT.json')
    assert all(r['accepted'] and len(r['kernel_acceptance_lines'])==3 for r in checks['results'].values())
    t4=load(HERE/'T4_EVIDENCE.json')
    assert t4['passed'] and t4['partition_sizes']==[16,16] and len(t4['decoys'])==26
    assert all(d['separated']for d in t4['decoys'])
    c06=load(HERE/'C06_NATIVE_WITNESS.json')['actual_results'][3]
    assert c06['status']=='DISCOVERY_CANDIDATE_SEATED'
    constructions=c06['actual_observations']['actual_constructions']
    assert len(constructions)==11
    assert c06['inversions'][0]['minimal_sufficient_term_bases']==[['support','residue','physical','provenance']]
    ledger=load(SUCC/'BINDING_LEDGER.json')
    ledger['open_obligations']=[b for b in ledger['open_obligations']if b['id']not in ['B01','B02']]
    assert len(ledger['open_obligations'])==1 and ledger['open_obligations'][0]['id']=='B03'
    b=ledger['open_obligations'][0]
    b['status']='PARTIALLY_DISCHARGED_IMPLEMENTATION_JOIN_OPEN'
    b['actual_progress']=bind(HERE/'CONSTRUCTOR_REFINEMENT.json')
    b['proved_control_flow']=bind(SUCC/'formal/ConstructorRefinement.lean')
    b['remaining_subbindings']=load(HERE/'CONSTRUCTOR_REFINEMENT.json')['remaining']
    additions=[
      {'claim_id':'C06','status':'EXACT_CASCADE_AND_RECORDED_CONSTRUCTION_BOUND',
       'assessment':'The rank-count identities, retained/residual normalization, pullback, mass/force definitions, unit and compensating-scale identities are formalized. Native ResearchDiscovery reexecutes all eleven original constructions, the inverse four-condition basis and deletion/control trials. Fixed numerical inputs and observations retain their roles.',
       'formal_source':bind(SUCC/'formal/NumericalCascade.lean'),
       'execution':bind(HERE/'C06_NATIVE_WITNESS.json')},
      {'claim_id':'T4','status':'FIXED_EPOCH5_APPLICATION_EVIDENCE_BOUND',
       'assessment':'The existing fixed slot/floor application was rerun using two isolated 16-item inputs committed before comparison, sixteen held-out replays, all twenty-six registered decoy/boundary trials, deletion controls, alpha-renaming and withheld-channel noninterference. An unexported ancestry edge remains a two-member raw fibre. The separately excluded historical null-operator-to-CORE ownership claim is not introduced.',
       'execution':bind(HERE/'T4_EVIDENCE.json')}
    ]
    ledger['closed_claim_bindings']=[r for r in ledger['closed_claim_bindings']if r['claim_id']not in ['C06','T4']]+additions
    ledger.update(schema='canonical-certification-bindings-v0.3',open_obligation_count=1,
                  final_kernel_returns=bind(SUCC/'FINAL_CHECKER_RESULT.json'),
                  universal_constructor_refinement_closed=False,verdict='NEEDS_BINDINGS')
    for d in ledger['prior_entry_disposition']:
        if d['prior']=='C06':d['current']='CLOSED_EXACT_CASCADE_AND_EXECUTION'
        if d['prior']=='T4':d['current']='FIXED_APPLICATION_EVIDENCE_BOUND'
    save(SUCC/'BINDING_LEDGER.json',ledger)
    for filename,key in [('CLAIM_COVERAGE.json','claims'),('SCOPED_COVERAGE_AUDIT.json','records')]:
        data=load(SUCC/filename)
        for row in data[key]:
            identity=row.get('id',row.get('claim_id'))
            if identity in ['C06','T4']:
                addition=next(v for v in additions if v['claim_id']==identity)
                row['binding_ids']=[];row['remaining_bindings']=[]
                row['coverage_note'if key=='claims'else'assessment']=addition['assessment']
                row['closure_evidence']=addition
                if key=='claims':row['formalization_status']=addition['status']
        data['canonical_bindings']=bind(SUCC/'BINDING_LEDGER.json')
        if key=='claims':data['open_source_bindings']=[]
        save(SUCC/filename,data)
    implementation=load(SUCC/'IMPLEMENTATION_BINDINGS.json')
    implementation.update(canonical_bindings=bind(SUCC/'BINDING_LEDGER.json'),
                          control_flow_refinement=bind(HERE/'CONSTRUCTOR_REFINEMENT.json'))
    save(SUCC/'IMPLEMENTATION_BINDINGS.json',implementation)
    print(json.dumps({'C06':'BOUND','T4':'FIXED_APPLICATION_BOUND','B03':'NEEDS_BINDINGS','unique_open':1}))

if __name__=='__main__':reconcile()

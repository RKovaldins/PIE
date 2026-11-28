from pathlib import Path
import copy,hashlib,importlib.util,json,sys
sys.stdout.reconfigure(encoding='utf-8')
A=Path(__file__).resolve().parent
def load(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def bind(p):return {'path':str(p),'sha256':hashlib.sha256(Path(p).read_bytes()).hexdigest()}
module=importlib.util.spec_from_file_location('claim_gate',A/'certify_claim.py');gate=importlib.util.module_from_spec(module);module.loader.exec_module(gate)
run=load(A/'lean_runs/CURRENT_MINIMAL_RUN.json')
certificate=load(run['formal_certificate']['path'])
formal=load(A/'FORMAL_CLAIM.json');cognition=load(A/'COGNITION_CLAIM.json')
cases=[]
def check(name,claim,cert,expected,bindings=None):
    result=gate.certify(claim,cert)
    assert result['status']==expected,(name,result)
    if bindings is not None:assert result['required_bindings']==bindings,(name,result)
    cases.append({'id':name,'result':result,'passed':True})
check('exact_written_claim',formal,certificate,'SCOPED_CERTIFIED')
check('interpreted_cognition_with_known_model_bindings',cognition,certificate,'NEEDS_BINDINGS',['BIND_INTERPRETATION_RELATION','BIND_INTERPRETATION_WITNESS'])
renamed=copy.deepcopy(formal);renamed['label']='A box of cabbages'
check('renaming_alone_changes_no_formal_verdict',renamed,certificate,'SCOPED_CERTIFIED')
unproved=copy.deepcopy(formal);unproved['formal_theorems'].append('uniquenessOfAllCognition')
check('uncertified_extra_statement',unproved,certificate,'NEEDS_BINDINGS',['BIND_CHECKED_STATEMENT:uniquenessOfAllCognition'])
stale=copy.deepcopy(certificate);stale['exported_solution']['sha256']='0'*64
check('changed_proof_export_invalidates_reuse',formal,stale,'NEEDS_BINDINGS',['BIND_CURRENT_EXPORTED_SOLUTION'])
placeholder=copy.deepcopy(cognition);placeholder['interpretation_relation']='a proposed relation requiring a verifier';placeholder['interpretation_witness']=bind(A/'CLAIM_SCHEMA.json')
check('a_present_document_does_not_discharge_interpretation',placeholder,certificate,'INTERPRETATION_REVIEW_REQUIRED')
result={'passed':True,'count':len(cases),'formal_certificate':run['formal_certificate'],'gate_source':bind(A/'certify_claim.py'),'cases':cases}
(A/'CLAIM_CONTROL_RESULTS.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'passed':True,'count':len(cases),'statuses':{x['id']:x['result']['status']for x in cases}}))

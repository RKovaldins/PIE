"""Attach an explicit claim boundary to the unmodified formal checker return."""
from pathlib import Path
import argparse
import hashlib
import json

def digest(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as stream:
        for chunk in iter(lambda:stream.read(4*1024*1024),b''):h.update(chunk)
    return h.hexdigest()

def load(path):return json.loads(Path(path).read_text(encoding='utf-8-sig'))

def bound(source):
    return isinstance(source,dict) and isinstance(source.get('path'),str) and isinstance(source.get('sha256'),str) and Path(source['path']).is_file() and digest(source['path'])==source['sha256']

def needs(missing,formal=None):
    return {'status':'NEEDS_BINDINGS','required_bindings':missing,'formal_check':formal,'scope':'Claim admission; successful formal checking is retained as a separate result.'}

def certify(claim,certificate):
    if not bound(claim.get('model_source')):return needs(['BIND_CURRENT_MODEL_SOURCE'])
    native=certificate.get('actual_comparator_return',{})
    if not bound(native.get('stdout_file')):return needs(['BIND_ACTUAL_CHECKER_RETURN'])
    for key in ['formal_definition','independent_challenge','solution','exported_challenge','exported_solution','config']:
        if not bound(certificate.get(key)):return needs(['BIND_CURRENT_'+key.upper()])
    raw=Path(native['stdout_file']['path']).read_text(encoding='utf-8-sig')
    try:verdict=json.loads(raw).get('judgement')
    except ValueError:
        config=load(certificate['config']['path'])
        kernels=[*config.get('external_kernels',{}),'Lean default']
        accepts=all(name+' kernel accepts the solution' in raw for name in kernels)
        verdict='accepted' if accepts and 'Your solution is okay!' in raw else 'unaccepted'
    formal={'status':verdict,'exit':native.get('exit'),'report':native['stdout_file'],'environment_difference':certificate.get('environment_difference')}
    if native.get('exit')!=0 or verdict!='accepted':
        return {'status':'FORMAL_REJECTED','formal_check':formal,'required_bindings':[]}
    config=load(certificate['config']['path'])
    required=claim.get('formal_theorems')
    if not isinstance(required,list) or not required:return needs(['BIND_REQUIRED_FORMAL_STATEMENTS'],formal)
    absent=sorted(set(required)-set(config['theorem_names']))
    if absent:return needs(['BIND_CHECKED_STATEMENT:'+x for x in absent],formal)
    kind=claim.get('scope_kind')
    if kind=='formal':
        if claim.get('target_definition')!=certificate['formal_definition']:
            return needs(['BIND_TARGET_TO_CHECKED_FORMAL_DEFINITION'],formal)
        return {'status':'SCOPED_CERTIFIED','claim_label':claim.get('label'),'scope_kind':'formal','scope':claim.get('scope'),'formal_theorems':required,'formal_check':formal,'boundary':'The accepted written statements under the supplied definitions and actual checking environment.'}
    if kind!='interpreted':return needs(['BIND_CLAIM_SCOPE_KIND'],formal)
    required_relations=['target_domain','identity_criterion','interpretation_relation','interpretation_witness','scope_of_equivalence']
    missing=['BIND_'+key.upper() for key in required_relations if not claim.get(key)]
    if missing:return needs(missing,formal)
    witness=claim['interpretation_witness']
    if not bound(witness):return needs(['BIND_CURRENT_INTERPRETATION_WITNESS'],formal)
    return {'status':'INTERPRETATION_REVIEW_REQUIRED','formal_check':formal,'interpretation_witness':witness,'scope':'The supplied witness requires the verifier appropriate to its declared relation; file presence does not discharge that relation.'}

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--claim',required=True)
    parser.add_argument('--formal-certificate',required=True)
    parser.add_argument('--output')
    args=parser.parse_args()
    result=certify(load(args.claim),load(args.formal_certificate))
    content=json.dumps(result,ensure_ascii=False,indent=2)+'\n'
    if args.output:Path(args.output).write_text(content,encoding='utf-8')
    print(content,end='')

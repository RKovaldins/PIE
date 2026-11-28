"""Read-only evidence and native-result check, optionally inspect compiled PDF."""
import hashlib,json,re
from pathlib import Path
import sympy as sp
HERE=Path(__file__).resolve().parent
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def matrix(v):return sp.Matrix([[sp.Rational(x) for x in row] for row in v])
def main():
    sources=read(HERE/'SOURCE_BINDINGS.json');checks={}
    for name,row in sources.items():
        checks['original_'+name]=sha(row['original']['path'])==row['original']['sha256']
        checks['snapshot_'+name]=sha(row['snapshot']['path'])==row['snapshot']['sha256']==row['original']['sha256']
    exact=read(HERE/'EXACT_CONTROLS.json');native=read(HERE/'NATIVE_CONTROL_RESULTS.json')
    checks.update(exact['checks'])
    for n,want in [('commutator',matrix(exact['H'])),('conjugate',matrix(exact['H_conjugate'])),('pure_gauge',sp.eye(3))]:
        out=native[n];checks[n+'_actual_composite']=matrix(out['composite'])==want
        checks[n+'_recoverable']=out['joint_rank']==3 and out['joint_recoverable'] is True
        checks[n+'_actual_inverse']=matrix(out['joint_recovery_map'])*want==sp.eye(3)
        actual=read(HERE/(n+'_RETURN.json'));w=actual['routed_action']['actual_consequence']['execution_witness']
        checks[n+'_current_witness']=sha(w['path'])==w['sha256']==sha(HERE/(n+'_WITNESS.json'))
        checks[n+'_bound_to_engine']=actual['engine_work_return']['status']=='BOUND_ACTUAL_RETURN'
    text=(HERE/'manuscript.tex').read_text(encoding='utf-8')
    citations=set(x.strip() for group in re.findall(r'\\cite\{([^}]+)\}',text) for x in group.split(','))
    entries=set(re.findall(r'\\bibitem\{([^}]+)\}',text));checks['bibliography_resolved']=citations<=entries
    checks['no_placeholder']=not any(t in text for t in ['TODO','Lorem ipsum','PLACEHOLDER'])
    case=read(HERE/'MANUSCRIPT_CASE.json')
    checks['four_claim_roles']={x['kind'] for x in case['claims']}=={'observation','formal_result','hypothesis','design_commitment'}
    checks['no_invented_ancestor']=read(HERE/'PILE_SPEC.json')['historical_parent_epoch']['pile_parent_source']=='discovery_parent_v3'
    if (HERE/'COMPILED.json').is_file():
        from pypdf import PdfReader
        built=read(HERE/'COMPILED.json');build=read(HERE/'BUILD.json')
        checks['native_pdf_compiled']=built['pdf_compiled'] is True
        checks['two_compiler_passes']=len(build['compiler']['runs'])==2 and all(r['returncode']==0 for r in build['compiler']['runs'])
        checks['pdf_current']=sha(HERE/'manuscript.pdf')==built['pdf_source']['sha256']
        checks['compile_not_promotion']=built['proof_closure']=='NOT_ASSESSED_BY_AUTHORING_ADAPTER'
        doc=PdfReader(HERE/'manuscript.pdf')
        pages=[p.extract_text() or '' for p in doc.pages]
        checks['substantial_manuscript']=len(doc.pages)>=12 and sum(len(t.split()) for t in pages)>4000
        checks['no_unresolved_reference']=not any('??' in t for t in pages)
        checks['no_blank_pages']=all(len(t.strip())>20 for t in pages)
        checkwords=['Local descriptive','Conjugate','Null recovery','Bibliography']
        checks['readable_text']=sum(len(t) for t in pages)>20000
        stats={'pages':len(doc.pages),'words':sum(len(t.split()) for t in pages)}
    else:stats={}
    report={'passed':all(checks.values()),'checks':checks,**stats}
    (HERE/'VERIFICATION.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'passed':report['passed'],'checks':len(checks),'failed':[k for k,v in checks.items() if not v],**stats}))
    return 0 if report['passed'] else 1
if __name__=='__main__':raise SystemExit(main())

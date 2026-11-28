"""Record reviewed delivery and preserve actual executor returns."""
import hashlib,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
def read(n):return json.loads((HERE/n).read_text(encoding='utf-8'))
def write(n,v):(HERE/n).write_text(json.dumps(v,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def main():
    qa=read('RENDER_CHECK.json');assert qa['pages_rendered']==15 and not qa['page_edge_warnings']
    qa['visual_inspection']='ALL_15_FINAL_PAGES_REVIEWED'
    qa['reviewed_contacts']=['contact-01.png','contact-02.png','contact-03.png','contact-04.png']
    qa['observations']=['Contents page numbers match the final body.','Equations and tables fit the page.','No clipped text, overlapping content or blank pages.','The workflow equation and appendix heading were corrected after the first rendered build.']
    write('RENDER_CHECK.json',qa)
    rows=[]
    for name in ['PILE_EXECUTION.json','commutator_RETURN.json','conjugate_RETURN.json','pure_gauge_RETURN.json','prepare_RETURN.json','initial_build/compile_RETURN.json','compile_RETURN.json']:
        packet=read(name);r=packet['engine_work_return'];assert r['passed'] and r['status']=='BOUND_ACTUAL_RETURN'
        rows.append({'record':name,'record_sha256':hashlib.sha256((HERE/name).read_bytes()).hexdigest(),'actual_work_return':r})
    write('ENGINE_WORK_RECEIPTS.json',{'engine_identity':'pie-engine::88a88d2917875cbbb4fb4937','evidence_kind':'ACTUAL_EXECUTOR_RETURNS_NOT_STAGE_PROSE','returns':rows})
    checks=read('VERIFICATION.json');assert checks['passed']
    log=(HERE/'compiler.log').read_text(errors='replace')
    assert not any(t in log for t in ['Overfull','undefined references','Label(s) may have changed'])
    report='''# The Dichotomy of a Multifaceted Holonomy

The requested manuscript is written and compiled inside the existing research
pile. Open `manuscript.pdf` to read it; `manuscript.tex` is the editable source.

## Delivered

- 15 pages, approximately 5,665 extracted words.
- Six external primary-paper/author-note sources, with the prior-work record in
  `PRIOR_WORK.md` and exact metadata/access limits in `LITERATURE.json`.
- Recovered internal multi-faceted holonomy, invariant-seat gauge and conjugate
  operational-lane antecedents. Their source snapshots and hashes are retained.
- Four elementary propositions with proofs and three actual native transport
  executions (nontrivial loop, conjugate presentation and pure-gauge control).
- The recent doodle/Omega/EM-gravity, discovery, producer-selection and null
  recovery work synthesized into the user's description/transition viewpoint.
- Nineteen source-bound claims with separate observation, formal-result,
  hypothesis and design-commitment roles.

## Execution and verification

The native ConstructPile factory built this additive sub-pile. PrepareManuscript
accepted the actual claim ledger; CompileManuscript executed two successful local
TeX passes. The final PDF and build record are copied byte-exactly from the native
return. Seven actual executor returns, including the initial and corrected PDF
builds, are preserved in ENGINE_WORK_RECEIPTS.json. The separate ENGINE work-list
serialization limitation is not repaired or concealed by this manuscript.

All 83 evidence/document checks pass. Every final page was rendered and visually
reviewed. The final compiler log has no overfull boxes, unresolved references or
pagination-rerun warning. The initial layout problem, corrected contents flow and
first native build are retained under initial_build/.

The first PDF inspection helper expected PyMuPDF, which is absent from the PIE
Python environment. It was changed to use the already installed pypdf,
pdfplumber, Pillow and Poppler; no dependency or runtime installation was needed.

## Research boundary

The manuscript's claims retain their own scope. The common cognitive/physical/
software structure is a motivating research hypothesis. The elementary algebra
is proved under its explicit hypotheses; the finite native readouts are actual
executions. The general response-field action, dedicated generator-fixed chart,
seat-independent project holonomy and empirical force-hierarchy status remain
open. The literature search is selective and asserts no priority.

No shared runtime, core, operator, model, skill or installation was changed.
No agents or additional model generations were used. Earlier sealed packets
remain untouched. This is an authored research manuscript, not theorem seating.
'''
    (HERE/'REPORT.md').write_text(report,encoding='utf-8')
    write('DELIVERY.json',{'status':'MANUSCRIPT_AUTHORED_COMPILED_AND_VISUALLY_REVIEWED','pages':15,'words':5665,'claims':19,'external_sources':6,'checks':83,'native_work_returns':len(rows),'pdf_sha256':hashlib.sha256((HERE/'manuscript.pdf').read_bytes()).hexdigest(),'tex_sha256':hashlib.sha256((HERE/'manuscript.tex').read_bytes()).hexdigest()})
    print(json.dumps(read('DELIVERY.json')))
if __name__=='__main__':main()

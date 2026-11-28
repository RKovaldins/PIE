"""Check reader dependencies, printed computation, and preserved parent bytes."""
from pathlib import Path
import hashlib, json, re
HERE=Path(__file__).resolve().parent
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def verify():
    t=(HERE/'manuscript.tex').read_text(encoding='utf-8')
    migration=json.loads((HERE/'REFERENCE_MIGRATION.json').read_text())
    parent=migration['parent']
    assert sha(Path(parent['path']))==parent['sha256'], 'Earlier manuscript changed'
    cites=set(k for group in re.findall(r'\\cite\{([^}]+)\}',t) for k in group.split(','))
    bibliography=set(re.findall(r'\\bibitem\{([^}]+)\}',t))
    labels=re.findall(r'\\label\{([^}]+)\}',t)
    refs=re.findall(r'\\(?:eqref|ref)\{([^}]+)\}',t)
    assert cites==bibliography,(cites,bibliography)
    assert len(labels)==len(set(labels)), 'Duplicate labels'
    assert set(refs)<=set(labels),set(refs)-set(labels)
    forbidden=[r'\b[A-Za-z]:[/\\](?:Users|Windows|Program|home|tmp)[/\\]',r'file://',r'\\(?:input|include|includegraphics)\b',
        r'Internal source ID',r'\\bibitem\{PIE',r'SOURCE\\_BINDINGS',r'MANUSCRIPT\\_CASE',
        r'prepare\\_sources\.py',r'run\\_native\.py',r'TODO',r'PLACEHOLDER']
    for pattern in forbidden: assert not re.search(pattern,t),pattern
    snippets=re.findall(r'\\begin\{verbatim\}[^\n]*\n(.*?)\\end\{verbatim\}',t,re.S)
    assert snippets
    for code in snippets:
        exec(compile(code,'printed_manuscript_control','exec'),{})
    pdf=HERE/'manuscript.pdf'
    record={'passed':True,'earlier_tex_unchanged':True,'printed_programs_executed':len(snippets),
        'public_bibliography_entries':len(bibliography),'local_reader_dependencies':0,
        'resolved_internal_references':len(refs),'tex_sha256':sha(HERE/'manuscript.tex')}
    if pdf.exists():
        build=json.loads((HERE/'BUILD.json').read_text())
        assert build['draft_source']['sha256']==record['tex_sha256'],'PDF build uses an earlier draft'
        compiled=json.loads((HERE/'COMPILED.json').read_text())
        assert compiled['pdf_source']['sha256']==sha(pdf),'PDF differs from compiled output'
        from pypdf import PdfReader
        reader=PdfReader(pdf)
        text='\n'.join(p.extract_text() or '' for p in reader.pages)
        assert not re.search(r'\b[A-Za-z]:[/\\](?:Users|Windows|Program|home|tmp)[/\\]|file://|Internal source ID',text)
        assert not re.search(r'\[\?\]|\(\?\?\)',text),'Unresolved compiled citation'
        for p in reader.pages:
            for ref in p.get('/Annots',[]):
                action=ref.get_object().get('/A',{})
                if action:
                    assert action.get('/S') not in ['/Launch','/GoToR']
                    if action.get('/S')=='/URI':
                        assert str(action.get('/URI','')).startswith('https://')
        record.update(pdf_pages=len(reader.pages),pdf_sha256=sha(pdf),local_pdf_links=0)
    (HERE/'VERIFICATION.json').write_text(json.dumps(record,indent=2)+'\n')
    print(json.dumps(record))
if __name__=='__main__': verify()

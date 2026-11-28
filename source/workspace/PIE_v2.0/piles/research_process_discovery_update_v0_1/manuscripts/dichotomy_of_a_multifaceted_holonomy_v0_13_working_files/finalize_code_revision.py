from pathlib import Path
import collections
import hashlib
import json
import re
import shutil
import subprocess
from pypdf import PdfReader
from PIL import Image, ImageDraw

A=Path(__file__).resolve().parent
M=A.parent
OLD=M/'dichotomy_of_a_multifaceted_holonomy_v0_12_working_files'
P=M/'dichotomy_of_a_multifaceted_holonomy_v0_13'
NATIVE=Path('C:/Users/Administrator/.codex/plugins/data/pie-host-runtime-personal/backend/manuscripts').resolve()
POP=Path('C:/Users/Administrator/.cache/codex-runtimes/codex-primary-runtime/dependencies/native/poppler/Library/bin/pdftoppm.exe')
def read(p):return json.loads(Path(p).read_text(encoding='utf-8-sig'))
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def bind(p):return {'path':str(p),'sha256':sha(p)}
def write(name,obj):(A/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

build=read(A/'NATIVE_COMPILATION.json')
assert build['passed'] and build['output']['pdf_compiled']
copy=A/'native_build';copy.mkdir(exist_ok=True)
for artifact in build['produced_artifacts']:
 p=Path(artifact['path']).resolve();assert p.is_relative_to(NATIVE)
 assert sha(p)==artifact['sha256'];shutil.copy2(p,copy/p.name)
pdf=P/'dichotomy_of_a_multifaceted_holonomy_v0_13.pdf'
shutil.copy2(copy/'paper.pdf',pdf)
assert sha(pdf)==build['output']['pdf_source']['sha256']
assert sha(copy/'paper.tex')==sha(A/'dichotomy_of_a_multifaceted_holonomy.tex')
log=(copy/'paper.log').read_text(encoding='utf-8',errors='replace')
serious=re.findall(r'Overfull \\[hv]box|Undefined control sequence|LaTeX Error|Missing character|(?:Reference|Citation) [^\n]*undefined',log)
assert not serious,serious
parent=(OLD/'dichotomy_of_a_multifaceted_holonomy.tex').read_text(encoding='utf-8')
draft=(A/'dichotomy_of_a_multifaceted_holonomy.tex').read_text(encoding='utf-8')
pattern=r'(?<!\\)\\\[.*?(?<!\\)\\\]|(?<!\\)\\\(.*?(?<!\\)\\\)|(?<!\\)\$.*?(?<!\\)\$'
mathparts=lambda s:collections.Counter(m.group() for m in re.finditer(pattern,s,re.S))
assert not mathparts(parent)-mathparts(draft)
assert re.findall(r'\\cite\{([^}]+)\}',parent)==re.findall(r'\\cite\{([^}]+)\}',draft)
assert read(A/'MANUSCRIPT_CASE.json')['claims']==read(OLD/'MANUSCRIPT_CASE.json')['claims']
assert sha(OLD/'dichotomy_of_a_multifaceted_holonomy.tex')=='dd41cb4d4dafb6f7f81e44777b2e77b4d97539be6d1a6313c506fe5b0318be70'
deps=read(OLD/'THEOREM_DEPENDENCIES.json');deps['manuscript']=bind(pdf)
for t in deps['theorems']:
 p=P/t['category']/t['name'];assert sha(p)==t['output']['sha256'];t['output']=bind(p)
write('THEOREM_DEPENDENCIES.json',deps)
assert len([p for p in P.rglob('*') if p.is_file()])==16

reader=PdfReader(pdf)
texts=[p.extract_text() for p in reader.pages]
codepages={}
for i,t in enumerate(texts,1):
 for number in re.findall(r'Code\s*(\d+)\s*:',t):codepages.setdefault(number,i)
assert len(codepages)==10,codepages
renderpages=set(codepages.values())
for number,page in codepages.items():
 if int(number) in [3,5,6,7,8,10] and page<len(texts):renderpages.add(page+1)
qa=A/'qa';qa.mkdir(exist_ok=True)
for number in sorted(renderpages):
 subprocess.run([str(POP),'-f',str(number),'-l',str(number),'-r','85','-singlefile','-png',str(pdf),str(qa/('page_'+str(number)))],check=True,capture_output=True)
ordered=sorted(renderpages)
for offset in range(0,len(ordered),4):
 group=ordered[offset:offset+4]
 sheet=Image.new('RGB',(1120,1640),'#cccccc');draw=ImageDraw.Draw(sheet)
 for j,number in enumerate(group):
  im=Image.open(qa/('page_'+str(number)+'.png')).convert('RGB');im.thumbnail((550,790))
  x=(j%2)*560;y=(j//2)*820;sheet.paste(im,(x,y+22));draw.text((x+5,y+4),'PDF page '+str(number),fill='black')
 sheet.save(qa/('contact_'+str(offset//4+1)+'.png'))
write('PDF_READOUT.json',{'pages':len(texts),'code_listings':codepages,'rendered_pages':ordered,'compiler_serious_flags':serious})
current={'manuscript_pdf':bind(pdf),'draft_source':bind(A/'dichotomy_of_a_multifaceted_holonomy.tex'),'case_source':bind(A/'MANUSCRIPT_CASE.json'),'model_inventory':bind(A/'MODEL_INVENTORY.json'),'claim_ledger':bind(A/'CLAIM_LEDGER.json'),'native_compilation':bind(A/'NATIVE_COMPILATION.json'),'native_preparation':bind(A/'NATIVE_PREPARATION.json'),'code_sources':bind(A/'CODE_SOURCE_BINDINGS.json'),'code_controls':bind(A/'CODE_CONTROLS.json'),'parent_authoring_record':bind(OLD/'CURRENT_AUTHORING.json')}
write('CURRENT_AUTHORING.json',current)
write('SOURCE_MANIFEST.json',{'schema':'holonomy-executable-research-revision-v0.13','source_bindings':[bind(p) for p in sorted(A.iterdir()) if p.is_file() and p.name not in ['SOURCE_MANIFEST.json','FINAL_RESULT.json']],'native_build':[bind(p) for p in sorted(copy.iterdir())],'manuscript_pdf':bind(pdf),'parent_manifest':bind(OLD/'SOURCE_MANIFEST.json'),'publication_package':'Not reconciled by this manuscript revision.'})
print(json.dumps({'pdf':bind(pdf),'pages':len(texts),'code_listings':codepages,'rendered_pages':ordered,'contacts':(len(ordered)+3)//4,'compiler_serious_flags':serious},ensure_ascii=False))

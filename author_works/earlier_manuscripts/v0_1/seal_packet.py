"""Create the same-pile completion manifest used by the parent update packet."""
import hashlib,json,os,shutil
from pathlib import Path
HERE=Path(__file__).resolve().parent
V2=HERE.parents[3]
def main():
    manifest=HERE/'MANIFEST.json'
    if manifest.exists():raise FileExistsError('Already sealed: '+str(manifest))
    sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
    shutil.copyfile(V2/'Fin/spec/manuscript/LICENSE.openresearch',HERE/'sources/LICENSE.openresearch')
    sources=json.loads((HERE/'SOURCE_BINDINGS.json').read_text(encoding='utf-8'))
    artifacts=[]
    for p in sorted(HERE.rglob('*')):
        if not p.is_file() or p==manifest or 'qa' in p.relative_to(HERE).parts:continue
        assert '__pycache__' not in p.parts
        artifacts.append({'path':p.relative_to(HERE).as_posix(),'sha256':sha(p)})
    parent=V2/'piles/research_process_discovery_update_v0_1/updates/manuscript_path_v0_1/MANIFEST.json'
    data={'schema':'pie-scoped-completion-manifest-v0.1','scope':'Requested research manuscript and selective holonomy/conjugacy prior-work recovery','artifacts':artifacts,'dependencies':[{'role':name,**row['original']} for name,row in sources.items()],'parents':[{'path':os.path.relpath(parent,HERE).replace(os.sep,'/'),'sha256':sha(parent)}],'excluded':'Rendered page/contact PNGs are reproducible QA products; RENDER_CHECK.json records their reviewed result.','core_promoted':False,'scientific_claims':'Roles and open relations retained in MANUSCRIPT_CASE.json; compilation is not theorem seating.'}
    with manifest.open('x',encoding='utf-8') as f:json.dump(data,f,indent=2);f.write('\n')
    for item in data['artifacts']+data['parents']:
        assert sha(HERE/item['path'])==item['sha256']
    for item in data['dependencies']:assert sha(item['path'])==item['sha256']
    print(json.dumps({'byte_bindings_current':True,'artifacts':len(artifacts),'dependencies':len(sources),'manifest_sha256':sha(manifest)}))
if __name__=='__main__':main()

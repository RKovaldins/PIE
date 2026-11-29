"""Add an evidence-preserving successor directory to the publication checkout."""
import hashlib
import gzip
import json
from pathlib import Path
import shutil
from finalize_coverage import HERE,ROOT,bind,load,save

def main():
    pub=ROOT/'publication/dichotomy_of_a_multifaceted_holonomy_v0_14'
    target=pub/'certification/successor'
    if target.exists():raise ValueError('Publication successor already exists; inspect before replacing it')
    target.mkdir()
    entries=[]
    binding=HERE/'THEOREM_12_REFERENCE_BINDING.json'
    if binding.exists():
        current=Path(load(binding)['current_theorem']['path'])
        local=HERE/'theorem_sources'/current.name
        local.parent.mkdir(exist_ok=True)
        shutil.copy2(current,local)
    for source in sorted(HERE.rglob('*')):
        if not source.is_file() or '__pycache__' in source.parts:continue
        if source.suffix in {'.olean','.ilean','.c'}:continue
        rel=source.relative_to(HERE)
        compressed=source.suffix=='.export'
        stored=Path(str(rel)+'.gz') if compressed else rel
        dest=target/stored
        dest.parent.mkdir(parents=True,exist_ok=True)
        if compressed:
            with source.open('rb') as original,dest.open('wb') as output:
                with gzip.GzipFile(filename='',fileobj=output,mode='wb',mtime=0) as zipped:
                    shutil.copyfileobj(original,zipped)
        else:shutil.copy2(source,dest)
        entries.append({'path':stored.as_posix(),'source_path':str(source),
                        'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
                        'bytes':source.stat().st_size,**({'encoding':'gzip','uncompressed_path':rel.as_posix()}if compressed else {})})
    save(target/'PUBLICATION_MANIFEST.json',{'schema':'successor-publication-content-map-v0.1',
        'files':entries,'historical_paths':'Retained as original evidence locators; replay binds checkout-relative roots.',
        'parent':'../whole_manuscript','original_experiment_rewritten':False})
    save(target/'RELOCATION.json',{'schema':'successor-evidence-relocation-v0.1',
       'sources':{e['source_path']:{'path':e['path'],'sha256':e['source_sha256']}for e in entries},
       'root_relations':[{'original':str(HERE),'published':'.'},
          {'original':str(HERE.parent/'whole_manuscript_frozen_certification_v0_1'),'published':'../whole_manuscript'},
          {'original':str(pub),'published':'../..'},
          {'original':str(ROOT),'published':'../../source/workspace'}]})
    # This is a new entry point; existing frozen replay commands are preserved.
    shutil.copy2(HERE/'portable_reproduce.py',pub/'reproduce/successor.py')
    print(json.dumps({'published_directory':str(target),'files':len(entries),
                      'bytes':sum(e['bytes']for e in entries)}))

if __name__=='__main__':main()

"""Publish additional successor evidence without changing the frozen experiment."""
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import sys

HERE=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(HERE))
from finalize_coverage import ROOT,load,save

def digest(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def references(value):
    if isinstance(value,dict):
        if isinstance(value.get('path'),str) and isinstance(value.get('sha256'),str):yield value
        for v in value.values():yield from references(v)
    elif isinstance(value,list):
        for v in value:yield from references(v)

def main():
    pub=(ROOT/'publication/dichotomy_of_a_multifaceted_holonomy_v0_14').resolve()
    target=(pub/'certification/successor').resolve()
    assert target.is_relative_to(pub) and target.is_dir()
    assert load(HERE/'RESULT.json')['verdict']=='NEEDS_BINDINGS'
    assert load(HERE/'BINDING_LEDGER.json')['open_obligation_count']==1
    assert load(HERE/'FINAL_PARENT_PRESERVATION.json')['mismatches']==[]
    # Retain the new native trial and its directly bound external implementations.
    origins=[]
    for ref in references(load(HERE/'VERIFICATION_RESULT.json')):
        source=Path(ref['path'])
        if source.is_relative_to(HERE) or source.is_relative_to(pub):continue
        if not source.is_file() or digest(source)!=ref['sha256']:
            raise ValueError('Native evidence is missing or changed: '+str(source))
        dest=HERE/'final_bindings_v0_1/source_dependencies/native'/source.relative_to(ROOT)
        dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(source,dest)
        origins.append({'source':ref,'copy':dest.relative_to(HERE).as_posix()})
    save(HERE/'final_bindings_v0_1/NATIVE_SOURCE_COPIES.json',{'files':origins})
    old={e['path']:e for e in load(target/'PUBLICATION_MANIFEST.json')['files']}
    entries=[];copied=0;unchanged=0
    for source in sorted(HERE.rglob('*')):
        if not source.is_file() or '__pycache__' in source.parts:continue
        if source.suffix in {'.olean','.ilean','.c'}:continue
        rel=source.relative_to(HERE)
        if rel.as_posix() in {'PUBLICATION_RESULT.json','PUBLICATION_MANIFEST.json','RELOCATION.json'}:continue
        compressed=source.suffix=='.export'
        stored=Path(str(rel)+'.gz') if compressed else rel
        dest=target/stored
        source_hash=digest(source)
        previous=old.get(stored.as_posix())
        if previous and previous['source_sha256']==source_hash and dest.is_file():
            unchanged+=1
        else:
            dest.parent.mkdir(parents=True,exist_ok=True)
            if compressed:
                with source.open('rb') as original,dest.open('wb') as output:
                    with gzip.GzipFile(filename='',fileobj=output,mode='wb',mtime=0) as zipped:
                        shutil.copyfileobj(original,zipped)
            else:shutil.copy2(source,dest)
            copied+=1
        entries.append({'path':stored.as_posix(),'source_path':str(source),
            'source_sha256':source_hash,'bytes':source.stat().st_size,
            **({'encoding':'gzip','uncompressed_path':rel.as_posix()}if compressed else {})})
    sources={e['source_path']:{'path':e['path'],'sha256':e['source_sha256']} for e in entries}
    # Historical references can point to an identical source copy within this package.
    by_hash={e['source_sha256']:e['path']for e in reversed(entries)}
    for source in HERE.rglob('*.json'):
        try:value=load(source)
        except (UnicodeError,json.JSONDecodeError):continue
        for ref in references(value):
            if ref['sha256'] in by_hash:
                sources.setdefault(ref['path'],{'path':by_hash[ref['sha256']],'sha256':ref['sha256']})
    save(target/'PUBLICATION_MANIFEST.json',{'schema':'successor-publication-content-map-v0.2',
        'files':entries,'historical_paths':'Original evidence locators; current replay uses checkout-relative roots.',
        'parent':'../whole_manuscript','original_experiment_rewritten':False})
    save(target/'RELOCATION.json',{'schema':'successor-evidence-relocation-v0.2',
        'sources':sources,'root_relations':[{'original':str(HERE),'published':'.'},
          {'original':str(HERE.parent/'whole_manuscript_frozen_certification_v0_1'),'published':'../whole_manuscript'},
          {'original':str(pub),'published':'../..'},
          {'original':str(ROOT),'published':'../../source/workspace'}]})
    shutil.copy2(HERE/'portable_reproduce.py',pub/'reproduce/successor.py')
    print(json.dumps({'files':len(entries),'copied_or_updated':copied,'unchanged':unchanged,
                      'source_bytes':sum(e['bytes']for e in entries),'verdict':'NEEDS_BINDINGS'}))

if __name__=='__main__':main()

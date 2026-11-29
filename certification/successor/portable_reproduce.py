"""Rebuild/check the published successor with explicitly bound local tools.

Run this from a fresh publication checkout. Original absolute locators remain
inside historical evidence; current execution uses only this checkout and the
supplied Lean/Mathlib paths. New outputs never overwrite the frozen experiment.
"""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command',choices=['formal','trials','adversarial','ancestral','hashes'])
    p.add_argument('--publication-root',type=Path)
    p.add_argument('--lean-bin',type=Path)
    p.add_argument('--mathlib-root',type=Path)
    p.add_argument('--output',type=Path)
    args=p.parse_args()
    here=Path(__file__).resolve().parent
    pub=(args.publication_root or here.parent).resolve()
    if not (pub/'certification/initial').is_dir():raise ValueError('Select the publication checkout root')
    source=pub/'certification/successor'
    out=(args.output or pub/'reproduction_runs'/('successor_'+time.strftime('%Y%m%dT%H%M%S'))).resolve()
    if out.exists():raise ValueError('Use a fresh output directory')
    out.mkdir(parents=True)
    # Copy runnable source; historical outputs stay untouched in the publication.
    for path in source.iterdir():
        if path.suffix=='.py':shutil.copy2(path,out/path.name)
    shutil.copytree(source/'formal',out/'formal',ignore=shutil.ignore_patterns('*.olean','*.ilean','*.c'))
    shutil.copy2(source/'KERNEL_TARGETS.json',out/'KERNEL_TARGETS.json')
    shutil.copy2(source/'SUCCESSOR_TARGETS.json',out/'SUCCESSOR_TARGETS.json')
    target_manifest=json.loads((out/'SUCCESSOR_TARGETS.json').read_text())
    target_manifest['statement']['path']=str(out/'formal/SuccessorTarget.lean')
    (out/'SUCCESSOR_TARGETS.json').write_text(json.dumps(target_manifest,indent=2)+'\n')
    if (source/'BINDING_TARGETS.json').exists():
        current=json.loads((source/'BINDING_TARGETS.json').read_text())
        current['statement']['path']=str(out/'formal/BindingTarget.lean')
        (out/'BINDING_TARGETS.json').write_text(json.dumps(current,indent=2)+'\n')
    if (source/'COMPOSITION_TARGETS.json').exists():
        current=json.loads((source/'COMPOSITION_TARGETS.json').read_text())
        current['statement']['path']=str(out/'formal/LawExecution.lean')
        (out/'COMPOSITION_TARGETS.json').write_text(json.dumps(current,indent=2)+'\n')
    if (source/'FINAL_TARGETS.json').exists():
        current=json.loads((source/'FINAL_TARGETS.json').read_text())
        current['statement']['path']=str(out/'formal/FinalTarget.lean')
        (out/'FINAL_TARGETS.json').write_text(json.dumps(current,indent=2)+'\n')
    env=os.environ.copy()
    env['PIE_PUBLICATION_ROOT']=str(pub)
    env['PIE_ORIGINAL_CERT_ROOT']=str(pub/'certification/initial')
    env['PYTHONPATH']=str(pub/'reproduce/vendor')+os.pathsep+env.get('PYTHONPATH','')
    def run(argv):subprocess.run(list(map(str,argv)),cwd=out,env=env,check=True)
    if args.command=='formal':
        if not args.lean_bin or not args.mathlib_root:p.error('formal requires --lean-bin and --mathlib-root')
        run([sys.executable,'rebuild_sources.py','--lean-bin',args.lean_bin,'--mathlib-root',args.mathlib_root])
        run([sys.executable,'run_original_checker.py'])
        if (out/'FINAL_TARGETS.json').exists():run([sys.executable,'run_final_checker.py'])
        else:
            run([sys.executable,'run_successor_checker.py'])
            if (out/'BINDING_TARGETS.json').exists():run([sys.executable,'run_binding_checker.py'])
            if (out/'COMPOSITION_TARGETS.json').exists():run([sys.executable,'run_composition_checker.py'])
    elif args.command=='trials':run([sys.executable,'replay_operational.py'])
    elif args.command=='adversarial':run([sys.executable,'adversarial_trials.py'])
    elif args.command=='ancestral':
        evidence=source/'final_bindings_v0_1'
        env['PIE_SOURCE_ROOT']=str(evidence/'source_dependencies/T4')
        env['PIE_BINDING_OUTPUT']=str(out/'ancestral')
        run([sys.executable,evidence/'ancestral_evidence.py'])
    else:
        import hashlib,gzip
        manifest=json.loads((source/'PUBLICATION_MANIFEST.json').read_text())
        failed=[]
        for member in manifest['files']:
            path=source/member['path']
            data=gzip.decompress(path.read_bytes())if member.get('encoding')=='gzip'else path.read_bytes()
            if hashlib.sha256(data).hexdigest()!=member['source_sha256']:failed.append(member['path'])
        print(json.dumps({'checked':len(manifest['files']),'mismatches':failed}))
        if failed:raise SystemExit(1)
    print('New outputs:',out)

if __name__=='__main__':main()

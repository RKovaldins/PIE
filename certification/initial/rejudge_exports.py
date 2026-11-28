from pathlib import Path
import hashlib,json,os,subprocess,time,sys
sys.stdout.reconfigure(encoding='utf-8')
A=Path(__file__).resolve().parent
R=A/'lean_runs'
parent=Path(json.loads((R/'CURRENT_RUN.json').read_text())['run_directory'])
cert=json.loads((parent/'FORMAL_CERTIFICATION.json').read_text())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def bind(p):return {'path':str(p),'sha256':sha(p)}
for key in ['formal_definition','independent_challenge','solution','exported_challenge','exported_solution']:
    assert sha(cert[key]['path'])==cert[key]['sha256'],key
run=R/('rejudge_%03d'%(len(list(R.glob('rejudge_*')))+1));run.mkdir()
config=json.loads(Path(cert['config']['path']).read_text())
original=json.loads((A/'verification_sources/rh_comparator.json').read_text())
config['external_kernels']={name:[(A/'_tooling/lean-4.36.0-windows/bin'/(argv[0]+'.exe')).as_posix(),*argv[1:]] for name,argv in original['external_kernels'].items()}
cfg=run/'comparator.json';cfg.write_text(json.dumps(config,indent=2)+'\n')
bin=A/'_tooling/lean-4.36.0-windows/bin'
env=os.environ.copy();env['PATH']=str(A/'_tooling/compat')+os.pathsep+str(bin)+os.pathsep+'C:/Program Files/Git/usr/bin'+os.pathsep+env.get('PATH','')
args=[str(bin/'lake.exe'),'comparator','--config',str(cfg),'--challenge-from-export',cert['exported_challenge']['path'],'--solution-from-export',cert['exported_solution']['path'],'--inadvisably-no-sandbox','--json']
(run/'COMMAND.json').write_text(json.dumps({'argv':args,'parent_certificate':bind(parent/'FORMAL_CERTIFICATION.json')},indent=2)+'\n')
print('JUDGING_UNCHANGED_EXPORTS',str(run),flush=True)
start=time.monotonic()
with (run/'comparator.stdout').open('wb') as out,(run/'comparator.stderr').open('wb') as err:
    p=subprocess.run(args,cwd=run,env=env,stdout=out,stderr=err,timeout=600)
cert['config']=bind(cfg)
cert['actual_comparator_return']={'label':'comparator_native_exports','argv':args,'cwd':str(run),'exit':p.returncode,'elapsed_s':round(time.monotonic()-start,3),'stdout_file':bind(run/'comparator.stdout'),'stderr_file':bind(run/'comparator.stderr')}
cert['parent_formal_certificate']=bind(parent/'FORMAL_CERTIFICATION.json')
cert['windows_command_binding']='Original external kernel commands with the native .exe suffix; kernel binary bytes are unchanged.'
(run/'FORMAL_CERTIFICATION.json').write_text(json.dumps(cert,indent=2)+'\n')
(R/'CURRENT_RUN.json').write_text(json.dumps({'run_directory':str(run),'formal_certificate':bind(run/'FORMAL_CERTIFICATION.json')},indent=2)+'\n')
print('RETURN',p.returncode,cert['actual_comparator_return']['elapsed_s'],flush=True)

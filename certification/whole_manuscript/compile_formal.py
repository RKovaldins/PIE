"""Compile proof translations; preserve each compiler return without altering claims."""
import hashlib,json,os,subprocess,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
FORMAL=HERE/'formal'
MATHLIB=ROOT/'.formal/mathlib-v4.36.0'
BIN=ROOT/'PIE_v2.0/piles/cognition_claim_certification_v0_1/_tooling/lean-4.36.0-windows/bin'

def main():
 sys.stdout.reconfigure(encoding='utf-8')
 env=os.environ.copy();env['PATH']=str(BIN)+os.pathsep+'C:/Program Files/Git/usr/bin'+os.pathsep+env.get('PATH','')
 env['MATHLIB_CACHE_DIR']=str(ROOT/'.formal/mathlib-cache')
 query=subprocess.run([str(BIN/'lake.exe'),'env','printenv','LEAN_PATH'],cwd=MATHLIB,env=env,capture_output=True,text=True,encoding='utf-8',timeout=60)
 if query.returncode:print(query.stderr);raise SystemExit(query.returncode)
 env['LEAN_PATH']=str(FORMAL)+os.pathsep+query.stdout.strip()
 (HERE/'LEAN_ENVIRONMENT.json').write_text(json.dumps({'LEAN_PATH':env['LEAN_PATH'],'compiler':str(BIN/'lean.exe'),'mathlib_revision':'fc4f59e577feb1a4956671bc04ac18aaaf8cd842'},indent=2)+'\n')
 logs=HERE/'compiler_runs';logs.mkdir(exist_ok=True)
 run=logs/('attempt_%03d'%(len(list(logs.glob('attempt_*')))+1));run.mkdir()
 events=[]
 modules=sys.argv[1:] or ['ClaimDefs','Proved']
 for module in modules:
  args=[str(BIN/'lean.exe'),'-o',str(FORMAL/(module+'.olean')),str(FORMAL/(module+'.lean'))]
  start=time.monotonic()
  p=subprocess.run(args,cwd=FORMAL,env=env,capture_output=True,text=True,encoding='utf-8',timeout=300)
  (run/(module+'.stdout')).write_text(p.stdout,encoding='utf-8');(run/(module+'.stderr')).write_text(p.stderr,encoding='utf-8')
  events.append({'module':module,'argv':args,'exit':p.returncode,'elapsed_s':time.monotonic()-start,'source_sha256':hashlib.sha256((FORMAL/(module+'.lean')).read_bytes()).hexdigest()})
  (run/'JOURNAL.json').write_text(json.dumps(events,indent=2)+'\n')
  print('MODULE',module,'EXIT',p.returncode,flush=True)
  print(p.stdout[-16000:],flush=True)
  if p.returncode:raise SystemExit(p.returncode)

if __name__=='__main__':main()

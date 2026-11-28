"""Rebuild preserved Lean translations; keep the recorded proof hole unaltered."""
import argparse,hashlib,json,os,re,shutil,subprocess,sys,time
from pathlib import Path
PUB=Path(__file__).resolve().parents[1]
SOURCE=PUB/'certification/whole_manuscript/formal'
def write(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def main():
 sys.stdout.reconfigure(encoding='utf-8');p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--lean-bin',required=True);p.add_argument('--mathlib-root',required=True);a=p.parse_args()
 binary=Path(a.lean_bin).resolve();mathlib=Path(a.mathlib_root).resolve()
 run=PUB/'reproduction_runs'/(time.strftime('%Y%m%dT%H%M%S')+'_source_rebuild_'+str(os.getpid()))
 run.mkdir(parents=True);formal=run/'formal';formal.mkdir()
 env=os.environ.copy();env['PATH']=str(binary)+os.pathsep+env.get('PATH','')
 q=subprocess.run([str(binary/'lake.exe'),'env','printenv','LEAN_PATH'],cwd=mathlib,env=env,capture_output=True,text=True,encoding='utf-8',check=True)
 env['LEAN_PATH']=str(formal)+os.pathsep+q.stdout.strip()
 modules={f.stem:f for f in SOURCE.glob('*.lean')};order=[];pending=set(modules)
 while pending:
  ready=[n for n in sorted(pending) if not (set(re.findall(r'^import\s+(\w+)',modules[n].read_text(encoding='utf-8'),re.M))&pending)]
  if not ready:raise ValueError('cyclic local imports')
  order.extend(ready);pending.difference_update(ready)
 events=[]
 def execute(label,argv,output=None):
  out=output or run/(label+'.stdout');err=run/(label+'.stderr')
  with out.open('wb')as o,err.open('wb')as e:
   proc=subprocess.run(list(map(str,argv)),cwd=formal,env=env,stdout=o,stderr=e,timeout=1800)
  events.append({'label':label,'argv':list(map(str,argv)),'exit':proc.returncode})
  write(run/'JOURNAL.json',events);print(label,proc.returncode,flush=True)
  return proc.returncode
 for n in order:
  shutil.copyfile(modules[n],formal/(n+'.lean'))
  if execute(n,[binary/'lean.exe','-o',formal/(n+'.olean'),formal/(n+'.lean')]):raise SystemExit(1)
 prior=json.loads((PUB/'certification/initial/verification_sources/rh_comparator.json').read_text())
 text=(PUB/'dependencies/lean/comparator_source/Check.lean').read_text(encoding='utf-8')
 section=text[text.index('def primitiveTargets'):text.index('def verifyMatch')]
 core=re.findall(r'``([A-Za-z_][A-Za-z0-9_.]*)','\n'.join(l.split('--',1)[0]for l in section.splitlines()))
 results=[]
 for name,target,expected in [('completed_face','FrozenManuscript.completedFormalFace',True),('declared','FrozenManuscript.declaredMathematicalBody',False)]:
  targets=list(dict.fromkeys([target]+prior['permitted_axioms']+core))
  ce=run/(name+'_challenge.export');se=run/(name+'_solution.export')
  for label,module,out in [('challenge','WholeChallenge',ce),('solution','WholeMain',se)]:
   if execute(name+'_'+label,[binary/'leanexport.exe',module,'--',*targets],out):raise SystemExit(1)
  cfg={**prior,'challenge_module':'WholeChallenge','solution_module':'WholeMain','theorem_names':[target],
    'external_kernels':{key:[(binary/(Path(value[0]).name if Path(value[0]).suffix else Path(value[0]).name+'.exe')).as_posix(),*value[1:]]for key,value in prior['external_kernels'].items()}}
  config=run/(name+'_comparator.json');write(config,cfg)
  rc=execute(name+'_comparator',[binary/'lake.exe','comparator','--config',config,'--challenge-from-export',ce,'--solution-from-export',se,'--inadvisably-no-sandbox'])
  text=(run/(name+'_comparator.stdout')).read_text(encoding='utf-8')+(run/(name+'_comparator.stderr')).read_text(encoding='utf-8')
  matches=rc==0 if expected else rc!=0 and 'sorryAx' in text
  results.append({'target':target,'exit':rc,'matches_historical_verdict':matches})
 write(run/'RESULTS.json',results);print(run)
 if not all(r['matches_historical_verdict']for r in results):raise SystemExit(1)
if __name__=='__main__':main()

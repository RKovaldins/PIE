"""Run the original Comparator on the declared and discharged formal targets.

No new axiom whitelist, interpretation gate or forced negative return is added.
This successor discharges the original declared mathematical target; the frozen parent retains its historical proof hole.
"""
import hashlib,json,os,re,subprocess,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PARENT=Path(os.environ.get('PIE_ORIGINAL_CERT_ROOT',str(ROOT/'PIE_v2.0/piles/cognition_claim_certification_v0_1')))
BIN=Path(json.loads((HERE/'LEAN_ENVIRONMENT.json').read_text())['compiler']).parent

def bind(p):return {'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
def save(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def main():
 sys.stdout.reconfigure(encoding='utf-8')
 env=os.environ.copy();env['PATH']=str(BIN)+os.pathsep+'C:/Program Files/Git/usr/bin'+os.pathsep+env.get('PATH','')
 env['LEAN_PATH']=json.loads((HERE/'LEAN_ENVIRONMENT.json').read_text())['LEAN_PATH']
 prior=json.loads((PARENT/'verification_sources/rh_comparator.json').read_text())
 source=BIN.parent/'src/lean/lake/Lake/CLI/Check.lean'
 text=source.read_text(encoding='utf-8');section=text[text.index('def primitiveTargets'):text.index('def verifyMatch')]
 core=re.findall(r'``([A-Za-z_][A-Za-z0-9_.]*)','\n'.join(line.split('--',1)[0] for line in section.splitlines()))
 runs=HERE/'original_checker_runs';runs.mkdir(exist_ok=True)
 run=runs/('run_%03d'%(len(list(runs.glob('run_*')))+1));run.mkdir()
 events=[];results={}
 def execute(label,args,output=None):
  out=output or run/(label+'.stdout');err=run/(label+'.stderr');start=time.monotonic()
  with out.open('wb') as o,err.open('wb') as e:
   p=subprocess.run(list(map(str,args)),cwd=HERE/'formal',env=env,stdout=o,stderr=e,timeout=900)
  event={'label':label,'argv':list(map(str,args)),'exit':p.returncode,'elapsed_s':time.monotonic()-start,'stdout':bind(out),'stderr':bind(err)}
  events.append(event);save(run/'JOURNAL.json',events);print('RETURN',label,p.returncode,flush=True)
  return event
 for name,target in [('declared','FrozenManuscript.declaredMathematicalBody'),('completed_face','FrozenManuscript.completedFormalFace')]:
  names=list(dict.fromkeys([target]+prior['permitted_axioms']+core))
  ce=run/(name+'_challenge.export');se=run/(name+'_solution.export')
  for label,module,out in [(name+'_export_challenge','WholeChallenge',ce),(name+'_export_solution','WholeMain',se)]:
   event=execute(label,[BIN/'leanexport.exe',module,'--',*names],out)
   if event['exit']!=0:
    print(Path(event['stderr']['path']).read_text(encoding='utf-8')[-5000:]);raise SystemExit(event['exit'])
  config={**prior,'challenge_module':'WholeChallenge','solution_module':'WholeMain','theorem_names':[target],
          'external_kernels':{key:[(BIN/(value[0]+'.exe')).as_posix(),*value[1:]] for key,value in prior['external_kernels'].items()}}
  cfg=run/(name+'_comparator.json');save(cfg,config)
  check=execute(name+'_comparator',[BIN/'lake.exe','comparator','--config',cfg,
        '--challenge-from-export',ce,'--solution-from-export',se,'--inadvisably-no-sandbox'])
  out=Path(check['stdout']['path']).read_text(encoding='utf-8');err=Path(check['stderr']['path']).read_text(encoding='utf-8')
  results[name]={'target':target,'accepted':check['exit']==0 and 'Your solution is okay!' in out,
    'actual_return':check,'challenge_export':bind(ce),'solution_export':bind(se),'config':bind(cfg),
    'kernel_acceptance_lines':[line for line in out.splitlines() if 'accepts the solution' in line],
    'diagnostic':(out+'\n'+err)[-8000:]}
  save(run/'RESULTS.json',results)
 save(HERE/'ORIGINAL_CHECKER_RESULT.json',{'schema':'frozen-whole-target-original-comparator-v0.1',
  'original_config':bind(PARENT/'verification_sources/rh_comparator.json'),'target_manifest':bind(HERE/'KERNEL_TARGETS.json'),
  'source_modules':[bind(p) for p in sorted((HERE/'formal').glob('*.lean'))],
  'results':results,'journal':bind(run/'JOURNAL.json'),
  'full_manuscript_semantic_coverage':'See CLAIM_COVERAGE.json. The mathematical challenge is not silently substituted for the entire manuscript.',
  'environment_difference':'Native Windows uses original no-sandbox option on these own inert exports; original Linux source-build isolation is not reproduced.'})
 print(json.dumps({k:{'accepted':v['accepted'],'exit':v['actual_return']['exit'],'kernels':v['kernel_acceptance_lines'],'diagnostic':v['diagnostic'][-1500:]} for k,v in results.items()}))

if __name__=='__main__':main()

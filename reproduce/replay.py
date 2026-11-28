"""Portable replay of the preserved certification experiment.

Original candidate, trial predicates and checker implementation remain unchanged.
This entry point relocates inputs and writes fresh execution evidence.
"""
import argparse,copy,hashlib,importlib.util,json,os,shutil,subprocess,sys,time
from pathlib import Path

PUB=Path(__file__).resolve().parents[1]
WORKSPACE=PUB/'source/workspace'
EXPERIMENT=PUB/'certification/initial'
WHOLE=PUB/'certification/whole_manuscript'
if (PUB/'reproduce/vendor').is_dir():sys.path.insert(0,str(PUB/'reproduce/vendor'))

def sha(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  for b in iter(lambda:f.read(4*1024*1024),b''):h.update(b)
 return h.hexdigest()

def bind(p):return {'path':str(Path(p).resolve()),'sha256':sha(p)}
def read(p):return json.loads(Path(p).read_text(encoding='utf-8'))
def write(p,v):
 p=Path(p);p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def new_run(kind):
 parent=PUB/'reproduction_runs';parent.mkdir(exist_ok=True)
 p=parent/(time.strftime('%Y%m%dT%H%M%S')+'_'+kind+'_'+str(os.getpid()))
 p.mkdir();return p

def hashes():
 data=read(PUB/'manifests/CONTENTS.json');bad=[]
 for row in data['files']:
  p=PUB/row['path']
  if not p.is_file() or sha(p)!=row['sha256']:bad.append(row['path'])
 print(json.dumps({'files_checked':len(data['files']),'mismatches':bad}))
 if bad:raise SystemExit(1)

def load(path,name):
 spec=importlib.util.spec_from_file_location(name,path)
 m=importlib.util.module_from_spec(spec);sys.modules[name]=m;spec.loader.exec_module(m)
 return m

def trials():
 run=new_run('trials')
 os.environ['PYTHONDONTWRITEBYTECODE']='1';sys.dont_write_bytecode=True
 # All contestant code is imported from the packaged source closure.
 col=WORKSPACE/'PIE_v2.0/piles/cognition_claim_certification_v0_1/colosseum'
 original=load(col/'run_trials.py','original_trial_runner')
 if original.ROOT.resolve()!=WORKSPACE.resolve():raise ValueError('runner escaped packaged workspace')
 model=read(EXPERIMENT/'MODEL.json')
 source_map=read(PUB/'manifests/SOURCE_MAP.json')['sources']
 old=model['executable_instance']['program']['path'];entry=source_map[old]
 model['executable_instance']['program']['path']=str(PUB/entry['path'])
 if sha(PUB/entry['path'])!=model['executable_instance']['program']['sha256']:
  raise ValueError('candidate source changed')
 field=read(EXPERIMENT/'colosseum/TRIAL_FIELD.json')
 auth=read(EXPERIMENT/'colosseum/AUTHORITY.json')
 auth['specification_sources']=[{**bind(EXPERIMENT/'colosseum/TRIAL_FIELD.json'),'source_id':'trial-field'}]
 runner=original.Trials(run,model,field)
 sys.path.insert(0,str(WORKSPACE/'PIE_v2.0/Fin'))
 from pie_runtime import verification_path as verify
 # Route runtime receipts into this replay's output directory.
 os.environ['PLUGIN_DATA']=str(run/'runtime_receipts')
 summaries=[]
 for mode in ['frozen','vacuous','reconstructing']:
  measurements={case['id']:runner.evaluate(mode,case) for case in field['cases']}
  events=[e for e in runner.events if e['mode']==mode]
  if any(e['exit']!=0 for e in events):
   write(run/'INVALID_EXECUTION.json',events)
   raise RuntimeError('apparatus error: no trial verdict may be assigned')
  journal=run/(mode+'_EXECUTOR_JOURNAL.json');write(journal,events)
  measured=run/(mode+'_MEASUREMENTS.json')
  write(measured,{'mode':mode,'worker':bind(col/'candidate_worker.py'),
   'runner':bind(col/'run_trials.py'),'original_program':model['executable_instance']['program'],
   'measurements':measurements,'executor_journal':bind(journal)})
  ids=[case['id'] for case in field['cases']]
  request={'authority':copy.deepcopy(auth),'contestant':{
   'identity':'portable-frozen-experiment::'+mode,
   'source_bindings':[{**bind(measured),'source_id':'actual-execution'}],
   'translation':{'mode':'operation','query':'ColosseumTrial'},
   'faces':[{'id':mode+'::'+i,'source_id':'actual-execution','source_face':i,
     'data_pointer':'/measurements/'+i}for i in ids]},
   'parameters_source':bind(EXPERIMENT/'colosseum/ACTION_PARAMETERS.json'),
   'claim_scope':ids,'claim_target':{'kind':'artifact','source':bind(measured)},
   'certification_dependencies':{}}
  write(run/(mode+'_VERIFY_INPUT.json'),request)
  for n,operation in enumerate([verify.verification_bind,verify.verification_admit,
                               verify.verification_trial,verify.verification_compare]):
   request=operation(request,root=WORKSPACE,runtime_python=sys.executable)
   write(run/(mode+'_'+str(n)+'_'+request['port']+'.json'),request)
  rows=request['trial']['comparison_scratchpad']
  passed=sum(r['classification']=='MATCHED_AND_WITNESSED' for r in rows)
  summary={'mode':mode,'passed':passed,'total':len(rows),
   'laws_passed':sum(r['passed'] for r in request['trial']['stages']['law_trial']),
   'laws_total':len(request['trial']['stages']['law_trial']),
   'executor_errors':0,'predicate_verdict':request['certificate']['predicate_verdict'],
   'certificate_verdict':request['certificate']['verdict'],
   'hessian_verdict':request['hessian'].get('verdict')}
  summaries.append(summary);write(run/'SUMMARY.json',summaries)
  print(json.dumps(summary),flush=True)
 expected={'frozen':3,'vacuous':0,'reconstructing':8}
 matches=all(r['passed']==expected[r['mode']] for r in summaries)
 write(run/'REPLAY_RESULT.json',{'matches_historical_trial_counts':matches,
   'candidate_repairs':False,'summaries':summaries,'worker_calls':len(runner.events),
   'source_root':str(WORKSPACE),'trial_field':bind(EXPERIMENT/'colosseum/TRIAL_FIELD.json')})
 print('OUTPUT',run)
 if not matches:raise SystemExit(1)

def formal(lean_bin,git_bin=None):
 binary=Path(lean_bin).resolve();run=new_run('formal')
 env=os.environ.copy();env['PATH']=str(binary)+os.pathsep+(str(git_bin)+os.pathsep if git_bin else '')+env.get('PATH','')
 version=subprocess.run([str(binary/'lean.exe'),'--version'],capture_output=True,text=True,env=env,check=True)
 if '4.36.0' not in version.stdout:raise ValueError('Lean 4.36.0 required')
 definitions=[
  ('continuation',EXPERIMENT/'lean_runs/minimal_001',None,True),
  ('singleton',EXPERIMENT/'colosseum/vacuous_formal',None,True),
  ('discharged_30',WHOLE/'original_checker_runs/run_001','completed_face',True),
  ('declared_31',WHOLE/'original_checker_runs/run_001','declared',False)]
 results=[]
 for label,folder,prefix,expected in definitions:
  cfg_path=folder/((prefix+'_comparator.json') if prefix else 'comparator.json')
  config=read(cfg_path)
  config['external_kernels']={k:[(binary/(Path(v[0]).name if Path(v[0]).suffix else Path(v[0]).name+'.exe')).as_posix(),*v[1:]]
    for k,v in config['external_kernels'].items()}
  cfg=run/(label+'_comparator.json');write(cfg,config)
  challenge=folder/((prefix+'_challenge.export') if prefix else 'challenge.export')
  solution=folder/((prefix+'_solution.export') if prefix else 'solution.export')
  argv=[str(binary/'lake.exe'),'comparator','--config',str(cfg),
    '--challenge-from-export',str(challenge),'--solution-from-export',str(solution),
    '--inadvisably-no-sandbox']
  start=time.monotonic()
  proc=subprocess.run(argv,cwd=run,env=env,capture_output=True,text=True,encoding='utf-8',timeout=900)
  (run/(label+'.stdout')).write_text(proc.stdout,encoding='utf-8')
  (run/(label+'.stderr')).write_text(proc.stderr,encoding='utf-8')
  accepted=proc.returncode==0 and 'Your solution is okay!' in proc.stdout
  kernels=[l for l in proc.stdout.splitlines() if 'accepts the solution' in l]
  conforms=(accepted and len(kernels)==3) if expected else (proc.returncode!=0 and "Illegal axiom detected: 'sorryAx'" in proc.stdout+proc.stderr)
  row={'target':label,'accepted':accepted,'exit':proc.returncode,'kernels':kernels,
    'matches_historical_verdict':conforms,'elapsed_s':time.monotonic()-start,
    'argv':argv,'challenge':bind(challenge),'solution':bind(solution)}
  results.append(row);write(run/'RESULTS.json',results);print(json.dumps(row),flush=True)
 write(run/'ENVIRONMENT.json',{'lean_version':version.stdout,'python':sys.version,
  'checker_binaries':[bind(binary/n)for n in ['lake.exe','lean.exe','leanchecker.exe','leanchecker-paranoid.exe','nanoda_bin.exe']],
  'original_config':bind(EXPERIMENT/'verification_sources/rh_comparator.json')})
 print('OUTPUT',run)
 if not all(r['matches_historical_verdict']for r in results):raise SystemExit(1)

def main():
 sys.stdout.reconfigure(encoding='utf-8')
 p=argparse.ArgumentParser(description=__doc__)
 sub=p.add_subparsers(dest='command',required=True)
 sub.add_parser('hashes');sub.add_parser('trials')
 f=sub.add_parser('formal');f.add_argument('--lean-bin',required=True);f.add_argument('--git-bin')
 args=p.parse_args()
 if args.command=='hashes':hashes()
 elif args.command=='trials':trials()
 else:formal(args.lean_bin,args.git_bin)

if __name__=='__main__':main()

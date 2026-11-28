"""Run unchanged trials on the complete frozen constructor and emitted artifact.

Relocates byte-identical sources; supplies relocated input paths. Never edits
candidate code, repairs a return or substitutes a newly written constructor.
"""
import copy,hashlib,importlib.util,json,os,shutil,stat,sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def bind(p):return {'path':str(p),'sha256':sha(p)}
def write(p,v):p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

def main():
 sys.stdout.reconfigure(encoding='utf-8');os.environ['PYTHONDONTWRITEBYTECODE']='1'
 manifest=json.loads((HERE/'frozen/MANIFEST.json').read_text(encoding='utf-8'))
 mirror=HERE/'candidate_tree';mirror.mkdir(exist_ok=True)
 mapping={};records=[]
 for r in manifest['files']:
  original=Path(r['original_path']);src=Path(r['snapshot'])
  if sha(src)!=r['sha256']:raise ValueError('changed frozen object')
  try:rel=original.relative_to(ROOT)
  except ValueError:continue
  target=mirror/rel;target.parent.mkdir(parents=True,exist_ok=True)
  if target.exists():
   if sha(target)!=r['sha256']:raise ValueError('existing relocated candidate changed')
  else:shutil.copyfile(src,target);target.chmod(stat.S_IREAD)
  mapping[str(original)]=str(target)
 # A source-pinned dynamic import in the frozen recovery kernel. Closing this
 # dependency adds its original bytes, not a repaired implementation.
 rel=Path('PIE_v2.0/piles/PIE_development_v0_1/builds/analytic_continuation_recovery_v0_1/affine_constraint_model.py')
 affine=ROOT/rel;expected='868238b109480a1a6802c620a1e35bc65e49d7c2db96b73bc443486d37a1fa6b'
 if sha(affine)!=expected:raise ValueError('pinned affine dependency has changed')
 frozen=HERE/'frozen/objects'/(expected+'.py')
 if not frozen.exists():shutil.copyfile(affine,frozen);frozen.chmod(stat.S_IREAD)
 dest=mirror/rel;dest.parent.mkdir(parents=True,exist_ok=True)
 if not dest.exists():shutil.copyfile(frozen,dest);dest.chmod(stat.S_IREAD)
 extensions=[{'original_path':str(affine),'sha256':expected,'snapshot':str(frozen),'relocated_path':str(dest)}]
 for source in (ROOT/'PIE_v2.0/Fin/factorio_factory').rglob('*'):
  if not source.is_file() or '__pycache__' in source.parts:continue
  digest=sha(source);object_path=HERE/'frozen/objects'/(digest+source.suffix)
  if not object_path.exists():shutil.copyfile(source,object_path);object_path.chmod(stat.S_IREAD)
  target=mirror/source.relative_to(ROOT);target.parent.mkdir(parents=True,exist_ok=True)
  if target.exists():
   if sha(target)!=digest:raise ValueError('frozen dependency was changed')
  else:shutil.copyfile(object_path,target);target.chmod(stat.S_IREAD)
  extensions.append({'original_path':str(source),'sha256':digest,'snapshot':str(object_path),'relocated_path':str(target)})
 write(HERE/'DEPENDENCY_EXTENSION.json',{'schema':'frozen-dependency-extension-v0.1',
  'parent_manifest':bind(HERE/'frozen/MANIFEST.json'),
  'reason':'Exact dynamic import already declared by the frozen recovery kernel.',
  'sources':extensions,
  'candidate_code_changed':False})
 parent=mirror/'PIE_v2.0/piles/cognition_claim_certification_v0_1'
 script=parent/'colosseum/run_trials.py'
 spec=importlib.util.spec_from_file_location('frozen_original_trials',script)
 module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
 model=json.loads((parent/'MODEL.json').read_text(encoding='utf-8'))
 program=model['executable_instance']['program'];original_program=program['path']
 program['path']=mapping[original_program]
 if sha(Path(program['path']))!=program['sha256']:raise ValueError('relocated original program changed')
 field=json.loads((parent/'colosseum/TRIAL_FIELD.json').read_text(encoding='utf-8'))
 runs=HERE/'trial_runs';runs.mkdir(exist_ok=True)
 run=runs/('run_%03d'%(len(list(runs.glob('run_*')))+1));run.mkdir()
 trial=module.Trials(run,model,field)
 source_auth=json.loads((parent/'colosseum/AUTHORITY.json').read_text(encoding='utf-8'))
 # The field content and law predicates stay identical. Only the source locator
 # is rebound to the byte-identical frozen file, so native admission can find it.
 source_auth['specification_sources']=[{**bind(parent/'colosseum/TRIAL_FIELD.json'),'source_id':'trial-field'}]
 summary={}
 for mode in ['frozen','reconstructing']:
  measurements={c['id']:trial.evaluate(mode,c) for c in field['cases']}
  journal=run/(mode+'_EXECUTOR_JOURNAL.json');write(journal,[e for e in trial.events if e['mode']==mode])
  evidence=run/(mode+'_MEASUREMENTS.json')
  write(evidence,{'schema':'whole-frozen-candidate-trial-measurements-v0.1',
   'candidate_role':'standalone emitted artifact' if mode=='frozen' else 'complete already-existing constructor',
   'mode':mode,'freeze_seal':bind(HERE/'FREEZE_SEAL.json'),
   'dependency_extension':bind(HERE/'DEPENDENCY_EXTENSION.json'),
   'worker':bind(parent/'colosseum/candidate_worker.py'),'trial_runner':bind(script),
   'original_program':{'original_path':original_program,**program},
   'measurements':measurements,'executor_journal':bind(journal),
   'repairs':False,'new_constructor_used':False})
  ids=[c['id'] for c in field['cases']]
  contestant={'identity':'whole-frozen-manuscript::'+mode,
    'source_bindings':[{**bind(evidence),'source_id':'actual-execution'}],
    'translation':{'mode':'operation','query':'ColosseumTrial'},
    'faces':[{'id':mode+'::'+i,'source_id':'actual-execution','source_face':i,
              'data_pointer':'/measurements/'+i} for i in ids]}
  request={'authority':source_auth,'contestant':contestant,
    'parameters_source':bind(parent/'colosseum/ACTION_PARAMETERS.json'),
    'claim_scope':ids,'claim_target':{'kind':'artifact','source':bind(evidence)},
    'certification_dependencies':{}}
  input_path=run/(mode+'_VERIFY_INPUT.json');write(input_path,request)
  summary[mode]={'measurements':bind(evidence),'verify_input':bind(input_path)}
  print('EXECUTED',mode,flush=True)
 write(HERE/'FROZEN_TRIAL_RUN.json',{'run_directory':str(run),'contestants':summary,
  'authority_source':bind(parent/'colosseum/AUTHORITY.json'),
  'relocation_map':mapping,'candidate_sources_modified':False})
 print('RUN',run)

if __name__=='__main__':main()

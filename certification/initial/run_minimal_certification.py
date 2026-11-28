"""Use Comparator's own export target rules on the already compiled model."""
from pathlib import Path
import hashlib,json,os,re,subprocess,sys,time
sys.stdout.reconfigure(encoding='utf-8')
A=Path(__file__).resolve().parent
BIN=A/'_tooling/lean-4.36.0-windows/bin'
ROOT=A/'lean_runs'
RUN=ROOT/('minimal_%03d'%(len(list(ROOT.glob('minimal_*')))+1));RUN.mkdir()
ENV=os.environ.copy();ENV['PATH']=str(A/'_tooling/compat')+os.pathsep+str(BIN)+os.pathsep+'C:/Program Files/Git/usr/bin'+os.pathsep+ENV.get('PATH','')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def bind(p):return {'path':str(p),'sha256':sha(p)}
def save(name,v):(RUN/name).write_text(json.dumps(v,indent=2)+'\n',encoding='utf-8')
events=[]
def run(label,args,cwd,output=None):
 print('RUN',label,flush=True);start=time.monotonic()
 out=Path(output) if output else RUN/(label+'.stdout');err=RUN/(label+'.stderr')
 with out.open('wb') as o,err.open('wb') as e:p=subprocess.run([str(x)for x in args],cwd=cwd,env=ENV,stdout=o,stderr=e,timeout=600)
 event={'label':label,'argv':[str(x)for x in args],'cwd':str(cwd),'exit':p.returncode,'elapsed_s':round(time.monotonic()-start,3),'stdout_file':bind(out),'stderr_file':bind(err)}
 events.append(event);save('EXECUTOR_JOURNAL.json',events);print('RETURN',label,p.returncode,flush=True)
 return event
original=json.loads((A/'verification_sources/rh_comparator.json').read_text())
source=A/'_tooling/lean-4.36.0-windows/src/lean/lake/Lake/CLI/Check.lean'
text=source.read_text(encoding='utf-8');section=text[text.index('def primitiveTargets'):text.index('def verifyMatch')]
uncommented='\n'.join(line.split('--',1)[0]for line in section.splitlines())
core_names=re.findall(r'``([A-Za-z_][A-Za-z0-9_.]*)',uncommented)
targets=['proofOfCognition','sourceNeedNotBeUnique']
export_names=list(dict.fromkeys(targets+original['permitted_axioms']+core_names))
save('EXPORT_TARGETS.json',{'source':bind(source),'rule':'builtinTargets ++ theoremNames ++ legalAxioms ++ primitiveTargets; no extra definition_names in this case.','names':export_names})
ce=RUN/'challenge.export';se=RUN/'solution.export'
cp=A/'formal/projects/challenge';sp=A/'formal/projects/solution';lake=BIN/'lake.exe'
for label,module,cwd,out in [('export_challenge','Challenge',cp,ce),('export_solution','Main',sp,se)]:
 event=run(label,[lake,'env','leanexport',module,'--',*export_names],cwd,out)
 if event['exit']!=0:raise SystemExit(event['exit'])
config={**original,'challenge_module':'Challenge','solution_module':'Main','theorem_names':targets,'external_kernels':{name:[(BIN/(argv[0]+'.exe')).as_posix(),*argv[1:]]for name,argv in original['external_kernels'].items()}}
cfg=RUN/'comparator.json';cfg.write_text(json.dumps(config,indent=2)+'\n')
check=run('comparator',[lake,'comparator','--config',cfg,'--challenge-from-export',ce,'--solution-from-export',se,'--inadvisably-no-sandbox'],RUN)
cert={'schema':'rh-method-formal-certification-run-v0.1','candidate_label':'proof of cognition','formal_definition':bind(A/'formal/Definitions.lean'),'independent_challenge':bind(A/'formal/Challenge.lean'),'solution':bind(A/'formal/Main.lean'),'exported_challenge':bind(ce),'exported_solution':bind(se),'config':bind(cfg),'original_rh_config':bind(A/'verification_sources/rh_comparator.json'),'toolchain':'Lean v4.36.0','checker_executables':{n:bind(BIN/n)for n in ['lake.exe','leanchecker.exe','leanchecker-paranoid.exe','nanoda_bin.exe']},'actual_comparator_return':check,'export_target_rule':bind(RUN/'EXPORT_TARGETS.json'),'environment_difference':'Native Windows uses the documented no-sandbox option on our own inert exports. The Linux isolation step is not reproduced. The configured proof kernels, axiom whitelist and statement-comparison rules are preserved.','formalized_scope':'The written continuation and nonunique-source statements; remaining manuscript claim roles are retained separately.'}
save('FORMAL_CERTIFICATION.json',cert)
(ROOT/'CURRENT_MINIMAL_RUN.json').write_text(json.dumps({'run_directory':str(RUN),'formal_certificate':bind(RUN/'FORMAL_CERTIFICATION.json')},indent=2)+'\n')
print('CERTIFICATE',str(RUN/'FORMAL_CERTIFICATION.json'),flush=True)

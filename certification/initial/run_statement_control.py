"""Ask the original checker to compare the solution with a different challenge."""
from pathlib import Path
import hashlib,json,os,subprocess,sys,time
sys.stdout.reconfigure(encoding='utf-8')
A=Path(__file__).resolve().parent
positive=json.loads((A/'lean_runs/CURRENT_MINIMAL_RUN.json').read_text())
parent=Path(positive['run_directory']);cert=json.loads((parent/'FORMAL_CERTIFICATION.json').read_text())
BIN=A/'_tooling/lean-4.36.0-windows/bin';lake=BIN/'lake.exe'
ENV=os.environ.copy();ENV['PATH']=str(A/'_tooling/compat')+os.pathsep+str(BIN)+os.pathsep+'C:/Program Files/Git/usr/bin'+os.pathsep+ENV.get('PATH','')
run=A/'lean_runs/statement_control';run.mkdir(exist_ok=True)
project=A/'formal/projects/challenge'
source=(A/'formal/Challenge.lean').read_text(encoding='utf-8').replace('theorem proofOfCognition : CognitionClaim','theorem proofOfCognition : False')
(project/'WrongChallenge.lean').write_text(source,encoding='utf-8')
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def bind(p):return {'path':str(p),'sha256':sha(p)}
events=[]
def execute(label,args,cwd,output=None):
    start=time.monotonic();out=Path(output)if output else run/(label+'.stdout');err=run/(label+'.stderr')
    with out.open('wb')as o,err.open('wb')as e:p=subprocess.run([str(x)for x in args],cwd=cwd,env=ENV,stdout=o,stderr=e,timeout=120)
    event={'label':label,'argv':[str(x)for x in args],'cwd':str(cwd),'exit':p.returncode,'elapsed_s':round(time.monotonic()-start,3),'stdout':bind(out),'stderr':bind(err)};events.append(event)
    (run/'EXECUTOR_JOURNAL.json').write_text(json.dumps(events,indent=2)+'\n')
    print(label,p.returncode,flush=True);return event
first=execute('build_wrong_challenge',[lake,'env','lean','-o','.lake/build/lib/lean/WrongChallenge.olean','WrongChallenge.lean'],project)
assert first['exit']==0
targets=json.loads((parent/'EXPORT_TARGETS.json').read_text())['names'];export=run/'wrong_challenge.export'
second=execute('export_wrong_challenge',[lake,'env','leanexport','WrongChallenge','--',*targets],project,export)
assert second['exit']==0
config=json.loads((parent/'comparator.json').read_text());config['challenge_module']='WrongChallenge'
cfg=run/'comparator.json';cfg.write_text(json.dumps(config,indent=2)+'\n')
third=execute('compare_different_statement',[lake,'comparator','--config',cfg,'--challenge-from-export',export,'--solution-from-export',cert['exported_solution']['path'],'--inadvisably-no-sandbox'],run)
result={'positive_certificate':positive['formal_certificate'],'modified_challenge':bind(project/'WrongChallenge.lean'),'changed_statement':'proofOfCognition : False','solution_export_unchanged':bind(cert['exported_solution']['path']),'checker_return':third,'diagnostic':(run/'compare_different_statement.stderr').read_text(encoding='utf-8'),'status':'OBSERVED_CHECKER_RETURN'}
(A/'STATEMENT_CONTROL_RESULT.json').write_text(json.dumps(result,indent=2)+'\n')
print(result['diagnostic'],flush=True)

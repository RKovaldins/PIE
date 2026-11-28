"""Replay the RH Comparator method on the explicitly stated continuation model."""
from pathlib import Path
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time

sys.stdout.reconfigure(encoding='utf-8')
A=Path(__file__).resolve().parent
BIN=A/'_tooling/lean-4.36.0-windows/bin'
FORMAL=A/'formal'
RUNROOT=A/'lean_runs';RUNROOT.mkdir(exist_ok=True)
RUN=RUNROOT/('attempt_%03d'%(len(list(RUNROOT.glob('attempt_*')))+1));RUN.mkdir()
(RUNROOT/'ACTIVE_RUN.json').write_text(json.dumps({'run_directory':str(RUN)})+'\n',encoding='utf-8')
ENV=os.environ.copy();ENV['PATH']=str(A/'_tooling/compat')+os.pathsep+str(BIN)+os.pathsep+'C:/Program Files/Git/usr/bin'+os.pathsep+ENV.get('PATH','')
JOURNAL=[]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def bind(p):return {'path':str(p),'sha256':sha(p)}
def save(name,obj):(RUN/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def execute(label,args,cwd,stdout_file=None,required=True):
    print('RUN',label,flush=True);start=time.monotonic()
    if stdout_file:
        with Path(stdout_file).open('wb') as stream:
            p=subprocess.run([str(x) for x in args],cwd=cwd,env=ENV,stdout=stream,stderr=subprocess.PIPE,timeout=600)
        stdout='';stderr=p.stderr.decode('utf-8','replace')
    else:
        p=subprocess.run([str(x) for x in args],cwd=cwd,env=ENV,capture_output=True,timeout=600)
        stdout=p.stdout.decode('utf-8','replace');stderr=p.stderr.decode('utf-8','replace')
        (RUN/(label+'.stdout')).write_text(stdout,encoding='utf-8')
    (RUN/(label+'.stderr')).write_text(stderr,encoding='utf-8')
    item={'label':label,'argv':[str(x) for x in args],'cwd':str(cwd),'exit':p.returncode,'elapsed_s':round(time.monotonic()-start,3),'stdout_file':bind(stdout_file) if stdout_file else bind(RUN/(label+'.stdout')),'stderr_file':bind(RUN/(label+'.stderr'))}
    JOURNAL.append(item);save('EXECUTOR_JOURNAL.json',JOURNAL)
    print('RETURN',label,p.returncode,flush=True)
    if required and p.returncode:
        print(stdout[-9000:]);print(stderr[-9000:]);raise SystemExit(p.returncode)
    return item

def project(name,files):
    root=FORMAL/'projects'/name;root.mkdir(parents=True,exist_ok=True)
    for filename,content in files.items():
        (root/filename).write_text(content,encoding='utf-8')
    config='name = "'+name+'"\n\n[[lean_lib]]\nname = "Definitions"\n\n[[lean_lib]]\nname = "'+('Challenge' if 'Challenge.lean' in files else 'Main')+'"\n'
    (root/'lakefile.toml').write_text(config,encoding='utf-8')
    (root/'lean-toolchain').write_text('leanprover/lean4:v4.36.0\n',encoding='utf-8')
    return root

definitions=(FORMAL/'Definitions.lean').read_text(encoding='utf-8')
challenge=(FORMAL/'Challenge.lean').read_text(encoding='utf-8')
solution=(FORMAL/'Main.lean').read_text(encoding='utf-8')
cp=project('challenge',{'Definitions.lean':definitions,'Challenge.lean':challenge})
sp=project('solution',{'Definitions.lean':definitions,'Main.lean':solution,'Audit.lean':(FORMAL/'Audit.lean').read_text(encoding='utf-8')})
lake=BIN/'lake.exe'
execute('build_challenge',[lake,'build','Challenge'],cp)
execute('build_solution',[lake,'build','Main'],sp)
execute('audit_solution',[lake,'env','lean','Audit.lean'],sp)
targets=['proofOfCognition','sourceNeedNotBeUnique']
original=json.loads((A/'verification_sources/rh_comparator.json').read_text(encoding='utf-8'))
checker_source=(A/'_tooling/lean-4.36.0-windows/src/lean/lake/Lake/CLI/Check.lean').read_text(encoding='utf-8')
target_source=checker_source[checker_source.index('def primitiveTargets'):checker_source.index('def verifyMatch')]
target_source='\n'.join(line.split('--',1)[0] for line in target_source.splitlines())
export_roots=list(dict.fromkeys(targets+original['permitted_axioms']+re.findall(r'``([A-Za-z_][A-Za-z0-9_.]*)',target_source)))
ce=RUN/'challenge.export';se=RUN/'solution.export'
execute('export_challenge',[lake,'env','leanexport','Challenge','--',*export_roots],cp,ce)
execute('export_solution',[lake,'env','leanexport','Main','--',*export_roots],sp,se)
config={**original,'challenge_module':'Challenge','solution_module':'Main','theorem_names':targets}
if os.name=='nt':
    config['external_kernels']={name:[(BIN/(argv[0]+'.exe')).as_posix(),*argv[1:]] for name,argv in original['external_kernels'].items()}
judge=RUN/'judge';judge.mkdir(exist_ok=True)
cfg=judge/'comparator.json';cfg.write_text(json.dumps(config,indent=2)+'\n',encoding='utf-8')
check=execute('comparator_original_method',[lake,'comparator','--config',cfg,'--challenge-from-export',ce,'--solution-from-export',se,'--json'],judge,required=False)
environment_difference=None
if check['exit']==2 and os.name=='nt' and 'bwrap' in (RUN/'comparator_original_method.stderr').read_text(encoding='utf-8'):
    environment_difference='Native Windows execution of source-owned inert exports with the documented --inadvisably-no-sandbox option. Linux source-build isolation was not reproduced; the configured kernels, axiom list and statement comparison are unchanged.'
    check=execute('comparator_native_exports',[lake,'comparator','--config',cfg,'--challenge-from-export',ce,'--solution-from-export',se,'--inadvisably-no-sandbox','--json'],judge,required=False)
save('FORMAL_CERTIFICATION.json',{'schema':'rh-method-formal-certification-run-v0.1','candidate_label':'proof of cognition','formal_definition':bind(FORMAL/'Definitions.lean'),'independent_challenge':bind(FORMAL/'Challenge.lean'),'solution':bind(FORMAL/'Main.lean'),'exported_challenge':bind(ce),'exported_solution':bind(se),'config':bind(cfg),'original_rh_config':bind(A/'verification_sources/rh_comparator.json'),'toolchain':'Lean v4.36.0','checker_executables':{name:bind(BIN/name) for name in ['lake.exe','leanchecker.exe','leanchecker-paranoid.exe','nanoda_bin.exe']},'actual_comparator_return':check,'environment_difference':environment_difference,'formalized_scope':'The declared finite continuation construction and source nonuniqueness. Other manuscript claims retain their own proof/evidence status.','interpreted_cognition_claim':'An additional domain/interpretation binding is required for the broad headline.'})
print('FORMAL_CERTIFICATION_RECORDED',check['exit'],flush=True)
(RUNROOT/'CURRENT_RUN.json').write_text(json.dumps({'run_directory':str(RUN),'formal_certificate':bind(RUN/'FORMAL_CERTIFICATION.json')},indent=2)+'\n',encoding='utf-8')

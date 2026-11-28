"""Use the original Comparator, unchanged, on a singleton-quotient control.

This is a different explicit challenge checked by the same certification
procedure, not an assertion that it proves the nontrivial challenge.
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
A = HERE.parent
BIN = A/'_tooling/lean-4.36.0-windows/bin'
ENV = os.environ.copy()
ENV['PATH'] = str(BIN)+os.pathsep+'C:/Program Files/Git/usr/bin'+os.pathsep+ENV.get('PATH','')

DEFINITIONS = '''set_option autoImplicit false
universe u
structure Source (K : Type u) where
  first : K
  second : K
  third : K
  hidden : K
abbrev Frame (_K : Type u) := Unit
def recover {K : Type u} (_x : Source K) : Frame K := ()
def sourceStep {K : Type u} [Add K] [Mul K] [OfNat K 2]
    (x : Source K) : Source K :=
  ⟨2 * x.first + x.second, x.first + x.third, x.third, 2 * x.hidden⟩
def frameStep {K : Type u} (x : Frame K) : Frame K := x
def iterate {X : Type u} (f : X → X) : Nat → X → X
  | 0, x => x
  | n + 1, x => iterate f n (f x)
def CognitionClaim : Prop :=
  ∀ (K : Type) [Add K] [Mul K] [OfNat K 2] (n : Nat) (x : Source K),
    recover (iterate sourceStep n x) = iterate (@frameStep K) n (recover x)
def NonuniqueSourceClaim : Prop :=
  ∃ (x y : Source Nat), x ≠ y ∧ recover x = recover y
'''
SOLUTION = '''import Definitions
set_option autoImplicit false
theorem iterate_unit (n : Nat) (x : Unit) :
    iterate (fun z : Unit => z) n x = x := by
  induction n with
  | zero => rfl
  | succ n ih => exact ih
theorem proofOfCognition : CognitionClaim := by
  intro K _ _ _ n x
  exact (iterate_unit n ()).symm
theorem sourceNeedNotBeUnique : NonuniqueSourceClaim := by
  refine ⟨⟨3, 2, 7, 0⟩, ⟨3, 2, 7, 1⟩, ?_, rfl⟩
  intro h
  have bad : (0 : Nat) = 1 := congrArg Source.hidden h
  cases bad
#print axioms proofOfCognition
#print axioms sourceNeedNotBeUnique
'''
CHALLENGE = '''import Definitions
set_option autoImplicit false
theorem proofOfCognition : CognitionClaim := by sorry
theorem sourceNeedNotBeUnique : NonuniqueSourceClaim := by sorry
'''


def bind(path):
    return {'path': str(path), 'sha256': hashlib.sha256(path.read_bytes()).hexdigest()}


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    root = HERE/'vacuous_formal'; root.mkdir(exist_ok=True)
    events = []
    def run(label, args, cwd, destination=None):
        out = destination or root/(label+'.stdout'); err = root/(label+'.stderr')
        start = time.monotonic()
        with out.open('wb') as o, err.open('wb') as e:
            result = subprocess.run(list(map(str,args)),cwd=cwd,env=ENV,stdout=o,stderr=e,timeout=180)
        event = {'label':label,'argv':list(map(str,args)),'cwd':str(cwd),'exit':result.returncode,
                 'elapsed_s':time.monotonic()-start,'stdout':bind(out),'stderr':bind(err)}
        events.append(event)
        (root/'EXECUTOR_JOURNAL.json').write_text(json.dumps(events,indent=2)+'\n')
        if result.returncode:
            print(out.read_text(encoding='utf-8'));print(err.read_text(encoding='utf-8'))
            raise SystemExit(result.returncode)
        return event
    targets = ['proofOfCognition','sourceNeedNotBeUnique']
    original = json.loads((A/'verification_sources/rh_comparator.json').read_text())
    source = A/'_tooling/lean-4.36.0-windows/src/lean/lake/Lake/CLI/Check.lean'
    text = source.read_text(encoding='utf-8')
    section = text[text.index('def primitiveTargets'):text.index('def verifyMatch')]
    uncommented = '\n'.join(line.split('--',1)[0] for line in section.splitlines())
    core = re.findall(r'``([A-Za-z_][A-Za-z0-9_.]*)',uncommented)
    names = list(dict.fromkeys(targets+original['permitted_axioms']+core))
    for name, body in [('challenge',CHALLENGE),('solution',SOLUTION)]:
        path = root/name;path.mkdir(exist_ok=True)
        module = 'Challenge' if name=='challenge' else 'Main'
        (path/'Definitions.lean').write_text(DEFINITIONS,encoding='utf-8')
        (path/(module+'.lean')).write_text(body,encoding='utf-8')
        (path/'lean-toolchain').write_text('leanprover/lean4:v4.36.0\n')
        (path/'lakefile.toml').write_text('name = "vacuous_'+name+'"\nversion = "0.1.0"\n[[lean_lib]]\nname = "Definitions"\n[[lean_lib]]\nname = "'+module+'"\n')
        run('build_'+name,[BIN/'lake.exe','build',module],path)
        run('export_'+name,[BIN/'lake.exe','env','leanexport',module,'--',*names],path,root/(name+'.export'))
    config = {**original,'challenge_module':'Challenge','solution_module':'Main','theorem_names':targets,
              'external_kernels':{key:[(BIN/(value[0]+'.exe')).as_posix(),*value[1:]]
                                  for key,value in original['external_kernels'].items()}}
    cfg = root/'comparator.json';cfg.write_text(json.dumps(config,indent=2)+'\n')
    checked = run('comparator',[BIN/'lake.exe','comparator','--config',cfg,
                  '--challenge-from-export',root/'challenge.export',
                  '--solution-from-export',root/'solution.export','--inadvisably-no-sandbox'],root)
    output = (root/'comparator.stdout').read_text(encoding='utf-8')
    result = {'schema':'singleton-quotient-original-certification-control-v0.1',
              'accepted':checked['exit']==0 and 'Your solution is okay!' in output,
              'configured_kernel_returns':[line for line in output.splitlines() if 'accepts the solution' in line],
              'original_config':bind(A/'verification_sources/rh_comparator.json'),
              'config':bind(cfg),'definitions':bind(root/'solution/Definitions.lean'),
              'challenge':bind(root/'challenge/Challenge.lean'),'solution':bind(root/'solution/Main.lean'),
              'actual_comparator_return':checked,'journal':bind(root/'EXECUTOR_JOURNAL.json'),
              'retained_state_dimension':0,
              'meaning':'A singleton quotient transports every operation but retains no information about the required task. Its proposition differs from the nontrivial challenge; the original certification procedure is unchanged.',
              'environment_difference':'Native Windows inert exports with documented no-sandbox option; Linux build isolation not reproduced.'}
    (HERE/'VACUOUS_COMPARATOR_RESULT.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result))


if __name__=='__main__':
    main()

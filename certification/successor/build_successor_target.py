"""List the independently stated new proof obligations for the original checker."""
import ast
import hashlib
import json
from pathlib import Path
from bind_actual_programs import HERE

def main():
    bindings=json.loads((HERE/'ACTUAL_PROGRAM_BINDINGS.json').read_text())
    clauses=[]; proofs=[]
    for i,b in enumerate(bindings):
        req=json.loads(Path(b['actual_execution_request']['path']).read_text())
        data=ast.literal_eval(ast.parse(Path(b['program']['path']).read_text()).body[1].value)
        n=req['contract']['dimension']; r=data['frame']['rank']; a=len(req['contract']['actions'])
        tag='ActualPrograms.case'+str(i);c=tag+'Certificate'
        clauses.append(f'''  (∀ (x : Fin {n} → ℚ), {tag}M.mulVec x = {tag}B →
    ∀ word : List (Fin {a}),
    executeTrace {c}.sourceActions ({c}.sourceQueries 0) word x =
      executeTrace {c}.reducedActions ({c}.reducedQueries 0) word {tag}Initial)''')
        proofs.append('@'+tag+'EveryConsistentSource')
        clauses.append(f'''  (∀ (s : ℕ) (E : Matrix (Fin s) (Fin {n}) ℚ),
    (∀ w, ∃ v : Fin s → ℚ,
      wordReadout {c}.sourceActions ({c}.sourceQueries 0) w = Matrix.vecMul v E) →
    {r} ≤ E.rank)''')
        proofs.append('@'+tag+'Minimal')
    definitions='''import SuccessorDefs
import ResolutionReference
set_option autoImplicit false
namespace CertificationSuccessor
def ActualProgramFace : Prop :=
'''+ ' ∧\n'.join(clauses)+'''
def ReferenceBindingFace : Prop :=
  ∀ (E F C : Type) (fine : E → F) (coarse : E → C) (coarsen : F → C),
  (∀ e, coarse e = coarsen (fine e)) → ∀ reference,
    coarsen (fine reference) = coarse reference ∧
    ResolutionReference.nullFibre fine reference ⊆ ResolutionReference.nullFibre coarse reference
def SuccessorFormalFace : Prop := ExpandedFormalFace ∧ StochasticFace ∧
  NeuralJetFace ∧ RecoveryAndProbeFace ∧ ActualProgramFace ∧ ReferenceBindingFace
end CertificationSuccessor
'''
    (HERE/'formal/SuccessorTarget.lean').write_text(definitions,encoding='utf-8')
    (HERE/'formal/SuccessorMain.lean').write_text('''import SuccessorTarget
import SuccessorComponents
namespace CertificationSuccessor
theorem actualProgramFace : ActualProgramFace :=
  ⟨'''+','.join(proofs)+'''⟩
theorem successorFormalFace : SuccessorFormalFace :=
  ⟨expandedFormalFace,stochasticFace,neuralJetFace,recoveryAndProbeFace,actualProgramFace,
    fun E F C fine coarse coarsen compatible reference =>
      ⟨ResolutionReference.reference_transport fine coarse coarsen compatible reference,
       ResolutionReference.null_fibre_inclusion fine coarse coarsen compatible reference⟩⟩
#print axioms successorFormalFace
end CertificationSuccessor
''',encoding='utf-8')
    (HERE/'formal/SuccessorChallenge.lean').write_text('''import SuccessorTarget
namespace CertificationSuccessor
-- Original Comparator challenge convention; the solution never imports this.
theorem successorFormalFace : SuccessorFormalFace := by sorry
end CertificationSuccessor
''',encoding='utf-8')
    source=(HERE/'run_expanded_checker.py').read_text()
    source=source.replace('expanded_checker_runs','successor_checker_runs')
    source=source.replace("[('expanded','CertificationSuccessor.expandedFormalFace')]",
                          "[('successor','CertificationSuccessor.successorFormalFace')]")
    source=source.replace('ExpandedChallenge','SuccessorChallenge').replace('ExpandedMain','SuccessorMain')
    source=source.replace('EXPANDED_CHECKER_RESULT.json','SUCCESSOR_CHECKER_RESULT.json')
    source=source.replace("HERE/'KERNEL_TARGETS.json'","HERE/'SUCCESSOR_TARGETS.json'")
    (HERE/'run_successor_checker.py').write_text(source,encoding='utf-8')
    targets={'schema':'successor-original-comparator-target-v0.1',
      'target':'CertificationSuccessor.successorFormalFace',
      'statement':{'path':str(HERE/'formal/SuccessorTarget.lean'),'sha256':hashlib.sha256((HERE/'formal/SuccessorTarget.lean').read_bytes()).hexdigest()},
      'components':['Original unchanged 31-clause body','Previously checked expanded face',
                    'T3 stochastic covariance, Lyapunov law, modes and estimator',
                    'C25 actual field denotation, derivatives, timed/frozen ranks and clock',
                    'Conditional witness, recovery/compiler, lineage, universe-type and probe statements',
                    'Eight actual emitted program trace and minimality certificates',
                    'Theorem 12 common-reference transport and null-fibre inclusion'],
      'source_coverage':'CLAIM_COVERAGE.json','implementation_boundary':'IMPLEMENTATION_BINDINGS.json',
      'whole_manuscript_semantics_inferred_from_target':False}
    (HERE/'SUCCESSOR_TARGETS.json').write_text(json.dumps(targets,indent=2)+'\n')

if __name__=='__main__':main()

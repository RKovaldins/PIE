import BindingTarget
import LawExecution
import NumericalCascade
import ConstructorRefinement

namespace CertificationSuccessor
-- All previously accepted mathematics remains a conjunct. The implementation
-- obligation is retained separately until its actual code/model join is proved.
def FinalFormalFace : Prop := BindingClosureFace ∧ LawExecution.Face ∧
  NumericalCascade.Face ∧ ConstructorRefinement.Face
end CertificationSuccessor

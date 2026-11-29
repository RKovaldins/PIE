import SuccessorDefs
import ResolutionReference
set_option autoImplicit false
namespace CertificationSuccessor
def ActualProgramFace : Prop :=
  (∀ (x : Fin 1 → ℚ), ActualPrograms.case0M.mulVec x = ActualPrograms.case0B →
    ∀ word : List (Fin 2),
    executeTrace ActualPrograms.case0Certificate.sourceActions (ActualPrograms.case0Certificate.sourceQueries 0) word x =
      executeTrace ActualPrograms.case0Certificate.reducedActions (ActualPrograms.case0Certificate.reducedQueries 0) word ActualPrograms.case0Initial) ∧
  (∀ (s : ℕ) (E : Matrix (Fin s) (Fin 1) ℚ),
    (∀ w, ∃ v : Fin s → ℚ,
      wordReadout ActualPrograms.case0Certificate.sourceActions (ActualPrograms.case0Certificate.sourceQueries 0) w = Matrix.vecMul v E) →
    1 ≤ E.rank) ∧
  (∀ (x : Fin 2 → ℚ), ActualPrograms.case1M.mulVec x = ActualPrograms.case1B →
    ∀ word : List (Fin 2),
    executeTrace ActualPrograms.case1Certificate.sourceActions (ActualPrograms.case1Certificate.sourceQueries 0) word x =
      executeTrace ActualPrograms.case1Certificate.reducedActions (ActualPrograms.case1Certificate.reducedQueries 0) word ActualPrograms.case1Initial) ∧
  (∀ (s : ℕ) (E : Matrix (Fin s) (Fin 2) ℚ),
    (∀ w, ∃ v : Fin s → ℚ,
      wordReadout ActualPrograms.case1Certificate.sourceActions (ActualPrograms.case1Certificate.sourceQueries 0) w = Matrix.vecMul v E) →
    2 ≤ E.rank) ∧
  (∀ (x : Fin 3 → ℚ), ActualPrograms.case2M.mulVec x = ActualPrograms.case2B →
    ∀ word : List (Fin 2),
    executeTrace ActualPrograms.case2Certificate.sourceActions (ActualPrograms.case2Certificate.sourceQueries 0) word x =
      executeTrace ActualPrograms.case2Certificate.reducedActions (ActualPrograms.case2Certificate.reducedQueries 0) word ActualPrograms.case2Initial) ∧
  (∀ (s : ℕ) (E : Matrix (Fin s) (Fin 3) ℚ),
    (∀ w, ∃ v : Fin s → ℚ,
      wordReadout ActualPrograms.case2Certificate.sourceActions (ActualPrograms.case2Certificate.sourceQueries 0) w = Matrix.vecMul v E) →
    3 ≤ E.rank) ∧
  (∀ (x : Fin 4 → ℚ), ActualPrograms.case3M.mulVec x = ActualPrograms.case3B →
    ∀ word : List (Fin 2),
    executeTrace ActualPrograms.case3Certificate.sourceActions (ActualPrograms.case3Certificate.sourceQueries 0) word x =
      executeTrace ActualPrograms.case3Certificate.reducedActions (ActualPrograms.case3Certificate.reducedQueries 0) word ActualPrograms.case3Initial) ∧
  (∀ (s : ℕ) (E : Matrix (Fin s) (Fin 4) ℚ),
    (∀ w, ∃ v : Fin s → ℚ,
      wordReadout ActualPrograms.case3Certificate.sourceActions (ActualPrograms.case3Certificate.sourceQueries 0) w = Matrix.vecMul v E) →
    4 ≤ E.rank) ∧
  (∀ (x : Fin 5 → ℚ), ActualPrograms.case4M.mulVec x = ActualPrograms.case4B →
    ∀ word : List (Fin 2),
    executeTrace ActualPrograms.case4Certificate.sourceActions (ActualPrograms.case4Certificate.sourceQueries 0) word x =
      executeTrace ActualPrograms.case4Certificate.reducedActions (ActualPrograms.case4Certificate.reducedQueries 0) word ActualPrograms.case4Initial) ∧
  (∀ (s : ℕ) (E : Matrix (Fin s) (Fin 5) ℚ),
    (∀ w, ∃ v : Fin s → ℚ,
      wordReadout ActualPrograms.case4Certificate.sourceActions (ActualPrograms.case4Certificate.sourceQueries 0) w = Matrix.vecMul v E) →
    5 ≤ E.rank) ∧
  (∀ (x : Fin 6 → ℚ), ActualPrograms.case5M.mulVec x = ActualPrograms.case5B →
    ∀ word : List (Fin 2),
    executeTrace ActualPrograms.case5Certificate.sourceActions (ActualPrograms.case5Certificate.sourceQueries 0) word x =
      executeTrace ActualPrograms.case5Certificate.reducedActions (ActualPrograms.case5Certificate.reducedQueries 0) word ActualPrograms.case5Initial) ∧
  (∀ (s : ℕ) (E : Matrix (Fin s) (Fin 6) ℚ),
    (∀ w, ∃ v : Fin s → ℚ,
      wordReadout ActualPrograms.case5Certificate.sourceActions (ActualPrograms.case5Certificate.sourceQueries 0) w = Matrix.vecMul v E) →
    6 ≤ E.rank) ∧
  (∀ (x : Fin 3 → ℚ), ActualPrograms.case6M.mulVec x = ActualPrograms.case6B →
    ∀ word : List (Fin 1),
    executeTrace ActualPrograms.case6Certificate.sourceActions (ActualPrograms.case6Certificate.sourceQueries 0) word x =
      executeTrace ActualPrograms.case6Certificate.reducedActions (ActualPrograms.case6Certificate.reducedQueries 0) word ActualPrograms.case6Initial) ∧
  (∀ (s : ℕ) (E : Matrix (Fin s) (Fin 3) ℚ),
    (∀ w, ∃ v : Fin s → ℚ,
      wordReadout ActualPrograms.case6Certificate.sourceActions (ActualPrograms.case6Certificate.sourceQueries 0) w = Matrix.vecMul v E) →
    0 ≤ E.rank) ∧
  (∀ (x : Fin 4 → ℚ), ActualPrograms.case7M.mulVec x = ActualPrograms.case7B →
    ∀ word : List (Fin 1),
    executeTrace ActualPrograms.case7Certificate.sourceActions (ActualPrograms.case7Certificate.sourceQueries 0) word x =
      executeTrace ActualPrograms.case7Certificate.reducedActions (ActualPrograms.case7Certificate.reducedQueries 0) word ActualPrograms.case7Initial) ∧
  (∀ (s : ℕ) (E : Matrix (Fin s) (Fin 4) ℚ),
    (∀ w, ∃ v : Fin s → ℚ,
      wordReadout ActualPrograms.case7Certificate.sourceActions (ActualPrograms.case7Certificate.sourceQueries 0) w = Matrix.vecMul v E) →
    2 ≤ E.rank)
def ReferenceBindingFace : Prop :=
  ∀ (E F C : Type) (fine : E → F) (coarse : E → C) (coarsen : F → C),
  (∀ e, coarse e = coarsen (fine e)) → ∀ reference,
    coarsen (fine reference) = coarse reference ∧
    ResolutionReference.nullFibre fine reference ⊆ ResolutionReference.nullFibre coarse reference
def SuccessorFormalFace : Prop := ExpandedFormalFace ∧ StochasticFace ∧
  NeuralJetFace ∧ RecoveryAndProbeFace ∧ ActualProgramFace ∧ ReferenceBindingFace
end CertificationSuccessor

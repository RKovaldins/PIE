import ConstructorSemantics

set_option autoImplicit false
set_option maxHeartbeats 4000000

namespace CertificationSuccessor.SymPyAffineSemantics
open Matrix
open scoped BigOperators

variable {P F : Type} [Fintype P] [Fintype F] [DecidableEq P] [DecidableEq F]

-- Coordinates are transported by the actual permutation [pivots,free_vars].
-- The formulas below are precisely _gauss_jordan_solve(tau=0) and _nullspace.
def representative (b : P → ℚ) : P ⊕ F → ℚ
  | .inl p => b p
  | .inr _ => 0

def nullDirection (R : Matrix P (P ⊕ F) ℚ) (f : F) : P ⊕ F → ℚ
  | .inl p => -R p (.inr f)
  | .inr g => if g=f then 1 else 0

def reading (q : P ⊕ F → ℚ) : (P ⊕ F → ℚ) →ₗ[ℚ] ℚ where
  toFun := dotProduct q
  map_add' := dotProduct_add q
  map_smul' := fun a x => dotProduct_smul a q x

variable (R : Matrix P (P ⊕ F) ℚ)
  (pivot : ∀ p j, R p (.inl j)=if p=j then 1 else 0)
include pivot

theorem representative_solves (b : P → ℚ) :
    R.mulVec (representative (F := F) b)=b := by
  funext p
  simp [Matrix.mulVec,dotProduct,Fintype.sum_sum_type,representative,pivot]

theorem direction_is_null (f : F) : R.mulVec (nullDirection R f)=0 := by
  funext p
  simp [Matrix.mulVec,dotProduct,Fintype.sum_sum_type,nullDirection,pivot]

theorem complete_fibre_decomposition (b : P → ℚ) (x : P ⊕ F → ℚ)
    (hx : R.mulVec x=b) :
    x=representative b + ∑ f : F, x (.inr f) • nullDirection R f := by
  funext i
  cases i with
  | inl p =>
    have row := congrFun hx p
    simp [Matrix.mulVec,dotProduct,Fintype.sum_sum_type,pivot] at row
    simp [representative,nullDirection,Finset.sum_apply,Pi.smul_apply,
      smul_eq_mul,mul_comm] at ⊢
    linarith
  | inr f =>
    simp [representative,nullDirection,Finset.sum_apply,Pi.smul_apply,
      smul_eq_mul,eq_comm]

theorem query_identifiable_iff (b : P → ℚ) (q : P ⊕ F → ℚ) :
    (∀ x,R.mulVec x=b → dotProduct q x=dotProduct q (representative b)) ↔
      ∀ f,dotProduct q (nullDirection R f)=0 := by
  constructor
  · intro h f
    have hh := h (representative b + nullDirection R f) (by
      rw [Matrix.mulVec_add,representative_solves R pivot,direction_is_null R pivot]
      simp)
    simpa [dotProduct_add] using hh
  · intro h x hx
    have hd := complete_fibre_decomposition R pivot b x hx
    have hr := congrArg (reading q) hd
    simpa [reading,map_sum,map_add,map_smul,h] using hr

theorem actual_null_basis_witness (b : P → ℚ) (q : P ⊕ F → ℚ) (f : F)
    (moves : dotProduct q (nullDirection R f)≠0) :
    ∃ x y,R.mulVec x=b ∧ R.mulVec y=b ∧ dotProduct q x≠dotProduct q y := by
  refine ⟨representative b,representative b+nullDirection R f,
    representative_solves R pivot b,?_,?_⟩
  · rw [Matrix.mulVec_add,representative_solves R pivot,direction_is_null R pivot]
    simp
  · rw [dotProduct_add]
    exact fun h => moves (add_left_cancel (h.symm.trans (add_zero _).symm))

-- Adding this observation removes the exhibited ambiguity while retaining all
-- other compatible sources. The direction has exactly the same old reading.
theorem adding_query_separates_direction (q : P ⊕ F → ℚ) (f : F)
    (moves : dotProduct q (nullDirection R f)≠0) :
    R.mulVec (nullDirection R f)=0 ∧ dotProduct q (nullDirection R f)≠0 :=
  ⟨direction_is_null R pivot f,moves⟩

#print axioms query_identifiable_iff
#print axioms actual_null_basis_witness
end CertificationSuccessor.SymPyAffineSemantics

import Mathlib.Tactic

set_option autoImplicit false
namespace CertificationSuccessor

-- T12's written compatibility equation alone leaves c(0)=0 unbound.
-- This is a countermodel to the unqualified inference, not a repaired theorem.
theorem coarsening_equation_alone_insufficient :
    ∃ (fine coarse coarsen : ℝ → ℝ),
      (∀ x, coarse x = coarsen (fine x)) ∧
      ∃ x, fine x = 0 ∧ coarse x ≠ 0 := by
  exact ⟨fun _ => 0,fun _ => 1,fun _ => 1,fun _ => rfl,0,rfl,one_ne_zero⟩

-- Adequacy of evidence remains separate from the existence of a contraction.
theorem contraction_can_target_wrong_source :
    ∃ (f : ℝ → ℝ) (fixed intended : ℝ),
      (∀ x y, dist (f x) (f y) ≤ (1/2:ℝ)*dist x y) ∧
      f fixed = fixed ∧ fixed ≠ intended := by
  refine ⟨fun _ => 0,0,1,?_,rfl,zero_ne_one⟩
  intro x y
  simp only [dist_self]
  positivity

#print axioms coarsening_equation_alone_insufficient
#print axioms contraction_can_target_wrong_source
end CertificationSuccessor

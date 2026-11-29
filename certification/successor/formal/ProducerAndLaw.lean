import ClaimDefs

set_option autoImplicit false
set_option maxHeartbeats 4000000

namespace CertificationSuccessor

noncomputable def producer (s z : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![s*(11/4)/z, 0, 0; 0, s*(11/4)/z, 0; 0, 0, s*(11/4)]

noncomputable def producerMetric : Matrix (Fin 3) (Fin 3) ℝ :=
  !![121/32, 0, 0; 0, 121/32, 0; 0, 0, 121/16]

theorem signed_metric (s z : ℝ) (hs : s = 1 ∨ s = -1) (hz : z^2 = 2) :
    (producer s z).transpose * producer s z = producerMetric := by
  have hz0 : z ≠ 0 := by nlinarith
  rcases hs with rfl | rfl <;>
    ext i j <;> fin_cases i <;> fin_cases j <;>
    norm_num [producer, producerMetric, Matrix.mul_apply, Fin.sum_univ_succ] <;>
    field_simp <;> nlinarith

theorem signed_determinant (s z : ℝ) (hs : s = 1 ∨ s = -1) (hz : z^2 = 2) :
    (producer s z).det = s * (1331/128) := by
  have hz0 : z ≠ 0 := by nlinarith
  rcases hs with rfl | rfl <;>
    norm_num [producer, Matrix.det_fin_three] <;>
    field_simp <;> nlinarith

theorem metric_collision_retained_sign (z : ℝ) (hz : z^2 = 2) :
    (producer 1 z).transpose * producer 1 z =
      (producer (-1) z).transpose * producer (-1) z ∧
    (producer 1 z).det ≠ (producer (-1) z).det := by
  constructor
  · rw [signed_metric 1 z (Or.inl rfl) hz, signed_metric (-1) z (Or.inr rfl) hz]
  · rw [signed_determinant 1 z (Or.inl rfl) hz,
        signed_determinant (-1) z (Or.inr rfl) hz]
    norm_num

abbrev V2 := Fin 2 → ℚ
def swapLaw (x : V2) : V2 := ![x 1, x 0]
def changedLaw (x : V2) : V2 := ![2*x 0 + x 1, x 0]
def sameFrame (x : V2) : V2 := x

-- C08: both laws descend through the same full frame, but their induced maps
-- differ. This is the manuscript's exact two-coordinate counterexample.
theorem same_frame_changed_induced_law :
    Function.Bijective sameFrame ∧
    (∀ x, sameFrame (swapLaw x) = swapLaw (sameFrame x)) ∧
    (∀ x, sameFrame (changedLaw x) = changedLaw (sameFrame x)) ∧
    swapLaw ≠ changedLaw := by
  refine ⟨Function.bijective_id, fun _ => rfl, fun _ => rfl, ?_⟩
  intro h
  have hx := congrFun (congrFun h ![1, 0]) 0
  norm_num [swapLaw, changedLaw] at hx

#print axioms metric_collision_retained_sign
#print axioms same_frame_changed_induced_law
end CertificationSuccessor

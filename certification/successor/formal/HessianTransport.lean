import Mathlib.Analysis.Calculus.FDeriv.Comp
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Analysis.Calculus.FDeriv.Congr

set_option autoImplicit false

namespace CertificationSuccessor
open Filter ContinuousLinearMap
open scoped Topology

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup F] [NormedSpace ℝ F]

-- C10 in coordinate-free form. Evaluation on basis vectors gives the matrix
-- Hessian formula, including the gradient-weighted chart-curvature term.
-- First derivatives agree on a neighbourhood; the second derivatives exist
-- at the point where the identity is asserted.
theorem nonlinear_hessian_transport (f : F → ℝ) (g : E → F) (x v w : E)
    (hf : ∀ᶠ z in 𝓝 (g x), DifferentiableAt ℝ f z)
    (hg : ∀ᶠ y in 𝓝 x, DifferentiableAt ℝ g y)
    (hff : DifferentiableAt ℝ (fderiv ℝ f) (g x))
    (hgg : DifferentiableAt ℝ (fderiv ℝ g) x) :
    fderiv ℝ (fderiv ℝ (f ∘ g)) x v w =
      fderiv ℝ (fderiv ℝ f) (g x) (fderiv ℝ g x v) (fderiv ℝ g x w) +
      fderiv ℝ f (g x) (fderiv ℝ (fderiv ℝ g) x v w) := by
  have hg0 : DifferentiableAt ℝ g x := hg.self_of_nhds
  have heq : fderiv ℝ (f ∘ g) =ᶠ[𝓝 x]
      (fun y => (fderiv ℝ f (g y)).comp (fderiv ℝ g y)) := by
    filter_upwards [hg, hg0.continuousAt.eventually hf] with y hgy hfy
    exact fderiv_comp y hfy hgy
  have hc := hff.hasFDerivAt.comp x hg0.hasFDerivAt
  have hd := hc.clm_comp hgg.hasFDerivAt
  simp only [Function.comp_apply] at hd
  rw [heq.fderiv_eq, hd.fderiv]
  simp [ContinuousLinearMap.comp_apply, add_comm]

theorem linear_form_coordinates {m : ℕ} (l : (Fin m → ℝ) →L[ℝ] ℝ)
    (z : Fin m → ℝ) : l z = ∑ i, l (Pi.single i 1) * z i := by
  classical
  have hz : z = ∑ i : Fin m, Pi.single i (z i) := by
    ext j
    simp
  conv_lhs => rw [hz, map_sum]
  apply Finset.sum_congr rfl
  intro i _
  have hi : Pi.single i (z i) = z i • (Pi.single i 1 : Fin m → ℝ) := by
    ext j
    by_cases h : j = i
    · subst j; simp
    · simp [h, Ne.symm h]
  rw [hi, map_smul]
  exact mul_comm _ _

theorem nonlinear_hessian_coordinates {m : ℕ} (f : (Fin m → ℝ) → ℝ)
    (g : E → (Fin m → ℝ)) (x v w : E)
    (hf : ∀ᶠ z in 𝓝 (g x), DifferentiableAt ℝ f z)
    (hg : ∀ᶠ y in 𝓝 x, DifferentiableAt ℝ g y)
    (hff : DifferentiableAt ℝ (fderiv ℝ f) (g x))
    (hgg : DifferentiableAt ℝ (fderiv ℝ g) x) :
    fderiv ℝ (fderiv ℝ (f ∘ g)) x v w =
      fderiv ℝ (fderiv ℝ f) (g x) (fderiv ℝ g x v) (fderiv ℝ g x w) +
      ∑ i, fderiv ℝ f (g x) (Pi.single i 1) *
        (fderiv ℝ (fderiv ℝ g) x v w) i := by
  rw [nonlinear_hessian_transport f g x v w hf hg hff hgg]
  rw [linear_form_coordinates (fderiv ℝ f (g x))
      (fderiv ℝ (fderiv ℝ g) x v w)]

#print axioms nonlinear_hessian_transport
#print axioms nonlinear_hessian_coordinates
end CertificationSuccessor

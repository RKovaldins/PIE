import CovarianceDynamics

set_option autoImplicit false
noncomputable section
namespace CertificationSuccessor
open Matrix

theorem diagonal_stationary_modes {n : ℕ} (a ν : Fin n → ℝ)
    (S : Matrix (Fin n) (Fin n) ℝ)
    (h : S = Matrix.diagonal a * S * (Matrix.diagonal a).transpose + Matrix.diagonal ν)
    (ha : ∀ i, |a i| < 1) :
    ∀ i, S i i = ν i / (1 - (a i)^2) := by
  intro i
  apply mode_variance (a i) (ν i) (S i i) (ha i)
  have he := congrFun (congrFun h i) i
  simpa [Matrix.diagonal_mul,Matrix.mul_diagonal] using he

#print axioms diagonal_stationary_modes
end CertificationSuccessor

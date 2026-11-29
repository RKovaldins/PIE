import ClaimDefs
import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.Analysis.Calculus.FDeriv.Pi

set_option autoImplicit false
set_option maxHeartbeats 8000000
noncomputable section
namespace CertificationSuccessor

def polynomialGradient {n : ℕ} (p : MvPolynomial (Fin n) ℝ) (x : Fin n → ℝ) :
    (Fin n → ℝ) →L[ℝ] ℝ :=
  ∑ i, MvPolynomial.eval x (MvPolynomial.pderiv i p) • ContinuousLinearMap.proj i

theorem polynomialGradient_apply {n : ℕ} (p : MvPolynomial (Fin n) ℝ)
    (x v : Fin n → ℝ) : polynomialGradient p x v =
      ∑ i, MvPolynomial.eval x (MvPolynomial.pderiv i p) * v i := by
  simp [polynomialGradient]

theorem polynomial_hasFDerivAt {n : ℕ} (p : MvPolynomial (Fin n) ℝ) (x : Fin n → ℝ) :
    HasFDerivAt (fun y => MvPolynomial.eval y p) (polynomialGradient p x) x := by
  classical
  induction p using MvPolynomial.induction_on with
  | C a =>
    simpa [polynomialGradient, MvPolynomial.pderiv_C] using
      (hasFDerivAt_const a x)
  | add p q hp hq =>
    have h : polynomialGradient p x + polynomialGradient q x = polynomialGradient (p+q) x := by
      ext v
      simp [polynomialGradient_apply, add_mul, Finset.sum_add_distrib]
    have hd := hp.add hq
    rw [h] at hd
    apply hd.congr_of_eventuallyEq
    exact Filter.Eventually.of_forall (fun y => by simp only [Pi.add_apply, MvPolynomial.eval_add])
  | mul_X p j hp =>
    have h : MvPolynomial.eval x p • ContinuousLinearMap.proj j + x j • polynomialGradient p x =
        polynomialGradient (p * MvPolynomial.X j) x := by
      ext v
      simp [polynomialGradient_apply, MvPolynomial.pderiv_mul, MvPolynomial.pderiv_X,
        Pi.single_apply, apply_ite, Finset.sum_add_distrib, add_mul, mul_add, Finset.mul_sum, mul_assoc]
    have hd := hp.mul (hasFDerivAt_apply j x)
    rw [h] at hd
    apply hd.congr_of_eventuallyEq
    exact Filter.Eventually.of_forall (fun y => by simp only [Pi.mul_apply, MvPolynomial.eval_mul, MvPolynomial.eval_X])

theorem polynomial_field_derivative {n : ℕ} (p : MvPolynomial (Fin n) ℝ)
    (F : Fin n → MvPolynomial (Fin n) ℝ) (x : Fin n → ℝ) :
    fderiv ℝ (fun y => MvPolynomial.eval y p) x (fun i => MvPolynomial.eval x (F i)) =
      MvPolynomial.eval x (∑ i, MvPolynomial.pderiv i p * F i) := by
  rw [(polynomial_hasFDerivAt p x).fderiv, polynomialGradient_apply]
  simp

theorem polynomial_coordinate_derivative {n : ℕ} (p : MvPolynomial (Fin n) ℝ)
    (x : Fin n → ℝ) (j : Fin n) :
    fderiv ℝ (fun y => MvPolynomial.eval y p) x (Pi.single j 1) =
      MvPolynomial.eval x (MvPolynomial.pderiv j p) := by
  classical
  rw [(polynomial_hasFDerivAt p x).fderiv, polynomialGradient_apply]
  simp [Pi.single_apply]

#print axioms polynomial_hasFDerivAt

end CertificationSuccessor

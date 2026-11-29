import Mathlib.Probability.Moments.Covariance
import Mathlib.LinearAlgebra.Matrix.ToLin
import Lyapunov
import Mathlib.Tactic

set_option autoImplicit false
set_option maxHeartbeats 16000000
noncomputable section
open MeasureTheory ProbabilityTheory Matrix

namespace CertificationSuccessor
variable {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]

def covarianceMatrix {n : ℕ} (X : Fin n → Ω → ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  fun i j => ProbabilityTheory.covariance (X i) (X j) μ

def randomLinear {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) (X : Fin n → Ω → ℝ) :
    Fin m → Ω → ℝ := fun i ω => ∑ j, A i j * X j ω

theorem randomLinear_memLp {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ)
    (X : Fin n → Ω → ℝ) (hX : ∀ i, MemLp (X i) 2 μ) (i : Fin m) :
    MemLp (randomLinear A X i) 2 μ := by
  have hsum (s : Finset (Fin n)) : MemLp (fun ω => ∑ j ∈ s, A i j * X j ω) 2 μ := by
    induction s using Finset.induction_on with
    | empty => simpa using (memLp_const (μ:=μ) (p:=2) (0:ℝ))
    | @insert j s hj ih =>
      have hh := ((hX j).const_mul (A i j)).add ih
      have he : ((fun ω => A i j * X j ω) + (fun ω => ∑ k ∈ s, A i k * X k ω)) =
          (fun ω => ∑ k ∈ insert j s, A i k * X k ω) := by
        funext ω
        simp only [Pi.add_apply, Finset.sum_insert hj]
      rw [he] at hh
      exact hh
  exact hsum Finset.univ

theorem covariance_linear_transform {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ)
    (X : Fin n → Ω → ℝ) (hX : ∀ i, MemLp (X i) 2 μ) :
    covarianceMatrix μ (randomLinear A X) = A * covarianceMatrix μ X * A.transpose := by
  ext i j
  change ProbabilityTheory.covariance (fun ω => ∑ k, A i k * X k ω)
      (fun ω => ∑ l, A j l * X l ω) μ = _
  rw [covariance_fun_sum_fun_sum (fun k => (hX k).const_mul (A i k))
      (fun l => (hX l).const_mul (A j l))]
  simp_rw [covariance_const_mul_left, covariance_const_mul_right]
  simp only [Matrix.mul_apply, Matrix.transpose_apply, Finset.sum_mul, covarianceMatrix]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro k _
  apply Finset.sum_congr rfl
  intro l _
  ring

theorem linear_noise_cross_zero {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ)
    (X ξ : Fin n → Ω → ℝ) (hX : ∀ i, MemLp (X i) 2 μ)
    (hξ : ∀ i, MemLp (ξ i) 2 μ)
    (hind : ∀ i j, IndepFun (X i) (ξ j) μ) (i j : Fin n) :
    ProbabilityTheory.covariance (randomLinear A X i) (ξ j) μ = 0 := by
  unfold randomLinear
  rw [covariance_fun_sum_left (fun k => (hX k).const_mul (A i k)) (hξ j)]
  apply Finset.sum_eq_zero
  intro k _
  rw [covariance_const_mul_left, (hind k j).covariance_eq_zero (hX k) (hξ j), mul_zero]

theorem stochastic_covariance_update {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ)
    (X ξ : Fin n → Ω → ℝ) (hX : ∀ i, MemLp (X i) 2 μ)
    (hξ : ∀ i, MemLp (ξ i) 2 μ)
    (hind : ∀ i j, IndepFun (X i) (ξ j) μ) :
    covarianceMatrix μ (fun i ω => randomLinear A X i ω + ξ i ω) =
      A * covarianceMatrix μ X * A.transpose + covarianceMatrix μ ξ := by
  have hY := randomLinear_memLp μ A X hX
  ext i j
  change ProbabilityTheory.covariance (randomLinear A X i + ξ i)
    (randomLinear A X j + ξ j) μ = _
  rw [covariance_add_left (hY i) (hξ i) ((hY j).add (hξ j)),
      covariance_add_right (hY i) (hY j) (hξ j),
      covariance_add_right (hξ i) (hY j) (hξ j),
      linear_noise_cross_zero μ A X ξ hX hξ hind i j,
      covariance_comm (ξ i) (randomLinear A X j),
      linear_noise_cross_zero μ A X ξ hX hξ hind j i]
  simp only [add_zero, zero_add]
  have he := congrFun (congrFun (covariance_linear_transform μ A X hX) i) j
  change (covarianceMatrix μ (randomLinear A X)) i j + (covarianceMatrix μ ξ) i j = _
  rw [he]
  rfl

#print axioms covariance_linear_transform
#print axioms stochastic_covariance_update

open Filter
open scoped Topology Matrix.Norms.Frobenius

theorem stochastic_covariance_convergence {n : ℕ}
    (A N : Matrix (Fin n) (Fin n) ℝ)
    (X ξ : ℕ → Fin n → Ω → ℝ)
    (hX : ∀ k i, MemLp (X k i) 2 μ)
    (hξ : ∀ k i, MemLp (ξ k i) 2 μ)
    (hind : ∀ k i j, IndepFun (X k i) (ξ k j) μ)
    (hN : ∀ k, covarianceMatrix μ (ξ k) = N)
    (hstep : ∀ k i ω, X (k+1) i ω = randomLinear A (X k) i ω + ξ k i ω)
    (hstable : spectralRadius ℂ (complexify A) < 1) :
    Tendsto (fun k => covarianceMatrix μ (X k)) atTop
      (𝓝 (stationaryCovariance A N)) := by
  apply covariance_recurrence_tendsto A N
  · intro k
    have he : X (k+1) = (fun i ω => randomLinear A (X k) i ω + ξ k i ω) := by
      funext i ω
      exact hstep k i ω
    rw [he, stochastic_covariance_update μ A (X k) (ξ k) (hX k) (hξ k) (hind k), hN k]
  · exact hstable

theorem estimator_covariance {n : ℕ} (Hinv : Matrix (Fin n) (Fin n) ℝ)
    (η : Fin n → Ω → ℝ) (hη : ∀ i, MemLp (η i) 2 μ) :
    covarianceMatrix μ (randomLinear Hinv η) =
      Hinv * covarianceMatrix μ η * Hinv.transpose :=
  covariance_linear_transform μ Hinv η hη

#print axioms stochastic_covariance_convergence
#print axioms estimator_covariance
end CertificationSuccessor

import Mathlib.Analysis.Normed.Algebra.GelfandFormula
import Mathlib.Analysis.Matrix.Normed
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Tactic

set_option autoImplicit false
set_option maxHeartbeats 16000000
noncomputable section
open Filter Matrix
open scoped Topology Matrix.Norms.Frobenius
namespace CertificationSuccessor

def covarianceTerm {n : ℕ} (A N : Matrix (Fin n) (Fin n) ℝ) (j : ℕ) :=
  A^j * N * (A.transpose)^j

theorem covariance_terms_summable {n : ℕ} (A N : Matrix (Fin n) (Fin n) ℝ)
    (hA : gelfandRadius A < 1) : Summable (covarianceTerm A N) := by
  obtain ⟨r, hr, hr1⟩ := exists_between hA
  have hr0 : 0 < r := (gelfandRadius_nonneg A).trans_lt hr
  obtain ⟨C, hC, hbound⟩ := norm_pow_le_mul_pow_of_gelfandRadius_lt A hr
  have hr2 : r^2 < 1 := by nlinarith
  have hs : Summable (fun j : ℕ => (C^2 * ‖N‖) * (r^2)^j) :=
    (summable_geometric_of_lt_one (by positivity) hr2).mul_left _
  apply hs.of_norm_bounded
  intro j
  have ht : ‖(A.transpose)^j‖ = ‖A^j‖ := by
    rw [← Matrix.transpose_pow, Matrix.frobenius_norm_transpose]
  calc
    ‖covarianceTerm A N j‖ ≤ (‖A^j‖ * ‖N‖) * ‖(A.transpose)^j‖ :=
      (norm_mul_le _ _).trans (mul_le_mul_of_nonneg_right (norm_mul_le _ _) (norm_nonneg _))
    _ = (‖A^j‖ * ‖N‖) * ‖A^j‖ := by rw [ht]
    _ ≤ (C*r^j * ‖N‖) * (C*r^j) := by gcongr <;> exact hbound j
    _ = (C^2 * ‖N‖) * (r^2)^j := by rw [pow_two r, mul_pow]; ring

def complexify {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ) : Matrix (Fin n) (Fin n) ℂ :=
  A.map Complex.ofReal

theorem real_gelfand_eq_complex {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ) :
    gelfandRadius A = gelfandRadius (complexify A) := by
  apply gelfandRadius_eq_of_norm_pow_eq
  intro j
  change ‖A^j‖ = ‖(A.map (⇑Complex.ofRealHom))^j‖
  rw [← Matrix.map_pow A Complex.ofRealHom j]
  exact (Matrix.frobenius_norm_map_eq (A^j) Complex.ofReal (fun a => Complex.norm_real a)).symm

theorem spectral_stability_implies_gelfand {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ)
    (hA : spectralRadius ℂ (complexify A) < 1) : gelfandRadius A < 1 := by
  rw [real_gelfand_eq_complex]
  apply (ENNReal.ofReal_lt_ofReal_iff (by norm_num : (0:ℝ)<1)).mp
  rw [← spectrum.spectralRadius_eq_gelfandRadius, ENNReal.ofReal_one]
  exact hA

def lyapunovMap {n : ℕ} (A : Matrix (Fin n) (Fin n) ℝ) :
    Matrix (Fin n) (Fin n) ℝ →L[ℝ] Matrix (Fin n) (Fin n) ℝ :=
  ContinuousLinearMap.mulLeftRight ℝ (Matrix (Fin n) (Fin n) ℝ) A A.transpose

theorem lyapunov_term_step {n : ℕ} (A N : Matrix (Fin n) (Fin n) ℝ) (j : ℕ) :
    lyapunovMap A (covarianceTerm A N j) = covarianceTerm A N (j+1) := by
  change A*(A^j*N*A.transpose^j)*A.transpose = A^(j+1)*N*A.transpose^(j+1)
  rw [pow_succ' A, pow_succ A.transpose]
  simp only [mul_assoc]

def stationaryCovariance {n : ℕ} (A N : Matrix (Fin n) (Fin n) ℝ) :=
  ∑' j, covarianceTerm A N j

theorem stationary_covariance_law {n : ℕ} (A N : Matrix (Fin n) (Fin n) ℝ)
    (hA : gelfandRadius A < 1) :
    stationaryCovariance A N = A * stationaryCovariance A N * A.transpose + N := by
  have hs := covariance_terms_summable A N hA
  have hm := (lyapunovMap A).map_tsum hs
  have hshift : lyapunovMap A (stationaryCovariance A N) =
      ∑' j, covarianceTerm A N (j+1) := by
    simpa only [stationaryCovariance, lyapunov_term_step] using hm
  change stationaryCovariance A N = lyapunovMap A (stationaryCovariance A N) + N
  rw [hshift]
  have he := hs.tsum_eq_zero_add
  change (∑' j, covarianceTerm A N j) = (∑' j, covarianceTerm A N (j+1)) + N
  calc
    _ = covarianceTerm A N 0 + ∑' j, covarianceTerm A N (j+1) := he
    _ = _ := by simp only [covarianceTerm, pow_zero, one_mul, mul_one, add_comm]

def covarianceSequence {n : ℕ} (A N S0 : Matrix (Fin n) (Fin n) ℝ) (k : ℕ) :=
  covarianceTerm A S0 k + ∑ j ∈ Finset.range k, covarianceTerm A N j

theorem covariance_sequence_zero {n : ℕ} (A N S0 : Matrix (Fin n) (Fin n) ℝ) :
    covarianceSequence A N S0 0 = S0 := by simp [covarianceSequence, covarianceTerm]

theorem covariance_sequence_step {n : ℕ} (A N S0 : Matrix (Fin n) (Fin n) ℝ) (k : ℕ) :
    covarianceSequence A N S0 (k+1) =
      A * covarianceSequence A N S0 k * A.transpose + N := by
  change covarianceSequence A N S0 (k+1) = lyapunovMap A (covarianceSequence A N S0 k) + N
  unfold covarianceSequence
  rw [map_add, map_sum]
  simp only [lyapunov_term_step]
  rw [Finset.sum_range_succ']
  simp only [covarianceTerm, pow_zero, one_mul, mul_one]
  abel

theorem covariance_recurrence_unique {n : ℕ} (A N : Matrix (Fin n) (Fin n) ℝ)
    (S : ℕ → Matrix (Fin n) (Fin n) ℝ)
    (hS : ∀ k, S (k+1) = A*S k*A.transpose+N) :
    ∀ k, S k = covarianceSequence A N (S 0) k := by
  intro k
  induction k with
  | zero => exact (covariance_sequence_zero A N (S 0)).symm
  | succ k ih => rw [hS, ih, covariance_sequence_step]

theorem covariance_sequence_tendsto {n : ℕ} (A N S0 : Matrix (Fin n) (Fin n) ℝ)
    (hA : gelfandRadius A < 1) :
    Tendsto (covarianceSequence A N S0) atTop (𝓝 (stationaryCovariance A N)) := by
  have ht := (covariance_terms_summable A S0 hA).tendsto_atTop_zero
  have hs := (covariance_terms_summable A N hA).hasSum.tendsto_sum_nat
  change Tendsto (fun k => covarianceTerm A S0 k + ∑ j ∈ Finset.range k,
    covarianceTerm A N j) atTop (𝓝 (∑' j, covarianceTerm A N j))
  simpa only [zero_add] using ht.add hs

theorem covariance_recurrence_tendsto {n : ℕ} (A N : Matrix (Fin n) (Fin n) ℝ)
    (S : ℕ → Matrix (Fin n) (Fin n) ℝ)
    (hS : ∀ k, S (k+1) = A*S k*A.transpose+N)
    (hA : spectralRadius ℂ (complexify A) < 1) :
    Tendsto S atTop (𝓝 (stationaryCovariance A N)) := by
  have he := covariance_recurrence_unique A N S hS
  have ht := covariance_sequence_tendsto A N (S 0) (spectral_stability_implies_gelfand A hA)
  exact ht.congr' (Filter.Eventually.of_forall (fun k => (he k).symm))

theorem stationary_covariance_unique {n : ℕ} (A N S : Matrix (Fin n) (Fin n) ℝ)
    (hS : S = A*S*A.transpose+N) (hA : spectralRadius ℂ (complexify A) < 1) :
    S = stationaryCovariance A N := by
  have ht := covariance_recurrence_tendsto A N (fun _ => S) (fun _ => hS) hA
  exact tendsto_nhds_unique tendsto_const_nhds ht

theorem mode_variance (a ν σ : ℝ) (ha : |a| < 1) (hσ : σ = a*σ*a+ν) :
    σ = ν/(1-a^2) := by
  have hden : 1-a^2 ≠ 0 := by
    have := abs_lt.mp ha
    nlinarith
  apply (eq_div_iff hden).mpr
  nlinarith

#print axioms covariance_recurrence_tendsto
#print axioms stationary_covariance_unique
#print axioms mode_variance

end CertificationSuccessor

import NeuralJets

set_option autoImplicit false
noncomputable section
namespace CertificationSuccessor.NeuralJets

theorem cosine_clock_derivative (t : ℝ) :
    HasDerivAt (fun s : ℝ => Real.cos (2*s+Real.pi/2))
      (-2*Real.sin (2*t+Real.pi/2)) t := by
  have h : HasDerivAt (fun s : ℝ => 2*s+Real.pi/2) 2 t := by
    convert (((hasDerivAt_id t).const_mul 2).add_const (Real.pi/2)) using 1 <;>
      simp only [id_eq, mul_one, one_mul] <;> try funext s <;> ring
  simpa only [neg_mul, mul_neg, mul_comm] using h.cos

theorem sine_clock_derivative (t : ℝ) :
    HasDerivAt (fun s : ℝ => Real.sin (2*s+Real.pi/2))
      (2*Real.cos (2*t+Real.pi/2)) t := by
  have h : HasDerivAt (fun s : ℝ => 2*s+Real.pi/2) 2 t := by
    convert (((hasDerivAt_id t).const_mul 2).add_const (Real.pi/2)) using 1 <;>
      simp only [id_eq, mul_one, one_mul] <;> try funext s <;> ring
  simpa only [mul_comm] using h.sin

theorem augmented_initial_point (alpha gamma u0 : ℝ) :
    augmentedState alpha gamma u0 0 ![u0,1/2,u0,0,0] = point alpha gamma u0 := by
  ext i
  fin_cases i <;> norm_num [augmentedState,point]

#print axioms cosine_clock_derivative
#print axioms sine_clock_derivative
end CertificationSuccessor.NeuralJets

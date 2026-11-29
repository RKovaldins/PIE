import PolynomialDifferential
noncomputable section
namespace NeuralProbe
open MvPolynomial
abbrev P := MvPolynomial (Fin 10) ℝ
def p : P := C (-10) * X 0 * X 7 + C 10 * X 3 * X 4 * X 8 +
  C (5/2) * X 3 * X 5 * X 8 + C 5 * X 3 * X 8 + C 10 * X 7 * X 9
#eval do IO.println "DEFINED"; (← IO.getStdout).flush
example (x : Fin 10 → ℝ) : eval x (pderiv 0 p) = -10*x 7 := by
  norm_num [p,pderiv_mul,pderiv_pow,pderiv_C,pderiv_X,Pi.single_apply,apply_ite,map_add,map_mul,map_pow]
  all_goals ring
#eval do IO.println "PROVED"; (← IO.getStdout).flush
end NeuralProbe

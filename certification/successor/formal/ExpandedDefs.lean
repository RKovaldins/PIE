import WholeDefs
import ProducerAndLaw
import RecoverySemantics
import HessianTransport
import CycleObservability
import InquirySemantics
import ActualPrograms

set_option autoImplicit false

namespace CertificationSuccessor
open Filter
open scoped Topology

-- This face lists its scope explicitly. T3, the full C25 Lie-jet derivation
-- and universal executable-constructor refinement are not inserted as axioms.
def ExpandedFormalFace : Prop :=
  FrozenManuscript.DeclaredMathematicalBody ∧
  (∀ s z : ℝ, (s = 1 ∨ s = -1) → z^2 = 2 →
    (producer s z).transpose * producer s z = producerMetric ∧
    (producer s z).det = s * (1331/128)) ∧
  (Function.Bijective sameFrame ∧
    (∀ x, sameFrame (swapLaw x) = swapLaw (sameFrame x)) ∧
    (∀ x, sameFrame (changedLaw x) = changedLaw (sameFrame x)) ∧ swapLaw ≠ changedLaw) ∧
  (∀ (m n : ℕ) (f : (Fin m → ℝ) → ℝ) (g : (Fin n → ℝ) → (Fin m → ℝ))
    (x v w : Fin n → ℝ),
    (∀ᶠ z in 𝓝 (g x), DifferentiableAt ℝ f z) →
    (∀ᶠ y in 𝓝 x, DifferentiableAt ℝ g y) →
    DifferentiableAt ℝ (fderiv ℝ f) (g x) → DifferentiableAt ℝ (fderiv ℝ g) x →
    fderiv ℝ (fderiv ℝ (f ∘ g)) x v w =
      fderiv ℝ (fderiv ℝ f) (g x) (fderiv ℝ g x v) (fderiv ℝ g x w) +
      ∑ i, fderiv ℝ f (g x) (Pi.single i 1) * (fderiv ℝ (fderiv ℝ g) x v w) i) ∧
  (∀ (q : Fin 5 → ℚ) (k : ℕ),
    (orbitRows symmetricCycle q k).rank ≤ 3) ∧
  ((orbitRows shift ![1,0,0,0,0] 5).rank = 5 ∧
    (orbitRows differentiation ![1,0,0,0,0] 5).rank = 5 ∧
    (orbitRows symmetricCycle ![1,0,0,0,0] 3).rank = 3 ∧
    twoObservation.rank = 5 ∧ orientedObservation.rank = 5) ∧
  (∀ (K V : Type) [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (S T : Submodule K (Module.Dual K V)), S < T →
    ∃ r ∈ T, ∃ x : V, (∀ q ∈ S, q x = 0) ∧ r x ≠ 0) ∧
  (∀ (X : Type) (s : Setoid X) (f : X → X),
    (∀ x y, s.r x y → s.r (f x) (f y)) →
    ∀ x, s.r (f x) x → ∀ n, s.r (iterate f n x) x) ∧
  (∀ (n r m : ℕ) (Act Query : Type) (C : LinearCertificate n r Act Query)
    (M : Matrix (Fin m) (Fin n) ℚ) (K : Matrix (Fin r) (Fin m) ℚ)
    (b : Fin m → ℚ), C.frame = K*M →
    ∀ x, M.mulVec x = b → ∀ q word,
      executeTrace C.sourceActions (C.sourceQueries q) word x =
        executeTrace C.reducedActions (C.reducedQueries q) word (K.mulVec b))

end CertificationSuccessor

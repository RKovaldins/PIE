import ExpandedDefs
import StochasticModes
import NeuralClock
import ActualMinimality

set_option autoImplicit false
noncomputable section
namespace CertificationSuccessor
open Matrix Filter
open scoped Topology Matrix.Norms.Frobenius

-- These are independent, explicit propositions, with the frozen premises kept.
-- They do not assert that empirical/hypothetical manuscript claims are axioms.
def StochasticFace : Prop :=
  (∀ (Ω : Type) [MeasurableSpace Ω] (μ : MeasureTheory.Measure Ω)
    [MeasureTheory.IsProbabilityMeasure μ] (n : ℕ)
    (A N : Matrix (Fin n) (Fin n) ℝ) (X ξ : ℕ → Fin n → Ω → ℝ),
    (∀ k i, MeasureTheory.MemLp (X k i) 2 μ) →
    (∀ k i, MeasureTheory.MemLp (ξ k i) 2 μ) →
    (∀ k i j, ProbabilityTheory.IndepFun (X k i) (ξ k j) μ) →
    (∀ k, covarianceMatrix μ (ξ k) = N) →
    (∀ k i ω, X (k+1) i ω = randomLinear A (X k) i ω + ξ k i ω) →
    spectralRadius ℂ (complexify A) < 1 →
    Tendsto (fun k => covarianceMatrix μ (X k)) atTop (𝓝 (stationaryCovariance A N))) ∧
  (∀ n (A N : Matrix (Fin n) (Fin n) ℝ), gelfandRadius A < 1 →
    Summable (covarianceTerm A N) ∧
    stationaryCovariance A N = A * stationaryCovariance A N * A.transpose + N) ∧
  (∀ n (a ν : Fin n → ℝ) (S : Matrix (Fin n) (Fin n) ℝ),
    S = Matrix.diagonal a * S * (Matrix.diagonal a).transpose + Matrix.diagonal ν →
    (∀ i, |a i| < 1) → ∀ i, S i i = ν i / (1 - (a i)^2)) ∧
  (∀ (Ω : Type) [MeasurableSpace Ω] (μ : MeasureTheory.Measure Ω)
    [MeasureTheory.IsProbabilityMeasure μ] (n : ℕ)
    (Hinv : Matrix (Fin n) (Fin n) ℝ) (η : Fin n → Ω → ℝ),
    (∀ i, MeasureTheory.MemLp (η i) 2 μ) →
    covarianceMatrix μ (randomLinear Hinv η) = Hinv * covarianceMatrix μ η * Hinv.transpose)

def NeuralJetFace : Prop :=
  (∀ alpha gamma u0 : ℝ, 0 < gamma → 0 < u0 →
    (NeuralJets.timedJacobian alpha gamma u0).rank = 5 ∧
    (NeuralJets.frozenJacobian alpha gamma u0).rank = 4 ∧
    (NeuralJets.timedMatrix alpha gamma u0).det = 29*gamma^4*u0^2/28800) ∧
  (∀ (x : Fin 10 → ℝ) (k : Fin 4),
    fderiv ℝ (fun y => MvPolynomial.eval y (NeuralJets.timedJets ⟨k.val,by omega⟩)) x
      (fun i => MvPolynomial.eval x (NeuralJets.timedField i)) =
        MvPolynomial.eval x (NeuralJets.timedJets ⟨k.val+1,by omega⟩)) ∧
  (∀ (x : Fin 10 → ℝ) (k : Fin 4),
    fderiv ℝ (fun y => MvPolynomial.eval y (NeuralJets.frozenJets ⟨k.val,by omega⟩)) x
      (fun i => MvPolynomial.eval x (NeuralJets.frozenField i)) =
        MvPolynomial.eval x (NeuralJets.frozenJets ⟨k.val+1,by omega⟩)) ∧
  (∀ (alpha gamma u0 : ℝ) (i j : Fin 5),
    fderiv ℝ (fun x => MvPolynomial.eval x (NeuralJets.timedJets i))
      (NeuralJets.point alpha gamma u0) (Pi.single (⟨j.val,by omega⟩ : Fin 10) 1) =
        NeuralJets.timedMatrix alpha gamma u0 i j) ∧
  (∀ (alpha gamma u0 : ℝ) (i j : Fin 5),
    fderiv ℝ (fun x => MvPolynomial.eval x (NeuralJets.frozenJets i))
      (NeuralJets.point alpha gamma u0) (Pi.single (⟨j.val,by omega⟩ : Fin 10) 1) =
        NeuralJets.frozenMatrix alpha gamma u0 i j) ∧
  (∀ (alpha gamma u0 t : ℝ) (y : Fin 5 → ℝ),
    (fun i : Fin 5 => MvPolynomial.eval (NeuralJets.augmentedState alpha gamma u0 t y)
      (NeuralJets.timedField (⟨i.val,by omega⟩ : Fin 10))) =
        NeuralJets.sourceScalarRates alpha gamma u0 t y) ∧
  (∀ t : ℝ, HasDerivAt (fun s : ℝ => Real.cos (2*s+Real.pi/2))
    (-2*Real.sin (2*t+Real.pi/2)) t ∧
    HasDerivAt (fun s : ℝ => Real.sin (2*s+Real.pi/2))
    (2*Real.cos (2*t+Real.pi/2)) t)

def RecoveryAndProbeFace : Prop :=
  (∀ (X I : Type) (Y : I → Type) (read : (i : I) → X → Y i) (x z : X),
    witness read x ≠ witness read z ↔ ∃ i, read i x ≠ read i z) ∧
  (∀ (X Y : Type) (E : X → Y) (s : Setoid X),
    (∀ x y, E x = E y → s.r x y) →
    ∃ decode : Set.range E → Quotient s, ∀ x, decode ⟨E x,⟨x,rfl⟩⟩ = Quotient.mk s x) ∧
  (∀ (G C M U H : Type) (classOf packet : G → C)
    (compile : C → M) (generate : G → U → H) (execute : M → U → H),
    (∀ g, packet g = classOf g) →
    (∀ g u, execute (compile (classOf g)) u = generate g u) →
    ∀ g u, execute (compile (packet g)) u = generate g u) ∧
  (∀ (C L : Type) (c : C) (a b : L), a ≠ b → (c,a) ≠ (c,b)) ∧
  (∀ (X : Type) (s : Setoid X) (step : X → X) (U : UniverseOn X s step),
    ∀ n, iterate step n U.fixed_state ∈ U.descendants ∧
      s.r (iterate step n U.fixed_state) U.fixed_state) ∧
  (∀ (X Q P Z : Type) (S : Set X) (q : X → Q) (read : P → X → Z),
    ¬ admittedQuery S q →
    (∀ x ∈ S, ∀ y ∈ S, q x ≠ q y → ∃ p, read p x ≠ read p y) →
    ∃ p, usefulProbe S q read p) ∧
  (∀ (X Q P Z : Type) (S : Set X) (q : X → Q) (read : P → X → Z) (p : P),
    usefulProbe S q read p → ∃ x ∈ S, incorporate S (read p) (read p x) ⊂ S) ∧
  (∀ (X Z : Type) (S : Set X) (read : X → Z) (value : Z) (x : X),
    x ∈ incorporate S read value ↔ x ∈ S ∧ read x = value)

end CertificationSuccessor

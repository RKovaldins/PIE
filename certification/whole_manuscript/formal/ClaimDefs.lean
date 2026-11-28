import Mathlib.Tactic
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.Dual.Defs
import Mathlib.Topology.MetricSpace.Contracting
import Mathlib.Topology.Compactness.Compact
import Mathlib.Analysis.Calculus.FDeriv.Mul

set_option autoImplicit false
set_option maxHeartbeats 4000000

namespace FrozenManuscript

-- S01--S05: the manuscript's types, not extra hypotheses asserting cognition.
structure AdmittedProblem (X Action Query Z : Type) where
  action : Action → X → Option X
  query : Query → X → Z
  admittedWord : List Action → Prop
  scope : X → X → Prop

def Fibre {X Y : Type} (E : X → Y) (y : Y) : Set X := {x | E x = y}

def Recoverable {X Y Z : Type} (E : X → Y) (q : X → Z) : Prop :=
  ∃ g : Set.range E → Z, ∀ x, g ⟨E x, ⟨x, rfl⟩⟩ = q x

def FibreConstant {X Y Z : Type} (E : X → Y) (q : X → Z) : Prop :=
  ∀ x y, E x = E y → q x = q y

def S03_FibreCriterion : Prop := ∀ (X Y Z : Type) (E : X → Y) (q : X → Z),
  Recoverable E q ↔ FibreConstant E q

def actWord {X A : Type} (op : A → X → X) : List A → X → X
  | [], x => x
  | a :: w, x => actWord op w (op a x)

def OperativeEquivalent {X A Q Z : Type} (op : A → X → X)
    (query : Q → X → Z) (x y : X) : Prop :=
  ∀ w q, query q (actWord op w x) = query q (actWord op w y)

structure Residue (X : Type) where
  alternatives : Set X
  requiredComparison : X → X → Prop
  internal : Prop := ∀ x ∈ alternatives, ∀ y ∈ alternatives, requiredComparison x y

-- S06: the exact finite loop, over the declared rational witness carrier.
abbrev V3 := Fin 3 → ℚ
def turnA (x : V3) : V3 := ![-x 1, x 0, x 2]
def turnB (x : V3) : V3 := ![x 0, -x 2, x 1]
def inverseA (x : V3) : V3 := ![x 1, -x 0, x 2]
def inverseB (x : V3) : V3 := ![x 0, x 2, -x 1]
def loopH (x : V3) := inverseB (inverseA (turnB (turnA x)))
def squaredNorm3 (x : V3) := x 0 ^ 2 + x 1 ^ 2 + x 2 ^ 2
def S06_NoncommutingLoop : Prop :=
  (∀ x : V3, loopH x = ![-x 2, x 0, -x 1]) ∧
  loopH ![1,2,3] = ![-3,1,-2] ∧
  squaredNorm3 ![1,2,3] = 14 ∧ squaredNorm3 (loopH ![1,2,3]) = 14 ∧
  (![1,2,3] : V3) 2 ^ 2 = 9 ∧ (loopH ![1,2,3]) 2 ^ 2 = 4

-- S07: arbitrary-length paths, including position-dependent carriers/charts.
def path {V : ℕ → Type} (edge : ∀ i, V i → V (i+1)) : ∀ n, V 0 → V n
  | 0, x => x
  | n+1, x => edge n (path edge n x)

def conjugatedEdge {V W : ℕ → Type} (C : ∀ i, V i ≃ W i)
    (edge : ∀ i, V i → V (i+1)) (i : ℕ) : W i → W (i+1) :=
  fun x => C (i+1) (edge i ((C i).symm x))

def S07_PresentationTransport : Prop :=
  ∀ (V W : ℕ → Type) (C : ∀ i, V i ≃ W i) (edge : ∀ i, V i → V (i+1))
    (n : ℕ) (x : V 0),
    path (conjugatedEdge C edge) n (C 0 x) = C n (path edge n x)

def coordinateEdge {V : ℕ → Type} {B : Type} (h : ∀ i, B ≃ V i)
    (i : ℕ) : V i → V (i+1) := fun x => h (i+1) ((h i).symm x)

def S07_PureCoordinateControl : Prop :=
  ∀ (V : ℕ → Type) (B : Type) (h : ∀ i, B ≃ V i) (n : ℕ) (x : V 0),
    h 0 ((h n).symm (path (coordinateEdge h) n x)) = x

def S08_NecessaryTrace : Prop :=
  ∀ (G D C : Type) (evidence : G → D) (classes : G → C) (recover : D → C),
    (∀ g, recover (evidence g) = classes g) →
    ∀ x y, evidence x = evidence y → classes x = classes y

def S09_ConditionalFixedPoint : Prop :=
  ∀ (B : Type) [MetricSpace B] [CompleteSpace B] [Nonempty B]
    (f : B → B) (c : NNReal), ContractingWith c f →
    ∃ p, f p = p ∧ (∀ y, f y = y → y = p) ∧
      ∀ n x, dist (f^[n] x) p ≤ (c : ℝ)^n * dist x p

-- S10: witnesses carry both joint evidence and its comparison family.
structure CrossApertureWitness (X Y : Type) where
  observed : X → Y
  zero : X
  scope : X → X → Prop

def Participates {X Y : Type} (w : CrossApertureWitness X Y) (e : X) :=
  w.observed e ≠ w.observed w.zero

def ClassRecovered {X Y : Type} (w : CrossApertureWitness X Y) :=
  ∀ e x, w.observed x = w.observed e ↔ w.scope x e

def S11_QuotientContinuation : Prop :=
  ∀ (K V W : Type) [Field K] [AddCommGroup V] [Module K V]
    [AddCommGroup W] [Module K W] (E : V →ₗ[K] W) (A : V →ₗ[K] V),
    Recoverable E (fun x => E (A x)) ↔
      ∀ n, E n = 0 → E (A n) = 0

section LinearFrame
variable {K V Act : Type} [Field K] [AddCommGroup V] [Module K V]

def pullWord (A : Act → V →ₗ[K] V) : List Act → Module.Dual K V → Module.Dual K V
  | [], q => q
  | a :: w, q => (pullWord A w q).comp (A a)

def orbitRows (Q : Set (Module.Dual K V)) (A : Act → V →ₗ[K] V) :
    Set (Module.Dual K V) := {r | ∃ q ∈ Q, ∃ w, pullWord A w q = r}

def taskFrame (Q : Set (Module.Dual K V)) (A : Act → V →ₗ[K] V) :=
  Submodule.span K (orbitRows Q A)

def ActionClosed (T : Submodule K (Module.Dual K V)) (A : Act → V →ₗ[K] V) :=
  ∀ a r, r ∈ T → r.comp (A a) ∈ T

def rowStep (A : Act → V →ₗ[K] V) (S : Submodule K (Module.Dual K V)) :=
  S ⊔ ⨆ a, S.map ((A a).dualMap)

def frameStage (Q : Set (Module.Dual K V)) (A : Act → V →ₗ[K] V) :
    ℕ → Submodule K (Module.Dual K V)
  | 0 => Submodule.span K Q
  | n+1 => rowStep A (frameStage Q A n)

end LinearFrame

def S12_LeastFrame : Prop :=
  ∀ (K V Act : Type) [Field K] [AddCommGroup V] [Module K V]
    (Q : Set (Module.Dual K V)) (A : Act → V →ₗ[K] V),
    Q ⊆ taskFrame Q A ∧ ActionClosed (taskFrame Q A) A ∧
    ∀ T : Submodule K (Module.Dual K V), Q ⊆ T → ActionClosed T A → taskFrame Q A ≤ T

def S12_FiniteStabilization : Prop :=
  ∀ (K V Act : Type) [Field K] [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] (Q : Set (Module.Dual K V)) (A : Act → V →ₗ[K] V),
    ∃ k ≤ Module.finrank K V, frameStage Q A (k+1) = frameStage Q A k

def S12_OperativeKernel : Prop :=
  ∀ (K V Act : Type) [Field K] [AddCommGroup V] [Module K V]
    (Q : Set (Module.Dual K V)) (A : Act → V →ₗ[K] V) (x y : V),
    (∀ r ∈ taskFrame Q A, r x = r y) ↔
      ∀ q ∈ Q, ∀ w, pullWord A w q x = pullWord A w q y

def S13_HereditaryRealization : Prop :=
  ∀ (G : Type) (equiv : Setoid G) (generation : ℕ → G),
    (∀ n, equiv.r (generation (n+1)) (generation n)) →
    ∀ n, equiv.r (generation n) (generation 0)

-- S14's inference relation and sorting are explicit, not soundness axioms added
-- to the candidate. The theorem quantifies over the manuscript's hypotheses.
def S14_SoundDerivation : Prop :=
  ∀ (N : Type) (predecessor : N → N → Prop) (claim : N → Prop),
    WellFounded predecessor →
    (∀ n, (∀ p, predecessor p n → claim p) → claim n) → ∀ n, claim n

def evidenceSet {K : Type} {Y : ℕ → Type} (e : ∀ i, K → Y i) (p : K) (n : ℕ) : Set K :=
  {x | ∀ i ≤ n, e i x = e i p}

def S15_CompactProgressiveRecovery : Prop :=
  ∀ (K : Type) [TopologicalSpace K] [CompactSpace K]
    (Y : ℕ → Type) [∀ i, TopologicalSpace (Y i)] [∀ i, T2Space (Y i)]
    (e : ∀ i, K → Y i), (∀ i, Continuous (e i)) →
    (∀ x y, (∀ i, e i x = e i y) → x = y) →
    ∀ p, (⋂ n, evidenceSet e p n) = {p} ∧
      ∀ U : Set K, U ∈ nhds p → ∃ N, ∀ n ≥ N, evidenceSet e p n ⊆ U

-- S16: the full arbitrary-dimensional discrete torus, not a few fixture sizes.
def torusAdjacent (n L : ℕ) (x y : Fin n → ZMod L) : Prop :=
  ∃ i, (y i = x i + 1 ∨ y i = x i - 1) ∧ ∀ j, j ≠ i → y j = x j

noncomputable def cutSize (n L : ℕ) (S : Set (Fin n → ZMod L)) : ℕ :=
  Nat.card {p : (Fin n → ZMod L) × (Fin n → ZMod L) |
    torusAdjacent n L p.1 p.2 ∧ p.1 ∈ S ∧ p.2 ∉ S}

def parityCut (n L : ℕ) : Set (Fin n → ZMod L) :=
  {x | Even (∑ i, (x i).val)}
def slabCut (n L : ℕ) (hn : 0 < n) : Set (Fin n → ZMod L) :=
  {x | (x ⟨0, hn⟩).val < L / 2}

def S16_TorusInterfaces : Prop :=
  ∀ n L : ℕ, (hn : 0 < n) → 4 ≤ L → Even L →
    cutSize n L (parityCut n L) = n * L^n ∧
    cutSize n L (slabCut n L hn) = 2 * L^(n-1) ∧
    Nat.card {x // x ∈ parityCut n L} = L^n / 2 ∧
    Nat.card {x // x ∈ slabCut n L hn} = L^n / 2

def jetMatrix : Matrix (Fin 3) (Fin 5) ℚ :=
  !![1,0,0,0,0; 0,1,0,0,0; 1,1,1,1,1]
def orbitMatrix : Matrix (Fin 5) (Fin 5) ℚ :=
  !![1,2,4,4,4; 0,1,4,12,16; 0,0,2,12,48; 0,0,0,6,48; 0,0,0,0,24]
def nextJetMatrix : Matrix (Fin 4) (Fin 5) ℚ :=
  !![1,0,0,0,0; 0,1,0,0,0; 1,1,1,1,1; 0,1,4,12,16]
def fullJetMatrix : Matrix (Fin 5) (Fin 5) ℚ :=
  !![1,0,0,0,0; 0,1,0,0,0; 1,1,1,1,1; 0,1,4,12,16; 0,0,2,12,48]
def S17_RankProgressions : Prop :=
  jetMatrix.rank = 3 ∧ nextJetMatrix.rank = 4 ∧ fullJetMatrix.rank = 5 ∧
    orbitMatrix.det = 288 ∧ fullJetMatrix.det = 248 ∧
    ∀ k : Fin 5, (orbitMatrix.submatrix (fun i : Fin (k.val+1) =>
      (⟨i.val, by omega⟩ : Fin 5)) id).rank = k.val+1

-- Unboxed results: the polynomial family, parity interrogation, Galois relation.
def familyCoefficients (a b : ℚ) : Fin 5 → ℚ := ![3,2,5-a,a-b,b]
def polynomialValue (c : Fin 5 → ℚ) (z : ℚ) :=
  c 0 + c 1*z + c 2*z^2 + c 3*z^3 + c 4*z^4
def derivativeCoefficients (c : Fin 5 → ℚ) : Fin 5 → ℚ :=
  ![c 1, 2*c 2, 3*c 3, 4*c 4, 0]
def remainderQuery (c : Fin 5 → ℚ) := c 0+2*c 1+4*c 2+4*c 3+4*c 4
def PolynomialClaims : Prop := ∀ a b : ℚ,
  polynomialValue (familyCoefficients a b) 0 = 3 ∧
  polynomialValue (derivativeCoefficients (familyCoefficients a b)) 0 = 2 ∧
  polynomialValue (familyCoefficients a b) 1 = 10 ∧
  remainderQuery (familyCoefficients a b) = 27 ∧
  polynomialValue (familyCoefficients a b) 2 = 27+4*a+8*b ∧
  remainderQuery (derivativeCoefficients (familyCoefficients a b)) = 22+8*a+4*b

def DoorParityClaim : Prop := ∀ gL gR lL lR : Bool,
  Bool.xor lL lR = true →
    Bool.xor gL gR = Bool.xor (Bool.xor (Bool.xor gL lL) (Bool.xor gR lR)) true

def persistenceF {X C : Type} (R : X → C → Prop) (conditions : Set C) : Set X :=
  {x | ∀ c ∈ conditions, R x c}
def persistenceG {X C : Type} (R : X → C → Prop) (objects : Set X) : Set C :=
  {c | ∀ x ∈ objects, R x c}
def GaloisClaim : Prop := ∀ (X C : Type) (R : X → C → Prop) (xs : Set X) (cs : Set C),
  (xs ⊆ persistenceF R cs ↔ cs ⊆ persistenceG R xs) ∧
  persistenceF R (persistenceG R (persistenceF R cs)) = persistenceF R cs ∧
  persistenceG R (persistenceF R (persistenceG R xs)) = persistenceG R xs

end FrozenManuscript

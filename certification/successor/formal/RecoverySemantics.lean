import Mathlib.Logic.Function.Iterate
import Mathlib.Data.Set.Function

set_option autoImplicit false

namespace CertificationSuccessor

universe u v w r

-- T5: the complete admitted route family is an indexed observation, with no
-- assumed existence of an informative route in a particular physical domain.
def witness {X : Type u} {I : Type v} {Y : I → Type w}
    (read : (i : I) → X → Y i) (x : X) := fun i => read i x

theorem participation_iff_route {X : Type u} {I : Type v} {Y : I → Type w}
    (read : (i : I) → X → Y i) (x z : X) :
    witness read x ≠ witness read z ↔ ∃ i, read i x ≠ read i z := by
  classical
  constructor
  · intro h
    by_contra hn
    apply h
    funext i
    by_contra hi
    exact hn ⟨i, hi⟩
  · rintro ⟨i, hi⟩ he
    exact hi (congrFun he i)

theorem joint_null {X : Type u} {I : Type v} {Y : I → Type w}
    (read : (i : I) → X → Y i) (x z : X)
    (h : ∀ i, read i x = read i z) : witness read x = witness read z :=
  funext h

theorem refined_fibre {X : Type u} {Y : Type v} {Z : Type w}
    (E : X → Y) (probe : X → Z) (x : X) :
    {y | (E y, probe y) = (E x, probe x)} =
      {y | E y = E x} ∩ {y | probe y = probe x} := by
  ext y
  simp

theorem refinement_strict_when_separated {X : Type u} {Y : Type v} {Z : Type w}
    (E : X → Y) (probe : X → Z) (x y : X)
    (hE : E y = E x) (hp : probe y ≠ probe x) :
    y ∈ {z | E z = E x} ∧ y ∉ {z | (E z, probe z) = (E x, probe x)} := by
  exact ⟨hE, fun h => hp (congrArg Prod.snd h)⟩

theorem exact_class_iff_fibre {X : Type u} {Y : Type v}
    (E : X → Y) (s : Setoid X) :
    (∀ x y, E x = E y ↔ s.r x y) ↔
      ∀ y, {x | E x = E y} = {x | s.r x y} := by
  constructor
  · intro h y
    ext x
    exact h x y
  · intro h x y
    exact Set.ext_iff.mp (h y) x

-- This is sufficient recovery of the specified class, without requiring an
-- inverse of E or equating a class with a unique source occurrence.
theorem recover_class_from_evidence {X : Type u} {Y : Type v}
    (E : X → Y) (s : Setoid X)
    (h : ∀ x y, E x = E y → s.r x y) :
    ∃ decode : Set.range E → Quotient s,
      ∀ x, decode ⟨E x, ⟨x, rfl⟩⟩ = Quotient.mk s x := by
  classical
  let decode : Set.range E → Quotient s := fun y =>
    Quotient.mk s (Classical.choose y.property)
  refine ⟨decode, ?_⟩
  intro x
  apply Quotient.sound
  exact h _ x (Classical.choose_spec (show ∃ z, E z = E x from ⟨x, rfl⟩))

-- T6: compiler fidelity is a premise about admitted execution histories.
-- The later actual-code refinement obligation is kept separate.
theorem faithful_recovery_compile {G : Type u} {C : Type v} {M : Type w}
    {U : Type r} {H : Type*} (classOf : G → C) (packet : G → C)
    (compile : C → M) (generate : G → U → H) (execute : M → U → H)
    (recovery : ∀ g, packet g = classOf g)
    (fidelity : ∀ g u, execute (compile (classOf g)) u = generate g u) :
    ∀ g u, execute (compile (packet g)) u = generate g u := by
  intro g u
  rw [recovery]
  exact fidelity g u

-- T8: operative class and lineage occurrence are distinct coordinates.
theorem lineage_pair_distinguishes {C : Type u} {L : Type v}
    (c : C) (a b : L) (hab : a ≠ b) : (c, a) ≠ (c, b) := by
  intro h
  exact hab (congrArg Prod.snd h)

theorem lineage_projection_erases {C : Type u} {L : Type v}
    (c : C) (a b : L) : Prod.fst (c, a) = Prod.fst (c, b) := rfl

-- T9: all fields of the recovery state participate in the equivalence.
structure RecoveryState (G L R C : Type*) where
  generator : G
  lineage : L
  residue : R
  composition : C

def iterate {X : Type u} (f : X → X) : Nat → X → X
  | 0, x => x
  | n+1, x => f (iterate f n x)

theorem fixed_class_future {X : Type u} (s : Setoid X) (f : X → X)
    (compatible : ∀ x y, s.r x y → s.r (f x) (f y))
    (x : X) (closed : s.r (f x) x) : ∀ n, s.r (iterate f n x) x := by
  intro n
  induction n with
  | zero => exact s.refl x
  | succ n ih => exact s.trans (compatible _ _ ih) closed

-- T11: the stipulated formal type supplies closure data. It does not assert
-- that any physical universe instantiates that data.
structure UniverseOn (X : Type u) (s : Setoid X) (step : X → X) where
  descendants : Set X
  initial : X
  initial_mem : initial ∈ descendants
  internal_generation : ∀ x ∈ descendants, step x ∈ descendants
  update_compatible : ∀ x y, s.r x y → s.r (step x) (step y)
  fixed_state : X
  fixed_mem : fixed_state ∈ descendants
  closure : s.r (step fixed_state) fixed_state

theorem universe_future_closed {X : Type u} {s : Setoid X} {step : X → X}
    (U : UniverseOn X s step) :
    ∀ n, iterate step n U.fixed_state ∈ U.descendants ∧
      s.r (iterate step n U.fixed_state) U.fixed_state := by
  intro n
  constructor
  · induction n with
    | zero => exact U.fixed_mem
    | succ n ih => exact U.internal_generation _ ih
  · exact fixed_class_future s step U.update_compatible U.fixed_state U.closure n

#print axioms participation_iff_route
#print axioms recover_class_from_evidence
#print axioms faithful_recovery_compile
#print axioms fixed_class_future
#print axioms universe_future_closed

end CertificationSuccessor

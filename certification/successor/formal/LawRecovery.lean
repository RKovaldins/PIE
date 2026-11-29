import RecoverySemantics
import Mathlib.Data.List.Basic

set_option autoImplicit false

namespace CertificationSuccessor.LawRecovery

-- The four faces are not a role inventory: composition, ordered ancestry and
-- residue links remain coordinates of the complete second-order observation.
structure Trace (R C P U : Type) where
  roles : R
  composition : C
  provenance : P
  residue : U
  deriving DecidableEq

def operativeSetoid {L A H : Type} (history : L → A → H) : Setoid L where
  r x y := ∀ a, history x a = history y a
  iseqv := ⟨fun _ _ => rfl, fun h a => (h a).symm,
    fun h k a => (h a).trans (k a)⟩

-- This is the actual sufficient-composition premise of T10, expressed on
-- complete traces. It does not assume that recovery already returned a law.
theorem sorted_trace_separates {L A H R C P U S : Type}
    (history : L → A → H) (trace : L → Trace R C P U)
    (sort : Trace R C P U → S)
    (preserves_roles : ∀ x y, sort (trace x) = sort (trace y) →
      (trace x).roles = (trace y).roles)
    (preserves_composition : ∀ x y, sort (trace x) = sort (trace y) →
      (trace x).composition = (trace y).composition)
    (preserves_provenance : ∀ x y, sort (trace x) = sort (trace y) →
      (trace x).provenance = (trace y).provenance)
    (preserves_residue : ∀ x y, sort (trace x) = sort (trace y) →
      (trace x).residue = (trace y).residue)
    (sufficient : ∀ x y, trace x = trace y → ∀ a, history x a = history y a) :
    ∀ x y, sort (trace x) = sort (trace y) →
      (operativeSetoid history).r x y := by
  intro x y h
  apply sufficient x y
  cases hx : trace x with
  | mk r c p u =>
    cases hy : trace y with
    | mk r' c' p' u' =>
      have hr := preserves_roles x y h
      have hc := preserves_composition x y h
      have hp := preserves_provenance x y h
      have hu := preserves_residue x y h
      simp only [hx, hy] at hr hc hp hu
      cases hr; cases hc; cases hp; cases hu
      rfl

theorem recover_law_class {L A H R C P U S : Type}
    (history : L → A → H) (trace : L → Trace R C P U)
    (sort : Trace R C P U → S)
    (roles : ∀ x y, sort (trace x) = sort (trace y) → (trace x).roles = (trace y).roles)
    (composition : ∀ x y, sort (trace x) = sort (trace y) →
      (trace x).composition = (trace y).composition)
    (provenance : ∀ x y, sort (trace x) = sort (trace y) →
      (trace x).provenance = (trace y).provenance)
    (residue : ∀ x y, sort (trace x) = sort (trace y) → (trace x).residue = (trace y).residue)
    (sufficient : ∀ x y, trace x = trace y → ∀ a, history x a = history y a) :
    ∃ decode : Set.range (sort ∘ trace) → Quotient (operativeSetoid history),
      ∀ law, decode ⟨sort (trace law), ⟨law, rfl⟩⟩ =
        Quotient.mk (operativeSetoid history) law := by
  exact CertificationSuccessor.recover_class_from_evidence (sort ∘ trace)
    (operativeSetoid history)
    (sorted_trace_separates history trace sort roles composition provenance residue sufficient)

-- An unresolved law is kept precisely when its actual trace agrees. Every
-- observationally indistinguishable alternative survives; none is guessed away.
def lawFibre {L S : Type} (observe : L → S) (actual : L) : Set L :=
  {law | observe law = observe actual}

theorem fibre_retains_all {L S : Type} (observe : L → S) (actual law : L) :
    law ∈ lawFibre observe actual ↔ observe law = observe actual := Iff.rfl

theorem essential_role_requires_trace {L S A H : Type}
    (observe : L → S) (history : L → A → H)
    (sufficient : ∀ x y, observe x = observe y → ∀ a, history x a = history y a)
    (x y : L) (essential : ∃ a, history x a ≠ history y a) : observe x ≠ observe y := by
  intro h
  obtain ⟨a, ha⟩ := essential
  exact ha (sufficient x y h a)

-- Concrete composition separator. The same inventory {increment,double}
-- permits two different laws. This uses operations, not labels or word counts.
def orderedHistory (reverse : Bool) (x : ℕ) : ℕ :=
  if reverse then 2*x+1 else 2*(x+1)

theorem inventory_is_insufficient :
    orderedHistory false 0 ≠ orderedHistory true 0 := by decide

-- Residue ancestry supplies the next input; erasing/reordering it is an
-- observable loss whenever the source recurrence distinguishes those inputs.
theorem residue_descent {T U : Type} (step : T → U → T)
    (theoremAt : ℕ → T) (residueAt : ℕ → U)
    (descent : ∀ n, theoremAt (n+1) = step (theoremAt n) (residueAt n)) :
    ∀ n, (theoremAt (n+1), residueAt n) =
      (step (theoremAt n) (residueAt n), residueAt n) := by
  intro n
  rw [descent]

#print axioms recover_law_class
#print axioms essential_role_requires_trace
#print axioms inventory_is_insufficient
end CertificationSuccessor.LawRecovery

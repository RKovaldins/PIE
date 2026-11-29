import SuccessorTarget
import LawRecovery
import FiniteProbe

set_option autoImplicit false
namespace CertificationSuccessor

-- Explicit stronger target; the preceding accepted target is retained intact.
def LawRecoveryFace : Prop :=
  (∀ (L A H R C P U S : Type) (history : L → A → H)
    (trace : L → LawRecovery.Trace R C P U) (sort : LawRecovery.Trace R C P U → S),
    (∀ x y, sort (trace x) = sort (trace y) → (trace x).roles = (trace y).roles) →
    (∀ x y, sort (trace x) = sort (trace y) → (trace x).composition = (trace y).composition) →
    (∀ x y, sort (trace x) = sort (trace y) → (trace x).provenance = (trace y).provenance) →
    (∀ x y, sort (trace x) = sort (trace y) → (trace x).residue = (trace y).residue) →
    (∀ x y, trace x = trace y → ∀ a, history x a = history y a) →
    ∃ decode : Set.range (sort ∘ trace) → Quotient (LawRecovery.operativeSetoid history),
      ∀ law, decode ⟨sort (trace law), ⟨law,rfl⟩⟩ =
        Quotient.mk (LawRecovery.operativeSetoid history) law) ∧
  (∀ (L S A H : Type) (observe : L → S) (history : L → A → H),
    (∀ x y, observe x = observe y → ∀ a, history x a = history y a) →
    ∀ x y, (∃ a, history x a ≠ history y a) → observe x ≠ observe y) ∧
  (LawRecovery.orderedHistory false 0 ≠ LawRecovery.orderedHistory true 0) ∧
  (∀ (T U : Type) (step : T → U → T) (theoremAt : ℕ → T) (residueAt : ℕ → U),
    (∀ n, theoremAt (n+1) = step (theoremAt n) (residueAt n)) →
    ∀ n, (theoremAt (n+1),residueAt n) =
      (step (theoremAt n) (residueAt n),residueAt n))

def FiniteProbeFace : Prop :=
  (∀ (X P Z Q : Type) [DecidableEq Z] (read : P → X → Z) (q : X → Q)
    (actual : X) (ps : List P) (candidates : List X), actual ∈ candidates →
    (∀ x ∈ candidates, ∀ y ∈ candidates, q x ≠ q y →
      ∃ p ∈ ps, read p x ≠ read p y) →
    ∀ x ∈ FiniteProbe.run read actual ps candidates, q x = q actual) ∧
  (∀ (X P Z Q : Type) [Fintype X] (read : P → X → Z) (q : X → Q) (S : Set X),
    (∀ x ∈ S, ∀ y ∈ S, q x ≠ q y → ∃ p, read p x ≠ read p y) →
    ∃ ps : List P, ∀ x ∈ S, ∀ y ∈ S, q x ≠ q y →
      ∃ p ∈ ps, read p x ≠ read p y) ∧
  (∀ (X P Z : Type) [DecidableEq Z] (read : P → X → Z) (actual x : X)
    (ps : List P) (candidates : List X),
    x ∈ FiniteProbe.run read actual ps candidates ↔
      x ∈ candidates ∧ ∀ p ∈ ps, read p x = read p actual) ∧
  (Function.Injective (fun p => (FiniteProbe.policyRead false p,FiniteProbe.policyRead true p))) ∧
  (∀ actual : FiniteProbe.Policy,
    FiniteProbe.run FiniteProbe.policyRead actual [false,true]
      [.safety,.danger,.left,.right] = [actual])

def BindingClosureFace : Prop := SuccessorFormalFace ∧ LawRecoveryFace ∧ FiniteProbeFace
end CertificationSuccessor

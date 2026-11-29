import InquirySemantics
import Mathlib.Data.Finset.Prod

set_option autoImplicit false

namespace CertificationSuccessor.FiniteProbe

-- A finite, jointly executable probe schedule; each actual response is used
-- before the next step. The mechanism/reset/transport premise binds `read`.
def run {X P Z : Type} [DecidableEq Z] (read : P → X → Z)
    (actual : X) : List P → List X → List X
  | [], candidates => candidates
  | p :: ps, candidates => run read actual ps
      (candidates.filter fun x => read p x == read p actual)

theorem mem_run {X P Z : Type} [DecidableEq Z] (read : P → X → Z)
    (actual x : X) (ps : List P) (candidates : List X) :
    x ∈ run read actual ps candidates ↔
      x ∈ candidates ∧ ∀ p ∈ ps, read p x = read p actual := by
  induction ps generalizing candidates with
  | nil => simp [run]
  | cons p ps ih =>
    simp only [run, ih, List.mem_filter, beq_iff_eq, List.mem_cons]
    aesop

theorem truth_survives {X P Z : Type} [DecidableEq Z] (read : P → X → Z)
    (actual : X) (ps : List P) (candidates : List X) (h : actual ∈ candidates) :
    actual ∈ run read actual ps candidates :=
  (mem_run read actual actual ps candidates).mpr ⟨h, fun _ _ => rfl⟩

theorem finite_target_isolation {X P Z Q : Type} [DecidableEq Z]
    (read : P → X → Z) (q : X → Q) (actual : X)
    (ps : List P) (candidates : List X) (ha : actual ∈ candidates)
    (separates : ∀ x ∈ candidates, ∀ y ∈ candidates,
      q x ≠ q y → ∃ p ∈ ps, read p x ≠ read p y) :
    ∀ x ∈ run read actual ps candidates, q x = q actual := by
  intro x hx
  obtain ⟨hxc, hreads⟩ := (mem_run read actual x ps candidates).mp hx
  by_contra hq
  obtain ⟨p, hp, hd⟩ := separates x hxc actual ha hq
  exact hd (hreads p hp)

-- Finite candidates suffice even when the admitted probe type is infinite:
-- choose one separator per target-distinct pair, then execute that finite list.
theorem finite_separating_schedule {X P Z Q : Type} [Fintype X]
    (read : P → X → Z) (q : X → Q) (S : Set X)
    (separates : ∀ x ∈ S, ∀ y ∈ S, q x ≠ q y → ∃ p, read p x ≠ read p y) :
    ∃ ps : List P, ∀ x ∈ S, ∀ y ∈ S, q x ≠ q y →
      ∃ p ∈ ps, read p x ≠ read p y := by
  classical
  let pairs : Finset (X × X) := Finset.univ.filter fun xy =>
    xy.1 ∈ S ∧ xy.2 ∈ S ∧ q xy.1 ≠ q xy.2
  have hpairs : ∀ xy ∈ pairs, ∃ p, read p xy.1 ≠ read p xy.2 := by
    intro xy hxy
    have h := (Finset.mem_filter.mp hxy).2
    exact separates xy.1 h.1 xy.2 h.2.1 h.2.2
  let selected (xy : {a // a ∈ pairs}) : P := Classical.choose (hpairs xy.1 xy.2)
  refine ⟨(Finset.univ.image selected).toList, ?_⟩
  intro x hx y hy hq
  have hm : (x,y) ∈ pairs := Finset.mem_filter.mpr ⟨Finset.mem_univ _, hx, hy, hq⟩
  refine ⟨selected ⟨(x,y), hm⟩, ?_, Classical.choose_spec (hpairs (x,y) hm)⟩
  simp only [Finset.mem_toList, Finset.mem_image]
  exact ⟨⟨(x,y),hm⟩, Finset.mem_univ _, rfl⟩

inductive Policy where
  | safety | danger | left | right
  deriving DecidableEq

def policyRead : Bool → Policy → Bool
  | safe, .safety => safe
  | safe, .danger => !safe
  | _, .left => false
  | _, .right => true

theorem four_policy_table :
    (policyRead false .safety, policyRead true .safety) = (false,true) ∧
    (policyRead false .danger, policyRead true .danger) = (true,false) ∧
    (policyRead false .left, policyRead true .left) = (false,false) ∧
    (policyRead false .right, policyRead true .right) = (true,true) := by decide

theorem policy_joint_read_injective :
    Function.Injective (fun p => (policyRead false p, policyRead true p)) := by
  intro x y h
  cases x <;> cases y <;> simp_all [policyRead]

theorem policy_execution (actual : Policy) :
    run policyRead actual [false,true] [.safety,.danger,.left,.right] = [actual] := by
  cases actual <;> decide

#print axioms finite_target_isolation
#print axioms finite_separating_schedule
#print axioms policy_execution
end CertificationSuccessor.FiniteProbe

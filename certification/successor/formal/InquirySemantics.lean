import ClaimDefs
import Mathlib.LinearAlgebra.Dual.Lemmas

set_option autoImplicit false

namespace CertificationSuccessor

-- The previously open strict-inclusion face of C35.
theorem strict_frame_exposes_direction {K V : Type} [Field K]
    [AddCommGroup V] [Module K V] [FiniteDimensional K V]
    (S T : Submodule K (Module.Dual K V)) (h : S < T) :
    ∃ r ∈ T, ∃ x : V, (∀ q ∈ S, q x = 0) ∧ r x ≠ 0 := by
  classical
  have he : ∃ r ∈ T, r ∉ S := by
    by_contra hn
    push_neg at hn
    exact h.not_ge hn
  obtain ⟨r, hrT, hrS⟩ := he
  have ha : r ∉ S.dualCoannihilator.dualAnnihilator := by
    rwa [Subspace.dualCoannihilator_dualAnnihilator_eq]
  simp only [Submodule.mem_dualAnnihilator] at ha
  push_neg at ha
  obtain ⟨x, hx, hxr⟩ := ha
  exact ⟨r, hrT, x, (Submodule.mem_dualCoannihilator x).mp hx, hxr⟩

section Probe
variable {X Y Z Q P : Type}

def admittedQuery (S : Set X) (q : X → Q) : Prop :=
  ∀ x ∈ S, ∀ y ∈ S, q x = q y

def usefulProbe (S : Set X) (q : X → Q) (read : P → X → Z) (p : P) : Prop :=
  ∃ x ∈ S, ∃ y ∈ S, q x ≠ q y ∧ read p x ≠ read p y

def incorporate (S : Set X) (read : X → Z) (value : Z) : Set X :=
  {x | x ∈ S ∧ read x = value}

-- C34: if the admitted probe family separates every task-distinct pair,
-- a still-ambiguous undertaking supplies an informative next probe.
theorem informative_probe_exists (S : Set X) (q : X → Q) (read : P → X → Z)
    (ambiguous : ¬ admittedQuery S q)
    (separates : ∀ x ∈ S, ∀ y ∈ S, q x ≠ q y → ∃ p, read p x ≠ read p y) :
    ∃ p, usefulProbe S q read p := by
  classical
  unfold admittedQuery at ambiguous
  push_neg at ambiguous
  obtain ⟨x, hx, y, hy, hq⟩ := ambiguous
  obtain ⟨p, hp⟩ := separates x hx y hy hq
  exact ⟨p, x, hx, y, hy, hq, hp⟩

theorem incorporation_preserves_truth (S : Set X) (read : X → Z)
    (x : X) (hx : x ∈ S) : x ∈ incorporate S read (read x) := ⟨hx, rfl⟩

theorem incorporation_preserves_all_compatible (S : Set X) (read : X → Z)
    (value : Z) (x : X) :
    x ∈ incorporate S read value ↔ x ∈ S ∧ read x = value := Iff.rfl

theorem incompatible_returns_disjoint (S : Set X) (read : X → Z)
    (a b : Z) (hab : a ≠ b) : Disjoint (incorporate S read a) (incorporate S read b) := by
  rw [Set.disjoint_left]
  intro x hx hy
  exact hab (hx.2.symm.trans hy.2)

theorem useful_probe_refines (S : Set X) (q : X → Q) (read : P → X → Z) (p : P)
    (hp : usefulProbe S q read p) :
    ∃ x ∈ S, incorporate S (read p) (read p x) ⊂ S := by
  obtain ⟨x, hx, y, hy, _, hxy⟩ := hp
  refine ⟨x, hx, ?_⟩
  apply Set.ssubset_iff_subset_ne.mpr
  refine ⟨fun z hz => hz.1, ?_⟩
  intro he
  have hm : y ∈ incorporate S (read p) (read p x) := he.symm ▸ hy
  exact hxy hm.2.symm

end Probe

#print axioms strict_frame_exposes_direction
#print axioms informative_probe_exists
#print axioms useful_probe_refines
end CertificationSuccessor

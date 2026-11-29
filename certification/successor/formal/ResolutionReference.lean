import Mathlib.Tactic

set_option autoImplicit false
namespace CertificationSuccessor.ResolutionReference

universe u v w

-- One upstream reference is fixed for the entire resolution family.
def nullFibre {E : Type u} {Y : Type v} (read : E → Y) (reference : E) : Set E :=
  {e | read e = read reference}

theorem reference_transport {E : Type u} {F : Type v} {C : Type w}
    (fine : E → F) (coarse : E → C) (coarsen : F → C)
    (compatible : ∀ e, coarse e = coarsen (fine e)) (reference : E) :
    coarsen (fine reference) = coarse reference := (compatible reference).symm

theorem null_fibre_inclusion {E : Type u} {F : Type v} {C : Type w}
    (fine : E → F) (coarse : E → C) (coarsen : F → C)
    (compatible : ∀ e, coarse e = coarsen (fine e)) (reference : E) :
    nullFibre fine reference ⊆ nullFibre coarse reference := by
  intro e he
  change coarse e = coarse reference
  change fine e = fine reference at he
  rw [compatible e, compatible reference, he]

-- Existing numerical zeros can be used when both readings bind that reference.
theorem zero_transport_from_reference {E : Type u} {F : Type v} {C : Type w}
    [Zero F] [Zero C] (fine : E → F) (coarse : E → C) (coarsen : F → C)
    (compatible : ∀ e, coarse e = coarsen (fine e)) (reference : E)
    (fine_reference : fine reference = 0) (coarse_reference : coarse reference = 0) :
    coarsen 0 = 0 := by
  rw [← fine_reference, reference_transport fine coarse coarsen compatible reference,
    coarse_reference]

-- In additive observation spaces, centering constructs the binding. It is an
-- invertible output-coordinate translation, preserving every evidence fibre.
def centered {E : Type u} {Y : Type v} [AddGroup Y]
    (read : E → Y) (reference e : E) : Y := read e - read reference

def centeredCoarsening {F : Type v} {C : Type w} [AddGroup F] [AddGroup C]
    (coarsen : F → C) (fineReference : F) (coarseReference : C) (y : F) : C :=
  coarsen (y + fineReference) - coarseReference

theorem centered_reference_zero {E : Type u} {Y : Type v} [AddGroup Y]
    (read : E → Y) (reference : E) : centered read reference reference = 0 := by
  exact sub_self (read reference)

theorem centering_preserves_evidence {E : Type u} {Y : Type v} [AddGroup Y]
    (read : E → Y) (reference x y : E) :
    centered read reference x = centered read reference y ↔ read x = read y := by
  simp only [centered, sub_left_inj]

theorem centered_null_iff {E : Type u} {Y : Type v} [AddGroup Y]
    (read : E → Y) (reference e : E) :
    centered read reference e = 0 ↔ e ∈ nullFibre read reference := by
  simp only [centered, sub_eq_zero, nullFibre, Set.mem_setOf_eq]

theorem centered_coarsening_preserves_zero {E : Type u} {F : Type v} {C : Type w}
    [AddGroup F] [AddGroup C] (fine : E → F) (coarse : E → C) (coarsen : F → C)
    (compatible : ∀ e, coarse e = coarsen (fine e)) (reference : E) :
    centeredCoarsening coarsen (fine reference) (coarse reference) 0 = 0 := by
  simp only [centeredCoarsening, zero_add, ← compatible reference, sub_self]

theorem centered_compatibility {E : Type u} {F : Type v} {C : Type w}
    [AddGroup F] [AddGroup C] (fine : E → F) (coarse : E → C) (coarsen : F → C)
    (compatible : ∀ e, coarse e = coarsen (fine e)) (reference e : E) :
    centered coarse reference e = centeredCoarsening coarsen
      (fine reference) (coarse reference) (centered fine reference e) := by
  simp only [centered, centeredCoarsening, sub_add_cancel, compatible e]

theorem centered_kernel_inclusion {E : Type u} {F : Type v} {C : Type w}
    [AddGroup F] [AddGroup C] (fine : E → F) (coarse : E → C) (coarsen : F → C)
    (compatible : ∀ e, coarse e = coarsen (fine e)) (reference : E) :
    {e | centered fine reference e = 0} ⊆ {e | centered coarse reference e = 0} := by
  intro e he
  rw [Set.mem_setOf_eq, centered_null_iff] at he ⊢
  exact null_fibre_inclusion fine coarse coarsen compatible reference he

-- The source threshold model supplies the same inclusion directly.
theorem threshold_null_inclusion {E : Type u} (magnitude : E → ℝ)
    (fineNull coarseNull : Set E) (epsilon delta : ℝ)
    (fine_definition : ∀ e, e ∈ fineNull ↔ magnitude e < epsilon)
    (coarse_definition : ∀ e, e ∈ coarseNull ↔ magnitude e < delta)
    (ordered : epsilon < delta) : fineNull ⊆ coarseNull := by
  intro e he
  exact (coarse_definition e).mpr (((fine_definition e).mp he).trans ordered)

#print axioms reference_transport
#print axioms centered_reference_zero
#print axioms null_fibre_inclusion
#print axioms zero_transport_from_reference
#print axioms centering_preserves_evidence
#print axioms centered_coarsening_preserves_zero
#print axioms centered_compatibility
#print axioms centered_kernel_inclusion
#print axioms threshold_null_inclusion
end CertificationSuccessor.ResolutionReference

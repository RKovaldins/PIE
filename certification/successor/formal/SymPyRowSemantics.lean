import ConstructorRefinement

set_option autoImplicit false
set_option maxHeartbeats 4000000

noncomputable section
namespace CertificationSuccessor.SymPyRowSemantics

variable {K V I : Type} [Field K] [AddCommGroup V] [Module K V]
  [DecidableEq I]

def rowSpan (rows : I → V) : Submodule K V := Submodule.span K (Set.range rows)

theorem row_mem (rows : I → V) (i : I) : rows i ∈ rowSpan (K := K) rows :=
  Submodule.subset_span ⟨i,rfl⟩

theorem update_span_le (rows : I → V) (i : I) (v : V)
    (hv : v ∈ rowSpan (K := K) rows) :
    rowSpan (K := K) (Function.update rows i v) ≤ rowSpan (K := K) rows := by
  apply Submodule.span_le.mpr
  rintro _ ⟨j,rfl⟩
  by_cases h : j=i
  · subst j
    simpa using hv
  · simpa [Function.update_of_ne h] using row_mem (K := K) rows j

theorem update_span_eq (rows : I → V) (i : I) (v : V)
    (hv : v ∈ rowSpan (K := K) rows)
    (hi : rows i ∈ rowSpan (K := K) (Function.update rows i v)) :
    rowSpan (K := K) (Function.update rows i v) = rowSpan (K := K) rows := by
  apply le_antisymm (update_span_le rows i v hv)
  apply Submodule.span_le.mpr
  rintro _ ⟨j,rfl⟩
  by_cases h : j=i
  · subst j; exact hi
  · have hj := row_mem (K := K) (Function.update rows i v) j
    simpa [Function.update_of_ne h] using hj

-- These are the actual arithmetic row primitives used by the rational branches
-- of SymPy's _row_reduce_list, sdm_irref, and sdm_rref_den. No hypothesis
-- asserting row-space correctness is an input to their proofs.
theorem scale_preserves_span (rows : I → V) (i : I) (c : K) (hc : c≠0) :
    rowSpan (K := K) (Function.update rows i (c • rows i)) = rowSpan (K := K) rows := by
  apply update_span_eq
  · exact Submodule.smul_mem _ c (row_mem rows i)
  · have h := Submodule.smul_mem
      (rowSpan (K := K) (Function.update rows i (c • rows i))) c⁻¹
      (row_mem (K := K) (Function.update rows i (c • rows i)) i)
    simpa [smul_smul,hc] using h

theorem cross_cancel_preserves_span (rows : I → V) (i j : I)
    (hij : i≠j) (a b : K) (ha : a≠0) :
    rowSpan (K := K) (Function.update rows i (a • rows i - b • rows j)) =
      rowSpan (K := K) rows := by
  apply update_span_eq
  · exact Submodule.sub_mem _ (Submodule.smul_mem _ a (row_mem rows i))
      (Submodule.smul_mem _ b (row_mem rows j))
  · let next := Function.update rows i (a • rows i - b • rows j)
    have hi : next i ∈ rowSpan (K := K) next := row_mem next i
    have hj : rows j ∈ rowSpan (K := K) next := by
      simpa [next,Function.update_of_ne hij.symm] using row_mem (K := K) next j
    have h := Submodule.smul_mem (rowSpan (K := K) next) a⁻¹
      (Submodule.add_mem _ hi (Submodule.smul_mem _ b hj))
    have recover : a⁻¹ • (next i + b • rows j)=rows i := by
      simp [next,smul_smul,ha]
    rw [recover] at h
    exact h

theorem reindex_preserves_span (rows : I → V) (e : I ≃ I) :
    rowSpan (K := K) (rows ∘ e) = rowSpan (K := K) rows := by
  unfold rowSpan
  congr 1
  ext v
  constructor
  · rintro ⟨i,rfl⟩
    exact ⟨e i,rfl⟩
  · rintro ⟨i,rfl⟩
    exact ⟨e.symm i,by simp [Function.comp_def]⟩

-- The sparse fraction-free implementation stores a common nonzero denominator.
-- Its raw update is (p*old - b*pivot)/d. Normalizing by the new denominator p
-- gives exactly the Gauss-Jordan update of the normalized old row.
theorem fraction_free_normalized_update (old pivot : V) (p b d : K)
    (hp : p≠0) (hd : d≠0) :
    p⁻¹ • (d⁻¹ • (p • old - b • pivot)) =
      d⁻¹ • old - (b/d) • (p⁻¹ • pivot) := by
  simp only [smul_sub,smul_smul,div_eq_mul_inv]
  congr 1 <;> congr 1 <;> field_simp

theorem denominator_update (old p : K) (h : old≠0) : old*p/old=p := by
  field_simp

inductive RowStep (K I : Type) [Zero K] where
  | scale (i : I) (c : K) (nonzero : c≠0)
  | cancel (i j : I) (distinct : i≠j) (a b : K) (nonzero : a≠0)
  | permute (e : I ≃ I)

def runStep (rows : I → V) : RowStep K I → I → V
  | .scale i c _ => Function.update rows i (c • rows i)
  | .cancel i j _ a b _ => Function.update rows i (a • rows i - b • rows j)
  | .permute e => rows ∘ e

theorem step_preserves_span (rows : I → V) (s : RowStep K I) :
    rowSpan (K := K) (runStep rows s) = rowSpan (K := K) rows := by
  cases s with
  | scale i c hc => exact scale_preserves_span rows i c hc
  | cancel i j hij a b ha => exact cross_cancel_preserves_span rows i j hij a b ha
  | permute e => exact reindex_preserves_span rows e

def runSteps (rows : I → V) (steps : List (RowStep K I)) : I → V :=
  steps.foldl runStep rows

theorem every_row_program_preserves_span (rows : I → V) (steps : List (RowStep K I)) :
    rowSpan (K := K) (runSteps rows steps) = rowSpan (K := K) rows := by
  induction steps generalizing rows with
  | nil => rfl
  | cons s rest ih =>
    change rowSpan (K := K) (runSteps (runStep rows s) rest) = rowSpan (K := K) rows
    rw [ih,step_preserves_span]

theorem zero_reading_iff_span_le_ker {W : Type} [AddCommGroup W] [Module K W]
    (rows : I → V) (read : V →ₗ[K] W) :
    (∀ i,read (rows i)=0) ↔ rowSpan (K := K) rows ≤ LinearMap.ker read := by
  rw [rowSpan,Submodule.span_le]
  constructor
  · intro h v hv
    rcases hv with ⟨i,rfl⟩
    exact h i
  · intro h i
    exact h ⟨i,rfl⟩

theorem every_row_program_preserves_equations {W : Type} [AddCommGroup W] [Module K W]
    (rows : I → V) (steps : List (RowStep K I)) (read : V →ₗ[K] W) :
    (∀ i,read (runSteps rows steps i)=0) ↔ (∀ i,read (rows i)=0) := by
  rw [zero_reading_iff_span_le_ker,zero_reading_iff_span_le_ker,
    every_row_program_preserves_span]

#print axioms every_row_program_preserves_span
#print axioms fraction_free_normalized_update
#print axioms every_row_program_preserves_equations
end CertificationSuccessor.SymPyRowSemantics

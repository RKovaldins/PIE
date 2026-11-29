import Proved
import FiniteFrameProof
import ConstructorSemantics
import ProgramMinimality

set_option autoImplicit false
noncomputable section
namespace CertificationSuccessor.ConstructorRefinement
open FrozenManuscript

section Loop
variable {K V Act : Type} [Field K] [AddCommGroup V] [Module K V]
variable (Q : Set (Module.Dual K V)) (A : Act → V →ₗ[K] V)

theorem stage_increasing (k : ℕ) : frameStage Q A k ≤ frameStage Q A (k+1) := le_sup_left

theorem stage_below_least (k : ℕ) : frameStage Q A k ≤ taskFrame Q A := by
  induction k with
  | zero => exact Submodule.span_le.mpr (leastFrame K V Act Q A).1
  | succ k ih =>
    apply sup_le ih
    apply iSup_le
    intro a
    rintro r ⟨s,hs,rfl⟩
    exact (leastFrame K V Act Q A).2.1 a s (ih hs)

theorem queries_in_stage (k : ℕ) : Q ⊆ frameStage Q A k := by
  induction k with
  | zero => exact Submodule.subset_span
  | succ k ih => exact fun q hq => stage_increasing Q A k (ih hq)

theorem stopped_stage_closed (k : ℕ)
    (stopped : frameStage Q A (k+1)=frameStage Q A k) :
    ActionClosed (frameStage Q A k) A := by
  intro a r hr
  rw [← stopped]
  change r.comp (A a) ∈ frameStage Q A k ⊔ ⨆ b, (frameStage Q A k).map ((A b).dualMap)
  exact (show (⨆ b, (frameStage Q A k).map ((A b).dualMap)) ≤
      frameStage Q A k ⊔ ⨆ b, (frameStage Q A k).map ((A b).dualMap) from le_sup_right)
    ((le_iSup (fun b => (frameStage Q A k).map ((A b).dualMap)) a) ⟨r,hr,rfl⟩)

theorem stopped_stage_is_least (k : ℕ)
    (stopped : frameStage Q A (k+1)=frameStage Q A k) :
    frameStage Q A k=taskFrame Q A := by
  apply le_antisymm (stage_below_least Q A k)
  exact (leastFrame K V Act Q A).2.2 _ (queries_in_stage Q A k)
    (stopped_stage_closed Q A k stopped)

theorem equal_rank_is_valid_stop [FiniteDimensional K V] (k : ℕ)
    (same_rank : Module.finrank K (frameStage Q A (k+1))=
      Module.finrank K (frameStage Q A k)) :
    frameStage Q A k=taskFrame Q A := by
  apply stopped_stage_is_least Q A k
  exact (Submodule.eq_of_le_of_finrank_le (stage_increasing Q A k)
    (le_of_eq same_rank)).symm

theorem loop_bound [FiniteDimensional K V] :
    ∃ k≤Module.finrank K V,
      frameStage Q A (k+1)=frameStage Q A k ∧ frameStage Q A k=taskFrame Q A := by
  obtain ⟨k,hk,he⟩ := finiteStabilization K V Act Q A
  exact ⟨k,hk,he,stopped_stage_is_least Q A k he⟩

end Loop

-- The matrix post-conditions really enforced by construct_frame prove these
-- parts of the emitted representation independently of how an inverse is found.
theorem projector_from_right_inverse {n r : ℕ}
    (R : Matrix (Fin r) (Fin n) ℚ) (T : Matrix (Fin n) (Fin r) ℚ)
    (right_inverse : R*T=1) : (T*R)*(T*R)=T*R := by
  calc
    (T*R)*(T*R)=T*(R*T)*R := by simp only [Matrix.mul_assoc]
    _=T*R := by rw [right_inverse]; simp

-- Every finite successor chain of certified programs preserves every query
-- trace. The local program-certificate obligations remain explicit, rather
-- than inferring them merely from a compiler exit code.
theorem certified_generation_chain {H : Type} (generation : ℕ → H)
    (equiv : Setoid H) (local_fidelity : ∀ n, equiv.r (generation (n+1)) (generation n)) :
    ∀ n, equiv.r (generation n) (generation 0) := by
  exact hereditaryRealization H equiv generation local_fidelity

-- The typed proof covers the exact increasing-subspace loop and dimension+1
-- stopping rule. Relating basis/rref/solve/nullspace calls to these subspaces
-- is the located foreign implementation obligation; it is not a new axiom.
def Face : Prop :=
  (∀ (K V Act : Type) [Field K] [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] (Q : Set (Module.Dual K V)) (A : Act → V →ₗ[K] V),
    ∃ k≤Module.finrank K V,
      frameStage Q A (k+1)=frameStage Q A k ∧ frameStage Q A k=taskFrame Q A) ∧
  (∀ (K V Act : Type) [Field K] [AddCommGroup V] [Module K V]
    [FiniteDimensional K V] (Q : Set (Module.Dual K V)) (A : Act → V →ₗ[K] V) (k : ℕ),
    Module.finrank K (frameStage Q A (k+1))=Module.finrank K (frameStage Q A k) →
      frameStage Q A k=taskFrame Q A) ∧
  (∀ (n r : ℕ) (R : Matrix (Fin r) (Fin n) ℚ) (T : Matrix (Fin n) (Fin r) ℚ),
    R*T=1 → (T*R)*(T*R)=T*R)

theorem loopFace : Face := by
  refine ⟨?_,?_,@projector_from_right_inverse⟩
  · intro K V Act _ _ _ _ Q A
    exact loop_bound Q A
  · intro K V Act _ _ _ _ Q A k he
    exact equal_rank_is_valid_stop Q A k he
#print axioms loopFace
end CertificationSuccessor.ConstructorRefinement

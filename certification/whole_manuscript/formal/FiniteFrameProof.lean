import AlgebraicClaims
import Mathlib.LinearAlgebra.Dual.Lemmas

set_option autoImplicit false
set_option maxHeartbeats 4000000

namespace FrozenManuscript

theorem finiteStabilization : S12_FiniteStabilization := by
  intro K V Act _ _ _ _ Q A
  let d := Module.finrank K V
  have included : ∀ n, frameStage Q A n ≤ frameStage Q A (n+1) := by
    intro n
    exact le_sup_left
  by_contra! h
  have strict : ∀ n, n ≤ d →
      Module.finrank K (frameStage Q A n) < Module.finrank K (frameStage Q A (n+1)) := by
    intro n hn
    apply lt_of_le_of_ne (Submodule.finrank_mono (included n))
    intro he
    have eq := Submodule.eq_of_le_of_finrank_le (included n) (le_of_eq he.symm)
    exact h n hn eq.symm
  have growth : ∀ n, n ≤ d+1 → n ≤ Module.finrank K (frameStage Q A n) := by
    intro n
    induction n with
    | zero => intro _; omega
    | succ n ih =>
        intro hn
        have before := ih (by omega)
        have next := strict n (by omega)
        omega
  have big := growth (d+1) le_rfl
  have small := (frameStage Q A (d+1)).finrank_le
  rw [Subspace.dual_finrank_eq] at small
  change Module.finrank K (frameStage Q A (d+1)) ≤ d at small
  omega

end FrozenManuscript

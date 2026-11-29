import ConstructorSemantics
import Mathlib.LinearAlgebra.Matrix.Rank

set_option autoImplicit false
noncomputable section
namespace CertificationSuccessor
open Matrix

def wordReadout {n : ℕ} {Act : Type} (A : Act → Matrix (Fin n) (Fin n) ℚ)
    (q : Fin n → ℚ) : List Act → Fin n → ℚ
  | [] => q
  | a :: w => Matrix.vecMul (wordReadout A q w) (A a)

theorem word_readout_semantics {n : ℕ} {Act : Type}
    (A : Act → Matrix (Fin n) (Fin n) ℚ) (q : Fin n → ℚ)
    (w : List Act) (x : Fin n → ℚ) :
    dotProduct (wordReadout A q w) x = dotProduct q (executeWord A w x) := by
  induction w generalizing x with
  | nil => rfl
  | cons a w ih =>
    change dotProduct (Matrix.vecMul (wordReadout A q w) (A a)) x = _
    rw [← Matrix.dotProduct_mulVec, ih]
    rfl

def wordRows {n k : ℕ} {Act : Type} (A : Act → Matrix (Fin n) (Fin n) ℚ)
    (q : Fin n → ℚ) (words : Fin k → List Act) : Matrix (Fin k) (Fin n) ℚ :=
  fun i => wordReadout A q (words i)

-- Every sufficient linear representation must carry the selected actual words.
-- The words and their span witness are supplied by the output certificate.
theorem certified_frame_minimal {n r k s : ℕ} {Act : Type}
    (A : Act → Matrix (Fin n) (Fin n) ℚ) (q : Fin n → ℚ)
    (words : Fin k → List Act) (R : Matrix (Fin r) (Fin n) ℚ)
    (B : Matrix (Fin r) (Fin k) ℚ) (hR : R = B * wordRows A q words)
    (E : Matrix (Fin s) (Fin n) ℚ)
    (sufficient : ∀ w, ∃ v : Fin s → ℚ, wordReadout A q w = Matrix.vecMul v E) :
    R.rank ≤ E.rank := by
  classical
  choose v hv using sufficient
  let V : Matrix (Fin k) (Fin s) ℚ := fun i => v (words i)
  have hW : wordRows A q words = V * E := by
    ext i j
    exact congrFun (hv (words i)) j
  rw [hR, hW, ← Matrix.mul_assoc]
  exact Matrix.rank_mul_le_right _ _

theorem full_row_rank_from_right_inverse {n r : ℕ}
    (R : Matrix (Fin r) (Fin n) ℚ) (T : Matrix (Fin n) (Fin r) ℚ)
    (h : R*T = 1) : R.rank = r := by
  apply le_antisymm (by simpa using R.rank_le_card_height)
  have he := Matrix.rank_mul_le_left R T
  rw [h, Matrix.rank_one] at he
  simpa using he

#print axioms word_readout_semantics
#print axioms certified_frame_minimal
end CertificationSuccessor

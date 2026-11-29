import AlgebraicClaims

set_option autoImplicit false

set_option maxHeartbeats 8000000

namespace FrozenManuscript

theorem rank_of_right_inverse {k n : ℕ} (M : Matrix (Fin k) (Fin n) ℚ)
    (B : Matrix (Fin n) (Fin k) ℚ) (h : M*B=1) : M.rank=k := by
  apply le_antisymm
  · simpa using M.rank_le_card_height
  · have bound := Matrix.rank_mul_le_left M B
    rw [h, Matrix.rank_one] at bound
    simpa using bound

def jetMatrixRightInverse : Matrix (Fin 5) (Fin 3) ℚ := !![1,0,0; 0,1,0; -1,-1,1; 0,0,0; 0,0,0]

theorem jetMatrixRank : jetMatrix.rank = 3 := by

  apply rank_of_right_inverse jetMatrix jetMatrixRightInverse

  ext i j; fin_cases i <;> fin_cases j <;>

    norm_num [jetMatrix,jetMatrixRightInverse, Matrix.mul_apply, Fin.sum_univ_succ]

def nextJetMatrixRightInverse : Matrix (Fin 5) (Fin 4) ℚ := !![1,0,0,0; 0,1,0,0; (-3/2),(-11/8),(3/2),(-1/8); (1/2),(3/8),(-1/2),(1/8); 0,0,0,0]

theorem nextJetMatrixRank : nextJetMatrix.rank = 4 := by

  apply rank_of_right_inverse nextJetMatrix nextJetMatrixRightInverse

  ext i j; fin_cases i <;> fin_cases j <;>

    norm_num [nextJetMatrix,nextJetMatrixRightInverse, Matrix.mul_apply, Fin.sum_univ_succ]

def fullJetMatrixRightInverse : Matrix (Fin 5) (Fin 5) ℚ := !![1,0,0,0,0; 0,1,0,0,0; (-48/31),(-87/62),(48/31),(-9/62),(1/62); (20/31),(57/124),(-20/31),(23/124),(-3/62); (-3/31),(-7/124),(3/31),(-5/124),(1/31)]

theorem fullJetMatrixRank : fullJetMatrix.rank = 5 := by

  apply rank_of_right_inverse fullJetMatrix fullJetMatrixRightInverse

  ext i j; fin_cases i <;> fin_cases j <;>

    norm_num [fullJetMatrix,fullJetMatrixRightInverse, Matrix.mul_apply, Fin.sum_univ_succ]

def orbitPrefix1 : Matrix (Fin 1) (Fin 5) ℚ := !![1,2,4,4,4]

def orbitPrefix1RightInverse : Matrix (Fin 5) (Fin 1) ℚ := !![1; 0; 0; 0; 0]

theorem orbitPrefix1Rank : orbitPrefix1.rank = 1 := by

  apply rank_of_right_inverse orbitPrefix1 orbitPrefix1RightInverse

  ext i j; fin_cases i <;> fin_cases j <;>

    norm_num [orbitPrefix1,orbitPrefix1RightInverse, Matrix.mul_apply, Fin.sum_univ_succ]

def orbitPrefix2 : Matrix (Fin 2) (Fin 5) ℚ := !![1,2,4,4,4; 0,1,4,12,16]

def orbitPrefix2RightInverse : Matrix (Fin 5) (Fin 2) ℚ := !![1,-2; 0,1; 0,0; 0,0; 0,0]

theorem orbitPrefix2Rank : orbitPrefix2.rank = 2 := by

  apply rank_of_right_inverse orbitPrefix2 orbitPrefix2RightInverse

  ext i j; fin_cases i <;> fin_cases j <;>

    norm_num [orbitPrefix2,orbitPrefix2RightInverse, Matrix.mul_apply, Fin.sum_univ_succ]

def orbitPrefix3 : Matrix (Fin 3) (Fin 5) ℚ := !![1,2,4,4,4; 0,1,4,12,16; 0,0,2,12,48]

def orbitPrefix3RightInverse : Matrix (Fin 5) (Fin 3) ℚ := !![1,-2,2; 0,1,-2; 0,0,(1/2); 0,0,0; 0,0,0]

theorem orbitPrefix3Rank : orbitPrefix3.rank = 3 := by

  apply rank_of_right_inverse orbitPrefix3 orbitPrefix3RightInverse

  ext i j; fin_cases i <;> fin_cases j <;>

    norm_num [orbitPrefix3,orbitPrefix3RightInverse, Matrix.mul_apply, Fin.sum_univ_succ]

def orbitPrefix4 : Matrix (Fin 4) (Fin 5) ℚ := !![1,2,4,4,4; 0,1,4,12,16; 0,0,2,12,48; 0,0,0,6,48]

def orbitPrefix4RightInverse : Matrix (Fin 5) (Fin 4) ℚ := !![1,-2,2,(-2/3); 0,1,-2,2; 0,0,(1/2),-1; 0,0,0,(1/6); 0,0,0,0]

theorem orbitPrefix4Rank : orbitPrefix4.rank = 4 := by

  apply rank_of_right_inverse orbitPrefix4 orbitPrefix4RightInverse

  ext i j; fin_cases i <;> fin_cases j <;>

    norm_num [orbitPrefix4,orbitPrefix4RightInverse, Matrix.mul_apply, Fin.sum_univ_succ]

def orbitPrefix5 : Matrix (Fin 5) (Fin 5) ℚ := !![1,2,4,4,4; 0,1,4,12,16; 0,0,2,12,48; 0,0,0,6,48; 0,0,0,0,24]

def orbitPrefix5RightInverse : Matrix (Fin 5) (Fin 5) ℚ := !![1,-2,2,(-2/3),(-3/2); 0,1,-2,2,(-2/3); 0,0,(1/2),-1,1; 0,0,0,(1/6),(-1/3); 0,0,0,0,(1/24)]

theorem orbitPrefix5Rank : orbitPrefix5.rank = 5 := by

  apply rank_of_right_inverse orbitPrefix5 orbitPrefix5RightInverse

  ext i j; fin_cases i <;> fin_cases j <;>

    norm_num [orbitPrefix5,orbitPrefix5RightInverse, Matrix.mul_apply, Fin.sum_univ_succ]

end FrozenManuscript

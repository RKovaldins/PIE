import RankProofs

set_option autoImplicit false
set_option maxHeartbeats 8000000
namespace FrozenManuscript

theorem rankProgressions : S17_RankProgressions := by
  refine ⟨jetMatrixRank,nextJetMatrixRank,fullJetMatrixRank,?_,?_,?_⟩
  · norm_num [orbitMatrix, Matrix.det_succ_row_zero, Fin.sum_univ_succ,
              Matrix.submatrix_apply, Matrix.det_unique]
  · norm_num [fullJetMatrix, Matrix.det_succ_row_zero, Fin.sum_univ_succ,
              Matrix.submatrix_apply, Matrix.det_unique]
  · intro k
    fin_cases k
    · convert orbitPrefix1Rank using 1
      congr 1
      ext i j
      fin_cases i <;> fin_cases j <;> rfl
    · convert orbitPrefix2Rank using 1
      congr 1
      ext i j
      fin_cases i <;> fin_cases j <;> rfl
    · convert orbitPrefix3Rank using 1
      congr 1
      ext i j
      fin_cases i <;> fin_cases j <;> rfl
    · convert orbitPrefix4Rank using 1
      congr 1
      ext i j
      fin_cases i <;> fin_cases j <;> rfl
    · exact orbitPrefix5Rank

end FrozenManuscript

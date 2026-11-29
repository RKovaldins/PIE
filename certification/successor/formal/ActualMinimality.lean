import ActualPrograms
import ProgramMinimality
set_option autoImplicit false
set_option maxHeartbeats 32000000
namespace CertificationSuccessor.ActualPrograms

def case0Words : Fin 1 → List (Fin 2) := ![[]]
def case0WordMatrix : Matrix (Fin 1) (Fin 1) ℚ := !![(1/5)]
def case0Span : Matrix (Fin 1) (Fin 1) ℚ := !![5]
theorem case0WordsDerived :
    wordRows case0Certificate.sourceActions (case0Certificate.sourceQueries 0) case0Words = case0WordMatrix := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case0Certificate,case0Words,case0WordMatrix,case0Span,wordRows,wordReadout,Matrix.vecMul,dotProduct,Fin.sum_univ_succ,Fin.succ]
theorem case0FrameGenerated :
    case0Certificate.frame = case0Span * wordRows case0Certificate.sourceActions (case0Certificate.sourceQueries 0) case0Words := by
  rw [case0WordsDerived]
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case0Certificate,case0Words,case0WordMatrix,case0Span,Matrix.mul_apply,Fin.sum_univ_succ,Fin.succ]
theorem case0FrameRank : case0Certificate.frame.rank = 1 := by
  apply full_row_rank_from_right_inverse case0Certificate.frame case0Certificate.frame.transpose
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case0Certificate,Matrix.mul_apply,Matrix.transpose_apply,Matrix.one_apply,Fin.sum_univ_succ,Fin.succ]
theorem case0Minimal (s : ℕ) (E : Matrix (Fin s) (Fin 1) ℚ)
    (sufficient : ∀ w, ∃ v : Fin s → ℚ,
      wordReadout case0Certificate.sourceActions (case0Certificate.sourceQueries 0) w = Matrix.vecMul v E) :
    1 ≤ E.rank := by
  have h := certified_frame_minimal _ _ case0Words _ _ case0FrameGenerated E sufficient
  simpa only [case0FrameRank] using h
#print axioms case0Minimal

def case1Words : Fin 2 → List (Fin 2) := ![[],[0]]
def case1WordMatrix : Matrix (Fin 2) (Fin 2) ℚ := !![(1/5),(-2/5);(-4/15),(-3/5)]
def case1Span : Matrix (Fin 2) (Fin 2) ℚ := !![(45/17),(-30/17);(-20/17),(-15/17)]
theorem case1WordsDerived :
    wordRows case1Certificate.sourceActions (case1Certificate.sourceQueries 0) case1Words = case1WordMatrix := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case1Certificate,case1Words,case1WordMatrix,case1Span,wordRows,wordReadout,Matrix.vecMul,dotProduct,Fin.sum_univ_succ,Fin.succ]
theorem case1FrameGenerated :
    case1Certificate.frame = case1Span * wordRows case1Certificate.sourceActions (case1Certificate.sourceQueries 0) case1Words := by
  rw [case1WordsDerived]
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case1Certificate,case1Words,case1WordMatrix,case1Span,Matrix.mul_apply,Fin.sum_univ_succ,Fin.succ]
theorem case1FrameRank : case1Certificate.frame.rank = 2 := by
  apply full_row_rank_from_right_inverse case1Certificate.frame case1Certificate.frame.transpose
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case1Certificate,Matrix.mul_apply,Matrix.transpose_apply,Matrix.one_apply,Fin.sum_univ_succ,Fin.succ]
theorem case1Minimal (s : ℕ) (E : Matrix (Fin s) (Fin 2) ℚ)
    (sufficient : ∀ w, ∃ v : Fin s → ℚ,
      wordReadout case1Certificate.sourceActions (case1Certificate.sourceQueries 0) w = Matrix.vecMul v E) :
    2 ≤ E.rank := by
  have h := certified_frame_minimal _ _ case1Words _ _ case1FrameGenerated E sufficient
  simpa only [case1FrameRank] using h
#print axioms case1Minimal

def case2Words : Fin 3 → List (Fin 2) := ![[],[0],[1]]
def case2WordMatrix : Matrix (Fin 3) (Fin 3) ℚ := !![(1/5),(-2/5),(3/5);(11/15),(-3/5),2;(3/5),(-1/2),(3/10)]
def case2Span : Matrix (Fin 3) (Fin 3) ℚ := !![(-205/58),(45/58),(55/29);(-245/58),(75/58),(-5/29);(5/174),(35/58),(-65/87)]
theorem case2WordsDerived :
    wordRows case2Certificate.sourceActions (case2Certificate.sourceQueries 0) case2Words = case2WordMatrix := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case2Certificate,case2Words,case2WordMatrix,case2Span,wordRows,wordReadout,Matrix.vecMul,dotProduct,Fin.sum_univ_succ,Fin.succ]
theorem case2FrameGenerated :
    case2Certificate.frame = case2Span * wordRows case2Certificate.sourceActions (case2Certificate.sourceQueries 0) case2Words := by
  rw [case2WordsDerived]
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case2Certificate,case2Words,case2WordMatrix,case2Span,Matrix.mul_apply,Fin.sum_univ_succ,Fin.succ]
theorem case2FrameRank : case2Certificate.frame.rank = 3 := by
  apply full_row_rank_from_right_inverse case2Certificate.frame case2Certificate.frame.transpose
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case2Certificate,Matrix.mul_apply,Matrix.transpose_apply,Matrix.one_apply,Fin.sum_univ_succ,Fin.succ]
theorem case2Minimal (s : ℕ) (E : Matrix (Fin s) (Fin 3) ℚ)
    (sufficient : ∀ w, ∃ v : Fin s → ℚ,
      wordReadout case2Certificate.sourceActions (case2Certificate.sourceQueries 0) w = Matrix.vecMul v E) :
    3 ≤ E.rank := by
  have h := certified_frame_minimal _ _ case2Words _ _ case2FrameGenerated E sufficient
  simpa only [case2FrameRank] using h
#print axioms case2Minimal

def case3Words : Fin 4 → List (Fin 2) := ![[],[0],[1],[0,0]]
def case3WordMatrix : Matrix (Fin 4) (Fin 4) ℚ := !![(1/5),(-2/5),(3/5),(-4/5);(-2/3),(-3/5),2,(-71/15);1,(-9/10),(7/10),(-2/5);(-233/45),(-28/15),(37/5),(-266/9)]
def case3Span : Matrix (Fin 4) (Fin 4) ℚ := !![(-176965/5884),(23275/2942),(13670/1471),(-3405/5884);(-257515/5884),(37185/2942),(17640/1471),(-5895/5884);(-59835/5884),(12705/2942),(3790/1471),(-2655/5884);(32285/5884),(-3245/2942),(-2560/1471),(105/5884)]
theorem case3WordsDerived :
    wordRows case3Certificate.sourceActions (case3Certificate.sourceQueries 0) case3Words = case3WordMatrix := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case3Certificate,case3Words,case3WordMatrix,case3Span,wordRows,wordReadout,Matrix.vecMul,dotProduct,Fin.sum_univ_succ,Fin.succ]
theorem case3FrameGenerated :
    case3Certificate.frame = case3Span * wordRows case3Certificate.sourceActions (case3Certificate.sourceQueries 0) case3Words := by
  rw [case3WordsDerived]
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case3Certificate,case3Words,case3WordMatrix,case3Span,Matrix.mul_apply,Fin.sum_univ_succ,Fin.succ]
theorem case3FrameRank : case3Certificate.frame.rank = 4 := by
  apply full_row_rank_from_right_inverse case3Certificate.frame case3Certificate.frame.transpose
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case3Certificate,Matrix.mul_apply,Matrix.transpose_apply,Matrix.one_apply,Fin.sum_univ_succ,Fin.succ]
theorem case3Minimal (s : ℕ) (E : Matrix (Fin s) (Fin 4) ℚ)
    (sufficient : ∀ w, ∃ v : Fin s → ℚ,
      wordReadout case3Certificate.sourceActions (case3Certificate.sourceQueries 0) w = Matrix.vecMul v E) :
    4 ≤ E.rank := by
  have h := certified_frame_minimal _ _ case3Words _ _ case3FrameGenerated E sufficient
  simpa only [case3FrameRank] using h
#print axioms case3Minimal

def case4Words : Fin 5 → List (Fin 2) := ![[],[0],[1],[0,0],[1,0]]
def case4WordMatrix : Matrix (Fin 5) (Fin 5) ℚ := !![(1/5),(-2/5),(3/5),(-4/5),1;(17/15),(-3/5),2,(-71/15),(46/5);(3/2),(-7/5),(6/5),(-9/10),(1/2);(448/45),(-1/15),(37/5),(-266/9),(1309/15);(53/6),(-124/15),(239/30),(-209/30),(23/5)]
def case4Span : Matrix (Fin 5) (Fin 5) ℚ := !![(-7094375/2134767),(-204140/711589),(-11708870/2134767),(29340/711589),(789990/711589);(-2127100/2134767),(-2203710/711589),(-53646070/2134767),(177645/711589),(3135150/711589);(12465610/2134767),(-4168915/711589),(-69453410/2134767),(312645/711589),(4019760/711589);(9813655/2134767),(-2786735/711589),(-33319940/2134767),(218565/711589),(1923180/711589);(3074360/2134767),(-568695/711589),(-4100560/2134767),(52455/711589),(222750/711589)]
theorem case4WordsDerived :
    wordRows case4Certificate.sourceActions (case4Certificate.sourceQueries 0) case4Words = case4WordMatrix := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case4Certificate,case4Words,case4WordMatrix,case4Span,wordRows,wordReadout,Matrix.vecMul,dotProduct,Fin.sum_univ_succ,Fin.succ]
theorem case4FrameGenerated :
    case4Certificate.frame = case4Span * wordRows case4Certificate.sourceActions (case4Certificate.sourceQueries 0) case4Words := by
  rw [case4WordsDerived]
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case4Certificate,case4Words,case4WordMatrix,case4Span,Matrix.mul_apply,Fin.sum_univ_succ,Fin.succ]
theorem case4FrameRank : case4Certificate.frame.rank = 5 := by
  apply full_row_rank_from_right_inverse case4Certificate.frame case4Certificate.frame.transpose
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case4Certificate,Matrix.mul_apply,Matrix.transpose_apply,Matrix.one_apply,Fin.sum_univ_succ,Fin.succ]
theorem case4Minimal (s : ℕ) (E : Matrix (Fin s) (Fin 5) ℚ)
    (sufficient : ∀ w, ∃ v : Fin s → ℚ,
      wordReadout case4Certificate.sourceActions (case4Certificate.sourceQueries 0) w = Matrix.vecMul v E) :
    5 ≤ E.rank := by
  have h := certified_frame_minimal _ _ case4Words _ _ case4FrameGenerated E sufficient
  simpa only [case4FrameRank] using h
#print axioms case4Minimal

def case5Words : Fin 6 → List (Fin 2) := ![[],[0],[1],[0,0],[1,0],[0,1]]
def case5WordMatrix : Matrix (Fin 6) (Fin 6) ℚ := !![(1/5),(-2/5),(3/5),(-4/5),1,(-6/5);(-16/15),(-3/5),2,(-71/15),(46/5),(-79/5);(21/10),-2,(9/5),(-3/2),(11/10),(-3/5);(-743/45),(-34/15),(37/5),(-266/9),(1309/15),-212;(469/30),(-97/6),(238/15),(-223/15),(25/2),(-79/10);(4/5),(-19/10),(26/5),(-41/5),(19/2),(-73/10)]
def case5Span : Matrix (Fin 6) (Fin 6) ℚ := !![(-3459215/1041458),(178535/1041458),(3730955/520729),(1545/1041458),(-451665/520729),(250810/520729);(188204185/6248748),(2284125/2082916),(97116515/3124374),(-328485/2082916),(-4830405/1041458),(-145830/520729);(1202750315/12497496),(19627525/4165832),(427134655/6248748),(-2410095/4165832),(-21926085/2082916),(-1792750/520729);(434478895/4165832),(32894435/4165832),(157521035/2082916),(-3307665/4165832),(-24040755/2082916),(-2552450/520729);(58176115/1136136),(2051085/378712),(22036775/568068),(-184575/378712),(-1110885/189356),(-133740/47339);(122895955/12497496),(5282025/4165832),(43246595/6248748),(-471855/4165832),(-2199825/2082916),(-330280/520729)]
theorem case5WordsDerived :
    wordRows case5Certificate.sourceActions (case5Certificate.sourceQueries 0) case5Words = case5WordMatrix := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case5Certificate,case5Words,case5WordMatrix,case5Span,wordRows,wordReadout,Matrix.vecMul,dotProduct,Fin.sum_univ_succ,Fin.succ]
theorem case5FrameGenerated :
    case5Certificate.frame = case5Span * wordRows case5Certificate.sourceActions (case5Certificate.sourceQueries 0) case5Words := by
  rw [case5WordsDerived]
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case5Certificate,case5Words,case5WordMatrix,case5Span,Matrix.mul_apply,Fin.sum_univ_succ,Fin.succ]
theorem case5FrameRank : case5Certificate.frame.rank = 6 := by
  apply full_row_rank_from_right_inverse case5Certificate.frame case5Certificate.frame.transpose
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case5Certificate,Matrix.mul_apply,Matrix.transpose_apply,Matrix.one_apply,Fin.sum_univ_succ,Fin.succ]
theorem case5Minimal (s : ℕ) (E : Matrix (Fin s) (Fin 6) ℚ)
    (sufficient : ∀ w, ∃ v : Fin s → ℚ,
      wordReadout case5Certificate.sourceActions (case5Certificate.sourceQueries 0) w = Matrix.vecMul v E) :
    6 ≤ E.rank := by
  have h := certified_frame_minimal _ _ case5Words _ _ case5FrameGenerated E sufficient
  simpa only [case5FrameRank] using h
#print axioms case5Minimal

def case6Words : Fin 0 → List (Fin 1) := (fun i => Fin.elim0 i)
def case6WordMatrix : Matrix (Fin 0) (Fin 3) ℚ := (fun i : Fin 0 => Fin.elim0 i)
def case6Span : Matrix (Fin 0) (Fin 0) ℚ := (fun i : Fin 0 => Fin.elim0 i)
theorem case6WordsDerived :
    wordRows case6Certificate.sourceActions (case6Certificate.sourceQueries 0) case6Words = case6WordMatrix := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case6Certificate,case6Words,case6WordMatrix,case6Span,wordRows,wordReadout,Matrix.vecMul,dotProduct,Fin.sum_univ_succ,Fin.succ]
theorem case6FrameGenerated :
    case6Certificate.frame = case6Span * wordRows case6Certificate.sourceActions (case6Certificate.sourceQueries 0) case6Words := by
  rw [case6WordsDerived]
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case6Certificate,case6Words,case6WordMatrix,case6Span,Matrix.mul_apply,Fin.sum_univ_succ,Fin.succ]
theorem case6FrameRank : case6Certificate.frame.rank = 0 := by
  apply full_row_rank_from_right_inverse case6Certificate.frame case6Certificate.frame.transpose
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case6Certificate,Matrix.mul_apply,Matrix.transpose_apply,Matrix.one_apply,Fin.sum_univ_succ,Fin.succ]
theorem case6Minimal (s : ℕ) (E : Matrix (Fin s) (Fin 3) ℚ)
    (sufficient : ∀ w, ∃ v : Fin s → ℚ,
      wordReadout case6Certificate.sourceActions (case6Certificate.sourceQueries 0) w = Matrix.vecMul v E) :
    0 ≤ E.rank := by
  have h := certified_frame_minimal _ _ case6Words _ _ case6FrameGenerated E sufficient
  simpa only [case6FrameRank] using h
#print axioms case6Minimal

def case7Words : Fin 2 → List (Fin 1) := ![[],[0]]
def case7WordMatrix : Matrix (Fin 2) (Fin 4) ℚ := !![1,2,0,0;1,3,0,0]
def case7Span : Matrix (Fin 2) (Fin 2) ℚ := !![3,-2;-1,1]
theorem case7WordsDerived :
    wordRows case7Certificate.sourceActions (case7Certificate.sourceQueries 0) case7Words = case7WordMatrix := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case7Certificate,case7Words,case7WordMatrix,case7Span,wordRows,wordReadout,Matrix.vecMul,dotProduct,Fin.sum_univ_succ,Fin.succ]
theorem case7FrameGenerated :
    case7Certificate.frame = case7Span * wordRows case7Certificate.sourceActions (case7Certificate.sourceQueries 0) case7Words := by
  rw [case7WordsDerived]
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case7Certificate,case7Words,case7WordMatrix,case7Span,Matrix.mul_apply,Fin.sum_univ_succ,Fin.succ]
theorem case7FrameRank : case7Certificate.frame.rank = 2 := by
  apply full_row_rank_from_right_inverse case7Certificate.frame case7Certificate.frame.transpose
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case7Certificate,Matrix.mul_apply,Matrix.transpose_apply,Matrix.one_apply,Fin.sum_univ_succ,Fin.succ]
theorem case7Minimal (s : ℕ) (E : Matrix (Fin s) (Fin 4) ℚ)
    (sufficient : ∀ w, ∃ v : Fin s → ℚ,
      wordReadout case7Certificate.sourceActions (case7Certificate.sourceQueries 0) w = Matrix.vecMul v E) :
    2 ≤ E.rank := by
  have h := certified_frame_minimal _ _ case7Words _ _ case7FrameGenerated E sufficient
  simpa only [case7FrameRank] using h
#print axioms case7Minimal

end CertificationSuccessor.ActualPrograms

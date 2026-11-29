import ConstructorSemantics
set_option autoImplicit false
set_option maxHeartbeats 16000000
namespace CertificationSuccessor.ActualPrograms

def case0Certificate : LinearCertificate 1 1 (Fin 2) (Fin 1) where
  sourceActions := ![!![(2/3)],!![(1/2)]]
  reducedActions := ![!![(2/3)],!![(1/2)]]
  frame := !![1]
  sourceQueries := ![![(1/5)]]
  reducedQueries := ![![(1/5)]]
  intertwines := by
    intro a
    fin_cases a <;> ext i j <;> fin_cases i <;> fin_cases j <;>
      norm_num [Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]
  query_factors := by
    intro a
    fin_cases a
    ext j
    fin_cases j <;>
      norm_num [Matrix.vecMul, dotProduct, Fin.sum_univ_succ, Fin.succ]
def case0M : Matrix (Fin 1) (Fin 1) ℚ := !![1]
def case0K : Matrix (Fin 1) (Fin 1) ℚ := !![1]
def case0B : Fin 1 → ℚ := ![(2/7)]
def case0Initial : Fin 1 → ℚ := ![(2/7)]
theorem case0Supported : case0Certificate.frame = case0K * case0M := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case0Certificate,case0M,case0K,case0B,case0Initial, Matrix.mul_apply, Fin.sum_univ_succ, Fin.succ]
theorem case0InitialCorrect : case0K.mulVec case0B = case0Initial := by
  ext i; fin_cases i <;>
    norm_num [case0Certificate,case0M,case0K,case0B,case0Initial, Matrix.mulVec, dotProduct, Fin.sum_univ_succ, Fin.succ]
theorem case0EveryConsistentSource (x : Fin 1 → ℚ) (hx : case0M.mulVec x = case0B)
    (word : List (Fin 2)) :
    executeTrace case0Certificate.sourceActions (case0Certificate.sourceQueries 0) word x =
      executeTrace case0Certificate.reducedActions (case0Certificate.reducedQueries 0) word case0Initial := by
  have h := supported_successor_for_every_source case0Certificate case0M case0K case0B case0Supported x hx 0 word
  rwa [case0InitialCorrect] at h
#print axioms case0EveryConsistentSource

def case1Certificate : LinearCertificate 2 2 (Fin 2) (Fin 1) where
  sourceActions := ![!![(2/3),1;1,2],!![(1/2),0;(-1/2),(1/2)]]
  reducedActions := ![!![(2/3),1;1,2],!![(1/2),0;(-1/2),(1/2)]]
  frame := !![1,0;0,1]
  sourceQueries := ![![(1/5),(-2/5)]]
  reducedQueries := ![![(1/5),(-2/5)]]
  intertwines := by
    intro a
    fin_cases a <;> ext i j <;> fin_cases i <;> fin_cases j <;>
      norm_num [Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]
  query_factors := by
    intro a
    fin_cases a
    ext j
    fin_cases j <;>
      norm_num [Matrix.vecMul, dotProduct, Fin.sum_univ_succ, Fin.succ]
def case1M : Matrix (Fin 2) (Fin 2) ℚ := !![1,0;0,1]
def case1K : Matrix (Fin 2) (Fin 2) ℚ := !![1,0;0,1]
def case1B : Fin 2 → ℚ := ![(2/7),0]
def case1Initial : Fin 2 → ℚ := ![(2/7),0]
theorem case1Supported : case1Certificate.frame = case1K * case1M := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case1Certificate,case1M,case1K,case1B,case1Initial, Matrix.mul_apply, Fin.sum_univ_succ, Fin.succ]
theorem case1InitialCorrect : case1K.mulVec case1B = case1Initial := by
  ext i; fin_cases i <;>
    norm_num [case1Certificate,case1M,case1K,case1B,case1Initial, Matrix.mulVec, dotProduct, Fin.sum_univ_succ, Fin.succ]
theorem case1EveryConsistentSource (x : Fin 2 → ℚ) (hx : case1M.mulVec x = case1B)
    (word : List (Fin 2)) :
    executeTrace case1Certificate.sourceActions (case1Certificate.sourceQueries 0) word x =
      executeTrace case1Certificate.reducedActions (case1Certificate.reducedQueries 0) word case1Initial := by
  have h := supported_successor_for_every_source case1Certificate case1M case1K case1B case1Supported x hx 0 word
  rwa [case1InitialCorrect] at h
#print axioms case1EveryConsistentSource

def case2Certificate : LinearCertificate 3 3 (Fin 2) (Fin 1) where
  sourceActions := ![!![(2/3),1,0;0,2,1;1,0,4],!![(1/2),0,0;(-1/2),(1/2),0;(1/2),(-1/2),(1/2)]]
  reducedActions := ![!![(2/3),1,0;0,2,1;1,0,4],!![(1/2),0,0;(-1/2),(1/2),0;(1/2),(-1/2),(1/2)]]
  frame := !![1,0,0;0,1,0;0,0,1]
  sourceQueries := ![![(1/5),(-2/5),(3/5)]]
  reducedQueries := ![![(1/5),(-2/5),(3/5)]]
  intertwines := by
    intro a
    fin_cases a <;> ext i j <;> fin_cases i <;> fin_cases j <;>
      norm_num [Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]
  query_factors := by
    intro a
    fin_cases a
    ext j
    fin_cases j <;>
      norm_num [Matrix.vecMul, dotProduct, Fin.sum_univ_succ, Fin.succ]
def case2M : Matrix (Fin 3) (Fin 3) ℚ := !![1,0,0;0,1,0;0,0,1]
def case2K : Matrix (Fin 3) (Fin 3) ℚ := !![1,0,0;0,1,0;0,0,1]
def case2B : Fin 3 → ℚ := ![(2/7),0,0]
def case2Initial : Fin 3 → ℚ := ![(2/7),0,0]
theorem case2Supported : case2Certificate.frame = case2K * case2M := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case2Certificate,case2M,case2K,case2B,case2Initial, Matrix.mul_apply, Fin.sum_univ_succ, Fin.succ]
theorem case2InitialCorrect : case2K.mulVec case2B = case2Initial := by
  ext i; fin_cases i <;>
    norm_num [case2Certificate,case2M,case2K,case2B,case2Initial, Matrix.mulVec, dotProduct, Fin.sum_univ_succ, Fin.succ]
theorem case2EveryConsistentSource (x : Fin 3 → ℚ) (hx : case2M.mulVec x = case2B)
    (word : List (Fin 2)) :
    executeTrace case2Certificate.sourceActions (case2Certificate.sourceQueries 0) word x =
      executeTrace case2Certificate.reducedActions (case2Certificate.reducedQueries 0) word case2Initial := by
  have h := supported_successor_for_every_source case2Certificate case2M case2K case2B case2Supported x hx 0 word
  rwa [case2InitialCorrect] at h
#print axioms case2EveryConsistentSource

def case3Certificate : LinearCertificate 4 4 (Fin 2) (Fin 1) where
  sourceActions := ![!![(2/3),1,0,0;0,2,1,0;0,0,4,1;1,0,0,(20/3)],!![(1/2),0,0,0;(-1/2),(1/2),0,0;(1/2),(-1/2),(1/2),0;(-1/2),(1/2),(-1/2),(1/2)]]
  reducedActions := ![!![(2/3),1,0,0;0,2,1,0;0,0,4,1;1,0,0,(20/3)],!![(1/2),0,0,0;(-1/2),(1/2),0,0;(1/2),(-1/2),(1/2),0;(-1/2),(1/2),(-1/2),(1/2)]]
  frame := !![1,0,0,0;0,1,0,0;0,0,1,0;0,0,0,1]
  sourceQueries := ![![(1/5),(-2/5),(3/5),(-4/5)]]
  reducedQueries := ![![(1/5),(-2/5),(3/5),(-4/5)]]
  intertwines := by
    intro a
    fin_cases a <;> ext i j <;> fin_cases i <;> fin_cases j <;>
      norm_num [Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]
  query_factors := by
    intro a
    fin_cases a
    ext j
    fin_cases j <;>
      norm_num [Matrix.vecMul, dotProduct, Fin.sum_univ_succ, Fin.succ]
def case3M : Matrix (Fin 4) (Fin 4) ℚ := !![1,0,0,0;0,1,0,0;0,0,1,0;0,0,0,1]
def case3K : Matrix (Fin 4) (Fin 4) ℚ := !![1,0,0,0;0,1,0,0;0,0,1,0;0,0,0,1]
def case3B : Fin 4 → ℚ := ![(2/7),0,0,(2/7)]
def case3Initial : Fin 4 → ℚ := ![(2/7),0,0,(2/7)]
theorem case3Supported : case3Certificate.frame = case3K * case3M := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case3Certificate,case3M,case3K,case3B,case3Initial, Matrix.mul_apply, Fin.sum_univ_succ, Fin.succ]
theorem case3InitialCorrect : case3K.mulVec case3B = case3Initial := by
  ext i; fin_cases i <;>
    norm_num [case3Certificate,case3M,case3K,case3B,case3Initial, Matrix.mulVec, dotProduct, Fin.sum_univ_succ, Fin.succ]
theorem case3EveryConsistentSource (x : Fin 4 → ℚ) (hx : case3M.mulVec x = case3B)
    (word : List (Fin 2)) :
    executeTrace case3Certificate.sourceActions (case3Certificate.sourceQueries 0) word x =
      executeTrace case3Certificate.reducedActions (case3Certificate.reducedQueries 0) word case3Initial := by
  have h := supported_successor_for_every_source case3Certificate case3M case3K case3B case3Supported x hx 0 word
  rwa [case3InitialCorrect] at h
#print axioms case3EveryConsistentSource

def case4Certificate : LinearCertificate 5 5 (Fin 2) (Fin 1) where
  sourceActions := ![!![(2/3),1,0,0,0;0,2,1,0,0;0,0,4,1,0;0,0,0,(20/3),1;1,0,0,0,10],!![(1/2),0,0,0,0;(-1/2),(1/2),0,0,0;(1/2),(-1/2),(1/2),0,0;(-1/2),(1/2),(-1/2),(1/2),0;(1/2),(-1/2),(1/2),(-1/2),(1/2)]]
  reducedActions := ![!![(2/3),1,0,0,0;0,2,1,0,0;0,0,4,1,0;0,0,0,(20/3),1;1,0,0,0,10],!![(1/2),0,0,0,0;(-1/2),(1/2),0,0,0;(1/2),(-1/2),(1/2),0,0;(-1/2),(1/2),(-1/2),(1/2),0;(1/2),(-1/2),(1/2),(-1/2),(1/2)]]
  frame := !![1,0,0,0,0;0,1,0,0,0;0,0,1,0,0;0,0,0,1,0;0,0,0,0,1]
  sourceQueries := ![![(1/5),(-2/5),(3/5),(-4/5),1]]
  reducedQueries := ![![(1/5),(-2/5),(3/5),(-4/5),1]]
  intertwines := by
    intro a
    fin_cases a <;> ext i j <;> fin_cases i <;> fin_cases j <;>
      norm_num [Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]
  query_factors := by
    intro a
    fin_cases a
    ext j
    fin_cases j <;>
      norm_num [Matrix.vecMul, dotProduct, Fin.sum_univ_succ, Fin.succ]
def case4M : Matrix (Fin 5) (Fin 5) ℚ := !![1,0,0,0,0;0,1,0,0,0;0,0,1,0,0;0,0,0,1,0;0,0,0,0,1]
def case4K : Matrix (Fin 5) (Fin 5) ℚ := !![1,0,0,0,0;0,1,0,0,0;0,0,1,0,0;0,0,0,1,0;0,0,0,0,1]
def case4B : Fin 5 → ℚ := ![(2/7),0,0,(2/7),(6/7)]
def case4Initial : Fin 5 → ℚ := ![(2/7),0,0,(2/7),(6/7)]
theorem case4Supported : case4Certificate.frame = case4K * case4M := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case4Certificate,case4M,case4K,case4B,case4Initial, Matrix.mul_apply, Fin.sum_univ_succ, Fin.succ]
theorem case4InitialCorrect : case4K.mulVec case4B = case4Initial := by
  ext i; fin_cases i <;>
    norm_num [case4Certificate,case4M,case4K,case4B,case4Initial, Matrix.mulVec, dotProduct, Fin.sum_univ_succ, Fin.succ]
theorem case4EveryConsistentSource (x : Fin 5 → ℚ) (hx : case4M.mulVec x = case4B)
    (word : List (Fin 2)) :
    executeTrace case4Certificate.sourceActions (case4Certificate.sourceQueries 0) word x =
      executeTrace case4Certificate.reducedActions (case4Certificate.reducedQueries 0) word case4Initial := by
  have h := supported_successor_for_every_source case4Certificate case4M case4K case4B case4Supported x hx 0 word
  rwa [case4InitialCorrect] at h
#print axioms case4EveryConsistentSource

def case5Certificate : LinearCertificate 6 6 (Fin 2) (Fin 1) where
  sourceActions := ![!![(2/3),1,0,0,0,0;0,2,1,0,0,0;0,0,4,1,0,0;0,0,0,(20/3),1,0;0,0,0,0,10,1;1,0,0,0,0,14],!![(1/2),0,0,0,0,0;(-1/2),(1/2),0,0,0,0;(1/2),(-1/2),(1/2),0,0,0;(-1/2),(1/2),(-1/2),(1/2),0,0;(1/2),(-1/2),(1/2),(-1/2),(1/2),0;(-1/2),(1/2),(-1/2),(1/2),(-1/2),(1/2)]]
  reducedActions := ![!![(2/3),1,0,0,0,0;0,2,1,0,0,0;0,0,4,1,0,0;0,0,0,(20/3),1,0;0,0,0,0,10,1;1,0,0,0,0,14],!![(1/2),0,0,0,0,0;(-1/2),(1/2),0,0,0,0;(1/2),(-1/2),(1/2),0,0,0;(-1/2),(1/2),(-1/2),(1/2),0,0;(1/2),(-1/2),(1/2),(-1/2),(1/2),0;(-1/2),(1/2),(-1/2),(1/2),(-1/2),(1/2)]]
  frame := !![1,0,0,0,0,0;0,1,0,0,0,0;0,0,1,0,0,0;0,0,0,1,0,0;0,0,0,0,1,0;0,0,0,0,0,1]
  sourceQueries := ![![(1/5),(-2/5),(3/5),(-4/5),1,(-6/5)]]
  reducedQueries := ![![(1/5),(-2/5),(3/5),(-4/5),1,(-6/5)]]
  intertwines := by
    intro a
    fin_cases a <;> ext i j <;> fin_cases i <;> fin_cases j <;>
      norm_num [Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]
  query_factors := by
    intro a
    fin_cases a
    ext j
    fin_cases j <;>
      norm_num [Matrix.vecMul, dotProduct, Fin.sum_univ_succ, Fin.succ]
def case5M : Matrix (Fin 6) (Fin 6) ℚ := !![1,0,0,0,0,0;0,1,0,0,0,0;0,0,1,0,0,0;0,0,0,1,0,0;0,0,0,0,1,0;0,0,0,0,0,1]
def case5K : Matrix (Fin 6) (Fin 6) ℚ := !![1,0,0,0,0,0;0,1,0,0,0,0;0,0,1,0,0,0;0,0,0,1,0,0;0,0,0,0,1,0;0,0,0,0,0,1]
def case5B : Fin 6 → ℚ := ![(2/7),0,0,(2/7),(6/7),(12/7)]
def case5Initial : Fin 6 → ℚ := ![(2/7),0,0,(2/7),(6/7),(12/7)]
theorem case5Supported : case5Certificate.frame = case5K * case5M := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case5Certificate,case5M,case5K,case5B,case5Initial, Matrix.mul_apply, Fin.sum_univ_succ, Fin.succ]
theorem case5InitialCorrect : case5K.mulVec case5B = case5Initial := by
  ext i; fin_cases i <;>
    norm_num [case5Certificate,case5M,case5K,case5B,case5Initial, Matrix.mulVec, dotProduct, Fin.sum_univ_succ, Fin.succ]
theorem case5EveryConsistentSource (x : Fin 6 → ℚ) (hx : case5M.mulVec x = case5B)
    (word : List (Fin 2)) :
    executeTrace case5Certificate.sourceActions (case5Certificate.sourceQueries 0) word x =
      executeTrace case5Certificate.reducedActions (case5Certificate.reducedQueries 0) word case5Initial := by
  have h := supported_successor_for_every_source case5Certificate case5M case5K case5B case5Supported x hx 0 word
  rwa [case5InitialCorrect] at h
#print axioms case5EveryConsistentSource

def case6Certificate : LinearCertificate 3 0 (Fin 1) (Fin 1) where
  sourceActions := ![!![1,1,0;0,1,1;0,0,1]]
  reducedActions := ![(fun i : Fin 0 => Fin.elim0 i)]
  frame := (fun i : Fin 0 => Fin.elim0 i)
  sourceQueries := ![![0,0,0]]
  reducedQueries := ![(fun i : Fin 0 => Fin.elim0 i)]
  intertwines := by
    intro a
    fin_cases a <;> ext i j <;> fin_cases i <;> fin_cases j <;>
      norm_num [Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]
  query_factors := by
    intro a
    fin_cases a
    ext j
    fin_cases j <;>
      norm_num [Matrix.vecMul, dotProduct, Fin.sum_univ_succ, Fin.succ]
def case6M : Matrix (Fin 0) (Fin 3) ℚ := (fun i : Fin 0 => Fin.elim0 i)
def case6K : Matrix (Fin 0) (Fin 0) ℚ := (fun i : Fin 0 => Fin.elim0 i)
def case6B : Fin 0 → ℚ := (fun i : Fin 0 => Fin.elim0 i)
def case6Initial : Fin 0 → ℚ := (fun i : Fin 0 => Fin.elim0 i)
theorem case6Supported : case6Certificate.frame = case6K * case6M := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case6Certificate,case6M,case6K,case6B,case6Initial, Matrix.mul_apply, Fin.sum_univ_succ, Fin.succ]
theorem case6InitialCorrect : case6K.mulVec case6B = case6Initial := by
  ext i; fin_cases i <;>
    norm_num [case6Certificate,case6M,case6K,case6B,case6Initial, Matrix.mulVec, dotProduct, Fin.sum_univ_succ, Fin.succ]
theorem case6EveryConsistentSource (x : Fin 3 → ℚ) (hx : case6M.mulVec x = case6B)
    (word : List (Fin 1)) :
    executeTrace case6Certificate.sourceActions (case6Certificate.sourceQueries 0) word x =
      executeTrace case6Certificate.reducedActions (case6Certificate.reducedQueries 0) word case6Initial := by
  have h := supported_successor_for_every_source case6Certificate case6M case6K case6B case6Supported x hx 0 word
  rwa [case6InitialCorrect] at h
#print axioms case6EveryConsistentSource

def case7Certificate : LinearCertificate 4 2 (Fin 1) (Fin 1) where
  sourceActions := ![!![1,1,0,0;0,1,0,0;0,0,2,1;0,0,0,3]]
  reducedActions := ![!![1,1;0,1]]
  frame := !![1,0,0,0;0,1,0,0]
  sourceQueries := ![![1,2,0,0]]
  reducedQueries := ![![1,2]]
  intertwines := by
    intro a
    fin_cases a <;> ext i j <;> fin_cases i <;> fin_cases j <;>
      norm_num [Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]
  query_factors := by
    intro a
    fin_cases a
    ext j
    fin_cases j <;>
      norm_num [Matrix.vecMul, dotProduct, Fin.sum_univ_succ, Fin.succ]
def case7M : Matrix (Fin 3) (Fin 4) ℚ := !![1,0,0,0;2,0,0,0;0,1,0,0]
def case7K : Matrix (Fin 2) (Fin 3) ℚ := !![1,0,0;0,0,1]
def case7B : Fin 3 → ℚ := ![(2/3),(4/3),(-5/7)]
def case7Initial : Fin 2 → ℚ := ![(2/3),(-5/7)]
theorem case7Supported : case7Certificate.frame = case7K * case7M := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [case7Certificate,case7M,case7K,case7B,case7Initial, Matrix.mul_apply, Fin.sum_univ_succ, Fin.succ]
theorem case7InitialCorrect : case7K.mulVec case7B = case7Initial := by
  ext i; fin_cases i <;>
    norm_num [case7Certificate,case7M,case7K,case7B,case7Initial, Matrix.mulVec, dotProduct, Fin.sum_univ_succ, Fin.succ]
theorem case7EveryConsistentSource (x : Fin 4 → ℚ) (hx : case7M.mulVec x = case7B)
    (word : List (Fin 1)) :
    executeTrace case7Certificate.sourceActions (case7Certificate.sourceQueries 0) word x =
      executeTrace case7Certificate.reducedActions (case7Certificate.reducedQueries 0) word case7Initial := by
  have h := supported_successor_for_every_source case7Certificate case7M case7K case7B case7Supported x hx 0 word
  rwa [case7InitialCorrect] at h
#print axioms case7EveryConsistentSource

end CertificationSuccessor.ActualPrograms

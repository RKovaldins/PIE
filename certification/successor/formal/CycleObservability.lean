import RankProofs
set_option autoImplicit false
set_option maxHeartbeats 16000000
namespace CertificationSuccessor
open Matrix

def shift : Matrix (Fin 5) (Fin 5) ℚ := !![0,1,0,0,0; 0,0,1,0,0; 0,0,0,1,0; 0,0,0,0,1; 1,0,0,0,0]

def differentiation : Matrix (Fin 5) (Fin 5) ℚ := !![0,1,0,0,0; 0,0,2,0,0; 0,0,0,3,0; 0,0,0,0,4; 0,0,0,0,0]

def symmetricCycle : Matrix (Fin 5) (Fin 5) ℚ := !![0,1,0,0,1; 1,0,1,0,0; 0,1,0,1,0; 0,0,1,0,1; 1,0,0,1,0]

def orientation : Matrix (Fin 5) (Fin 5) ℚ := !![0,1,0,0,-1; -1,0,1,0,0; 0,-1,0,1,0; 0,0,-1,0,1; 1,0,0,-1,0]

def symSquare : Matrix (Fin 5) (Fin 5) ℚ := !![2,0,1,1,0; 0,2,0,1,1; 1,0,2,0,1; 1,1,0,2,0; 0,1,1,0,2]

def directedOrbit : Matrix (Fin 5) (Fin 5) ℚ := !![1,0,0,0,0; 0,1,0,0,0; 0,0,1,0,0; 0,0,0,1,0; 0,0,0,0,1]

def derivativeOrbit : Matrix (Fin 5) (Fin 5) ℚ := !![1,0,0,0,0; 0,1,0,0,0; 0,0,2,0,0; 0,0,0,6,0; 0,0,0,0,24]

def symPrefix : Matrix (Fin 3) (Fin 5) ℚ := !![1,0,0,0,0; 0,1,0,0,1; 2,0,1,1,0]

def symPrefixRight : Matrix (Fin 5) (Fin 3) ℚ := !![1,0,0; 0,1,0; -2,0,1; 0,0,0; 0,0,0]

def twoChannel : Matrix (Fin 6) (Fin 5) ℚ := !![1,0,0,0,0; 0,1,0,0,1; 2,0,1,1,0; 0,1,0,0,0; 1,0,1,0,0; 0,2,0,1,1]

def twoChannelLeft : Matrix (Fin 5) (Fin 6) ℚ := !![1,0,0,0,0,0; 0,0,0,1,0,0; -1,0,0,0,1,0; -1,0,1,0,-1,0; 0,1,0,-1,0,0]

def orientedRows : Matrix (Fin 5) (Fin 5) ℚ := !![1,0,0,0,0; 0,1,0,0,1; 0,1,0,0,-1; 2,0,1,1,0; 0,0,1,-1,0]

def orientedLeft : Matrix (Fin 5) (Fin 5) ℚ := !![1,0,0,0,0; 0,(1/2),(1/2),0,0; -1,0,0,(1/2),(1/2); -1,0,0,(1/2),(-1/2); 0,(1/2),(-1/2),0,0]


def orbitRows (A : Matrix (Fin 5) (Fin 5) ℚ) (q : Fin 5 → ℚ) (k : ℕ) :
    Matrix (Fin k) (Fin 5) ℚ := fun i => Matrix.vecMul q (A^i.val)

def cycleCoeff : ℕ → Fin 3 → ℚ
  | 0 => ![1,0,0]
  | n+1 => ![-2 * cycleCoeff n 2, cycleCoeff n 0 + 3*cycleCoeff n 2,
              cycleCoeff n 1 + cycleCoeff n 2]

theorem symmetric_square : symmetricCycle*symmetricCycle = symSquare := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [symmetricCycle, symSquare, Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]

theorem symmetric_cubic : symSquare*symmetricCycle =
    (-2:ℚ) • (1 : Matrix (Fin 5) (Fin 5) ℚ) + (3:ℚ) • symmetricCycle + symSquare := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [symmetricCycle, symSquare, Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]

theorem symmetric_power (n : ℕ) : symmetricCycle^n =
    cycleCoeff n 0 • (1 : Matrix (Fin 5) (Fin 5) ℚ) +
    cycleCoeff n 1 • symmetricCycle + cycleCoeff n 2 • symSquare := by
  induction n with
  | zero => simp [cycleCoeff]
  | succ n ih =>
    rw [pow_succ, ih]
    simp only [add_mul, Matrix.smul_mul, one_mul, symmetric_square, symmetric_cubic]
    ext i j
    simp [cycleCoeff, add_mul, mul_add]
    ring

theorem arbitrary_symmetric_orbit_rank (q : Fin 5 → ℚ) (k : ℕ) :
    (orbitRows symmetricCycle q k).rank ≤ 3 := by
  let C : Matrix (Fin k) (Fin 3) ℚ := fun i j => cycleCoeff i.val j
  let P : Matrix (Fin 3) (Fin 5) ℚ := fun i =>
    Matrix.vecMul q (![1, symmetricCycle, symSquare] i)
  have hfactor : orbitRows symmetricCycle q k = C*P := by
    ext i j
    change (∑ l : Fin 5, q l * (symmetricCycle^i.val) l j) =
      ∑ l : Fin 3, C i l * P l j
    rw [symmetric_power]
    fin_cases j <;> norm_num [C, P, Matrix.vecMul, dotProduct,
          Fin.sum_univ_succ, Matrix.one_apply, Fin.succ, Finset.sum_add_distrib, Finset.mul_sum,
          Finset.sum_mul, add_mul, mul_add] <;> ring
  rw [hfactor]
  exact (Matrix.rank_mul_le_left C P).trans (by simpa using C.rank_le_card_width)

theorem directed_orbit_identity : orbitRows shift ![1,0,0,0,0] 5 = directedOrbit := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [orbitRows, shift, directedOrbit, Matrix.vecMul, dotProduct,
      pow_succ, Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]

theorem derivative_orbit_identity : orbitRows differentiation ![1,0,0,0,0] 5 = derivativeOrbit := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [orbitRows, differentiation, derivativeOrbit, Matrix.vecMul, dotProduct,
      pow_succ, Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]

theorem directed_rank_five : directedOrbit.rank = 5 := by
  have h : directedOrbit = 1 := by ext i j; fin_cases i <;> fin_cases j <;> norm_num [directedOrbit]
  rw [h, Matrix.rank_one]
  rfl

theorem derivative_rank_five : derivativeOrbit.rank = 5 := by
  apply FrozenManuscript.rank_of_right_inverse derivativeOrbit
    (Matrix.diagonal ![1,1,(1/2),(1/6),(1/24)])
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [derivativeOrbit, Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]

theorem symmetric_prefix_identity : orbitRows symmetricCycle ![1,0,0,0,0] 3 = symPrefix := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [orbitRows, symmetricCycle, symPrefix, Matrix.vecMul, dotProduct,
      pow_succ, Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]

theorem symmetric_prefix_rank_three : symPrefix.rank = 3 := by
  apply FrozenManuscript.rank_of_right_inverse symPrefix symPrefixRight
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [symPrefix, symPrefixRight, Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]

def twoObservation : Matrix (Fin 6) (Fin 5) ℚ := fun i =>
  if i.val < 3 then Matrix.vecMul ![1,0,0,0,0] (symmetricCycle^i.val)
  else Matrix.vecMul ![0,1,0,0,0] (symmetricCycle^(i.val-3))

theorem two_channel_identity : twoObservation = twoChannel := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [twoObservation, twoChannel, symmetricCycle, Matrix.vecMul, dotProduct,
      pow_succ, Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]

def orientedObservation : Matrix (Fin 5) (Fin 5) ℚ :=
  ![![1,0,0,0,0], Matrix.vecMul ![1,0,0,0,0] symmetricCycle,
    Matrix.vecMul ![1,0,0,0,0] orientation,
    Matrix.vecMul ![1,0,0,0,0] (symmetricCycle*symmetricCycle),
    Matrix.vecMul ![1,0,0,0,0] (symmetricCycle*orientation)]

theorem oriented_identity : orientedObservation = orientedRows := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [orientedObservation, orientedRows, symmetricCycle, orientation,
      Matrix.vecMul, dotProduct, Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]

theorem two_channels_rank_five : twoChannel.rank = 5 := by
  have h : twoChannelLeft * twoChannel = 1 := by
    ext i j; fin_cases i <;> fin_cases j <;>
      norm_num [twoChannel, twoChannelLeft, Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]
  have hb := Matrix.rank_mul_le_right twoChannelLeft twoChannel
  rw [h, Matrix.rank_one] at hb
  apply le_antisymm
  · simpa using twoChannel.rank_le_card_width
  · simpa using hb

theorem oriented_rows_rank_five : orientedRows.rank = 5 := by
  have h : orientedLeft * orientedRows = 1 := by
    ext i j; fin_cases i <;> fin_cases j <;>
      norm_num [orientedRows, orientedLeft, Matrix.mul_apply, Fin.sum_univ_succ, Matrix.one_apply, Fin.succ]
  have hb := Matrix.rank_mul_le_right orientedLeft orientedRows
  rw [h, Matrix.rank_one] at hb
  apply le_antisymm
  · simpa using orientedRows.rank_le_card_width
  · simpa using hb

theorem orientation_recovers_shift : (1/2 : ℚ) • (symmetricCycle + orientation) = shift := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [symmetricCycle, orientation, shift]

#print axioms arbitrary_symmetric_orbit_rank
#print axioms directed_rank_five
#print axioms derivative_rank_five
#print axioms two_channels_rank_five
end CertificationSuccessor

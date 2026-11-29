"""Generate exact matrix witnesses; Lean checks every emitted equality."""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'publication/dichotomy_of_a_multifaceted_holonomy_v0_14/reproduce/vendor'))
import sympy as sp

def literal(m):
    def q(v):
        v = sp.Rational(v)
        return str(v.p) if v.q == 1 else '(' + str(v.p) + '/' + str(v.q) + ')'
    return '!![' + '; '.join(','.join(q(v) for v in m.row(i)) for i in range(m.rows)) + ']'

def matrix(name, m):
    return f'def {name} : Matrix (Fin {m.rows}) (Fin {m.cols}) ℚ := {literal(m)}\n'

def left_inverse(m):
    pivots = list(m.T.rref()[1])
    inverse = m[pivots, :].inv()
    out = sp.zeros(m.cols, m.rows)
    for j, p in enumerate(pivots):
        out[:, p] = inverse[:, j]
    assert out*m == sp.eye(m.cols)
    return out

def main():
    S = sp.zeros(5)
    D = sp.zeros(5)
    for i in range(5):
        S[i, (i+1) % 5] = 1
        if i < 4:
            D[i, i+1] = i+1
    A = S + S.T
    B = S - S.T
    q0 = sp.eye(5)[0, :]
    q1 = sp.eye(5)[1, :]
    orbit = lambda m, q, k: sp.Matrix.vstack(*[q*m**j for j in range(k)])
    p = orbit(A, q0, 3)
    pcols = list(p.rref()[1])
    pright = sp.zeros(5, 3)
    pinv = p[:, pcols].inv()
    for i, pos in enumerate(pcols):
        pright[pos, :] = pinv[i, :]
    two = sp.Matrix.vstack(orbit(A, q0, 3), orbit(A, q1, 3))
    orient = sp.Matrix.vstack(q0, q0*A, q0*B, q0*A**2, q0*A*B)
    pieces = ['''import RankProofs
set_option autoImplicit false
set_option maxHeartbeats 16000000
namespace CertificationSuccessor
open Matrix
''']
    for name, m in [('shift', S), ('differentiation', D), ('symmetricCycle', A), ('orientation', B),
                    ('symSquare', A**2), ('directedOrbit', orbit(S, q0, 5)),
                    ('derivativeOrbit', orbit(D, q0, 5)), ('symPrefix', p),
                    ('symPrefixRight', pright), ('twoChannel', two),
                    ('twoChannelLeft', left_inverse(two)), ('orientedRows', orient),
                    ('orientedLeft', left_inverse(orient))]:
        pieces.append(matrix(name, m))
    pieces.append('''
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
''')
    (HERE / 'formal/CycleObservability.lean').write_text('\n'.join(pieces), encoding='utf-8')

if __name__ == '__main__':
    main()

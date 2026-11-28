"""Generate independently checked right-inverse witnesses for the printed ranks.

SymPy suggests certificates. Lean checks every matrix product; SymPy's rank
answer is not an axiom and is never used as a replacement for a proof.
"""
from pathlib import Path
import sympy as sp
HERE=Path(__file__).resolve().parent

def entry(x):
    x=sp.Rational(x)
    return str(x.p) if x.q==1 else '('+str(x.p)+'/'+str(x.q)+')'

def lean_matrix(m):
    return '!!['+'; '.join(','.join(entry(v) for v in m.row(i)) for i in range(m.rows))+']'

orbit=sp.Matrix([[1,2,4,4,4],[0,1,4,12,16],[0,0,2,12,48],[0,0,0,6,48],[0,0,0,0,24]])
jet=sp.Matrix([[1,0,0,0,0],[0,1,0,0,0],[1,1,1,1,1]])
matrices=[('jetMatrix',jet),('nextJetMatrix',jet.col_join(orbit[1:2,:])),
          ('fullJetMatrix',jet.col_join(orbit[1:3,:]))]
for k in range(1,6):matrices.append(('orbitPrefix'+str(k),orbit[:k,:]))
lines=['import AlgebraicClaims','set_option autoImplicit false','set_option maxHeartbeats 8000000',
       'namespace FrozenManuscript',
       '''theorem rank_of_right_inverse {k n : ℕ} (M : Matrix (Fin k) (Fin n) ℚ)
    (B : Matrix (Fin n) (Fin k) ℚ) (h : M*B=1) : M.rank=k := by
  apply le_antisymm
  · simpa using M.rank_le_card_height
  · have bound := Matrix.rank_mul_le_left M B
    rw [h, Matrix.rank_one] at bound
    simpa using bound''']
for name,m in matrices:
    if name.startswith('orbitPrefix'):
        lines.append('def '+name+' : Matrix (Fin '+str(m.rows)+') (Fin 5) ℚ := '+lean_matrix(m))
    inverse=m[:,:m.rows].inv().col_join(sp.zeros(5-m.rows,m.rows))
    lines.append('def '+name+'RightInverse : Matrix (Fin 5) (Fin '+str(m.rows)+') ℚ := '+lean_matrix(inverse))
    lines.append('theorem '+name+'Rank : '+name+'.rank = '+str(m.rows)+' := by')
    lines.append('  apply rank_of_right_inverse '+name+' '+name+'RightInverse')
    lines.append('  ext i j; fin_cases i <;> fin_cases j <;>')
    lines.append('    norm_num ['+name+','+name+'RightInverse, Matrix.mul_apply, Fin.sum_univ_succ]')
lines.append('end FrozenManuscript')
(HERE/'formal/RankProofs.lean').write_text('\n\n'.join(lines)+'\n',encoding='utf-8')
print('Generated',len(matrices),'right-inverse proof witnesses')

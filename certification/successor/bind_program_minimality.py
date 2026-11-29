"""Produce checked minimality witnesses from the actual, unchanged programs.

SymPy proposes a finite independent query-word basis. Lean checks the words,
the span equality, full row rank and the universal comparison with any linear
representation that supports the original query through all operation words.
No runtime candidate, input or expected trial outcome is modified.
"""
import ast
import json
from pathlib import Path
import sympy as sp
from bind_actual_programs import HERE, bind, matrix

def main():
    bindings=json.loads((HERE/'ACTUAL_PROGRAM_BINDINGS.json').read_text())
    out=['import ActualPrograms\nimport ProgramMinimality\nset_option autoImplicit false\nset_option maxHeartbeats 32000000\nnamespace CertificationSuccessor.ActualPrograms\n']
    records=[]
    for i,binding in enumerate(bindings):
        request=json.loads(Path(binding['actual_execution_request']['path']).read_text())
        payload=ast.literal_eval(ast.parse(Path(binding['program']['path']).read_text()).body[1].value)
        contract=request['contract']; n=contract['dimension']; r=payload['frame']['rank']
        A=[sp.Matrix(v) for v in contract['actions'].values()]
        q=sp.Matrix([contract['queries']['task']])
        rows=[];words=[];queue=[([],q)]
        while queue and len(rows)<r:
            word,row=queue.pop(0)
            if sp.Matrix(rows+[list(row)]).rank()==len(rows):continue
            rows.append(list(row)); words.append(word)
            for a,op in enumerate(A):queue.append(([a]+word,row*op))
        if len(rows)!=r:raise ValueError('actual frame cannot be generated from declared operations')
        W=sp.Matrix(rows) if r else sp.zeros(0,n)
        R=sp.Matrix(payload['frame']['frame']) if r else sp.zeros(0,n)
        B=sp.zeros(r,r)
        for j in range(r):
            sol,params=W.T.gauss_jordan_solve(R[j,:].T)
            B[j,:]=sol.subs({p:0 for p in params.free_symbols}).T
        tag='case'+str(i); c=tag+'Certificate'
        word_value='!['+','.join('['+','.join(map(str,w))+']' for w in words)+']' if r else '(fun i => Fin.elim0 i)'
        defs=f'{c},{tag}Words,{tag}WordMatrix,{tag}Span'
        out.append(f'''def {tag}Words : Fin {r} → List (Fin {len(A)}) := {word_value}
def {tag}WordMatrix : Matrix (Fin {r}) (Fin {n}) ℚ := {matrix(W)}
def {tag}Span : Matrix (Fin {r}) (Fin {r}) ℚ := {matrix(B)}
theorem {tag}WordsDerived :
    wordRows {c}.sourceActions ({c}.sourceQueries 0) {tag}Words = {tag}WordMatrix := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [{defs},wordRows,wordReadout,Matrix.vecMul,dotProduct,Fin.sum_univ_succ,Fin.succ]
theorem {tag}FrameGenerated :
    {c}.frame = {tag}Span * wordRows {c}.sourceActions ({c}.sourceQueries 0) {tag}Words := by
  rw [{tag}WordsDerived]
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [{defs},Matrix.mul_apply,Fin.sum_univ_succ,Fin.succ]
theorem {tag}FrameRank : {c}.frame.rank = {r} := by
  apply full_row_rank_from_right_inverse {c}.frame {c}.frame.transpose
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [{c},Matrix.mul_apply,Matrix.transpose_apply,Matrix.one_apply,Fin.sum_univ_succ,Fin.succ]
theorem {tag}Minimal (s : ℕ) (E : Matrix (Fin s) (Fin {n}) ℚ)
    (sufficient : ∀ w, ∃ v : Fin s → ℚ,
      wordReadout {c}.sourceActions ({c}.sourceQueries 0) w = Matrix.vecMul v E) :
    {r} ≤ E.rank := by
  have h := certified_frame_minimal _ _ {tag}Words _ _ {tag}FrameGenerated E sufficient
  simpa only [{tag}FrameRank] using h
#print axioms {tag}Minimal
''')
        records.append({'case':binding['case'],'program':binding['program'],
                        'words':words,'span_coefficients':[[str(v)for v in B.row(j)]for j in range(r)],
                        'frame_rank':r,'theorem':'CertificationSuccessor.ActualPrograms.'+tag+'Minimal'})
    out.append('end CertificationSuccessor.ActualPrograms\n')
    (HERE/'formal/ActualMinimality.lean').write_text('\n'.join(out),encoding='utf-8')
    (HERE/'ACTUAL_MINIMALITY_BINDINGS.json').write_text(json.dumps(records,indent=2)+'\n')

if __name__=='__main__':main()

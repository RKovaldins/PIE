"""Bind actual emitted program data to universal Lean execution certificates.

The external adapter checks the emitted Python AST against the frozen template
and translates its exact rational DATA literal. Lean independently checks frame
intertwining, query factorization and observation support, then proves every
finite action-word trace for every source satisfying those observations.

AST parsing and Python/Fraction execution remain explicit trusted semantic
boundaries; this is not a proof of the Python interpreter or SymPy algorithm.
"""
import ast
import argparse
import hashlib
import json
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PUB=Path(os.environ.get('PIE_PUBLICATION_ROOT',str(ROOT / 'publication/dichotomy_of_a_multifaceted_holonomy_v0_14')))
sys.path.insert(0, str(PUB / 'reproduce/vendor'))
import sympy as sp

TEMPLATE = '''from fractions import Fraction
DATA = None
_state = []
def reset():
    global _state
    _state = [Fraction(v) for v in DATA['coordinates']]
def apply(action):
    global _state
    a = DATA['frame']['actions'][action]
    _state = [sum(Fraction(v)*x for v,x in zip(row,_state)) for row in a]
def read(query):
    return sum(Fraction(v)*x for v,x in zip(DATA['frame']['queries'][query],_state))
reset()
'''

def bind(p):
    return {'path': str(p), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}

def q(v):
    v = sp.Rational(v)
    return str(v.p) if v.q == 1 else '(' + str(v.p) + '/' + str(v.q) + ')'

def vector(values):
    return '![' + ','.join(q(v) for v in values) + ']' if values else '(fun i : Fin 0 => Fin.elim0 i)'

def matrix(m):
    if m.rows == 0:
        return '(fun i : Fin 0 => Fin.elim0 i)'
    if m.cols == 0:
        return '(fun _ i => Fin.elim0 i)'
    return '!![' + ';'.join(','.join(q(v) for v in m.row(i)) for i in range(m.rows)) + ']'

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run',type=Path,default=HERE / 'adversarial_runs/20261129T144708')
    run = parser.parse_args().run.resolve()
    results = json.loads((run / 'RESULTS.json').read_text())
    bindings = []
    code = ['import ConstructorSemantics\nset_option autoImplicit false\nset_option maxHeartbeats 16000000\nnamespace CertificationSuccessor.ActualPrograms\n']
    for number, result in enumerate(results):
        if not result['passed']:
            raise ValueError('cannot silently exclude a failed actual case')
        actual = result['actual']
        program = Path(actual['program'])
        tree = ast.parse(program.read_text())
        payload = ast.literal_eval(tree.body[1].value)
        tree.body[1].value = ast.Constant(value=None)
        if ast.dump(tree, include_attributes=False) != ast.dump(ast.parse(TEMPLATE), include_attributes=False):
            raise ValueError('actual program does not match the admitted template')
        requests = list(run.glob(result['case'] + '_*_execute.request.json'))
        if len(requests) != 1:
            raise ValueError('ambiguous actual execution request')
        request = json.loads(requests[0].read_text())
        contract = request['contract']
        n = contract['dimension']
        frame = payload['frame']
        r = frame['rank']
        names = list(contract['actions'])
        observations = request['observations']
        m = len(observations)
        R = sp.Matrix(frame['frame']) if r else sp.zeros(0, n)
        M = sp.Matrix([v['row'] for v in observations]) if m else sp.zeros(0, n)
        K = sp.zeros(r, m)
        for i in range(r):
            sol, params = M.T.gauss_jordan_solve(R[i, :].T)
            sol = sol.subs({symbol: 0 for symbol in params.free_symbols})
            K[i, :] = sol.T
        b = [v['value'] for v in observations]
        tag = 'case' + str(number)
        c = tag + 'Certificate'
        definitions = [c, tag+'M', tag+'K', tag+'B', tag+'Initial']
        actions = '![' + ','.join(matrix(sp.Matrix(contract['actions'][name])) for name in names) + ']'
        reduced = '![' + ','.join(matrix(sp.Matrix(frame['actions'][name]) if r else sp.zeros(0, 0)) for name in names) + ']'
        code.append(f'''def {c} : LinearCertificate {n} {r} (Fin {len(names)}) (Fin 1) where
  sourceActions := {actions}
  reducedActions := {reduced}
  frame := {matrix(R)}
  sourceQueries := ![{vector(contract['queries']['task'])}]
  reducedQueries := ![{vector(frame['queries']['task'])}]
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
def {tag}M : Matrix (Fin {m}) (Fin {n}) ℚ := {matrix(M)}
def {tag}K : Matrix (Fin {r}) (Fin {m}) ℚ := {matrix(K)}
def {tag}B : Fin {m} → ℚ := {vector(b)}
def {tag}Initial : Fin {r} → ℚ := {vector(payload['coordinates'])}
theorem {tag}Supported : {c}.frame = {tag}K * {tag}M := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [{','.join(definitions)}, Matrix.mul_apply, Fin.sum_univ_succ, Fin.succ]
theorem {tag}InitialCorrect : {tag}K.mulVec {tag}B = {tag}Initial := by
  ext i; fin_cases i <;>
    norm_num [{','.join(definitions)}, Matrix.mulVec, dotProduct, Fin.sum_univ_succ, Fin.succ]
theorem {tag}EveryConsistentSource (x : Fin {n} → ℚ) (hx : {tag}M.mulVec x = {tag}B)
    (word : List (Fin {len(names)})) :
    executeTrace {c}.sourceActions ({c}.sourceQueries 0) word x =
      executeTrace {c}.reducedActions ({c}.reducedQueries 0) word {tag}Initial := by
  have h := supported_successor_for_every_source {c} {tag}M {tag}K {tag}B {tag}Supported x hx 0 word
  rwa [{tag}InitialCorrect] at h
#print axioms {tag}EveryConsistentSource
''')
        bindings.append({'case': result['case'], 'program': bind(program),
                         'actual_execution_request': bind(requests[0]),
                         'template_ast_checked': True,
                         'kernel_theorem': 'CertificationSuccessor.ActualPrograms.'+tag+'EveryConsistentSource',
                         'semantic_boundary': 'External AST adapter and Python/Fraction operational semantics remain trusted; not a universal RREF implementation proof.'})
    code.append('end CertificationSuccessor.ActualPrograms\n')
    (HERE / 'formal/ActualPrograms.lean').write_text('\n'.join(code), encoding='utf-8')
    (HERE / 'ACTUAL_PROGRAM_BINDINGS.json').write_text(json.dumps(bindings, indent=2)+'\n')

if __name__ == '__main__':
    main()

"""Derive the frozen field's jets and emit Lean obligations for every passage.

SymPy supplies candidate polynomial normal forms. The generated Lean file checks
their Lie recurrences and their observation matrices before using their ranks.
The two oscillator coordinates retain the known time-dependent drive; they are
not extra unknown state coordinates in the five-column observation matrix.
"""
import hashlib
import ast
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT/'publication/dichotomy_of_a_multifaceted_holonomy_v0_14/reproduce/vendor'))
import sympy as sp

def rational(v):
    v = sp.Rational(v)
    return str(v.p) if v.q == 1 else f'({v.p}/{v.q})'

def real_expr(p, variables):
    if p.is_Rational:
        return rational(p)
    if p.is_Symbol:
        return str(p)
    if p.is_Add:
        return '(' + ' + '.join(real_expr(a, variables) for a in p.args) + ')'
    if p.is_Mul:
        return '(' + ' * '.join(real_expr(a, variables) for a in p.args) + ')'
    if p.is_Pow:
        return '(' + real_expr(p.base, variables) + ')^' + str(p.exp)
    raise ValueError(p)

def poly_expr(p, variables):
    terms = []
    for powers, coefficient in sp.Poly(p, *variables).terms():
        factors = ['pC (' + rational(coefficient) + ' : ℝ)']
        for i, power in enumerate(powers):
            if power:
                factors.append(f'(pX {i})' + (f'^{power}' if power != 1 else ''))
        terms.append('(' + ' * '.join(factors) + ')')
    return ' + '.join(terms) if terms else '0'

def matrix_expr(m):
    return '!![' + ';\n  '.join(','.join(real_expr(a, []) for a in m.row(i)) for i in range(m.rows)) + ']'

def main():
    u, za, zu, c, p, co, si, alpha, gamma, u0 = sp.symbols('u za zu c p co si alpha gamma u0')
    variables = [u, za, zu, c, p, co, si, alpha, gamma, u0]
    point = {u:u0, za:sp.Rational(1,2), zu:u0, c:0, p:0, co:0, si:1}
    old = ROOT/'PIE_v2.0/piles/research_process_discovery_update_v0_1/manuscripts/dichotomy_of_a_multifaceted_holonomy_v0_4/NEURAL_OBSERVATION_PROBE.json'
    old_data = json.loads(old.read_text())
    source = ROOT/'PIE_v2.0/piles/whole_manuscript_frozen_certification_v0_1/frozen/objects/616d149f8e15bec69ff1d18ec44606da021d4b26af543869dec44285e26ca7ba.py'
    source_text = source.read_text()
    source_tree = ast.parse(source_text)
    parameters = next(n for n in source_tree.body if isinstance(n,ast.ClassDef) and n.name=='Parameters')
    defaults = {n.target.id:n.value for n in parameters.body if isinstance(n,ast.AnnAssign)}
    field_class = next(n for n in source_tree.body if isinstance(n,ast.ClassDef) and n.name=='Field')
    rates = next(n for n in field_class.body if isinstance(n,ast.FunctionDef) and n.name=='rates')
    local_names = {name:i for i,name in enumerate(['u','za','zu','conn','pressure'])}
    local_a = next(n.value for n in rates.body if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='a' for t in n.targets))
    def lower(node):
        if isinstance(node,ast.Constant):
            return rational(sp.Rational(ast.get_source_segment(source_text,node)))
        if isinstance(node,ast.Name):
            if node.id in local_names:return f'(y {local_names[node.id]})'
            if node.id=='a':return '('+lower(local_a)+')'
            return {'ALPHA':'alpha','QP':'gamma','Q0':'u0','t':'t'}[node.id]
        if isinstance(node,ast.Attribute):
            if node.attr=='phases':return '(Real.pi/2)'
            return lower(defaults[node.attr])
        if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):return '(-'+lower(node.operand)+')'
        if isinstance(node,ast.BinOp):
            op={ast.Add:'+',ast.Sub:'-',ast.Mult:'*',ast.Div:'/'}[type(node.op)]
            return '('+lower(node.left)+' '+op+' '+lower(node.right)+')'
        if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and node.func.attr=='cos':
            return '(Real.cos '+lower(node.args[0])+')'
        raise ValueError(ast.dump(node))
    returned = next(n.value for n in rates.body if isinstance(n,ast.Return))
    source_vector = '!['+','.join(lower(e) for e in returned.args[0].elts)+']'
    code = ['''import PolynomialDifferential
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
set_option autoImplicit false
set_option maxHeartbeats 64000000
set_option maxRecDepth 4096
noncomputable section
namespace CertificationSuccessor.NeuralJets
abbrev P := MvPolynomial (Fin 10) ℝ
abbrev pC (r : ℝ) : P := MvPolynomial.C r
abbrev pX (i : Fin 10) : P := MvPolynomial.X i
def point (alpha gamma u0 : ℝ) : Fin 10 → ℝ := ![u0,1/2,u0,0,0,0,1,alpha,gamma,u0]
def lie (F : Fin 10 → P) (p : P) : P := ∑ i, MvPolynomial.pderiv i p * F i
''']
    code.append(f'def sourceScalarRates (alpha gamma u0 t : ℝ) (y : Fin 5 → ℝ) : Fin 5 → ℝ := {source_vector}\n')
    code.append('''def augmentedState (alpha gamma u0 t : ℝ) (y : Fin 5 → ℝ) : Fin 10 → ℝ :=
  ![y 0,y 1,y 2,y 3,y 4,Real.cos (2*t+Real.pi/2),Real.sin (2*t+Real.pi/2),alpha,gamma,u0]
''')
    all_models = {}
    for name, timed in [('timed', True), ('frozen', False)]:
        drive = sp.Rational(1,2) + p + (co/4 if timed else 0)
        F = [-10*alpha*(u-u0)+10*gamma*c*drive, drive-za, u-zu,
             (u*za-drive*zu-c/1000)/100, -p/3,
             -2*si if timed else sp.Integer(0), 2*co if timed else sp.Integer(0),
             sp.Integer(0), sp.Integer(0), sp.Integer(0)]
        F = list(map(sp.expand, F))
        jets = [u]
        for k in range(4):
            jets.append(sp.expand(sum(sp.diff(jets[-1], x)*v for x,v in zip(variables,F))))
        O = sp.Matrix([[sp.expand(sp.diff(jet, x).subs(point)) for x in variables[:5]] for jet in jets])
        if timed:
            assert all(sp.expand(O[i,j]-sp.sympify(old_data['driven_observation_matrix'][i][j],
                       locals={str(v):v for v in variables})) == 0
                       for i in range(5) for j in range(5))
        all_models[name] = {'field':[str(v) for v in F], 'jets':[str(v) for v in jets],
                            'observation_matrix':[[str(v) for v in O.row(i)]for i in range(5)],
                            'determinant':str(sp.factor(O.det()))}
        code.append(f'def {name}Field : Fin 10 → P := ![' + ',\n  '.join(poly_expr(f, variables) for f in F) + ']\n')
        for k, jet in enumerate(jets):
            code.append(f'def {name}Jet{k} : P := {poly_expr(jet, variables)}\n')
        code.append(f'def {name}Jets : Fin 5 → P := ![' + ','.join(name+'Jet'+str(k) for k in range(5)) + ']\n')
        for k in range(4):
            gradient=[sp.expand(sp.diff(jets[k],v))for v in variables]
            code.append(f'def {name}Gradient{k} : Fin 10 → P := !['+','.join(poly_expr(v,variables)for v in gradient)+']\n')
            code.append(f'''theorem {name}GradientCorrect{k} (x : Fin 10 → ℝ) (i : Fin 10) :
    MvPolynomial.eval x (MvPolynomial.pderiv i {name}Jet{k}) =
      MvPolynomial.eval x ({name}Gradient{k} i) := by
  fin_cases i <;> norm_num [{name}Jet{k},{name}Gradient{k},pC,pX,
    MvPolynomial.pderiv_mul,MvPolynomial.pderiv_pow,MvPolynomial.pderiv_C,
    MvPolynomial.pderiv_X,Pi.single_apply,apply_ite,map_add,map_mul,map_pow] <;> ring
''')
            code.append(f'''theorem {name}Recurrence{k} (x : Fin 10 → ℝ) :
    MvPolynomial.eval x (lie {name}Field {name}Jet{k}) =
      MvPolynomial.eval x {name}Jet{k+1} := by
  simp only [lie,map_sum,map_mul]
  simp_rw [{name}GradientCorrect{k}]
  norm_num [{name}Field,{name}Gradient{k},{name}Jet{k+1},pC,pX,
    Fin.sum_univ_succ,Fin.succ,map_add,map_mul,map_pow]
  all_goals ring
theorem {name}Differential{k} (x : Fin 10 → ℝ) :
    fderiv ℝ (fun y => MvPolynomial.eval y {name}Jet{k}) x
      (fun i => MvPolynomial.eval x ({name}Field i)) =
        MvPolynomial.eval x {name}Jet{k+1} := by
  rw [polynomial_field_derivative]
  exact {name}Recurrence{k} x
''')
        code.append(f'''def {name}Matrix (alpha gamma u0 : ℝ) : Matrix (Fin 5) (Fin 5) ℝ :=
  {matrix_expr(O)}
def {name}Jacobian (alpha gamma u0 : ℝ) : Matrix (Fin 5) (Fin 5) ℝ := fun i j =>
  MvPolynomial.eval (point alpha gamma u0) (MvPolynomial.pderiv (⟨j.val, by omega⟩ : Fin 10) ({name}Jets i))
theorem {name}JacobianDerived (alpha gamma u0 : ℝ) :
    {name}Jacobian alpha gamma u0 = {name}Matrix alpha gamma u0 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [{name}Jacobian, {name}Matrix, {name}Jets,pC,pX,
      {','.join(name+'Jet'+str(k)for k in range(5))}, point,
      MvPolynomial.pderiv_mul, MvPolynomial.pderiv_pow, MvPolynomial.pderiv_C,
      MvPolynomial.pderiv_X, Pi.single_apply, apply_ite, map_add, map_mul, map_pow] <;> ring
theorem {name}JacobianIsDerivative (alpha gamma u0 : ℝ) (i j : Fin 5) :
    fderiv ℝ (fun x => MvPolynomial.eval x ({name}Jets i)) (point alpha gamma u0)
      (Pi.single (⟨j.val, by omega⟩ : Fin 10) 1) = {name}Matrix alpha gamma u0 i j := by
  rw [polynomial_coordinate_derivative]
  exact congrFun (congrFun ({name}JacobianDerived alpha gamma u0) i) j
''')
    code.append('''theorem fieldMatchesFrozenSource (alpha gamma u0 t : ℝ) (y : Fin 5 → ℝ) :
    (fun i : Fin 5 => MvPolynomial.eval (augmentedState alpha gamma u0 t y)
      (timedField (⟨i.val, by omega⟩ : Fin 10))) = sourceScalarRates alpha gamma u0 t y := by
  ext i
  fin_cases i <;> norm_num [timedField, sourceScalarRates, augmentedState,pC,pX,map_add, map_mul, map_pow] <;> ring

theorem timedDeterminant (alpha gamma u0 : ℝ) :
    (timedMatrix alpha gamma u0).det = 29*gamma^4*u0^2/28800 := by
  norm_num [timedMatrix, Matrix.det_succ_row_zero, Fin.sum_univ_succ,
    Matrix.submatrix_apply, Matrix.det_unique, Fin.succ, Fin.succAbove]
  all_goals ring
theorem timedRank (alpha gamma u0 : ℝ) (hg : 0 < gamma) (hu : 0 < u0) :
    (timedJacobian alpha gamma u0).rank = 5 := by
  rw [timedJacobianDerived]
  have hdet : (timedMatrix alpha gamma u0).det ≠ 0 := by
    rw [timedDeterminant]
    positivity
  simpa using Matrix.rank_of_det_ne_zero hdet
def frozenFactor (alpha gamma u0 : ℝ) : Matrix (Fin 5) (Fin 4) ℝ :=
  (frozenMatrix alpha gamma u0).submatrix id ![0,2,3,4]
def frozenReassembly (u0 : ℝ) : Matrix (Fin 4) (Fin 5) ℝ :=
  !![1,0,0,0,0; 0,-2*u0,1,0,0; 0,0,0,1,0; 0,0,0,0,1]
theorem frozenFactorization (alpha gamma u0 : ℝ) :
    frozenMatrix alpha gamma u0 = frozenFactor alpha gamma u0 * frozenReassembly u0 := by
  ext i j; fin_cases i <;> fin_cases j <;>
    norm_num [frozenMatrix, frozenFactor, frozenReassembly, Matrix.mul_apply,
      Matrix.submatrix_apply, Fin.sum_univ_succ, Fin.succ] <;> ring
theorem frozenMinor (alpha gamma u0 : ℝ) :
    ((frozenMatrix alpha gamma u0).submatrix
      (fun i : Fin 4 => (⟨i.val, by omega⟩ : Fin 5)) ![0,2,3,4]).det = gamma^3*u0/480 := by
  norm_num [frozenMatrix, Matrix.submatrix_apply, Matrix.det_succ_row_zero,
    Fin.sum_univ_succ, Matrix.det_unique, Fin.succ]
  all_goals ring
theorem frozenRank (alpha gamma u0 : ℝ) (hg : 0 < gamma) (hu : 0 < u0) :
    (frozenJacobian alpha gamma u0).rank = 4 := by
  rw [frozenJacobianDerived]
  apply le_antisymm
  · rw [frozenFactorization]
    exact (Matrix.rank_mul_le_left _ _).trans (by simpa using (frozenFactor alpha gamma u0).rank_le_card_width)
  · have hdet : ((frozenMatrix alpha gamma u0).submatrix
        (fun i : Fin 4 => (⟨i.val, by omega⟩ : Fin 5)) ![0,2,3,4]).det ≠ 0 := by
      rw [frozenMinor]
      positivity
    have hr := Matrix.rank_of_det_ne_zero hdet
    have hb := Matrix.rank_submatrix_le (frozenMatrix alpha gamma u0)
      (fun i : Fin 4 => (⟨i.val, by omega⟩ : Fin 5)) ![0,2,3,4]
    rw [hr] at hb
    simpa using hb
#print axioms timedRank
#print axioms frozenRank
end CertificationSuccessor.NeuralJets
''')
    (HERE/'formal/NeuralJets.lean').write_text('\n'.join(code), encoding='utf-8')
    witness = {'source':old_data['source'], 'source_ast_lowering':'Field.rates one-channel real-arithmetic denotation with exact decimal default parameters; NumPy IEEE rounding is outside this differential model', 'prior_probe_sha256':hashlib.sha256(old.read_bytes()).hexdigest(),
               'state_order':list(map(str,variables)), 'models':all_models,
               'driven_matrix_matches_prior':True,'lean_proofs_required':True}
    (HERE/'NEURAL_JET_DERIVATION.json').write_text(json.dumps(witness,indent=2)+'\n')

if __name__ == '__main__':
    main()

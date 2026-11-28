"""Independent exact checks of the finite examples printed in the paper.

These checks neither certify the infinite-dimensional hypotheses nor rerun
external coding operations. Run with a Python environment containing SymPy.
"""
from pathlib import Path
import hashlib, json, sys
from itertools import product
import sympy as s

OUT=Path(__file__).resolve().parent
records=[]
def check(name, condition, evidence):
    if not bool(condition): raise AssertionError(name)
    records.append(dict(id=name,passed=True,evidence=evidence))

A=s.Matrix([[0,-1,0],[1,0,0],[0,0,1]])
B=s.Matrix([[1,0,0],[0,0,-1],[0,1,0]])
H=B.inv()*A.inv()*B*A;v=s.Matrix([1,2,3])
check('finite_holonomy',H==s.Matrix([[0,0,-1],[1,0,0],[0,-1,0]]) and H*v==s.Matrix([-3,1,-2]),str(H))
check('invariant_not_configuration',(v.dot(v),(H*v).dot(H*v))==(14,14) and ((H*v)[2]**2,v[2]**2)==(4,9),{'norms':[14,14],'third_squared':[9,4]})
X=s.Matrix(3,3,s.symbols('x:9'));P=s.diag(1,0,0);Q=s.eye(3)-P
comm=lambda x,y:x*y-y*x
check('projector_blocks',P*X*P+comm(P,comm(P,X))+Q*X*Q==X,'symbolic 3x3')
L=s.diag(11/(4*s.sqrt(2)),11/(4*s.sqrt(2)),s.Rational(11,4))
check('metric_and_sign',L.T*L==(-L).T*(-L) and L.det()==s.Rational(1331,128) and (-L).det()==-s.Rational(1331,128),{'metric':str(L.T*L),'determinants':['1331/128','-1331/128']})
B5=s.Matrix([[25,30],[30,36]]);B6=s.Matrix([[36,30],[30,25]]);swap=s.Matrix([[0,1],[1,0]])
check('rank_face_conjugacy',swap*B5*swap==B6 and set(B5.eigenvals())=={0,61},str(B5.eigenvals()))
beta=s.Rational(1,60);omega=s.Rational(2640,2641);rho=s.Rational(1,2641)
check('numerical_cascade',11**2+60**2==61**2 and omega+rho==1 and 44*60==2640,'conditional finite construction')
C=1-(beta**2/120-(1/(480*s.pi))**2/8)
check('constant_residue',s.simplify(C-(s.Rational(431999,432000)+1/(1843200*s.pi**2)))==0,{'deficit_ppm':str(s.N((1-C)*10**6,18))})
z=s.symbols('z');m=z**2*(z-1);f=3+2*z+5*z*z
jet=lambda f:s.Matrix([f.subs(z,0),s.diff(f,z).subs(z,0),f.subs(z,1)])
check('jet_source_nonuniqueness',jet(f)==jet(f+m) and (f.subs(z,2),(f+m).subs(z,2))==(27,31),{'source_dimension':5,'jet_rank':3,'raw_values':[27,31]})
a,b,c=s.symbols('a b c');r=a+b*z+(c-a-b)*z*z
check('jet_task_weights',s.expand(r.subs(z,2)-(4*c-3*a-2*b))==0 and 4*10-3*3-2*3==25,'weights (-3,-2,4)')
check('derivative_breaks_quotient',jet(m)==s.zeros(3,1) and jet(s.diff(m,z))!=s.zeros(3,1),str(jet(s.diff(m,z))))
q=s.Matrix([[1,0,0,0]]);T=s.eye(4);T[0,0]=0;T[1,1]=0;T[0,1]=T[1,0]=1
def frame(q,actions):
    R=q
    while True:
        M=R.col_join(s.Matrix.vstack(*(R*x for x in actions)))
        bases=M.T.columnspace();new=s.Matrix.vstack(*(b.T for b in bases))
        if new.rows==R.rows:return new
        R=new
R=frame(q,[T]);T2=T.copy();T2[1,2]=1;R2=frame(q,[T,T2])
check('task_frame_expands',R.rows==2 and R2.rows==3,{'ranks':[R.rows,R2.rows],'remaining':4-R2.rows})
T3=T.copy();T3[0,0]=2
check('same_frame_different_law',frame(q,[T3]).rowspace()==R.rowspace() and R*T3!=R*T,'carrier equal, induced maps different')
channel=s.Matrix([[1,1,0],[0,0,1]]);reverse=s.Matrix([[s.Rational(1,3),0],[s.Rational(2,3),0],[0,1]])
t=s.symbols('t');prob=s.Matrix([t/3,2*t/3,1-t])
check('conditional_recovery',reverse*channel*prob==prob and channel*s.Matrix([-1,1,0])==s.zeros(2,1),'lossy globally, exact on declared ratio family')
u=s.symbols('u');check('nonlinear_hessian',s.diff(u*u,u,2)==2 and s.diff(z,z,2)==0,'gradient/chart second derivative is necessary')
for n,Ln in [(1,4),(2,4),(3,4)]:
    verts=list(product(range(Ln),repeat=n));edges=set()
    for x in verts:
        for j in range(n):
            y=list(x);y[j]=(y[j]+1)%Ln;edges.add(tuple(sorted((x,tuple(y)))))
    parity=lambda x:sum(x)%2==0
    slab=lambda x:x[0]<Ln//2
    crossing=lambda cut:sum(cut(a)!=cut(b) for a,b in edges)
    check('interface_n'+str(n),crossing(parity)==n*Ln**n and crossing(slab)==2*Ln**(n-1),{'n':n,'L':Ln,'parity':crossing(parity),'slab':crossing(slab)})
check('asymptotic_not_finite',all(s.Rational(1,2)**n>0 for n in range(100)),'counterexample e_n=2^(-n); not a proof by finite testing')
result={'schema':'holonomy-printed-finite-controls-v0.1','passed':True,'count':len(records),'checks':records,'python':sys.executable,'sympy':s.__version__,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'boundary':'Exact finite examples only. No new runtime/core update or universal theorem certification.'}
(OUT/'PRINTED_CONTROLS.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'passed':True,'checks':len(records),'result':str(OUT/'PRINTED_CONTROLS.json')}))

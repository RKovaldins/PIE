from itertools import product, combinations
from sympy import Matrix, eye, diag, Rational, symbols
A = Matrix([[0,-1,0],[1,0,0],[0,0,1]])
B = Matrix([[1,0,0],[0,0,-1],[0,1,0]])
C = Matrix([[1,1,0],[0,1,0],[0,0,2]])
H = B.inv()*A.inv()*B*A
assert H == Matrix([[0,0,-1],[1,0,0],[0,-1,0]])
x = Matrix([1,2,3])
assert H*x == Matrix([-3,1,-2])
assert (H*x).dot(H*x) == x.dot(x) == 14
Hp = C*H*C.inv()
metric = C.inv().T*C.inv()
assert Hp.T*metric*Hp == metric
assert Hp*C*x == C*H*x
lam = symbols('lam')
assert H.charpoly(lam).as_expr() == lam**3-1
assert Hp.charpoly(lam) == H.charpoly(lam)
h = [eye(3), A, B*A, B, eye(3)]
T = eye(3)
for i in range(4): T = (h[i+1]*h[i].inv())*T
assert T == eye(3)
assert A*B != B*A
P = Matrix([[0,1],[1,0]])
B5 = Matrix([[25,30],[30,36]])
B6 = Matrix([[36,30],[30,25]])
assert P*B5*P == B6 and P*P == eye(2)
assert set(B5.eigenvals()) == set(B6.eigenvals()) == {0,61}
for k in (5,6):
    assert k*k + 2*k*(11-k) + (11-k)**2 == 121
visible = Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,0]])
retained = Matrix([[0,0,0,1]])
assert visible.rank() == 3
assert visible.col_join(retained) == eye(4)
rows = list(product((False,True),repeat=4))
policies = [lambda z:z[0], lambda z:z[2], lambda z:all(z)]
survive = [i for i,f in enumerate(policies)
           if any(f(z) for z in rows)
           and all(not f(z) or all(z) for z in rows)]
assert survive == [2]
for size in range(5):
    for U in combinations(range(4),size):
        sufficient = all(not all(z[i] for i in U) or all(z)
                         for z in rows)
        assert sufficient == (size == 4)
print('Exact transport, rank and finite-policy checks passed')

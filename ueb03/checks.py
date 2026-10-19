"""Exact symbolic checks and independent LP checks for Exercise sheet 3.
Run with the math virtual environment (SymPy, NumPy, SciPy).
"""
from itertools import combinations
import sympy as s
import numpy as np
from scipy.optimize import linprog

x1, x2, x3, x4, x5, x6 = s.symbols('x1 x2 x3 x4 x5 x6', real=True)

# Classroom task 3.1: slack dictionary, all vertices, and basic point.
cx1, cx2 = 1-x3+x4, 1-x4
assert s.expand(cx1+cx2+x3-2) == 0
assert s.expand(cx2+x4-1) == 0
assert (cx1.subs({x3:0,x4:0}), cx2.subs({x3:0,x4:0})) == (1,1)
C = s.Matrix([[1,1],[0,1],[-1,0],[0,-1]])
d = s.Matrix([2,1,0,0])
vertices = set()
for ids in combinations(range(4),2):
    M = C[list(ids),:]
    if M.det() == 0:
        continue
    p = M.inv()*d[list(ids),:]
    if all(v >= 0 for v in d-C*p):
        vertices.add(tuple(p))
assert vertices == {(0,0),(2,0),(1,1),(0,1)}
print('Classroom 3.1: dictionary verified; vertices', sorted(vertices), '; basic point (1,1).')

# Exercise 3.1: nontrivial choice of basis B={1,2}.
A = s.Matrix([[1,2,1,1,0],[2,1,2,0,1]])
b = s.Matrix([4,5])
AB = A[:,[0,1]]
AN = A[:,[2,3,4]]
xN = s.Matrix([x3,x4,x5])
assert AB.det() == -3
assert AB.inv() == s.Matrix([[-s.Rational(1,3),s.Rational(2,3)],
                            [s.Rational(2,3),-s.Rational(1,3)]])
dictionary = s.simplify(AB.inv()*(b-AN*xN))
assert dictionary == s.Matrix([2-x3+x4/3-2*x5/3,1-2*x4/3+x5/3])
assert s.simplify(AB*dictionary+AN*xN-b) == s.zeros(2,1)
assert dictionary.subs({x3:0,x4:0,x5:0}) == s.Matrix([2,1])
print('Exercise 3.1: det(A_B)=-3; A_B^{-1}=', AB.inv())
print('Exercise 3.1: x_B=',dictionary, '; basic point (2,1,0,0,0).')

# Exercise 3.2: initial slack dictionary and coordinate directions.
D = s.Matrix([3+x1-2*x2-3*x3,2-x1+x2+2*x3,7-2*x1-x2-x3])
AA = s.Matrix([[-1,2,3],[1,-1,-2],[2,1,1]])
bb = s.Matrix([3,2,7])
assert s.simplify(AA*s.Matrix([x1,x2,x3])+D-bb) == s.zeros(3,1)
assert D.subs({x1:0,x2:0,x3:0}) == s.Matrix([3,2,7])
z = x1-2*x2-3*x3
assert z.subs({x1:0,x2:0,x3:0}) == 0
assert min(s.Rational(2),s.Rational(7,2)) == 2
assert D.subs({x1:2,x2:0,x3:0}) == s.Matrix([5,0,3])
assert min(s.Rational(3,2),s.Rational(7)) == s.Rational(3,2)
assert min(s.Rational(1),s.Rational(7)) == 1
assert z.subs({x1:0,x2:s.Rational(3,2),x3:0}) == -3
assert z.subs({x1:0,x2:0,x3:1}) == -3
print('Exercise 3.2: origin slacks (3,2,7), z=0; x1 limit=2, slacks=(5,0,3).')
print('Coordinate x2 limit=3/2, x3 limit=1; each positive step decreases z.')

# Exercise 3.3: pivot and global optimality certificate.
pivot = {x1:2+x2+2*x3-x5, x4:5-x2-x3-x5, x6:3-3*x2-5*x3+2*x5}
std = s.Matrix([-x1+2*x2+3*x3+x4-3,
                x1-x2-2*x3+x5-2,
                2*x1+x2+x3+x6-7])
assert s.simplify(std.subs(pivot, simultaneous=True)) == s.zeros(3,1)
assert s.expand(z.subs(pivot)) == 2-x2-x3-x5
opt = {x1:2,x2:0,x3:0,x4:5,x5:0,x6:3}
assert std.subs(opt) == s.zeros(3,1)
assert z.subs(opt) == 2
res = linprog([-1,2,3],A_ub=np.array(AA).astype(float),
              b_ub=np.array(bb).astype(float).ravel(),bounds=[(0,None)]*3,
              method='highs')
assert res.success, res.message
assert np.allclose(res.x,[2,0,0])
assert np.isclose(-res.fun,2)
# Independent upper bound z = (row 2 left hand side) - x2 - x3 <= 2.
assert s.expand(z-(x1-x2-2*x3-x2-x3)) == 0
print('Exercise 3.3: pivot dictionary and z=2-x2-x3-x5 verified.')
print('SciPy optimum:',res.x,'objective:',-res.fun,'slacks:',res.ineqlin.residual)
print('All exact and numerical checks passed.')

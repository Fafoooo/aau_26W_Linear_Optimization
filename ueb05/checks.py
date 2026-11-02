"""Exact algebra, independent LP solution, and programming regression tests.
Run with a Python environment providing numpy, scipy, sympy.
"""
from pathlib import Path
import importlib.util
import itertools
import sympy as s
import numpy as np
from scipy.optimize import linprog

x1, x2, u, v, w, t = s.symbols('x1 x2 s1 s2 s3 t')
R = s.Rational
initial = {u: 16-2*x1+x2, v: 5+x1-x2, w: 10-x1-x2, 'z': x1+x2}

def pivot(D, enter, leave):
    expr = s.solve(s.Eq(leave, D[leave]), enter)[0]
    return {enter: expr, **{k: s.expand(e.subs(enter, expr))
                             for k,e in D.items() if k != leave}}

def same(actual, expected):
    assert actual.keys() == expected.keys()
    for key in expected:
        assert s.simplify(actual[key] - expected[key]) == 0, (key, actual[key])

p = pivot(initial, x1, u)
same(p, {x1: 8+x2/2-u/2, v: 13-x2/2-u/2,
         w: 2-3*x2/2+u/2, 'z': 8+3*x2/2-u/2})
p = pivot(p, x2, w)
same(p, {x2: R(4,3)+u/3-2*w/3, x1: R(26,3)-u/3-w/3,
         v: R(37,3)-2*u/3+w/3, 'z': 10-w})
q = pivot(initial, x2, v)
same(q, {x2: 5+x1-v, u: 21-x1-v, w: 5-2*x1+v, 'z': 5+2*x1-v})
q = pivot(q, x1, w)
same(q, {x1: R(5,2)+v/2-w/2, x2: R(15,2)-v/2-w/2,
         u: R(37,2)-3*v/2+w/2, 'z': 10-w})
for point, slack in [((R(26,3), R(4,3)), (0,R(37,3),0)),
                     ((R(5,2),R(15,2)), (R(37,2),0,0))]:
    substitution = dict(zip((x1,x2),point))
    assert tuple(initial[k].subs(substitution) for k in (u,v,w)) == slack
    assert sum(point) == 10
assert min(R(16,2),R(10,1)) == 8
assert min(R(13,1)/R(1,2),R(2,1)/R(3,2)) == R(4,3)
assert min(R(5,1),R(10,1)) == 5
assert min(R(21,1),R(5,2)) == R(5,2)
A = s.Matrix([[2,-1],[-1,1],[1,1],[-1,0],[0,-1]])
b = s.Matrix([16,5,10,0,0])
vertices = set()
for rows in itertools.combinations(range(5),2):
    M = A[list(rows),:]
    if M.det() == 0:
        continue
    pt = M.inv()*b[list(rows),:]
    if all(a <= bb for a,bb in zip(A*pt,b)):
        vertices.add(tuple(pt))
assert vertices == {(0,0),(8,0),(R(26,3),R(4,3)),(R(5,2),R(15,2)),(0,5)}
segment_slack = [s.expand(initial[k].subs({x1:t,x2:10-t})) for k in (u,v,w)]
assert segment_slack == [26-3*t,2*t-5,0]
for end in (R(5,2), R(26,3)):
    assert all(expr.subs(t,end) >= 0 for expr in segment_slack)
result = linprog([-1,-1], A_ub=np.array(A[:3,:]).astype(float),
                 b_ub=np.array(b[:3,:]).astype(float).ravel(), bounds=(0,None))
assert result.success and np.isclose(-result.fun,10)
# Homogeneous cone identity underlying Exercise 5.2, componentwise.
a, d, lam = s.symbols('a d lambda')
assert s.expand(a*(lam*d)-lam*(a*d)) == 0
print('PASS: all four pivot dictionaries, ratios, endpoint checks, vertices, optimal segment, LP optimum 10')

spec = importlib.util.spec_from_file_location('sheet', Path(__file__).with_name('LASTNAME_sheet_05.py'))
assert spec is not None and spec.loader is not None
code = importlib.util.module_from_spec(spec)
spec.loader.exec_module(code)
D = code.example_2_2()
np.testing.assert_array_equal(D['A_bar'], [[2,3,0],[1,0,2],[1,2,1]])
np.testing.assert_array_equal(D['b_bar'], [10,8,6])
np.testing.assert_array_equal(D['c_bar_N'], [-1,2,6])
assert D['z_bar'] == 0
np.testing.assert_array_equal(D['b_bar'] - D['A_bar'] @ np.array([0.,0.,4.]), [10,0,2])
assert D['c_bar_N'] @ np.array([0.,0.,4.]) == 24
assert min(R(26,3)/R(1,3),R(37,3)/R(2,3)) == R(37,2)
assert p[x1].subs({u:R(37,2),w:0}) == R(5,2)
assert p[x2].subs({u:R(37,2),w:0}) == R(15,2)
for costs in ([0,-1,0],[1e-10,0,-1]):
    assert code.choose_entering_variable_index({**D,'c_bar_N':costs}) is None
assert code.choose_entering_variable_index({**D,'N':[9,7,2],'c_bar_N':[2,2,-1]}) == 9
# Column with no positive entry; zero ratio; ratio tie; skipped row; reordered IDs.
for column, rhs, expected in [([-1,0,-2],[1,2,3],None),
                               ([1,2,0],[0,2,3],4),
                               ([1,2,1],[2,4,5],4),
                               ([0,2,1],[100,8,6],5)]:
    test = {**D,'A_bar':np.array(column,dtype=float).reshape(3,1),
            'N':[99], 'b_bar':np.array(rhs,dtype=float)}
    assert code.choose_leaving_variable_index(test,99) == expected
reordered = {**D,'N':[12,8,4],'B':[31,25,19]}
assert code.choose_entering_variable_index(reordered) == 4
assert code.choose_leaving_variable_index(reordered,4) == 25
for aa,bb,cc in [([[1]],[-1],[1]), ([[1]],[1],[1,2]), ([[float('nan')]],[1],[1])]:
    try:
        code.initial_simplex_dictionary(aa,bb,cc)
    except ValueError:
        pass
    else:
        raise AssertionError('invalid data accepted')
original_A = np.array([[1.]])
copy_D = code.initial_simplex_dictionary(original_A,[1],[1])
copy_D['A_bar'][0,0] = 7
assert original_A[0,0] == 1
print('PASS: optimality, tolerance, ties, unbounded column, degeneracy, ID mapping, invalid inputs, copies')

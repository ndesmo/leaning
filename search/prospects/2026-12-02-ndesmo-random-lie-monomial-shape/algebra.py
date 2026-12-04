"""Exact sixth-moment algebra of random Lie monomials in su(3).

su(3) is written as traceless Hermitian 3x3 matrices with bracket A o B = i[A,B],
p2(A) = tr A^2 (squared norm), p3(A) = det A.  For independent A, B with
conjugation-invariant laws, the vector m = (E p2^3, E p3^2) of A o B is a bilinear
function of the vectors of A and B:  m(AoB)_r = sum_ij c[r][i][j] m(A)_i m(B)_j.
This script computes c exactly (rationals) and prints it.  Usage: python algebra.py
"""
import sympy as sp, json
from sympy import Rational as R, I
V = t1, t2, x12, y12, x13, y13, x23, y23 = sp.symbols('t1 t2 x12 y12 x13 y13 x23 y23', real=True)
# invariant Gaussian, density exp(-tr B^2 / 2): diagonal of B is (t1+t2, -t1+t2, -2 t2)
# with t1 ~ N(0,1/2), t2 ~ N(0,1/6); off-diagonal entries x + iy with x, y ~ N(0,1/2).
var = [R(1, 2), R(1, 6)] + [R(1, 2)] * 6
z12, z13, z23 = x12 + I * y12, x13 + I * y13, x23 + I * y23
B = sp.Matrix([[t1 + t2, z12, z13], [sp.conjugate(z12), -t1 + t2, z23], [sp.conjugate(z13), sp.conjugate(z23), -2 * t2]])
P = lambda e: sp.Poly(sp.expand(e), *V, domain='QQ')
def gauss(p):
    tot = R(0)
    for mon, co in p.terms():
        if any(e % 2 for e in mon): continue
        w = co
        for s2, e in zip(var, mon):
            if e: w *= s2 ** (e // 2) * sp.factorial2(e - 1)
        tot += w
    return tot
hB = [P((B * B).trace()) ** 3, P(B.det()) ** 2]
Gam = sp.Matrix(2, 2, lambda i, j: gauss(hB[i] * hB[j]))
m0 = [gauss(hB[0]), gauss(hB[1])]
im = P(sp.im(sp.expand(z12 * z23 * sp.conjugate(z13))))
def fs(a):
    """f_r(B) = h_r(i[A,B]) for A = diag(a): entries of i[A,B] are i(a_j-a_k)B_jk."""
    q = 2 * ((a[0]-a[1])**2 * (x12**2+y12**2) + (a[0]-a[2])**2 * (x13**2+y13**2) + (a[1]-a[2])**2 * (x23**2+y23**2))
    D = (a[0]-a[1]) * (a[1]-a[2]) * (a[2]-a[0])
    return [P(q) ** 3, 4 * D**2 * im ** 2]
pts = [(R(1), R(0), R(-1)), (R(1), R(1), R(-2)), (R(3), R(-1), R(-2)), (R(5), R(2), R(-7))]
hA = lambda a: [sum(t**2 for t in a) ** 3, (a[0]*a[1]*a[2]) ** 2]
c = []
for r in range(2):
    cG = sp.zeros(2, 2)
    for l in range(2):
        phi = [gauss(fs(a)[r] * hB[l]) for a in pts]
        M = sp.Matrix([hA(a) for a in pts[:2]])
        sol = M.solve(sp.Matrix(phi[:2]))
        for a, ph in zip(pts[2:], phi[2:]):            # check: phi is in span(p2^3, p3^2)
            assert sol[0] * hA(a)[0] + sol[1] * hA(a)[1] == ph
        cG[0, l], cG[1, l] = sol[0], sol[1]
    c.append(cG * Gam.inv())
print("Gaussian leaf vector m0 = (E p2^3, E p3^2) =", m0)
for r in range(2):
    print("c[%d] =" % r, c[r].tolist())
json.dump({"m0": [str(q) for q in m0], "c": [[[str(q) for q in row] for row in c[r].tolist()] for r in range(2)]}, open("algebra.json", "w"))

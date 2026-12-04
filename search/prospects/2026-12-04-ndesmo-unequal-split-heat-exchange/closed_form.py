"""Symbolic Q for small m, n: heat left in the hot pieces, R = sum(h) - Q, times prod(h_i + c_j).
Also tests the guess  R = sum(h) - Q  against candidate closed forms.   Run:  python closed_form.py
"""
import sympy as sp
def R(m, n):
    h = sp.symbols(f"h1:{m+1}", positive=True); c = sp.symbols(f"c1:{n+1}", positive=True)
    T = [sp.Integer(1)] * m
    for cj in c:
        t = sp.Integer(0)
        for i in range(m):
            t = T[i] = sp.together((h[i] * T[i] + cj * t) / (h[i] + cj))
    r = sp.together(sum(h[i] * T[i] for i in range(m)))
    return h, c, sp.factor(r)
for (m, n) in [(1, 2), (2, 1), (2, 2), (2, 3)]:
    h, c, r = R(m, n)
    num, den = sp.fraction(r)
    print(f"m={m} n={n}: denominator = {sp.factor(den)}")
    print(f"   numerator = {sp.factor(num)}")
    full = sp.Mul(*[hi + cj for hi in h for cj in c])
    print("   denominator equals prod(h_i + c_j):", sp.simplify(den - full) == 0,
          "| numerator degree", sp.Poly(sp.expand(num), *h, *c).total_degree())

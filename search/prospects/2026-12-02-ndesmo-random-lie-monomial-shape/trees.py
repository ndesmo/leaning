"""Sixth moment E|M_T|^6 of the random Lie monomial M_T in su(3) (iid invariant Gaussian
leaves), exactly, for every bracketing shape T with n <= N leaves, from algebra.json.
Shapes are unordered binary trees (the moment is symmetric in the two factors).
Prints, for each n, the number of shapes, the number of distinct values, and the extreme shapes.
Usage: python trees.py N [mc]     (mc: also a Monte Carlo check for n <= 4)"""
import sys, json, os
from fractions import Fraction as F
N = int(sys.argv[1])
J = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "algebra.json")))
m0 = tuple(F(q) for q in J["m0"]); c = [[[F(q) for q in row] for row in M] for M in J["c"]]
def mul(p, q):
    return tuple(sum(c[r][i][j] * p[i] * q[j] for i in range(2) for j in range(2)) for r in range(2))
# shapes[n] = dict: canonical string -> moment vector
shapes = {1: {"x": m0}}
for n in range(2, N + 1):
    d = {}
    for k in range(1, n // 2 + 1):
        for s1, v1 in shapes[k].items():
            for s2, v2 in shapes[n - k].items():
                if 2 * k == n and s1 > s2: continue
                d["(" + s1 + s2 + ")"] = mul(v1, v2)
    shapes[n] = d
def cat(n): return "x" if n == 1 else "(x" + cat(n - 1) + ")"
def bal(n): return "x" if n == 1 else "(" + bal(n // 2) + bal(n - n // 2) + ")"
def key(s):  # canonical form used above is (smaller-size first; equal sizes: string order)
    return s
print("n shapes distinct  E|M|^6/c2^(n-1) for caterpillar, [min, max over shapes], argmin, argmax   (c2 = 960*c[0][0][0]... see README)")
for n in range(2, N + 1):
    d = shapes[n]; vals = {s: v[0] for s, v in d.items()}
    lo = min(vals, key=vals.get); hi = max(vals, key=vals.get)
    ct = [s for s in d if s.count("(x") + s.count("x)") >= 0 and s == cat(n)]
    print(n, len(d), len(set(vals.values())), "cat=%.6g" % float(d[cat(n)][0]), "min=%.6g" % float(vals[lo]), "max=%.6g" % float(vals[hi]),
          "cat is max" if vals[cat(n)] == vals[hi] else "cat NOT max", "| argmin", lo if n <= 16 else "", "| p3^2 share of cat: %.4g" % float(d[cat(n)][1] * 54 / d[cat(n)][0]))
    if n <= 6: print("   all:", {s: str(v) for s, v in vals.items()})
if len(sys.argv) > 2:
    import numpy as np
    rng = np.random.default_rng(1)
    def g(m):
        Z = (rng.standard_normal((m, 3, 3)) + 1j * rng.standard_normal((m, 3, 3))) / 2
        H = Z + np.conj(np.transpose(Z, (0, 2, 1)))
        return H - np.trace(H, axis1=1, axis2=2)[:, None, None] * np.eye(3) / 3
    br = lambda A, B: 1j * (A @ B - B @ A)
    m = 2_000_000
    def ev(s):
        if s == "x": return g(m)
        depth = 0
        for i, ch in enumerate(s[1:-1], 1):
            depth += ch == "("; depth -= ch == ")"
            if depth == 0: return br(ev(s[1:i + 1]), ev(s[i + 1:-1]))
    for n in range(1, 5):
        for s, v in shapes[n].items():
            M = ev(s); p2 = np.real(np.einsum('nij,nji->n', M, M))
            print("MC", s, "E p2^3 ~ %.5g (exact %.5g)   E p2^2 ~ %.5g  E p2 ~ %.5g" % ((p2 ** 3).mean(), float(v[0]), (p2 ** 2).mean(), p2.mean()))

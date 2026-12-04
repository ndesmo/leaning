"""Exact test of a guessed closed form for the heat R left in the hot pieces (grid protocol):

   R(h, c) * prod_{i,j} (h_i + c_j)  =  sum over partitions mu inside the (m-1) x n box of
        s_{(n+1, mu)}(h_1..h_m) * s_{(mu^)'}(c_1..c_n),
where mu^ = (n - mu_{m-1}, ..., n - mu_1) is the complement in the box and ' is the transpose.
(The dual Cauchy identity gives prod (h_i + c_j) as the same kind of sum over the m x n box.)
Run:  python schur_formula.py
"""
from fractions import Fraction as F
import itertools, random
from sympy import Matrix

def schur(lam, x):
    k = len(x); lam = list(lam) + [0] * (k - len(lam))
    if len(lam) > k: return F(0) if any(lam[k:]) else schur(lam[:k], x)
    num = Matrix(k, k, lambda i, j: x[i] ** (lam[j] + k - 1 - j)).det()
    den = Matrix(k, k, lambda i, j: x[i] ** (k - 1 - j)).det()
    return F(num) / F(den)

def transpose(lam):
    lam = [p for p in lam if p > 0]
    return [sum(1 for p in lam if p > i) for i in range(lam[0])] if lam else []

def R(h, c):
    T = [F(1)] * len(h)
    for cj in c:
        t = F(0)
        for i, hi in enumerate(h):
            t = T[i] = (hi * T[i] + cj * t) / (hi + cj)
    return sum(hi * Ti for hi, Ti in zip(h, T))

random.seed(7)
for (m, n) in [(1, 3), (2, 2), (2, 4), (3, 2), (3, 3), (4, 3), (3, 5), (4, 4)]:
    ok = True
    for _ in range(3):
        h = random.sample([F(k, 7) for k in range(1, 40)], m); c = random.sample([F(k, 11) for k in range(1, 40)], n)
        lhs = R(h, c)
        for hi in h:
            for cj in c: lhs *= hi + cj
        rhs = F(0)
        for mu in itertools.combinations_with_replacement(range(n, -1, -1), m - 1):
            comp = [n - p for p in reversed(mu)]
            rhs += schur([n + 1] + list(mu), h) * schur(transpose(comp), c)
        ok &= (lhs == rhs)
    print(f"m={m} n={n}: formula exact on 3 random rational points: {ok}")

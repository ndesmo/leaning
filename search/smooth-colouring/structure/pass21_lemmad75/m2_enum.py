#!/usr/bin/env python3
"""m2_enum.py -- Method 2 (pure Python + sympy, shares no code with m1_cpsat.py, no CP-SAT/ILP).
Write Z_d = Z_p x Z_q (CRT, t <-> (t mod p, t mod q)), p prime (inner), q = r^k (outer):
  d=15: p=3,q=5   d=45: p=5,q=9   d=75: p=3,q=25.
STEP A (exact linear algebra over Q, sympy): verify that
  K = {c in Q^d : Phi_d | c(x)}   equals
  S = {c : for every inner x, c(x,y) - c(0,y) depends only on y mod q/r}
by checking dim K = dim S and that a basis of S lies in K.  (This is the only structural input.)
STEP B: every c in Z^d_{>=0} with c in S is uniquely  c(.,y) = v_{y mod q/r} + m_y (1,...,1),
  m_y = min_x c(x,y) >= 0, v_rho in Z^p_{>=0} with min v_rho = 0.  Total = r*sum|v_rho| + p*sum m_y.
  Enumerate all such c with total s (exhaustive by construction).
STEP C: for every enumerated c re-test from the definition (sympy remainders): c(zeta_d)=0, and
  whether c vanishes at the order-a and order-b characters (a = 3-part, b = 5-part of d).
Usage: python m2_enum.py d s     -> summary; writes sols_m2_d{d}_s{s}.txt (sorted)."""
import sys, itertools, hashlib
import sympy as sp
X = sp.Symbol("x")
PQ = {15: (3, 5, 5), 45: (5, 9, 3), 75: (3, 25, 5)}   # d -> (p, q, r)

def red_matrix(n, length):
    """sympy: column t = coefficient vector of x^t mod Phi_n (exact)"""
    P = sp.Poly(sp.cyclotomic_poly(n, X), X); deg = P.degree()
    M = sp.zeros(deg, length)
    for t in range(length):
        rem = sp.Poly(X**t, X).rem(P).all_coeffs()[::-1]
        for k, co in enumerate(rem): M[k, t] = co
    return M

_idx = {}
def idx(x, y, p, q):           # CRT: the t in Z_{pq} with t = x mod p, t = y mod q
    if (x, y, p, q) not in _idx:
        _idx[(x, y, p, q)] = next(t for t in range(p * q) if t % p == x and t % q == y)
    return _idx[(x, y, p, q)]

def stepA(d):
    p, q, r = PQ[d]; per = q // r
    K_dim = d - red_matrix(d, d).rank()
    rows = []
    for x in range(1, p):
        for y in range(q):
            if y + per < q:      # c(x,y)-c(0,y) = c(x,y+per)-c(0,y+per)
                row = [0] * d
                row[idx(x, y, p, q)] += 1; row[idx(0, y, p, q)] -= 1
                row[idx(x, y + per, p, q)] -= 1; row[idx(0, y + per, p, q)] += 1
                rows.append(row)
    C = sp.Matrix(rows) if rows else sp.zeros(1, d)
    basis = C.nullspace()
    R = red_matrix(d, d)
    inK = all((R * v).is_zero_matrix for v in basis)
    return K_dim, len(basis), inK

def compositions(total, parts):          # all tuples of `parts` nonneg ints summing to total
    if parts == 1: yield (total,); return
    for i in range(total + 1):
        for rest in compositions(total - i, parts - 1): yield (i,) + rest

def shapes(p, size):                     # v in Z^p_{>=0}, min v = 0, |v| = size
    return [v for v in compositions(size, p) if min(v) == 0]

def stepB(d, s):
    p, q, r = PQ[d]; per = q // r
    out = []
    for V in range(s // r + 1):
        if (s - r * V) % p: continue
        M = (s - r * V) // p
        for sizes in compositions(V, per):
            for vs in itertools.product(*[shapes(p, z) for z in sizes]):
                for ms in compositions(M, q):
                    c = [0] * d
                    for y in range(q):
                        for x in range(p): c[idx(x, y, p, q)] = vs[y % per][x] + ms[y]
                    out.append(tuple(c))
    return out

def make_tester(n, d):
    M = red_matrix(n, d); rows = [[(t, int(M[k, t])) for t in range(d) if M[k, t] != 0] for k in range(M.rows)]
    return lambda c: all(sum(w * c[t] for t, w in rw) == 0 for rw in rows)

if __name__ == "__main__":
    d, s = int(sys.argv[1]), int(sys.argv[2]); p, q, r = PQ[d]
    a = 9 if d == 45 else 3; b = d // a
    K_dim, S_dim, inK = stepA(d)
    print("M2 d=%d step A: dim K = %d, dim S = %d, basis(S) in K: %s -> K = S: %s"
          % (d, K_dim, S_dim, inK, K_dim == S_dim and inK), flush=True)
    sols = stepB(d, s)
    assert len(set(sols)) == len(sols) and all(sum(c) == s and min(c) >= 0 for c in sols)
    van_d, van_a, van_b = make_tester(d, d), make_tester(a, d), make_tester(b, d)
    assert all(van_d(c) for c in sols)
    na = [c for c in sols if not van_a(c)]; nb = [c for c in sols if not van_b(c)]
    both = [c for c in na if not van_b(c)]
    sols.sort(); h = hashlib.sha256(repr(sols).encode()).hexdigest()[:16]
    with open("sols_m2_d%d_s%d.txt" % (d, s), "w") as f:
        for c in sols: f.write(" ".join(map(str, c)) + "\n")
    print("M2 d=%d a=%d b=%d s=%d: #solutions = %d (sha %s); nonvanishing at a: %d, at b: %d, at BOTH: %d"
          % (d, a, b, s, len(sols), h, len(na), len(nb), len(both)))
    if both: print("  example counterexample:", both[0])

"""Real-state (Y-parity / Brauer) shadow LP for AME(n,2^m), m = qubits per site.

If psi is real, rho (x) rho is invariant under transposing copy 2 (rho^T = rho), so besides
tr[(rho(x)rho) X] >= 0 for X in the span of per-qubit {I, F(swap)} (Rains' shadow), we get it for X
in the per-qubit Brauer algebra span{I, F, K}, K = d|Omega><Omega| (partial transpose of F).
Per qubit, X = a I + b F + c K contributes to the Pauli expansion with weight
   class I: a + (b+c)/2,  class R={X,Z}: (b+c)/2,  class Y: (b-c)/2    (Y^T = -Y).
So tr[(rho(x)rho) (x)_q X_q] = sum_P prod_q w(X_q, class(P_q)) c_P^2,  c_P = tr(rho P).
Variables A_sigma = sum of c_P^2 over Paulis with per-qubit class pattern sigma in {I,R,Y}^{nm},
symmetrised over site permutations and qubit permutations inside a site (valid: every
constraint family below is invariant under these).  Classes are O(2)-invariant, so the per-class
sums are basis-free; no transitivity on Paulis is needed because all test functionals are
constant on classes by construction.
Constraints:
  A_0 = 1, A >= 0; AME zeros (sigma with 1..floor(n/2) non-identity sites);
  Y-parity: A_sigma = 0 if #Y odd   (= invariance under T2);
  purity:  value(X) = value(F_all X)  for X in {I,F,K}^{products}   (psi(x)psi is swap-symmetric);
  positivity: value(X) >= 0 for X a product of per-qubit minimal projections
              {K/2, (I+F)/2 - K/2, (I-F)/2}  (these generate all PSD elements of the algebra).
Usage: python real_lp.py n m [--complex] [--write-cert]
  --complex drops K and Y-parity (plain Rains shadow LP in the same variables, for comparison).
"""
import sys, itertools, json
import numpy as np
from scipy.optimize import linprog

# per-qubit weights scaled by 4: (I, R, Y)
W = {'I': (4, 0, 0), 'F': (2, 2, 2), 'K': (2, 2, -2),
     'O': (1, 1, -1), 'S': (2, 0, 2), 'A': (1, -1, -1),
     'P': (3, 1, 1)}  # P = (I+F)/2 (complex sym projector) = O + S
FMUL = {'I': 'F', 'F': 'I', 'K': 'K'}


def site_types(m):
    # unordered multisets of m qubit classes
    return list(itertools.combinations_with_replacement(range(3), m))


def compositions(n, k):
    if k == 1:
        yield (n,); return
    for i in range(n + 1):
        for rest in compositions(n - i, k - 1):
            yield (i,) + rest


class LP:
    def __init__(self, n, m, real=True):
        self.n, self.m, self.real = n, m, real
        self.st = site_types(m)
        self.T = len(self.st)
        self.stidx = {s: i for i, s in enumerate(self.st)}
        self.vars = list(compositions(n, self.T))
        self.vidx = {v: i for i, v in enumerate(self.vars)}
        self.shape = (n + 1,) * self.T

    def site_poly(self, ops):
        """ops: tuple of m per-qubit test ops -> vector over site types."""
        v = np.zeros(self.T, dtype=np.int64)
        for cls in itertools.product(range(3), repeat=self.m):
            w = 1
            for o, c in zip(ops, cls):
                w *= W[o][c]
            v[self.stidx[tuple(sorted(cls))]] += w
        return v

    def row(self, site_ops):
        """site_ops: list of n tuples of per-qubit ops. Returns row over self.vars (int)."""
        poly = np.zeros(self.shape, dtype=np.int64)
        poly[(0,) * self.T] = 1
        for ops in site_ops:
            sp = self.site_poly(ops)
            new = np.zeros_like(poly)
            for t in range(self.T):
                if sp[t] == 0:
                    continue
                sl_src = [slice(None)] * self.T; sl_dst = [slice(None)] * self.T
                sl_src[t] = slice(0, self.n); sl_dst[t] = slice(1, self.n + 1)
                new[tuple(sl_dst)] += sp[t] * poly[tuple(sl_src)]
            poly = new
        return np.array([poly[v] for v in self.vars], dtype=object)

    def test_patterns(self, alphabet):
        """Representatives of site-op patterns up to symmetry: multisets of n site-op multisets."""
        sops = list(itertools.combinations_with_replacement(alphabet, self.m))
        for comp in compositions(self.n, len(sops)):
            pat = []
            for s, c in zip(sops, comp):
                pat += [s] * c
            yield pat

    def nonid_sites(self, v):
        return sum(c for s, c in zip(self.st, v) if any(x != 0 for x in s))

    def ny(self, v):
        return sum(c * sum(1 for x in s if x == 2) for s, c in zip(self.st, v))

    def build(self):
        eq, ub = [], []   # rows r meaning r.y == 0  /  r.y >= 0
        zero = set()
        for v in self.vars:
            k = self.nonid_sites(v)
            if 1 <= k <= self.n // 2:
                zero.add(v)
            if self.real and self.ny(v) % 2 == 1:
                zero.add(v)
        alph = 'IFK' if self.real else 'IF'
        for pat in self.test_patterns(alph):
            fp = [tuple(FMUL[o] for o in s) for s in pat]
            r = self.row(pat) - self.row(fp)
            if any(x != 0 for x in r):
                eq.append(r)
        palph = 'OSA' if self.real else 'PA'
        for pat in self.test_patterns(palph):
            ub.append(self.row(pat))
        return eq, ub, zero


def solve(n, m, real=True, write_cert=None):
    L = LP(n, m, real)
    eq, ub, zero = L.build()
    nv = len(L.vars)
    free = [i for i, v in enumerate(L.vars) if v not in zero]
    i0 = L.vidx[L.vars[0]] if L.vars[0] == (L.n,) + (0,) * (L.T - 1) else None
    i0 = L.vidx[(L.n,) + (0,) * (L.T - 1)]
    def scale(r):
        r = np.array([float(x) for x in r]); s = np.abs(r).max(); return r / s if s > 0 else r
    Aeq = [scale(r)[free] for r in eq]
    Aub = [-scale(r)[free] for r in ub]
    e0 = np.zeros(len(free)); e0[free.index(i0)] = 1
    Aeq.append(e0)
    beq = [0.0] * (len(Aeq) - 1) + [1.0]
    res = linprog(np.zeros(len(free)), A_ub=np.array(Aub), b_ub=np.zeros(len(Aub)),
                  A_eq=np.array(Aeq), b_eq=beq, bounds=[(0, None)] * len(free), method='highs')
    out = dict(n=n, m=m, real=real, nvars=nv, nfree=len(free), neq=len(eq), nub=len(ub),
               status=int(res.status), message=res.message)
    if write_cert is not None:
        json.dump(dict(vars=[list(v) for v in L.vars], site_types=[list(s) for s in L.st],
                       zero=[list(v) for v in sorted(zero)], i0=i0,
                       eq=[[int(x) for x in r] for r in eq], ub=[[int(x) for x in r] for r in ub]),
                  open(write_cert, 'w'))
    return out, res, L, free


if __name__ == '__main__':
    n, m = int(sys.argv[1]), int(sys.argv[2])
    real = '--complex' not in sys.argv
    out, res, L, free = solve(n, m, real)
    print(out)

#!/usr/bin/env python3
"""common.py -- groups, characters, kernels, cyclotomic reduction, Aut action (pass 19).

G = H x Z_r given as M = (m_1, ..., m_k, r): the last factor is r (prime, coprime to |H|); the
other factors form H and must be grouped by prime (e.g. 3,3,5,5,13).  H = prod_p P_p (Sylow).

Characters.  Every character of H is chi = prod_p chi_p.  Its Galois orbit (= the set of
characters generating the same cyclic subgroup of H^) is determined by its kernel, and
ker chi = prod_p ker chi_p because the components have coprime orders.  So the Galois orbits of
characters of H are indexed by tuples (K_p)_p of component kernels with P_p/K_p cyclic.
For a set S (or multiset) and such a chi with component orders d_p, S^(chi) = 0 iff
    sum_{s in S} (tensor_p R_{d_p}[ j_p(s) ]) = 0,
where j_p(s) = chi_p(s_p) in Z_{d_p} and R_d[j] is the coefficient vector of x^j mod Phi_d(x)
(basis 1, x, ..., x^{phi(d)-1} of Q(zeta_d)); the tensor basis is a Q-basis of Q(zeta_d) since
Q(zeta_d) = tensor_p Q(zeta_{d_p}) for coprime d_p.  Vanishing is Galois-invariant, so it is a
property of the kernel tuple.
"""
import itertools
from math import gcd
from functools import reduce


def spf(a):
    d = 2
    while d * d <= a:
        if a % d == 0: return d
        d += 1
    return a


def primes_upto(n):
    return [p for p in range(2, n + 1) if spf(p) == p]


# ---------- integer polynomials (lists, low degree first) ----------
def pdiv(a, b):
    a = a[:]; q = [0] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and any(a):
        s = len(a) - len(b); c = a[-1] // b[-1]
        q[s] = c
        for i, x in enumerate(b): a[s + i] -= c * x
        while a and a[-1] == 0: a.pop()
    return q, a


_cyc = {}
def cyclotomic(d):
    if d in _cyc: return _cyc[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            num, r = pdiv(num, cyclotomic(e)); assert not any(r)
    while num and num[-1] == 0: num.pop()
    _cyc[d] = num; return num


def red_table(d):
    """R[j] = coefficients of x^j mod Phi_d, j = 0..d-1, length phi(d)."""
    P = cyclotomic(d); deg = len(P) - 1
    R = []
    for j in range(d):
        a = [0] * j + [1]
        if len(a) > deg:
            _, a = pdiv(a, P)
        a = a + [0] * (deg - len(a))
        R.append(tuple(a[:deg]))
    return R


# ---------- components ----------
class Comp:
    """A p-group Z_{m1} x ... ; elements are tuples."""
    def __init__(self, Ms):
        self.Ms = tuple(Ms); self.els = list(itertools.product(*[range(m) for m in Ms]))
        self.idx = {e: i for i, e in enumerate(self.els)}
        # cyclic subgroups of the dual (identified with the group via w.x = sum w_c x_c / m_c)
        seen = {}; self.kers = []  # list of (d, vec, kernel frozenset); trivial character first
        for w in self.els:
            d = self.order(w)
            sub = frozenset(tuple((t * w[c]) % self.Ms[c] for c in range(len(w))) for t in range(d))
            if sub in seen: continue
            seen[sub] = True
            vec = tuple(w[c] * d // self.Ms[c] for c in range(len(w)))
            ker = frozenset(x for x in self.els if sum(v * xc for v, xc in zip(vec, x)) % d == 0)
            self.kers.append((d, vec, ker))
        self.kers.sort(key=lambda t: (t[0], t[1]))
        assert self.kers[0][0] == 1
        self.keridx = {k[2]: i for i, k in enumerate(self.kers)}

    def order(self, g):
        o = 1
        for c, m in enumerate(self.Ms):
            oc = m // gcd(m, g[c]); o = o * oc // gcd(o, oc)
        return o

    def chi(self, ki, x):
        d, vec, _ = self.kers[ki]
        return sum(v * xc for v, xc in zip(vec, x)) % d

    def auts(self):
        Ms = self.Ms; els = self.els
        cand = [[g for g in els if Ms[i] % self.order(g) == 0] for i in range(len(Ms))]
        res = []
        for imgs in itertools.product(*cand):
            f = lambda x, imgs=imgs: tuple(sum(x[i] * imgs[i][j] for i in range(len(Ms))) % Ms[j] for j in range(len(Ms)))
            if len(set(f(x) for x in els)) == len(els): res.append(imgs)
        return res

    def apply(self, imgs, x):
        Ms = self.Ms
        return tuple(sum(x[i] * imgs[i][j] for i in range(len(Ms))) % Ms[j] for j in range(len(Ms)))

    def ker_perms(self):
        """distinct permutations of kernel indices induced by Aut(component) (K -> f(K))."""
        perms = set()
        for imgs in self.auts():
            perms.add(tuple(self.keridx[frozenset(self.apply(imgs, x) for x in k[2])] for k in self.kers))
        return sorted(perms)


class Group:
    def __init__(self, M):
        self.M = tuple(M); self.r = M[-1]; HM = M[:-1]
        self.HM = HM
        # group H factors by prime, keep order (must be contiguous)
        self.comp_slices = []; i = 0
        while i < len(HM):
            p = spf(HM[i]); j = i
            while j < len(HM) and spf(HM[j]) == p: j += 1
            self.comp_slices.append((i, j)); i = j
        ps = [spf(HM[a]) for a, _ in self.comp_slices]
        assert len(set(ps)) == len(ps), "H factors must be grouped by prime"
        assert all(spf(self.r) != p for p in ps) and spf(self.r) == self.r
        self.comps = [Comp(HM[a:b]) for a, b in self.comp_slices]
        self.Hel = list(itertools.product(*[range(m) for m in HM]))
        self.nH = len(self.Hel)
        # kernel tuples (Galois orbits of characters of H), trivial excluded -> X
        self.ktuples = [kt for kt in itertools.product(*[range(len(c.kers)) for c in self.comps])]
        self.X = [kt for kt in self.ktuples if any(kt)]
        self.Xidx = {kt: i for i, kt in enumerate(self.X)}
        self.R = {}

    def split(self, h):
        return [tuple(h[a:b]) for a, b in self.comp_slices]

    def kdims(self, kt):
        return [self.comps[p].kers[kt[p]][0] for p in range(len(kt))]

    def basis_coef(self, kt):
        """function mapping value tuple (j_p) -> coefficient vector (tensor of R tables)."""
        ds = self.kdims(kt)
        Rs = []
        for d in ds:
            if d not in self.R: self.R[d] = red_table(d)
            Rs.append(self.R[d])
        def coef(js):
            v = [1]
            for R, j in zip(Rs, js):
                v = [a * b for a in v for b in R[j]]
            return v
        return coef

    def hval(self, kt, h):
        parts = self.split(h)
        return tuple(self.comps[p].chi(kt[p], parts[p]) for p in range(len(kt)))

    def X_perms(self):
        """distinct permutations of X induced by Aut(H) = prod Aut(P_p)."""
        cps = [c.ker_perms() for c in self.comps]
        perms = set()
        for combo in itertools.product(*cps):
            perms.add(tuple(self.Xidx[tuple(combo[p][kt[p]] for p in range(len(kt)))] for kt in self.X))
        return sorted(perms)

    def vanishes(self, S, kt):
        """exact test: does the multiset S (of H elements) have S^(chi_kt) = 0 ?"""
        coef = self.basis_coef(kt); tot = None
        for h in S:
            v = coef(self.hval(kt, h))
            tot = v if tot is None else [a + b for a, b in zip(tot, v)]
        return tot is None or not any(tot)

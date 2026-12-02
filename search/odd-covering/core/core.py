"""Exact core game on Z/3^a x Z/5^b (exploration + lower bounds on the core value).

Adversary: one class per modulus 3^i 5^j, (i,j) != (0,0), i<=a, j<=b (distinct moduli).
We choose a probability measure mu on Z/3^a x Z/5^b with the DLLY Thm 2.6 hypothesis in the
order (3, 5) with geometric constants:
   mu(x3 = r mod 3^i) <= g3 3^-i,   mu(x5 = s mod 5^j | x3) <= g5 5^-j.
Core value V = min_mu mu(union of the classes).  (Later stages p >= 11 then cost F(g3,g5).)

Closed form [own argument, unreviewed]: with geometric caps every node cap is implied by the leaf
caps, so (i) inside a fibre the best conditional measure puts g5 5^-b on uncovered points:
fibre cost f(x3) = (1 - g5 u(x3))_+ (u = uncovered fraction of the fibre; f=1 if x3 is in a
3-power class);  (ii) mu3 puts g3 3^-a on the cheapest x3:  V = g3 * (sum of the 3^a/g3 smallest
f values)/3^a (fractional last term).  lp_value() checks this by an LP on the full grid.
"""
import numpy as np, itertools, random, sys

class Core:
    def __init__(s, a, b):
        s.a, s.b = a, b
        s.N3, s.N5 = 3 ** a, 5 ** b
        s.x3 = np.arange(s.N3); s.x5 = np.arange(s.N5)
        s.mods = [(i, j) for i in range(a + 1) for j in range(b + 1) if (i, j) != (0, 0)]

    def fcost(s, cls, g5):
        """cls: dict (i,j)->(r3 mod 3^i, r5 mod 5^j). returns f(x3) array."""
        cov = np.zeros((s.N3, s.N5), dtype=bool)
        for (i, j), (r3, r5) in cls.items():
            m3 = (s.x3 % 3 ** i) == (r3 % 3 ** i)
            m5 = (s.x5 % 5 ** j) == (r5 % 5 ** j)
            cov |= np.outer(m3, m5)
        u = 1 - cov.mean(axis=1)
        return np.minimum(1, np.maximum(0, 1 - g5 * u)), cov

    def value(s, cls, g3, g5):
        f, _ = s.fcost(cls, g5)
        fs = np.sort(f); k = s.N3 / g3  # number of leaves we can fill (fractional)
        n = int(np.floor(k)); v = fs[:n].sum() + (k - n) * (fs[n] if n < s.N3 else 0)
        return g3 * v / s.N3

    def lp_value(s, cls, g3, g5):
        from scipy.optimize import linprog
        from scipy.sparse import lil_matrix
        _, cov = s.fcost(cls, g5)
        n = s.N3 * s.N5; idx = lambda x3, x5: x3 * s.N5 + x5
        rows = []; rhs = []
        # marginal caps on 3-classes
        for i in range(1, s.a + 1):
            for r in range(3 ** i):
                rows.append([idx(x3, x5) for x3 in range(s.N3) if x3 % 3 ** i == r for x5 in range(s.N5)]); rhs.append(('c', g3 / 3 ** i))
        A = lil_matrix((0, n)); Ab = []; bb = []
        R = []
        for cols, (_, c) in zip(rows, rhs):
            R.append((cols, [], c))
        # conditional caps: mu(x3, class5) - g5 5^-j mu(x3, *) <= 0
        for x3 in range(s.N3):
            allc = [idx(x3, x5) for x5 in range(s.N5)]
            for j in range(1, s.b + 1):
                for r in range(5 ** j):
                    R.append(([idx(x3, x5) for x5 in range(s.N5) if x5 % 5 ** j == r], allc, g5 / 5 ** j))
        A = lil_matrix((len(R), n)); bvec = np.zeros(len(R))
        for k, (pos, neg, c) in enumerate(R):
            if neg:
                for q in neg: A[k, q] -= c
                for q in pos: A[k, q] += 1
            else:
                for q in pos: A[k, q] = 1
                bvec[k] = c
        cost = cov.reshape(-1).astype(float)
        res = linprog(cost, A_ub=A.tocsr(), b_ub=bvec, A_eq=np.ones((1, n)), b_eq=[1], bounds=(0, None), method='highs')
        return res.fun

    def random_cls(s, rng):
        return {(i, j): (rng.randrange(3 ** i) if i else 0, rng.randrange(5 ** j) if j else 0) for (i, j) in s.mods}

    def search(s, g3, g5, iters=3000, restarts=4, seed=0, init=None):
        rng = random.Random(seed); best = (-1, None)
        for rs in range(restarts):
            cls = dict(init) if (init and rs == 0) else s.random_cls(rng)
            v = s.value(cls, g3, g5)
            for it in range(iters):
                m = rng.choice(s.mods); i, j = m
                old = cls[m]
                new = (rng.randrange(3 ** i) if i else 0, rng.randrange(5 ** j) if j else 0)
                if rng.random() < 0.5:  # change one coordinate only
                    new = (new[0], old[1]) if rng.random() < .5 else (old[0], new[1])
                cls[m] = new
                v2 = s.value(cls, g3, g5)
                if v2 >= v: v = v2
                else: cls[m] = old
            if v > best[0]: best = (v, dict(cls))
        return best

if __name__ == "__main__":
    a, b = int(sys.argv[1]), int(sys.argv[2])
    C = Core(a, b)
    rng = random.Random(1)
    for g3, g5 in [(2, 4 / 3), (1.5, 1.2), (1.8, 1.2)]:
        cls = C.random_cls(rng)
        print('check closed form vs LP', g3, g5, C.value(cls, g3, g5), C.lp_value(cls, g3, g5))

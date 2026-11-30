"""Checks for notes/min-modulus.md, "Attack on #129 (refined gap)" (R1-R4).

S := union over a >= 0 of 2^a D (D as in the notes). A set F in L with F - F inside S u {0} gives
|G| >= |F| for every odd-order G with a valid n-family (T3).

Usage: python -I dyadic.py extend n B    (R2: largest set of extra points compatible with the
                                          whole anchor set X_0, box |c_i| <= B)
       python -I dyadic.py reflect           (R1: |values of X u Y u Z| = 2^(n-1) + 2(k-1) on every
                                          valid family and anchor, small groups, n = 4, 5)
"""
import itertools, sys


def inD(c):
    return any(c) and (min(c) >= -1 or max(c) <= 1)


def inS(c):
    """c in 2^a D for some a >= 0. Only a = nu2(gcd c) can work (notes R1)."""
    if not any(c):
        return False
    while all(x % 2 == 0 for x in c):
        c = [x // 2 for x in c]
    return inD(c)


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def max_clique(cand):
    nb = [set() for _ in cand]
    for a in range(len(cand)):
        for b in range(a + 1, len(cand)):
            if inS(sub(cand[a], cand[b])):
                nb[a].add(b)
                nb[b].add(a)
    best = [[]]

    def bk(R, P, X):
        if not P and not X:
            if len(R) > len(best[0]):
                best[0] = list(R)
            return
        if len(R) + len(P) <= len(best[0]):
            return
        u = max(P | X, key=lambda v: len(nb[v] & P))
        for v in list(P - nb[u]):
            bk(R + [v], P & nb[v], X & nb[v])
            P = P - {v}
            X = X | {v}

    bk([], set(range(len(cand))), set())
    return [cand[t] for t in best[0]]


def anchor(n, j=0):
    X = []
    others = [i for i in range(n) if i != j]
    for r in range(n):
        for Sset in itertools.combinations(others, r):
            c = [0] * n
            c[j] = r
            for i in Sset:
                c[i] = -1
            X.append(tuple(c))
    return X


def box(n, B):
    return [c for c in itertools.product(range(-B, B + 1), repeat=n) if sum(c) == 0]


def extend():
    n, B = int(sys.argv[2]), int(sys.argv[3])
    X = anchor(n)
    Xs = set(X)
    cand = [c for c in box(n, B) if c not in Xs and all(inS(sub(c, x)) for x in X)]
    E = max_clique(cand)
    print(f"n={n}, box {B}: |X| = {len(X)}, compatible candidates {len(cand)}, "
          f"max extension {len(E)}, total {len(X) + len(E)}; extension = {sorted(E)}")


def reflect():
    import importlib.util, os
    sp = importlib.util.spec_from_file_location(
        "torsion", os.path.join(os.path.dirname(os.path.abspath(__file__)), "torsion.py"))
    torsion = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(torsion)
    cases = [(4, [(12,), (13,), (14,), (15,), (16,), (2, 2, 2), (2, 6), (3, 9), (5, 5)]),
             (5, [(28,), (29,), (30,), (31,), (32,), (2, 2, 2, 2), (2, 12), (2, 2, 6), (2, 14)])]
    for n, gl in cases:
        for mods in gl:
            fams = torsion.all_valid(mods, n)
            worst = None
            for fam in fams:
                val = lambda c: tuple(sum(ci * g[t] for ci, g in zip(c, fam)) % m
                                      for t, m in enumerate(mods))
                k = len({tuple((2 * x) % m for x, m in zip(g, mods)) for g in fam})
                for j in range(n):
                    X = anchor(n, j)
                    xall = [n - 1 if i == j else -1 for i in range(n)]
                    Y, Z = [], []
                    for i in range(n):
                        if i == j:
                            continue
                        y = [0] * n
                        y[j], y[i] = 2, -2
                        Y.append(y)
                        Z.append([a - b for a, b in zip(xall, y)])
                    for y in Y:
                        for z in Z:
                            assert inD(sub(y, z)), (n, y, z)
                    U = len({val(c) for c in X + Y + Z})
                    assert len({val(c) for c in X}) == 2 ** (n - 1)
                    assert U == 2 ** (n - 1) + 2 * (k - 1), (mods, fam, j, U, k)
                    worst = U if worst is None else min(worst, U)
            print(f"n={n} G=Z{'xZ'.join(map(str, mods))}: {len(fams)} families (g_0 = 0), "
                  f"min |X u Y u Z| = {worst}")
            sys.stdout.flush()


if __name__ == "__main__":
    {"extend": extend, "reflect": reflect}[sys.argv[1]]()

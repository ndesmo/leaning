"""Checks for notes/min-modulus.md, "Attack on #23 (cyclicity)" (T1-T4).

Usage: python -I torsion.py lemma     (T1/T2: check the doubling lemma on every valid family, small groups)
       python -I torsion.py clique    (T3: largest F in L with F - F inside D u 2D u 4D, small n)
       python -I torsion.py clique N B S1,S2,..  (T3: same for one n, box |c_i| <= B, scales S; prints F)
       python -I torsion.py pow2      (T3: test the subset family c_A for n = 2, 3, 4, 5, 6, 8)
       python -I torsion.py orders    (T4: least order of a group with |G[2]| <= 2, resp. odd, with a valid n-family)
Valid (Fon26 Lemma 1 form): no c != 0 with c_i >= -1, sum c_i = 0, sum c_i g_i = 0.
"""
import importlib.util, itertools, os, sys

_spec = importlib.util.spec_from_file_location(
    "groups", os.path.join(os.path.dirname(os.path.abspath(__file__)), "groups.py"))
groups = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(groups)


def all_valid(mods, n):
    """All valid n-families with g_0 = 0, elements in increasing index order (DFS as in groups.py)."""
    elems = list(itertools.product(*[range(m) for m in mods]))
    zero = elems[0]

    def lin(c, fam):
        return tuple(sum(ci * g[t] for ci, g in zip(c, fam)) % m for t, m in enumerate(mods))

    def new_ok(fam, x):
        m = len(fam) + 1
        rng = range(-1, m)
        f2 = fam + [x]
        for c in itertools.product(rng, repeat=m):
            if c[-1] == 0 or sum(c) != 0:
                continue
            if lin(c, f2) == zero:
                return False
        return True

    out = []

    def dfs(fam, start):
        if len(fam) == n:
            out.append(list(fam))
            return
        for idx in range(start, len(elems)):
            if new_ok(fam, elems[idx]):
                dfs(fam + [elems[idx]], idx + 1)

    dfs([zero], 1)
    return out


def g2size(mods):
    return 1 << sum(1 for m in mods if m % 2 == 0)


def lemma():
    """T1/T2: for every valid family and anchor j, X_j = {sum_{i in S}(g_j - g_i)} has 2^{n-1}
    distinct values, Y_j = {2(g_j - g_i) : i != j} meets X_j at most in 0, and
    |X_j u Y_j| = 2^{n-1} + k - 1 with k = #{2 g_i}; also k >= n/|G[2]| and k >= n - |G[2]| + 1."""
    cases = [(3, [(6,), (7,), (8,), (2, 2), (2, 6), (3, 3), (9,), (10,)]),
             (4, [(12,), (13,), (14,), (15,), (16,), (2, 2, 2), (2, 6), (3, 9), (5, 5)]),
             (5, [(28,), (29,), (30,), (31,), (32,), (2, 2, 2, 2), (2, 12), (2, 2, 6), (2, 14)])]
    for n, gl in cases:
        for mods in gl:
            fams = all_valid(mods, n)
            order = 1
            for m in mods:
                order *= m
            worst = None
            for fam in fams:
                sub = lambda a, b, k=1: tuple((x - k * y) % m for x, y, m in zip(a, b, mods))
                dbl = {tuple((2 * x) % m for x, m in zip(g, mods)) for g in fam}
                k = len(dbl)
                assert k * g2size(mods) >= n
                assert k >= n - g2size(mods) + 1
                for j in range(n):
                    others = [i for i in range(n) if i != j]
                    X = set()
                    for r in range(n):
                        for S in itertools.combinations(others, r):
                            v = tuple(0 for _ in mods)
                            for i in S:
                                v = tuple((a + b) % m for a, b, m in zip(v, sub(fam[j], fam[i]), mods))
                            X.add(v)
                    assert len(X) == 2 ** (n - 1), (mods, fam, j)
                    Y = {tuple((2 * a) % m for a, m in zip(sub(fam[j], fam[i]), mods)) for i in others}
                    zero = tuple(0 for _ in mods)
                    assert (X & Y) <= {zero}, (mods, fam, j)
                    U = len(X | Y)
                    assert U == 2 ** (n - 1) + k - 1, (mods, fam, j, U)
                    worst = U if worst is None else min(worst, U)
            bnd = 2 ** (n - 1) + max(n - g2size(mods), -(-n // g2size(mods)) - 1)
            assert not fams or worst >= bnd, (mods, worst, bnd)
            print(f"n={n} G=Z{'xZ'.join(map(str, mods))} |G|={order} |G[2]|={g2size(mods)}: "
                  f"{len(fams)} valid families (g_0=0), lemma OK; min |X u Y| = {worst}; "
                  f"bound 2^(n-1)+max(n-|G[2]|, ceil(n/|G[2]|)-1) = {bnd}")
            sys.stdout.flush()


def inD(c):
    return any(c) and (min(c) >= -1 or max(c) <= 1)


SCALES = (1, 2, 4)


def safe(c):
    """c in sD for some s in SCALES (powers of 2): then Sigma c_i g_i != 0 for every valid
    family in every odd-order group."""
    for s in SCALES:
        if all(x % s == 0 for x in c) and inD([x // s for x in c]):
            return True
    return False


def max_clique_with_zero(n, B):
    pts = [c for c in itertools.product(range(-B, B + 1), repeat=n) if sum(c) == 0 and any(c)]
    cand = [c for c in pts if safe(c)]
    idx = {c: t for t, c in enumerate(cand)}
    nb = [set() for _ in cand]
    for a in range(len(cand)):
        for b in range(a + 1, len(cand)):
            d = tuple(x - y for x, y in zip(cand[a], cand[b]))
            if safe(d):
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
    return 1 + len(best[0]), [cand[t] for t in best[0]]


def clique():
    global SCALES
    if len(sys.argv) > 2:
        n, B = int(sys.argv[2]), int(sys.argv[3])
        SCALES = tuple(int(x) for x in sys.argv[4].split(","))
        size, F = max_clique_with_zero(n, B)
        print(f"n={n}, box {B}, scales {SCALES}: max |F| = {size}; F = {sorted([(0,) * n] + F)}")
        return
    for n, B in ((3, 4), (4, 3), (5, 2)):
        size, F = max_clique_with_zero(n, B)
        print(f"n={n}, box |c_i|<={B}: max |F| (0 in F, F-F in D u 2D u 4D) = {size}; "
              f"2^(n-1) = {2 ** (n - 1)}, 2^(n-1)+n-1 = {2 ** (n - 1) + n - 1}")
        sys.stdout.flush()


def nu2(x):
    v = 0
    while x % 2 == 0:
        x //= 2
        v += 1
    return v


def pow2():
    """c_A = (n 1_A - |A| 1) / 2^min(nu2 n, nu2 |A|), A subset of [n]: count pairs whose
    difference is not in 2^a D for any a >= 0."""
    def safe_any(c):
        s = 1
        while all(x % s == 0 for x in c) and s <= 1 << 20:
            if inD([x // s for x in c]):
                return True
            s *= 2
        return False
    for n in (2, 3, 4, 5, 6, 8):
        F = set()
        for r in range(n + 1):
            g = 2 ** min(nu2(n), nu2(r)) if r else 1
            for A in itertools.combinations(range(n), r):
                F.add(tuple(((n if i in A else 0) - r) // g for i in range(n)))
        bad = sum(1 for a, b in itertools.combinations(sorted(F), 2)
                  if not safe_any(tuple(x - y for x, y in zip(a, b))))
        print(f"n={n}: |F| = {len(F)} (2^n - 1 = {2 ** n - 1}), pairs not in any 2^a D: {bad}")


def orders():
    """Scans orders n..omax, groups with |G[2]| <= 2 only; stops testing odd groups after the
    first odd hit and even groups after the first cyclic even hit."""
    for n, omax in ((3, 12), (4, 30), (5, 40)):
        res = {}
        for order in range(n, omax + 1):
            for mods in groups.factorizations(order):
                if g2size(mods) > 2:
                    continue
                kind = "odd" if order % 2 else "even"
                if kind in res and (kind == "odd" or "cyclic" in res):
                    continue
                if groups.search(list(mods), n):
                    if kind not in res:
                        res[kind] = (order, mods)
                    if len(mods) == 1 and "cyclic" not in res:
                        res["cyclic"] = (order, mods)
                    if len(mods) > 1 and "noncyclic" not in res:
                        res["noncyclic"] = (order, mods)
        print(f"n={n} (orders <= {omax}, |G[2]| <= 2): least orders {res}")
        sys.stdout.flush()


if __name__ == "__main__":
    {"lemma": lemma, "clique": clique, "orders": orders, "pow2": pow2}[sys.argv[1]]()

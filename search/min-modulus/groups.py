"""Least order of a finite abelian group carrying a valid n-family, by group type.

Usage: python -I groups.py N_MAX_ELEMENTS ORDER_MAX   (search; e.g. 5 31, a few minutes)
       python -I groups.py lift                  (brute-force check of notes A1, A2')
Valid (Fon26 Lemma 1 form): no c != 0 with c_i >= -1, sum c_i = 0, sum c_i g_i = 0.
Every subfamily of a valid family is valid (as a family of its own size), so the DFS adds
elements in increasing index order and prunes invalid prefixes; WLOG g_0 = 0 (translation).
For a prefix of size m only c involving the new element need checking, with c_i in [-1, m-1].
"""
import itertools, sys


def factorizations(order):
    """Invariant-factor decompositions m_1 | m_2 | ... with product = order (m_1 > 1)."""
    out = []

    def rec(rem, last, acc):
        if rem == 1:
            out.append(tuple(acc))
            return
        for d in range(2, rem + 1):
            if rem % d == 0 and (last is None or d % last == 0):
                rec(rem // d, d, acc + [d])

    rec(order, None, [])
    return out


def search(mods, n):
    elems = list(itertools.product(*[range(m) for m in mods]))
    size = len(elems)

    def add(x, y, k=1):
        return tuple((a + k * b) % m for a, b, m in zip(x, y, mods))

    zero = tuple(0 for _ in mods)

    def new_ok(fam, x):
        # check balanced c on fam + [x] with c_x != 0
        m = len(fam) + 1
        rng = range(-1, m)
        for cx in rng:
            if cx == 0:
                continue
            for cs in itertools.product(rng, repeat=m - 1):
                if sum(cs) + cx != 0:
                    continue
                s = tuple((cx * v) % mm for v, mm in zip(x, mods))
                for c, g in zip(cs, fam):
                    if c:
                        s = add(s, g, c)
                if s == zero:
                    return False
        return True

    def dfs(fam, start):
        if len(fam) == n:
            return list(fam)
        for idx in range(start, size):
            x = elems[idx]
            if new_ok(fam, x):
                r = dfs(fam + [x], idx + 1)
                if r:
                    return r
        return None

    return dfs([zero], 1)


def brute_valid(fam, mods):
    """Direct check of the definition: only k = (1,...,1) has sum k = n and sum k_i g_i = p."""
    n = len(fam)
    p = [sum(g[t] for g in fam) % m for t, m in enumerate(mods)]
    for k in itertools.product(range(n + 1), repeat=n):
        if sum(k) != n or all(x == 1 for x in k):
            continue
        if [sum(ki * g[t] for ki, g in zip(k, fam)) % m for t, m in enumerate(mods)] == p:
            return False
    return True


def check_notes_a1_a2(nmax=7):
    """Notes A1 (elementary abelian family) and A2' (lifted {2^k - 1} in Z2 x Z_M)."""
    for n in range(3, nmax + 1):
        M = 2 ** (n - 1) - 2 ** ((n - 1).bit_length() - 1)
        lifted = [(0, (2 ** k - 1) % M) for k in range(n - 1)] + [(1, 0)]
        elem = [tuple([0] * (n - 1))] + [tuple(int(t == i) for t in range(n - 1)) for i in range(n - 1)]
        conj = 2 ** n - 2 ** (n.bit_length() - 1)
        print(f"n={n}: Z2xZ{M} (order {2*M}, conj {conj}) valid={brute_valid(lifted, (2, M))}; "
              f"(Z2)^{n-1} valid={brute_valid(elem, (2,) * (n - 1))}")


if __name__ == "__main__":
    if sys.argv[1] == "lift":
        check_notes_a1_a2()
        sys.exit()
    nmax, omax = int(sys.argv[1]), int(sys.argv[2])
    for n in range(3, nmax + 1):
        print(f"n={n}")
        for order in range(n, omax + 1):
            for mods in factorizations(order):
                fam = search(mods, n)
                if fam:
                    print(f"  order {order} Z{'xZ'.join(map(str, mods))}: valid, e.g. {fam}")
        sys.stdout.flush()

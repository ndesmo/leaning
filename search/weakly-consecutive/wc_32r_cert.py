"""Certificate check for notes/weakly-consecutive.md, A7.8 (issue #68): k = 32r for
r in {3, 7, 13, 19, 31}.  [numerical, Python, not Lean]

Re-checks, step by step, the hand certificates written out in A7.8.  Input (A7.7 step 1): with
an interior 1, up to reversal sigma(1) = 2^alpha and sigma(k) = r, so T_2 = odd positions,
T_r = multiples of r, and position 1 lies in no T_q with q odd.  Each step fixes one class T_Q
(Q a prime power): the candidates are the residues c of the least element, c in (k mod Q, Q]
(window, A7.7 step 3), compatible with the already fixed T_{Q/q} (nesting) and with c != 1 for
odd q.  Every candidate but the stated survivor is killed by a stated witness, verified here:
  ("hit", i, [(M, c), ...]): position i lies in each class c mod M listed (all already fixed or
      the candidate), the M are pairwise coprime and their product exceeds k, so sigma(i) <= k
      would be a multiple of a number > k;
  ("count", [(M, c), ...]): the intersection of these classes (pairwise coprime M) inside [k]
      has a number of points different from floor(k / prod M) = |T_{prod M}|.
The script prints each step and asserts every claim; it is a check of the arithmetic of A7.8,
not part of the proof and not Lean.

Run: python -I search/weakly-consecutive/wc_32r_cert.py
"""
from math import prod, gcd


def members(k, cls):
    return [i for i in range(1, k + 1) if all(i % M == c % M for M, c in cls)]


def candidates(k, Q, q, parent):
    out = []
    for c in range(k % Q + 1, Q + 1):
        if parent is not None and c % parent[0] != parent[1] % parent[0]:
            continue
        if q != 2 and c % Q == 1 % Q:
            continue
        out.append(c)
    return out


def check(k, r, steps):
    fixed = {2: 1, r: 0}
    print(f"k = {k} = 32*{r}: T_2 = 1 mod 2, T_{r} = 0 mod {r}")
    for Q, q, survivor, kills in steps:
        parent = (Q // q, fixed[Q // q]) if Q > q else None
        cand = candidates(k, Q, q, parent)
        assert sorted(set(kills) | ({survivor} if survivor else set())) == cand, (Q, cand)
        for c, (kind, *w) in kills.items():
            if kind == "hit":
                i, cls = w
                Ms = [M for M, _ in cls]
                assert all(gcd(a, b) == 1 for a in Ms for b in Ms if a != b)
                assert all(i % M == cc % M for M, cc in cls) and prod(Ms) > k
                assert (Q, c % Q) in [(M, cc % M) for M, cc in cls] and all((M, cc % M) == (Q, c % Q) or fixed.get(M) == cc % M
                                             for M, cc in cls)
                print(f"  T_{Q}: least element {c} killed: position {i} in "
                      + ", ".join(f"{cc % M} mod {M}" for M, cc in cls) + f", product {prod(Ms)} > {k}")
            else:
                (cls,) = w
                Ms = [M for M, _ in cls]
                assert all(gcd(a, b) == 1 for a in Ms for b in Ms if a != b)
                assert (Q, c % Q) in [(M, cc % M) for M, cc in cls] and all((M, cc % M) == (Q, c % Q) or fixed.get(M) == cc % M
                                             for M, cc in cls)
                n, e = len(members(k, cls)), k // prod(Ms)
                assert n != e
                print(f"  T_{Q}: least element {c} killed: |" + " cap ".join(
                    f"({cc % M} mod {M})" for M, cc in cls) + f"| = {n} != {e} = floor(k/{prod(Ms)})")
        if survivor is None:
            print(f"  T_{Q}: no candidate left; contradiction for k = {k}")
            return
        fixed[Q] = survivor % Q
        print(f"  T_{Q} = class of {survivor} mod {Q} (candidates {cand})")
    raise AssertionError("certificate does not end in a contradiction")


H, C = "hit", "count"
check(224, 7, [
    (3, 3, 3, {}),
    (9, 3, None, {9: (C, [(9, 0), (2, 1), (7, 0)])}),
])
check(416, 13, [
    (3, 3, 3, {}),
    (9, 3, 6, {3: (C, [(9, 3), (13, 0)]), 9: (C, [(9, 0), (2, 1), (13, 0)])}),
    (27, 3, 24, {15: (C, [(27, 15), (2, 1)])}),
    (81, 3, 24, {51: (C, [(81, 51), (2, 1)]), 78: (H, 78, [(81, 78), (13, 0)])}),
    (243, 3, 186, {}),
    (5, 5, None, {5: (H, 105, [(5, 5), (81, 24), (2, 1)]),
                  2: (H, 267, [(5, 2), (81, 24), (2, 1)]),
                  3: (H, 78, [(5, 3), (27, 24), (13, 0)]),
                  4: (C, [(5, 4), (3, 0)])}),
])
check(608, 19, [
    (3, 3, 3, {}),
    (9, 3, 6, {9: (C, [(9, 0), (2, 1), (19, 0)])}),
    (5, 5, None, {5: (H, 285, [(5, 5), (9, 6), (2, 1), (19, 0)]),
                  4: (H, 114, [(5, 4), (9, 6), (19, 0)])}),
])
check(992, 31, [
    (3, 3, 3, {}),
    (9, 3, 6, {3: (C, [(9, 3), (31, 0)]), 9: (C, [(9, 0), (2, 1), (31, 0)])}),
    (5, 5, 3, {5: (H, 465, [(5, 5), (9, 6), (2, 1), (31, 0)]),
               4: (H, 744, [(5, 4), (9, 6), (31, 0)])}),
    (25, 5, None, {18: (H, 93, [(25, 18), (3, 0), (2, 1), (31, 0)]),
                   23: (C, [(25, 23), (2, 1)])}),
])
check(96, 3, [
    (9, 3, 9, {}),
    (27, 3, 18, {27: (C, [(27, 0), (2, 1)])}),
    (5, 5, 4, {5: (H, 45, [(5, 5), (27, 18), (2, 1)]),
               2: (H, 72, [(5, 2), (27, 18)]),
               3: (H, 18, [(5, 3), (27, 18)])}),
    (25, 5, 24, {}),
    (7, 7, None, {7: (H, 49, [(7, 7), (25, 24), (2, 1)]),
                  6: (H, 27, [(7, 6), (9, 0), (2, 1)])}),
])
print("all certificates check")

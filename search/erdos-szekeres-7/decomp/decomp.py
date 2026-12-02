"""Decomposability (Baek-Balko, SoCG 2025, Sec. 4) as a predicate on a rank-3 signotope.

Points are 0..N-1 sorted by x. sig[(a,b,c)] (a<b<c) is True iff a,b,c is a 3-cup
(b below chord ac), i.e. chi(a,b,c) = +1 (counter-clockwise).

Geometric definition (quoted from the paper): "We say that A is deep below B if y(A)<y(B) and all
points from B lie above every line determined by two points from A and all points from A lie below
every line determined by two points from B."  "A set P is decomposable if either |P|=1 or if
|P|>=2 and P can be partitioned into two decomposable sets A and B such that A is deep below B."

Abstract version used here (drop y(A)<y(B), which is not an order-type notion; see SUMMARY.md):
 r above line pq (p<q in x)  <=>  chi(p,q,r) = +1.
 A deep below B  <=>  chi(p,q,r)=+1 for all p<q in A, r in B   and
                      chi(p,q,r)=-1 for all p<q in B, r in A.
"""
import itertools, sys
from functools import lru_cache


def chi_fn(sig):
    def chi(i, j, k):
        t = (i, j, k)
        s = tuple(sorted(t))
        v = 1 if sig[s] else -1
        # parity of permutation sorting t
        inv = (i > j) + (i > k) + (j > k)
        return v if inv % 2 == 0 else -v
    return chi


def deep_below(chi, A, B):
    for p, q in itertools.combinations(sorted(A), 2):
        for r in B:
            if chi(p, q, r) != 1:
                return False
    for p, q in itertools.combinations(sorted(B), 2):
        for r in A:
            if chi(p, q, r) != -1:
                return False
    return True


def top_partitions(chi, P):
    """Yield all ordered partitions (A,B), A,B nonempty, A deep below B (backtracking)."""
    P = sorted(P)
    n = len(P)
    side = {}

    def ok(i):
        x = P[i]
        sx = side[x]
        prev = P[:i]
        # triples where x is the third (r) point, and where x is in the pair
        for p, q in itertools.combinations(prev, 2):
            sp, sq = side[p], side[q]
            # pair p,q, r=x
            if sp == sq != sx:
                want = 1 if sp == 0 else -1
                if chi(p, q, x) != want:
                    return False
            # pair (p,x), r=q ; pair (q,x), r=p
            if sp == sx != sq:
                want = 1 if sp == 0 else -1
                if chi(p, x, q) != want:
                    return False
            if sq == sx != sp:
                want = 1 if sq == 0 else -1
                if chi(q, x, p) != want:
                    return False
        return True

    def rec(i):
        if i == n:
            A = [x for x in P if side[x] == 0]
            B = [x for x in P if side[x] == 1]
            if A and B:
                yield tuple(A), tuple(B)
            return
        for s in (0, 1):
            side[P[i]] = s
            if ok(i):
                yield from rec(i + 1)
        del side[P[i]]

    yield from rec(0)


def make_checker(sig):
    chi = chi_fn(sig)

    @lru_cache(maxsize=None)
    def dec(P):
        if len(P) == 1:
            return True
        for A, B in top_partitions(chi, P):
            if dec(A) and dec(B):
                return True
        return False

    def tree(P):
        P = tuple(sorted(P))
        if len(P) == 1:
            return P[0]
        for A, B in top_partitions(chi, P):
            if dec(A) and dec(B):
                return (tree(A), tree(B))
        return None

    return dec, tree, chi


def is_decomposable(sig, N):
    dec, _, _ = make_checker(sig)
    return dec(tuple(range(N)))


def count_top_partitions(sig, N):
    chi = chi_fn(sig)
    return sum(1 for _ in top_partitions(chi, tuple(range(N))))


# ---------------- independent brute-force checks ----------------

def check_signotope(sig, N):
    for a, b, c, d in itertools.combinations(range(N), 4):
        seq = [sig[(a, b, c)], sig[(a, b, d)], sig[(a, c, d)], sig[(b, c, d)]]
        ch = sum(seq[i] != seq[i + 1] for i in range(3))
        if ch > 1:
            return False
    return True


def max_convex(sig, N, k):
    """True iff some k points are in convex position (Caratheodory: all 4-subsets convex)."""
    chi = chi_fn(sig)
    conv4 = set()
    for q in itertools.combinations(range(N), 4):
        good = True
        for d in q:
            a, b, c = [x for x in q if x != d]
            o = chi(a, b, c)
            if chi(a, b, d) == o and chi(b, c, d) == o and chi(c, a, d) == o:
                good = False
                break
        if good:
            conv4.add(q)
    # backtracking for k-clique in the 4-uniform hypergraph
    def ext(cur, start):
        if len(cur) == k:
            return True
        for v in range(start, N):
            okv = all(tuple(sorted(t + (v,))) in conv4 for t in itertools.combinations(cur, 3)) if len(cur) >= 3 else True
            if okv and ext(cur + [v], v + 1):
                return True
        return False
    return ext([], 0)

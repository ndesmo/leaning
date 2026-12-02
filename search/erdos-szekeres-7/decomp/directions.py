"""Decomposability in an arbitrary direction.

The paper's definition uses a fixed vertical direction (x-order, 'above'), while 'k points in
convex position' is rotation invariant. For a direction w, the w-order of the points is a cut of
the dual pseudoline arrangement. Starting from the x-order (identity), a set T of pairs (i<j) that
are reversed is a valid cut iff for every triple i<j<k, T restricted to {ij,ik,jk} is a prefix of
(jk,ik,ij) if ijk is a cup, and of (ij,ik,jk) if ijk is a cap. (Verified numerically against
straight-line rotations in test_directions.py.) The predicate 'r above line pq' in direction w is
chi(p,q,r)=+1 where p precedes q in the w-order (chi is rotation invariant).

Abstract (pseudo-)cuts are a superset of the straight directions of any realisation, so
'not decomposable in any abstract cut' implies 'not decomposable in any direction' geometrically.
"""
import itertools
from decomp import chi_fn, top_partitions


def cut_rules(sig, N):
    rules = []  # (later, earlier): later in T requires earlier in T
    for i, j, k in itertools.combinations(range(N), 3):
        seq = [(j, k), (i, k), (i, j)] if sig[(i, j, k)] else [(i, j), (i, k), (j, k)]
        rules.append((seq[1], seq[0])); rules.append((seq[2], seq[1]))
    return rules


def enumerate_cuts(sig, N, cap=10 ** 6):
    pairs = list(itertools.combinations(range(N), 2))
    pre = {p: [] for p in pairs}      # p in T requires all pre[p] in T
    post = {p: [] for p in pairs}
    trip_of = {p: [] for p in pairs}
    for i, j, k in itertools.combinations(range(N), 3):
        seq = [(j, k), (i, k), (i, j)] if sig[(i, j, k)] else [(i, j), (i, k), (j, k)]
        for x in seq: trip_of[x].append(seq)
    def can_add(T, p):
        if p in T: return False
        for seq in trip_of[p]:
            idx = seq.index(p)
            if any(seq[t] not in T for t in range(idx)): return False
        return True
    start = frozenset()
    seen = {start}; stack = [start]
    while stack:
        T = stack.pop()
        for p in pairs:
            if can_add(T, p):
                T2 = T | {p}
                if T2 not in seen:
                    seen.add(T2); stack.append(T2)
                    if len(seen) > cap: return None
    return seen


def order_from_cut(T, N):
    # i before j iff (i<j and (i,j) not in T) or (i>j and (j,i) in T)
    import functools
    def cmp(a, b):
        if a == b: return 0
        i, j = min(a, b), max(a, b)
        before = (i, j) not in T  # i before j
        if a == i: return -1 if before else 1
        return 1 if before else -1
    o = sorted(range(N), key=functools.cmp_to_key(cmp))
    pos = {v: t for t, v in enumerate(o)}
    for i, j in itertools.combinations(range(N), 2):
        assert (pos[i] < pos[j]) == ((i, j) not in T), 'non-transitive cut'
    return o


def relabeled_sig(sig, N, order):
    """Signotope of the same chirotope w.r.t. the new order (point order[t] gets label t)."""
    chi = chi_fn(sig)
    return {(a, b, c): chi(order[a], order[b], order[c]) == 1
            for a, b, c in itertools.combinations(range(N), 3)}


def decomposable_any_direction(sig, N, cap=10 ** 6):
    from decomp import make_checker
    cuts = enumerate_cuts(sig, N, cap)
    if cuts is None: return None, None
    good = 0
    first = None
    for T in cuts:
        o = order_from_cut(T, N)
        s2 = relabeled_sig(sig, N, o)
        dec, _, _ = make_checker(s2)
        if dec(tuple(range(N))):
            good += 1
            if first is None: first = o
    return good, len(cuts)

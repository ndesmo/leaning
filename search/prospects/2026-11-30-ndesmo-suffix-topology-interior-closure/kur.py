"""Suffix topology on Sigma^*: closed sets = suffix-closed languages.
c(L) = suff(L), i(L) = complement of c(complement L).
State complexity of c, ic, cic for a complete DFA (start state 0, all states reachable).
A DFA is (delta, F): delta[a][q] -> state, F a set of states.
"""
import itertools, sys

def minimize(delta, F, n, start=0):
    # restrict to reachable, then Moore refinement; returns number of states
    k = len(delta)
    seen = {start}; st = [start]
    while st:
        q = st.pop()
        for a in range(k):
            p = delta[a][q]
            if p not in seen: seen.add(p); st.append(p)
    cls = {q: (q in F) for q in seen}
    num = len(set(cls.values()))
    while True:
        sig = {q: (cls[q],) + tuple(cls[delta[a][q]] for a in range(k)) for q in seen}
        ids = {}
        for q in seen: ids.setdefault(sig[q], len(ids))
        cls = {q: ids[sig[q]] for q in seen}
        if len(ids) == num: return num
        num = len(ids)

def suff(delta, F, n, start=0):
    """DFA for the suffix closure, by the subset construction (direct definition)."""
    k = len(delta)
    seen = {start}; st = [start]
    while st:
        q = st.pop()
        for a in range(k):
            p = delta[a][q]
            if p not in seen: seen.add(p); st.append(p)
    s0 = frozenset(seen)
    idx = {s0: 0}; order = [s0]; nd = [[] for _ in range(k)]
    i = 0
    while i < len(order):
        S = order[i]; i += 1
        for a in range(k):
            T = frozenset(delta[a][q] for q in S)
            if T not in idx: idx[T] = len(order); order.append(T)
            nd[a].append(idx[T])
    NF = {j for j, S in enumerate(order) if S & F}
    return nd, NF, len(order)

def comp(delta, F, n):
    return delta, set(range(n)) - set(F), n

def direct(delta, F, n):
    """(sc(L), sc(cL), sc(icL), sc(cicL)) from the definitions."""
    c = suff(delta, F, n)
    ic = comp(*suff(*comp(*c)))
    cic = suff(*ic)
    return (minimize(delta, F, n), minimize(*c), minimize(*ic), minimize(*cic))

def min_images(delta, n):
    k = len(delta)
    s0 = frozenset(range(n)); seen = {s0}; st = [s0]
    while st:
        S = st.pop()
        for a in range(k):
            T = frozenset(delta[a][q] for q in S)
            if T not in seen: seen.add(T); st.append(T)
    r = min(len(S) for S in seen)
    return frozenset(S for S in seen if len(S) == r), r

def fast_ic(delta, F, n):
    """sc(icL) via the lemma: w in icL iff every minimal image M has M.w meeting F."""
    k = len(delta); F = frozenset(F)
    M0, r = min_images(delta, n)
    idx = {M0: 0}; order = [M0]; nd = [[] for _ in range(k)]
    i = 0
    while i < len(order):
        fam = order[i]; i += 1
        for a in range(k):
            T = frozenset(frozenset(delta[a][q] for q in S) for S in fam)
            if T not in idx: idx[T] = len(order); order.append(T)
            nd[a].append(idx[T])
    NF = {j for j, fam in enumerate(order) if all(S & F for S in fam)}
    return minimize(nd, NF, len(order)), r, len(M0)

def fast_cic(delta, F, n):
    M0, r = min_images(delta, n)
    K = frozenset().union(*M0)
    k = len(delta)
    idx = {K: 0}; order = [K]; nd = [[] for _ in range(k)]
    i = 0
    while i < len(order):
        S = order[i]; i += 1
        for a in range(k):
            T = frozenset(delta[a][q] for q in S)
            if T not in idx: idx[T] = len(order); order.append(T)
            nd[a].append(idx[T])
    NF = {j for j, S in enumerate(order) if S & F}
    return minimize(nd, NF, len(order))

def reachable(delta, n):
    seen = {0}; st = [0]
    while st:
        q = st.pop()
        for d in delta:
            if d[q] not in seen: seen.add(d[q]); st.append(d[q])
    return len(seen) == n

def exhaustive(n, k, use_direct):
    best = {}
    maps = list(itertools.product(range(n), repeat=n))
    cnt = 0
    for delta in itertools.combinations_with_replacement(maps, k):
        if not reachable(delta, n): continue
        for fm in range(1, 2 ** n - 1):
            F = {q for q in range(n) if fm >> q & 1}
            if use_direct:
                sL, sc, sic, scic = direct(delta, F, n)
                f_ic, r, m = fast_ic(delta, F, n); f_cic = fast_cic(delta, F, n)
                assert (sic, scic) == (f_ic, f_cic), (delta, F, sic, f_ic, scic, f_cic)
            else:
                sL = minimize(delta, F, n)
                if sL < n: continue
                sic, r, m = fast_ic(delta, F, n); scic = fast_cic(delta, F, n); sc = None
            cnt += 1
            for name, v in (("c", sc), ("ic", sic), ("cic", scic)):
                if v is not None and v > best.get(name, (0,))[0]:
                    best[name] = (v, delta, sorted(F))
    print(f"n={n} k={k} automata={cnt} direct={use_direct}")
    for name in best: print("  max sc", name, "=", best[name])

if __name__ == "__main__":
    n, k, d = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] == "direct"
    exhaustive(n, k, d)

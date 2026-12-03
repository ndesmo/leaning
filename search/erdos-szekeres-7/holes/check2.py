"""check2.py: independent hole-set computation by definitions (memoised DFS on chains; states as explicit sets of cells).
usage: python check2.py file.jsonl [maxlines]  -> verifies each record's 'holes' and prints OK count. Also writes per-model JSON via --dump DIR idx."""
import sys, json, itertools
from functools import lru_cache
def holes_of(sig, N=25):
    T = list(itertools.combinations(range(N), 3)); cupt = {t: c == '1' for t, c in zip(T, sig)}
    @lru_cache(None)
    def best(kind, u, v):   # longest chain (kind True=cup) whose last two vertices are u<v
        m = 2
        for t in range(u):
            if cupt[(t, u, v)] == kind: m = max(m, best(kind, t, u) + 1)
        return m
    assert max(best(True, u, v) for v in range(N) for u in range(v)) <= 5
    assert max(best(False, u, v) for v in range(N) for u in range(v)) <= 4
    st = []
    for v in range(N):
        gen = [(best(True, u, v) - 1, best(False, u, v) - 1) for u in range(v)]
        st.append(frozenset((r, b) for r in range(1, 5) for b in range(1, 4) if any(r <= r0 and b <= b0 for r0, b0 in gen)))
    assert len(set(st)) == N
    out = []
    for h in itertools.product(range(4), repeat=4):
        if all(h[i] >= h[i+1] for i in range(3)):
            D = frozenset((r, b) for r in range(1, 5) for b in range(1, h[r-1] + 1))
            if D not in st: out.append(h)
    return sorted(out)
if __name__ == '__main__':
    ok = bad = 0
    for k, l in enumerate(open(sys.argv[1])):
        if k >= int(sys.argv[2]): break
        d = json.loads(l)
        if 'holes' not in d: continue
        if holes_of(d['sig']) == sorted(map(tuple, d['holes'])): ok += 1
        else: bad += 1
    print('ok', ok, 'bad', bad)

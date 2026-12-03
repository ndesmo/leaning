"""Independent checker: python check_pop.py cert.json  (no code shared with search).
Verifies signotope axiom, no 6-cup, no 6-cap, no convex 7-gon, and recomputes class sizes."""
import itertools, json, sys

def orient(s, p, q, r):
    # orientation of arbitrary ordered triple from sorted-triple sign (+ = ccw)
    pts = [p, q, r]
    srt = tuple(sorted(pts))
    base = 1 if s[srt] else -1
    perm = [srt.index(x) for x in pts]
    inv = sum(1 for i in range(3) for j in range(i+1, 3) if perm[i] > perm[j])
    return base * (-1 if inv % 2 else 1)

def inside(s, p, a, b, c):
    o = orient(s, a, b, c)
    return orient(s, a, b, p) == o and orient(s, b, c, p) == o and orient(s, c, a, p) == o

def classes(N, s):
    # chains as vertex lists via DP over pairs; length = number of points
    def longest(sign, rev):
        # L[(u,v)] longest chain of given sign ending at v with previous u (not rev), or starting at u with next v (rev)
        L = {}
        pairs = [(u, v) for v in range(N) for u in range(v)]
        if not rev:
            for (u, v) in pairs:  # increasing v, ok
                L[(u, v)] = 2
                for w in range(u):
                    if s[(w, u, v)] == (sign > 0):
                        L[(u, v)] = max(L[(u, v)], L[(w, u)] + 1)
        else:
            for (u, v) in sorted(pairs, key=lambda p: -p[0]):
                L[(u, v)] = 2
                for w in range(v+1, N):
                    if s[(u, v, w)] == (sign > 0):
                        L[(u, v)] = max(L[(u, v)], L[(v, w)] + 1)
        return L
    Ecu, Eca = longest(1, False), longest(-1, False)
    Scu, Sca = longest(1, True), longest(-1, True)
    mx = max(max(Ecu.values()), max(Eca.values()))
    eu = {v for (u, v), l in Ecu.items() if l >= 5}
    en = {v for (u, v), l in Eca.items() if l >= 5}
    su = {u for (u, v), l in Scu.items() if l >= 5}
    sn = {u for (u, v), l in Sca.items() if l >= 5}
    return dict(maxcup=max(Ecu.values()), maxcap=max(Eca.values()),
                X=len(su & eu), Y=len(sn & en), R=len(en & eu), L=len(su & sn),
                N0=N - len(eu | en), N0p=N - len(su | sn), minNR=min(N - len(eu | en), len(en & eu)))

def main(path):
    d = json.load(open(path)); N = d['N']; bits = d['sig']
    trip = list(itertools.combinations(range(N), 3))
    assert len(bits) == len(trip)
    s = {t: bits[i] == '1' for i, t in enumerate(trip)}
    for q in itertools.combinations(range(N), 4):
        seq = [s[t] for t in itertools.combinations(q, 3)]
        assert sum(seq[i] != seq[i+1] for i in range(3)) <= 1, ('axiom', q)
    c = classes(N, s)
    assert c['maxcup'] <= 5 and c['maxcap'] <= 5, c
    # convex 4-sets: no point in triangle of the others
    conv = set()
    for q in itertools.combinations(range(N), 4):
        if not any(inside(s, p, *[x for x in q if x != p]) for p in q):
            conv.add(q)
    def ext(cur, cands):
        if len(cur) == 7: return True
        for i, x in enumerate(cands):
            if all(tuple(sorted(t + (x,))) in conv for t in itertools.combinations(cur, 3)):
                if ext(cur + [x], cands[i+1:]): return True
        return False
    assert not ext([], list(range(N))), 'convex 7-gon'
    print('OK', path, 'N=%d' % N, c)
    return c

if __name__ == '__main__':
    for p in sys.argv[1:]: main(p)

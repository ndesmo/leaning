"""Independent checker for trans4 counterexample certificates (written from the definitions).
Certificate JSON: {"N","sig" (bits over lexicographic triples i<j<k, '1' = cup = counter-clockwise),
                   "deleted": [points], "survivor": [6 points], optional "claim"}
Checks:
  (D7) signotope axiom on all 4-sets; no 5-cap; no 7-cup; no 7 points in convex position
       (via: a 7-set is convex iff it is the union of a p-cup and q-cap with common endpoints,
       p+q = 9, p,q >= 2); no point that ends a 5-cup and starts a 4-cap.
  (E)  E = sorted last points of all 6-cups; prints E and checks |E| and that the
       'deleted' set equals E minus the kept positions given in claim (if present).
  (S)  'survivor' is a 6-cup disjoint from 'deleted'.
usage: python cert_check.py cert.json"""
import sys, json, itertools as it

d = json.load(open(sys.argv[1])); N = d['N']
T = list(it.combinations(range(N), 3)); assert len(d['sig']) == len(T)
cup = {t: d['sig'][k] == '1' for k, t in enumerate(T)}
for q in it.combinations(range(N), 4):
    v = [cup[t] for t in it.combinations(q, 3)]
    assert sum(v[i] != v[i + 1] for i in range(3)) <= 1, ('signotope', q)


def chains(isc):
    # L[(i,j)] = longest chain (cup if isc else cap) ending in i<j ; R[(i,j)] longest starting with i,j
    L = {}; R = {}
    for j in range(N):
        for i in range(j):
            L[(i, j)] = max([2] + [L[(h, i)] + 1 for h in range(i) if cup[(h, i, j)] == isc])
    for i in range(N - 1, -1, -1):
        for j in range(N - 1, i, -1):
            R[(i, j)] = max([2] + [R[(j, k)] + 1 for k in range(j + 1, N) if cup[(i, j, k)] == isc])
    return L, R


Lu, Ru = chains(True); Lc, Rc = chains(False)
assert max(Lu.values()) <= 6, 'seven-cup'
assert max(Lc.values()) <= 4, 'five-cap'
for v in range(N):
    endcup5 = any(Lu[(u, v)] >= 5 for u in range(v))
    startcap4 = any(Rc[(v, w)] >= 4 for w in range(v + 1, N))
    assert not (endcup5 and startcap4), ('junction', v)


# longest cup / cap between fixed endpoints a<b (counting vertices)
def between(a, b, isc):
    best = {(a, x): 2 for x in range(a + 1, b + 1)}
    for j in range(a + 1, b + 1):
        for i in range(a + 1, j):
            if (a, i) in best:
                for h in [a] + list(range(a + 1, i)):
                    if (h, i) in best and cup[(h, i, j)] == isc:
                        best[(i, j)] = max(best.get((i, j), 0), best[(h, i)] + 1)
    return max(best[(i, b)] for i in range(a, b) if (i, b) in best)


for a in range(N):
    for b in range(a + 2, N):
        p = between(a, b, True); q = between(a, b, False)
        assert p + q < 9, ('convex 7-gon on chord', a, b, p, q)
six = [I for I in it.combinations(range(N), 6) if all(cup[I[r:r + 3]] for r in range(4))]
E = sorted({I[-1] for I in six})
print('D7 conditions OK; N =', N, '; #6-cups =', len(six), '; E =', E)
dl = set(d['deleted']); sv = tuple(d['survivor'])
if 'keep' in d:
    want = set(E) - {E[k - 1] for k in d['keep']}
    assert dl == want, ('deleted != E minus kept positions', dl, want)
    print('deleted = E minus positions', d['keep'], '=', sorted(dl))
assert sv in six and not (set(sv) & dl), 'survivor not a 6-cup avoiding deleted'
print('survivor', sv, 'is a 6-cup avoiding the deletion: CERTIFICATE OK')

"""Independent checker (shares no code with the search). Usage: python check31.py cert.json
Cert: {"N","sig"} sig over sorted triples in lex order, '1' = counter-clockwise (cup: middle point below chord).
Checks: (1) signotope axiom on all 4-sets; (2) no 6-cup and no 6-cap (as point sequences, brute-force DFS);
(3) no 7 points in convex position (a set is in convex position iff no point lies inside a triangle of three others,
with 'inside' decided from orientations via Caratheodory)."""
import sys, json, itertools
d = json.load(open(sys.argv[1])); N = d['N']; bits = d['sig']
T = list(itertools.combinations(range(N), 3)); assert len(bits) == len(T)
up = {t: bits[i] == '1' for i, t in enumerate(T)}
def orient(a, b, c):
    # +1 if a,b,c is counter-clockwise
    pts = [a, b, c]; srt = tuple(sorted(pts)); sgn = 1 if up[srt] else -1
    perm_odd = (pts[0] > pts[1]) ^ (pts[1] > pts[2]) ^ (pts[0] > pts[2])
    return -sgn if perm_odd else sgn
# 1
for q in itertools.combinations(range(N), 4):
    v = [up[t] for t in itertools.combinations(q, 3)]
    changes = sum(v[i] != v[i + 1] for i in range(3))
    assert changes <= 1, ('axiom violated', q)
print('signotope axiom ok on', len(list(itertools.combinations(range(N), 4))), '4-sets')
# 2 cups/caps by DFS over increasing sequences
def longest(sign):
    best = 0
    def ext(seq):
        nonlocal best
        best = max(best, len(seq))
        for z in range(seq[-1] + 1, N):
            if len(seq) < 2 or up[(seq[-2], seq[-1], z)] == sign:
                ext(seq + [z])
    for a in range(N):
        for b in range(a + 1, N):
            ext([a, b])
    return best
lc, lp = longest(True), longest(False)
print('longest cup', lc, 'longest cap', lp); assert lc <= 5 and lp <= 5
# 3 convex 7-gon: build sets incrementally; a set stays convex-position iff no point in triangle of others
def inside(p, a, b, c):
    o = orient(a, b, c)
    return orient(a, b, p) == o and orient(b, c, p) == o and orient(c, a, p) == o
def ok_add(S, x):
    # S convex position, adding x: need no 4-subset containing x with a point in triangle of other 3
    for tri in itertools.combinations(S, 3):
        if inside(x, *tri): return False
        for p in tri:
            others = [y for y in tri if y != p]
            if inside(p, others[0], others[1], x): return False
    return True
found = None
def grow(S, start):
    global found
    if len(S) == 7: found = list(S); return True
    for x in range(start, N):
        if ok_add(S, x) and grow(S + [x], x + 1): return True
    return False
for a in range(N):
    if grow([a], a + 1): break
print('convex 7-gon:', found); assert found is None
print('CERT OK (N=%d)' % N)

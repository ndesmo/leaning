"""Independent brute-force checker for a signotope witness.
Input: JSON file {"N":..,"n":..,"a":..,"b":..,"mode":"M"|"D","sig":"<bitstring over sorted triples in lexicographic order>"}
Checks from definitions (not reusing the encoder):
 1. signotope axiom on every 4-subset;
 2. longest cup / cap (chains whose consecutive triples are cups / caps) by DP over all pairs;
 3. no n points in convex position, where a set is in convex position iff no point lies in the
    triangle of three others (Caratheodory), tested with the orientation predicate chi;
    search: backtracking over cliques of the 'convex 4-subset' hypergraph.
 4. mode D: no point both ends an (n-2)-cup and starts an (n-3)-cap.
"""
import itertools, json, sys


def load(path):
    d = json.load(open(path))
    N = d['N']
    bits = d['sig']
    trip = list(itertools.combinations(range(N), 3))
    assert len(bits) == len(trip)
    s = {t: bits[k] == '1' for k, t in enumerate(trip)}
    return d, N, s


def chi(s, x, y, z):
    # orientation of an arbitrary ordered triple: +1 ccw. sorted cup == ccw
    t = sorted((x, y, z))
    v = 1 if s[tuple(t)] else -1
    # parity of permutation (x,y,z) -> sorted
    p = [x, y, z]
    inv = sum(1 for i in range(3) for j in range(i + 1, 3) if p[i] > p[j])
    return v if inv % 2 == 0 else -v


def in_tri(s, p, x, y, z):
    o = chi(s, x, y, z)
    return chi(s, x, y, p) == o and chi(s, y, z, p) == o and chi(s, z, x, p) == o


def main(path):
    d, N, s = load(path)
    n, a, b, mode = d['n'], d['a'], d['b'], d.get('mode', 'M')
    # 1 signotope
    for q in itertools.combinations(range(N), 4):
        seq = [s[t] for t in itertools.combinations(q, 3)]
        ch = sum(1 for i in range(3) if seq[i] != seq[i + 1])
        assert ch <= 1, ('signotope', q)
    # 2 chains: cup[(i,j)] = longest cup ending with i,j (vertices)
    cup = {}; cap = {}
    for j in range(N):
        for i in range(j):
            cu = 2; ca = 2
            for h in range(i):
                if s[(h, i, j)]:
                    cu = max(cu, cup[(h, i)] + 1)
                else:
                    ca = max(ca, cap[(h, i)] + 1)
            cup[(i, j)] = cu; cap[(i, j)] = ca
    maxcup = max(cup.values()); maxcap = max(cap.values())
    assert maxcup < b, ('cup', maxcup)
    assert maxcap < a, ('cap', maxcap)
    # 3 convex position
    conv4 = set()
    for q in itertools.combinations(range(N), 4):
        ok = True
        for k in range(4):
            p = q[k]; r = [x for x in q if x != p]
            if in_tri(s, p, *r):
                ok = False; break
        if ok:
            conv4.add(q)
    best = [0]

    def ext(cur, cands):
        best[0] = max(best[0], len(cur))
        if len(cur) >= n:
            return True
        for idx, c in enumerate(cands):
            if all(tuple(sorted(t + (c,))) in conv4 for t in itertools.combinations(cur, 3)):
                if ext(cur + [c], cands[idx + 1:]):
                    return True
        return False
    found = ext([], list(range(N)))
    assert not found, 'convex n-gon found'
    # 4 residual junction
    if mode == 'D':
        # starting cap length from pair (u,v): longest cap starting with u,v
        capst = {}
        for i in range(N - 1, -1, -1):
            for j in range(N - 1, i, -1):
                ca = 2
                for l in range(j + 1, N):
                    if not s[(i, j, l)]:
                        ca = max(ca, capst[(j, l)] + 1)
                capst[(i, j)] = ca
        for v in range(N):
            ec = any(cup[(i, v)] >= n - 2 for i in range(v))
            sc = any(capst[(v, w)] >= n - 3 for w in range(v + 1, N))
            assert not (ec and sc), ('junction', v)
    print(f"OK: N={N} signotope; max cup {maxcup} (<{b}); max cap {maxcap} (<{a}); "
          f"largest convex subset {best[0]} (<{n}); 4-convex count {len(conv4)}; mode {mode}")


if __name__ == '__main__':
    main(sys.argv[1])

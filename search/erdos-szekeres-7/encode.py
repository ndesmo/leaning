"""Baseline CNF for 'N points (abstract: rank-3 signotope on [N]) with no k points in convex position'.

Variables s(a,b,c), a<b<c: orientation of the triple (True = the middle point lies below the chord,
i.e. a,b,c is a 3-cup). Signotope axiom: for a<b<c<d the sequence s(abc), s(abd), s(acd), s(bcd) has
at most one sign change. A convex k-gon with leftmost point a and rightmost b is a cup a..b of length
p and a cap a..b of length q with p + q = k + 2 (p, q >= 2). Since sub-sequences of cups (caps) with
the same endpoints are cups (caps), it suffices to forbid exact lengths p + q = k + 2.
Aux: X[p][a][i][j] (p>=3): some p-cup starts at a and ends with i,j (forced true by implications,
so UNSAT is sound). Same for caps (Y) with negated orientation.
Usage: python encode.py N k out.cnf
"""
import sys, itertools

def build(N, k):
    nv = [0]
    def new():
        nv[0] += 1; return nv[0]
    S = {}
    for t in itertools.combinations(range(N), 3): S[t] = new()
    cls = []
    for a, b, c, d in itertools.combinations(range(N), 4):
        seq = [S[(a, b, c)], S[(a, b, d)], S[(a, c, d)], S[(b, c, d)]]
        for x, y, z in itertools.combinations(seq, 3):
            cls.append([-x, y, -z]); cls.append([x, -y, z])
    def chains(sign):
        # X[p][(a,i,j)] for p = 3..k
        X = {}
        for p in range(3, k + 1):
            X[p] = {}
            for a in range(N):
                for i in range(a + 1, N):
                    for j in range(i + 1, N):
                        if p == 3 and i != a + 0 and False: pass
                        X[p][(a, i, j)] = new()
        for a, i, j in itertools.combinations(range(N), 3):
            cls.append([-sign * S[(a, i, j)], X[3][(a, i, j)]])
        for p in range(3, k):
            for (a, i, j), v in X[p].items():
                for l in range(j + 1, N):
                    cls.append([-v, -sign * S[(i, j, l)], X[p + 1][(a, j, l)]])
        E = {}
        for p in range(3, k + 1):
            for a in range(N):
                for b in range(a + 2, N):
                    e = new(); E[(p, a, b)] = e
                    for i in range(a + 1, b):
                        cls.append([-X[p][(a, i, b)], e])
        return E
    U = chains(+1); C = chains(-1)
    for a in range(N):
        for b in range(a + 2, N):
            for p in range(2, k + 1):
                q = k + 2 - p
                if q < 2 or q > k: continue
                lit = []
                if p >= 3: lit.append(-U[(p, a, b)])
                if q >= 3: lit.append(-C[(q, a, b)])
                cls.append(lit)
    return nv[0], cls, S

if __name__ == "__main__":
    N, k, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    n, cls, _ = build(N, k)
    with open(out, "w") as f:
        f.write(f"p cnf {n} {len(cls)}\n")
        for c in cls: f.write(" ".join(map(str, c)) + " 0\n")
    print(N, k, n, len(cls))

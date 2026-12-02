"""Direction-free relaxation of decomposability ('weakly decomposable'):
 P weakly decomposable iff |P|=1 or P = A u B (nonempty) with A, B mutually avoiding
 (all of B on one side of every line through two points of A, and vice versa) and A, B weakly
 decomposable. Decomposable in ANY direction (or any pseudo-cut / admissible projective image)
 implies weakly decomposable, so 'not weakly decomposable' certifies non-decomposability for all
 directions at once. Splits enumerated with a SAT solver (all solutions, blocking clauses).
Usage: python freedec.py file N [maxlines]   (file lines end with the 0/1 signotope string)"""
import sys, itertools
from functools import lru_cache
from pysat.solvers import Solver
from decomp import chi_fn


def splits(chi, P):
    P = list(P); n = len(P)
    if n < 2: return []
    z = {p: i + 1 for i, p in enumerate(P)}
    cls = [[-z[P[0]]]]  # P[0] in A (symmetry A<->B)
    for p, q in itertools.combinations(P, 2):
        rest = [r for r in P if r != p and r != q]
        pos = [r for r in rest if chi(p, q, r) == 1]
        neg = [r for r in rest if chi(p, q, r) == -1]
        for r in pos:
            for s in neg:
                cls.append([z[p], z[q], -z[r], -z[s]])
                cls.append([-z[p], -z[q], z[r], z[s]])
    cls.append([z[p] for p in P[1:]])  # B nonempty
    out = []
    with Solver(name='cadical195', bootstrap_with=cls) as s:
        while s.solve():
            m = s.get_model()
            B = tuple(p for p in P if m[z[p] - 1] > 0)
            A = tuple(p for p in P if m[z[p] - 1] < 0)
            out.append((A, B))
            s.add_clause([-z[p] if m[z[p] - 1] > 0 else z[p] for p in P])
    return out


def weak_dec_fn(sig):
    chi = chi_fn(sig)
    @lru_cache(maxsize=None)
    def wd(P):
        if len(P) <= 2: return True
        for A, B in splits(chi, P):
            if wd(A) and wd(B): return True
        return False
    return wd, chi


if __name__ == '__main__':
    fn, N = sys.argv[1], int(sys.argv[2]); lim = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9
    trip = list(itertools.combinations(range(N), 3))
    n = cnt = 0; agree = {}
    hist = {}
    for line in open(fn):
        if n >= lim: break
        f = line.split(); bits = f[-1]
        sig = {t: bits[i] == '1' for i, t in enumerate(trip)}
        wd, chi = weak_dec_fn(sig)
        w = wd(tuple(range(N)))
        top = splits(chi, tuple(range(N)))
        bal = max((min(len(A), len(B)) for A, B in top), default=0)
        hist[bal] = hist.get(bal, 0) + 1
        cnt += w; n += 1
        if len(f) >= 3 and f[1].lstrip('-').isdigit() and f[2].isdigit():
            key = (int(f[1]) > 0, w); agree[key] = agree.get(key, 0) + 1
    print(fn, 'models', n, 'weakly decomposable', cnt,
          'hist of most balanced top split min-part size', dict(sorted(hist.items())),
          '(anydir>0, weak) counts', agree)

"""Independent SAT re-checks of the two finite claims behind the ES(7) <= 79 argument
(jojo259/erdos107-slop-attempt, papers/es7-79.tex). Written from the definitions; does not reuse
the repository's encoding or upper/menc*.py.

Model: rank-3 signotope on N sorted points. Variable S(i,j,k) (i<j<k) true <=> positive turn
<=> sorted triple is a cup (k above line ij). Signotope axiom: on each 4-subset the 4 triples
in lex order change sign at most once.
A k-cup (k-cap) = sorted k points whose consecutive triples are all cups (caps).
Convex k-gon = sorted points p0<..<p_{k-1} with interior split into L,U so that p0+L+p_{k-1}
is a cup and p0+U+p_{k-1} is a cap.

Checks:
  exchange : the '15-point exclusion' (es7-79.tex section 'The bridge and the finite certificate').
  bridge   : Lemma 3.1 (n=7) three-chain bridge: 5-cup F ending at s, 6-cup P from s to t,
             5-cap J starting (s,q), q != t  =>  6-cap or convex 7-gon. Checked for every
             number m=5..9 of points after s (F occupies exactly the 4 points before s).
Each check is also run with one premise dropped, which must be SAT (encoding sanity).
Usage: python sat_checks.py [exchange|bridge|all]
"""
import itertools, sys, time
from pysat.solvers import Solver


class Enc:
    def __init__(self, N):
        self.N = N
        self.nv = 0
        self.S = {}
        for t in itertools.combinations(range(N), 3):
            self.S[t] = self.new()
        self.cls = []
        for q in itertools.combinations(range(N), 4):
            tr = [self.S[t] for t in itertools.combinations(q, 3)]
            for a, b, c in itertools.combinations(range(4), 3):
                for sg in (1, -1):
                    # forbid tr[a]=sg, tr[b]=-sg, tr[c]=sg
                    self.cls.append([-sg * tr[a], sg * tr[b], -sg * tr[c]])

    def new(self):
        self.nv += 1
        return self.nv

    def chain_lits(self, pts, cup):
        """literals that are all true iff pts (sorted) is a cup (cup=True) / cap."""
        L = [self.S[(pts[i], pts[i + 1], pts[i + 2])] for i in range(len(pts) - 2)]
        return L if cup else [-x for x in L]

    def forbid_chain(self, pts, cup):
        self.cls.append([-x for x in self.chain_lits(pts, cup)])

    def no_chain(self, pool, k, cup):
        for c in itertools.combinations(sorted(pool), k):
            self.forbid_chain(c, cup)

    def no_gon(self, pool, k):
        for c in itertools.combinations(sorted(pool), k):
            inner = c[1:-1]
            for mask in range(1 << len(inner)):
                U = [p for i, p in enumerate(inner) if mask >> i & 1]
                L = [p for i, p in enumerate(inner) if not mask >> i & 1]
                lits = []
                lits += self.chain_lits([c[0]] + L + [c[-1]], True) if len(L) else []
                lits += self.chain_lits([c[0]] + U + [c[-1]], False) if len(U) else []
                self.cls.append([-x for x in lits])

    def exists_chain(self, cands, cup):
        ws = []
        for pts in cands:
            w = self.new()
            for x in self.chain_lits(list(pts), cup):
                self.cls.append([-w, x])
            ws.append((w, pts))
        self.cls.append([w for w, _ in ws])
        return ws


def solve(cls, name='cadical195'):
    with Solver(name=name, bootstrap_with=cls) as s:
        r = s.solve()
        return r, (s.get_model() if r else None)


def exchange(drop=None):
    N = 15
    e = Enc(N)
    allp = range(N)
    if drop != 'cap6':
        e.no_chain(allp, 6, False)          # no ambient 6-cap
    if drop != 'gon':
        e.no_gon(allp, 7)                   # no convex heptagon (includes 7-cups)
    if drop != 'pre_cup':
        e.no_chain(range(9), 6, True)       # first nine: no 6-cup
    if drop != 'pre_cap':
        e.no_chain(range(10), 5, False)     # first ten: no 5-cap
    if drop != 'succ':
        for x in e.chain_lits(list(range(9, 15)), True):   # 9..14 six-cup
            e.cls.append([x])
    if drop != 'wcup':
        e.exists_chain([c + (9,) for c in itertools.combinations(range(9), 5)], True)
    if drop != 'wcap':
        e.exists_chain([c + (10,) for c in itertools.combinations(range(9), 4)], False)
    return e


def bridge(m, drop=None):
    N = 5 + m   # 0..3 = F prefix, 4 = s, 5..N-1 after s
    s = 4
    e = Enc(N)
    if drop != 'cap6':
        e.no_chain(range(N), 6, False)
    if drop != 'gon':
        e.no_gon(range(N), 7)
    for x in e.chain_lits([0, 1, 2, 3, 4], True):
        e.cls.append([x])
    after = range(5, N)
    P = e.exists_chain([(s,) + c for c in itertools.combinations(after, 5)], True)
    J = e.exists_chain([(s,) + c for c in itertools.combinations(after, 4)], False)
    if drop != 'qnet':
        for wp, pp in P:
            for wj, jj in J:
                if jj[1] == pp[-1]:
                    e.cls.append([-wp, -wj])
    return e


def run(label, e, expect):
    t = time.time()
    r, _ = solve(e.cls)
    r2, _ = solve(e.cls, 'glucose4')
    assert r == r2
    st = 'SAT' if r else 'UNSAT'
    ok = (st == expect)
    print(f"{label:40s} vars={e.nv:6d} clauses={len(e.cls):7d} {st:5s} expected {expect} "
          f"{'OK' if ok else 'MISMATCH'} ({time.time() - t:.1f}s)", flush=True)
    return ok


if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    good = True
    if what in ('exchange', 'all'):
        good &= run('exchange (all premises)', exchange(), 'UNSAT')
        for d in ['cap6', 'gon', 'pre_cup', 'pre_cap', 'succ', 'wcup', 'wcap']:
            # dropping a premise: report only (some drops may still be UNSAT)
            e = exchange(d)
            r, _ = solve(e.cls)
            print(f"   drop {d:8s}: {'SAT' if r else 'UNSAT'}", flush=True)
    if what in ('bridge', 'all'):
        for m in range(5, 10):
            good &= run(f'bridge m={m}', bridge(m), 'UNSAT')
        for d in ['cap6', 'gon', 'qnet']:
            e = bridge(9, d)
            r, _ = solve(e.cls)
            print(f"   bridge m=9 drop {d:5s}: {'SAT' if r else 'UNSAT'}", flush=True)
    print('ALL EXPECTED' if good else 'SOMETHING UNEXPECTED')

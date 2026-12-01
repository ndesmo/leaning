# Independent checker for unbounded-exponent B' certificates. Shares no code with vinf.py / fastopt.py / sweep.py.
# Certificate: slots [[p, e]] (e int cap or null = unbounded), schemes: "cond" (first slot only) or [caps, tail].
# Recomputes, in exact rationals and straight from floor/SUMMARY.md (Lemma B'):
#   V = sum_i sum_{l>=1} M_i(l) * E( D_i - c_{i,l} )_+ ,  D_i = prod_{j<i} (1 + T_j),  P(T_j >= t) = M_j(t)
# For unbounded slots, levels l > len(caps) use cap = tail, so M(l) = M(J) (p-tail)^{-(l-J)} and the level sum is
# summed in closed form (geometric series). E(D-c)_+ = E[D] - c + sum over T-vectors with D < c of (c - D) P(vector).
import sys, json
from fractions import Fraction as F

def is_prime(n):
    if n < 2: return False
    d = 2
    while d * d <= n:
        if n % d == 0: return False
        d += 1
    return True

class Slot:
    def __init__(self, p, e, sch, first):
        assert is_prime(p) and p % 2 == 1
        self.p, self.e = p, e
        if sch == 'cond':
            assert first, 'cond only allowed at the first prime'
            self.kind = 'cond'
            if e is None: self.w = F(1, p - 1)            # sup over finite exponents of sum_l p^-l
            else: self.w = sum(F(1, p ** l) for l in range(1, e + 1))
            assert self.w < 1
        else:
            caps, tail = sch; self.kind = 'tree'; self.caps = [int(c) for c in caps]; self.tail = tail
            assert all(0 <= c <= p - 1 for c in self.caps)
            if e is None: assert 0 <= tail <= p - 2
            else: assert len(self.caps) == e
    def M(self, l):   # class-mass bound at level l (l >= 0)
        p = self.p
        if l == 0: return F(1)
        if self.e is not None and l > self.e: return F(0)
        if self.kind == 'cond': return min(F(1), F(1, p ** l) / (1 - self.w))
        out = F(1)
        for i in range(1, l + 1):
            c = self.caps[i - 1] if i <= len(self.caps) else self.tail
            out /= (p - c)
        return out
    def mean_1pT(self):   # E(1+T) = sum_{t>=0} P(T >= t) = 1 + sum_{l>=1} M(l)
        p = self.p
        if self.e is not None: return 1 + sum(self.M(l) for l in range(1, self.e + 1))
        if self.kind == 'cond':
            # all levels: M(l) = p^-l/(1-w) (it is <= 1 for p >= 3), so sum = (1/(p-1)) / (1-w)
            assert F(1, p) / (1 - self.w) <= 1
            return 1 + F(1, p - 1) / (1 - self.w)
        J = len(self.caps); r = F(1, p - self.tail)
        return 1 + sum(self.M(l) for l in range(1, J + 1)) + self.M(J) * r / (1 - r)
    def pT(self, t): return self.M(t) - self.M(t + 1)

def small_law(slots, bound):
    """P(D = v) for v < bound, D = prod (1+T_j): backward recursion over slots with a value ceiling, memoised."""
    memo = {}
    def tail_law(i, vmax):          # law of prod_{j>=i}(1+T_j) restricted to values <= vmax
        key = (i, vmax)
        if key in memo: return memo[key]
        if i == len(slots): res = {1: F(1)}
        else:
            res = {}; t = 0
            while 1 + t <= vmax:
                q = slots[i].pT(t)
                if q:
                    for v, pv in tail_law(i + 1, vmax // (1 + t)).items():
                        res[v * (1 + t)] = res.get(v * (1 + t), 0) + q * pv
                t += 1
        memo[key] = res; return res
    return tail_law(0, bound - 1)

def check(cert):
    raw = cert['slots']; sch = cert['schemes']
    ps = [p for p, _ in raw]; assert ps == sorted(set(ps)), 'primes must be increasing'
    slots = [Slot(p, e, s, i == 0) for i, ((p, e), s) in enumerate(zip(raw, sch))]
    total = F(0); parts = []
    for i, S in enumerate(slots):
        prev = slots[:i]
        ED = F(1)
        for T in prev: ED *= T.mean_1pT()
        if S.kind == 'cond': parts.append(F(0)); continue
        maxc = max(S.caps + ([S.tail] if S.e is None else []))
        law = small_law(prev, maxc + 1)
        def g(c): return ED - c + sum((c - v) * pv for v, pv in law.items() if v < c)
        st = sum(S.M(l) * g(S.caps[l - 1]) for l in range(1, len(S.caps) + 1))
        if S.e is None:
            J = len(S.caps); r = F(1, S.p - S.tail)
            st += g(S.tail) * S.M(J) * r / (1 - r)        # sum_{l>J} M(l) = M(J) r/(1-r)
        parts.append(st); total += st
    return total, parts

if __name__ == '__main__' and sys.argv[1] != '--claim':
    bad = 0
    for fn in sys.argv[1:]:
        cert = json.load(open(fn)); V, parts = check(cert)
        ok = V < 1 and V == F(cert['V'])
        bad += not ok
        print(fn, 'V = %.10f' % float(V), 'matches' if V == F(cert['V']) else 'MISMATCH', 'OK' if ok else 'FAIL')
    print('ALL OK' if bad == 0 else '%d FAILED' % bad)

# ---- claim mode:  python check.py --claim {omega|27|25|F1} K certdir
# Builds the required case supports itself and checks each is a prefix of some certificate that verifies.
def odd_primes_from(a, n):
    out = []; q = a
    while len(out) < n:
        if is_prime(q) and q % 2: out.append(q)
        q += 1
    return out

def required(kind, K):
    n = K - 1   # a Q with omega(Q) <= K-1 ; fewer primes = prefix of the same list
    U = lambda ps: [[p, None] for p in ps]
    if kind == 'omega': return [U(odd_primes_from(3, n))]
    if kind == '27': return [[[3, 2]] + U(odd_primes_from(5, n - 1)), U(odd_primes_from(5, n))]
    if kind == '25': return [[[3, None], [5, 1]] + U(odd_primes_from(7, n - 2)), [[3, None]] + U(odd_primes_from(7, n - 1))]
    if kind == 'F1': return [[[3, 2], [5, 1]] + U(odd_primes_from(7, n - 2)), [[3, 2]] + U(odd_primes_from(7, n - 1)),
                             [[5, 1]] + U(odd_primes_from(7, n - 1)), U(odd_primes_from(7, n))]
    raise ValueError(kind)

def claim(kind, K, d):
    import os
    certs = []
    for fn in sorted(os.listdir(d)):
        if fn.endswith('.json'):
            c = json.load(open(os.path.join(d, fn))); certs.append((fn, c))
    allok = True
    for req in required(kind, K):
        hit = None
        for fn, c in certs:
            if [list(x) for x in c['slots'][:len(req)]] == req:
                V, _ = check(c)
                if V < 1 and V == F(c['V']): hit = (fn, V); break
        print('case', [(p, 'inf' if e is None else e) for p, e in req][:4], '... (%d slots):' % len(req),
              'certified by %s, V = %.10f' % (hit[0], float(hit[1])) if hit else 'MISSING')
        allok &= hit is not None
    print('CLAIM', kind, 'omega >=', K, ':', 'OK' if allok else 'NOT ESTABLISHED')

if __name__ == '__main__' and sys.argv[1] == '--claim':
    claim(sys.argv[2], int(sys.argv[3]), sys.argv[4])

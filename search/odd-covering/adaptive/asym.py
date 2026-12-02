# Asymptotic test of Lemma B: all odd primes 3..P, with exponent caps E_q (None = unbounded).
# Laws of D are truncated at CMAX (values >= CMAX lumped; mean kept exactly), which is exact for
# E(D-c)_+ when c <= CMAX. Floats. Prints the running V; V(P) is a lower bound for the infinite sum.
import sys, math
CMAX = 4000
def primes(N):
    s = bytearray([1])*(N+1); s[0:2] = b'\0\0'
    for i in range(2, int(N**.5)+1):
        if s[i]: s[i*i::i] = bytearray(len(s[i*i::i]))
    return [i for i in range(3, N+1) if s[i]]

class Law:
    def __init__(s, p, mean): s.p, s.mean = p, mean   # p: list P(D=v), v<CMAX
    def Epos(s, a):  # E(D-a)_+ = E D - a + sum_{v<a}(a-v)P(v)
        return s.mean - a + sum((a-v)*s.p[v] for v in range(1, min(int(math.ceil(a)), CMAX)) if v < a)
    def mul(s, t):  # t: (list P(1+T=k), mean)
        q = [0.0]*CMAX; tp, tm = t
        for v in range(1, CMAX):
            if s.p[v] == 0: continue
            for k in range(1, len(tp)):
                if v*k >= CMAX: break
                q[v*k] += s.p[v]*tp[k]
        return Law(q, s.mean*tm)

def Mfun(p, e, sch):  # returns function l -> M(l) (l>=1) and e (None=inf)
    if sch[0] == 'tree':   # caps for the first levels, then sch[2] forever
        caps, cinf = sch[1], sch[2]
        def M(l):
            m = 1.0
            for i in range(1, l+1): m /= p - (caps[i-1] if i <= len(caps) else cinf)
            return m
        return M
    if sch[0] == 'dlly':
        d = sch[1]; return lambda l: min(1.0, p**-l/(1-d))
    if sch[0] == 'cond':
        w = (1-p**-e)/(p-1) if e else 1/(p-1); return lambda l: min(1.0, p**-l/(1-w))

def Tlaw(p, e, sch):
    M = Mfun(p, e, sch); top = e if e else 200
    Ms = [1.0] + [M(l) for l in range(1, top+1)] + [0.0]
    tp = [0.0] + [Ms[k-1] - Ms[k] for k in range(1, top+2)]
    return tp[:CMAX], 1 + sum(Ms[1:-1])

def cost(p, e, sch, law):
    M = Mfun(p, e, sch); top = e if e else 200
    if sch[0] == 'cond': return 0.0
    if sch[0] == 'dlly':
        d = sch[1]; w = (1-p**-e)/(p-1) if e else 1/(p-1)
        return w*law.Epos(d/w)/(1-d)
    caps, cinf = sch[1], sch[2]
    tot = 0.0; cache = {}
    for l in range(1, top+1):
        c = caps[l-1] if l <= len(caps) else cinf
        if c not in cache: cache[c] = law.Epos(c)
        tot += M(l)*cache[c]
        if M(l) < 1e-18: break
    return tot

def run(P, sched, E=lambda q: None, verbose=True):
    law = Law([0.0, 1.0] + [0.0]*(CMAX-2), 1.0); V = 0.0; out = []
    for q in primes(P):
        e = E(q); best = None
        for sch in sched(q, q == 3):
            c = cost(q, e, sch, law)
            best = (c, sch) if best is None or c < best[0] else best
        c, sch = best; V += c
        law = law.mul(Tlaw(q, e, sch)); out.append((q, c, V, sch, law.mean))
        if verbose and (q < 60 or q in (97, 199, 499, 997, 1999)): print('p=%5d stage=%.5f V=%.5f ED=%.2f  %s' % (q, c, V, law.mean, sch), flush=True)
    return V, out

def sched_tree_dlly(q, first):
    if first: return [('cond',), ('tree', (), 1)]
    opts = [('dlly', d/20) for d in range(2, 19)]
    for c in range(0, q):
        opts.append(('tree', (), c))
    if q < 30:
        for c1 in range(q):
            for c in range(q): opts.append(('tree', (c1,), c))
    return opts
def sched_dlly(q, first):
    return [('cond',)] if first else [('dlly', d/20) for d in range(1, 19)]
def sched_tree(q, first):
    if first: return [('tree', (), 1)]
    opts = [('tree', (), c) for c in range(q)]
    if q < 30: opts += [('tree', (c1,), c) for c1 in range(q) for c in range(q)]
    return opts

if __name__ == '__main__':
    P = int(float(sys.argv[1])); which = sys.argv[2] if len(sys.argv) > 2 else 'all'
    for name, s in [('dlly', sched_dlly), ('tree', sched_tree), ('hybrid', sched_tree_dlly)]:
        if which in ('all', name):
            print('==', name, '(stage-greedy choice, unbounded exponents)'); run(P, s)

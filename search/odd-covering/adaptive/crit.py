# V_adapt criterion (Lemma B, own argument, unreviewed; see SUMMARY.md).
# Primes processed in a chosen order; a class is assigned to the last-processed prime of its modulus.
# Per prime p (exponent e) a scheme gives conditional class-mass bounds M(l), l=1..e (M(0)=1), and a
# stage cost as a function of the law of D = prod_{q before p} (1+T_q), P(T_q>=l)=M_q(l):
#   ('tree', caps)  : M(l)=prod_{i<=l} 1/(p-c_i),  cost = sum_l M(l) E(D-c_l)_+
#   ('dlly', delta) : M(l)=p^-l/(1-delta),         cost = E(w D - delta)_+/(1-delta), w=sum_{l<=e} p^-l
#   ('cond',)       : first prime only: M(l)=p^-l/(1-w), cost 0 (condition on missing the pure classes)
# Lemma B: V = sum of stage costs < 1  =>  no covering of Z/L by distinct moduli d>1, d|L.
from fractions import Fraction as Fr
import itertools, sys, math

def Mbounds(p, e, sch, one=1.0):
    if sch[0] == 'tree':
        M = [one]; 
        for c in sch[1]: M.append(M[-1] * one / (p - c))
        return M
    if sch[0] == 'dlly':
        d = sch[1]; return [one] + [min(one, one / (p**l) / (one - d)) for l in range(1, e+1)]
    if sch[0] == 'cond':
        w = sum(one / p**l for l in range(1, e+1)); return [one] + [min(one, one / p**l / (one - w)) for l in range(1, e+1)]

def Tlaw(M):  # law of 1+T with P(T>=l)=M[l]
    e = len(M) - 1
    return {l+1: M[l] - (M[l+1] if l < e else 0) for l in range(e+1)}

def conv(law, tl):
    out = {}
    for v, pv in law.items():
        for t, pt in tl.items():
            out[v*t] = out.get(v*t, 0) + pv*pt
    return out

def Epos(law, a):  # E(D-a)_+
    return sum(pv*(v-a) for v, pv in law.items() if v > a)

def cost(p, e, sch, law, one=1.0):
    M = Mbounds(p, e, sch, one)
    if sch[0] == 'tree':
        return sum(M[l] * Epos(law, sch[1][l-1]) for l in range(1, e+1))
    if sch[0] == 'dlly':
        d = sch[1]; w = sum(one / p**l for l in range(1, e+1))
        return Epos({v*w: pv for v, pv in law.items()}, d) / (one - d)
    if sch[0] == 'cond':
        return 0 * one

def V(fac, schemes, one=1.0, detail=False):
    law = {1: one}; tot = 0 * one; parts = []
    for (p, e), sch in zip(fac, schemes):
        c = cost(p, e, sch, law, one); tot += c; parts.append(c)
        law = conv(law, Tlaw(Mbounds(p, e, sch, one)))
    return (tot, parts) if detail else tot

def options(p, e, first, dgrid=(0.1,0.2,0.3,0.4,0.5,0.6,0.7,0.8)):
    opts = [('tree', cs) for cs in itertools.product(range(p), repeat=e)] if p**e <= 400 else \
           [('tree', (c,)*e) for c in range(p)] + [('tree', (c,)+(0,)*(e-1)) for c in range(p)]
    opts += [('dlly', d) for d in dgrid]
    if first: opts.append(('cond',))
    return opts

def optimise(fac, rounds=6, allow=('tree','dlly','cond')):
    opts = [[o for o in options(p, e, i == 0) if o[0] in allow] for i, (p, e) in enumerate(fac)]
    sch = [('tree', (1,)*e) if i == 0 else ('tree', (1,)*e) for i, (p, e) in enumerate(fac)]
    sch = [o if o in opts[i] else opts[i][0] for i, o in enumerate(sch)]
    best = V(fac, sch)
    for _ in range(rounds):
        improved = False
        for i in range(len(fac)):
            for o in opts[i]:
                s2 = sch[:i] + [o] + sch[i+1:]; v = V(fac, s2)
                if v < best - 1e-15: best, sch, improved = v, s2, True
        if not improved: break
    return best, sch

def lemmaA(fac):  # Lemma A = tree caps (1^k,0^(e-k)) at every prime, any order
    best = (9e9, None)
    for ks in itertools.product(*[range(e+1) for p, e in fac]):
        s = [('tree', (1,)*k + (0,)*(e-k)) for (p, e), k in zip(fac, ks)]
        best = min(best, (V(fac, s), ks))
    return best

def exact(fac, sch):
    s2 = [(t[0], Fr(t[1]).limit_denominator(1000)) if t[0] == 'dlly' else t for t in sch]
    return V(fac, s2, one=Fr(1))

if __name__ == '__main__':
    fac = [tuple(map(int, x.split('^'))) if '^' in x else (int(x), 1) for x in sys.argv[1:]]
    L = math.prod(p**e for p, e in fac)
    va, ks = lemmaA(fac)
    print('L =', L, fac); print('Lemma A V = %.6f  k=%s' % (va, ks))
    for allow in [('tree',), ('dlly','cond'), ('tree','dlly','cond')]:
        b, s = optimise(fac, allow=allow)
        ex = exact(fac, s); tot, parts = V(fac, s, detail=True)
        print('%-22s V = %.6f exact=%s ~ %.9f' % ('+'.join(allow), b, ex if ex.denominator < 10**12 else '', float(ex)))
        print('   schemes:', s); print('   stage costs:', ['%.4f' % x for x in parts])

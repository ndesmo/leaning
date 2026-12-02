# Lemma B' with UNBOUNDED exponents on a finite prime support (search side).
# A support is a list of slots (p, e) with e = an int (exponent cap) or None (unbounded).
# Scheme per slot: 'cond' (first slot only) or (caps, tail): caps c_1..c_J, then c_l = tail for l > J
# (unbounded) ; for capped e, caps has length e and tail is ignored.
# V_inf = sum_p [ sum_{l<=J} M(l) g(c_l) + g(tail) * M(J)/(p - tail - 1) ],  g(c) = E(D_{<p} - c)_+
# with E(D - c)_+ = E D - c + sum_{v<c} (c - v) P(D = v): only the law of D below max cap and E D needed.
import sys, json, os
from fractions import Fraction as Fr

def primes_upto(n):
    s = [True] * (n + 1); s[0] = s[1] = False
    for i in range(2, int(n ** .5) + 1):
        if s[i]:
            for j in range(i * i, n + 1, i): s[j] = False
    return [i for i in range(3, n + 1) if s[i]]

def Mlist(p, e, sch, one):
    """returns (M[0..J], tail_ratio r or None, tailsum = sum_{l>J} M(l))."""
    if sch == 'cond':
        if e is None:
            w = one / (p - 1)
            J = 30; M = [one] + [min(one, one / p ** l / (one - w)) for l in range(1, J + 1)]
            r = one / p; return M, r, M[J] * r / (1 - r)
        w = sum(one / p ** l for l in range(1, e + 1))
        return [one] + [min(one, one / p ** l / (one - w)) for l in range(1, e + 1)], None, 0 * one
    caps, tail = sch
    M = [one]
    for c in caps: M.append(M[-1] * one / (p - c))
    if e is None:
        assert p - tail >= 2
        return M, one / (p - tail), M[-1] * one / (p - tail - 1)
    assert len(caps) == e
    return M, None, 0 * one

def stage(p, e, sch, law, mean, C, one):
    """cost of stage p, and new (law below C, mean) of D."""
    M, r, ts = Mlist(p, e, sch, one)
    def g(c):
        return mean - c + sum((c - v) * pv for v, pv in law.items() if v < c)
    cost = 0 * one
    if sch != 'cond':
        caps, tail = sch
        for l, c in enumerate(caps, 1): cost += M[l] * g(c)
        if e is None: cost += g(tail) * ts
    # law of 1+T below C
    J = len(M) - 1
    def Mx(j):
        if j <= J: return M[j]
        if r is None: return 0 * one
        return M[J] * r ** (j - J)
    tl = {}
    for b in range(1, C):
        pb = Mx(b - 1) - Mx(b)
        if pb: tl[b] = pb
    nl = {}
    for v, pv in law.items():
        for b in range(1, (C - 1) // v + 1):
            pb = tl.get(b)
            if pb: nl[v * b] = nl.get(v * b, 0) + pv * pb
    mT = 1 + sum(M[1:]) + ts
    return cost, nl, mean * mT

def V(slots, schs, one=1.0):
    C = max(p for p, _ in slots)
    law = {1: one}; mean = one; tot = 0 * one; parts = []
    for (p, e), s in zip(slots, schs):
        c, law, mean = stage(p, e, s, law, mean, C, one); tot += c; parts.append(c)
    return tot, parts

J0 = 6
def init_sch(p, e, i):
    if i == 0: return 'cond'
    n = J0 if e is None else e
    return (tuple([min(p - 2, max(0, p // 2))] * n), min(p - 2, p // 2))

def opt(slots, rounds=20, verbose=False):
    k = len(slots); sch = [init_sch(p, e, i) for i, (p, e) in enumerate(slots)]
    best = V(slots, sch)[0]
    for rd in range(rounds):
        imp = False
        for i, (p, e) in enumerate(slots):
            cands = []
            if i == 0:
                n = J0 if e is None else e
                for c in range(0, p - 1): cands.append((tuple([c] * n), c))
                cands.append('cond')
            if sch[i] != 'cond':
                caps, tail = sch[i]
                for l in range(len(caps)):
                    for c in range(max(0, caps[l] - 3), min(p - 1, caps[l] + 4)):
                        cands.append((caps[:l] + (c,) + caps[l + 1:], tail))
                if e is None:
                    for c in range(max(0, tail - 3), min(p - 1, tail + 4)): cands.append((caps, c))
                    for c in range(0, p - 1): cands.append((caps, c))
            for o in cands:
                if o == sch[i]: continue
                s2 = sch[:i] + [o] + sch[i + 1:]
                v = V(slots, s2)[0]
                if v < best - 1e-14: best, sch, imp = v, s2, True
        if verbose: print('  round', rd, best, flush=True)
        if not imp: break
    return best, sch

def certify(slots, sch):
    ex, parts = V(slots, sch, one=Fr(1))
    return ex, parts

def parse_support(spec, P):
    # spec like "k=8" -> first 8 odd primes unbounded ; or "3:2,5:1,7,11" ; or "F1:k" / "skip:..."
    slots = []
    for tok in spec.split(','):
        if ':' in tok: p, e = tok.split(':'); slots.append((int(p), int(e)))
        else: slots.append((int(tok), None))
    return slots

if __name__ == '__main__':
    P = primes_upto(2000)
    spec = sys.argv[1]
    if spec.startswith('k='):
        k = int(spec[2:]); slots = [(p, None) for p in P[:k]]
    elif spec.startswith('F1k='):
        k = int(spec[4:]); slots = [(3, 2), (5, 1)] + [(p, None) for p in P[2:k]]
    else:
        slots = parse_support(spec, P)
    b, s = opt(slots, verbose='-v' in sys.argv)
    ex, parts = certify(slots, s)
    print('support', [(p, e if e is not None else 'inf') for p, e in slots])
    print('V_inf float %.10f  exact<1: %s' % (float(ex), ex < 1))
    print('stage parts', ['%.4f' % float(x) for x in parts])
    if ex < 1 and '-w' in sys.argv:
        name = sys.argv[sys.argv.index('-w') + 1]
        json.dump({'slots': [[p, e] for p, e in slots],
                   'schemes': [x if x == 'cond' else [list(x[0]), x[1]] for x in s],
                   'V': str(ex)}, open(name, 'w'), indent=1)
        print('wrote', name)

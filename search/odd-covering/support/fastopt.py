# prefix-cached coordinate descent for vinf schemes (floats); final value recomputed exactly by vinf.certify.
import sys, json, time
import vinf
from vinf import stage, primes_upto
from fractions import Fraction as Fr

def run(slots, J=8, rounds=40, init=None, log=False):
    best = float('inf')
    C = max(p for p, _ in slots); k = len(slots)
    sch = list(init) if init else []
    states = [({1: 1.0}, 1.0)]; costs = []
    def rebuild(fr):
        del states[fr + 1:]; del costs[fr:]
        for j in range(fr, k):
            law, mean = states[j]; c, nl, nm = stage(slots[j][0], slots[j][1], sch[j], law, mean, C, 1.0)
            costs.append(c); states.append((nl, nm))
    for i in range(len(sch)):
        law, mean = states[i]; c, nl, nm = stage(slots[i][0], slots[i][1], sch[i], law, mean, C, 1.0); costs.append(c); states.append((nl, nm))
    for i in range(len(sch), k):
        p, e = slots[i]; law, mean = states[i]
        if i == 0: s = 'cond'
        else:
            n = J if e is None else e; bestc = None
            for c in range(0, p - 1):
                o = (tuple([c] * n), c); v = stage(p, e, o, law, mean, C, 1.0)[0]
                if bestc is None or v < bestc[0]: bestc = (v, o)
            s = bestc[1]
        sch.append(s); c, nl, nm = stage(p, e, s, law, mean, C, 1.0); costs.append(c); states.append((nl, nm))
    best = sum(costs)
    def tail_eval(i, o):
        tot = sum(costs[:i]); law, mean = states[i]
        for j in range(i, k):
            c, law, mean = stage(slots[j][0], slots[j][1], o if j == i else sch[j], law, mean, C, 1.0); tot += c
        return tot
    for rd in range(rounds):
        imp = False
        for i in range(k):
            p, e = slots[i]; cands = []
            if i == 0:
                n = J if e is None else e
                cands = [(tuple([c] * n), c) for c in range(0, p - 1)] + ['cond']
            if sch[i] != 'cond':
                caps, tail = sch[i]
                for l in range(len(caps)):
                    for c in range(max(0, caps[l] - 3), min(p - 1, caps[l] + 4)):
                        cands.append((caps[:l] + (c,) + caps[l + 1:], tail))
                if e is None:
                    for c in range(max(0, tail - 3), min(p - 1, tail + 4)): cands.append((caps, c))
                # uniform shift of all caps
                for d in (-2, -1, 1, 2):
                    nc = tuple(min(p - 2, max(0, c + d)) for c in caps)
                    cands.append((nc, min(p - 2, max(0, tail + d)) if e is None else tail))
            for o in cands:
                if o == sch[i]: continue
                v = tail_eval(i, o)
                if v < best - 1e-14:
                    best = v; sch[i] = o; imp = True; rebuild(i)
        if log: print('  round', rd, best, flush=True)
        if not imp: break
    return best, sch

def slots_of(spec, P):
    if spec.startswith('k='): return [(p, None) for p in P[:int(spec[2:])]]
    if spec.startswith('F1k='):
        k = int(spec[4:]); return [(3, 2), (5, 1)] + [(p, None) for p in P[2:k]]
    for tag, head, start in (('T27', [(3, 2)], 5), ('N3', [], 5), ('T25', [(3, None), (5, 1)], 7), ('N5', [(3, None)], 7)):
        if spec.startswith(tag + 'k='):
            k = int(spec[len(tag) + 2:]); rest = [(p, None) for p in P if p >= start]
            return head + rest[:k - len(head)]
    if spec[0] in 'BCD' and spec[1:3] == 'k=':
        k = int(spec[3:]); rest = [(p, None) for p in P if p >= 7]
        if spec[0] == 'B': return [(3, 2)] + rest[:k - 1]
        if spec[0] == 'C': return [(5, 1)] + rest[:k - 1]
        return rest[:k]
    return vinf.parse_support(spec, P)

if __name__ == '__main__':
    P = primes_upto(3000); spec = sys.argv[1]; slots = slots_of(spec, P)
    t = time.time(); b, s = run(slots, log='-v' in sys.argv)
    ex, parts = vinf.certify(slots, s)
    print(spec, 'p_max', slots[-1][0], 'V_inf %.10f' % float(ex), 'cert' if ex < 1 else 'FAIL', '%.1fs' % (time.time() - t), flush=True)
    if ex < 1 and '-w' in sys.argv:
        name = sys.argv[sys.argv.index('-w') + 1]
        json.dump({'slots': [[p, e] for p, e in slots],
                   'schemes': [x if x == 'cond' else [list(x[0]), x[1]] for x in s],
                   'V': str(ex)}, open(name, 'w'), indent=1)
        print('wrote', name)

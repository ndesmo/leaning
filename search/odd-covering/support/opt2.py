# heavier optimiser: coordinate descent + random restarts/perturbations around best (floats).
import sys, random, json
import vinf, fastopt
from vinf import V, primes_upto
def run(slots, iters=300, seed=1, J=8):
    random.seed(seed)
    best, sch = fastopt.run(slots)
    for it in range(iters):
        s2 = list(sch)
        for _ in range(random.randint(1, 4)):
            i = random.randrange(1, len(slots)); p, e = slots[i]
            caps, tail = s2[i]; caps = list(caps)
            if e is None and random.random() < 0.3: tail = max(0, min(p - 2, tail + random.choice([-2, -1, 1, 2])))
            else:
                l = random.randrange(len(caps)); caps[l] = max(0, min(p - 2, caps[l] + random.choice([-3, -2, -1, 1, 2, 3])))
            s2[i] = (tuple(caps), tail)
        # local descent from s2
        v = V(slots, s2)[0]
        improved = True
        while improved:
            improved = False
            for i in range(1, len(slots)):
                p, e = slots[i]; caps, tail = s2[i]
                opts = [(caps[:l] + (c,) + caps[l+1:], tail) for l in range(len(caps)) for c in (caps[l]-1, caps[l]+1) if 0 <= c <= p - 2]
                if e is None: opts += [(caps, c) for c in (tail - 1, tail + 1) if 0 <= c <= p - 2]
                for o in opts:
                    s3 = s2[:i] + [o] + s2[i+1:]; v3 = V(slots, s3)[0]
                    if v3 < v - 1e-14: v, s2, improved = v3, s3, True
        if v < best - 1e-14: best, sch = v, s2; print(' it', it, best, flush=True)
        elif random.random() < 0.0: pass
    return best, sch
if __name__ == '__main__':
    P = primes_upto(2000); spec = sys.argv[1]; slots = fastopt.slots_of(spec, P)
    b, s = run(slots, int(sys.argv[2]) if len(sys.argv) > 2 else 300)
    print('best', b); print(s)

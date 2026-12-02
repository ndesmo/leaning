# Build the actual fiberwise adaptive measure on Z/L for a given choice of classes a_d (all d|L, d>1),
# compute the covered mass, and hill-climb the a_d adversarially. Evidence for Lemma B, not a proof.
#   mode 'capped' : the Lemma B measure (zero <= c_{p,l} active children per node; no padding)
#   mode 'greedy' : zero ALL active children of a node when fewer than p are active (no worst-case bound)
#   mode 'lemmaA' : Lemma A product measure (zero pure class a_{q^j}, j<=k_q)
import numpy as np, itertools, random, sys, math
from crit import V, optimise, lemmaA

def divisors(fac):
    return [math.prod(p**v for (p, _), v in zip(fac, vs)) for vs in itertools.product(*[range(e+1) for p, e in fac])]

def tree(p, e, active, caps, mode):
    # active[l] = set of residues mod p^l (l=1..e) to avoid; returns mass vector over Z/p^e (index r mod p^e)
    mass = {0: 1.0}
    for l in range(1, e+1):
        new = {}; pl = p**(l-1)
        for v, m in mass.items():
            ch = [v + pl*t for t in range(p)]
            act = [c for c in ch if c in active[l]]
            if mode == 'capped': z = act[:caps[l-1]]
            elif mode == 'greedy': z = act if len(act) < p else []
            else: z = act[:caps[l-1]]
            rest = [c for c in ch if c not in z]
            for c in rest: new[c] = new.get(c, 0.0) + m/len(rest)
        mass = new
    out = np.zeros(p**e)
    for r, m in mass.items(): out[r] = m
    return out

def measure(fac, a, caps, mode):
    L = math.prod(p**e for p, e in fac); n = np.arange(L)
    coords = [n % (p**e) for p, e in fac]; mu = np.ones(L)
    for i, (p, e) in enumerate(fac):
        prior = fac[:i]; Lp = math.prod(q**f for q, f in prior)
        mods = divisors(prior)
        pre = n % Lp if Lp > 1 else np.zeros(L, dtype=int)
        cache = {}
        nu = np.zeros(L)
        for x in range(Lp):
            if mode == 'lemmaA':
                active = {l: ({a[p**l] % p**l} if l <= caps[i][0] else set()) for l in range(1, e+1)}
                cs = (1,)*e
            else:
                active = {l: {a[m*p**l] % p**l for m in mods if x % m == a[m*p**l] % m} for l in range(1, e+1)}
                cs = caps[i]
            cache[x] = tree(p, e, active, cs, mode)
        tab = np.stack([cache[x] for x in range(Lp)])
        mu *= tab[pre, coords[i]]
    return mu

def covered(fac, a, mu):
    L = len(mu); n = np.arange(L); cov = np.zeros(L, dtype=bool)
    for d, r in a.items(): cov |= (n % d == r)
    return mu[cov].sum(), int((~cov).sum())

def climb(fac, caps, mode, iters, seed):
    rng = random.Random(seed); ds = [d for d in divisors(fac) if d > 1]
    a = {d: rng.randrange(d) for d in ds}
    best, unc = covered(fac, a, measure(fac, a, caps, mode))
    for _ in range(iters):
        d = rng.choice(ds); old = a[d]; a[d] = rng.randrange(d)
        v, u = covered(fac, a, measure(fac, a, caps, mode))
        if v >= best: best = v
        else: a[d] = old
    return best

if __name__ == '__main__':
    fac = [tuple(map(int, x.split('^'))) if '^' in x else (int(x), 1) for x in sys.argv[1:-1]]
    iters = int(sys.argv[-1])
    va, ks = lemmaA(fac)
    vt, sch = optimise(fac, allow=('tree',))
    caps = [s[1] for s in sch]
    print(fac, 'Lemma A V=%.4f k=%s ; tree V_adapt=%.4f caps=%s' % (va, ks, vt, caps), flush=True)
    for mode, cp, bound in [('lemmaA', [(k,) for k in ks], va), ('capped', caps, vt), ('greedy', caps, None)]:
        worst = max(climb(fac, cp, mode, iters, s) for s in range(4))
        print('  %-7s adversarial max covered mass = %.4f   (bound %s)' % (mode, worst, '%.4f' % bound if bound else '-'), flush=True)

"""Candidate sharper step: replace the Thm 2.6 comparison on the 3-coordinate by a FIBRE argument.
[own argument, unreviewed; float, diagnostic]

Fibre lemma. If the classes cover Z/L (L = 3^h N, 3 not dividing N), then for every x3 in Z/3^h
not covered by the pure 3-power classes, the classes whose 3-adic condition contains x3, reduced
to their 3-free modulus d' | N, cover Z/N. That reduced system has moduli d' > 1 with multiplicity
k_x3(d') = #{a : class 3^a d' applies at x3} <= h + 1. DLLY's distortion with weights
k(m p^e) p^-e (Thm 2.6 allows any weights b_j >= 0; only (12) used distinctness) gives
  G_x3 = sum_p c_p E (sum_{m | R} sum_e k(m p^e) p^-e - delta_p)_+   (R over primes of N before p)
and a covering needs G_x3 >= 1 for EVERY admissible x3. So the certificate value is
  G(A) = min_x3 G_x3(A)  versus the scalar B(L).
Nesting the classes on one 3-adic chain makes the other fibres light, so the adversary must spread.
usage: python fibre_game.py L core_primes(e.g. 3 or 3,5) [sa_json ...]   (prints G for given configurations, then searches
the 3-adic configuration space for max_A G(A))"""
import sys, json, itertools, numpy as np
from sympy import factorint
from ledger import vexp, DEFAULT_DELTA, Tlaw


class Fibre:
    def __init__(self, L, delta=None, core=(3,)):
        self.delta = dict(DEFAULT_DELTA, **(delta or {}))
        fac = dict(factorint(L)); self.h = fac[3]; self.core = core
        self.C = int(np.prod([q ** fac[q] for q in core]))
        self.N = L // self.C
        nf = sorted(factorint(self.N).items()); self.P = [p for p, _ in nf]; self.H = dict(nf)
        self.dprime = sorted(d for d in range(1, self.N + 1) if self.N % d == 0)
        self.mods = sorted(d for d in range(2, L + 1) if L % d == 0)
        # stage computation tables: for stage p, the T-law over earlier primes of N
        self.stages = []
        for i, p in enumerate(self.P):
            prev = self.P[:i]
            laws = [Tlaw(1 / (1 - self.delta[q]), q, self.H[q]) for q in prev]
            outcomes = []
            for ts in itertools.product(*[range(self.H[q] + 1) for q in prev]):
                pt = float(np.prod([laws[n][t] for n, t in enumerate(ts)])) if prev else 1.0
                R = int(np.prod([q ** t for q, t in zip(prev, ts)])) if prev else 1
                outcomes.append((pt, R))
            terms = [d for d in self.dprime if d % p == 0 and max(q for q in self.P if d % q == 0) == p]
            self.stages.append((p, outcomes, terms))

    def G_of_profile(self, k):
        tot = 0.0
        for p, outcomes, terms in self.stages:
            dl = self.delta[p]; c = 1 / (1 - dl)
            for pt, R in outcomes:
                s = sum(k.get(d, 0) * float(p) ** -vexp(d, p) for d in terms if R % (d // p ** vexp(d, p)) == 0)
                tot += pt * c * max(0.0, s - dl)
        return tot

    def profiles(self, res3):
        """res3: dict d -> residue mod 3^{v3(d)} for every modulus d of L (d with v3=0 ignored)."""
        n3 = self.C
        cpart = lambda d: int(np.gcd(d, self.C))
        cov3 = np.zeros(n3, bool)
        for d in self.mods:
            if cpart(d) == d: cov3 |= (np.arange(n3) % d) == (res3[d] % d)
        out = {}
        for x in range(n3):
            if cov3[x]: continue
            k = {}
            for d in self.mods:
                m = cpart(d); dp = d // m
                if dp == 1: continue
                if m == 1 or x % m == res3[d] % m: k[dp] = k.get(dp, 0) + 1
            out[x] = k
        return out

    def G(self, res3):
        vals = {x: self.G_of_profile(k) for x, k in self.profiles(res3).items()}
        return min(vals.values()), vals


def search(F, iters, seed):
    rng = np.random.default_rng(seed)
    ds = [d for d in F.mods if np.gcd(d, F.C) > 1]
    res3 = {d: int(rng.integers(np.gcd(d, F.C))) for d in ds}
    g, _ = F.G(res3); best = (g, dict(res3))
    for it in range(iters):
        d = ds[int(rng.integers(len(ds)))]; old = res3[d]
        res3[d] = int(rng.integers(np.gcd(d, F.C)))
        g2, _ = F.G(res3)
        T = 0.01 * (1 - it / iters) + 1e-6
        if g2 >= g or rng.random() < np.exp((g2 - g) / T):
            g = g2
            if g > best[0]: best = (g, dict(res3))
        else:
            res3[d] = old
    return best


if __name__ == "__main__":
    L = int(sys.argv[1]); core = tuple(int(c) for c in sys.argv[2].split(',')); F = Fibre(L, core=core)
    for fn in sys.argv[3:]:
        J = json.load(open(fn)); res = dict(zip(J['mods'], J['results'][0][1]))
        g, vals = F.G({d: res[d] % int(np.gcd(d, F.C)) for d in F.mods if np.gcd(d, F.C) > 1})
        print(f"{fn}: G = min fibre = {g:.4f}; fibres {', '.join(f'{x}:{v:.3f}' for x, v in vals.items())}")
    best = max((search(F, 3000, s) for s in range(4)), key=lambda z: z[0])
    print(f"max over 3-adic configurations of min-fibre G: {best[0]:.4f}")
    json.dump({"L": L, "G": best[0], "res3": {str(k): v for k, v in best[1].items()}}, open(f"bulk/fibre_game_{L}_core{'x'.join(map(str, core))}.json", "w"))

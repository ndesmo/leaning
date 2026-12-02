"""Adversaries for the stage sum itself: local search over residues maximising
  obj = true stage sum T(A) - lam * (uniform uncovered fraction of A)
on Z/L (lam = 0: the sup of T over all adversaries, the quantity B(L) must dominate;
lam > 0: trade T against coverage). Float, diagnostic. [numerical]
usage: python maxtrue.py L lam iters seed [start_json]"""
import sys, json, numpy as np
from sympy import factorint
from ledger import vexp, DEFAULT_DELTA


class Fast:
    def __init__(self, L, delta=None):
        self.L = L; self.delta = dict(DEFAULT_DELTA, **(delta or {}))
        fac = sorted(factorint(L).items()); self.P = [p for p, _ in fac]; self.H = dict(fac)
        self.dims = tuple(p ** self.H[p] for p in self.P)
        self.grid = np.indices(self.dims)
        self.mods = sorted(d for d in range(2, L + 1) if L % d == 0)
        self.stage = {d: max(p for p in self.P if d % p == 0) for d in self.mods}

    def mask(self, d, r):
        m = np.ones(self.dims, bool)
        for ax, p in enumerate(self.P):
            e = vexp(d, p)
            if e: m &= (self.grid[ax] % p ** e) == (r % p ** e)
        return m

    def eval(self, res):
        P, dims = self.P, self.dims
        R = dict(zip(self.mods, res))
        M = {d: self.mask(d, R[d]) for d in self.mods}
        cov = np.zeros(dims, bool)
        for m in M.values(): cov |= m
        n3 = dims[0]
        cov3 = np.zeros(n3, bool)
        for d in self.mods:
            if self.stage[d] == 3: cov3 |= (np.arange(n3) % d) == (R[d] % d)
        mu = (~cov3).astype(float); mu /= mu.sum()
        T = 0.0
        for k in range(1, len(P)):
            p = P[k]; dl = self.delta[p]; c = 1 / (1 - dl)
            B = np.zeros(dims, bool)
            for d in self.mods:
                if self.stage[d] == p: B |= M[d]
            Bp = B[(Ellipsis,) + (0,) * (len(P) - k - 1)] if k + 1 < len(P) else B
            alpha = Bp.mean(axis=k)
            T += float(c * (mu * np.clip(alpha - dl, 0, None)).sum())
            base = mu[..., None] / dims[k]
            with np.errstate(divide="ignore", invalid="ignore"):
                inB = np.where(alpha > dl, (alpha - dl) / (alpha * (1 - dl)), 0.0)
                outB = np.minimum(1 / (1 - alpha), c)
            mu = np.where(Bp, inB[..., None], outB[..., None]) * base
        return T, 1 - cov.mean()


if __name__ == "__main__":
    L = int(sys.argv[1]); lam = float(sys.argv[2]); iters = int(sys.argv[3]); seed = int(sys.argv[4])
    f = Fast(L); rng = np.random.default_rng(seed)
    if len(sys.argv) > 5:
        res = list(json.load(open(sys.argv[5]))['results'][0][1])
    else:
        res = [int(rng.integers(d)) for d in f.mods]
    T, u = f.eval(res); obj = T - lam * u
    best = (obj, T, u, list(res))
    temp0 = 0.02
    for it in range(iters):
        k = int(rng.integers(len(f.mods))); d = f.mods[k]
        old = res[k]; res[k] = int(rng.integers(d))
        T2, u2 = f.eval(res); o2 = T2 - lam * u2
        tmp = temp0 * (1 - it / iters) + 1e-6
        if o2 >= obj or rng.random() < np.exp((o2 - obj) / tmp):
            obj, T, u = o2, T2, u2
            if obj > best[0]: best = (obj, T, u, list(res))
        else:
            res[k] = old
        if it % 2000 == 0: print(it, f"obj {obj:.4f} T {T:.4f} unc {u:.4f} best T {best[1]:.4f} unc {best[2]:.4f}", flush=True)
    print(f"BEST lam={lam} T={best[1]:.5f} uncovered={best[2]:.5f}")
    json.dump({"L": L, "lam": lam, "mods": f.mods, "results": [[best[2], best[3]]], "T": best[1]},
              open(f"bulk/maxtrue_{L}_lam{lam}_s{seed}.json", "w"))

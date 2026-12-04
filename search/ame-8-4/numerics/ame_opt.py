"""Non-stabilizer numerical search for AME(n,d) states.
Objective: f = sum_A ||M_A M_A^dag - I/D_A||_F^2 on normalized psi, over cuts of size k=n//2
(for even n only cuts containing party 0 -- complements are equivalent).
Optimizers: lbfgs (scipy, real/imag parts) and polar (alternating polar projections).
Usage: python ame_opt.py n d nstarts [method] [maxiter] [workers] [seed0]
"""
import os, sys, time, itertools, json
for v in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(v, "1")
import numpy as np
from scipy.optimize import minimize


def cuts(n):
    k = n // 2
    out = []
    for A in itertools.combinations(range(n), k):
        if n % 2 == 0 and 0 not in A:
            continue
        out.append(A)
    return out


class Problem:
    def __init__(self, n, d):
        self.n, self.d = n, d
        self.k = n // 2
        self.cuts = cuts(n)
        self.DA = d ** self.k
        self.perms = []
        self.invs = []
        for A in self.cuts:
            rest = [i for i in range(n) if i not in A]
            p = list(A) + rest
            self.perms.append(p)
            self.invs.append(list(np.argsort(p)))
        self.shape = [d] * n

    def mat(self, psi, i):
        return np.transpose(psi.reshape(self.shape), self.perms[i]).reshape(self.DA, -1)

    def unmat(self, M, i):
        return np.transpose(M.reshape(self.shape_perm(i)), self.invs[i]).reshape(-1)

    def shape_perm(self, i):
        return [self.d] * self.n

    def fg(self, x):
        """x real vector (re,im); returns f, grad (real). Normalization built in."""
        N = len(x) // 2
        psi = x[:N] + 1j * x[N:]
        nrm = np.vdot(psi, psi).real
        F = 0.0
        g = np.zeros(N, dtype=complex)
        for i in range(len(self.cuts)):
            M = self.mat(psi, i)
            G = M @ M.conj().T
            F += np.vdot(G, G).real
            g += self.unmat(G @ M, i)
        # f = F/nrm^2 - ncuts/DA
        f = F / nrm ** 2 - len(self.cuts) / self.DA
        gc = 2 * g / nrm ** 2 - 2 * (F / nrm ** 3) * psi  # d f / d conj(psi) *? (up to factor)
        # real gradient = 2*gc (d/dRe + i d/dIm) ; gc is df/dconj(psi) so grad = 2*gc
        gr = 2 * gc
        return f, np.concatenate([gr.real, gr.imag])

    def residual(self, psi):
        psi = psi / np.linalg.norm(psi)
        res = []
        for i in range(len(self.cuts)):
            M = self.mat(psi, i)
            G = M @ M.conj().T - np.eye(self.DA) / self.DA
            res.append(np.vdot(G, G).real)
        return np.array(res)


def run_lbfgs(P, seed, maxiter):
    rng = np.random.default_rng(seed)
    N = P.d ** P.n
    x0 = rng.standard_normal(2 * N)
    x0 /= np.linalg.norm(x0)
    r = minimize(P.fg, x0, jac=True, method="L-BFGS-B",
                 options=dict(maxiter=maxiter, maxfun=int(maxiter * 1.3), maxcor=20, ftol=1e-30, gtol=1e-14))
    x = r.x
    psi = x[:N] + 1j * x[N:]
    psi /= np.linalg.norm(psi)
    return psi, r.nit


def run_polar(P, seed, maxiter):
    rng = np.random.default_rng(seed)
    N = P.d ** P.n
    psi = rng.standard_normal(N) + 1j * rng.standard_normal(N)
    psi /= np.linalg.norm(psi)
    ncut = len(P.cuts)
    for it in range(maxiter):
        acc = np.zeros(N, dtype=complex)
        for i in range(ncut):
            M = P.mat(psi, i)
            U, s, Vh = np.linalg.svd(M, full_matrices=False)
            acc += P.unmat(U @ Vh, i)
        psi = acc / np.linalg.norm(acc)
        if it % 50 == 49:
            if P.residual(psi).sum() < 1e-24:
                break
    return psi, it + 1


def worker(args):
    n, d, seed, method, maxiter, outdir = args
    P = Problem(n, d)
    t = time.time()
    psi, nit = (run_lbfgs if method == "lbfgs" else run_polar)(P, seed, maxiter)
    res = P.residual(psi)
    tot = float(res.sum())
    if tot < 1e-12:
        np.save(os.path.join(outdir, f"psi_n{n}_d{d}_s{seed}_{method}.npy"), psi)
    return dict(n=n, d=d, seed=seed, method=method, total=tot, ncut=len(res),
                sat8=int((res < 1e-8).sum()), sat12=int((res < 1e-12).sum()),
                maxcut=float(res.max()), nit=int(nit), sec=time.time() - t)


if __name__ == "__main__":
    import multiprocessing as mp
    n, d, ns = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    method = sys.argv[4] if len(sys.argv) > 4 else "lbfgs"
    maxiter = int(sys.argv[5]) if len(sys.argv) > 5 else 2000
    workers = int(sys.argv[6]) if len(sys.argv) > 6 else 20
    seed0 = int(sys.argv[7]) if len(sys.argv) > 7 else 0
    outdir = r"C:\w\explorer\search\ame-8-4\bulk"
    jobs = [(n, d, seed0 + s, method, maxiter, outdir) for s in range(ns)]
    t0 = time.time()
    with mp.Pool(min(workers, ns)) as pool:
        out = []
        for r in pool.imap_unordered(worker, jobs):
            out.append(r)
            print(json.dumps(r), flush=True)
    tots = np.array([r["total"] for r in out])
    print(f"SUMMARY n={n} d={d} {method} starts={ns} maxiter={maxiter} "
          f"frac<1e-10={np.mean(tots<1e-10):.2f} min={tots.min():.3e} med={np.median(tots):.3e} "
          f"mean_sec={np.mean([r['sec'] for r in out]):.1f} wall={time.time()-t0:.0f}s", flush=True)

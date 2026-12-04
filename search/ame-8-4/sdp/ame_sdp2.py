"""Strengthened symmetry-reduced SDP for pure ((n,1,delta)) codes / AME states (extends ame_sdp.py).

Additions over ame_sdp.py ('full' mode = Eq. (68) + purity symmetry + global projector + forced enumerator):

 comp  : Schrijver-type complement matrix (Munne-Nemec-Huber arXiv:2408.10323, Prop. 17/18, Eqs. (111),(121)).
         For a pure state (K=1) with real moment matrix Gamma_ab = Re(<E_a><E_b><E_a E_b>):
             L_ab = (<E_b E_a> - <E_a><E_b>) <E_a E_b>   is PSD (Schur product of covariance and moment matrix),
         so Re L = S - Gamma >= 0 with S_ab = |<E_a E_b>|^2 = Gamma_{(a+b),0}.  After averaging over the
         symmetry group, S-bar lies in the Bose-Mesner subalgebra: the coefficient of orbital m is
         x_{diag(w)} with w = weight of a+b (per site: types 0x, x0, xy are nonzero), INCLUDING anticommuting
         orbitals (where Gamma = 0 but S != 0).  This is (up to the positive factor 2^n/K) Eq. (121).
 marg  : marginal-projector constraints.  For a set S of s sites, if rho_S^2 = rho_S / r_s then for every a
         supported in S:  sum_{b supp in S} Gamma_ab = (d^s/r_s) Gamma_aa   (d = local dim).
         For an AME(n,d) (pure, delta = floor(n/2)+1), r_s = d^{n-s} for s >= n/2 (flat spectrum).
         Averaged over a of weight w and S of size s:
             sum_{m: |a|=w} cnt(m) x_m C(n-u(m), s-u(m)) = (d^s/r_s) cnt(diag w) x_diag(w) C(n-w, s-w),
         u(m) = |supp a cup supp b|.  s = n is the old global projector constraint.

Usage:
  python ame_sdp2.py eps   KIND n delta MODE [comp] [marg] [SOLVER]   # margin eps* (and feasibility)
  python ame_sdp2.py probe KIND n delta MODE [comp] [marg] [SOLVER]   # rigidity: min/max every free variable
Blocks are cached in blocks_KIND_n.pkl (build_cache.py).
"""
import sys, os, math, pickle
from collections import defaultdict
import numpy as np
import warnings; warnings.filterwarnings('ignore')
import cvxpy as cp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ame_sdp import site_model, blocks, compositions, ame_enumerator

HERE = os.path.dirname(os.path.abspath(__file__))


def get_blocks(kind, n):
    fn = os.path.join(HERE, f'blocks_{kind}_{n}.pkl')
    if os.path.exists(fn):
        return pickle.load(open(fn, 'rb'))
    bl = blocks(site_model(kind), n)
    bl = [(lab, [[dict(e) for e in row] for row in Mx]) for lab, Mx in bl]
    pickle.dump(bl, open(fn, 'wb'))
    return bl


def build(kind, n, delta, mode, comp=False, marg=False, verbose=True):
    model = site_model(kind); T = model['T']; N = model['N']
    d = 2 if kind == 'qubit' else 4
    D = d ** n
    ms = list(compositions(n, T))
    anti = model['anti']
    nz = [1, 2] + list(range(4, T))           # per-site types where a+b != 0
    def wa(m): return n - m[0] - m[1]
    def wb(m): return n - m[0] - m[2]
    def wc(m): return n - m[0] - m[3]
    def ws(m): return sum(m[t] for t in nz)   # weight of a+b
    def cnt(m):
        c = math.factorial(n)
        for t in range(T): c //= math.factorial(m[t])
        for t in range(T): c *= N[t] ** m[t]
        return c
    def canon(m):
        if mode == 'full':
            mid = tuple(sorted(m[1:4]))
        else:
            mid = tuple(sorted(m[1:3])) + (m[3],)
            if sum(m[4:]) == 0 and sum(1 for v in m[1:4] if v) <= 1:
                mid = (0, 0, n - m[0])
        return (m[0],) + mid + m[4:]
    def zero(m):
        if sum(m[t] for t in anti) % 2: return True
        return any(1 <= w < delta for w in (wa(m), wb(m), wc(m)))
    diag = lambda w: tuple([n - w, 0, 0, w] + [0] * (T - 4))
    reps = sorted({canon(m) for m in ms if not zero(m)})
    vid = {r: i for i, r in enumerate(reps)}
    nv = len(reps)
    y = cp.Variable(nv)
    def xv(m):
        return None if zero(m) else y[vid[canon(m)]] * (D / cnt(canon(m)))
    cons = [xv(diag(0)) == 1]
    if mode == 'lovasz':
        cons.append(sum(cnt(diag(w)) * xv(diag(w)) for w in range(n + 1) if xv(diag(w)) is not None) == D)
    else:
        A = ame_enumerator(n, d)
        if verbose: print('enumerator A_j =', A)
        for w in range(n + 1):
            if xv(diag(w)) is not None:
                cons.append(cnt(diag(w)) * xv(diag(w)) == A[w])
        svals = [n]
        if marg:
            # AME only: flat marginals for s >= n/2 (rank d^{n-s}); s < n/2 marginals are maximally mixed (trivial)
            assert delta == n // 2 + 1, 'marg constraints implemented for AME parameters only'
            svals = [s for s in range(n, 0, -1) if 2 * s >= n]
        for s in svals:
            r = d ** (n - s)
            for w in range(0, s + 1):
                if xv(diag(w)) is None: continue
                terms = []
                for m in ms:
                    if wa(m) != w or xv(m) is None: continue
                    u = n - m[0]
                    if u > s: continue
                    terms.append(cnt(m) * math.comb(n - u, s - u) * xv(m))
                rhs = (d ** s / r) * cnt(diag(w)) * math.comb(n - w, s - w) * xv(diag(w))
                norm = cnt(diag(w)) * math.comb(n - w, s - w) * d ** s / r
                cons.append((sum(terms) - rhs) / norm == 0)
    lam = cp.Variable()
    bl = get_blocks(kind, n)
    psd = []
    def add_block(coef, k):
        if not coef: return
        scale = max(np.abs(C).max() for C in coef.values())
        if scale == 0: return
        A = np.zeros((k * k, nv))
        for i, C in coef.items():
            A[:, i] = (((C + C.T) / 2) / scale).flatten(order='F')
        M = cp.reshape(A @ y, (k, k), order='F')
        psd.append((M + M.T) / 2)
    for lab, Mx in bl:
        k = len(Mx)
        coefG = defaultdict(lambda: np.zeros((k, k)))
        coefC = defaultdict(lambda: np.zeros((k, k)))
        for a in range(k):
            for b in range(k):
                for m, v in Mx[a][b].items():
                    if not zero(m):
                        i = vid[canon(m)]
                        c = v * D / cnt(reps[i])
                        coefG[i][a, b] += c
                        coefC[i][a, b] -= c
                    w = ws(m)
                    if comp and not (1 <= w < delta):
                        i = vid[canon(diag(w))]
                        coefC[i][a, b] += v * D / cnt(reps[i])
        add_block(dict(coefG), k)
        if comp:
            add_block({i: C for i, C in coefC.items() if np.abs(C).max() > 1e-12}, k)
    info = dict(reps=reps, nv=nv, D=D, cnt=[cnt(r) for r in reps], nblocks=len(psd),
                maxblock=max(P.shape[0] for P in psd))
    if verbose:
        print(f'{kind} n={n} delta={delta} mode={mode} comp={comp} marg={marg}: {nv} vars, '
              f'{len(psd)} PSD blocks, max size {info["maxblock"]}, {len(cons)} linear eqs')
    return y, lam, cons, psd, info


def opts(solver, tol=1e-12):
    if solver == 'CLARABEL':
        return dict(tol_gap_abs=tol, tol_gap_rel=tol, tol_feas=tol, max_iter=1000, chordal_decomposition_enable=False)
    if solver == 'SCS':
        return dict(eps=1e-9, max_iters=500000)
    return {}


def margin(kind, n, delta, mode, comp, marg, solver='CLARABEL', tol=1e-12, stabpos=False):
    y, lam, cons, psd, info = build(kind, n, delta, mode, comp, marg)
    if stabpos:
        print('  + stabpos: all orbit sums N_m >= 0 (necessary for stabilizer states)')
        cons = cons + [y >= 0]
    cc = cons + [P + lam * np.eye(P.shape[0]) >> 0 for P in psd] + [lam >= 0]
    prob = cp.Problem(cp.Minimize(lam), cc)
    try:
        prob.solve(solver=solver, **opts(solver, tol))
    except Exception as e:
        print('  margin solve error:', str(e)[:80])
    print(f'  margin SDP [{solver}]: status {prob.status}, eps* = {lam.value}')
    if y.value is not None:
        mins = [np.linalg.eigvalsh(P.value).min() for P in psd]
        print('  min eigenvalue of (normalised) blocks at solution:', min(mins))
    feas = cp.Problem(cp.Minimize(0), cons + [P >> 0 for P in psd])
    try:
        feas.solve(solver=solver, **opts(solver, tol))
    except Exception as e:
        print('  feasibility solve error:', str(e)[:80])
    print(f'  feasibility SDP (eps=0) [{solver}]: status {feas.status}')
    return lam.value, prob, y, psd, info


def probe(kind, n, delta, mode, comp, marg, solver='CLARABEL', only=None):
    y, lam, cons, psd, info = build(kind, n, delta, mode, comp, marg)
    base = cons + [P >> 0 for P in psd]
    D = info['D']; reps = info['reps']
    out = []
    idx = range(info['nv']) if only is None else only
    for i in idx:
        vals = []
        for sense in (cp.Minimize, cp.Maximize):
            p = cp.Problem(sense(y[i]), base)
            try:
                p.solve(solver=solver, **opts(solver, 1e-10))
                vals.append(p.value if p.status in ('optimal', 'optimal_inaccurate') else float('nan'))
            except Exception as e:
                vals.append(float('nan'))
        lo, hi = vals
        # report raw Gamma value x = D y / cnt and orbit sum N = D y (pair "count")
        c = info['cnt'][i]
        out.append((reps[i], lo * D, hi * D, lo * D / c, hi * D / c))
        print(f'{str(reps[i]):28s} N in [{lo*D:14.6f}, {hi*D:14.6f}]  width {(hi-lo)*D:12.6f}   '
              f'x in [{lo*D/c: .6e}, {hi*D/c: .6e}]', flush=True)
    return out


if __name__ == '__main__':
    cmd, kind, n, delta, mode = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    flags = sys.argv[6:]
    comp = 'comp' in flags; marg = 'marg' in flags
    solver = next((f for f in flags if f.isupper()), 'CLARABEL')
    if cmd == 'eps':
        margin(kind, n, delta, mode, comp, marg, solver, stabpos='stabpos' in flags)
    else:
        res = probe(kind, n, delta, mode, comp, marg, solver)
        tag = f'probe_{kind}_{n}_{delta}_{mode}{"_comp" if comp else ""}{"_marg" if marg else ""}.pkl'
        pickle.dump(res, open(os.path.join(HERE, tag), 'wb'))

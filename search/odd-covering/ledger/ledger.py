"""Slack ledger for the DLLY scalar distortion bound on a finite L (float, diagnostic) [numerical].

For a concrete adversary (one residue per divisor d>1 of L) we build DLLY's measure (2) stage by
stage (3-power classes removed by conditioning; every other class assigned to the largest prime
of its modulus; stages in increasing prime order) and split the scalar bound
B(L) = sum_p c_p E(w_p tau(R_<p) - delta_p)_+ exactly as

 B_p = true_p     mu_p(B_p) = c E_mu (alpha_p - delta)_+        (DLLY Lemma 2.1 (4), an equality)
     + union_p    alpha_p(x) <= sum_j p^-e_j 1{x in C_j}        (union bound inside a fibre)
     + sum_q [cap_{p,q} + nest_{p,q}]   Thm 2.6, coordinate by coordinate (hybrid telescoping):
           cap  = (max over laws obeying the caps gamma_q q^-e) - (actual conditional law of x_q)
           nest = (T_q comparison, all classes on one nested chain) - (that max)
     + compl_p    distinctness completion (12): add the absent (m, e) pairs.
Separately: sum_p true_p = mu(union_p B_p) + overcount, and mu(union B_p) = 1 - mu(uncovered).
usage: python ledger.py sa_json [rank] [deltas, e.g. 5:1/4,7:1/3] [gamma3 override]"""
import sys, json, itertools, numpy as np
from fractions import Fraction as F
from sympy import factorint

DEFAULT_DELTA = {5: 0.25, 7: 1 / 3, 11: 0.4, 13: 0.5, 17: 0.5, 19: 0.5, 23: 0.5}


def vexp(d, p):
    e = 0
    while d % p == 0:
        d //= p; e += 1
    return e


def cap_max(g, q, h, gam):
    """max sum nu*g over laws nu on Z/q^h with nu(class mod q^e) <= gam q^-e (e=1..h), sum nu = 1.
    Laminar capacities give a polymatroid, so the greedy order by g is optimal."""
    rem = {(e, r): gam / q ** e for e in range(1, h + 1) for r in range(q ** e)}
    tot = 1.0; val = 0.0
    for x in np.argsort(-g, kind="stable"):
        a = min([tot] + [rem[(e, x % q ** e)] for e in range(1, h + 1)])
        if a <= 0: continue
        val += a * g[x]; tot -= a
        for e in range(1, h + 1): rem[(e, x % q ** e)] -= a
        if tot <= 1e-15: break
    return val


def Tlaw(gam, q, h):
    """P(T = t), t = 0..h, with P(T >= e) = gam q^-e for 1 <= e <= h"""
    ge = [1.0] + [min(1.0, gam / q ** e) for e in range(1, h + 1)] + [0.0]
    return [ge[t] - ge[t + 1] for t in range(h + 1)]


def run(L, res, delta=None, gamma3=None):
    delta = dict(DEFAULT_DELTA, **(delta or {}))
    fac = sorted(factorint(L).items())
    P = [p for p, _ in fac]; H = {p: a for p, a in fac}
    dims = tuple(p ** H[p] for p in P)
    grid = np.indices(dims)
    mods = sorted(d for d in range(2, L + 1) if L % d == 0)
    R = dict(zip(mods, res))
    stage = {d: (0 if max(p for p in P if d % p == 0) == 3 else max(p for p in P if d % p == 0)) for d in mods}
    assert P[0] == 3
    h3 = H[3]; n3 = 3 ** h3
    cov3 = np.zeros(n3, bool)
    for d in mods:
        if stage[d] == 0:
            cov3 |= (np.arange(n3) % d) == (R[d] % d)
    mu = (~cov3).astype(float); mu /= mu.sum()             # law on axis 0
    gam = {3: gamma3 if gamma3 else 1.0 / (1 - sum(3.0 ** -e for e in range(1, h3 + 1)))}
    covered_all = np.zeros(dims, bool)
    for d in mods:
        m = np.ones(dims, bool)
        for ax, p in enumerate(P):
            e = vexp(d, p)
            if e: m &= (grid[ax] % p ** e) == (R[d] % p ** e)
        covered_all |= m

    def axes_grid(n):  # coordinate arrays for the first n axes, shape dims[:n]
        return [grid[(ax,) + tuple(slice(None) if a < n else 0 for a in range(len(P)))] for ax in range(n)]

    def cmask(d, r, n):
        g = axes_grid(n)
        m = np.ones(dims[:n], bool)
        for ax in range(n):
            e = vexp(d, P[ax])
            if e: m &= (g[ax] % P[ax] ** e) == (r % P[ax] ** e)
        return m

    Bmasks = {}; rows = []
    for k in range(1, len(P)):
        p = P[k]; hp = H[p]; npk = p ** hp
        dl = delta[p]; c = 1 / (1 - dl); gam[p] = c
        cls = [(float(p) ** -vexp(d, p), d, R[d]) for d in mods if stage[d] == p]
        Bp = np.zeros(dims[:k + 1], bool)
        for b, d, r in cls: Bp |= cmask(d, r, k + 1)
        Bmasks[p] = Bp
        alpha = Bp.mean(axis=k)
        base = mu[..., None] / npk
        with np.errstate(divide="ignore", invalid="ignore"):
            inB = np.where(alpha > dl, (alpha - dl) / (alpha * (1 - dl)), 0.0)
            outB = np.minimum(1 / (1 - alpha), c)
        newmu = np.where(Bp, inB[..., None], outB[..., None]) * base
        assert np.allclose(newmu.sum(axis=k), mu)
        true_p = float(newmu[Bp].sum())
        assert abs(true_p - float(c * (mu * np.clip(alpha - dl, 0, None)).sum())) < 1e-12
        Phi = lambda t: c * np.clip(t - dl, 0, None)
        Cm = {(d, n): cmask(d, r, n) for b, d, r in cls for n in range(k + 1)}
        U = sum(b * Cm[(d, k)] for b, d, r in cls)
        HK = float((mu * Phi(U)).sum())
        union_p = HK - true_p

        def marg(i):
            return mu.sum(axis=tuple(range(i, k))) if i < k else mu

        def hyb(i, mode):
            """H_i: axes < i drawn from mu, axes >= i replaced by independent T's.
            mode 'H' gives H_i; mode 'cap' integrates axis i-1 by the cap-maximising law."""
            later = list(range(i, k))
            laws = [Tlaw(gam[P[l]], P[l], H[P[l]]) for l in later]
            tot = 0.0; mi = marg(i)
            for ts in itertools.product(*[range(H[P[l]] + 1) for l in later]):
                pt = float(np.prod([laws[n][t] for n, t in enumerate(ts)])) if later else 1.0
                if pt == 0: continue
                V = np.zeros(dims[:i])
                for b, d, r in cls:
                    if all(vexp(d, P[l]) <= t for l, t in zip(later, ts)):
                        V = V + (b * Cm[(d, i)] if i > 0 else b)
                g = Phi(V)
                if mode == 'H':
                    tot += pt * float((mi * g).sum())
                else:
                    a = i - 1; q = P[a]
                    gg = np.asarray(g).reshape(-1, dims[a]); mp = marg(a).reshape(-1)
                    tot += pt * sum(mp[s] * cap_max(gg[s], q, H[q], gam[q]) for s in range(len(mp)) if mp[s] > 0)
            return tot

        Hs = [hyb(i, 'H') for i in range(k + 1)]
        assert abs(Hs[k] - HK) < 1e-10
        caps, nests = {}, {}
        for i in range(k, 0, -1):
            q = P[i - 1]
            M = hyb(i, 'cap')
            caps[q] = M - Hs[i]; nests[q] = Hs[i - 1] - M
        laws = [Tlaw(gam[P[l]], P[l], H[P[l]]) for l in range(k)]
        wp = sum(float(p) ** -e for e in range(1, hp + 1))
        Bstage = 0.0
        for ts in itertools.product(*[range(H[P[l]] + 1) for l in range(k)]):
            pt = float(np.prod([laws[l][t] for l, t in enumerate(ts)]))
            Bstage += pt * float(Phi(wp * np.prod([t + 1 for t in ts])))
        compl = Bstage - Hs[0]
        rows.append(dict(p=p, delta=dl, true=true_p, union=union_p, cap=caps, nest=nests, compl=compl, B=Bstage,
                         check=Bstage - (true_p + union_p + sum(caps.values()) + sum(nests.values()) + compl)))
        mu = newmu
    unionB = np.zeros(dims, bool)
    for p, Bp in Bmasks.items():
        k = P.index(p)
        unionB |= np.broadcast_to(Bp.reshape(Bp.shape + (1,) * (len(P) - k - 1)), dims)
    out = dict(L=L, unif_uncovered=float(1 - covered_all.mean()), gamma3=gam[3], rows=rows,
               mu_unionB=float(mu[unionB].sum()), true_sum=sum(r['true'] for r in rows),
               B=sum(r['B'] for r in rows), mu_uncovered=float(mu[~covered_all].sum()))
    out['overcount'] = out['true_sum'] - out['mu_unionB']
    return out


def totals(o):
    t = lambda key: sum(r[key] for r in o['rows'])
    return dict(B=o['B'], true=o['true_sum'], union=t('union'),
                cap=sum(sum(r['cap'].values()) for r in o['rows']),
                nest=sum(sum(r['nest'].values()) for r in o['rows']), compl=t('compl'))


def show(o):
    print(f"L={o['L']} uniform-uncovered={o['unif_uncovered']:.5f} gamma3_bound={o['gamma3']:.3f}")
    allq = sorted({q for r in o['rows'] for q in r['cap']})
    print("p   delta  true    union   " + " ".join(f"cap{q:<4}nest{q:<4}" for q in allq) + "compl   B_p     chk")
    for r in o['rows']:
        s = f"{r['p']:<3} {r['delta']:.3f}  {r['true']:.4f}  {r['union']:.4f}  "
        s += "".join((f"{r['cap'][q]:.4f} {r['nest'][q]:.4f} " if q in r['cap'] else " " * 14) for q in allq)
        s += f"{r['compl']:.4f}  {r['B']:.4f}  {r['check']:.0e}"
        print(s)
    T = totals(o)
    print("TOTAL " + " ".join(f"{k}={v:.4f}" for k, v in T.items()))
    print(f"true = mu(union B_p) {o['mu_unionB']:.4f} + overcount {o['overcount']:.4f};  mu(uncovered) = {o['mu_uncovered']:.4f}")
    loss = o['B'] - o['true_sum']
    print("shares of (B - true): " + " ".join(f"{k}={T[k] / loss:.1%}" for k in ('union', 'cap', 'nest', 'compl')))


if __name__ == "__main__":
    J = json.load(open(sys.argv[1])); rank = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    dlt = {}
    if len(sys.argv) > 3 and sys.argv[3]:
        for kv in sys.argv[3].split(','):
            a, b = kv.split(':'); dlt[int(a)] = float(F(b))
    g3 = float(F(sys.argv[4])) if len(sys.argv) > 4 else None
    u, res = J['results'][rank]
    o = run(J['L'], res, dlt, g3); show(o)
    json.dump(o, open(sys.argv[1].replace('.json', f'_ledger{rank}.json'), 'w'), default=str)

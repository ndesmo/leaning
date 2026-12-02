"""min over mu of the joint-core bound for one adversary core configuration (float, cutting planes).
usage: python solve.py [config]   config: 'chain0' | 'greedy' """
import sys, time, json, numpy as np
from scipy.optimize import linprog
from core315 import *
from tailf import tail_linear, prod, Tlaw

def setup(d7=0.3, U=6, d0=0.27, dm=0.4):
    c7 = 1 / (1 - d7)
    Pu = [1 - c7 / 7] + [c7 / 7 ** u - c7 / 7 ** (u + 1) for u in range(1, U)] + [c7 / 7 ** U]  # last lumps u>=U (treated as u=U: lower-bounded, float)
    vmax = 12 + 6 * U
    ref = prod(prod(Tlaw(1, 3, 2), Tlaw(1, 5, 1)), Tlaw(1, 7, None, emax=8))
    t = tail_linear(vmax + 2, d0, dm, ref={v: p for v, p in ref.items() if v <= vmax})
    return dict(d7=d7, c7=c7, U=U, Pu=Pu, vmax=vmax, t=t)

def solve(C, S, iters=60, verbose=False):
    U, Pu, t, vmax, d7, c7 = S['U'], S['Pu'], S['t'], S['vmax'], S['d7'], S['c7']
    # variables: mu[0..314], pi[u][k] k=1..Ku, ell
    Ks = {u: 12 + 6 * u for u in range(U + 1)}
    idx = {}; n = N
    for u in range(U + 1):
        for k in range(1, Ks[u] + 1): idx[(u, k)] = n; n += 1
    il = n; n += 1
    cobj = np.zeros(n); cobj[:N] = C.astype(float)
    const = 0.0
    for u in range(U + 1):
        const += Pu[u] * t[1]
        cobj[idx[(u, 1)]] += Pu[u] * (t[2] - t[1])
        for k in range(2, Ks[u] + 1):
            cobj[idx[(u, k)]] += Pu[u] * (t[k + 1] - 2 * t[k] + t[k - 1])
    cobj[il] = c7
    rows = []; rhs = []
    def add_cut(A):
        Na, N7 = counts(A)
        for u in range(U + 1):
            Y = Na + u * N7
            for k in range(1, Ks[u] + 1):
                row = np.zeros(n); row[:N] = np.maximum(Y - k, 0); row[idx[(u, k)]] = -1
                rows.append(row); rhs.append(0.0)
        row = np.zeros(n); row[:N] = np.maximum(N7 / 6 - d7, 0); row[il] = -1
        rows.append(row); rhs.append(0.0)
    pool = set()
    for x0 in [0, 1, 2, 4]:
        add_cut(chain(x0)); pool.add(tuple(sorted(chain(x0).items())))
    Aeq = np.zeros((1, n)); Aeq[0, :N] = 1
    for it in range(iters):
        res = linprog(cobj, A_ub=np.array(rows), b_ub=np.array(rhs), A_eq=Aeq, b_eq=[1.0],
                      bounds=[(0, None)] * n, method='highs')
        mu = res.x[:N]; lb = res.fun + const
        # separation: for each (u,k) and the 7+ stage, find violated A
        new = 0; ub = const + float(C @ mu)
        fs = [('7', lambda Na, N7: np.maximum(N7 / 6 - d7, 0), c7, res.x[il])]
        for u in range(U + 1):
            for k in range(1, Ks[u] + 1):
                w = cobj[idx[(u, k)]]
                if w > 1e-9:
                    fs.append(((u, k), (lambda Na, N7, u=u, k=k: np.maximum(Na + u * N7 - k, 0)), w, res.x[idx[(u, k)]]))
        for key, f, w, cur in fs:
            A, v = best_A(mu, f, restarts=2)
            ub += w * v
            if v > cur + 1e-9:
                tk = tuple(sorted(A.items()))
                if tk not in pool: pool.add(tk); add_cut(A); new += 1
        if verbose: print('it', it, 'LP', round(lb, 5), 'heur-UB', round(ub, 5), 'cuts', new, flush=True)
        if new == 0: break
    return lb, ub, mu, res
if __name__ == '__main__':
    S = setup()
    r = {d: 0 for d in DIV[1:]}
    C = covered(r)
    print('covered frac', C.mean())
    t0 = time.time()
    lb, ub, mu, res = solve(C, S, verbose=True)
    print('chain0 config: value', lb, ub, time.time() - t0)

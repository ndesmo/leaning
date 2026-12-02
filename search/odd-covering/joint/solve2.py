"""min over mu of the joint-core bound for one adversary core configuration (float, cutting planes,
sparse LP, per-(u,k) cuts).  Model in ARGUMENT.md."""
import sys, time, numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, vstack
from core315 import N, DIV, X, covered
from fastsep import best_A
from tailf import tail_linear, prod, Tlaw

def setup(d7=0.3, U=6, d0=0.27, dm=0.4):
    c7 = 1 / (1 - d7)
    Pu = [1 - c7 / 7] + [c7 / 7 ** u - c7 / 7 ** (u + 1) for u in range(1, U)] + [c7 / 7 ** U]
    vmax = 12 + 6 * U
    ref = prod(prod(Tlaw(1, 3, 2), Tlaw(1, 5, 1)), Tlaw(1, 7, None, emax=8))
    t = tail_linear(vmax + 2, d0, dm, ref={v: p for v, p in ref.items() if v <= vmax})
    return dict(d7=d7, c7=c7, U=U, Pu=Pu, vmax=vmax, t=t)

def objective_terms(S):
    """list of (weight, beta, g) whose weighted sum of max_A E_mu g(Y_A) (+const) is the bound"""
    U, Pu, t, d7, c7 = S['U'], S['Pu'], S['t'], S['d7'], S['c7']
    terms = [(c7, {d: int(d % 7 == 0) for d in DIV}, (lambda Y: np.maximum(Y / 6 - d7, 0)))]
    const = 0.0
    for u in range(U + 1):
        beta = {d: 1 + u * (d % 7 == 0) for d in DIV}
        const += Pu[u] * t[1]
        for k in range(1, 12 + 6 * u + 1):
            w = Pu[u] * ((t[2] - t[1]) if k == 1 else (t[k + 1] - 2 * t[k] + t[k - 1]))
            if w > 1e-12: terms.append((w, beta, (lambda Y, k=k: np.maximum(Y - k, 0))))
    return terms, const

def evaluate(mu, C, S, restarts=3):
    terms, const = objective_terms(S)
    return const + float(C @ mu) + sum(w * best_A(mu, g, b, restarts)[1] for w, b, g in terms)

def solve(C, S, iters=80, verbose=False, tol=1e-6):
    terms, const = objective_terms(S)
    m = len(terms); n = N + m
    cobj = np.concatenate([C.astype(float), [w for w, b, g in terms]])
    rows = []
    def cut(j, A):
        w, b, g = terms[j]
        Y = sum(b[d] * (X % d == A[d] % d) for d in DIV)
        row = np.zeros(n); row[:N] = g(Y); row[N + j] = -1
        rows.append(csr_matrix(row))
    for j in range(m):
        for x0 in (0, 1):
            cut(j, {d: x0 % d for d in DIV})
    Aeq = np.zeros((1, n)); Aeq[0, :N] = 1
    best_ub = np.inf
    for it in range(iters):
        Aub = vstack(rows).tocsr()
        res = linprog(cobj, A_ub=Aub, b_ub=np.zeros(Aub.shape[0]), A_eq=Aeq, b_eq=[1.0],
                      bounds=[(0, None)] * n, method='highs')
        mu = res.x[:N]; lb = res.fun + const
        ub = const + float(C @ mu); new = 0
        for j, (w, b, g) in enumerate(terms):
            A, v = best_A(mu, g, b)
            ub += w * v
            if v > res.x[N + j] + tol: cut(j, A); new += 1
        if ub < best_ub: best_ub, best_mu = ub, mu.copy()
        if verbose: print('it', it, 'LP-lower %.5f' % lb, 'heur-value(mu) %.5f' % ub, 'new cuts', new, flush=True)
        if new == 0 or best_ub - lb < 1e-4: break
    return lb, best_ub, best_mu

CFGS = {'mc1': {3: 2, 9: 1, 5: 0, 15: 6, 45: 4, 7: 5, 21: 9, 63: 16, 35: 13, 105: 3, 315: 18},
        'chain0': {d: 0 for d in DIV[1:]}}
if __name__ == '__main__':
    name = sys.argv[1]; d7 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.3
    S = setup(d7=d7)
    C = covered(CFGS[name]); print(name, 'covered', C.sum(), flush=True)
    t0 = time.time()
    lb, ub, mu = solve(C, S, verbose=True)
    print('RESULT', name, 'd7', d7, 'LP-lower %.5f heur-value %.5f mu(C) %.4f  %.0fs' % (lb, ub, float(C @ mu), time.time() - t0))
    np.save('bulk/mu_%s_%s.npy' % (name, d7), mu)

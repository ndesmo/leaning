"""Symmetry-reduced SDP (Munne-Nemec-Huber, arXiv:2408.10323, Eqs. (68)/(145)) for pure ((n,1,delta)) codes.

Moment matrix Gamma_{ab} = Re(<E_a><E_b><E_a E_b>) indexed by Pauli strings.  Sites are either
  qubit   : site alphabet {I,X,Y,Z} = F_2^2, local symmetry S_3 (Clifford permutations of X,Y,Z)
  ququart : site = 2 qubits, alphabet F_2^4 (two-qubit Paulis), local symmetry Sp(4,2) (two-qubit Cliffords)
The AME(n,4) state is a 16-qubit pure state; distance/weights are counted in ququart sites.

Gamma is averaged over (local group)^n x| S_n, so it lies in the algebra spanned by
L_m = sum over site-arrangements with type counts m of (x) B_tau, where B_tau are the per-site orbital
matrices on pairs (a_i,b_i).  Per-site orbitals:
  t0 (0,0)  t1 (0,x)  t2 (x,0)  t3 (x,x)  t4 (x,y) x!=y [qubit: anticommute] / commuting [ququart]
  t5 (x,y) anticommuting [ququart only]
Per-site algebra = M_2 (+) C [qubit] or M_2 (+) C (+) C [ququart]; the n-fold symmetric power is
block-diagonalised by Schur-Weyl: blocks (n1,n2[,n3], j) of size n1-2j+1 given by
[z^m] det(G)^j Sym^{n1-2j}(G) s^{n2} t^{n3}, G,s,t the per-site images of sum_tau z_tau B_tau.

Variables y_m = cnt(m) x_m / D with D = (Hilbert dim) so sum_a Gamma_aa = D  <=>  sum_w A_w/D = 1.

Usage:
  python ame_sdp.py test                      # brute-force check of the block diagonalisation (qubit n=3, ququart n=2)
  python ame_sdp.py qubit 7 4 lovasz          # calibration: ((7,1,4))_2 via Eq. (145), expect infeasible (paper Obs. 24)
  python ame_sdp.py qubit 6 4 lovasz          # ((6,1,4))_2 exists, expect feasible
  python ame_sdp.py ququart 8 5 full          # AME(8,4): Eq. (68) + pure + structure + projector + forced enumerator
  modes: lovasz | full
Output: max lambda such that every block >= lambda * I (normalised); lambda* < 0 => infeasible.
"""
import sys, math, itertools
from collections import defaultdict
import numpy as np
import cvxpy as cp

# ---------------------------------------------------------------- site models
def site_model(kind):
    if kind == 'qubit':
        V = 4
        names = ['00', '0x', 'x0', 'xx', 'xy']
        N = [1, 3, 3, 3, 6]
        c = math.sqrt(3)
        # images: G (2x2 as linear form coefficients per tau), scalars list
        Gimg = [np.array([[1, 0], [0, 0]]), np.array([[0, c], [0, 0]]), np.array([[0, 0], [c, 0]]),
                np.array([[0, 0], [0, 1]]), np.array([[0, 0], [0, 2]])]
        scal = [[0, 0, 0, 1, -1]]            # 2-dim standard rep of S_3: J-I acts as -1
        anti = [4]
    else:
        V = 16
        names = ['00', '0x', 'x0', 'xx', 'xy_c', 'xy_a']
        N = [1, 15, 15, 15, 90, 120]
        c = math.sqrt(15)
        Gimg = [np.array([[1, 0], [0, 0]]), np.array([[0, c], [0, 0]]), np.array([[0, 0], [c, 0]]),
                np.array([[0, 0], [0, 1]]), np.array([[0, 0], [0, 6]]), np.array([[0, 0], [0, 8]])]
        # W(3,2) collinearity graph srg(15,6,1,3): eigenvalues 1 (mult 9), -3 (mult 5)
        scal = [[0, 0, 0, 1, -3, 2], [0, 0, 0, 1, 1, -2]]
        anti = [5]
    return dict(kind=kind, V=V, names=names, N=N, G=[g.astype(float) for g in Gimg], scal=scal, anti=anti, T=len(N))


def site_matrices(kind):
    """explicit per-site orbital matrices B_tau (for brute-force testing)."""
    if kind == 'qubit':
        V = 4
        def comm(x, y): return x == 0 or y == 0 or x == y
    else:
        V = 16
        def comm(x, y):  # symplectic form on F_2^4 = (x1 x2 | z1 z2) per qubit pair
            a = [(x >> i) & 1 for i in range(4)]; b = [(y >> i) & 1 for i in range(4)]
            return (a[0] * b[1] + a[1] * b[0] + a[2] * b[3] + a[3] * b[2]) % 2 == 0
    T = 5 if kind == 'qubit' else 6
    B = [np.zeros((V, V)) for _ in range(T)]
    for x in range(V):
        for y in range(V):
            if x == 0 and y == 0: t = 0
            elif x == 0: t = 1
            elif y == 0: t = 2
            elif x == y: t = 3
            elif kind == 'qubit': t = 4
            else: t = 4 if comm(x, y) else 5
            B[t][x, y] = 1
    return B

# ---------------------------------------------------------------- polynomials in z (dict monomial->float)
def padd(p, q, s=1.0):
    r = defaultdict(float, p)
    for k, v in q.items(): r[k] += s * v
    return r

def pmul(p, q):
    r = defaultdict(float)
    for a, ca in p.items():
        for b, cb in q.items():
            r[tuple(x + y for x, y in zip(a, b))] += ca * cb
    return r

def ppow(p, k, T):
    r = {tuple([0] * T): 1.0}
    for _ in range(k): r = pmul(r, p)
    return r

def lin(coeffs, T):
    p = {}
    for t, c in enumerate(coeffs):
        if c != 0:
            e = [0] * T; e[t] = 1; p[tuple(e)] = float(c)
    return p

def sym_power(G, k, T):
    """G: 2x2 of polys. returns (k+1)x(k+1) of polys: orthonormal-basis matrix of Sym^k(G)."""
    one = {tuple([0] * T): 1.0}
    L1 = [G[0][0], G[1][0]]  # g11 x + g21 y  (coeff of x, coeff of y)
    L2 = [G[0][1], G[1][1]]
    M = [[None] * (k + 1) for _ in range(k + 1)]
    for i in range(k + 1):
        cur = [one]  # bivariate: list index = power of y
        for f in [L1] * (k - i) + [L2] * i:
            nxt = [defaultdict(float) for _ in range(len(cur) + 1)]
            for d, cp_ in enumerate(cur):
                nxt[d] = padd(nxt[d], pmul(cp_, f[0]))
                nxt[d + 1] = padd(nxt[d + 1], pmul(cp_, f[1]))
            cur = nxt
        for l in range(k + 1):
            s = math.sqrt(math.comb(k, i) / math.comb(k, l))
            M[l][i] = {m: v * s for m, v in cur[l].items() if v != 0}
    return M

def compositions(n, T):
    if T == 1:
        yield (n,); return
    for a in range(n + 1):
        for rest in compositions(n - a, T - 1):
            yield (a,) + rest

def blocks(model, n):
    """list of (label, matrix of polys)."""
    T = model['T']
    Gp = [[lin([model['G'][t][r][c] for t in range(T)], T) for c in range(2)] for r in range(2)]
    det = padd(pmul(Gp[0][0], Gp[1][1]), pmul(Gp[0][1], Gp[1][0]), -1.0)
    sc = [lin(s, T) for s in model['scal']]
    out = []
    ns = len(sc)
    for parts in compositions(n, ns + 1):
        n1 = parts[0]
        pref = {tuple([0] * T): 1.0}
        for p_, s_ in zip(parts[1:], sc):
            pref = pmul(pref, ppow(s_, p_, T))
        for j in range(n1 // 2 + 1):
            k = n1 - 2 * j
            S = sym_power(Gp, k, T)
            f = pmul(pref, ppow(det, j, T))
            Mx = [[{m: v for m, v in pmul(f, S[a][b]).items() if abs(v) > 1e-12} for b in range(k + 1)] for a in range(k + 1)]
            out.append(((parts, j), Mx))
    return out

# ---------------------------------------------------------------- brute-force test
def test():
    rng = np.random.default_rng(1)
    for kind, n in (('qubit', 3), ('ququart', 2)):
        model = site_model(kind); T = model['T']
        B = site_matrices(kind)
        for t in range(T):
            assert B[t].sum() == model['N'][t], (kind, t)
        ms = list(compositions(n, T))
        x = {m: rng.normal() for m in ms}
        # symmetrise under t1<->t2 swap so Gamma is symmetric
        for m in ms:
            mm = (m[0], m[2], m[1]) + m[3:]
            x[m] = x[mm] = (x[m] + x[mm]) / 2 if m <= mm else x[m]
        Vn = model['V'] ** n
        Gam = np.zeros((Vn, Vn))
        for arr in itertools.product(range(T), repeat=n):
            m = tuple(arr.count(t) for t in range(T))
            K = np.ones((1, 1))
            for t in arr: K = np.kron(K, B[t])
            Gam += x[m] * K
        ev = np.sort(np.linalg.eigvalsh(Gam))
        bev = []
        for lab, Mx in blocks(model, n):
            A = np.array([[sum(v * x[m] for m, v in e.items()) for e in row] for row in Mx])
            assert np.allclose(A, A.T), lab
            bev += list(np.linalg.eigvalsh(A))
        bev = np.array(sorted(set(np.round(bev, 6))))
        evs = np.array(sorted(set(np.round(ev, 6))))
        print(kind, n, 'distinct eigenvalues full:', len(evs), 'blocks:', len(bev),
              'match:', len(evs) == len(bev) and np.allclose(evs, bev, atol=1e-5))

# ---------------------------------------------------------------- SDP
def ame_enumerator(n, d):
    """forced AME weight distribution A_j (sum over Paulis of weight j of tr(E rho)^2), sum = d^n."""
    # A_j = sum_{i} (-1)^{j-i} C(n-i, j-i)... use standard formula for MDS-type: solve LP equalities
    # quantum MacWilliams for pure state: A = B; A_0=1, A_j = 0 for 1<=j<=n/2 (n even) determine A uniquely
    # A_j = C(n,j) sum_{i=0}^{j-1-floor(n/2)} (-1)^i C(j,i) (d^{2(j-i-floor(n/2))} ... ) -- do it numerically:
    from fractions import Fraction as F
    q = d * d
    def K(j, i):
        return sum((-1) ** a * (q - 1) ** (j - a) * math.comb(i, a) * math.comb(n - i, j - a) for a in range(j + 1))
    # unknowns A_{h+1..n}, h = n//2 ; equations B_j = A_j, B_j = d^{-n} sum_i K_j(i) A_i
    h = n // 2
    unk = list(range(h + 1, n + 1))
    rows, rhs = [], []
    for j in range(n + 1):
        row = [F(K(j, i), d ** n) - (1 if i == j else 0) for i in unk]
        rows.append(row); rhs.append(-(F(K(j, 0), d ** n) - (1 if j == 0 else 0)))
    A = np.array([[float(v) for v in r] for r in rows]); b = np.array([float(v) for v in rhs])
    sol = np.linalg.lstsq(A, b, rcond=None)[0]
    res = [1.0] + [0.0] * h + list(sol)
    return [round(v) if abs(v - round(v)) < 1e-6 else v for v in res]

def run(kind, n, delta, mode, solver='CLARABEL'):
    model = site_model(kind); T = model['T']; N = model['N']
    D = (2 if kind == 'qubit' else 4) ** n   # sum_a Gamma_aa = d^n... (in qubit units: 2^(#qubits))
    ms = list(compositions(n, T))
    anti = model['anti']
    def wa(m): return n - m[0] - m[1]
    def wb(m): return n - m[0] - m[2]
    def wc(m): return n - m[0] - m[3]
    def cnt(m):
        c = math.factorial(n)
        for t in range(T): c //= math.factorial(m[t])
        for t in range(T): c *= N[t] ** m[t]
        return c
    def canon(m):
        if mode == 'full':
            mid = tuple(sorted(m[1:4]))
        else:  # Lovasz (145): only Gamma symmetric (t1<->t2) and Gamma_x0 = Gamma_xx
            mid = tuple(sorted(m[1:3])) + (m[3],)
            if sum(m[4:]) == 0 and sum(1 for v in m[1:4] if v) <= 1:   # (x,0)/(0,x)-only -> diag rep
                mid = (0, 0, n - m[0])
        return (m[0],) + mid + m[4:]
    def zero(m):
        if sum(m[t] for t in anti) % 2: return True
        return any(1 <= w < delta for w in (wa(m), wb(m), wc(m)))
    reps = sorted({canon(m) for m in ms if not zero(m)})
    vid = {r: i for i, r in enumerate(reps)}
    y = cp.Variable(len(reps))   # y_r = cnt(r) x_r / D (normalised orbit sums)
    def xv(m):
        return None if zero(m) else y[vid[canon(m)]] * (D / cnt(canon(m)))
    diag = lambda w: tuple([n - w, 0, 0, w] + [0] * (T - 4))
    cons = []
    # variable z_m = x_m (raw Gamma value); y_m = cnt(m) x_m / D used for linear constraints
    cons.append(xv(diag(0)) == 1)
    if mode == 'lovasz':
        cons.append(sum(cnt(diag(w)) * xv(diag(w)) for w in range(n + 1) if xv(diag(w)) is not None) == D)
    else:
        A = ame_enumerator(n, 2 if kind == 'qubit' else 4)
        print('enumerator A_j =', A)
        for w in range(n + 1):
            if xv(diag(w)) is not None:
                cons.append(cnt(diag(w)) * xv(diag(w)) == A[w])
        # projector Eq. (64): sum_b Gamma_ab = D Gamma_aa, averaged over a of weight w
        for w in range(n + 1):
            if xv(diag(w)) is None: continue
            terms = [cnt(m) * xv(m) for m in ms if wa(m) == w and xv(m) is not None]
            cons.append(sum(terms) / D == cnt(diag(w)) * xv(diag(w)))
    lam = cp.Variable()
    bl = blocks(model, n)
    for lab, Mx in bl:
        k = len(Mx)
        coef = defaultdict(lambda: np.zeros((k, k)))
        for a in range(k):
            for b in range(k):
                for m, v in Mx[a][b].items():
                    if not zero(m):
                        coef[vid[canon(m)]][a, b] += v
        # normalise each block by the largest coefficient so lambda is comparable across blocks
        if not coef: continue
        scale = max(np.abs(C * D / cnt(reps[i])).max() for i, C in coef.items())
        Mb = sum(y[i] * (C * D / cnt(reps[i]) / scale) for i, C in coef.items())
        Ms = (Mb + Mb.T) / 2
        cons.append(Ms + lam * np.eye(k) >> 0)
    cons.append(lam >= 0)
    prob = cp.Problem(cp.Minimize(lam), cons)
    print(f'{kind} n={n} delta={delta} mode={mode}: {len(reps)} free-ish vars, {len(bl)} blocks, max block {max(len(M) for _, M in bl)}')
    opts = dict(tol_gap_abs=1e-12, tol_gap_rel=1e-12, tol_feas=1e-12, max_iter=500) if solver == 'CLARABEL' else dict(eps=1e-9, max_iters=200000)
    prob.solve(solver=solver, verbose=False, **opts)
    # report min eigenvalue of each (normalised) block at the margin solution
    mins = [np.linalg.eigvalsh(c.args[0].value - lam.value * np.eye(c.args[0].shape[0])).min() for c in cons if isinstance(c, cp.constraints.PSD)]
    print('  min eigenvalue over blocks at eps*-solution, before shift:', min(mins))
    print('margin SDP: status', prob.status, ' eps* = min shift making all normalised blocks PSD =', lam.value)
    feas = cp.Problem(cp.Minimize(0), [c for c in cons if c is not cons[-1]] + [lam == 0])
    feas.solve(solver=solver, **opts)
    print('feasibility SDP (eps=0): status', feas.status)
    return prob, lam.value

if __name__ == '__main__':
    if sys.argv[1] == 'test':
        test()
    else:
        kind, n, delta, mode = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
        solver = sys.argv[5] if len(sys.argv) > 5 else 'CLARABEL'
        run(kind, n, delta, mode, solver)

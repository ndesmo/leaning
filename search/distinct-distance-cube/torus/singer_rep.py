"""E3: Singer planar difference set D (q prime, q+1 points mod v=q^2+q+1), all multipliers t,
'stretched' by changing the q+1 cyclic gaps by e_i (sum |e_i| <= R) into Z_M (M = v + sum e even),
then optionally lifted by one extra cut (Z_M x P1: distance = circ + [colours differ]).
Reports the least cost found: M/2 (plain) or M/2+1 (lifted) for m = q+1 (and m = q by
deleting a point).  Usage: python singer_rep.py q R"""
import sys, itertools, numpy as np, numba as nb
from math import comb, gcd
from cyc_half_L import L

def singer(p):
    # find monic cubic x^3 + a x^2 + b x + c primitive over F_p (theta = x has order p^3-1)
    v = p*p + p + 1; N = p**3 - 1
    def mul(u, w, f):
        r = [0]*5
        for i in range(3):
            for j in range(3): r[i+j] = (r[i+j] + u[i]*w[j]) % p
        for k in (4, 3):   # reduce x^k = -(a x^{k-1} + b x^{k-2} + c x^{k-3})
            c0 = r[k]
            if c0:
                r[k] = 0; r[k-1] = (r[k-1] - c0*f[2]) % p; r[k-2] = (r[k-2] - c0*f[1]) % p; r[k-3] = (r[k-3] - c0*f[0]) % p
        return r[:3]
    for a in range(p):
        for b in range(p):
            for c in range(1, p):
                f = (c, b, a)   # x^3 + a x^2 + b x + c
                cur = [1, 0, 0]; pw = []
                ok = True
                for i in range(N):
                    pw.append(cur)
                    cur = mul(cur, [0, 1, 0], f)
                    if cur == [1, 0, 0] and i + 1 < N: ok = False; break
                if not ok: continue
                D = sorted(i for i in range(v) if pw[i][2] == 0)
                assert len(D) == p + 1
                return D, v
    raise ValueError

@nb.njit(cache=True)
def plain_ok(A, M):
    m = len(A); used = np.zeros(M//2 + 2, np.int8)
    for i in range(m):
        for j in range(i+1, m):
            r = (A[j] - A[i]) % M; d = min(r, M - r)
            if d == 0 or used[d]: return False
            used[d] = 1
    return True

@nb.njit(cache=True)
def lift_ok(A, M):
    """exists colouring c (c[0]=0) with circ + [c_i != c_j] all distinct and >0"""
    m = len(A); maxd = M//2 + 2
    Dm = np.zeros((m, m), np.int64)
    for i in range(m):
        for j in range(m):
            r = (A[j] - A[i]) % M; Dm[i, j] = min(r, M - r)
    used = np.zeros(maxd + 1, np.int8)
    col = np.zeros(m, np.int64); tried = np.zeros(m, np.int64)
    k = 1; tried[1] = -1
    while k >= 1:
        if k == m: return True
        # undo previous attempt at level k
        if tried[k] >= 0:
            c = tried[k]
            for i in range(k):
                used[Dm[i, k] + (1 if col[i] != c else 0)] = 0
        c = tried[k] + 1
        placed = False
        while c <= 1:
            ok = True; i = 0
            for i in range(k):
                d = Dm[i, k] + (1 if col[i] != c else 0)
                if d == 0 or used[d]: ok = False; break
                used[d] = 1
            if ok:
                col[k] = c; tried[k] = c; k += 1
                if k < m: tried[k] = -1
                placed = True; break
            for j in range(i):
                used[Dm[j, k] + (1 if col[j] != c else 0)] = 0
            c += 1
        if not placed:
            tried[k] = -1; k -= 1
    return False

def stretch_vectors(n, R):
    yield ()
    for s in range(1, R+1):
        for pos in itertools.combinations_with_replacement(range(n), s):
            for signs in itertools.product((1, -1), repeat=s):
                e = {}
                for p_, sg in zip(pos, signs): e[p_] = e.get(p_, 0) + sg
                if any(e[k] == 0 for k in e): continue
                # canonical: signs non-increasing within equal positions
                if any(pos[i] == pos[i+1] and signs[i] != signs[i+1] for i in range(s-1)): continue
                yield tuple(sorted(e.items()))

if __name__ == '__main__':
    q = int(sys.argv[1]); R = int(sys.argv[2]); dropmode = len(sys.argv) > 3
    D, v = singer(q)
    ts = sorted({min((t * q**k) % v for k in range(3)) for t in range(1, v) if gcd(t, v) == 1})
    best = {}
    for t in ts:
        Dt = sorted((t*x) % v for x in D)
        gaps = [(Dt[(i+1) % len(Dt)] - Dt[i]) % v for i in range(len(Dt))]
        for e in stretch_vectors(len(gaps), R):
            g = gaps[:]
            for k, d in e: g[k] += d
            if min(g) <= 0: continue
            M = sum(g)
            if M % 2: continue
            A = np.array([0] + list(np.cumsum(g[:-1])), np.int64)
            sets = [A] if not dropmode else [A] + [np.delete(A, i) for i in range(len(A))]
            for S in sets:
                m = len(S)
                for cost, okf in ((M//2, plain_ok), (M//2 + 1, lift_ok)):
                    if cost < best.get(m, (10**9,))[0] and okf(S, M):
                        best[m] = (cost, t, e, M, [int(x) for x in S])
    for m in sorted(best):
        c = best[m]
        print(f"q={q} m={m} C={comb(m,2)} L={L(m)} best_cost={c[0]} excessC={c[0]-comb(m,2)} excessL={c[0]-L(m)} t={c[1]} e={c[2]} M={c[3]} A={c[4]}", flush=True)

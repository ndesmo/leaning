"""Validation of real_lp.py.
(1) Per-qubit weights: for random real pure states on 6 qubits, compare tr[(rho(x)rho) (x)_q X_q]
    computed by brute-force einsum with sum_P prod_q w(X_q, class P_q) c_P^2.
(2) Y-parity: c_P = 0 for every Pauli with odd #Y on a random real state.
(3) End to end: real MDS-code AME states AME(4,4), 2-uniform(5,4), AME(6,4) (hexacode), and
    AME(5,2)/AME(6,2) graph-type states are plugged (symmetrised) into every LP row.
Usage: python validate_real.py
"""
import itertools, numpy as np
from real_lp import LP, W

rng = np.random.default_rng(1)

def paulis_c2(psi, nq):
    """c_P^2 for all Paulis; returns array indexed [x,z] (ints) of |<psi|X^x Z^z|psi>|^2."""
    N = 2 ** nq; out = np.zeros((N, N))
    j = np.arange(N)
    for x in range(N):
        f = np.conj(psi[j ^ x]) * psi
        # Walsh-Hadamard: sum_j (-1)^{z.j} f_j
        h = f.copy().reshape((2,) * nq)
        for ax in range(nq):
            a = np.take(h, 0, axis=ax); b = np.take(h, 1, axis=ax)
            h = np.stack([a + b, a - b], axis=ax)
        out[x] = np.abs(h.reshape(N)) ** 2
    return out

def bits(v, nq):  # qubit 0 = most significant (matches reshape order)
    return [(v >> (nq - 1 - q)) & 1 for q in range(nq)]

def cls(x, z, nq):
    bx, bz = bits(x, nq), bits(z, nq)
    return tuple(0 if (a, b) == (0, 0) else (2 if (a, b) == (1, 1) else 1) for a, b in zip(bx, bz))

def X4(op):
    I = np.eye(4); F = np.zeros((4, 4)); K = np.zeros((4, 4))
    for a in range(2):
        for b in range(2):
            F[2 * a + b, 2 * b + a] = 1
    for a in range(2):
        for b in range(2):
            K[3 * a, 3 * b] = 1
    M = {'I': I, 'F': F, 'K': K, 'O': K / 2, 'S': (I + F) / 2 - K / 2, 'A': (I - F) / 2}
    return M[op].reshape(2, 2, 2, 2)  # [c,d,a,b]

def check1():
    nq = 6; worst = 0
    for trial in range(3):
        psi = rng.normal(size=2 ** nq); psi /= np.linalg.norm(psi)
        c2 = paulis_c2(psi, nq)
        # Y parity
        for x in range(2 ** nq):
            for z in range(2 ** nq):
                if bin(x & z).count('1') % 2 == 1:
                    worst = max(worst, c2[x, z])
        r = psi.reshape((2,) * nq)
        for t in range(20):
            ops = [rng.choice(list('IFKOSA')) for _ in range(nq)]
            # brute force: sum psi_a psi_c* psi_b psi_d* X[(c,d),(a,b)]
            L = 'abcdefghijklmnopqrstuvwx'
            A, C, B, D = L[0:6], L[6:12], L[12:18], L[18:24]
            sub = [A, C, B, D] + [C[q] + D[q] + A[q] + B[q] for q in range(nq)]
            val = np.einsum(','.join(sub) + '->', r, r, r, r, *[X4(o) for o in ops], optimize=True)
            pred = 0.0
            for x in range(2 ** nq):
                for z in range(2 ** nq):
                    if c2[x, z] < 1e-15: continue
                    w = 1.0
                    for o, k in zip(ops, cls(x, z, nq)):
                        w *= W[o][k] / 4
                    pred += w * c2[x, z]
            assert abs(val - pred) < 1e-9, (ops, val, pred)
    print('(1) weights OK on 60 random tests; (2) max c_P^2 over odd-Y Paulis:', worst)

# GF(4): 0,1,w,w^2 -> 0,1,2,3 ; addition XOR
MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
def code_state(G):
    k, n = len(G), len(G[0]); psi = np.zeros(4 ** n)
    for msg in itertools.product(range(4), repeat=k):
        cw = [0] * n
        for i in range(n):
            for j in range(k):
                cw[i] ^= MUL[msg[j]][G[j][i]]
        idx = 0
        for s in cw: idx = idx * 4 + s
        psi[idx] = 1
    return psi / np.linalg.norm(psi)

def check3(psi, n, m, name):
    nq = n * m; c2 = paulis_c2(psi, nq); L = LP(n, m, True)
    tot = np.zeros(len(L.vars)); cnt = np.zeros(len(L.vars))
    N = 2 ** nq; xs = np.arange(N)[:, None]; zs = np.arange(N)[None, :]
    code = np.zeros((N, N), dtype=np.int64)
    for q in range(nq):
        bx = (xs >> (nq - 1 - q)) & 1; bz = (zs >> (nq - 1 - q)) & 1
        c = np.where((bx == 1) & (bz == 1), 2, np.where((bx | bz) == 1, 1, 0))
        code = code * 3 + c
    accv = np.bincount(code.ravel(), weights=c2.ravel(), minlength=3 ** nq)
    acc = {sig: accv[i] for i, sig in enumerate(itertools.product(range(3), repeat=nq))}
    for sig in itertools.product(range(3), repeat=nq):
        typ = [0] * L.T
        for s in range(n):
            typ[L.stidx[tuple(sorted(sig[s * m:(s + 1) * m]))]] += 1
        i = L.vidx[tuple(typ)]; tot[i] += acc.get(sig, 0); cnt[i] += 1
    y = tot / cnt
    eq, ub, zero = L.build()
    e = max(abs(sum(float(a) * b for a, b in zip(r, y))) / max(abs(float(a)) for a in r) for r in eq)
    u = min(sum(float(a) * b for a, b in zip(r, y)) / max(abs(float(a)) for a in r) for r in ub)
    z = max(y[L.vidx[v]] for v in zero)
    print(f'(3) {name}: y0={y[L.vidx[(n,)+(0,)*(L.T-1)]]:.6f}  max|eq|={e:.2e}  min ub={u:.2e}  max zero-var={z:.2e}')

def graph_state(n, edges):
    psi = np.zeros(2 ** n)
    for v in range(2 ** n):
        b = bits(v, n); psi[v] = (-1) ** sum(b[i] * b[j] for i, j in edges)
    return psi / np.linalg.norm(psi)

if __name__ == '__main__':
    check1()
    check3(code_state([[1, 0, 1, 1], [0, 1, 1, 2]]), 4, 2, 'AME(4,4) from [4,2,3]_4')
    check3(code_state([[1, 0, 1, 1, 1], [0, 1, 1, 2, 3]]), 5, 2, '2-uniform(5,4) from [5,2,4]_4')
    check3(code_state([[1, 0, 0, 1, 2, 2], [0, 1, 0, 2, 1, 2], [0, 0, 1, 2, 2, 1]]), 6, 2, 'AME(6,4) hexacode')
    check3(graph_state(5, [(i, (i + 1) % 5) for i in range(5)]), 5, 1, 'AME(5,2) ring graph')
    check3(graph_state(6, [(0,1),(1,2),(2,3),(3,4),(4,0),(0,5),(1,5),(2,5),(3,5),(4,5)]), 6, 1, 'AME(6,2) wheel graph')

"""Calibration of the twisted cut-trace identity on AME(4,3) and AME(6,2):
search symmetries g = (Q_1 x ... x Q_n) P_pi with Q_i permutation matrices (AME(4,3)) and verify
  tr(g_Tc^k) = w^k conj(tr(g_T^k))   for every g-invariant balanced cut T and all k."""
import itertools, numpy as np
from calibrate import permute, ctype, find_graph_ame
from classify import test

def kron(ms):
    out = np.eye(1)
    for m in ms: out = np.kron(out, m)
    return out

def perm_op(p, legs, d):
    """matrix of P_{p restricted to legs} on (C^d)^{len(legs)}; p maps legs to legs"""
    m = len(legs); D = d**m; M = np.zeros((D, D))
    idx = {l: k for k, l in enumerate(legs)}
    for s in itertools.product(range(d), repeat=m):
        t = [0]*m
        for k, l in enumerate(legs): t[idx[p[l]]] = s[k]
        M[np.ravel_multi_index(t, (d,)*m), np.ravel_multi_index(s, (d,)*m)] = 1
    return M

def check(psi, n, d, locals_list, name):
    found = {}; ident_ok = True; checks = 0
    for p in itertools.permutations(range(n)):
        if list(p) == list(range(n)): continue
        phi = permute(psi, n, d, p).reshape([d]*n)
        for Qs in locals_list:
            t = phi
            for i, Q in enumerate(Qs): t = np.moveaxis(np.tensordot(Q, t, axes=([1], [i])), 0, i)
            ov = np.vdot(psi, t.reshape(-1))
            if abs(abs(ov) - 1) > 1e-8: continue
            w = ov
            found.setdefault(ctype(p), 0); found[ctype(p)] += 1
            for T in itertools.combinations(range(n), n//2):
                if set(p[t] for t in T) != set(T): continue
                Tc = [i for i in range(n) if i not in T]
                gT = kron([Qs[i] for i in T]) @ perm_op(p, list(T), d)
                gC = kron([Qs[i] for i in Tc]) @ perm_op(p, Tc, d)
                for k in range(1, 13):
                    lhs = np.trace(np.linalg.matrix_power(gC, k)); rhs = w**k*np.conj(np.trace(np.linalg.matrix_power(gT, k)))
                    checks += 1
                    if abs(lhs - rhs) > 1e-6: ident_ok = False
    print(name, "symmetry types found (count):", dict(sorted(found.items())))
    print("   pure-excluded types realised with twist:", [ct for ct in found if test(ct, n, d)[0]])
    print("   cut-trace identity holds in all", checks, "checks:", ident_ok)

if __name__ == "__main__":
    d = 3; psi = np.zeros(81, complex)
    for i in range(3):
        for j in range(3): psi[np.ravel_multi_index((i, j, (i+j)%3, (i+2*j)%3), (3,)*4)] = 1/3
    pm = [np.eye(3)[list(q)] for q in itertools.permutations(range(3))]
    check(psi, 4, 3, list(itertools.product(pm, repeat=4)), "AME(4,3), permutation-matrix twists")
    psi6 = find_graph_ame(6, 2)
    I = np.eye(2); X = np.array([[0,1],[1,0]]); Z = np.diag([1,-1]); H = np.array([[1,1],[1,-1]])/np.sqrt(2)
    S = np.diag([1,1j])
    cl = [I, X, Z, X@Z, H, S, H@S, S@H]  # a few local Cliffords (not the full group)
    check(psi6, 6, 2, list(itertools.product([I, X, Z, X@Z], repeat=6)), "AME(6,2), Pauli twists")

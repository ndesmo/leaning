"""Calibration: find all pure (and Weyl-Pauli-twisted) leg-permutation symmetries of known AME states
and check them against classify.py's predictions and the cut-trace identity."""
import itertools, numpy as np
from classify import test, cycles

def ctype(p): return tuple(sorted((len(c) for c in cycles(list(p), range(len(p)))), reverse=True))

def permute(psi, n, d, p):
    """(P_p psi): leg i of input goes to leg p[i] of output"""
    t = psi.reshape([d]*n)
    inv = np.argsort(p)
    return np.transpose(t, inv).reshape(-1)

def is_ame(psi, n, d, tol=1e-9):
    t = psi.reshape([d]*n)
    for S in itertools.combinations(range(n), n//2):
        Sc = [i for i in range(n) if i not in S]
        M = np.transpose(t, list(S)+Sc).reshape(d**(n//2), -1)
        if np.abs(M @ M.conj().T - np.eye(d**(n//2))/d**(n//2)).max() > tol: return False
    return True

def graph_state(n, d, A):
    s = np.array(list(itertools.product(range(d), repeat=n)))
    ph = np.einsum('ki,ij,kj->k', s, np.triu(A, 1), s) % d
    return np.exp(2j*np.pi*ph/d)/np.sqrt(d**n)

def find_graph_ame(n, d, seed=0, tries=20000):
    rng = np.random.default_rng(seed)
    for _ in range(tries):
        A = np.triu(rng.integers(0, d, (n, n)), 1); A = A + A.T
        psi = graph_state(n, d, A)
        if is_ame(psi, n, d): return psi
    raise RuntimeError

def weyl_overlaps(psi, phi, n, d):
    """max_E |<psi| E phi>| over Weyl operators E = X^a Z^b (all legs)"""
    s = np.array(list(itertools.product(range(d), repeat=n)))
    best = 0; arg = None
    T = phi.reshape([d]*n)
    for a in itertools.product(range(d), repeat=n):
        shifted = np.roll(T, shift=a, axis=tuple(range(n))).reshape(-1)  # (X^a phi)
        # <psi| Z^b X^a phi> = sum_s conj psi(s) w^{b.s} (X^a phi)(s)  -> DFT
        f = (psi.conj()*shifted).reshape([d]*n)
        F = np.fft.fftn(f) # sum_s f(s) e^{-2pi i k.s/d}; |.| same as with +
        m = np.abs(F).max()
        if m > best: best, arg = m, a
    return best

def cut_trace_check(n, d, g_full):
    """verify tr(g_Tc^k) = w^k conj tr(g_T^k) only meaningful for factorised g; skipped"""

def run(name, psi, n, d, twisted=True):
    assert is_ame(psi, n, d), name
    pure, tw = {}, {}
    for p in itertools.permutations(range(n)):
        if list(p) == list(range(n)): continue
        phi = permute(psi, n, d, p)
        ov = np.vdot(psi, phi)
        ct = ctype(p)
        if abs(abs(ov) - 1) < 1e-8:
            pure.setdefault(ct, set()).add(round(float(np.angle(ov)/(2*np.pi)) % 1, 4))
        elif twisted and abs(weyl_overlaps(psi, phi, n, d) - 1) < 1e-8:
            tw.setdefault(ct, 0); tw[ct] = tw[ct] + 1
    print(f"== {name}: pure-permutation symmetry types (omega as fraction of 2pi):")
    bad = False
    for ct, om in sorted(pure.items()):
        ex, why, allowed = test(ct, n, d)
        flag = "OK" if not ex and all(any(abs(float(w)-o) < 1e-3 or abs(float(w)-o-1)<1e-3 for w in allowed) for o in om) else "CONTRADICTS CLASSIFIER"
        bad |= flag != "OK"
        print("  ", ct, sorted(om), flag)
    if twisted:
        print("   Weyl-Pauli-twisted only (not pure) types, count:", dict(sorted(tw.items())),
              " [pure-excluded among them:", [ct for ct in tw if test(ct, n, d)[0]], "]")
    return bad

if __name__ == "__main__":
    bad = False
    # AME(4,3): |i,j,i+j,i+2j>
    d = 3; psi = np.zeros(81, complex)
    for i in range(3):
        for j in range(3): psi[np.ravel_multi_index((i, j, (i+j)%3, (i+2*j)%3), (3,)*4)] = 1/3
    bad |= run("AME(4,3) |i,j,i+j,i+2j>", psi, 4, 3)
    # AME(4,4) over GF(4): |i,j,i+j,i+a j>
    mul = np.array([[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]])
    psi = np.zeros(256, complex)
    for i in range(4):
        for j in range(4): psi[np.ravel_multi_index((i, j, i^j, i^mul[2, j]), (4,)*4)] = 1/4
    bad |= run("AME(4,4) GF(4) Latin", psi, 4, 4)
    # AME(6,2) graph state (random search), AME(6,3) graph state
    psi6 = find_graph_ame(6, 2)
    bad |= run("AME(6,2) graph state", psi6, 6, 2)
    psi63 = find_graph_ame(6, 3, seed=1, tries=200000)
    bad |= run("AME(6,3) graph state", psi63, 6, 3, twisted=False)
    # AME(6,4) = AME(6,2) (x) AME(6,2) (legs paired), pure perms only
    t = np.einsum('abcdef,ghijkl->agbhcidjekfl', psi6.reshape([2]*6), psi6.reshape([2]*6))
    bad |= run("AME(6,4)=AME(6,2)^2", t.reshape(-1), 6, 4, twisted=False)
    print("ANY CONTRADICTION:", bad)

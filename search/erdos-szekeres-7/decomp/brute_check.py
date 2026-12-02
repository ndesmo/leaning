"""Independent brute-force decomposability (all 2^n partitions, direct definition) to cross-check
decomp.top_partitions. Usage: python brute_check.py file N [maxlines]"""
import sys, itertools
from functools import lru_cache
from decomp import chi_fn, make_checker
from directions import enumerate_cuts, order_from_cut, relabeled_sig

def brute_dec(sig, N):
    chi = chi_fn(sig)
    def above(r, p, q):  # p<q in x-order
        return chi(p, q, r) == 1
    @lru_cache(maxsize=None)
    def dec(P):
        if len(P) == 1: return True
        P = list(P)
        for mask in range(1, 2 ** len(P) - 1):
            A = tuple(P[i] for i in range(len(P)) if mask >> i & 1)
            B = tuple(P[i] for i in range(len(P)) if not mask >> i & 1)
            ok = all(above(r, p, q) for p, q in itertools.combinations(A, 2) for r in B) and \
                 all(not above(r, p, q) for p, q in itertools.combinations(B, 2) for r in A)
            if ok and dec(A) and dec(B): return True
        return False
    return dec(tuple(range(N)))

if __name__ == '__main__':
    fn, N = sys.argv[1], int(sys.argv[2]); lim = int(sys.argv[3]) if len(sys.argv) > 3 else 10 ** 9
    trip = list(itertools.combinations(range(N), 3))
    bad = 0; n = 0
    for line in open(fn):
        if n >= lim: break
        f = line.split(); bits = f[-1]
        sig = {t: bits[i] == '1' for i, t in enumerate(trip)}
        x = brute_dec(sig, N)
        if x != (f[0] == '1'): bad += 1
        # any direction, brute force
        good = sum(brute_dec(relabeled_sig(sig, N, order_from_cut(T, N)), N) for T in enumerate_cuts(sig, N))
        if good != int(f[1]): bad += 1
        n += 1
    print('checked', n, 'mismatches', bad)


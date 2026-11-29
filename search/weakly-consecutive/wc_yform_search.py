"""Exhaustive WCS search through the single-residue form (notes A6.4): sigma is a WCS of length k
iff sigma(i) = lambda(Y + i) for an integer Y, lambda(N) = lcm{m in [k] : m | N}.  Y is chosen
prime by prime (Y mod q^e, q^e the largest power of q that is <= k); at each stage the partial
values P(i) = prod_{q done} q^min(v_q(Y+i), e_q) must be <= k and their multiset must equal the
multiset of the done-prime parts of 1..k (necessary for a permutation).  Leaves are checked
directly against Def. 1.1 (pairwise test gcd(sigma(i), |i-j|) | sigma(j)).
[numerical, Python, not Lean]; the Y-form itself is [own argument, unreviewed] (A6.4).

Run: python -I search/weakly-consecutive/wc_yform_search.py count K1 K2   (N(k) for K1 <= k <= K2,
         and the number of WCS with an interior 1)
     python -I search/weakly-consecutive/wc_yform_search.py interior k [k ...]   (interior-1 WCS only)
"""
from collections import Counter
from math import gcd
import sys
import time


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def vq(n, q, cap):
    c = 0
    while c < cap and n % q == 0:
        n //= q
        c += 1
    return c


def is_wcs(seq):
    k = len(seq)
    for i in range(k):
        for j in range(i + 1, k):
            g = gcd(seq[i], j - i)
            if seq[j] % g:
                return False
            g = gcd(seq[j], j - i)
            if seq[i] % g:
                return False
    return True


def search(k, interior_only):
    ps = primes_upto(k)
    exps = []
    for q in ps:
        e = 1
        while q ** (e + 1) <= k:
            e += 1
        exps.append(e)
    # target multisets of done-prime parts after each stage
    targets = []
    parts = [1] * (k + 1)
    for q, e in zip(ps, exps):
        for v in range(1, k + 1):
            parts[v] *= q ** vq(v, q, e)
        targets.append(Counter(parts[1:]))
    out = []

    def rec(idx, P):
        if idx == len(ps):
            seq = P[1:]
            if sorted(seq) == list(range(1, k + 1)) and is_wcs(seq):
                if not interior_only or (seq[0] != 1 and seq[-1] != 1):
                    out.append(seq)
            return
        q, e = ps[idx], exps[idx]
        Q = q ** e
        for y in range(Q):
            if any((y % q ** j) + (k % q ** j) >= q ** j for j in range(1, e + 1)):
                continue
            NP = P[:]
            bad = False
            for i in range(1, k + 1):
                c = vq(y + i, q, e)
                if c:
                    NP[i] *= q ** c
                    if NP[i] > k:
                        bad = True
                        break
            if bad:
                continue
            if Counter(NP[1:]) != targets[idx]:
                continue
            rec(idx + 1, NP)

    rec(0, [1] * (k + 1))
    return out


if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "count":
        for k in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            t = time.time()
            sols = search(k, False)
            inter = [s for s in sols if s[0] != 1 and s[-1] != 1]
            print(f"k={k}: N={len(sols)} interior={len(inter)} ({time.time() - t:.1f}s)", flush=True)
    else:
        for k in [int(a) for a in sys.argv[2:]]:
            t = time.time()
            inter = search(k, True)
            print(f"k={k}: WCS with interior 1: {len(inter)} {inter[:2]} ({time.time() - t:.1f}s)",
                  flush=True)

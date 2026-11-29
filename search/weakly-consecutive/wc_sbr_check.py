"""Checks for notes/weakly-consecutive.md, A7.6 (issue #68): k = s^b * r, r, s distinct primes.
[numerical, Python, not Lean]

For each (s, b, r) given:
 1. cases: the (alpha, i0, pos(k)) left by steps 1-5 of A7.6 for an interior 1 with
    sigma(1) = s^alpha, sigma(k) = r (pure arithmetic: i0 in [1, s^b], i0 = 1 mod s^alpha,
    i0 != 1 mod s^(alpha+1) if alpha < b, pos(k) in {i0, i0 + k - s^b} divisible by r).
    A7.6 (i) says the list is empty when r > s^b.
 2. step 3 in general form (no interior 1 assumed): on every WCS of length k (found with
    wc_yform_search.py), the values s^b and k sit at the first and last points of T_{s^b}.
 3. the number of WCS of length k with an interior 1 (expected 0).

Run: python -I search/weakly-consecutive/wc_sbr_check.py s b r [r ...]
     e.g. python -I search/weakly-consecutive/wc_sbr_check.py 2 3 3 5 7 11 13
"""
import importlib.util
import os
import sys
import time

_here = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("wc_yform_search",
                                               os.path.join(_here, "wc_yform_search.py"))
yf = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(yf)


def cases(s, b, r):
    k, S = s ** b * r, s ** b
    out = []
    for alpha in range(1, b + 1):
        for i0 in range(1, S + 1):
            if (i0 - 1) % s ** alpha:
                continue
            if alpha < b and (i0 - 1) % s ** (alpha + 1) == 0:
                continue
            for pk in (i0, i0 + k - S):
                if pk % r == 0:
                    out.append((alpha, i0, pk))
    return out


if __name__ == "__main__":
    s, b = int(sys.argv[1]), int(sys.argv[2])
    for r in [int(a) for a in sys.argv[3:]]:
        k, S = s ** b * r, s ** b
        t = time.time()
        sols = yf.search(k, False)
        step3 = True
        for seq in sols:
            T = [i for i in range(1, k + 1) if seq[i - 1] % S == 0]
            if {seq[T[0] - 1], seq[T[-1] - 1]} != {S, k}:
                step3 = False
        inter = [q for q in sols if q[0] != 1 and q[-1] != 1]
        print(f"k={k} (s={s}, b={b}, r={r}): cases (alpha, i0, pos(k)) after steps 1-5: "
              f"{cases(s, b, r)}; N(k)={len(sols)}, step 3 holds on all: {step3}, "
              f"interior-1 WCS: {len(inter)} ({time.time() - t:.1f}s)", flush=True)

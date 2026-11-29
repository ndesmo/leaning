"""Numerical sanity check of Lemma M (multiplier lemma for units): if A (+) C = Z_N then
uA (+) C = Z_N for every unit u.  Exhaustive over all factorizations with 0 in A and 0 in C,
1 < |A| < N, for N <= NMAX (default 24); plus the explicit Z72 and Z225 pairs found in this pass."""
import sys, itertools
from math import gcd

def is_fact(A, C, N):
    return sorted((a + c) % N for a in A for c in C) == list(range(N))

def complements(A, N):
    """All C with 0 in C and A (+) C = Z_N (backtracking on the smallest uncovered element)."""
    k = N // len(A); out = []
    def rec(C, cov):
        if len(C) == k:
            out.append(tuple(sorted(C))); return
        z = next(i for i in range(N) if not cov[i])
        for a in A:
            c = (z - a) % N
            if c in C: continue
            if c < max(C) and len(C) > 0:   # canonical order: add elements increasingly? not valid; use set dedupe
                pass
            S = [(x + c) % N for x in A]
            if all(not cov[s] for s in S):
                for s in S: cov[s] = True
                rec(C | {c}, cov)
                for s in S: cov[s] = False
    cov = [False] * N
    for a in A: cov[a % N] = True
    rec(frozenset([0]), cov)
    return set(out)

def main():
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    tot = 0
    for N in range(2, NMAX + 1):
        units = [u for u in range(1, N) if gcd(u, N) == 1]
        for k in range(2, N):
            if N % k: continue
            for rest in itertools.combinations(range(1, N), k - 1):
                A = (0,) + rest
                for C in complements(A, N):
                    assert is_fact(A, C, N)
                    for u in units:
                        assert is_fact([u * a % N for a in A], C, N), (N, A, C, u)
                    tot += 1
        print(f"N<={N}: {tot} factorizations checked", flush=True)
    extra = [
        (72, [0, 8, 16, 18, 26, 34], [0, 1, 5, 6, 12, 25, 29, 36, 42, 48, 49, 53]),
        (72, [0, 14, 16, 32, 54, 70], [0, 6, 13, 17, 30, 36, 37, 41, 42, 61, 65, 66]),
        (225, [0, 17, 18, 21, 23, 35, 52, 54, 58, 72, 74, 106, 131, 199, 220], list(range(0, 225, 15))),
        (225, [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70],
              [0, 3, 6, 9, 12, 75, 78, 81, 84, 87, 150, 153, 156, 159, 162]),
    ]
    for N, A, C in extra:
        assert is_fact(A, C, N)
        for u in range(1, N):
            if gcd(u, N) == 1:
                assert is_fact([u * a % N for a in A], C, N), (N, u)
                assert is_fact(A, [u * c % N for c in C], N), (N, u)
    print(f"explicit pairs OK; Lemma M holds on all {tot} factorizations + {len(extra)} explicit pairs")
    # negative control: a non-unit multiplier can fail
    A, C = [0, 1], [0, 2]
    assert is_fact(A, C, 4) and not is_fact([2 * a % 4 for a in A], C, 4)
    print("negative control (u=2 in Z4) fails as expected")

if __name__ == "__main__":
    main()

"""Pass 18: brute-force checks of the finite small-group facts used in THEOREM4.md.

Everything is checked directly from the definitions, with no Fourier/cyclotomic theory:
  * a factorization A (+) C = Z_N means every z in Z_N is a + c in exactly one way;
  * X is periodic iff X + g = X for some g != 0 in Z_N;
  * "X subset of pZ_N" means every element of X is divisible by p.

For each N in {9, 15, 25, 45, 75} we enumerate EVERY factorization A (+) C = Z_N with
1 < |C| <= |A| (all C containing 0 by brute force over subsets, all translation sets A by
exact-cover backtracking), and then check:

  (L2.4)  for every translate pair with 0 in A and 0 in C there is a prime p | N with
          A subset pZ_N or C subset pZ_N   [the instance of CM Lemma 2.4 used];
  (good)  A or C is periodic                [G75, G45, Lemma Zpq, Lemma 3(b) instances];
  (coset) if a factor of prime size is periodic it is a coset of the subgroup of that order;
  (L3b)   for N = p^2: one factor is a coset of pZ_N.
Separately (L3a): for N = p^2, every p-subset E with sum_{e in E} zeta_N^e = 0 is a coset of
pZ_N (checked with exact integer arithmetic in Z[zeta] via reduction mod Phi_N).

Usage: python small_groups.py [procs]      (default 6 worker processes)
"""
import itertools
import sys
from math import gcd


def primes_of(n):
    ps, d = [], 2
    while d * d <= n:
        if n % d == 0:
            ps.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        ps.append(n)
    return ps


def is_periodic(X, N):
    S = set(X)
    return any(all((x + g) % N in S for x in S) for g in range(1, N))


def is_coset_of_order(X, N, m):
    """X is a coset of the unique subgroup of order m of Z_N."""
    if len(X) != m:
        return False
    step = N // m
    x0 = min(X)
    return set(X) == {(x0 + step * i) % N for i in range(m)}


def all_translation_sets(C, N):
    """All A with A (+) C = Z_N (exact cover by translates of C; most-constrained-element first)."""
    full = (1 << N) - 1
    rot = []
    for t in range(N):
        m = 0
        for c in C:
            m |= 1 << ((c + t) % N)
        rot.append(m)
    # options[z] = translations t whose tile contains z
    options = [[(z - c) % N for c in C] for z in range(N)]
    out = []

    def rec(covered, chosen):
        if covered == full:
            out.append(tuple(sorted(chosen)))
            return
        best = None
        for z in range(N):
            if covered >> z & 1:
                continue
            opts = [t for t in options[z] if rot[t] & covered == 0]
            if not opts:
                return
            if best is None or len(opts) < len(best):
                best = opts
                if len(opts) == 1:
                    break
        for t in best:
            chosen.append(t)
            rec(covered | rot[t], chosen)
            chosen.pop()

    rec(0, [])
    return out


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def work(args):
    """Process all C = (0,) + rest for rest starting with first element f."""
    N, c, f = args
    ps = primes_of(N)
    stats = {}
    bad = []
    nper = 0
    for rest in itertools.combinations(range(f + 1, N), c - 2):
        C = (0, f) + rest
        if is_periodic(C, N):
            # E5: C is the subgroup of order c (0 in C); then C is inside rZ_N for every prime
            # r | N/c, so the Lemma 2.4 conclusion holds for every complement; and "A or C
            # periodic" holds. Check those two claims directly instead of enumerating the
            # (very many) complements A.
            assert is_prime(c)
            if not is_coset_of_order(C, N, c):
                bad.append(("coset", None, C))
            if not any(all(x % r == 0 for x in C) for r in ps):
                bad.append(("L2.4-periodicC", None, C))
            nper += 1
            continue
        for A in all_translation_sets(C, N):
            key = (len(A), len(C))
            st = stats.setdefault(key, [0, 0])
            st[0] += 1
            assert sorted((a + x) % N for a in A for x in C) == list(range(N))
            if not lemma24_ok(A, C, N, ps):
                bad.append(("L2.4", A, C))
            pA = is_periodic(A, N)
            if pA:
                st[1] += 1
            else:
                bad.append(("good", A, C))
            if is_prime(len(A)) and pA and not is_coset_of_order(A, N, len(A)):
                bad.append(("coset", A, C))
            if len(ps) == 1 and N == ps[0] ** 2:
                if not (is_coset_of_order(A, N, ps[0]) or is_coset_of_order(C, N, ps[0])):
                    bad.append(("L3b", A, C))
    return stats, bad, nper


def lemma24_ok(A, C, N, ps):
    # Translate A so that 0 in A: A - a. "A - a subset pZ" <=> A inside one class mod p.
    for a in A:
        A0 = [(x - a) % N for x in A]
        if not any(all(x % p == 0 for x in A0) or all(x % p == 0 for x in C) for p in ps):
            return False
    return True


def check_group(N, procs):
    """Every factorization A (+) C = Z_N with 1 < |C| <= |A| and 0 in C.
    C periodic: handled in work() without listing complements. C aperiodic: every complement A
    is listed and checked (it must be periodic)."""
    from multiprocessing import Pool
    tasks = []
    for c in range(2, N):
        if N % c or c * c > N:
            continue
        for f in range(1, N):
            tasks.append((N, c, f))
    stats, bad, nper = {}, [], 0
    with Pool(procs) as pool:
        for st, b, npc in pool.imap_unordered(work, tasks):
            for k, v in st.items():
                acc = stats.setdefault(k, [0, 0])
                acc[0] += v[0]
                acc[1] += v[1]
            bad += b
            nper += npc
    return stats, bad, nper


def cyclo_mod(N):
    """Return a function reducing an integer coefficient vector of length N modulo Phi_N."""
    # compute Phi_N by polynomial division of x^N - 1 by Phi_d for d | N, d < N
    def polymul(a, b):
        r = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                r[i + j] += x * y
        return r

    def polydiv(a, b):  # exact division, b monic
        a = a[:]
        q = [0] * (len(a) - len(b) + 1)
        for i in range(len(q) - 1, -1, -1):
            q[i] = a[i + len(b) - 1]
            for j, y in enumerate(b):
                a[i + j] -= q[i] * y
        assert all(v == 0 for v in a)
        return q

    cache = {}

    def phi(n):
        if n in cache:
            return cache[n]
        num = [-1] + [0] * (n - 1) + [1]
        for d in range(1, n):
            if n % d == 0:
                num = polydiv(num, phi(d))
        cache[n] = num
        return num

    P = phi(N)
    deg = len(P) - 1

    def red(vec):
        v = vec[:]
        for i in range(len(v) - 1, deg - 1, -1):
            c = v[i]
            if c:
                for j, y in enumerate(P):
                    v[i - deg + j] -= c * y
        return v[:deg]

    return red


def check_lemma3a(p):
    N = p * p
    red = cyclo_mod(N)
    zero_sets = []
    for E in itertools.combinations(range(N), p):
        vec = [0] * N
        for e in E:
            vec[e] += 1
        if not any(red(vec)):
            zero_sets.append(E)
    ok = all(is_coset_of_order(E, N, p) for E in zero_sets)
    return len(zero_sets), ok


def main():
    procs = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    allok = True
    for N in (9, 15, 25, 45, 75):
        stats, bad, nper = check_group(N, procs)
        print(f"Z{N}: small factor C (0 in C, 1<|C|<=|A|): {nper} periodic C (each the subgroup of "
              f"order |C|, inside some rZ_N); aperiodic C give these factorizations A(+)C:")
        for (a, c), (tot, pa) in sorted(stats.items()):
            print(f"   |A|={a:2d} |C|={c:2d}, C aperiodic: {tot:6d} factorizations, A periodic in {pa}")
        print(f"   violations (L2.4 / good / coset / L3b): {len(bad)}", flush=True)
        for b in bad[:5]:
            print("   BAD", b)
        allok &= not bad
    for p in (3, 5):
        n, ok = check_lemma3a(p)
        print(f"Lemma 3(a)=E6(a) in Z{p*p}: {n} subsets E of size {p} with Phi_{p*p} | E(x); all cosets of {p}Z: {ok}")
        allok &= ok
    print("ALL CHECKS PASSED" if allok else "SOME CHECK FAILED")
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())

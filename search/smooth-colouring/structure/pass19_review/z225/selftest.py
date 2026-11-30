"""Self-tests for goodcheck.py.

1. Negative control (the checker CAN report a violation): Z72 is not a good group.  The pair
   A = {0,8,16,18,26,34}, C = {0,1,5,6,12,25,29,36,42,48,49,53} is a factorization of Z72 with
   both factors aperiodic.  (a) verify() accepts it; (b) the SAT encoding with A pinned finds a C
   (SAT, re-verified); (c) the encoding with A pinned and C pinned to the known C is SAT.
2. Positive sanity: verify() rejects a periodic pair and a non-factorization.
3. The Phi_m | X encoding agrees with a floating-point evaluation of sum zeta_m^x on random and
   structured 15-subsets of Z225 (each X pinned by unit clauses, then solved).
4. The s1/s2 modes are not vacuous: dropping the aperiodicity of A, s1 and s2 on Z36 are SAT
   (they admit genuine factorizations).
"""
import cmath
import random
import sys

from pysat.solvers import Solver

import goodcheck as g


def solve(cls):
    with Solver(name="cadical153", bootstrap_with=cls) as s:
        r = s.solve()
        return r, (set(l for l in s.get_model() if l > 0) if r else None)


def main():
    N = 72
    A = [0, 8, 16, 18, 26, 34]
    C = [0, 1, 5, 6, 12, 25, 29, 36, 42, 48, 49, 53]
    assert g.verify(A, C, N, 6, 12), "known Z72 bad pair not accepted"
    f, a, c = g.build(N, 6, 12, "plain")
    cls = f.cls + [[a[x]] if x in A else [-a[x]] for x in range(N)]
    r, m = solve(cls)
    assert r
    C2 = [x for x in range(N) if c[x] in m]
    assert g.verify(A, C2, N, 6, 12)
    print("1b Z72, A pinned: SAT, C =", C2, "re-verified both aperiodic")
    r, _ = solve(cls + [[c[x]] if x in C else [-c[x]] for x in range(N)])
    assert r
    print("1c Z72, A and C pinned to the known pair: SAT")

    assert not g.verify([0, 36], list(range(36)), 72, 2, 36)       # both periodic
    assert not g.verify([0, 1], [0, 1] + list(range(4, 72, 2))[:34], 72, 2, 36)
    print("2 verify() rejects periodic pairs / non-factorizations")

    random.seed(1)
    N = 225
    tests = [random.sample(range(N), 15) for _ in range(60)]
    tests += [[(75 * i + 9 * j) % N for i in range(3) for j in range(5)],          # subgroup P-ish
              [(3 * i + 25 * j) % N for i in range(3) for j in range(5)],
              [(i + 45 * j) % N for i in range(3) for j in range(5)],
              [(i + 15 * j) % N for i in range(15) for j in range(1)],
              [(5 * i + 75 * j + (i * i)) % N for i in range(5) for j in range(3)]]
    def rand_with_counts(m, step):
        # random 15-set of Z225 whose counts mod m are constant on cosets of step*Z_m
        while True:
            base = [random.randint(0, 5) for _ in range(step)]
            if sum(base) * (m // step) == 15:
                break
        X = []
        for r in range(m):
            X += random.sample([x for x in range(N) if x % m == r], base[r % step])
        return X
    for _ in range(15):
        tests += [rand_with_counts(9, 3), rand_with_counts(25, 5), rand_with_counts(3, 1),
                  rand_with_counts(5, 1)]
    tests = [sorted(set(t)) for t in tests if len(set(t)) == 15]
    nagree = 0
    for X in tests:
        for m, p in ((3, 3), (9, 3), (5, 5), (25, 5)):
            f = g.F()
            lits = [f.v("x", x) for x in range(N)]
            g.phi_divides(f, lits, N, m, p)
            cls = f.cls + [[lits[x]] if x in X else [-lits[x]] for x in range(N)]
            r, _ = solve(cls)
            num = abs(sum(cmath.exp(2j * cmath.pi * x / m) for x in X)) < 1e-9
            assert r == num, (X, m, r, num)
            nagree += 1
    print(f"3 Phi_m encoding agrees with numeric evaluation on {nagree} (set, m) pairs "
          f"({sum(1 for X in tests for m in (3,9,5,25) if abs(sum(cmath.exp(2j*cmath.pi*x/m) for x in X))<1e-9)} positives)")

    for mode in ("s1", "s2"):
        for drop in ("A", "C", "AC"):
            f, a, c = g.build(36, 6, 6, mode)
            ev = {f.pool.obj2id[k] for k in f.pool.obj2id
                  if isinstance(k, tuple) and k[0] == "e" and k[1] in drop}
            cls = [cl for cl in f.cls if not any(abs(l) in ev for l in cl)]
            r, m = solve(cls)
            if r:
                A = [x for x in range(36) if a[x] in m]
                C = [x for x in range(36) if c[x] in m]
                assert sorted((x + y) % 36 for x in A for y in C) == list(range(36))
                print(f"4 Z36 {mode}, aperiodicity of {drop} dropped: SAT, A={A} C={C} (checked factorization)")
            else:
                print(f"4 Z36 {mode}, aperiodicity of {drop} dropped: UNSAT")
            if drop == "AC":
                assert r, "signature constraints alone are contradictory"
    print("ALL SELF-TESTS PASSED")


if __name__ == "__main__":
    sys.exit(main())

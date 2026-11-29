"""Pass 20: direct check that Z_N (N = p^2 q^2) has no factorization A (+) C = Z_N with
|A| = |C| = pq and both A, C aperiodic.  Written from scratch (does not import goodcheck.py or
any pass-18 code).  Target instance: N = 225 (p, q) = (3, 5).

Constraints (all sound; see README.md for proofs):
 (F)  A (+) C = Z_N  <=>  |A||C| = N and (A-A) n (C-C) = {0}.
 (T)  Multiplier lemma (Tijdeman for units; elementary proof in README): u A (+) C = Z_N for
      every unit u.  Hence for each proper divisor g of N, A-A and C-C cannot BOTH contain an
      element x with gcd(x, N) = g.  (T) implies the packing half of (F).
 (P)  covering, redundant: every z is a + c.
 (Ap) A + N/r != A and C + N/r != C for r in {p, q}.
 Cubes: exact residue-count vectors.  Case s1: Phi_p, Phi_q | A, Phi_p2, Phi_q2 | C.
      Case s2: Phi_p, Phi_q2 | A, Phi_p2, Phi_q | C.  ("Phi_m | X" for a prime power m = r^k is
      "counts mod m constant on cosets of (m/r)Z_m"; we enumerate the count vectors exactly,
      up to translation of the factor that carries them and multiplication by units.)
Usage: python z225cube.py N CASE CUBE_INDEX [solver]      CASE in {s1, s2}
       python z225cube.py N list                           lists the cubes
       python z225cube.py N plain [solver]                 no cube, (F)(T)(P)(Ap) only
Exit 0 = UNSAT, 10 = SAT (model re-verified and printed), 2 = model failed re-verification.
"""
import sys, time, itertools
from math import gcd
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver


def two_primes(N):
    ps = [r for r in range(2, N + 1) if N % r == 0 and all(r % s for s in range(2, r))]
    assert len(ps) == 2
    p, q = ps
    assert N == p * p * q * q
    return p, q


def canon_vec(v, r):
    """Canonical rep of a count vector v on Z_r under the affine group x -> u x + t."""
    best = None
    for u in range(1, r):
        if gcd(u, r) != 1:
            continue
        for t in range(r):
            w = [0] * r
            for i in range(r):
                w[(u * i + t) % r] = v[i]
            w = tuple(w)
            if best is None or w > best:
                best = w
    return best


def vec_classes(r, total):
    seen = set()
    for v in itertools.product(range(total + 1), repeat=r):
        if sum(v) == total:
            seen.add(canon_vec(v, r))
    return sorted(seen, reverse=True)


def cubes(N):
    p, q = two_primes(N)
    xs = vec_classes(p, q)       # counts of a q-set-pattern mod p:  sum = q  (each repeated p times mod p^2)
    ys = vec_classes(q, p)       # sum = p (each repeated q times mod q^2)
    return [(x, y) for x in xs for y in ys]


def verify(A, C, N, sizes=None, drop=""):
    sa, sc = sizes if sizes else (two_primes(N)[0] * two_primes(N)[1],) * 2
    if len(set(A)) != sa or len(set(C)) != sc:
        return False
    if sorted((a + c) % N for a in A for c in C) != list(range(N)):
        return False
    def periodic(X):
        S = set(X)
        return any({(x + g) % N for x in S} == S for g in range(1, N))
    return ('A' in drop or not periodic(A)) and ('C' in drop or not periodic(C))


def build(N, case, cube, sizes=None, drop=""):
    """drop: string of letters for CONTROLS only: 'A'/'C' drop aperiodicity of A/C, 'T' drop (T)."""
    if sizes is None:
        p, q = two_primes(N); sa = sc = p * q
    else:
        sa, sc = sizes
        p, q = [r for r in range(2, N + 1) if N % r == 0 and all(r % s for s in range(2, r))]
    pool = IDPool()
    cls = []
    a = [pool.id(("a", x)) for x in range(N)]
    c = [pool.id(("c", x)) for x in range(N)]
    def exact(lits, k):
        if k == 0:
            cls.extend([[-l] for l in lits])
        else:
            cls.extend(CardEnc.equals(lits=lits, bound=k, vpool=pool,
                                      encoding=EncType.seqcounter).clauses)
    exact(a, sa); exact(c, sc)
    # (T): class flags
    divs = [g for g in range(1, N) if N % g == 0]
    KA = {g: pool.id(("KA", g)) for g in divs}
    KC = {g: pool.id(("KC", g)) for g in divs}
    for d in range(1, N):
        g = gcd(d, N)
        for x in range(N):
            y = (x + d) % N
            if x < y or d > N // 2 or True:
                cls.append([-a[x], -a[y], KA[g]])
                cls.append([-c[x], -c[y], KC[g]])
    for g in divs:
        if "T" in drop:      # control only: keep plain packing instead
            continue
        cls.append([-KA[g], -KC[g]])
    if "T" in drop:
        for d in range(1, N):
            u, w = pool.id(("dA", d)), pool.id(("dC", d))
            for x in range(N):
                cls.append([-a[x], -a[(x + d) % N], u]); cls.append([-c[x], -c[(x + d) % N], w])
            cls.append([-u, -w])
    # (P) covering
    for z in range(N):
        row = []
        for x in range(N):
            v = pool.id(("s", x, z))
            cls.append([-v, a[x]]); cls.append([-v, c[(z - x) % N]])
            row.append(v)
        cls.append(row)
    # (Ap)
    for nm, X in (("A", a), ("C", c)):
        if nm in drop:
            continue
        for r in (p, q):
            g = N // r
            row = []
            for x in range(N):
                v = pool.id(("ap", nm, r, x))
                cls.append([-v, X[x]]); cls.append([-v, -X[(x + g) % N]])
                row.append(v)
            cls.append(row)
    if case in ("s1", "s2"):
        x, y = cube
        # uniform counts mod p (size q each) and mod q (size p each) where Phi_p resp Phi_q divide
        def counts_mod(X, m, vec):
            for r in range(m):
                exact([X[t] for t in range(N) if t % m == r], vec[r])
        p2, q2 = p * p, q * q
        xv = [x[i % p] for i in range(p2)]      # Phi_{p^2}: counts mod p^2 periodic mod p
        yv = [y[i % q] for i in range(q2)]      # Phi_{q^2}: counts mod q^2 periodic mod q
        if case == "s1":
            counts_mod(a, p, [q] * p); counts_mod(a, q, [p] * q)
            counts_mod(c, p2, xv); counts_mod(c, q2, yv)
        else:
            counts_mod(a, p, [q] * p); counts_mod(a, q2, yv)
            counts_mod(c, p2, xv); counts_mod(c, q, [p] * q)
    elif case == "plain":
        cls.append([a[0]]); cls.append([c[0]])
    return pool, cls, a, c


def main():
    import os
    drop = os.environ.get("DROP", "")          # controls only
    N = int(sys.argv[1]); case = sys.argv[2]
    sizes = None
    if case == "ctl":                         # python z225cube.py N ctl sa sc  (any N, controls)
        sizes = (int(sys.argv[3]), int(sys.argv[4])); case = "plain"; sys.argv[3:5] = []
    cb = cubes(N) if sizes is None else []
    if case == "list":
        for i, (x, y) in enumerate(cb):
            print(i, x, y)
        return 0
    if case == "plain":
        cube = None; sname = sys.argv[3] if len(sys.argv) > 3 else "cadical153"
    else:
        cube = cb[int(sys.argv[3])]; sname = sys.argv[4] if len(sys.argv) > 4 else "cadical153"
    t0 = time.time()
    pool, cls, a, c = build(N, case, cube, sizes, drop)
    print(f"N={N} case={case} cube={cube} sizes={sizes} drop={drop!r} solver={sname} vars={pool.top} clauses={len(cls)}",
          flush=True)
    with Solver(name=sname, bootstrap_with=cls) as s:
        res = s.solve()
        dt = time.time() - t0
        if not res:
            print(f"UNSAT ({dt:.1f}s)", flush=True)
            return 0
        m = set(l for l in s.get_model() if l > 0)
        A = [x for x in range(N) if a[x] in m]; C = [x for x in range(N) if c[x] in m]
        ok = verify(A, C, N, sizes, drop)
        print(f"SAT ({dt:.1f}s): A={A} C={C} reverified={ok}", flush=True)
        return 10 if ok else 2


if __name__ == "__main__":
    sys.exit(main())

"""Case check for notes/weakly-consecutive.md, A7.7 (issue #68): k = 2^b * r, r an odd prime,
r < 2^b, interior 1.  [numerical, Python, not Lean]

Input: the cases (alpha, i0, pos(k)) left by steps 1-5 of A7.6 (recomputed here as in
wc_sbr_check.py).  In each case the following classes are known (A7.6 steps 1-4, A6.0 (a)):
  T_{2^j} = class of i0 mod 2^j (j <= b),  T_r = class of 0 mod r,  T_k = {pos(k)},
and position 1 carries 2^alpha, position k carries r.  The script then fixes, one prime power
Q <= k at a time, the residue class T_Q, using only these necessary conditions, each a consequence
of the class lemma A6.0 (a) for sigma ([Lean] `WeaklyConsecutiveEnds.class_lemma`):
  (C1) T_Q is a residue class mod Q with exactly floor(k/Q) points in [k];
  (C2) nesting: T_{q^(e+1)} is contained in T_{q^e};
  (C3) the value at a position i is divisible by the product F(i) of the fixed maximal prime powers
       Q with i in T_Q, so F(i) <= k; and for every product m of fixed prime powers of distinct
       primes, #{i : m | F(i)} = floor(k/m) once all prime powers of m are fixed (T_m = the
       intersection, |T_m| = floor(k/m));
  (C4) the known values: sigma(1) = 2^alpha, sigma(k) = r, sigma(pos(k)) = k  (so e.g. 1 is in
       no T_q, q odd; k is in T_r, not in T_{r^2}, and in no T_q for odd q != r).
Mode `prop`: constraint propagation (fix every prime power whose domain is a single class, repeat)
and print the forced classes and the first empty domain -- a short hand-checkable contradiction
when it exists.  Mode `full`: exhaustive backtracking over the remaining domains (exact check:
every WCS in the case must survive all of C1-C4, so 0 leaves means the case is impossible).

Mode `weak`: the same propagation from the weaker input used in A7.7 (only T_2 = odd positions,
T_r = class of 0 mod r, sigma(k) = r, and 1 in no T_q for q odd; no case split), for every
k = 2^b * r with r an odd prime, r < 2^b and k <= KMAX.

Run: python -I search/weakly-consecutive/wc_16r_cert.py prop b r [r ...]
     python -I search/weakly-consecutive/wc_16r_cert.py full b r [r ...]
     python -I search/weakly-consecutive/wc_16r_cert.py weak KMAX
"""
import sys
import time


def primes_upto(n):
    return [p for p in range(2, n + 1) if all(p % d for d in range(2, int(p ** 0.5) + 1))]


def cases(b, r):
    k, S = 2 ** b * r, 2 ** b
    out = []
    for alpha in range(1, b + 1):
        for i0 in range(1, S + 1):
            if (i0 - 1) % 2 ** alpha:
                continue
            if alpha < b and (i0 - 1) % 2 ** (alpha + 1) == 0:
                continue
            for pk in (i0, i0 + k - S):
                if pk % r == 0:
                    out.append((alpha, i0, pk))
    return out


def vq(n, q):
    c = 0
    while n % q == 0:
        n //= q
        c += 1
    return c


class Case:
    def __init__(self, b, r, alpha, i0, pk):
        self.k = k = 2 ** b * r
        self.known = {1: 2 ** alpha, k: r, pk: k}
        # prime powers q^e <= k
        self.pp = []
        for q in primes_upto(k):
            Q = q
            while Q <= k:
                self.pp.append((q, Q))
                Q *= q
        fixed = {}
        for j in range(1, b + 1):
            fixed[2 ** j] = i0 % 2 ** j
        fixed[r] = 0
        self.fixed = fixed

    def members(self, Q, c):
        return [i for i in range(1, self.k + 1) if i % Q == c % Q]

    def ok_single(self, q, Q, c, fixed):
        k = self.k
        mem = self.members(Q, c)
        if len(mem) != k // Q:                                   # C1
            return False
        if Q > q and (Q // q) in fixed and c % (Q // q) != fixed[Q // q]:   # C2
            return False
        if Q * q <= k and Q * q in fixed and fixed[Q * q] % Q != c % Q:
            return False
        for i, v in self.known.items():                          # C4
            if (i % Q == c % Q) != (v % Q == 0):
                return False
        return True

    def F(self, fixed):
        """F(i): product over primes of the largest fixed power whose class contains i."""
        k = self.k
        F = [1] * (k + 1)
        best = {}
        for Q, c in fixed.items():
            q = [p for p in primes_upto(Q) if Q % p == 0][0]
            for i in range(c if c else Q, k + 1, Q):
                if Q > best.get((i, q), 1):
                    best[(i, q)] = Q
        for (i, q), Q in best.items():
            F[i] *= Q
        return F

    def consistent(self, fixed):
        k = self.k
        F = self.F(fixed)
        if max(F) > k:
            return False
        # count check for products of fixed prime powers of distinct primes, all fixed
        cnt = {}
        for i in range(1, k + 1):
            cnt[F[i]] = cnt.get(F[i], 0) + 1
        divs = {}
        for m in set(F):
            for d in range(2, m + 1):
                if m % d == 0:
                    divs[d] = divs.get(d, 0) + cnt[m]
        for d, c in divs.items():
            # d must be a product of fixed maximal-known powers: every prime power of d fixed
            pps = []
            x = d
            for p in primes_upto(d):
                if x % p == 0:
                    pps.append(p ** vq(x, p))
            if all(P in fixed for P in pps) and c != k // d:
                return False
        return True

    def domain(self, q, Q, fixed):
        out = []
        for c in range(Q):
            if not self.ok_single(q, Q, c, fixed):
                continue
            f2 = dict(fixed)
            f2[Q] = c
            if self.consistent(f2):
                out.append(c)
        return out

    def propagate(self, fixed, log):
        changed = True
        while changed:
            changed = False
            for q, Q in self.pp:
                if Q in fixed:
                    continue
                d = self.domain(q, Q, fixed)
                if not d:
                    log.append(f"T_{Q}: no class left")
                    return None
                if len(d) == 1:
                    fixed[Q] = d[0]
                    log.append(f"T_{Q} = class of {d[0] if d[0] else Q} mod {Q}")
                    changed = True
        return fixed

    def full(self):
        leaves = [0]

        def rec(fixed):
            fx = self.propagate(dict(fixed), [])
            if fx is None:
                return
            free = [(q, Q) for q, Q in self.pp if Q not in fx]
            if not free:
                F = self.F(fx)
                if sorted(F[1:]) == list(range(1, self.k + 1)):
                    leaves[0] += 1
                return
            q, Q = max(free, key=lambda t: t[1])
            for c in self.domain(q, Q, fx):
                f2 = dict(fx)
                f2[Q] = c
                rec(f2)

        rec(self.fixed)
        return leaves[0]


class Weak(Case):
    def __init__(self, b, r):
        Case.__init__(self, b, r, 1, 1, 2 ** b * r)
        self.known = {self.k: r}
        self.fixed = {2: 1, r: 0}

    def ok_single(self, q, Q, c, fixed):
        if q != 2 and c % Q == 1 % Q:     # sigma(1) is a power of 2
            return False
        return Case.ok_single(self, q, Q, c, fixed)


if __name__ == "__main__":
    mode, b = sys.argv[1], int(sys.argv[2])
    if mode == "weak":
        KMAX = b
        for bb in range(2, KMAX.bit_length()):
            for r in primes_upto(2 ** bb)[1:]:
                if 2 ** bb * r > KMAX:
                    continue
                t = time.time()
                C = Weak(bb, r)
                log = []
                res = C.propagate(dict(C.fixed), log)
                print(f"k={C.k} (b={bb}, r={r}): {'CONTRADICTION' if res is None else 'open'} "
                      f"({time.time() - t:.1f}s);", "; ".join(log), flush=True)
        sys.exit()
    for r in [int(a) for a in sys.argv[3:]]:
        for cs in cases(b, r):
            t = time.time()
            C = Case(b, r, *cs)
            if mode == "prop":
                log = []
                res = C.propagate(dict(C.fixed), log)
                print(f"k={C.k} case {cs}: {'CONTRADICTION' if res is None else 'open'};",
                      "; ".join(log), flush=True)
            else:
                print(f"k={C.k} case {cs}: surviving permutations {C.full()} "
                      f"({time.time() - t:.1f}s)", flush=True)

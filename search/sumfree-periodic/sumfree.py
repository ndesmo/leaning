"""Greedy strict 3-sumfree sequences S_{f,g,h} (van Berkel-Bosma, arXiv:2609.16843v2, Sec. 1).

s_1 < s_2 < s_3 are given; for n > 3, s_n is the least integer > s_{n-1} that is not a sum of
3 distinct earlier entries. Exact computation with Python big-int bitsets:
  S1 = elements, S2 = sums of 2 distinct elements, S3 = sums of 3 distinct elements.
Adding x (larger than every earlier element) gives S3 |= S2<<x, S2 |= S1<<x, S1 |= 1<<x;
distinctness is automatic because x is new and larger. Every 3-sum <= z uses only elements < z,
so S3 is complete below the next candidate when it is tested.

Periodicity (paper's convention, Sec. 1): the characteristic sequence C (C[z] = 1 iff z in S,
z >= 1) is ultimately periodic with minimal period m (the "modulus") and minimal preperiod K;
k = number of 1s in C[1..K] (preperiod length), p = number of 1s in one period (period length).

Certificate: Lemma 7 of the paper (t = 3): if C has Q consecutive identical non-null blocks of
length M from position K+1 on, with (Q - 6) M >= 2K, then C is ultimately periodic with period
dividing M and preperiod <= K. We compute up to N = K + Q*M with Q = 6 + ceil(2K/M) and check.
"""
import sys


def char_seq(init, N):
    """Return bytearray C[0..N] with C[z] = 1 iff z in S (z >= 1), computed exactly up to N."""
    mask = (1 << (N + 1)) - 1
    S1 = S2 = S3 = 0
    C = bytearray(N + 1)

    def add(x):
        nonlocal S1, S2, S3
        S3 = (S3 | (S2 << x)) & mask
        S2 = (S2 | (S1 << x)) & mask
        S1 |= 1 << x
        C[x] = 1

    for x in init:
        add(x)
    z = init[-1] + 1
    while z <= N:
        # least z' >= z not in S3
        rest = ~(S3 >> z) & ((1 << (N - z + 1)) - 1)
        if rest == 0:
            break
        z += (rest & -rest).bit_length() - 1
        add(z)
        z += 1
    return C


def min_period(C, N, mmax):
    """Guess: least m <= mmax such that the last T = max(20 m, N/2) entries are m-periodic, and the
    least K with C[n] = C[n+m] for K < n <= N - m. certify() then proves it via Lemma 7."""
    b = bytes(C)
    for m in range(1, mmax + 1):
        T = max(20 * m + 1000, N // 2)
        if T + m > N:
            return None
        if b[N + 1 - T:N + 1 - m] == b[N + 1 - T + m:N + 1]:
            n = N - m
            while n >= 1 and b[n] == b[n + m]:
                n -= 1
            return (m, n if n >= 1 else 0)
    return None


def certify(init, m, K):
    """Lemma 7 with M = m, t = 3: recompute up to N = K + Q m, Q = 6 + ceil(2K/m), and check
    the Q blocks C[K+1 .. K+Q m] are identical and non-null. Returns (ok, C)."""
    Q = 6 + -(-2 * K // m)
    N = K + Q * m
    C = char_seq(init, N)
    blk = C[K + 1:K + 1 + m]
    ok = any(blk) and all(C[K + 1 + i * m:K + 1 + (i + 1) * m] == blk for i in range(Q))
    # minimality: m is the least period of the periodic tail iff no proper divisor e of m
    # has blk cyclically e-periodic; K is the least preperiod iff K = 0 or C[K] != C[K+m].
    ok = ok and all(blk != blk[e:] + blk[:e] for e in range(1, m) if m % e == 0)
    ok = ok and (K == 0 or C[K] != C[K + m])
    return ok, C


def analyse(init, N=20000, mmax=None, Nmax=2_000_000):
    """Double N until a period guess is found and certified by Lemma 7; None if N > Nmax."""
    while N <= Nmax:
        C = char_seq(init, N)
        r = min_period(C, N, mmax or N // 25)
        if r is not None:
            m, K = r
            ok, C2 = certify(init, m, K)
            if ok:
                k = sum(C2[1:K + 1])
                p = sum(C2[K + 1:K + 1 + m])
                pre = [z for z in range(1, K + 1) if C2[z]]
                per = [z for z in range(K + 1, K + 1 + m) if C2[z]]
                return dict(m=m, K=K, k=k, p=p, certified=ok, pre=pre, per=per,
                            resid=sorted(z % m for z in per), C=C2)
        N *= 2
    return None


if __name__ == "__main__":
    init = tuple(int(a) for a in sys.argv[1:4])
    r = analyse(init)
    print(init, {key: r[key] for key in ("m", "K", "k", "p", "certified")})
    print("preperiod entries:", r["pre"])
    print("residues mod m in period:", r["resid"] if len(r["resid"]) < 60 else str(len(r["resid"])) + " residues")

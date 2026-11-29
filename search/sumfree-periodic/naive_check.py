"""Independent naive generator (direct triple test with itertools) to cross-check sumfree.py
on S_{1,d-1,2d-1}: prints first terms and the differences of terms n and n+p."""
import itertools, sys
def naive(init, nterms):
    S = list(init)
    z = S[-1] + 1
    while len(S) < nterms:
        if not any(a + b + c == z for a, b, c in itertools.combinations(S, 3)):
            S.append(z)
        z += 1
    return S
for d in map(int, sys.argv[1:]):
    S = naive((1, d - 1, 2 * d - 1), 5 * d + 10)
    print("d=%d" % d, S)
    k, p = d + 3, d
    print("   s[n+p]-s[n] for n > k:", sorted({S[n + p] - S[n] for n in range(k, len(S) - p)}))

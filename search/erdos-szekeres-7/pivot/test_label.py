"""Check the labelled-cell rule on random real point sets and on the Q7 witnesses:
in T = b|c (b = U1&L2, c = L1&U2) every cap s..t has len + [s in c] + [t in b] <= longest cap of S,
and every cup the same with the longest cup of S. Usage: python test_label.py seed trials"""
import sys, random, glob, os
from lib import sig_from_points, splits, restrict, chain_tables, stats, load

def check(sig, N):
    Q, K, _ = stats(sig, N)
    U1, L1, U2, L2 = splits(sig, N)
    b = U1 & L2; c = L1 & U2; T = sorted(b | c)
    n, s = restrict(sig, T)
    if n < 2: return True, 0
    worst = 0
    for cup, lim in ((True, Q), (False, K)):
        tab = chain_tables(s, n, cup)
        for i in range(n):
            for j in range(i + 1, n):
                L = tab[i][j] + (T[i] in c) + (T[j] in b)
                if L > lim: return False, None
    return True, len(T)

random.seed(int(sys.argv[1])); bad = 0
for t in range(int(sys.argv[2])):
    N = random.randint(6, 18)
    while True:
        P = [(random.randint(0, 10**6), random.randint(0, 10**6)) for _ in range(N)] if t % 2 else \
            [(x, (x * x // 50) * random.choice([1, -1]) + random.randint(-300, 300)) for x in random.sample(range(1000), N)]
        try: n, s = sig_from_points(P); break
        except AssertionError: pass
    ok, _ = check(s, n)
    if not ok: bad += 1; print('VIOLATION', P)
print('random real sets violations:', bad)
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'upper', 'certs', '*n7*.json'))):
    N, sig = load(f)
    print(os.path.basename(f), check(sig, N))

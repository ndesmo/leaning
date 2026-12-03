"""Random real point sets: (1) the orientation characterisation of U1,U2 matches real slopes;
(2) the cell extension claims: in a set with longest cap K and longest cup Q,
   cap(U1&U2) <= K-2, cup(L1&L2) <= Q-2, cap(U1&L2)<=K-1, cup(U1&L2)<=Q-1, cap(L1&U2)<=K-1, cup(L1&U2)<=Q-1.
Usage: python test_real.py seed trials"""
import random, sys
from lib import sig_from_points, cells, check_real, stats
random.seed(int(sys.argv[1])); T = int(sys.argv[2])
bad = 0
for t in range(T):
    N = random.randint(6, 18)
    while True:
        mode = t % 3
        if mode == 0: P = [(random.randint(0, 10**6), random.randint(0, 10**6)) for _ in range(N)]
        elif mode == 1: P = [(x, x * x // 50 + random.randint(-300, 300)) for x in random.sample(range(1000), N)]
        else: P = [(x, -(x * x) // 50 + random.randint(-300, 300)) for x in random.sample(range(1000), N)]
        try:
            n, s = sig_from_points(P); break
        except AssertionError:
            pass
    assert check_real(P)
    Q, K, _ = stats(s, n)
    c = cells(s, n)
    ok = (c['a=U1&U2'][2] <= max(K - 2, 1) and c['d=L1&L2'][1] <= max(Q - 2, 1)
          and c['b=U1&L2'][2] <= K - 1 and c['b=U1&L2'][1] <= Q - 1
          and c['c=L1&U2'][2] <= K - 1 and c['c=L1&U2'][1] <= Q - 1
          and c['U1'][2] <= K - 1 and c['L1'][1] <= Q - 1 and c['U2'][2] <= K - 1 and c['L2'][1] <= Q - 1)
    if not ok:
        bad += 1; print('VIOLATION', P, Q, K, c)
print('trials', T, 'violations', bad)

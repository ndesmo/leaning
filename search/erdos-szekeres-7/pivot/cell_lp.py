"""Integer LP over the four cells of the two-variant split (exhaustive over small ranges).
|S| = a+b+c+d with a=|U1&U2|, b=|U1&L2|, c=|L1&U2|, d=|L1&L2| and
  a <= A (no (n-3)-cap, no n-cup, no n-gon),  b,c <= B (= M_n(n-2,n-1)),  d <= B' (= M_n(n-1,n-2) = B)
  a+b <= m, a+c <= m (|U1|,|U2| <= M_n(n-2,n)),  b+d <= C, c+d <= C (|L1|,|L2| <= C_n).
Usage: python cell_lp.py"""
def best(A, B, m, C):
    v = 0; arg = None
    for a in range(A + 1):
        for b in range(B + 1):
            for c in range(B + 1):
                for d in range(B + 1):
                    if a + b <= m and a + c <= m and b + d <= C and c + d <= C:
                        if a + b + c + d > v: v = a + b + c + d; arg = (a, b, c, d)
    return v, arg
cases = [
 ('n=6 exact/ETV  A=5,B=10,m=11,C=14', 5, 10, 11, 14, 15),
 ('n=7 proved     A=21,B=25,m=30*,C=49', 21, 25, 30, 49, None),
 ('n=7 m=27       A=21,B=25,m=27,C=49', 21, 25, 27, 49, None),
 ('n=7 m=26       A=21,B=25,m=26,C=49', 21, 25, 26, 49, None),
 ('n=7 no C7      A=21,B=25,m=26,C=99', 21, 25, 26, 99, None),
 ('n=7 ETV        A=16,B=25,m=26,C=30', 16, 25, 26, 30, 31),
]
for name, A, B, m, C, truth in cases:
    v, arg = best(A, B, m, C)
    print(f"{name}: max|S| = {v} at (a,b,c,d)={arg}; additive m+C = {m + C}; ES bound {v + 2}" + (f"; true Q = {truth}" if truth else ''))

print('\nwith the labelled-cell constraint b + c <= K:')
def bestK(A, B, m, C, K):
    v = 0; arg = None
    for a in range(A + 1):
        for b in range(B + 1):
            for c in range(B + 1):
                if b + c > K or a + b > m or a + c > m: continue
                d = min(B, C - b, C - c)
                if d >= 0 and a + b + c + d > v: v = a + b + c + d; arg = (a, b, c, d)
    return v, arg
print('n=6 A=5,B=10,m=11,C=14,K=14 (exact K6):', bestK(5, 10, 11, 14, 14), '(true Q6 = 15)')
for A, m, C in ((21, 99, 49), (21, 30, 49), (16, 26, 30)):
    row = []
    for K in range(26, 51, 2):
        v, arg = bestK(A, 25, m, C, K); row.append(f"K={K}:{v + 2}")
        
    print(f"n=7 ES bound, A={A}, m={'none' if m == 99 else m}, C7={C}:", ' '.join(row))

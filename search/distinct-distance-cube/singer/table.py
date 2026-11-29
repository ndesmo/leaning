from cyc import L, is_prime, gf
from math import comb
G = [0,0,1,3,6,11,17,25,34,44,55,72,85,106,127,151,177,199,216,246,283,333,356,372,425,480,492,553,585]  # optimal Golomb ruler lengths, index = marks
exh = {3:4,4:7,5:12,6:18,7:24,8:32,9:40}   # exhaustive least even M/2 (minM.py)
def ppow(q):
    try: p,k = gf(q); return p**k == q
    except: return False
rows=[]
for m in range(3, 41):
    cands = []
    q = m
    while not (q % 2 and ppow(q)): q += 1
    cands.append(((q*q-1)//2, f"Bose q={q}"))
    p = m+1
    while not is_prime(p): p += 1
    cands.append((p*(p-1)//2, f"Ruzsa p={p}"))
    if m in exh: cands.append((exh[m], "exhaustive Sidon mod even M"))
    n, how = min(cands)
    rows.append((m, how, n, comb(m,2), L(m), G[m] if m < len(G) else None, round(n/m**2,3)))
print("m | construction | n_cycle | C(m,2) | L(m) | G(m) | n/m^2")
for r in rows: print(" | ".join(map(str, r)))

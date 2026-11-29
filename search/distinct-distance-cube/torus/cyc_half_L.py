from math import comb
def L(m):
    n = comb(m,2)
    while True:
        for a in range(m+1):
            b = m-a
            if a*b <= (n+1)//2 and comb(a,2)+comb(b,2) <= n//2: return n
        n += 1

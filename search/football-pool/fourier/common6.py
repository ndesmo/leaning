"""Words of F_3^6 as ints 0..728 (base 3, coord 0 least significant); B = radius-1 ball matrix."""
import numpy as np
N = 6
Q = 3 ** N
def digits(w):
    return [(w // 3 ** i) % 3 for i in range(N)]
def ball(w):
    out = [w]
    for i in range(N):
        d = (w // 3 ** i) % 3
        for e in range(3):
            if e != d:
                out.append(w + (e - d) * 3 ** i)
    return out
def dist(a, b):
    return sum(x != y for x, y in zip(digits(a), digits(b)))
def Bmat():
    B = np.zeros((Q, Q), dtype=np.int64)
    for w in range(Q):
        for v in ball(w):
            B[w, v] = 1
    return B

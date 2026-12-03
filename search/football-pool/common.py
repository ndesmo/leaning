"""Shared helpers: words of {0,1,2}^n as integers 0..3^n-1 (base 3, coordinate 0 least significant)."""
from itertools import product

def words(n):
    return list(range(3 ** n))

def digits(w, n):
    return [(w // 3 ** i) % 3 for i in range(n)]

def ball(w, n):
    """Radius-1 Hamming ball of w (includes w)."""
    out = [w]
    for i in range(n):
        d = (w // 3 ** i) % 3
        for e in range(3):
            if e != d:
                out.append(w + (e - d) * 3 ** i)
    return out

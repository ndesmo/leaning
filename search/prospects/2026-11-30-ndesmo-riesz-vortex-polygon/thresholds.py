"""Critical exponents of the regular N-gon of identical point vortices with pair energy
(r^-s - 1)/s. Double precision; the same matrix as ring.py (which uses 40 digits).
Prints, for each N, whether the ring is linearly neutral at the ends of the scanned range of s
and every exponent where that changes (grid scan, then bisection).  Usage: python thresholds.py"""
import numpy as np

def growth(N, s):
    z = np.exp(2j*np.pi*np.arange(N)/N)
    rk = 2*np.sin(np.pi*np.arange(1, N)/N)
    Om = np.sum(rk**(-s))/2
    S = np.zeros((2*N, 2*N))
    for j in range(N):
        S[2*j, 2*j] += Om; S[2*j+1, 2*j+1] += Om
        for k in range(N):
            if k == j: continue
            d = z[j]-z[k]; r = abs(d); u = np.array([d.real, d.imag])/r
            h = (s+1)*r**(-s-2)*np.outer(u, u) - r**(-s-2)*(np.eye(2)-np.outer(u, u))
            S[2*j:2*j+2, 2*j:2*j+2] += h
            S[2*j:2*j+2, 2*k:2*k+2] -= h
    J = np.kron(np.eye(N), np.array([[0, 1], [-1, 0]]))
    return np.max(np.abs(np.linalg.eigvals(J @ S).real)) / Om   # scaled by the rotation rate

def stable(N, s): return growth(N, s) < 1e-5

grid = [x/50 for x in range(-99, 0)] + [x/50 for x in range(1, 301)] + [8, 12, 20, 40]
for N in range(2, 21):
    pat = [stable(N, s) for s in grid]
    out = []
    for i in range(len(grid)-1):
        if pat[i] != pat[i+1]:
            lo, hi = grid[i], grid[i+1]
            for _ in range(45):
                mid = (lo+hi)/2
                if stable(N, mid) == pat[i]: lo = mid
                else: hi = mid
            out.append(round(lo, 5))
    print(N, "neutral at s=-1.98:", pat[0], " neutral at s=40:", pat[-1], " changes at s =", out)

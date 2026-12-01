"""Linear stability of the regular N-gon of identical point vortices with pair energy
g(r) = (r^-s - 1)/s  (s -> 0 gives -log r, the Euler case; s = 1 is SQG).
Equations: xdot_j = dH/dy_j, ydot_j = -dH/dx_j, H = sum_{j<k} g(|z_j - z_k|).
In the frame rotating with the ring the linearization is M = J S, S = Hess(H + Omega/2 sum |z|^2).
Prints, for each (N, s), the largest real part of an eigenvalue of M (0 = linearly neutral)."""
import sys
import mpmath as mp
mp.mp.dps = 40

def gp(r, s):   # g'(r)
    return -r**(-s-1)
def gpp(r, s):
    return (s+1)*r**(-s-2)

def matrix(N, s):
    s = mp.mpf(s)
    z = [mp.expjpi(mp.mpf(2*j)/N) for j in range(N)]
    Om = -sum(gp(2*mp.sin(mp.pi*k/N), s)*2*mp.sin(mp.pi*k/N)/2 for k in range(1, N))
    S = mp.zeros(2*N)
    for j in range(N):
        S[2*j, 2*j] += Om; S[2*j+1, 2*j+1] += Om
        for k in range(N):
            if k == j: continue
            d = z[j]-z[k]; r = abs(d); u = (d.real/r, d.imag/r)
            a, b = gpp(r, s), gp(r, s)/r
            for p in range(2):
                for q in range(2):
                    h = a*u[p]*u[q] + b*((1 if p == q else 0) - u[p]*u[q])
                    S[2*j+p, 2*j+q] += h
                    S[2*j+p, 2*k+q] -= h
    M = mp.zeros(2*N)
    for j in range(N):
        for c in range(2*N):
            M[2*j, c] = S[2*j+1, c]
            M[2*j+1, c] = -S[2*j, c]
    return M

def growth(N, s):
    ev = mp.eig(matrix(N, s), left=False, right=False)
    return max(abs(e.real) for e in ev), ev

if __name__ == "__main__":
    ss = [mp.mpf(x) for x in sys.argv[1].split(",")]
    Ns = range(int(sys.argv[2]), int(sys.argv[3])+1)
    for s in ss:
        row = []
        for N in Ns:
            g, _ = growth(N, s)
            row.append("%d:%s" % (N, "stable" if g < mp.mpf(10)**-12 else mp.nstr(g, 5)))
        print("s=%s  " % mp.nstr(s, 6) + "  ".join(row))

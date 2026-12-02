"""Altitude-feet map on tetrahedra: exact multipliers at the regular tetrahedron (sympy),
and what random orbits do (flatness, Lyapunov-type growth).   Usage: python feet_probe.py"""
import numpy as np, sympy as sp
from simplex_maps import feet, edges2

def feet_sym(V):
    n = V.cols
    M = V.row_join(sp.ones(n + 1, 1)); Mi = M.inv()
    rows = []
    for i in range(n + 1):
        a = Mi[:n, i]
        rows.append((V[i, :].T - a / a.dot(a)).T)
    return sp.Matrix.vstack(*rows)

def d2(V, i, j): return sp.simplify((V[i, :] - V[j, :]).dot(V[i, :] - V[j, :]))

t = sp.symbols('t', positive=True)
# (a) regular base, apex at height t: shape s = lateral^2 / base^2
V = sp.Matrix([[1, 0, 0], [-sp.Rational(1, 2), sp.sqrt(3) / 2, 0], [-sp.Rational(1, 2), -sp.sqrt(3) / 2, 0], [0, 0, t]])
s = d2(V, 0, 3) / d2(V, 0, 1); W = feet_sym(V); s2 = sp.simplify(d2(W, 0, 3) / d2(W, 0, 1))
t0 = sp.sqrt(2)
print("apex family: s' =", sp.factor(s2), "; regular at t^2=2: s, s' =", s.subs(t, t0), sp.simplify(s2.subs(t, t0)),
      "; multiplier ds'/ds =", sp.simplify((sp.diff(s2, t) / sp.diff(s, t)).subs(t, t0)))
# (b) tetragonal disphenoid (+-1,0,t),(0,+-1,-t): shape s = cross^2 / opposite-pair^2
V = sp.Matrix([[1, 0, t], [-1, 0, t], [0, 1, -t], [0, -1, -t]])
s = d2(V, 0, 2) / d2(V, 0, 1); W = feet_sym(V); s2 = sp.simplify(d2(W, 0, 2) / d2(W, 0, 1))
t0 = 1 / sp.sqrt(2)
print("disphenoid family: s' =", sp.factor(s2), "; regular at t^2=1/2: s, s' =", s.subs(t, t0), sp.simplify(s2.subs(t, t0)),
      "; multiplier ds'/ds =", sp.simplify((sp.diff(s2, t) / sp.diff(s, t)).subs(t, t0)))

def flat(V):
    """normalised volume: 1 for regular, 0 for flat."""
    vol = abs(np.linalg.det(V[1:] - V[0])) / 6
    L = np.sqrt(edges2(V).mean())
    return vol / (L ** 3 / (6 * np.sqrt(2)))

rng = np.random.default_rng(7)
N, K = 20000, 60
logs = np.full((N, K + 1), np.nan)
for m in range(N):
    V = rng.standard_normal((4, 3))
    for k in range(K + 1):
        f = flat(V)
        if not np.isfinite(f) or f <= 0: break
        logs[m, k] = np.log10(f)
        V = feet(V); V = V - V.mean(0); V /= np.sqrt((V ** 2).sum())
print("\nlog10(normalised volume) along the orbit, over", N, "random tetrahedra (quantiles 5/25/50/75/95, alive count):")
for k in (0, 1, 2, 3, 5, 10, 20, 40, 60):
    col = logs[:, k]; ok = np.isfinite(col)
    print(k, np.round(np.quantile(col[ok], [.05, .25, .5, .75, .95]), 2), int(ok.sum()))
step = np.diff(logs, axis=1)
print("mean one-step change of log10(volume), steps 0-9:", np.round(np.nanmean(step[:, :10], axis=0), 3))
print("mean one-step change when log10(vol) < -6:", np.round(np.nanmean(step[logs[:, :-1] < -6]), 4),
      " share of such steps that decrease:", np.round(np.nanmean(step[logs[:, :-1] < -6] < 0), 4))

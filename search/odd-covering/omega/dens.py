"""Density-dependent distortion bound (DLLY Section 3.2, Lemma 3.2) on a finite prime support.

See DENSITY.md for the inequality and the reduction to a scalar state. Exact rationals.

State at stage p (p = p_2, ..., p_k): x = tau(R_<p) (integer >= 1), a = x/(p-1).
  g(a) = c (a - delta)_+ ;  kappa(a) = 1/(1-a) if a < delta else c ;  Delta(a) = c - kappa(a)
  W = value function of the next stage (W = 0 after the last prime)
  B(x) = sum_{v>=1} p^-v ( W(x(v+1)) - W(x v) )
  V_p(x) = g(a) + W(x) + c B(x) - Delta(a) min(B(x), theta),  0 <= theta <= 1/c
U = E V_{p_2}(D_3), P(D_3 = 1) = 1/3, P(D_3 = d) = 4/3^d (d >= 2)   (gamma_3 = 2).
With Delta == 0 ('--plain') this is exactly the pass-3 bound B(S, delta) (gen.py).

For x >= N_p = max_{q >= p} delta_q (q-1) every later stage has a >= delta, so V_p is affine:
V_p(x) = A_p x + C_p with A_p = c_p/(p-1) + A_{p'} (1 + c_p/(p-1)), C_p = -c_p delta_p + C_{p'}.
usage: python dens.py params.json [--plain] [--theta=t]   (theta default 1/c per stage)
"""
import json, sys, math
from fractions import Fraction as F


def run(primes, deltas, plain=False, theta_scale=F(1), exact=True):
    num = (lambda *v: F(*v)) if exact else (lambda *v: float(F(*v)))
    S = primes; assert S[0] == 3 and S == sorted(S) and len(deltas) == len(S) - 1
    stages = list(zip(S[1:], [num(d) for d in deltas]))
    # thresholds N_p (integer: states x >= N are affine)
    N = {}; Nm = 0
    for p, d in reversed(stages):
        Nm = max(Nm, math.floor(d * (p - 1)) + 1); N[p] = Nm
    W = None  # next-stage value: (table dict x->val for x < N, A, C, Nnext)
    for p, d in reversed(stages):
        c = 1 / (1 - d); th = theta_scale / c
        if W is None:
            Wt, WA, WC, WN = {}, num(0), num(0), 1
        else:
            Wt, WA, WC, WN = W
        def Wf(y):
            return Wt[y] if y < WN else WA * y + WC
        A = c / (p - 1) + WA * (1 + c / (p - 1)); C = -c * d + WC
        table = {}
        for x in range(1, N[p]):
            # B(x) = sum_{v>=1} p^-v (W(x(v+1)) - W(xv)); affine once x v >= WN
            Bx = num(0); v = 1
            while x * v < WN:
                Bx += (Wf(x * (v + 1)) - Wf(x * v)) / num(p) ** v; v += 1
            Bx += WA * x * (num(1) / num(p) ** v) * num(p) / (p - 1)  # tail sum_{u>=v} p^-u * WA x
            a = num(x) / (p - 1)
            if a < d:
                g = num(0); kap = 1 / (1 - a)
            else:
                g = c * (a - d); kap = c
            Dl = num(0) if plain else c - kap
            table[x] = g + Wf(x) + c * Bx - Dl * min(Bx, th)
        W = (table, A, C, N[p])
    Wt, WA, WC, WN = W
    # U = E V(D_3): P(D=1)=1/3, P(D=d)=4/3^d (d>=2)
    U = num(0); tailP = num(1); tailE = 1 + num(2) / 2  # P(D>=d), E[D 1{D>=d}] for d=1
    for dd in range(1, WN):
        pd = num(1, 3) if dd == 1 else num(4) / num(3) ** dd
        U += pd * Wt[dd]; tailP -= pd; tailE -= pd * dd
    U += WA * tailE + WC * tailP
    return U


if __name__ == "__main__":
    params = json.load(open(sys.argv[1]))
    plain = "--plain" in sys.argv
    ts = F(1)
    for a in sys.argv:
        if a.startswith("--theta="): ts = F(a.split("=")[1])
    deltas = [s[0] for s in params["stages"]]
    assert all(s[1] == 0 for s in params["stages"])
    U = run(params["primes"], deltas, plain, ts)
    print(params["name"], "plain" if plain else "density", float(U), "<1" if U < 1 else ">=1")

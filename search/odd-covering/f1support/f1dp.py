"""Density DP (omega/DENSITY.md section 2) with exponent caps, for the family
F1 = {v3(Q) <= 2, v5(Q) <= 1} restricted to a finite prime support.  SEARCH code.

Stage p (p = p_2..p_k), cap h_p (None = unbounded), w_p = sum_{e=1}^{h_p} p^-e:
  a = x w_p ; g = c (a - d)_+ ; kappa = 1/(1-a) if a < d else c ; Delta = c - kappa
  B(x) = sum_{v=1}^{h_p} p^-v (W(x(v+1)) - W(xv))
  V_p(x) = g + W(x) + c B(x) - Delta min(B(x), theta),  theta = ts / c
U = sum_d P(D3 = d) V_{p_2}(d), D3 in {1,2,3} (v3 <= 2):
  start 'g95' : gamma3 = 9/5 -> (2/5, 2/5, 1/5);  start 'c1' : Lemma C1 -> (1/2, 1/4, 1/4).
Affine region: x >= N_p, where every later stage has x w_q >= d_q; there
V_p(x) = A_p x + C_p, A_p = c w + A'(1 + c w), C_p = -c d + C'.
usage: python f1dp.py 3,5,7,... d5,d7,... [g95|c1] [--plain] [--float]
"""
import sys, math
from fractions import Fraction as F

CAPS = {5: 1}
STARTS = {"g95": {1: F(2, 5), 2: F(2, 5), 3: F(1, 5)},
          "c1": {1: F(1, 2), 2: F(1, 4), 3: F(1, 4)}}


def wgt(p, h):
    return F(1, p - 1) if h is None else sum(F(1, p ** e) for e in range(1, h + 1))


def run(S, deltas, start="g95", plain=False, ts=F(1), exact=True, caps=CAPS):
    cv = (lambda q: q) if exact else float
    assert S[0] == 3 and S == sorted(S) and len(deltas) == len(S) - 1
    st = []
    for p, d in zip(S[1:], deltas):
        h = caps.get(p)
        st.append((p, h, cv(wgt(p, h)), cv(F(d))))
    # thresholds
    N = {}; Nm = 1
    for p, h, w, d in reversed(st):
        Nm = max(Nm, math.floor(F(d) / F(w)) + 1 if exact else math.floor(d / w) + 1); N[p] = Nm
    Wt, WA, WC, WN = {}, cv(F(0)), cv(F(0)), 1
    for p, h, w, d in reversed(st):
        c = 1 / (1 - d); th = cv(F(ts)) / c
        Wf = (lambda Wt, WA, WC, WN: (lambda y: Wt[y] if y < WN else WA * y + WC))(Wt, WA, WC, WN)
        A = c * w + WA * (1 + c * w); C = -c * d + WC
        table = {}
        for x in range(1, N[p]):
            Bx = cv(F(0)); v = 1; ip = 1 / cv(F(p)); pv = ip  # pv = p^-v
            while (h is None or v <= h) and x * v < WN:
                Bx += (Wf(x * (v + 1)) - Wf(x * v)) * pv; v += 1; pv *= ip
            if h is None:
                Bx += WA * x * pv * cv(F(p, p - 1))
            else:
                while v <= h:
                    Bx += WA * x * pv; v += 1; pv *= ip
            a = x * w
            if a < d:
                g = cv(F(0)); kap = 1 / (1 - a)
            else:
                g = c * (a - d); kap = c
            Dl = cv(F(0)) if plain else c - kap
            table[x] = g + Wf(x) + c * Bx - Dl * min(Bx, th)
        Wt, WA, WC, WN = table, A, C, N[p]
    U = cv(F(0))
    for dd, pr in STARTS[start].items():
        U += cv(pr) * (Wt[dd] if dd < WN else WA * dd + WC)
    return U


if __name__ == "__main__":
    S = [int(t) for t in sys.argv[1].split(",")]
    ds = [F(t) for t in sys.argv[2].split(",")]
    start = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "g95"
    U = run(S, ds, start, "--plain" in sys.argv, exact="--float" not in sys.argv)
    print(S, start, float(U), "<1" if U < 1 else ">=1")
    if "--float" not in sys.argv:
        print("exact", U)

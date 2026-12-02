"""Exact-rational generator of the finite-support distortion bound (see SUMMARY.md, 'The bound').

Support S = {3 = p_1 < p_2 < ... < p_k}, processed in increasing order. Parameters per stage
i >= 2: delta_i (Fraction, 0 <= delta_i < 1) and flag f_i in {0,1} (pure-power removal).
  eta_i = (p-1)/(p-2) if f_i else 1;  c_i = 1/(1-delta_i);  gamma_i = c_i eta_i (must be <= p)
  L_i = c_i * eta_i/(p-1) * E( X_i - f_i - a_i )_+,   a_i = delta_i (p-1)/eta_i
  X_i = prod_{j<i} D_j, D_j = 1 + T_j, P(T_j >= e) = gamma_j p_j^-e (e >= 1), gamma_1 = 2.
E(X - b)_+ = E X - b + sum_{u < b} (b - u) P(X = u)   (X >= 1 integer valued), all exact.
usage: python gen.py params.json   (writes bulk/<name>.cert.json, prints the total)
"""
import json, sys, os
from fractions import Fraction as F

def run(params):
    S = params["primes"]; assert S[0] == 3 and S == sorted(S)
    stages = params["stages"]  # list of [delta_str, flag] for S[1:]
    assert len(stages) == len(S) - 1
    gam = [F(2)]
    # distribution of X restricted to values <= H (exact), as dict
    H = 0
    for p, (d, f) in zip(S[1:], stages):
        d = F(d); eta = F(p - 1, p - 2) if f else F(1)
        H = max(H, int(f + d * (p - 1) / eta) + 1)
    def lawD(g, q):
        out = {1: 1 - g / q}
        d = 2
        while d <= H:
            out[d] = g * (q - 1) / F(q) ** d; d += 1
        return out
    dist = lawD(gam[0], 3); EX = 1 + gam[0] / 2
    total = F(0); rows = []
    for p, (d, f) in zip(S[1:], stages):
        d = F(d); assert 0 <= d < 1 and f in (0, 1)
        eta = F(p - 1, p - 2) if f else F(1)
        c = 1 / (1 - d); g = c * eta; assert 1 <= g <= p
        b = f + d * (p - 1) / eta
        e = EX - b + sum((b - u) * pu for u, pu in dist.items() if u < b)
        L = c * eta / (p - 1) * e
        total += L; rows.append([p, str(d), f, float(L), float(total)])
        lw = lawD(g, p); new = {}
        for u, pu in dist.items():
            for dd, pd in lw.items():
                if u * dd <= H: new[u * dd] = new.get(u * dd, 0) + pu * pd
        dist = new; EX *= 1 + g / (p - 1)
    return total, rows

if __name__ == "__main__":
    params = json.load(open(sys.argv[1]))
    total, rows = run(params)
    os.makedirs("bulk", exist_ok=True)
    json.dump(dict(params=params, total=str(total), total_float=float(total), stages=rows),
              open("bulk/%s.cert.json" % params["name"], "w"), indent=1)
    for r in rows: print(r)
    print(params["name"], "TOTAL", total if len(str(total)) < 200 else "(long)", float(total), "<1" if total < 1 else ">=1 FAIL")

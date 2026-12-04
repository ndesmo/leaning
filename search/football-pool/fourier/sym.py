"""Upper bounds for the signed relaxation: x invariant under a group G of Hamming isometries
(coordinate permutations + translations), x integer of either sign, Bx >= 1. Orbit MILP (HiGHS).
Any solution is expanded and verified directly (B x >= 1, sum x)."""
import argparse, itertools, numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from common6 import digits, Bmat, Q, N
ap = argparse.ArgumentParser()
ap.add_argument("--perm", default="", help="comma list of coordinate permutations e.g. 123450")
ap.add_argument("--trans", default="", help="comma list of translation vectors e.g. 111111")
ap.add_argument("--lo", type=float, default=-3); ap.add_argument("--hi", type=float, default=3)
ap.add_argument("--t", type=float, default=120); ap.add_argument("--save", default=None)
a = ap.parse_args()
def toint(d): return sum(di * 3 ** i for i, di in enumerate(d))
gens = []
for p in [p for p in a.perm.split(",") if p]:
    pi = [int(c) for c in p]; gens.append(lambda d, pi=pi: [d[pi[i]] for i in range(N)])
for t in [t for t in a.trans.split(",") if t]:
    tv = [int(c) for c in t]; gens.append(lambda d, tv=tv: [(x + y) % 3 for x, y in zip(d, tv)])
orb = [-1] * Q; norb = 0
for w in range(Q):
    if orb[w] >= 0: continue
    stack = [w]; orb[w] = norb
    while stack:
        v = stack.pop()
        for g in gens:
            u = toint(g(digits(v)))
            if orb[u] < 0: orb[u] = norb; stack.append(u)
    norb += 1
P = np.zeros((Q, norb)); P[np.arange(Q), orb] = 1
B = Bmat().astype(float)
A = B @ P  # rows: points; duplicates fine
sizes = P.sum(0)
res = milp(sizes, constraints=LinearConstraint(A, 1, np.inf), integrality=np.ones(norb),
           bounds=Bounds(a.lo, a.hi), options={"time_limit": a.t})
if res.x is None:
    print(a.perm, a.trans, "orbits", norb, "status", res.status, "no solution"); raise SystemExit
y = np.rint(res.x).astype(int); x = P.astype(int) @ y
f = Bmat() @ x
print(f"perm={a.perm} trans={a.trans} orbits={norb} status={res.status} sum x={x.sum()} dual={res.mip_dual_bound:.2f} "
      f"verify: min f={f.min()} (>=1: {f.min() >= 1}), x range [{x.min()},{x.max()}], #neg={int((x<0).sum())}", flush=True)
if a.save: np.savetxt(a.save, x, fmt="%d")

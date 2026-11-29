#!/usr/bin/env python3
"""count_ctl.py M n PATJSON -- count control for the pattern reduction.

Counts the prime-value assignments psi (primes <= n -> G) for which SOME B' (0 in B', |B'| = |G|/n)
gives psi([n]) + B' = G, computed through the pipeline: union over all classes of zpat.py and over
all Aut(H)-images of each class pattern Z of the solution sets of the (F0)+(F1) system for Z
(no symmetry breaking).  Compare with brute_nc.py / ncsat --count (pass18 README table).
"""
import sys, json, itertools
from ortools.sat.python import cp_model
from common import Group
from psisolve import build


class CB(cp_model.CpSolverSolutionCallback):
    def __init__(self, x, keys, acc):
        super().__init__(); self.x = x; self.keys = keys; self.acc = acc
    def on_solution_callback(self):
        self.acc.add(tuple(self.Value(self.x[k]) for k in self.keys))


def main():
    M = tuple(int(t) for t in sys.argv[1].split(',')); n = int(sys.argv[2])
    pat = json.load(open(sys.argv[3])); g = Group(M); perms = g.X_perms()
    acc = set()
    for ci, c in enumerate(pat['classes']):
        imgs = set(tuple(sorted(p[i] for i in c['Z'])) for p in perms)
        for Z in imgs:
            mdl, x, P = build(g, n, list(Z), None)
            keys = sorted(x)
            s = cp_model.CpSolver(); s.parameters.enumerate_all_solutions = True; s.parameters.num_workers = 1
            before = len(acc); s.Solve(mdl, CB(x, keys, acc))
        print("class %d (|Z|=%d, %d images): union now %d" % (ci, len(c['Z']), len(imgs), len(acc)), flush=True)
    print("COUNT M=%s n=%d : %d" % (M, n, len(acc)))


if __name__ == '__main__':
    main()

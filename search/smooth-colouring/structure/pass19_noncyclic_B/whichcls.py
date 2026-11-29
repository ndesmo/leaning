#!/usr/bin/env python3
"""whichcls.py WIT PATJSON -- zero pattern of the witness B' and the classes whose Aut-orbit contains it."""
import sys, json
from common import Group
L = open(sys.argv[1]).read().split("\n"); hd = dict(t.split("=") for t in L[0].split())
M = tuple(int(x) for x in hd['G'].split(',')); g = Group(M)
B = [tuple(int(x) for x in h.split(',')) for h in L[2][2:].split(';')]
ZB = set(i for i, kt in enumerate(g.X) if g.vanishes(B, kt))
p = json.load(open(sys.argv[2])); perms = g.X_perms()
print("Z(B') =", sorted(g.X[i] for i in ZB))
for ci, c in enumerate(p['classes']):
    if any(ZB <= set(q[i] for i in c['Z']) for q in perms): print("contained in an image of class", ci)

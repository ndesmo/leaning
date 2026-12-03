"""Independent check of a labelled K-witness (uses lib.py DP, not the CNF):
signotope axiom, no n-gon, labelled chain rule. Usage: python kcheck.py file.json"""
import sys, json, itertools
from lib import chain_tables, stats
d = json.load(open(sys.argv[1])); n, N = d['n'], d['N']
trip = list(itertools.combinations(range(N), 3))
sig = {t: d['sig'][k] == '1' for k, t in enumerate(trip)}
lab = d['labels']
ok = True
for i, j, k, l in itertools.combinations(range(N), 4):
    seq = [sig[(i, j, k)], sig[(i, j, l)], sig[(i, k, l)], sig[(j, k, l)]]
    if sum(seq[x] != seq[x + 1] for x in range(3)) > 1: ok = False; print('axiom fails', i, j, k, l); break
cu, ca, po = stats(sig, N)
if po >= n: ok = False; print('n-gon')
for cup, lim in ((True, n - 1), (False, n - 2)):
    tab = chain_tables(sig, N, cup)
    for s in range(N):
        for t in range(s + 1, N):
            if tab[s][t] + (lab[s] == 'c') + (lab[t] == 'b') > lim: ok = False; print('rule fails', cup, s, t)
print(sys.argv[1], 'N', N, 'cup', cu, 'cap', ca, 'poly', po, 'OK' if ok else 'FAIL')

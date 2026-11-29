"""cmp_j3dfs.py -- progress of out/n195/ck.txt and per-task agreement with ../pass24_j222/out/n195_222/ck.txt.
Task correspondence: out/map195.txt (their id, our id, weight), made by
  cover.exe 195 3 2 5 2 13 2 --map ../pass24_j222/out/n195_222/ck.txt
which canonicalises their (psi(2), psi(3)) under OUR unit-group action. It is a weight-preserving bijection."""
import collections
mp = {}
for l in open('out/map195.txt'):
    a, b, w = map(int, l.split()); mp[b] = a
th = {}
for l in open('../pass24_j222/out/n195_222/ck.txt'):
    f = l.split()
    if f[4] == 'done': th[int(f[1])] = f[5]
mine, tmo, wdone = {}, set(), 0
for l in open('out/n195/ck.txt'):
    f = l.split()
    i = int(f[1])
    if f[4] == 'done':
        if i not in mine: wdone += int(f[f.index('weight') + 1])
        mine[i] = f[5]
    else: tmo.add(i)
tmo -= set(mine)
c = collections.Counter(mine.values())
dis = [i for i in mine if th[mp[i]] != mine[i]]
print("done %d / 123913 (weight %d / 1445900625)  %s  pending-after-timeout %d  disagreements-with-j3dfs %d %s"
      % (len(mine), wdone, dict(c), len(tmo), len(dis), dis[:10]))

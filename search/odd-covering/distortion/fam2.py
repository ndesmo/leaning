from fam import run
import itertools
P=[7,11,13,17,19,23,29]
for a,b in itertools.combinations(P,2):
    if a>13: break
    v=min(run([a,b],{},d0=d) for d in [0.24,0.28,0.32])
    print('excl',a,b,'%.4f'%v,flush=True)
for q in [7,11,13]:
  for caps in [{5:1},{3:2},{5:1,3:2},{5:1,7:1},{5:1,11:1}]:
    if q in caps: continue
    g3 = 2.0 if 3 not in caps else 1.8
    v=min(run([q],caps,g3,d0=d) for d in [0.24,0.28,0.32])
    print('excl',q,'caps',caps,'%.4f'%v,flush=True)

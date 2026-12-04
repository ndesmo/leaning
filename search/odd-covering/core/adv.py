"""Adversary search for the core value V(g3,g5) on Z/3^a x Z/5^b. Lower bounds (exact for the
found class choice, via the closed form, which is cross-checked against the LP)."""
import sys, json, time
from core import Core
a,b=int(sys.argv[1]),int(sys.argv[2]); iters=int(sys.argv[3]) if len(sys.argv)>3 else 2000
G3=[1.0,1.25,1.5,1.65,1.8,1.9,2.0]; G5=[1.0,1.1,1.2,1.27,4/3,1.42,1.5]
C=Core(a,b); out={}
t=time.time()
for g3 in G3:
    for g5 in G5:
        v,cls=C.search(g3,g5,iters=iters,restarts=3)
        out['%g,%g'%(g3,g5)]=dict(V=v,cls={'%d,%d'%k:v_ for k,v_ in cls.items()})
        print(g3,round(g5,3),round(v,4),round(time.time()-t),flush=True)
json.dump(out,open('bulk/adv_%d_%d.json'%(a,b),'w'),indent=0)

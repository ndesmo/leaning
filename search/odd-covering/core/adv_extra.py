import sys, json
from core import Core
a,b=int(sys.argv[1]),int(sys.argv[2]); C=Core(a,b); out={}
for g3,g5 in [(2.25,1.0),(2.25,1.2),(2.25,1.333),(2.5,1.0),(2.5,1.2),(3,1.0),(3,1.2),(4,1.0),(4,1.2),(1,2),(1,3),(1.25,2),(1.5,2),(2.0,2.0),(3,1.333),(4,1.333)]:
    v,cls=C.search(g3,g5,iters=3000,restarts=3)
    out['%g,%g'%(g3,g5)]=dict(V=v,cls={'%d,%d'%k:v_ for k,v_ in cls.items()}); print(g3,g5,round(v,4),flush=True)
json.dump(out,open('bulk/advx_%d_%d.json'%(a,b),'w'),indent=0)

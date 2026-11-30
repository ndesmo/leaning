import json
from F_grid import best_rest
G3=[1.0,1.25,1.5,1.65,1.8,1.9,2.0]; G5=[1.0,1.1,1.2,1.27,4/3,1.42,1.5]
out={}
for g3 in G3:
    for g5 in G5:
        out['%g,%g'%(g3,g5)]=best_rest(g3,g5); print(g3,g5,out['%g,%g'%(g3,g5)],flush=True)
json.dump(out,open('bulk/F_grid.json','w'),indent=0)

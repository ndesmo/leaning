# Precompute worst-case F*(q,e) = max over configs (all q^j fixed) of min_mu sum_j max_b mu(b mod q^j).
import json, time
from prodnode import configs, minF
tab={}
for q in [3,5,7,11,13,17,19,23,29,31,37,41,43,47]:
    e=1
    while q**e<=625 and len([1 for _ in range(1)]):
        t=time.time(); B=list(range(1,e+1)); cs=configs(q,e,B)
        w=max((minF(q,e,B,c)[0],c) for c in cs)
        tab[f"{q}^{e}"]={"F":w[0],"worst":w[1],"nconf":len(cs)}
        print(q,e,len(cs),w,round(time.time()-t,1),flush=True)
        e+=1
        if q**e>2200: break
json.dump(tab,open('Fstar_table.json','w'),indent=1)

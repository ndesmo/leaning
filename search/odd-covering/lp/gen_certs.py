# Generator: for all odd abundant L <= N (DFS enumeration in crit.py), find k-vector with value<1.
# Writes certs_N.json: {"N":..., "certs":[[L,[[q,e,k],...]],...], "survivors":[...]}
import sys, json, time
from crit import odd_abundant, best
N=int(float(sys.argv[1])); t=time.time()
xs=odd_abundant(N); certs=[]; surv=[]
for L,fac in sorted(xs):
    v,k=best(fac)
    (certs if v<1-1e-9 else surv).append([L,[[q,e,kk] for (q,e),kk in zip(fac,k)],v])
print("N",N,"abundant",len(xs),"certified",len(certs),"survivors",len(surv),"time",round(time.time()-t,1))
print("smallest survivors:",[s[0] for s in surv[:10]])
json.dump({"N":N,"certs":[c[:2] for c in certs],"survivors":[s[0] for s in surv]},open(f"certs_{sys.argv[1]}.json","w"),separators=(',',':'))

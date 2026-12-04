"""float coordinate descent on delta_p (exploration only) -> family JSON for cert_gen."""
import explore2 as E, numpy as np, sys, json
from fractions import Fraction as F
name=sys.argv[1]; excl=[int(x) for x in sys.argv[2].split(',') if x]; caps={int(k):int(v) for k,v in (s.split(':') for s in sys.argv[3].split(',') if s)}
P1=2000; NOPT=int(sys.argv[4]) if len(sys.argv)>4 else 20
H=int(0.5*P1)+20
g3=F(2) if 3 not in caps else 1/(1-sum(F(1,3**e) for e in range(1,caps[3]+1)))
order=[int(p) for p in E.PR if p>=5 and p not in excl and p<=P1]
def total(dl,d0,dm):
    ex,_,M,_=E.evaluate(order,{3:float(g3)},lambda p:dl.get(p,d0),P1,H,caps=caps)
    mid,M3=E.mid_fast(M,P1,excl,dm)
    return ex+mid+E.tail_after_1e7(M3)
d0=min([0.22,0.25,0.28,0.31,0.34],key=lambda d:total({},d,0.4))
dm=min([0.3,0.35,0.4,0.45],key=lambda m:total({},d0,m))
dl={}
for sweep in range(2):
  for p in order[:NOPT]:
    cur=dl.get(p,d0); best=(total(dl,d0,dm),cur)
    for cand in np.clip(cur+np.array([-.06,-.03,-.015,.015,.03,.06]),0.005,0.5):
        dl[p]=float(cand); v=total(dl,d0,dm)
        if v<best[0]: best=(v,float(cand))
    dl[p]=best[1]
  print(name,'sweep',sweep,best[0],flush=True)
rat=lambda x: str(min(F(round(x*400),400),F(1,2)))
fam=dict(name=name,excluded=excl,caps={str(k):v for k,v in caps.items()},gamma3=str(g3),H=H,dstar=12,P1=P1,kmax=6,
         delta={str(p):rat(dl.get(p,d0)) for p in order},delta_mid=rat(dm),float_estimate=total(dl,d0,dm))
json.dump(fam,open('families/%s.json'%name,'w'),indent=0)
print(name,'done',fam['float_estimate'])

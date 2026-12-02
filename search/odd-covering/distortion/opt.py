import explore2 as E, numpy as np, sys, json
excl=[int(x) for x in sys.argv[1].split(',')]; P1=int(sys.argv[2]); NOPT=int(sys.argv[3])
order=[int(p) for p in E.PR if p>=5 and p not in excl and p<=P1]
H=int(0.5*P1)+10
def total(dl,dm=0.4,d0=0.3):
    f=lambda p: dl.get(p,d0)
    ex,_,M,parts=E.evaluate(order,{3:2.0},f,P1,H)
    mid,M3=E.mid_fast(M,P1,excl,dm)
    return ex+mid+E.tail_after_1e7(M3),ex,mid
dl={}
base=total(dl); print('base',base,flush=True)
opt_primes=order[:NOPT]
for sweep in range(2):
  for p in opt_primes:
    cur=dl.get(p,0.3); best=(total(dl)[0],cur)
    for cand in np.clip(cur+np.array([-.08,-.04,-.02,.02,.04,.08]),0.01,0.5):
        dl[p]=float(cand); v=total(dl)[0]
        if v<best[0]: best=(v,float(cand))
    dl[p]=best[1]
  print('sweep',sweep,total(dl),{p:round(v,3) for p,v in dl.items()},flush=True)

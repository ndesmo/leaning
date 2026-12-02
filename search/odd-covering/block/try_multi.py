import time
from blocklib import *

for L in [34459425,38513475,80405325,89864775,11486475]:
    fac=factor(L); t=time.time(); bv=-1
    for ks in kvecs(fac):
        v,_=nu_multi(fac,ks)
        if v>bv: bv=v;bk=ks
    v,tr=nu_multi(fac,bk,True)
    print(L,fac,"multi nu %.5f"%v,bk,tr,"%.1fs"%(time.time()-t),flush=True)

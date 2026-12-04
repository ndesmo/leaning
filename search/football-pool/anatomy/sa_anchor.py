"""Dedicated 1-hole search. SA over 73-word sets with energy A*holes(C) + priv(C[0]), where priv(c) = #words covered only by c.
A 73-code with priv(C[0]) = p gives the 72-set C - C[0] with exactly p holes, all inside one ball (so this rewards
clustered holes). p<=1 would be a 1-hole 72-set, p=0 a 72-code.
usage: python sa_anchor.py restarts seed iters A outfile   (writes '<holes73> <priv0> w0 w1..w72' per restart)"""
import sys, os, time, numpy as np, numba as nb
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from common import ball
W=729; B=np.array([ball(w,6) for w in range(W)],dtype=np.int32)

@nb.njit(cache=True)
def priv(c,cnt,B):
    p=0
    for j in range(13):
        if cnt[B[c,j]]==1: p+=1
    return p

@nb.njit(cache=True)
def run(K,iters,T0,T1,seed,A,B):
    np.random.seed(seed)
    cnt=np.zeros(W,np.int32); inC=np.zeros(W,np.bool_); code=np.zeros(K,np.int32)
    k=0
    while k<K:
        w=np.random.randint(W)
        if not inC[w]:
            inC[w]=True; code[k]=w; k+=1
            for j in range(13): cnt[B[w,j]]+=1
    holes=0
    for w in range(W):
        if cnt[w]==0: holes+=1
    p0=priv(code[0],cnt,B)
    E=A*holes+p0; best=E; bh=holes; bp=p0; bestcode=code.copy()
    for it in range(iters):
        T=T0*(T1/T0)**(it/iters)
        i=np.random.randint(K); old=code[i]
        if np.random.random()<0.7:
            c=np.random.randint(6); p=1
            for _ in range(c): p*=3
            d=(old//p)%3; nd=(d+1+np.random.randint(2))%3; new=old+(nd-d)*p
        else:
            new=np.random.randint(W)
        if inC[new]: continue
        dh=0
        for j in range(13):
            x=B[old,j]; cnt[x]-=1
            if cnt[x]==0: dh+=1
        for j in range(13):
            x=B[new,j]
            if cnt[x]==0: dh-=1
            cnt[x]+=1
        c0=new if i==0 else code[0]
        np0=priv(c0,cnt,B)
        dE=A*dh+np0-p0
        if dE<=0 or np.random.random()<np.exp(-dE/T):
            inC[old]=False; inC[new]=True; code[i]=new; holes+=dh; p0=np0; E+=dE
            if E<best:
                best=E; bh=holes; bp=p0; bestcode=code.copy()
                if holes==0 and p0<=1: break
        else:
            for j in range(13): cnt[B[new,j]]-=1
            for j in range(13): cnt[B[old,j]]+=1
    return bh,bp,bestcode

if __name__=='__main__':
    R,seed,iters,A,out=int(sys.argv[1]),int(sys.argv[2]),int(float(sys.argv[3])),float(sys.argv[4]),sys.argv[5]
    for r in range(R):
        t=time.time()
        h,p,c=run(73,iters,0.6,0.15,seed*1000003+r,A,B)
        with open(out,'a') as f: f.write(f'{h} {p} '+' '.join(str(int(w)) for w in c)+'\n')
        print(r,h,p,round(time.time()-t,1),flush=True)

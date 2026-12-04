"""Ostergard-style tabu search at fixed size K minimising uncovered words.
Move: pick a random uncovered word h; consider all (codeword c, y in B(h)\C) swaps c->y; take the best
non-tabu one (aspiration if it beats the best). Removed words are tabu for `ten` iterations.
usage: python tabu.py K restarts seed iters_per_restart tenure outfile
Writes every state reaching a new per-restart best <= 2 holes? No: writes the best state of each restart."""
import sys, os, time, numpy as np, numba as nb
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from common import ball
N=6; W=729
B=np.array([ball(w,N) for w in range(W)],dtype=np.int32)
D=np.zeros((W,W),np.int8)
for w in range(W):
    for x in B[w]: D[w,x]=1   # D[w,x]=1 iff dist<=1

@nb.njit(cache=True)
def tabu(K,iters,ten,seed,B,D):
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
    best=holes; bestcode=code.copy()
    tabu_until=np.zeros(W,np.int64)
    unc=np.zeros(W,np.int32)
    for it in range(iters):
        nu=0
        for w in range(W):
            if cnt[w]==0:
                unc[nu]=w; nu+=1
        if nu==0: break
        h=unc[np.random.randint(nu)]
        bd=10**6; bi=-1; by=-1; nties=0
        for jy in range(13):
            y=B[h,jy]
            if inC[y]: continue
            gain=0
            for j in range(13):
                if cnt[B[y,j]]==0: gain+=1
            for i in range(K):
                c=code[i]
                loss=0
                for j in range(13):
                    x=B[c,j]
                    if cnt[x]==1 and D[y,x]==0: loss+=1
                d=loss-gain
                if tabu_until[y]>it and holes+d>=best: continue
                if d<bd:
                    bd=d; bi=i; by=y; nties=1
                elif d==bd:
                    nties+=1
                    if np.random.randint(nties)==0:
                        bi=i; by=y
        if bi<0: continue
        old=code[bi]
        for j in range(13): cnt[B[old,j]]-=1
        for j in range(13): cnt[B[by,j]]+=1
        inC[old]=False; inC[by]=True; code[bi]=by; holes+=bd
        tabu_until[old]=it+ten
        if holes<best:
            best=holes; bestcode=code.copy()
    return best,bestcode

if __name__=='__main__':
    K,R,seed,iters,ten,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),int(float(sys.argv[4])),int(sys.argv[5]),sys.argv[6]
    for r in range(R):
        t=time.time()
        b,c=tabu(K,iters,ten,seed*1000003+r,B,D)
        with open(out,'a') as f: f.write(str(int(b))+' '+' '.join(str(int(w)) for w in sorted(c))+'\n')
        print(r,b,round(time.time()-t,1),flush=True)

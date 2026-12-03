"""Simulated annealing: K words of {0,1,2}^6 minimising number of uncovered words.
usage: python sa.py K restarts [seed] [iters] ; prints histogram; saves best to bulk/ and code<K>.txt if 0 holes."""
import sys, numpy as np, numba as nb, collections, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from common import ball
N=6; W=3**N
B=np.array([ball(w,N) for w in range(W)],dtype=np.int32)  # 729 x 13

@nb.njit(cache=True)
def run(K,iters,T0,T1,seed,B):
    np.random.seed(seed)
    W=B.shape[0]
    cnt=np.zeros(W,np.int32); inC=np.zeros(W,np.bool_)
    code=np.zeros(K,np.int32)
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
    for it in range(iters):
        T=T0*(T1/T0)**(it/iters)
        i=np.random.randint(K); old=code[i]
        # new word: random, or near old (change one coord)
        if np.random.random()<0.7:
            c=np.random.randint(6); p=1
            for _ in range(c): p*=3
            d=(old//p)%3
            nd=(d+1+np.random.randint(2))%3
            new=old+(nd-d)*p
        else:
            new=np.random.randint(W)
        if inC[new]: continue
        delta=0
        for j in range(13):
            x=B[old,j]; cnt[x]-=1
            if cnt[x]==0: delta+=1
        for j in range(13):
            x=B[new,j]
            if cnt[x]==0: delta-=1
            cnt[x]+=1
        if delta<=0 or np.random.random()<np.exp(-delta/T):
            inC[old]=False; inC[new]=True; code[i]=new; holes+=delta
            if holes<best:
                best=holes; bestcode=code.copy()
                if best==0: break
        else:
            for j in range(13): cnt[B[new,j]]-=1
            for j in range(13): cnt[B[old,j]]+=1
    return best,bestcode

def tostr(w): return ''.join(str((w//3**i)%3) for i in range(N))
if __name__=='__main__':
    K=int(sys.argv[1]); R=int(sys.argv[2]); seed=int(sys.argv[3]) if len(sys.argv)>3 else 0
    iters=int(float(sys.argv[4])) if len(sys.argv)>4 else 20_000_000
    hist=collections.Counter(); gb=10**9
    for r in range(R):
        b,c=run(K,iters,0.6,0.15,seed*100000+r,B)
        hist[b]+=1
        if b<gb:
            gb=b; os.makedirs('bulk',exist_ok=True)
            open(f'bulk/best_sa_K{K}_s{seed}.txt','w').write('\n'.join(tostr(int(w)) for w in sorted(c))+'\n')
        print(r,b,flush=True)
        if b==0: break
    print('HIST',K,sorted(hist.items()))

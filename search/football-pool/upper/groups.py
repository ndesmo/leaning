"""Enumerate (signature-deduped) subgroups of S3 wr S6 acting on {0,1,2}^6 and save as generator perms of the 729 words."""
import numpy as np, itertools, random, pickle, sys
from collections import Counter
N=6; W=729
X=np.array([[(w//3**i)%3 for i in range(N)] for w in range(W)])
pw=3**np.arange(N)
S3=list(itertools.permutations(range(3)))
def act(p,s):
    """perm of words: y[p[i]] = s[i][x[i]]"""
    Y=np.zeros_like(X)
    for i in range(N): Y[:,p[i]]=np.array(s[i])[X[:,i]]
    return Y@pw
def order(g):
    h=g.copy(); k=1; idn=np.arange(W)
    while not (h==idn).all(): h=g[h]; k+=1
    return k
def orbits(gens):
    lab=np.arange(W)
    changed=True
    while changed:
        changed=False
        for g in gens:
            m=np.minimum(lab,lab[g])
            # propagate both ways
            m2=m.copy(); np.minimum.at(m2,g,m)
            if (m2!=lab).any(): lab=m2; changed=True
    # normalise
    return lab
def closure(gens,cap):
    idn=tuple(range(W)); seen={idn}; fr=[idn]
    while fr:
        nf=[]
        for h in fr:
            ha=np.array(h)
            for g in gens:
                t=tuple(g[ha])
                if t not in seen:
                    seen.add(t); nf.append(t)
                    if len(seen)>cap: return None
        fr=nf
    return len(seen)
def sig(gens,cap=24):
    o=closure(gens,cap)
    if o is None: return None
    lab=orbits(gens); sizes=Counter(Counter(lab.tolist()).values())
    return (o,tuple(sorted(sizes.items())))
def rand_el(rng,ptype=None):
    p=list(range(N)); rng.shuffle(p)
    s=[rng.choice(S3) for _ in range(N)]
    return p,s
def conj(p,s):
    seen=set(); out=[]
    for i in range(N):
        if i in seen: continue
        c=[]; j=i; prod=(0,1,2)
        while j not in seen:
            seen.add(j); c.append(j)
            prod=tuple(s[j][prod[k]] for k in range(3)); j=p[j]
        o=1; q=prod
        while q!=(0,1,2): q=tuple(prod[q[k]] for k in range(3)); o+=1
        out.append((len(c),o))
    return tuple(sorted(out))
if __name__=='__main__':
    rng=random.Random(1); out={}; seenc=set(); pool=[]
    for t in range(40000):
        p,s=rand_el(rng); c=conj(p,s)
        if c in seenc: continue
        seenc.add(c); g=act(p,s); o=order(g)
        pool.append((g,o,c))
        if o>12 or o==1: continue
        out[('cyc',c)]=[g]
    print('cyclic classes (all orders)',len(seenc),'order<=12:',len(out),flush=True)
    small=[g for g,o,c in pool if 1<o<=6]
    # abelian multi-gen groups of order <=12
    cnt=0
    for t in range(400):
        g=rng.choice(small)
        for h in small:
            if (g[h]==h[g]).all():
                sg=sig([g,h],12)
                if sg and sg[0]>max(order(g),order(h)) and ('m',sg) not in out:
                    out[('m',sg)]=[g,h]; cnt+=1
    print('multi',cnt)
    pickle.dump(out,open('bulk/groups.pkl','wb'))
    print(sorted(Counter(len(v) for v in out.values()).items()))

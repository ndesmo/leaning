import random, itertools
from fractions import Fraction as Fr
def fac(n):
    f={};p=3
    while n>1:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=2
    return f
def M(q,k,j): return Fr(1,(q-1)**j) if j<=k else Fr(1,(q-1)**k*q**(j-k))
def V(f,K):
    P=Fr(1);S=Fr(0)
    for q,e in f.items():
        k=K[q];F=sum(Fr(1,(q-1)**j) for j in range(1,k+1))
        T=1+F+Fr(1,(q-1)**k)*sum(Fr(1,q**i) for i in range(1,e-k+1))
        P*=T;S+=F
    return P-1-S
def muq(q,e,k,a):  # a[j] residue mod q^j for j=1..k
    mass={0:Fr(1)}  # residues mod q^0
    for j in range(1,e+1):
        new={}
        for r,m in mass.items():
            ch=[r+t*q**(j-1) for t in range(q)]
            if j<=k and a[j] in ch:
                for c in ch: new[c]=Fr(0) if c==a[j] else m/(q-1)
            else:
                for c in ch: new[c]=m/q
        mass=new
    return mass
def levels(q,e,mu):
    return {j:{r:sum(m for x,m in mu.items() if x%q**j==r) for r in range(q**j)} for j in range(e+1)}
def trial(L,K,adv):
    f=fac(L); qs=list(f)
    lv={};zero={}
    for q in qs:
        e,k=f[q],K[q]
        a={j:random.randrange(q**j) for j in range(1,k+1)}
        if adv=='chain':  # nest a_{q^j} under previous
            r=random.randrange(q)
            for j in range(1,k+1):
                a[j]=r; r=r+random.randrange(q)*q**j
        if adv=='zero':  # put a_{q^j} under a zeroed node (mass 0)
            r=random.randrange(q); a[1]=r
            for j in range(2,k+1): a[j]=a[j-1]+random.randrange(q)*q**(j-1)  # descendant of zeroed class
        mu=muq(q,e,k,a); lv[q]=levels(q,e,mu); zero[q]=a
        assert sum(mu.values())==1
        for j in range(e+1):
            assert max(lv[q][j].values())<=M(q,k,j),(q,j)
        for j in range(1,k+1): assert lv[q][j][a[j]]==0
    # check classes mod d for all d, max mass vs bound (CRT product), random class mass
    tot=Fr(0)
    divs=[dict(zip(qs,v)) for v in itertools.product(*[range(f[q]+1) for q in qs])]
    for v in divs:
        if all(x==0 for x in v.values()): continue
        bound=1
        for q in qs: bound*=M(q,K[q],v[q])
        mx=1
        for q in qs: mx*=max(lv[q][v[q]].values())
        assert mx<=bound
        pure=[q for q in qs if v[q]>0]
        if len(pure)==1 and v[pure[0]]<=K[pure[0]]: continue  # zeroed, mass 0
        tot+=mx
    assert tot<=V(f,K),(tot,V(f,K))
    return tot
def union_check(L,K):
    # explicit union mass on Z/L with random a_d, using product measure
    f=fac(L); qs=list(f)
    mus={};A={}
    for q in qs:
        k=K[q]; a={j:random.randrange(q**j) for j in range(1,k+1)}
        mus[q]=muq(q,f[q],k,a); A[q]=a
    mu=[Fr(1)]*L
    for x in range(L):
        m=Fr(1)
        for q in qs: m*=mus[q][x%q**f[q]]
        mu[x]=m
    assert sum(mu)==1
    cov=[False]*L
    divs=[d for d in range(2,L+1) if L%d==0]
    for d in divs:
        ff=fac(d)
        if len(ff)==1:
            (q,j),=ff.items()
            if j<=K[q]:
                a=A[q][j]
                assert sum(mu[x] for x in range(a,L,d))==0
                continue
        a=random.randrange(d)
        for x in range(a,L,d): cov[x]=True
    return sum(mu[x] for x in range(L) if cov[x]), V(f,K)
random.seed(1)
for L in [945,1575,3465,2835,81*5*7]:
    f=fac(L)
    for K in itertools.product(*[range(e+1) for e in f.values()]):
        K=dict(zip(f,K))
        for adv in ['rand','chain','zero']:
            for _ in range(3): trial(L,K,adv)
    print(L,'tree/CRT bounds ok for all k')
for L in [945,1575]:
    f=fac(L)
    worst=0
    for K in itertools.product(*[range(e+1) for e in f.values()]):
        K=dict(zip(f,K))
        for _ in range(5):
            u,v=union_check(L,K); assert u<=v; 
    print(L,'union ok')
for L in [945,1575,2835,3465]:
    f=fac(L);print(L,min(float(V(f,dict(zip(f,K)))) for K in itertools.product(*[range(e+1) for e in f.values()])))

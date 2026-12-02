# Closed-form criterion (own argument, see SUMMARY.md): choose k_q in [0,e_q] per prime q^e || L.
#  F_q = sum_{j=1..k} (q-1)^-j ; T_q = 1 + F_q + (q-1)^-k * sum_{i=1..e-k} q^-i
#  value = prod T_q - 1 - sum F_q ; value < 1  =>  Z/L not coverable by distinct moduli >1 dividing L.
import sys, itertools, math
def TF(q,e,k):
    F=sum((q-1.0)**-j for j in range(1,k+1)); G=(q-1.0)**-k*sum(q**-i for i in range(1,e-k+1))
    return 1+F+G, F
def best(fac):
    opts=[[TF(q,e,k)+(k,) for k in range(e+1)] for q,e in fac]
    bv=9e9; bk=None
    for combo in itertools.product(*opts):
        v=math.prod(c[0] for c in combo)-1-sum(c[1] for c in combo)
        if v<bv: bv=v; bk=tuple(c[2] for c in combo)
    return bv,bk
def odd_abundant(N):
    PR=[p for p in range(3,N//945+2,2) if all(p%r for r in range(3,int(p**.5)+1,2))]
    # DFS over odd L<=N (increasing primes) with abundancy pruning; yields (L, fac) with sigma(L)/L>=2
    out=[]
    def ub(i,budget):
        b=1.0; 
        while i<len(PR) and PR[i]<=budget: b*=PR[i]/(PR[i]-1); budget//=PR[i]; i+=1
        return b
    def rec(i,L,ab,fac):
        if ab>=2-1e-12: out.append((L,list(fac)))
        budget=N//L
        if ab*ub(i,budget)<2-1e-12 and ab<2-1e-12: return
        for j in range(i,len(PR)):
            p=PR[j]
            if p>budget: break
            if ab*ub(j,budget)<2-1e-12 and ab<2-1e-12: break
            pe=p; e=1
            while pe<=budget:
                rec(j+1,L*pe,ab*(1-1/(pe*p))/(1-1/p),fac+[(p,e)])
                pe*=p; e+=1
    rec(0,1,1.0,[])
    return out
if __name__=="__main__":
    N=int(float(sys.argv[1]))
    xs=odd_abundant(N); print("odd L<=N with sigma(L)>=2L:",len(xs),flush=True)
    worst=[]; 
    for L,fac in xs:
        v,k=best(fac)
        worst.append((v,L,fac,k))
    worst.sort(reverse=True)
    print("survivors (value>=1):",sum(1 for w in worst if w[0]>=1))
    for w in worst[:15]: print(w)

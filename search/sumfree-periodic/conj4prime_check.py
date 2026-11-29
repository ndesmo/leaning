import sys
def greedy(d, N):
    S=[1,d-1,2*d-1]
    s1=0;s2=0;s3=0
    for x in S:
        s3|=s2<<x; s2|=s1<<x; s1|=1<<x
    z=S[-1]
    while z<N:
        z+=1
        if not (s3>>z)&1:
            S.append(z); s3|=s2<<z; s2|=s1<<z; s1|=1<<z
    return set(S)
def sigma(d,N):
    m=8*d-3; A={1,d-1,4*d-1}|set(range(2*d-1,3*d-1))
    T={z for z in range(m+1,N+1) if (z%m) in range(2*d-2,3*d-2)}
    return {z for z in A if z<=N}|T
bad=0
for d in range(6,61):
    m=8*d-3; N=12*m
    S=greedy(d,N); Sg=sigma(d,N)
    if S!=Sg: bad+=1; print("mismatch",d)
    A=sorted({1,d-1,4*d-1}|set(range(2*d-1,3*d-1)))
    J=range(2*d-2,3*d-2)
    # residue lemma: no 3-sum of distinct elts of residues in J; and s<=10d-6
    rho=[a for a in A]+[j for j in J]  # residues; multiplicity: J residues from T (any number)
    # exclusion covers for j>=1
    P={}
    for i in range(len(A)):
        for k in range(i+1,len(A)): P.setdefault(A[i]+A[k],(A[i],A[k]))
    for j in range(1,11):
        for r in range(3*d-2,10*d-5):
            z=j*m+r; ok=False
            for c in J:
                if r-c in P:
                    a,b=P[r-c]; cc=j*m+c
                    assert len({a,b,cc})==3 and a in Sg and b in Sg and cc in Sg and a+b+cc==z
                    ok=True;break
            if not ok: bad+=1; print("nocover",d,j,r)
    # missing pair sums
    miss=[t for t in range(2*d,7*d-2) if t not in P]
    if miss!=[4*d-2,6*d-4,6*d-3]: bad+=1; print("P",d,miss)
    # survival: brute force 3-sums of Sigma up to N hitting Sigma>=2d
    L=sorted(Sg); Ls=set(L)
    for z in L:
        if z<2*d or z>4*m: continue
        for i,a in enumerate(L):
            if 3*a>=z: break
            for b in L[i+1:]:
                c=z-a-b
                if c<=b: break
                if c in Ls: bad+=1; print("hit",d,z,a,b,c)
print("bad",bad)

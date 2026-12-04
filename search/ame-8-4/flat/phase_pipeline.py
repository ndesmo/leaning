"""Stage 2 for support dimension k = 2m+1 (n = 2m parties, ququart = 2 bits): given a configuration file
line (subspaces U_i of F2^r, r = 2n-k), build C = D^perp, verify fact (a) (dim C_A = 1 for all m-sets A),
extract the complementary pairs (u_A, w_A), and solve the exact phase system
    theta(x) - theta(x+u) - theta(x+w) + theta(x+u+w) = pi  (mod 2pi)   for all x in C, all pairs,
first in the Z4-quadratic ansatz theta = (pi/2) q, q(x+y)=q(x)+q(y)+2beta(x,y) (F2-linear system for symmetric beta),
then (if that fails) by the F2 test theta in {0,pi}.  Writes the flat state and checks all m-party marginals.
Usage: python phase_pipeline.py n k configfile [line_index]"""
import sys, itertools, numpy as np
n,k=int(sys.argv[1]),int(sys.argv[2]); m=n//2; cfg=sys.argv[3]; li=int(sys.argv[4]) if len(sys.argv)>4 else 0
line=open(cfg).read().split('\n')[li].split()
U=[sorted(map(int,s.split(','))) for s in line]
cols=[]
for S in U:
    nz=[x for x in S if x]; p=nz[0]; q=nz[1] if len(nz)>1 else 0
    cols+= [p,q]
N=2*n
C=[c for c in range(1<<N) if not (lambda acc: acc)( __import__('functools').reduce(lambda a,i: a^(cols[i] if (c>>i)&1 else 0), range(N), 0))]
assert len(C)==2**k, len(C)
Cset=set(C)
def mask(A): return sum(3<<(2*i) for i in A)
pairs=[]
for A in itertools.combinations(range(n),m):
    if 0 not in A: continue
    Ac=[i for i in range(n) if i not in A]
    CA=[c for c in C if c and not c&~mask(A)]; CAc=[c for c in C if c and not c&~mask(Ac)]
    assert len(CA)==1 and len(CAc)==1, (A,len(CA),len(CAc))
    pairs.append((CA[0],CAc[0]))
print('fact (a) verified: every %d-set A has dim C_A = 1; %d complementary pairs'%(m,len(pairs)))
# coordinates of C in a basis
basis=[]; 
for c in C:
    red=c
    for b in sorted(basis,reverse=True):
        red=min(red,red^b)
    if red: basis.append(red)
basis=basis[:k]
# express vectors in basis via brute force table
coord={}
for v in range(1<<k):
    x=0
    for i in range(k):
        if (v>>i)&1: x^=basis[i]
    coord[x]=v
assert len(coord)==2**k
# symmetric beta: unknowns beta_ij i<=j ; equation sum_{i,j} u_i w_j beta_ij = 1
var={}
for i in range(k):
    for j in range(i,k): var[(i,j)]=len(var)
rows=[]
for (u,w) in pairs:
    cu,cw=coord[u],coord[w]; r=0
    for i in range(k):
        for j in range(k):
            if (cu>>i)&1 and (cw>>j)&1: r^=1<<var[(min(i,j),max(i,j))]
    rows.append((r,1))
# gaussian elimination over F2
piv={}; ok=True
for r,b in rows:
    for p in sorted(piv,reverse=True):
        if (r>>p)&1: r^=piv[p][0]; b^=piv[p][1]
    if r==0:
        if b: ok=False; break
        continue
    p=r.bit_length()-1; piv[p]=(r,b)
print('Z4-quadratic ansatz solvable:',ok)
if ok:
    sol=0
    for p in sorted(piv):
        r,b=piv[p]; val=b
        for q in range(p):
            if (r>>q)&1 and (sol>>q)&1: val^=1
        if val: sol|=1<<p
    beta=np.zeros((k,k),int)
    for (i,j),t in var.items():
        bit=(sol>>t)&1; beta[i,j]=bit; beta[j,i]=bit
    def q4(v):  # Z4 quadratic form with polar 2*beta: q(v)=sum_i beta_ii v_i + 2 sum_{i<j} beta_ij v_i v_j
        bits=[(v>>i)&1 for i in range(k)]
        return (sum(beta[i,i]*bits[i] for i in range(k)) + 2*sum(beta[i,j]*bits[i]*bits[j] for i in range(k) for j in range(i+1,k)))%4
    psi=np.zeros(1<<N,complex)
    for x in C:
        psi[x]=1j**q4(coord[x])
    # reorder: ququart j = bits (2j,2j+1); numpy reshape uses big-endian leg order -> build explicitly
    T=np.zeros([4]*n,complex)
    for x in C: T[tuple((x>>(2*j))&3 for j in range(n))]=psi[x]
    T/=np.linalg.norm(T)
    worst=0
    for S in itertools.combinations(range(n),m):
        Rr=[j for j in range(n) if j not in S]
        M=np.transpose(T,list(S)+Rr).reshape(4**m,-1); rho=M@M.conj().T
        worst=max(worst,abs(rho-np.eye(4**m)/4**m).max())
    print('flat state built; max deviation of %d-party marginals from I/%d: %.2e'%(m,4**m,worst))
    np.save('bulk/calib_n%d_k%d.npy'%(n,k),T)

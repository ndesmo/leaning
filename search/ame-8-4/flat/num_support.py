"""Numerical probe: minimise sum_A ||rho_A - I/4^m||_F^2 over complex amplitudes supported on a fixed
F2-linear support C (from a configuration line), n even, m = n/2.  Usage:
python num_support.py n k configfile line_index restarts [flat]   ('flat' = phases only, |c_x| fixed)"""
import sys, itertools, numpy as np, functools
from scipy.optimize import minimize
n,k=int(sys.argv[1]),int(sys.argv[2]); cfg=sys.argv[3]; li=int(sys.argv[4]); R=int(sys.argv[5]); flat='flat' in sys.argv
m=n//2; N=2*n
U=[sorted(map(int,s.split(','))) for s in open(cfg).read().split('\n')[li].split()]
cols=[]
for S in U:
    nz=[x for x in S if x]; cols+=[nz[0], nz[1] if len(nz)>1 else 0]
def syn(c): return functools.reduce(lambda a,i: a^(cols[i] if (c>>i)&1 else 0), range(N), 0)
C=np.array([c for c in range(1<<N) if syn(c)==0]); assert len(C)==2**k
# flat index into 4^n tensor with leg j = bits (2j,2j+1), leg 0 most significant
lin=np.zeros(len(C),int)
for t,x in enumerate(C):
    lin[t]=sum(((x>>(2*j))&3)*4**(n-1-j) for j in range(n))
cuts=[A for A in itertools.combinations(range(n),m) if 0 in A]
d=4**m; sig=np.eye(d)/d
import scipy.sparse as sp
RC=[]
for A in cuts:
    Bc=[j for j in range(n) if j not in A]
    rr=np.array([sum(((x>>(2*j))&3)*4**(m-1-i) for i,j in enumerate(A)) for x in C])
    cc=np.array([sum(((x>>(2*j))&3)*4**(m-1-i) for i,j in enumerate(Bc)) for x in C])
    RC.append((rr,cc))
I=sp.identity(d,format='csr')/d
def f_and_g(z):
    f=0; g=np.zeros(len(C),complex)
    for rr,cc in RC:
        M=sp.csr_matrix((z,(rr,cc)),shape=(d,d))
        E=(M@M.conj().T)-I
        f+=np.sum(abs(E.data)**2)   # note: diagonal zeros in E stored or not, both fine
        EM=(E@M).tocsr()
        g+=2*np.asarray(EM[rr,cc]).ravel()
    return f, g
def obj(p):
    if flat:
        z=np.exp(1j*p)/np.sqrt(len(C)); f,g=f_and_g(z)
        return f, 2*np.real(np.conj(g)*1j*z)
    z=p[:len(C)]+1j*p[len(C):]; f,g=f_and_g(z)
    return f, np.concatenate([2*g.real,2*g.imag])
rng=np.random.default_rng(li*1000+7); best=[]
for r in range(R):
    p0=rng.uniform(0,2*np.pi,len(C)) if flat else rng.normal(size=2*len(C))/np.sqrt(2*len(C))
    res=minimize(obj,p0,jac=True,method='L-BFGS-B',options={'maxiter':5000,'ftol':1e-16,'gtol':1e-12})
    best.append(res.fun)
print('n=%d k=%d line=%d %s: residuals per restart:'%(n,k,li,'flat' if flat else 'general'),' '.join('%.2e'%b for b in sorted(best)),flush=True)

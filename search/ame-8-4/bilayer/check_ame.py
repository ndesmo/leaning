"""Independent AME(8,4) checker (from the definition; no shared code). Usage: python check_ame.py state.npy
Computes all 70 four-party reduced states by partial trace and max distance to I/256."""
import sys, itertools, numpy as np
psi=np.load(sys.argv[1]).reshape([4]*8).astype(complex); psi/=np.sqrt(np.sum(abs(psi)**2))
worst=0
for S in itertools.combinations(range(8),4):
    T=[j for j in range(8) if j not in S]
    M=np.transpose(psi,list(S)+T).reshape(256,256)
    rho=M@M.conj().T            # reduced state on S
    worst=max(worst,np.abs(rho-np.eye(256)/256).max())
print("max entrywise deviation from I/256 over 70 marginals:",worst)
print("AME" if worst<1e-8 else "NOT AME")

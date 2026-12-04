"""Independent second proof-by-exhaustion that no F2-linear (8, 2^7, >=5) code over the alphabet F2^2 exists
(different representation from configs.py: codeword/graph form, no projective geometry).
Argument: for such D, projection to pairs 1-4 is injective (kernel words have pair-weight <= 4), so
D = {(x, phi(x)) : x in V}, V = ker(lambda) a hyperplane of F2^8 = (F2^2)^4, phi linear injective.
Up to GL(2,2)^4 x S4 on pairs 1-4, lambda = (l,..,l,0,..,0) with l = first-bit functional on s pairs, s=1..4.
Basis of V: weight-1 vectors first.  The image of the first basis vector (pair-weight 1) must have pair-weight 4;
up to GL(2,2)^4 on pairs 5-8 it is (01,01,01,01).  Then exhaustive DFS over images of the remaining basis
vectors with the check wt(x)+wt(phi x) >= 5 on every new span element."""
import numpy as np, itertools, sys
THR=int(sys.argv[1]) if len(sys.argv)>1 else 5
def pw(v):  # pair weight of 8-bit vector (4 pairs)
    return sum(1 for i in range(4) if (v>>(2*i))&3)
PW=np.array([pw(v) for v in range(256)])
def basis_for(s):
    # lambda_i = bit 0 of pair i for i<s, 0 otherwise. V = {x : sum_{i<s} x_{2i} = 0}
    B=[]
    for i in range(4):
        if i<s: B.append(1<<(2*i+1))          # pair i value 10 (bit1) is in kernel
        else: B+= [1<<(2*i), 1<<(2*i+1)]
    # weight-2 vectors to complete: (bit0 of pair 0)+(bit0 of pair j), j=1..s-1
    for j in range(1,s): B.append(1 | 1<<(2*j))
    assert len(B)==7
    return B
total=0
for s in range(1,5):
    B=basis_for(s)
    # sanity: B independent and spans V
    span={0}
    for b in B: span|={x^b for x in span}
    assert len(span)==128 and all(sum((x>>(2*i))&1 for i in range(s))%2==0 for x in span)
    count=[0]; nodes=[0]
    def dfs(j, spanL, spanR):
        nodes[0]+=1
        if j==7:
            count[0]+=1
            if THR<5 and count[0]>=1: raise StopIteration
            return
        b=B[j]
        L=np.array(spanL); R=np.array(spanR)
        wl=PW[L^0]  # unused
        newL=L^b
        need=THR-np.array([pw(x) for x in newL])   # need pw(R ^ y) >= need for each
        for y in range(256):
            if np.all(PW[R^y]>=need):
                dfs(j+1, spanL+list(newL), spanR+list(R^y))
    first=0b01010101
    try: dfs(1,[0,B[0]],[0,first])
    except StopIteration: pass
    print('lambda support s=%d: complete codes found = %d  (DFS nodes %d)'%(s,count[0],nodes[0]),flush=True)
    total+=count[0]
print('TOTAL', total)

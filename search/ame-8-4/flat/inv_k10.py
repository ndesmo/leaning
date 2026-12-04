"""Invariants of (8,2^6,5) configurations: weight distribution of D, number of point-subspaces,
multiset of dim(U_i+U_j). Prints one representative line index per invariant class. Usage: python inv_k10.py file"""
import sys, itertools, collections
L=[l.split() for l in open(sys.argv[1]) if l.strip()]
reps=collections.OrderedDict()
for li,l in enumerate(L):
    U=[set(map(int,s.split(','))) for s in l]
    def dim(S): return len(S).bit_length()-1
    def sp(A,B): 
        s=set()
        for a in A:
            for b in B: s.add(a^b)
        return s
    A=collections.Counter()
    for h in range(1,64):
        c=sum(1 for S in U if all(bin(h&x).count('1')%2==0 for x in S)); A[8-c]+=1
    pts=sum(1 for S in U if len(S)==2)
    pr=tuple(sorted(collections.Counter(dim(sp(U[i],U[j])) for i,j in itertools.combinations(range(8),2)).items()))
    key=(tuple(sorted(A.items())),pts,pr)
    reps.setdefault(key,[]).append(li)
for k,v in reps.items(): print(len(v),'rep line',v[0],k)

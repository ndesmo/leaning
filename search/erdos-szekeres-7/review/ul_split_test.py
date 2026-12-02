import random, sys
from fractions import Fraction as F
def slope(a,b): return F(b[1]-a[1], b[0]-a[0])
def longest(P, cup):
    # P sorted by x; DP over last edge (i,j)
    n=len(P); best=min(n,1); L={}
    for j in range(n):
        for i in range(j):
            v=2
            for k in range(i):
                s1=slope(P[k],P[i]); s2=slope(P[i],P[j])
                if (s1<s2) if cup else (s1>s2): v=max(v,L[(k,i)]+1)
            L[(i,j)]=v; best=max(best,v)
    return best
def gp(P):
    for a in range(len(P)):
        for b in range(a+1,len(P)):
            for c in range(b+1,len(P)):
                x1,y1=P[a];x2,y2=P[b];x3,y3=P[c]
                if (x2-x1)*(y3-y1)-(y2-y1)*(x3-x1)==0: return False
    return len(set(x for x,_ in P))==len(P)
random.seed(int(sys.argv[1]) if len(sys.argv)>1 else 1)
trials=int(sys.argv[2]) if len(sys.argv)>2 else 2000
bad=0; checked=0
for t in range(trials):
    N=random.randint(8,20)
    mode=t%3
    while True:
        if mode==0: P=[(random.randint(0,10**6),random.randint(0,10**6)) for _ in range(N)]
        elif mode==1: # near-parabola cupish
            P=[(x, x*x//50+random.randint(-300,300)) for x in random.sample(range(0,1000),N)]
        else:
            P=[(x, -(x*x)//50+random.randint(-300,300)) for x in random.sample(range(0,1000),N)]
        if gp(P): break
    P.sort()
    p={}
    for i,x in enumerate(P):
        p[x]=min((y for y in P if y!=x), key=lambda y: slope(x,y))
    U=[x for x in P if p[x][0]>x[0]]; Lw=[x for x in P if p[x][0]<x[0]]
    assert all(p[x] in Lw for x in U) and all(p[x] in U for x in Lw)
    capS=longest(P,False); cupS=longest(P,True)
    capU=longest(U,False) if U else 0; cupL=longest(Lw,True) if Lw else 0
    checked+=1
    if capU>capS-1 or cupL>cupS-1:
        bad+=1; print("VIOLATION",P,capS,capU,cupS,cupL)
print("trials",checked,"violations",bad)

"""SA: minimise uncovered words over M-sets with exactly p words in slice w_0=0. usage: sa.py p secs [M] [seed]"""
import sys, os, random, math, time
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from common import ball
n=6; N=3**n
p=int(sys.argv[1]); T=float(sys.argv[2]); M=int(sys.argv[3]) if len(sys.argv)>3 else 72; seed=int(sys.argv[4]) if len(sys.argv)>4 else 1
rnd=random.Random(seed)
B=[ball(w,n) for w in range(N)]
S0=[w for w in range(N) if w%3==0]; S1=[w for w in range(N) if w%3!=0]
cnt=[0]*N
def add(w,d):
    for v in B[w]: cnt[v]+=d
holes=N
def delta_add(w): return -sum(1 for v in B[w] if cnt[v]==0)
def delta_rem(w): return sum(1 for v in B[w] if cnt[v]==1)
code=set(rnd.sample(S0,p))|set(rnd.sample(S1,M-p))
for w in code: add(w,1)
holes=sum(1 for c in cnt if c==0); best=holes; bestcode=set(code)
TEMP=float(os.environ.get("SATEMP","0.3")); t0=time.time(); it=0
while holes>0 and time.time()-t0<T:
    it+=1
    temp=TEMP
    pool=S0 if rnd.random()<p/M else S1
    inn=[w for w in code if (w%3==0)==(pool is S0)] if it%1==0 else None
    r=rnd.choice(inn); 
    a=rnd.choice(pool)
    if a in code: continue
    d=delta_rem(r); add(r,-1); d+=delta_add(a)
    if d<=0 or rnd.random()<math.exp(-d/temp):
        add(a,1); code.remove(r); code.add(a); holes+=d
        if holes<best: best=holes; bestcode=set(code)
    else: add(r,1)
print(f'p={p} M={M} seed={seed} iters={it} min_holes={best}',flush=True)
if best==0:
    c=sorted(bestcode); print('FOUND',c)

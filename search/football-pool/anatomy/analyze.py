"""Analyse SA end states. usage: python analyze.py  (reads bulk/sa72_*.txt, bulk/sa73_*.txt; writes bulk/analysis.json, prints report)"""
import glob, json, collections, random, itertools, sys
import lib
from lib import W, BALL, dist, counts, holes, private
rng=random.Random(1)
# --- self-test of the equivalence test
C=[lib.fromstr(l) for l in open('../upper/code73.txt') if l.strip()]
perm=list(range(6)); rng.shuffle(perm); sp=[rng.sample(range(3),3) for _ in range(6)]
def apply(C):
    return [sum(sp[i][lib.dig(c)[perm[i]]]*lib.P[i] for i in range(6)) for c in C]
assert lib.sig(C)==lib.sig(apply(C))
rep={}
# ---------- Q1: 2-hole 72-sets
S72=lib.load(glob.glob('bulk/sa72_*.txt'),want=2)+lib.load(glob.glob('bulk/x72_*.txt'),want=2)
dh=collections.Counter(); comp=[]; priv72=collections.Counter(); minpriv72=collections.Counter()
for S in S72:
    H=holes(S); assert len(H)==2
    d=dist(*H); dh[d]+=1
    ws=[w for w in range(W) if H[0] in BALL[w] and H[1] in BALL[w]]
    for w in ws:
        T=S+[w]; assert not holes(T); comp.append(T)
    pr=private(S); priv72.update(len(v) for v in pr.values()); minpriv72[min(len(v) for v in pr.values())]+=1
rep['n72_2hole']=len(S72); rep['hole_distance_hist']=dict(sorted(dh.items()))
rep['n_completions_to_73']=len(comp)
rep['72_private_count_hist']=dict(sorted(priv72.items())); rep['72_min_private_hist']=dict(sorted(minpriv72.items()))
cl72=lib.classes(S72,confirm=False); rep['72_2hole_classes']=len(cl72)
rep['72_class_sizes']=sorted((len(m) for _,m in cl72),reverse=True)[:30]
# ---------- Q2: 73-codes
S73=lib.load(glob.glob('bulk/sa73_*.txt'),want=0)
S73=[sorted(C) for C in {tuple(sorted(C)) for C in S73}]
rep['n73_distinct_sets']=len(S73)
cl73=lib.classes(S73,confirm=False); rep['73_classes']=len(cl73)
sizes=collections.Counter(len(m) for _,m in cl73); rep['73_class_size_hist']=dict(sorted(sizes.items()))
# Chao1-type estimate of the number of classes reachable by this SA
f1,f2=sizes.get(1,0),sizes.get(2,0)
rep['chao1_classes']=len(cl73)+(f1*f1/(2*f2) if f2 else f1*(f1-1)/2)
inv=[]
for r,m in cl73:
    C=S73[r]; cnt=counts(C)
    mult=collections.Counter(cnt); pr=private(C,cnt)
    pc=sorted(len(v) for v in pr.values())
    dd=collections.Counter(dist(a,b) for a,b in itertools.combinations(C,2))
    sl=sorted(tuple(sorted(collections.Counter(lib.dig(c)[i] for c in C).values())) for i in range(6))
    # min holes after deleting one word, and the geometry of the private sets of the weakest words
    minp=pc[0]
    weak=[v for v in pr.values() if len(v)==minp]
    pdiam=[max((dist(a,b) for a,b in itertools.combinations(v,2)),default=0) for v in weak]
    inv.append(dict(rep=r,count=len(m),mult=dict(sorted(mult.items())),private=dict(sorted(collections.Counter(pc).items())),
                    min_private=minp,weak_private_diam=pdiam,dist=dict(sorted(dd.items())),slices=sl,aut=None))
rep['73_min_private_hist']=dict(sorted(collections.Counter(x['min_private'] for x in inv).items()))

rep['73_mult_profiles']=dict(collections.Counter(json.dumps(x['mult']) for x in inv).most_common(15))
rep['73_slice_profiles']=dict(collections.Counter(json.dumps(x['slices']) for x in inv).most_common(15))
rep['73_mindist1_pairs_hist']=dict(sorted(collections.Counter(x['dist'].get(1,0) for x in inv).items()))
# do the completions of 2-hole 72-sets land in SA-found 73 classes?
hashes={lib.sig(S73[r]) for r,_ in cl73}
rep['completions_hash_in_73_classes']=sum(lib.sig(T) in hashes for T in comp[:400]); rep['completions_tested']=min(400,len(comp))
json.dump(dict(rep=rep,inv=inv,reps73=[S73[r] for r,_ in cl73],reps72=[S72[r] for r,_ in cl72]),open('bulk/analysis.json','w'))
for k,v in rep.items(): print(k,':',v)

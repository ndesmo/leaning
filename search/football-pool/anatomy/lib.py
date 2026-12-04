"""Shared helpers for anatomy/: balls, coverage, invariants, equivalence (graph iso via networkx)."""
import os, sys, collections, itertools
import networkx as nx
N=6; W=729
P=[3**i for i in range(N)]
def dig(w): return tuple((w//P[i])%3 for i in range(N))
def dist(a,b): return sum(x!=y for x,y in zip(dig(a),dig(b)))
def ball(w):
    out=[w]
    for i in range(N):
        d=(w//P[i])%3
        for e in range(3):
            if e!=d: out.append(w+(e-d)*P[i])
    return out
BALL=[ball(w) for w in range(W)]
def tostr(w): return ''.join(str(x) for x in dig(w))
def fromstr(s): return sum(int(c)*P[i] for i,c in enumerate(s.strip()))
def counts(C):
    cnt=[0]*W
    for c in C:
        for x in BALL[c]: cnt[x]+=1
    return cnt
def holes(C):
    cnt=counts(C); return [w for w in range(W) if cnt[w]==0]
def private(C,cnt=None):
    cnt=cnt or counts(C)
    return {c:[x for x in BALL[c] if cnt[x]==1] for c in C}
def load(paths,want=None):
    out=[]
    for p in paths:
        for l in open(p):
            t=l.split()
            if not t: continue
            h=int(t[0]); C=[int(x) for x in t[1:]]
            if want is None or h==want: out.append(C)
    return out
def graph(C):
    G=nx.Graph()
    for i in range(N):
        G.add_node(('k',i),t=2)
        for s in range(3):
            G.add_node(('s',i,s),t=1); G.add_edge(('s',i,s),('k',i))
    for c in C:
        G.add_node(('c',c),t=0)
        for i,s in enumerate(dig(c)): G.add_edge(('c',c),('s',i,s))
    return G
def wl(C): return nx.weisfeiler_lehman_graph_hash(graph(C),node_attr='t',iterations=5)
def nm(a,b): return a['t']==b['t']
def equivalent(C1,C2):
    return nx.is_isomorphic(graph(C1),graph(C2),node_match=nm)
def autcount(C,cap=100000):
    G=graph(C); n=0
    for _ in nx.algorithms.isomorphism.GraphMatcher(G,G,node_match=nm).isomorphisms_iter():
        n+=1
        if n>=cap: break
    return n
def sig(C):
    """Equivalence invariant: multiset over codewords of (distance histogram to the other codewords,
    sorted cover multiplicities on its ball, multiset of neighbours' distance histograms at distance 1..2)."""
    cnt=counts(C); D={}
    dg={c:dig(c) for c in C}
    for c in C:
        h=[0]*7
        for e in C:
            if e!=c: h[sum(x!=y for x,y in zip(dg[c],dg[e]))]+=1
        D[c]=tuple(h)
    out=[]
    for c in C:
        nb=tuple(sorted((sum(x!=y for x,y in zip(dg[c],dg[e])),D[e]) for e in C if e!=c and sum(x!=y for x,y in zip(dg[c],dg[e]))<=2))
        out.append((D[c],tuple(sorted(cnt[x] for x in BALL[c])),nb))
    return hash(tuple(sorted(out)))
def classes(codes,confirm=True):
    """Partition codes: buckets by the invariant sig (different sig => inequivalent, rigorous);
    within a bucket, VF2 confirms equivalence (if confirm), else members are lumped together."""
    buckets=collections.defaultdict(list)
    for idx,C in enumerate(codes): buckets[sig(C)].append(idx)
    if not confirm: return [[ids[0],ids] for ids in buckets.values()]
    reps=[]  # list of (rep idx, [members])
    for h,ids in buckets.items():
        local=[]
        for i in ids:
            for r in local:
                if equivalent(codes[r[0]],codes[i]): r[1].append(i); break
            else: local.append([i,[i]])
        reps+=local
    return reps

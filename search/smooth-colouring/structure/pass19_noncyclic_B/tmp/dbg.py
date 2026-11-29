import sys, json, itertools
sys.path.insert(0,'.')
from ortools.sat.python import cp_model
from common import Group
from psisolve import build
from count_ctl import CB
M=(4,3); n=6; g=Group(M); pat=json.load(open('tmp/p_4,3.json'))
for c in pat['classes']:
    acc=set(); mdl,x,P=build(g,n,c['Z'],None); keys=sorted(x)
    s=cp_model.CpSolver(); s.parameters.enumerate_all_solutions=True; s.parameters.num_workers=1; s.Solve(mdl,CB(x,keys,acc))
    print(c['Z'], c['B'], len(acc))
    # check each with B
    B=[tuple(h) for h in c['B']]
    bad=0
    for sol in list(acc):
        psi={}
        for (l,cc),v in zip(keys,sol): psi.setdefault(l,[0,0])[cc]=v
        def ps(a):
            v=[0,0]; 
            for l in P:
                while a%l==0: a//=l; v=[(v[i]+psi[l][i])%M[i] for i in range(2)]
            return v
        sums=set()
        for a in range(1,n+1):
            p=ps(a)
            for b in B: sums.add(((p[0]+b[0])%4,p[1]))
        if len(sums)!=12: bad+=1; ex=(sol,[ps(a) for a in range(1,7)])
    print('bad',bad, ex if bad else '')

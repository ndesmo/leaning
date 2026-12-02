"""Combine core lower bounds V (adversary found, a=4,b=2; checked by verify_core.py) with the
float F(g3,g5) of the later stages; per-cell monotone lower bound min over the box
[g3_k,g3_k+1] x [g5_l,g5_l+1] of V+F >= V(g3_k+1,g5_l+1) + F(g3_k,g5_l)."""
import json
F={}
for line in open('certs/F_all.log'):
    g3,g5,v=line.split(); F[(round(float(g3),3),round(float(g5),3))]=float(v)
V={}
for fn in ['certs/adv_4_2.json','certs/advx_4_2.json']:
    for k,r in json.load(open(fn)).items():
        g3,g5=map(float,k.split(',')); V[(round(g3,3),round(g5,3))]=r['V']
pts=sorted(set(F)&set(V))
print('grid points: g3 g5 V_lb F total')
best=min(pts,key=lambda p:V[p]+F[p])
for p in pts: print('%5.3f %5.3f %.4f %.4f %.4f'%(p[0],p[1],V[p],F[p],V[p]+F[p]))
print('min over grid points:',best,V[best]+F[best])
G3=sorted({p[0] for p in pts}); G5=sorted({p[1] for p in pts})
worst=(9,None)
for i in range(len(G3)-1):
    for j in range(len(G5)-1):
        lo=(G3[i],G5[j]); hi=(G3[i+1],G5[j+1])
        if lo in F and hi in V:
            b=V[hi]+F[lo]; worst=min(worst,(b,lo,hi))
print('min over boxes of the monotone lower bound:',worst)

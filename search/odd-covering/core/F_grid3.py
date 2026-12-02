"""Remaining F(g3,g5) cells (float exploration). Appends 'g3 g5 F' lines to bulk/F_all.log."""
from F_grid import rest
cells=[(1.65,g5) for g5 in [1.0,1.1,1.2,1.27,4/3,1.42,1.5]]+[(1.9,g5) for g5 in [1.0,1.1,1.2,1.27,4/3,1.42,1.5]]\
 +[(1.8,1.27),(1.8,1.42),(2.0,1.27),(2.0,1.42),(1.5,1.5)]\
 +[(2.25,1.0),(2.25,1.2),(2.25,4/3),(2.5,1.0),(2.5,1.2),(3,1.0),(1,2),(1,3),(1.25,2),(1.5,2),(2,2)]
for g3,g5 in cells:
    v=min(rest(g3,g5,d,0.4) for d in [0.22,0.25,0.28,0.31])
    open('bulk/F_all.log','a').write('%g %g %.6f\n'%(g3,g5,v))

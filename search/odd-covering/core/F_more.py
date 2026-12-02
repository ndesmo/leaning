from F_grid import rest
for g3,g5 in [(1.9,2),(1.25,3),(1.5,2.5),(1,2.5),(1.25,2.5)]:
    v=min(rest(g3,g5,d,0.4) for d in [0.22,0.25,0.28,0.31])
    open('bulk/F_all.log','a').write('%g %g %.6f\n'%(g3,g5,v))

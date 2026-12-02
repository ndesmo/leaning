"""Float exploration: rest cost F(gamma3,gamma5) = sum_{p>=11, p!=7} L_p, forward order,
given the 3- and 5-coordinates satisfy DLLY Thm 2.6 hypothesis with gamma3, gamma5.
Also the p=5 distortion stage cost from gamma3 (the current method)."""
import sys; sys.path.insert(0,'../distortion')
import explore2 as E, numpy as np
P1=2000; H=int(0.5*P1)+20
def rest(g3,g5,d0=0.27,dm=0.4,excl=(7,)):
    order=[int(p) for p in E.PR if p>=11 and p not in excl and p<=P1]
    g0={3:g3}
    if g5 is not None: g0[5]=g5
    ex,_,M,_=E.evaluate(order,g0,lambda p:d0,P1,H)
    mid,M3=E.mid_fast(M,P1,excl,dm)
    return ex+mid+E.tail_after_1e7(M3)
def best_rest(g3,g5,excl=(7,)):
    return min(rest(g3,g5,d,m,excl) for d in [0.22,0.25,0.28,0.31] for m in [0.35,0.4,0.45])
if __name__=="__main__":
    for g3 in [1.0,1.5,1.8,2.0]:
        print('g3',g3,' '.join('g5=%.3f:%.4f'%(g5,best_rest(g3,g5)) for g5 in [1.0,1.1,1.2,4/3,1.5]),flush=True)
    print('no 5 coordinate (5 not | Q), g3=2:',best_rest(2.0,None,excl=(5,)))

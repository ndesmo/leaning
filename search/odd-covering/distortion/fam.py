import explore2 as E, numpy as np, sys
def run(excl, caps, g3=2.0, P1=2000, d0=0.27, dm=0.4):
    order=[int(p) for p in E.PR if p>=5 and p not in excl and p<=P1]
    ex,_,M,parts=E.evaluate(order,{3:g3},lambda p:d0,P1,int(0.5*P1)+10,caps=caps)
    mid,M3=E.mid_fast(M,P1,excl,dm)
    return ex+mid+E.tail_after_1e7(M3)

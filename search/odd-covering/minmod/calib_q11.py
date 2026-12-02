import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explore_mm as X, dlly_table as T
HY=dict(X.HYP)
HY['q11']={3:((1,2),'sub'),5:((1,),'sub'),7:((1,),'sub'),11:((),'cond')}
dl={p:float(T.delta(p)) for p in X.E.PR if 5<=p<=10**5}
d=dict(dl); d.update({3:11/200,5:1/20,11:77/640,7:19/100})
v,parts=X.evaluate(HY['q11'],d,P1=100000,H=36000,dm=0.41323,dstar=10,verbose=True,first=(3,5,11,7))
print('q11 DLLY-params',v)

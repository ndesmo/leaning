import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explore_mm as X, dlly_table as T
dl={p:float(T.delta(p)) for p in X.E.PR if 5<=p<=10**5}
dl.update({3:11/200,5:161/3200,13:311/3200,7:303/1600,11:333/1600})
h={3:((1,2),'sub'),5:((1,),'sub'),7:((1,),'sub'),11:((1,),'sub'),13:((1,),'sub')}
v,_=X.evaluate(h,dl,P1=100000,H=36000,dm=0.41323,dstar=10,first=(3,5,13,7,11),verbose=True)
print('DLLY5.1 model',v)
h[3]=((1,),'sub'); v,_=X.evaluate(h,dl,P1=100000,H=36000,dm=0.41323,dstar=10,first=(3,5,13,7,11),verbose=True)
print('same but 9 allowed (sub, delta3=11/200)',v)
for d3 in (1/6,0.12,0.08):
  dl[3]=d3; v,_=X.evaluate(h,dl,P1=30000,H=15000,dm=0.41323,dstar=10,first=(3,5,13,7,11)); print('9 allowed d3',d3,v)

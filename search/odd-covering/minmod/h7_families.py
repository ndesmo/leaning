import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import explore_mm as X, dlly_table as T
dl={p:float(T.delta(p)) for p in X.E.PR if 5<=p<=10**5}
dl.update({3:0.0,5:1/20,11:77/640,7:19/100,13:311/3200})
fams={
 'H7':{3:((1,),'cond'),5:((1,),'cond'),7:((1,),'cond'),11:((),'cond'),13:((),'cond')},
 'H7_no11':{3:((1,),'cond'),5:((1,),'cond'),7:((1,),'cond'),11:((1,),'sub'),13:((),'cond')},
 'H7_no11_13':{3:((1,),'cond'),5:((1,),'cond'),7:((1,),'cond'),11:((1,),'sub'),13:((1,),'sub')},
 'H7_v3le2':{3:((1,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,41,42,43,44,45,46,47,48,49,50,51,52,53,54,55,56,57,58,59),'cond'),5:((1,),'cond'),7:((1,),'cond'),11:((),'cond'),13:((),'cond')},
}
for n,h in fams.items():
  for dd in (dl, {**dl, 5:0.25, 7:1/3, 11:0.2, 13:1/3}):
    v,_=X.evaluate(h,dd,P1=30000,H=15000,dm=0.41323,dstar=10,first=(3,5,11,7,13))
    print(n,round(v,4),flush=True)

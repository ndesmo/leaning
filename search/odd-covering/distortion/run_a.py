import explore2 as E, time, sys
excl=int(sys.argv[1]); P1=int(sys.argv[2])
order=[int(p) for p in E.PR if p>=5 and p!=excl]
for d in [0.3,0.33]:
  for dm in [0.3,0.4,0.5]:
    t=time.time()
    ex,mid,M,parts=E.evaluate(order,{3:2.0},lambda p:d,P1,int(0.5*P1)+10,delta_mid=lambda p:dm)
    print(excl,d,dm,'explicit',round(ex,4),'mid',round(mid,5),'tail',E.tail_after_1e7(M[3]),'tot',round(ex+mid+E.tail_after_1e7(M[3]),4),round(time.time()-t,1),flush=True)

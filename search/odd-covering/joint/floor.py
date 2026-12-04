from tailf import *
import time
t=time.time()
for g7 in [1.0]:
    Yu = prod(prod(Tlaw(1, 3, 2), Tlaw(1, 5, 1)), Tlaw(g7, 7, None))
    print('floor', g7, tail(Yu,0.27,0.4), time.time()-t, flush=True)

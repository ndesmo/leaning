from tailf import *
Yu = prod(prod(Tlaw(1, 3, 2), Tlaw(1, 5, 1)), Tlaw(1, 7, None, emax=12))
Yu = {v:p for v,p in Yu.items() if v<=40}
t = tail_linear(40, ref=Yu)
print([round(x,4) for x in t[:20]])
print('lin', sum(p*t[v] for v,p in Yu.items()), 'direct', tail(Yu))

"""Joint sensitivity grid: largest feasible |S| under (through-cup bound T, (iii) bound N). [own argument, unreviewed]"""
from ip import maxn
Ts = range(13, 5, -1); Ns = range(16, 8, -1)
print("T|N " + " ".join(f"{n:3d}" for n in Ns))
for T in Ts:
    print(f"{T:3d} " + " ".join(f"{maxn({'T': T, 'N': N}):3d}" for N in Ns))

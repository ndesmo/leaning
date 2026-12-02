"""B(L) (k = 1 profile with D_3 law) vs ceiling (D_3 -> E D_3, i.e. constant multiplicity) vs fibre game, finite L."""
import sys, json
from fibre_game import Fibre, search
from ledger import Tlaw
L = int(sys.argv[1]); it = int(sys.argv[2]); F = Fibre(L, core=(3,))
h = F.h; g3 = 1 / (1 - sum(3.0 ** -e for e in range(1, h + 1)))
law = Tlaw(g3, 3, h); mean = sum((t + 1) * pr for t, pr in enumerate(law))
ds = [d for d in F.dprime if d > 1]
# exact scalar B: average over T_3 of constant profile (1+T_3)
B = sum(pr * F.G_of_profile({d: t + 1 for d in ds}) for t, pr in enumerate(law))
ceil = F.G_of_profile({d: mean for d in ds})
best = max((search(F, it, s) for s in range(3)), key=lambda z: z[0])
print(f"L={L} B={B:.4f} ceiling(D3->mean {mean:.3f})={ceil:.4f} fibre-game={best[0]:.4f} recovery={(B - best[0]) / (B - ceil):.1%}")

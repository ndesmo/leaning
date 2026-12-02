"""Stronger adversary search for the fibre game: coordinate ascent over core residues (every residue
of every modulus tried), objective = soft-min over fibres (tau), reported value = true min.
usage: python fibre_ascent.py L core sweeps [start_json ...]"""
import sys, json, numpy as np
from fibre_game import Fibre

L = int(sys.argv[1]); core = tuple(int(c) for c in sys.argv[2].split(',')); sweeps = int(sys.argv[3])
F = Fibre(L, core=core)
ds = [d for d in F.mods if np.gcd(d, F.C) > 1]


def obj(r, tau=0.01):
    vals = np.array([F.G_of_profile(k) for k in F.profiles(r).values()])
    return -tau * np.log(np.mean(np.exp(-vals / tau))), vals.min()


starts = []
for fn in sys.argv[4:]:
    J = json.load(open(fn))
    if 'res3' in J: starts.append({int(k): v for k, v in J['res3'].items()})
    else:
        res = dict(zip(J['mods'], J['results'][0][1])); starts.append({d: res[d] % int(np.gcd(d, F.C)) for d in ds})
rng = np.random.default_rng(0)
starts.append({d: int(rng.integers(np.gcd(d, F.C))) for d in ds})
best = (-1, None)
for r in starts:
    cur, mn = obj(r)
    for sw in range(sweeps):
        changed = False
        for d in ds:
            old = r[d]; bv, br = cur, old
            for x in range(int(np.gcd(d, F.C))):
                if x == old: continue
                r[d] = x; v, _ = obj(r)
                if v > bv + 1e-12: bv, br = v, x
            r[d] = br
            if br != old: changed = True; cur = bv
        mn = obj(r)[1]
        print(f"sweep {sw}: softmin {cur:.4f} min {mn:.4f}", flush=True)
        if not changed: break
    if mn > best[0]: best = (mn, dict(r))
print(f"L={L} core={core}: best adversary min-fibre G = {best[0]:.4f}")
json.dump({"L": L, "core": core, "G": best[0], "res3": {str(k): v for k, v in best[1].items()}},
          open(f"bulk/fibre_ascent_{L}_core{'x'.join(map(str, core))}.json", "w"))

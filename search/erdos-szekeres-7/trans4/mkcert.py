"""Turn a gen.py witness into a certificate: python mkcert.py witness.json k1,k2 out.json"""
import sys, json, itertools as it
d = json.load(open(sys.argv[1])); N = d['N']; keep = [int(x) for x in sys.argv[2].split(',')]
cup = {t: d['sig'][k] == '1' for k, t in enumerate(it.combinations(range(N), 3))}
six = [I for I in it.combinations(range(N), 6) if all(cup[I[r:r + 3]] for r in range(4))]
E = sorted({I[-1] for I in six})
dl = sorted(set(E) - {E[k - 1] for k in keep})
sv = [I for I in six if not set(I) & set(dl)]
assert sv, 'deletion works here'
d.update(keep=keep, deleted=dl, survivor=list(sv[0]),
         claim=f'D7-type set, |E|={len(E)}, deleting E minus positions {keep} leaves a 6-cup')
json.dump(d, open(sys.argv[3], 'w'))
print(sys.argv[3], 'E', E, 'deleted', dl, 'survivor', sv[0], '#survivors', len(sv))

"""Standalone verifier: python verify.py FILE [SIZE]"""
import sys
ws=[l.strip() for l in open(sys.argv[1]) if l.strip()]
assert all(len(w)==6 and set(w)<=set('012') for w in ws), 'bad word'
assert len(set(ws))==len(ws), 'duplicates'
if len(sys.argv)>2: assert len(ws)==int(sys.argv[2]), 'size'
import itertools
bad=[''.join(t) for t in itertools.product('012',repeat=6) if not any(sum(a!=b for a,b in zip(t,w))<=1 for w in ws)]
print(len(ws),'words; uncovered:',len(bad)); sys.exit(1 if bad else 0)

"""Classify 0-hole SA codes in the given files against the exact list bulk/kolev17.json. usage: python match17.py files..."""
import sys, json, collections
from multiprocessing import Pool
from lib5 import canon
def can(C): return canon(C, 5)
if __name__ == '__main__':
    K = {tuple(r['code']): r['aut'] for r in json.load(open('bulk/kolev17.json'))}
    Cs = [[int(x) for x in l.split()[1:]] for f in sys.argv[1:] for l in open(f) if l.split() and l.split()[0] == '0']
    cnt = collections.Counter(K.get(c, 'NEW') for c, a in Pool(12).map(can, Cs))
    print(len(Cs), 'codes; by |Aut|:', sorted(cnt.items(), key=lambda x: -x[0] if x[0] != 'NEW' else 0))

"""Exhaustive r=1 repair: for every 73-code class rep, remove any 2 codewords and add 1 word anywhere (72 words);
report the minimum number of uncovered words. usage: python repair1.py"""
import json, itertools, collections
import lib
reps=json.load(open('bulk/analysis.json'))['reps73']; res=[]
for C in reps:
    cnt=lib.counts(C); best=99
    for a,b in itertools.combinations(C,2):
        c2=list(cnt)
        for x in lib.BALL[a]+lib.BALL[b]: c2[x]-=1
        H=[w for w in set(lib.BALL[a]+lib.BALL[b]) if c2[w]==0]
        cover=collections.Counter(y for w in H for y in lib.BALL[w])
        best=min(best,len(H)-max(cover.values(),default=0))
    res.append(best)
print('min holes after delete-one + move-one, per class:',res)

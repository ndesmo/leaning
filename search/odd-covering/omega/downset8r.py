"""Float (NOT rigorous): k = 8, restricted to supports that do NOT contain {3,...,19}
(q_7 >= 23). DFS over bumps from (3,5,7,11,13,17,23,29); complete by the dominance lemma.
Also prints the minimal passing tuples (children of failing tuples that pass)."""
exec(open('downset.py').read().split('k = int')[0])
k = 8; dmax = 0.5
fails, passes, seen = [], [], set()
def dfs(S):
    t = tuple(S)
    if t in seen: return
    seen.add(t)
    v, a = bnd(S[1:], dmax)
    print("%s %.5f %s %s" % (t, v, "FAIL" if v >= 1 else "ok", [round(x, 2) for x in a]), flush=True)
    if v < 1: passes.append(t); return
    fails.append(t)
    for i in range(2, k):
        T = list(S); T[i] = PR[PR.index(S[i]) + 1]
        if i + 1 < k and T[i] >= T[i + 1]: continue
        if T[6] < 23: continue
        dfs(T)
dfs([3, 5, 7, 11, 13, 17, 23, 29])
print("FAILING:", len(fails)); [print("F", f) for f in fails]
print("PASSING frontier:", len(passes)); [print("P", f) for f in passes]

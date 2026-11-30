"""audit_finite_level.py (pass 18): re-derive the completeness evidence quoted in FINITE_LEVEL.md
straight from the raw output files. Run from anywhere:  python search/smooth-colouring/audit_finite_level.py

For gtile5/6/7 outputs: one 'result=' line per split, the split set is exactly {0..N-1}, every result
is NONE (gtile prints TIMEOUT if its node limit is hit and EXISTS on a solution), and the header fields
(n, p, H, B) are the expected ones.
For dfs2/dfs3 logs: every task id 0..T-1 occurs, no duplicates, every task line says stopped=false
(stopped=true would mean a solution or an abort), and the final summary line says result=NONE with
tasks_done=T/T."""
import glob, gzip, io, os, re, sys, tarfile
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # paths below are relative to this file

ok_all = True
def bad(msg):
    global ok_all; ok_all = False; print("   PROBLEM:", msg)

def gtile_file(path, prog, n, p, H, B, N):
    L = [l for l in open(path) if "result=" in l]
    key = "top" if prog == "gtile5" else "split"
    sp = sorted(int(re.search(key + r"=(\d+)", l).group(1)) for l in L)
    res = {}
    for l in L:
        r = re.search(r"result=(\w+)", l).group(1); res[r] = res.get(r, 0) + 1
        if not l.startswith(prog): bad(f"{path}: line from another program: {l[:40]}")
        if f"n={n} " not in l or f"H={H} " not in l or f"B={B} " not in l: bad(f"{path}: header {l[:90]}")
        if prog != "gtile5" and f" p={p} " not in l: bad(f"{path}: p")
    nodes = sum(int(re.search(r"nodes=(\d+)", l).group(1)) for l in L)
    secs = sum(float(re.search(r"secs=([\d.]+)", l).group(1)) for l in L)
    if sp != list(range(N)): bad(f"{path}: splits {len(sp)} not exactly 0..{N-1}")
    if res != {"NONE": N}: bad(f"{path}: results {res}")
    print(f"{path}: {prog} {len(L)}/{N} parts, results {res}, nodes={nodes:.3e}, cpu_s={secs:.0f}")

def gtile_dir(d, n, p, H, B, N):
    # The part_*.txt files are packed in d/parts.tar.gz (issue #180). Every member is read from the
    # archive (paths inside are repository-relative), so nothing needs unpacking.
    arc, pre = d + "/parts.tar.gz", "search/smooth-colouring/" + d + "/"
    L, ids = [], []
    tf = tarfile.open(arc)
    for mem in tf.getmembers():
        if mem.isdir(): continue
        if mem.name.endswith(".tmp"): bad(f"{arc}: leftover .tmp part {mem.name}"); continue
        if not (mem.isfile() and re.fullmatch(re.escape(pre) + r"part_\d+\.txt", mem.name)):
            bad(f"{arc}: unexpected member {mem.name}"); continue
        f = d + "/" + mem.name[len(pre):]
        ls = [l for l in io.TextIOWrapper(tf.extractfile(mem)) if "result=" in l]
        if len(ls) != 1: bad(f"{f}: {len(ls)} result lines")
        k = int(re.search(r"part_(\d+)\.txt", f).group(1))
        for l in ls:
            if f"split={k}/{N} " not in l: bad(f"{f}: split field {l[:40]}")
        L += ls; ids.append(k)
    tf.close()
    if sorted(ids) != list(range(N)): bad(f"{d}: part ids not exactly 0..{N-1}")
    if glob.glob(d + "/*.tmp"): bad(f"{d}: leftover .tmp parts")
    res = {}
    for l in L:
        r = re.search(r"result=(\w+)", l).group(1); res[r] = res.get(r, 0) + 1
        if not l.startswith("gtile7") or f"n={n} p={p} H={H} B={B} " not in l: bad(f"{d}: header {l[:90]}")
    if res != {"NONE": N}: bad(f"{d}: results {res}")
    nodes = sum(int(re.search(r"nodes=(\d+)", l).group(1)) for l in L)
    secs = sum(float(re.search(r"secs=([\d.]+)", l).group(1)) for l in L)
    print(f"{d}: gtile7 {len(L)}/{N} parts, results {res}, nodes={nodes:.3e}, cpu_s={secs:.0f}")

def dfs_log(path, prog, n, p, level, sym):
    op = gzip.open if path.endswith(".gz") else open
    ids, dup, stopped, starts, finals = set(), 0, 0, [], []
    for l in op(path, "rt", errors="replace"):
        if l.startswith("START"): starts.append(l); continue
        m = re.match(r"task (\d+) done nodes=\d+ completed=\d+/\d+ stopped=(\w+)", l)
        if m:
            t = int(m.group(1)); dup += t in ids; ids.add(t); stopped += m.group(2) != "false"; continue
        if "result=" in l: finals.append(l.strip())
    T = {int(re.search(r"tasks=(\d+)", s).group(1)) for s in starts}
    if len(T) != 1: bad(f"{path}: START lines disagree on task count {T}"); return
    T = T.pop()
    for s in starts:
        want = (f"level={level} " if level else "") + f"n={n} p={p} "
        if want not in s or f"sym={'true' if sym else 'false'}" not in s: bad(f"{path}: START {s[:80]}")
    if ids != set(range(T)): bad(f"{path}: {len(ids)} distinct task ids, expected {T}")
    if dup or stopped: bad(f"{path}: dup={dup} stopped!=false: {stopped}")
    if not finals or "result=NONE" not in finals[-1] or f"tasks_done={T}/{T}" not in finals[-1]:
        bad(f"{path}: final line {finals[-1:]}")
    print(f"{path}: {prog} {len(ids)}/{T} tasks, dup={dup}, stopped=true lines={stopped}, starts={len(starts)}, "
          f"final: {re.search(r'result=\w+', finals[-1]).group(0)}")

G, I = "general/out/", "independent/out/"
print("== level 1 (b_1^p)")
gtile_file(G + "m3_pass2_gtile5_Z9_012.txt", "gtile5", 195, 3, "[9]", "0,1,2", 20)
gtile_file(G + "m3_gtile6_crosscheck_Z9_012.txt", "gtile6", 195, 3, "[9]", "0,1,2", 20)
gtile_file(G + "m5_Z25_coset_n195.txt", "gtile6", 195, 5, "[25]", "coset-of-5Z25", 20)
gtile_file(G + "m13_Z169_coset_n195.txt", "gtile6", 195, 13, "[169]", "coset-of-13Z169", 20)
for p in (3, 5, 13): dfs_log(I + f"dfs2_n195_p{p}.txt", "dfs2", 195, p, None, True)
print("   dfs2 --nosym n=195 p=3 (merged from 3 resumed runs):", open(I + "nosym_n195_p3_coverage.txt").read().strip())
print("== p=3 level 2, 3, 4")
gtile_file(G + "m9_Z27_coset_n195.txt", "gtile7", 195, 3, "[27]", "coset-of-9Z27", 20)
dfs_log(I + "dfs3_n195_p3_L2.log.gz", "dfs3", 195, 3, 2, True)
dfs_log(I + "p8/nosymF_n195_p3_L2.log.gz", "dfs3 --nosym --first", 195, 3, 2, False)
gtile_file(G + "m27_Z81_coset_n195.txt", "gtile7", 195, 3, "[81]", "coset-of-27Z81", 20)
dfs_log(I + "dfs3_n195_p3_L3.log.gz", "dfs3", 195, 3, 3, True)
gtile_dir(G + "g7_n195_hd243", 195, 3, "[243]", "coset-of-81Z243", 400)
dfs_log(I + "p9/dfs3_n195_p3_L4_s2.log.gz", "dfs3", 195, 3, 4, True)
print("== p=5 level 2, 3")
gtile_file(G + "m25_Z125_coset_n195.txt", "gtile7", 195, 5, "[125]", "coset-of-25Z125", 20)
dfs_log(I + "dfs3_n195_p5_L2.log.gz", "dfs3", 195, 5, 2, True)
gtile_dir(G + "g7_n195_hd625", 195, 5, "[625]", "coset-of-125Z625", 400)
dfs_log(I + "p9/dfs3_n195_p5_L3_s2.log.gz", "dfs3", 195, 5, 3, True)
print("ALL CHECKS PASSED" if ok_all else "SOME CHECK FAILED")
sys.exit(0 if ok_all else 1)

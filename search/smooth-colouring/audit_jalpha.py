"""audit_jalpha.py (pass 25): re-read the raw n = 195 checkpoints of the two (J_alpha) solvers that
J_ALPHA.md cites and print one PASS / FAIL / INFO line per check, then a final line. Run from
anywhere:
    python search/smooth-colouring/audit_jalpha.py
Standard library only. Paths are relative to this file's directory. Nothing is re-solved.

alpha is written (alpha_3, alpha_5, alpha_13). The solvers' coordinate order is that of their
command line "P EA Q EB R" (R = the prime with alpha_R = 1):
    (3,2,1): 3 3 5 2 13  -> Z27  x Z25  x Z13
    (2,3,1): 3 2 5 3 13  -> Z9   x Z125 x Z13
    (2,1,2): 3 2 13 2 5  -> Z9   x Z169 x Z5
    (1,2,2): 5 2 13 2 3  -> Z25  x Z169 x Z3

Checks:
  J1  jdfs (pass22_jdfs/out/n195_<a>/ck.txt), per alpha: every "done" line parses; ids are
      0..T-1, each with exactly one done line; every result is UNSAT; no witness file; every
      TIMEOUT line belongs to a task that also has a done line. The split is re-checked HERE with
      own orbit code: the (psi2, psi3) of the T tasks lie in T distinct Aut(G)-orbits
      (Aut(G) = product of unit groups, acting diagonally on the pair), each line's weight is the
      size of its orbit, and the weights sum to |G|^2. So the tasks cover every (psi2, psi3) once.
  J2  jdfs2 (pass24_jdfs2/out/n195_<a>/ck.txt), the same checks with jdfs2's own ids; and the set
      of orbit keys equals jdfs's, with the same result (UNSAT) on every key.
  J3  TIMEOUT reconciliation (jdfs): unique task ids with any TIMEOUT line in ck.txt (the "67"),
      task lines of the --tlimit 0 rerun logs/n195_<a>_run4.log (the "51"), run4 ids subset of the
      TIMEOUT ids, run3's SUMMARY TIMEOUT count = run4's todo; and jdfs2's out/timeout_<a>.txt keys
      are exactly the orbit keys of the TIMEOUT ids.
  J4  jdfs2 reversed order (--order 13,11,7,5) on the TIMEOUT keys (out/o195_<a>/ck.txt): INFO
      (progress only; every done line must be UNSAT and agree with jdfs, otherwise FAIL).
  J5  negative control alpha = (1,1,1) at n = 195: 525/525 UNSAT in both programs.
  J6  validation logs: jdfs2 cmp_v30 / cmp_o30 / cmp_f105 report 0 DISAGREE (sum of agree = 87688);
      jdfs and jdfs2 witness logs: 790 PASS each, 0 FAIL; val_counts logs: every line OK.
  J7  (frontier only) j3dfs (2,2,2) at n = 195 (pass24_j222/out/n195_222/ck.txt): ids 0..123912 each
      done, all UNSAT, TIMEOUT ids all decided. One program.
"""
import glob, os, re, sys
from math import gcd

os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = "structure/"
results = []


def report(cid, status, msg):
    results.append((cid, status))
    print(f"[{status}] {cid}: {msg}")


ALPHA = {  # tag: (moduli in solver coordinate order, expected task count)
    "321": ((27, 25, 13), 29415),
    "231": ((9, 125, 13), 47685),
    "212": ((9, 169, 5), 23443),
    "122": ((25, 169, 3), 36445),
}
LINE = re.compile(r"task (\d+) (\d+),(\d+),(\d+) (\d+),(\d+),(\d+) (done|notdone) (\w+) nodes (\d+) "
                  r"time ([\d.]+) weight (\d+)")


class Orb:
    """per-coordinate canonical form and orbit size of pairs (g2_c, g3_c) under U(m_c) acting
    diagonally; the orbit of a full pair under the product group is the product of these."""
    def __init__(self, mods):
        self.mods = mods
        self.can, self.size = [], []
        for m in mods:
            U = [u for u in range(1, m) if gcd(u, m) == 1]
            can, size = {}, {}
            for a in range(m):
                for b in range(m):
                    if (a, b) in can:
                        continue
                    orb = {((u * a) % m, (u * b) % m) for u in U}
                    k = min(orb)
                    for p in orb:
                        can[p] = k
                    size[k] = len(orb)
            self.can.append(can)
            self.size.append(size)

    def key(self, g2, g3):
        return tuple(self.can[c][(g2[c], g3[c])] for c in range(3))

    def weight(self, k):
        w = 1
        for c in range(3):
            w *= self.size[c][k[c]]
        return w


def read_ck(path):
    done, timeouts, bad = {}, {}, []
    for ln in open(path):
        if not ln.strip():
            continue
        m = LINE.match(ln)
        if not m:
            bad.append(ln.strip()[:60])
            continue
        g = list(map(int, m.groups()[:7]))
        i, g2, g3 = g[0], tuple(g[1:4]), tuple(g[4:7])
        st, res, w = m.group(8), m.group(9), int(m.group(12))
        if st == "done":
            done.setdefault(i, []).append((g2, g3, res, w))
        else:
            timeouts.setdefault(i, []).append((g2, g3, res))
    return done, timeouts, bad


def check_program(name, path, mods, T, orb, witdir):
    probs = []
    done, tos, bad = read_ck(path)
    if bad:
        probs.append(f"{len(bad)} unparsed lines, e.g. {bad[0]}")
    multi = [i for i, v in done.items() if len(v) > 1]
    if multi:
        probs.append(f"{len(multi)} ids with >1 done line")
    if set(done) != set(range(T)):
        probs.append(f"done ids != 0..{T-1} ({len(done)} done)")
    res = {}
    keys = {}
    wsum = 0
    for i, v in done.items():
        g2, g3, r, w = v[0]
        res[r] = res.get(r, 0) + 1
        k = orb.key(g2, g3)
        if k in keys:
            probs.append(f"ids {keys[k][0]} and {i} in the same orbit")
        keys[k] = (i, r)
        if w != orb.weight(k):
            probs.append(f"id {i}: weight {w} != orbit size {orb.weight(k)}")
        wsum += w
    G = mods[0] * mods[1] * mods[2]
    if wsum != G * G:
        probs.append(f"weight sum {wsum} != |G|^2 = {G*G}")
    if set(res) - {"UNSAT"}:
        probs.append(f"results {res}")
    undec = [i for i in tos if i not in done]
    if undec:
        probs.append(f"{len(undec)} TIMEOUT ids never done")
    wits = glob.glob(os.path.join(witdir, "wit*"))
    if wits:
        probs.append(f"witness files {wits[:3]}")
    return done, tos, keys, res, wsum == G * G, probs


all_ok_keys = {}
for tag, (mods, T) in ALPHA.items():
    a = f"({tag[0]},{tag[1]},{tag[2]})"
    orb = Orb(mods)
    d1, to1, k1, r1, wok1, p1 = check_program("jdfs", S + f"pass22_jdfs/out/n195_{tag}/ck.txt", mods, T,
                                              orb, S + f"pass22_jdfs/out/n195_{tag}")
    msg = (f"{len(d1)}/{T} ids done, results {r1}, distinct orbits {len(k1)}, weights = orbit sizes "
           f"and sum = |G|^2: {wok1 and not any('weight' in p for p in p1)}, TIMEOUT lines "
           f"{sum(map(len, to1.values()))} on {len(to1)} ids (all later done)")
    report(f"J1 jdfs alpha={a}", "FAIL" if p1 else "PASS", msg + (" | " + "; ".join(p1[:6]) if p1 else ""))

    d2, to2, k2, r2, wok2, p2 = check_program("jdfs2", S + f"pass24_jdfs2/out/n195_{tag}/ck.txt", mods, T,
                                              orb, S + f"pass24_jdfs2/out/n195_{tag}")
    if set(k2) != set(k1):
        p2.append(f"orbit key sets differ: {len(set(k1) ^ set(k2))}")
    dis = [k for k in k1 if k in k2 and k1[k][1] != k2[k][1]]
    if dis:
        p2.append(f"{len(dis)} keys with different results")
    msg = (f"{len(d2)}/{T} ids done, results {r2}, weights ok {wok2}; orbit keys equal to jdfs's: "
           f"{set(k1) == set(k2)}, same result on {len(k1) - len(dis)}/{len(k1)} keys, "
           f"TIMEOUT lines {sum(map(len, to2.values()))}")
    report(f"J2 jdfs2 alpha={a}", "FAIL" if p2 else "PASS", msg + (" | " + "; ".join(p2[:6]) if p2 else ""))

    # J3 reconciliation
    p3 = []
    run4 = S + f"pass22_jdfs/logs/n195_{tag}_run4.log"
    r4ids, todo4 = set(), None
    for ln in open(run4):
        m = re.search(r"todo=(\d+)", ln)
        if m and ln.startswith("jdfs"):
            todo4 = int(m.group(1))
        m = re.match(r"task (\d+) ", ln)
        if m:
            r4ids.add(int(m.group(1)))
    sum3 = None
    for ln in open(S + f"pass22_jdfs/logs/n195_{tag}_run3.log"):
        m = re.search(r"SUMMARY: .* TIMEOUT (\d+)", ln)
        if m:
            sum3 = int(m.group(1))
    if not r4ids <= set(to1):
        p3.append("run4 ids not all TIMEOUT ids")
    if todo4 != len(r4ids) or sum3 != todo4:
        p3.append(f"run3 SUMMARY TIMEOUT {sum3}, run4 todo {todo4}, run4 task lines {len(r4ids)}")
    tokeys = set()
    for ln in open(S + f"pass24_jdfs2/out/timeout_{tag}.txt"):
        if ln.strip():
            x, y = ln.split()
            tokeys.add(orb.key(tuple(map(int, x.split(","))), tuple(map(int, y.split(",")))))
    want = {orb.key(*to1[i][0][:2]) for i in to1}
    if tokeys != want:
        p3.append(f"timeout_{tag}.txt keys != TIMEOUT-id keys ({len(tokeys)} vs {len(want)})")
    all_ok_keys[tag] = (len(to1), len(r4ids), tokeys, k1, orb)
    report(f"J3 TIMEOUT reconciliation alpha={a}", "FAIL" if p3 else "PASS",
           f"ids with any TIMEOUT line {len(to1)}; still undecided after the 60 s sweeps (run4 --tlimit 0 "
           f"task lines) {len(r4ids)} = run3 SUMMARY TIMEOUT {sum3}; decided by a later 60 s run "
           f"{len(to1) - len(r4ids)}; jdfs2 timeout list = TIMEOUT ids: {tokeys == want}"
           + (" | " + "; ".join(p3) if p3 else ""))

n67 = sum(v[0] for v in all_ok_keys.values())
n51 = sum(v[1] for v in all_ok_keys.values())
print(f"      totals: ids with any TIMEOUT line {n67}; left after the sweeps {n51}")

# J4 reversed order
tot, tot_done, p4 = 0, 0, []
parts = []
for tag, (n_to, _, tokeys, k1, orb) in all_ok_keys.items():
    f = S + f"pass24_jdfs2/out/o195_{tag}/ck.txt"
    nd = 0
    if os.path.exists(f):
        d, _, bad = read_ck(f)
        for i, v in d.items():
            g2, g3, r, _ = v[0]
            k = orb.key(g2, g3)
            if k not in tokeys:
                p4.append(f"o195_{tag} id {i} not a TIMEOUT key")
            if r != "UNSAT" or k1.get(k, (None, None))[1] != r:
                p4.append(f"o195_{tag} id {i}: {r}, jdfs {k1.get(k)}")
            nd += 1
        if glob.glob(S + f"pass24_jdfs2/out/o195_{tag}/wit*"):
            p4.append(f"witness in o195_{tag}")
    tot += len(tokeys)
    tot_done += nd
    parts.append(f"({tag[0]},{tag[1]},{tag[2]}) {nd}/{len(tokeys)}")
report("J4 jdfs2 --order 13,11,7,5 on the TIMEOUT keys", "FAIL" if p4 else "INFO",
       f"{tot_done}/{tot} done, all UNSAT and agreeing with jdfs; " + ", ".join(parts)
       + (" | " + "; ".join(p4[:5]) if p4 else ""))

# J5 negative control
p5 = []
for prog, f in (("jdfs", S + "pass22_jdfs/out/neg195_111/ck.txt"), ("jdfs2", S + "pass24_jdfs2/out/neg195_111/ck.txt")):
    d, _, bad = read_ck(f)
    rs = [v[0][2] for v in d.values()]
    if set(d) != set(range(525)) or set(rs) != {"UNSAT"} or bad:
        p5.append(f"{prog}: {len(d)} done, {set(rs)}")
report("J5 negative control (1,1,1) at n=195", "FAIL" if p5 else "PASS",
       "525/525 UNSAT in jdfs and in jdfs2" if not p5 else "; ".join(p5))

# J6 validation logs
p6 = []
agree = 0
for f in sorted(glob.glob(S + "pass24_jdfs2/logs/cmp_*.log")):
    for ln in open(f):
        m = re.match(r"agree (\d+)\s+DISAGREE (\d+)\s+undecided (\d+)", ln)
        if m:
            agree += int(m.group(1))
            if int(m.group(2)) or int(m.group(3)):
                p6.append(f"{os.path.basename(f)}: {ln.strip()}")
if agree != 87688:
    p6.append(f"sum of agree {agree} != 87688")
wl = {}
for prog, f in (("jdfs", S + "pass22_jdfs/logs/witness_checks_all.log"), ("jdfs2", S + "pass24_jdfs2/logs/witness_checks.log")):
    txt = open(f).read()
    wl[prog] = (txt.count("RESULT PASS"), txt.count("FAIL"))
    if wl[prog] != (790, 0):
        p6.append(f"{prog} witness log {wl[prog]}")
vc = []
for f in (S + "pass22_jdfs/logs/val_counts.log", S + "pass24_jdfs2/logs/val_counts.log"):
    lines = [ln for ln in open(f) if re.search(r"\b(OK|MISMATCH|FAIL)\b", ln)]
    nok = sum(1 for ln in lines if ln.rstrip().endswith("OK"))
    vc.append(f"{nok}/{len(lines)}")
    if nok != len(lines) or nok < 20:
        p6.append(f"{f}: {nok}/{len(lines)} OK")
report("J6 validation logs", "FAIL" if p6 else "PASS",
       f"jdfs2 vs jdfs task-by-task at n=30/105: agree {agree}, 0 DISAGREE; witness PASS/FAIL jdfs {wl['jdfs']}, "
       f"jdfs2 {wl['jdfs2']}; count lines OK jdfs {vc[0]}, jdfs2 {vc[1]}" + (" | " + "; ".join(p6) if p6 else ""))

# J7 (2,2,2), frontier only
f = S + "pass24_j222/out/n195_222/ck.txt"
d, to, bad = {}, set(), 0
for ln in open(f):
    s = ln.split()
    if not s:
        continue
    if s[0] != "task":
        bad += 1
        continue
    if "TIMEOUT" in ln:
        to.add(int(s[1]))
    elif s[4] == "done":
        d.setdefault(int(s[1]), []).append(s[5])
p7 = []
if set(d) != set(range(123913)):
    p7.append(f"{len(d)} done ids")
if any(len(v) > 1 for v in d.values()):
    p7.append("duplicate done ids")
if {v[0] for v in d.values()} != {"UNSAT"}:
    p7.append("non-UNSAT result")
if to - set(d):
    p7.append(f"{len(to - set(d))} TIMEOUT ids undecided")
if glob.glob(S + "pass24_j222/out/n195_222/wit*") or bad:
    p7.append("witness file or unparsed line")
report("J7 j3dfs (2,2,2) at n=195 (one program; frontier only)", "FAIL" if p7 else "PASS",
       f"{len(d)}/123913 ids done, all UNSAT, TIMEOUT ids {len(to)} all later done (split not re-checked here)"
       + (" | " + "; ".join(p7) if p7 else ""))

st = [s for _, s in results]
if "FAIL" in st:
    print("FINAL: FAIL: " + ", ".join(c for c, s in results if s == "FAIL"))
    sys.exit(1)
print("FINAL: ALL CHECKS PASSED (J4 is progress information only)")

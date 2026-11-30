"""audit_mixed15.py (pass 23): re-read the raw outputs that MIXED_15.md cites and print one
PASS / FAIL / PENDING line per check, then a final line. Run from anywhere:
    python search/smooth-colouring/audit_mixed15.py
Standard library only. Paths are relative to this file's directory.

Checks (numbering as in MIXED_15.md §6):
  C1  rsat (Sigma_R, second program): every checkpoint out/n195_R/task_<id>.txt (read from the
      archive out/n195_R.tar.gz, issue #180) parses, its id is
      in 0..T-1 and unique, its "vals" equal the task list recomputed HERE (own orbit code, written
      without reusing rsat.py or summarize.py), every result is UNSAT, there is no SAT checkpoint
      and no witness file. The split itself is checked by orbit-stabiliser weights: the weighted
      task count must be |G|^2. PENDING while fewer than T tasks are done (and nothing is wrong).
      Pass 25: also the run logs logs/n195_R_run{1..5}.log: every task line is UNSAT, names the
      recomputed (g2, g3), no id is logged twice, and the logged ids equal the checkpoint ids.
  C2  rsearch (Sigma_R, first program, pass 16): header fields, task ids 0..6830 each exactly
      once, sols=0 on every line, final line NONE tasks_done=6831/6831 complete=true.
  C3  (J_{2,2,1}) = Sigma_R: qcomp.out says 1575 / 1575 / equal: True; and, recomputed here, the
      C_s / D_t translates in Z9 x Z25 number 1575 and each is a complement of Q = {0,1,2} x {0..4}
      (one inclusion only; the other inclusion is qcomp's exhaustive exact cover).
  C4  rsat controls: the count logs give the expected pass-16 counts; witness_checks.log has 12
      double PASS lines and rejects bad_w30.
  C5  Lemma D numerics (pass 21): M1 and M2 log lines for d = 15, 45, 75 (s = 15) report 0
      counterexamples with the same count and hash; the committed solution lists for d = 15, 45 are
      re-checked line by line here (sum 15, Phi_d | c, not nonvanishing at both a and b), their
      hash is recomputed, and M1 and M2 lists are identical. Controls s = 8, 30 have
      counterexamples.
  C6  reduce20.log: each of the 7 valid pass-18 witnesses is a tiling, Lemma P has 0 failing pairs,
      the reduced tiling holds with the expected reduced object; bad_w30 is rejected.
  C7  class_check.log: predicted triple counts 8, 12, 24 equal the pass-19 orbit sums; every class
      is a triple.
  C8  FINITE_LEVEL level-1 rows (and all other rows): delegated to audit_finite_level.py, whose
      final line must be ALL CHECKS PASSED.
  C9  Theorem-4 route only (not needed by MIXED_15's claim): pass20_z225 outputs, 30 cube files
      UNSAT, two CP-SAT runs INFEASIBLE.
"""
import glob, hashlib, itertools, json, os, re, subprocess, sys, tarfile
from math import gcd

os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = "structure/"
results = []


def report(cid, status, msg):
    results.append((cid, status))
    print(f"[{status}] {cid}: {msg}")


# ---------------------------------------------------------------- C1 rsat checkpoints
def units(m):
    return [u for u in range(1, m) if gcd(u, m) == 1]


def coord_orbits(m, mults):
    """orbits of Z_m under multiplication by the list mults, as (min element, size), sorted."""
    seen, out = set(), []
    for x in range(m):
        if x in seen:
            continue
        orb = {(u * x) % m for u in mults}
        seen |= orb
        out.append((min(orb), len(orb)))
    return sorted(out)


def task_list(M):
    """(g2, g3, weight) for split 2. Aut(G) = prod U(M_c) acts coordinatewise, and the stabiliser of
    g2 is the product of the coordinate stabilisers, so every orbit is a product of coordinate
    orbits. A product orbit's lexicographically least element is the tuple of coordinate minima,
    and orbits are listed in increasing order of that element (= first-seen order of a
    lexicographic sweep)."""
    U = [units(m) for m in M]
    reps2 = list(itertools.product(*[coord_orbits(m, u) for m, u in zip(M, U)]))
    out = []
    for r2 in reps2:
        g2 = tuple(x for x, _ in r2)
        w2 = 1
        for _, s in r2:
            w2 *= s
        stab = [[u for u in U[c] if (u * g2[c]) % M[c] == g2[c]] for c in range(3)]
        for r3 in itertools.product(*[coord_orbits(m, st) for m, st in zip(M, stab)]):
            g3 = tuple(x for x, _ in r3)
            w3 = 1
            for _, s in r3:
                w3 *= s
            out.append((g2, g3, w2 * w3))
    return out


def check_rsat():
    M = [9, 25, 13]
    tasks = task_list(M)
    T = len(tasks)
    probs = []
    if T != 9435:
        probs.append(f"recomputed task count {T} != 9435")
    wsum = sum(w for _, _, w in tasks)
    if wsum != 2925 ** 2:
        probs.append(f"weighted count {wsum} != 2925^2")
    d = S + "pass17_R_sat/out/n195_R"
    # The checkpoints are packed in out/n195_R.tar.gz (issue #180), with repository-relative paths;
    # every member is read from the archive, so nothing needs unpacking.
    seen, res, tmax = {}, {}, 0.0
    pre = "search/smooth-colouring/" + d + "/"
    tf = tarfile.open(d + ".tar.gz")
    members, files = {}, []
    for mem in tf.getmembers():
        if mem.isdir() and pre.startswith(mem.name.rstrip("/") + "/"):
            continue  # the parent directories of d, and d itself
        f = mem.name[len(pre):] if mem.name.startswith(pre) else mem.name
        if not mem.isfile() or "/" in f:
            f = mem.name  # anything that is not a plain file directly in d counts as unexpected
        members[f] = mem
        files.append(f)
    other = [f for f in files if not re.fullmatch(r"task_\d+\.txt", f)]
    if other:
        probs.append(f"unexpected files in {d}: {other[:5]}")
    for f in files:
        m = re.fullmatch(r"task_(\d+)\.txt", f)
        if not m:
            continue
        txt = tf.extractfile(members[f]).read().decode()
        try:
            o = json.loads(txt)
        except ValueError:
            probs.append(f"{f}: unparseable checkpoint")
            continue
        i = o.get("id")
        if i != int(m.group(1)):
            probs.append(f"{f}: id {i} != file name")
            continue
        if not (0 <= i < T):
            probs.append(f"{f}: id out of range")
            continue
        if i in seen:
            probs.append(f"{f}: duplicate id")
        seen[i] = f
        g2, g3, _ = tasks[i]
        if [tuple(v) for v in o.get("vals", [])] != [g2, g3]:
            probs.append(f"{f}: vals {o.get('vals')} != recomputed {(g2, g3)}")
        r = o.get("result")
        res[r] = res.get(r, 0) + 1
        tmax = max(tmax, float(o.get("time", 0)))
    if set(res) - {"UNSAT"}:
        probs.append(f"non-UNSAT results: {res}")
    tf.close()
    wits = glob.glob(S + "pass17_R_sat/out/n195_R*/wit_*") + glob.glob(S + "pass17_R_sat/out/n195_R/wit*")
    wits += [f for f in files if os.path.basename(f).startswith("wit")]  # inside the archive
    if wits:
        probs.append(f"witness files present: {wits[:3]}")
    # pass 25: cross-check against the run logs (runs 1..5). Every "[k/N] task <id> (...) <RES>"
    # line must name a task whose recomputed (g2, g3) is the one printed, the result must be
    # UNSAT, and the logged ids together must be exactly the checkpointed ids.
    logged = {}
    for lf in sorted(glob.glob(S + "pass17_R_sat/logs/n195_R_run*.log")):
        for line in open(lf):
            lm = re.match(r"\[\d+/\d+\] task (\d+) \((\(.*?\)), (\(.*?\))\) (\w+)", line)
            if not lm:
                if re.search(r"SAT", line) and "SAT 0" not in line:
                    probs.append(f"{os.path.basename(lf)}: unparsed SAT-like line {line.strip()[:60]}")
                continue
            i = int(lm.group(1))
            if lm.group(4) != "UNSAT":
                probs.append(f"{os.path.basename(lf)}: task {i} result {lm.group(4)}")
            if 0 <= i < T and (tuple(map(int, lm.group(2)[1:-1].split(","))),
                               tuple(map(int, lm.group(3)[1:-1].split(",")))) != tasks[i][:2]:
                probs.append(f"{os.path.basename(lf)}: task {i} vals differ from recomputed list")
            if i in logged:
                probs.append(f"task {i} logged twice ({logged[i]}, {os.path.basename(lf)})")
            logged[i] = os.path.basename(lf)
    if set(logged) != set(seen):
        probs.append(f"logged ids != checkpoint ids: {len(set(logged) ^ set(seen))} differ")
    nlog = {}
    for v in logged.values():
        nlog[v] = nlog.get(v, 0) + 1
    done = len(seen)
    # per psi(2) group progress
    grp = {}
    for i, (g2, _, _) in enumerate(tasks):
        a = grp.setdefault(g2, [0, 0])
        a[1] += 1
        a[0] += i in seen
    open_groups = [f"{g}: {a}/{b}" for g, (a, b) in sorted(grp.items()) if a < b]
    msg = (f"{done}/{T} checkpoints, results {res}, weighted split = 2925^2: {wsum == 2925 ** 2}, "
           f"max task time {tmax:.0f} s; incomplete psi(2) groups: {open_groups or 'none'}; "
           f"run-log task lines {sum(nlog.values())} = checkpoint ids ({', '.join(f'{k[7:-4]} {v}' for k, v in sorted(nlog.items()))})")
    if probs:
        report("C1 rsat Sigma_R (second program)", "FAIL", msg + " | PROBLEMS: " + "; ".join(probs[:8]))
    elif done < T:
        report("C1 rsat Sigma_R (second program)", "PENDING", msg)
    else:
        report("C1 rsat Sigma_R (second program)", "PASS", msg)


# ---------------------------------------------------------------- C2 rsearch
def check_rsearch():
    p = S + "pass16_R/out/n195_R_sym.log"
    L = open(p).read().splitlines()
    probs = []
    hdr = [l for l in L if l.startswith("# rsearch")]
    want = ["n=195", "p=3", "q=5", "r=13", "sym=true", "count=false", "alllarge=false", "onlyC=false",
            "onlyD=false", "needC=false", "needD=false", "fix=None", "tasks=6831"]
    if len(hdr) != 1 or any(w not in hdr[0].split() for w in want):
        probs.append(f"header {hdr}")
    ids, bad = [], 0
    for l in L:
        m = re.match(r"TASK (\d+) done .* sols=(\d+)", l)
        if m:
            ids.append(int(m.group(1)))
            bad += int(m.group(2)) != 0
    if sorted(ids) != list(range(6831)):
        probs.append(f"{len(ids)} task lines, {len(set(ids))} distinct")
    if bad:
        probs.append(f"{bad} lines with sols != 0")
    fin = [l for l in L if l.startswith("NONE") or l.startswith("FOUND") or "tasks_done=" in l and not l.startswith("TASK")]
    if not fin or not fin[-1].startswith("NONE tasks_done=6831/6831 complete=true"):
        probs.append(f"final line {fin[-1:]}")
    msg = f"{len(set(ids))}/6831 task ids, nonzero-sols lines {bad}, final: {fin[-1][:45] if fin else None}"
    report("C2 rsearch Sigma_R (first program)", "FAIL" if probs else "PASS",
           msg + (" | PROBLEMS: " + "; ".join(probs) if probs else ""))


# ---------------------------------------------------------------- C3 qcomp / shapes
def check_qcomp():
    probs = []
    t = open(S + "pass20_descent/qcomp.out").read()
    if "complements of Q: 1575  C/D translates: 1575  equal: True" not in t:
        probs.append("qcomp.out line not found")
    Q = [(i, j) for i in range(3) for j in range(5)]
    shapes = set()
    for s in itertools.product(range(3), repeat=5):          # only s mod 3 matters
        shapes.add(frozenset(((3 * i + s[j]) % 9, 5 * j) for i in range(3) for j in range(5)))
    for tt in itertools.product(range(5), repeat=3):           # only t mod 5 matters
        shapes.add(frozenset((3 * i, (5 * j + tt[i]) % 25) for i in range(3) for j in range(5)))
    trans = set()
    for sh in shapes:
        for a in range(9):
            for b in range(25):
                trans.add(frozenset(((x + a) % 9, (y + b) % 25) for x, y in sh))
    nbad = 0
    for A in trans:
        sums = {((x + u) % 9, (y + v) % 25) for x, y in A for u, v in Q}
        nbad += len(sums) != 225
    if len(trans) != 1575:
        probs.append(f"{len(trans)} distinct C/D translates, expected 1575")
    if nbad:
        probs.append(f"{nbad} translates are not complements of Q")
    report("C3 (J_221) = Sigma_R identification", "FAIL" if probs else "PASS",
           f"qcomp.out says 1575/1575 equal; recomputed: {len(trans)} distinct C/D translates, "
           f"non-complements {nbad}" + (" | PROBLEMS: " + "; ".join(probs) if probs else ""))


# ---------------------------------------------------------------- C4 rsat controls
def check_rsat_controls():
    probs = []
    lg = S + "pass17_R_sat/logs/"
    counts = []
    for f in ("count_fix2_30.log", "count_sym_30.log", "count_sym_30_needCD.log", "count_nosym_30.log"):
        counts += [int(x) for x in re.findall(r"WEIGHTED TOTAL COUNT \(this run's tasks\) = (\d+)", open(lg + f).read())]
    expect = {960, 768, 8256, 6000, 6144, 329088, 256896, 222720, 151296, 768, 196608, 181248, 120576, 105216}
    missing = sorted(expect - set(counts))
    if missing:
        probs.append(f"expected counts not found: {missing}")
    w = open(lg + "witness_checks.log").read().splitlines()
    good = [l for l in w if "own: RESULT PASS" in l and "check_r: CHECK PASSED" in l]
    rej = [l for l in w if "bad_w30" in l and "own: RESULT FAIL" in l]
    if len(good) != 12:
        probs.append(f"{len(good)} double-PASS witness lines, expected 12")
    if not rej:
        probs.append("bad_w30 not rejected")
    report("C4 rsat controls", "FAIL" if probs else "PASS",
           f"{len(set(counts) & expect)}/{len(expect)} expected count values found, {len(good)} witnesses pass both "
           f"checkers, bad_w30 rejected: {bool(rej)}" + (" | PROBLEMS: " + "; ".join(probs) if probs else ""))


# ---------------------------------------------------------------- C5 Lemma D
def pmod(c, m):
    """remainder of the integer polynomial c (low degree first) modulo monic m."""
    c = list(c)
    dm = len(m) - 1
    for k in range(len(c) - 1, dm - 1, -1):
        q = c[k]
        if q:
            for j in range(dm + 1):
                c[k - dm + j] -= q * m[j]
    return c[:dm]


def pdiv_exact(a, b):
    a = list(a)
    out = [0] * (len(a) - len(b) + 1)
    for k in range(len(a) - len(b), -1, -1):
        q = a[k + len(b) - 1] // b[-1]
        out[k] = q
        for j in range(len(b)):
            a[k + j] -= q * b[j]
    assert not any(a), "inexact division"
    return out


_cyc = {}
def cyclo(n):
    if n not in _cyc:
        num = [-1] + [0] * (n - 1) + [1]
        for e in range(1, n):
            if n % e == 0:
                num = pdiv_exact(num, cyclo(e))
        _cyc[n] = num
    return _cyc[n]


def vanishes(c, d, e):
    """does sum_t c_t zeta_e^t vanish (exponents t in Z_d, e | d)?"""
    f = [0] * e
    for t, v in enumerate(c):
        f[t % e] += v
    return not any(pmod(f, cyclo(e)))


def check_lemma_d():
    probs = []
    d75 = S + "pass21_lemmad75/"
    logs = "".join(open(d75 + f).read() for f in ("m1_d15_d45.log", "m2_d15_d45.log", "m1_d75_s15.log",
                                                   "m2_d75_s15.log", "controls.log"))
    rx = re.compile(r"(M[12]) d=(\d+) a=(\d+) b=(\d+) s=(\d+): .*?= (\d+) \(sha (\w+)\).*?BOTH[^:]*: (\d+)")
    rec = {}
    for m in rx.finditer(logs):
        prog, d, a, b, s, n, h, both = m.groups()
        rec[(prog, int(d), int(s))] = (int(n), h, int(both), int(a), int(b))
    summ = []
    for d in (15, 45, 75):
        r1, r2 = rec.get(("M1", d, 15)), rec.get(("M2", d, 15))
        if not r1 or not r2:
            probs.append(f"d={d}: log line missing (M1 {bool(r1)}, M2 {bool(r2)})")
            continue
        if r1[:3] != r2[:3]:
            probs.append(f"d={d}: M1 {r1[:3]} != M2 {r2[:3]}")
        if r1[2] != 0:
            probs.append(f"d={d}: {r1[2]} counterexamples")
        summ.append(f"d={d}: {r1[0]} sols, 0 counterexamples, M1=M2 hash {r1[1] == r2[1]}")
    for key in (("M1", 15, 8), ("M2", 15, 8), ("M1", 15, 30), ("M2", 15, 30), ("M1", 75, 8), ("M2", 75, 8)):
        if key not in rec or rec[key][2] == 0:
            probs.append(f"control {key} missing or without counterexample")
    # re-check the committed lists for d = 15, 45 (s = 15) from the definitions
    for d, a, b in ((15, 3, 5), (45, 9, 5)):
        lists = {}
        for prog in ("m1", "m2"):
            fn = d75 + f"sols_{prog}_d{d}_s15.txt"
            sols = [tuple(int(x) for x in l.split()) for l in open(fn) if l.strip()]
            lists[prog] = sols
            nbad = sum(1 for c in sols if len(c) != d or sum(c) != 15 or min(c) < 0 or not vanishes(c, d, d))
            nboth = sum(1 for c in sols if not vanishes(c, d, a) and not vanishes(c, d, b))
            h = hashlib.sha256(repr(sorted(sols)).encode()).hexdigest()[:16]
            logged = rec.get((prog.upper(), d, 15))
            if nbad or nboth or len(set(sols)) != len(sols):
                probs.append(f"{fn}: invalid {nbad}, counterexamples {nboth}")
            if not logged or logged[0] != len(sols) or logged[1] != h:
                probs.append(f"{fn}: count/hash {len(sols)}/{h} vs log {logged[:2] if logged else None}")
        if sorted(lists["m1"]) != sorted(lists["m2"]):
            probs.append(f"d={d}: M1 and M2 lists differ")
        summ.append(f"d={d} list re-checked here ({len(lists['m1'])} lines)")
    report("C5 Lemma D numerics", "FAIL" if probs else "PASS",
           "; ".join(summ) + "; d=75 lists not committed (log lines only)" +
           (" | PROBLEMS: " + "; ".join(probs) if probs else ""))


# ---------------------------------------------------------------- C6 reduce20
def check_reduce20():
    t = open(S + "pass20_noncyclic/reduce20.log").read()
    blocks = re.split(r"\n(?=\.\./pass18_noncyclic/wit/)", "\n" + t)
    blocks = {re.match(r"\.\./pass18_noncyclic/wit/(\S+):", b.strip()).group(1): b
              for b in blocks if b.strip().startswith("../pass18_noncyclic/wit/")}
    expect = {
        "lift_3x3_25.txt": ("(b_1^5) in Z_25 x Z_21", "fibres are cosets of 5Z_25: True"),
        "lift_9_5x5.txt": ("(b_1^3) in Z_9 x Z_35", "fibres are cosets of 3Z_9: True"),
        "lift_3x3_5x5.txt": ("(a) multiplicative", "injective onto Q x Z_r: True"),
        "lift_9_25.txt": ("no reduction", None),
        "w30_2x2x3x3_aper.txt": ("(a) multiplicative", "injective onto Q x Z_r: True"),
        "w30_2x2x9_aper.txt": ("(b_1^3) in Z_9 x Z_10", "fibres are cosets of 3Z_9: True"),
        "w30_4x3x3_aper.txt": ("(b_1^2) in Z_4 x Z_15", "fibres are cosets of 2Z_4: True"),
    }
    probs = []
    for w, (obj, fib) in expect.items():
        b = blocks.get(w)
        if b is None:
            probs.append(f"{w} missing")
            continue
        for need in ("original tiling: True", "pairs with B'^(lambda mu)=0: 0", "reduced tiling holds: True", obj):
            if need not in b:
                probs.append(f"{w}: '{need}' not found")
        if fib and fib not in b:
            probs.append(f"{w}: '{fib}' not found")
    bw = blocks.get("bad_w30.txt", "")
    if "original tiling: False" not in bw:
        probs.append("bad_w30 not rejected")
    report("C6 reduce20 (Lemma P / reduction on witnesses)", "FAIL" if probs else "PASS",
           f"{len(expect)} valid witnesses checked, bad_w30 rejected: {'original tiling: False' in bw}" +
           (" | PROBLEMS: " + "; ".join(probs) if probs else ""))


# ---------------------------------------------------------------- C7 class_check
def check_classes():
    t = open(S + "pass20_noncyclic/class_check.log").read()
    probs = []
    for H, k in (("[3, 3, 25]", 8), ("[9, 5, 5]", 12), ("[3, 3, 5, 5]", 24)):
        m = re.search(re.escape(f"H={H}:") + r".*?predicted triples (\d+); pass-19 classes (\d+), orbit sum (\d+)", t)
        if not m or int(m.group(1)) != k or int(m.group(3)) != k:
            probs.append(f"H={H}: {m.groups() if m else 'line missing'}")
    tr = re.findall(r"is a \(lambda, mu, lambda mu\) triple: (\w+)", t)
    if len(tr) != 5 or set(tr) != {"True"}:
        probs.append(f"triple flags {tr}")
    report("C7 class_check (pass-19 classes are triples)", "FAIL" if probs else "PASS",
           f"8/12/24 triples match orbit sums; {len(tr)} classes, all triples: {set(tr) == {'True'}}" +
           (" | PROBLEMS: " + "; ".join(probs) if probs else ""))


# ---------------------------------------------------------------- C8 FINITE_LEVEL
def check_finite_level():
    r = subprocess.run([sys.executable, "audit_finite_level.py"], capture_output=True, text=True)
    lines = r.stdout.strip().splitlines()
    last = lines[-1] if lines else ""
    lvl1 = [l for l in lines if "dfs2_n195_p3" in l or "dfs2_n195_p5" in l or "m3_pass2" in l or "m5_Z25" in l]
    ok = r.returncode == 0 and last == "ALL CHECKS PASSED"
    report("C8 FINITE_LEVEL rows (via audit_finite_level.py)", "PASS" if ok else "FAIL",
           f"exit {r.returncode}, final line '{last}', level-1 p=3/p=5 lines seen: {len(lvl1)}")


# ---------------------------------------------------------------- C9 Theorem-4 route (Z225)
def check_z225():
    d = S + "pass20_z225/out/"
    probs = []
    cubes = sorted(glob.glob(d + "s1_*.out") + glob.glob(d + "s2_*.out"))
    if len(cubes) != 30:
        probs.append(f"{len(cubes)} cube files, expected 30")
    for f in cubes:
        t = open(f).read()
        if len(re.findall(r"^UNSAT", t, re.M)) != 1 or re.search(r"^SAT", t, re.M):
            probs.append(f"{f}: not exactly one UNSAT")
    for f in ("cpsat_s1.out", "cpsat_s2.out"):
        if "INFEASIBLE" not in open(d + f).read():
            probs.append(f"{f}: no INFEASIBLE")
    report("C9 Z225 G2 check (Theorem-4 route only; not used by the claim)", "FAIL" if probs else "PASS",
           f"{len(cubes)} cube files UNSAT, CP-SAT s1/s2 INFEASIBLE" + (" | PROBLEMS: " + "; ".join(probs) if probs else ""))


for fn in (check_rsat, check_rsearch, check_qcomp, check_rsat_controls, check_lemma_d, check_reduce20,
           check_classes, check_finite_level, check_z225):
    try:
        fn()
    except Exception as e:  # a crash in one check is a FAIL of that check, not of the audit
        report(fn.__name__, "FAIL", f"exception {type(e).__name__}: {e}")

st = [s for _, s in results]
if "FAIL" in st:
    print("FINAL: SOME CHECK FAILED")
    sys.exit(1)
elif "PENDING" in st:
    print("FINAL: NO FAILURES; PENDING: " + ", ".join(c for c, s in results if s == "PENDING")
          + " -- the cyclic case of MIXED_15.md is not complete")
    sys.exit(2)
print("FINAL: ALL CHECKS PASSED")

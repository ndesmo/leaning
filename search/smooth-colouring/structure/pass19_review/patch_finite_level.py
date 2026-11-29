"""One-off: apply the pass-19 referee wording fixes to FINITE_LEVEL.md (run from search/smooth-colouring/)."""
p = 'FINITE_LEVEL.md'
s = open(p, encoding='utf-8').read()


def R(a, b):
    global s
    assert s.count(a) == 1, a[:70]
    s = s.replace(a, b)


R("""Status: written 2026-11-28 (explorer pass 18) as the document a PR is reviewed on. The reduction
steps are **not yet formally /reviewed**: each was read by one independent referee subagent, twice
(passes 6 and 12), and no error was found. The numerical results were re-audited from the raw output
files in pass 18 by `audit_finite_level.py`, which checks every file listed in §3.""",
"""Status: written 2026-11-28 (explorer pass 18) as the document a PR is reviewed on. The reduction
steps were read by one independent referee subagent in passes 6 and 12, and in pass 19 by two fresh
referees (mathematics, and claims/evidence) who did not see the journal. None found an error that
blocks the claim; their wording findings are applied below (record in §8). The numerical results were
re-audited from the raw output files by `audit_finite_level.py` (§3 says exactly what it checks),
and in pass 19 the claims referee re-checked all 19 rows of §3 by hand and reproduced four runs'
node counts from freshly rebuilt binaries.""")
R("""Equivalently, no period lattice Λ of L (L + Λ = L, finite index) has index 195·m with m_π in that
set. The part of m coprime to 195 is unrestricted.""",
"""Equivalently, no period lattice Λ of L (L + Λ = L, finite index) has index 195·m with m_π in that
set. (This equivalence uses that the excluded set is closed under divisors: for Λ ⊆ Per(L),
m_π(Λ) is a multiple of m_π(Per(L)). The reduction of §2 in fact gives the statement directly for
every period lattice Λ.) The part of m coprime to 195 is unrestricted.

Label: [numerical: two independent program families, §3], conditional on the reduction of §2
[own argument, refereed in passes 6, 12 and 19; not Lean-checked].""")
R("""> such that for every k ∈ Z_{195/p} the fibre ψ(T) ∩ (Z_{p^{i+1}} × {k}) is a coset of
> p^i Z_{p^{i+1}} × {k}, the unique subgroup of order p.""",
"""> such that for every k ∈ Z_{195/p} the fibre ψ(T) ∩ (Z_{p^{i+1}} × {k}) has the form
> (c_k + p^i Z_{p^{i+1}}) × {k} for some c_k, where p^i Z_{p^{i+1}} is the unique subgroup of
> Z_{p^{i+1}} of order p.""")
R("""   [own argument, refereed once in pass 6, including the removal of the part of |B| coprime to
   195. That removal uses Horak–Kim Thm 8, quoted verbatim in `pass2.md` §1.]""",
"""   [own argument, refereed in passes 6 and 19, including the removal of the part of |B| coprime
   to 195. That removal uses Horak–Kim Thm 8, quoted verbatim in `pass2.md` §1; `pass2.md` also
   gives a self-contained finite proof.] Note on `pass2.md` §2, Lemma A step 2: gcd(k, 195) = 1
   needs, besides k ≡ 1 mod e, that 3, 5 and 13 all divide e, which holds because 195 divides |G|.""")
R("""   Per(L) is equivalent to one about every period lattice. See""",
"""   Per(L) with a divisor-closed excluded set of m_π values (as here) is equivalent to one about
   every period lattice. See""")
R("""   `composite_B.md` §1) and Lemma C. Lemma C was brute-forced exhaustively on every group of""",
"""   `composite_B.md` §1) and Lemma C, which is also **proved** in `composite_B.md` §1 for every
   finite abelian p-group; the computations that follow are only sanity checks. Lemma C was
   brute-forced exhaustively on every group of""")
R("""  - `p13/symcheck_L4p3_L3p5.txt`: PASS at p = 3 level 4 for n ≤ 21 and at p = 5 level 3 for n ≤ 30.""",
"""  - `p13/symcheck_L4p3_L3p5.txt`: PASS at p = 3 level 4 and at p = 5 level 3 for the values of n
    listed in that file (up to 21 and 30 respectively). Not every n in range was run: p = 5 level 3
    at n = 25 and p = 3 level 4 at n = 3 were not.""")
R("""| p=3 L3 | hd=81: 19 genuine witnesses at n = 30, 60, 99, 180, all pass `check_general.py`;""",
"""| p=3 L3 | hd=81: 21 witnesses with smallest 3-adic valuation of an H-value below 3, at n = 30, 60, 99, 180; 19 are recorded as passing `check_general.py`. Only **8** are genuine in the sense above (valuation 0, at n = 30, 60, 99; none at n = 180); the others are lifts (corrected pass 19);""")
R("""Gaps in the controls:""",
"""Gaps in the controls:
- Several §4 entries have no raw output file in the repo and rest on the journal only (found in
  pass 19): the hd = 125 controls; the hd = 27 controls (only the n = 99 and n = 180 witnesses were
  checked); "gtile5 agrees with gtile4, m ≤ 27 except 18"; "gtile6 agrees with gtile5, m ≤ 64";
  the p = 5 and p = 13 level-1 gtile positive controls.""")
R("""All runs are deterministic. Node counts are reproducible for gtile; for dfs, the sum over tasks is
reproducible. Build commands are in `README.md`.""",
"""The n = 195 runs are deterministic (the control runs are not: they use a 60 s wall-clock
timeout). Node counts are reproducible for gtile; for dfs, the sum over tasks is reproducible. In
pass 19 the claims referee rebuilt gtile7.rs and dfs2.rs and reproduced the stored node counts of
gtile7 Z27 split 1/20, hd625 part 27/400, hd243 part 26/400 and the full dfs2 p = 13 run. Build
commands are in `README.md`.

Known gaps in this section: `run5.sh` writes `out/g5_tmp_*.txt` and does not concatenate them; the
cited `m3_pass2_gtile5_Z9_012.txt` is their concatenation (`cat out/g5_tmp_*.txt > ...` by hand).
No command is given for the gtile6 ext-mode row; gtile6 defaults to p = 5, so it must be run with
`p=3`.""")
R("""  Lemma A, has a period lattice of index 195·m with m_π ∈ {1, 3, 9, 27, 81, 5, 25, 125, 13}. In
  particular, there is no such colouring whose period group G has its {3,5,13}-part of order
  195·m_π with m_π in that set.""",
"""  Lemma A, has a period lattice of index 195·m with m_π ∈ {1, 3, 9, 27, 81, 5, 25, 125, 13}.""")
R("""4. The reduction has been read by one referee subagent at a time, twice. The formal two-reviewer
   /review has not been run.""",
"""4. The reduction has been read by one referee subagent in passes 6 and 12, and by two fresh
   referees in pass 19 (§8). It is not Lean-checked.""")
R("""   - Dilation D is proved in the note. The citations for D, Rédei and Sands come from secondary
     sources, and only D is used here.""",
"""   - Dilation D is proved in the note. The citations for D, Rédei and Sands come from secondary
     sources. Of these only D is used here. Horak–Kim Thm 8 (read in the original) is also cited in
     Lemma A, which `pass2.md` additionally proves directly.""")
R("""- The dfs2 `--nosym` p = 3 coverage is a merged per-task file from three runs. Only the last run's
  raw log is in the repo.""",
"""- The dfs2 `--nosym` p = 3 coverage is a merged per-task file from three runs
  (`nosym_n195_p3_tasks.txt.gz`; the pass-19 referee checked it by hand: task ids 0..208631,
  171517296 nodes). No per-task raw log of any of the three runs is in the repo (`part3.txt` holds
  only a header and a summary line), and `audit_finite_level.py` reads only the precomputed
  coverage file for this row.
- The audit does not compare node totals with the table, and does not check `mode=` or the
  `--first` restriction. The pass-19 hand check did compare node totals.
- The committed `.exe` files are assumed built from the committed `.rs` sources. Four runs were
  reproduced from fresh builds in pass 19 (§5), and gtile7_p13.exe has the same MD5 as gtile7.exe.
- Reference for item 1: R. Greenfeld, T. Tao, "A counterexample to the periodic tiling
  conjecture", arXiv:2211.15847.""")
s += """
## 8. Review record (pass 19, 2026-11-28)

Two fresh referee subagents, who did not see the journal, reviewed this document: mathematics
(`structure/pass19_review/REFEREE_MATH.md`, 9 findings) and claims/evidence
(`structure/pass19_review/REFEREE_CLAIMS.md`, 10 findings). Neither found anything that blocks the
claim. Every finding was a wording or evidence finding, and all are applied above:
- math F1 and claims F9 (Lemma C is proved) → §2.2 step 3. Math F2 (divisor-closed) → §1 and
  step 2. F3 (coset wording) → §2.1. F4 (Lemma A gcd) → step 1 note. F5 ("period group") → the §6
  sentence is removed. F6 (label) → step 1. F7 (Horak–Kim) → §6 item 4. F8 (run5.sh) → §5.
  F9 (.exe vs .rs) → §6 residual risks.
- claims F1 (hd = 81 genuine count is 8, not 19) → §4. F2 (missing raw outputs) → §4 gaps.
  F3 and F4 (audit scope, nosym log) → status line and §6. F5 and F6 (reproduction) → §5.
  F7 (determinism) → §5. F8 (labels, Greenfeld–Tao) → §1 and §6. F10 (symcheck ranges) → §3.
"""
open(p, 'w', encoding='utf-8').write(s)
print("ok")

# (J_α) at n = 195 for α ∈ {(3,2,1), (2,3,1), (2,1,2), (1,2,2)}: no cyclic periodic tiling with m_π ∈ {45, 75, 39, 65} (P11, issue #31) — cyclic π-part only; [numerical, conditional, unreviewed]

Status: written 2026-11-29 (explorer pass 25). **Not reviewed** (no /review, no referee of this
document). The reduction steps it cites were refereed in passes 21–24 (§3 says which). Two
dependencies have had no referee: the C/D fibre lemma of `structure/pass21_jalpha/README.md` §2, and
the extension of the bridge BR from m_π = 15 to these m_π (§2.2). Both programs are unreviewed.
Nothing here is Lean-checked.

**This does not settle whether 195 is satisfactory.** It excludes four more families of periodic
colourings, and only for a cyclic π-part. See §6.

Notation as in `FINITE_LEVEL.md` §1 and `MIXED_15.md` §1: T = T_195 ⊂ Z^44, π = {3, 5, 13}, and
for a period lattice Λ of a periodic tiling T ⊕ L = Z^44, [Z^44 : Λ] = 195·m, m_π = the π-part of
m, G0 = Z^44/Λ and G0_π its π-part (Hall π-subgroup), of order 195·m_π. α = (α_3, α_5, α_13).

## 1. The claims

**Claim J (numerical).** For each α ∈ {(3,2,1), (2,3,1), (2,1,2), (1,2,2)}, (J_α) has no solution
at n = 195.
Label: [numerical: two independent programs, `jdfs` (`structure/pass22_jdfs/`) and `jdfs2`
(`structure/pass24_jdfs2/`), each complete on every task, task-by-task agreement on 29415, 47685,
23443 and 36445 tasks, 0 disagreements, 0 SAT; both validated, both unreviewed; both prune with the
C/D fibre lemma, which is an own argument, unreviewed (§3, dependency CD)]. For what "two programs"
means here, see §4: jdfs2 is independent code, but in its default order it walks essentially the
same search tree as jdfs.

**Claim E (exclusion).** No periodic tiling T_195 ⊕ L = Z^44 has a period lattice Λ with
m_π(Λ) ∈ {45, 75, 39, 65} **and G0_π = (Z^44/Λ)_π cyclic**. Because Claim E is per Λ, the same holds
for Λ = Per(L): if m_π(Per(L)) ∈ {45, 75, 39, 65}, then (Z^44/Per(L))_π is not cyclic.
Label: [own argument: Lemma A step 0 (refereed passes 6, 12, 19, 22), the bridge BR (refereed pass
24 for m_π = 15; its extension to these m_π is not separately refereed, §2.2), Theorem D and
monotonicity (refereed pass 21; cites Łaba–Londner); not Lean-checked] + Claim J.

Which α is used for which m_π (Theorem D gives α_p ≤ v_p(|G0_π|) = 1 + v_p(m_π), and α_p = 1 when
p ∤ m_π; under monotonicity the top α of that box is enough):

| m_π | G0_π cyclic means | box of possible α | top α (Claim J) | Theorem D hypothesis (H) |
|---|---|---|---|---|
| 45 = 3²·5 | Z27 × Z25 × Z13 | α ≤ (3,2,1) | (3,2,1) | primes of m: 3, 5 (two) |
| 75 = 3·5² | Z9 × Z125 × Z13 | α ≤ (2,3,1) | (2,3,1) | 3, 5 |
| 39 = 3·13 | Z9 × Z5 × Z169 | α ≤ (2,1,2) | (2,1,2) | 3, 13 |
| 65 = 5·13 | Z3 × Z25 × Z169 | α ≤ (1,2,2) | (1,2,2) | 5, 13 |

Claim E also re-excludes, by the same route, the cyclic cases of every divisor of these m_π
(1, 3, 5, 9, 13, 15, 25), which FINITE_LEVEL and MIXED_15 already exclude for all groups.

**What is not claimed.** Non-cyclic G0_π at m_π ∈ {45, 75, 39, 65} is **not covered** by anything
in this project (§5). Neither is any m_π not in the table.

## 2. The argument

### 2.1 Chain

Let Λ be a period lattice with m_π := m_π(Λ) in the table and G := G0_π cyclic.
1. **Step A** (Lemma A step 0; `structure/pass2.md` §2, `structure/pass22_review/REFEREE_DILATION.md`
   §2 step 0, which states it for general m). With k0 ≡ 1 mod exp(G0_π), k0 ≡ 0 mod exp(G0_π′),
   ψ := k0φ: Z^44 → G is onto, injective on T, and ψ(T) ⊕ B = G with |B| = m_π.
2. **Bridge** (§2.2). L′ = ψ^{-1}(B) is a periodic tiling with period lattice ker ψ and
   Z^44/ker ψ ≅ G, cyclic of order 195·m_π. So Theorem D applies to it with m = m_π.
3. **Theorem D** (`structure/pass20_descent/README.md` §3). Hypothesis (H), first alternative: at
   most two of 3, 5, 13 divide m_π (table). Inside its proof, LL-FMP Cor 6.2 needs every prime
   beyond the first two to divide only one of |A| = 195, |B| = m_π: for 45 and 75 the extra prime is
   13 (divides 195 only), for 39 it is 5, for 65 it is 3. So (J_β) holds for some
   β ≤ (1 + v_3(m_π), 1 + v_5(m_π), 1 + v_13(m_π)) with β_p = 1 for p ∤ m_π: the box of the table.
4. **Monotonicity** (pass20_descent §3 "Properties"): (J_β) ⇒ (J_{β+e_p}). So (J_top) holds, with
   top the α of the table.
5. **Claim J**: (J_top) has no solution. Contradiction.

(Without monotonicity one can also list the box: e.g. for 45 it is (1,1,1) = (a), (2,1,1) =
(b_1^3), (3,1,1) = (b_2^3), (1,2,1) = (b_1^5) (FINITE_LEVEL §3), (2,2,1) = Σ_R (MIXED_15), and
(3,2,1) (Claim J).)

### 2.2 The bridge for general m_π

`MIXED_15.md` §3.1 (BR) and its referee (`structure/pass24_review/REFEREE_BRIDGE.md` §2(a)–(c))
argue for |G| = 2925. Nothing in that argument uses the value 15: T ⊕ L′ = Z^44 uses only that ψ
is a homomorphism injective on T with ψ(T) ⊕ B = G; [Z^44 : ker ψ] = |G| uses only that ψ is onto
(k0·G0 = G0_π); the induced factorisation is ψ(T) ⊕ B. So the same text applies with 2925 replaced
by 195·m_π, and Theorem D's m is the reduced m = m_π. Label: [own argument; BR refereed pass 24 for
m_π = 15; this extension not refereed; not Lean-checked]. What changes with m_π is only the
"cyclic" condition: G0_π cyclic iff every Sylow p-subgroup of G0 for p ∈ π is cyclic (table,
column 2); the π′-part of G0 is irrelevant, as in BR.

## 3. Dependencies

| # | step | where | evidence |
|---|---|---|---|
| A | Lemma A step 0 (general m) | `structure/pass2.md` §2; `structure/pass22_review/REFEREE_DILATION.md` §2 step 0 | [own argument, refereed passes 6, 12, 19, 22; not Lean-checked]; Horak–Kim arXiv:1603.00051v1 Thm 8 [paper, read] |
| BR′ | bridge for m_π ∈ {45, 75, 39, 65} | §2.2; `MIXED_15.md` §3.1 | [own argument; BR refereed pass 24 for m_π = 15 (`structure/pass24_review/REFEREE_BRIDGE.md`); extension not refereed] |
| T | (T1), and (T2) via LL-FMP Cor 6.2 | `structure/pass20_descent/README.md` §1, §3 | [paper: Łaba–Londner arXiv:2106.14042v3, Thm 1.1 and Cor 6.2, read in full via pdftotext]; hypotheses checked in §2.1 step 3 |
| TD | L0, L1, L2, Theorem D, monotonicity | pass20_descent §2–3 | [own argument, refereed pass 21 (`structure/pass21_review/REFEREE_DESCENT.md`); not Lean-checked] |
| CD | (J_α) with exactly one α_r = 1 ⇔ injective and every Z_r-fibre a C- or D-shape; large-prime elimination and completion | `structure/pass21_jalpha/README.md` §2 | [own argument, **unreviewed**]. Re-read by the drafting agent in pass 25 (linear disjointness step, the "u(i) + v(j) is 0/1 ⇒ one variable" step, the counting s·p + t·q = pq, the marginals): no gap found. That is not a referee. Indirect support: the C/D-based programs match `brute_j.py` (which has no C/D theory, only box disjointness + Fourier test) on 20+ count instances, incl. two-prime α = (2,2), (3,2), (2,3), (3,3); j3dfs (box packing only, no C/D) agrees with jdfs on 10694 n = 30 tasks (`structure/pass24_j222/logs/cmp_jdfs30.log` (in `structure/pass24_j222/outputs.tar.gz`)) |
| J1 | (J_α) NONE, program 1 | `structure/pass22_jdfs/` (`jdfs.rs`) | [numerical: jdfs, validated, unreviewed] |
| J2 | (J_α) NONE, program 2 | `structure/pass24_jdfs2/` (`jdfs2.rs`) | [numerical: jdfs2, written without reading jdfs.rs, validated, unreviewed] |

How the programs use CD: jdfs encodes exactly "injective + C/D-consistent fibres" (R1 + R2′).
jdfs2 tests box-disjointness of ψ(m) + B♭ (the definition, via L1) **and** the explicit C/D shapes
as a pruning rule; a SAT leaf is completed via the C/D shapes. So an error in CD could make both
programs miss solutions in the same way. CD is the main shared dependency of the two programs.

## 4. Numerical evidence

### 4.1 Validation

jdfs (`structure/pass22_jdfs/README.md` §3):
- exact counts against brute force (`brute_j.py`, `jsat.py`): 20/20 two-prime instances plus the
  three-prime n = 30 counts (1,1,1) = 105216 and (2,1,1) = 183168 (`logs/val_counts.log`,
  `logs/brute30_*.log` (in `structure/pass22_jdfs/outputs.tar.gz`));
- task-by-task SAT/UNSAT against `jsat.py` (a CNF program, a generalisation of rsat.py): 10834
  n = 30 tasks, 1973 n = 105 tasks, 6551 n = 195 tasks, 0 disagreements;
- 8/8 positive controls SAT; all 790 SAT witnesses of the n = 30 and n = 105 runs pass
  `check_j.py` (written from the definition: Fourier condition at every allowed character,
  injectivity, tiling, induced colouring up to X) (`logs/witness_checks_all.log`: 790 PASS, 0 FAIL);
- negative control (1,1,1) at n = 195 (the multiplicative case, known NONE): 525/525 UNSAT.

jdfs2 (`structure/pass24_jdfs2/README.md` §3):
- written from pass20 §3 and pass21 §2 only, without reading jdfs.rs / jsat.py / jcnf.py; coordinates
  instead of CRT-cyclic; box-disjointness + explicit shapes; fixed prime order (no MRV); own orbit
  code for the task split;
- exact counts 22/22 (split 0 and weighted split 2), also with the fully reversed order
  (20/20 two-prime) and with order 13,11,7,5 (both n = 30 three-prime counts);
- task by task against jdfs: 10834 (n = 30), 66020 (n = 105, full runs, 4 × 117 SAT), 10834
  (n = 30, order 13,11,7,5): 87688 agree, 0 DISAGREE;
- 790/790 SAT witnesses pass `check_j.py`; (1,1,1) at n = 195: 525/525 UNSAT, agreeing with jdfs.

A third program, `jcnf.py` (`structure/pass23_jcheck/`, CNF of the tiling form without the C/D
rule), agrees with jdfs on all 10834 n = 30 tasks and on 251 n = 195 tasks, but those 251 are all
root-refuted by jdfs (0 nodes); it decided no hard n = 195 task. It is not counted as evidence for
Claim J.

### 4.2 The n = 195 runs (re-read by `audit_jalpha.py`, §7)

| α | group (solver order) | tasks | jdfs | jdfs2 (default order) | agreement |
|---|---|---|---|---|---|
| (3,2,1) | Z27 × Z25 × Z13 | 29415 | 29415 UNSAT | 29415 UNSAT | 29415/29415 |
| (2,3,1) | Z9 × Z125 × Z13 | 47685 | 47685 UNSAT | 47685 UNSAT | 47685/47685 |
| (2,1,2) | Z9 × Z169 × Z5 | 23443 | 23443 UNSAT | 23443 UNSAT | 23443/23443 |
| (1,2,2) | Z25 × Z169 × Z3 | 36445 | 36445 UNSAT | 36445 UNSAT | 36445/36445 |

0 SAT lines and no witness file anywhere. The task split (ψ(2) an Aut(G)-orbit representative,
ψ(3) a Stab(ψ(2))-orbit representative) is re-checked by the audit with its own orbit code: the
tasks lie in distinct orbits of pairs, each weight equals its orbit size, and the weights sum to
|G|² (77000625, 213890625, 57836025, 160655625). jdfs2's ids differ from jdfs's; tasks are matched
by orbit key, and the key sets are equal.

**TIMEOUT counts, reconciled exactly from the files.** jdfs ran with `--tlimit 60` in runs 1–3 and
`--tlimit 0` in run 4; a TIMEOUT line is not a checkpoint, so the task is retried on the next run.

| α | ids with ≥ 1 TIMEOUT line in ck.txt ("67") | of which still undecided after runs 1–3 = run 4's todo = run 3's SUMMARY TIMEOUT ("51") | timed out in run 1 or 2, then decided within 60 s in run 3 |
|---|---|---|---|
| (3,2,1) | 15 | 14 | 1 |
| (2,3,1) | 30 | 21 | 9 |
| (2,1,2) | 11 | 10 | 1 |
| (1,2,2) | 11 | 6 | 5 |
| total | **67** | **51** | 16 |

So pass 23's "51 TIMEOUT" (tasks left after the sweep) and pass 24's "67 pairs" (any TIMEOUT line
ever) are both right; run 4 decided all 51 UNSAT (longest 92.5 s). jdfs2's `out/timeout_<α>.txt`
lists are exactly the orbit keys of the 67 ids. jdfs2 itself had no TIMEOUT line (no time limit).

### 4.3 What "two programs" means here

- **Code and encoding are independent**: no shared code; CRT bitsets and residue counters (jdfs)
  versus coordinates, box-disjointness and explicit shapes (jdfs2); MRV versus fixed order; two
  orbit codes, which agree.
- **The search tree is not.** In its default increasing prime order, jdfs2's node count equals
  jdfs's or exceeds it by exactly 1 on every one of the 65552 UNSAT tasks of the n = 105 full runs
  (and e.g. 108826 vs 108825 on task 153 of (3,2,1) at n = 195): jdfs's MRV almost always picks the
  smallest remaining prime, and the two prunings are essentially equivalent. So the default-order
  agreement shows two correct implementations of the same search, not two different searches.
- **Both rely on CD** (§3).
- **The genuinely different tree** is jdfs2 with `--order 13,11,7,5` (prime order 2, 3, 13, 11, 7,
  5, 17, 19, …; about 10× more nodes at n = 30, same answers). It is run on the 67 TIMEOUT keys
  only (the hardest tasks), detached (`run195_order.sh 2`, still running at 11:35 on 2026-11-29).
  **Progress: 7/67 done, all UNSAT and agreeing with jdfs**: (2,1,2) 7/11; (1,2,2) 0/11, (3,2,1)
  0/15, (2,3,1) 0/30 not started (the driver runs them in that order). The 7 took 800–8300 s each.

So Claim J is [numerical: two independent implementations of essentially one search, both relying
on the unreviewed lemma CD]; it is stronger than one program, weaker than two unrelated methods.

### 4.4 Partial third check through (2,2,2)

(J_α) ⇒ (J_{2,2,2}) for α ∈ {(2,1,2), (1,2,2), (2,2,1)} by monotonicity, and (J_{2,2,2}) at n = 195
is NONE by `j3dfs` (`structure/pass24_j222/`, 123913/123913 tasks UNSAT, 0 SAT; audit J7)
[numerical: one program, unreviewed]. j3dfs uses brick packing only (no C/D rule, so it does not
depend on CD), but `j3dfs.rs` is a copy of `jdfs.rs` with a different constraint, so it is not
independent code. It gives (2,1,2) and (1,2,2) a third, CD-free check. It says nothing about
(3,2,1) or (2,3,1).

## 5. Frontier map at n = 195 (periodic tilings; per period lattice Λ)

"Excluded" means: no periodic tiling has a period lattice Λ with that m_π(Λ) (and that group type).
All entries are conditional on the cited arguments [own argument, refereed as stated; not
Lean-checked] and searches [numerical]; nothing is proved.

**Excluded for every group type** (any G0_π):

| m_π | source | evidence |
|---|---|---|
| 1, 3, 9, 27, 81, 5, 25, 125, 13 | `FINITE_LEVEL.md` | reduction refereed passes 6, 12, 19 (its /review); [numerical: two independent program families] |
| 15 | `MIXED_15.md` (Part N non-cyclic, Part C cyclic) | Part N refereed passes 21, 22; Part C refereed 21, 22, 24; combined chain refereed once in pass 25 (`structure/pass25_review/REFEREE_MIXED15.md`, fixes F3, F6, F8–F10 pending); [numerical: Σ_R two independent programs; FINITE_LEVEL rows]; no /review yet |

**Excluded only for cyclic G0_π:**

| m_π | source | evidence |
|---|---|---|
| 45, 75, 39, 65 | this document, Claim E | [numerical: jdfs + jdfs2, §4.3 caveats; CD unreviewed]; BR′ not refereed |
| 195 | Theorem D, (H) second alternative (v_3 = v_5 = v_13 = 1, base case LL-odd Thm 1.2, read via a fetch agent), + (J_{2,2,2}) NONE | [numerical: **one program**, j3dfs, unreviewed]; (J_{2,2,2}) ⇔ A ⊕ [0,3)×[0,5)×[0,13) = Z9×Z25×Z169 by L1 [own argument, unreviewed, `structure/pass24_j222/README.md` §1]; BR′ for m_π = 195 not refereed. Below the two-program standard |

So for Λ = Per(L): m_π(Per(L)) ∉ {1, 3, 9, 27, 81, 5, 25, 125, 13, 15}, and if
m_π(Per(L)) ∈ {39, 45, 65, 75} then (Z^44/Per(L))_π is non-cyclic (and, on one program, the same
for 195).

**Smallest open cases** (m_π in increasing order):
1. **m_π = 39, non-cyclic G0_π** (G0_3 ≅ Z3² or G0_13 ≅ Z13²; 3 group types). The dilation into
   H × 0 fails because 13 | m_π, and no non-cyclic argument exists. Then **45** (5 non-cyclic types
   for G0_3 × G0_5 of order 27 × 25), **65** (3 types) and **75** (5 types), all non-cyclic, all
   open: MIXED_15's Lemma D / Lemma P are stated and checked only for |B′| = 15, and for 65 the
   dilation fails as well.
2. **m_π = 117 = 3²·13: open for every group type.** Cyclic: Theorem D applies ((H): primes 3, 13),
   top α = (3,1,2); (J_{3,1,2}) has not been searched.
3. **m_π = 135 = 3³·5**: cyclic needs (J_{4,2,1}), not searched; non-cyclic open.
4. **m_π = 169 = 13²**: cyclic needs (J_{1,1,3}) = (b_2^13) in Z2197 × Z15 (pure, FINITE_LEVEL §2.1
   "not searched"); non-cyclic open.
5. **m_π = 195**: non-cyclic open; cyclic on one program only (above).
6. Then 225 ((J_{3,3,1})), 243 ((b_5^3)), 325 ((J_{1,3,2})), 351 ((J_{4,1,2})), 375 ((J_{2,4,1})), …
   all open. The first m_π where even the cyclic case has no reduction to a finite (J_α) is
   **585 = 3²·5·13**: all three primes divide m and one exponent is ≥ 2, so (H) fails and (T2) is
   open (pass20_descent §6 "Not covered").

Beyond every finite list: the level problem (no bound on α) and non-periodic tilings remain open,
so this route cannot by itself decide 195.

## 6. What this shows, and what it does not

If the arguments of §2 are right and the searches are correct, it shows: no periodic tiling of
Z^44 by T_195 has a period lattice Λ with m_π(Λ) ∈ {45, 75, 39, 65} and (Z^44/Λ)_π cyclic.

It does **not** show:
1. That 195 is not satisfactory. Non-periodic tilings are untouched, and no periodicity theorem for
   T_195 ⊂ Z^44 is known.
2. Anything for non-cyclic (Z^44/Λ)_π at these m_π.
3. Anything Lean-checked, or anything reviewed: this document, CD, BR′ and both programs are
   unreviewed.

**Residual risks.**
- CD is the shared, unreviewed dependency of both programs (§3); a gap there would affect both in the
  same way. The CD-free j3dfs check covers only (2,1,2) and (1,2,2), on one program.
- The two programs walk nearly the same tree in default order (§4.3). The different-order run has
  done 7 of the 67 hardest keys.
- Both programs use the same orbit split (verified equal by two orbit codes and the weight check),
  and neither emits a proof certificate.
- No negative control at these α other than (1,1,1); no positive control at n = 195 (none is known).

## 7. Reproduction and audit

```sh
# from search/smooth-colouring/   (stdlib only, a few seconds)
python audit_jalpha.py     # exit 0 = no FAIL (J4 is INFO: progress of the reversed-order run)
# jdfs2 progress and task-by-task comparison -- from structure/pass24_jdfs2/
sh summary.sh
# resume / rerun: structure/pass22_jdfs/README.md §5, structure/pass24_jdfs2/README.md §6
```

`audit_jalpha.py` checks J1 (jdfs ck: ids, one done line each, all UNSAT, no witness, TIMEOUT ids
all later done, own orbit check of the split and weights), J2 (the same for jdfs2, plus equal orbit
key sets and equal results), J3 (the 67/51 reconciliation from ck.txt and the run3/run4 logs, and
jdfs2's timeout lists), J4 (INFO: the reversed-order run; FAIL if any line is not UNSAT or
disagrees), J5 (the (1,1,1) control in both), J6 (validation logs), J7 (j3dfs (2,2,2) completeness,
frontier only). It does not re-run any solver or compare node counts.

Output at 2026-11-29 11:35 (pass 25):

```
[PASS] J1 jdfs alpha=(3,2,1): 29415/29415 ids done, results {'UNSAT': 29415}, distinct orbits 29415, weights = orbit sizes and sum = |G|^2: True, TIMEOUT lines 27 on 15 ids (all later done)
[PASS] J2 jdfs2 alpha=(3,2,1): 29415/29415 ids done, results {'UNSAT': 29415}, weights ok True; orbit keys equal to jdfs's: True, same result on 29415/29415 keys, TIMEOUT lines 0
[PASS] J3 TIMEOUT reconciliation alpha=(3,2,1): ids with any TIMEOUT line 15; still undecided after the 60 s sweeps (run4 --tlimit 0 task lines) 14 = run3 SUMMARY TIMEOUT 14; decided by a later 60 s run 1; jdfs2 timeout list = TIMEOUT ids: True
[PASS] J1 jdfs alpha=(2,3,1): 47685/47685 ids done, results {'UNSAT': 47685}, ... TIMEOUT lines 32 on 30 ids (all later done)
[PASS] J2 jdfs2 alpha=(2,3,1): 47685/47685 ids done, ... same result on 47685/47685 keys, TIMEOUT lines 0
[PASS] J3 TIMEOUT reconciliation alpha=(2,3,1): ids with any TIMEOUT line 30; ... 21 = run3 SUMMARY TIMEOUT 21; decided by a later 60 s run 9; ...: True
[PASS] J1 jdfs alpha=(2,1,2): 23443/23443 ids done, ... TIMEOUT lines 21 on 11 ids (all later done)
[PASS] J2 jdfs2 alpha=(2,1,2): 23443/23443 ids done, ... same result on 23443/23443 keys, TIMEOUT lines 0
[PASS] J3 TIMEOUT reconciliation alpha=(2,1,2): ids with any TIMEOUT line 11; ... 10 = run3 SUMMARY TIMEOUT 10; decided by a later 60 s run 1; ...: True
[PASS] J1 jdfs alpha=(1,2,2): 36445/36445 ids done, ... TIMEOUT lines 16 on 11 ids (all later done)
[PASS] J2 jdfs2 alpha=(1,2,2): 36445/36445 ids done, ... same result on 36445/36445 keys, TIMEOUT lines 0
[PASS] J3 TIMEOUT reconciliation alpha=(1,2,2): ids with any TIMEOUT line 11; ... 6 = run3 SUMMARY TIMEOUT 6; decided by a later 60 s run 5; ...: True
      totals: ids with any TIMEOUT line 67; left after the sweeps 51
[INFO] J4 jdfs2 --order 13,11,7,5 on the TIMEOUT keys: 7/67 done, all UNSAT and agreeing with jdfs; (3,2,1) 0/15, (2,3,1) 0/30, (2,1,2) 7/11, (1,2,2) 0/11
[PASS] J5 negative control (1,1,1) at n=195: 525/525 UNSAT in jdfs and in jdfs2
[PASS] J6 validation logs: jdfs2 vs jdfs task-by-task at n=30/105: agree 87688, 0 DISAGREE; witness PASS/FAIL jdfs (790, 0), jdfs2 (790, 0); count lines OK jdfs 20/20, jdfs2 22/22
[PASS] J7 j3dfs (2,2,2) at n=195 (one program; frontier only): 123913/123913 ids done, all UNSAT, TIMEOUT ids 54 all later done (split not re-checked here)
FINAL: ALL CHECKS PASSED (J4 is progress information only)
```
(Repeated fields shortened with "...".)

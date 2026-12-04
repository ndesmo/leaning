# pass25_lift: the lift conjecture for (J_{2,2,2})

Status: written 2026-11-29 by a pass-25 subagent. **Not reviewed.** Every argument here is
[own argument, unreviewed]. Numerical claims are labelled [numerical: script/program].

## 0. Verdict (read this first)

- **Stuck.** The lift conjecture is **not proved**, and no counterexample was found.
- **Argued (own argument, unreviewed; checked numerically by `lines.py`), §1–§3:** a packing form of (J_{2,2,2}); line-residue functions; an
  *overlap lemma* that turns the tiling into a multiplicative statement; wall rules; an
  orientation-cycle lemma. Together they say: a non-lift ("genuine") solution must split every one
  of the three 2-D projections into ≥ 2 regions, and the digit homomorphisms must be constant on
  each region. All of this also holds for general brick tilings, including the §2.5 example of
  pass24. So it is **necessary structure, not a contradiction**.
- **Exact gap (§4):** we still have to show that the multiplicative structure (bricks of ψ(ℓm) are
  ψ(ℓ)-translates of bricks of ψ(m), for m ≤ n/ℓ) is incompatible with ≥ 2 regions in all three
  projections at once. The cleanest sub-case still open is "Case L" (§4.2): d_13 is supported on
  13 primes in (97, 195] that form one column.
- **Numerical, new this pass:**
  - [numerical: one program, unreviewed] The conjecture holds (0 genuine solutions, full sweeps) at **n = 42, 66, 70, 78**, the analogues
    (2,3,7), (2,3,11), (2,5,7), (2,3,13).
  - (J_{2,2,2}) itself is satisfiable at each of these n, so the 0 is not vacuous.
  - Together with pass24, this gives **0 genuine solutions at every tested n:
    30, 42, 66, 70, 78, 105**.
- **Observed, not new work:** the pass-24 j3dfs run at n = 195, (2,2,2), is **complete**:
  - `../pass24_j222/out/n195_222/ck.txt` has 123913 distinct task ids marked `done`, all UNSAT,
    0 SAT;
  - the weights of the `done` lines sum to exactly 38025² = 1445900625;
  - the 54 TIMEOUT tasks of run1 were finished by run2 (`logs/n195_222_run2.log`, in `../pass24_j222/cited.tar.gz`:
    "SAT 0 UNSAT/COUNT 54 TIMEOUT 0").

  So (2,2,2) at n = 195 is **NONE by one program** [numerical: j3dfs, single program, not
  independently re-run]. This decides the case computationally, without the lift conjecture. A
  second program, or the structural proof, is still wanted.

## 1. Setting and packing form

Throughout, (p, q, r) are three distinct primes; at n = 195 they are (3, 5, 13). Coordinates are
x, y, z, or c ∈ {0, 1, 2}, with p_0 = p, p_1 = q, p_2 = r. Set:
- G = Z_{p²} × Z_{q²} × Z_{r²};
- Q = [0,p) × [0,q) × [0,r);
- ψ a homomorphism, extended to Q^+, so that ψ(ab) = ψ(a) + ψ(b) and ψ(1) = 0;
- A = ψ([n]) with n = pqr.

(J_{2,2,2}) ⇔ A ⊕ Q = G (pass24 §1).

Write |g|_c for the absolute value of the centred representative of g_c in Z_{p_c²}. Let
Δ = Q − Q = {g : |g|_c < p_c for all c}.

**Lemma 1 (packing form).** A ⊕ Q = G ⇔ ψ(x) ∉ Δ for every ratio x = a/b with a ≠ b in [n].

*Proof.* The translates ψ(a) + Q, a ∈ [n], are pairwise disjoint iff ψ(a) − ψ(b) ∉ Q − Q = Δ for
all a ≠ b, and ψ(a) − ψ(b) = ψ(a/b). Disjointness of n translates of a set of size n inside a
group of size n² = |G| is the same as a tiling. ∎ [numerical: lines.py, L1, both directions
compared on every test set]

**Digits.** d_c(x) := ψ_c(x) mod p_c is a homomorphism Q^+ → Z_{p_c} (completely additive).
S_c ("lift in c", pass24 §2.4) ⇔ d_c(a) = 0 for every a ∈ [n] ⇔ d_c(ℓ) = 0 for every prime
ℓ ≤ n. **Genuine** means: none of the S_c holds.

## 2. Line residues, overlap, walls (true for every brick tiling A ⊕ Q = G)

A *c-line* is a set {g : g_d fixed for all d ≠ c}, i.e. a coset of the c-th factor. Let A be any
set with A ⊕ Q = G and 0 ∈ A, and write B_a = a + Q.

**Lemma 2 (line residues).** For every c-line L, all a ∈ A with B_a ∩ L ≠ ∅ have the same a_c
mod p_c. Call it res_c(L).

*Proof.* The bricks meeting L meet it in intervals of length p_c, and these intervals tile the cycle
L ≅ Z_{p_c²}. A tiling of a cycle of length p_c² by intervals of length p_c is a coset of
p_c Z_{p_c²}. (Look at the interval containing a cell; the next one must start right after it.)
∎

res_c is a function on the 2-D torus G_{−c} = ∏_{d≠c} Z_{p_d²}, constant on the projection
(*footprint*) of each brick. Since 0 ∈ A, **res_c is constant ⇔ S_c.** (The values of res_c are
exactly the residues a_c mod p_c, a ∈ A, and the footprint of B_0 has value 0.)

**Lemma 3 (overlap lemma, multiplicative form).** Let Δ_{−c} = {h ∈ G_{−c} : |h|_d < p_d for
d ≠ c}. For every ratio x = a/b with a, b ∈ [n] and every c:

  ψ_{−c}(x) ∈ Δ_{−c} ⇒ d_c(x) = 0.

Here ψ_{−c} is ψ with the c-th coordinate deleted. Combined with Lemma 1, the conclusion is: if
ψ_{−c}(x) ∈ Δ_{−c} and a ≠ b, then ψ_c(x) is a **nonzero multiple of p_c**.

*Proof.* ψ_{−c}(a) − ψ_{−c}(b) ∈ Δ_{−c} says that the footprints of B_{ψ(a)} and B_{ψ(b)} in
G_{−c} overlap. Take a c-line L through a common footprint cell. By Lemma 2,
ψ_c(a) ≡ res_c(L) ≡ ψ_c(b) mod p_c. ∎

**Corollary 3a (overlap graphs).** Let Γ_c be the graph on [n] with a ~ b iff the footprints of a
and b in G_{−c} overlap. Then:
- d_c is constant on each component of Γ_c;
- every component has size divisible by p_c;
- the footprint unions of distinct components are disjoint;
- the footprints of a component C cover their union exactly p_c times.

So: **if some Γ_c is connected, then S_c holds.**

*Proof.*
- Constancy is Lemma 3 along edges.
- Each cell of G_{−c} is covered by exactly p_c footprints: a c-line of length p_c² is cut into
  p_c intervals. These footprints pairwise overlap at that cell, so they lie in one component.
- Hence each component covers its union U_C exactly p_c times, and |C|·|Q_{−c}| = p_c·|U_C|.
  Since gcd(p_c, |Q_{−c}|) = 1, p_c divides |C|. ∎

**Corollary 3b (powers).** Let ℓ ≤ n be prime and k ≥ 1 with ℓ^k ≤ n and p_c ∤ k. If
ψ_{−c}(ℓ^k) = kψ_{−c}(ℓ) ∈ Δ_{−c}, then d_c(ℓ) = 0.

*Proof.* Lemma 3 with x = ℓ^k / 1 gives k·d_c(ℓ) = 0 in Z_{p_c}, and k is invertible there. ∎

In particular, take the order k of ψ_{−c}(ℓ) in G_{−c} (k divides ∏_{d≠c} p_d², so p_c ∤ k). If
ℓ^k ≤ n, then d_c(ℓ) = 0. At n = 195 this applies to:
- ℓ = 2 when ord ψ_{xy}(2) ∈ {1, 3, 5} (2^5 = 32 ≤ 195);
- ℓ = 3 when ord ψ_{yz}(3) = 1 (3^k ≤ 195 needs k ≤ 4, and the orders in Z_25 × Z_169 are 1, 5, …);
- and similar cases.

**Lemma 4 (wall rules).** Let (c, d, e) be the three coordinates in some order, and view res_c as
a function of (g_d, g_e). Suppose that res_c changes when g_d steps from k to k + 1, at a fixed
g_e = w. Then res_d(g) ≡ k + 1 (mod p_d) for every g with g_e = w, i.e. for all values of g_c.

*Proof.* Fix any value of g_c. Let B_a be the brick owning the cell with coordinates
(g_d, g_e) = (k, w) at that g_c, and let B_b own the neighbouring cell with g_d = k + 1. If a = b,
the two c-lines through these cells would both meet B_a, so res_c would agree on them. Hence
a ≠ b. Then B_b contains the cell with g_d = k + 1 but not the one with g_d = k, so its d-interval
starts at k + 1, i.e. b_d = k + 1. By Lemma 2, res_d of the d-line through the cell at k + 1 is
k + 1 mod p_d. ∎

**Lemma 5 (orientation cycle).** Write ch(c, d) for "res_c changes along direction d somewhere".
- If ch(c, d) holds and res_d is non-constant, then ch(d, e) holds, where e is the third coordinate.
- Hence, for a genuine tiling (all res_c non-constant), the set of true ch(c, d) is a non-empty
  union of the two cyclic orientations O1 = {ch(z,x), ch(x,y), ch(y,z)} and
  O2 = {ch(z,y), ch(y,x), ch(x,z)}.

*Proof.* By Lemma 4, res_d is constant on the line family {g_e = w}. If res_d never changed along
e, it would be constant everywhere. So ch(d, e) holds. Iterating around the cycle (c, d, e) →
(d, e, c) → (e, c, d) returns to ch(c, d). A non-constant res_c changes along at least one of its
two directions, and that change starts one of the two cycles. ∎

[numerical: `lines.py`, L1–L5 checked with 0 failures on:
- witnesses: n = 30 non-lift in one or two coordinates (3 files), n = 42, 70 and 78 witnesses, and
  the n = 105 lift witness;
- the genuine mixed tilings of pass24 §2.5 for (2,3,5) and (3,5,13);
- 4 random brick tilings of Z_4 × Z_9 × Z_25.

The mixed tilings realise O1 ∪ O2, have every res_c non-constant, and have every Γ_c
disconnected. Their Γ_x | Γ_y | Γ_z component sizes are:
- (2,3,5): (2×8, 14 | 3×4, 18 | 5, 25);
- (3,5,13): (3×48, 51 | 5×24, 75 | 13, 182). The 13 is the column of §4.2.

This is why Lemmas 2–5 alone cannot prove the conjecture. Disconnected Γ_c also occurs in lifts:
the n = 105 full-lift witness has (3×35 | 5×21 | 7×15). So connectivity is sufficient for S_c
but far from necessary.]

## 3. What the lemmas give for a genuine solution at n = 195

Suppose a genuine ψ existed. Then for each c ∈ {3-coordinate, 5-coordinate, 13-coordinate}:
- Γ_c is disconnected, and some component C has d_c ≠ 0;
- the component C_1 ∋ 1 has d_c = 0;
- every component size is ≡ 0 mod p_c; for the 13-coordinate, the component sizes are multiples of
  13 summing to 195.

In addition, by Lemma 3:
- every ratio x ∈ R_195 with d_c(x) ≠ 0 has ψ_{−c}(x) ∉ Δ_{−c};
- every ratio has some coordinate with |ψ(x)|_c ≥ p_c;
- the change pattern contains O1 or O2.

All of these are consequences of the tiling. None of them is a contradiction by itself.

## 4. The gap

### 4.1 What is missing
- A statement of the form "for some c, Γ_c is connected, or every component of Γ_c meets
  ker d_c". By Corollary 3a, this would give S_c.
- The only multiplicative input available is translation: B_{ψ(ℓm)} = B_{ψ(m)} + ψ(ℓ) for
  m ≤ n/ℓ. So the sub-tiling ψ([n/ℓ]) and its ψ(ℓ)-translate are both inside A, and
  |A ∩ (A + ψ(ℓ))| ≥ ⌊n/ℓ⌋. For ℓ = 2 that is 97 of the 195 bricks.
- If the footprints (in G_{−c}) of ψ([⌊n/ℓ⌋]) covered G_{−c}, then res_c(P + ψ_{−c}(ℓ)) =
  res_c(P) + d_c(ℓ) would hold for **every** P. Iterating ord(ψ_{−c}(ℓ)) times, an order coprime to
  p_c, gives d_c(ℓ) = 0, exactly as in Corollary 3b.
- So the gap is an "incomplete coverage" problem. The 2-D footprints of the first n/ℓ bricks need
  not cover the projection torus, and on the uncovered part res_c is not controlled.

### 4.2 Cleanest open sub-case ("Case L")
- d_13 vanishes on every prime ≤ 97 and is supported on primes in (97, 195]. Those primes occur in
  [195] only as themselves; there are 19 of them.
- Then every m ∈ [195] with d_13(m) ≠ 0 is itself one of the large primes, because 2·101 > 195.
- By Corollary 3a, the set {m : d_13(m) ≠ 0} is a union of Γ_13-components of size ≡ 0 mod 13.
  Since 19 < 26, it is exactly one component, consisting of 13 large primes. Since 13 footprints (3 × 5) cover their
  union exactly 13 times, their footprints coincide: a 13-brick **column** over one 3 × 5
  rectangle F.
- The remaining 182 bricks have z-corners in 13Z. They form 13 slabs, and each slab is a tiling of
  (Z_9 × Z_25) \ F by 14 rectangles of size 3 × 5.
- Tilings of a torus minus a rectangle are not forced to be row- or column-type. This is exactly
  how the pass24 §2.5 mixed tiling escapes. So excluding Case L needs the multiplicative structure
  of the 182 numbers inside the slabs (the 2-, 3-, 5- and 7-chains).
- I did not finish this. It is a small, well-posed problem: 13 slabs, each a 2-D packing problem
  with ψ_z/13 a homomorphism on the non-column part. It is a natural first target for a proof.

### 4.3 Why I believe the conjecture
- Exhaustive genuine sweeps are 0 at six n (table below), while (J_{2,2,2}) is satisfiable at all
  of them.
- At n = 42, 66 and 78 one has r² > n, so the chain r, r² is **not** in [n]. The conjecture still
  holds there. The mechanism therefore does not depend on r² ≤ n (13·13 = 169 ≤ 195 is not the
  key).

## 5. Numerics and reproduction

All commands are run from `structure/pass25_lift/` in Git Bash, with `J=../pass24_j222/j3dfs.exe`
(build it as in pass24 §3).

| n | primes | G | genuine sweep (split 2, `--genuine`) | (J_{2,2,2}) satisfiable? |
|---|---|---|---|---|
| 42 | 2,3,7 | Z_4×Z_9×Z_49 | 11050/11050 tasks UNSAT, weight sum 1764² ✓ | yes: `--count --alllarge` weighted total 56171520 (`out/c42` (in `cited.tar.gz`)) |
| 66 | 2,3,11 | Z_4×Z_9×Z_121 | 24650/24650 UNSAT, weight sum 4356² ✓ | yes: partial count run, nonzero counts (`out/c66` (in `cited.tar.gz`), stopped early) |
| 70 | 2,5,7 | Z_4×Z_25×Z_49 | 24050/24050 UNSAT, weight sum 4900² ✓ | yes: `out/f70/wit_task_0.txt` (in `cited.tar.gz`), check_j3 PASS (lift in 5 and 7) |
| 78 | 2,3,13 | Z_4×Z_9×Z_169 | 33490/33490 UNSAT, weight sum 6084² ✓ | yes: `out/f78/wit_task_0.txt` (in `cited.tar.gz`), check_j3 PASS (lift in 2 and 13) |
| 105 | 3,5,7 | Z_9×Z_25×Z_49 | 40885/40885 UNSAT (pass24 run, now finished), weight sum 11025² ✓ | yes (pass24 task 494) |
| 30 | 2,3,5 | Z_4×Z_9×Z_25 | 0 genuine of 344448 (pass24 count) | yes |

Commands:
```
for spec in "42 2 2 3 2 7 2" "66 2 2 3 2 11 2" "70 2 2 5 2 7 2" "78 2 2 3 2 13 2"; do set -- $spec; \
  $J $spec --split 2 --threads 3 --tlimit 120 --genuine --ckpt out/g$1/ck.txt --witdir out/g$1; done
$J 70 2 2 5 2 7 2 --split 0 --first --witdir out/f70      # likewise 78 -> out/f78
$J 30 2 2 3 2 5 2 --split 0 --first --genmask K --witdir out/m30_K     # K = 1, 2, 4
$J 42 2 2 3 2 7 2 --split 0 --first --genmask 4 --witdir out/m42_4
python ../pass24_j222/check_j3.py out/f70/wit_task_0.txt 3000          # RESULT PASS (also f78, m42_4, m30_*)
python lines.py out/m30_*/wit_task_0.txt out/m42_4/wit_task_0.txt out/f70/wit_task_0.txt \
  out/f78/wit_task_0.txt ../pass24_j222/out/c105_222/wit_task_494.txt   # -> out/lines_wit.log
python lines.py --random 4                                              # -> out/lines_random.log
```
The outputs in `out/` and pass24's `out/c105_222/wit_task_494.txt` are packed in `cited.tar.gz` and
`../pass24_j222/cited.tar.gz` (issue #180); unpack them first, from the repository root, with `tar xzf`.
Checks: `grep -c FAIL out/lines_*.log` gives 0 and 0. Each sweep was confirmed by counting distinct
`done` ids, with no SAT lines, and checking that the weights sum to |G|². The n = 195 completeness
check is the same command on `../pass24_j222/out/n195_222/ck.txt`.

Caveats:
- The genuine sweeps rely on j3dfs's `--genuine` filter (pass24 §3). That filter was validated
  only indirectly, through the n = 30 mask counts.
- `lines.py` is independent of j3dfs, but it only checks the lemmas. It does not search.

# pass16_cpsat_c: second, independent program for (c_{x,y}) (CP-SAT, ortools 9.15)

Status: written 2026-11-28 (explorer pass 16 subagent), not reviewed.

Goal: an independent re-check of the pass-14 result "(c_{2,2}) is NONE at n = 195" (c22.rs). The
model here was written from the definition in `../pass13_mixed.md` §2. The only part of
`../pass14_c22/c22.rs` that was read is its header comment, which restates the definition. No search
code was read or reused. The reductions used below are proved here.

## 1. Definition

n = p·q·r with G = Z_{p^x} × Z_{q^y} × Z_r and P = p^{x−1}Z × q^{y−1}Z (order pq). T = {1..n}.

(c_{x,y}) asks for values ψ(l) ∈ G for every prime l ≤ n, extended additively, such that:
- (C1) ψ is injective on T;
- (C2) every fibre F_k = {ψ(a) : ψ_r(a) = k} is a coset (u_k + P) × {k}.

## 2. The model and why it is equivalent  [own argument]

For a ∈ S and each coordinate j, `cpsat_c.py` uses an integer v_j(a) ∈ [0, M_j), where
M = (p^x, q^y, r). S = T, or S = T minus the large primes in `--reduced` mode (§3).
- **Homomorphism.** v(1) = 0. For a prime a, v(a) is free. For composite a = l·b with l = spf(a),
  v_j(a) = v_j(b) + v_j(l) mod M_j. This is written as linear with a carry bit, or as an explicit
  table under `--table`. Here b ∈ S, because b is a large prime only if a > n. By induction on a,
  v(a) = Σ e_l(a) ψ(l), so this is exactly the additive extension.
- **Label.** lab_j(a) = v_j(a) mod L_j, with L_p = p^{x−1} and L_q = q^{y−1}. It is written
  v_j = lab_j + L_j·hi_j with hi_j ∈ [0, M_j/L_j). Two elements of Z_{p^x} × Z_{q^y} differ by an
  element of P iff their labels agree.
- **Fibre labels.** Fibre labels F_k are variables. Booleans B[a][k] satisfy ExactlyOne and
  Σ k·B[a][k] = v_r(a), and B[a][k] ⇒ lab(a) = F_k.
- **Injectivity.** AllDifferent over (v_p·M_q + v_q)·r + v_r, i.e. a direct encoding of
  (C1) on S.
- **Fibre size.** For each k, Σ_a B[a][k] = pq in full mode and ≤ pq in reduced mode.

**Equivalence in full mode (S = T).** (⇒) is clear. (⇐) Fibre k lies in one coset (F_k + P) × {k},
which has pq elements, and its elements are distinct, so |F_k| ≤ pq. There are r fibres and
n = r·pq elements, so every fibre is a full coset.

**`--strong`** adds two redundant constraints:
- AddElement(v_r(a), F, lab(a));
- AllDifferent of w(a) = (v_r, hi_p, hi_q), a set of size n.

Given the label constraint, ψ(a) = ψ(b) iff v_r, lab and hi all agree, and lab is a function of v_r.
So injectivity is equivalent to w being injective. These constraints did not help in practice.

## 3. Large primes (`--reduced`)  [own argument]

Let a prime l > n/2 be "large". Then l divides only a = l in T. Let S = T \ {large primes} and
f = #large primes.

**Claim.** ψ is a solution iff (i) and (ii) hold:
- (i) ψ restricted to the small primes satisfies, on S: injectivity, all elements of S in one fibre
  having equal labels, and each fibre having ≤ pq elements of S;
- (ii) the large primes take distinct values in the free slots. A free slot is an element of
  (F_k + P) × {k} not in ψ(S). Here F_k is the common label of fibre k if the fibre meets ψ(S), and
  an arbitrary chosen label otherwise.

**Proof.**
- (⇒) Restrict, using §2.
- (⇐) The values ψ(a) for a ∈ S do not depend on the large primes. Each fibre's slot set
  (F_k + P) × {k} has pq elements, so there are n − |S| = f free slots. A bijection from the large
  primes onto the free slots gives an injective ψ with every fibre equal to a full coset.
- So a solution exists iff (i) is satisfiable. ∎

**Counting.** A reduced CP-SAT solution consists of ψ|S together with the labels F_k. F_k is
determined when fibre k meets S, and is free in [0, L_pL_q) otherwise. Every other auxiliary
variable is determined by ψ|S. A reduced solution has exactly f! completions. Distinct (ψ|S, F,
bijection) give distinct ψ, because different F_k for an empty fibre give disjoint slot sets.
So #solutions = (#raw reduced solutions) · f!. This is what `--count --reduced` prints.
`complete()` implements the completion for witnesses.

## 4. Symmetry (`--split2`, `--split23`)  [own argument]

Aut(G) ⊇ U(p^x) × U(q^y) × U(r), acting coordinatewise by multiplication. Each σ in it:
- preserves P, since u·p^{x−1}Z = p^{x−1}Z;
- maps fibre k to fibre u_r·k, bijectively;
- is injective.

So σ∘ψ is a solution iff ψ is. In Z_m with m a prime power, v = g·u, where g = gcd(v, m) and u is a
unit mod m/g. Units lift from Z_{m/g} to Z_m, so v is in the orbit of g mod m.

- `--split2` runs one solve per rep (gcd(a,9), gcd(b,25), gcd(c,13)) of ψ(2). At n = 195 that is
  3·3·2 = 18 solves, and every solution is in the orbit of one of them.
- `--split23` takes lex-min representatives of U(m)-orbits on pairs (ψ(2)_j, ψ(3)_j), coordinatewise.
  The first component of the lex-min pair is the `--split2` rep, so `--fix2` restricts to one
  `--split2` split.

## 5. Files

- `cpsat_c.py`: the model.
- `mycheck.py`: a short witness checker, my own. It recomputes ψ on T by trial division and checks
  injectivity and that every fibre equals u + P as a set.
- `count_controls.sh`: CP-SAT counts against `../pass14_c22/brute_c.py`. Output in
  `out/count_controls.out` (in `outputs.tar.gz`).
- `wit/`: witnesses in the c22 witness format, so `../pass14_c22/check_colouring.py` reads them.
- `out/`: logs.

## 6. Commands (from this directory)

```
# positive controls
python cpsat_c.py 30 2 2 3 2 5 --genuine T --wit wit/w30_22_genT.txt
python cpsat_c.py 30 2 2 3 2 5 --reduced --genuine S --wit wit/w30_22_genS_red.txt
python cpsat_c.py 42 2 2 3 2 7 --genuine T --wit wit/w42_22_genT.txt
python cpsat_c.py 105 3 2 5 2 7 --reduced --wit wit/w105_22_red.txt
python cpsat_c.py 105 3 2 5 2 7 --wit wit/w105_22_full.txt
for w in wit/*.txt; do python mycheck.py $w; python ../pass14_c22/check_colouring.py $w 5000; done
python mycheck.py ../pass14_c22/wit/bad_w30.txt        # must fail (it does)
# negative control: genuine (2,2) at n = 105 (c22: NONE)
python cpsat_c.py 105 3 2 5 2 7 --reduced --genuine S --split2 --workers 5 --time 600 --log out/n105_genS_split2.log
# count controls
sh count_controls.sh > out/count_controls.out
# n = 195, (c_{2,2})
python cpsat_c.py 195 3 2 5 2 13 --reduced --table --split2 --workers 5 --time 360 --log out/n195_c22_split2_table.log
# resume: add --skip-done out/<same log>   (skips splits logged INFEASIBLE)
```

"Genuine" here means some label has a nonzero p-part and some label has a nonzero q-part:
- `--genuine T`: among all a ∈ T (full mode);
- `--genuine S`: among the non-large a. This variant is used in reduced mode, because a fibre made
  only of large primes can take any label.

Results: see the report in the pass-16 journal entry and the logs in `out/`.

## 7. Results (pass 16, machine shared with a 14-process gtile7 run)

- **Positive controls.** All five witnesses pass both `mycheck.py` and
  `../pass14_c22/check_colouring.py`. The checks are: (c) property, tiling, and the colouring up to
  x = 5000.
  - n = 30 (2,2): genuine.
  - n = 42 (Z4×Z9×Z7): genuine.
  - n = 105 (3,2,5,2,7): found, as an all-zero-label lift.
  - `mycheck.py` rejects `bad_w30.txt`.
- **Negative control.** Genuine (S-variant) (2,2) at n = 105 is **INFEASIBLE** in all 18 ψ(2)
  splits. This agrees with c22. 17 splits took under 5 s. The split ψ(2) = (3,5,0) took 587 s
  (669k conflicts).
- **Count controls** (`out/count_controls.out` (in `outputs.tar.gz`)). CP-SAT and `brute_c.py` agree on every case that
  finished: n = 6 (1,1) and (2,2); n = 30 with (p,x,q,y,r) = (2,1,3,1,5), (3,1,5,1,2), (2,2,3,1,5),
  (2,1,3,2,5) and (3,2,5,1,2). The two n = 30 (2,2) cases were still running when this was
  written. They are the last lines of `count_controls.sh`.
- **n = 195 (c_{2,2}): UNKNOWN.** With `--table --split2`, 5 workers and 360 s per split, the
  first 9 of 18 splits were run:
  - 5 INFEASIBLE, trivial in presolve: ψ(2) = (0,0,0), (0,1,0), (0,5,0), (1,0,0), (1,1,0);
  - 4 UNKNOWN at the limit: (0,0,1), (0,1,1), (0,5,1), (1,0,1). They reached only 51–6557
    conflicts each.

  The earlier carry-bit model got no further: split (0,0,1) was UNKNOWN after 700 s with 4903
  conflicts. CP-SAT is far too slow on this formulation to replace c22 at n = 195. It does not
  contradict c22, and no solution was found.

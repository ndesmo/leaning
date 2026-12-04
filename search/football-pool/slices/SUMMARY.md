# football-pool: slices (three linked 5-dim slices), pass 2 (2026-12-03)

Verdict: no 72-word covering code found. Best code with the slice symmetry A_a = σ^a A_0: 75 words (class P0),
verified by `upper/verify.py` and `check10.py` (`bulk/sym_P0_min_25.txt`, git-ignored; regenerate with
`python sym.py cp P0 120 6 min`). CP-SAT at |A_0| = 24 was UNKNOWN for every class in 240 s (nothing certified).
The lift from optimal (5,27) codes never removed a single word (3024 random isometry triples, all 81).

Step 1, 73-codes (code73 + 10 fresh SA): each code has four coordinates with profile (23,25,25), one (24,24,25),
one (22,25,26) (once (22,24,27)). Internal holes per slice: 22 words 41; 23 words 35-38; 24 words 36-38;
25 words 22-36; 26 words 32; 27 words 31. Making a slice cover F_3^5 alone needs 11-15 extra words, so slices
of good codes are far from optimal (5,27) codes.

Step 2, σ classes with σ³ = 1 in S3 wr S5 (complete list): T0 = id; Tk = k coordinates shifted x ↦ x+1 (k = 1..5);
Pk = coordinate 3-cycle with k of the two fixed coordinates shifted (k = 0,1,2). T0 and T1 are infeasible for
|A_0| < 27 by hand (σu ∈ B(u), so A_0 must cover F_3^5 alone) [own argument, unreviewed].
SA min holes in slice 0 at |A_0| = 24 (8 runs): T2 9, T3 6, T4 5, T5 6, P0 3, P1 7, P2 7. At 25: P0 reaches 0 (75-code).

Step 3: (5,27) codes have private sets of 7-8 words per codeword, so each deletion needs 7-8 holes to land on the
other slices. Random and hill-climbed isometries gave 81 every time.

Reproduce (from this folder): `python analyze.py 10`; `python extend.py`; `python sym.py sa`;
`python sym.py cp CLASS 240 6 eq24|min` (`run_sym.sh` runs the queue); `python lift.py gen 200`;
`python lift.py sample 3000 3 1`; `python lift_hc.py 200 4 3000`; checker `python check10.py FILE`.

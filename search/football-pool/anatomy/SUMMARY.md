# football-pool anatomy: what would a 72-code have to look like? (K3(6,1), 71 <= K <= 73)

Verdict: no 72-code and no 1-hole 72-set found. The near-misses are highly rigid: ~14 classes of 73-codes,
8 classes of 2-hole 72-sets, and every 73-code found has every codeword with >= 2 private words.
All numbers are [numerical, uncertified]: SA samples, not exhaustive.

## Data (all from this pass; raw states in bulk/, ignored by git)
- 2-hole 72-sets: 216 SA restarts at 72 words (`gen.py`, 30e6 moves) reached 2 holes (5 others stuck at 3 or 9); 197 analysed.
  - Distance between the two holes: **1 (138 sets) or 5 (59 sets), never 2, 3, 4 or 6.**
  - The 197 sets fall into **8 classes** (the sig invariant from `lib.py`; sizes 37,40,26,34,17,34,25,3); 6 classes have holes at distance 1, 2 at distance 5.
    Hole distance is constant within each class.
  - Distance-1 sets (70%) are "73-code minus a word": each of the 3 words covering both holes completes it to a 73-code
    (414 completions, all covering; all 400 tested land in a class of SA 73-codes). Distance-5 sets (30%) are not: they need 2 more words.
  - Each 2-hole 72-set has excess 936 - 727 = 209; its least private-count word has 2 (125) or 3 (72) private words.
- 73-codes: 369 SA restarts at 73 words reached 0 holes; 370 distinct sets (incl. one duplicate), **14 classes** by the invariant
  (every class seen >= 4 times, sizes 4..61; Chao1 estimate 14, so the SA-reachable population looks saturated).
  Verified: every class representative passes `upper/verify.py` and the independent `check.py`.
  - **min private count = 2 in all 14 classes** (so deleting any one word leaves >= 2 holes; never 1 or 0).
  - Multiplicity profile ~ covered once 570-578, twice 92-102, three times 44-58, four times 4-12; never >= 5. Excess 220.
  - Slice profiles nearly balanced: every coordinate has symbol counts in {22..27}, typically (23,25,25) in five coordinates and (22,25,26) in one.
  - 35-37 pairs of codewords at distance 1.
  - Automorphism groups: not computed (pynauty would not build; networkx VF2 too slow); class counts rely on an invariant
    (different invariant => inequivalent, so 14 is a rigorous lower bound on the number of inequivalent classes in the sample; equal invariant is assumed equivalent).
- Repair: delete one word and move 1 other anywhere (exhaustive, `repair1.py`): min 2 holes for all 14 classes.
  Moving 2-3 others (CP-SAT, `repair.py`, 25 s): inconclusive (only feasible solutions >= 2 holes, bound 0).
- Dedicated 1-hole search (`sa_anchor.py`, A = 1.25): SA over 73-sets with energy 1.25 * holes + priv(C[0]), i.e. it looks for a 72-set
  whose holes all sit in one ball. 163 restarts x 20e6 moves (10 processes, ~15 min): 126 ended at a 73-code with priv(C[0]) = 2,
  **never <= 1**. The 128 resulting 72-sets fall into 6 classes, all already found by plain SA (no new class).
- Tabu search (`tabu.py`, Ostergard-style): too weak here (stalls at 4-10 holes), dropped.

## Conjectures, ranked by evidence
1. **Every 73-code has min private count 2** (private count of a codeword = number of words covered only by it).
   Exact reformulations: K3(6,1) <= 72 iff some 73-code has a codeword with private count 0 (add any word to a 72-code, or delete it);
   a 1-hole 72-set exists iff some 73-code has a codeword with private count <= 1. So "K3(6,1) = 73" is the statement "no 73-code has a
   redundant word", a finite target a classification of 73-codes would settle. Evidence: 14/14 classes (370 codes), 126 anchored runs
   aimed at exactly this, exhaustive delete-one + move-one repair: always 2.
2. **Holes of a 2-hole 72-set are at distance 1 or 5.** 197/197. Suggests two different near-miss mechanisms (a 73-code minus a word vs a
   genuinely different 72-configuration), each rigid.
3. **The near-optimal landscape is tiny**: ~14 inequivalent 73-codes, 8 2-hole 72-classes. If true, an exhaustive classification of 73-codes
   (e.g. via LMT's slice lemma + isomorph rejection) might be feasible, and conjecture 1 then checks directly.
4. Balanced slices (22-27) and multiplicity <= 4 in 73-codes: descriptive only; a 72-code would need excess 207 with average slice 24.

Caveats: SA samples are biased towards large basins; a 72-code (if it exists) could sit in a basin SA never visits. The class count uses an invariant, not a canonical form.

## Files
- `gen.py` (SA end states, reuses upper/sa.py), `sa_anchor.py` (dedicated anchored search), `tabu.py` (weak, kept for the record),
  `lib.py` (balls, private counts, invariant `sig`, networkx graph-iso helpers), `analyze.py` (Q1-Q3 report -> bulk/analysis.json, bulk/analysis.out),
  `repair.py` (CP-SAT repair), `repair1.py` (exhaustive delete-one + move-one), `check.py` (independent checker),
  `code73_classrep0.txt` (one verified 73-code, class 0).

## Rerun (Git Bash, from this directory)
    for s in 1 2 3 4 5 6 7 8 9 10; do python gen.py 72 50 $s 30e6 bulk/sa72_$s.txt & done
    for s in 1 2 3 4 5 6 7 8 9 10; do python gen.py 73 60 $((s+100)) 30e6 bulk/sa73_$s.txt & done   # stopped after ~370
    for s in $(seq 11 20); do python sa_anchor.py 1000 $s 20e6 1.25 bulk/anchor_$s.txt & done        # stopped after ~15 min
    python analyze.py ; python repair1.py ; for i in $(seq 0 13); do python repair.py $i 3 25; done
    python check.py code73_classrep0.txt 73 ; python ../upper/verify.py code73_classrep0.txt 73

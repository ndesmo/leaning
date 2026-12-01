# pass16_R: exact search restricted to the residual case R (cyclic H) at n = 195

Status: written 2026-11-28 by a pass-16 subagent. Not reviewed.

`SPEC.md` gives the finite system Σ_R, why every R-tiling (and every outcome-(ii) tiling) of
Theorem 4 in `../pass14_struct/NOTE.md` gives a solution of it, and why every solution is a
tiling [own argument, unreviewed]. In short: ψ: primes → Z9 × Z25 × Z13, injective on {1..195},
with every Z13-fibre a translate of a C_s or a D_t shape. No condition on B' is needed, because
the grid {0,1,2} × {0..4} is a common complement of all C_s and D_t.

## Files

- `rsearch.rs` / `rsearch.exe`: the search, c22.rs-style. It runs a DFS over the primes ≤ n/2 and
  tests C/D-consistency incrementally. Aut(G) orbit representatives are used for ψ(2). Tasks are
  (ψ(2), ψ(3)) pairs. The checkpoint log has one `TASK id done` line per task, and `--resume LOG`
  continues a run. Other flags:
  - `--onlyC`, `--onlyD`, both together (P-cosets only, which is (c_{2,2}));
  - `--need C|D|CD` (at least one genuine C or D fibre; judged on placed points only unless
    `--alllarge`);
  - `--alllarge` (large primes become explicit variables);
  - `--count`, `--fix FILE`, `--nosym`.
- `brute_r.py`: a naive independent counter. It enumerates all primes, lists every C and D
  translate explicitly and tests by set inclusion. It shares no code with rsearch.rs.
- `check_r.py`: an independent witness checker. It runs the shape test by explicit construction,
  checks the tiling with the grid B, and checks the colouring itself for x ≤ X. It shares no code
  with rsearch.rs.
- `p13_accept.sh`: feeds all 290 pass-13 n = 30 tilings on Z4 × Z9 to check_r.py and to
  `rsearch --fix`.
- `symcheck.py`: counts solutions for each fixed ψ(2) and checks that the counts are constant on
  Aut(G) orbits.
- `wit/`: witnesses. `bad_w30.txt` is a perturbed witness that the checker must reject.
- `out/`: logs.

## Commands (from this directory)

```
rustc -O -C target-cpu=native rsearch.rs -o rsearch.exe
# count controls (rsearch, exact enumeration) vs brute force
./rsearch.exe 30 2 3 5 --count --alllarge [--onlyC | --onlyD | --onlyC --onlyD | --need CD]
python brute_r.py 30 2 3 5 [onlyC|onlyD]          # output: out/brute_counts.out
# symmetry control
python symcheck.py 30 2 3 5 [--need CD] ; python symcheck.py 30 3 5 2
# positive controls + independent checks
./rsearch.exe 30 2 3 5 --need C --wit wit/w_30_2_3_5_need_C.txt     # likewise --need D
./rsearch.exe 30 2 3 5 --need CD --alllarge --wit wit/w30_235_needCD_alllarge.txt
./rsearch.exe 105 3 5 7 --need C --wit wit/w105_needC.txt
python check_r.py wit/<file> 5000          # bad_w30.txt must FAIL
sh p13_accept.sh > out/p13_accept.out
# n = 195
./rsearch.exe 195 3 5 13 --threads 5 --log out/n195_R_sym.log            # main run: Sigma_R
./rsearch.exe 195 3 5 13 --onlyC --onlyD --threads 2 --log out/n195_P_sym.log   # = (c_{2,2}); compare c22
# no-symmetry run (partial, 841272 tasks, about 50 h with 4 threads); resume with:
./rsearch.exe 195 3 5 13 --nosym --threads 4 --log out/n195_R_nosym.log --resume out/n195_R_nosym.log
```

Results: see the pass-16 journal entry, and the tails of the files in `out/`. `tmp/` holds scratch
files that `p13_accept.sh` and `symcheck.py` regenerate, and need not be committed.

## Results (2026-11-28, pass 16)

- **n = 195, Σ_R: NONE.** 6831/6831 tasks are complete, with symmetry breaking, 5 threads, 635 s
  (`out/n195_R_sym.log`/`.out`). [numerical: single program rsearch.rs]
- n = 195, P-cosets only (`--onlyC --onlyD`, which is (c_{2,2})): NONE, 3583/3583 tasks. This is the
  same task count as c22.rs, and it agrees with the pass-14 NONE.
- n = 195 `--nosym`: partial only, 1433/841272 tasks done, all NONE (about 50 h needed). The
  resume command is above.
- Count controls, rsearch `--count --alllarge`:
  - n = 30 (2,3,5): all 329088, onlyC 256896, onlyD 222720, P 151296 (= c22's count), need CD 768.
    Inclusion–exclusion agrees: 329088 = 256896 + 222720 − 151296 + 768.
  - Swapping p and q swaps the C and D counts.
  - n = 30 (3,5,2): all 196608, onlyC 181248, onlyD 120576, P 105216 (= c22), need CD 0.
  - n = 42: all 52058880.
- Count controls against the brute force, with ψ(2) fixed, n = 30 (2,3,5):
  - ψ(2) = (1,1,1): all 960, onlyC 768;
  - ψ(2) = (2,3,1): all 8256, onlyD 6000;
  - ψ(2) = (2,3,0): all 6144.

  rsearch and brute_r.py agree on all five (`out/brute_fix2_*.out` (in `outputs.tar.gz`)). The unrestricted brute-force
  runs, and the (3,5,2) one, were too slow in Python (more than 40 min) and were stopped.
- Symmetry: per-ψ(2) counts are constant on Aut(G) orbits. This holds for n = 30 (2,3,5) (180
  values, also with need CD) and for n = 30 (3,5,2) (450 values). Output: `out/symcheck_*.out` (in `outputs.tar.gz`).
- Pass-13 acceptance: 290 pass-13 n = 30 tilings on Z4 × Z9 were tested. 260 are accepted by
  both check_r.py and `rsearch --fix`, and 30 are rejected by both (`out/p13_accept.out` (in `outputs.tar.gz`)).
  - The 30 rejects all come from seed 2, where S_{B'} = {4, 3}. That is the analogue of Theorem 4
    case (ii), not R, so rejection is expected.
  - Seed 1 (Φ12 | B', Φ18 ∤ B') gives only P/D fibres. Seed 3 (Φ18 | B', Φ12 ∤ B') gives only P/C
    fibres. Both match the analogue of Theorem 4's Φ_45/Φ_75 rule.
  - In this file's naming, C means rows indexed by the q-coordinate, as in NOTE.md. Pass 15's
    "pure-C" may use the other convention.
- Positive controls, all passing check_r.py (shape, tiling with the grid B, colouring to x ≤ 5000):
  - n = 30 witnesses with genuine C, genuine D, and mixed C+D fibres (the mixed one needs
    `--alllarge`);
  - **n = 105 (H = Z9 × Z25, K = Z7): a genuine-C witness** (fibre types PCCPPPP). So R-type tilings
    exist on the same H as the n = 195 problem.
- Inconclusive at n = 105: `--need D` and `--need CD` return NONE on 2830/2830 tasks. That is only
  in the conservative sense (genuineness judged on primes ≤ 52), so it is not an exact statement.
- `wit/bad_w30.txt` is rejected by check_r.py.

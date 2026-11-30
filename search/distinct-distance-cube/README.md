# search/distinct-distance-cube

Computations for issue #170: N(m), the least n such that {0,1}^n has m points with all C(m,2)
pairwise Hamming distances distinct. The results, with their evidence labels, are in
[`FINDINGS.md`](FINDINGS.md); the notes are `notes/distinct-distance-cube.md`. This README only
says what each file computes and how to rerun it.

## Rerun the checks

From the repository root (any directory works for `audit.py`):

    python search/distinct-distance-cube/audit.py          # re-checks every certificate from the definition
    python search/distinct-distance-cube/singer/verify.py search/distinct-distance-cube/singer/certs_algebraic.txt
    python search/distinct-distance-cube/design/verify_bits.py <bits file>   # e.g. design/m9_perfect_bits.txt

`audit.py` shares no code with the searches; it exits nonzero on any failure.

## Files

- `nmin.py`: exact N(m) for small m, in the cut model (a coordinate = a split of the points).
- `certificates.txt`: witness sets found by the searches, read by `audit.py`.
- `exact/`: structured CP-SAT models (`model.py`, `model10.py`) for the cases (8,29), (8,30),
  (9,36), (10,47); `log_cp_*.txt` are the run logs, `found_*.txt` the witnesses, `check.py` a
  checker for one witness file.
- `design/`: perfect sets (n = C(m,2), distances exactly 1..C(m,2)). `enum_m6.py` enumerates all
  perfect sets for m = 6; `ksearch*.py` and the `par*.py` drivers search with k distinct cuts
  (m = 9 results in `m9_*`); `verify_bits.py` is an independent checker.
- `singer/`: the cycle construction (a Sidon set mod an even M gives m points in {0,1}^(M/2),
  `ARGUMENT.txt`). `cyc.py` builds the Bose (1942) and Ruzsa sets; `gen_cert.py` writes
  `certs_algebraic.txt` from them (run it inside `singer/`); `minM.py` finds the least even M by
  backtracking; `seeded.py` is a CP-SAT search hinted with the construction
  (`cpsat_runs_summary.txt`); `table.py` prints the comparison table; `verify.py` checks
  certificate lines `m n p1 ... pm` from the definition.

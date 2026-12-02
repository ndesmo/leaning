# search/distinct-distance-cube/dd4

Attack on DD4 (perfect sets for infinitely many m, or a second obstruction), 2026-12-02, #170.
Results and labels: `notes/distinct-distance-cube.md`, "Attack on DD4 (2026-12-02, #170)".
Run everything from this directory (Python 3, scipy, sympy, ortools).

- `load.py`: reads the known perfect sets (m = 6, 9, 11) from `../design/` and `../obstruction/`
  and checks each is perfect.
- `structure.py` → `structure_out.txt`: diametral pair, parity split, cuts with weights, distances
  among the points off the diametral pair.
- `chains.py` → `chains_out.txt`: least r with the set in (Z^r, l1) at total range N (width of the
  cut poset).
- `delsarte.py` → `delsarte_out.txt` (`python delsarte.py 9 11 16 18`): MacWilliams sums S_t of a
  perfect set (closed form, Delsarte inequalities, mod 8 / mod 4 congruences, exact), and the
  two-class (parity split) system as LP and as MILP; the MILP solution is re-checked exactly.
  `python delsarte.py 6 25 27` → `delsarte_out_extra.txt` (m = 6 with MILP; 25, 27 LP only).
  `python delsarte.py 25 27 36 38` gives the LP only (feasible for all four; 36, 38 not saved).
  LP-only "feasible" is floating point with slightly widened bounds, not an exact certificate.
- `check_actual.py` → `check_actual_out.txt`: the true D_E of every known perfect set satisfies
  the two-class constraints (a test of the code).
- `uniform.py` → `uniform_out.txt` (`python uniform.py 14`): exact check, every t, that the uniform
  fractional point is feasible for m = k², k² + 2, k ≤ 14; also re-checks the closed forms.
- `uniform_proof.py` → `uniform_proof_out.txt`: sympy endpoint and concavity checks for the
  general-k proof.
- `planar.py`: CP-SAT for perfect sets in (Z^r, l1), one model per box shape
  (`python planar.py m r seconds workers [Xlo Xhi]`). Logs: `planar_m9_r2.txt` (exact command not
  recorded; intended `9 2 60 16`, but several boxes report up to 120 s; stopped by hand at X = 15), `planar_m11_r2_*.txt` (four chunks of X, 150 s per box, 4 workers each).
- `planar_m9_bits.txt`: the planar perfect 9-set as bit strings; check with
  `python ../design/verify_bits.py planar_m9_bits.txt`.

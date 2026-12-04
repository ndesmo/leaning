# fourier: Lloyd-style divisibility of the excess (pass 3, radical)

B = radius-1 ball convolution on F₃⁶, eigenvalues 13 − 3·wt(u). Question: do the integrality
conditions f ∈ B·Z^729 move any relaxation above 61, or explain the hole distances {1, 5}?

Results:
- Z^729 / B·Z^729 ≅ (Z/2)^204 ⊕ (Z/4)^160 ⊕ (Z/5)^76 ⊕ (Z/7)^60 ⊕ Z/13 [own argument,
  unreviewed; matches `snf_check.py`, elimination mod p^k without characters].
- The conditions say exactly: each hyperplane u·v = c holds an integer number of codewords.
  Together they are the **signed-code relaxation** Bx ≥ 1, x ∈ Z^729 of either sign.
- Two-coordinate projections exclude M = 57, 58 (`pair_brute.py`, plain enumeration): bound 59.
  k = 3 projections (sampled) also stop at 59. Signed optimum equals K₃(n,1) for n = 2, 3, 4
  (`signed_n.py`); n = 5 unresolved in [23, 27]; n = 6 unresolved in [59, 73].
- Hole tests at M = 72 on projections: feasible for every distance 1–6. Signed local moves
  around a 73-code (`moves.py`) give 2-hole outcomes only at distance 1.

Verdict: no. Divisibility is satisfied by any integer hyperplane count; what fails for real
codes is non-negativity. Rerun: `python snf_check.py`, `python pair_brute.py`,
`python proj.py --k 1 2 3`, `python signed_n.py 4 -3 3 60`, `python moves.py`.

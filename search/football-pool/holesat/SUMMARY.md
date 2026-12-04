# holesat: SAT attempts on "72-set with prescribed holes" for K3(6,1)

Date 2026-12-03. Verdict: NO certified lemma. Every n=5 (M<=26) and n=6 (M=72) instance timed out with
both CaDiCaL (PySAT Cadical195) and CP-SAT 9.15 (8 workers). Only the proof plumbing was certified.

## Encoding (gen.py)
- Var x_w per word of F_3^n. Holes H: x=0 on all of B(h), h in H. Every word NOT in H gets a covering clause over
  the non-forced variables of its ball (neighbours of a hole must still be covered, by words outside B(h)).
  So "uncovered set is exactly H"; this differs from "cover every word outside the union of B(h)".
- Cardinality sum x <= M: PySAT CardEnc seqcounter (default; tot, card=cardnetwrk selectable). CP-SAT: native linear.
- Symmetry breaking: only h1=0^n, h2=1^d 0^(n-d). No lex-leader. Pointwise stabiliser d!(n-d)!2^(n-d);
  n=6: d=1: 3840, d=2: 768, d=3: 288, d=4: 192, d=5: 240, d=6: 720. Not used.

## Tools
- No drat-trim on PATH, no native gcc. Built drat-trim.c (github master) in WSL Ubuntu:
  gcc -O2 -o tools/drat-trim tools/drat-trim.c ; run via wsl -e.
- Pipeline validated: n=3 M=4 and n=4 M=8 UNSAT (K3(4,1)=9), Cadical195 DRAT; n=4 proof (4.7 MB, 89k lines)
  VERIFIED by drat-trim in 3.5 s. These are the only checked proofs.
- PySAT solve() holds the GIL so thread timeouts fail; drive.py kills a child process.

## Results (T/O = cap hit, no answer)
| n | M | holes | solver | result | time | proof checked? |
|---|---|-------|--------|--------|------|----|
| 3 | 4 | none | cadical seq | UNSAT | 0.0s | yes, VERIFIED |
| 4 | 8 | none | cadical seq | UNSAT | 1.0s | yes, VERIFIED 3.5s |
| 3,4 | 5 / 9 | none | cadical | SAT, verified | <0.1s | n/a |
| 5 | 27 | none | cadical seq | T/O | 600s | - |
| 5 | 27 | none | cpsat | SAT, verified | 2.1s | n/a |
| 5 | 26 | none | cadical seq / cpsat | T/O / T/O | 600s / 300s | - |
| 5 | 26 | one | cadical seq / cpsat | T/O / T/O | 600s / 120s | - |
| 5 | 26 | d=1..5 | cadical seq | T/O (all) | 600s | - |
| 5 | 25 | d=1..5 | cadical seq | T/O (all) | 600s | - |
| 5 | 27 | d=1 | cpsat | T/O | 120s | - |
| 5 | 30 | d=1 | cadical seq / tot | T/O / T/O | 320s / 80s | - |
| 5 | 30 | d=1 | cadical card | SAT | 50.7s | n/a (verified: see verify.py) |
| 5 | 30 | d=1 | cpsat | SAT, verified, uncovered={00000,10000} | 1.1s | n/a |
| 6 | 72 | d=1,2,3,5 | cpsat 8 workers (4 jobs concurrent, oversubscribed) | T/O | 540s | - |
| 6 | 72 | d=1..6, one | cadical seq | T/O (all 7) | 900s | - |
| 6 | 76, 80 | d=1 | cadical seq | T/O | 300s | - |

Not run: n=6 M=72 d=4, d=6, one with CP-SAT; n=5 d=2..5 with CP-SAT.
No n=6 72-set with <=2 holes found, which says nothing: even M=76, 80 (d=1) timed out for CDCL.

## Findings
- CP-SAT finds the 27-word code at n=5 in 2 s; CDCL with counter encodings fails in 10 min even on SAT instances
  well above optimum. n=5 M=26 UNSAT is already out of reach for both in <=10 min, so n=6 is far beyond plain SAT.
- A certified n=6 lemma needs justified symmetry breaking, the slice lemma (>=22 words per slice), and
  cube-and-conquer with a DRAT/LRAT chain. Not attempted.

## Reproduce
    python drive.py <n> <M> <none|one|dK> <cadical|cpsat> <timeout_s> [seq|tot|card]
    python verify.py <n> sol_n<n>_M<M>_<spec>_<enc>_<solver>.txt
    wsl -e bash -c "cd /mnt/c/w/explorer/search/football-pool/holesat && ./tools/drat-trim cnf/n4_M8_none_seq.cnf drat/n4_M8_none_seq.drat"
Examples: python drive.py 6 72 d2 cadical 900 ; python drive.py 6 72 d2 cpsat 540 ; python drive.py 5 27 none cpsat 300
SAT certificates: sol_n5_M27_none_seq_cpsat.txt, sol_n5_M30_d1_seq_cpsat.txt, sol_n4_M9_none_seq_cadical.txt, sol_n3_M5_none_seq_cadical.txt.
cnf/, drat/, tools/drat-trim* are gitignored.

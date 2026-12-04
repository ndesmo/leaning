# anatomy5: is the n = 6 near-miss rigidity generic? (pass 3, lateral)

Reruns the pass-2 anatomy at n = 4 and n = 5, where K₃(4,1) = 9 and K₃(5,1) = 27 are known.
Classes use an exact canonical form (lexicographically least image under S₃ wr Sₙ), which also
gives |Aut|; `testcanon.py` self-tests it.

Results [numerical]:
- `kolev17.py` rebuilds the 17 (5,27) classes from Kolev's slice theorem (cited, not checked);
  the |Aut| multiset {2592, 648, 108, 72, 54, 48, 36, 36, 32, 18, 12, 8, 6, 6, 4, 2, 2} matches
  Östergård–Weakley 2002.
- SA (2000 restarts) finds only **15 of the 17** classes, with Chao1 = 15 (falsely "saturated").
  Missing: |Aut| 2592 and |Aut| 72, the two with the most triply covered words.
- Min private words per codeword of an optimal code: 9 (n = 4), 7 (n = 5; 8 in the |Aut| 2592
  class). Every min-hole (K−1)-set found is an optimal code minus a word (holes in one ball,
  distances {1, 2}).
- CP-SAT "26 words, ≤ k holes": k = 7 feasible in 6 s; k = 6 and k = 2 UNKNOWN after 1500 s.

Rerun (Git Bash, from this folder; raw output in `bulk/`, gitignored):

    for s in 1 2 3 4 5 6 7 8; do python gen5.py 5 27 250 $s 5e6 bulk/sa27_$s.txt & done; wait
    python analyze5.py 5 27 8 > bulk/analysis5.out
    python kolev17.py 12 ; python testcanon.py ; python match17.py bulk/sa27_*.txt
    python cpsat5.py 5 26 7 60 4

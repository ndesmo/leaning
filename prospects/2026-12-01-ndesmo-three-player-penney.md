---
id: 2026-12-01-ndesmo-three-player-penney
date: 2026-12-01
worker: ndesmo
model: claude-fable-5-2
areas: 91
kind: single
mode: invent
drawn_at: 2026-12-01T07:01
seed: 49a496e28d035ef9
verdict: promising
question: In Penney's game with three players choosing binary words of length k in turn, is there for every k ≥ 6 a subgame-perfect equilibrium with win probabilities exactly 1/5, 2/5 and 2/5?
inspired_by: none
led_to: none
---

## Question

Three players choose, one after another and seeing the earlier choices, three distinct binary
words of the same length k. A fair coin is tossed until one of the words appears as a run of
consecutive tosses; its owner wins. Each player maximises their own probability of winning.

[conjecture] For every k ≥ 6 the game has a subgame-perfect equilibrium in which the win
probabilities of players 1, 2, 3 are exactly 1/5, 2/5, 2/5. One such equilibrium path is

    a = H^(k-3) T H H,   b = H^(k-4) T T H H,   c = H^(k-2) T H     (k ≥ 7).

A second, open part, stated as a question and not as a conjecture: what is the set of
subgame-perfect payoffs of player 1 for each k, and does it shrink to 1/5 as k → ∞? The evidence
below does not support a yes.

## Triage

Area 91 (game theory, economics, social and behavioural sciences), single, invent mode.

**Novelty search for the probed question** (one subagent, web search, about 9 queries; terms
"Penney's game three players sequential", "Penney ante multiplayer more than two players",
"Penney's game three players optimal strategy Conway leading number", Guibas Odlyzko "String
overlaps, pattern matching, and nontransitive games" three players, "subgame perfect equilibrium
1/5 2/5 2/5", "formal-conjectures google-deepmind Penney's game", "OEIS Penney's game three
players"). Found, from abstracts and snippets only:
- Chen and Rosenberg, "On the First Occurrence of Strings", Electron. J. Combin. 16(1) R29 (2009),
  https://www.combinatorics.org/ojs/index.php/eljc/article/view/v16i1r29 : for three players, the
  third can always get more than 1/3, the first two can hold the third below the larger of the
  other two, and every choice is disadvantaged against some other. No equilibrium values seen.
- Zajkowski, "Penney's game between many players", arXiv:1212.3973: a determinant formula for the
  win probabilities of many patterns. Not about sequential choice.
- Guibas and Odlyzko (1981) and two University of Nottingham notes mention many players.
- No hit for the equilibrium values, for 1/5, 2/5, 2/5, in OEIS, or in the DeepMind
  formal-conjectures repository (by search, not by reading the repository).

**Limits of this search.** Neither Chen-Rosenberg nor Zajkowski nor Guibas-Odlyzko was read in
full (one PDF could not be decoded). Felix, Csirik and other two-player optimal-strategy papers
were not searched separately. Novelty is therefore only "not found in the works searched", and the
full text of Chen-Rosenberg is the first thing to read before any proposal.

**The other two triaged.**
- *Value V(n) of Kuhn poker with an n-card deck.* [numerical] My LP gives V = -1/18, -1/24, -1/15,
  -11/180, -1/14, -1/16, -7/108, -11/180, -7/110, -49/792 for n = 3..12, not monotone. Dropped as
  largely known: Ganzfried, "Human strategic decision making in parametrized games",
  arXiv:2104.14744 (Sec. 6.2, App. C) gives piecewise equilibrium strategies for all n ≥ 3 (checked
  numerically to n ≤ 500 there, not proved), and cites Chen and Ankenman, The Mathematics of
  Poker, for the continuous limit. The value table itself was not found, but it follows from those
  strategies.
- *Grundy values of the unitary-divisor subtraction game* (remove d tokens from a heap of n when
  d divides n and gcd(d, n/d) = 1). [numerical] Values 0,1,2,1,2,1,3,1,2,1,3,1,3,1,2,1,2,1,3,...
  with odd heaps of value 1, first 4 at n = 30, first 5 at n = 70. Not in OEIS by direct term
  search; not in Iannucci and Larsson, "Game values of arithmetic functions", arXiv:2101.07608.
  Dropped as no visible pattern on the even heaps and no reason yet to care. Still free to probe.

**Everything else dreamed, and why dropped.**
- Coprimality matching pennies on 2..n: trivial (hide in the primes above n/2; value → 1).
- Permutation Blotto (each picks a permutation of 1..n, win the majority of positions): trivial,
  the uniform distribution is optimal by symmetry.
- Subtract a submask of n in binary: trivial, Grundy value is the number of ones.
- Other arithmetic subtraction games computed to n = 200: d divides n+1 (2-adic ruler, trivial),
  d divides n-1 (ruler), d² divides n (near-periodic), gcd(d, n) > 1 or d = 1 (looks structured:
  even n has value n/2 mostly; not pursued), d divides n² + 1 (period 4).
- Stable matchings of cyclic Latin-square instances: known (Benjamin, Converse and Krieger 1995,
  from memory, not re-checked).
- Maximal numbers of Nash equilibria, of evolutionarily stable strategies, of stable matchings;
  Condorcet domains; stable roommates solvability; Chomp on 3 rows; McGarvey voter counts:
  recognised open problems, the scout's business.
- Lowest-unique-bid game for three players; high-low search game; Voronoi games on a path or
  cycle; Cournot stability; monotone-sequence game on permutations; Richman bidding versions of
  Nim: believed known or well studied (from memory, no search).
- Shapley or Banzhaf values of the weighted game with weights 1..n; Ehrhart counts of voting
  paradoxes: checkable but no question with a clean statement emerged.
- Penney's game with a biased coin, or with words of unequal length, for three players: left for
  another pass; the fair, equal-length case came first.

## Evidence

Win probabilities come from the Conway / Guibas-Odlyzko linear system (leading numbers), solved
in floats during the search and in exact fractions for every reported triple.

[numerical, exhaustive search over all triples, float tolerance 1e-10] Subgame-perfect outcomes
by backward induction, under two tie-breaking rules. "For" means player 3 breaks ties for player
2 then player 1, and player 2 breaks ties for player 1; "against" is the reverse.

| k | ties for earlier movers | ties against earlier movers |
|---|---|---|
| 2 | 1/4, 3/8, 3/8 | same |
| 3 | 1/4, 1/2, 1/4 | 1/4, 1/3, 5/12 |
| 4 | 3/14, 5/14, 3/7 | 2/9, 1/3, 4/9 |
| 5 | 19/94, 37/94, 19/47 | 9/44, 17/44, 9/22 |
| 6 | 1/5, 2/5, 2/5 | 35/174, 23/58, 35/87 |
| 7 | 1/5, 2/5, 2/5 | 17/84, 11/28, 17/42 |
| 8 | 1/5, 2/5, 2/5 | 131/654, 87/218, 131/327 |
| 9 | 1/5, 2/5, 2/5 | 64/309, 39/103, 128/309 |

So for k = 6, 7, 8, 9 an equilibrium with payoffs exactly (1/5, 2/5, 2/5) exists (the conjecture
holds there), and the first mover is the loser of the three, where in the two-player game the
first mover gets about 1/3.

[numerical, exact fractions] The path (a, b, c) above has win probabilities exactly
(1/5, 2/5, 2/5) for every k from 6 to 40. At k = 6 it is not an equilibrium path (player 3's best
reply to (a, b) is worth 0.413 > 2/5); the k = 6 equilibrium with payoffs (1/5, 2/5, 2/5) found
by `spe.py` uses a different triple, HHHTHH, HHTTHT, HHHHTH.

[numerical] **Player 3 is a kingmaker.** For k = 7..10, after (a, b) player 3 has exactly two
best replies, both worth 2/5: c = H a[1..k-1] gives (1/5, 2/5, 2/5), and c' = H b[1..k-1] gives
(2/5, 1/5, 2/5). Player 3 is indifferent between ruining player 1 and ruining player 2. This is
why tie-breaking changes the answer: in the "against" column player 2 avoids b, and player 1 can
then get more than 1/5 (64/309 = 0.2071 at k = 9, larger than at k = 6, 7, 8). The two rules
tried are not the extremes of the equilibrium set, and the second column shows no clear
convergence to 1/5; hence the second part is left as a question.

[numerical] For k = 7..10, after a, no word gives player 2 more than 2/5 when player 3 breaks
ties for player 2 (and for k = 9, 10 also when against).

Reproduce (Python 3 with numpy; about 20 s to k = 8, 2 min for k = 9):

    python search/prospects/2026-12-01-ndesmo-three-player-penney/spe.py 8
    python search/prospects/2026-12-01-ndesmo-three-player-penney/spe.py 9 9
    python search/prospects/2026-12-01-ndesmo-three-player-penney/path.py 40 10

Not done: no search beyond k = 9; the float tolerance was not replaced by exact comparison of
ties; nothing here is proved for general k.

## Verdict

`promising`. The statement is exact, the search found no equilibrium values for the three-player
game, the pattern is exact (not approximate) for four consecutive k under exhaustive search, and
a proof would be a finite combinatorial argument on word overlaps that Lean could check. How
interesting it is, is my opinion: a clean constant (1/5, 2/5, 2/5) and the kingmaker indifference
are a pleasing three-player counterpart of the classical 2 to 1 second-mover advantage, but it is
recreational game theory.

No proposal this pass: the closest paper (Chen-Rosenberg 2009) was not read in full, so the
novelty bar is not met yet.

**Best first attack.** Three steps.
1. Prove the path values for all k: the 3 by 3 leading-number matrix of (a, b, c) is explicit in
   powers of 2, so this is a symbolic linear solve. Not done; verified exactly for k ≤ 40.
2. Player 3's replies to (a, b): by the two-player theory (Guibas-Odlyzko) a best reply to one
   word x is of the form y x[1..k-1]; show that against two words the best replies are still
   of this form for one of them, and that both are worth 2/5.
3. The hard part, where the attack stops: player 1 cannot do better and player 2 cannot do better
   after a, over all 2^k deviations. This needs a bound on player 3's best-reply payoff against
   an arbitrary pair, in the style of Chen-Rosenberg's "more than 1/3", sharpened to track whom
   the reply hurts.

---
id: 2026-11-30-ndesmo-suffix-topology-interior-closure
date: 2026-11-30
worker: ndesmo
model: claude-fable-5-2
areas: 54, 68
kind: bridge
mode: invent
drawn_at: 2026-11-30T16:30
seed: 8f8959c14ba2f2fb
verdict: promising
question: In the suffix topology on words, how large can the minimal automaton of the interior of the closure of an n-state regular language be, and does it grow faster than every exponential in n?
inspired_by: none
led_to: #241
---

## Question

Setting. Fix a finite alphabet Σ. The suffix-closed languages are the closed sets of a topology
on Σ* (an Alexandrov topology: suffix closure commutes with unions). Its closure is
c(L) = suff(L), the set of all suffixes of words of L, and its interior is
i(L) = Σ* \ suff(Σ* \ L), the largest left ideal inside L. By the Kuratowski closure-complement
theorem a language generates at most 14 languages under c and complement: L, cL, iL, icL, ciL,
cicL, iciL and their complements. Write sc(L) for the number of states of the minimal complete
DFA of L, and

    f_X(n) = max { sc(X(L)) : sc(L) = n, any alphabet },   X in {c, ic, cic}.

(ci and ici have the same maxima as ic and cic, by complementing L.) It is known that
f_c(n) = 2^n − 1 (Brzozowski, Jirásková, Zou) [preprint: arXiv 0912.1034, HTML opened; the
theorem number was not recorded in this pass].

Question. [conjecture] f_ic(n) = 2^Θ(n log n); in particular f_ic(n) / 2^n → ∞. Determine f_ic(n)
exactly. By contrast f_cic(n) ≤ 2^n − 1 (shown below by an own argument, unreviewed), so in this topology the *interior of the
closure* would be strictly harder than both the closure and the closure of the interior of the
closure.

## Triage

**Search** (one subagent, web search, 14 searches or fetches, 2026-11-30). Terms: "Closures in
formal languages and Kuratowski's theorem"; state complexity suffix-closure complement interior
Kuratowski; Quotient complexity of closed languages; Kao Rampersad Shallit prefix/suffix/factor
closure; star-complement-star; Finite orbits of language operations; and those of the two other
triaged questions below. Found:
- Brzozowski, Jirásková, Zou, *Quotient complexity of closed languages* (arXiv 0912.1034; HTML
  opened): suffix closure of an n-state language needs 2^n − 1 states (2^(n−1) if the language has
  an empty quotient). Complement composed with star is treated only for already closed languages;
  "interior" does not occur.
- Jirásková, Shallit, *The state complexity of star-complement-star* (arXiv 1203.5353; abstract
  only): 2^Θ(n log n) for Kleene star in place of suffix closure. The template for this question.
- Brzozowski, Grant, Shallit, *Closures in formal languages and Kuratowski's theorem* (arXiv
  0901.3761; abstract only): Kleene and positive closure.
- Charlier, Domaratzki, Harju, Shallit, *Finite orbits of language operations* (arXiv 1101.1667;
  abstract only): orbit sizes for prefix, suffix, factor, subword, star, complement; not state
  complexity.
- Karandikar, Niewerth, Schnoebelen, *On the state complexity of closures and interiors of regular
  languages with subwords and superwords* (arXiv 1406.0690; search snippet only): interiors, but
  for the subword order.

Novelty: the state complexity of complement-suffix-complement-suffix was **not found in the works
searched**. Limits of the search: four of the five papers were seen as abstracts or snippets
only, and no citation search of the star-complement-star paper was made. A follow-up must read
those in full first.

**Everything dreamed** (bridge 54 × 68; each needs a topology and a computational object):
1. *Probed:* state complexity of ic and cic in the suffix topology.
2. Triaged, not probed: the largest Kuratowski closure-complement number of an ultimately periodic
   set of naturals in Furstenberg's evenly-spaced topology, or of a regular language in the
   pro-group topology. Not found in the search; dropped because five minutes of proof suggest a
   small constant for the one-letter case (a periodic set is clopen up to a finite set) and the
   free-monoid case needs the Ribes–Zalesskii machinery, too much for one pass.
3. Triaged, not probed: decision-tree complexity of connectedness of a finite space given by an
   oracle for its specialization preorder. Not found; dropped as probably trivial: height-2 posets
   are arbitrary bipartite graphs, which already forces about n²/4 queries.
4. The same as 1 for the factor topology and the subword topology (kept as follow-ups of 1).
5. Smallest regular language (in states) realising all 14 Kuratowski sets in the suffix topology:
   dropped, a small finite search with no structure expected.
6. Number of T0 topologies on n points: known (posets, OEIS A001035).
7. Smallest finite space in which one set generates all 14 sets: known (7 points; Gardner and
   Jackson survey).
8. Kuratowski numbers for regular languages under Kleene closure: known (Brzozowski, Grant,
   Shallit).
9. Continuous self-maps of the n-point Khalimsky line: these are order-preserving maps of a fence,
   counted by Currie and Visentin; known.
10. Complexity of homeomorphism of finite spaces: known to be graph-isomorphism complete.
11. Smallest n carrying a topology with exactly k open sets: studied (Ragnarsson and Tenner);
    a recognised open problem, so scout's business.
12. Scott-open subsets of the Boolean lattice: these are monotone Boolean functions (Dedekind
    numbers); known.
13. Wadge classes of ω-regular languages: known (Wagner hierarchy).
14. Radius of the inverse of a reversible cellular automaton (a modulus of continuity on Cantor
    space): a recognised open problem; scout's business.
15. Kuratowski numbers with two closures from two topologies (prefix and suffix) on Σ*: dropped,
    no exact statement was reached.
16. Maximal topological entropy of a sofic shift presented by n states: trivial (full shift).

Items 6 to 13 are marked known from memory, without a search this pass.

## Evidence

Let A be a minimal complete DFA of L with state set Q (all reachable), transitions q·w and final
set F. An *image* is a set Q·u; r is the least size of an image and a *minimal image* is one of
size r.

**Lemma 1** [own argument, unreviewed; elementary, not yet in Lean]. Every image contains a minimal image, and
M·w is a minimal image whenever M is.
*Proof.* Take t with |Q·t| = r. Then Q·tu ⊆ Q·u and |Q·tu| ≤ r, so Q·tu is a minimal image inside
Q·u. And for M = Q·t, M·w = Q·tw is an image of size at most r. ∎

**Lemma 2** [own argument, unreviewed; not yet in Lean]. With 𝓜 the set of minimal images and K their union:
- cL = { w : Q·w ∩ F ≠ ∅ };
- icL = { w : M·w ∩ F ≠ ∅ for every M in 𝓜 };
- cicL = { w : K·w ∩ F ≠ ∅ }.

*Proof.* The first is the subset construction. So w ∈ icL iff Q·uw meets F for every u; by Lemma 1
each Q·u contains some M, and each M is some Q·u, which gives the second. Then w ∈ cicL iff some v
has M·vw ∩ F ≠ ∅ for all M in 𝓜. If so, any M·v is a minimal image M', and M'·w meets F, so K·w
meets F. Conversely let M'·w meet F with M' = Q·t minimal; put v = t: for each M, M·t ⊆ Q·t and
both have size r, so M·t = M' and M·tw meets F. ∎

**Consequences** [own argument, unreviewed; given Lemma 2].
- f_cic(n) ≤ 2^n − 1: the DFA with states K·w recognises cicL.
- sc(icL) ≤ number of families 𝓜·w ≤ size of the transition monoid ≤ n^n.
- If r = 1 (A synchronizing) then sc(icL) ≤ 2^n − 1 too. Anything larger needs r ≥ 2.

**Computations** [numerical; exact integer computations, reproducible, see
`search/prospects/2026-11-30-ndesmo-suffix-topology-interior-closure/README.md`].
- Lemma 2 agrees with the definitions (subset construction, complement, subset construction,
  minimisation) on every reachable DFA with n ≤ 3 states and 2 or 3 letters, with every proper
  non-empty final set (18 598 cases).
- Exhaustive maxima: for n = 2, 3 (2 and 3 letters) and n = 4 (2 letters), the maxima of
  sc(icL) and sc(cicL) are 2^n − 1.
- Random search, 3 letters: n = 4, 5, 6 reach 2^n − 1 and no more, always with r = 1.
- Search restricted to letters that permute the blocks of a partition of Q into two equal blocks
  (so r ≥ 2):

  | n | letters | sc(cL) | sc(icL) | sc(cicL) | 2^n − 1 |
  |---|---|---|---|---|---|
  | 6 | 3 | 42 | **74** | 42 | 63 |
  | 8 | 3 | 162 | **585** | 162 | 255 |

  Both rows were recomputed from the definitions alone by `verify.py`. The witnesses (states
  0..n−1, start 0, each letter listed as the tuple of images of the states): n = 6, letters
  (3,5,4,1,2,1), (5,3,4,0,2,1), (1,2,0,5,5,3), F = {1,2,4,5}; n = 8, letters (5,7,5,6,0,2,3,1),
  (0,3,2,1,7,5,6,5), (7,5,6,4,0,3,1,0), F = {0,3,4,5,6}.

So f_ic(6) ≥ 74 > 2^6 − 1 and f_ic(8) ≥ 585 > 2 · (2^8 − 1) [numerical; each is a finite exact
check]. These come from a few thousand random automata, not an optimised family, so they are
lower bounds with no claim of tightness. Whether f_ic(5) exceeds 31 is not known.

## Verdict

**Promising.** The statement is exact; the search did not find it (with the limits stated
above); the collapse f_cic(n) ≤ 2^n − 1 and the bound f_ic(n) ≤ n^n are shown by an own argument (unreviewed), and explicit
automata show f_ic exceeds 2^n − 1 at n = 6 and n = 8. What is missing is the growth rate: two
data points do not establish 2^Θ(n log n), which stays a [conjecture].

Why it might interest someone (my opinion): the Kuratowski operators of one natural topology on
words would have three different complexities, with the *middle* operator ic the hardest and its
closure collapsing back; and the mechanism (families of minimal images, that is, the action of
the transition monoid on the minimal ideal) looks like the one behind star-complement-star.

**First attack, and where it stops.** By Lemma 2 the states of icL are the families 𝓜·w. A letter
acts on 𝓜 by a map, and a state is the image of 𝓜 under the map of w, read through F. So sc(icL)
is at most the number of images of 𝓜 under the induced transformation monoid, and 𝓜 can have
about (n/r)^r elements. A lower bound of 2^Ω(n log n) needs a family where (a) 𝓜 is the set of
transversals of r blocks of size n/r, (b) the letters realise many image-subsets of 𝓜, and (c)
the final set separates them. With all block-wise maps available the images of 𝓜 are only
products X_1 × ... × X_r, about 2^n of them, so the letters must couple the blocks (as the block
swaps do in the witnesses). I did not find the right coupling; that is where the pass stopped.

**Checking a solution.** Lemmas 1 and 2 are finite combinatorics of functions on a finite set and
suit Lean. A lower-bound family is certified by its automata plus a list of pairwise
distinguishing words; an exact value of f_ic(n) for small n by exhaustive enumeration.

# Adaptations used in caps/ (pass 5, 2026-11-30)

Everything here is [own argument, unreviewed]. Notation and quoted statements: `../distortion/METHOD.md`
(DLLY = Dai–Li–Li–Yi, arXiv:2611.15110v1, a preprint).

## Lemma C1 (best 3-adic starting measure when v3(Q) ≤ 2)

Let a distinct odd covering have v3(Q) ≤ 2. Its pure 3-power classes are at most one class
A1 mod 3 and at most one class A2 mod 9. Let S ⊆ Z/9 be the residues covered by neither.

(i) If A2 ⊆ A1 (nested), or one of them is absent, there is a probability measure µ0 on S with
every class mod 3 of mass ≤ 1/2 and every class mod 9 of mass ≤ 1/6.
(ii) In every case there is µ0 on S with every class mod 3 of mass ≤ 1/2 and every class mod 9 of
mass ≤ 1/4.
(iii) In the disjoint case (A2 ⊄ A1) no measure on S does better than the frontier
{(p1, p2) = (m, (1 − m)/2) : 1/2 ≤ m ≤ 3/5}, where p1 = max class mass mod 3, p2 = max point
mass; m = 3/5 is the uniform measure (γ3 = 9/5 of METHOD §2 step 1), m = 1/2 is (ii).

Proof. Nested/absent: S contains two full classes mod 3 (6 points, or more); put 1/6 on six of
them, three in each of two classes mod 3. Disjoint: S = (one full class B3 mod 3, 3 points) ∪
(a class B2 mod 3 minus the point A2, 2 points). Mass 1/2 on B3 spread 1/6 each and 1/2 on B2
spread 1/4 each gives (1/2, 1/4); since (1/2,1/6) is pointwise better, (ii) holds in all cases.
For (iii): any µ0 on S has p1 ≥ max(µ0(B3), µ0(B2)) ≥ 1/2 and p2 ≥ µ0(B2)/2 ≥ (1 − p1)/2.  ∎

**Use in Theorem 2.6.** DLLY Thm 2.6 hypothesises "each residue class modulo q^e has probability
at most γq/q^e" and sets P(Tq ≥ e) = γq/q^e. As recorded in METHOD §2 step 2, the proof uses only
(a) P(Tq ≥ e) ≥ the conditional probability of any class mod q^e, for 1 ≤ e ≤ aq, and (b) that
{Tq ≥ e} decreases in e (automatic for an integer variable). So with Lemma C1(ii) we may take T3
with P(T3 ≥ 1) = 1/2, P(T3 ≥ 2) = 1/4, T3 ≤ 2, i.e. D3 = 1 + T3 ∈ {1, 2, 3} with probabilities
(1/2, 1/4, 1/4), in place of (2/5, 2/5, 1/5) from γ3 = 9/5. The 3-coordinate is the first
coordinate, so there are no preceding coordinates to condition on. The rest of the chain
(METHOD §2 steps 1, 3–7) is unchanged. Lemma C1(iii) shows nothing better is available from
the starting measure alone, uniformly over coverings with v3 ≤ 2.

## Remark C2 (removing the pure 5-class when v5(Q) ≤ 1 gains nothing)

With v5 ≤ 1 one could also delete the single class mod 5 and extend the 5-coordinate by ν
uniform on the 4 remaining residues. Stage 5 then has α ≤ (D3 − 1)/4 and the next stages see
γ5 = 5c/4. With δ' defined by 5δ' = 1 + 4δ one has 1/(1 − δ') = 5c/4 and
c((D − 1)/4 − δ)_+ = c'(D/5 − δ')_+ identically in D, so this is exactly the ordinary stage 5
(α ≤ D3/5) with δ' ∈ [1/5, 1/2] (δ ∈ [0, 3/8]); the ordinary stage additionally allows δ' < 1/5.
This agrees with the pass-3 finding (`../core/SUMMARY.md`) that distortion at 5 is already
optimal on disjoint fibres. Not used.

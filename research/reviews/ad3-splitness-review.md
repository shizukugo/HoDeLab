# AD.3 · Blind review of `research/notes/splitness-note.md` (draft of 2026-12-19)

**HEURISTIC — provenance.** Reviewer: subagent `BlindSplitness` (agent type `reviewer`), run 2026-12-19. It was given only an isolated copy of the draft note and the five cited sources (`/tmp/ad3-review/`: van Geemen CIME PDF, Markman M and M2 HTML, Silaev Zenodo 25101941 PDF, Candelori SIGMA 2018 PDF), and was told not to open the repository. The report below is verbatim. The author's responses and changes are recorded in [304c](../checkpoints/304c-ad3-review.md) and in §8 of the revised note.

---

# Referee report: "Splitness of Weil sixfolds over Q(√−7) and Q(√−2) from Galois covers of P¹" (draft of 2026-12-19)

I found no mathematical error in the core results: Lemmas 1, 2, A, B, D, Corollary C and the F₂₁ Proposition. What needs fixing is mostly labelling, scope and wording. Specifically: §4.2 is marked PROVED but rests on work the reader cannot see; §5 leaves out a real scope limit; and §4.3, §7.4 and the status-label paragraph each state something false or premature.

## Verdict table

| # | Item | Verdict |
|---|---|---|
| 1 | §1.1 conventions and attributions | CORRECT WITH MINOR GAPS |
| 2 | §1.2 Chevalley–Weil, W, B, δ, independence of v | CORRECT WITH MINOR GAPS |
| 3 | Lemma 1 | CORRECT |
| 4 | Lemma 2 | CORRECT |
| 5 | Lemma A | CORRECT (notation nits) |
| 6 | Lemma B | CORRECT |
| 7 | Corollary C | CORRECT WITH MINOR GAPS |
| 8 | Lemma D | CORRECT |
| 9 | §4.1 cyclic covers | CORRECT WITH MINOR GAPS (numbers NOT CHECKABLE) |
| 10 | §4.2 | GAP (needs fix) |
| 11 | §4.3 F₂₁ Proposition | CORRECT WITH MINOR GAPS (one sentence wrong) |
| 12 | §4.4 scope, Frobenius and Möbius formulas | CORRECT (counts NOT CHECKABLE) |
| 13 | §4.4 Schur-index exclusions | CORRECT (numbers NOT CHECKABLE) |
| 14 | §6 validation | CORRECT WITH MINOR GAPS |
| 15 | §5, §7 and overclaims | GAP (needs fix) |
| 16 | Length and readability | CORRECT WITH MINOR GAPS |

## Per item

**1. §1.1 conventions.** What the sources say:
- **[vG 4.9]:** "A polarized abelian variety of Weil-type is a triple (X, K, E) … with (√−d)\*E = dE." This is equivalent to the note's E(ax,y)=E(x,āy): put y ↦ (√−d)⁻¹y.
- **[vG 5.2(2)]:** "H(x,y) := E(x,(√−d)\*y) + √−d E(x,y) is a non-degenerate Hermitian form." This matches the note.
- **[vG 5.2(3)]:** "det Ψ ∈ Q\*/Nm(K\*) does not depend on the choice of the K-basis, nor the lattice … isogeny invariant."
- **[vG 5.2(4)]:** "The signature … is (n,n)."
- **[M2, Thm 1.5.1]:** "The Hodge-Weil classes of polarized abelian sixfolds of Weil type with complex multiplication by K and with discriminant −1 are algebraic."
- **[M, §1]:** "(A,η,h) is said to be of split Weil type, if H has an isotropic subspace of half the dimension."
- **[M, Thm 1.2]:** "[M2, Theorem 1.5.1] … abelian sixfolds of split Weil type … are algebraic."
- **[S, §1]:** "(A,K,H) is called split if det_K H ≡ (−1)^m."
- **[S, §2]:** "Markman's theorem [10] applies as soon as one compatible polarization is split."

I also checked:
- E = Tr(μH).
- The norm-Euclidean bounds.
- The list of primes that are and are not norms. All correct.

Gaps:
- (a) The Definition paragraph equates "discriminant −1" with Markman's "isotropic half-dimensional subspace" without a source. The source is [M, §11.5 Step 1]: "is the coset of (−1)^n if and only if the component parametrizes … split Weil type [DM, Cor. 4.2]". *Fix:* cite it.
- (b) [S, §2] uses H_S(x,y)=E(ιx,y)+√−δE(x,y), which equals −H̄_vG. The determinant is the same in even K-rank. *Fix:* add a half-sentence saying so.

**2. §1.2 Chevalley–Weil and the construction of B.**
- With no orbifold points, [Ca, Thm 3.1] (consistent with its Props 3.4 and 3.6) reads d = dim ρ·(g_Y−1) + Σ_j Σ_k N_k(ρ;γ_{R_j})(1 − k/e_j). The note writes k/e_i. Substituting k ↦ e−k shows the note's formula is [Ca] applied to ρ̄ (or to γ⁻¹). The parenthetical about conventions covers this, so the conditions m^{1,0}(ρ)=m^{1,0}(ρ̄)=3 are unaffected. *Fix:* say explicitly "[Ca] gives weight 1−k/e_j; replacing ρ by ρ̄ gives the form above."
- I checked that m is the sum of the two holomorphic multiplicities. It is correct.
- The construction is sound: U ≅ ρ_K^m, ι_v injective, B^d ~ χ-part, and signature (3,3) by [vG 5.2(4)].
- Gap: the Hodge structure on W is never defined. *Fix:* define it via W_C = Hom_G(ρ_K⊗C, U^{−1,0}) ⊕ Hom_G(ρ_K⊗C, U^{0,−1}), or define H₁(B) := ι_v(W).
- "Replacing χ by χ̄ conjugates H" is imprecise: H becomes −H̄. The determinant is unchanged because the rank is 6.
- "Different braid orbits are different connected families" is imprecise. *Fix:* "braid orbits modulo simultaneous conjugation (and automorphisms of G fixing {χ, χ̄})".

**3. Lemma 1.** Every step checks out:
- E(f_i, ωf_i) = h_i·Tr(μω) = h_i·μ(ω−ω̄).
- r = 1 for ω = √−2 and ½ for ω = (1+√−7)/2.
- The basis change f = g·b gives det_Z E(b) = N(det g)⁻²∏(h_i r)² and det_K H(b) = N(det g)⁻¹∏h_i.
- So |det_K H| = r^{−k}√|det_Z E| holds as an exact equality. In particular √|det_Z E| is rational.
- The sign is (−1)^q by Sylvester.
- r^{−k} is a norm when k is even, when r = 1, or when D = 7 (since 2 = N(ω)).
- Nit: r depends on the choice of ω. *Fix:* add "ω as in §1.1" to the statement.

**4. Lemma 2.** The orthogonal splitting, the unimodularity step (y = cλ) and primitivity are all correct.

**5. Lemma A.**
- These all check: q^!q_* = |N|, q^!q_* = Σ_{n∈N} n, image = H₁^N, e_χ ↦ e_{χ'}, T ↦ T', E(q^!x, q^!y) = |N|E'(x,y), and det changes by |N|⁶.
- Part (ii) is correct.
- *Fix:* define e′ and E′, and rename N = ker χ, which clashes with the norm N.

**6. Lemma B.**
- The Hermitian identity E(Tx,Ty) = D·E(x,y) holds.
- The Schur-lemma factorisation H_U = h_ρ⊗h_W is correct, as is ρ(a_S) being the h_ρ-orthogonal projection.
- h_ρ(v,v) lies in Q_{>0}, so δ does not depend on v.
- Citation nit: [vG 5.2(2)] is stated for Weil-type varieties, and (U, E, T) is not one. The one-line computation given is enough on its own.

**7. Corollary C.** These steps are correct:
- the self-adjointness of e and a_S;
- |G||S|P ∈ Z[G];
- 2b_g ∈ Z, so |G|T ∈ Z[G];
- c_K|G|·Λ′ ⊂ Λ_V ⊂ Λ′;
- det_{Λ_V} = [Λ′:Λ_V]²·det_{Λ′};
- Lemma 1 applies to a Q-valued form.

Gaps:
- (a) "(p,q) = (3,3)" is asserted without reason. *Fix:* "H|_V = c·h_W with c > 0, and h_W has signature (3,3) by [vG 5.2(4)]."
- (b) Freeness of Λ′ needs class number 1. *Fix:* restrict the statement to K as in §1.1.
- (c) The hypothesis "Schur index 1" is redundant: the Schur index divides dim ρ^S = 1. The same holds in Lemma B.
- (d) "new in this note" is a priority claim the note cannot back up (§7 Q1 admits this). *Fix:* "not found in the cited sources".

**8. Lemma D.** Trivial and correct.

**9. §4.1 cyclic covers.**
- The argument works as stated:
  - O_K ⊂ Z[ζ_n] (ω = 1 + ζ+ζ²+ζ⁴ for n = 7; √−2 = ζ₈+ζ₈³);
  - the denominator of e_new is rad(n);
  - Lemma 2, then Lemma 1 with k = 6;
  - n = 28 is justified, since 2 and 7 are both norms.
- I recounted the exponent multisets by hand. All seven numbers match the note's: 18/6 (n=7), 113/65 (n=14), 52/16 (n=8), 6 (n=21), 18 (n=42). There are 54 for n = 28.
- "Agrees with [S, Thm A]" is true but not shown. My check: d_F = 3³·7⁵ for Q(ζ₂₁)⁺. Every n = 21 and n = 42 vector has exactly one exponent ≡ 0 mod 7, which contributes 3³ to Nm(P_a). So v₃ is even and the class is split. *Fix:* include this line.
- *Fix:* the label "PROVED" covers n = 21 and 42, which are COMPUTED. Relabel those cases.
- The values 7 and 448 are NOT CHECKABLE.

**10. §4.2.** The section is labelled PROVED but rests on I†I = 2 and J†J = 2, which come from "Phases Z–AA" and a "Phase Y manuscript" the reader cannot see. Lemma D also needs φ to be a K-linear isomorphism of Hodge structures between the two H₁'s. That is not stated for I or J; "on the relevant part" is undefined. In (c), "denominator dividing 2·rad(n)" and the O_K-action on the Prym lattice are asserted without proof.
- *Fix:* relabel as "CONDITIONAL on unpublished identities", state the exact hypotheses needed for Lemma D, and either prove (c) or drop it.

**11. §4.3 F₂₁ Proposition.** Every step holds:
- η = (−1+T)/2 satisfies η²+η+2 = 0;
- U^⊥ = H₁^{⟨a⟩};
- the discriminant groups of Λ and Λ^⊥ are isomorphic;
- E|_M = 7E′ and 7L^{⟨a⟩} ⊂ M;
- so the determinant is a power of 7;
- rank 18 and signature (9,9);
- det(h_ρ⊗h_W) = det(h_ρ)⁶·det(h_W)³.

Gaps:
- "Exactly two branch types give a Weil datum" is false. A third type, {7A,7A,7B,7B}, has m = 6 and m^{1,0} = 3 but generates only C₇. My hand count gives 12 Weil data, of which 5 are realizable, matching the table. *Fix:* "exactly two are realizable".
- Optional simplification: U = (1 − a_{⟨a⟩})H₁, so Lemma 2 with c = 7 gives the 7-power result directly, with no transfer needed.

**12. §4.4 scope.**
- The reduction is correct. Lemma A gives |Ḡ| ≤ |G| and a faithful χ′ with the same values. Values in Q(ζ_exp G) force 7 | exp(G) (resp. 8 | exp(G)). Faithfulness bounds r ≤ 2d + 6.
- The Frobenius formula is correct.
- I re-derived N(H) = |H|⁻¹ Σ ψ(1)^{2−r} ∏ Σ_{h∈H∩C_j} ψ(h) from the central-character formula; it is correct. Hall's Möbius inversion over subgroups is correct.
- The group counts 203 and 3 727 agree with the order-by-order SmallGroups counts I summed. [INFERENCE: those counts are from memory; GAP was not run.]
- Nit: "20 random tries never succeed on a datum of count 0" is a vacuous check.
- *Fix:* state that every non-excluded character had an S with dim ρ^S = 1 (COMPUTED).

**13. §4.4 exclusions (Schur index 2).** The certificate is valid:
- If the index were 1, the corner would be M₂(K) and * would be the h_ρ-adjoint.
- A rank-one projection would give a rational zero of Q(x,y,z) − w², which is impossible if Q − w² is anisotropic over Q_p.
- I checked both anisotropy claims:
  - (28/9)Σx² − w² is equivalent to x²+y²+z²+w² over Q₂, since −7 is a 2-adic square;
  - 2x²+3y²+3z²−w² by the mod-3 descent given in the note.
- Both quadratic-form discriminants match the corresponding index-1 forms (7, resp. 2).
- The wedderga datum decomposes as claimed:
  - Gal(Q(ζ₂₄)/K) = {1, 11, 17, 19};
  - the fixed field of 17 is Q(ζ₈) = K(i), giving (−1,1)_K;
  - the fixed field of 11 is K(√3) with g₂² = −1, giving (3,−1)_K.
  - (3,−1)_Q is ramified at {2,3}. Over K = Q(√−2) the ramification at 2 dies (local degree 2), while 3 splits into two places that stay ramified. So index 2.
- *Fix:* cite the divisibility "Schur index divides ⟨χ, Ind_S^G 1⟩" (e.g. Isaacs, Cor. 10.2).

**14. §6 validation.**
- The results agree with [S, Thm B(2), Table 1] up to norms:
  - for n = 18, det ≡ −2, as in [S];
  - all 12 Table-1 values have v₂ odd, and the note's {18, 24, 32, 72, 96, 288} all have v₂ odd;
  - the self-test value −18432 = −2¹¹·3² ≡ −2.
- Gap: the positive control covers only D = 3, G cyclic, S = 1, and the inert prime 2. It does not exercise S ≠ 1, nonabelian deck matrices, or the deciding primes 3, 5, 13 (√−7) and 5, 7, 13 (√−2). *Fix:* narrow the sentence "the split verdicts … are not an artefact" to what was tested, or add such a control.
- §4.1 and §6 point to each other for the computation method. *Fix:* describe it once.

**15. §5, §7 and overclaims.**

Missing from §5:
- (a) Weil structures where K is not Q(χ) acting through the centre of Q[G]: Q(χ) ⊋ K outside the cyclic case, or K inside End_G(U).
- (b) Weil sixfolds built from sums of several isotypic parts.
- (c) Characters with Schur index 1 but no S with dim ρ^S = 1, if any occurred.

Overclaims:
- The status-label paragraph says "checked … by one blind review (§8)", but §8 is empty.
- The §4.4 title "All groups of order at most 168" ignores the 3 exclusions and the one-component-per-branch-datum limit. The bold "all split" needs the same qualifier.
- §4.1 and §4.2 are labelled PROVED (see items 9 and 10).
- §7 Q4: Corollary C also needs an S with dim ρ^S = 1, so "the order must have an inert prime factor" does not follow.
- §7 Q2: "gluing argument at 3 like §4.3" — §4.3 is an argument at 7.

Accurate as written:
- "This note proves no new case of the Hodge conjecture" (it depends on [M2], which is unrefereed).
- "All components" in §4.3 and Corollary C.

**16. Length and readability.** The length (~10 pages) is fine.

Undefined for an outside reader:
- Phases Z–AD, AD.3, Phase Y, "pair construction", tetragonal/bigonal maps;
- "survivor filter", wedderga and its output format;
- e′, E′, rad;
- the scripts in §9, which are not public.

Symbol clashes:
- N: norm, ker χ, number of branch points, N(H), N_k;
- μ: 1/(2√−D), Möbius function, μ₇ = ⟨a⟩;
- r: number of branch points, Lemma 1 constant;
- q: signature, quotient map;
- k: rank, CW index;
- c: three different constants.

*Fix:* add a short notation table and rename the clashes.

## Citations that do not support the sentence citing them
1. **[Ca, Thm 3.1]** (§1.2): the source has weight 1 − k/e_j, not k/e_i. The note's formula is the ρ̄ version.
2. **[vG 5.2(2)]** (Lemma B proof): the lemma covers Weil-type varieties; (U, E, T) is not one. Only the computation transfers.
3. **[M2, Thm 1.5.1] / [S, §1]** (Definition): neither states that "discriminant −1" is equivalent to Markman's "isotropic" definition of split. That equivalence is in [M, §11.5] via [DM, Cor. 4.2].
4. **[vG 4.9]** (§1.1): states (√−d)\*E = dE, which is equivalent to, but not the same wording as, E(ax,y)=E(x,āy).

The DOI given for [M] checks out: Crossref lists it as ICM 2026 Proceedings, Vol. 3, pp. 586–602.

## Overall verdict
**overall_correctness: correct.** No proved statement is false. The required fixes are the §4.2 status, the §5 scope list, the false sentences in §4.3 and §7.4, and the premature review claim. **confidence: 0.8.**

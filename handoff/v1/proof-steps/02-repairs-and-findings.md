# 02 · Repairs and findings (English)

*HoDeLab handoff v1, 2026-12-20.* Everything in this file is **our own work**: findings, written repairs, computations. It concerns the refereed paper of Schoen (1988) and the **unrefereed** preprints of A. Silaev (Zenodo 25101941) and B. Severn (hexagon:2610.00246v3 "G32"; hexagon:2610.00387v2 "G34"). The theorems of those preprints are their authors' claims. Section numbers refer to the audited versions. Each repair below carries its blind-review verdict. The texts are reproduced from the project's notes; each note's own errata sections are kept, appended and marked.

## Contents
1. Schoen (1988), Lemma 2.8 for composite m: finding and repair
2. Severn G32: repairs R-4.2, R-5.1 and write-up fixes F-4.6, F-6.2
3. Severn G34: repairs R-G34-4.3, R-G34-10, and the outstanding minor items
4. Silaev: repairs R1, R2, R3
5. The O1 braid: an explicit tuple-fixing braid moving I (Severn G34)
6. Index of exact computations

---

## 1. Schoen (1988), Lemma 2.8 for composite m

**Finding (blind-reviewed twice: AH, confidence 0.95; AJ, 0.85).**
- *The printed argument.* Schoen's Lemma 2.8 reduces nonvanishing of his cycle classes to (∗): no primitive character of Z/m occurs in H*(F_i, C). The printed proof (Sublemma 2.9 and the display on journal p. 19) picks a prime p | m with the Z/p-quotient ramified over b_{2i−1}. It ends with H·(F_i)^{Z/m} ≃ H·(E_i) ≃ H·(F̄_i) ≃ H·(F_i)^{Z/(m/p)}, which excludes only characters of order dividing p. The printed proof is therefore complete only for prime m. When every exponent is m/2 and 4 | m, no admissible prime exists at all.
- *Scope.* Composite m is in the paper's stated scope (p. 5) and is not treated elsewhere: not in §1, the remarks, §3, or the 1998 Addendum.
- *An explicit example.* One reviewer exhibited an explicit Z/6 example in which the display holds while a primitive character is present. This was computed in reviewer scratch and is not committed.
- *Schoen's own results.* Theorem 3.2 and the Addendum use m = 3 with étale covers, so they are unaffected.

**Repair (Proposition III.1 of the paper).** (∗) holds for every m, every i ≤ r and every primitive χ. The argument is Severn's G32 Lemma 4.3 = G34 Lemma 4.4: finite pushforward, j_! of a rank-one local system with nontrivial monodromy on E_i, fibrewise vanishing, proper base change. The proof is written out in Part III §III.1 of the paper and in §§2–3 below. The r = 0 (unramified) case does not use Lemma 2.8 (Schoen p. 13).

---

## 2. Severn G32: repairs (verbatim from the project note, including its appended errata and addendum)

Verdicts:
- R-4.2: VALID, closes the gap, no new gap (AH blind review).
- R-5.1(a) and R-5.1(b): VALID, close their gaps, no new gap (AH blind review).
- F-4.6, F-6.2: write-up fixes from the AH second blind review.

### AH-0 · Repairs for Severn G32 (hexagon:2610.00246v3), Lemma 4.2 and Lemma 5.1


**Status: proposed repairs. Not reviewed yet; do not cite them as established.** Notation follows Severn's preprint: K = Q(√−3); G = G₃₂ with its representation ρ; Hur and Hur° are the Hurwitz space and its component through C₀; A_ρ(C) is the Weil-type factor; D_ρ(C) = Hom_G(ρ, H⁰(C, K_C)) and D_ρ̄(C) = Hom_G(ρ̄, H⁰(C, K_C)); μ_C is the multiplication map of §5.1; H₃ is the period domain of SU(3,3).

---

#### R-4.2 · Lemma 4.2 for every admissible supplier

##### The defect
The proof of Lemma 4.2 invokes Schoen's Theorem 2.0 and Corollary 3.1 [Schoen 1988]. It then says that one step of Schoen's proof needs replacing only "when every exponent is m/2 and 4 | m", and applies the replacement (Lemma 4.3) only to rows 13–15 of Table 1.

In Schoen's proof, nonvanishing of the classes of his cycles is reduced (his Lemma 2.8) to the statement:

> (∗) no primitive character of Z/m occurs in H*(F_i, C), for 1 ≤ i ≤ r.

His Sublemma 2.9 picks a prime p | m such that the Z/p-quotient cover is ramified over b_{2i−1}. With F̄_i the quotient of F_i by the index-p subgroup, it shows κ*: H*(E_i, C) ≅ H*(F̄_i, C), and concludes

  H*(F_i, C)^{Z/m} ≃ H*(E_i, C) ≃ H*(F̄_i, C) ≃ H*(F_i, C)^{Z/(m/p)}  [Schoen 1988, p. 19],

"from which (2.8) follows". That display identifies the invariants of Z/m with the invariants of the subgroup Z/(m/p) of order m/p. It therefore shows that no nontrivial character of order dividing p occurs. A primitive character of Z/m is trivial on the subgroup of order m/p only when m/p = 1, i.e. when m is prime. So for composite m with r ≥ 1, the display does not establish (∗) as printed. All 51 suppliers have m ∈ {3, 6, 12, 15}. Of them, 6 are unramified (r = 0) and 45 are ramified (r ≥ 1).

##### The repair
Replace the last two sentences of the proof of Lemma 4.2 ("When every exponent is m/2 and 4 | m, one step of Schoen's proof is replaced by Lemma 4.3.") and the paragraph introducing Lemma 4.3 with:

> For every admissible supplier with r ≥ 1, statement (∗) is supplied by Lemma 4.3 instead of Schoen's Sublemma 2.9. For r = 0 there are no blow-ups, Schoen's Lemma 2.8 is not used, and the nonvanishing is the first case of his Lemma 2.6 [Schoen 1988, §2]. With (∗) in hand, the rest of Schoen's proof of Theorem 2.0, and his Corollary 3.1, apply verbatim.

##### Why Lemma 4.3 applies to every ramified admissible supplier
Lemma 4.3 is stated "in the situation of Schoen's Theorem 2.0, for every i ≤ r and every primitive character χ of Z/m". Its proof uses only the following facts, each valid for every ramified admissible supplier, with no hypothesis that m is prime or that the exponents equal m/2:

1. **β_i is finite**, so H*(F_i, C)_χ = H*(E_i, (β_{i*}C)_χ|_{E_i}). This holds for any finite map.
2. **(β_{i*}C)_χ vanishes at points with nontrivial inertia.** The stalk of β_{i*}C is the permutation module on the fibre, and its χ-part vanishes at every point whose stabilizer contains nontrivial inertia, because a primitive χ is faithful. Over S_j the inertia is the subgroup of order m/gcd(α_j, m). This is nontrivial because α_j ≢ 0 (mod m), which holds for all exponents by definition (1 ≤ α_j ≤ m − 1). Non-coprime exponents gcd(α_j, m) = d_j > 1 are therefore covered.
3. **E_i is not a branch divisor of β_i.** By Schoen's Lemma 2.5 its multiplicity in the branch locus is α_{2i−1} + α_{2i} ≡ 0 (mod m). This is simplicity, true for every admissible supplier after reordering.
4. **The local system L.** On E_i minus the strict transforms S_{j,i}, (β_{i*}C)_χ is a rank-one local system L whose monodromy around S_{j,i} is χ(α_j). This is ≠ 1 because χ is faithful and α_j ≢ 0.
5. **Fibrewise geometry of E_i** (two disjoint sections from S_{2i−1,i} and S_{2i,i}; the other S_{j,i} meet E_i in whole fibres). This is Schoen's construction [Schoen 1988, §2] and does not depend on m.
6. **Proper base change and H*_c(C^×, L) = 0.** These hold for any rank-one local system L on C^× with nontrivial monodromy χ(α_{2i−1}) ≠ 1.

So (∗) holds for every i ≤ r and every ramified admissible supplier. Lemma 4.2 then holds for all 51 suppliers, for every C ∈ Hur, as stated. No statement of the paper changes; only the scope of the cited replacement does.

##### What this repair does not cover
It relies on the correctness of Lemma 4.3 itself, and on the r = 0 case of Schoen's Theorem 2.0 (his Lemma 2.6) as described in the paper. It does not decide whether Schoen 1988 handles composite m somewhere other than Sublemma 2.9.

---

#### R-5.1 · Lemma 5.1: the codifferential formula and the Zariski-open clause

##### The defects
- **(a) Unsupported citation.** The proof says: "The codifferential of the period map of J(C) along the Hurwitz family is multiplication H⁰(K_C) ⊗ H⁰(K_C) → H⁰(K_C^{⊗2}) followed by restriction to G-invariants [4, §§2–3]." The cited sections of [4] (Frediani–Ghigi–Penegini, arXiv:1402.0973) do not contain this statement.
- **(b) Openness.** "has rank 9 on a nonempty Zariski open subset of S" is deduced from lower semicontinuity of the rank. That only gives an analytic open set.

##### Repair of (a): proof of the first assertion of Lemma 5.1
Fix C ∈ S, a component of Hur, with branch set B = B_C, |B| = 13, ∞ ∉ B.

**Step 1 (tangent space).** First-order deformations of C as a G-cover of P¹ with 13 branch points, modulo PGL₂, are the first-order deformations of (P¹, B). So T_C(S/PGL₂) = H¹(P¹, T_{P¹}(−B)) = H¹(C, T_C)^G. By Serre duality T*_C(S/PGL₂) = H⁰(P¹, K_{P¹}^{⊗2}(B)) = H⁰(C, K_C^{⊗2})^G, of dimension h⁰(P¹, O(9)) = 10 (deg K_{P¹}^{⊗2}(B) = −4 + 13 = 9). [CITED: A. Mohajer, *On the Prym map of Galois coverings*, arXiv:2004.09678v1, §3, "the tangent space of R(G,g,r) … is H¹(C, T_C(−B)) ≅ H⁰(C, ω_C²(B)) … The isomorphism is the Serre duality", there for Galois covers of C with quotient C; here the quotient is P¹.]

**Step 2 (Torelli codifferential).** For the Torelli map j at C, T_{j(C)}A_g ≅ S²H⁰(C, K_C)^∨, and the transpose of dj_C is the multiplication map m: S²H⁰(C, K_C) → H⁰(C, K_C^{⊗2}) = T*_C M_g. [CITED: Ghigi, "On some differential-geometric aspects of the Torelli map", arXiv:1809.06315v1, §2, p. 3: "The transpose of the map dj_x is the multiplication map S²H⁰(C, K_C) → H⁰(C, 2K_C) ≅ T*_x M_g".] Restricting to the Hurwitz family, m is G-equivariant, so the codifferential of the period map of J(C) along S is m restricted to (S²H⁰(K_C))^G followed by the G-invariant projection onto H⁰(K_C^{⊗2})^G = T*_C(S/PGL₂). [CITED: P. Frediani, *Abelian covers and the second fundamental form*, arXiv:2105.07947v2, §2: "multiplication map m: S²V → H⁰(C̃, K^{⊗2}), which is the dual of the differential of the Torelli map … is G̃-equivariant, hence m maps (S²V)^{G̃} to H⁰(C̃, K^{⊗2})^{G̃}".]

**Step 3 (the ρ-factor).** Write H⁰(C, K_C) = ⊕_τ τ ⊗ Hom_G(τ, H⁰(K_C)). By Lemma 3.3, H¹(A_ρ(C), C) = M_ρ ⊕ M_ρ̄ with M_ρ = Hom_G(ρ, H¹(C, C)), flat over S. Its Hodge filtration has H^{1,0}(A_ρ) ∩ M_ρ = D_ρ(C) (dimension 3) and H^{1,0}(A_ρ) ∩ M_ρ̄ = D_ρ̄(C) (dimension 3).

The period point in H₃ is the 3-dimensional subspace D_ρ(C) ⊂ M_ρ (dim M_ρ = 6), so T H₃ = Hom(D_ρ, M_ρ/D_ρ) = Hom(D_ρ, M_ρ^{0,1}). The polarization E pairs M_ρ with M_ρ̄ and H^{1,0} with H^{0,1}, which identifies M_ρ^{0,1} with D_ρ̄^∨. Hence T H₃ = D_ρ^∨ ⊗ D_ρ̄^∨ and T*H₃ = D_ρ ⊗ D_ρ̄, of dimension 9.

Griffiths: the derivative of the period map in direction ξ is cup product with the Kodaira–Spencer class κ(ξ) ∈ H¹(C, T_C)^G, which is G-equivariant. So the derivative of the period map of A_ρ is the (ρ-multiplicity-space) block of the derivative for J(C). Dually, the codifferential of the period map of A_ρ is the restriction of the codifferential of Step 2 to the summand

  (ρ ⊗ D_ρ) ⊗ (ρ̄ ⊗ D_ρ̄) ⊂ S²H⁰(K_C),

followed by projection to G-invariants. Since (ρ ⊗ ρ̄)^G is one-dimensional (ρ irreducible, ρ̄ ≅ ρ^∨), this equals μ_C up to a nonzero constant from the choice of invariant line and the Serre-duality normalisation.

**Step 4 (submersion).** If rk μ_{C₁} = 9 = dim H₃, the derivative of the period map Hur°/PGL₂ → H₃ (dimension 10 → 9) is surjective at C₁, so the period map is a submersion there.

##### Repair of (b): the Zariski-open clause
1. **The bundles.** Let S_∞ ⊂ S be the Zariski-open subset where ∞ ∉ B. Let S′_∞ → S_∞ be the space of covers together with a marked point in the fibre over ∞. It is finite étale over S_∞ (points: tuples in the Nielsen class, not taken modulo conjugation). Marking a point kills the automorphisms commuting with G, so S′_∞ carries a universal smooth projective family f: 𝒞 → S′_∞ with G-action. Hence:
   - f_*ω_{𝒞/S′} and f_*ω^{⊗2}_{𝒞/S′} are algebraic vector bundles with G-action (base change; h⁰ is constant in a smooth family of curves);
   - their isotypic parts D_ρ = Hom_G(ρ, f_*ω) and D_ρ̄ are algebraic subbundles of rank 3 (rank constant by the Chevalley–Weil count, Prop. 3.1);
   - the multiplication f_*ω ⊗ f_*ω → f_*ω^{⊗2} and the averaging projector onto G-invariants are algebraic.
   So μ: D_ρ ⊗ D_ρ̄ → (f_*ω^{⊗2})^G is a morphism of algebraic vector bundles on S′_∞.
2. **The degeneracy locus.** Z′ = {rk μ < 9} ⊂ S′_∞ is the common zero locus of the 9 × 9 minors of μ in local algebraic trivializations. It is therefore Zariski closed. Its image Z_∞ ⊂ S_∞ is Zariski closed, because S′_∞ → S_∞ is finite.
3. **Gluing.** Replacing ∞ by any t ∈ P¹ gives Zariski-open sets S_t covering S. The sets Z_t = {C ∈ S_t : rk μ_C < 9} agree on overlaps, since rk μ_C depends only on C. So Z = {C ∈ S : rk μ_C < 9} is Zariski closed in S.
4. **Conclusion.** C₁ ∉ Z, so Z is a proper closed subset of the irreducible variety S. Its complement is a nonempty, dense, Zariski-open set on which μ, and by part (a) the period map, has rank 9.

##### What this repair does not cover
- The existence of the pointed Hurwitz space with a universal family is standard (Fried–Völklein; Romagny–Wewers) but **UNVERIFIED** in this run (no source fetched).
- Griffiths' description of the derivative of the period map is standard. No source stating it was fetched in this run, so it is **UNVERIFIED** as a citation. Ghigi's statement in Step 2 is the dual form for J(C).
- Neither repair touches Prop. 5.9 or Cor. 5.11 (the exact rank-9 certificate).

#### Sources fetched for these repairs (2026-12-20)
- A. Ghigi, *On some differential-geometric aspects of the Torelli map*, arXiv:1809.06315v1, https://arxiv.org/pdf/1809.06315 (p. 3 read).
- P. Frediani, *Abelian covers and the second fundamental form*, arXiv:2105.07947v2, https://arxiv.org/html/2105.07947v2 (§2 read).
- A. Mohajer, *On the Prym map of Galois coverings*, arXiv:2004.09678v1, https://arxiv.org/html/2004.09678v1 (§3, Prop. 3.4 and the tangent-space sentence read).
- C. Schoen, Compositio Math. 65 (1988) 3–32, numdam PDF (sha256 `3794a85d…dc73`; journal pp. 11–12 and 18–19 read in OCR; the p. 19 display was read from a page render).

---

#### Errata appended after the AH blind review (2026-12-20)
Source: [ah0-g32-repairs-schoen-blind.md] (source repository: `research/reviews/ah0-g32-repairs-schoen-blind.md`), which judged R-4.2, R-5.1(a) and R-5.1(b) VALID, each closing its gap with no new gap. The text above is left unchanged; these corrections apply to it.
1. **R-5.1(a), citation location.** The quoted Frediani sentence is in §1 (p. 3) and §4 (p. 11) of arXiv:2105.07947v2, not in "§2".
2. **R-5.1(a), unstated premise.** Step 3 uses ρ ≇ ρ̄, so that the ρ- and ρ̄-blocks are distinct summands. This holds because a reflection in R₁ has character value 3 + ω, which is not real; the reviewer confirmed it in GAP. The step should say so.
3. **R-4.2, fact 2, wording.** "Over S_j the inertia is the subgroup of order m/gcd(α_j, m)" is exact only at points of S_j that lie on no other branch divisor. Elsewhere the inertia contains this subgroup, so it is still nontrivial and the argument is unaffected.
4. **R-5.1(b), citation now available.** The existence of the pointed Hurwitz space with a universal family, marked UNVERIFIED above, is CITED by the reviewer to Kanev, arXiv:2205.06020 (Thm 3.20 / 5.5), and Romagny–Wewers (Cor. 2.2). Fetched by the reviewer, 2026-12-20.

---

#### Addendum AI-2 (2026-12-20): the two remaining G32 presentation fixes
These come from the second blind review, [ah0-g32-second-blind.md] (source repository: `research/reviews/ah0-g32-second-blind.md`). They are recorded here as write-up corrections to Severn's G32 text (hexagon:2610.00246v3). Neither changes a statement of the paper. Both are orchestrator write-ups of reviewer findings and have not been reviewed again.

**F-4.6. Prop. 4.6, passage to complex invariants.**
- *What the text says:* "here Ω = C and k = Q, and by his Lemma 3.1 the invariants of the complexification are the complexification of the rational invariants."
- *The problem:* Milne's Lemma 3.1 (author's version of Duke 96 (1999), p. 14) reads "(V^G) ⊗_k k^al = (V ⊗_k k^al)^{G_{k^al}}". It is stated for the algebraic closure k^al = Q̄, not for C.
- *Fix:* cite Milne's Remark 1.6 alongside Lemma 3.1. For a coefficient extension k′ ⊇ k, S′(A) ≅ S(A)_{k′}, so Theorem 3.2 applies with coefficients k′ = C. Alternatively, pass from Q̄ to C in one line: the invariants of an algebraic group over Q̄ on a finite-dimensional representation are cut out by linear equations over Q̄, so taking invariants commutes with the field extension Q̄ ⊂ C.
- *Effect:* Γ is a C-linear combination of products of divisor classes, exactly as Prop. 4.6 uses. (Milne 1999 author's version was fetched by the reviewer on 2026-12-20: http://jmilne.org/math/articles/1999aP.pdf.)

**F-6.2. Lemma 6.2, conjugation typo in the proof.**
- *What the text says:* the proof displays a quantity labelled "S(b,a)" and states "S(a,b) + S(b,a) = 0".
- *The problem:* by the lemma's own definition, S(b,a) = Σ_i h_W(Q_i^{-1}F′_i + a′_i, c_i), but the display has h_W(c_i, Q_i^{-1}F′_i + a′_i), which is its complex conjugate. The literal identity is false: S(z₁, z₁) = h₀[1,1]/δ = (2/3)/√−3 ≠ 0, computed in the reviewer's scratch, not committed.
- *Fix:* replace the label "S(b,a)" by its complex conjugate in the display and the telescoping lines, so the identity reads S(a,b) + \overline{S(b,a)} = 0, i.e. S is skew-Hermitian. That is what the telescoping argument proves.
- *Effect:* the lemma's statement and formula are unaffected; the reviewer tested them independently on small covers.


---

## 3. Severn G34: repairs (verbatim from the project note, with appended errata)

Verdicts (AJ blind review, confidence 0.88):
- R-G34-4.3: VALID, closes the gap, no new gap.
- R-G34-10: VALID, closes the gap, no new gap.

### AJ-1 · Repairs for Severn G34 (hexagon:2610.00387v2 = v1.5): Lemma 4.3 scope and the §10 Poincaré-duality line

**Status: proposed repairs. Not reviewed yet; do not cite them as established.** Notation follows the preprint: K = Q(√−3) (§10 works for any imaginary quadratic K); G = G₃₄; a supplier is (H′, χ), with χ of order m, giving the cyclic cover C′ = C/ker χ → C/H′ with s branch points and exponents α_j; ι and ῑ are the two embeddings of K in C.

---

#### R-G34-4.3 · Lemma 4.3 (Schoen) for every admissible supplier

##### The defect
The proof of Lemma 4.3 quotes Schoen's Theorem 2.0 and Corollary 3.1 [Schoen 1988, §2] and ends:

> "When every exponent is m/2 and 4 | m, one step of Schoen's proof is replaced by Lemma 4.4 below."

The paragraph before Lemma 4.4 then describes Schoen's nonvanishing step (his Lemma 2.8) as proved by "choosing a prime p | m such that the Z/p-quotient of C′ → X is ramified over b_{2i−1}" (Sublemma 2.9), "When every exponent equals m/2 and 4 | m, no such prime exists."

Schoen's Lemma 2.8 needs

> (∗) no primitive character of Z/m occurs in H*(F_i, C), for 1 ≤ i ≤ r.

His printed proof (Sublemma 2.9 and the display after it, p. 19) gives

  H*(F_i, C)^{Z/m} ≃ H*(E_i, C) ≃ H*(F̄_i, C) ≃ H*(F_i, C)^{Z/(m/p)},

with F̄_i the quotient by the subgroup of order m/p. This identifies the Z/m-invariants with the invariants of the subgroup of order m/p, so it shows only that no nontrivial character of order dividing p occurs. A primitive character of Z/m is trivial on that subgroup only if m/p = 1. **So the printed argument proves (∗) only for prime m.**

In G₃₄ every local monodromy is an involution, so every branch exponent of every supplier is m/2 and m is even. Ramified admissible suppliers with composite m and 4 ∤ m occur, for example m = 6 with exponent 3. For these the text relies on Sublemma 2.9 with p = 2, which does not give (∗) for the primitive characters of order 6.

##### The repair
In the proof of Lemma 4.3, replace the last sentence by:

> For every admissible supplier with s > 0, i.e. r ≥ 1, statement (∗) for every i ≤ r is supplied by Lemma 4.4, in place of Schoen's Sublemma 2.9; the rest of Schoen's proof of Theorem 2.0, and his Corollary 3.1, apply verbatim. For s = 0 (r = 0) there are no blow-ups, Schoen's Lemma 2.8 is not used, and nonvanishing is the unramified case treated directly in his §2.

In the paragraph before Lemma 4.4, replace "and 4 | m occurs … For such covers one step of Schoen's proof needs a replacement" by:

> Schoen's printed proof of his Lemma 2.8 (Sublemma 2.9) excludes only characters of order p and is complete only for prime m; for every ramified supplier we use the following replacement.

Lemma 4.4 itself needs no change except its title. It is already stated "for every i ≤ r and every primitive character χ of Z/m", and its last clause ("in particular they hold when every exponent is m/2 and 4 | m") becomes a special case.

##### Why Lemma 4.4 applies to every ramified admissible supplier
Its proof uses only the following facts. Each holds for every ramified admissible supplier, for every m.
1. **β_i is finite.** So H*(F_i, C)_χ = H*(E_i, (β_{i*}C)_χ|_{E_i}).
2. **Inertia kills the χ-part.** The stalk of β_{i*}C is the permutation module on the fibre. Its χ-part vanishes wherever the stabilizer contains nontrivial inertia, because a primitive χ is faithful. Along S_j the inertia has order m/gcd(α_j, m) ≥ 2 at points of S_j on no other branch divisor, and contains that subgroup elsewhere; it is nontrivial since α_j ≢ 0 (mod m). In G₃₄, α_j = m/2, so the inertia has order 2.
3. **E_i is not a branch divisor.** By Schoen's Lemma 2.5 its multiplicity is α_{2i−1} + α_{2i} ≡ 0 (mod m). This is simplicity, which holds for admissible suppliers after reordering.
4. **The local system L.** On E_i minus the strict transforms S_{j,i}, (β_{i*}C)_χ is a rank-one local system L whose monodromy around S_{j,i} is χ(α_j) ≠ 1. In G₃₄, χ(m/2) = −1.
5. **Geometry of E_i.** E_i is a P¹-bundle over K_{i−1}. S_{2i−1,i} and S_{2i,i} meet E_i in two disjoint sections; every other S_{j,i} meets E_i in a union of whole fibres [Schoen 1988, §2]. This is independent of m.
6. **Vanishing.** Proper base change together with H*_c(C^×, L′) = 0 for a rank-one L′ with nontrivial monodromy gives Rp_*(j_!L) = 0, hence (∗).

##### Consequences
Lemma 4.3 holds for every admissible supplier and every C ∈ Hur, as stated. Corollary 4.7, both routes to condition (L) (Theorem 5.1 and the explicit identity of Remark 9.2), and Theorem A are unaffected in statement. In the 84-row identity every ramified row has all exponents equal to m/2, so the repaired Lemma 4.3 covers every row.

---

#### R-G34-10 · Proposition 10.2: the Poincaré-duality line

##### The defect
The proof of Proposition 10.2 ("The pairings on Y_j") says:

> "So w_j ∪ w_j, on which a acts by ι(a)⁴, vanishes (take a with ι(a)² ∉ R), and by Poincaré duality ε_j = ∫_{Y_j} w_j ∪ w̄_j ≠ 0."

Poincaré duality says the cup-product pairing on H²(Y_j, C), a 6-dimensional space, is nondegenerate. From w_j ∪ w_j = 0 alone it follows only that w_j pairs nontrivially with *some* class in H². To conclude ∫ w_j ∪ w̄_j ≠ 0, one also needs w_j to pair trivially with the rest of H² apart from the line of w̄_j. The text does not show this.

##### The repair
Insert, before "and by Poincaré duality":

> Decompose H¹(Y_j, C) = L_ι ⊕ L_ῑ into the eigenspaces where a ∈ O_K acts by ι(a) and ῑ(a); each is 2-dimensional (one line from E, one from Ē). Then H²(Y_j, C) = ∧²L_ι ⊕ (L_ι ⊗ L_ῑ) ⊕ ∧²L_ῑ, with eigenvalues ι(a)², ι(a)ῑ(a) = Nm(a) and ῑ(a)². The first summand is the line of w_j and the last that of w̄_j. The cup product is equivariant, and a acts on H⁴(Y_j) by deg a = Nm(a)² = ι(a)²ῑ(a)². Hence ∫ u ∪ v = 0 for eigenvectors u, v with eigenvalues λ, μ unless λμ = ι(a)²ῑ(a)² for all a ∈ O_K. For u = w_j this rules out:
> - v = w_j: ι(a)⁴ ≠ ι(a)²ῑ(a)² as soon as ι(a)² ≠ ῑ(a)², i.e. a² ∉ Q;
> - v in the 4-dimensional mixed part: ι(a)³ῑ(a) ≠ ι(a)²ῑ(a)² as soon as ι(a) ≠ ῑ(a), i.e. a ∉ Q.
>
> Taking a ∈ O_K with a² ∉ Q (for instance a = 1 + ω, a² = ω), w_j is orthogonal to every summand except the line of w̄_j. By Poincaré duality w_j ≠ 0 pairs nontrivially with some class, hence ε_j = ∫_{Y_j} w_j ∪ w̄_j ≠ 0.

The same orthogonality is what the next step ("The contraction") uses. There ∫_{Y_j} w_j ∪ y_j = ā_j ε_j for y_j = a_j w_j + ā_j w̄_j, since w_j ∪ w_j = 0. Likewise only the w_j ⊗ w̄_j-components contribute to pr_{A*}, which gives the stated formula for z.

##### Consequences
Proposition 10.2 and the proof of Theorem B are unchanged in statement. The repair uses only the O_K-action on E × Ē by endomorphisms (E has CM by O_K), equivariance of cup product, and Poincaré duality.

#### Sources
- C. Schoen, Compositio Math. 65 (1988) 3–32 (numdam PDF, sha256 `3794a85d…dc73`): Lemma 2.5 (p. 15), Lemma 2.8 and Sublemma 2.9 (pp. 18–19), the §2 construction.
- The G34 text quoted above is from the author's LaTeX source v1.5 (sha256 `fc15af16…75ec`).

#### Errata appended after the AJ blind review (2026-12-20)
Source: [aj1-g34-repairs-blind.md] (source repository: `research/reviews/aj1-g34-repairs-blind.md`). It judged R-G34-4.3 and R-G34-10 VALID; each closes its gap and neither introduces a new one (confidence 0.88). The text above is unchanged; the following editorial corrections apply to it.
1. **R-G34-4.3, scope of the defect.** The defect is wider than stated above. Every ramified supplier in G₃₄ has all exponents m/2 with m even, m ≥ 4, hence m composite. So *no* ramified supplier is covered by Schoen's printed proof, not only those with 4 ∤ m. For exponent m/2, a prime with the required ramification exists only when m ≡ 2 (mod 4), and even then the printed display excludes only characters of order 2. The repair is unchanged: Lemma 4.4 for every ramified supplier.
2. **R-G34-4.3, labels and wording.**
   - The label (∗) is defined in this note but not in the preprint, so the replacement text should state (∗) explicitly.
   - The preprint's sentence "When every exponent equals m/2 and 4 | m, no such prime exists" should be replaced by the diagnosis above (item 1).
   - The spliced replacement leaves a comma splice and a duplicated "which we now give".
   - A suitable new title for Lemma 4.4 is "Schoen's Lemma 2.8 for every m".
3. **R-G34-4.3, the m = 6 example.** That a supplier with m = 6 and exponent 3 occurs in G₃₄ rests on data outside the reviewer's packet. It does not affect the verdict, because the repaired Lemma 4.3 covers every admissible supplier.
4. **R-G34-10, wording.** The sentence "The same orthogonality is what the next step uses" overstates the dependence. The contraction step needs only w_j ∪ w_j = 0, ε_j ≠ 0 and ε_j real; the new orthogonality is used only to prove ε_j ≠ 0. The reviewer's exact Q(ω) model of H*(E × Ē) gives ε = −3 in its normalization.


### 3.x Outstanding minor items (repairs supplied by the reviewers; not separately re-reviewed)
- **G34 §3, Prop. 3.1, second formula.** It is convention-dependent: correct under the cited Frediani–Ghigi–Penegini convention, but with the opposite loop or action convention it counts the conjugate representation. Lemma 3.3 and Remark 3.4 are unaffected (AJ §§2–3 review).
- **G34 Lemma 3.5.** It assumes a global family of curves over the component. The Hurwitz space is only a coarse moduli space when Z(G) ≠ 1, and Z(G₃₄) has order 6. Local families over contractible neighbourhoods suffice for the parallel-transport argument.
- **G34 §3, dependence of the discriminant of A_σ(C) on the vector v.** It is independent of v when m_σ is even, by a Schur argument (m_σ = 8 here). It can fail for odd m_σ (exact check over G(3,3,3), reviewer scratch).
- **G34 §2 moduli citations.** The torsion-freeness of Γ(ℓ) and the universal abelian scheme are miscited to van Geemen §§5.5–5.11. The facts are standard.
- **G34 §8, common sign ε of the logarithms.** The plumbing argument fails as written for the curve [1,18]. The common sign is forced anyway, by Schmid's polarization of each N_j together with β_j ≤ 0 for all j, or by side-independence of the Dehn twist (AJ §8 second review).
- **G34 §8 wording.** F₀ lies in the compact dual, not in H_n.

---

## 4. Silaev: repairs R1, R2, R3 (verbatim as given to the AG second blind reviewer)

Verdicts (AG second blind review, confidence 0.85): R1 CLOSED, R2 CLOSED, R3 CLOSED; no new gaps. Cosmetic notes from the review:
- the multiple in R1 is ±(r!)^k M^6;
- '1/|G|' in R2 should be the order of the group acting effectively;
- the image line in R1 is exactly ⋀^6 V_J.

The repairs below were written by the person who prepared this packet. They are proposals,
not established facts. Your task includes deciding whether each one is correct, whether it
closes the defect it targets, and whether it introduces a new gap.
Notation: r = N - 2, J the Gamma_K-coset of Section 5, k = |J|, so r*k = 6
(T1: n = 18, N = 4, r = 2, J = {1, 7, 13}, k = 3; T2: n = 6, N = 8, r = 6, J = {1}, k = 1).
A is the new part of J(C); L = Q(zeta_n); F = L^+.

##### Repair R1 (targets the sentence "The addition map s : C^r -> J(C) sends (x)_{j in J} wedge^r V_j injectively to W")

Defect targeted: the tensor (x)_{j in J} wedge^r V_j lives in H^{rk}((C^r)^k) = H^6(C^6), not on
C^r; and push-forward along a map C^r -> J(C) into the g-dimensional J(C) shifts cohomological
degree by 2(g - r), so it does not land in H^6(A).

Repair. Fix c_0 in C. Choose an integer M >= 1 and an element e of Q[mu_n] (the idempotent
cutting out the primitive characters) with M*e integral, and let p = M*e : J(C) -> A (an
isogeny onto A when restricted to A). Define
    s_A : C^6 -> A,   (c_1, ..., c_6) |-> p( sum_i [c_i - c_0] ).
Since dim C^6 = dim A = 6, the Gysin map s_{A*} : H^6(C^6, C) -> H^6(A, C) preserves degree.
In homology, s_A = m o (p o AJ)^6 with m : A^6 -> A the addition map, and m_* sends a cross
product of 1-cycles to their Pontryagin product, which in H_6(A) = wedge^6 H_1(A) is the wedge
product. Hence for gamma_1, ..., gamma_6 in H_1(C):
    s_{A*}(gamma_1 x ... x gamma_6) = p_*gamma_1 wedge ... wedge p_*gamma_6.
The G_r-invariant element of wedge^r V_j inside V_j^{(x) r} is the alternating sum of
v_{sigma(1)} (x) ... (x) v_{sigma(r)} over a basis (v_i) of V_j (with Koszul signs); its image
under the Pontryagin product is r! * (v_1 wedge ... wedge v_r). Taking all j in J together,
V_J := (+)_{j in J} V_j (restricted to A) is a 6-dimensional subspace of H^1(A, C), and the
image of the line (x)_{j in J} wedge^r V_j is a nonzero multiple (a product of factorials and
a sign) of the wedge of a basis of V_J, transported by Poincare duality on C^6 and on A.
So the line maps ISOMORPHICALLY onto one of the two lines wedge^6 V_{J} or wedge^6 V_{-J}
(which one depends only on the duality conventions), and these two lines are exactly the two
summands of W (x) C. In particular the map is injective on the line, as claimed.

##### Repair R2 (targets Corollary 5.2's "if the class ... is algebraic, together with its Galois conjugates")

Defect targeted: a complex line that is not defined over Q cannot itself be "algebraic"; and if
one interprets the hypothesis as "some rational algebraic cycle whose projection to the Galois
orbit is nonzero", then pushing it to A can lose the W-component: e.g. for T1, |Gamma_K| = 3
and the three conjugate tuples u*(1,7,13), u in Gamma_K, are cyclic permutations of the blocks
of J, all landing in the same line wedge^6 V_J; the W-component of the pushed-forward class
is then Tr(lambda)*omega for some lambda, which can vanish.

Repair. Let Alg(Y) subset H^*(Y, Q) denote the Q-span of classes of algebraic cycles on a
smooth projective variety Y. Replace the hypothesis of Corollary 5.2 by:
  (H) the complex line of type (x)_{j in J}(ja) in H^{6}(prod_{j in J} X^r_n, C) is contained in
      Alg(prod_{j in J} X^r_n) (x) C.
Conclusion: W(A_b) subset Alg(A_b) for every b. Proof:
 1. Every map in the chain
      prod_j X^r_n --(quotient by H^k)--> prod_j X^r_n / H  ~=  prod_j C^r / G_r  <--(quotient)-- (C^r)^k = C^6 --s_A--> A
    (the middle isomorphism being Proposition 5.1 for each factor) is induced by an algebraic
    correspondence (graphs of morphisms and their transposes; for a finite quotient q, the
    isomorphism H^*(Y/G, Q) = H^*(Y, Q)^G is q^* with inverse (1/|G|) q_*). An algebraic
    correspondence maps Alg into Alg, hence Alg (x) C into Alg (x) C.
 2. The composite sends the line of type (x)_{j in J}(ja) isomorphically onto the line
    (x)_{j in J} wedge^r V_j (Proposition 5.1, factor by factor, and the Kuenneth formula), and
    then by Repair R1 isomorphically onto one of the lines wedge^6 V_{+-J}, which is nonzero.
 3. Alg(A_b) (x) C is stable under complex conjugation of coefficients, because Alg(A_b) is a
    Q-subspace; complex conjugation exchanges wedge^6 V_J and wedge^6 V_{-J}.
 4. Hence W (x) C = wedge^6 V_J (+) wedge^6 V_{-J} subset Alg(A_b) (x) C, and since W is a
    Q-subspace of H^6(A_b, Q), W subset (Alg(A_b) (x) C) intersect H^6(A_b, Q) = Alg(A_b).
No traces over Galois orbits are taken, so no cancellation can occur. The hypothesis (H) does
not depend on b. Whether (H) holds for T1 and T2 is the content of the paper's Proposition 5.3,
which is NOT under review here: assume (H).

##### Repair R3 (targets Proposition 6.1, case N = 4: "SU(1,1) at the indefinite place forces SL_2 at all places by Q-simplicity")

Defect targeted: Q-simplicity of Res_{F/Q} SU(h_L) alone does not exclude that the connected
monodromy group Mon^0 is a "diagonal" Q-form of SL_2 inside Res_{F/Q} SU(h_L).

Repair (for T1: F = Q(zeta_18)^+, cubic, totally real, Galois with group Z/3; V = H^1(A, Q)
is a 2-dimensional L-space with L-Hermitian form h_L; the signatures at the three real places
of F are (0,2), (0,2), (1,1)):
 1. Hg^der subset Res_{F/Q} SU(h_L) (L acts on every member), and Mon^0 is a connected normal
    subgroup of Hg^der (Andre), hence semisimple. Mon^0 != 1 since the period map is
    non-constant (the monodromy of a non-isotrivial polarized weight-one VHS over a curve is
    infinite).
 2. Over C, Res_{F/Q} SU(h_L) (x) C = SL_2^3, one factor per embedding of F, and the action of
    Aut(C/Q) on C-points permutes the three factors through Gal(F/Q) = Z/3, transitively.
    Mon^0 is defined over Q, so Mon^0_C is stable under this action. Each projection
    pi_sigma(Mon^0_C) is a connected semisimple subgroup of SL_2; by Galois-transitivity they are
    all nontrivial or all trivial, so all equal SL_2.
 3. Goursat (for the Lie algebra, a subalgebra of sl_2^3 surjecting onto each simple factor is a
    product of graphs of isomorphisms over a partition of the factors): the possibilities are
    sl_2^3; sl_2 x (a diagonal in sl_2^2); or a full diagonal. The middle one is not stable
    under the transitive Z/3 action. So Lie(Mon^0_C) is sl_2^3 or a full diagonal.
 4. A full diagonal is impossible: then Lie(Mon^0_R) would project isomorphically onto the Lie
    algebras of both real factors, su(1,1) (indefinite place) and su(2) (definite place), but
    su(1,1) and su(2) are not isomorphic (one is compact, one is not).
 5. Hence Mon^0 = Res_{F/Q} SU(h_L) = Hg^der.
(For T2, F = Q, there is no such step.)

---

## 5. The O1 braid (Severn G34)

**Setting.** Severn's G34 family consists of G₃₄-covers of P¹ branched at 20 points, with the doubled reflection tuple g = (s1,s1,…,s10,s10). V_par is the parabolic H¹ of the σ-local system, an 8-dimensional K-space with a Hermitian form S of signature (4,4). I = K⟨b1..b4⟩ is the totally isotropic subspace spanned by the images of the 17 boundary logarithms.

**Why it matters.** If the family dominates the 16-dimensional moduli space, then the connected monodromy group is SU(h), by André's normality theorem and the absolute simplicity of SU(h). SU(h) acts irreducibly, so some tuple-fixing braid must move I. An AH audit sample of about 450 short braids all preserved I (open item O1).

**Result (COMPUTED; `code/research/experiments/ai0-g34-o1.py`, exact over Q(ω); about 4 min; 51 lines containing `assert`).** Conventions are those of `ah1-g34-check.py`: right Hurwitz action and pullback u ↦ u∘φ.
- γ = [10, −9, 8, −7, −6, −5, 4, 5, 6, 7, −8, 9, −10] = β σ₄ β⁻¹ with β = [10, −9, 8, −7, −6, −5] fixes g exactly (h = 1). This was checked on 6×6 matrices, on the free-group automorphism, and against the Fox-calculus pullback.
- Its action on V_par is a transvection 1 + δ·S(δ, ·) with δ ∉ I, and it preserves S. It sends b₂ ∈ I outside I: the rank rises from 10 to 11 modulo coboundaries, so dim (γ(I) + I)/I = 1.
- 8 explicit stabilizer transvections have vanishing vectors spanning V_par, with a connected pairing graph. The group they generate acts absolutely irreducibly. Independently, the algebra they generate is M₈(K), and trace(T₁T₂) = 7, so the group is not unipotent.
- Search statistics: 349 of 237 500 tested elements β σ_j^e β⁻¹ move I, and none with |β| ≤ 9 does. A deeper bias also appears: elements built on β of length ≤ 60 fix b₁ and a 3-dimensional U ⊂ I pointwise.
- An independent confirmation came from the AJ blind §8 reviewer, in scratch. w∘σ₃²∘w⁻¹ with w = σ₁₀σ₉⁻¹σ₈σ₇⁻¹σ₆σ₅σ₄ fixes g exactly and acts by a rank-1 transvection not preserving I.

**What it does not establish.** It removes the contradiction behind O1. It does not prove dominance by itself; dominance is Severn's §8 criterion, blind-reviewed VALID twice. The identification of braid-pullback operators with the geometric monodromy is Dettweiler–Wewers (arXiv:math/0411119, Thm 1.3), CITED by the AH and AJ reviewers.

---

## 6. Index of exact computations (all in `../code/`; see `../code/MANIFEST.md`)
- Silaev dim 35 for the twelve N = 8 families: `ag2-silaev-dim35.py`.
- G32 class [−2] and rank 9: `af2-severn-g32.py`.
- G32 X*(T) and the 51-supplier identity: `ag2-severn-chars.g`, `ag2-severn-table.py`, `ag2-severn-rows.g`, `ag2-severn-match.py`.
- G34 finite data and (H1)–(H4): `ah1-g34-check.py`.
- G34 O1 braid and irreducibility: `ai0-g34-o1.py`.
- G34 84-supplier identity: `ai1-g34-84suppliers.py`.
- Splitness boundary, our own Part II: `gap/ad1c-scan.g`, `gap/ad1c-denominators.g`, `ad1c-braid.py` with `ad1c-braid.c`, `ac2-disc.py`, `ad1c-summary.py`.
- AE invariants of Silaev's T1/T2 and the AF eightfold check: `ae1-invariants.py`, `ae3-structure.py`, `af3-eightfold-check.py`.
- Phase Y finite identities (Part I): the Python fences of `y-arithmetic.md`, `y-counts.md`, `y-model.md`.

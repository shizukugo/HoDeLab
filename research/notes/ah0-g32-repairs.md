# AH-0 · Repairs for Severn G32 (hexagon:2610.00246v3), Lemma 4.2 and Lemma 5.1

<!-- PROVENANCE (excluded from the blind packet): HEURISTIC — written by the AH orchestrator on 2026-12-20, before any AH sub-agent was spawned. It repairs the two GAPs recorded in research/reviews/ag1-severn-s4-s7-blind.md (Lemma 4.2) and research/reviews/ag1-severn-s5-blind.md (Lemma 5.1) and summarized in research/checkpoints/307-phase-ag.md. Under review in AH by a blind reviewer: research/reviews/ah0-g32-repairs-schoen-blind.md. The count 45 = 51 − 6 comes from research/experiments/ag2-severn-table.out (6 unramified rows), produced by `python3 research/experiments/ag2-severn-table.py > research/experiments/ag2-severn-table.out`. -->

**Status: proposed repairs. Not reviewed yet; do not cite them as established.** Notation follows Severn's preprint: K = Q(√−3); G = G₃₂ with its representation ρ; Hur and Hur° are the Hurwitz space and its component through C₀; A_ρ(C) is the Weil-type factor; D_ρ(C) = Hom_G(ρ, H⁰(C, K_C)) and D_ρ̄(C) = Hom_G(ρ̄, H⁰(C, K_C)); μ_C is the multiplication map of §5.1; H₃ is the period domain of SU(3,3).

---

## R-4.2 · Lemma 4.2 for every admissible supplier

### The defect
The proof of Lemma 4.2 invokes Schoen's Theorem 2.0 and Corollary 3.1 [Schoen 1988]. It then says that one step of Schoen's proof needs replacing only "when every exponent is m/2 and 4 | m", and applies the replacement (Lemma 4.3) only to rows 13–15 of Table 1.

In Schoen's proof, nonvanishing of the classes of his cycles is reduced (his Lemma 2.8) to the statement:

> (∗) no primitive character of Z/m occurs in H*(F_i, C), for 1 ≤ i ≤ r.

His Sublemma 2.9 picks a prime p | m such that the Z/p-quotient cover is ramified over b_{2i−1}. With F̄_i the quotient of F_i by the index-p subgroup, it shows κ*: H*(E_i, C) ≅ H*(F̄_i, C), and concludes

  H*(F_i, C)^{Z/m} ≃ H*(E_i, C) ≃ H*(F̄_i, C) ≃ H*(F_i, C)^{Z/(m/p)}  [Schoen 1988, p. 19],

"from which (2.8) follows". That display identifies the invariants of Z/m with the invariants of the subgroup Z/(m/p) of order m/p. It therefore shows that no nontrivial character of order dividing p occurs. A primitive character of Z/m is trivial on the subgroup of order m/p only when m/p = 1, i.e. when m is prime. So for composite m with r ≥ 1, the display does not establish (∗) as printed. All 51 suppliers have m ∈ {3, 6, 12, 15}. Of them, 6 are unramified (r = 0) and 45 are ramified (r ≥ 1).

### The repair
Replace the last two sentences of the proof of Lemma 4.2 ("When every exponent is m/2 and 4 | m, one step of Schoen's proof is replaced by Lemma 4.3.") and the paragraph introducing Lemma 4.3 with:

> For every admissible supplier with r ≥ 1, statement (∗) is supplied by Lemma 4.3 instead of Schoen's Sublemma 2.9. For r = 0 there are no blow-ups, Schoen's Lemma 2.8 is not used, and the nonvanishing is the first case of his Lemma 2.6 [Schoen 1988, §2]. With (∗) in hand, the rest of Schoen's proof of Theorem 2.0, and his Corollary 3.1, apply verbatim.

### Why Lemma 4.3 applies to every ramified admissible supplier
Lemma 4.3 is stated "in the situation of Schoen's Theorem 2.0, for every i ≤ r and every primitive character χ of Z/m". Its proof uses only the following facts, each valid for every ramified admissible supplier, with no hypothesis that m is prime or that the exponents equal m/2:

1. **β_i is finite**, so H*(F_i, C)_χ = H*(E_i, (β_{i*}C)_χ|_{E_i}). This holds for any finite map.
2. **(β_{i*}C)_χ vanishes at points with nontrivial inertia.** The stalk of β_{i*}C is the permutation module on the fibre, and its χ-part vanishes at every point whose stabilizer contains nontrivial inertia, because a primitive χ is faithful. Over S_j the inertia is the subgroup of order m/gcd(α_j, m). This is nontrivial because α_j ≢ 0 (mod m), which holds for all exponents by definition (1 ≤ α_j ≤ m − 1). Non-coprime exponents gcd(α_j, m) = d_j > 1 are therefore covered.
3. **E_i is not a branch divisor of β_i.** By Schoen's Lemma 2.5 its multiplicity in the branch locus is α_{2i−1} + α_{2i} ≡ 0 (mod m). This is simplicity, true for every admissible supplier after reordering.
4. **The local system L.** On E_i minus the strict transforms S_{j,i}, (β_{i*}C)_χ is a rank-one local system L whose monodromy around S_{j,i} is χ(α_j). This is ≠ 1 because χ is faithful and α_j ≢ 0.
5. **Fibrewise geometry of E_i** (two disjoint sections from S_{2i−1,i} and S_{2i,i}; the other S_{j,i} meet E_i in whole fibres). This is Schoen's construction [Schoen 1988, §2] and does not depend on m.
6. **Proper base change and H*_c(C^×, L) = 0.** These hold for any rank-one local system L on C^× with nontrivial monodromy χ(α_{2i−1}) ≠ 1.

So (∗) holds for every i ≤ r and every ramified admissible supplier. Lemma 4.2 then holds for all 51 suppliers, for every C ∈ Hur, as stated. No statement of the paper changes; only the scope of the cited replacement does.

### What this repair does not cover
It relies on the correctness of Lemma 4.3 itself, and on the r = 0 case of Schoen's Theorem 2.0 (his Lemma 2.6) as described in the paper. It does not decide whether Schoen 1988 handles composite m somewhere other than Sublemma 2.9.

---

## R-5.1 · Lemma 5.1: the codifferential formula and the Zariski-open clause

### The defects
- **(a) Unsupported citation.** The proof says: "The codifferential of the period map of J(C) along the Hurwitz family is multiplication H⁰(K_C) ⊗ H⁰(K_C) → H⁰(K_C^{⊗2}) followed by restriction to G-invariants [4, §§2–3]." The cited sections of [4] (Frediani–Ghigi–Penegini, arXiv:1402.0973) do not contain this statement.
- **(b) Openness.** "has rank 9 on a nonempty Zariski open subset of S" is deduced from lower semicontinuity of the rank. That only gives an analytic open set.

### Repair of (a): proof of the first assertion of Lemma 5.1
Fix C ∈ S, a component of Hur, with branch set B = B_C, |B| = 13, ∞ ∉ B.

**Step 1 (tangent space).** First-order deformations of C as a G-cover of P¹ with 13 branch points, modulo PGL₂, are the first-order deformations of (P¹, B). So T_C(S/PGL₂) = H¹(P¹, T_{P¹}(−B)) = H¹(C, T_C)^G. By Serre duality T*_C(S/PGL₂) = H⁰(P¹, K_{P¹}^{⊗2}(B)) = H⁰(C, K_C^{⊗2})^G, of dimension h⁰(P¹, O(9)) = 10 (deg K_{P¹}^{⊗2}(B) = −4 + 13 = 9). [CITED: A. Mohajer, *On the Prym map of Galois coverings*, arXiv:2004.09678v1, §3, "the tangent space of R(G,g,r) … is H¹(C, T_C(−B)) ≅ H⁰(C, ω_C²(B)) … The isomorphism is the Serre duality", there for Galois covers of C with quotient C; here the quotient is P¹.]

**Step 2 (Torelli codifferential).** For the Torelli map j at C, T_{j(C)}A_g ≅ S²H⁰(C, K_C)^∨, and the transpose of dj_C is the multiplication map m: S²H⁰(C, K_C) → H⁰(C, K_C^{⊗2}) = T*_C M_g. [CITED: Ghigi, "On some differential-geometric aspects of the Torelli map", arXiv:1809.06315v1, §2, p. 3: "The transpose of the map dj_x is the multiplication map S²H⁰(C, K_C) → H⁰(C, 2K_C) ≅ T*_x M_g".] Restricting to the Hurwitz family, m is G-equivariant, so the codifferential of the period map of J(C) along S is m restricted to (S²H⁰(K_C))^G followed by the G-invariant projection onto H⁰(K_C^{⊗2})^G = T*_C(S/PGL₂). [CITED: P. Frediani, *Abelian covers and the second fundamental form*, arXiv:2105.07947v2, §2: "multiplication map m: S²V → H⁰(C̃, K^{⊗2}), which is the dual of the differential of the Torelli map … is G̃-equivariant, hence m maps (S²V)^{G̃} to H⁰(C̃, K^{⊗2})^{G̃}".]

**Step 3 (the ρ-factor).** Write H⁰(C, K_C) = ⊕_τ τ ⊗ Hom_G(τ, H⁰(K_C)). By Lemma 3.3, H¹(A_ρ(C), C) = M_ρ ⊕ M_ρ̄ with M_ρ = Hom_G(ρ, H¹(C, C)), flat over S. Its Hodge filtration has H^{1,0}(A_ρ) ∩ M_ρ = D_ρ(C) (dimension 3) and H^{1,0}(A_ρ) ∩ M_ρ̄ = D_ρ̄(C) (dimension 3).

The period point in H₃ is the 3-dimensional subspace D_ρ(C) ⊂ M_ρ (dim M_ρ = 6), so T H₃ = Hom(D_ρ, M_ρ/D_ρ) = Hom(D_ρ, M_ρ^{0,1}). The polarization E pairs M_ρ with M_ρ̄ and H^{1,0} with H^{0,1}, which identifies M_ρ^{0,1} with D_ρ̄^∨. Hence T H₃ = D_ρ^∨ ⊗ D_ρ̄^∨ and T*H₃ = D_ρ ⊗ D_ρ̄, of dimension 9.

Griffiths: the derivative of the period map in direction ξ is cup product with the Kodaira–Spencer class κ(ξ) ∈ H¹(C, T_C)^G, which is G-equivariant. So the derivative of the period map of A_ρ is the (ρ-multiplicity-space) block of the derivative for J(C). Dually, the codifferential of the period map of A_ρ is the restriction of the codifferential of Step 2 to the summand

  (ρ ⊗ D_ρ) ⊗ (ρ̄ ⊗ D_ρ̄) ⊂ S²H⁰(K_C),

followed by projection to G-invariants. Since (ρ ⊗ ρ̄)^G is one-dimensional (ρ irreducible, ρ̄ ≅ ρ^∨), this equals μ_C up to a nonzero constant from the choice of invariant line and the Serre-duality normalisation.

**Step 4 (submersion).** If rk μ_{C₁} = 9 = dim H₃, the derivative of the period map Hur°/PGL₂ → H₃ (dimension 10 → 9) is surjective at C₁, so the period map is a submersion there.

### Repair of (b): the Zariski-open clause
1. **The bundles.** Let S_∞ ⊂ S be the Zariski-open subset where ∞ ∉ B. Let S′_∞ → S_∞ be the space of covers together with a marked point in the fibre over ∞. It is finite étale over S_∞ (points: tuples in the Nielsen class, not taken modulo conjugation). Marking a point kills the automorphisms commuting with G, so S′_∞ carries a universal smooth projective family f: 𝒞 → S′_∞ with G-action. Hence:
   - f_*ω_{𝒞/S′} and f_*ω^{⊗2}_{𝒞/S′} are algebraic vector bundles with G-action (base change; h⁰ is constant in a smooth family of curves);
   - their isotypic parts D_ρ = Hom_G(ρ, f_*ω) and D_ρ̄ are algebraic subbundles of rank 3 (rank constant by the Chevalley–Weil count, Prop. 3.1);
   - the multiplication f_*ω ⊗ f_*ω → f_*ω^{⊗2} and the averaging projector onto G-invariants are algebraic.
   So μ: D_ρ ⊗ D_ρ̄ → (f_*ω^{⊗2})^G is a morphism of algebraic vector bundles on S′_∞.
2. **The degeneracy locus.** Z′ = {rk μ < 9} ⊂ S′_∞ is the common zero locus of the 9 × 9 minors of μ in local algebraic trivializations. It is therefore Zariski closed. Its image Z_∞ ⊂ S_∞ is Zariski closed, because S′_∞ → S_∞ is finite.
3. **Gluing.** Replacing ∞ by any t ∈ P¹ gives Zariski-open sets S_t covering S. The sets Z_t = {C ∈ S_t : rk μ_C < 9} agree on overlaps, since rk μ_C depends only on C. So Z = {C ∈ S : rk μ_C < 9} is Zariski closed in S.
4. **Conclusion.** C₁ ∉ Z, so Z is a proper closed subset of the irreducible variety S. Its complement is a nonempty, dense, Zariski-open set on which μ, and by part (a) the period map, has rank 9.

### What this repair does not cover
- The existence of the pointed Hurwitz space with a universal family is standard (Fried–Völklein; Romagny–Wewers) but **UNVERIFIED** in this run (no source fetched).
- Griffiths' description of the derivative of the period map is standard. No source stating it was fetched in this run, so it is **UNVERIFIED** as a citation. Ghigi's statement in Step 2 is the dual form for J(C).
- Neither repair touches Prop. 5.9 or Cor. 5.11 (the exact rank-9 certificate).

## Sources fetched for these repairs (2026-12-20)
- A. Ghigi, *On some differential-geometric aspects of the Torelli map*, arXiv:1809.06315v1, https://arxiv.org/pdf/1809.06315 (p. 3 read).
- P. Frediani, *Abelian covers and the second fundamental form*, arXiv:2105.07947v2, https://arxiv.org/html/2105.07947v2 (§2 read).
- A. Mohajer, *On the Prym map of Galois coverings*, arXiv:2004.09678v1, https://arxiv.org/html/2004.09678v1 (§3, Prop. 3.4 and the tangent-space sentence read).
- C. Schoen, Compositio Math. 65 (1988) 3–32, numdam PDF (sha256 `3794a85d…dc73`; journal pp. 11–12 and 18–19 read in OCR; the p. 19 display was read from a page render).

---

## Errata appended after the AH blind review (2026-12-20)
Source: [ah0-g32-repairs-schoen-blind.md](../reviews/ah0-g32-repairs-schoen-blind.md), which judged R-4.2, R-5.1(a) and R-5.1(b) VALID, each closing its gap with no new gap. The text above is left unchanged; these corrections apply to it.
1. **R-5.1(a), citation location.** The quoted Frediani sentence is in §1 (p. 3) and §4 (p. 11) of arXiv:2105.07947v2, not in "§2".
2. **R-5.1(a), unstated premise.** Step 3 uses ρ ≇ ρ̄, so that the ρ- and ρ̄-blocks are distinct summands. This holds because a reflection in R₁ has character value 3 + ω, which is not real; the reviewer confirmed it in GAP. The step should say so.
3. **R-4.2, fact 2, wording.** "Over S_j the inertia is the subgroup of order m/gcd(α_j, m)" is exact only at points of S_j that lie on no other branch divisor. Elsewhere the inertia contains this subgroup, so it is still nontrivial and the argument is unaffected.
4. **R-5.1(b), citation now available.** The existence of the pointed Hurwitz space with a universal family, marked UNVERIFIED above, is CITED by the reviewer to Kanev, arXiv:2205.06020 (Thm 3.20 / 5.5), and Romagny–Wewers (Cor. 2.2). Fetched by the reviewer, 2026-12-20.

---

## Addendum AI-2 (2026-12-20): the two remaining G32 presentation fixes
These come from the second blind review, [ah0-g32-second-blind.md](../reviews/ah0-g32-second-blind.md). They are recorded here as write-up corrections to Severn's G32 text (hexagon:2610.00246v3). Neither changes a statement of the paper. Both are orchestrator write-ups of reviewer findings and have not been reviewed again.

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

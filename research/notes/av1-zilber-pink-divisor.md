# AV-1: Do the proved Zilber–Pink / atypical-intersection theorems exclude the N′ = 12 divisor D?

**Verdict: DOES NOT APPLY (as an exclusion).** The proved theorems do apply to the VHS 𝕍 = U ⊕ U^σ over 𝓗. Their hypotheses are checked in §3. What they give is **finiteness**: there are only finitely many maximal atypical special subvarieties of positive period dimension, and their union is a strict algebraic subset of 𝓗. That is compatible with one D, or with finitely many D's together with their Galois conjugates. Even the full conjectural Zilber–Pink for 𝕍 (BKU Conj. 2.5) predicts only finiteness. So the result is not "CONDITIONAL on ZP": **no standard conjecture in this circle implies exclusion.** The missing statement would be "HL(𝓗, 𝕍^⊗)^{pos,atyp} contains no σ-graph component", and that is the problem itself (§4).

Status: unrefereed analysis. Nothing here bears on the Hodge conjecture itself. I wrote no script. The only arithmetic is the dimension count in §1, and it is done inline.

## 0. Sources (fetched 2026-12-21; extracted with pypdf; all quotes verbatim apart from extraction ligatures)

| key | paper | URL / version | sha256 of PDF |
|---|---|---|---|
| BKU | Baldi–Klingler–Ullmo, *On the distribution of the Hodge locus* | https://arxiv.org/pdf/2107.08838 (v4, 16 Oct 2023) | 1dd9298e048cc8fe815e42c8a597da130b8fb574a24310c0ed8cb1d2f24851f2 |
| KO | Klingler–Otwinowska, *On the closure of the positive dimensional Hodge locus* | https://arxiv.org/pdf/1901.10003 (v3, 7 Oct 2020) | 5dd3d7a54d28c155301d234bae31c86c60146d753ed572fc5b1b20a0dfe3b6cf |
| KOU | Klingler–Otwinowska–Urbanik, *On the fields of definition of Hodge loci* | https://arxiv.org/pdf/2010.03359 (v1) | b1315fb0875717cd0e40046201982d25de5acc48d5e45a8bd27505a589fd0f66 |
| BT | Bakker–Tsimerman, *The Ax–Schanuel conjecture for variations of Hodge structures* | https://arxiv.org/pdf/1712.05088 (v1) | a60d609ebb57ad818bde9bcfe89cdf2124758cf3e03e53d44a80a7a4cf61cb49 |
| KhU | Khelifa–Urbanik, *Existence and density of typical Hodge loci* | https://arxiv.org/pdf/2303.16179 (v2, 9 Jul 2024) | 6e7195f919ef2c4cefdf8fd8ab0b9e6749c691a3ca1723c99844700af31fdfc6 |
| BaU | Baldi–Urbanik, *Effective atypical intersections and applications to orbit closures* | https://arxiv.org/pdf/2406.16628 (v3, 25 Sep 2026) | bf6bb6ff919c743c876e6dbfc3d1f2a6b041bd439068f7ed6d26b69e17d9f194 |

## 1. The VHS: Mumford–Tate group, monodromy, level, dimensions

**Setting** (from AU-3 §0 and AM-2, not re-derived here):
- H = H¹_par(U) is rank 6 over the coefficient field of U, with Hodge numbers (3,3). The same holds for H′ = H¹_par(U^σ).
- F = Q(√−3, √5) ⊃ K = Q(√−15), and F⁺ = Q(√5).
- σ fixes √−15 and moves √5. Complex conjugation c fixes √5.
- The two real places of F⁺ correspond to U and U^σ.

**1.1 Q-structure** (PROVED, given the setting).
- The Q-local system underlying 𝕍 is V_Q = Res_{F/Q} H, of rank 24.
- V_Q ⊗ C = H ⊕ H^σ ⊕ H^c ⊕ H^{σc}. Here H^c ≅ H^∨ and H^{σc} ≅ H′^∨ via the polarisation.
- So U ⊕ U^σ (with its duals) *is* the complexification of a single Q-VHS. The relevant group is a Weil restriction, not a product of two independent Q-groups.
- The polarisation and the F-action put the monodromy and the Mumford–Tate group inside Res_{F⁺/Q} U(h). Here h is the F/F⁺-hermitian form, with signature (3,3) at both real places.
- So the generic Mumford–Tate group G of 𝓗 satisfies G^der ⊂ Res_{F⁺/Q} SU(h), with real points SU(3,3) × SU(3,3).

**1.2 Q-simplicity of Res_{F⁺/Q} SU(h)** (PROVED).
- Let N be a connected normal Q-subgroup. Then N_C is a product of a subset of the two SL₆ factors, because each factor is simple.
- Gal(Q̄/Q) permutes the factors transitively, since they are indexed by the embeddings F⁺ → R.
- N_C is Galois-stable, so N = 1 or N = everything.

**1.3 Algebraic monodromy over 𝓗** (PROVED on certified components; CONDITIONAL elsewhere).
- Let H_𝓗 be the algebraic monodromy group.
- Its projection to the U-factor is all of SU(h_U). This uses AU-3 Lemma T / Corollary T applied to 𝓗, whose period image has dimension 9 under (S4). So this point is CONDITIONAL on (S4).
- The same holds at the U^σ-factor.
- By Goursat, H_𝓗,C ⊂ SL₆ × SL₆ with both projections surjective is either everything, or the graph of an isomorphism between the factors. The kernels are normal in SL₆, hence central or everything.
- The graph alternative would force tr ρ_{U^σ}(γ) to be a fixed function of tr ρ_U(γ): equal to it, or its conjugate under an outer twist. B2-certified braids (Prop. AM, AN1-v2 Thm A_N) violate this, because their eigenvalue sets are not σ-compatible.
- Hence H_𝓗 = Res_{F⁺/Q} SU(h) on every B2-certified component. On the 19 uncertified pieces (AU-3, R4) this is CONDITIONAL.
- By BKU §4.1 (quote below), H_𝓗 is normal in G^der. So G^der = Res_{F⁺/Q} SU(h), and G^ad = Res_{F⁺/Q} PU(h) is Q-simple.

> BKU p. 15: "It follows from Deligne's 'Theorem of the fixed part' and 'Semisimplicity Theorem' [21, Section 4] that H_Y is a normal subgroup of the derived group G^der_Y, see [1, Theorem 1]."

**1.4 Level** (PROVED). BKU Def. 4.13 / 4.15:

> "Given a simple R-Hodge-Lie algebra g_R, its level is the largest integer k such that g^k ≠ 0. The level of a simple Q-Hodge-Lie algebra g is the maximum of the level of the irreducible factors of g_R … The level of V is the level of the Q-Hodge-Lie algebra h_x for x any Hodge generic point."

- 𝕍 has weight 1, so h_R = su(3,3) ⊕ su(3,3) with each factor graded as g^{−1,1} ⊕ g^{0,0} ⊕ g^{1,−1}.
- g^{1,−1} = Hom(H^{0,1}, H^{1,0}) ≠ 0 at each factor.
- **Level = 1** (Shimura type). The period domain is Hermitian symmetric: D_G = I_{3,3} × I_{3,3}, of type A.

**1.5 Dimensions.**
- dim I_{3,3} = 3·3 = 9, so dim D_G = 18. COMPUTED (trivial); see AU-3 for 9 = h^{1,0}·h^{0,1}.
- Period image of 𝓗 in Γ\D_G: dimension 9 (CONDITIONAL on (S4); AU-3 §0). Its codimension is 18 − 9 = 9.
- The σ-graph Hodge subdatum (G_ψ, D_ψ) is the one carried by ψ: 𝕄_U ≅ 𝕄_{U^σ}.
  - G_ψ^der is a Q-form of SU(3,3) that embeds diagonally, i.e. "descends to K".
  - D_ψ is the graph of an isometry I_{3,3} → I_{3,3}, so dim D_ψ = 9 and codim_{D_G} D_ψ = 9.
- Expected dimension of Φ(𝓗) ∩ Γ_ψ\D_ψ: 9 + 9 − 18 = **0**.
- Actual dimension of Φ(D): **8** (AU-3 Thm 1(iv); AN1-v2 "period image exactly 8").
- BKU (2.0.1) test: codim Φ(D) = 10 < codim Φ(S) + codim(Γ_ψ\D_ψ) = 9 + 9 = 18. So D is **atypical**, with excess 8. PROVED from the inputs.

**1.6 Special closure of D** (PROVED, given that D exists as in AU-3 Thm 1).
- The algebraic monodromy H_D has full projections at both places (AU-3 Thm 1(i), transported to U^σ through ψ).
- It has σ-fixed traces (Thm 1(ii)). So by Goursat it is the graph group, a proper subgroup of Res SU(h).
- By §1.2–1.3 and the BKU normality quote, the generic MT group G_D cannot equal G. Otherwise H_D would be a nontrivial normal subgroup of the Q-simple G^der, hence equal to it.
- So D lies in a strict special subvariety Z. Thm 1(iii) (CDK) makes D an irreducible component of the Hodge locus of ψ, so Z = D.
- G_D^ad is simple (a Q-form of PSU(3,3)), not a product. So BKU Thm 3.1 branch (b) cannot occur for D.
- D is **maximal** atypical. The only special subvariety strictly containing a divisor is 𝓗 itself, which is not strict. Prop. AM excludes 9-dimensional carriers.
- G^ad is simple, so "f-pos" = "pos" (BKU p. 3).

## 2. The theorems, quoted

**BKU Conj. 2.5** (OPEN): "The atypical Hodge locus HL(S,V^⊗)_atyp is a finite union of atypical special subvarieties of S for V. Equivalently: the set of atypical special subvarieties of S for V has finitely many maximal elements for the inclusion."

**BKU Thm 3.1** (Geometric Zilber–Pink; CITED): "Let V be a polarizable ZVHS on a smooth connected complex quasi-projective variety S. Let Z be an irreducible component of the Zariski closure of HL(S,V^⊗)_{pos,atyp} … Then: (a) Either Z is a maximal atypical special subvariety; (b) Or the generic adjoint Hodge datum … decomposes as a non-trivial product …"

**BKU Thm 1.5** (CITED): "If V is of level at least 3 then HL(S,V^⊗)_{f-pos} is a finite union of maximal atypical special subvarieties (hence is algebraic)."

**BKU Thm 3.3** (CITED): "If V is of level at least 3 then HL(S,V^⊗)_typ = ∅."

**BKU Cor. 3.12** (CITED): "either HL(S,V^⊗)_{f-pos} is a finite union of maximal atypical special subvarieties … or the level of V is one or two, HL(S,V^⊗)_typ ≠ ∅, and HL(S,V^⊗) is analytically dense in S."

**KO Thm 1.5** (CITED): "Suppose that the adjoint group of the generic Mumford-Tate group MT(S,V) is simple … Then either HL(S,V^⊗)_pos is a finite union of strict special subvarieties of S; or it is Zariski-dense in S."

**KOU Thm 1.12** (CITED): "(a) if S is defined over a number field L then any special subvariety of S for V which is weakly non-factor for V_Q is defined over a finite extension of L; (b) if moreover V is defined over L then the finitely many Gal(Q̄/L)-translates of such a special subvariety are also special …"

**BT Thm 1.1** (Ax–Schanuel; CITED): "let V ⊂ X × Ď be an algebraic subvariety, and let U be an irreducible analytic component of V ∩ W such that codim_{X×Ď}(U) < codim_{X×Ď}(V) + codim_{X×Ď}(W). Then the projection of U to X is contained in a proper weak Mumford–Tate subvariety."

**BaU Thm 1.3** (restating BKU 3.1 and 3.9; CITED): "Let (S,V) be a ZVHS with Q-simple algebraic monodromy. We have: 1. The positive period dimensional atypical Hodge locus is a strict algebraic subvariety of S. 2. The positive period dimensional typical Hodge locus is either empty or analytically (therefore Zariski) dense in S."

**BaU Thm 1.10 / Cor. 1.12** (CITED): "There are only finitely many families of maximal monodromically atypical subvarieties of (S,V)." / "The images of the finitely many positive period dimensional families of maximal atypical subvarieties in S are not Zariski dense when V has Q-simple algebraic monodromy group."

**KhU Thm 1.9** (CITED): "Assume that its algebraic monodromy group is H = G^der and is Q-simple. Let (M,D_M) ⊊ (G,D) be a strict Hodge sub-datum. (i) If (M,D_M) is V-admissible, then HL(S,V^⊗,M) is analytically dense in S^an. (ii) If … strongly V-admissible, then HL(S,V^⊗,M)_typ is analytically dense …"

## 3. Hypothesis-by-hypothesis table

Here S = 𝓗 (smooth after a finite étale level cover; quasi-projective) and V = the ZVHS of §1.1. A Z-lattice exists because the Hurwitz family is geometric: H¹_par is a Hodge summand of H¹ of the G-cover.

| result | hypotheses | status for (𝓗, 𝕍) | conclusion for D |
|---|---|---|---|
| BKU Thm 3.1 (geom. ZP) | polarizable ZVHS on smooth connected quasi-projective S; **no level hypothesis** | all hold | Applies. D is a component of type (a): maximal atypical, positive period dimension (8), G_D^ad simple so (b) cannot occur. The closure of HL^{pos,atyp} is algebraic, so finitely many such components. **Finiteness, not exclusion.** |
| BKU Thm 1.5 / 3.3 | level ≥ 3 | **fails**: level = 1 (§1.4) | Does not apply. The typical locus can be non-empty (e.g. typical 6-dimensional loci from I_{3,2}×I_{3,3}-type sub-data, codimension 3 — HEURISTIC, admissibility unchecked). |
| BKU Cor. 3.12 | none beyond ZVHS | holds; the level-1 branch is possible | Gives no exclusion. If the typical locus is non-empty, HL is dense, and this says nothing about atypical components. |
| KO Thm 1.5 | G^ad simple | holds (Res PU(h) is Q-simple, §1.2–1.3) | "finite union of strict special subvarieties, or Zariski-dense". Either branch is compatible with a single D. |
| KOU Thm 1.12 | S over a number field; V over L | holds (Hurwitz spaces and 𝕍 are defined over Q̄) | D is defined over Q̄, and its Gal-conjugates are special too. They are maximal atypical by the same count, so there are finitely many. Not an exclusion. |
| BT Thm 1.1 (Ax–Schanuel) | ZVHS, Γ, weak MT domain D(G) | holds | Take W = graph of Φ̃, V = 𝓗 × Ď_ψ. Then D's lift is an atypical component, so D lies in a proper weak MT subvariety. D itself is one (§1.6), so this is **tautological**. No contradiction. |
| BaU Thm 1.3 / 1.10 / Cor. 1.12 | ZVHS (mixed allowed); Q-simple algebraic monodromy for 1.3(1) and 1.12 | holds on B2-certified components (§1.3); CONDITIONAL on the uncertified ones | Finitely many families of maximal atypical subvarieties, with non-Zariski-dense union. A divisor is not dense, so this is compatible. Effective (algorithmic) in principle, but no algorithm has been run here (OPEN). |
| KhU Thm 1.9 | H = G^der, Q-simple; V-admissible sub-datum | holds for 𝕍 | Concerns the **typical** locus. The σ-graph datum has expected dimension 0, so typical σ-graph points (0-dimensional) may be dense, but nothing is said about positive-dimensional atypical components. Does not apply to D. |
| BKU Conj. 2.5 (full ZP) | — | OPEN | Even if true: finitely many maximal atypical subvarieties. D, being maximal, is allowed. **Would not exclude D.** |

## 4. What exclusion would need (OPEN)

- The theorems above all have the form "the atypical locus has finitely many maximal components", or "is not Zariski dense". None of them says the atypical locus is empty, and none is conjectured to. Abelian-type examples (level 1) with atypical Shimura curves or divisors inside Hodge-generic subvarieties exist, e.g. the Coleman–Oort type special subvarieties of the Torelli locus. That last remark is HEURISTIC; I fetched no source for it.
- So the verdict is **DOES NOT APPLY**, not **CONDITIONAL**: assuming the full Zilber–Pink conjecture (BKU Conj. 2.5, or Pink's for Shimura varieties) still leaves room for D.
- An exclusion needs one of the following inputs, all OPEN:
  1. **Emptiness statement** (OPEN; no general conjecture): HL(𝓗, 𝕍^⊗)^{pos,atyp} contains no component whose generic Hodge datum is a σ-graph datum (G_ψ, D_ψ). This is equivalent to the original problem.
  2. **Effective geometric ZP** (BaU Thm 1.10 is algorithmic): run the BaU algorithm on the explicit Gauss–Manin data of 𝓗 and check that no family with σ-graph datum appears. In principle this is a finite computation. In practice it needs the algebraic connection on a 9-dimensional base, so it is OPEN and very likely infeasible.
  3. **Monodromy route** (AU-3 Thm 2): show that π₁(D) → π₁(𝓗) has finite-index image, or that Γ_D contains a B2-certified element. Neither ZP-type theorem gives this.
- An infinite-index σ-graph subgroup Γ_D is exactly what an atypical special subvariety of a level-1 VHS looks like: the image of a smaller arithmetic group under a Shimura sub-datum. So the global ZP picture is consistent with, and does not obstruct, AU-3 Thm 1.

## 5. Summary of labels

- PROVED: §1.1, §1.2, §1.4, §1.5 (given the AU-3 / AM-2 inputs), §1.6; D is a maximal atypical special subvariety, positive period dimension, simple adjoint datum.
- CONDITIONAL: period dimension 9 of 𝓗 depends on (S4). Q-simplicity of H_𝓗 on uncertified components depends on R4.
- CITED: BKU Thm 3.1, 1.5, 3.3, Cor. 3.12, Conj. 2.5; KO Thm 1.5; KOU Thm 1.12; BT Thm 1.1; BaU Thm 1.3, 1.10, Cor. 1.12; KhU Thm 1.9 (quotes in §2).
- Conclusion: BKU 3.1 and BaU 1.10/1.12 give **finiteness** of maximal atypical components (CITED + PROVED application). **Exclusion of D: DOES NOT APPLY**, and it remains OPEN even if ZP is assumed.

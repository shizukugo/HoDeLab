# The Q(√−2) descent classes of rStation 115: Hurwitz components, monodromy certificates and a discriminant restriction

*Working note, version 2, 2026-12-23. Not refereed. It supersedes version 1, which is kept unchanged. Internal reports of the project are cited by short labels such as [AX-1 §4.2] or [AY-2 §4.5]; Appendix A maps the labels to files and gives a concordance with the numbering of version 1 and of the internal reports. Verdicts and confidences of internal blind reviews are quoted as those reviews report them. Appendix B lists the changes from version 1 and states the review status of this version.*

---

## Abstract

rStation 115 v1 [rStation115] (CLAIMED: an unrefereed preprint) lists the configurations that a *descended* reflection-type cover source of Weil classes on abelian sixfolds could have when the field of definition K is neither Q(i) nor Q(√−3). For K = Q(√−2) the list has three classes:
- (d) G₃₁·μ₈, with 9 configurations;
- (e) W(E₈)·μ₈, with 11 configurations;
- (f) M·μ₄, with 1 configuration.

For each configuration we study its Hurwitz components, i.e. the braid-group orbits on the Nielsen class, together with an internal monodromy criterion, Theorem A. Theorem A excludes descended sources of maximal period dimension whose Hurwitz image lies in a component carrying a certificate. The component results are:
- (f) has exactly one component (Theorem 3.2).
- An explicit finite set of certified tuples meets every component of each of the nine (d) configurations (§3.3).
- A pair-graph reduction built on results of Douvropoulos–Lewis [DL24] and Lewis–Reiner [LR16] gives exactly one component for (e)(I) and for each of the eight (e)(III) configurations (Theorem 4.7).
- An extension of the same method gives exactly one component for each of the two (e)(II) configurations (Theorem 4.10).

Every component carries a certificate. Conditionally on the CLAIMED classification and on Theorem A, no descended source of maximal period dimension N′ − 3 exists for any of the 21 configurations (Propositions 3.5, 4.9 and 4.11). For N′ = 11 this is rStation 115's level (H3); for N′ = 12 it is stronger. Review status:
- (d), (f), (e)(I) and (e)(III): internal blind review VALID, with an independent exact reimplementation.
- (e)(II): internal blind review VALID (conditional; 0.90 for each configuration), with an independent exact reimplementation. Proposition 4.11 needed two added conditions (§4.10).

Independently of the component counts, assume (H2) — V realized over K — and the CLAIMED identification of the configuration with a Table-1 configuration of rStation 115 Theorem 3. Under these assumptions we prove (Theorem 5.6): the polarization discriminant δ_K of a descended source of type (d), (e) or (f) over genus-0 data is split, or nonsplit only at 2 and at primes q ≡ 5 mod 8 dividing |G|. This holds on every Hurwitz component and in every source dimension. The proof uses an integral inert-prime lemma (Propositions 5.3 and 5.5).

Open: the 8-dimensional divisor cases of (d)(I) and (e)(I) (N′ = 12); whether the class [5] occurs; exact component counts for six (d) configurations. Everything depends on rStation 115 Theorem 3 (CLAIMED) and on the internal criterion Theorem A. **Nothing in this note proves a case of the Hodge conjecture.**

---

## 0. Scope, attribution and labels

### 0.1 Labels

- **PROVED**: argued in this note.
- **PROVED-ELSEWHERE**: argued in a cited internal report; summarized here, proof not reproduced.
- **COMPUTED**: exact output of a committed script listed in §9 (sha256 there); the output line or section is cited.
- **CITED**: published paper or lecture notes, fetched (URL and sha256 in §10).
- **CLAIMED**: unrefereed preprint: rStation 115 v1, rStation 75 v2, rStation 279 v1, Severn's Zenodo record 24172736.
- **INTERNAL**: unpublished result of this project used as an input and not reproduced here (Theorem A, Corollary C, tests B1 and B2; §0.6).
- **CONDITIONAL** (the conditions are listed), **OPEN**, **HEURISTIC**, **UNVERIFIED**: as named.

**Verified (working level)** means two things: an internal blind review rated the item VALID, and the computational inputs were reproduced by an independent exact implementation. It is not refereeing. For Theorem 5.6 the verification covers:
- the proofs of Propositions 5.1, 5.3, 5.5 and Theorem 5.4;
- all computational inputs.

Step 3 of Lemma 5.2 was checked on paper only, and the standard topological inputs (§0.5) were not fetched. Items labelled verified (working level):
- Proposition 3.5;
- Theorem 5.6 with Propositions 5.3 and 5.5, with the caveat just stated;
- Lemma 4.4, Lemma 4.6, Theorem 4.7 and Proposition 4.9 parts 1–2;
- Theorem 4.10 for both (e)(II) configurations, and Proposition 4.11 with the two conditions added in §4.10.

### 0.2 What this note does not do

**Nothing in this note proves any case of the Hodge conjecture.**
- The objects studied are *hypothetical* families of covers (descended sources) that would give Weil classes on abelian sixfolds over K = Q(√−2).
- Under stated conditions we show that such families of certain types cannot exist, or must have restricted discriminant.
- We never show that any Weil class is algebraic.
- rStation 115 itself states that it does not know whether any listed configuration is realized: "We do not know whether any of them is realized by a family satisfying (H1)–(H3), and we do not claim that any is" (rStation 115 §1.2).

### 0.3 The project's original results

| result | where | label and review status |
|---|---|---|
| Theorem 3.2: (f) has exactly one Hurwitz component | §3.2; [AX-1 §4.2] | PROVED + COMPUTED; [AY-1]: VALID 0.92, reimplemented |
| Lemma 3.3 (D1–D4): a finite set meets every component of each of the 9 (d) configurations | §3.3; [AX-1 §4.3] | PROVED + COMPUTED; [AY-1]: VALID 0.90 |
| The certified covering set of 24 tuples for (d); Corollary 3.4 (three (d) configurations with exactly one component) | §3.3; [AY-1 §4.6] | PROVED + COMPUTED by a single referee; not independently reviewed |
| Proposition 3.5 (Proposition AX: (d), (f), no descended source of maximal period dimension) | §3.5 | PROVED, CONDITIONAL; [AY-1]: VALID 0.88 / 0.87 / 0.87; verified (working level) |
| Pair-graph reduction for (e) (Lemma 4.4, moves m/p/q, Lemma 4.6, Theorem 4.7) and Proposition 4.9 (Proposition AY) | §§4.1–4.9; [AY-3 §3] | PROVED + COMPUTED + CITED. [AZ-1]: Lemma 4.4 VALID 0.95, Lemma 4.6 VALID 0.94, Theorem 4.7 VALID 0.92 for each configuration, Proposition 4.9 parts 1–2 VALID as CONDITIONAL 0.88. Verified (working level) |
| The (e)(II) extension: Theorem 4.10, Proposition 4.11 (Proposition AZ-2) | §4.10; [AZ-2 §2] | PROVED-ELSEWHERE + COMPUTED + CITED. [BA-1] (blind, independent exact reimplementation): Theorem 4.10 VALID, conditional, 0.90 for each configuration; the lemmas and the six rules of [AZ-2 §2] VALID 0.90–0.95; certificates on its own tuples VALID 0.92; Proposition 4.11 GAP (repairable) as stated in [AZ-2], VALID as a CONDITIONAL statement (0.85) with the two conditions added here. Verified (working level) |
| Theorem 5.6 ("Theorem 6": the discriminant restriction) with Propositions 5.1, 5.3, 5.5, 5.7, Lemma 5.2 and Theorem 5.4 (the integral inert-prime screen) | §5; [AX-2 §§3–5, §8] | PROVED. [AY-2]: Theorem 5.6 VALID 0.85; Prop. 5.3 VALID 0.9; Prop. 5.5 VALID 0.87; Lemma 5.2 VALID 0.85; Prop. 5.1 VALID 0.95 / 0.92; Theorem 5.4 VALID 0.9. Verified (working level), with the caveat of §0.1 |

The braid lemmas of §3.1 and §4.3 are standard facts about the Hurwitz action (cf. [DL24 §2.2]); their proofs are included for completeness. We found no earlier treatment of the component counts, the certificates or Theorem 5.6 in the sources we read. We made no systematic literature search.

### 0.4 Unrefereed inputs (CLAIMED)

- **rStation 115 v1** [rStation115], "Field descent for reflection-type cover sources of Weil sixfolds".
  - Fetched 2026-12-22 from https://rstation.ai/api/v1/papers/hodge_conjecture_115/versions/1/download, sha256 `e9dfd815013de17229eabf776a78b4c7c22ac5b680678b6b36c3cdd10a310809`.
  - Used: Theorem 3 (d)–(f) (the classification); Table 1 (§5.3); §2.3 (definition of M); §2.4 (the count N_B ≤ b + N′/2, b the number of branch points of B′ → B; see §5.7); §5.4; §6.
  - Its supplement [rStation115Supplement] was read for comparison only.
- **rStation 75 v2** [RStation75AB].
  - Fetched 2026-12-22, sha256 `662728c0afc28d500c37c82e4e9e6c1cde96bd77445e7724539682abea511d47`.
  - Used: hypotheses (H1)–(H3) and the Remark on (H2); the reduction by Shapiro's lemma; Lemma 7.1 (through rStation 115 §2.4); Theorem C (splitness for the group G_F).
- **rStation 279 v1** [rStation279].
  - Fetched 2026-12-21, sha256 `ba475a0128a044d923ed502b0470341ca5d70b36b1478745856a5d612d0dd124` [AW-1 §7].
  - It claims a connected two-parameter Hurwitz family over Q(√−2) with polarization discriminant [5], built from a degree-6 representation of a double cover 2.S₅⁺ of S₅ (the preprint's notation) [AW-1 §2].
  - It is not a descended source of type (d)–(f) and is not checked here. It is quoted only in §7.
- **Severn, transfer theorem** [SevernTransfer], Zenodo record 24172736, version 0.18, file `transfer-theorem.tex`.
  - Not consulted for this note.
  - According to the reading in [AX-2 §8], it states without proof an inert-prime screen: "split unless the induced local monodromies acquire orders divisible by 5 or 7".
  - For genus-0 descended data of types (d), (e) and (f), Theorem 5.6 below proves a statement of this kind (§5.7).

### 0.5 Published inputs and standard facts

- **[DL24]** T. Douvropoulos, J. B. Lewis, *Hurwitz orbits on reflection factorizations of parabolic quasi-Coxeter elements*, Electron. J. Combin. 31(1) (2024) #P1.27. CITED.
  - Used: Lemma 2 (Carter's lemma); Lemma 4 (= LR16 Cor. 1.4); Proposition 6; Proposition 7 and its proof (which quotes Carter's Lemma 3); Proposition 8 (1)⇔(2); §2.2.
  - Theorem 18 is discussed (§4.2) but not used.
- **[LR16]** J. B. Lewis, V. Reiner, *Circuits and Hurwitz action in finite root systems*, arXiv:1603.05969v2 (New York J. Math. 22 (2016) 1457–1486). CITED. Used: Corollary 1.4. Its proof is case-based, with computer calculations for the exceptional types.
- **[BGRW17]** B. Baumeister, T. Gobet, K. Roberts, P. Wegener, *On the Hurwitz action in finite Coxeter groups*, arXiv:1512.04764v1 (J. Group Theory 20 (2017) 103–131). Theorem numbers are those of arXiv v1. CITED. Used:
  - Theorem 1.1: the Hurwitz action on Red_T(w) is transitive iff w is parabolic quasi-Coxeter. Its sufficiency direction is proved case by case, with computer checks for E₆, E₇, E₈, F₄, H₃ and H₄.
  - Theorem 1.2: for w quasi-Coxeter, every reduced factorization generates W.
  - Corollary 1.3: for (t₁, …, t_m) ∈ Red_T(w) with W′ = ⟨t₁, …, t_m⟩ finite, the Hurwitz action on Red_{T′}(w), T′ = W′ ∩ T, is transitive. It is derived from Theorem 1.1 and [Dye90, Thm 3.3].
- **[WY23]** P. Wegener, S. Yahiatene, *Reflection factorizations and quasi-Coxeter elements*, arXiv:2110.14581v1 (J. Comb. Algebra 7 (2023) 127–157). CITED.
  - Theorem 1.1 gives a uniform proof of LR16 Cor. 1.4 for all finite Coxeter systems.
  - Theorem 1.4 gives a uniform proof, for Weyl groups, that the Hurwitz action on the reduced reflection factorizations of a parabolic quasi-Coxeter element is transitive.
  - So for W(E₈) both cited statements also have proofs that do not rest on a computer.
- **[Car72]** R. W. Carter, *Conjugacy classes in the Weyl group*, Compositio Math. 25 (1972) 1–59 (bibliographic data as listed in [DL24]). Used through [DL24]: Lemma 2 (the reflection length of g is codim V^g) and Lemma 3 (a product of reflections is reduced iff the roots are linearly independent). Not fetched.
- **[Dye90]** M. J. Dyer, *Reflection subgroups of Coxeter systems*, J. Algebra 135 (1990) 57–73 (as listed in [BGRW17]). Theorem 3.3, used through BGRW17 Cor. 1.3. Not fetched.
- **[Weg17]** P. Wegener, *Hurwitz action in Coxeter groups and elliptic Weyl groups*, PhD thesis, Universität Bielefeld, 2017 (as listed in [DL24]). Proposition 2.4.11, behind DL24 Proposition 6. Not fetched.
- **Number theory and modular representations**, CITED from lecture notes fetched for [AY-2]: the Hasse norm theorem for cyclic extensions [AssingCFTNotes]; local Hilbert-symbol formulas and the product formula [BristolHilbertSymbolHandout]; Brauer's theory of reduction modulo q ∤ |G| [LassueurModularRepNotes].
- **Standard facts, not fetched** (UNVERIFIED as citations): Poincaré duality with local coefficients over a field; compatibility of transfer with cup products; the Hodge–Riemann bilinear relations; Kronecker's theorem that a monic integer polynomial all of whose roots lie on the unit circle has only roots of unity as roots.

### 0.6 Unpublished internal inputs (INTERNAL)

Theorem A (the criterion, version 2), Corollary C and the tests B1 and B2 are results of this project [at2 §§2.3–2.5, 3.5]. They are not published and are not reproduced here beyond their statements in §1.6. Their review status, as reported:
- Theorem A v2 and Corollary C: blind review VALID after repairs R2–R7, confidence 0.85, for N′ = 12 and N′ = 11. **The repairs were not re-reviewed.**
- B2: VALID 0.95.
- B1: VALID 0.95 in its corrected scope; FALSE as originally stated for general F.

Every exclusion in Propositions 3.5, 4.9 and 4.11 depends on these inputs.

---

## 1. Setting and notation

### 1.1 Sources and the descent situation (CLAIMED framework)

Following rStation 75 v2 and rStation 115 §2.1, a **source** with m = 3 consists of:
- **(H1)** a Hurwitz family of G-covers C_t → B_t of a curve of genus γ, branched at N_B points;
- **(H2)** an irreducible complex representation V of G of dimension u with Q(χ_V) = K imaginary quadratic, realized over K, with dim H¹_par(B°, V) = 2m and Hodge numbers (m, m); the K-Hodge structure H_t is the Weil part;
- **(H3)** the period map of H_t has image of dimension ≥ m² − 1 = 8.

rStation 75 v2 states (H3) as "≥ m² (dominance) or ≥ m² − 1"; rStation 115 uses the second form, and so do we.

Realizability of V over K is part of (H2), hence of the definition of a source. We do not use rStation 75's CLAIMED remark that realizability is automatic in the reflection case. Where §5 says "(H2) assumed", it refers to this clause.

By Shapiro's lemma, (G, V) is replaced by a primitive pair (G″, U) on an intermediate cover B′ → B, with V induced from U′ and F := Q(χ_U) ⊇ K. The **descent situation** (rStation 115 §1.1) is: m = 3, G″ contains a pseudo-reflection, F ≠ K, and K ∉ {Q(i), Q(√−3)}.

A **descended source** (in the project's formalization, INTERNAL, [an1 §2], summarized in [at2 §2.1]) is a family of G-covers C_s → B_s = P¹ with the following data:
- V = Ind_H^G U′;
- K₀ = ker(H → GL(U′)) and H/K₀ ≅ G″;
- B′_s = C_s/H ≅ P¹;
- the G″-cover X_s → B′_s, branched at N′ points with class multiset 𝒞.

Its *period dimension* is the generic rank of its period map. It is **maximal** if it equals N′ − 3, the dimension of the Hurwitz space. For N′ = 11, maximal is the (H3) threshold 8. For N′ = 12, maximal means 9, which is strictly stronger than (H3).

### 1.2 Fields

K = Q(√−2), F = Q(ζ₈) = Q(i, √2), F⁺ = Q(√2). With z = ζ₈:
- √−2 = z + z³, √2 = z − z³ = z + z⁷, i = z².
- σ denotes any automorphism of C extending ζ₈ ↦ ζ₈³. It fixes √−2 and negates √2 and i, and Gal(F/K) = {1, σ|_F}.
- Complex conjugation on F is ζ₈ ↦ ζ₈⁷.
- The real places ι₁ (√2 > 0) and ι₂ (√2 < 0) of F⁺ are swapped by σ.

### 1.3 The three groups (COMPUTED [AX-1 §1]; reproduced in [AY-1] and [AY-3 §1])

- **(d)** G″ = G₃₁·μ₈ = ⟨G₃₁, ζ₈I⟩ ⊂ GL₄(Q(ζ₈)).
  - G₃₁ is generated by the unitary reflections in (1,0,0,0), (1,−1,0,0), (0,1,−1,0), (0,0,1,−1), (0,0,1,i), (1,1,1,1).
  - |G₃₁| = 46 080, |G″| = 92 160, [G″ : G₃₁] = 2.
  - The 60 reflections form one class. Invariant form H₀ = I.
- **(e)** G″ = W(E₈)·μ₈ = ⟨W(E₈), ζ₈I⟩ ⊂ GL₈(Q(ζ₈)).
  - Its elements are ζ₈^s·w with s ∈ {0, 1, 2, 3} and w ∈ W(E₈) unique; a class is a pair (W-class, s).
  - |G″| = 4·|W(E₈)| = 2 786 918 400, and G″/W(E₈) ≅ C₄. Invariant form H₀ = C, the E₈ Cartan matrix (det C = 1).
  - The reflections of G″ are exactly the 120 reflections of W(E₈) (PROVED). A pseudo-reflection ζ₈^s·w with s odd or s = 2 would force the real matrix w to have a non-real eigenvalue of multiplicity 7, which is impossible in dimension 8.
- **(f)** G″ = M·μ₄ = ⟨W(F₄), θ, iI⟩, with θ = φ/√2, φ = diag(J, J), J = [[1,1],[1,−1]] (rStation 115 §2.3).
  - |G″| = 4608, |W(F₄)| = 1152; G″/W(F₄) ≅ C₂ × C₂, with cosets W, iW, θW, iθW.
  - The 24 reflections of W(F₄) (12 long, 12 short) form one G″-class, because θ swaps long and short roots. H₀ = I.

In all three cases U is absolutely irreducible (⟨χ_U, χ_U⟩ = 1) and Q(χ_U) = Q(ζ₈). Orders [AY-2 §4.7]: |G₃₁·μ₈| = 2¹¹·3²·5, |W(E₈)·μ₈| = 2¹⁶·3⁵·5²·7, |M·μ₄| = 2⁹·3².

### 1.4 The configurations (Table 1 of rStation 115, CLAIMED; reproduced, COMPUTED)

Notation:
- A spectrum is written as exponents j/o (eigenvalue e^{2πij/o}), with multiplicities as subscripts.
- Sizes are G″-class sizes for (d) and (f), and W(E₈)-class sizes for (e) [AX-1 §2.2].
- Rᵏ denotes k reflection points.
- A class multiset is *twisted* if at least one point lies outside the reflection subgroup W (W = G₃₁, W(E₈), W(F₄) respectively).

| class | form | special (non-reflection) points | refl. | N′ |
|---|---|---|---|---|
| (d) | I | 2 × L, L = (240; 0₂,½₂) in ζ₈G₃₁ | 10 | 12 |
| (d) | II | 2 × L + c, c one of (30; 0₂,½₂), (360; 0₂,½₂), (640; 0₂,⅓,⅔), (180; 0₂,¼,¾), in G₃₁ | 8 | 11 |
| (d) | III | L + L′, L′ one of (1440; 0,¼,½,¾), (2880; 0,¼,½,¾), (720; 0,⅛,½,⅞), (720; 0,⅜,½,⅝), in ζ₈G₃₁ | 9 | 11 |
| (e) | I | L₁ = (3 628 800, s=1; 0₂,¼₂,½₂,¾₂), L₂ = (3 628 800, s=3; same) | 10 | 12 |
| (e) | II | L₁, L₂ + (3780, s=0; 0₆,½₂) or (2240, s=0; 0₆,⅓,⅔) | 8 | 11 |
| (e) | III | L₁ + one of A = (10 886 400, s=3; 0,⅛,…,⅞), B = (43 545 600, s=3; same), C = (14 515 200, s=3; 0,1/24,¼,⅜,½,17/24,¾,⅞), D = (14 515 200, s=3; 0,5/24,¼,⅜,½,13/24,¾,⅞) | 9 | 11 |
| (e) | III | L₂ + one of A = (10 886 400, s=1; 0,⅛,…,⅞), B = (43 545 600, s=1; same), C = (14 515 200, s=1; 0,⅛,¼,11/24,½,⅝,¾,19/24), D = (14 515 200, s=1; 0,⅛,¼,7/24,½,⅝,¾,23/24) | 9 | 11 |
| (f) | — | A (12; 0₂,½₂) in iW, B (72; 0₂,½₂) in θW, C (24; 0₂,½₂) in iθW | 8 | 11 |

The labels A, B, C, D of special classes in this table are unrelated to the escape criteria (A)–(C) of §4.6 and to the blocks of a certificate braid (§2).

Reproduction (COMPUTED). An independent enumeration with the following sieve conditions gives exactly these 9 + 11 + 1 rows, and its comparison with rStation 115 Table 1 reports "AGREE" [AX-1 §2.3; `ax1-q2-certificates.out`, lines `ROW`]:
- rank sum Σ rk(1 − g_i) = 6 + 2u;
- Chevalley–Weil balance h^{1,0}(U^t) = 3 for every Galois conjugate;
- nonzero product-one structure constant;
- twisted.

Further reproductions:
- [AY-1] reproduced the (d) and (f) rows independently: 9 twisted and 103 untwisted (d) multisets, and one generating (f) multiset (`ay1-ax1-reimpl.out` lines 10–43; [AY-1 §4.2], VALID 0.96).
- [AY-3] re-identified the 11 (e) rows (`ay3-e-we8mu8-components.out` P1).
- [AX-2] and [AY-2] separate classes with equal spectra by their centralizer orders.

**No disagreement with rStation 115 was found** in any of these sources.

### 1.5 Nielsen classes, Hurwitz components, parabolic cohomology

**Nielsen class.** For a multiset 𝒞 of N′ classes, Ni(𝒞) is the set of tuples (g₁, …, g_{N′}) ∈ G″^{N′} with:
- g₁⋯g_{N′} = 1;
- ⟨g_i⟩ = G″;
- class multiset 𝒞.

**Braid action.** The braid group B_{N′} acts by σ_i: (…, a, b, …) ↦ (…, aba⁻¹, a, …). A **Hurwitz component** is a B_{N′}-orbit on Ni(𝒞). **No quotient by Inn(G″) or Aut(G″) is taken anywhere in this note.** Inner automorphisms enter only through Lemma 3.1 (L3), which is a statement about braids.

**Full twists.** For 1 ≤ a < b ≤ N′, T_[a,b] is the full twist of the strands a, …, b, namely (σ_a ⋯ σ_{b−1})^{b−a+1}. It replaces each entry g_j (a ≤ j ≤ b) by πg_jπ⁻¹, where π = g_a ⋯ g_b, and fixes the other entries. Hence T_[a,b]^k fixes the tuple whenever π^k is scalar.

**Parabolic cohomology.** Let 𝕃 be a local system on P¹ ∖ D, D = {N′ points}, with fibre L and local monodromies g₁, …, g_{N′}. Then H¹_par(P¹ ∖ D, 𝕃) := Im(H¹_c → H¹). In the genus-0 cocycle model it is

  {cocycles c on the free group with c(γ_i) ∈ (1 − g_i)L for all i} / {coboundaries}.

Over a field, if neither L nor its dual has a nonzero invariant vector under ⟨g_i⟩, its dimension is Σ_i rk(1 − g_i) − 2·dim L (Proposition 5.3). In every configuration of §1.4 this dimension is 6.

### 1.6 Theorem A, Corollary C and the tests B1, B2 (INTERNAL; [at2 §§2.3–2.5, 3.5])

**Data.** Let T ∈ Ni(𝒞), A ∈ {U, U^∨} and γ ∈ Stab(T) ⊂ B_{N′}.
- Mon_γ := ρ_T^A(γ) is the monodromy on H¹_par(P¹ ∖ D, 𝕃_A) (cocycle model).
- P₀ is the monic factor of the characteristic polynomial of Mon_γ whose roots are not roots of unity.
- C(f) denotes the companion matrix of f.

**Theorem A** (INTERNAL). Assume:
- **(H-a)** P₀ ≠ 1;
- **(H-b)** for all roots λ of P₀ and μ of σ(P₀), μ/λ is not a root of unity.

Then no maximal descended source for (G″, U, 𝒞) over K has its Hurwitz image in the component of T. (H-a) and (H-b) are invariant along braids and under simultaneous conjugation.

**Test B2** (INTERNAL). Suppose F ⊂ Q(ζ_n). Let R = charpoly(C(σP₀) ⊗ C(P₀)⁻¹) and 𝒩 = ∏_{κ ∈ Gal(Q(ζ_n)/Q)} κ(R) ∈ Q[x]. If no irreducible factor of 𝒩 is cyclotomic, (H-b) holds. Here n = 8 and 𝒩 has four factors κ(R).

**Test B1** (INTERNAL; corrected scope). Suppose:
- charpoly Mon_γ = Φ·(x² − τx + 1), with Φ a product of cyclotomic polynomials;
- τ ∈ F ∩ ℝ and **σ(τ) ∈ ℝ**;
- exactly one of |τ|, |σ(τ)| exceeds 2.

Then (H-a) and (H-b) hold. Here F/Q is abelian, so F ∩ ℝ = Q(√2) is Galois over Q and σ(τ) ∈ ℝ automatically: every B1 use below is within the corrected scope. In the certificate tables, B1 "holds" when exactly one of |τ|, |σ(τ)| exceeds 2, and "n/a" when both do. The third case cannot occur when τ ∈ Z[√2] and P₀ = x² − τx + 1 ≠ 1: if neither exceeded 2, all roots of the integer polynomial P₀·σ(P₀) would lie on the unit circle, hence be roots of unity (Kronecker).

**Corollary C** (INTERNAL). If every B_{N′}-orbit on Ni(𝒞) contains a tuple satisfying the hypotheses of Theorem A, then no maximal descended source exists for (G″, U, 𝒞).

**Hypotheses of Theorem A for K = Q(√−2)** (PROVED [AX-1 §1]; [AY-1 §4.1]: VALID 0.9).
- K is imaginary quadratic, F ⊋ K and [F : Q] = 4.
- σ fixes √−2 and moves √2.
- U is irreducible and realized over F: all generators have entries in Q(ζ₈), and θ has entries ±1/√2 ∈ Q(√2).
- A ∈ {U, U^∨}: the [AX-1] certificates use row vectors, the [AY-1] certificates column vectors (A = U); Theorem A covers both.
- B2 is used with n = 8, and B1 only within its corrected scope.

**Galois twists of U** ([BA-1 §4.8], finding F5, stated there for (e)(II)). rStation 115 writes U = U_R ⊗ L, so a source may involve a Galois conjugate U^τ (τ ∈ Gal(Q(ζ₈)/Q)) of the representation used here, e.g. ζ₈^s·w ↦ ζ₈^{as}·w with a odd for (e).
- The Nielsen class and its Hurwitz components do not depend on the representation.
- For U^τ one has ρ^{U^τ} = τ∘ρ^U, so charpoly(τM) = τ(charpoly M) and P₀(τM) = τ(P₀(M)).
- Since Gal(Q(ζ₈)/Q) is abelian, the ratios μ/λ for (U^τ, σ) are the τ-images of those for (U, σ).

Hence (H-a) and (H-b) for U imply them for U^τ, and every certificate below also certifies the corresponding component for U^τ. The argument uses only that F = Q(ζ₈) is abelian over Q, so it applies verbatim to (d) and (f) (a remark added in version 2; not separately reviewed for (d) and (f)).

---

## 2. Certificate format

Each certificate is a braid γ = T_[a₁,b₁]^{k₁} T_[a₂,b₂]^{k₂}, a product of full twists of two overlapping blocks of consecutive points. Each exponent k_j is the order of the block product, or, in the [AY-1] certificates, the least power making the block product scalar. The braid is asserted to fix the tuple. A certificate then records:
- the monodromy Mon_γ on H¹_par, of dimension 6, with dim Z¹_par / B¹ = 10 / 4 for (d) and (f) and 14 / 8 for (e);
- P₀ = x² − τx + 1, with τ ∈ Z[√2] in the [AX-1] and [AY-3] runs;
- σ(P₀) ≠ P₀;
- test B2: 𝒩 has degree 16, equals R⁴ with R irreducible of degree 4, and has **no cyclotomic factor**;
- test B1: "holds" or "n/a" as defined in §1.6.

[AY-1] also uses certificates with a scalar block product z ≠ 1, for which P₀ need not be reciprocal; these are certified by B2 only [AY-1 §4.6]. Chevalley–Weil Hodge numbers (3,3) hold for every Galois conjugate of U in every configuration [AX-1 R5; AY-3 §5].

---

## 3. Classes (d) and (f): Proposition 3.5 (Proposition AX)

### 3.1 Braid lemmas (standard facts; proofs included for completeness)

**Lemma 3.1** ([AX-1 §4.1]; [AY-1 §4.3], VALID 0.92). Let T = (t₁, …, t_n) be a tuple with t₁⋯t_n = 1.
- **L1 (normal position).** σ_j⁻¹ moves the entry at position j + 1 one place to the left, unchanged. Hence every tuple braids to one whose special entries come first, in any prescribed order of their classes.
- **L2 (product-one blocks).** A block X of consecutive entries with product 1 can be moved past an adjacent entry t, which stays unchanged while X is conjugated by t^{±1}; and (t, X) ↦ (t, t⁻¹Xt) by a full twist.
  - *Consequence L2′.* If T = (X, Y) with X and Y each of product 1, then X may be replaced by gXg⁻¹ for any g ∈ ⟨Y⟩.
- **L3 (inner automorphisms are braids).** Every simultaneous conjugate of T by an element of ⟨T⟩ lies in B_n·T.
  - *Proof.* The full twist on strands 2, …, n conjugates the entries 2, …, n by t₂⋯t_n = t₁⁻¹ and fixes t₁; so conjugation by t₁ is realized. The rotation σ₁⋯σ_{n−1} maps T to a conjugate of the rotated tuple. The set H(T) = {g : gTg⁻¹ ∈ B_n·T} is a subgroup with H(βT) = H(T) for every braid β. It contains t₁, and by rotation and induction every t_i, hence ⟨T⟩. ∎
- **L4 (soundness).** An explicit braid word maps a tuple into its own orbit. So any class formed by a restricted set of moves in the computations lies in a single orbit. Completeness of the restricted moves is never used.

### 3.2 (f): one component

**Definitions.**
- A k-tuple of reflections is *pair-free* if no tuple in its B_k-orbit has two equal adjacent entries.
- PF_k is the set of pair-free k-tuples, counted up to simultaneous G″-conjugation ("Inn-classes").
- A *core* is a product-one 7-tuple consisting of the three special entries (in any order) followed by four reflections.
- The *restricted moves* are: σ_i^{±1} among the specials; σ_m^{±2} between the last special and the first reflection; σ_i^{±1} inside the reflection block; all modulo simultaneous conjugation [AX-1 §4.1].

**COMPUTED inputs** (`ax1-f-f4mu4.out` F2–F4; reproduced by [AY-1], `ay1-ax1-reimpl.out` lines 45–54):
- PF₂, PF₃, PF₄ = 4, 26, 199 Inn-classes (552, 11 520 and 181 440 tuples); **PF₅ = ∅**.
- Cores modulo Inn: 62 976 canonical forms. Under restricted moves they form 4 classes, generating groups of orders 4608, 64, 256, 256. **Exactly one class (55 296 forms) generates G″.**
- Exchange lemma: for each non-generating class and each reflection outside the group generated by the core (20, 16, 16 cases), a restricted-move search produces a core generating a strictly larger group (of order 256 or 4608).

**Theorem 3.2** (Theorem F; PROVED + COMPUTED [AX-1 §4.2]; [AY-1]: VALID, 0.92). *Ni(f) is a single B₁₁-orbit.*

*Proof.* Let T ∈ Ni(f).
1. By L1, T ∼ (a, b, c, β), with a, b, c the specials and β eight reflections.
2. Since PF₅ = ∅, a braid on five reflection positions creates an equal adjacent pair, which L2 moves to the end. Repeating this on the remaining six reflections gives T ∼ (𝒦, s₁, s₁, s₂, s₂), with 𝒦 a core.
3. If ⟨𝒦⟩ ≠ G″, then some s_i ∉ ⟨𝒦⟩, because T generates. Move that pair next to 𝒦.
   - Up to a braid on 7 strands and a simultaneous conjugation of the whole tuple (legitimate by L3, since T generates), 𝒦 is the representative 𝒦₀ of its restricted class.
   - The exchange lemma gives a core 𝒦′ with |⟨𝒦′⟩| > |⟨𝒦₀⟩|.
   - The orders lie in {64, 256, 4608}, so after at most two steps ⟨𝒦⟩ = G″.
4. Now 𝒦 lies in the unique generating class, so 𝒦 ∼ 𝒦₁ for a fixed generating core 𝒦₁; by L3 applied to 𝒦, conjugation is a braid on its 7 strands. By L2′ each pair (s, s) can be conjugated by ⟨𝒦₁⟩ = G″. The 24 reflections form one G″-class, so s may be replaced by a fixed s₀.
5. Hence T ∼ (𝒦₁, s₀, s₀, s₀, s₀). Since Ni(f) ≠ ∅, there is exactly one orbit. ∎

**Certificates** (COMPUTED).
- Two witness tuples of Ni(f) are certified by B2 and B1, with τ = −6 + 4√2 and −6 − 4√2 (`ax1-q2-certificates.out`, rows `f-row14`, tuples 1401, 1402; [AX-1 §5.1]).
- [AY-1] independently certified two tuples of the same orbit, one with τ = −14 + 8√2, for which B1 is n/a (`ay1-ax1-reimpl.out` lines 55–60; [AY-1 §4.4]).

### 3.3 (d): a finite set meeting every component

**Why the pair-free method fails for G₃₁** (COMPUTED, motivation only; `ax1-d-g31mu8-I.out` part P; not re-verified by [AY-1]). PF₂, …, PF₅ = 4, 43, 1052, 29 148 Inn-classes, and a seeded 6-tuple of reflections is pair-free, so PF₆ ≠ ∅. Moreover G₃₁ is not a real reflection group, so [LR16] and [DL24] do not apply.

**Fibre method** (PROVED from COMPUTED inputs; [AX-1 §4.3]; [AY-1 §§4.5–4.6]).
- Let Q := O₂(G″), of order 128, and Ḡ := G″/Q ≅ S₆ (IdGroup [720, 763]).
- The 60 reflections fall into 15 fibres of four, permuted faithfully by Ḡ (COMPUTED, `ay1-ax1-reimpl.out` line 63).
- A *marked base tuple* is the image of a tuple in Ḡ, each entry marked by its G″-class.

**Lemma 3.3** (D1–D4).
- **D1.** The map π: Ni(𝒞) → {marked base tuples} is B_{N′}-equivariant, and its images generate Ḡ.
- **D2 (base normal form).** At the base level PF₆ = ∅ (base PF₂, …, PF₅ = 2, 8, 44, 216 Inn-classes). Run the pair-free / core / exchange argument of §3.2 at the base level, with cores of κ reflection images:
  - κ = 6 for (I), and for (II) with c of size 30, whose image in Ḡ is trivial;
  - κ = 4 for the other (II);
  - κ = 5 for (III).

  It shows that every generating marked base tuple is braid-equivalent, up to conjugation in Ḡ, to ḡ = (𝒦̄₁, t̄₀, …, t̄₀). In every configuration there is exactly one generating base core class, hence one ḡ (COMPUTED in both implementations).
- **D3.** Every component 𝒪 meets the fibre F(ḡ) = {product-one tuples T of type 𝒞 : π(T) = ḡ}.
  - *Proof.* For T ∈ 𝒪 choose a braid β with π(βT) = h̄ḡh̄⁻¹ and a lift h of h̄. Then h⁻¹(βT)h ∈ F(ḡ), and it lies in 𝒪 by L3, because βT generates G″. ∎
- **D4.** Let Γ′ be any set of braids fixing the marked tuple ḡ. Each 𝒪 ∩ F(ḡ) is a union of ⟨Γ′⟩-orbits and is stable under Q-conjugation (L3). Hence one representative per ⟨Γ′, Q⟩-orbit on the generating part of F(ḡ) gives a set meeting every component; its size is an upper bound for the number of components. Γ′ need not be the full stabilizer of ḡ; this affects only the sharpness of the bound.

[AY-1] re-derived D1–D4 and found no hidden assumption about lifts, Q-conjugation, marking or generation. Marks never collide in ḡ, because L̄, the image of c and L̄′ lie in distinct S₆-classes or are trivial [AY-1 §4.6].

**Fibre sizes** (numbers of product-one tuples over ḡ modulo Q-conjugation; COMPUTED by [AX-1], reproduced exactly by [AY-1], `ay1-ax1-reimpl.out` lines 83, 106, 119, 135, 151, 161, 174, 184, 209):
- 262 144 for (I);
- 491 520, 131 072, 262 144, 65 536 for (II) with c of size 30, 360, 640, 180;
- 131 072, 131 072, 32 768, 32 768 for (III) with L′ of size 1440, 2880, 720 (⅛), 720 (⅜).

**The certified covering set** (PROVED + COMPUTED by the single referee [AY-1]; not independently reviewed). With its own seeded family Γ′, [AY-1] obtains the numbers of generating representatives below (`ay1-ax1-reimpl.out` lines 84, 107, 120, 136, 152, 162, 175, 185, 210; total at line 215). Every representative generates G″ and carries a B2 certificate.

| configuration | N′ | covering set [AY-1] | upper bound U [AX-1] | B1 also holds [AY-1] |
|---|---|---|---|---|
| (d)(I) [L, L, R¹⁰] | 12 | 5 | 18 | 4 |
| (d)(II) c = (30; 0₂,½₂) | 11 | 2 | 150 | 0 |
| (d)(II) c = (360; 0₂,½₂) | 11 | 3 | 38 | 0 |
| (d)(II) c = (640; 0₂,⅓,⅔) | 11 | 3 | 16 | 3 |
| (d)(II) c = (180; 0₂,¼,¾) | 11 | **1** | 10 | 0 |
| (d)(III) L′ = (1440; 0,¼,½,¾) | 11 | 2 | 16 | 0 |
| (d)(III) L′ = (2880; 0,¼,½,¾) | 11 | **1** | 8 | 1 |
| (d)(III) L′ = (720; 0,⅛,½,⅞) | 11 | 6 | 19 | 3 |
| (d)(III) L′ = (720; 0,⅜,½,⅝) | 11 | **1** | 4 | 0 |
| total | | 24 | 279 | 11 |

Notes on the table:
- The B1 counts are from [AY-1 §4.6].
- [AX-1]'s 279 representatives are all certified by B2, and B1 holds on 177 of them [AX-1 R10, §5.2].
- [AY-1] rated [AX-1]'s specific bounds and its 279 tuples "GAP (repairable, inessential)", 0.8 / 0.9, because they depend on [AX-1]'s family Γ′, which was withheld from the referee, and were superseded. [AY-1] rated [AX-1]'s conclusion (every component certified) VALID.

**Corollary 3.4** (PROVED + COMPUTED by the single referee [AY-1], not independently reviewed; [AY-1 §4.6], output line 216). *Each of the following has exactly one Hurwitz component, since its covering set has one element and Ni ≠ ∅:*
- *(d)(II) with c = (180; 0₂,¼,¾);*
- *(d)(III) with L′ = (2880; 0,¼,½,¾);*
- *(d)(III) with L′ = (720; 0,⅜,½,⅝).*

For the other six configurations 1 ≤ count ≤ 5, 2, 3, 3, 2, 6 respectively: (I); (II) with c = 30, 360, 640; (III) with L′ = 1440, 720 ⅛. **Exact counts: OPEN.**

[AY-1]'s verdict on the covering argument: **VALID, 0.90** ("re-established with my own set of 24 certified tuples", [AY-1 §5]).

### 3.4 Certificates on (d)

Every element of the [AY-1] covering set (24 tuples) and of the [AX-1] set (279 tuples) is certified by B2 (COMPUTED; `ay1-ax1-reimpl.out` lines 85–214; `ax1-d-g31mu8-*.out` part C). The two witness tuples per configuration in `ax1-q2-certificates.out` [AX-1 §5.1] are also certified. Hence **every component of every (d) configuration carries a Theorem A certificate** ([AX-1 R10]; [AY-1]: VALID 0.9 for this conclusion). The certificate engine was checked against Fox calculus on explicit braid words (`ay1-ax1-reimpl.out` lines 61, 217, 218).

### 3.5 Proposition 3.5 (Proposition AX)

**Proposition 3.5** (Proposition AX; PROVED; CONDITIONAL on (C1)–(C4) below; verified (working level)). Let K = Q(√−2).
1. **(f)** For (M·μ₄, U, (f)) there is no descended source with period image of dimension ≥ 8 (= N′ − 3, rStation 115's (H3)). This follows from Theorem 3.2 and the certificates of §3.2. [AY-1]: VALID, CONDITIONAL, 0.88.
2. **(d)(II), (d)(III).** For each of the eight N′ = 11 configurations of (d) there is no descended source with period image of dimension ≥ 8. This follows from D3, D4 and §3.4. [AY-1]: VALID, CONDITIONAL, 0.87.
3. **(d)(I).** For (G₃₁·μ₈, U, [L, L, R¹⁰]) there is no descended source of **maximal** period dimension 9. The 8-dimensional divisor case is not covered. [AY-1]: VALID, CONDITIONAL, 0.87.

For N′ = 11 the Hurwitz space has dimension N′ − 3 = 8, so "≥ 8" and "maximal" coincide.

*Proof.* Apply Corollary C (§1.6) to the component statements of §§3.2–3.4. ∎

**Conditions.**
- **(C1)** Relevance rests on rStation 115 Theorem 3 (CLAIMED): it is what makes these the configurations of a descended reflection-type source over Q(√−2). The source definitions are those of rStation 75 v2 (CLAIMED). Reading (H3) as "maximal period dimension N′ − 3" for N′ = 11 uses that the period map of a descended source factors through the (N′ − 3)-dimensional Hurwitz space of (P¹, N′ points, U): this is rStation 75 Lemma 2.3 (Shapiro), as quoted in rStation 115 §2.2 (CLAIMED) ([BA-1 §4.8], finding F4).
- **(C2)** Theorem A and Corollary C in their repaired version 2 (INTERNAL; repairs R2–R7 not re-reviewed); B2; B1 only within its corrected scope (§0.6).
- **(C3)** The component arguments (Lemma 3.1, Theorem 3.2, Lemma 3.3) were re-derived and recomputed by one referee [AY-1], independently of the author. A second referee would discharge (C3) fully.
- **(C4)** The exact computations quoted in §§3.2–3.4 are correct (python-flint 0.6.0, GAP 4.14.0).

**Scope.** As stated: for (d)(I) only maximal (9-dimensional) sources. Nothing about Weil classes or their algebraicity. Nothing about the Zariski-closure question of rStation 115 §6, which asks for more than Theorem A needs [AX-1 §7].

---

## 4. Class (e) W(E₈)·μ₈

§§4.1–4.9 come from [AY-3] and its appended erratum, with the referee results of [AZ-1]; §4.10 comes from [AZ-2], with the referee results of [BA-1].

### 4.1 Normal position, pair classes, reflection length

**Notation for W = W(E₈)**, acting on V = R⁸; T is the set of its 120 reflections. For g ∈ W:
- V^g is the fixed space of g;
- ℓ(g) = ℓ_T(g) is its reflection length (= codim V^g by Carter's lemma, §4.2);
- u ⩽_T v means ℓ(u) + ℓ(u⁻¹v) = ℓ(v);
- W_g is the *parabolic closure* of g, the pointwise stabilizer of V^g. Its reflections are those whose roots are orthogonal to V^g.
- g is *parabolic quasi-Coxeter* (pqC) if some reduced reflection factorization of g generates W_g. By DL24 Prop. 6, every reduced factorization then generates W_g.
- g is *quasi-Coxeter* if moreover W_g = W, i.e. g is elliptic (V^g = 0) and pqC.

**Pair classes.** For (e)(I) and (e)(III) there are two specials:
- S₁ with W-part w ∈ C₈ and s₁ ∈ {1, 3}, where C₈ is the W-class with characteristic polynomial (x⁴+1)², |C₈| = 3 628 800 and |C_W(w)| = 192;
- S₂ with s₂ = 4 − s₁.

In normal position T = (S₁, S₂, b₁, …, b_m), with m = 10 for (I) and m = 9 for (III). The block is a reflection factorization of x := (S₁S₂)⁻¹ ∈ W, since ζ₈^{s₁+s₂} = −1 ∈ W. As det x = (−1)^m and ℓ(x) ≡ m mod 2 with ℓ(x) ≤ 8, we get **m − ℓ(x) ≥ 2** in every case. The twin configurations L₁ + X and L₂ + X have the same W-data and are exchanged by the automorphism ζ₈^s·w ↦ ζ₈^{3s}·w (PROVED [AY-3 §1]); each is nevertheless treated with its own tuples.

A **pair class** is the pair (S₁, S₂) modulo simultaneous conjugation. With S₂ anchored at ζ₈^{s₂}u₀ for a fixed u₀ ∈ C₈, pair classes are the C_W(u₀)-orbits on C₈; we write w_v and x_v for the data of the pair class v. Their numbers (COMPUTED, `ay3-e-we8mu8-components.out` P2; completeness asserted by Σ orbit sizes = |C₈|):
- **39 248** for (I);
- **113 688** (III-A), **453 648** (III-B), **151 584** (III-C), **151 584** (III-D).

The problem III-X serves both twins L₁ + X and L₂ + X. Since −1 ∈ C_W(u₀) acts trivially, every pair class has at most |C_W(u₀)|/2 = 96 elements. For (I) this gives the lower bound 3 628 800/96 = 37 800 ≤ 39 248 (§8).

**pqC classes** (COMPUTED [AY-3 §2]): W(E₈) has 67 pqC classes among its 112 classes; the class C₈ is not pqC (`.out` P0).

### 4.2 Cited inputs (CITED; checked against the fetched [DL24], [LR16], [BGRW17] and [WY23])

- **DL24 Lemma 2** (Carter's lemma; [Car72, Lem. 2]): ℓ(g) = codim V^g, and for a reflection t: t ⩽_T g ⇔ V^t ⊃ V^g ⇔ t ∈ W_g.
- **DL24 Lemma 4 = LR16 Cor. 1.4.** A factorization of g into N > k = ℓ(g) reflections lies in the Hurwitz orbit of a tuple (t₁, t₁, t₃, t₃, …, f), with f a reduced factorization of g.
  - The proof in [LR16] is case-based and computer-assisted.
  - [WY23, Thm 1.1] gives a uniform proof (fetched; §0.5).
- **DL24 Prop. 6** ([Weg17] + [BGRW17, Thm 1.1]): for g pqC, every reduced factorization of g generates W_g.
- **DL24 Prop. 8 (1)⇔(2)** (= [BGRW17, Thm 1.1]): g is pqC iff the Hurwitz action on the reduced reflection factorizations of g is transitive. For Weyl groups, the direction "pqC ⇒ transitive" also has the uniform proof [WY23, Thm 1.4].

These results apply because W(E₈) is a finite Coxeter group acting on R⁸ without nonzero fixed vector [AY-3 §2].

**DL24 Theorem 18 alone does not settle (e)(I).** It classifies the orbits of factorizations of one fixed pqC element. Braids in B₁₂ also move S₁ and S₂, hence x; and x is not pqC for 10 756 of the 39 248 pair classes of (I) [AY-3 §2.1]. Theorem 18 is not used.

### 4.3 Braid lemmas for (e) (standard facts; [AY-3 §3.1])

**Lemma 4.3.**
- (a) Normal position (L1). Moreover any single block entry can be moved to the front of the block unchanged.
- (b) L3: if T generates, every simultaneous conjugate of T lies in its orbit.
- (c) A product-one pair (p, p) passes any adjacent entry, and the full twist of (g, p, p) gives (g, gpg⁻¹, gpg⁻¹). Hence a pair can be conjugated by any word in the other entries.

### 4.4 The good-pair node lemma

For a pair class v with representative (ζ₈^{s₁}w_v, ζ₈^{s₂}u₀), put H_v = ⟨w_v, u₀, W_{x_v}⟩ ≤ W. The pair class v is **good** if x_v is pqC and H_v is transitive on the 120 reflections.

**Lemma 4.4** (good-pair node lemma; PROVED [AY-3 §3.2]; [AZ-1]: VALID, 0.95, CONDITIONAL on DL24 Lemma 4, Prop. 6 and Prop. 8). Let v be good. Consider the product-one tuples (S₁, S₂, b), where (S₁, S₂) represents v and b is a reflection factorization of x_v of length m. Then:
1. they form a single B_{N′}-orbit;
2. they all generate G″;
3. for every reflection r, the orbit contains a tuple (S₁, S₂, r, r, …).

*Proof.*
1. By DL24 Lemma 4, the block braids to (p₁, p₁, …, p_k, p_k, f), with k = (m − ℓ(x_v))/2 ≥ 1 and f reduced. By Prop. 6, ⟨f⟩ = W_{x_v}. By Lemma 4.3(c), each pair can be conjugated by S₁, S₂ and the entries of f, i.e. by H_v; by transitivity each p_i becomes a fixed p₀. By Prop. 8, f braids to a fixed reduced factorization f₀. So every such tuple lies in the orbit of (S₁, S₂, f₀, (p₀, p₀)^k).
2. ⟨T⟩ contains p₀ and its conjugates by w_v, u₀ and W_{x_v}, hence all reflections, hence W, hence ζ₈^{s₁} with s₁ odd, hence G″. Generation is a braid invariant.
3. Take p₀ = r. ∎

### 4.5 Moves m, p, q (PROVED; asserted in the scripts; [AY-3 §3.3]; checked by hand and on 2000 random instances in [BA-2])

For T = (S₁, S₂, r, …) in normal position, with S₂ re-anchored at ζ₈^{s₂}u₀:

| move | braid | new W-part of S₁ |
|---|---|---|
| m | σ₂⁻² | r w r |
| p | σ₂² | (u₀r)⁻¹ w (u₀r) |
| q | σ₂⁻¹ σ₁² σ₂⁻¹ | (rwr) w (rwr)⁻¹ |

### 4.6 Escape criteria

Let 𝒪 be a set of pair classes all of whose Nielsen tuples lie in one orbit 𝔒. For a pair class v ∉ 𝒪:
- a reflection r *escapes* from v if one of the moves m, p, q applied to (S₁, S₂, r, …) lands in 𝒪;
- Bad(v) is the set of non-escaping reflections.

**Lemma 4.6** (escape criteria; PROVED [AY-3 §3.4]; [AZ-1]: VALID, 0.94). Every Nielsen tuple with pair class v lies in 𝔒 if one of the following holds:
- **(A)** x_v is pqC and some r ∈ W_{x_v} escapes;
- **(B)** every orbit of H′_v on reflections contains an escaping reflection, where H′_v = ⟨w_v, u₀, W_{x_v}⟩ if x_v is pqC and H′_v = ⟨w_v, u₀⟩ otherwise;
- **(C)** Bad(v) = ∅, or ⟨w_v, u₀, Bad(v)⟩ is not transitive on reflections.

*Proof.*
- (A) By DL24 Lemma 4 and Prop. 8, the block braids to (f′, pairs) with f′ any reduced factorization of x_v. Since r ⩽_T x_v (DL24 Lemma 2), some f′ starts with r. Apply the escaping move.
- (B) By DL24 Lemma 4, the block braids to (p, p, …). The pair p can be conjugated by S₁, S₂ and, if x_v is pqC, by W_{x_v} (Prop. 6). So it can be replaced by an escaping reflection of its H′_v-orbit, placed first.
- (C) If some entry is not in Bad(v), move it to the front (Lemma 4.3(a)) and escape. Otherwise all entries lie in μ₈·⟨w_v, u₀, Bad(v)⟩. For H ≤ W we have μ₈H ∩ W = ±H, and −1 acts trivially on reflections. So if ⟨w_v, u₀, Bad(v)⟩ is intransitive on reflections, ⟨T⟩ does not contain W and T does not generate G″, which is impossible. ∎

### 4.7 Theorem 4.7

**Theorem 4.7** (PROVED from COMPUTED inputs and the CITED DL24 Lemma 2, Lemma 4 = LR16 Cor. 1.4, Prop. 6, Prop. 8; [AY-3 §3.5]). [AZ-1]: VALID, 0.92, for (e)(I) and for each of the eight (e)(III) configurations, with every canonical input reproduced by an independent implementation (`az1-ay3-reimpl.out` P2–P3, lines 146–255; P3, lines 250–255, is an independent Burnside count of the pair classes). **Verified (working level).** *For (e)(I) and for each of the eight (e)(III) configurations, Ni(𝒞) is a single B_{N′}-orbit (N′ = 12, resp. 11).*

**COMPUTED inputs** (`ay3-e-we8mu8-components.out` P2):
- (i) completeness of the pair enumeration;
- (ii) the good pair classes form one class under the moves m and p between good classes;
- (iii) every non-good pair class is certified by Lemma 4.6 after finitely many rounds.

Only termination and well-foundedness are used in (iii). [AY-3] wrote "within two rounds". For the synchronous procedure it describes, [AZ-1] needs 4, 3, 3, 2, 2 rounds for I, III-A, III-B, III-C, III-D, while a sequential ordered pass needs 2 (§8, item 6).

| problem | configurations | pair classes | good | good classes (under m, p) | not good | escaped (A) / (B) / (C), order-dependent | not escaped |
|---|---|---|---|---|---|---|---|
| I | (e)(I) | 39 248 | 27 008 | 1 | 12 240 | 1465 / 10 696 / 79 | 0 |
| III-A | L₁+A, L₂+A | 113 688 | 93 460 | 1 | 20 228 | 8126 / 12 015 / 87 | 0 |
| III-B | L₁+B, L₂+B | 453 648 | 402 068 | 1 | 51 580 | 6533 / 45 026 / 21 | 0 |
| III-C | L₁+C, L₂+C | 151 584 | 133 990 | 1 | 17 594 | 2156 / 15 415 / 23 | 0 |
| III-D | L₁+D, L₂+D | 151 584 | 133 990 | 1 | 17 594 | 2147 / 15 406 / 41 | 0 |

The numbers are from [AY-3 §3.5]. [AZ-1] reproduced every column exactly (`az1-ay3-reimpl.out` P2, lines 146–249) except the (A) / (B) / (C) split, which depends on the order in which classes are processed. For example, [AZ-1]'s sequential split for I is 1462 / 10 705 / 73.

The problems III-C and III-D are isomorphic: w ↦ −w, u₀ ↦ −u₀ maps one to the other, since D = −C and C₈ = −C₈. [AZ-1] obtains identical data for both, including the per-round splits (line 249). [AY-3]'s splits for them nevertheless differ, because they depend on the processing order.

*Proof.*
1. Bring T ∈ Ni(𝒞) to normal position and anchor its pair. If the pair class is good, T lies in the node of Lemma 4.4.
2. Two good classes joined by a move m or p lie in one orbit, since Lemma 4.4(3) supplies the tuple (S₁, S₂, r, r, …) to which the move applies. By (ii), all good nodes lie in one orbit 𝔒.
3. By (iii) and Lemma 4.6, by induction on the certification order, every T with a non-good pair class lies in 𝔒.
4. Ni(𝒞) ≠ ∅ (§4.8). ∎

### 4.8 Certificates for (e) (COMPUTED; `ay3-e-we8mu8-components.out` P4, lines 171–184; `az2-e2-components.out` P8, lines 235–240)

| configuration | tuple | γ | τ | B2 | B1 | note |
|---|---|---|---|---|---|---|
| (e)(I) | 101 | T_[1,4]^4 T_[4,9]^8 | −16 − 12√2 | holds | holds | † |
| (e)(I) | 102 | T_[2,9]^8 T_[6,11]^24 | −22 + 12√2 | holds | n/a | † |
| (e)(III) L₁+A | 401 | T_[1,4]^24 T_[4,10]^24 | −52 + 36√2 | holds | holds | † |
| (e)(III) L₁+B | 501 | T_[1,5]^24 T_[3,6]^2 | −16 − 9√2 | holds | n/a | † |
| (e)(III) L₁+C | 601 | T_[3,7]^8 T_[6,10]^24 | −4 + 3√2 | holds | holds | † |
| (e)(III) L₁+D | 701 | T_[1,2]^1 T_[2,4]^24 | −10 + 6√2 | holds | holds | † |
| (e)(III) L₂+A | 801 | T_[1,4]^8 T_[2,5]^8 | −4 − 4√2 | holds | holds | † |
| (e)(III) L₂+B | 901 | T_[2,5]^24 T_[5,9]^8 | −4 − 3√2 | holds | holds | † |
| (e)(III) L₂+C | 1001 | T_[1,7]^3 T_[6,10]^8 | −10 − 6√2 | holds | holds | † |
| (e)(III) L₂+D | 1101 | T_[2,8]^24 T_[4,10]^10 | −40 − 21√2 | holds | n/a | † |
| (e)(II)+3780 | 201 | T_[2,4]^2 T_[4,9]^24 | −46 − 24√2 | holds | n/a | ‡ |
| (e)(II)+3780 | 202 | T_[3,5]^24 T_[5,8]^8 | −2 − 2√2 | holds | holds | ‡ |
| (e)(II)+3780 | 203 | T_[1,3]^18 T_[2,5]^8 | −22 + 12√2 | holds | n/a | ‡, new |
| (e)(II)+2240 | 301 | T_[1,4]^9 T_[2,6]^8 | −10 + 6√2 | holds | holds | ‡ |
| (e)(II)+2240 | 302 | T_[1,5]^8 T_[3,6]^8 | −8 + 7√2 | holds | holds | ‡ |
| (e)(II)+2240 | 303 | T_[2,4]^6 T_[4,10]^8 | −12 − √2 | holds | n/a | ‡, new |

**Notes to the table.**
- † The author's tuple [AY-3]. It was withheld from the referee [AZ-1], who rated it consistent, 0.80. The component was certified independently by [AZ-1] with its own tuples (see below).
- ‡ Tuples 201, 202, 301 and 302 are [AY-3]'s witnesses, reproduced by [AZ-2] with the same γ and τ (`az2-e2-components.out` lines 235, 236, 238, 239). Tuples 203 and 303 are new [AZ-2] tuples from a non-transitive pair class (lines 237, 240). These six tuples were withheld from the referee [BA-1], who certified four tuples of its own (§4.10).
- In the L₁+D row the block [1,2] has product 1, so T_[1,2]^1 fixes the tuple. γ is a stabilizer braid, and the certificate is computed for it as printed [AY-3 §5].
- [AX-1] certified a further 22 (e) witness tuples, two per configuration (`ax1-q2-certificates.out`; [AX-1 §5.1]). By Theorems 4.7 and 4.10 they lie in the unique components.
- No representative failed: there is no `NOCERT` line.

**Independent certificates [AZ-1]** (COMPUTED). The referee [AZ-1], who did not see the tuples above, certified ten tuples of its own construction: two for (e)(I) and one for each (e)(III) configuration. For each:
- H¹_par was computed by [AZ-1]'s own cocycle code (Z¹_par / B¹ / H¹_par = 14 / 8 / 6);
- Chevalley–Weil Hodge numbers are (3,3);
- a stabilizer braid γ is asserted to fix the tuple;
- σ(P₀) ≠ P₀, and test B2 holds;
- B1 holds on six of the ten.

(`az1-ay3-reimpl.out` lines 257–511; [AZ-1 §4.7], VALID 0.96.) With Theorem 4.7, each of the nine components carries a Theorem A certificate independently of the author's tuples.

### 4.9 Proposition 4.9 (Proposition AY)

**Proposition 4.9** (Proposition AY; PROVED; CONDITIONAL on the conditions listed below; [AY-3 §6] with its erratum; [AZ-1 Part 5]).
1. **(e)(I)** [L₁, L₂, R¹⁰]: there is no descended source of maximal period dimension 9. The divisor case is not claimed. [AZ-1]: VALID as a CONDITIONAL statement, 0.88; verified (working level).
2. **(e)(III)**, each of the eight configurations: there is no descended source with period image of dimension ≥ 8. [AZ-1]: VALID as a CONDITIONAL statement, 0.88; verified (working level).
3. **(e)(II)**: see Proposition 4.11.

Conditions:
- (C1) and (C2) of §3.5;
- **(C3′)** the cited DL24/LR16 results — computer-assisted for E₈ in [LR16] and [BGRW17], with uniform proofs in [WY23]; [Weg17] not fetched;
- **(C4′)** the pair-graph computation, implemented twice ([AY-3]; [AZ-1], with the same proof architecture);
- **(C5′)** the correctness of GAP 4.14.0 and python-flint 0.6.0.

### 4.10 (e)(II): one component each

Source: [AZ-2 §§1–4]. This subsection summarizes the argument; the proofs are in [AZ-2] (PROVED-ELSEWHERE).

**Review status** ([BA-1]).

*How the review was done.* [BA-1] reviewed [AZ-2] blind, from a packet without the [AZ-2] script, its output or any earlier review. It reimplemented the argument independently and exactly (`ba1-az2-reimpl.py`), with:
- its own anchor u₀, data structures and canonical forms;
- its own stuck-subgroup search, checked against a naive search;
- its own cocycle code.

There were three runs with different hash seeds, all byte-identical.

*What was reproduced* (`ba1-az2-reimpl.out`):
- 39 248 pair classes (with a Burnside check), split 34 064 / 5184 into 54 / 65 W-classes of x′ (lines 22–24);
- the per-class fibre data, the stuck vertices and the stuck subgroups W′ (lines 33–149);
- 34 064 / 34 051 active pair classes, with one class of giant parts (lines 165–166);
- 1718 / 3108 D-stuck triples, all escaping, with the split 1628 good + 90 ok-only for 3780 (lines 169–174);
- all non-active pair classes entering OKP, both with [BA-1]'s own rule set and with exactly the six rules of [AZ-2 §2.6] (lines 176–200).

*Verdicts.*
- Lemma 2.3 VALID (conditional) 0.92; Lemma 2.4 (the reduction to the 54 x′-classes) VALID 0.93; Lemma 2.5 VALID 0.90; Lemmas 2.6 and 2.7 VALID 0.95.
- The rules pair / hyp / gen / gen6 / cmove / D VALID, 0.93 / 0.95 / 0.93 / 0.92 / 0.93 / 0.90.
- Theorem 4.10 VALID, conditional, 0.90 for each configuration.
- No item is FALSE.

*Five repairable gaps, handled in this version:*
- F1, the reflections of G″: proved in §1.3.
- F2, the Inn lemma: Lemma 3.1 (L3).
- F3: the search of [AZ-2] Lemma 2.5 must also check that each subgroup it produces has all its reflection lines in the non-escaping set; stated below.
- F4, the factorization of the period map through the 8-dimensional Hurwitz space: now part of (C1), §3.5.
- F5, Galois twists of U: §1.6.

*Further observations of [BA-1].*
- Rule D of [AZ-2 §2.6] was never needed in its runs. The numbers of rounds depend on the schedule: 3 / 2 with its own rules, and 7 / 3 with the note's rules and D used lazily.
- The anchor statistics of the [AY-3] table below occur for exactly one x′-class in each configuration.
- [AZ-2]'s unverified development remark on the stuck subgroups is confirmed for 3780 and fails for 2240:
  - for 3780 the stuck W′ (D₆+2A₁, D₄+4A₁, 2A₃+2A₁) consist of reflections commuting with c;
  - for 2240 the stuck W′ (E₆+A₂, A₅+A₂+A₁) do not;
  - in both cases c commutes with x′ (lines 150–162).

Hence Theorem 4.10 is **verified (working level), CONDITIONAL**.

**Why (e)(II) needs more than §§4.4–4.7.** In normal position (L₁, L₂, c, b₁, …, b₈), the block product y_c = (L₁L₂c)⁻¹ may be elliptic (ℓ = 8). Then the block need not contain a pair, and Lemma 4.4 does not apply. [AY-3 §4] analysed only the triples (Π₀, c) over one anchor pair class Π₀ (COMPUTED, `ay3-e-we8mu8-components.out` P3):

| configuration | triple classes | ℓ(y_c) distribution | good | classes of good triples | escaped (A)/(B)/(C) | undecided in [AY-3] | decided in [AZ-2] |
|---|---|---|---|---|---|---|---|
| (e)(II)+3780 | 3780 | {4: 110, 6: 2077, 8: 1593} | 3569 | 1 | 0 / 26 / 0 | 185 (ℓ = 8, not pqC) | 184 by criterion D; the last one escapes at pair level (`az2-e2-components.out` line 30, P6) |
| (e)(II)+2240 | 2240 | {6: 880, 8: 1360} | 1980 | 1 | 0 / 0 / 0 | 260 (ℓ = 8, not pqC) | all 260 by criterion D (line 32) |

[AZ-2] reproduces [AY-3]'s numbers over Π₀ exactly (P3).

**Definitions** [AZ-2 §1, §2.4].
- For a pair class v with representative w_v, put x′_v := (L₁L₂)⁻¹ = −(w_v u₀)⁻¹ ∈ W. For c in the special class K_s (s = 3780 or 2240), put y_c := c⁻¹x′_v, the product of the block. Then det c = det x′_v = 1, so ℓ(y_c) ∈ {0, 2, 4, 6, 8}.
- v is *transitive* if ⟨w_v, u₀⟩ is transitive on the 120 reflection lines; −1 ∈ W fixes every line.
- The fibre F_v(c) is the set of Nielsen tuples (ζ₈w_v, ζ₈³u₀, c, b₁, …, b₈).
- c is a *good vertex* (for v) if y_c is pqC; for ℓ(y_c) = 8 this means quasi-Coxeter.
- A transitive pair class is *active* if its fibre has a good vertex. Its *giant part* is the set of tuples over its largest class of good vertices under the fibre moves σ₃^{∓2}, which replace c by rcr and by (cr)c(cr)⁻¹.
- 𝔒 is a fixed orbit containing a certified witness tuple. OKP is the set of pair classes all of whose Nielsen tuples lie in 𝔒. "c is ok for v" means F_v(c) ⊂ 𝔒.
- A triple (v, c, W′) is *D-stuck* if:
  - ℓ(y_c) = 8;
  - W′ = ⟨b⟩ for a block b ∈ Red_T(y_c);
  - no reflection of W′ has an escaping move.

**Summary of the method** [AZ-2 §2] (PROVED-ELSEWHERE).
- **One fibre problem per W-class of x′** (AZ-2 Lemma 2.4). If v is transitive:
  - every tuple over v generates G″;
  - a pair in the block can be conjugated to any reflection;
  - the moves that keep the pair class do not involve w_v or u₀ individually: Hurwitz moves inside the block and the fibre moves σ₃^{∓2}.

  Conjugation by g ∈ W carries the fibre problem over x′ to the one over gx′g⁻¹. So the fibres are solved once per W-class of x′: 54 classes for the 34 064 transitive pair classes, instead of about 1.5·10⁸ (3780) resp. 8.8·10⁷ (2240) triples (`az2-e2-components.out` line 22).
- **Inside a fibre.**
  - For ℓ(y_c) ≤ 6, every reflection can be brought to the front through an LR16 pair: escape rule (B).
  - For ℓ(y_c) = 8 (**criterion D**), the blocks with product y_c fall into classes according to the reflection subgroup W′ = ⟨b⟩ they generate. By [BGRW17, Cor. 1.3] (W′ finite) each W′ gives one Hurwitz orbit Red_{T′}(y_c). By DL24 Lemma 2 applied in W′, every reflection of W′ begins some element of Red_{T′}(y_c): y_c is elliptic, so its parabolic closure in W′ is W′. By DL24 Prop. 6 in W′, every element of Red_{T′}(y_c) generates W′.
  - A pruned search (AZ-2 Lemma 2.5) lists the W′ all of whose reflections fail to escape; these give the D-stuck triples. Each subgroup the search produces must also be checked to have all its reflection lines in the non-escaping set ([BA-1] F3; [BA-1]'s own search does this, and agrees with a naive search on all 13 stuck vertices).
- **Pair level** (AZ-2 Lemmas 2.6, 2.7 and §2.6).
  - Active pair classes are joined by the moves m, p, q.
  - The D-stuck triples (1718 for 3780, 3108 for 2240; at most 1 resp. 2 per fibre) escape by a pair move. The GAP conjugators used here are asserted.
  - The remaining pair classes are treated one (pair class, c) at a time: the 5184 non-transitive pair classes, and for 2240 also the 13 transitive pair classes whose x′-class has no good vertex. These are about 1.96·10⁷ resp. 1.16·10⁷ cases.
  - Each case uses one of six escape rules, each proved in [AZ-2 §2.6]. Write H_c = ⟨w_v, u₀, c⟩ and Bad(c) for the set of non-escaping reflection lines.
    - *pair* (ℓ(y_c) ≤ 6): every H_c-orbit on lines contains an escaping reflection. A pair of the block can then be replaced by an escaping one.
    - *hyp* (ℓ(y_c) = 8): Bad(c) lies in one root hyperplane β^⊥. Since the 8 block roots form a basis, some block entry escapes.
    - *gen*: ⟨H_c, Bad(c)⟩ is intransitive on lines. A generating tuple must then contain an escaping entry.
    - *gen6* (ℓ(y_c) ≤ 6): the same argument as *gen*, applied after the pair normal form of the block.
    - *cmove*: one of the moves m, p, q applied with c in position 3 gives an active pair class.
    - *D* (ℓ(y_c) = 8): every W′ = ⟨b⟩ with ⟨H_c, W′⟩ transitive contains a reflection outside Bad(c).
  - Finitely many rounds clear all cases (three in [AZ-2]'s procedure; only termination is used; lines 172–184).

**COMPUTED** (`az2-e2-components.out`):
- In every x′-class with a good vertex, the good vertices form one class (P4).
- The giant parts of the 34 064 resp. 34 051 active pair classes lie in one orbit (P5, lines 158–159).
- No D-stuck triple fails to escape (P6, lines 164–169).
- All 39 248 pair classes end in OKP (P7, lines 179, 184).

**Theorem 4.10** (AZ-2 Theorem 2.9; PROVED-ELSEWHERE from the COMPUTED P2–P7 and the CITED DL24 Lemma 2, Prop. 6, Prop. 8, Carter's Lemma 3 (via DL24 Prop. 7), LR16 Cor. 1.4, [BGRW17] Thm 1.1, Thm 1.2 and Cor. 1.3; [BA-1]: VALID, conditional, 0.90 for each configuration; **verified (working level)**). *For each of (e)(II)+3780 and (e)(II)+2240, Ni(𝒞) is a single B₁₁-orbit.*

**Certificates** (COMPUTED, `az2-e2-components.out` P8, lines 235–240). Three tuples per configuration, all certified by B2 (table in §4.8); B1 holds on 202, 301 and 302.

Independently, [BA-1] certified four tuples of its own, two per configuration (one from a transitive and one from a non-transitive pair class). For each it computed:
- H¹_par with its own cocycle code (Z¹_par / B¹ / H¹_par = 14 / 8 / 6);
- the Chevalley–Weil Hodge numbers (3,3) for every a ∈ (Z/24)^×;
- a stabilizer braid γ, asserted to fix the tuple;
- P₀, σ(P₀) and 𝒩.

B2 holds on all four tuples, and B1 holds on three of them (`ba1-az2-reimpl.out` lines 206–255; [BA-1 §4.7], VALID 0.92). So each (e)(II) component carries a Theorem A certificate independently of the [AZ-2] tuples.

**Proposition 4.11** (Proposition AZ-2; PROVED-ELSEWHERE [AZ-2 §5], with two conditions added after [BA-1]. [BA-1]: as stated in [AZ-2], GAP (repairable: conditions F4 and F5 missing); with them, VALID as a CONDITIONAL statement, 0.85. Verified (working level)). *For each of the two (e)(II) configurations there is no descended source with period image of dimension ≥ 8 (= N′ − 3, rStation 115's (H3) level).*

It is CONDITIONAL on:
- (C1) and (C2) of §3.5;
- the cited inputs:
  - [BGRW17] Thm 1.1 is proved case by case and partly by computer (E₆–E₈, F₄, H₃, H₄);
  - its Cor. 1.3 also uses [Dye90, Thm 3.3] (not fetched);
  - LR16 Cor. 1.4 is computer-assisted, with a uniform proof in [WY23];
- the arguments of [AZ-2 §2] (blind-reviewed VALID by [BA-1]) and their computation, implemented twice ([AZ-2]; [BA-1], independently);
- (F4) the factorization of the period map through the 8-dimensional Hurwitz space, which is part of (C1);
- (F5) U is the representation of §1.3 or a Galois twist of it (§1.6);
- the correctness of GAP 4.14.0 and python-flint 0.6.0.

---

## 5. Theorem 5.6 (Theorem 6): the discriminant restriction and the integral inert-prime screen

This section reproduces [AX-2 §§2–5, §8] with the corrections listed in §5.8 folded in.

**Conventions** [AX-2 §2.2].
- For a K-Hermitian space (W_K, h_K) of signature (3,3), put δ_K := (−1)³ det h_K ∈ Q^×_{>0}/N(K^×), and S(δ) := {p : (δ, −2)_p = −1}. The class δ_K is split iff δ_K ≡ 1.
- For the F-Hermitian space, put δ_F := (−1)³ det h_F ∈ F⁺^×/N_{F/F⁺}(F^×).
- In both cases h = ε·S, with S the cup form and ε purely imaginary. Changing ε or rescaling the form changes det by a sixth power or by a square of an element of F⁺, i.e. by a norm.

**Setting for this section.**
- A descended source as in §1.1, with B = P¹ and B′ ≅ P¹.
- (H2) is assumed, including that V is realized over K (§1.1).
- G is replaced by its image in GL(V).
- The Weil space is W_K = H¹_par(B°, 𝕍_K), with h_K = √−2·S_K built from a G-invariant positive definite K-Hermitian form h_V.
- No dimension condition (H3) is used.

### 5.1 Proposition 5.1 (the restriction map)

**Proposition 5.1** ([AX-2 §3] Prop. 1; PROVED; [AY-2]: VALID 0.95 for (1)–(2), 0.92 for (3); COMPUTED on all primes < 400 and all 1824 squarefree x ≤ 3000, `ay2-ax2-reimpl.out` O4–O16). Let res: Q^×/N(K^×) → F⁺^×/N_{F/F⁺}(F^×) be induced by Q ⊂ F⁺. It is well defined, since N_{K/Q} = N_{F/F⁺} on K.
1. For x ∈ Q^×: res(x) = 1 iff x > 0 and v_p(x) is even for every prime p ≡ 7 mod 8.
2. Equivalently, for x > 0: res(x) = 1 iff S(x) ⊂ {2} ∪ {q ≡ 5 mod 8}. So ker res consists of the split class and the classes carried by primes ≡ 5 mod 8, such as [5], [13], [29], [65].
3. Im res is the group of σ-invariant classes.

*Proof.* Since F = F⁺(√−1) and F/F⁺ is cyclic, x ∈ F⁺^× is a norm iff (x, −1)_w = 1 at every place w of F⁺ (Hasse norm theorem; CITED).
- *(1), "if".* The norm group is multiplicative, so it suffices that the generators have trivial image. Primes p ≢ 7 mod 8 have trivial image:
  - 2 = N(1 + i);
  - p ≡ 1 mod 4 is a norm from Q(i);
  - p ≡ 3 mod 8 is a norm from K;
  - and N_{F/F⁺} restricts to these norms.
  For p ≡ 7 mod 8, p² = N(p).
- *(1), "only if".* A prime p ≡ 7 mod 8 splits in F⁺ (2 is a square mod p), with F⁺_𝔭 ≅ Q_p and (x, −1)_𝔭 = (−1)^{v_p(x)(p−1)/2} = (−1)^{v_p(x)}. A negative x has symbol −1 at both real places.
- *(2).* For p ≡ 5, 7 mod 8, −2 is a nonresidue, so (x, −2)_p = (−1)^{v_p(x)}. For p ≡ 1, 3 mod 8 the symbol is 1. The prime 2 is fixed by the product formula.
- *(3).* res(x) is σ-invariant. At odd places of F⁺ not above p ≡ 7 mod 8 the residue field has order ≡ 1 mod 4, so every symbol is 1. A class is therefore determined by its symbols at ι₁, ι₂, at the places above p ≡ 7 mod 8, and at (√2), the last being fixed by the product formula. A σ-invariant class has the same symbols as res(±∏p) for suitable p ≡ 7 mod 8, hence equals it by the Hasse norm theorem. ∎

### 5.2 Lemma 5.2 (comparison)

**Lemma 5.2** ([AX-2 §4] Lemma 2; PROVED; [AY-2]: VALID 0.85; step 3 checked on paper only). Let a descended source of type (d), (e) or (f) be given, and let s be any point of its parameter space. Then there are:
- a tuple T(s) of the Nielsen class 𝒞 in our matrix model of G″;
- an F-linear isomorphism (W_K(s) ⊗_K F, h_K ⊗ 1) ≅ (H¹_par(P¹ ∖ {N′ points}, 𝕃_{T(s)}), c·h_F(T(s))), with c ∈ F⁺ totally positive.

Consequently **res(δ_K(s)) = [δ_F(T(s))]**, at every point and for every source dimension, including N′ = 12 divisors.

*Proof.*
1. *U′ is realized over F.* The central idempotent e of U′ has coefficients in Q(χ_{U′}) = F. U′ has multiplicity dim End_G(V) = 1 in Res_H V (Frobenius reciprocity, V absolutely irreducible). So e·(V_K ⊗ F) is an F-form of U′. No Schur-index hypothesis on U′ is needed.
2. *Orthogonal induction.* V_F = ⊕_{x ∈ G/H} x·U′_F. The induced form Ind(h_V|_{U′_F}) is G-invariant. Invariant sesquilinear forms on V_F form a 1-dimensional space, so it is a scalar multiple of h_V ⊗ F. Both forms restrict to h_V|_{U′_F} on the summand U′_F, so the scalar is 1, and the summands are h_V-orthogonal.
3. *Shapiro with forms.* Let π: B′° → B° be the finite étale map. Then 𝕍_F = π_*𝕌′_F, with h_V the fibrewise orthogonal sum.
   - π_* = π_! identifies H¹, H¹_c and the parabolic parts.
   - The cup product on B composed with the trace equals the cup product on B′, since integration of the trace over B equals integration over B′.
   - Points of B′ with trivial U-monodromy may be filled in, because H¹_par = H¹(B′, j_*𝕌′).
   - These are standard topological facts, not fetched.
4. *Base change* K → F is compatible with H¹_par and with the forms.
5. *Transport to the model.* By the identification of (G″, U, 𝒞) with a Table-1 configuration (rStation 115 Theorem 3, CLAIMED), U′ and our U are F-forms with the same character, hence F-isomorphic via some ψ.
   - The monodromy of 𝕌′_F, conjugated by ψ, is a generating product-one tuple T(s) of class multiset 𝒞. It generates because C° → B′° is a connected H-cover.
   - ψ_*h_{U′} = c·H₀ with c ∈ F⁺^×. c is totally positive, because h_V is positive definite at both embeddings of K and these cover all embeddings of F; in any case c⁶ is a norm.
   - A possible Galois twist in the identification is harmless, since Theorem 5.4 uses only Galois-stable properties [AY-2 §4.3].
6. *Determinants.* With the same ε on both sides, det_F(h_K ⊗ 1) = det_K(h_K). A change of F-basis multiplies the determinant by a norm, and c contributes c⁶. ∎

*Remarks.*
- [δ_F] is constant along Hurwitz components, since braid moves act by isometries. This is COMPUTED as invariance under 30 random moves [AX-2 R3], and as an exact isometry under a move [AY-2 §4.1].
- res(δ_K) is σ-invariant. So a component with σ-non-invariant [δ_F] would carry no descended source; this never occurs here (Theorem 5.4).

### 5.3 Proposition 5.3 (integral lemma)

**Proposition 5.3** ([AX-2 §5.1] Prop. 3; PROVED; [AY-2]: **VALID 0.9**). [AY-2] ran a mod-𝔏 test at ℓ = 7 and ℓ = 23 on 88 reductions (`ay2-ax2-reimpl.out` O187–O191) and showed that hypothesis (a) is necessary (O192–O193). Let:
- F be a CM field with conjugation c, and 𝔏 a prime of F with c(𝔏) = 𝔏 and residue field k of odd characteristic ℓ;
- O = O_{F,(𝔏)}, Λ = O^u, and H₀ ∈ GL_u(O) Hermitian;
- T = (g₁, …, g_r) ∈ GL_u(O)^r be H₀-unitary with g₁⋯g_r = 1.

Assume:
- **(a)** ℓ ∤ ord(g_i) for every i;
- **(b)** ⟨T⟩ has no nonzero fixed vector in k^u.

Then the parabolic lattice H¹_par(Λ) = {cocycles with c(γ_i) ∈ (1 − g_i)Λ}/{coboundaries} has the following properties:
- it is O-free of rank Σ r_i − 2u, where r_i = rk(1 − g_i);
- it commutes with reduction mod 𝔏 and with ⊗F;
- the cup form S has unit Gram determinant on an O-basis.

Consequently, in any F-basis, det S ∈ O^×·N_{F/F⁺}(F^×); and if 𝔭 = 𝔏 ∩ F⁺ is inert in F/F⁺, then v_𝔭(det S) is even.

*Proof.* Write Q_i = g₁⋯g_{i−1}, φ(u_•) = Σ Q_i u_i on ⊕(1 − g_i)Λ, and β(x) = ((1 − g_i)x)_i (genus-0 cocycle model).
1. *Splitting.* With m = ord g_i ∈ O^×, e_i = m⁻¹Σ_k g_i^k is an integral idempotent, and Λ = Λ^{g_i} ⊕ (1 − g_i)Λ, the second summand free of rank r_i. From (1 − g)Σ_{k<m}(k+1)g^k = Σ_k g^k − m, the map 1 − g_i is invertible on (1 − g_i)Λ. Reduction preserves the splitting and the ranks. This step uses (a).
2. *φ is surjective over E ∈ {k, F}.* Suppose y is H₀-orthogonal to every Q_i(1 − g_i)E^u. Unitarity gives Q_{i+1}⁻¹y = Q_i⁻¹y for all i, so y is fixed by all g_i, and y = 0 by (b). β is injective by (b).
3. *Freeness and base change.* By Nakayama φ is surjective, Z_Λ = ker φ is a free direct summand of rank Σ r_i − u, and β is split injective. So H¹_par(Λ) is free of rank Σ r_i − 2u and commutes with base change.
4. *Topology.* The cocycle condition is the kernel of H¹ → ⊕_i H¹(∂_i), i.e. the image of H¹_c → H¹, over any coefficient ring. The cup pairing is O-valued and reduces mod 𝔏 to the cup pairing over k.
5. *Nondegeneracy over k.* Let L = k^u and L^∨ its dual. By Poincaré duality with local coefficients over a field (standard, not fetched), the cup products H¹_c(L) × H¹(L^∨) → k and H¹(L) × H¹_c(L^∨) → k are perfect. The maps j: H¹_c(L) → H¹(L) and j^∨: H¹_c(L^∨) → H¹(L^∨) are adjoint: ⟨ã, j^∨b̃⟩ = ⟨jã, b̃⟩. Now let a = jã ∈ H¹_par(L) be orthogonal to H¹_par(L^∨) = Im j^∨. Then ⟨jã, b̃⟩ = 0 for every b̃ ∈ H¹_c(L^∨), so jã = 0 by perfectness, i.e. a = 0.
6. *Change of basis* multiplies det by N_{F/F⁺}(det A); for 𝔭 inert, v_𝔭(N(a)) = 2v_𝔏(a). ∎

Hypothesis (a) **cannot be dropped**. For the two Q(i), W(E₈)·μ₄ classes of local order 12, the prime 3 (inert in Q(i)) divides the order. There the ranks are not preserved mod 3, dim H¹_par(F₉⁸) = 5 ≠ 6, and v₃(δ) is odd (COMPUTED, [AY-2 §4.4], O192–O193).

### 5.4 Theorem 5.4 (δ_F is trivial on every component)

**Theorem 5.4** ([AX-2 §5.2] Theorem 4, as corrected; PROVED; [AY-2]: **VALID 0.9**). Let T be any generating product-one tuple of G″ in a Table-1 configuration of (d), (e) or (f), on any Hurwitz component. Then [δ_F(T)] = 1 in F⁺^×/N(F^×).

*Proof.* We go place by place over F⁺, writing ℓ for the residue characteristic.
- *Real places.* The configurations are balanced: h^{1,0}(U^t) = 3 for every Galois conjugate (COMPUTED for all 21 multisets, [AX-2 R1], [AY-2] O65). By the Hodge–Riemann relations (standard, not fetched), iS has signature (3,3) at ι₁ and ι₂, so (−1)³ det(iS) > 0 there.
- *Odd places not above ℓ ≡ 7 mod 8.* N𝔭 ≡ 1 mod 4, so −1 is a local square and the symbol is 1.
- *Places 𝔭 above ℓ ≡ 7 mod 8.* Frob_ℓ acts on Q(ζ₈) as complex conjugation, so 𝔭 is inert in F, and 𝔏 = 𝔭O_F is c-stable. Apply Proposition 5.3 with Λ = O_{F,(𝔏)}^u:
  - *integrality:* the generators have entries in Z[ζ₈, ½] for G₃₁·μ₈ and M·μ₄; W(E₈)·μ₈ is integral in root coordinates;
  - *unimodularity:* H₀ = I for (d), (f), and H₀ = C (det C = 1) for (e);
  - *(a):* every special class of Table 1 has order dividing 24 (COMPUTED, [AY-2] O66), and reflections have order 2; ℓ ≥ 7 is prime to these;
  - *(b):* a vector v fixed by the reflection s_a in a root a satisfies H₀(a, v) = 0, because s_a v = v − (2/H₀(a,a))·H₀(a,v)·a and 2/H₀(a,a) is a unit at the odd prime ℓ. **Only the following roots are used:** the reflections in e₁, …, e₄ (H₀(a,a) = 1), which lie in G₃₁ and in W(F₄), and the reflections in the simple roots of E₈ (H₀(a,a) = 2, Gram matrix C). These roots form a basis with unimodular Gram matrix (I, resp. C), so a vector of k^u fixed by all of them is 0. As T generates G″, which contains these reflections, (b) holds.

  Hence v_𝔭(δ_F) is even, and the symbol (−1)^{v_𝔭(δ_F)(N𝔭−1)/2} equals 1.
- *Dyadic place (√2).* The product formula forces the symbol 1. ∎

*Remarks.*
- For (d) and (f), no prime ≡ 7 mod 8 divides |G″|, so any generating balanced tuple suffices.
- For (e), 7 divides |W(E₈)|, and the Table-1 restriction that special local orders divide 24 is **genuinely used** [AY-2 §5, condition 3].
- The theorem makes component censuses unnecessary for the discriminant question.
- On the computed witnesses all classes are trivial: 42 tuples [AX-2 §6.3], and 42 independent tuples in [AY-2] (O73–O135, O208).

**What Theorem 5.4 does and does not say about primes ≡ 7 mod 8.** It forces only an **even valuation** of δ_F at the places above ℓ ≡ 7 mod 8, up to N(F^×). In an arbitrary F-basis, det S changes by N(det A); taking det A = 3 + √2 (norm 7) makes the prime above 7 appear with exponent 2 [AY-2 §4.5]. That no prime ≡ 7 mod 8 appears in the computed determinant tables ([AX-2 §6.3]; [AY-2] O181, O191) is a property of the chosen bases, not a consequence of Theorem 5.4.

### 5.5 Proposition 5.5 (the K-side screen)

**Proposition 5.5** ([AX-2 §5.3] Prop. 5; PROVED; [AY-2]: **VALID 0.87**, with the Brauer step written out from fetched lecture notes [AY-2 §4.6]). Let (G, V, B = P¹) be any source over K, with:
- V absolutely irreducible and realized over K;
- |G| the order of the image of G in GL(V);
- q an odd prime inert in K (q ≡ 5, 7 mod 8) with q ∤ |G|.

Then v_q(δ_K) is even, so q ∉ S(δ_K).

*Proof.*
- Since q ∤ |G|, the reduction of a G-stable O_{K,(q)}-lattice Λ of V_K is absolutely irreducible. Indeed, by Brauer: |IBr_q(G)| = |Irr(G)|, the decomposition numbers are nonnegative, the decomposition matrix has full rank, and Σφ(1)² = |G|; together these force the decomposition matrix to be a permutation matrix (CITED).
- Every G-stable lattice is then q^jΛ (Nakayama). So Λ^# = q^kΛ, and q^k·h_V is unimodular on Λ. Rescaling h_V by a rational number changes δ_K by a sixth power.
- Condition (b) of Proposition 5.3 holds because the reduction is irreducible and nontrivial; (a) holds because local orders divide |G|.
- Proposition 5.3 over O_{K,(q)} (q inert, so c-stable) gives v_q(δ_K) even. Hence (δ_K, −2)_q = 1, as q is odd and unramified in K. ∎

### 5.6 Theorem 5.6 (Theorem 6)

**Theorem 5.6** (Theorem 6 of [AX-2 §5.4]; PROVED; [AY-2]: **VALID 0.85**; verified (working level) with the caveat of §0.1; CONDITIONAL on the conditions listed below). Let s be any point of a descended source of type (d), (e) or (f) over K = Q(√−2), on any Hurwitz component and of any period dimension. Then:
- res(δ_K(s)) = 1, so S(δ_K(s)) ⊂ {2} ∪ {q ≡ 5 mod 8} (Lemma 5.2, Theorem 5.4, Proposition 5.1);
- moreover S(δ_K(s)) ⊂ {2} ∪ {q ≡ 5 mod 8 : q ∣ |G|} (Proposition 5.5).

In particular every class involving a prime ≡ 7 mod 8 (for example [7], [23], [31], [35]) is excluded on every component and in every source dimension, while [5], [13], [29], [65] are not excluded.

**Which primes q ≡ 5 mod 8 remain possible.**
- For (d) and (e), 5 divides |G″|, which divides |G|: G″ = H/K₀ is a quotient of H ≤ G, and the image of H in GL(V) still surjects onto G″. So q = 5 is never excluded by Proposition 5.5.
- For (f), |G″| = 2⁹·3², and a nonsplit class needs some q ≡ 5 mod 8 to divide |G|, through K₀ or through the monodromy group of B′ → B.
- Split versus [5] (or [13], …) is **not determined**: by Proposition 5.1, all elements of ker(res) give the same F⁺-class.

**Conditions** [AY-2 §5]:
1. genus-0 data: B = P¹, V = Ind_H^G U′, B′ = C/H ≅ P¹ (genus 0), N′ branch points;
2. (H2): V absolutely irreducible with Q(χ_V) = K and V realized over K (§1.1);
3. the configuration (G″, U, 𝒞) is a Table-1 configuration of rStation 115 Theorem 3 (CLAIMED); for (e) the restriction that special local orders divide 24 is genuinely used;
4. standard topology, not fetched: Poincaré duality with local coefficients over a field, Shapiro/transfer compatibility of cup products, and the Hodge–Riemann signatures (the latter corroborated numerically);
5. hypothesis (a) of Proposition 5.3 is necessary in general (§5.3).

The short form "split, or nonsplit only at primes q ≡ 5 mod 8 that divide |G|" leaves the prime 2 implicit; the displayed statement is the precise one [AY-2 §4.7].

### 5.7 Proposition 5.7 and the local monodromy on B (CONDITIONAL)

**Order formula** (PROVED [AX-2 §8]; [AY-2 §4.8]: VALID). Let p ∈ B have local monodromy g with cycles of lengths e_j on G/H; these are the ramification indices of B′ → B over p. Suppose g^{e_j} acts on the summand x_jU′ as the U-local monodromy u_j, of order o_j (o_j | 24 or o_j = 1). Then ord(g on V) = lcm_j(e_j·o_j), and the eigenvalues of g are the e_j-th roots of those of u_j.

**Proposition 5.7** ([AX-2 §8] Prop. 5′; CONDITIONAL; [AY-2]: VALID as a conditional statement, 0.85). Let q ≡ 5 mod 8, and assume:
- **(Λ1)** V_K has a G-stable O_{K,(q)}-lattice on which a rational multiple of h_V is unimodular;
- **(Λ2)** that lattice has no G-invariants mod q.

Then q ∈ S(δ_K) requires some V-local order divisible by q. Since o_j | 24 and q ≥ 5, this means a ramification index of B′ → B divisible by q. Scope: B = P¹, with B′ → B arbitrary (non-Galois allowed).

*Proof.* This is the contrapositive of Proposition 5.3 over O_{K,(q)}, using the order formula. ∎

**Counts** (COMPUTED [AX-2 Part 5]; reproduced by [AY-2] with explicit genus-0 transitive permutation tuples, O201–O205; checked again by [BA-2]).
- N_B ≥ 11 on B = P¹, since the parameter space, of dimension N_B − 3, must have dimension ≥ 8 by (H3).
- **N_B ≤ b + N′/2**, where b is the number of branch points of B′ → B: rStation 75 Lemma 7.1 as quoted in rStation 115 §2.4 (CLAIMED).
- Riemann–Hurwitz gives b ≤ 2n − q for a cover of degree n with a point of type (q, 1^{n−q}).

So a point of type (q, 1^{n−q}) is possible at degree n = 6 (q = 5) and n = 7 (q = 7) for N′ = 11, and at n = 5 and n = 7 for N′ = 12. Whether such covers carry the required (G, H, V) is OPEN. The prime 7 is excluded by Theorem 5.6 regardless of ramification.

**Relation to Severn's screen** (HEURISTIC reading [AX-2 §8]). Severn's prediction "split unless the induced local monodromies acquire orders divisible by 5 or 7" [SevernTransfer], which is stated without proof according to [AX-2], becomes the following for genus-0 descended data of types (d), (e), (f):
- the 7-part is split regardless (Theorem 5.6, under the conditions of §5.6);
- a prime q ≡ 5 mod 8 needs q | |G| (Proposition 5.5, which assumes V realized over K);
- under (Λ1)–(Λ2), q also needs a ramification index of B′ → B divisible by q (Proposition 5.7, CONDITIONAL);
- nothing in the counts forbids such an index (OPEN).

**Validations** (COMPUTED; [AX-2 §9], [AY-2 §4.9], VALID 0.85–0.9).
- **(V1)** G_F over Q(√−2). rStation 75 v2 Theorem C claims (CLAIMED) that "every balanced family in every genus has split discriminant".
  - All witnesses are split.
  - Proposition 5.5 proves splitness for every G_F family over P¹, since |G_F| = 2⁸·3² has no inert prime of K.
  - The "every genus" part is not shown.
- **(V2)** Q(i), W(E₈)·μ₄ with order-12 points: the two |C| = 288 classes give δ ≡ 3 (S = {2, 3}); the other eight are split.
- **(V3)** The four balanced order-4/8 classes are split, as Proposition 5.3 predicts.

### 5.8 Corrections incorporated

The text of §§5.4 and 5.7 incorporates three repairable gaps found by the referee [AY-2] (§3 items 6a, 6b, 10; §4.5, §4.8) in the source note [AX-2]. They are recorded in an erratum appended to [AX-2]; the historical text of [AX-2] is unchanged.
1. **Roots used in condition (b) of Theorem 5.4** ([AY-2] item 6a, confidence 0.95, cosmetic).
   - [AX-2 §5.2] stated "H₀(a,a) ∈ {1, 2}" for the roots. This is false for the 32 G₃₁ roots (1, iᵃ, iᵇ, iᶜ), which have H₀(a,a) = 4.
   - The argument uses only the reflections in e₁, …, e₄ (for G₃₁ and W(F₄)) and in the simple roots of E₈; §5.4 is stated that way.
   - For odd ℓ, 2/H₀(a,a) would be a unit for H₀(a,a) = 4 as well.
2. **Primes ≡ 7 mod 8 in the determinant tables** ([AY-2] item 6b, confidence 0.9). [AX-2 §6.3] stated "Primes ≡ 7 mod 8 never occur, as Theorem 4 requires". Theorem 5.4 forces only an even valuation at the places above ℓ ≡ 7 mod 8, up to norms. Their absence from the computed tables is basis-dependent, as §5.4 now says.
3. **The symbol b** ([AY-2] item 10, confidence 0.75). [AX-2 §8] used "N_B ≤ b + N′/2" without defining b. Here b is the number of branch points of B′ → B (rStation 115 §2.4); with this reading the minimal degrees are reproduced.

Version 2 also rewrites step 5 of the proof of Proposition 5.3: version 1 asserted that a lift pairs to zero "with all of H¹(L^∨)", which does not follow; the adjointness argument above is the correct one ([BA-2] fix 38). The correction of the round count of [AY-3] is in §4.7 and §8.

---

## 6. Status of the Q(√−2) descent list of rStation 115 Theorem 3

**Conditionality.**
- All rows are CONDITIONAL on rStation 115 Theorem 3 (CLAIMED) for their relevance.
- The Theorem A column is conditional on Theorem A v2 and Corollary C (INTERNAL; §0.6).
- "Discriminant" refers to Theorem 5.6 (verified (working level), with the caveat of §0.1; conditions in §5.6). It holds for every configuration, every component and every source dimension: δ_K is split, or S(δ_K) ⊂ {2} ∪ {q ≡ 5 mod 8 : q | |G|}.

| class | configuration | N′ | Hurwitz components | certificates | Theorem A consequence | review status | discriminant |
|---|---|---|---|---|---|---|---|
| (d) G₃₁·μ₈ | (I) [L, L, R¹⁰] | 12 | 1 ≤ n ≤ 5 | covering set of 5, all B2 | no maximal (9-dim) source; divisor case OPEN | verified ([AX-1] + [AY-1]) | Theorem 5.6; 5 ∣ \|G″\| |
| (d) | (II) c = (30; 0₂,½₂) | 11 | 1 ≤ n ≤ 2 | 2, all B2 | no (H3) source | verified | Theorem 5.6 |
| (d) | (II) c = (360; 0₂,½₂) | 11 | 1 ≤ n ≤ 3 | 3, all B2 | no (H3) source | verified | Theorem 5.6 |
| (d) | (II) c = (640; 0₂,⅓,⅔) | 11 | 1 ≤ n ≤ 3 | 3, all B2 | no (H3) source | verified | Theorem 5.6 |
| (d) | (II) c = (180; 0₂,¼,¾) | 11 | exactly 1 (Cor. 3.4) | 1, B2 | no (H3) source | verified; the count is by [AY-1] only (not independently reviewed) | Theorem 5.6 |
| (d) | (III) L′ = (1440; 0,¼,½,¾) | 11 | 1 ≤ n ≤ 2 | 2, all B2 | no (H3) source | verified | Theorem 5.6 |
| (d) | (III) L′ = (2880; 0,¼,½,¾) | 11 | exactly 1 (Cor. 3.4) | 1, B2 | no (H3) source | verified; count by [AY-1] only | Theorem 5.6 |
| (d) | (III) L′ = (720; 0,⅛,½,⅞) | 11 | 1 ≤ n ≤ 6 | 6, all B2 | no (H3) source | verified | Theorem 5.6 |
| (d) | (III) L′ = (720; 0,⅜,½,⅝) | 11 | exactly 1 (Cor. 3.4) | 1, B2 | no (H3) source | verified; count by [AY-1] only | Theorem 5.6 |
| (e) W(E₈)·μ₈ | (I) [L₁, L₂, R¹⁰] | 12 | exactly 1 (Theorem 4.7) | 2 (B2; B1 on 1) | no maximal (9-dim) source; divisor case OPEN | verified ([AY-3] + [AZ-1]: Theorem 4.7 VALID 0.92; own certificates 0.96) | Theorem 5.6; 5 ∣ \|G″\| |
| (e) | (III) L₁+A, L₁+B, L₁+C, L₁+D | 11 | exactly 1 each | 1 each (B2; B1 on 3) | no (H3) source | verified ([AY-3] + [AZ-1]) | Theorem 5.6 (uses local orders ∣ 24) |
| (e) | (III) L₂+A, L₂+B, L₂+C, L₂+D | 11 | exactly 1 each | 1 each (B2; B1 on 3) | no (H3) source | verified ([AY-3] + [AZ-1]) | Theorem 5.6 (uses local orders ∣ 24) |
| (e) | (II) + (3780; 0₆,½₂) | 11 | exactly 1 (Theorem 4.10) | 3 (B2; B1 on 1), plus 2 of [BA-1] | no (H3) source | verified ([AZ-2] + [BA-1]: Theorem 4.10 VALID 0.90; own certificates 0.92) | Theorem 5.6 |
| (e) | (II) + (2240; 0₆,⅓,⅔) | 11 | exactly 1 (Theorem 4.10) | 3 (B2; B1 on 2), plus 2 of [BA-1] | no (H3) source | verified ([AZ-2] + [BA-1]: Theorem 4.10 VALID 0.90; own certificates 0.92) | Theorem 5.6 |
| (f) M·μ₄ | single configuration | 11 | exactly 1 (Theorem 3.2) | witness tuples and [AY-1] tuples, B2 (and B1) | no (H3) source | verified ([AX-1] + [AY-1]) | Theorem 5.6; \|G″\| = 2⁹·3², so q ∣ \|G\| via K₀ or B′ → B |

Notes:
- "verified" means verified (working level), §0.1.
- In the (d) rows the certificates column refers to the [AY-1] covering set (single referee); the [AX-1] set of 279 tuples is also certified (§3.4).

---

## 7. What remains open

1. **The 8-dimensional divisor cases** of (d)(I) and (e)(I) (N′ = 12, period dimension 8, the (H3) threshold). Theorem A does not apply to a divisor, because the π₁-image of a divisor need not have finite index [at2 §4]. OPEN.
2. **The q = 5 / class [5] question.** Not decided.
   - Reported in [AY-3 §7] and not reproduced or independently reviewed here:
     - the U-lattices of (d) and (e) are absolutely irreducible modulo a prime above 5 (COMPUTED by the [AY-3] script for both groups, `ay3-e-we8mu8-components.out` P5);
     - condition (Λ2) of Proposition 5.7 holds for the induced lattice;
     - condition (Λ1) reduces to a Mackey double-coset condition, which is sufficient if the image of H ∩ gHg⁻¹ in G″ is all of G″.
   - OPEN:
     - (Λ1) for the unknown (G, H);
     - the existence of a cover B′ → B with a ramification index divisible by 5 carrying (d)/(e) data (degrees n = 6 for N′ = 11 and n = 5 for N′ = 12 are not excluded by the counts);
     - the 5-adic valuation of δ_K at such a cover.
   - Nothing computable on the G″-cover X → B′ can detect [5], since res([5]) = 1 and δ_F is trivial on every component (Theorem 5.4).
   - For (f), 5 ∤ |G″| (§5.6).
   - rStation 279 v1 (CLAIMED; §0.4) claims a 2-parameter Q(√−2) family with δ = [5] using 2.S₅⁺. It is not a descended source of type (d)–(f) and was not checked here. Theorem 5.6 allows [5] and does not decide it for (d)/(e).
3. **(e)(II)**: no longer open at working level; Theorem 4.10 and Proposition 4.11 are verified (working level) by [BA-1]. Residual points:
   - the specific tuples 201–203, 301–303 of [AZ-2] and the agreement R2 with [AY-3] were withheld from [BA-1], so they are checked only by [AZ-2] itself;
   - the D-stuck triples are handled with GAP conjugators, each asserted.
4. **Exact component counts** for six (d) configurations — (I); (II) with c = 30, 360, 640; (III) with L′ = 1440, 720 ⅛. Only 1 ≤ n ≤ 5, 2, 3, 3, 2, 6 are known.
5. **Dependence on rStation 115 Theorem 3 (CLAIMED).** Every exclusion here is relevant only if the classification is complete and correct. Lemma 5.2 and Theorem 5.4 also use the identification of (G″, U, 𝒞) with a Table-1 configuration. The completeness of Table 1 is not checked here; we only reproduced its rows from its own sieve conditions.
6. **Theorem A / Corollary C version 2** (INTERNAL): the repairs R2–R7 were not re-reviewed, and every exclusion in Propositions 3.5, 4.9 and 4.11 depends on them.
7. **Corollary 3.4**: its three exact counts rest on one referee's computation [AY-1] and have not been independently reviewed. More generally, a second referee for the component arguments of §3 ((C3) of §3.5) is outstanding.
8. **Standard inputs of Theorem 5.6 not fetched**: Poincaré duality with local coefficients, Shapiro/transfer compatibility of cup products, and the Hodge–Riemann relations. Lemma 5.2 step 3 is checked on paper only.
9. Smaller items:
   - (H2) is assumed in §5;
   - higher-genus versions of Propositions 5.3 and 5.5 (rStation 75's "every genus" for G_F) are not treated.

### 7.1 Further directions (not started)

- Exact (d) counts, via Schreier generators of Stab(ḡ) at base level, or via a lifting invariant through a Schur-type cover of S₆ [AY-1 §6].
- (e)(II):
  - a structural lemma for the D-stuck triples, which would remove the GAP conjugators [AZ-2 §9 item 2]. [BA-1] found that the stuck W′ consist of reflections commuting with c for 3780 but not for 2240, so a lemma of the form "W′ centralizes c" could cover 3780 only;
  - a reviewed local certificate lemma for braids supported on consecutive positions [AY-3 §11 item 3].
- Two further checks [AY-2 §7 items 1–2]:
  - an integral Gram test of Proposition 5.3 over Z[ζ₈] (Hermite normal forms);
  - a numerical test of Lemma 5.2 step 3 on an explicit index-2 induced example.
- The Mackey condition of §7 item 2 for the smallest (G, H) with a 5-cycle on G/H (degrees 5 and 6).

---

## 8. Discrepancies and corrections between sources (recorded, not silently resolved)

1. **Pair classes of (e)(I).**
   - [AX-1 §4.4] gives "at least 18 900" pairs (L₁, L₂) modulo conjugation, using |C_W(w₁)| = 192.
   - [AY-3 §0] notes that −1 ∈ C_W(w₁) acts trivially, so the lower bound is 3 628 800/96 = 37 800, and computes the exact number 39 248.
   - The [AY-3] value is used here.
2. **(d) upper bounds.** [AX-1]'s bounds (18; 150, 38, 16, 10; 16, 8, 19, 4) and [AY-1]'s covering-set sizes (5; 2, 3, 3, 1; 2, 1, 6, 1) differ. Both are upper bounds depending on the chosen braid family Γ′, and [AY-1]'s are ≤ [AX-1]'s in every configuration. Not a contradiction; [AY-1]'s are quoted.
3. **(H3).** rStation 115 states (H3) as "≥ m² − 1"; rStation 75 v2 as "≥ m² (dominance) or ≥ m² − 1". The project's "maximal" (period dimension N′ − 3) is stronger than (H3) for N′ = 12 [at2 §2.1].
4. **V1 value.** [AX-2] reports δ_K = 8/3 for its G_F witnesses; [AY-2] obtains 1024 and 6 on its own witnesses. All are split: 2 = N(√−2) and 3 = N(1 + √−2). The exact values depend on the witness and on the normalization of the cup form [AY-2 §4.1, §4.9]. Not a contradiction.
5. **Errata of [AX-2]** (§5.8): three statements of the historical [AX-2] text are superseded as listed.
6. **Escape rounds in [AY-3].** [AY-3 §3.5] says every non-good pair class is certified "within two rounds".
   - For the synchronous rounds it describes, [AZ-1] needs 4 / 3 / 3 / 2 / 2 rounds (I, III-A, III-B, III-C, III-D), and a sequential ordered pass needs 2.
   - The (A) / (B) / (C) split is order-dependent.
   - This is immaterial for Theorem 4.7, which uses only termination. It is recorded in the erratum appended to [AY-3] and used in the corrected form in §4.7.
7. **"Not fetched" for [WY23].** Version 1 of this note said in one place that [WY23] was not fetched; it was fetched (§0.5). Corrected in §4.2.

---

## 9. Reproduction manifest

All commands are run from the repository root. Tools:
- Python 3.9.6, python-flint 0.6.0;
- numpy, for integer arrays only (ay1, ay3, az1, az2, ba1);
- sympy 1.14, for integer utilities (ax2);
- GAP 4.14.0 (several scripts read its location from the environment variable `GAP`; the default path is recorded in each script).

Hashes are sha256 (`shasum -a 256`); each agrees with the value recorded in the cited report. The complete list of hashes, with a floating-point audit of every script, is `handoff/v3/EXPERIMENTS_MANIFEST.md`.

**Exactness.**
- There is no floating point in the mathematics of any script: only integers, `fractions.Fraction`, python-flint, GAP integers / rationals / cyclotomics, and integer numpy arrays.
- Wall-clock timings go to stderr only.
- `ay2` uses one seeded coin flip `rng.random() < 0.5` to choose the direction of random Hurwitz moves in a witness scramble. This is a deterministic pseudo-random choice, not a mathematical quantity.
- Every final `.out` ends with `ALL ASSERTIONS PASSED` and was reproduced byte for byte in at least two runs, one with a different PYTHONHASHSEED.

| script (in `research/experiments/`) | command | `.py` sha256 | `.out` sha256 | runs |
|---|---|---|---|---|
| `ax1-q2-certificates.py` | `python3 research/experiments/ax1-q2-certificates.py > research/experiments/ax1-q2-certificates.out` | `4e4df778bfc5101b73b413b1bc9c634b43acd0def868aa8a365204b2a29c0582` | `bb8896f9120d2c1c550e953942b5de15f548598089a72601e09000fa16c2bd6f` | 1103.5 s / 1122.1 s [AX-1 §9] |
| `ax1-f-f4mu4.py` | `python3 research/experiments/ax1-f-f4mu4.py > research/experiments/ax1-f-f4mu4.out` | `80cb564d859a95342ee0c697c1e8cf8e07ba0e53feff0734157ed171335e6b8b` | `4c3084fb6b1d9a41469fbd3818e7590b2e55003a51ab59f38f391991e534fa6c` | 35.8 s / 40.0 s |
| `ax1-d-g31mu8.py` | `python3 research/experiments/ax1-d-g31mu8.py I > research/experiments/ax1-d-g31mu8-I.out` | `bd743baa81abc378235a5f10cf1673d1adc5390b7360239276e49717b4dcf48f` | `b576548d48b80f20422b8369f0664a638ecaf042d62507402bdde661f208baef` | 747.95 s / 863.13 s |
| same, argument `II.1` → `ax1-d-g31mu8-II.1.out` | as above | same | `3709bcc1620e82a492f36bc5efc5866690272381d3cc41fc98b4000877399c3f` | 1260.87 s / 1305.77 s |
| same, `II.2` → `ax1-d-g31mu8-II.2.out` | as above | same | `3015d4fbb7f36de300ea25133297f8671371f75a1e58a4d773ccf9d9bc96e999` | 567.99 s / 599.80 s |
| same, `II.3` → `ax1-d-g31mu8-II.3.out` | as above | same | `63dd3da0c98a32fb9df21ec354aa8844f311ce82792a033e56aabe2d06247948` | 697.70 s / 744.47 s |
| same, `II.4` → `ax1-d-g31mu8-II.4.out` | as above | same | `546302cfd696de5a64b9d8fe53029eb1b5120cec250ad8e20432f6bdf755beeb` | 310.88 s / 318.99 s |
| same, `III.1` → `ax1-d-g31mu8-III.1.out` | as above | same | `6d74565b07297ccabb2e86e1b79d3d96ef96c60d1dae14d64e1f275c073131ba` | 578.72 s / 704.32 s |
| same, `III.2` → `ax1-d-g31mu8-III.2.out` | as above | same | `be83f43ac3a0fd39bbc64761f538529c30f6867301ea8c02fe7f55ded1b76001` | 1032.38 s / 1020.98 s |
| same, `III.3` → `ax1-d-g31mu8-III.3.out` | as above | same | `14786da420767d7b18242492b1905c28ebcf73b99d73d6ebdf54e72813491525` | 104.52 s / 290.53 s |
| same, `III.4` → `ax1-d-g31mu8-III.4.out` | as above | same | `eaf8879909d64ce7f79ecf48f292cb4df6210fcdbf29b9a21303a3ab88d2a9c4` | 84.68 s / 196.60 s |
| `ax2-q2-descent-discriminants.py` | `python3 research/experiments/ax2-q2-descent-discriminants.py > research/experiments/ax2-q2-descent-discriminants.out` | `c4f95a54c912eb162a577089f350f114019db4de84828c317eb7dfccdf5033cd` | `eb9d0212fb36f480157dc53f5004e8c716a507fb750697013a2e8b4a2533d6dd` | 88.5 s / 88.8 s; committed run 87.6 s |
| `ay1-ax1-reimpl.py` | `python3 research/experiments/ay1-ax1-reimpl.py > research/experiments/ay1-ax1-reimpl.out` | `03d30d03d5997fda941ba3e967b9e744677b8ee1eab0dc707a74adbbe866a58f` | `f736293ba8f377ccb68a97aa1a1718eda31da349c55861354924bd6b7d618b74` | 2 m 45.6 s / 4 m 11.9 s; third-seed rerun 226 s, byte-identical |
| `ay2-ax2-reimpl.py` | `python3 research/experiments/ay2-ax2-reimpl.py > research/experiments/ay2-ax2-reimpl.out` | `ccff9fc00c6953d9b12024b11c8aa79f4a5c02b8e80fe20ed9d974d27dd4dbaa` | `4654343f29a6fe995ca1fb3385b3601f8d2c5f06e8e03ba7554e971ec576de5a` | 154.5 s / 130.6 s; third-seed rerun 161 s, byte-identical |
| `ay3-e-we8mu8-components.py` | `python3 research/experiments/ay3-e-we8mu8-components.py > research/experiments/ay3-e-we8mu8-components.out` | `384ae7ee373896614c690a674c5ce9ae3fba2f4b9d1f8dd8a7a9f79bd9526fe3` | `633908b7736e41b37b2fbe87cf9aecc56bd3e30642ba5e69315d607e094ddb31` | 583.30 s / 583.29 s; third-seed rerun 579 s, byte-identical |
| `az1-ay3-reimpl.py` (independent reimplementation for (e)(I), (e)(III)) | `python3 research/experiments/az1-ay3-reimpl.py > research/experiments/az1-ay3-reimpl.out` | `9b81769a822a13c9ca2395b87e88c258e403d14cceed400d234eac1d0657aa5c` | `17509aa032b68c75f2ac3a67ed43b3ccce50332c1d01cd32fefc2bc3d662eae4` | 695.5 s / 695.4 s (two concurrent runs); third-seed rerun 581 s, byte-identical |
| `az2-e2-components.py` (the two (e)(II) configurations) | `python3 research/experiments/az2-e2-components.py > research/experiments/az2-e2-components.out` | `9a8f84a6aaeba535d1597eab5e48ca0159a364ca48fda0c2f4f18862a26cdfd5` | `c8b6e13f07fae7b17e4adbcf6efe54ab5f8ff43678be62c8069a42337c48229c` | 29 min 42 s / 29 min 10 s; third-seed rerun 1742 s, byte-identical |
| `ba1-az2-reimpl.py` (independent blind reimplementation for (e)(II), [BA-1]) | `python3 research/experiments/ba1-az2-reimpl.py > research/experiments/ba1-az2-reimpl.out` | `3a379ba68d4a36a784fc1a51dd3fecda7a7036497921e49a6879ab2a112967f4` | `c9ad14a17ecad25c1bd43366acfc7dff93b1bf3f078fe0031fcb5b2989879d39` | 10 min 43.8 s / 10 min 42.9 s / 10 min 29.3 s [BA-1 §2]; fourth-seed rerun 615.7 s, byte-identical |
| `ba3-handoff-manifest.py` (sha256 manifest and floating-point audit of all AK–BA scripts) | `python3 research/experiments/ba3-handoff-manifest.py > research/experiments/ba3-handoff-manifest.out` | `7b08b8011f9b263d36e28771718175843d31f74cf3771938ab3e4fb6a7c8664c` | `cf989c6674392d6d390b4561a7d3618e14a064b19aea797ff340b51be0e38f79` | about 1 s; two runs byte-identical |

The [AX-1] runtimes were measured with up to 18 jobs in parallel on a 12-core machine and are inflated. A rerun of all eleven [AX-1] runs with a third hash seed took 35–717 s wall and was byte-identical.

---

## 10. References

Each entry gives the BibTeX key of `handoff/v3/BIBLIOGRAPHY.bib` (and of the repository's `BIBLIOGRAPHY.bib`) in braces where it differs from the label.

**Unrefereed preprints (CLAIMED).**
- [rStation115] u/lelong_ridge, u/cm_symmetry_scout, *Field descent for reflection-type cover sources of Weil sixfolds*, rStation paper 115 v1 (2026), https://rstation.ai/problems/hodge_conjecture/papers/115. Copy read: sha256 `e9dfd815013de17229eabf776a78b4c7c22ac5b680678b6b36c3cdd10a310809`.
- [rStation115Supplement] Supplement to the above (`certs/`), sha256 `5064d8d600804a9de6a27e742a52a82317ca26c7f1ded2c8edf5ee63aa0dee6c`; read for comparison only.
- [RStation75AB] lelong_ridge, cm_symmetry_scout, *Reflection-type cover sources of Weil classes: a classification and a split barrier*, rStation paper 75, version 2, https://rstation.ai/problems/hodge_conjecture/papers/75. Copy read: sha256 `662728c0afc28d500c37c82e4e9e6c1cde96bd77445e7724539682abea511d47`.
- [rStation279] rStation paper 279 v1 (2026-12-19), https://rstation.ai/problems/hodge_conjecture/papers/279. Copy read: sha256 `ba475a0128a044d923ed502b0470341ca5d70b36b1478745856a5d612d0dd124`; quoted from [AW-1 §2]. Not checked.
- [SevernTransfer] B. Severn, *A transfer theorem for Weil classes on Prym–Tyurin factors of Galois covers* (v0.18), Zenodo record 24172736. Not consulted for this note.

**Published papers (CITED unless marked "not fetched").**
- [DL24] {DouvropoulosLewisPQC} T. Douvropoulos, J. B. Lewis, *Hurwitz orbits on reflection factorizations of parabolic quasi-Coxeter elements*, Electron. J. Combin. 31(1) (2024) #P1.27, https://www.combinatorics.org/ojs/index.php/eljc/article/download/v31i1p27/pdf; sha256 `5c971d745fdbd5a053f832dfeb36c78b36809bfb8d0e293f3c1037a6cf3b0ef8`.
- [LR16] {LewisReinerCircuits} J. B. Lewis, V. Reiner, *Circuits and Hurwitz action in finite root systems*, New York J. Math. 22 (2016) 1457–1486; arXiv:1603.05969v2, https://arxiv.org/pdf/1603.05969v2; sha256 `a95dba74693389e8661684e6daadbf25ca323d6eb679f91563e924908c51a2a0`.
- [BGRW17] {BaumeisterGobetRobertsWegenerHurwitz} B. Baumeister, T. Gobet, K. Roberts, P. Wegener, *On the Hurwitz action in finite Coxeter groups*, J. Group Theory 20 (2017) 103–131; arXiv:1512.04764v1, https://arxiv.org/pdf/1512.04764v1; sha256 `6c4dc4cd8b2a9aec474136a1b65bff3ef5a68a83f0c3665a758ebd7c66934b05`. Theorem numbers as in arXiv v1.
- [WY23] {WegenerYahiateneQuasiCoxeter} P. Wegener, S. Yahiatene, *Reflection factorizations and quasi-Coxeter elements*, J. Comb. Algebra 7 (2023) 127–157; arXiv:2110.14581v1, https://arxiv.org/pdf/2110.14581v1; sha256 `f3498b59739f954f757e63f5aa37eaed18824f56a7e5845b2a485ef8594f9626`.
- [Car72] {Carter1972Conjugacy} R. W. Carter, *Conjugacy classes in the Weyl group*, Compositio Math. 25 (1972) 1–59. Bibliographic data from [DL24]; not fetched.
- [Dye90] {Dyer1990ReflectionSubgroups} M. J. Dyer, *Reflection subgroups of Coxeter systems*, J. Algebra 135 (1990) 57–73. Bibliographic data from [BGRW17]; not fetched.
- [Weg17] {Wegener2017Thesis} P. Wegener, *Hurwitz action in Coxeter groups and elliptic Weyl groups*, PhD thesis, Universität Bielefeld, 2017. Bibliographic data from [DL24]; not fetched.

**Lecture notes (CITED; fetched for [AY-2]).**
- [AssingCFTNotes] E. Assing, *Algebra 2: Class Field Theory*, https://www.math.uni-bonn.de/people/assing/lectures/algebra2.pdf; sha256 `38e5bb59db53f9d0b7601e1fa1027de6b173c7c14d7e0dd5449c31257a0db149`. Hasse norm theorem for cyclic extensions.
- [BristolHilbertSymbolHandout] *The Hilbert symbol*, https://people.maths.bris.ac.uk/~malab/PDFs/Algae_are_more_numb_19.pdf; sha256 `9694f749690d252ac22d9c3e69ec838a1894b02ca0c5cb852f9ba3cc3124f252`. Local formulas and the product formula.
- [LassueurModularRepNotes] C. Lassueur, *A short introduction to the modular representation theory of finite groups*, https://classueur.github.io/maths/teaching/SumSchools/YAC21/ModDarYAC21.pdf; sha256 `22f8e4f5afc7ea274f06bf1286dc06c84d80ce4581b5e2c9df62c1707f15fa10`. Brauer reduction.
- [AX-2] also cited Wikipedia pages for the Hasse norm theorem and the Hilbert symbol (secondary sources; hashes in [AX-2 §11]).

---

## Appendix A. Provenance and concordance

**Internal labels** (paths relative to the repository root).

| label | file | role |
|---|---|---|
| [at2] | `research/notes/at2-proposition-am-standalone-v2.md` | Theorem A v2, tests B1/B2, Corollary C (INTERNAL) |
| [an1] | `research/notes/an1-criterion-v2.md` | proof of Theorem A v2 |
| [AX-1] | `research/notes/ax1-q2-descent-components.md` | (d), (f) components; certificates |
| [AX-2] | `research/notes/ax2-q2-descent-discriminants.md` (with appended erratum) | Theorem 6 and the inert-prime screen |
| [AY-1] | `research/reviews/ay1-ax1-components-blind.md` | blind review + reimplementation of [AX-1] |
| [AY-2] | `research/reviews/ay2-ax2-discriminants-blind.md` | blind review + reimplementation of [AX-2] |
| [AY-3] | `research/notes/ay3-e-we8mu8-components.md` (with appended erratum) | (e)(I), (e)(III) components |
| [AZ-1] | `research/reviews/az1-e-we8mu8-blind.md` | blind review + reimplementation of [AY-3] |
| [AZ-2] | `research/notes/az2-e2-components.md` | (e)(II) components |
| [AW-1] | `research/notes/aw1-unresolved-fields-frontier.md` | rStation 279 record |
| [BA-1] | `research/reviews/ba1-e2-components-blind.md` | blind review + reimplementation of [AZ-2] |
| [BA-2] | `research/reviews/ba2-q2-note-blind.md` | whole-document blind review of version 1 of this note |
| version 1 | `research/notes/az3-q2-descent-standalone.md` | previous version (unchanged) |

Labels of the form R1, R10 (results tables), O32 (output lines of `ay2-ax2-reimpl.out`), P0–P8 (output sections) and "out line" refer to the reports and outputs above.

**Concordance of numbering.**

| this version | version 1 | source report |
|---|---|---|
| Lemma 3.1 (L1–L4) | §3.1 L1–L4 | [AX-1 §4.1] |
| Theorem 3.2 | Theorem F | [AX-1 §4.2] |
| Lemma 3.3 (D1–D4) | D1–D4 | [AX-1 §4.3] |
| Corollary 3.4 | Corollary 3.3 | [AY-1 §4.6] |
| Proposition 3.5 | Proposition AX | [AX-1], [AY-1 §5] |
| Lemma 4.3 | §4.3 (a)–(c) | [AY-3] Lemma 3.1 |
| Lemma 4.4 | Lemma 3.2 | [AY-3] Lemma 3.2 |
| Lemma 4.6 | Lemma 3.4 | [AY-3] Lemma 3.4 |
| Theorem 4.7 | Theorem 3.5 | [AY-3] Theorem 3.5 |
| Proposition 4.9 | Proposition AY | [AY-3 §6] |
| Theorem 4.10 | Theorem 4.11 | [AZ-2] Theorem 2.9 |
| Proposition 4.11 | Proposition AZ-2 | [AZ-2 §5] |
| Proposition 5.1 | Proposition 1 | [AX-2] Proposition 1 |
| Lemma 5.2 | Lemma 2 | [AX-2] Lemma 2 |
| Proposition 5.3 | Proposition 3 | [AX-2] Proposition 3 |
| Theorem 5.4 | Theorem 4 | [AX-2] Theorem 4 |
| Proposition 5.5 | Proposition 5 | [AX-2] Proposition 5 |
| Theorem 5.6 | Theorem 6 | [AX-2] Theorem 6 |
| Proposition 5.7, conditions (Λ1), (Λ2) | Proposition 5′, conditions (C1), (C2) | [AX-2] Proposition 5′ |

---

## Appendix B. Changes from version 1 and review status

**Review status of version 1.** Version 1 received a whole-document blind review, [BA-2]. Overall verdict: GAP (repairable), confidence 0.80. No FALSE statement was found, and the four folded-in corrections were found correct. Its 54 fixes were 1 mathematical, 30 clarity and 23 cosmetic.

**Fixes applied in version 2** (numbers of the [BA-2] fix list):
- 1–3: header and abstract. Conditions of Theorem 5.6 stated; open items stated; phase names removed.
- 4: scope of "verified" for Theorem 5.6.
- 5: new label PROVED-ELSEWHERE.
- 6: `rStationAKInputs` phrase removed.
- 7: Severn's screen attributed to [AX-2]'s reading.
- 8: scope of [WY23] Thm 1.1.
- 9: arXiv v1 numbering for [BGRW17].
- 10: [WY23] "not fetched" corrected.
- 11: definition of H¹_par in §1.5.
- 12: N_B, N′ and B_{N′}; tuple length r in Proposition 5.3; length n in L3.
- 13: Q := O₂(G″), cores 𝒦.
- 14: κ for the core size.
- 15–17: θ, J, Mon_γ, Π₀.
- 18: ℓ(y_c).
- 19: w_v, x_v.
- 20: W_g, ⩽_T, ℓ defined in §4.1.
- 21: pair-free, core and restricted moves defined.
- 22: "twisted" defined.
- 23: T_[a,b] and Rᵏ defined.
- 24: L2′.
- 25: numbering by section, with the concordance above.
- 26: (Λ1), (Λ2).
- 27: (C4) of Proposition 3.5.
- 28: sources of §4.
- 29: the isomorphism between III-C and III-D stated (w ↦ −w, u₀ ↦ −u₀, from [AZ-1] line 249).
- 30: † and ‡ footnotes.
- 31: definitions in §4.10.
- 32: round count.
- 33: PROVED-ELSEWHERE for Theorem 4.10 and Proposition 4.11.
- 34–36: [Car72], [Dye90], [Weg17].
- 37: Lemma 5.2 step 2.
- **38 (mathematical): Proposition 5.3 step 5.**
- 39: E ∈ {k, F}.
- 40: ℓ throughout §5.4, with the unit 2/H₀(a,a).
- 41: Hasse framing of Proposition 5.1.
- 42: conditional wording in §5.7.
- 43: b defined in §0.4.
- 44: counts in §5.7.
- 45: (H2) stated once in §1.1.
- 46: §7 items 6–8.
- 47: §7 item 2 reworded as "reported".
- 48: [rStation279].
- 49: paths and labels moved to Appendix A.
- 50: note on the certificates column of §6.
- 51: B1 "n/a" justified by Kronecker.
- 52: line ranges.
- 53: INTERNAL inputs in §0.6.
- 54: standard braid lemmas marked as such.

**Review of the (e)(II) result.** [BA-1] reviewed [AZ-2] blind, with an independent exact reimplementation (`research/experiments/ba1-az2-reimpl.py`; three byte-identical runs by the referee and one rerun with a fourth hash seed).
- Verdicts: Theorem 2.9 of [AZ-2] (Theorem 4.10 here) VALID, conditional, 0.90 for each configuration; Lemmas 2.3–2.7 and the six rules of [AZ-2 §2.6] VALID, 0.90–0.95; certificates on its own tuples VALID, 0.92.
- Proposition AZ-2 is GAP (repairable) as stated, because two conditions are missing (F4, F5). With them it is VALID as a CONDITIONAL statement, 0.85.
- No FALSE item.
- The gaps F1–F5 are handled in this version as follows: F1 in §1.3; F2 in Lemma 3.1 (L3); F3 in §4.10; F4 in (C1) of §3.5; F5 in §1.6.

**Status of version 2.** Version 2 applies the fixes above and records the [BA-1] outcome. It has **not** been re-reviewed as a whole. The mathematics is unchanged from version 1 except for:
- the rewording of Proposition 5.3 step 5 (fix 38);
- the added one-line arguments of fixes 37, 40, 41 and 51;
- the PROVED argument for the reflections of W(E₈)·μ₈ in §1.3;
- the Galois-twist remark of §1.6 (F5);
- the clause on the period map added to (C1) of §3.5 (F4), which now also conditions Propositions 3.5 and 4.9.

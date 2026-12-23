# The Q(√−2) descent classes of rStation 115: Hurwitz components, Theorem A certificates and the discriminant restriction

*Standalone note, Phase AZ (worker AZ-3), 2026-12-22. It consolidates the notes `research/notes/ax1-q2-descent-components.md` (AX-1), `research/notes/ax2-q2-descent-discriminants.md` (AX-2, including its appended "Orchestrator erratum (Phase AY)"), `research/notes/ay3-e-we8mu8-components.md` (AY-3), and the blind reviews `research/reviews/ay1-ax1-components-blind.md` (AY-1) and `research/reviews/ay2-ax2-discriminants-blind.md` (AY-2). Status summary: `research/notes/ay-q2-synthesis.md`, `research/checkpoints/325-phase-ay.md`. No new computation was made for this note; every number below is quoted from a committed file, which is cited. The status markers left by AZ-3 were filled in by the orchestrator after the AZ-1 blind review and the AZ-2 computation; §4.10 was rewritten then (`research/state/az-run.md`).*

---

## Abstract

rStation 115 v1 [rStation115] (CLAIMED, unrefereed) lists the configurations that a *descended* reflection-type cover source of Weil classes on abelian sixfolds could have when the field of definition is not Q(i) or Q(√−3). Over K = Q(√−2) the list has three classes: (d) G₃₁·μ₈, (e) W(E₈)·μ₈, (f) M·μ₄, with 9, 11 and 1 configurations respectively. For each configuration we study the Hurwitz components (braid orbits on the Nielsen class) and the monodromy criterion "Theorem A" of the project (`research/notes/at2-proposition-am-standalone-v2.md`). We prove that (f) has exactly one Hurwitz component, that an explicit finite certified set of tuples meets every component of each of the nine (d) configurations, and that every component of (d) and (f) carries a Theorem A certificate. Conditionally on the CLAIMED classification and on Theorem A, this excludes descended sources of period dimension N′ − 3 for (d) and (f) (Proposition AX). For (e), a pair-graph reduction built on results of Douvropoulos–Lewis [DouvropoulosLewisPQC] and Lewis–Reiner [LewisReinerCircuits] gives one component for (e)(I) and for the eight (e)(III) configurations (blind-reviewed VALID with an independent reimplementation in Phase AZ: verified at working level, CONDITIONAL); a fibre-by-class extension of the same method gives one component, certified, for each of the two (e)(II) configurations as well (Phase AZ; unreviewed, single implementation). Independently of the component counts, we prove that the polarization discriminant δ_K of any descended source of type (d), (e) or (f) over genus-0 data is split or nonsplit only at 2 and at primes q ≡ 5 mod 8 dividing |G| (Theorem 6), using a proved integral inert-prime lemma (Propositions 3 and 5).

---

## 0. Scope, attribution and labels

### 0.1 Labels

Every statement carries one of the following labels.
- **PROVED**: argued in this note (or in the cited project note, reproduced here); the review file, verdict and confidence are named, or "unreviewed".
- **COMPUTED**: exact output of a committed script listed in §9; the `.out` file and line or section are cited.
- **CITED**: published or lecture source fetched in an earlier phase of this project, with URL, retrieval date and sha256 as recorded in the cited file.
- **CLAIMED**: unrefereed preprint (rStation 115 v1, rStation 75 v2, Severn's Zenodo record).
- **CONDITIONAL**: the conditions are listed.
- **OPEN**, **HEURISTIC**, **UNVERIFIED**: as named.

"Verified (working level)" is used only for items that have a blind review rated VALID and an independent exact reimplementation (`ay-q2-synthesis.md` §1; `az-q2-closure-synthesis.md` §1): Proposition AX; Theorem 6 together with Propositions 3 and 5; and, since Phase AZ, Lemmas 3.2 and 3.4, Theorem 3.5 and Proposition AY parts 1–2 for (e)(I) and (e)(III) (AZ-1). None of them is refereed.

### 0.2 What this note does not do

**Nothing in this note proves any case of the Hodge conjecture.** The objects studied are *hypothetical* families of covers (descended sources) that would give Weil classes on abelian sixfolds over K = Q(√−2). We show, under stated conditions, that such families of certain types cannot exist or must have restricted discriminant; we never show that any Weil class is algebraic, and rStation 115 itself states that it does not know whether any listed configuration is realized ("We do not know whether any of them is realized by a family satisfying (H1)–(H3), and we do not claim that any is", `/tmp/ax-src/r115v1.md` line 39).

### 0.3 The project's original results

| result | where | label and review status |
|---|---|---|
| Theorem F: (f) has exactly one Hurwitz component | §3.2; AX-1 §4.2 | PROVED + COMPUTED; AY-1: VALID 0.92 (reimplemented) |
| (d) covering argument (Lemmas D1–D4): a finite set meets every component of each of the 9 configurations | §3.3; AX-1 §4.3 | PROVED + COMPUTED; AY-1: VALID 0.90 |
| AY-1's certified covering set of 24 tuples for (d); three (d) configurations with exactly one component | §3.3 | PROVED + COMPUTED by the AY-1 referee (single referee, not independently reviewed) |
| Proposition AX ((d), (f): no descended source of period dimension N′ − 3) | §3.5 | PROVED, CONDITIONAL; AY-1: VALID 0.88 / 0.87 / 0.87; verified (working level) |
| (e): pair-graph reduction (good-pair node lemma, moves m/p/q, escape criteria, Theorem 3.5) | §4; AY-3 §3 | PROVED + COMPUTED + CITED; AZ-1 (blind, reimplemented): Lemma 3.2 VALID 0.95, Lemma 3.4 VALID 0.94, Theorem 3.5 VALID 0.92 for (e)(I) and each (e)(III) configuration; verified (working level), CONDITIONAL |
| (e)(II): fibre problems per W-class of x′, criterion D, pair graph and escape rules; one component each (Theorem 4.11) | §4.10; AZ-2 §2 | PROVED + COMPUTED + CITED; **unreviewed**, single implementation (Phase AZ) |
| Theorem 6 (discriminant restriction) with Proposition 1, Lemma 2, Proposition 3, Theorem 4, Proposition 5 | §5; AX-2 §§3–5 | PROVED; AY-2: Theorem 6 VALID 0.85, Prop. 3 VALID 0.9, Prop. 5 VALID 0.87; verified (working level), CONDITIONAL |

To our knowledge (absence of evidence, `ay-q2-synthesis.md` §4) the component counts, the certificates and Theorem 6 are new.

### 0.4 Unrefereed inputs (CLAIMED)

- **rStation 115 v1** [rStation115], "Field descent for reflection-type cover sources of Weil sixfolds" (local copy `/tmp/ax-src/r115v1.md`, fetched 2026-12-22 from https://rstation.ai/api/v1/papers/hodge_conjecture_115/versions/1/download, sha256 `e9dfd815013de17229eabf776a78b4c7c22ac5b680678b6b36c3cdd10a310809`, recorded in `research/state/ax-run.md`). Used: Theorem 3 (d)–(f) (the classification), Table 1 (§5.3), §2.3 (definition of M), §2.4 (the count N_B ≤ b + N′/2), §5.4, §6. Its supplement [rStation115Supplement] was read for comparison only (AX-1 §10).
- **rStation 75 v2** (key `RStation75AB`; the v2 attribution is in `rStationAKInputs`), local copy `/tmp/ax-src/r75v2.md`, fetched 2026-12-22, sha256 `662728c0afc28d500c37c82e4e9e6c1cde96bd77445e7724539682abea511d47` (`ax-run.md`). Used: hypotheses (H1)–(H3) and the Remark on (H2), Shapiro's lemma reduction, Lemma 7.1, Theorem C (splitness for G_F).
- **Severn, transfer theorem** [SevernTransfer], Zenodo record 24172736, file `transfer-theorem.tex` (md5 recorded in BIBLIOGRAPHY.bib). Not fetched for this note. It contains an **unproved** inert-prime screen ("split unless the induced local monodromies acquire orders divisible by 5 or 7", as paraphrased in AX-2 §8). Theorem 6 below replaces it, for genus-0 descended data of types (d), (e), (f), by a proved statement.

### 0.5 Published inputs

- **[DL24]** T. Douvropoulos, J. B. Lewis, *Hurwitz orbits on reflection factorizations of parabolic quasi-Coxeter elements*, Electron. J. Combin. 31(1) (2024) #P1.27 [DouvropoulosLewisPQC]; CITED (fetched by AY-3 on 2026-12-22, sha256 `5c971d745fdbd5a053f832dfeb36c78b36809bfb8d0e293f3c1037a6cf3b0ef8`, AY-3 §10). Used: Lemma 2, Lemma 4, Proposition 6, Proposition 8 (1)⇔(2).
- **[LR16]** J. B. Lewis, V. Reiner, *Circuits and Hurwitz action in finite root systems*, arXiv:1603.05969v2 (New York J. Math. 22 (2016)) [LewisReinerCircuits]; CITED (fetched by AY-3 on 2026-12-22, sha256 `a95dba74693389e8661684e6daadbf25ca323d6eb679f91563e924908c51a2a0`). Used: Corollary 1.4 (also restated as DL24 Lemma 4).
- **[BGRW17]** Baumeister–Gobet–Roberts–Wegener, *On the Hurwitz action in finite Coxeter groups*, arXiv:1512.04764 (J. Group Theory 20 (2017)) [BaumeisterGobetRobertsWegenerHurwitz], Thm 1.1 (and, for (e)(II), Thm 1.2 and Cor. 1.3, used by AZ-2, which fetched the same arXiv v1 PDF); **[WY23]** Wegener–Yahiatene, *Reflection factorizations and quasi-Coxeter elements*, arXiv:2110.14581 (J. Comb. Algebra 7 (2023)) [WegenerYahiateneQuasiCoxeter], Thm 1.1 and Thm 1.4 (uniform proofs, for Weyl groups, of LR16 Cor. 1.4 and of "pqC ⇒ Hurwitz-transitive"). Both CITED: fetched by the AZ-1 referee on 2026-12-22 (sha256 in `research/reviews/az1-e-we8mu8-blind.md` Part 1). The proofs of LR16 Cor. 1.4 and of BGRW17 Thm 1.1 for E₆–E₈ are computer-assisted; for W(E₈), WY23 gives uniform proofs of the two statements used here (the normal form, and the direction pqC ⇒ transitive). **[Weg17]** Wegener, Prop. 2.4.11 (behind DL24 Prop. 6): not fetched; it enters only as restated in DL24.
- Number theory and modular representation theory: the Hasse norm theorem, Hilbert-symbol formulas and Brauer reduction, CITED by AY-2 from lecture notes (URLs and sha256 in `ay2-ax2-discriminants-blind.md` §6; keys AssingCFTNotes, BristolHilbertSymbolHandout, LassueurModularRepNotes). Poincaré duality with local coefficients, transfer compatibility of cup products and the Hodge–Riemann relations are standard and were **not fetched** (UNVERIFIED as citations).

---

## 1. Setting and notation

### 1.1 Sources and the descent situation (CLAIMED framework)

Following rStation 75 v2 and rStation 115 §2.1 (CLAIMED), a **source** with m = 3 consists of:
- **(H1)** a Hurwitz family of G-covers C_t → B_t of a curve of genus γ, branched at N points;
- **(H2)** an irreducible complex representation V of G of dimension u with Q(χ_V) = K imaginary quadratic, realized over K, with dim H¹_par(B°, V) = 2m and Hodge numbers (m, m); the K-Hodge structure H_t is the Weil part;
- **(H3)** the period map of H_t has image of dimension ≥ m² − 1 = 8 (rStation 115 §2.1, line 57). rStation 75 v2 (line 13) states (H3) as "≥ m² (dominance) or ≥ m² − 1"; rStation 115 uses the second form, and so do we.

By Shapiro's lemma, (G, V) is replaced by a primitive pair (G″, U) on an intermediate cover B′ → B, with V induced from U′ and F := Q(χ_U) ⊇ K. The **descent situation** (rStation 115 §1.1) is m = 3, G″ containing a pseudo-reflection, F ≠ K, and K ∉ {Q(i), Q(√−3)}.

In the project's formalization (`an1-criterion-v2.md` §2, summarized in `at2` §2.1; AX-2 §2.3) a **descended source** is a family of G-covers C_s → B_s = P¹ with V = Ind_H^G U′, K₀ = ker(H → GL(U′)), H/K₀ ≅ G″, B′_s = C_s/H ≅ P¹, and the G″-cover X_s → B′_s having N′ branch points with class multiset 𝒞. Its *period dimension* is the generic rank of the period map; it is **maximal** if it equals N′ − 3. For N′ = 11 maximal is rStation 115's (H3) threshold 8; for N′ = 12 maximal means 9, which is strictly stronger than (H3).

### 1.2 Fields

K = Q(√−2), F = Q(ζ₈) = Q(i, √2), F⁺ = Q(√2). With z = ζ₈: √−2 = z + z³, √2 = z − z³ = z + z⁷, i = z². σ is any automorphism of C extending ζ₈ ↦ ζ₈³; it fixes √−2 and negates √2 and i, and Gal(F/K) = {1, σ|_F} (AX-1 §1; AY-1 out line 4). Complex conjugation is ζ₈ ↦ ζ₈⁷. The real places ι₁ (√2 > 0) and ι₂ (√2 < 0) of F⁺ are swapped by σ.

### 1.3 The three groups (COMPUTED; AX-1 §1, R1; AY-1 out lines 5–9; AY-3 §1)

- **(d)** G″ = G₃₁·μ₈ = ⟨G₃₁, ζ₈I⟩ ⊂ GL₄(Q(ζ₈)), G₃₁ generated by the unitary reflections in (1,0,0,0), (1,−1,0,0), (0,1,−1,0), (0,0,1,−1), (0,0,1,i), (1,1,1,1). |G₃₁| = 46 080, |G″| = 92 160, [G″ : G₃₁] = 2; the 60 reflections form one class. Invariant form H₀ = I.
- **(e)** G″ = W(E₈)·μ₈ = ⟨W(E₈), ζ₈I⟩ ⊂ GL₈(Q(ζ₈)), elements ζ₈^s·w with s ∈ {0,1,2,3} and w ∈ W(E₈) unique; a class is a pair (W-class, s); |G″| = 4·|W(E₈)| = 2 786 918 400; G″/W(E₈) ≅ C₄. Invariant form H₀ = C, the E₈ Cartan matrix (det C = 1). The reflections of G″ are exactly the 120 reflections of W(E₈) (AY-3 §1, PROVED).
- **(f)** G″ = M·μ₄ = ⟨W(F₄), τ, iI⟩, τ = φ/√2, φ = diag(H, H), H = [[1,1],[1,−1]] (rStation 115 §2.3); |G″| = 4608, |W(F₄)| = 1152; G″/W(F₄) ≅ C₂ × C₂ with cosets W, iW, τW, iτW. The 24 reflections of W(F₄) (12 long, 12 short) form one G″-class, because τ swaps long and short roots. H₀ = I.

In all three cases U is absolutely irreducible (⟨χ_U, χ_U⟩ = 1) and Q(χ_U) = Q(ζ₈). Orders (AY-2 out line O32, quoted in AY-2 §4.7): |G₃₁·μ₈| = 2¹¹·3²·5, |W(E₈)·μ₈| = 2¹⁶·3⁵·5²·7, |M·μ₄| = 2⁹·3².

### 1.4 The configurations (Table 1 of rStation 115, CLAIMED; reproduced COMPUTED)

Spectra are written as exponents j/o with multiplicities as subscripts. Sizes are G″-class sizes for (d), (f) and W(E₈)-class sizes for (e) (AX-1 §2.2).

| class | form | special (non-reflection) points | refl. | N′ |
|---|---|---|---|---|
| (d) | I | 2 × L, L = (240; 0₂,½₂) in ζ₈G₃₁ | 10 | 12 |
| (d) | II | 2 × L + c, c one of (30; 0₂,½₂), (360; 0₂,½₂), (640; 0₂,⅓,⅔), (180; 0₂,¼,¾), in G₃₁ | 8 | 11 |
| (d) | III | L + L′, L′ one of (1440; 0,¼,½,¾), (2880; 0,¼,½,¾), (720; 0,⅛,½,⅞), (720; 0,⅜,½,⅝), in ζ₈G₃₁ | 9 | 11 |
| (e) | I | L₁ = (3 628 800, s=1; 0₂,¼₂,½₂,¾₂), L₂ = (3 628 800, s=3; same) | 10 | 12 |
| (e) | II | L₁, L₂ + (3780, s=0; 0₆,½₂) or (2240, s=0; 0₆,⅓,⅔) | 8 | 11 |
| (e) | III | L₁ + one of A = (10 886 400, s=3; 0,⅛,…,⅞), B = (43 545 600, s=3; same), C = (14 515 200, s=3; 0,1/24,¼,⅜,½,17/24,¾,⅞), D = (14 515 200, s=3; 0,5/24,¼,⅜,½,13/24,¾,⅞) | 9 | 11 |
| (e) | III | L₂ + one of A = (10 886 400, s=1; 0,⅛,…,⅞), B = (43 545 600, s=1; same), C = (14 515 200, s=1; 0,⅛,¼,11/24,½,⅝,¾,19/24), D = (14 515 200, s=1; 0,⅛,¼,7/24,½,⅝,¾,23/24) | 9 | 11 |
| (f) | — | A (12; 0₂,½₂) in iW, B (72; 0₂,½₂) in τW, C (24; 0₂,½₂) in iτW | 8 | 11 |

Reproduction (COMPUTED): an independent enumeration (rank sum, Chevalley–Weil balance h^{1,0}(U^t) = 3 for every Galois conjugate, nonzero structure constant, a twisted point) gives exactly these 9 + 11 + 1 rows; "comparison with rStation 115 Table 1 … AGREE" (`ax1-q2-certificates.out`, lines `ROW`; AX-1 §2.3). AY-1 reproduced the (d) and (f) rows independently: 9 twisted and 103 untwisted (d) multisets, one generating (f) multiset (`ay1-ax1-reimpl.out` lines 10–19, 20–43; review §4.2, VALID 0.96). AY-3 re-identified the 11 (e) rows (`ay3-e-we8mu8-components.out` P1). AX-2 and AY-2 separate same-spectrum classes by centralizer order (AX-2 R2; AY-2 §4.10). **No disagreement with rStation 115 was found** in any of these sources.

### 1.5 Nielsen classes and Hurwitz components

For a multiset 𝒞 of N′ classes, Ni(𝒞) is the set of tuples (g₁, …, g_{N′}) ∈ G″^{N′} with g₁⋯g_{N′} = 1, ⟨g_i⟩ = G″ and class multiset 𝒞. The braid group acts by σ_i: (…, a, b, …) ↦ (…, aba⁻¹, a, …). A **Hurwitz component** is a B_{N′}-orbit on Ni(𝒞). **No quotient by Inn(G″) or Aut(G″) is taken anywhere in this note**; inner automorphisms enter only through Lemma L3 below, which is a statement about braids.

### 1.6 Theorem A and Corollary C (cited; `at2` §§2.3–2.5, 3.5)

For T ∈ Ni(𝒞), A ∈ {U, U^∨} and γ ∈ Stab(T) ⊂ B_{N′}, let M = ρ_T^A(γ) be the monodromy on H¹_par(P¹ ∖ D, 𝕃_A) (cocycle model), and P₀(M) the monic factor of charpoly M whose roots are not roots of unity.

**Theorem A** (`at2` §2.3; PROVED in `an1-criterion-v2.md`; blind review VALID after repairs R2–R7, confidence 0.85, for N = 12 and N = 11; the repairs are not re-reviewed). If (H-a) P₀(M) ≠ 1 and (H-b) for all roots λ of P₀(M) and μ of σ(P₀(M)), μ/λ is not a root of unity, then no maximal descended source for (G″, U, 𝒞) over K has its Hurwitz image in the component of T. (H-a) and (H-b) are invariant along braids and under simultaneous conjugation.

**Test B2** (`at2` §2.5; VALID 0.95). With F ⊂ Q(ζ_n), R = charpoly(C(σP₀) ⊗ C(P₀)⁻¹) and 𝒩 = ∏_{κ ∈ Gal(Q(ζ_n)/Q)} κ(R) ∈ Q[x]: if no irreducible factor of 𝒩 is cyclotomic, (H-b) holds. Here n = 8 and 𝒩 has four factors.

**Test B1** (`at2` §2.4; VALID 0.95 in its corrected scope; FALSE as originally stated for general F). If charpoly M = Φ·(x² − τx + 1) with Φ a product of cyclotomic factors, τ ∈ F ∩ ℝ, **σ(τ) ∈ ℝ**, and exactly one of |τ|, |σ(τ)| exceeds 2, then (H-a), (H-b) hold. Here F/Q is abelian, so F ∩ ℝ = Q(√2) is Galois and σ(τ) ∈ ℝ automatically: every B1 use below is within the corrected scope.

**Corollary C** (`at2` §3.5; blind-reviewed VALID 0.85). If every B_N-orbit on Ni(𝒞) contains a tuple satisfying the hypotheses of Theorem A, no maximal descended source exists for (G″, U, 𝒞).

**Hypotheses of Theorem A for K = Q(√−2)** (PROVED, AX-1 §1; AY-1 review §4.1, VALID 0.9): K imaginary quadratic and F ⊋ K with [F : Q] = 4; σ fixes √−2 and moves √2; U irreducible and realized over F (all generators have entries in Q(ζ₈), τ has entries ±1/√2 ∈ Q(√2)); A ∈ {U, U^∨} (AX-1 certificates use row vectors, AY-1 column vectors, i.e. A = U; Theorem A covers both); B2 with n = 8; B1 within the corrected scope.

---

## 2. Certificates: format

Each certificate is a braid γ = T_A^{o_A} T_B^{o_B} (full twists of two overlapping blocks A, B of consecutive points, raised to the orders of the block products, or, in AY-1, to the least power making the block product scalar), asserted to fix the tuple; the monodromy M on H¹_par (dim 6; dim Z¹_par / B¹ = 10 / 4 for (d), (f) and 14 / 8 for (e)); P₀ = x² − τx + 1 with τ ∈ Z[√2] in the AX-1 and AY-3 runs; σ(P₀) ≠ P₀; 𝒩 of degree 16, equal to R⁴ with R irreducible of degree 4 and **no cyclotomic factor** (B2); B1 "holds" when exactly one of |τ|, |σ(τ)| exceeds 2, "n/a" when both do (AX-1 §5; AY-3 §5). AY-1 also uses certificates with a scalar z ≠ 1 in which P₀ need not be reciprocal; these are certified by B2 only (AY-1 review §4.6). Chevalley–Weil Hodge numbers (3,3) hold for every Galois conjugate of U in every configuration (AX-1 R5; AY-3 §5).

---

## 3. Classes (d) and (f): Proposition AX

### 3.1 General braid lemmas (PROVED; AX-1 §4.1; AY-1 review §4.3, VALID 0.92)

- **L1 (normal position).** σ_j⁻¹ moves the entry at position j + 1 one place left unchanged. Hence every tuple braids to one whose special entries come first, in any prescribed order of their classes.
- **L2 (product-one blocks).** A block X of consecutive entries with product 1 passes any adjacent entry t unchanged, and (t, X) ↦ (t, t⁻¹Xt). Consequence L2′: in T = (X, Y) with product 1, X may be replaced by gXg⁻¹ for any g ∈ ⟨Y⟩.
- **L3 (inner automorphisms are braids).** If T has product 1, every simultaneous conjugate of T by an element of ⟨T⟩ lies in B_N·T.
  *Proof (AY-1 §4.3).* The full twist Δ² on strands 2..N conjugates by t₂⋯t_N = t₁⁻¹ and fixes t₁, so conjugation by t₁ is realized. The rotation ρ = σ₁⋯σ_{N−1} maps T to a conjugate of the rotated tuple. The set H(T) = {g : gTg⁻¹ ∈ B_N·T} is a subgroup with H(Tβ) = H(T); it contains t₁ and, by rotation and induction, every t_i, hence ⟨T⟩. ∎
- **L4 (soundness).** Any explicit braid word maps a tuple into its own orbit. Restricted-move classes used in the computations are therefore contained in single orbits; completeness of the restricted moves is not used.

### 3.2 (f): one component (Theorem F)

**COMPUTED inputs** (`ax1-f-f4mu4.out` F2–F4; reproduced by AY-1, `ay1-ax1-reimpl.out` lines 45–54):
- pair-free tuples of the 24 reflections: PF₂, PF₃, PF₄ = 4, 26, 199 Inn-classes (552, 11 520, 181 440 tuples); **PF₅ = ∅**;
- cores (the three specials first, then four reflections, product 1) modulo Inn: 62 976 canonical forms; under restricted moves 4 classes, with generated groups of orders 4608, 64, 256, 256; **exactly one class (55 296 forms) generates G″**;
- exchange lemma: for each non-generating class and each reflection outside the core group (20, 16, 16 cases) a restricted-move search produces a core generating a strictly larger group (orders 256 or 4608).

**Theorem F** (PROVED + COMPUTED, AX-1 §4.2; AY-1: VALID, 0.92). *Ni(f) is a single B₁₁-orbit.*

*Proof.* Let T ∈ Ni(f).
1. By L1, T ∼ (a, b, c, β) with a, b, c the specials and β eight reflections.
2. Since PF₅ = ∅, a braid on five reflection positions creates an equal adjacent pair, which L2 moves to the end; repeating on the remaining six reflections gives T ∼ (K, s₁, s₁, s₂, s₂) with K a core of product 1.
3. If ⟨K⟩ ≠ G″, some s_i ∉ ⟨K⟩ because T generates. Move that pair next to K. Up to a braid on 7 strands and conjugation, K is the representative K₀ of its restricted class; the exchange lemma gives a core K′ with |⟨K′⟩| > |⟨K₀⟩|. The orders lie in {64, 256, 4608}, so after at most two steps ⟨K⟩ = G″.
4. With ⟨K⟩ = G″, K lies in the unique generating class, so K ∼ K₁ for a fixed generating core K₁ (by L3, conjugation is a braid on the 7 strands). By L2′ each pair (s, s) can be conjugated by ⟨K₁⟩ = G″, and the 24 reflections are one G″-class, so s may be replaced by a fixed s₀.
5. Hence T ∼ (K₁, s₀, s₀, s₀, s₀). Ni(f) ≠ ∅, so there is exactly one orbit. ∎

**Certificate** (COMPUTED). Two witness tuples of Ni(f) are certified by B2 and B1 with τ = −6 + 4√2 and −6 − 4√2 (`ax1-q2-certificates.out`, rows `f-row14`, tuples 1401, 1402; AX-1 §5.1). AY-1 certified two tuples of the same orbit independently, one with τ = −14 + 8√2 (`ay1-ax1-reimpl.out` lines 55–60; review §4.4).

### 3.3 (d): a finite set meeting every component

**Why the pair-free method fails for G₃₁** (COMPUTED, motivation only; `ax1-d-g31mu8-I.out` part P; not re-verified by AY-1): PF₂, …, PF₅ = 4, 43, 1052, 29 148 Inn-classes and a seeded 6-tuple of reflections is pair-free, so PF₆ ≠ ∅. G₃₁ is not a real reflection group, so LR16 and DL24 do not apply.

**Fibre method** (PROVED from COMPUTED inputs; AX-1 §4.3; AY-1 review §§4.5–4.6). Let K = O₂(G″), of order 128; Ḡ = G″/K ≅ S₆ (IdGroup [720, 763]); the 60 reflections fall into 15 fibres of four, permuted faithfully by Ḡ (COMPUTED, `ay1-ax1-reimpl.out` line 63). A *marked base tuple* is the image of a tuple in Ḡ with each entry marked by its G″-class.

- **D1.** π: Ni(𝒞) → {marked base tuples} is B_N-equivariant; images generate Ḡ.
- **D2 (base normal form).** At base level PF₆ = ∅ (base PF₂, …, PF₅ = 2, 8, 44, 216 Inn-classes). The pair-free/core/exchange argument of §3.2, run at base level with cores of c reflection images (c = 6 for (I) and for (II) with c of size 30, whose image is trivial; c = 4 for the other (II); c = 5 for (III)), shows that every generating marked base tuple is braid-equivalent, up to conjugation in Ḡ, to ḡ = (K̄₁, τ₀, …, τ₀). In every configuration there is exactly one generating base core class (COMPUTED in both implementations), hence one ḡ.
- **D3.** Every component 𝒪 meets the fibre F(ḡ) = {product-one tuples T of type 𝒞 : π(T) = ḡ}. *Proof:* for T ∈ 𝒪 choose β with π(βT) = h̄ḡh̄⁻¹ and a lift h of h̄; then h⁻¹(βT)h ∈ F(ḡ), and it lies in 𝒪 by L3 because βT generates G″. ∎
- **D4.** For any set Γ′ of braids fixing the marked tuple ḡ, each 𝒪 ∩ F(ḡ) is a union of ⟨Γ′⟩-orbits and is stable under K-conjugation (L3). Hence one representative per ⟨Γ′, K⟩-orbit on the generating part of F(ḡ) gives a set meeting every component; its size is an upper bound for the number of components. Γ′ need not be the full stabilizer, which affects only sharpness.

AY-1 re-derived D1–D4 and found no hidden assumption (lift, K-conjugation, marking, generation); marks never collide in ḡ because L̄, R̄, c̄ and L̄′ lie in distinct S₆-classes or are trivial (AY-1 §4.6).

**Fibre sizes** F(ḡ)/K (COMPUTED by AX-1 and reproduced exactly by AY-1, `ay1-ax1-reimpl.out` lines 83, 106, 119, 135, 151, 161, 174, 184, 209): 262 144 ((I)); 491 520, 131 072, 262 144, 65 536 ((II) with c of size 30, 360, 640, 180); 131 072, 131 072, 32 768, 32 768 ((III) with L′ of size 1440, 2880, 720 (⅛), 720 (⅜)).

**The certified covering set of the AY-1 referee** (PROVED + COMPUTED by AY-1; single referee, not independently reviewed). With its own seeded family Γ′, AY-1 obtains the following numbers of generating representatives, every one of which generates G″ and carries a B2 certificate (`ay1-ax1-reimpl.out` lines 84, 107, 120, 136, 152, 162, 175, 185, 210; total at line 215):

| configuration | N′ | covering set (AY-1) | upper bound U (AX-1) | B1 also holds (AY-1) |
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

(B1 counts from AY-1 review §4.6, "4 + 0 + 0 + 3 + 0 + 0 + 1 + 3 + 0 = 11". AX-1's 279 representatives are all certified by B2, B1 on 177 (AX-1 R10, §5.2); AY-1 rated AX-1's specific bounds and 279 tuples "GAP (repairable, inessential)", 0.8 / 0.9, because they depend on AX-1's withheld Γ′ and were superseded, while R10's conclusion is VALID.)

**Corollary 3.3** (PROVED + COMPUTED by the AY-1 referee, single referee, not independently reviewed; AY-1 review §4.6, out line 216). *Each of (d)(II) with c = (180; 0₂,¼,¾), (d)(III) with L′ = (2880; 0,¼,½,¾) and (d)(III) with L′ = (720; 0,⅜,½,⅝) has exactly one Hurwitz component.* (The covering set has one element and Ni ≠ ∅.) For the other six configurations: 1 ≤ count ≤ 5, 2, 3, 3, 2, 6 respectively ((I); (II) c = 30, 360, 640; (III) L′ = 1440, 720 ⅛). **Exact counts: OPEN.**

AY-1 verdict on the covering argument: **VALID, 0.90** ("re-established with my own set of 24 certified tuples", review §5).

### 3.4 Certificates on (d)

Every element of the AY-1 covering set (24 tuples) and of the AX-1 set (279 tuples) is certified by B2 (COMPUTED; `ay1-ax1-reimpl.out` lines 85–214; `ax1-d-g31mu8-*.out` part C). The two witness tuples per configuration in `ax1-q2-certificates.out` (AX-1 §5.1) are also certified. Hence **every component of every (d) configuration carries a Theorem A certificate** (AX-1 R10; AY-1 item 16, VALID 0.9 for the conclusion). The certificate engine was checked against Fox calculus on explicit braid words (AY-1 out lines 61, 217, 218).

### 3.5 Proposition AX

**Proposition AX** (PROVED; CONDITIONAL on (C1)–(C3); AY-1 verdicts as listed; **verified (working level)**). Let K = Q(√−2).
1. **(f)** For (M·μ₄, U, (f)) there is no descended source with period image of dimension ≥ 8 (= N′ − 3, rStation 115's (H3)). *By Theorem F and the certificates of §3.2.* AY-1: VALID, CONDITIONAL, 0.88.
2. **(d)(II), (d)(III)** For each of the eight N′ = 11 configurations of (d), there is no descended source with period image of dimension ≥ 8. *By D3, D4 and the certificates of §3.4.* AY-1: VALID, CONDITIONAL, 0.87.
3. **(d)(I)** For (G₃₁·μ₈, U, [L, L, R¹⁰]) there is no descended source of **maximal** period dimension 9. The 8-dimensional divisor case is not covered. AY-1: VALID, CONDITIONAL, 0.87.

For N′ = 11 the Hurwitz space has dimension N′ − 3 = 8, so "≥ 8" and "maximal" coincide (AY-1 §5).

*Proof.* Corollary C (§1.6) with the component statements of §§3.2–3.4. ∎

**Conditions.**
- **(C1)** Relevance rests on rStation 115 Theorem 3 (CLAIMED): it is what makes these the configurations of a descended reflection-type source over Q(√−2). The source definitions are those of rStation 75 v2 (CLAIMED).
- **(C2)** Theorem A and Corollary C in their repaired v2 form (blind review VALID after R2–R7, 0.85; the repairs are not re-reviewed); B2 (VALID 0.95); B1 only within its corrected scope.
- **(C3)** The component arguments (L1–L4, Theorem F, D1–D4) have been re-derived and recomputed by one referee (AY-1) independently of the author; a second referee would discharge (C3) fully (AY-1 §5).

**Scope.** (d)(I) and (f), (d)(II), (d)(III) as stated; for (d)(I) only maximal (9-dimensional) sources. Nothing about Weil classes or their algebraicity; nothing about rStation 115 §6's Zariski-closure question, which is stronger than what Theorem A needs (AX-1 §7).

---

## 4. Class (e) W(E₈)·μ₈

All statements of this section come from AY-3 (`research/notes/ay3-e-we8mu8-components.md`, with its appended "Orchestrator erratum (Phase AZ)"). Status of (e)(I) and (e)(III): blind-reviewed by AZ-1 with an independent exact reimplementation (`research/reviews/az1-e-we8mu8-blind.md`, `research/experiments/az1-ay3-reimpl.py`): VALID, hence verified (working level), CONDITIONAL. Status of (e)(II): one component each, certified, by `research/notes/az2-e2-components.md` (AZ-2; PROVED + COMPUTED + CITED, **unreviewed**, single implementation; §4.10).

### 4.1 Normal position and pair classes (PROVED + COMPUTED; AY-3 §1)

For (e)(I) and (e)(III) there are two specials: S₁ with W-part w ∈ C₈ (the W-class of (x⁴+1)², |C₈| = 3 628 800, |C_W| = 192), s₁ ∈ {1, 3}, and S₂ with s₂ = 4 − s₁. In normal position T = (S₁, S₂, b₁, …, b_m) with m = 10 ((I)) or 9 ((III)); the block is a reflection factorization of x := (S₁S₂)⁻¹ ∈ W (since ζ₈^{s₁+s₂} = −1 ∈ W). As det x = (−1)^m and ℓ(x) ≤ 8 (reflection length), **m − ℓ(x) ≥ 2** in every case. The twin configurations L₁ + X and L₂ + X have the same W-data and are exchanged by the automorphism ζ₈^s w ↦ ζ₈^{3s} w (PROVED, AY-3 §1); each is nevertheless treated by its own tuples.

A **pair class** is the pair (S₁, S₂) modulo simultaneous conjugation; with S₂ anchored at ζ₈^{s₂}u₀, pair classes are the C_W(u₀)-orbits on C₈. Their numbers (COMPUTED, `ay3-e-we8mu8-components.out` P2; completeness asserted by Σ orbit sizes = |C₈|): **39 248** for (I); **113 688** (III-A), **453 648** (III-B), **151 584** (III-C), **151 584** (III-D). (Problems III-X serve both twins L₁ + X and L₂ + X.)

**pqC test** (PROVED + COMPUTED, AY-3 §2): g ∈ W is parabolic quasi-Coxeter (pqC) iff some (equivalently, by DL24 Prop. 6, every) reduced reflection factorization generates the parabolic W_g. W(E₈) has 67 pqC classes of 112; the class C₈ is not pqC (`.out` P0).

### 4.2 Cited inputs (CITED; AY-3 §2, quoted from the fetched DL24 and LR16)

- **DL24 Lemma 2** (Carter): ℓ_red(g) = codim V^g, and a reflection t satisfies t ⩽_T g iff t ∈ W_g.
- **DL24 Lemma 4 = LR16 Cor. 1.4**: a factorization of g into N > k = ℓ(g) reflections lies in the Hurwitz orbit of a tuple (t₁, t₁, t₃, t₃, …, f) with f a reduced factorization of g. (Proof in LR16 is case-based and computer-assisted; DL24 reports a uniform proof [WY23], not fetched.)
- **DL24 Prop. 6** ([Weg17] + [BGRW17]): for g pqC, every reduced factorization of g generates W_g.
- **DL24 Prop. 8 (1)⇔(2)** ([BGRW17, Thm 1.1]): g is pqC iff the Hurwitz action on reduced reflection factorizations of g is transitive.

Hypotheses: W(E₈) is a finite Coxeter group acting without fixed vector on R⁸, so both sources apply (AY-3 §2). **DL24 Theorem 18 alone does not settle (e)(I)**: it classifies orbits of factorizations of one fixed pqC element, while braids in B₁₂ also move S₁, S₂ (hence x), and x is not pqC for 10 756 of the 39 248 pair classes of (I) (AY-3 §2.1). Theorem 18 is not used.

### 4.3 Braid lemmas for (e) (PROVED; AY-3 §3.1)

- (a) Normal position (L1); moreover any single block entry can be moved to the front of the block unchanged.
- (b) L3: for generating T, simultaneous conjugates of T lie in its orbit.
- (c) A product-one pair (p, p) passes any adjacent entry, and the full twist of (g, p, p) gives (g, gpg⁻¹, gpg⁻¹). Hence a pair can be conjugated by any word in the other entries.

### 4.4 Good-pair node lemma

For a pair class P with representative (ζ₈^{s₁}w, ζ₈^{s₂}u₀) put H_P = ⟨w, u₀, W_x⟩ ≤ W. P is **good** if x is pqC and H_P is transitive on the 120 reflections.

**Lemma 3.2** (PROVED; AY-3 §3.2; AZ-1: VALID, 0.95, CONDITIONAL on DL24 Lemma 4, Prop. 6, Prop. 8). If P is good, then (1) all product-one tuples (S₁, S₂, b) with b a reflection factorization of x of length m form a single B_N-orbit; (2) they all generate G″; (3) for every reflection r the orbit contains a tuple (S₁, S₂, r, r, …).

*Proof.* (1) By DL24 Lemma 4 the block braids to (p₁, p₁, …, p_k, p_k, f) with k = (m − ℓ(x))/2 ≥ 1 and f reduced; by Prop. 6, ⟨f⟩ = W_x. By 4.3(c) each pair can be conjugated by S₁, S₂ and the f_j, i.e. by H_P; by transitivity each p_i becomes a fixed p₀. By Prop. 8 f braids to a fixed reduced factorization f₀. So every such tuple lies in the orbit of (S₁, S₂, f₀, (p₀, p₀)^k). (2) ⟨T⟩ contains p₀ and its conjugates by w, u₀ and W_x, hence all reflections, hence W, hence ζ₈^{s₁} with s₁ odd, hence G″; generation is a braid invariant. (3) Take p₀ = r. ∎

### 4.5 Moves m, p, q (PROVED; asserted in the script; AY-3 §3.3)

For T = (S₁, S₂, r, …) in normal position, with S₂ re-anchored at ζ₈^{s₂}u₀:

| move | braid | new W-part of S₁ |
|---|---|---|
| m | σ₂⁻² | r w r |
| p | σ₂² | (u₀r)⁻¹ w (u₀r) |
| q | σ₂⁻¹ σ₁² σ₂⁻¹ | (rwr) w (rwr)⁻¹ |

### 4.6 Escape criteria

Let 𝒪 be a set of pair classes all of whose Nielsen tuples lie in one orbit 𝔒. For v ∉ 𝒪, a reflection r *escapes* from v if one of the moves from (S₁, S₂, r, …) lands in 𝒪; Bad(v) is the set of non-escaping reflections.

**Lemma 3.4** (PROVED; AY-3 §3.4; AZ-1: VALID, 0.94). Every Nielsen tuple with pair class v lies in 𝔒 if
- **(A)** x_v is pqC and some r ∈ W_{x_v} escapes; or
- **(B)** every orbit of H′_v on reflections contains an escaping reflection, where H′_v = ⟨w, u₀, W_x⟩ if x_v is pqC and ⟨w, u₀⟩ otherwise; or
- **(C)** Bad(v) = ∅, or ⟨w, u₀, Bad(v)⟩ is not transitive on reflections.

*Proof.* (A) By DL24 Lemma 4 and Prop. 8 the block braids to (f′, pairs) with f′ any reduced factorization of x; r ⩽_T x (DL24 Lemma 2), so some f′ starts with r; apply the escaping move. (B) By DL24 Lemma 4 the block braids to (p, p, …); p can be conjugated by S₁, S₂ and, if x is pqC, by W_x (Prop. 6), so it can be replaced by an escaping reflection of its H′_v-orbit placed first. (C) If some entry is not in Bad(v), move it to the front (4.3(a)) and escape. Otherwise all entries lie in μ₈·⟨w, u₀, Bad(v)⟩; if that group is intransitive on reflections it does not contain W, so T does not generate G″, which is impossible. ∎

### 4.7 Theorem 3.5

**Theorem 3.5** (PROVED from COMPUTED inputs and the CITED DL24 Lemma 2, Lemma 4 = LR16 Cor. 1.4, Prop. 6, Prop. 8; AY-3 §3.5; AZ-1: VALID, 0.92 for (e)(I) and for each of the eight (e)(III) configurations, every canonical input reproduced by an independent implementation, `az1-ay3-reimpl.out` l. 146–255; **verified (working level)**). *For (e)(I) and for each of the eight (e)(III) configurations, Ni(𝒞) is a single B_N-orbit (N = 12, resp. 11).*

COMPUTED inputs (`ay3-e-we8mu8-components.out` P2): (i) completeness of the pair enumeration; (ii) the good pair classes form one class under moves m and p between good classes; (iii) every non-good pair class is certified by Lemma 3.4 after finitely many rounds. (AY-3 wrote "within two rounds". For the synchronous procedure it describes, AZ-1 needs 4, 3, 3, 2, 2 rounds for I, III-A, III-B, III-C, III-D; a sequential ordered pass needs 2. The theorem needs only finitely many well-founded steps: AY-3 erratum, Phase AZ, item 1.)

| problem | configurations | pair classes | good | good classes (under m, p) | not good | escaped A / B / C (order-dependent) | not escaped |
|---|---|---|---|---|---|---|---|
| I | (e)(I) | 39 248 | 27 008 | 1 | 12 240 | 1465 / 10 696 / 79 | 0 |
| III-A | L₁+A, L₂+A | 113 688 | 93 460 | 1 | 20 228 | 8126 / 12 015 / 87 | 0 |
| III-B | L₁+B, L₂+B | 453 648 | 402 068 | 1 | 51 580 | 6533 / 45 026 / 21 | 0 |
| III-C | L₁+C, L₂+C | 151 584 | 133 990 | 1 | 17 594 | 2156 / 15 415 / 23 | 0 |
| III-D | L₁+D, L₂+D | 151 584 | 133 990 | 1 | 17 594 | 2147 / 15 406 / 41 | 0 |

(Numbers from AY-3 §3.5. AZ-1 reproduced every column exactly (`az1-ay3-reimpl.out` l. 146–248) except the A / B / C split, which depends on the order in which classes are processed: AZ-1's sequential split for I is 1462 / 10 705 / 73, and the note's splits for the isomorphic problems III-C and III-D differ.)

*Proof.* Bring T ∈ Ni(𝒞) to normal position and anchor its pair. If the pair class is good, T lies in the node of Lemma 3.2. Two good classes joined by a move m or p lie in one orbit (Lemma 3.2(3) supplies the tuple (S₁, S₂, r, r, …) to which the move applies); by (ii) all good nodes lie in one orbit 𝔒. By (iii) and Lemma 3.4, by induction on the round, every T with a non-good pair class lies in 𝔒. Ni(𝒞) ≠ ∅ (§4.8). ∎

### 4.8 Certificates for (e) (COMPUTED; `ay3-e-we8mu8-components.out` P4, lines 171–184; AY-3 §5)

| configuration | tuple | γ | τ | B2 | B1 | status |
|---|---|---|---|---|---|---|
| (e)(I) | 101 | T_[1,4]^4 T_[4,9]^8 | −16 − 12√2 | holds | holds | author's tuple, withheld from AZ-1 (consistent, 0.80); component certified independently by AZ-1 |
| (e)(I) | 102 | T_[2,9]^8 T_[6,11]^24 | −22 + 12√2 | holds | n/a | author's tuple, withheld from AZ-1 (consistent, 0.80); component certified independently by AZ-1 |
| (e)(III) L₁+A | 401 | T_[1,4]^24 T_[4,10]^24 | −52 + 36√2 | holds | holds | author's tuple, withheld from AZ-1 (consistent, 0.80); component certified independently by AZ-1 |
| (e)(III) L₁+B | 501 | T_[1,5]^24 T_[3,6]^2 | −16 − 9√2 | holds | n/a | author's tuple, withheld from AZ-1 (consistent, 0.80); component certified independently by AZ-1 |
| (e)(III) L₁+C | 601 | T_[3,7]^8 T_[6,10]^24 | −4 + 3√2 | holds | holds | author's tuple, withheld from AZ-1 (consistent, 0.80); component certified independently by AZ-1 |
| (e)(III) L₁+D | 701 | T_[1,2]^1 T_[2,4]^24 | −10 + 6√2 | holds | holds | author's tuple, withheld from AZ-1 (consistent, 0.80); component certified independently by AZ-1 |
| (e)(III) L₂+A | 801 | T_[1,4]^8 T_[2,5]^8 | −4 − 4√2 | holds | holds | author's tuple, withheld from AZ-1 (consistent, 0.80); component certified independently by AZ-1 |
| (e)(III) L₂+B | 901 | T_[2,5]^24 T_[5,9]^8 | −4 − 3√2 | holds | holds | author's tuple, withheld from AZ-1 (consistent, 0.80); component certified independently by AZ-1 |
| (e)(III) L₂+C | 1001 | T_[1,7]^3 T_[6,10]^8 | −10 − 6√2 | holds | holds | author's tuple, withheld from AZ-1 (consistent, 0.80); component certified independently by AZ-1 |
| (e)(III) L₂+D | 1101 | T_[2,8]^24 T_[4,10]^10 | −40 − 21√2 | holds | n/a | author's tuple, withheld from AZ-1 (consistent, 0.80); component certified independently by AZ-1 |
| (e)(II)+3780 | 201 | T_[2,4]^2 T_[4,9]^24 | −46 − 24√2 | holds | n/a | AY-3 witness; reproduced with the same γ, τ by AZ-2 (`az2-e2-components.out` l. 235); in the unique component (Theorem 4.11, unreviewed) |
| (e)(II)+3780 | 202 | T_[3,5]^24 T_[5,8]^8 | −2 − 2√2 | holds | holds | AY-3 witness; reproduced by AZ-2 (l. 236); unique component (unreviewed) |
| (e)(II)+3780 | 203 | T_[1,3]^18 T_[2,5]^8 | −22 + 12√2 | holds | n/a | new AZ-2 tuple from a non-transitive pair class (l. 237); unique component (unreviewed) |
| (e)(II)+2240 | 301 | T_[1,4]^9 T_[2,6]^8 | −10 + 6√2 | holds | holds | AY-3 witness; reproduced by AZ-2 (l. 238); unique component (unreviewed) |
| (e)(II)+2240 | 302 | T_[1,5]^8 T_[3,6]^8 | −8 + 7√2 | holds | holds | AY-3 witness; reproduced by AZ-2 (l. 239); unique component (unreviewed) |
| (e)(II)+2240 | 303 | T_[2,4]^6 T_[4,10]^8 | −12 − √2 | holds | n/a | new AZ-2 tuple from a non-transitive pair class (l. 240); unique component (unreviewed) |

In the L₁+D row the block [1,2] has product 1, so T_[1,2]^1 fixes the tuple; γ is a stabilizer braid and the certificate is computed for it as printed (AY-3 §5). AX-1 certified a further 22 (e) witness tuples (two per configuration, `ax1-q2-certificates.out`, AX-1 §5.1); by Theorem 3.5 those of (e)(I) and (e)(III) lie in the unique component. No representative failed (no `NOCERT` line).

**Independent certificates (AZ-1; COMPUTED).** The AZ-1 referee, who did not see the tuples above, certified ten tuples of its own construction: two for (e)(I) and one for each (e)(III) configuration, with H¹_par computed by its own cocycle code (Z¹_par / B¹ / H¹_par = 14 / 8 / 6), Chevalley–Weil (3,3), a stabilizer braid γ asserted to fix the tuple, σ(P₀) ≠ P₀ and test B2 on all ten; B1 on six (`az1-ay3-reimpl.out` l. 257–511; review §4.7, VALID 0.96). With Theorem 3.5, each of the nine components carries a Theorem A certificate independently of the author's tuples.

### 4.9 Proposition AY

**Proposition AY** (PROVED; CONDITIONAL on (C1), (C2) of §3.5 and on (C3′) the cited DL24/LR16 results — computer-assisted for E₈ in LR16 and BGRW17, with uniform proofs for Weyl groups in [WY23]; [Weg17] not fetched — (C4′) the pair-graph computation, now implemented twice (AY-3; AZ-1, same proof architecture), and (C5′) the correctness of GAP 4.14.0 and python-flint 0.6.0; AY-3 §6 and its Phase AZ erratum; AZ-1 review Part 5).
1. **(e)(I)** [L₁, L₂, R¹⁰]: there is no descended source of maximal period dimension 9; the divisor case is not claimed. (AZ-1: VALID as a CONDITIONAL statement, 0.88; verified (working level).)
2. **(e)(III)**, each of the eight configurations: there is no descended source with period image of dimension ≥ 8. (AZ-1: VALID as a CONDITIONAL statement, 0.88; verified (working level).)
3. **(e)(II)**: AY-3 claims nothing here; the Phase AZ result is Proposition AZ-2 in §4.10 (unreviewed).

### 4.10 (e)(II): one component each (AZ-2; PROVED + COMPUTED + CITED; unreviewed, single implementation)

Source: `research/notes/az2-e2-components.md` (AZ-2) with `research/experiments/az2-e2-components.py` / `.out`. **None of this subsection has been reviewed.**

*Background (AY-3 §4).* In normal position (L₁, L₂, c, b₁, …, b₈) the block product y_c = (L₁L₂c)⁻¹ may be elliptic (ℓ = 8), so the block need not contain a pair and Lemma 3.2 does not apply. AY-3 analysed only the triples (P₀, c) over one anchor pair P₀ (PROVED + COMPUTED, `ay3-e-we8mu8-components.out` P3; AY-3 §4):

| configuration | triple classes | ℓ(x_c) distribution | good | classes of good triples | escaped (A/B/C) | undecided in AY-3 | after AZ-2 |
|---|---|---|---|---|---|---|---|
| (e)(II)+3780 | 3780 | {4: 110, 6: 2077, 8: 1593} | 3569 | 1 | 0 / 26 / 0 | 185 (ℓ = 8, not pqC) | 184 decided by criterion D, the last one escapes at pair level (`az2-e2-components.out` l. 30, P6) |
| (e)(II)+2240 | 2240 | {6: 880, 8: 1360} | 1980 | 1 | 0 / 0 / 0 | 260 (ℓ = 8, not pqC) | all 260 decided by criterion D (l. 32) |

AZ-2 reproduces AY-3's numbers over P₀ exactly (P3).

*Method (AZ-2 §2; PROVED, unreviewed).*
- **One fibre problem per W-class of x′** (AZ-2 Lemma 2.4). If ⟨w_v, u₀⟩ is transitive on the 120 reflections, every tuple over the pair class v generates G″, a pair in the block can be conjugated to any reflection, and the moves that keep the pair (Hurwitz moves in the block; σ₃^{∓2}: c ↦ rcr, (cr)c(cr)⁻¹) do not involve w_v, u₀. Conjugation by g ∈ W carries the fibre problem over x′ = (L₁L₂)⁻¹ to the one over gx′g⁻¹. So the fibres are solved once per W-class of x′: 54 classes for the 34 064 transitive pair classes, instead of ≈ 1.5·10⁸ resp. 8.8·10⁷ triples (`az2-e2-components.out` l. 22).
- **Inside a fibre.** c is *good* if y_c = c⁻¹x′ is pqC with ℓ ≤ 6 or elliptic quasi-Coxeter (one orbit over c, every reflection available in position 4). Other vertices escape by (B) (ℓ ≤ 6: every reflection available through an LR16 pair) or by **criterion D** (ℓ = 8): the blocks with product y_c fall into classes according to the reflection subgroup W′ they generate; by [BGRW17, Cor. 1.3] each W′ gives one Hurwitz orbit, and by DL24 Lemma 2 applied in W′ every reflection of W′ can come first. A pruned search (AZ-2 Lemma 2.5) lists the W′ all of whose reflections fail to escape ("stuck").
- **Pair level** (AZ-2 Lemmas 2.6, 2.7, §2.6). Active pair classes (transitive, with a good vertex) are joined by the moves m, p, q. The D-stuck triples (1718 resp. 3108; at most 1 resp. 2 per fibre) escape by a pair move, using GAP conjugators that are asserted. The 5184 non-transitive pair classes (and, for 2240, the 13 transitive pair classes whose x′-class has no good vertex) are treated one (pair class, c) at a time, about 1.96·10⁷ resp. 1.16·10⁷ cases, by explicit escape rules (pair, hyp, gen, gen6, cmove, D), each proved in AZ-2 §2.6. Three rounds clear all of them (l. 172–184).

COMPUTED (`az2-e2-components.out`): in every x′-class with a good vertex the good vertices form one class (P4); the giant parts of the 34 064 resp. 34 051 active pair classes lie in one orbit (P5, l. 158–159); no stuck triple fails to escape (P6, l. 164–169); all 39 248 pair classes end in OKP (P7, l. 179, 184).

**Theorem 4.11** (AZ-2 Theorem 2.9; PROVED from the COMPUTED P2–P7 and the CITED DL24 Lemma 2, Prop. 6, Prop. 8, Carter's Lemma 3 (via DL24), LR16 Cor. 1.4, [BGRW17] Thm 1.1, Thm 1.2, Cor. 1.3; **unreviewed, single implementation**). *For each of (e)(II)+3780 and (e)(II)+2240, Ni(𝒞) is a single B₁₁-orbit.*

**Certificates** (COMPUTED, `az2-e2-components.out` P8, l. 235–240): three tuples per configuration, all certified by B2 (table in §4.8): 201, 202 and 301, 302 are AY-3's witnesses, reproduced with the same γ and τ; 203 and 303 are new tuples from a non-transitive pair class. B1 holds on 202, 301 and 302.

**Proposition AZ-2** (PROVED; CONDITIONAL on (C1), (C2) of §3.5; on the cited inputs — [BGRW17] Thm 1.1 is proved case by case and partly by computer (the E₆–E₈ step, and types F₄, H₃, H₄), its Cor. 1.3 also uses a theorem of Dyer (not fetched), and LR16 Cor. 1.4 is computer-assisted, with a uniform proof in [WY23]; on AZ-2's arguments, which are unreviewed; and on a single implementation that reuses AY-3 code). *For each of the two (e)(II) configurations there is no descended source with period image of dimension ≥ 8 (= N′ − 3, rStation 115's (H3) level).*

Still to be done for (e)(II): a blind review of AZ-2 §2 (in particular Lemma 2.5, D-availability through [BGRW17] Cor. 1.3, and the rules of §2.6) and an independent reimplementation of P4–P7.

---

## 5. Theorem 6: the discriminant restriction and the integral inert-prime screen

This section reproduces AX-2 §§2–5 with the three corrections found by AY-2 folded in (see §5.8). Conventions (AX-2 §2.2): for a K-Hermitian space (W_K, h_K) of signature (3,3), δ_K := (−1)³ det h_K ∈ Q^×_{>0}/N(K^×), and S(δ) = {p : (δ, −2)_p = −1}; δ_K is split iff δ_K ≡ 1. For the F-Hermitian space, δ_F := (−1)³ det h_F ∈ F⁺^×/N_{F/F⁺}(F^×). In both cases h = ε·S with S the cup form and ε purely imaginary; changing ε or rescaling the form changes det by a sixth power or a square of an element of F⁺ (a norm).

**Setting for this section.** A descended source as in §1.1 with B = P¹, B′ ≅ P¹, (H2) (V realized over K) **assumed**, G replaced by its image in GL(V); the Weil space is W_K = H¹_par(B°, 𝕍_K) with h_K = √−2·S_K built from a G-invariant positive definite K-Hermitian form h_V. No dimension condition (H3) is used.

### 5.1 Proposition 1 (the restriction map)

**Proposition 1** (PROVED, AX-2 §3; AY-2: VALID 0.95 for (1)–(2), 0.92 for (3); COMPUTED on all primes < 400 and all 1824 squarefree x ≤ 3000, `ay2-ax2-reimpl.out` O4–O16). Let res: Q^×/N(K^×) → F⁺^×/N_{F/F⁺}(F^×) be induced by Q ⊂ F⁺ (well defined since N_{K/Q} = N_{F/F⁺} on K).
1. For x ∈ Q^×, res(x) = 1 iff x > 0 and v_p(x) is even for every prime p ≡ 7 mod 8.
2. Equivalently, for x > 0: res(x) = 1 iff S(x) ⊂ {2} ∪ {q ≡ 5 mod 8}. So ker res consists of the split class and the classes carried by primes ≡ 5 mod 8, such as [5], [13], [29], [65].
3. Im res is the group of σ-invariant classes.

*Proof.* Primes p ≢ 7 mod 8 have trivial image: 2 = N(1 + i), p ≡ 1 mod 4 is a norm from Q(i), and p ≡ 3 mod 8 is a norm from K, and N_{F/F⁺} restricts to these norms. A prime p ≡ 7 mod 8 splits in F⁺ (2 is a square mod p) with F⁺_𝔭 ≅ Q_p, and (x, −1)_𝔭 = (−1)^{v_p(x)(p−1)/2} = (−1)^{v_p(x)}; negative x has symbol −1 at both real places. This gives (1). For (2): for p ≡ 5, 7 mod 8, −2 is a nonresidue, so (x, −2)_p = (−1)^{v_p(x)}; for p ≡ 1, 3 mod 8 the symbol is 1; the prime 2 is fixed by the product formula. For (3): res(x) is σ-invariant. At odd places of F⁺ not above p ≡ 7 mod 8 the residue field has order ≡ 1 mod 4, so every symbol is 1; a class is determined by its symbols at ι₁, ι₂, at the places above p ≡ 7 mod 8, and at (√2), the last fixed by the product formula. A σ-invariant class c has the same symbols as res(±∏p) for suitable p ≡ 7 mod 8, hence equals it by the Hasse norm theorem for the cyclic extension F/F⁺ (CITED). ∎

### 5.2 Lemma 2 (comparison)

**Lemma 2** (PROVED, AX-2 §4; AY-2: VALID 0.85; the Shapiro-with-forms step checked on paper only). Let a descended source of type (d), (e) or (f) be given and let s be any point of its parameter space. Then there are a tuple T(s) of the Nielsen class 𝒞 in our matrix model of G″ and an F-linear isomorphism (W_K(s) ⊗_K F, h_K ⊗ 1) ≅ (H¹_par(P¹ ∖ {N′ points}, 𝕃_{T(s)}), c·h_F(T(s))) with c ∈ F⁺ totally positive. Consequently **res(δ_K(s)) = [δ_F(T(s))]**, at every point and for every source dimension (including N′ = 12 divisors).

*Proof.*
1. *U′ is realized over F.* The central idempotent e of U′ has coefficients in Q(χ_{U′}) = F; U′ has multiplicity dim End_G(V) = 1 in Res_H V (Frobenius reciprocity, V absolutely irreducible); so e·(V_K ⊗ F) is an F-form of U′. No Schur-index hypothesis on U′ is needed.
2. *Orthogonal induction.* V_F = ⊕_{x ∈ G/H} x·U′_F. The induced form Ind(h_V|_{U′_F}) is G-invariant; invariant sesquilinear forms on V_F form a 1-dimensional space, so it equals h_V ⊗ F and the summands are h_V-orthogonal.
3. *Shapiro with forms.* With π: B′° → B° finite étale, 𝕍_F = π_*𝕌′_F with h_V the fibrewise orthogonal sum. π_* = π_! identifies H¹, H¹_c and the parabolic parts; the cup product on B composed with the trace equals the cup product on B′, since integration of the trace over B equals integration over B′. Points of B′ with trivial U-monodromy may be filled in, because H¹_par = H¹(B′, j_*𝕌′). (Standard topology, not fetched.)
4. *Base change* K → F is compatible with H¹_par and the forms.
5. *Transport to the model.* By the identification of (G″, U, 𝒞) with a Table-1 configuration (rStation 115 Theorem 3, CLAIMED), U′ and our U are F-forms with the same character, hence F-isomorphic via some ψ. The monodromy of 𝕌′_F, conjugated by ψ, is a generating product-one tuple T(s) of class multiset 𝒞 (generating because C° → B′° is a connected H-cover). ψ_*h_{U′} = c·H₀ with c ∈ F⁺^×, totally positive because both forms are positive definite (and c⁶ is a norm in any case). A possible Galois twist in the identification is harmless, since Theorem 4 uses only Galois-stable properties (AY-2 §4.3).
6. *Determinants.* With the same ε on both sides, det_F(h_K ⊗ 1) = det_K(h_K); a change of F-basis multiplies by a norm, and c contributes c⁶. ∎

*Remarks.* [δ_F] is constant along Hurwitz components (braid moves act by isometries; COMPUTED invariance under 30 random moves, AX-2 R3, and exact isometry under a move, AY-2 §4.1). Since res(δ_K) is σ-invariant, a component with σ-non-invariant [δ_F] would carry no descended source; this never occurs here (Theorem 4).

### 5.3 Proposition 3 (integral lemma)

**Proposition 3** (PROVED, AX-2 §5.1; AY-2: **VALID 0.9**; mod-𝔏 test at ℓ = 7 and ℓ = 23 on 88 reductions, `ay2-ax2-reimpl.out` O187–O191; hypothesis (a) shown necessary, O192–O193). Let F be a CM field with conjugation c, 𝔏 a prime of F with c(𝔏) = 𝔏, residue field k of odd characteristic ℓ, O = O_{F,(𝔏)}, Λ = O^u, H₀ ∈ GL_u(O) Hermitian, and T = (g₁, …, g_N) ∈ GL_u(O)^N H₀-unitary with g₁⋯g_N = 1. Assume
- **(a)** ℓ ∤ ord(g_i) for every i;
- **(b)** ⟨T⟩ has no nonzero fixed vector in k^u.

Then the parabolic lattice H¹_par(Λ) = {cocycles with c(γ_i) ∈ (1 − g_i)Λ}/{coboundaries} is O-free of rank Σ r_i − 2u (r_i = rk(1 − g_i)), commutes with reduction mod 𝔏 and with ⊗F, and the cup form S has unit Gram determinant on an O-basis. Consequently, in any F-basis, det S ∈ O^×·N_{F/F⁺}(F^×); if 𝔭 = 𝔏 ∩ F⁺ is inert in F/F⁺, then v_𝔭(det S) is even.

*Proof.* Write Q_i = g₁⋯g_{i−1}, φ(u_•) = Σ Q_i u_i on ⊕(1 − g_i)Λ and β(x) = ((1 − g_i)x)_i (genus-0 cocycle model).
1. *Splitting.* With m = ord g_i ∈ O^×, e_i = m⁻¹Σ_k g_i^k is an integral idempotent and Λ = Λ^{g_i} ⊕ (1 − g_i)Λ, the second summand free of rank r_i; from (1 − g)Σ_{k<m}(k+1)g^k = Σ_k g^k − m, 1 − g_i is invertible on it. Reduction preserves the splitting and the ranks. (Uses (a).)
2. *φ is surjective over k and over F.* If y is H₀-orthogonal to every Q_i(1 − g_i)E^u, unitarity gives Q_{i+1}⁻¹y = Q_i⁻¹y for all i, so y is fixed by all g_i, and y = 0 by (b). β is injective by (b).
3. *Freeness and base change.* By Nakayama φ is surjective, Z_Λ = ker φ is a free direct summand of rank Σ r_i − u, and β is split injective; so H¹_par(Λ) is free of rank Σ r_i − 2u and commutes with base change.
4. *Topology.* The cocycle condition is the kernel of H¹ → ⊕_i H¹(∂_i), i.e. the image of H¹_c → H¹, over any coefficient ring; the cup pairing is O-valued and reduces mod 𝔏 to the cup pairing over k.
5. *Nondegeneracy over k.* By Poincaré duality with local coefficients over a field (standard, not fetched), a class of H¹_par(k^u) pairing to zero with H¹_par lifts to H¹_c and pairs to zero with all of H¹(L^∨), hence vanishes.
6. *Change of basis* multiplies det by N_{F/F⁺}(det A); for 𝔭 inert, v_𝔭(N(a)) = 2v_𝔏(a). ∎

Hypothesis (a) **cannot be dropped**: for the two Q(i), W(E₈)·μ₄ classes of local order 12, the prime 3 (inert in Q(i)) divides the order, the ranks are not preserved mod 3, dim H¹_par(F₉⁸) = 5 ≠ 6, and v₃(δ) is odd (COMPUTED, AY-2 §4.4, O192–O193).

### 5.4 Theorem 4 (δ_F is trivial on every component)

**Theorem 4** (PROVED, AX-2 §5.2 as corrected; AY-2: **VALID 0.9**). Let T be any generating product-one tuple of G″ in a Table-1 configuration of (d), (e) or (f), on any Hurwitz component. Then [δ_F(T)] = 1 in F⁺^×/N(F^×).

*Proof.* Place by place over F⁺.
- *Real places.* The configurations are balanced (h^{1,0}(U^t) = 3 for every Galois conjugate; COMPUTED for all 21 multisets, AX-2 R1, AY-2 O65); by the Hodge–Riemann relations (standard, not fetched) iS has signature (3,3) at ι₁ and ι₂, so (−1)³ det(iS) > 0 there.
- *Odd places not above p ≡ 7 mod 8.* Np ≡ 1 mod 4, so −1 is a local square and the symbol is 1.
- *Places 𝔭 above ℓ ≡ 7 mod 8.* 𝔭 is inert in F and 𝔏 = 𝔭O_F is c-stable. Apply Proposition 3 with Λ = O_{F,(𝔏)}^u:
  - *integrality:* the generators have entries in Z[ζ₈, ½] for G₃₁·μ₈ and M·μ₄; W(E₈)·μ₈ is integral in root coordinates;
  - *unimodularity:* H₀ = I for (d), (f) and H₀ = C (det C = 1) for (e);
  - *(a):* every special class of Table 1 has order dividing 24 (COMPUTED, AY-2 O66) and reflections have order 2; ℓ ≥ 7 is prime to these;
  - *(b):* a vector v fixed by the reflection s_a in a root a satisfies H₀(a, v) = 0. **We use only the following roots:** the reflections in e₁, …, e₄ (H₀(a,a) = 1), which lie in G₃₁ and in W(F₄), and the reflections in the simple roots of E₈ (Gram matrix C). These roots form a basis with unimodular Gram matrix (I, resp. C), so a vector of k^u fixed by all of them is 0. As T generates G″, which contains these reflections, (b) holds.
  Hence v_𝔭(δ_F) is even and the symbol (−1)^{v_𝔭(δ_F)(N𝔭−1)/2} equals 1.
- *Dyadic place (√2).* The product formula forces symbol 1. ∎

*Remarks.* For (d) and (f) no prime ≡ 7 mod 8 divides |G″|, so any generating balanced tuple suffices. For (e), 7 divides |W(E₈)|, and the Table-1 restriction that special local orders divide 24 is **genuinely used** (AY-2 §5, condition 3). The theorem makes component censuses unnecessary for the discriminant question. On the computed witnesses (AX-2 §6.3, 42 tuples; AY-2, 42 independent tuples, O73–O135, O208) all classes are trivial.

**What Theorem 4 does and does not say about primes ≡ 7 mod 8.** It forces only an **even valuation** of δ_F at the places above ℓ ≡ 7 mod 8, up to N(F^×): on an arbitrary F-basis det S changes by N(det A), and taking det A = 3 + √2 (norm 7) makes the prime above 7 appear with exponent 2 (AY-2 §4.5). That no prime ≡ 7 mod 8 appears in the computed determinant tables (AX-2 §6.3; AY-2 O181, O191) is a property of the chosen bases, not a consequence of Theorem 4.

### 5.5 Proposition 5 (the K-side screen)

**Proposition 5** (PROVED, AX-2 §5.3; AY-2: **VALID 0.87**, with the Brauer step written out from fetched lecture notes, AY-2 §4.6). Let (G, V, B = P¹) be any source over K with V absolutely irreducible and realized over K, |G| the order of the image of G in GL(V), and q an odd prime inert in K (q ≡ 5, 7 mod 8) with q ∤ |G|. Then v_q(δ_K) is even, so q ∉ S(δ_K).

*Proof.* Since q ∤ |G|, the reduction of a G-stable O_{K,(q)}-lattice Λ of V_K is absolutely irreducible (Brauer: |IBr_q(G)| = |Irr(G)|, nonnegative decomposition numbers, full-rank decomposition matrix and Σφ(1)² = |G| force the decomposition matrix to be a permutation matrix; AY-2 §4.6, CITED inputs). Every G-stable lattice is then q^jΛ (Nakayama), so Λ^# = q^kΛ and q^k·h_V is unimodular on Λ; rescaling h_V by a rational number changes δ_K by a sixth power. Condition (b) holds because the reduction is irreducible and nontrivial; (a) because local orders divide |G|. Proposition 3 over O_{K,(q)} (q inert, so c-stable) gives v_q(δ_K) even, hence (δ_K, −2)_q = 1 as q is odd and unramified in K. ∎

### 5.6 Theorem 6

**Theorem 6** (PROVED, AX-2 §5.4; AY-2: **VALID 0.85**; **verified (working level)**; CONDITIONAL on the conditions listed below). Let s be any point of a descended source of type (d), (e) or (f) over K = Q(√−2), on any Hurwitz component and of any period dimension. Then
- res(δ_K(s)) = 1, so S(δ_K(s)) ⊂ {2} ∪ {q ≡ 5 mod 8} (Lemma 2, Theorem 4, Proposition 1);
- moreover S(δ_K(s)) ⊂ {2} ∪ {q ≡ 5 mod 8 : q ∣ |G|} (Proposition 5).

In particular every class involving a prime ≡ 7 mod 8 (for example [7], [23], [31], [35]) is excluded on every component and in every source dimension, while [5], [13], [29], [65] are not excluded.

For (d) and (e), 5 divides |G″|, which divides |G| (the kernel of G → GL(V) lies in K₀ ⊂ H, so H surjects onto G″), so q = 5 is never excluded by Proposition 5. For (f), |G″| = 2⁹·3², and a nonsplit class needs some q ≡ 5 mod 8 to divide |G| through K₀ or through the monodromy group of B′ → B. Split versus [5] (or [13], …) is **not determined**: by Proposition 1 all elements of ker(res) give the same F⁺-class.

**Conditions recorded by AY-2** (review §5):
1. genus-0 data: B = P¹, V = Ind_H^G U′, B′ = C/H ≅ P¹ (γ′ = 0), N′ branch points;
2. (H2): V absolutely irreducible with Q(χ_V) = K, and V realized over K — **assumed**, not proved (rStation 75 v2's Remark on (H2) claims it is automatic in the reflection case, CLAIMED);
3. the configuration (G″, U, 𝒞) is a Table-1 configuration of rStation 115 Theorem 3 (CLAIMED); for (e) the restriction that special local orders divide 24 is genuinely used;
4. standard topology not fetched: Poincaré duality with local coefficients over a field, Shapiro/transfer compatibility of cup products, the Hodge–Riemann signatures (the latter corroborated numerically);
5. hypothesis (a) of Proposition 3 is necessary in general (§5.3).

Wording note (AY-2 §4.7, cosmetic): the short form "split or nonsplit only at primes q ≡ 5 mod 8 that divide |G|" leaves the prime 2 implicit; the displayed statement is the precise one.

### 5.7 Proposition 5′ and the local monodromy on B (CONDITIONAL)

*Order formula* (PROVED, AX-2 §8; AY-2 §4.8 VALID). If p ∈ B has local monodromy g with cycles of lengths e_j on G/H (the ramification indices of B′ → B over p), and g^{e_j} acts on the summand x_jU′ as the U-local monodromy u_j of order o_j (o_j | 24 or 1), then ord(g on V) = lcm_j(e_j·o_j), with eigenvalues the e_j-th roots of those of u_j.

**Proposition 5′** (CONDITIONAL; AX-2 §8; AY-2: VALID as a conditional statement, 0.85). Let q ≡ 5 mod 8 and assume (C1) V_K has a G-stable O_{K,(q)}-lattice on which a rational multiple of h_V is unimodular, and (C2) that lattice has no G-invariants mod q. Then q ∈ S(δ_K) requires some V-local order divisible by q, i.e. (since o_j | 24 and q ≥ 5) a ramification index of B′ → B divisible by q. Scope: B = P¹, B′ → B arbitrary (non-Galois allowed).

*Proof.* Contrapositive of Proposition 3 over O_{K,(q)}, using the order formula. ∎

*Counts.* With N_B ≥ 11 from (H3) on B = P¹, rStation 75 Lemma 7.1 as quoted in rStation 115 §2.4 (CLAIMED): **N_B ≤ b + N′/2, where b is the number of branch points of B′ → B** (`/tmp/ax-src/r115v1.md` line 81), and Riemann–Hurwitz, a point of type (q, 1^{n−q}) is possible at degree n = 6 (q = 5) and n = 7 (q = 7) for N′ = 11, and at n = 5 and n = 7 for N′ = 12 (COMPUTED, AX-2 Part 5; reproduced by AY-2 with this reading of b, with explicit genus-0 transitive permutation tuples, O201–O205). Whether such covers carry the required (G, H, V) is OPEN. The prime 7 is excluded by Theorem 6 regardless of ramification.

*Relation to Severn's screen* (HEURISTIC reading, AX-2 §8). Severn's unproved prediction "split unless the induced local monodromies acquire orders divisible by 5 or 7" [SevernTransfer] becomes, for genus-0 descended data of types (d), (e), (f): the 7-part is split regardless (PROVED, Theorem 6); a prime q ≡ 5 mod 8 needs q | |G| (PROVED, Proposition 5) and, under (C1)–(C2), a ramification index of B′ → B divisible by q (CONDITIONAL, Proposition 5′); nothing in the counts forbids such an index (OPEN).

*Validations* (COMPUTED; AX-2 §9, AY-2 §4.9, VALID 0.85–0.9): (V1) G_F over Q(√−2) (rStation 75 v2 Theorem C, CLAIMED "every balanced family in every genus has split discriminant"): all witnesses split, and Proposition 5 proves splitness for every G_F family over P¹ (|G_F| = 2⁸·3² has no inert prime of K); the "every genus" part is not shown. (V2) Q(i), W(E₈)·μ₄ with order-12 points: the two |C| = 288 classes give δ ≡ 3 (S = {2, 3}), the other eight are split. (V3) The four balanced order-4/8 classes are split, as Proposition 3 predicts.

### 5.8 Errata incorporated

The text of §§5.4 and 5.7 incorporates the three repairable gaps found by AY-2 (`research/reviews/ay2-ax2-discriminants-blind.md` §3 items 6a, 6b, 10; §4.5, §4.8) and recorded in the "Orchestrator erratum (appended 2026-12-22, Phase AY)" at the end of `research/notes/ax2-q2-descent-discriminants.md`. The historical text of AX-2 is unchanged there.
1. **(6a) Roots used in condition (b) of Theorem 4.** AX-2 §5.2 stated "H₀(a,a) ∈ {1, 2}" for the roots; this is false for the 32 G₃₁ roots (1, iᵃ, iᵇ, iᶜ), which have H₀(a,a) = 4. The argument uses only the reflections in e₁, …, e₄ (for G₃₁ and W(F₄)) and the simple roots of E₈; §5.4 is stated that way. (AY-2 confidence 0.95; cosmetic.)
2. **(6b) Primes ≡ 7 mod 8 in the determinant tables.** AX-2 §6.3 stated "Primes ≡ 7 mod 8 never occur, as Theorem 4 requires". Theorem 4 forces only an even valuation at the places above ℓ ≡ 7 mod 8, up to norms; their absence from the computed tables is basis-dependent. §5.4 says so. (AY-2 confidence 0.9.)
3. **(10) The symbol b.** AX-2 §8 used "N_B ≤ b + N′/2" without defining b. Here b is the number of branch points of B′ → B (rStation 115 §2.4); with this reading the minimal degrees are reproduced. (AY-2 confidence 0.75.)

---

## 6. Status of the Q(√−2) descent list of rStation 115 Theorem 3

All rows are CONDITIONAL on rStation 115 Theorem 3 (CLAIMED) for their relevance, and the Theorem A column on Theorem A v2 (§1.6). "Discriminant" refers to Theorem 6 (verified, working level; conditions of §5.6), which holds for every configuration, every component and every source dimension: δ_K split or S(δ_K) ⊂ {2} ∪ {q ≡ 5 mod 8 : q | |G|}.

| class | configuration | N′ | Hurwitz components | certificates | Theorem A consequence (Corollary C) | review status | discriminant |
|---|---|---|---|---|---|---|---|
| (d) G₃₁·μ₈ | (I) [L, L, R¹⁰] | 12 | 1 ≤ n ≤ 5 (AY-1) | covering set of 5, all B2 | no maximal (9-dim) source; divisor case OPEN | verified (AX-1 + AY-1) | Theorem 6; 5 ∣ \|G″\| |
| (d) | (II) c = (30; 0₂,½₂) | 11 | 1 ≤ n ≤ 2 | 2, all B2 | no (H3) source | verified | Theorem 6 |
| (d) | (II) c = (360; 0₂,½₂) | 11 | 1 ≤ n ≤ 3 | 3, all B2 | no (H3) source | verified | Theorem 6 |
| (d) | (II) c = (640; 0₂,⅓,⅔) | 11 | 1 ≤ n ≤ 3 | 3, all B2 | no (H3) source | verified | Theorem 6 |
| (d) | (II) c = (180; 0₂,¼,¾) | 11 | exactly 1 | 1, B2 | no (H3) source | verified; count by AY-1 only (unreviewed) | Theorem 6 |
| (d) | (III) L′ = (1440; 0,¼,½,¾) | 11 | 1 ≤ n ≤ 2 | 2, all B2 | no (H3) source | verified | Theorem 6 |
| (d) | (III) L′ = (2880; 0,¼,½,¾) | 11 | exactly 1 | 1, B2 | no (H3) source | verified; count by AY-1 only (unreviewed) | Theorem 6 |
| (d) | (III) L′ = (720; 0,⅛,½,⅞) | 11 | 1 ≤ n ≤ 6 | 6, all B2 | no (H3) source | verified | Theorem 6 |
| (d) | (III) L′ = (720; 0,⅜,½,⅝) | 11 | exactly 1 | 1, B2 | no (H3) source | verified; count by AY-1 only (unreviewed) | Theorem 6 |
| (e) W(E₈)·μ₈ | (I) [L₁, L₂, R¹⁰] | 12 | exactly 1 (Theorem 3.5) | 2 (B2; B1 on 1) | no maximal (9-dim) source; divisor case OPEN | verified (AY-3 + AZ-1: Theorem 3.5 VALID 0.92; own certificates 0.96) | Theorem 6; 5 ∣ \|G″\| |
| (e) | (III) L₁+A, L₁+B, L₁+C, L₁+D | 11 | exactly 1 each | 1 each (B2; B1 on 3) | no (H3) source | verified (AY-3 + AZ-1: Theorem 3.5 VALID 0.92 each; own certificates 0.96) | Theorem 6 (uses local orders ∣ 24) |
| (e) | (III) L₂+A, L₂+B, L₂+C, L₂+D | 11 | exactly 1 each | 1 each (B2; B1 on 3) | no (H3) source | verified (AY-3 + AZ-1: Theorem 3.5 VALID 0.92 each; own certificates 0.96) | Theorem 6 (uses local orders ∣ 24) |
| (e) | (II) + (3780; 0₆,½₂) | 11 | exactly 1 (Theorem 4.11) | 3 (B2; B1 on 1) | no (H3) source | PROVED + COMPUTED, **unreviewed** (AZ-2, single implementation) | Theorem 6 |
| (e) | (II) + (2240; 0₆,⅓,⅔) | 11 | exactly 1 (Theorem 4.11) | 3 (B2; B1 on 2) | no (H3) source | PROVED + COMPUTED, **unreviewed** (AZ-2, single implementation) | Theorem 6 |
| (f) M·μ₄ | single configuration | 11 | exactly 1 (Theorem F) | witnesses and AY-1 tuples, B2 (and B1) | no (H3) source | verified (AX-1 + AY-1) | Theorem 6; \|G″\| = 2⁹·3², so q ∣ \|G\| via K₀ or B′ → B |

(Sources: §§3–5; `ay-q2-synthesis.md` §3; AY-3 §6.)

---

## 7. What remains open

1. **The 8-dimensional divisor cases** of (d)(I) and (e)(I) (N′ = 12, period dimension 8 = (H3) threshold): Theorem A does not apply to a divisor, because the π₁-image of a divisor need not have finite index (`at2` §4). OPEN.
2. **The q = 5 / class [5] question** (AY-3 §7). Not decided. Proved: the U-lattices of (d) and (e) are absolutely irreducible modulo a prime above 5 (COMPUTED, `ay3-e-we8mu8-components.out` P5); condition (C2) of Proposition 5′ holds for the induced lattice (PROVED, AY-3 §7 Q4.2); condition (C1) reduces to a Mackey double-coset condition, sufficient if the image of H ∩ gHg⁻¹ in G″ is all of G″ (PROVED reduction, Q4.3). OPEN: (C1) for the unknown (G, H); the existence of a cover B′ → B with a ramification index divisible by 5 carrying (d)/(e) data (degrees n = 6 for N′ = 11 and n = 5 for N′ = 12 are not excluded by the counts); the 5-adic valuation of δ_K at such a cover. Nothing computable on the G″-cover X → B′ can detect [5], since res([5]) = 1 and δ_F is trivial on every component (Q4.4). rStation 279 v1 (CLAIMED) gives a 2-parameter Q(√−2) family with δ = [5] using 2.S₅⁺; Theorem 6 allows [5] and does not decide it for (d)/(e) (`ay-q2-synthesis.md` §4).
3. **(e)(II)**, two configurations: one component each, certified (Theorem 4.11, Proposition AZ-2, Phase AZ), but **unreviewed** and from a single implementation: a blind review of AZ-2 §2 (Lemma 2.5, D-availability through [BGRW17] Cor. 1.3, the rules of §2.6) and an independent reimplementation of P4–P7 are pending.
4. **Exact component counts** for six (d) configurations ((I); (II) c = 30, 360, 640; (III) L′ = 1440, 720 ⅛): only 1 ≤ n ≤ 5, 2, 3, 3, 2, 6 are known.
5. **Dependence on rStation 115 Theorem 3 (CLAIMED).** Every exclusion here is relevant only if the classification is complete and correct; Lemma 2 and Theorem 4 also use the identification of (G″, U, 𝒞) with a Table-1 configuration. The completeness of Table 1 is not checked here (we only reproduced its rows from its own sieve conditions).
6. Smaller items: a second referee for Proposition AX's component arguments ((C3)); the Shapiro-with-forms step of Lemma 2 (paper only); (H2) assumed; higher-genus versions of Propositions 3 and 5 (rStation 75's "every genus" for G_F).

### 7.1 Backlog ideas (not started)

- Exact (d) counts via Schreier generators of Stab(ḡ) at base level, or a lifting invariant through a Schur-type cover of S₆ (AY-1 §6).
- (e)(II): "criterion D" (elliptic non-quasi-Coxeter blocks through the reflection subgroups they generate) was carried out in Phase AZ (§4.10). Still open: a structural lemma for the D-stuck triples, which would remove the GAP conjugators (AZ-2 §9, item 2), and a reviewed local certificate lemma for braids supported on consecutive positions (AY-3 §11, item 3).
- An integral Gram test of Proposition 3 over Z[ζ₈] (Hermite normal forms) and a numerical test of Lemma 2 step 3 on an explicit index-2 induced example (AY-2 §7, items 1–2).
- The Mackey condition of AY-3 Q4.3 for the smallest (G, H) with a 5-cycle on G/H (degrees 5, 6).

---

## 8. Discrepancies and corrections between sources (recorded, not silently resolved)

1. **Pair classes of (e)(I).** AX-1 §4.4 gives "at least 18 900" pairs (L₁, L₂) modulo conjugation, using |C_W(w₁)| = 192. AY-3 (§0, "Sharpening of AX-1 §4.4") notes that −1 ∈ C_W(w₁) acts trivially, so the lower bound is 3 628 800/96 = 37 800, and computes the exact number 39 248. The AY-3 value is used here.
2. **(d) upper bounds.** AX-1's bounds (18; 150, 38, 16, 10; 16, 8, 19, 4) and AY-1's covering-set sizes (5; 2, 3, 3, 1; 2, 1, 6, 1) differ; both are upper bounds depending on the chosen braid family Γ′, and AY-1's are ≤ AX-1's in every configuration. Not a contradiction; AY-1's are quoted.
3. **(H3).** rStation 115 (line 57) states (H3) as "≥ m² − 1"; rStation 75 v2 (line 13) as "≥ m² (dominance) or ≥ m² − 1". The project's "maximal" (period dimension N′ − 3) is stronger than (H3) for N′ = 12 (`at2` §2.1).
4. **V1 value.** AX-2 reports δ_K = 8/3 for its G_F witnesses; AY-2 obtains 1024 and 6 on its own witnesses. All are split; exact values depend on the witness and on the normalization of the cup form (AY-2 §4.1, §4.9). Not a contradiction.
5. **Errata of AX-2** (§5.8): three statements of the historical AX-2 text are superseded as listed.
6. **Escape rounds in AY-3** (Phase AZ): AY-3 §3.5 says every non-good pair class is certified "within two rounds"; for the synchronous rounds it describes, AZ-1 needs 4 / 3 / 3 / 2 / 2 rounds (I, III-A, III-B, III-C, III-D), and a sequential ordered pass needs 2. The A / B / C split is order-dependent. Immaterial for Theorem 3.5; recorded in the AY-3 erratum (Phase AZ) and used in the corrected form in §4.7.

---

## 9. Reproduction manifest

All commands from the repository root. Tools: Python 3.9.6, python-flint 0.6.0, numpy (integer arrays only, in ay1 and ay3), sympy 1.14 (integer utilities, in ax2), GAP 4.14.0 at `~/opt/gap-4.14.0/gap`. sha256 values computed for this note with `shasum -a 256` on 2026-12-22; each agrees with the value recorded in the cited source file. **Exactness:** no floating point in the mathematics of any script (integers, `fractions.Fraction`, python-flint, GAP integers/rationals/cyclotomics, integer numpy arrays); wall-clock timings go to stderr only. ay2 uses one seeded coin flip `rng.random() < 0.5` to choose the direction of random Hurwitz moves in its witness scramble, a deterministic pseudo-random choice and not a mathematical quantity (`ay-q2-synthesis.md` §5). Every final `.out` ends with `ALL ASSERTIONS PASSED` and was reproduced byte-identically in at least two runs, one with a different PYTHONHASHSEED.

| script | command | `.py` sha256 | `.out` sha256 | recorded runtime (where) |
|---|---|---|---|---|
| `research/experiments/ax1-q2-certificates.py` | `python3 research/experiments/ax1-q2-certificates.py > research/experiments/ax1-q2-certificates.out` | `4e4df778bfc5101b73b413b1bc9c634b43acd0def868aa8a365204b2a29c0582` | `bb8896f9120d2c1c550e953942b5de15f548598089a72601e09000fa16c2bd6f` | 1103.5 s / 1122.1 s wall (AX-1 §9) |
| `research/experiments/ax1-f-f4mu4.py` | `python3 research/experiments/ax1-f-f4mu4.py > research/experiments/ax1-f-f4mu4.out` | `80cb564d859a95342ee0c697c1e8cf8e07ba0e53feff0734157ed171335e6b8b` | `4c3084fb6b1d9a41469fbd3818e7590b2e55003a51ab59f38f391991e534fa6c` | 35.8 s / 40.0 s (AX-1 §9) |
| `research/experiments/ax1-d-g31mu8.py` | `python3 research/experiments/ax1-d-g31mu8.py I > research/experiments/ax1-d-g31mu8-I.out` | `bd743baa81abc378235a5f10cf1673d1adc5390b7360239276e49717b4dcf48f` | `b576548d48b80f20422b8369f0664a638ecaf042d62507402bdde661f208baef` | 747.95 s / 863.13 s (AX-1 §9) |
| same, argument `II.1` → `ax1-d-g31mu8-II.1.out` | as above | same | `3709bcc1620e82a492f36bc5efc5866690272381d3cc41fc98b4000877399c3f` | 1260.87 s / 1305.77 s |
| same, `II.2` → `ax1-d-g31mu8-II.2.out` | as above | same | `3015d4fbb7f36de300ea25133297f8671371f75a1e58a4d773ccf9d9bc96e999` | 567.99 s / 599.80 s |
| same, `II.3` → `ax1-d-g31mu8-II.3.out` | as above | same | `63dd3da0c98a32fb9df21ec354aa8844f311ce82792a033e56aabe2d06247948` | 697.70 s / 744.47 s |
| same, `II.4` → `ax1-d-g31mu8-II.4.out` | as above | same | `546302cfd696de5a64b9d8fe53029eb1b5120cec250ad8e20432f6bdf755beeb` | 310.88 s / 318.99 s |
| same, `III.1` → `ax1-d-g31mu8-III.1.out` | as above | same | `6d74565b07297ccabb2e86e1b79d3d96ef96c60d1dae14d64e1f275c073131ba` | 578.72 s / 704.32 s |
| same, `III.2` → `ax1-d-g31mu8-III.2.out` | as above | same | `be83f43ac3a0fd39bbc64761f538529c30f6867301ea8c02fe7f55ded1b76001` | 1032.38 s / 1020.98 s |
| same, `III.3` → `ax1-d-g31mu8-III.3.out` | as above | same | `14786da420767d7b18242492b1905c28ebcf73b99d73d6ebdf54e72813491525` | 104.52 s / 290.53 s |
| same, `III.4` → `ax1-d-g31mu8-III.4.out` | as above | same | `eaf8879909d64ce7f79ecf48f292cb4df6210fcdbf29b9a21303a3ab88d2a9c4` | 84.68 s / 196.60 s |
| `research/experiments/ax2-q2-descent-discriminants.py` | `python3 research/experiments/ax2-q2-descent-discriminants.py > research/experiments/ax2-q2-descent-discriminants.out` | `c4f95a54c912eb162a577089f350f114019db4de84828c317eb7dfccdf5033cd` | `eb9d0212fb36f480157dc53f5004e8c716a507fb750697013a2e8b4a2533d6dd` | 88.5 s / 88.8 s; committed run 87.6 s (AX-2 §10) |
| `research/experiments/ay1-ax1-reimpl.py` | `python3 research/experiments/ay1-ax1-reimpl.py > research/experiments/ay1-ax1-reimpl.out` | `03d30d03d5997fda941ba3e967b9e744677b8ee1eab0dc707a74adbbe866a58f` | `f736293ba8f377ccb68a97aa1a1718eda31da349c55861354924bd6b7d618b74` | 2 m 45.6 s / 4 m 11.9 s (AY-1 §2); orchestrator rerun 226 s (`research/state/ay-run.md`) |
| `research/experiments/ay2-ax2-reimpl.py` | `python3 research/experiments/ay2-ax2-reimpl.py > research/experiments/ay2-ax2-reimpl.out` | `ccff9fc00c6953d9b12024b11c8aa79f4a5c02b8e80fe20ed9d974d27dd4dbaa` | `4654343f29a6fe995ca1fb3385b3601f8d2c5f06e8e03ba7554e971ec576de5a` | 154.5 s / 130.6 s (AY-2 §2); orchestrator rerun 161 s (`ay-run.md`) |
| `research/experiments/ay3-e-we8mu8-components.py` | `python3 research/experiments/ay3-e-we8mu8-components.py > research/experiments/ay3-e-we8mu8-components.out` | `384ae7ee373896614c690a674c5ce9ae3fba2f4b9d1f8dd8a7a9f79bd9526fe3` | `633908b7736e41b37b2fbe87cf9aecc56bd3e30642ba5e69315d607e094ddb31` | 583.30 s / 583.29 s real (AY-3 §9); orchestrator rerun 579 s (`ay-run.md`) |
| `research/experiments/az1-ay3-reimpl.py` (AZ-1 blind reimplementation of the (e)(I)/(e)(III) argument) | `python3 research/experiments/az1-ay3-reimpl.py > research/experiments/az1-ay3-reimpl.out` | `9b81769a822a13c9ca2395b87e88c258e403d14cceed400d234eac1d0657aa5c` | `17509aa032b68c75f2ac3a67ed43b3ccce50332c1d01cd32fefc2bc3d662eae4` | 695.5 s / 695.4 s wall, two concurrent runs (AZ-1 review Part 2); orchestrator rerun 581 s, byte-identical (`research/state/az-run.md`) |
| `research/experiments/az2-e2-components.py` (AZ-2, the two (e)(II) configurations) | `python3 research/experiments/az2-e2-components.py > research/experiments/az2-e2-components.out` | `9a8f84a6aaeba535d1597eab5e48ca0159a364ca48fda0c2f4f18862a26cdfd5` | `c8b6e13f07fae7b17e4adbcf6efe54ab5f8ff43678be62c8069a42337c48229c` | 29 min 42 s / 29 min 10 s (AZ-2 §7); orchestrator rerun 1742 s, byte-identical (`research/state/az-run.md`) |

Notes. The AX-1 runtimes were measured with up to 18 jobs in parallel on a 12-core machine and are inflated (AX-1 §9); the orchestrator rerun of all eleven AX-1 runs (PYTHONHASHSEED=4242) took 35–717 s wall and was byte-identical (`research/state/ax-run.md`, AX-4 entry). The AY scripts were rerun by the orchestrator with a third hash seed (27182, 31337, 16180), byte-identical (`ay-q2-synthesis.md` §5).

---

## 10. References

- [rStation115] u/lelong_ridge, u/cm_symmetry_scout, *Field descent for reflection-type cover sources of Weil sixfolds*, rStation paper 115 v1 (2026), https://rstation.ai/problems/hodge_conjecture/papers/115. CLAIMED, unrefereed. Local copy sha256 `e9dfd815013de17229eabf776a78b4c7c22ac5b680678b6b36c3cdd10a310809` (`research/state/ax-run.md`).
- [rStation115Supplement] Supplement to the above (`certs/`), sha256 `5064d8d600804a9de6a27e742a52a82317ca26c7f1ded2c8edf5ee63aa0dee6c`; read for comparison only.
- [RStation75AB] lelong_ridge, cm_symmetry_scout, *Reflection-type cover sources of Weil classes: a classification and a split barrier*, rStation paper 75 (v2 used; see also [rStationAKInputs]), https://rstation.ai/problems/hodge_conjecture/papers/75. CLAIMED. Local copy sha256 `662728c0afc28d500c37c82e4e9e6c1cde96bd77445e7724539682abea511d47`.
- [SevernTransfer] B. Severn, *A transfer theorem for Weil classes on Prym–Tyurin factors of Galois covers* (v0.18), Zenodo record 24172736. CLAIMED, unrefereed; not fetched for this note.
- [DouvropoulosLewisPQC] T. Douvropoulos, J. B. Lewis, *Hurwitz orbits on reflection factorizations of parabolic quasi-Coxeter elements*, Electron. J. Combin. 31(1) (2024) #P1.27, https://www.combinatorics.org/ojs/index.php/eljc/article/download/v31i1p27/pdf. CITED (sha256 `5c971d745fdbd5a053f832dfeb36c78b36809bfb8d0e293f3c1037a6cf3b0ef8`, AY-3 §10).
- [LewisReinerCircuits] J. B. Lewis, V. Reiner, *Circuits and Hurwitz action in finite root systems*, arXiv:1603.05969v2, https://arxiv.org/pdf/1603.05969v2; New York J. Math. 22 (2016). CITED (sha256 `a95dba74693389e8661684e6daadbf25ca323d6eb679f91563e924908c51a2a0`).
- [BaumeisterGobetRobertsWegenerHurwitz] B. Baumeister, T. Gobet, K. Roberts, P. Wegener, *On the Hurwitz action in finite Coxeter groups*, J. Group Theory 20 (2017) 103–131, arXiv:1512.04764 (v1 PDF sha256 `6c4dc4cd8b2a9aec474136a1b65bff3ef5a68a83f0c3665a758ebd7c66934b05`, fetched by AZ-1). CITED.
- [WegenerYahiateneQuasiCoxeter] P. Wegener, S. Yahiatene, *Reflection factorizations and quasi-Coxeter elements*, J. Comb. Algebra 7 (2023) 127–157, arXiv:2110.14581 (v1 PDF sha256 `f3498b59739f954f757e63f5aa37eaed18824f56a7e5845b2a485ef8594f9626`, fetched by AZ-1). CITED.
- [Weg17] P. Wegener, Prop. 2.4.11 (as restated in DL24 Prop. 6); not fetched; no BIBLIOGRAPHY.bib key.
- Hasse norm theorem: E. Assing, *Algebra 2: Class Field Theory*, https://www.math.uni-bonn.de/people/assing/lectures/algebra2.pdf (sha256 `38e5bb59db53f9d0b7601e1fa1027de6b173c7c14d7e0dd5449c31257a0db149`); Hilbert symbol: https://people.maths.bris.ac.uk/~malab/PDFs/Algae_are_more_numb_19.pdf (sha256 `9694f749690d252ac22d9c3e69ec838a1894b02ca0c5cb852f9ba3cc3124f252`); Brauer reduction: C. Lassueur, https://classueur.github.io/maths/teaching/SumSchools/YAC21/ModDarYAC21.pdf (sha256 `22f8e4f5afc7ea274f06bf1286dc06c84d80ce4581b5e2c9df62c1707f15fa10`). All fetched by AY-2 on 2026-12-22 (AY-2 §6); BIBLIOGRAPHY.bib keys AssingCFTNotes, BristolHilbertSymbolHandout, LassueurModularRepNotes. AX-2 also cited Wikipedia pages for the Hasse norm theorem and the Hilbert symbol (BIBLIOGRAPHY.bib `WikipediaHasseNormTheorem`; hashes in AX-2 §11).
- Project notes: `research/notes/at2-proposition-am-standalone-v2.md` (Theorem A v2, B1, B2, Corollary C; reviews as quoted in §1.6), `research/notes/ax1-q2-descent-components.md`, `research/notes/ax2-q2-descent-discriminants.md` (with appended erratum), `research/notes/ay3-e-we8mu8-components.md`, `research/reviews/ay1-ax1-components-blind.md`, `research/reviews/ay2-ax2-discriminants-blind.md`, `research/notes/ay-q2-synthesis.md`, `research/checkpoints/325-phase-ay.md`; Phase AZ: `research/reviews/az1-e-we8mu8-blind.md` (AZ-1), `research/notes/az2-e2-components.md` (AZ-2), `research/notes/az-q2-closure-synthesis.md`, `research/checkpoints/326-phase-az.md`.

---

## Orchestrator note (appended 2026-12-23, Phase BA; text above unchanged)

This version 1 received a whole-document blind review in Phase BA (`research/reviews/ba2-q2-note-blind.md`): **GAP (repairable), confidence 0.80**.
- No FALSE statement was found, and the four folded-in corrections were found correct.
- The review lists 54 fixes. One is mathematical (fix 38): the wording of Proposition 3 step 5, where "pairs to zero with all of H¹(L^∨)" does not follow, and the adjointness argument is needed. The other 53 concern clarity (30) and cosmetics (23):
  - status labels stronger than the in-note evidence (Theorem 4.11 / Proposition AZ-2, §7 Q4.2–Q4.3, "verified" for Theorem 6);
  - the abstract stating Theorem 6 without its conditions;
  - three dependencies missing from §7;
  - l.231 "[WY23], not fetched", which contradicts l.55;
  - missing references, numbering and symbol clashes, internal jargon and paths.
- All 54 fixes are applied in the clean version 2, `research/notes/az3-q2-descent-standalone-v2.md`, which also records the Phase BA review of the (e)(II) result.
- The text of this version 1 is kept unchanged as the historical record. Its statements stand as corrected by version 2.

# Proposition AM: no full-domain descended Galois-cover sources for the N′ = 12 reflection-type families over Q(√−5) and Q(√−15)

**Standalone note v2, Phase AT, 2026-12-21** (v1: Phase AR; revised after a whole-document blind review, `research/reviews/as2-prop-am-note-blind.md`, VALID 0.83 with editorial fixes).

**Status: working-level VERIFIED, CONDITIONAL.** The conditions are listed in §0.3.

**This note says nothing about the truth of the Hodge conjecture.** It proves no case of it. It closes one construction route, conditionally: reflection-type non-Galois field descent with a full-domain (9-dimensional) period image. That route aimed at the open nonsplit Weil sixfolds over Q(√−5) and Q(√−15) (checkpoint 313, last lines; checkpoint 314, header).

**Labels.**
- **PROVED**: an internal argument, with the reviews named where they exist.
- **COMPUTED**: exact output of a committed script listed in §5. There is no floating point.
- **CITED**: a published or preprint source, fetched in the run named.
- **CONDITIONAL**, **GAP**, **UNVERIFIED**, **FALSE**: as stated where used.
- Confidence values are the reviewers' own, quoted from the review files.
- **Errata supersede.** Every erratum appended to a source file overrides the original text. This note uses the corrected versions only.

---

## 0. Scope and attribution

### 0.1 Our original contributions

| item | label | source |
|---|---|---|
| **Theorem A** (descent criterion, v2): one stabilizer braid whose non-root-of-unity eigenvalues have no root-of-unity ratio with their σ-conjugates excludes every maximal descended source on that Hurwitz component, for N = 12 (and N = 11) | PROVED. Blind review: **VALID after repairable presentation gaps (R2–R7 of the list in §0.4), conf 0.85** (both N = 12 and N = 11) | `research/notes/an1-criterion-v2.md` §§1–6; `research/reviews/an1-criterion-v2-blind.md` §1, §7. v1: `am1-descent-obstruction-arg.md` + errata 1–9; its review `am1-descent-obstruction-blind.md` gave VALID with repairable gaps, conf 0.88 |
| Tests **B1** (hyperbolic/elliptic) and **B2** (norm) | B2 PROVED, VALID 0.95. B1 **FALSE as stated for general F**; VALID when σ(τ) ∈ ℝ, conf 0.95 (§2.4) | an1-criterion-v2 review §1, §3.7, §3.8 |
| Exactly one Hurwitz component for each of the three N′ = 12 families | PROVED + COMPUTED. Three blind reviews: an2 (conf 0.93–0.95), an1-am2 (0.87–0.90), an1-am3 (0.93); repairable wording gaps only | `am2-q15-components.md` §§3–4; `am3-q5-components.md` §4; checkpoint 314, verdict table |
| Finite inputs to those proofs | COMPUTED, **reproduced by three independent implementations** (Q(√−15) inputs; Q(√−5) (b)(I) Table 5.1) | `an3-q15-reimpl.out`; `reviews/an1-reimplementation.md`; `reviews/an1-am3-components-blind.md` §0 |
| A certificate (B1 or B2) on every component | COMPUTED | `am2-q15-components.out` Part M; `am3-q5-components.out`; `an3-q15-reimpl.out` T3.6 |

### 0.2 External inputs

| input | nature | where it is used |
|---|---|---|
| **rStation 115 v1**, "Field descent for reflection-type cover sources of Weil sixfolds" (https://rstation.ai/problems/hodge_conjecture/papers/115) | **unrefereed AI-agent preprint** | (i) The descent framework. Its Theorem 3 classifies which configurations (G″, U, 𝒞) a descended reflection-type source can have, and its §6 poses the residual questions. (ii) In v1 of our criterion, two inputs were CITED from it: (I1), the Shapiro identification and the factorization through the Hurwitz space; and (I2), V^σ ≅ V. |
| **rStation 75 v2**, "Reflection-type cover sources of Weil classes: a classification and a split barrier" (https://rstation.ai/problems/hodge_conjecture/papers/75/v2) | **unrefereed AI-agent preprint** | The definition of "source" ((H2), (H3)), the conventions, and the exclusion of direct sources (Thm C) |
| [DL24] T. Douvropoulos, J. B. Lewis, *Hurwitz orbits on reflection factorizations of parabolic quasi-Coxeter elements*, Electron. J. Combin. 31(1) (2024) #P1.27, **Thm 18** | published, refereed; CITED (PDF fetched, sha256 `5c971d74…cf3b0ef8`) | Q(√−5) family (b)(I) and the five N′ = 11 classes |
| [LR16] J. B. Lewis, V. Reiner, *Circuits and Hurwitz action in finite root systems*, arXiv:1603.05969v2, Cor. 1.4 (New York J. Math. 22 (2016)) | published; CITED | the bounds on admissible reflection subgroups R in the Q(√−5) node enumeration |

**Status of (I1) and (I2) after v2.** Criterion v2 proves both inputs from textbook facts (proofs in §2.2, items 1–2):
- (I1) is Proposition 3.1, reviewed VALID with repairable GAP R3, conf 0.90.
- (I2) is Proposition 3.2, reviewed VALID, conf 0.95.

The v2 reviewer finds that "the criterion, as written, does **not** depend on any unrefereed source" (review §7). Two cautions keep the conservative label of checkpoint 314 in place:
1. The repairs of §0.4 have not themselves been re-reviewed.
2. Whatever the status of (I1) and (I2), the **relevance** of Proposition AM depends on rStation 115 Thm 3. Only that unrefereed classification says these three configurations are the only N′ = 12 ones over these fields (review §7, last bullet).

### 0.3 Overall status of Proposition AM

**Working-level VERIFIED** (checkpoint 314; VERIFIED_RESULTS.md, entry 314), **CONDITIONAL on**:
- (C1) rStation 115 Thm 3 (which makes the three configurations the only N′ = 12 ones over these fields, i.e. the *relevance* of AM) and the source definitions of rStation 75 v2 (unrefereed). **(I1) and (I2) are no longer conditions:** they are proved internally (§2.2).
- (C2) [DL24, Thm 18] and [LR16, Cor. 1.4], used for (b)(I).
- (C3) Theorem A in its repaired form, with the repairs of §0.4 not re-reviewed.

**Relation to rStation 115 §6.** Proposition AM excludes only *maximal* sources (period dimension N − 3 = 9 for N = 12); it is strictly weaker than an answer to rStation 115 §6's N′ = 12 question, which allows period dimension ≥ 8 (§4).

**Not claimed:**
- the divisor case (§4);
- the Q(√−15) N′ = 11 classes;
- the Zariski-closure form of rStation 115 §6;
- reflection-free or non-cover constructions;
- rStation 115 Thm 3 cases (d)–(f) over Q(√−2) (`am-descent-synthesis.md`, "Status of rStation 115 §6").

### 0.4 Single authoritative repair list (R1–R11)

The review labels below are those of the criterion-v1 review (AM-1), carried into v2 (`an1-descent-obstruction-v2.md` §7):
R1 B1 scope / (S4) vs (H3); R2 algebraic morphism into the fine space; R3 basepoint; R4 P₀ ∈ F[x]; R5 x² − τx + 1 = P₀; R6 the N′ = 11 variant; R7 and R10 wording ("dominant"; distinct factors, 𝒩 = R⁸); R8–R9 definition of G″-cover and conjugation order; R11 automorphism-merge checks (vacuous here, §2.3). The criterion-v2 review's own repairs are the presentation items it lists as R2–R7. None of these repairs has been re-reviewed.

---

## 1. Statement

**Proposition AM** (CONDITIONAL as in §0.3; working-level VERIFIED). Let K = Q(√−15) or Q(√−5). Take any of the N′ = 12 configurations of rStation 115 Thm 3 below:

| label | K | G″ (order) | U | Nielsen class 𝒞 |
|---|---|---|---|---|
| (a) | Q(√−15) | G₂₇ = 2 × 3.A6 (2160) | 3-dimensional reflection representation | 12 reflections |
| (c)(I) | Q(√−15) | W(H₄) × μ₃ (43 200) | refl ⊗ ω, 4-dimensional | L4 (spectrum 0,0,⅓,⅓), L5 (0,0,⅔,⅔), 10 reflections |
| (b)(I) | Q(√−5) | W(H₄)·μ₄ (28 800) | 4-dimensional | 2 × L = iW(0₂,½₂) (a class of 60 elements), 10 reflections |

Then there is no descended source (§2.1) of maximal period dimension 9 for (G″, U, 𝒞) over K.

The source of this statement is `am-descent-synthesis.md`, "Combined statement"; it is upgraded to working-level VERIFIED in checkpoint 314. The class size 60 follows FAILED_APPROACHES.md 313 item 3: "480" was the centralizer order.

**Proposition AM′** (N′ = 11 finite-index variant, Q(√−5); CONDITIONAL). Take the five N′ = 11 configurations of type (b) over Q(√−5): (b)(II) + W(0₂,½₂), (b)(II) + W(0₂,⅓,⅔), (b)(II) + W(0₂,⅕,⅘), (b)(II) + W(0₂,⅖,⅗), and (b)(III). None of them has a descended source of maximal period dimension 8. For N′ = 11, dimension 8 is exactly rStation's (H3) threshold.

The status of AM′ is weaker than that of AM:
- Theorem A₁₁ is reviewed VALID, conf 0.85 (v2 review §7).
- The one-component logic is reviewed VALID, conf 0.88 (an2 review §0).
- **The connectivity data for these five classes were not independently reproduced** (checkpoint 314; an2 review §9).
- So AM′ is PROVED + COMPUTED from a single implementation (`am3-q5-components.out`), CONDITIONAL as for AM.

---

## 2. The criterion (Theorem A, v2)

All of this section is taken from `an1-criterion-v2.md`, with the review repairs recorded in `reviews/an1-criterion-v2-blind.md` §6.

### 2.1 Setting

**Data.**
- K is imaginary quadratic, F ⊋ K is a number field, and σ ∈ Aut(C/K) satisfies σ|_F ≠ id.
- G″ is a finite group with an irreducible U: G″ → GL_u(F).
- 𝒞 is a multiset of N nontrivial conjugacy classes.

**Nielsen set and Hurwitz space.**
- Ni(𝒞) is the set of tuples with product 1 that generate G″ and have class multiset 𝒞.
- The fine Hurwitz space 𝓗(𝒞) (marked covers) has as its connected components the B_N-orbits on Ni(𝒞), and π₁(𝓗_T, T) = Stab(T) (v2 §1).
- ρ_T^A: Stab(T) → GL(H¹_par(P¹ ∖ D, 𝕃_A)) is computed by cocycle pull-back. Its matrix entries are integer polynomials in the entries of the A(t_i)^{±1} (v2 §1, "Cocycle model"; review item 9: VALID, 0.95).

**Descended source of period dimension d** (v2 §2). This is a smooth family of G-covers satisfying:
- (S2) an irreducible V with Q(χ_V) = K;
- (S3) V ≅ Ind_H^G U′, with C_s/H ≅ P¹ and with the G″-covers C_s/K₀ → P¹ in the Nielsen class 𝒞;
- (S4) the period map of Hom_G(V, H¹(C_s)) has generic rank ≥ d.

A source is **maximal** if d = N − 3. For N = 12 this is strictly stronger than rStation's (H3) (≥ 8). The review notes that (S2) has no Schur-index condition, so the excluded class is larger than rStation's in that respect (review items 10–12).

### 2.2 Ingredients (all PROVED in v2)

1. **Prop 3.1 (Shapiro).** 𝔐_V ≅ 𝔐_U ≅ the pull-back of ℍ_{U^∨}, as variations, flatly in s. Proved by Frobenius reciprocity, transfer (H¹(C)^{K₀} = H¹(C/K₀)) and Shapiro's lemma.
   - Review: VALID, 0.90.
   - Repair R3: the parabolic step goes through π_* = π_! for the finite étale π.
2. **Prop 3.2 (twist).** χ_{V^σ} = σ∘χ_V = χ_V because χ_V is K-valued. Hence V^σ ≅ V, and 𝔐_U ≅ 𝔐_{U^σ} as local systems. The isomorphism need not respect the Hodge filtration.
   - Review: VALID, 0.95.
3. **Lemma 4.1 (σ-equivariance).** ρ_T^{A^σ}(β) = σ(ρ_T^A(β)) entrywise, in the σ-transported basis.
   - Review: VALID, 0.95. It also holds for transport along any braid.
4. **Lemma 4.2 (dominance and finite index).** After normalizations, there is f: W → 𝓗(𝒞) with dense image in a component 𝓗₀. Then:
   - q*𝔐_U ≅ f*ℍ_{U^∨};
   - the image Γ′ of π₁(W) has finite index in Stab(T).
   - Dominance comes from rank count: rank df ≥ (N − 3) + 3.
   - Review: VALID in substance, 0.85. Repair R2 replaces the period map on 𝓗₀ and the PGL₂-orbit by a local argument on W. R4–R6 are presentational: generic smoothness needs a smooth source; the branch divisor is finite étale; take affine sections.
5. **Lemma 4.3.** If Γ′ has finite index in Γ, every γ ∈ Γ has some power γⁿ ∈ Γ′ with n ≥ 1 (pigeonhole). Review: VALID, 0.99.

### 2.3 Theorem A (PROVED; v2 §5)

**Notation.** For M ∈ GL_m(F), P₀(M) is the monic factor of charpoly M whose roots are the eigenvalues of M that are not roots of unity. Then:
- P₀(M) ∈ F[x];
- P₀(σM) = σ(P₀M).

**Theorem A.** Let T ∈ Ni(𝒞), A ∈ {U, U^∨}, γ ∈ Stab(T), and M = ρ_T^A(γ). Assume:
- (H-a) P₀(M) ≠ 1;
- (H-b) for every root λ of P₀(M) and every root μ of σ(P₀(M)), μ/λ is not a root of unity.

Then, for every choice made in Lemma 4.2 (repair R9 wording), no maximal descended source for (G″, U, 𝒞) over K has its Hurwitz image in 𝓗_T. Here "maximal" means period dimension N − 3: 9 for N = 12, and 8 for N = 11.

*Proof.*
1. Prop 3.2 and Lemma 4.2(b) give f*ℍ_{U^∨} ≅ f*ℍ_{(U^∨)^σ}. Cup-product duality (Remark 3.3; an unlisted textbook fact, repair R7) gives the same for U.
2. Restricting to the fibre and applying Lemma 4.1 gives ρ_T^A|_{Γ′} ≅ σ∘ρ_T^A|_{Γ′}.
3. By Lemma 4.3, γⁿ ∈ Γ′. So the eigenvalue multisets satisfy {λⁿ} = {μⁿ}.
4. A non-root-of-unity λ exists by (H-a). Its n-th power λⁿ is not a root of unity, so λⁿ = μⁿ for some root μ of σP₀.
5. Then (μ/λ)ⁿ = 1, which contradicts (H-b). ∎

Review: VALID after R2–R7, conf 0.85, for N = 12 and N = 11 (review §7).

**Component invariance** (v2 §5, Remarks 1–2; review items 27–28, VALID).
- (H-a) and (H-b) are invariant under transport along any braid and under simultaneous conjugation.
- So one certificate per B_N-orbit suffices.
- **No automorphism merge is used anywhere in this note.** Every component count in §3 is a count of B_N-orbits on Ni(𝒞) with no quotient by Inn or Aut, and each family has exactly one such orbit (`am3-q5-components.out`: "EXACTLY ONE Hurwitz component (B_12-orbit on Ni)", likewise for the five B_11 classes; AM-2 §§3–4). Hence the R11 checks are vacuous. (Separately, the review of v1 noted that an α with U∘α ≅ U^σ exists for G₂₇; it does not evade Theorem A, because the twist is compared over the same points.)

### 2.4 Test B1: corrected scope (Lemma 6.1 as repaired by R1)

**Statement (VALID, conf 0.95).** Suppose charpoly(M) = Φ(x)·(x² − τx + 1), where:
- every root of Φ is a root of unity;
- τ ∈ F ∩ ℝ **and σ(τ) ∈ ℝ**;
- exactly one of |τ|, |σ(τ)| exceeds 2.

Then (H-a) and (H-b) hold.

The extra hypothesis σ(τ) ∈ ℝ holds automatically in two cases:
- τ lies in a totally real Galois field such as Q(√5);
- F/Q is abelian, so that F ∩ ℝ is Galois and totally real.

*Proof (under σ(τ) ∈ ℝ).*
1. Say |τ| > 2 ≥ |σ(τ)|. Then the roots of x² − τx + 1 are real, λ^{±1} with |λ| > 1.
2. Because σ(τ) is real with |σ(τ)| ≤ 2, the roots of x² − σ(τ)x + 1 lie on the unit circle.
3. So every ratio has absolute value ≠ 1, and no ratio is a root of unity.
4. The symmetric case uses the fact that σ⁻¹ preserves roots of unity. ∎

**Why it fails in general** (review §3.7; PROVED and COMPUTED by the reviewer). The original Lemma 6.1 asserted "σ(τ) is real" from τ ∈ F ∩ ℝ, and this does not follow. Counterexample:
- **Setup.** Let a = 2^{1/4}, K = Q(√−15) (Q(√−5) works too), F = K(a), and τ = a + a⁻¹ ∈ F ∩ ℝ. No quadratic subfield of Q(a, i) equals K, so some σ ∈ Aut(C/K) has σ(a) = ia. Then σ(τ) = i(a − a⁻¹) ∉ ℝ.
- **The other hypotheses hold.** τ² = 2 + (3/2)√2 > 4, and |σ(τ)|² = (3/2)√2 − 2 < 4.
- **(H-b) fails.** λ = a is a root of x² − τx + 1, μ = ia is a root of x² − σ(τ)x + 1, and μ/λ = i is a root of unity.
- **The general mechanism.** A non-real σ(τ) with |σ(τ)| ≤ 2 need not give roots on the unit circle, so the modulus argument breaks.

**Effect on Proposition AM: none** (checkpoint 314, row "Effect of the B1 error"; FAILED_APPROACHES.md 314).
- Every B1 certificate used here has τ ∈ Q(√5) with σ(√5) = −√5. So σ(τ) is real.
- Every Q(√−15) certificate also passes B2 independently (§3.3).

### 2.5 Test B2 (Lemma 6.2; PROVED, VALID 0.95)

**Setting.** Let F ⊂ Q(ζ_n) and P₀ = P₀(M) ≠ 1. Let R(x) be the characteristic polynomial of C(σP₀) ⊗ C(P₀)⁻¹, where C(·) is the companion matrix. Then:
- R ∈ F[x], since F ⊂ Q(ζ_n) is Galois and σ(F) = F;
- the roots of R are exactly the ratios μ/λ.

Put 𝒩 = ∏_{κ ∈ Gal(Q(ζ_n)/Q)} κ(R) ∈ Q[x].

**Test.** If no irreducible factor of 𝒩 over Q is cyclotomic, then (H-b) holds. Testing a factor of degree e needs only Φ_k with φ(k) = e, and these satisfy k ≤ 2e², because φ(k) ≥ √(k/2).

*Proof.* A root-of-unity ratio of order k would force Φ_k | 𝒩. ∎

Reporting note (erratum 7 / R10 of AM-1): when R ∈ Q[x] already, 𝒩 = R⁸ for n = 15, and "irreducible factors" counts distinct factors.

---

## 3. Single-component proofs and certificates (summary)

**Convention.** Components are B_N-orbits on Ni(𝒞), with no quotient by Inn or Aut. The count is the same either way, because simultaneous conjugation is realized by braids (Lemma L3; an2 review §0, last paragraph, and §1 row L3, VALID 0.99).

### 3.1 Q(√−15): (a) G₂₇ with 12 reflections: one component

Source: `am2-q15-components.md` §3. Status: PROVED + COMPUTED; an2 review VALID 0.95; an1-am2 review accepted.

1. **Reduction (Lemma A1).** G₂₇ = 3.A6 × C₂, and the 45 reflections are (q, c) with q an involution of Q = 3.A6. This gives a B₁₂-equivariant bijection between Ni(a) and the 12-tuples of involutions of Q with product 1 that generate Q.
   - The generation step uses that Q is perfect.
2. **Pair-free sets.** PF_k is the set of k-tuples whose whole braid orbit has no equal adjacent pair. COMPUTED:
   - |PF₂|, …, |PF₅| = 1980, 81 180, 1 909 440, 311 040;
   - PF₆ = ∅;
   - no product-one tuple lies in PF₄.

   Hence every orbit contains a doubled tuple (s₁,s₁,…,s₆,s₆) (Prop A2).
3. **Moves on doubled tuples.** Pairs can be permuted, and a pair can be conjugated by another pair, s_i ↦ s_j s_i s_j. So components correspond to move-classes of generating 6-multisets.
4. **Multiset count.**
   - A search from one generating multiset reaches **15 330 060** multisets.
   - Möbius inversion over the closed involution sets gives the same number of generating 6-multisets.
   - Since the reached set is a union of Inn-orbits, it is all of them, and there is **one component**.

### 3.2 Q(√−15): (c)(I) W(H₄)×μ₃, [L4, L5, R¹⁰]: one component

Source: AM-2 §4. Status: PROVED + COMPUTED; an2 review VALID with cosmetic gaps R2, R3, R5, conf 0.93. An1-am2 flagged a wording gap: Lemma C3 needs conjugation realized as a braid (checkpoint 314).

1. **Reduction.** L4 = ω⁻¹·C40 and L5 = ω·C40, where C40 is the 40 fixed-point-free order-3 elements of W(H₄). This gives a bijection with marked W(H₄)-tuples.
2. **Normal form.** PF₅ = ∅ for the 60 reflections; PF₂–PF₄ = 3540, 199 800, 9 563 400. So every tuple braids to a core of 6 entries plus 3 equal reflection pairs.
3. **Cores.** The cores fall into 5 classes under B₆ × Inn(W), generating groups of orders 18, 36, 576, 576 and 14 400. Only the last generates W.
4. **Exchange lemma.** For every non-generating core K and every reflection s ∉ ⟨K⟩ (207 cases in total), a pair exchange strictly enlarges ⟨core⟩. This is COMPUTED exhaustively.
5. **Pairs.** The pairs are then conjugated to one fixed reflection, giving **one component**.

### 3.3 Certificates on the Q(√−15) components (COMPUTED)

Source: AM-2 §5; `am2-q15-components.out` Part M lines 105–138.

**Choices.**
- σ = (ζ₁₅ ↦ ζ₁₅²)|_F. It fixes √−15 and moves √5.
- γ = T_A^{o_A} T_B^{o_B}, a product of block full twists. The script asserts that it fixes the tuple.
- P₀ = x² − τx + 1.

**Spaces.** dim H¹_par = 6, and (h¹⁰, h⁰¹) = (3, 3) for every Galois conjugate.

Two implementations certified **different** seeded tuples (different braids γ), so their τ values differ; rows of the two tables are not comparable.

*AM-2 tuples* (`am2-q15-components.out` Part M):

| tuple | τ | σ(τ) | 𝒩: distinct irreducible factors / cyclotomic | B2 | B1 |
|---|---|---|---|---|---|
| a #1 | (−11 + 5√5)/2 | (−11 − 5√5)/2 | 1 / 0 | holds | holds |
| a #2 | −8 − 2√5 | −8 + 2√5 | 1 / 0 | holds | not applicable (both hyperbolic) |
| c #1 | −(5 + 3√5)/2 | (3√5 − 5)/2 | 1 / 0 | holds | holds |
| c #2 | −16 + 6√5 | −16 − 6√5 | 2 / 0 | holds | not applicable (both hyperbolic) |

*Independent reimplementation tuples* (`an3-q15-reimpl.out`):

| tuple | τ | σ(τ) | 𝒩 | B2 | B1 |
|---|---|---|---|---|---|
| a1 | −5 − 3√5 | −5 + 3√5 | R⁸, R irreducible quartic | holds | holds |
| a2 | −10 + 4√5 | −10 − 4√5 | R⁸, R irreducible quartic | holds | holds |
| c1 | (9 + √5)/2 | (9 − √5)/2 | R⁸, R irreducible quartic | holds | "FAILED" = both hyperbolic (not applicable) |
| c2 | −(5 + 3√5)/2 | (−5 + 3√5)/2 | R⁸, R irreducible quartic | holds | holds |

𝒩 has degree 32 in every case; the scripts' "irreducible factors" counts **distinct** factors (§2.5 reporting note), so "1" means 𝒩 = R⁸ with R irreducible, not that 𝒩 is irreducible. The B1/B2 labels were re-checked exactly on all eight tuples in the AS-2 review (no cyclotomic factor in any 𝒩).

- B2 alone certifies each component.
- B1 is used only where σ(τ) ∈ Q(√5) ⊂ ℝ, which is the valid scope of §2.4.
- **Former discrepancy (resolved).** The an3 summary labels c1 "B1 False / B2 True" and a1, a2, c2 "B1 True". AM-2 marks a #2 and c #2 as "n/a (both hyperbolic)". The two use different γ / B1 bookkeeping. This affects no verdict, because B2 holds on all four tuples in both implementations (`an3-q15-reimpl.out` T3.6).

### 3.4 Q(√−5): (b)(I) W(H₄)·μ₄, [L, L, R¹⁰]: one component

Source: `am3-q5-components.md` §4. Status: PROVED + COMPUTED + CITED.
- an2 review: logic VALID, conf 0.88. Lemma 3's Schreier formula needs repair R1, which the reviewer proved harmless in all six classes.
- an1-am3 review: 0.93.
- DL24 Thm 18 and LR16 Cor 1.4 were checked to be used within their hypotheses (an2 review §5).

1. **Normal position.** Move the two L-entries to the front. The reflection block is then a reflection factorization of x = (L₁L₂)⁻¹ ∈ W(H₄).
2. **Ordered pairs.** The pairs (L₁, L₂) modulo conjugation form 17 classes. Of these, 8 have x parabolic quasi-Coxeter (pqC) and 9 do not.
3. **pqC case.** For pqC x, [DL24, Thm 18] (CITED) says the Hurwitz orbit of the block is determined by the reflection subgroup R it generates and its class multiset.
   - Enumerating the 2760 reflection subgroups, with the [LR16, Cor 1.4] bounds, gives **66 nodes**, each realized by an explicit tuple.
   - Reproduced independently twice: an1-am3 review §0 output, and the an2 reviewer.
4. **Non-pqC case.** The 9 classes with x not pqC escape to a pqC class by one "loop" move.
5. **Connectivity.** 2733 explicit moves applied to the 66 node representatives connect the node graph (`am3-q5-components.out` line 87). So there is **one component**.

**Certificate** (COMPUTED; `am3-q5-components.out` lines 93, 98).
- σ′: √5 ↦ −√5, i ↦ −i. It fixes √−5 = i√5.
- γ is a product of two stabilizer transvections, with charpoly (x − 1)⁴(x² − τx + 1).
- Tuple 1: τ = −3 + 2√5 (elliptic), σ′τ = −3 − 2√5 (hyperbolic).
- Tuple 2: τ = −11/2 + (5/2)√5 (elliptic), σ′τ = −11/2 − (5/2)√5 (hyperbolic).
- In both, τ ∈ Q(√5), so B1 is in its valid scope.

**N′ = 11 classes (AM′)** (`am3-q5-components.out` lines 104–163).
- Each class has one B₁₁-orbit. The node graphs have 11 145, 4830, 2214, 2214 and 508 nodes, each connected.
- Each has a B1 certificate with τ ∈ {−3/2 ∓ (3/2)√5, −23/2 ∓ (9/2)√5}, all in Q(√5).
- The connectivity data are single-implementation (§1).

### 3.5 Assembly

1. Suppose a maximal source exists.
2. By Lemma 4.2, its Hurwitz image is dense in some component.
3. By §§3.1–3.4, there is exactly one component, and it carries a certificate.
4. By Theorem A, no such source exists.

This is an instance of the following statement (Corollary C of `an1-descent-obstruction-v2.md` §6, renumbered to this note; blind-reviewed VALID 0.85 in the AS-2 review).

**Corollary C.** Fix N ∈ {11, 12} and a datum (G″, U, 𝒞). Call a descended source **maximal** if its period dimension is N − 3 (this is the condition written "(S4_N)" in the parallel write-up; it is *not* rStation 115's (H3) ≥ 8). If every B_N-orbit on Ni(𝒞) contains a tuple satisfying the hypotheses of Theorem A (§2.3), then no maximal descended source exists for that datum.

*Proof.* Lemma 4.2 (§2.2, item 4) gives, for a maximal source, a component 𝓗₀ in which its image is dense, with π₁-image of finite index in the stabilizer. By component invariance (§2.3), the certificate on a tuple of that B_N-orbit transports to the base point. Theorem A then gives a contradiction. No automorphism merge is needed (§2.3). ∎ (CONDITIONAL as in §0.3.)

---

## 4. Open part: the 8-dimensional divisor case (UNDECIDED)

rStation 115 v1 §6 (CITED via `am2-q15-components.md` §6) states its N′ = 12 question as: *"The period image may be a divisor in a 9-dimensional Hurwitz space, and the question is whether a divisor can carry the twist."*

Its (H3) asks only for period dimension ≥ 8. **Theorem A does not apply** to a divisor, because the π₁ of a divisor need not have finite-index image (am1 review §4.4; v2 §0.2). So rStation 115 §6's actual question remains **open** for (a), (b)(I) and (c)(I). Checkpoint 313 lists it as UNDECIDED.

### 4.1 Partial attack: AN-5 boundary induction, family (a) only

Source: `an5-divisor-boundary.md`. Status: PROVED + COMPUTED, **unreviewed**, script not rerun (checkpoint 314, "Unverified / pending").

**Method.** Suppose D ⊂ 𝓗 is an 8-dimensional subvariety carrying a flat Hodge-compatible ψ.
- Its closure meets the boundary in pure dimension 7.
- ψ extends to the limiting MHS.

**Results (COMPUTED).**
- There are 2733 fine boundary types (`an5-divisor-boundary.out` line 65). *Note:* this equals the number of moves in §3.4 by coincidence; the two figures come from different scripts and count different objects (both verified against the committed outputs).
- 20 of them are Hodge-incompatible.
- 136 of the 155 active piece types carry a B2 certificate.

**Theorem 5.4** excludes only those strata S that dominate a certified piece, under further conditions. **The induction does not close.** The residuals (an5 §6; checkpoint 314) are:

| id | residual |
|---|---|
| **R1** | Pair-collision strata (k = 2 or 10, g_I ≠ 1). They reduce to 7-dimensional loci in N′ = 11 Hurwitz spaces, which is below Theorem A₁₁'s threshold of 8 |
| **R2** | Product strata D_X × Y not dominating the active piece. These recurse to a divisor of a smaller Hurwitz space |
| **R3** | 1660 silent types, 444 of them with r = 0. Their boundary data are fully consistent with a twist |
| **R4** | 19 uncertified active piece types (P25, P26, P29; P139–P154) |
| **R5** | Coverage of the piece-Hurwitz components: UNVERIFIED |

### 4.2 Methods that fail

- **Boundary unipotents alone (FALSE as a method).** Local monodromy at a boundary point is quasi-unipotent, so B1 and B2 cannot fire on it (an5 §7; FAILED_APPROACHES.md 314).
- **Hodge-locus theorems (CDK, BKU, André–Oort) do not exclude the divisor.** They give only algebraicity and finiteness (checkpoint 314; scout report in an-run.md, unreviewed).
- **Specialist question** (checkpoint 313, Q3): can a divisor in the unique 9-dimensional component carry H¹_par(U) ≅ H¹_par(U^σ)? Equivalently, is the Zariski closure of the monodromy large enough to survive restriction to divisors? Open.

Families (b)(I) and (c)(I) have no divisor-case work at all.

---

## 5. Reproduction manifest (exact arithmetic; no floating point)

Every command is run from the repository root. The sha256 values below were recomputed for this note with `shasum -a 256` on the committed files (2026-12-21). They agree with the prefixes recorded in checkpoints 313 and 314.

| script | command | runtime and result recorded | dependencies | script sha256 | `.out` sha256 |
|---|---|---|---|---|---|
| `research/experiments/am2-q15-components.py` | `python3 research/experiments/am2-q15-components.py > research/experiments/am2-q15-components.out` | exit 0, 2 min 10 s, "ALL ASSERTIONS PASSED". Byte-identical in 3 runs, including different hash seeds (synthesis, "Orchestrator reruns") | Python, python-flint, GAP | `286fd3a3bc9897d7124af8297b7104f0e8d76e0e65603fa88f119e106703cfec` | `3741516cf93db596fae6bf167bb3da1acc0c79b7a97c75a3c594015b47d783ab` |
| `research/experiments/am3-q5-components.py` | `python3 research/experiments/am3-q5-components.py > research/experiments/am3-q5-components.out` | exit 0, 5 min 31 s, "ALL ASSERTIONS PASSED", byte-identical in 3 runs | pure Python (`Fraction`, exact Q(√5)) | `d1fd42a1c4f89603639c9ce690166fcae8efee40d3e1106e84bee3ea2c135184` | `f7e7afb0778cd08828ed8f59e18033045a9d42cc49f2da357a43546f3289a232` |
| `research/experiments/an3-q15-reimpl.py` (independent from-scratch reimplementation of the Q(√−15) inputs) | `python3 research/experiments/an3-q15-reimpl.py > research/experiments/an3-q15-reimpl.out` | exit 0, 32 s, "ALL ASSERTIONS PASSED"; every T3.2–T3.6 target VERIFIED | python-flint (`fmpq_poly`), GAP integers and cyclotomics | `a54d553d51b6958b9a9681721e2a79370d928eb79466edc7f4abfca74b887fbb` | `9e9584b565884ec43ca50c02e6230b920251cd3b95351b87e207a2e582de6f2d` |
| `research/experiments/an5-divisor-boundary.py` (open part only, §4) | `python3 research/experiments/an5-divisor-boundary.py > research/experiments/an5-divisor-boundary.out` | 752 s; **not rerun, unreviewed** | — | `f5a4a8e6edabcfe5834a376fcef9b90c03f2cbd7e623d20682b4aa9a75b833fc` | `f3df4af8d9042c36b0cf8f2351d9f1fe36e372499970528bc8da127893554804` |

**No floating point.** A grep for floating-point calls found none in am2 or am3; the only matches were GAP version strings (checkpoint 313, "Orchestrator reruns"). an3 declares exact arithmetic only, in its docstring. The decimal values "≈" in AM-2 §5 are commentary, not computation.

**Further independent reproductions** (uncommitted scratch, hashes as recorded in the reviews):
- `reviews/an1-reimplementation.md` (GAP + C; PF tables, Möbius count, (b)(I) pqC split);
- `reviews/an1-am3-components-blind.md` §0 (`check_bI.py`, script sha256 `61c815f9…23cb64d9`, output sha256 `af992b2e…9a73e927`; 66 nodes);
- `reviews/an2-components-blind.md` §7.

---

## 6. Summary of verdicts

| claim | label | confidence (source) |
|---|---|---|
| Theorem A (N = 12, N = 11) | PROVED; blind-reviewed VALID after repairs | 0.85 (v2 review §7) |
| B1 as originally stated | **FALSE** for general F | 0.95 (review §3.7) |
| B1 with σ(τ) ∈ ℝ | VALID | 0.95 |
| B2 | VALID | 0.95 |
| One component: (a), (c)(I), (b)(I) | PROVED + COMPUTED; three blind reviews | 0.93–0.95 / 0.87–0.90 / 0.93 (checkpoint 314) |
| Certificates on every component | COMPUTED (Q(√−15) twice, independently) | — |
| **Proposition AM** | working-level VERIFIED, **CONDITIONAL** (§0.3) | — |
| Proposition AM′ (Q(√−5), N′ = 11) | PROVED + COMPUTED, CONDITIONAL; connectivity single-implementation | logic 0.88 (an2 review) |
| N′ = 12 divisor case | **UNDECIDED** | — |
| AN-5 induction | partial, unreviewed; does not close | — |
| Any statement about the Hodge conjecture | none made | — |

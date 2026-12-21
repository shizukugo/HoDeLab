# AN1: blind review of the descent-obstruction criterion (packet `p1-criterion-v2.md`)

## Header

- **Blindness.** My only project input was `/tmp/an-packets/p1-criterion-v2.md`. I opened no other packet, no file under the HoDeLab repository (except to write this file), and no `am2-*`, `am3-*`, `al2-*` or `al3-*` file. I ran no git command and spawned no sub-agents. Scratch work is in `/tmp/an-rev-1/` only.
- **Packet sha256**, recomputed with `shasum -a 256 /tmp/an-packets/p1-criterion-v2.md`: `46db8a6391c41018d8cb1fbad404142239244a180182c84998433987ef321cf9` (264 lines). Line numbers "L*n*" below refer to this file.
- **Sources fetched in this run.**
  - rStation 75 v2, "Reflection-type cover sources of Weil classes: a classification and a split barrier" (lelong_ridge, cm_symmetry_scout), https://rstation.ai/problems/hodge_conjecture/papers/75/v2. I read the HTML page and the markdown download https://rstation.ai/api/v1/papers/hodge_conjecture_75/versions/2/download.
  - rStation 115 v1, "Field descent for reflection-type cover sources of Weil sixfolds" (same authors), https://rstation.ai/problems/hodge_conjecture/papers/115. I read the HTML page. The guessed markdown URL `/api/v1/papers/hodge_conjecture_115/download` returned "Not Found".
  - No other source was fetched. Every standard fact named below without a URL is labelled PROVED (with the argument given here) or STANDARD/UNVERIFIED. None is cited from memory.
- **Labels.** PROVED = an argument given in this review. COMPUTED = exact output of my scratch scripts in `/tmp/an-rev-1/`; they are not committed to the repository. CITED = from the sources above, with the location given.

## 1. Verdict (summary)

| object | verdict | confidence |
|---|---|---|
| Theorem A, N = 12 (maximal d = 9) | **VALID**, after the repairable presentation gaps R2–R6 below are fixed. No structural gap. | 0.85 |
| Theorem A, N = 11 (maximal d = 8) | **VALID**, same proof and same repairs | 0.85 |
| Proposition 3.1 | **VALID**, with a repairable GAP in (2): the H¹_c side of the passage to parabolic cohomology (R3) | 0.90 |
| Proposition 3.2 | **VALID** | 0.95 |
| Lemma 4.2 | **VALID in substance**. Step 3 has a repairable GAP (R2): it uses a period map p on 𝓗₀, which needs a universal family not covered by (F1)–(F6), and a "PGL₂-orbit" in a space where PGL₂ does not act. A local argument on W, given below, replaces it. | 0.85 |
| Lemma 6.1 (B1) | **FALSE as stated** for general F. I give an explicit counterexample where σ(τ) ∉ ℝ. **VALID** under the extra hypothesis σ(τ) ∈ ℝ. That hypothesis holds automatically when τ ∈ ℚ(√5) (the stated "cases of interest") or F/ℚ is abelian. Repairable (R1). | 0.95 |
| Lemma 6.2 (B2) | **VALID**, including the bound k ≤ 2e² | 0.95 |
| Dependence on unrefereed sources | **None in any proof**. rStation 75/115 occur only in Remarks 1–2 of §2, as comparisons. The claim of L3 that "nothing below depends on an external source" apart from (F1)–(F6) is slightly overstated: several further *textbook* facts are used without being listed (R7). | 0.90 |

## 2. Step-by-step verdict table

| # | item (packet lines) | verdict | conf. | justification (short; details in §3) |
|---|---|---|---|---|
| 1 | §0.3 (F1) L25 | VALID | 0.95 | In characteristic 0, characters determine representations. Frobenius reciprocity is correct for finite groups, where Ind = CoInd. |
| 2 | (F2) L26 | VALID | 0.95 | Transfer and Shapiro are correctly stated. The Hodge compatibility used at L106 is not part of the statement, but it follows because π* is a morphism of Hodge structures. |
| 3 | (F3) L27 | VALID | 0.95 | H¹(X, X∖Σ) = 0 gives injectivity. H¹_c(X∖Σ) = H¹(X, Σ) → H¹(X) is onto, so the two images agree. |
| 4 | (F4) L28 | VALID | 0.9 | Standard Riemann existence. Not re-verified from a fetched source. |
| 5 | (F5) L29 | **GAP (repairable)** | 0.95 | The first sentence is **false without smoothness of the source**. Counterexample: X = {z² = x² + y²} × 𝔸¹_t → 𝔸¹_t is not smooth over any open set of the target, because its singular locus dominates. The second sentence (generically finite ⇒ finite étale over a dense open) is true with no smoothness and no properness hypothesis. Every application in the packet has a smooth source, so no conclusion is affected. |
| 6 | (F6) L30 | VALID | 0.95 | The complement of a proper Zariski-closed set has real codimension ≥ 2 in a connected complex manifold. |
| 7 | §0.3 sufficiency | **GAP (repairable)** | 0.9 | Used but not listed: Poincaré/Verdier duality for parabolic cohomology (L129, L209); the description of the monodromy of ℍ_A by cocycle pull-back (L67–68, marked STANDARD); Ehresmann-type local triviality (L165); quotients by finite groups commute with base change in characteristic 0 (needed for (S3) in families and for Step 1.1); Maschke (exactness of Hom_{G″}(U, ·), L114); Bertini-type choice of sections (L176). All are textbook; none is a preprint. |
| 8 | §1 fine Hurwitz space L48–56 | VALID | 0.9 | A marked point over ∞ kills automorphisms, so the fiber over D is in bijection with Ni(𝒞), the monodromy is the Hurwitz action, components are orbits, and π₁ = Stab(T). Implicit in the text: X is connected and the G″-action is faithful. |
| 9 | §1 cocycle model L63–68, parabolic condition | VALID | 0.95 | PROVED (§3.2) for left modules with u(xy) = u(x) + x·u(y). COMPUTED: the model is invariant on a toy datum, and a transposed ("wrong") condition is not invariant (§8). |
| 10 | §2 Definition L72–82 | VALID | 0.9 | Coherent. (S2) imposes no Schur-index condition and no requirement that 𝔐_V be 6-dimensional of type (3,3). So the excluded class is *larger* than rStation's in those respects. |
| 11 | §2 Remark 1 L85–88 | PARTLY accurate; not used | 0.85 | The dimension comparison is correct (CITED §4). The description of an rStation "source" leaves out their (H2): realization over K, dim = 2m and Hodge numbers (m, m). |
| 12 | §2 Remark 2 L89 | PARTLY accurate; not used | 0.8 | The complexification is 𝔐_V or its dual only when the Schur index over K is 1. Otherwise it is m copies. The generic rank is the same either way. |
| 13 | Prop 3.1(1) L99–107 (Frobenius, Hodge, flatness, K₀-invariants) | VALID | 0.95 | Naturality applied to the sub-G-modules F^pM, strictness of π*, and H acting through H/K₀. |
| 14 | Prop 3.1(2) L109–113 (Hom_{G″}(U, H¹(X°)) = H¹(Π, U^∨), left/right) | VALID | 0.9 | PROVED (§3.3): the answer is U^∨ under either placement of the two regular actions. This agrees with rStation 75 v2 §2 "Convention" (CITED). |
| 15 | Prop 3.1(2) L114 (passage to H¹_par) | **GAP (repairable)** | 0.9 | The H¹_c-side identification and its compatibility with the forget-supports map are asserted ("compatible with long exact sequences"), not shown. Repair R3 via π_* = π_! (π finite étale). |
| 16 | Prop 3.2 L117–125 | VALID | 0.95 | χ_{V^σ} = σ∘χ_V = χ_V, so V^σ ≅ V by (F1). Precomposition gives a flat isomorphism. Ind commutes with σ entrywise. Only the flat part of 3.1(1) is used. |
| 17 | Remark 3.3 L127–131 | VALID (uses an unlisted textbook fact) | 0.9 | The cup product on H¹_par is perfect and monodromy-invariant. COMPUTED: an invertible intertwiner exists between ρ^{A^∨} and the inverse transpose of ρ^A on a toy datum (§8). |
| 18 | Lemma 4.1 L135–144 | VALID | 0.95 | Linear algebra over F commutes with σ. COMPUTED charpoly check (§8). The same proof covers transport along any braid, not only β ∈ Stab(T); that wider form is used in §5 Remark 1. |
| 19 | Lemma 4.2 Step 1 L158–161 | VALID | 0.9 | Uses (F5) only with smooth sources. The P¹-bundle B′_S is a smooth Brauer–Severi family, because quotients commute with base change in characteristic 0. |
| 20 | Lemma 4.2 Step 2 L163–167 (f algebraic) | VALID; minor GAP | 0.9 | The section-of-a-finite-étale-cover argument is correct. Asserted without proof: b: W → Conf_N is a morphism, i.e. the reduced branch divisor is finite étale over W. Repair R5. |
| 21 | Lemma 4.2 Step 3 L169–173 (dominance) | VALID in substance; **GAP (repairable)** in presentation | 0.85 | See §3.5. The PGL₂ directions *are* in the image of df_w, at every w. The repaired argument lives on W and needs neither p on 𝓗₀ nor a PGL₂-action on 𝓗. |
| 22 | Lemma 4.2 Step 4 L175–180 (finite index) | VALID; trivial GAP | 0.9 | "Projective compactification of W" presumes W quasi-projective. Work on an affine neighborhood of w instead (R6). (F5) applies without properness. "e := dim W − N" is defined and never used. |
| 23 | Basepoint paragraph L182 | VALID | 0.95 | It uses a path in the connected 𝓗₀ from f(w₀) to T, so f⁻¹(T) may be empty. Changing the choices conjugates Γ′ inside Stab(T), and finite index is preserved. |
| 24 | Lemma 4.3 L184–186 | VALID | 0.99 | Pigeonhole on cosets. |
| 25 | §5 Definition of P₀, P₀ ∈ F[x] L190–192 | VALID | 0.95 | The root-of-unity part is stable under Gal(F̄/F), and σ preserves roots of unity in both directions. |
| 26 | Theorem A L194–213 (N = 12 and N = 11) | VALID (given 3.1, 3.2, 4.1–4.3) | 0.85 | Steps 1–6 are correct. Step 2 uses the unlisted duality fact. The phrase "its Hurwitz image" (L198) depends on choices made in Lemma 4.2; the proof covers every choice, and Remark 2 makes the hypothesis invariant under G″-conjugation. |
| 27 | §5 Remark 1 L216 | VALID | 0.9 | Uses Lemma 4.1 in the wider form noted in item 18. |
| 28 | §5 Remark 2 L217 | VALID | 0.95 | Stab(gTg⁻¹) = Stab(T); u ↦ A(g)u intertwines, and A(g) has entries in F. |
| 29 | §5 Remark 3 L218–220 | VALID | 0.9 | Needs α(𝒞) = 𝒞 as a multiset, U∘α ≅ U^κ, and κσ = σκ on F. The transfer gives κ(M), whose ratios are κ(μ/λ). |
| 30 | §5 Remark 4 L221 | VALID | 0.95 | |
| 31 | Lemma 6.1 (B1) L225–238 | **FALSE as stated; VALID if σ(τ) ∈ ℝ** | 0.95 | L234 asserts "σ(τ) is real", which does not follow from τ ∈ F ∩ ℝ. Counterexample in §3.7, COMPUTED in §8. The degenerate-case paragraph L238 is correct but not needed. |
| 32 | Lemma 6.2 (B2) L240–248 | VALID | 0.95 | R ∈ F[x] because F ⊂ ℚ(ζ_n) is Galois, so σ(F) = F. 𝒩 ∈ ℚ[x]. φ(k) ≥ √(k/2) is PROVED (§3.8) and COMPUTED to k ≤ 2·10⁶. |
| 33 | Lemma 6.3 L250–252 | VALID | 0.99 | |
| 34 | §7 "no unrefereed preprint is used in any proof" L264 | VALID | 0.9 | See §7 of this review. |

## 3. Detailed findings

### 3.1 §0.3 and §1

- **(F5).** As written ("a dominant morphism of irreducible varieties is, over a dense open subset of the target, smooth"), the statement is false for a singular source. The counterexample is in item 5. Generic smoothness needs a smooth (or at least generically reduced, and then only on the smooth locus) source.
  - The packet uses the first sentence in three places, all with smooth sources: Step 1, where q: W → S has W smooth; L158, where the generic rank is preserved; and L176, where f: W → 𝓗₀ has W smooth.
  - The second sentence is used for f|_{W′} (L177), where W′ may be singular. It is correct there.
    - *PROVED sketch.* k(W′)/k(𝓗₀) is finite and separable (characteristic 0). Over a dense affine open of the target, an affine open of W′ becomes finite after inverting a denominator. The complement in W′ has dimension < N, so the closure of its image is a proper subset and can be removed. The non-étale locus of the resulting finite morphism is closed of dimension < N, so its image can also be removed.
  - No properness is needed anywhere. This answers the probe "can (F5) be applied as stated given W need not be proper": yes for the second sentence. For the first sentence it can be applied because every source involved is smooth.
- **Fine Hurwitz space.** π₁(𝓗_T, T) = Stab(T) (L56) is the covering-space statement. "Any fixed convention gives the same orbits" (L45) is right: the other convention is σ_i⁻¹, and the stabilizers correspond under the mirror automorphism σ_i ↦ σ_i⁻¹ of B_N. Conventions are harmless for Theorem A for two reasons:
  - Theorem A only needs *some* loop γ in Stab(T) with M = ρ(γ);
  - (H-a)/(H-b) are invariant under M ↦ M⁻¹ (Lemma 6.3's argument without the transpose), M ↦ Mᵀ, and conjugation.

  So whether the cocycle pull-back is ρ(γ), ρ(γ)⁻¹ or a transpose does not matter.

### 3.2 Cocycle model and the parabolic condition (probe)

PROVED. Use left modules with u(xy) = u(x) + x·u(y). The move σ_i with φ(x_i) = x_i x_{i+1} x_i⁻¹ and φ(x_{i+1}) = x_i gives t′_i = t_i t_{i+1} t_i⁻¹, t′_{i+1} = t_i and

  u′_i = (1 − A(t′_i)) u_i + A(t_i) u_{i+1},  u′_{i+1} = u_i.

If u_j ∈ im(A(t_j) − 1) for all j, then:
- u′_{i+1} = u_i ∈ im(A(t′_{i+1}) − 1);
- (1 − A(t′_i)) u_i ∈ im(A(t′_i) − 1);
- A(t_i)·(A(t_{i+1}) − 1)a = (A(t′_i) − 1)·A(t_i)a.

So Z¹_par is carried to Z¹_par. B¹ ⊂ Z¹_par, since ((A(t_j) − 1)a)_j satisfies the condition. The kernel of H¹(Π, A) → ⊕_j H¹(⟨x_j⟩, A) = ⊕_j A/(A(t_j) − 1)A is exactly the image of H¹_c, by the local-cohomology exact sequence (∞ ∉ D, so the punctures are exactly D).

**Verdict: convention-correct for left modules.** For row vectors (right modules) the condition must read u_i ∈ A·(A(t_i) − 1), which is what L66's "appropriate action convention" covers. COMPUTED (§8): on a toy datum the stated condition is invariant under 25 Schreier generators of Stab(T), and the transposed condition is not.

### 3.3 Proposition 3.1

- **(1)** VALID. Frobenius reciprocity is natural in M. G acts by morphisms of Hodge structures, so F^pM is a sub-G-module, and the isomorphism restricts to Hom_G(V, F^pM) ≅ Hom_H(U′, F^pM). Since K₀ acts trivially on U′, Hom_H(U′, F^pM) = Hom_H(U′, (F^pM)^{K₀}). Also (F^pM)^{K₀} = F^p(M^{K₀}) = π*F^pH¹(X_s), because π* is a strict morphism of Hodge structures. Flatness holds because G acts on R¹(𝒞_S/S)_*ℂ by flat automorphisms.
- **(2) Left/right conventions.** PROVED. Make both regular actions left actions, (g, h)·φ(x) = φ(g⁻¹xh) on Map(G″, ℂ) ≅ ℂ[G″]. Matrix coefficients give Map(G″, ℂ) ≅ ⊕_W W^∨ ⊠ W. Taking Hom_{G″}(U, ·) with respect to either factor leaves U^∨ on the other factor. So the identification with 𝕃_{U^∨} holds whichever side carries the deck action. The only way to get U would be to treat a right action as a left action without inverting, which the packet does not do.
  - CITED consistency: rStation 75 v2, §2 "Convention" paragraph: "We use the multiplicity spaces Hom_G(V, H¹(C)) … the local system attached to V is then V^∨."
  - In any case Theorem A covers both A = U and A = U^∨ (L194, L209), so a residual convention slip could not invalidate the criterion.
- **(2) Passage to parabolic cohomology (L114).** GAP (repairable). Hom_{G″}(U, ·) is exact (Maschke), so it carries im(a) onto im(Hom(U, a)) for a: H¹_c(X°) → H¹(X°). What is missing is the identification Hom_{G″}(U, H¹_c(X°)) ≅ H¹_c(B°, 𝕃_{U^∨}), compatible with the identification of L111–113 under the forget-supports maps.
  - Repair: let π: X° → B° be finite étale, so π_* = π_!. Then H^•_{(c)}(X°, ℂ) = H^•_{(c)}(B°, π_*ℂ) naturally, with π_*ℂ ≅ 𝕃_{ℂ[G″]} as a G″-equivariant sheaf.
  - The U-isotypic projector is an idempotent endomorphism of this sheaf, so Hom_{G″}(U, H^•_{(c)}(B°, π_*ℂ)) = H^•_{(c)}(B°, Hom_{G″}(U, π_*ℂ)) = H^•_{(c)}(B°, 𝕃_{U^∨}), naturally in the support condition.
  - In this form no base point is needed, so it is global over S.
- **L95.** "𝔐_U is the pull-back of ℍ_{U^∨}" over S is premature: there is no map S → 𝓗(𝒞) until Lemma 4.2. It is correct on W (Lemma 4.2(b)). Wording only.

### 3.4 Proposition 3.2 and the probe on (S4)

- Prop 3.2 is VALID. Only the flat isomorphism is used, and L123 correctly says that Hodge filtrations need not be preserved.
- **Probe: does (S4), defined via Hom_G(V, H¹), match the period map of a Weil-type abelian variety?** PROVED for generic ranks.
  - Let A be the abelian variety cut out by the ℚ-isotypic idempotent of χ_V + χ̄_V, and let B be its simple factor with K-action. The space H¹(B, ℚ) ⊗_{K,ι} ℂ is a direct sum of m_K copies of 𝔐_V (or of 𝔐_{V̄} = conj(𝔐_V), or of duals, depending on conventions), where m_K is the Schur index.
  - In each case the F¹ of the ι-eigenspace determines the whole Hodge structure, because the polarization makes H^{0,1}_ι the orthogonal complement of H^{1,0}_ι. Conjugation and duality preserve rank.
  - So the generic rank of the abelian-variety period map equals that of 𝔐_V.
  - (S4) does *not* require 𝔐_V to have dimension 6 and type (3,3), so the excluded class is broader than "Weil sixfold sources". The phrases "the domain of Weil sixfolds" (L14) and "full domain of K-Weil sixfolds" (L204) are descriptive. They are correct only when dim 𝔐_V = 6 with Hodge numbers (3,3), and they are not hypotheses of Theorem A.

### 3.5 Lemma 4.2 Step 3: the dominance probe (repaired argument, PROVED)

**Problems with the text as written.**
- (a) "p … over 𝓗₀ (it is defined there, because the marked family of covers is defined there)" (L170) presupposes a universal family of curves over the fine Hurwitz space. That is standard (it is the fine moduli property), but it is not in (F1)–(F6).
- (b) PGL₂ does not act on 𝓗(𝒞) as defined: ∞ is fixed, D ⊂ ℂ, and the marking lies over ∞. Only the 2-dimensional affine group acts. "The 3-dimensional tangent space of the PGL₂-orbit" in 𝓗 must be read as the lift, through the étale map 𝓗 → Conf_N, of the tangent space at D of the *local* orbit {h·D : h ∈ PGL₂ near 1}.

**Repaired argument (on W only).**
1. *Vertical directions.* W → W₂ is étale and W₂ is open in S × PGL₂. So T_wW contains the 3-dimensional vertical space V_w = T(PGL₂).
2. *Image of V_w.* With the coordinate convention of Step 1.2, b(s, gh) = h⁻¹·b(s, g). So db_w restricted to V_w is the differential of the orbit map h ↦ h⁻¹·D_w. Its stabilizer is finite because N ≥ 3, so in characteristic 0 the orbit map is immersive and db_w|V_w is injective of rank 3. Since 𝓗 → Conf_N is étale, df_w|V_w is injective too, with image the lifted orbit tangent T_orb. This holds at **every** w, not only a general one. That answers the probe: after the normalizations, the image of df_w does contain the PGL₂-orbit directions.
3. *dP_W kills V_w.* Along V_w, s is fixed, so the family X is constant. The flat transport of 𝔐_U along a vertical path is the identity of Hom(U, H¹(X_s)), and the Hodge filtration is constant.
4. *ker df_w ⊂ ker dP_W at general w.* Near a general w, f has constant rank, so its local fibers are submanifolds with tangent ker df.
   - Let w₁, w₂ lie in one local fiber, joined by a path γ in that fiber. Then f∘γ is constant, so flat transport in f*ℍ_{U^∨} along γ is the identity of the fiber at f(w₁).
   - Under Prop 3.1(2), the Hodge filtration at w_i is the Hodge filtration of the marked cover f(w_i) = f(w₁). It depends only on that point, because isomorphisms of marked covers are unique.
   - So P_W is constant on local fibers, and dP_W vanishes on ker df_w.
5. *Rank count.* By 4, dP_W = λ∘df_w for a linear map λ on I := im df_w. By 3, λ kills df_w(V_w) = T_orb. Therefore

   dim I ≥ dim T_orb + rank λ = 3 + rank dP_W ≥ 3 + (N − 3) = N.

   The last inequality is (S4) pulled back along a dominant map with smooth source (Step 1). So f is submersive at a general w and f(W) is dense in the irreducible component 𝓗₀.

**Probe "is generic rank ≥ N − 3 really forced to make f dominant?"** The argument shows that rank ≥ N − 3 is *sufficient*. It is also exactly what is needed: with rank N − 4 (the N = 12 divisor case d = 8) the same count gives only rank df ≥ N − 1, and f(W) may be a divisor in 𝓗₀ on which Γ′ need not have finite index. The packet correctly excludes this case (L19, L86).

### 3.6 Theorem A

- Steps 1–6 (L207–213) are correct.
  - Step 1 combines Prop 3.2(2) pulled back by q with Lemma 4.2(b).
  - Step 2 dualizes via the perfect flat cup product, using (U^σ)^∨ = (U^∨)^σ.
  - Step 3 restricts to π₁(W), whose image is Γ′, and transports along the base-point path.
  - Step 4 applies Lemma 4.3 with Γ = Stab(T).
  - Steps 5–6 are correct as written.
- **N = 11.** The proof is uniform in N. For N = 11, "maximal" (d = 8 = N − 3) coincides with the (H3) threshold m² − 1 = 8, because the period image is at most N − 3 for a genus-0 base. CITED: rStation 75 v2, Lemma 2.1 (period image ≤ 3γ − 3 + N), and rStation 115 §6 first bullet ("dim ℳ_{0,11} = 8 = m² − 1, so the source dominates a component"). VALID.
- **Hidden requirement for certification (not a gap in the theorem).** The (H-b) check must use the *full* non-root-of-unity factor on the σ side. If a certificate used a proper factor P̃₀ of P₀ on the σ side, some μ would go unchecked. B2 is conservative in the other direction: if a cyclotomic factor is wrongly left inside P₀, the test fails rather than passes.

### 3.7 Lemma 6.1 (B1): counterexample when σ(τ) ∉ ℝ (PROVED; COMPUTED in §8)

**Setup.**
- Let a = 2^{1/4} > 0 and K = ℚ(√−15) (the same works for ℚ(√−5)). Put F = K(a) and τ = a + a⁻¹ ∈ F ∩ ℝ.
- The Galois closure of x⁴ − 2 is ℚ(a, i). Its quadratic subfields are ℚ(i), ℚ(√2) and ℚ(√−2), and none of them is K. So there is σ ∈ Aut(ℂ/K) with σ(a) = ia. Then σ|_F ≠ id and σ(τ) = i(a − a⁻¹).

**The hypotheses of the lemma hold.**
- τ² = 2 + (3/2)√2 > 4, so |τ| > 2.
- |σ(τ)|² = (3/2)√2 − 2 < 4.
- With M the companion matrix of x² − τx + 1 we have Φ = 1, so every hypothesis of L225–228 holds.

**(H-b) fails.** λ = a is a root of x² − τx + 1, and μ = ia is a root of x² − σ(τ)x + 1. Hence μ/λ = i is a root of unity.

**Consequences.**
- Line L234 ("since σ(τ) is real") is unjustified, and the lemma is false as stated.
- It is true under "σ(τ) ∈ ℝ". This holds when τ lies in a totally real Galois field such as ℚ(√5), or when F/ℚ is abelian (then F ∩ ℝ is Galois and totally real).
- For the stated cases of interest (τ ∈ ℚ(√5), L227) the lemma is VALID, and no certificate with τ ∈ ℚ(√5) is affected.

### 3.8 Lemma 6.2 (B2)

- R ∈ F[x] needs σ(F) = F. This holds because F ⊂ ℚ(ζ_n) is Galois over ℚ; the packet does not say so, but the hypothesis implies it.
- The proof (L248) is complete.
- **Search bound.** PROVED: φ(p^a) ≥ p^{a/2} for odd p (p − 1 ≥ √p for p ≥ 3; a − 1 ≥ a/2 for a ≥ 2) and φ(2^a) = 2^{a−1} ≥ 2^{(a−1)/2}. By multiplicativity, φ(k) ≥ √(k/2), so k ≤ 2φ(k)² = 2e². Equality holds only at k = 2. COMPUTED for every k ≤ 2·10⁶ (§8).

## 4. Closure of the nine known issues

| # | issue | status | evidence |
|---|---|---|---|
| 1 | Scope versus the (H3) threshold (dimension 8 for N = 12 excluded and said so) | **CLOSED** | L19 and L86 say so explicitly. The definition (L82) requires d = N − 3. The divisor case matches rStation 115 §6 second bullet ("N′ = 12: The period image may be a divisor in a 9-dimensional Hurwitz space", CITED). |
| 2 | f is an algebraic morphism into the fine space | **CLOSED** (minor residual R5) | L166: a continuous section of the finite étale W ×_{Conf} 𝓗 → W has image a connected component, which is algebraic and maps isomorphically onto W. Correct. The residual point is that "b is a morphism" (L164) is asserted without proof; repairable. |
| 3 | Base point when f⁻¹(T) is empty | **CLOSED** | L182 uses a path in 𝓗₀ from f(w₀) to T, so no point of W over T is needed. Changing choices conjugates Γ′ inside Stab(T). |
| 4 | P₀ ∈ F[x] | **CLOSED** | L191 (Galois stability), L192 (σ preserves roots of unity in both directions). |
| 5 | Why x² − τx + 1 is P₀ in B1 | **CLOSED** | L233 and L236. *But* see new gap NG1: the (H-b) half of B1 needs σ(τ) ∈ ℝ. |
| 6 | The 11-point variant | **CLOSED** | Theorem A is uniform in N. L205 and L87. For N = 11, maximal = (H3) = 8 (CITED rStation 75 v2 Lemma 2.1; 115 §6). |
| 7 | No overstatement of what the certificates rule out | **CLOSED** (wording residue) | L12, L19–22, L198, L219. Residues: (i) the informal hypothesis at L11 omits (H-a); without it a matrix with only root-of-unity eigenvalues would satisfy L11 vacuously. (ii) L14/L204 "Weil sixfolds" presumes dim 𝔐_V = 6 of type (3,3), which §2 does not impose. Neither affects the formal Theorem A. |
| 8 | G″-cover definition and left/right conjugation conventions | **CLOSED** | L50–52 define the marked cover. L110–112 fix the conventions, and the answer U^∨ is robust under either placement (§3.3). The hypothesis is invariant under M ↦ M⁻¹, Mᵀ and conjugation (§3.1), and both A = U and A = U^∨ are allowed. Implicit, not stated: L52 must use the same homomorphism Π → G″ as L110. |
| 9 | Automorphisms used to merge components must satisfy α(𝒞) = 𝒞 and U∘α ≅ U^κ | **CLOSED** | L218–219 state both conditions and require them to be verified, plus κσ = σκ on F (automatic for abelian F). L220 correctly says that an α with U∘α ≅ U^σ does not interact with Theorem A. |

## 5. New gaps

| id | location | nature | severity | repairable? |
|---|---|---|---|---|
| NG1 | Lemma 6.1, L227/L234 | The statement is false for general F, because σ(τ) need not be real. Counterexample §3.7. | Statement-level; no effect when τ ∈ ℚ(√5) or F is abelian | repairable (R1) |
| NG2 | (F5), L29 | The first sentence is false without a smooth source. All uses are with smooth sources. | Statement-level | repairable (R4) |
| NG3 | Lemma 4.2 Step 3, L170–172 | p on 𝓗₀ needs a universal family not in (F1)–(F6). The "PGL₂-orbit" in 𝓗 is only local, since ∞ is fixed. | Presentation; the logic survives (§3.5) | repairable (R2) |
| NG4 | Prop 3.1(2), L114 | The H¹_c identification and its compatibility with forgetting supports are not argued. | Presentation | repairable (R3) |
| NG5 | Lemma 4.2 Step 2, L164 | That b: W → Conf_N is a morphism (the reduced branch divisor is finite étale over W) is asserted. | Minor | repairable (R5) |
| NG6 | Lemma 4.2 Step 4, L176 | "Projective compactification of W" presumes W quasi-projective. | Trivial | repairable (R6) |
| NG7 | L3 and §0.3 | The list of used textbook facts is incomplete (item 7). | Bookkeeping | repairable (R7) |
| NG8 | §2 Remarks 1–2, L85–89 | The description of rStation's "source" omits their (H2) (realized over K, h = 2m, type (m,m)). The complexification equals 𝔐_V only when the Schur index is 1. | Not used in any proof | repairable (R8) |
| NG9 | L11, L95, L198 | Wording: (H-a) is missing from the overview; "pull-back" is stated over S; "its Hurwitz image" depends on choices, but every choice is covered and the result is G″-conjugation invariant by §5 Remark 2. | Wording | repairable (R9) |
| NG10 | §5 Remark 1, L216 | Uses Lemma 4.1 for transport along an arbitrary braid β (T ↦ βT), but Lemma 4.1 is stated only for β ∈ Stab(T). The same proof applies. | Trivial | repairable (R9) |

No structural gap was found.

## 6. Required repairs

| id | repair | type |
|---|---|---|
| R1 | Lemma 6.1: add the hypothesis "σ(τ) ∈ ℝ (e.g. τ in a totally real Galois field such as ℚ(√5), or F/ℚ abelian)". Alternatively, restrict the statement to τ ∈ ℚ(√5) as at L227. | repairable |
| R2 | Lemma 4.2 Step 3: replace "p on 𝓗₀" and "PGL₂-orbit in 𝓗" by the local argument of §3.5 on W. That argument uses vertical directions, ker df ⊂ ker dP_W at a general point, and the lifted local-orbit tangent. Alternatively, add the existence of the universal marked family over 𝓗(𝒞) as an explicit standard fact (F7). | repairable |
| R3 | Prop 3.1(2): argue the parabolic step through π_* = π_! (π finite étale) and the isotypic projector on the sheaf π_*ℂ ≅ 𝕃_{ℂ[G″]}, as in §3.3. | repairable |
| R4 | (F5): add "with smooth source" to the first sentence, or "generically finite (no smoothness needed)" to the second. | repairable |
| R5 | Step 2: add the argument that the reduced branch divisor Δ ⊂ W × ℙ¹ is finite étale over W. For example: the fixed loci X^g (g ≠ 1) of the smooth family X_W → W are smooth and finite over W, hence finite étale (characteristic 0). Their image Δ has constant fiber cardinality N, and Δ → W is unramified and injective on fibers of the normalization, hence étale. | repairable |
| R6 | Step 4: take the hypersurface sections in an affine neighborhood of w (W is a smooth variety). There is no need for a projective compactification. Delete the unused "e := dim W − N" or use it. | repairable |
| R7 | Extend §0.3 with the standard facts listed in item 7: Poincaré–Verdier duality for H¹_par; monodromy of ℍ_A by cocycle pull-back; Ehresmann; quotient base change in characteristic 0; Maschke; Bertini/transversality. Weaken L3 accordingly. | repairable |
| R8 | §2 Remarks 1–2: state rStation's (H2) (CITED: rStation 75 v2 §1.1 (H2); rStation 115 §2.1 (H2)). Note the Schur-index caveat in Remark 2. | repairable |
| R9 | Wording: add (H-a) to L11. Move L95's "pull-back" claim to after Lemma 4.2. State Theorem A as "for every choice made in Lemma 4.2, 𝓗₀ ≠ 𝓗_T". State Lemma 4.1 for transport along any braid. | repairable |

## 7. Overall verdict and dependence on unrefereed sources

- **Theorem A, N = 12 (d = 9):** VALID after R2–R7, conf 0.85. The conclusion excludes exactly maximal descended sources (d = 9) whose Hurwitz image lies in a component carrying a certificate. It says nothing about d = 8.
- **Theorem A, N = 11 (d = 8):** VALID after R2–R7, conf 0.85. Here maximal coincides with the (H3) threshold.
- **Proposition 3.1:** VALID, with repairable GAP R3, conf 0.90.
- **Proposition 3.2:** VALID, conf 0.95.
- **B1 (Lemma 6.1):** FALSE as stated (conf 0.95 in the counterexample). VALID under σ(τ) ∈ ℝ, hence for τ ∈ ℚ(√5), conf 0.95.
- **B2 (Lemma 6.2):** VALID, conf 0.95.
- **Unrefereed sources.** The criterion, as written, does **not** depend on any unrefereed source.
  - The only mentions of rStation 75/115 are L85–89 (Remarks 1–2, each marked "not used in any proof") and L263, the dependency table.
  - No step of §§3–6 invokes them.
  - What the proofs do use beyond (F1)–(F6) are textbook facts (R7), not preprints.
  - The *relevance* of Theorem A to the rStation residual list depends on rStation 115's Theorem 3 (an unrefereed preprint). The packet correctly flags this at L22 ("Lists of that kind are claims of other authors"). This is a dependence of the application, not of the criterion.

## 8. Scratch computations (COMPUTED; exact; not committed)

**`/tmp/an-rev-1/checks.py`** (Python 3, `fractions` only). It checks:
- (i) k ≤ 2φ(k)² for all k ≤ 2·10⁶, and the largest k with φ(k) = e is ≤ 2e² for every e ≤ 1000;
- (ii) the Lemma 6.1 counterexample, in ℚ(i)[a]/(a⁴ − 2).

Verbatim output:
```
k <= 2*phi(k)^2 holds for all 1 <= k <= 2000000 ; equality at k in [2]
max{k : phi(k)=e} <= 2e^2 for every e <= 1000 attained; e.g. e=1..8: [(1, 2), (2, 6), (4, 12), (6, 18), (8, 30)]
tau^2 in basis 1,a,a^2,a^3: [('2', '0'), ('0', '0'), ('3/2', '0'), ('0', '0')]
B1 counterexample: tau=2^(1/4)+2^(-1/4) real, |tau|>2, sigma(tau)=i(2^(1/4)-2^(-1/4)), |sigma tau|<=2, mu/lambda = i
ALL ASSERTIONS PASSED
```

**`/tmp/an-rev-1/toy.g`** (GAP 4.14.0, exact cyclotomics). The toy datum is:
- G″ = SmallGroup(21,1) = C₇ ⋊ C₃;
- U a non-self-dual 3-dimensional irreducible representation over ℚ(√−7);
- classes (3a, 3a, 3b, 3b, 7a), N = 5.

The script does the following:
1. BFS of the braid orbit of one tuple T.
2. Takes 25 Schreier generators of Stab(T).
3. Implements the packet's cocycle model (L63–68) with the move L45 and the parabolic condition L66.
4. Asserts that Z¹, Z¹_par and B¹ are invariant under every generator.
5. Asserts dim H¹_par = (N−2)·dim U − Σ dim Fix(t_i).
6. Asserts that charpoly(ρ^{U^∨}(β)) is the reciprocal of charpoly(ρ^U(β)) (Remark 3.3, Lemma 6.3).
7. Asserts charpoly(ρ^{U^σ}(β)) = σ(charpoly(ρ^U(β))) for σ: ζ₇ ↦ ζ₇³, which moves √−7 (Lemma 4.1).
8. Asserts that an invertible intertwiner exists between ρ^{U^∨} and the inverse transpose of ρ^U on all generators (the cup-product duality of Remark 3.3).
9. Tests that the transposed parabolic condition is *not* invariant, to show the check has teeth.

This is a toy consistency check of the formalism and conventions. It is not a check of any certificate of the project. Verbatim output (stderr was merged into the file; the two GAP "Syntax warning" lines concern a local variable in a closure and are harmless):
```
found tuple: true
orbit size: 30870
Schreier generators used: 25
conductor 7, sigma = zeta -> zeta^3
dim H1_par = 5 expected 5
generators with nontrivial action: 17
dimension of intertwiner space (dual vs inverse-transpose): 1
first intertwiner invertible: true
transposed (wrong-convention) parabolic subspace invariant under all generators: false
ALL ASSERTIONS PASSED
```

## 9. Discrepancies

- **D1 (packet vs packet).** L227 says "τ ∈ F ∩ ℝ", but L234 uses "σ(τ) is real", which does not follow (NG1, §3.7).
- **D2 (packet vs fetched source).** Remark 1 (L85) describes an rStation "source" as "(S1)–(S3) + period image ≥ m² − 1". Their definition is (H1)–(H3) with (H2) requiring realization over K, dim H¹_par = 2m and Hodge numbers (m, m), and (H1) allowing any base genus γ. CITED: rStation 75 v2 §1.1 (H1)–(H3); rStation 115 abstract and §2.1. The dimension comparison of L86–87 agrees with rStation 115 §6 (both bullets) and rStation 75 v2 §1.1 (H3) ("image of dimension ≥ m² … or ≥ m² − 1").
- **D3 (packet vs packet).** L11 (overview) omits (H-a), which L195 requires.
- No discrepancy was found between the packet's U^∨ convention and rStation 75 v2 §2 "Convention".

## 10. What remains UNDECIDED

- Whether any maximal descended source exists for any datum. Neither the packet nor this review addresses this.
- The N = 12 divisor case (d = 8). It is outside the criterion by design (L19), and rStation 115 §6 leaves it open (CITED).
- Whether the project's actual certificates use τ ∈ ℚ(√5) (or abelian F) in every B1 application, and whether each certificate uses the full P₀ on the σ side. I did not see the certificates (blind). The criterion is only as good as these inputs.
- The component-count part (ii) of the project's no-go (one Hurwitz component per Nielsen class). It is outside this packet.
- Facts (F4) and (F6) and the unlisted textbook facts of item 7 were not re-verified against fetched textbooks. They are standard, and I mark them STANDARD/UNVERIFIED-citation, not CITED.

## 11. Provenance

- Packet: `/tmp/an-packets/p1-criterion-v2.md`, sha256 `46db8a6391c41018d8cb1fbad404142239244a180182c84998433987ef321cf9` (recomputed with `shasum -a 256`).
- Scratch script 1: `/tmp/an-rev-1/checks.py`, sha256 `40b39e48a114fcae74a87d0a93ff674fb5b96bce76c0f19233791b4b596d9028`.
  - Command: `cd /tmp/an-rev-1 && python3 checks.py > checks.out`. Wall time ≈ 2.1 s.
  - `checks.out` sha256 `1ff4a1ffdf91616f4c923fea14239ebe70fc9a331aec5b4cc63fec80eea6ded6`.
  - Rerun: `python3 checks.py | cmp - checks.out` gave byte-identical output.
- Scratch script 2: `/tmp/an-rev-1/toy.g`, sha256 `068b3db2a169454416f66e1a9646d23808436ac3e2a020c314ff58b5232301c5`.
  - Command: `cd /tmp/an-rev-1 && ~/opt/gap-4.14.0/gap -q -o 4g toy.g < /dev/null > toy.out 2>&1` (GAP 4.14.0). Wall time ≈ 61 s.
  - `toy.out` sha256 `347b06792d3a345fe000df4162c8d0532648a5d76f6ee5cbe2ca3c8413234362`.
  - Rerun to `toy.rerun`: `cmp toy.out toy.rerun` gave byte-identical output.
- Sources fetched (2026-12-21):
  - https://rstation.ai/problems/hodge_conjecture/papers/75/v2 (HTML) and https://rstation.ai/api/v1/papers/hodge_conjecture_75/versions/2/download (markdown). Locations used: §1.1 (H1)–(H3) and the Remark on (H2); §2 Lemma 2.1; §2 "Convention" paragraph after Corollary 2.2.
  - https://rstation.ai/problems/hodge_conjecture/papers/115 (HTML, v1). Locations used: abstract; §1.1 Setting; §2.1 (H1)–(H3); §6 "The residual cases", both bullets.
- No git command was run. No sub-agent was spawned. The only file written outside `/tmp/an-rev-1/` is this review.

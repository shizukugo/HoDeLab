# AN-1 · The descent-obstruction criterion, version 2 (self-contained)

**PROVED (internal argument, not yet reviewed in this form).** Phase AN, orchestrator, 2026-12-21. This note proves no case of the Hodge conjecture.

It supersedes the criterion of Phase AM as the reference statement. Version 1 is not edited. Version 2:
- folds in all nine AM-1 errata;
- adds the eleven-point variant as part of a single theorem;
- proves the two inputs that version 1 quoted from preprints: the Shapiro identification and the twist isomorphism V ≅ V^σ.

Apart from the textbook facts listed in §0.3, nothing below depends on an external source.

## 0. Overview

### 0.1 What is proved

**Theorem A** (§5).
- **Setting.** Let (G″, U, 𝒞) be a datum: a finite group, an irreducible representation over a number field F, and N nontrivial conjugacy classes. Let K ⊊ F be an imaginary quadratic subfield, σ an automorphism of C fixing K and moving F, and T a tuple in the Nielsen class.
- **Hypothesis.** Some braid γ fixing T has a monodromy matrix M on parabolic cohomology whose non-root-of-unity eigenvalues have no root-of-unity ratio with those of σ(M).
- **Conclusion.** No descended source of maximal period dimension N − 3 (§2) has its Hurwitz image in the component of T.

For N = 12 this is the full-domain case: dimension 9 = 3², the domain of Weil sixfolds. For N = 11 it is the (H3) threshold 8 = 3² − 1.

**Tests B1, B2** (§6) are sufficient conditions for the hypothesis.

### 0.2 What is not claimed
- Sources whose period map has image of dimension < N − 3. In particular, for N = 12, the case of a divisor (image of dimension 8) is not covered.
- Sources not of the type defined in §2, such as K-actions not coming from the group algebra.
- Anything about components on which no certificate has been computed.
- The completeness of any list of possible data (G″, U, 𝒞). Lists of that kind are claims of other authors.

### 0.3 Textbook facts used (STANDARD; not proved here)
- (F1) Characters of finite groups in characteristic 0 determine representations up to isomorphism. Frobenius reciprocity: Hom_G(Ind_H^G A, M) ≅ Hom_H(A, Res M), naturally in the G-module M.
- (F2) Transfer: for a finite group K₀ acting on a smooth projective curve C, H¹(C, Q)^{K₀} = H¹(C/K₀, Q). Shapiro's lemma for group cohomology: H¹(Π, Ind_{Π₀}^Π A) = H¹(Π₀, A) for Π₀ of finite index.
- (F3) For a smooth projective curve X and a finite set Σ ⊂ X, the restriction H¹(X, C) → H¹(X ∖ Σ, C) is injective. Its image is the image of H¹_c(X ∖ Σ) → H¹(X ∖ Σ).
- (F4) Riemann existence theorem: a finite topological covering of a complex algebraic variety has a unique algebraic structure making it finite étale.
- (F5) In characteristic 0, a dominant morphism of irreducible varieties is, over a dense open subset of the target, smooth. A generically finite dominant morphism is, over a dense open subset, finite étale.
- (F6) If O is a dense Zariski-open subset of a smooth connected complex variety Y, then π₁(O) → π₁(Y) is surjective.

## 1. Notation

**Fields.**
- K is imaginary quadratic, and F ⊋ K is a number field inside C, with a fixed embedding.
- σ ∈ Aut(C/K) is chosen with σ|_F ≠ id.
- Every automorphism of C permutes the roots of unity.

**Group data.**
- G″ is a finite group, and U: G″ → GL_u(F) is irreducible, given by explicit matrices. Write U^σ := σ∘U, with σ applied entrywise.
- 𝒞 = (C_1, …, C_N) is a multiset of nontrivial conjugacy classes, with N ≥ 4.

**Nielsen class and braids.**
- Ni(𝒞) is the set of tuples T = (t_1, …, t_N) ∈ G″^N such that t_1⋯t_N = 1, ⟨t_1, …, t_N⟩ = G″, and the classes of the t_i form the multiset 𝒞.
- B_N is the Artin braid group. It acts on Ni(𝒞) by σ_i: (…, a, b, …) ↦ (…, aba⁻¹, a, …) at positions i, i+1; any fixed convention gives the same orbits.
- Stab(T) ⊂ B_N is the stabilizer of the tuple T itself, not of its conjugacy class.

**Fine Hurwitz space.**
- Conf_N is the space of unordered N-subsets D ⊂ C, with π₁(Conf_N) = B_N. Fix ∞ ∈ P¹.
- A **marked G″-cover** is a smooth projective curve X with a G″-action whose quotient map X → P¹ ≅ X/G″ is branched exactly over D, with local monodromy classes 𝒞, together with a point of X over ∞.
- 𝓗(𝒞) → Conf_N is the covering whose fiber over D is the set of marked G″-covers branched over D, up to G″-equivariant isomorphism over P¹ preserving the marked point.
- Choosing standard generators x_1, …, x_N of π₁(C ∖ D₀, ∞) identifies the fiber over a base configuration D₀ with Ni(𝒞). The monodromy is the Hurwitz action.
- Hence:
  - 𝓗(𝒞) is a finite unramified covering, algebraic by (F4), smooth of dimension N;
  - its components are the B_N-orbits on Ni(𝒞);
  - π₁(𝓗_T, T) = Stab(T).

**Local systems.**
- For a G″-representation A, let 𝕃_A be the local system on P¹ ∖ D with local monodromies A(t_i) around the x_i.
- Write ℍ_A for the local system on 𝓗(𝒞) with fiber H¹_par(P¹ ∖ D, 𝕃_A), the image of H¹_c in H¹.
- ρ_T^A: Stab(T) → GL(H¹_par) is its monodromy at T.

**Cocycle model** (STANDARD group cohomology).
- Write Π = π₁(P¹ ∖ D, ∞) = ⟨x_1, …, x_N | x_1⋯x_N⟩.
- Then H¹(P¹ ∖ D, 𝕃_A) = H¹(Π, A) = Z¹/B¹. A cocycle is determined by u_i = u(x_i) ∈ A, subject to the relation imposed by x_1⋯x_N = 1.
- H¹_par is cut out by u_i ∈ image(A(t_i) − 1) for all i, with the appropriate action convention.
- A braid acts by pulling cocycles back along the automorphism of the free group that induces the Hurwitz move. Its matrix entries are integer polynomial expressions in the entries of the A(t_i)^{±1}.
- For β ∈ Stab(T), this preserves Z¹_par and B¹ and induces ρ_T^A(β).

## 2. Descended sources (the object excluded)

**Definition.** Fix (G″, U, 𝒞) with N = |𝒞| and K ⊂ F. A **descended source of period dimension d** consists of the following.
- **(S1)** A smooth irreducible complex variety S and a smooth projective family 𝒞_S → S of curves with a faithful action of a finite group G. The quotient B_S = 𝒞_S/G → S is a P¹-bundle, and the branch locus has N_B points in each fiber.
- **(S2)** An irreducible complex G-representation V with Q(χ_V) = K.
- **(S3)** A subgroup H ⊂ G and an H-representation U′ satisfying:
  - V ≅ Ind_H^G U′;
  - K₀ := ker(H → GL(U′)) and H/K₀ ≅ G″, with U′ = U∘(H → G″);
  - B′_s := C_s/H ≅ P¹ for every s;
  - the G″-covers X_s := C_s/K₀ → B′_s are branched at exactly N points with local monodromy classes 𝒞.
- **(S4)** The period map of the complex variation 𝔐_V(s) := Hom_G(V, H¹(C_s, C)), with Hodge filtration Hom_G(V, F^p), has generic rank ≥ d on S.

A **maximal** descended source is one with d = N − 3.

**Remarks.**
1. *Relation to rStation 75/115.* The unrefereed preprints rStation 75 v2 and rStation 115 call a family "a source" when (S1)–(S3) hold and the V-part of H¹(C_t) has period image of dimension ≥ m² − 1 (their (H3); m = 3 gives 8).
   - For N = 12, maximality (d = 9) is **strictly stronger** than (H3). The divisor case d = 8 is the open N = 12 question of rStation 115 §6, and it is not treated here.
   - For N = 11, maximality (d = 8) **is** (H3).
   - This comparison is not used in any proof.
2. *The Weil part.* The Weil part of rStation's sources is the K-Hodge structure whose complexification at one embedding is 𝔐_V or its dual. Its period map therefore has the generic rank of 𝔐_V's.

## 3. The two former preprint inputs, proved

**Proposition 3.1 (Shapiro identification; PROVED from (F1)–(F3)).** In the situation (S1)–(S3), put 𝔐_U(s) := Hom_{G″}(U, H¹(X_s, C)) with the induced Hodge filtration. Then:
1. There is an isomorphism 𝔐_V ≅ 𝔐_U of complex variations of Hodge structure over S.
2. There is an isomorphism 𝔐_U(s) ≅ H¹_par(B′_s ∖ D_s, 𝕃_{U^∨}), which is flat in s. In the notation of §1, 𝔐_U is the pull-back of ℍ_{U^∨}. Here D_s is the set of the N branch points of X_s → B′_s.

*Proof.*

*(1)* For any G-module M, Frobenius reciprocity (F1) gives

  Hom_G(Ind_H^G U′, M) ≅ Hom_H(U′, M).

- This is natural in M. Apply it to M = H¹(C_s, C) and to its sub-G-modules F^pM; the G-action is by morphisms of Hodge structures. The result is an isomorphism of filtered vector spaces.
- It is compatible with the Gauss–Manin connection, because G acts by flat automorphisms of the local system R¹(𝒞_S → S)_*C.
- U′ is trivial on K₀, so Hom_H(U′, M) = Hom_H(U′, M^{K₀}).
- By (F2), M^{K₀} = H¹(C_s/K₀, C) = H¹(X_s, C), compatibly with Hodge structures and flatly in s.
- H acts on X_s through H/K₀ = G″, so Hom_H(U′, H¹(X_s)) = Hom_{G″}(U, H¹(X_s)).

*(2)* Put B° := B′_s ∖ D_s, X° := X_s ∖ (preimage of D_s) and Π := π₁(B°).
- X° → B° is a connected G″-torsor, corresponding to a surjection Π → G″ with kernel Π_X = π₁(X°).
- By (F2), H¹(X°, C) = H¹(Π_X, C) = H¹(Π, C[G″]). Here Π acts on C[G″] by left multiplication through Π → G″, and the deck action of G″ on H¹(X°) is right multiplication.
- Hence Hom_{G″}(U, H¹(X°, C)) = H¹(Π, Hom_{G″}(U, C[G″])), and Hom_{G″}(U, C[G″]) ≅ U^∨ as left Π-modules.
- So Hom_{G″}(U, H¹(X°)) = H¹(B°, 𝕃_{U^∨}).
- By (F3), H¹(X_s) ⊂ H¹(X°) is the image of H¹_c. The functor Hom_{G″}(U, ·) is exact and compatible with the long exact sequences. So it carries this image onto H¹_par(B°, 𝕃_{U^∨}).
- Flatness in s holds because all the identifications are topological and natural. ∎

**Proposition 3.2 (twist isomorphism; PROVED from (F1)).** In the situation (S2), V^σ := σ∘V ≅ V as G-representations. Consequently:
1. 𝔐_V ≅ 𝔐_{V^σ} as complex local systems over S;
2. 𝔐_U ≅ 𝔐_{U^σ} as complex local systems over S, where 𝔐_{U^σ}(s) := Hom_{G″}(U^σ, H¹(X_s, C)).

*Proof.*
- χ_{V^σ} = σ∘χ_V = χ_V, because χ_V is K-valued and σ fixes K. By (F1), there is a G-isomorphism P: V → V^σ.
- Precomposition with P⁻¹ gives Hom_G(V, M) ≅ Hom_G(V^σ, M), naturally in the G-module M. With M = H¹(C_s, C) this is flat in s. It need not preserve Hodge filtrations, and that is not needed. This proves (1).
- V^σ ≅ Ind_H^G (U′)^σ, because induction commutes with applying σ to matrix entries. (U′)^σ = U^σ∘(H → G″).
- So Proposition 3.1(1), applied to U^σ (only its flat part is needed), gives 𝔐_{V^σ} ≅ 𝔐_{U^σ} flatly. Together with (1) this proves (2). ∎

**Remark 3.3 (dual conventions).**
- By Proposition 3.1(2), 𝔐_U is the parabolic cohomology of 𝕃_{U^∨}, i.e. the pull-back of ℍ_{U^∨}; likewise 𝔐_{U^σ} is the pull-back of ℍ_{(U^σ)^∨} = ℍ_{(U^∨)^σ}.
- The topological cup product H¹_par(𝕃_A) × H¹_par(𝕃_{A^∨}) → H²_c = C is perfect and flat. So ρ_T^{A^∨}(β) is the inverse transpose of ρ_T^{A}(β).
- Lemma 6.3 shows that the hypothesis of Theorem A is invariant under replacing every matrix by its inverse transpose. Hence Theorem A may be checked with either 𝕃_U or 𝕃_{U^∨}.
- σ commutes with taking duals, so U^σ and (U^∨)^σ are handled the same way.

## 4. From a source to a dominant map into the fine Hurwitz space

**Lemma 4.1 (σ-equivariance of the braid action; PROVED).** For β ∈ Stab(T) and any G″-representation A over F,

  ρ_T^{A^σ}(β) = σ(ρ_T^{A}(β)),

computed in the σ-transported basis.

*Proof.*
- The action matrix on F^{uN} is an integer-coefficient polynomial in the entries of the A(t_i)^{±1}.
- Z¹_par and B¹ are cut out by F-linear conditions built from the same matrices.
- Apply σ to every entry, and choose the σ-image of an F-basis of a complement of B¹ in Z¹_par. ∎

**Lemma 4.2 (normalization and dominance; PROVED from (F4)–(F6)).** Let a maximal descended source be given. Then there exist:
- a smooth irreducible variety W;
- a dominant morphism q: W → S;
- a morphism f: W → 𝓗(𝒞);

such that:
- (a) f(W) is dense in a component 𝓗₀ of 𝓗(𝒞);
- (b) q*𝔐_U ≅ f*ℍ_{U^∨} and q*𝔐_{U^σ} ≅ f*ℍ_{(U^∨)^σ} as local systems on W, with ℍ_A as in §1;
- (c) the image Γ′ of π₁(W) in π₁(𝓗₀) has finite index.

*Proof.*

*Step 1: normalizations.* Each step replaces S by a smooth irreducible variety with a dominant map to it. That preserves (S4) (generic rank under pull-back by a dominant map, using (F5)) and all isomorphisms of local systems (by pull-back).
1. Trivialize the P¹-bundle B′_S → S. It is étale-locally trivial, so this is possible over a dense open subset of a finite étale cover.
2. Replace S by the dense open W₂ ⊂ S × PGL₂(C) of pairs (s, g) with g(∞) ∉ D_s, and use the coordinate g on B′_s. The covers are unchanged; only their coordinate changes.
3. Pass to the finite étale cover of W₂ that parametrizes a point of X_w over ∞, and keep one irreducible component W.

*Step 2: the morphism f.*
- The branch-locus map b: W → Conf_N is a morphism.
- The marked family defines a continuous lift of b to the covering 𝓗(𝒞) → Conf_N: over each w, the marked cover is a point of the discrete fiber, varying continuously.
- This lift is a section of the finite étale map W ×_{Conf_N} 𝓗(𝒞) → W. Its image is a union of connected components, hence algebraic, so f is a morphism.
- By construction, the local system ℍ_A on W defined by the marked family is f* of ℍ_A on 𝓗(𝒞), for every A. Together with Proposition 3.1(2) this gives (b).

*Step 3: dominance.*
- The period map P_W of 𝔐_U ≅ 𝔐_V on W factors as p∘f, where p is the period map of the variation Hom_{G″}(U, H¹(X)) over 𝓗₀ (it is defined there, because the marked family of covers is defined there). Its generic rank is ≥ N − 3, by (S4) and Step 1.
- At a general w, the image of df_w contains the 3-dimensional tangent space of the PGL₂-orbit: the coordinate factor of Step 1.2 moves D within its PGL₂-orbit, and stabilizers of configurations of ≥ 3 points are finite.
- dp vanishes on that tangent space, because isomorphic covers have the same Hodge structure.
- So rank df_w ≥ (N − 3) + 3 = N = dim 𝓗₀. Hence f is dominant onto the component 𝓗₀ containing f(W), which is irreducible because it is smooth and connected. This proves (a).

*Step 4: finite index.* Put e := dim W − N.
- Choose a general point w and general hypersurface sections through w, in a projective compactification of W, cutting a locally closed irreducible W′ ∋ w of dimension N with f|_{W′} dominant. f is smooth at a general w by (F5), so the sections can be chosen transverse to the fiber.
- By (F5) there is a dense open O ⊂ 𝓗₀ over which f|_{W′} is finite étale.
- A connected component of W′ ∩ f⁻¹(O) is a finite connected covering of O, so its π₁ has finite-index image in π₁(O).
- π₁(O) → π₁(𝓗₀) is surjective by (F6).
- Since W′ ∩ f⁻¹(O) ⊂ W, the image of π₁(W) contains a finite-index subgroup of π₁(𝓗₀).

*Basepoints.* Fix a base point w₀ ∈ W, a path in 𝓗₀ from f(w₀) to T, and the induced identification π₁(𝓗₀, f(w₀)) ≅ Stab(T). Changing these choices conjugates Γ′ inside Stab(T). ∎

**Lemma 4.3 (PROVED).** If Γ′ has finite index in Γ, then every γ ∈ Γ has a power γⁿ ∈ Γ′ with n ≥ 1.

*Proof.* The cosets γ^kΓ′ are finitely many, so γ^aΓ′ = γ^bΓ′ for some a < b, and then γ^{b−a} ∈ Γ′. ∎

## 5. The criterion

**Definition.** For M ∈ GL_m(F), let P₀(M) be the monic factor of charpoly(M) whose roots, with multiplicity, are the eigenvalues of M that are not roots of unity.
- P₀(M) ∈ F[x]: the root-of-unity part of charpoly(M) ∈ F[x] is stable under Gal(F̄/F).
- P₀(σ(M)) = σ(P₀(M)), since σ permutes the roots of unity and the eigenvalues of σ(M) are the σ-images of those of M.

**Theorem A (PROVED).** Let T ∈ Ni(𝒞), let A be U or U^∨, let γ ∈ Stab(T), and put M := ρ_T^{A}(γ). Assume:
- (H-a) P₀(M) ≠ 1;
- (H-b) for every root λ of P₀(M) and every root μ of σ(P₀(M)), the ratio μ/λ is not a root of unity.

Then no maximal descended source for (G″, U, 𝒞) over K has its Hurwitz image (Lemma 4.2) in the component 𝓗_T.

The two cases of interest are:

| N | maximal period dimension N − 3 | meaning |
|---|---|---|
| 12 | 9 | full domain of K-Weil sixfolds |
| 11 | 8 | the (H3) threshold |

*Proof.* Suppose such a source exists with 𝓗₀ = 𝓗_T.
1. By Proposition 3.2(2) and Lemma 4.2(b), f*ℍ_{U^∨} ≅ f*ℍ_{(U^∨)^σ} as local systems on W.
2. By the cup-product duality of Remark 3.3, also f*ℍ_U ≅ f*ℍ_{U^σ}. Take the one matching A.
3. Restricted to fibers, this isomorphism intertwines the monodromy of Γ′. By Lemma 4.1 this gives ρ_T^{A}|_{Γ′} ≅ σ∘ρ_T^{A}|_{Γ′}.
4. By Lemma 4.3, γⁿ ∈ Γ′ for some n ≥ 1. So Mⁿ is conjugate to σ(M)ⁿ, and {λⁿ : λ ∈ spec M} = {μⁿ : μ ∈ spec σ(M)} as multisets.
5. Take a root λ of P₀(M); one exists by (H-a). Then λⁿ is not a root of unity, so λⁿ = μⁿ for some μ ∈ spec σ(M) that is not a root of unity, i.e. a root of σ(P₀(M)).
6. Then (μ/λ)ⁿ = 1, contradicting (H-b). ∎

**Remarks.**
1. *Component property.* Let T′ = βT with β ∈ B_N. Then βγβ⁻¹ ∈ Stab(T′) for a left action (β⁻¹γβ for a right action). Parallel transport along β conjugates ρ_{T′}(βγβ⁻¹) to ρ_T(γ), and commutes with σ by Lemma 4.1. So (H-a) and (H-b) are properties of the component.
2. *Simultaneous conjugation.* For g ∈ G″, ρ_{gTg⁻¹} is conjugate to ρ_T through the action of A(g) on cocycles.
3. *Automorphisms.* Let α ∈ Aut(G″) preserve 𝒞, with U∘α ≅ U^κ for some κ ∈ Aut(C), and suppose κσ = σκ on F (automatic when F/Q is abelian). Then the hypothesis transfers from T to α(T).
   - This is used only to merge components. Any such α must be verified to satisfy both conditions.
   - An α with U∘α ≅ U^σ relates ℍ_A at T to ℍ_A at α(T), a different point. It therefore does not affect Theorem A, whose input is an isomorphism over the same points.
4. *Products of stabilizer elements.* If γ₁, γ₂ ∈ Stab(T), then ρ(γ₁)ρ(γ₂) is ρ(γ₁γ₂) or ρ(γ₂γ₁), whichever matches the composition convention. Either product is again in Stab(T).

## 6. The two tests

**Lemma 6.1 (Test B1; PROVED).** Suppose charpoly(M) = Φ(x)·(x² − τx + 1), where:
- every root of Φ is a root of unity;
- τ ∈ F ∩ R (in the cases of interest, τ ∈ Q(√5));
- exactly one of |τ|, |σ(τ)| exceeds 2.

Then P₀(M) = x² − τx + 1, and (H-a) and (H-b) hold.

*Proof.* Suppose |τ| > 2 ≥ |σ(τ)|; the other case is symmetric.
- The roots of x² − τx + 1 are real, λ and λ⁻¹, with |λ| > 1. So they are not roots of unity, and P₀(M) = x² − τx + 1.
- The roots μ, μ⁻¹ of σ(P₀(M)) = x² − σ(τ)x + 1 satisfy |μ| = 1, since σ(τ) is real with |σ(τ)| ≤ 2.
- Hence |μ^{±1}/λ^{±1}| ≠ 1, so no ratio is a root of unity.
- In the other case, the roots of x² − τx + 1 are not roots of unity because σ⁻¹ preserves roots of unity.

The degenerate cases τ = ±2 and |σ(τ)| = 2 cannot occur: they would make the roots of one of the two polynomials roots of unity (±1), and then those of the other as well. ∎

**Lemma 6.2 (Test B2; PROVED).** Let F ⊂ Q(ζ_n) and P₀ := P₀(M) ≠ 1.
- Let R(x) be the characteristic polynomial of C(σP₀) ⊗ C(P₀)⁻¹, where C(·) denotes the companion matrix. Then R ∈ F[x], and its roots are the ratios μ/λ, with multiplicity.
- Let 𝒩(x) := ∏_{κ ∈ Gal(Q(ζ_n)/Q)} κ(R)(x) ∈ Q[x].

If 𝒩 has no irreducible factor over Q equal to a cyclotomic polynomial, then (H-b) holds.

To test an irreducible factor of degree e for being cyclotomic, it suffices to compare it with Φ_k for the finitely many k with φ(k) = e. These satisfy k ≤ 2e², because φ(k) ≥ √(k/2).

*Proof.* If μ/λ were a root of unity of order k, it would be a root of R and hence of 𝒩. Then Φ_k, its minimal polynomial over Q, would divide 𝒩. ∎

**Lemma 6.3 (duality invariance; PROVED).** (H-a) and (H-b) hold for M if and only if they hold for (M⁻¹)ᵀ.

*Proof.* The eigenvalues of (M⁻¹)ᵀ are the inverses of those of M. Inversion preserves the property of being a root of unity, and (μ⁻¹)/(λ⁻¹) = (μ/λ)⁻¹. ∎

## 7. Summary of the dependency status

| ingredient | status |
|---|---|
| Hurwitz-space formalism (§1) | STANDARD: (F4) and the definition of the Hurwitz action |
| Shapiro identification, Proposition 3.1 | PROVED here from (F1)–(F3) |
| Twist isomorphism, Proposition 3.2 | PROVED here from (F1) |
| Dominance and finite index, Lemmas 4.2 and 4.3 | PROVED here from (F4)–(F6) |
| σ-equivariance, Lemma 4.1; Theorem A; Tests B1, B2; Lemma 6.3 | PROVED here |
| Definition of a descended source (§2) | a definition. Its comparison with rStation 75/115 is a remark, not an input |
| No unrefereed preprint is used in any proof | — |

## Provenance

- **Basis.** This version was written by the Phase AN orchestrator from:
  - version 1 (`research/notes/am1-descent-obstruction-arg.md`) and its errata 1–9;
  - the AM-1 blind review (`research/reviews/am1-descent-obstruction-blind.md`), repairs R1–R11.
- **Errata incorporated.**
  - Erratum 1 (scope relative to (H3)): §0.2, §2 Remark 1.
  - Erratum 2 (f is a morphism into the fine space): Lemma 4.2, Step 2.
  - Erratum 3 (basepoint): the end of the proof of Lemma 4.2.
  - Erratum 4 (P₀ ∈ F[x]): §5, Definition.
  - Erratum 5 (P₀ in B1): Lemma 6.1.
  - Erratum 6 (eleven-point variant): built into Theorem A through maximality N − 3.
  - Errata 7–9: Remarks 1–4 in §5 and the conventions of §1.
- **New in version 2.**
  - Propositions 3.1 and 3.2 replace the former preprint inputs (I1) and (I2).
  - Lemma 4.2 Step 3 uses a rank argument for dominance instead of a coarse moduli space.
  - Lemma 4.2 Step 4 uses multisections instead of generic topological triviality.
  - Lemma 6.3 and Remark 3.3 make the dual conventions explicit.
- **Blind packet.** The blind packet is this note without this Provenance section. See `research/state/an-run.md` for hashes.

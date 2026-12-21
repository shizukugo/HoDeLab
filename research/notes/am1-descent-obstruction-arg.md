# AM-1 · The descent-obstruction criterion: statement and proof

**PROVED (internal argument, not yet reviewed), conditional on the inputs labelled CITED in §2.** Phase AM, orchestrator, 2026-12-21. This note proves no case of the Hodge conjecture. It writes out, in one self-contained place, the argument behind the per-component "monodromy certificates" of Phase AL. Those certificates exclude one kind of hypothetical cover source ("non-Galois field descent") for Weil sixfolds over K = Q(√−5) and K = Q(√−15).

Labels:
- **PROVED**: argued here, unreviewed;
- **CITED**: taken from a named source, quoted as an input;
- **COMPUTED**: exact output of a committed script (the certificate outputs reproduced in the blind packet).

## 0. What is claimed

**Theorem A** (criterion; §4) has three parts.
- **Setting.** Fix a datum (G″, U, 𝒞), the Galois automorphism σ (§1), and a tuple T in the Nielsen class Ni(𝒞).
- **Hypothesis.** Some braid γ that fixes T has a monodromy matrix ρ_T(γ) on H¹_par(U) whose non-root-of-unity eigenvalues have no root-of-unity ratio with the non-root-of-unity eigenvalues of σ(ρ_T(γ)).
- **Conclusion.** No descended full-domain source (§2) has its Hurwitz image dense in the component of T.

**Corollaries B1, B2** (§5) are the two sufficient tests used by the committed certificates:
- B1: the hyperbolic/elliptic test;
- B2: the norm-polynomial test.

**Not claimed:**
- anything about components containing no certified tuple;
- anything about non-dominant (for example divisorial) families;
- anything about sources that are not of the descended type of §2.

## 1. Setting and notation

**Fields.**
- K is imaginary quadratic and F ⊋ K is a finite extension inside C. Fix the embedding F ⊂ C.
- Choose σ ∈ Aut(C/K) with σ|_F ≠ id. Every automorphism of C maps roots of unity to roots of unity.
- In the two cases of interest F = K(√5), so σ(√5) = −√5:
  - K = Q(√−5), F = Q(i, √5);
  - K = Q(√−15), F = Q(√−3, √5).

**Group and representation.**
- G″ is a finite group, U: G″ → GL_u(F) is an irreducible representation given by explicit matrices, and Q(χ_U) = F. Write U^σ := σ∘U, applying σ to entries.
- 𝒞 = (C_1, …, C_N) is a multiset of nontrivial conjugacy classes of G″.

**Nielsen class.** Ni(𝒞) is the set of tuples T = (t_1, …, t_N) ∈ G″^N such that:
- t_1 ⋯ t_N = 1;
- ⟨t_1, …, t_N⟩ = G″;
- the multiset of the classes of the t_i is 𝒞.

**Braid action.**
- The Artin braid group B_N acts on Ni(𝒞) by Hurwitz moves. The committed scripts use σ_i: (…, a, b, …) ↦ (…, a b a⁻¹, a, …) at positions i, i+1; the argument is insensitive to the choice of convention.
- For T ∈ Ni(𝒞), write Stab(T) ⊂ B_N for its stabilizer. "Fixes T" means fixes the tuple exactly, not up to conjugation.

**Fine Hurwitz space (standard).**
- Fix the base point ∞ ∈ P¹. Let Conf_N = Conf_N(C) be the space of unordered N-point subsets D ⊂ C; π₁(Conf_N) = B_N.
- The fine Hurwitz space 𝓗(𝒞) → Conf_N is the finite unramified covering whose points are pairs (D, X → P¹), where X → P¹ is a connected G″-Galois cover branched exactly over D, with local monodromy classes 𝒞 and with a marked point over ∞.
- Choosing standard generators of π₁(C ∖ D₀, ∞) identifies the fiber over a base configuration D₀ with Ni(𝒞) and the monodromy of the covering with the Hurwitz action.
- Hence the connected components of 𝓗(𝒞) correspond to the B_N-orbits on Ni(𝒞), and π₁(𝓗_T, T) = Stab(T), where 𝓗_T is the component through T.
- 𝓗(𝒞) is a smooth variety of dimension N (étale over Conf_N). Each 𝓗_T is irreducible.

**The local system ℍ_U.**
- Over 𝓗(𝒞) there is a complex local system ℍ_U with fiber H¹_par(P¹ ∖ D, 𝕌) at (D, X). Here 𝕌 is the rank-u local system with local monodromies U(t_i), and H¹_par is the image of compactly supported cohomology in ordinary cohomology.
- Write ρ_T: Stab(T) → GL(H¹_par) for its monodromy at T.

**Computational model.** Used by the certificates; this is the standard group-cohomological description.
- Write the free group F_N = ⟨x_1, …, x_N⟩ and identify π₁(C ∖ D₀, ∞) with it. Then
  - H¹_par = Z¹_par / B¹.
  - Z¹_par is the space of cocycles u: F_N → U (determined by u_i := u(x_i) ∈ U) satisfying two conditions: u_i ∈ image(U(t_i) − 1) for all i; and the relation cocycle condition for x_1⋯x_N = 1.
  - B¹ is the space of coboundaries.
- A braid β acts on cocycles by pulling back along the automorphism of F_N that induces the Hurwitz move. For a positive generator, the new (u_i, u_{i+1}) are F-linear combinations of the old ones, with coefficients that are noncommutative polynomials over Z in the matrices U(t_i)^{±1} and U(t_{i+1})^{±1}.
- For β ∈ Stab(T) this preserves Z¹_par and B¹ and induces ρ_T(β) (or its inverse transpose; see Lemma 3(ii)).

**Lemma 0** (PROVED). For β ∈ Stab(T), the matrix of β on Z¹_par/B¹ for the representation U^σ equals σ applied entrywise to its matrix for U.
- The action matrix on F^{uN} is an integer-coefficient polynomial expression in the entries of the U(t_i)^{±1}. Applying σ to every entry of every U(t_i) applies σ to every entry of the result.
- The subspaces Z¹_par and B¹ are defined by F-linear conditions built from the same matrices. Their σ-images are the corresponding subspaces for U^σ.
- Choosing a basis of a complement of B¹ in Z¹_par over F, and applying σ to it, gives the claim. ∎

So ρ_T^{U^σ}(β) = σ(ρ_T^{U}(β)) for all β ∈ Stab(T).

## 2. Descended full-domain sources (the object excluded)

The following is quoted as hypotheses, in the form used by the unrefereed preprint rStation 115, "Field descent for reflection-type cover sources of Weil sixfolds" (lelong_ridge, cm_symmetry_scout, v1, 6 Nov 2026, https://rstation.ai/problems/hodge_conjecture/papers/115, §§1.1, 2.1–2.2, proof of Cor. 4.3). That preprint in turn quotes [rStation 75 v2, Lemma 2.3].

A **descended full-domain source** for (G″, U, 𝒞) over K consists of the following data.

- **(S1)** A smooth irreducible complex variety S, and a family over S of Galois covers C_s → B_s ≅ P¹ with group G, branched at N_B points.
- **(S2)** An irreducible complex representation V of G with Q(χ_V) = K and dim H¹_par(B_s°, V) = 6, of Hodge type (3,3). This is the Weil part.
- **(S3)** A subgroup H ⊂ G and an H-representation U′ such that:
  - V = Ind_H^G U′;
  - the image of H in GL(U′) is identified with G″, with U′ = U through this identification;
  - B′_s = C_s/H ≅ P¹;
  - the induced G″-covers C_s/ker(H → G″) → B′_s are branched at N := N′ points with Nielsen class 𝒞.

  In the cases of interest N′ = 12 and the period target is the 9-dimensional domain of K-Weil sixfolds.
- **(S4)** Its period map has image of dimension ≥ 9.

**Inputs (CITED, rStation 115 §2.2, quoting [rStation 75 v2, Lemma 2.3]; and the proof of rStation 115 Cor. 4.3).**
- **(I1)** *Shapiro.* H¹_par(B_s°, V) = H¹_par(B′_s°, U) as variations of Hodge structure over S. The period map factors through the Hurwitz space of (B′, U), i.e. through the classifying map of the G″-covers in (S3).
- **(I2)** *Twist.* Since χ_V is K-valued and σ fixes K, V^σ ≅ V as G-representations. This G-isomorphism induces a flat isomorphism H¹_par(B°, V) ≅ H¹_par(B°, V^σ) of complex local systems over S.

(I2) is elementary: χ_{V^σ} = σ∘χ_V = χ_V, and an isomorphism of representations induces an isomorphism of the associated local systems on the whole family. (I1) applied to V^σ = Ind_H^G (U′)^σ gives H¹_par(B°, V^σ) = H¹_par(B′°, U^σ).

**Lemma 1** (PROVED from (I1), (I2)). Over S there is an isomorphism of complex local systems
  H¹_par(B′°, U) ≅ H¹_par(B′°, U^σ).

*Proof.* Compose the isomorphisms of (I1) for V and V^σ with (I2). ∎

## 3. Reduction to a component of the fine Hurwitz space

**Lemma 2** (PROVED). Assume a descended full-domain source exists.
1. There is a smooth irreducible variety W, a dominant morphism q: W → S, and a morphism f: W → 𝓗(𝒞), such that:
   - (a) the image of f is dense in one component 𝓗₀ of 𝓗(𝒞);
   - (b) f*ℍ_U ≅ f*ℍ_{U^σ} as complex local systems on W.
2. The image Γ′ of f_*: π₁(W) → π₁(𝓗₀) has finite index.

*Proof.*

*(i) Dimension of the image.* The G″-covers of (S3) define a classifying map from S to the coarse space 𝓜 of G″-covers of P¹ with N′ branch points, modulo Aut(P¹). The components of 𝓜 have dimension N′ − 3 = 9. By (I1) the period map factors through it, so by (S4) the image of S has dimension ≥ 9. Therefore it is dense in a component 𝓜₀ of 𝓜, because S is irreducible.

*(ii) Normalizations.* Each of the following replaces S by a smooth irreducible W₁ with a dominant map to S. Such a replacement preserves the density of the image in 𝓜₀ and the isomorphism of Lemma 1, by pull-back.
- **Trivialize the P¹-bundle.** The bundle B′ → S is étale-locally trivial. Over a dense open subset of S, after a finite étale cover, it is trivial.
- **Allow every coordinate.** Replace the base by the open dense subset W₂ ⊂ (base) × PGL₂(C) of pairs (s, g) such that g(∞) is not a branch point of B′_s. Over W₂, compose the cover with g⁻¹.
- **Mark a point over ∞.** Pass to the finite étale cover of W₂ parametrizing a marked point of the fiber over ∞, and keep one irreducible component.

The result is a morphism f: W → 𝓗(𝒞). The family over W is pulled back from S, up to coordinate change, so the local systems in (b) are pulled back from Lemma 1. This proves (b).

*(iii) Density.* For (a): the image of f in Conf_N(C) contains the PGL₂-translates (avoiding ∞) of the branch loci of a dense subset of 𝓜₀. Stabilizers in PGL₂ of configurations with ≥ 3 points are finite, so this image has dimension 9 + 3 = 12 = N′. Since 𝓗(𝒞) → Conf_N is finite, f(W) has dimension 12 and lies in some component 𝓗₀. That component is irreducible of dimension 12, so f(W) is dense in it.

*(iv) Finite index.* Let f: W → 𝓗₀ be a dominant morphism of irreducible varieties with 𝓗₀ smooth.
- There is a dense Zariski-open O ⊂ 𝓗₀ over which f is a topologically locally trivial fibration. This is generic topological triviality of algebraic morphisms, a standard fact.
- Its fiber Φ has finitely many connected components. The long exact sequence of the fibration shows that π₁(f⁻¹(O)) → π₁(O) has image of index ≤ #π₀(Φ).
- For 𝓗₀ smooth (normal suffices), π₁(O) → π₁(𝓗₀) is surjective.
- The image of π₁(f⁻¹(O)) in π₁(𝓗₀) factors through π₁(W), because f⁻¹(O) ⊂ W. So Γ′ has finite index.

The same reasoning is used in rStation 115 §4.2 Step 2 (CITED there; it is not needed here). ∎

**Lemma 3** (PROVED). Let T ∈ 𝓗₀, identify π₁(𝓗₀, T) = Stab(T), and let Γ′ ⊂ Stab(T) be as in Lemma 2. Then:
1. ρ_T^{U}|_{Γ′} ≅ ρ_T^{U^σ}|_{Γ′} = σ∘ρ_T^{U}|_{Γ′}, as representations over C.
2. The same holds for any convention for ρ: monodromy versus inverse-transpose, or left versus right action.
3. Changing the base point of 𝓗₀ changes both sides by the same conjugation, so the statement is basepoint-free.

*Proof.* Lemma 2(b) is an isomorphism of local systems on W. Its restriction to the fibers over a base point w ∈ f⁻¹(T) intertwines the monodromy actions of π₁(W, w), which act through Γ′. The equality uses Lemma 0. Inverse-transposes and conjugates of isomorphic representations are isomorphic. A different w, or a path to a different base point, changes Γ′ by conjugation in Stab(T), and ρ by the same inner conjugation on both sides. ∎

**Lemma 4** (PROVED). If Γ′ ⊂ Γ has finite index and γ ∈ Γ, then γⁿ ∈ Γ′ for some n ≥ 1.

*Proof.* The cosets γ^k Γ′, k ≥ 0, are finitely many, so γ^a Γ′ = γ^b Γ′ with a < b, and γ^{b−a} ∈ Γ′. ∎

## 4. The criterion

**Definition.** For a square matrix M over F, let P₀(M) be the monic factor of charpoly(M) whose roots (with multiplicity) are the eigenvalues of M that are not roots of unity.

Because σ preserves the set of roots of unity:
- the eigenvalues of σ(M) are the σ-images of those of M;
- P₀(σ(M)) = σ(P₀(M)).

**Theorem A** (PROVED). Let T ∈ Ni(𝒞) and γ ∈ Stab(T). Put M = ρ_T^U(γ) and P₀ = P₀(M), and assume:
1. P₀ ≠ 1;
2. for every root λ of P₀ and every root μ of σ(P₀), the ratio μ/λ is not a root of unity.

Then no descended full-domain source for (G″, U, 𝒞) over K has its Hurwitz image (Lemma 2) dense in the component 𝓗_T.

*Proof.* Suppose one exists with 𝓗₀ = 𝓗_T.
- By Lemma 4 some γⁿ (n ≥ 1) lies in Γ′. By Lemma 3, Mⁿ is conjugate to σ(M)ⁿ = σ(Mⁿ).
- So the eigenvalue multisets {λⁿ : λ ∈ spec M} and {μⁿ : μ ∈ spec σ(M)} coincide.
- Pick a root λ of P₀; it exists by hypothesis 1. Then λⁿ is not a root of unity, so λⁿ = μⁿ for some eigenvalue μ of σ(M) with μⁿ not a root of unity.
- Hence μ is not a root of unity, i.e. μ is a root of σ(P₀).
- Then (μ/λ)ⁿ = 1, contradicting hypothesis 2. ∎

**Remarks.**
1. *Any power.* The proof uses only that some power of γ lies in Γ′, so the criterion is insensitive to the index of Γ′ and to the choice of the dominant family.
2. *Invariance within a component.* The hypothesis is a property of the component, not of T alone. If T′ = βT with β ∈ B_N, then βγβ⁻¹ ∈ Stab(T′), and ρ_{T′}(βγβ⁻¹) is conjugate to ρ_T(γ) through parallel transport along β. Parallel transport commutes with σ by Lemma 0.
3. *Simultaneous conjugation.* For g ∈ G″, the tuple gTg⁻¹ (entrywise) gives the same cover with a different marking. Its ρ is conjugate to ρ_T by the action of U(g) on cocycles, so the hypothesis transfers.
4. *Automorphisms of G″.* Let α ∈ Aut(G″) preserve 𝒞, with U∘α ≅ U^κ for some κ ∈ Aut(C) (for example κ|_F ∈ Gal(F/Q)). Then ρ^U_{α(T)} ≅ κ(ρ^U_T).
   - The hypothesis transfers whenever κσ and σκ agree on F, as they do when F/Q is abelian (here F is biquadratic).
   - Indeed κ carries the roots of P₀ and of σP₀ to the roots of κP₀ and of κσP₀ = σκP₀, and carries roots of unity to roots of unity.
   - So for the question "is every component covered", components may be counted up to simultaneous conjugation and up to such automorphisms.

## 5. The two tests used by the committed certificates

**Corollary B1** (hyperbolic/elliptic test; PROVED). Suppose P₀(M) = x² − τx + 1 with τ ∈ Q(√5) ⊂ R. Suppose also that, for the fixed real embedding, one of the following holds:
- |τ| > 2 ≥ |σ(τ)|;
- |σ(τ)| > 2 ≥ |τ|.

Then hypotheses 1 and 2 of Theorem A hold.

*Proof.* Take the first case. The roots of P₀ are real, λ and λ⁻¹ with |λ| > 1.
- σ(P₀) = x² − σ(τ)x + 1 with σ(τ) real and |σ(τ)| ≤ 2, so its roots μ, μ⁻¹ have |μ| = 1.
- Then |μ/λ| ≠ 1, so μ/λ is not a root of unity.

The second case is symmetric. The roots of σ(P₀) cannot be roots of unity, because P₀'s roots are not and σ preserves roots of unity. ∎

**Corollary B2** (norm test; PROVED). Suppose F ⊂ Q(ζ_n), and let P₀ = P₀(M).
- Let R(x) ∈ F[x] be the characteristic polynomial of C(σP₀) ⊗ C(P₀)⁻¹, where C(·) is the companion matrix. Its roots are exactly the ratios μ/λ, with multiplicity.
- Let 𝒩(x) = ∏_{κ ∈ Gal(Q(ζ_n)/Q)} κ(R)(x) ∈ Q[x].

If P₀ ≠ 1 and 𝒩 has no cyclotomic irreducible factor over Q, then hypotheses 1 and 2 of Theorem A hold.

*Proof.* If some μ/λ = ζ were a root of unity of order m, then ζ would be a root of R, hence of 𝒩. So the cyclotomic polynomial Φ_m, being the minimal polynomial of ζ over Q, would divide 𝒩. ∎

**How the certificates instantiate the tests** (COMPUTED; outputs reproduced in the blind packet). Two kinds of braids are used.

- **AL-2, K = Q(√−5).** G″ = W(H₄)·μ₄ = ⟨W(H₄), iI⟩ (order 28 800), u = 4, F = Q(i, √5). σ′ = σ|_F: √5 ↦ −√5, i ↦ −i.
  - *Construction of γ.* Take a seeded random braid word w carrying T to a tuple with two equal adjacent reflections (s, s) at positions j, j+1. The Hurwitz move σ_j fixes (s, s), so w·σ_j·w⁻¹ (in the script's composition order) fixes T. Its matrix on H¹_par (dim 6) is checked to be a transvection: rank(M − 1) = 1 and (M − 1)² = 0. γ is a product of two such stabilizer elements.
  - *Assertion.* The script asserts charpoly(γ) = (x − 1)⁴(x² − τx + 1) with τ ∈ Q(√5).
  - *Test.* B1, with the classification of τ and σ′(τ) printed.
  - *Matrix order.* The script multiplies the two loop matrices in one fixed order. Either order is the image of a product of two elements of Stab(T), so it is again ρ of an element of Stab(T) (ρ is a homomorphism or an anti-homomorphism).
- **AL-3, K = Q(√−15).** G″ = G₂₇ (order 2160, u = 3) or W(H₄)×μ₃ (order 43 200, u = 4), with F = Q(√−3, √5) ⊂ Q(ζ₁₅). σ is the restriction of ζ₁₅ ↦ ζ₁₅²; since χ_K(2) = (2/3)(2/5) = 1, this fixes √−15 and moves √5.
  - *Construction of γ.* γ = T_A^{o_A} T_B^{o_B}, where T_A is the full twist of a block A = [i..j] of consecutive positions and o_A is the order of the block product t_i ⋯ t_j. The full twist conjugates each entry of the block by the block product, so T_A^{o_A} fixes T; the script asserts this. A and B overlap without nesting.
  - *Assertion.* The script asserts charpoly ρ_T(γ) ∈ F[x] and computes P₀ (degree 2 in all cases printed).
  - *Test.* B2 with n = 15: R(x) is formed, its norm 𝒩 (degree 32) is factored over Q, and every irreducible factor is compared with Φ_k for all k with φ(k) = deg. The bound φ(k) ≥ √(k/2) gives k ≤ 2·deg², and the script searches k ≤ max(6, 2·deg² + 2).
  - *Moved tuple.* When no pair (A, B) works at T, T is first replaced by βT for a seeded braid β, as in Remark 2; this happens once.

**Status of the certificates.** Each certificate is a statement about the single component containing the listed tuple. There are 4 + 5 tuples for Q(√−5) and 6 + 6 for Q(√−15). Whether the certified tuples meet every component of the Nielsen classes is **not** decided by this note.

## 6. Points a referee should check

1. **(I1) and (S3).** Is the Weil part of a descended source exactly H¹_par(B′°, U) as a local system, with V = Ind U′ and U′ factoring through G″ ⊂ GL(U)? Could the K-structure arise in a way not covered by (S1)–(S4)? Examples: a K-action not coming from Q[G]; a reducible V; a different G″ for the same F.
2. **Outer twists.** Lemma 1 needs only V^σ ≅ V. Can an outer automorphism of G″ (with U∘α ≅ U^σ, as in Galois descent) produce a flat identification that is not of the form excluded by Theorem A? It would be an isomorphism between ℍ_U at T and ℍ_U at α(T), which are different points of 𝓗.
3. **Basepoints and markings.** Fine versus inner Hurwitz spaces, and whether Lemma 2(ii) legitimately lands in the fine space.
4. **Finite index.** Lemma 2(iv): generic local triviality, connectedness of W, normality of 𝓗₀.
5. **Algebra.** Lemma 0, Lemma 3 and B1/B2, including degenerate cases (τ = ±2, repeated roots, P₀ of higher degree).
6. **Certificates.** Do the printed outputs instantiate B1/B2 as described in §5? Do the printed P₀ really have trace outside K (respectively in Q(√5) ∖ Q)?

## Provenance

- Written by the Phase AM orchestrator from the Phase AL scripts and notes: `research/experiments/al2-qsqrt5-scout.py` (functions `certificate`, `classify`), `research/experiments/al3-qsqrt15-scout.py` (GAP functions `applyword`, `twist`, `stabtwist`, `H1par`, `monmat`, `iscyclo`, `isroufac`), `research/notes/al2-qsqrt5-scout.md` §5, `research/notes/al3-qsqrt15-scout.md` §3.4.
- rStation 115 was fetched by the AL-2 and AL-3 workers on 2026-12-20; the orchestrator re-read §§1.1, 2.1–2.4, 4.2–4.3 and 6 from the AL-2 worker's markdown copy (`/tmp/al2/rs115.md`, not committed).
- Blind packet: this note without this Provenance section, plus the certificate outputs. See `research/state/am-run.md` for hashes.

## Errata (appended 2026-12-21 after the AM-1 blind review, `research/reviews/am1-descent-obstruction-blind.md`)

The original text above is unchanged. The review found Theorem A VALID with repairable gaps (confidence 0.88) and B1 and B2 VALID (0.97, 0.96). It found no FALSE step. The corrections below follow the review's repairs R1–R11.

1. **(R1) Scope of §2.** Replace "in the form used by the unrefereed preprint rStation 115" with "a strengthening of the hypotheses of rStation 115".
   - (S4) asks for a period image of dimension ≥ 9 (dominance). The (H3) of rStation 115 §2.1 and rStation 75 v2 asks only for ≥ 8 = m² − 1, which allows a period image that is a hypersurface (a divisor) in the 9-dimensional domain.
   - rStation 115 §6 lists the N′ = 12 divisor case as open. Theorem A does not address it: when the Hurwitz image is a divisor in 𝓗₀, π₁ of the family need not have finite-index image.
   - For a programme that wants to exclude *every* rStation 75/115 descended source, this is a **structural** gap. It is not a gap in Theorem A as stated.
2. **(R2) Lemma 2(ii): f is a morphism into the fine space.**
   - The branch-locus map b: W → Conf_N(C) is a morphism, and W ×_{Conf_N} 𝓗(𝒞) → W is finite étale.
   - The marked family gives a continuous section: over each w ∈ W, the marked G″-cover (with its fixed identification G″ ≅ Aut and marked point over ∞) determines a point of the discrete fiber Ni(𝒞), and this point is locally constant along W.
   - The image of the section is therefore a union of connected components of the fiber product, so it is algebraic. f is its composite with the projection to 𝓗(𝒞).
3. **(R3) Lemma 3.** f⁻¹(T) may be empty. Take a base point w with f(w) ∈ 𝓗₀ and a path in 𝓗₀ from f(w) to T. The last sentence of the proof already covers this change of base point.
4. **(R4) §4 Definition.** P₀(M) ∈ F[x], because the root-of-unity part of charpoly(M) ∈ F[x] is stable under Gal(F̄/F). This is used in Remark 4 (κσ = σκ on F) and in B2 (R ∈ F[x]).
5. **(R5) B1 as used in §5.** If one of τ, σ(τ) satisfies |·| > 2, then x² − τx + 1 has no root of unity among its roots. In the first case this is direct. In the second it follows because σ carries roots of unity to roots of unity. Since charpoly(γ) = (x − 1)⁴(x² − τx + 1), the factor x² − τx + 1 is P₀(M).
6. **(R6) N′ = 11.** Theorem A as stated concerns N′ = 12 and a 9-dimensional image. For the five AL-2 (b)(II)/(III) tuples (N′ = 11), the same proof applies verbatim with "9, 12" replaced by "8, 11" in Lemma 2(i) and (iii): a period image of dimension ≥ 8 = (H3) is then dense in an 8-dimensional coarse component.
   - So those certificates exclude (H3)-sources (≥ 8) that dominate the components of those tuples.
   - This N′ = 11 variant is PROVED here and has not been reviewed.
7. **(R7, R10) AL records.** Corrections to the AL records, which are not edited:
   - The AL-2 output line "rules out the flat isomorphism that a descended K-Weil source requires" should be read as "… that a *dominant (full-domain)* descended source requires, on the listed components".
   - In the AL-3 output, "irreducible factors" counts *distinct* irreducible factors. Each R already lies in Q[x], so 𝒩 = R⁸.
8. **(R8, R9) Wording.**
   - §1: "connected G″-Galois cover" means a G″-cover with a fixed isomorphism G″ ≅ Aut(X/P¹).
   - Remark 2: βγβ⁻¹ is for a left action; use β⁻¹γβ for a right action. Only the characteristic polynomial is used.
9. **(R11) Merging components.** Every automorphism α used to merge components must be checked for both α(𝒞) = 𝒞 and U∘α ≅ U^κ. For G₂₇ the reviewer COMPUTED that some α has U∘α ≅ U^σ (via 3.A6.2₁). For the two W(H₄) groups this is UNVERIFIED unless a worker checks it.

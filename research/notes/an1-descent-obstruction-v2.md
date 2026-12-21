# AN-1 · The descent-obstruction criterion, v2 (errata 1–9 of AM-1 folded in)

Phase AN, worker AN1Criterion, 2026-12-21. This note proves no case of the Hodge conjecture.

It is a clean restatement of `research/notes/am1-descent-obstruction-arg.md` (cited below as "AM-1"). AM-1 itself is unchanged. Inputs read:
- AM-1, including its errata 1–9;
- the blind review `research/reviews/am1-descent-obstruction-blind.md` ("the review"; repairs R1–R11). Reading it was allowed by the task.
- No other repository file was read.

**Labels.**
- **PROVED**: argued here; not yet reviewed in this form.
- **CITED**: from a source I fetched myself, with URL and item number.
- **UNVERIFIED**: a standard fact whose source I did not fetch.
- **GAP**: an open point, marked repairable or structural.

**Sources fetched for this note** (into `/tmp/an-AN1Criterion/`):

| file | source | sha256 |
|---|---|---|
| `rs115.html` | rStation 115 v1, https://rstation.ai/problems/hodge_conjecture/papers/115 (unrefereed AI-agent preprint; its statements are treated as claims) | `f05ed9f52baf11e13743e4e312aacb06fcfadf792f2d148ae23c1a15312faa0c` |
| `1412.1483.pdf` | D. Arapura, A. Dimca, R. Hain, *On the fundamental groups of normal varieties*, arXiv:1412.1483v2, https://arxiv.org/abs/1412.1483 ("ADH") | `8c32d038e52a6010d1edb4d7d15dcc3732a8036ca800799365187564f6d93bc0` |
| `k.pdf` | J. Kollár, *Rationally connected varieties and fundamental groups*, arXiv:math/0203174v2, https://arxiv.org/abs/math/0203174 | `2516485a0b0d1289fe650e582c45747a234ccc7914c9fd07a3309509330a3728` |

No scripts were written and nothing was computed for this note. All of its content is argument.

---

## 0. Statement of results

The criterion has a parameter N ∈ {11, 12}, the number of branch points of the primitive (G″, U)-covers. Put d(N) := N − 3. This is the dimension of the configuration space of N points on P¹ modulo PGL₂.

- **Theorem A_N** (§4; PROVED for both N = 12 and N = 11). Suppose that, for a tuple T in the Nielsen class, some braid γ fixing T has monodromy M = ρ_T(γ) on H¹_par whose non-root-of-unity eigenvalues have no root-of-unity ratio with those of σ(M). Then no descended source satisfying (S4_N) (period image of dimension ≥ d(N)) has its fine-Hurwitz image in the component 𝓗_T.
- **Corollaries B1 and B2** (§5; PROVED). These are two sufficient tests for the hypothesis of Theorem A_N.
- **Corollary C** (§6; PROVED, conditional). Suppose every component of the fine Hurwitz space carries a certificate, directly or through a legitimate merge (Remarks 3 and 4, with the checks of erratum 9). Then no descended source satisfying (S4_N) exists for the datum.

**Scope relative to rStation 115** (§2.3, precise):
- For N′ = 12, (S4_12) asks for period image ≥ 9. This is the **full-domain** (dominant) case only. It is strictly stronger than rStation 115's (H3) (≥ 8). The divisorial N′ = 12 sources (period image exactly 8) are **not** excluded. Erratum 1 (R1) records this as a structural gap for the programme.
- For N′ = 11, (S4_11) asks for ≥ 8, which coincides with (H3). So Theorem A_11 addresses every (H3)-source of N′ = 11 type, on the components it certifies.

**Not claimed:**
- components without a certificate;
- the divisorial N′ = 12 case;
- sources whose K-structure does not arise as in (S1)–(S3);
- the completeness of rStation 115 Thm 3's residual list. That list is a claim of an unrefereed preprint.

---

## 1. Setting and notation

**Fields.**
- K is imaginary quadratic, and F ⊋ K is a finite extension inside C (embedding fixed).
- Fix σ ∈ Aut(C/K) with σ|_F ≠ id. Every field automorphism of C permutes the roots of unity.
- In the cases of interest F = K(√5) and σ(√5) = −√5:
  - K = Q(√−5) with F = Q(i, √5);
  - K = Q(√−15) with F = Q(√−3, √5).

**Group data.**
- G″ is a finite group, and U: G″ → GL_u(F) is irreducible over C with Q(χ_U) = F. Put U^σ := σ∘U (σ applied entrywise).
- 𝒞 = (C₁, …, C_N) is a multiset of nontrivial conjugacy classes.

**Nielsen class.** Ni(𝒞) is the set of tuples T = (t₁, …, t_N) ∈ G″^N such that:
- t₁⋯t_N = 1;
- ⟨t₁, …, t_N⟩ = G″;
- the multiset of the classes of the t_i is 𝒞.

**Braid action.**
- The Artin braid group B_N = π₁(Conf_N(C), D₀) acts on Ni(𝒞) by Hurwitz moves. The AL scripts use σ_i: (…, a, b, …) ↦ (…, aba⁻¹, a, …).
- Stab(T) is the stabilizer of the exact tuple T.
- Whether the action is a left or a right action only affects whether conjugation is written βγβ⁻¹ or β⁻¹γβ. Only characteristic polynomials are ever used (erratum 8 / R9).

**G″-cover** (erratum 8 / R8). This means a finite étale Galois cover X° → P¹ ∖ D with X° connected, together with a fixed isomorphism G″ ≅ Aut(X°/(P¹ ∖ D)). The term follows Romagny–Wewers §2.1, as quoted in the review (not fetched by me).

**Fine Hurwitz space 𝓗(𝒞).**
- Its points are pairs (D, (X°, ι, x)) where:
  - D ∈ Conf_N(C);
  - (X°, ι) is a G″-cover of P¹ ∖ D with local monodromy classes 𝒞 (branched exactly over D);
  - x is a point of X° over ∞ ∉ D.
- **Fiber over D₀.** Fix standard generators x₁, …, x_N of π₁(P¹ ∖ D₀, ∞). The marked cover determines the tuple (monodromy of x_i at x)_i. This gives a bijection between the fiber over D₀ and Ni(𝒞), and transport along loops in Conf_N gives the Hurwitz action.
- **Covering structure.** 𝓗(𝒞) → Conf_N(C) is a finite topological covering. By Riemann existence it is a finite étale cover of complex varieties, with a unique algebraic structure (UNVERIFIED; standard, SGA1 XII; also R–W Thm 2.1 as quoted in the review).
- **Components.** Components correspond to B_N-orbits on Ni(𝒞), and π₁(𝓗_T, T) = Stab(T). Each 𝓗_T is smooth and irreducible of dimension N.
- **Marked covers are rigid.** A marked G″-cover has no nontrivial automorphisms. An automorphism of a connected cover that commutes with G″ and fixes x is the identity. This is why the fine space is used: Z(G″) ≠ 1 in all three cases, and the unmarked space is then only coarse (review, citing R–W Cor. 2.2).

**Local system ℍ_U.**
- Over 𝓗(𝒞), ℍ_U has fiber H¹_par(P¹ ∖ D, 𝕌), where 𝕌 is the rank-u local system with monodromy U(t_i) around the i-th branch point.
- ρ_T: Stab(T) → GL(ℍ_{U,T}) is its monodromy representation. Taking the dual local system, or the inverse-transpose convention, replaces ρ_T by ρ_T^{−⊤}. This inverts all eigenvalues and leaves the hypothesis of Theorem A unchanged (§4, Remark 5).

**Computational model.**
- H¹_par = Z¹_par/B¹, where Z¹_par is the set of cocycles (u_i) ∈ U^N such that:
  - u_i ∈ Im(U(t_i) − 1) for each i;
  - the cocycle condition for the relation x₁⋯x_N = 1 holds.
- B¹ is the set of coboundaries. dim B¹ = u because U^{G″} = 0.
- A braid acts by pulling back along the induced automorphism of F_N. The new u_i are F-linear combinations of the old ones. The coefficients are noncommutative Z-polynomials in the U(t_j)^{±1}.

**Lemma 0** (PROVED). For β ∈ Stab(T), let M be the matrix of β on Z¹_par/B¹ for U, in an F-basis 𝔟. Then the matrix of β for U^σ, in the basis σ(𝔟), is σ(M).

*Proof.*
- The action on F^{uN} is an integer polynomial expression in the entries of the U(t_j)^{±1}. Applying σ entrywise to every U(t_j) applies σ to every entry of the result.
- Z¹_par and B¹ are cut out, or spanned, by F-linear data built from the same matrices, so their σ-images are the corresponding spaces for U^σ.
- A basis of a complement of B¹ in Z¹_par maps under σ to a basis of a complement for U^σ. ∎

---

## 2. The excluded object and the scope

### 2.1 Descended sources satisfying (S4_N)

Fix N ∈ {11, 12}. A **descended (S4_N)-source** for (G″, U, 𝒞) over K consists of the following.

- **(S1)** A smooth irreducible complex variety S and a family over S of Galois covers C_s → B_s ≅ P¹ with group G. "Family" means: a smooth proper family C → S, a P¹-bundle B → S, and a G-action on C over S with quotient B, étale off a relative branch divisor finite étale over S.
- **(S2)** An irreducible complex representation V of G with Q(χ_V) = K and dim H¹_par(B_s°, V) = 6, of Hodge type (3,3). This is the Weil part.
- **(S3)** A subgroup H ⊂ G and an H-representation U′, such that:
  - V = Ind_H^G U′;
  - the image of H in GL(U′) is identified with G″ and U′ with U, through an identification φ;
  - B′_s := C_s/H ≅ P¹;
  - the G″-covers C_s/ker(H → G″) → B′_s are branched at exactly N points, with Nielsen class 𝒞.
- **(S4_N)** The period map of the Weil part has image of dimension ≥ N − 3.

On φ: changing φ by an automorphism of G″ is covered by Remark 4 with κ = id. By the review's [INFERENCE] (Shephard–Todd uniqueness, not fetched), every faithful reflection-type U′ of these groups has the form U∘φ.

**Inputs.**
- **(I1) Shapiro.** H¹_par(B°, V) ≅ H¹_par(B′°, U) as variations of Hodge structure over S, and the period map factors through the Hurwitz space of (B′, U).
  - CITED: rStation 115 §2.2, quoting "[1, Lemma 2.3] (Shapiro.) If V = Ind_H^G U and B′ = C/H, then H¹_par(B°, V) = H¹_par(B′°, U) as variations of Hodge structure, and the period map factors through the Hurwitz space of (B′, U)." [1] is rStation 75 v2, which I did not fetch.
  - Mathematically, the isomorphism is Shapiro's lemma for the finite-index subgroup π₁(B′°) ⊂ π₁(B°) (after deleting the full branch locus), applied fiberwise and compatible with parallel transport. I regard it as standard.
- **(I2) Twist.** χ_{V^σ} = σ∘χ_V = χ_V because χ_V is K-valued and σ|_K = id. So there is a G-isomorphism V → V^σ. It induces an isomorphism of the associated local systems on the total space of the family, hence a flat isomorphism H¹_par(B°, V) ≅ H¹_par(B°, V^σ) over S. PROVED (elementary). This is the same step as in rStation 115, proof of Cor. 4.3 (CITED): "As χ_V has values in K, V^σ ≅ V, and this G-isomorphism induces a flat isomorphism of complex variations …".

**Lemma 1** (PROVED). Over S, H¹_par(B′°, U) ≅ H¹_par(B′°, U^σ) as complex local systems.

*Proof.* Apply (I1) to V and to V^σ = Ind_H^G (U′)^σ (same H, same B′), and compose with (I2). ∎

On review item 4.1 (outer twists): Lemma 1 is one specific flat isomorphism over the same points of S. Rewriting ℍ_{U^σ} as α*ℍ_U for an automorphism α with U∘α ≅ U^σ rewrites this same isomorphism; it does not weaken it. No evasion arises.

### 2.2 rStation 115's hypotheses (CITED)

From rStation 115 §2.1 (fetched; quoted verbatim):
- "(H1) A Hurwitz family of G-covers π_t: C_t → B_t of a curve of genus γ, branched at N points."
- "(H2) An irreducible complex representation V of G of dimension u with Q(χ_V) = K imaginary quadratic, realized over K, with dim H¹_par(B°, V) = 2m and Hodge numbers (m, m)."
- "(H3) The period map of H_t has image of dimension ≥ m² − 1."

Here m = 3, so (H3) means ≥ 8. rStation 115 Thm 3 (claim) says that, under (H3) with non-Galois descent, γ′ = 0, N′ ∈ {11, 12}, and (G″, U, K) is on its list (a)–(f). Our three N′ = 12 configurations are:
- (a) G₂₇ with 12 reflections;
- (b)(I) W(H₄)·μ₄ with [L, L, R¹⁰];
- (c)(I) W(H₄)·μ₃ with [L₄, L₅, R¹⁰].

### 2.3 Precise scope (erratum 1 / R1; erratum 6 / R6)

(S1)–(S3) match (H1)–(H2) together with rStation 115's Shapiro reduction, in two directions:
- (S2) omits "realized over K", so (S2) is weaker and the exclusion covers more.
- (S1) adds B ≅ P¹ and γ′ = 0. This is harmless: rStation 115 Thm 3 forces γ′ = 0, and B′ ≅ P¹ is what is used.

The relation between (S4_N) and (H3) is as follows.

| N′ | (S4_N) | relation to (H3) (≥ 8) | covered by Theorem A_N |
|---|---|---|---|
| 12 | ≥ 9 = full 9-dim domain of K-Weil sixfolds | **strictly stronger** | only full-domain sources. Divisorial sources (image exactly 8) are **not covered**. |
| 11 | ≥ 8 | **equal** (and ≤ 8 is automatic: the period map factors through an 8-dimensional moduli space) | all (H3)-sources |

Supporting citations:
- rStation 115 §6 (CITED) says for N′ = 12: "The period image may be a divisor in a 9-dimensional Hurwitz space, and the question is whether a divisor can carry the twist. … we do not have one here."
- For N′ = 11, the same section says: "dim 𝓜_{0,11} = 8 = m² − 1, so the source dominates a component 𝓗 of the Hurwitz space."

**GAP (structural, for the programme; not a gap in Theorem A).** Divisorial N′ = 12 sources are untouched. For them the image of π₁ need not have finite index (rStation 115 §1, CITED: "divisors in the moduli of pairs, where the image of π₁ need not have finite index"). Lemma 2(iv) and Lemma 4 then fail, and the method gives nothing.

---

## 3. Reduction to a component of the fine Hurwitz space

**Lemma 2** (PROVED). Let a descended (S4_N)-source exist, N ∈ {11, 12}. Then there are:
- a smooth irreducible variety W with a morphism q: W → S;
- an algebraic morphism f: W → 𝓗(𝒞);

such that:
- (a) f(W) is Zariski-dense in one component 𝓗₀ of 𝓗(𝒞);
- (b) f*ℍ_U ≅ f*ℍ_{U^σ} as complex local systems on W;
- (c) f_*π₁(W, w) has finite index in π₁(𝓗₀, f(w)), for every w ∈ W.

*Proof.*

**(i) Normalizations.** Each step replaces the current base by a smooth irreducible variety with a morphism to the previous base. Every local-system isomorphism pulls back.
1. Put S₁ := a dense open subset of S over which the relative branch divisor of the G″-covers C/ker → B′ is finite étale of degree N.
2. Pass to a finite étale cover S₂ → S₁ (one irreducible component) on which the N branch points are individually labelled. The P¹-bundle B′ then has N ≥ 3 disjoint sections, and is therefore trivial. Fix B′ ≅ P¹ × S₂.
3. Put W₃ := {(s, g) ∈ S₂ × PGL₂(C) : g(∞) ∉ D_s}, a dense open subset. Over W₃, re-coordinatize by g⁻¹, so that ∞ is not a branch point. W₃ is irreducible, being open in an irreducible variety.
4. Over W₃ the G″-cover restricted to the fiber over ∞ is a finite étale W₃-scheme of degree |G″|. Let W be an irreducible component of it, with its smooth locus taken. A point of W is (s, g, x) with x a point over ∞.

**(ii) f is an algebraic morphism into the fine space** (erratum 2 / R2).
- The branch-locus map b: W → Conf_N(C) is a morphism: it is the classifying map of the finite étale degree-N divisor D ⊂ A¹ × W.
- P := W ×_{Conf_N} 𝓗(𝒞) → W is finite étale, being a base change of one, so P is a variety.
- Define s: W → P by w ↦ (w, (X°_w, ι_w, x_w)). This is a set-theoretic section, by the definition of the fiber of 𝓗 over b(w).
- **s is continuous.** The family X° → (P¹ × W) ∖ D is finite étale, hence a topological covering. Over a contractible neighborhood Ω of w the triple (D_{w′}, X°_{w′}, x_{w′}) is therefore topologically constant up to isotopy. The marked monodromy tuple, read in generators transported over Ω, is locally constant. This tuple is exactly the local coordinate of P over Ω in the discrete fiber Ni(𝒞).
- **s is algebraic.** s(W) is open, because s is a continuous section of a covering map. It is also closed, being the image of a section of a separated map, and it is connected. So s(W) is a connected component P₀ of P. Then P₀ → W is finite étale of degree 1, i.e. an isomorphism of varieties, and s is its inverse.
- f := pr₂∘s is therefore algebraic. In particular f is defined on all of W, so the PGL₂ and marking steps do land in the *fine* space.

**(iii) Dimension count** (common to N = 11 and N = 12).
- Let Ψ be the period map of ℍ_U on 𝓗(𝒞): the VHS on ℍ_U comes from H¹ of the covers. By (I1), the period map Φ of the source pulled back to W equals Ψ∘f.
- For fixed (s, x) and varying g in a small open set of PGL₂, the points f(s, g, x′) form a 3-dimensional family. Here x′ is the transported marking. The family is 3-dimensional because the stabilizer in PGL₂ of a configuration of N ≥ 3 points is finite.
- These points are mutually isomorphic covers of P¹ (via g), so Ψ is constant along them.
- So at a general smooth point y of the closure of f(W), T_y f(W) contains a 3-dimensional subspace killed by dΨ. Hence
  rank dΦ ≤ rank(dΨ|_{T f(W)}) ≤ dim f(W) − 3.
- With (S4_N): dim f(W) ≥ (N − 3) + 3 = N.
- f(W) is irreducible (W is irreducible) and lies in one component 𝓗₀, which is irreducible of dimension N. So f(W) is dense in 𝓗₀. This proves (a).

No coarse moduli space is needed. This replaces AM-1 Lemma 2(i) and (iii), and the parameters 9, 12 / 8, 11 enter only through N − 3.

**(iv) Local systems.** The G″-covers over W are pulled back from those over S, up to the coordinate change g⁻¹, which is a homeomorphism of each fiber pair (P¹, D). So f*ℍ_U and f*ℍ_{U^σ} are the pull-backs under W → S of the two sides of Lemma 1. This proves (b).

**(v) Finite index** (c). This uses the multisection route of rStation 115 §4.2 Step 2 rather than generic topological triviality.
- *Multisection.* Let e = dim W ≥ N. The generic fiber W_η of f: W → 𝓗₀ is a nonempty variety over k(𝓗₀), so it has a closed point, with residue field finite over k(𝓗₀). Let W′ ⊂ W be its closure. Then W′ is irreducible of dimension N, and W′ → 𝓗₀ is dominant and generically finite. (PROVED.)
- *Finite étale over an open set.* In characteristic 0 there is a dense Zariski-open O ⊂ 𝓗₀ such that W′_O := W′ ∩ f⁻¹(O) → O is finite étale of some degree δ ≥ 1. (UNVERIFIED, standard: generic finiteness, e.g. Hartshorne Ex. II.3.7, together with generic smoothness, Hartshorne III.10.7; not fetched.)
- *Topological covering.* A finite étale morphism of complex varieties is, in the classical topology, a proper local homeomorphism between locally compact Hausdorff spaces, hence a δ-sheeted covering map. W′_O is irreducible, hence connected. So f_*π₁(W′_O) has index exactly δ in π₁(O). (PROVED; standard topology.)
- *Surjectivity.* π₁(O) → π₁(𝓗₀) is surjective.
  - **CITED:** ADH, arXiv:1412.1483v2, §2, **Theorem 2.1**: for X an irreducible normal complex analytic variety of dimension n ≥ 2, "for any proper closed analytic subset A ⊂ X, there is a surjection π₁(X ∖ A) → π₁(X) induced by the inclusion."
  - It applies here: 𝓗₀ is smooth, hence normal, of dimension N ≥ 11, and A = 𝓗₀ ∖ O.
  - Since 𝓗₀ is smooth, this is also the classical fact that removing a real-codimension-≥ 2 subset does not disconnect loops.
- *Conclusion.* Since W′_O ⊂ W, the image f_*π₁(W) contains a subgroup of index ≤ δ in π₁(𝓗₀). Basepoints are compared by paths in W, which is connected; see Lemma 3. So (c) holds.

**Cross-check (algebraic π₁).** Kollár, arXiv:math/0203174, **Lemma 11** (CITED): for a dominant morphism of geometrically irreducible normal varieties over an algebraically closed field, the image of π₁ (étale) is a finite-index closed subgroup. Its **Lemma 8** gives the étale analogue of ADH 2.1. These concern profinite completions. A finite-index profinite image does not by itself give finite index in the topological π₁, which is why the topological argument above is used.

**Alternative.** One could use generic topological triviality, i.e. that f is a locally trivial fibration over a dense Zariski-open subset. This is Verdier 1976, *Invent. Math.* 36, Cor. 5.1, which I did not fetch: **UNVERIFIED**. The multisection route avoids it, and nothing in this note depends on it. ∎

**Lemma 3** (PROVED; erratum 3 / R3, basepoints). Let T ∈ 𝓗₀ and identify π₁(𝓗₀, T) = Stab(T). Then there is a finite-index subgroup Γ′ ⊂ Stab(T) with
  ρ_T^U|_{Γ′} ≅ ρ_T^{U^σ}|_{Γ′} ≅ σ∘ρ_T^U|_{Γ′} as complex representations of Γ′,
where the last isomorphism is in a σ-transformed basis (Lemma 0).

*Proof.*
- **Basepoint.** f⁻¹(T) may be empty, since f is only dominant. Pick w ∈ W, put T₁ := f(w) ∈ 𝓗₀, and pick a path c in 𝓗₀ from T₁ to T. Put Γ′ := c⁻¹·f_*π₁(W, w)·c ⊂ π₁(𝓗₀, T). This is the transport of f_*π₁(W, w) along c, and it has finite index by Lemma 2(c).
- **Isomorphism at w.** The isomorphism of Lemma 2(b), restricted to the fiber over w, intertwines the monodromy of f*ℍ_U and of f*ℍ_{U^σ} under π₁(W, w). Both act through f_*, so ρ_{T₁}^U ≅ ρ_{T₁}^{U^σ} on f_*π₁(W, w).
- **Transport to T.** Parallel transport along c in ℍ_U and in ℍ_{U^σ} conjugates ρ_{T₁}(·) into ρ_T(c⁻¹ · c), simultaneously for both local systems. So the isomorphism transfers to Γ′ at T.
- **Lemma 0.** It identifies ρ_T^{U^σ} = σ∘ρ_T^U in matched bases.
- **Independence of choices.** Other choices of w or c conjugate Γ′ inside Stab(T) and change both sides by the same inner conjugation. The same holds for the inverse-transpose or right-action conventions, which are applied to both sides alike. ∎

**Lemma 4** (PROVED). If Γ′ ⊂ Γ has finite index and γ ∈ Γ, then γⁿ ∈ Γ′ for some n ≥ 1.

*Proof.* The cosets γᵏΓ′ (k ≥ 0) are finitely many. So γᵃΓ′ = γᵇΓ′ for some a < b, and then γ^{b−a} ∈ Γ′. ∎

---

## 4. The criterion

**Definition** (with erratum 4 / R4). For M ∈ GL_r(F), let Q(M) be the monic factor of charpoly(M) whose roots (with multiplicity) are the roots of unity among the eigenvalues. Put P₀(M) := charpoly(M)/Q(M).

**P₀(M) ∈ F[x].** The multiset of root-of-unity eigenvalues is stable under Gal(F̄/F), so Q(M) ∈ F[x]. Since σ (and σ⁻¹) preserve roots of unity, P₀(σ(M)) = σ(P₀(M)), which depends only on σ|_F. (PROVED)

**Theorem A_N** (PROVED; N ∈ {11, 12}). Let T ∈ Ni(𝒞), γ ∈ Stab(T), M := ρ_T^U(γ) and P₀ := P₀(M). Assume:
1. P₀ ≠ 1;
2. for some root λ of P₀ (in particular, if for every root λ), and every root μ of σ(P₀), the ratio μ/λ is not a root of unity.

Then no descended (S4_N)-source for (G″, U, 𝒞) over K has 𝓗₀ = 𝓗_T in Lemma 2.

*Proof.*
- Suppose there is such a source. Lemma 3 gives Γ′ ⊂ Stab(T) of finite index, and Lemma 4 gives n ≥ 1 with γⁿ ∈ Γ′.
- By Lemma 3, Mⁿ is conjugate to σ(M)ⁿ, so the multisets {λⁿ} and {μⁿ} of nth powers of eigenvalues agree.
- Take λ as in hypothesis 2. Then λⁿ is not a root of unity, so λⁿ = μⁿ for some eigenvalue μ of σ(M) that is not a root of unity. Hence μ is a root of σ(P₀).
- Then (μ/λ)ⁿ = 1, contradicting hypothesis 2. ∎

The proof of Theorem A_11 is literally the same. The only N-dependence is in Lemma 2(iii), which needs (S4_N) with threshold N − 3. Erratum 6 / R6 is resolved by this parallel statement. The five AL-2 (b)(II)/(III) certificates (N′ = 11) are instances of Theorem A_11. Their tuples and matrices are AL records, not re-checked here.

**Remarks** (all PROVED).
1. *Any power.* Only some γⁿ ∈ Γ′ is used, so the result is independent of the index and of the choice of W′.
2. *Component invariance* (erratum 8 / R9).
   - For T′ = βT, the element γ′ := βγβ⁻¹ (left action; β⁻¹γβ for a right action) lies in Stab(T′).
   - ρ_{T′}(γ′) is conjugate to ρ_T(γ) by parallel transport, so it has the same characteristic polynomial.
   - The hypothesis depends only on charpoly(M). Hence it is a property of the pair (component, conjugacy class in π₁).
3. *Simultaneous conjugation.*
   - gTg⁻¹ is the same cover with the marking moved, and Stab(gTg⁻¹) = Stab(T), since the braid action commutes with Inn(G″).
   - The intertwiner u ↦ U(g)·u∘(conj) preserves Z¹_par and B¹, so the characteristic polynomials agree.
   - Components of the inner Hurwitz space are the Inn-orbits of fine components. So Theorem A_N holds verbatim for inner components (review §4.2).
4. *Automorphisms* (erratum 9 / R11).
   - Let α ∈ Aut(G″) satisfy α(𝒞) = 𝒞 and U∘α ≅ U^κ for some κ ∈ Aut(C) whose restriction to F commutes with σ|_F. This is automatic here, since F/Q is biquadratic, hence abelian.
   - Then ρ^U_{α(T)} ≅ κ(ρ^U_T). κ maps the roots of P₀ and of σP₀ to those of κP₀ and of σκP₀, and preserves roots of unity, so the hypothesis transfers to α(T).
   - **Both** conditions α(𝒞) = 𝒞 and U∘α ≅ U^κ must be verified for each α used to merge components. Status of the second condition, per the review:
     - for G₂₇ an α with κ = σ exists (COMPUTED by the reviewer);
     - for W(H₄)·μ₄ and W(H₄)·μ₃ it is UNVERIFIED unless checked in AM-2/AM-3.
5. *Duality.* With ρ^{−⊤} all eigenvalues invert and all ratios μ/λ invert, so hypotheses 1 and 2 are unchanged. This covers the V^∨ convention of rStation 75 (review §4.4).

---

## 5. The two tests

**Corollary B1** (PROVED; erratum 5 / R5). Let P₀(M) = x² − τx + 1 with τ ∈ Q(√5), viewed in R via the fixed embedding. Assume
  |τ| > 2 ≥ |σ(τ)|  or  |σ(τ)| > 2 ≥ |τ|.
Then hypotheses 1 and 2 of Theorem A_N hold.

*Proof.* Case 1:
- The roots of P₀ are real: λ and λ⁻¹ with |λ| > 1.
- σ(P₀) = x² − σ(τ)x + 1 has real σ(τ) with |σ(τ)| ≤ 2, so its roots μ, μ̄ = μ⁻¹ satisfy |μ| = 1.
- Hence |μ/λ^{±1}| ≠ 1, and μ/λ^{±1} is not a root of unity.

Case 2 is symmetric under exchanging σ and σ⁻¹. ∎

**Applying B1 to the AL-2 output (R5).** Assume charpoly(M) = (x − 1)⁴·(x² − τx + 1) and that one of τ, σ(τ) has absolute value > 2. Then x² − τx + 1 = P₀(M):
- If |τ| > 2, its roots are real with absolute value ≠ 1, so they are not roots of unity.
- If |σ(τ)| > 2, the roots of x² − σ(τ)x + 1 are not roots of unity, and σ⁻¹ preserves roots of unity, so the roots of x² − τx + 1 are not roots of unity either.
- The factor (x − 1)⁴ is exactly Q(M).

The boundary values are vacuous: |σ(τ)| = 2 would force σ(τ) = ±2 ∈ Q, hence τ = ±2, contradicting |τ| > 2.

**Corollary B2** (PROVED). Suppose F ⊂ Q(ζ_n) and P₀ := P₀(M) ≠ 1.
- Let C(·) denote the companion matrix. Let R(x) ∈ F[x] be the characteristic polynomial of C(σP₀) ⊗ C(P₀)⁻¹. C(P₀) is invertible, because M is invertible, so P₀(0) ≠ 0. The roots of R are the ratios μ/λ, with multiplicity. R ∈ F[x] by R4.
- Let 𝒩(x) := ∏_{κ ∈ Gal(Q(ζ_n)/Q)} κ(R)(x). This lies in Q[x], being Galois-invariant.

If 𝒩 has no cyclotomic irreducible factor over Q, then hypotheses 1 and 2 hold.

*Proof.*
- If μ/λ = ζ is a root of unity of order m, then ζ is a root of R, hence of 𝒩.
- So Φ_m, the minimal polynomial of ζ over Q, divides 𝒩, a contradiction.

**Search bound.** φ(k) ≥ √(k/2) (review §3.3, PROVED there). So a cyclotomic factor of degree D has k ≤ 2D². ∎

**Reporting note** (erratum 7 / R10). In the AL-3 output, "irreducible factors" counts distinct factors. There each R already lies in Q[x], so 𝒩 = R^{[Q(ζ₁₅):Q]} = R⁸. This does not affect B2.

**How the AL certificates instantiate B1/B2.** This is unchanged from AM-1 §5 and was recomputed exactly in the review §3:
- AL-2 (Q(√−5), G″ = W(H₄)·μ₄): γ is a product of two conjugated transvection loops in Stab(T); the test is B1.
- AL-3 (Q(√−15), G″ = G₂₇ or W(H₄)·μ₃, n = 15, σ = (ζ₁₅ ↦ ζ₁₅²)): γ = T_A^{o_A}·T_B^{o_B} (full twists); the test is B2.

For AL-2, M₁M₂ is ρ of γ₁γ₂ or of γ₂γ₁, and these two products are conjugate. The script-level correctness of the matrices is outside this note.

---

## 6. Assembling: Corollary C

**Corollary C** (PROVED, conditional on its inputs). Fix N ∈ {11, 12} and a datum (G″, U, 𝒞). Suppose every B_N-orbit on Ni(𝒞) contains a tuple satisfying the hypothesis of Theorem A_N. Alternatively, suppose every orbit is mapped to such an orbit by simultaneous conjugation (Remark 3) or by an automorphism α satisfying both checks of Remark 4. Then no descended (S4_N)-source exists for that datum.

*Proof.* Lemma 2 produces a component 𝓗₀ for any source. That component carries a certificate, directly or through the merge. Theorem A_N, transported by Remarks 2–4, excludes it. ∎

**How Corollary C gives Proposition AM.**
- Corollary C with N = 12 and the one-component results of AM-2/AM-3 (not reviewed by me) yields Proposition AM for (a), (b)(I) and (c)(I), in the full-domain sense of §2.3.
- If the one-component proofs use automorphisms to merge components, the R11 checks are required for the W(H₄) groups.
- The completeness of the list (a)–(c) rests on rStation 115 Thm 3 (an unrefereed claim).

**Record correction** (erratum 7 / R7). AL-2's phrase "rules out the flat isomorphism that a descended K-Weil source requires" means: *a dominant (full-domain) descended source, on the listed components*.

---

## 7. Changelog: errata and review items → resolution in v2

| AM-1 erratum | review item | issue | resolved in v2 |
|---|---|---|---|
| 1 | R1 | (S4) ≥ 9 is a strengthening of rStation 115 (H3) ≥ 8; divisorial N′ = 12 case open | §0 scope, §2.2 (verbatim H1–H3), §2.3 table + structural GAP |
| 2 | R2 | f must be an algebraic morphism into the *fine* space | §1 (marked covers rigid), Lemma 2(i) steps 1–4, Lemma 2(ii) (section of the finite étale fiber product, degree-1 component ⇒ isomorphism) |
| 3 | R3 | f⁻¹(T) may be empty; basepoint | Lemma 3, "Basepoint" step (path c, Γ′ := c⁻¹ f_*π₁ c) |
| 4 | R4 | P₀ ∈ F[x] | §4 Definition |
| 5 | R5 | x² − τx + 1 is P₀ in AL-2 usage | §5, paragraph after B1 (including the |σ(τ)| = 2 boundary) |
| 6 | R6 | N′ = 11 variant | Theorem A_N stated for N ∈ {11, 12}; the only N-dependence is Lemma 2(iii) with threshold N − 3; §2.3 shows (S4_11) = (H3) |
| 7 | R7, R10 | AL wording: "dominant" sources; "distinct" irreducible factors, 𝒩 = R⁸ | §6 record correction; §5 reporting note |
| 8 | R8, R9 | "G″-cover" means a fixed isomorphism G″ ≅ Aut; βγβ⁻¹ vs β⁻¹γβ | §1 definitions; Remark 2 |
| 9 | R11 | automorphism merges need α(𝒞) = 𝒞 *and* U∘α ≅ U^κ | Remark 4; Corollary C hypothesis |
| — | Lemma 2(iv) citations (review: "standard but UNVERIFIED") | finite index of π₁-image | Lemma 2(v): multisection route; π₁-surjectivity CITED from ADH Thm 2.1; generic topological triviality (Verdier) no longer used and marked UNVERIFIED; Kollár Lemma 11 as algebraic cross-check |
| — | AM-1 Lemma 2(i), (iii) (coarse space 𝓜) | dimension count | Lemma 2(iii): direct rank argument via PGL₂-orbits, no coarse moduli needed |
| — | review §4.1 (outer twists), §4.4 (duality, Schur index, realized over K) | loopholes | §2.1 paragraph after Lemma 1; Remark 5; §2.3 ((S2) is weaker than (H2)) |
| — | review: hypothesis 2 stronger than needed | one λ suffices | Theorem A_N hypothesis 2 phrased "for some root λ" |

---

## 8. Verdict table

| item | status | confidence |
|---|---|---|
| Lemma 0 (σ-equivariance of the cocycle model) | PROVED | 0.97 |
| Lemma 1 (flat U ≅ U^σ over S) | PROVED from (I1) (CITED as a claim of rStation 115/75; Shapiro, standard) and (I2) (elementary) | 0.93 |
| Lemma 2(i)–(ii): algebraic f into the fine space (R2) | PROVED; algebraic structure on 𝓗(𝒞) via Riemann existence is UNVERIFIED-citation (standard) | 0.92 |
| Lemma 2(iii): dimension count, N = 12 and N = 11 | PROVED | 0.92 |
| Lemma 2(v): finite index | PROVED; π₁-surjectivity CITED (ADH Thm 2.1); generic finite-étaleness is UNVERIFIED-citation (standard) | 0.93 |
| Lemma 3 with basepoint (R3) | PROVED | 0.96 |
| Theorem A_12 (full domain) | PROVED | 0.91 |
| Theorem A_11 (= (H3) for N′ = 11) | PROVED (unreviewed) | 0.90 |
| Corollary B1 and its AL-2 instantiation step (R5) | PROVED | 0.97 |
| Corollary B2 | PROVED | 0.96 |
| Corollary C (assembly) | PROVED, conditional on AM-2/AM-3 component counts and the R11 checks | 0.88 |
| Scope: excludes all rStation 115 (H3)-sources at N′ = 12 | FALSE as a claim; only full-domain sources are excluded; the divisorial case is a structural GAP | 0.97 |
| Generic topological triviality (Verdier) | UNVERIFIED (not fetched; no longer used) | — |

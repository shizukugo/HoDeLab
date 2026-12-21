# AN5 · Method 1 (boundary / limiting-MHS test) for divisors in case (a): G₂₇, 12 reflections, K = Q(√−15)

**Phase AN, worker AN-5 (ANbBoundary), 2026-12-21.** This note proves no case of the Hodge conjecture, and it does **not** close case AN-b. It sets up the boundary method for an 8-dimensional divisor D in the unique 9-dimensional Hurwitz component 𝓗 of rStation 115 Thm 3 (a). It then enumerates every boundary type exactly, and proves a conditional exclusion statement (Theorem 5.4) that covers only part of the boundary. The residual cases are listed precisely in §6.

Labels:
- **PROVED**: internal argument given here, not reviewed;
- **COMPUTED**: exact output of `research/experiments/an5-divisor-boundary.py`, saved as `research/experiments/an5-divisor-boundary.out`;
- **CITED**: fetched in this run, with the location given;
- **UNVERIFIED**, **GAP**, **CONDITIONAL**: as named.

## 0. Verdict

| item | status |
|---|---|
| D̄ ∩ ∂ ≠ ∅ and pure of dimension 7 | PROVED from CITED inputs (§1) |
| ψ extends to an isomorphism of limiting MHS: Gr₁ = H¹_par of the two bubble pieces, dim Gr₀ = dim Gr₂ = r | PROVED from CITED inputs (§2) |
| All boundary types of Ni(a) | COMPUTED, exhaustive: 2 733 fine types for k = \|I\| ∈ [2, 10] (§3) |
| Hodge-incompatible types (piecewise, swap allowed) | COMPUTED: 20 fine types; g_I lies in one of the 8 classes with a ζ₃-twisted spectrum; k ∈ {4, 5, 7, 8} (§3.3) |
| Hodge test on the whole of Gr₁ | vacuous: h^{1,0}(Gr₁) = 3 − r on both sides (PROVED, §2.3) |
| "Silent" types: no piece can carry an eigenvalue obstruction | COMPUTED: 1 660 of 2 733 fine types (§3.4) |
| Active pieces with a B2 certificate on one explicit stabilizer braid | COMPUTED: 136 of 155 active piece types (§4) |
| Eigenvalue-cancellation criterion for a 7-dimensional stratum S (Theorem 5.4) | PROVED; its application is COMPUTED, with piece-component coverage UNVERIFIED |
| **Does the induction close?** | **No.** Residual: (R1) pair-collision strata, which recurse into 7-dimensional loci in the N′ = 11 spaces; (R2) product strata D_X × Y; (R3) all silent types, including types with a pure limit (r = 0) where Gr₁(U) ≅ Gr₁(U^σ) holds on the whole stratum; (R4) 19 uncertified active pieces; (R5) component coverage of the pieces (§6) |
| Method 2: boundary unipotents alone | **does not close.** Local boundary monodromy is abelian and quasi-unipotent, so B2 cannot fire on it, and its unipotent parts have equal Jordan type on both sides. Non-commuting boundary elements need paths in D, which we do not know (§7) |

**What is proved, in one sentence (Theorem 5.4 + §3).** Let D ⊂ 𝓗 be an irreducible 8-dimensional subvariety carrying a flat Hodge-compatible ψ. Then every 7-dimensional component S of D̄ ∩ ∂ has a boundary type τ (one of the 2 733 in `.out` Table D1), and S is excluded in two situations:
1. τ is ONE-ACTIVE or TWO-ACTIVE, S dominates the piece-Hurwitz component of a certified active piece X, and every other non-silent piece of τ is constant along S, or has its eigenvalue multiset stable under σ along S;
2. τ is INCOMPATIBLE and S dominates the certified 7- or 8-point piece.

The component condition in both cases is UNVERIFIED (§4.2). No other S is excluded.

## 1. Setup: D̄ meets the boundary in pure codimension 1

**Spaces.**
- 𝓗 is the unique component of the (inner) Hurwitz space of class (a): G₂₇, 12 reflections. It is unique by AM-2 Theorem A (`research/notes/am2-q15-components.md` §3.4).
- 𝓗 → M_{0,12}/S₁₂ is finite étale; dim 𝓗 = 9.
- 𝓗̄ is the normalization of the closure of 𝓗 in the stack of admissible G-covers, i.e. balanced twisted stable maps B^{bal}_{0,12}(G).
- **CITED** (Abramovich–Corti–Vistoli, *Twisted bundles and admissible covers*, arXiv:math/0106211v1, **Corollary 3.0.5**): "The morphism B^{bal}_{g,n}(G) → M̄_{g,n} is flat, proper and quasi-finite."

**Lemma 1.1** (PROVED from the citation). Let D ⊂ 𝓗 be closed and irreducible of dimension 8, and let D̄ be its closure in 𝓗̄. Then D̄ ∩ ∂𝓗̄ ≠ ∅, and every irreducible component of D̄ ∩ ∂𝓗̄ has dimension 7.

*Proof.*
- Let φ: 𝓗̄ → M̄_{0,12}/S₁₂ be the composite. By ACV Cor. 3.0.5 it is proper and quasi-finite, hence finite.
- ∂𝓗̄ = φ⁻¹(∂M̄_{0,12}/S₁₂) set-theoretically. The boundary of M̄_{0,12} is a Cartier divisor (normal crossings), so ∂𝓗̄ is locally cut out by one equation on 𝓗̄ (on a finite étale atlas).
- D̄ is proper of dimension 8, and φ(D̄) is a closed 8-dimensional subvariety of the projective M̄_{0,12}/S₁₂.
- M_{0,12} is affine (it is a complement of a hyperplane arrangement in A⁹), so its finite quotient M_{0,12}/S₁₂ is affine too. A proper subvariety of positive dimension cannot lie in an affine variety. Hence φ(D̄) meets the boundary, and so does D̄.
- By Krull's principal ideal theorem, every component of D̄ ∩ (one local equation) has codimension ≤ 1 in D̄. It has codimension exactly 1, because D̄ ⊄ ∂ (D ⊂ 𝓗). ∎

**Boundary divisors.** A boundary divisor of M̄_{0,12} is Δ_I = {I | I^c} with 2 ≤ |I| ≤ 10, where Δ_I = Δ_{I^c}.
- Above Δ_I, an admissible cover has two bubbles.
- Bubble A carries the points of I and a node point. Bubble B carries I^c and the node point.
- The local monodromy at the node is g_I = ∏_{i∈I} t_i (for a consecutive block in a braid-equivalent tuple) on A, and g_I⁻¹ on B. In the code's convention A = (t₁, …, t_k, g⁻¹) and B = (g, t_{k+1}, …, t₁₂).
- Every pair (tuple, subset I) is braid-equivalent to a pair in which I is a consecutive block.
- If g_I = 1, the node is unramified, and the two bubbles carry k and 12 − k branch points plus one unramified marked point.

So a boundary type is the pair (piece A, piece B) up to simultaneous conjugation.

## 2. Limiting MHS at a generic point of S (PROVED from CITED inputs)

### 2.1 Sources

- **CITED** (D. Arapura, *Introduction to limit mixed Hodge structures*, §2): for a nodal curve Y with normalization Ỹ and dual graph Γ, W₀H¹(Y) = ker π* ≅ H¹(Γ) and Gr^W_1 H¹(Y) = H¹(Ỹ).
- **CITED** (same notes, §4, **Theorem 4.1 (Schmid)** and **Theorem 4.2 (Steenbrink)**): the nearby cohomology H¹(X_t) of a semistable degeneration carries the limit MHS, its weight filtration is the monodromy filtration of N, and M₁H¹_lim = H¹(Y) as MHS.

### 2.2 Statement

Let p be a general point of a 7-dimensional component S of D̄ ∩ Δ_I, and let ν: Δ → D̄ be a disc with ν(0) = p and ν(Δ*) ⊂ D.
- Pull back the universal admissible cover and base-change ν so that the family of G-curves C_t → P¹_t becomes semistable.
- After resolving the A_n-points of the total space, the special fibre is the admissible cover with chains of rational curves inserted at the nodes. These chains change neither the normalization's H¹ nor H¹ of the dual graph.

Write ℍ_U = H¹_par(U) ≅ Hom_G(U^∨, H¹(C_t)), the U-isotypic part. Then:

**Proposition 2.2** (PROVED from the CITED statements, applied G-equivariantly and followed by taking U-isotypic parts).
1. **Weight filtration.** ℍ_U carries a limit MHS with weights 0, 1, 2 and N² = 0.
2. **Gr₁.** Let J_A = ⟨t_i : i ∈ I⟩, J_B = ⟨t_i : i ∉ I⟩, and let ⟨g⟩ = ⟨g_I⟩. Then
   Gr^W_1 ℍ_U ≅ H¹_par(A; U|J_A) ⊕ H¹_par(B; U|J_B)
   as polarized Hodge structures. Here H¹_par(A; ·) is parabolic cohomology on bubble A with local monodromies (t_i)_{i∈I} and g_I⁻¹. The node point is a branch point when g_I ≠ 1, and is omitted when g_I = 1.
   *Reason.* The normalization of the special fibre is G ×_{J_A} C_A ⊔ G ×_{J_B} C_B, and Hom_G(U^∨, H¹(G ×_J C)) = H¹_par(U|J) by Shapiro.
3. **Gr₀ and Gr₂.** Gr^W_0 ℍ_U = Hom_G(U^∨, H¹(Γ)) ⊗ C. The dual graph has vertex sets G/J_A ⊔ G/J_B and edge set G/⟨g⟩, and U^G = 0. Hence
   r := dim Gr₀ = dim Gr₂ = dim U^{⟨g⟩} − dim U^{J_A} − dim U^{J_B}.
   Gr₀ is of type (0, 0) and N: Gr₂ ⥲ Gr₀(−1) has rank r.
   The kernel of g_I − 1 matters only through r: r > 0 iff the node fixes a vector that is not fixed by either piece group.
4. **Functoriality of ψ.** ψ is flat on ν(Δ*), so it commutes with the local monodromy T, hence with T_u and N. ψ is an isomorphism of VHS, so it carries F^•_lim to F^•_lim (nilpotent-orbit functoriality, Schmid). Hence ψ induces an isomorphism of limit MHS ℍ_U,lim ≅ ℍ_{U^σ},lim, and so isomorphisms Gr_k(ψ) for k = 0, 1, 2.
5. **Over the stratum.** As p moves in S, Gr₁ is the VHS V_A ⊕ V_B pulled back from the product of the piece Hurwitz spaces. Gr₁(ψ) is a flat isomorphism over S of
   V_A(U) ⊕ V_B(U) ≅ V_A(U^σ) ⊕ V_B(U^σ)
   with respect to π₁(S): a loop in S is pushed off into D near S.

The script asserts the identity 6 = dim Gr₁ + 2r on every one of the 2 733 types, for both U and U^σ (COMPUTED).

### 2.3 The total Hodge test is vacuous (PROVED)

The limit has h^{1,0}_lim = 3. Gr₂ is of type (1, 1) and Gr₀ of type (0, 0), so h^{1,0}(Gr₁) = 3 − r for U and for U^σ alike. Any Hodge-number obstruction must therefore separate Gr₁ into pieces. §3 does this piece by piece, and §5 replaces the separation hypothesis by an eigenvalue argument.

## 3. Enumeration of boundary types (COMPUTED)

### 3.1 Method

**GAP export (part E).** GAP builds G₂₇ exactly as in AM-2, together with χ_U and χ_{U^σ} = GaloisCyc(χ_U, 17). The script checks that σ fixes √−15 and moves √5, and that GaloisCyc(·, 17) = GaloisCyc(·, 47), so the choice of lift to Q(ζ₆₀) is irrelevant.

GAP then computes:
- **reflection subgroups:** all **494** reflection subgroups J, in **18** conjugacy classes;
- **constituents:** for each J, the non-trivial constituents ψ of U|J and their exponents on every element. Every constituent has multiplicity 1, so each reflection of J lies in exactly one ψ;
- **σ-symmetry of J:** whether χ_U|J = χ_{U^σ}|J.

The σ-symmetric classes are C2, C2², both C2³, D8, C2×D8, both S3, both S4, and both C2×S4. The asymmetric classes are D10, both C2×A5, G(3,3,3) = ((C3×C3):C3):C2, and G₂₇.

**Exhaustive DP (part D).** The DP computes the exact set of states (J = ⟨block⟩, product p, constituent counts c) for blocks of m = 1, …, 10 reflections.
- A boundary type with |I| = k is a pair (state of length k with product g, state of length 12 − k with product g⁻¹).
- The two groups must jointly generate G₂₇. This is tested exactly: the union generates G₂₇ iff no proper reflection subgroup contains both.

**Hodge numbers.** They come from Chevalley–Weil on each constituent ψ, which has no invariants (CW as quoted in rStation 115 §2.2, CITED):
h^{1,0} = c_ψ/2 + Σα(node on ψ) − dim ψ, h^{0,1} = c_ψ/2 + Σ_{α≠0}(1 − α) − dim ψ.
The script asserts integrality and non-negativity of these numbers.

### 3.2 Counts

**Totals.** 2 733 fine types, where a fine type is (k, class of g_I, classes of J_A and J_B, constituentwise Hodge numbers for U and U^σ, r).

**Symmetry.** The table for k is the table for 12 − k with the pieces exchanged (asserted).

The DP reachable-state counts are in `.out` §D.

| k | INCOMPATIBLE | SILENT | ONE-ACTIVE | TWO-ACTIVE |
|---|---|---|---|---|
| 2 | 0 | 12 | 14 | 0 |
| 3 | 0 | 78 | 60 | 0 |
| 4 | 8 | 248 | 124 | 2 |
| 5 | 2 | 295 | 168 | 46 |
| 6 | 0 | 394 | 166 | 59 |
| 7 | 2 | 295 | 168 | 46 |
| 8 | 8 | 248 | 124 | 2 |
| 9 | 0 | 78 | 60 | 0 |
| 10 | 0 | 12 | 14 | 0 |

### 3.3 Hodge-compatibility with a twist

**Definitions.** A type is *compatible* if {(h^{1,0}, h^{0,1})(A), (·)(B)} agree for U and U^σ as multisets, i.e. the two pieces may be swapped. The constituentwise refinement gives the same split.

**Incompatible types (COMPUTED).** Exactly 20 fine types are incompatible, at (k, g-class) ∈ {4, 8} × {c2, c4, c8, c10, c18, c20} and {5, 7} × {c3, c5}. The classes have:

| class | order | exponents |
|---|---|---|
| c2, c4 | 3 | (⅔, ⅔, ⅔), (⅓, ⅓, ⅓): the scalars ω^{±1} |
| c3, c5 | 6 | (⅙, ⅙, ⅙), (⅚, ⅚, ⅚): the scalars −ω^{∓1} |
| c8, c10 | 6 | (⅙, ⅙, ⅔), (⅓, ⅚, ⅚) |
| c18, c20 | 12 | (5/12, ⅔, 11/12), (1/12, ⅓, 7/12) |

**Example.** k = 4, g = ω·I: piece A has Hodge numbers (0, 1) for U and (1, 0) for U^σ, and piece B has (3, 2) and (2, 3).

**Swap-only types.** At k = 6 the same g-classes give types that are compatible only after swapping the two 7-point pieces (6 (k, g) pairs).

All other types are compatible. In particular, for every g with Σα(g) = Σα(σg) the pieces have identical Hodge numbers on both sides; this covers all g whose spectrum is not ζ₃-twisted.

**Lemma 3.3** (PROVED; this is the use of incompatibility). Suppose τ is INCOMPATIBLE.
- Then piece A is definite, i.e. it has finite monodromy (flag `d` in `.out`).
- Gr₁(ψ) maps the flat sub-VHS V_A(U^σ), which is entirely of type (1, 0), into the flat sub-bundle F¹ of Gr₁(U) = V_A(U) ⊕ V_B(U).
- Its projection to V_A(U), which has type (0, 1), is a morphism of pure Hodge structures of different types, hence zero.

So V_B(U)|_S contains a flat sub-VHS of pure type (1, 0) (resp. (2, 0) for k = 5) whose rank is that of V_A, i.e. a flat sub-bundle of F¹. This is the precise constraint. Excluding it needs either a certificate argument (§5, when S dominates X_B) or an infinitesimal-period argument on D_B (GAP).

### 3.4 Flags per piece

| flag | meaning |
|---|---|
| s | J is σ-symmetric, so V(U) ≅ V(U^σ) as VHS over the whole piece Hurwitz space (PROVED: an isomorphism U\|J ≅ U^σ\|J induces one of local systems, and the Hodge filtrations are functorial) |
| 0 | H¹_par(piece) = 0 |
| d | definite for U and U^σ (each constituent has h^{1,0} = 0 or h^{0,1} = 0) |
| dim | dimension of the VHS moduli of the piece (#branch points − 3) |

**Lemma 3.4** (PROVED). If a piece is `d`, its monodromy is finite.
- The monodromy preserves the O_F-lattice of parabolic cocycles.
- Its four complex embeddings are U, Ū, U^σ and Ū^σ, and their Hodge numbers are (h, h′), (h′, h), (h_σ, h′_σ) and (h′_σ, h_σ). The Hermitian forms at all embeddings are therefore definite.
- A discrete subgroup of a compact group is finite.

**Active pieces.** A piece is *active* if it is not s, 0 or d and dim ≥ 1. Silent pieces cannot carry a Theorem-A certificate:
- for s, P₀(M) = σP₀(M);
- for 0 or d, P₀ = 1;
- for dim ≤ 0, the monodromy is trivial.

**Verdicts.**
- SILENT: no active piece;
- ONE-ACTIVE: one active piece;
- TWO-ACTIVE: two active pieces.

## 4. Theorem A on the active pieces (COMPUTED)

### 4.1 Certificates

There are **155** active piece types, keyed by (J-class, #reflections, node class, Hodge numbers for U and U^σ).

**Procedure.**
- One explicit piece tuple per type is reconstructed from the DP back-pointers (element indices printed in `.out` §C).
- GAP recomputes G₂₇ and checks that the element list is identical to the export and that the Dixon matrices have character χ_U (CERTCHECK: true, true).
- It computes Z¹_par/B¹ (the dimension is asserted to equal the CW total).
- Stabilizer braids γ = T_A^{o_A}T_B^{o_B} are taken over overlapping interval pairs (≤ 120 pairs, up to 6 seeded braid moves of the piece tuple).
- The B2 test of AN1-v2 Cor. B2 is applied: 𝒩 = Π_{a∈(Z/15)^×} a(charpoly(C(σP₀) ⊗ C(P₀)⁻¹)), factored over Q, with no cyclotomic factor.

**Results.**
- **136 of 155 piece types are certified.** Every certificate has deg P₀ = 2 and deg 𝒩 = 32. The dimensions dim H¹_par ∈ {2, 3, 4, 5, 6} occur 42, 10, 46, 4 and 34 times.
- Example P00: P₀ = x² + (−2ζ₅ − 6ζ₅² − 6ζ₅³ − 2ζ₅⁴)x + 1, and 𝒩 has 8 Q-factors, none cyclotomic.

**19 uncertified piece types (no B2 certificate in the search).**
- P25, P26, P29: G₂₇ pieces with 5 reflections and a node of order 6, 6 or 4; Hodge (1, 1); dim 3.
- P139–P154: all sixteen G(3,3,3) pieces, so the count is 3 + 16 = 19.

The nine D10 pieces P130–P138 are all certified.

**Structural remarks on the uncertified pieces (COMPUTED in scratch, not part of `.out`).**
- On G(3,3,3), U^σ|J equals the complex conjugate Ū|J. So V(U^σ) ≅ \overline{V(U)}, and σ(charpoly M) is the conjugate polynomial; for monodromy preserving an indefinite Hermitian form this is the reciprocal polynomial.
- On D10, C2×A5 and G₂₇, χ_{U^σ}|J = χ_U|J ∘ α for an automorphism α of J that preserves the reflections. This does not obstruct certificates: all D10 pieces and almost all C2×A5 and G₂₇ pieces are certified.
- Whether these pieces admit a B2 certificate at all is **UNVERIFIED**.

### 4.2 Component coverage (UNVERIFIED)

Theorem A on a piece excludes only the piece-Hurwitz component that contains the certified tuple. The piece Nielsen classes, i.e. reflection tuples in a proper subgroup J or with a non-reflection node, were **not** split into braid orbits here. AM-2 counts only the full 12-point class.

So "X certified" means certified on one component per piece type. It is a full statement only where that piece type has a single component, which is not checked here.

## 5. The eigenvalue-cancellation criterion (PROVED)

**Setting.** Fix a 7-dimensional component S of D̄ ∩ Δ_I of type τ. Near its general point, Δ_I ≅ (X_A × X_B × E)/(finite), where X_A and X_B are the VHS-moduli of the pieces and E is the position of an unramified node point (E = ∅ if g_I ≠ 1). dim X_A + dim X_B + dim E = 8.

**Lemma 5.1** (PROVED; Lemma 0 of AN1-v2 applied to the pieces). For any loop ℓ in S, with images ℓ_A and ℓ_B, let M_A = ρ_A^U(ℓ_A) and M_B = ρ_B^U(ℓ_B). Then
eig(M_A) ∪ eig(M_B) = σ(eig(M_A)) ∪ σ(eig(M_B))
as multisets, after passing to a power ℓⁿ in the image of π₁(S near p) → π₁(D).

*Proof.* Gr₁(ψ) intertwines the two Gr₁ representations of π₁(S) (Prop. 2.2(5)), and ρ^{U^σ} = σ∘ρ^U in matched bases (AN1-v2 Lemma 0). ∎

**Lemma 5.2** (PROVED). Suppose that along ℓ the B-side multiset is σ-stable away from roots of unity, i.e. P₀(M_B) = σP₀(M_B). This holds in particular if:
- ℓ_B is trivial;
- piece B is s, 0 or d;
- dim X_B ≤ 0.

Then P₀(M_A) = σP₀(M_A). Hence, if M_A = ρ_A(γ)ⁿ with γ a B2-certified stabilizer braid, this is a contradiction (AN1-v2 Cor. B2 and Theorem A, proof).

**Lemma 5.3** (PROVED; this is AN1-v2 Lemma 2(v)/Lemma 4, transported). If S → X_A is dominant onto a component 𝓧, then π₁(S) has finite-index image in π₁(𝓧). So for every γ ∈ Stab_A, some power γⁿ is the A-image of a loop in S.

**Theorem 5.4** (PROVED from Lemmas 5.1–5.3 and §2; applied with COMPUTED certificates). Let S be as above, of type τ. Then ψ cannot exist along D in each of the following cases:
1. τ is ONE-ACTIVE with active piece X; S dominates the component of X containing the certified tuple; and every other piece is silent.
   Lemma 5.3 lifts γⁿ. The other piece's B-side is σ-stable by Lemma 5.2: a silent piece is s, 0, d or rigid, and the E-factor carries no VHS.
2. τ is TWO-ACTIVE with active pieces X and Y; S = 𝓧 × D_Y (respectively D_X × 𝓨) locally; and X (respectively Y) is certified on that component.
   Loops in 𝓧 × {y} have trivial Y-image.
3. τ is INCOMPATIBLE, and S dominates the component of the certified active piece B. Piece A is d by Lemma 3.4, so the same argument as in case 1 applies.

The COMPUTED inputs are: 792 ONE-ACTIVE and 121 TWO-ACTIVE fine types have all their active pieces certified (on one component each, §4.2); 106 ONE-ACTIVE and 34 TWO-ACTIVE types contain an uncertified piece.

## 6. Does the induction close? No. The residual, precisely

Let S be a 7-dimensional component of D̄ ∩ ∂ with type τ. S is **not** excluded by Theorem 5.4 exactly in the following cases.

**(R1) Pair collisions, k = 2 (and k = 10).**
- **g_I ≠ 1.** X_A is a point (3-point piece, rigid), so S is a **divisor in X_B**. X_B is an 11-point Hurwitz space with 10 reflections and the node g_I.
  - The classes of g_I are c6 (exponents (½, ½, 0)), c12 and c14 (order 3: (⅓, ⅔, 0)), c16 (order 4: (¼, ¾, 0)), and c26 and c30 (order 5: (⅕, ⅘, 0) and (⅖, ⅗, 0)).
  - These are exactly the N′ = 11 configurations of rStation 115 Thm 3 (a): 10 reflections and one rank-2 element with mutually inverse eigenvalues (CITED, §1.2 Theorem 3 and §5.5 "Consistency").
  - So R1 asks whether a **7-dimensional** locus in an 8-dimensional N′ = 11 Hurwitz space can carry the twist. AN1-v2's Theorem A₁₁ does not apply, since it needs ≥ 8.
  - This is the same divisor problem, one dimension down. It is scout's issue (d) in its pure form.
- **g_I = 1.** S ⊂ X_B × E, with X_B the 7-dimensional space of 10 reflections. If S dominates X_B, Theorem 5.4(1) applies when X_B is active and certified. If S = D′ × E, with D′ a 6-dimensional divisor in X_B, the problem recurses again.

**(R2) Product strata.** If τ is ONE-ACTIVE and S = D_X × Y locally (S does not dominate the active piece X), the problem recurses to a divisor D_X in the piece Hurwitz space X, with V_X(U) vs V_X(U^σ). Loops in D_X × {y} kill the other piece's contribution.
- Example: k = 4, g_I = 1, A = 4 equal reflections (J_A = C2, an elliptic piece of Hodge type (1, 1), "E1"), B = 8 reflections in a larger group ("M2"). This is the scout's E1 × M2 stratum.
- If B is s, the type is SILENT and falls under (R3).
- If τ is TWO-ACTIVE and S dominates both factors without being a product, the A- and B-eigenvalues of a lifted loop are unknown, and Lemma 5.2 does not apply (GAP).

**(R3) Silent types (1 660 fine types).**
- **What Method 1 can say.** It gives no eigenvalue information. When every non-zero piece is s, Gr₁(U) ≅ Gr₁(U^σ) holds as VHS on the whole stratum (PROVED, §3.4).
  - Silent types by r: r = 0: 444; r = 1: 643; r = 2: 454; r = 3: 119.
  - Examples with r = 0 (pure limit): k = 2, g_I = 1, and the other 10 reflections in D8, S3 (#16) or S3 (#18), which are rank-2 rational dihedral groups. There ℍ_U,lim ≅ ℍ_{U^σ},lim as pure Hodge structures, so the boundary is fully consistent with a twist.
  - For r > 0, the only remaining boundary datum is the extension class of the limit MHS. This is the 1-motive / Abel–Jacobi gluing data of the nodes; see Arapura §5 (Hoffman), CITED. Method 1 as specified does not test it (GAP).
- **What would force a contradiction.** D̄ must meet a non-silent stratum in a favourable shape. Lemma 1.1 only guarantees that D̄ meets some boundary divisor; it does not say which one. A D whose boundary lies entirely in silent strata is not excluded by anything here.

**(R4) Uncertified active pieces.** The 19 piece types P25, P26, P29 (G₂₇) and P139–P154 (G(3,3,3)) occur in 106 ONE-ACTIVE and 34 TWO-ACTIVE fine types.

**(R5) Piece component coverage.** This is UNVERIFIED (§4.2).

**Conclusion (scout's issue (d)).** The recursion does not terminate favourably. The pair-collision strata (R1) and the product strata (R2) reproduce the original divisor problem in one lower dimension. The silent strata (R3) are invisible to Gr-level data. In R3 the twist is consistent on Gr₁, and even on the full limit when r = 0.

## 7. Method 2: boundary unipotents alone (PROVED negative)

1. **Local boundary monodromy is commuting.**
   - Take a point p ∈ D̄ in a codimension-c stratum.
   - The local π₁ of D near p maps to the abelian group generated by the Dehn twists of the c pairwise disjoint vanishing curves. Each twist acts on ℍ_U as a finite-order element times a unipotent with N² = 0 (§2).
   - So every element of the local image is quasi-unipotent, and all its eigenvalues are roots of unity. Hence P₀ = 1 for all of them, and B2/B1 cannot fire on local data at any single boundary point.
2. **Unipotents are always compatible.** For one Δ_I, N_U and N_{U^σ} = σ(N_U) both have rank r, the same Jordan type. The pair (exp N_U, exp N_{U^σ}) lies in the graph of some isomorphism. The same holds for any commuting family at one point, simultaneously, because ψ_lim exists on Gr and the families are conjugate by Lemma 0.
3. **What density would need.** Unipotents attached to crossing boundary curves (I and J neither nested nor disjoint), transported to a common base point along paths **inside D**. Lemma 1.1 does not supply such paths, and their transport conjugates by unknown elements of Γ_D.
   - The AM/AL certificates γ = T_A^{o_A}T_B^{o_B} are exactly such products, but along standard paths in 𝓗, not in D.
   - So Method 2 reduces to knowing Γ_D, which is the original problem (GAP).
4. **The one positive consequence.** If D̄ meets any type with r ≥ 1, then Γ_D contains an element with non-trivial unipotent part. So Γ_D is infinite, and its Zariski closure is non-compact in at least the U-factor (PROVED). This does not separate U from U^σ.

## 8. Provenance and reproducibility

**Fetched in this run.**
- rStation 115 v1, https://rstation.ai/problems/hodge_conjecture/papers/115: Thm 3 (a) N′ ∈ {11, 12} local monodromies (§1.2); CW formula (§2.2); "Consistency" paragraph (§5.5); §6 residual cases.
- ACV, arXiv:math/0106211v1, Cor. 3.0.5.
- Arapura, https://www.math.purdue.edu/~arapura/preprints/limitmhs.pdf, §2, Thm 4.1 (Schmid), Thm 4.2 (Steenbrink), §5 (Hoffman).

**Repo inputs.**
- `research/notes/an1-descent-obstruction-v2.md`: Lemma 0, Lemma 2(v), Lemma 4, Theorem A_N, Cor. B2.
- `research/notes/am2-q15-components.md`: uniqueness of 𝓗.
- The GAP group construction and the cocycle and B2 code are adapted from `research/experiments/am2-q15-components.py`.

**Run.**
- Command: `python3 research/experiments/an5-divisor-boundary.py > research/experiments/an5-divisor-boundary.out`, from the repository root.
- Software: GAP 4.14.0 at `~/opt/gap-4.14.0/gap`, Python 3 standard library.
- Runtime: 752 s wall (GAP export 19 s; certificates 733 s).
- sha256:
  - `an5-divisor-boundary.py`: `f5a4a8e6edabcfe5834a376fcef9b90c03f2cbd7e623d20682b4aa9a75b833fc`
  - `an5-divisor-boundary.out`: `f3df4af8d9042c36b0cf8f2351d9f1fe36e372499970528bc8da127893554804`
- Exactness: integers, Fractions and GAP cyclotomics only. Fixed GAP seeds (20261221, and 5000 + len(name) for the braid moves). DP iteration is over sorted states.
- Not in `.out`: the D10 / G(3,3,3) structural check of §4.1 (whether σ acts as complex conjugation, or as a twist by Aut(J), on these subgroups) was a scratch GAP run and is labelled COMPUTED-scratch.

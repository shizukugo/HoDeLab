# AX-2 · Discriminants of the rStation 115 descent classes (d) G₃₁·μ₈, (e) W(E₈)·μ₈, (f) M·μ₄ over K = Q(√−2)

**Phase AX (checkpoint 324), 2026-12-22, worker AX2Discriminant.**

**Status.** Working note, not reviewed. The computations are exact and reproducible (§10). The proofs in §§3–5 are written out here and have not been refereed.

**This note proves no case of the Hodge conjecture.** It constrains the polarization discriminant that a *hypothetical* descended cover source of type (d), (e) or (f) could have. rStation 115 does not claim that any such source exists, and nobody else does either.

**Labels.**
- **PROVED**: argued in this note, unreviewed.
- **COMPUTED**: exact output of `research/experiments/ax2-q2-descent-discriminants.py` (§10).
- **CITED**: fetched source, quoted.
- **CLAIMED**: unrefereed preprint (rStation).
- **CONDITIONAL**: the conditions are listed.
- **HEURISTIC**, **OPEN**, **UNVERIFIED**: as named.
- "Standard (not fetched)" marks a textbook fact used without a source fetched in this run. As a citation it is UNVERIFIED.

---

## 0. Answer

**Answer (PROVED, unreviewed; it uses the standard facts listed in §11, and is conditional only on the definition of a descended source in §2.3, including the identification of (G″, U) with the rStation 115 configuration; the computations are COMPUTED).** The discriminant of balanced members of (d), (e) and (f) is **not determined** over K, but it is restricted:
- every descended K-structure, on every Hurwitz component and for every source dimension (including N′ = 12 divisors), has δ_K split or nonsplit **only at primes q ≡ 5 mod 8 that divide |G|** (Theorem 6);
- every class involving a prime ≡ 7 mod 8 (for example [7], [23], [31], [35]) is excluded;
- classes such as [5] and [13] are left open.

The reasons:
- After base change to F = Q(ζ₈), the class res(δ_K) equals the F⁺-class of the F-Hermitian space H¹_par(P¹°, U) (Lemma 2).
- That class is trivial for **every** tuple in these configurations (Theorem 4). The U-local monodromy orders divide 24, so they are prime to the only odd primes at which F/F⁺ is inert, namely the primes ≡ 7 mod 8. This is also COMPUTED trivial on all 42 witnesses.
- res is blind to exactly the primes ≡ 5 mod 8 (Proposition 1). Whether such a prime occurs depends on the cover B′ → B (§8) and is OPEN.

---

## 1. Results

| # | claim | label | evidence |
|---|---|---|---|
| R1 | Witnesses: 2 generating product-one tuples for each of the 21 Table-1 configurations (9 for (d), 11 for (e), 1 for (f)). Classes are identified by coset, spectrum and centralizer order. Chevalley–Weil gives h^{1,0}(U^t) = 3 for every t ∈ (Z/24)^× | COMPUTED | script Parts 1–2 |
| R2 | Same-spectrum classes are separated by centralizer order: d-II (0₂,½₂) in G₃₁: \|C\| ∈ {256, 3072}; d-III (0,¼,½,¾) in ζ₈G₃₁: {32, 64}; e-III (0,⅛,…,⅞): \|C_W\| ∈ {16, 64} in both odd cosets. Table 1 lists exactly two classes in each case, so the correspondence is a bijection (which label is which is irrelevant here) | COMPUTED | Part 1 |
| R3 | For each of the 42 witnesses: dim H¹_par = 6; S is skew-Hermitian; on the first witness of each configuration S vanishes on coboundaries and does not depend on the preimages; iS has signature (3,3) at both real places of F⁺; δ_F lies in F⁺ and is factored in Z[√2]; all local symbols of F/F⁺ are trivial; a braid-moved copy (30 random Hurwitz moves) has the same class | COMPUTED | Parts 2/3, Summary |
| R4 | Proposition 1: ker(res) on Q^×_{>0}/N(K^×) consists of the classes with v_p even for every p ≡ 7 mod 8, i.e. S(δ) ⊂ {2} ∪ {q ≡ 5 mod 8}. Im(res) is the group of σ-invariant classes | PROVED; table for q < 120 COMPUTED | §3; Part 0 |
| R5 | Lemma 2 (comparison): (W_K ⊗_K F, h_K ⊗ 1) ≅ (H¹_par(B′°, U), c·h_F) with c ∈ F⁺ totally positive, so res(δ_K) = [δ_F]. It holds pointwise, for every source dimension | PROVED | §4 |
| R6 | Proposition 3 (integral lemma): if the local orders are prime to ℓ, the lattice is unimodular at 𝔏 ∣ ℓ, and there are no invariants mod 𝔏, then the parabolic cup form is unimodular at 𝔏 | PROVED (standard topology, not fetched) | §5.1 |
| R7 | Theorem 4: [δ_F(T)] = 1 in F⁺^×/N(F^×) for every generating product-one tuple T of every Table-1 configuration of (d), (e), (f), on every component | PROVED; consistent with R3 (42/42) | §5.2 |
| R8 | Proposition 5: for a source over K and an odd prime q inert in K with q ∤ \|G\|, q ∉ S(δ_K) | PROVED (uses Brauer reduction for q ∤ \|G\|, standard, not fetched) | §5.3 |
| R9 | Theorem 6: every descended source of type (d), (e), (f) has S(δ_K) ⊂ {2} ∪ {q ≡ 5 mod 8 : q ∣ \|G\|}. For (d) and (e), 5 ∣ \|G″\| ∣ \|G\| always | PROVED (definitions of §2.3) | §5.4 |
| R10 | Proposition 5′: if a unimodular G-stable lattice exists and there are no invariants mod q, then q ∈ S(δ_K) needs a ramification index of B′ → B divisible by q | CONDITIONAL | §8 |
| R11 | The counts (N_B ≥ 11, rStation 75 Lemma 7.1, Riemann–Hurwitz) do not exclude ramification indices divisible by 5 or 7. The first possible degree is n = 6, resp. 7 (N′ = 11), and 5, resp. 7 (N′ = 12) | COMPUTED arithmetic, from a CLAIMED input | Part 5 |
| R12 | V1: G_F (rStation 75 v2 Thm C). Both witnesses are split (δ_K = 8/3). Proposition 5 proves splitness for every balanced G_F family over P¹ (no inert prime of K divides 2304) | COMPUTED + PROVED; **no contradiction** with rStation 75 | §9 |
| R13 | V2: W(E₈)·μ₄ over Q(i) with (i-type involution, order-12 point, R¹⁰). Ten classes, two witnesses each. Two classes give δ ≡ 3 (S = {2,3}) on both witnesses; the other eight are split. This reproduces the δ = 3 report of AJ-3 F5 | COMPUTED | §9 |
| R14 | V3: the four balanced i-type classes of order 4 or 8 (no prime ≡ 3 mod 4 in the order) are all split, as Proposition 3 predicts | COMPUTED | §9 |

---

## 2. Setting and conventions

### 2.1 Fields
- K = Q(√−2), F = Q(ζ₈) = Q(i, √2), F⁺ = Q(√2).
- In the script, z = ζ₈, √2 = z − z³, i = z², √−2 = z + z³.
- Complex conjugation c is z ↦ z⁷. σ (z ↦ z³) generates Gal(F/K); it fixes √−2 and negates √2 and i.
- F = F⁺(i) = F⁺(√−2), since −2/−1 = 2 = (√2)².
- Real places of F⁺: ι₁ (√2 > 0) and ι₂ (√2 < 0). σ swaps them.

### 2.2 Discriminants
- For a K-Hermitian space (W_K, h_K) of signature (3,3), δ_K := (−1)³ det h_K ∈ Q^×_{>0}/N(K^×). This is the convention of `aw1-unresolved-fields-frontier.md` §0.
- δ_K is split iff δ_K ≡ 1. Write S(δ) = {p : (δ, −2)_p = −1}.
- For the F-Hermitian space we define δ_F := (−1)³ det h_F ∈ F⁺^×/N_{F/F⁺}(F^×).
- In both cases h = ε·S for a purely imaginary ε. The script uses ε = i, which gives δ_F = det S, and also ε = √−2, which gives 8·det S. Since 8 = (2√2)², the class is the same (COMPUTED assertion for every witness). In general ε′/ε ∈ F⁺, so the determinant changes by (ε′/ε)⁶, a square.
- Rescaling the invariant form on U by c ∈ F⁺^× changes det h by c⁶.

### 2.3 Descended sources
We use the definition of `an1-criterion-v2.md` §2, items (S1)–(S3) (PROVED framework):
- a family C_s → B_s = P¹ of G-covers;
- V = Ind_H^G U′, with K₀ = ker(H → GL(U′)) and H/K₀ ≅ G″;
- B′_s = C_s/H ≅ P¹, and the G″-cover X_s → B′_s has N′ branch points with classes 𝒞.

We add rStation 75's (H2):
- Q(χ_V) = K and V is realized over K. This is CLAIMED automatic when there are reflections (rStation 75 v2 Remark on (H2)); we assume it.
- G is replaced by its image in GL(V).

Weil space and discriminant:
- The K-Weil space is W_K := H¹_par(B°, 𝕍_K), with S_K the cup product built from a G-invariant positive definite K-Hermitian form h_V, and h_K = √−2·S_K. This is the convention of AK-2/AJ-3 and of rStation 75's δ.
- Using 𝕍^∨ instead (Hom-convention, an1 Remark 3.3) replaces the space by its complex conjugate. That does not change δ_K ∈ Q, and it does not change the F⁺-class.
- No dimension condition (H3) is assumed anywhere below.

---

## 3. The restriction map (Proposition 1)

**Proposition 1 (PROVED; table COMPUTED).** Let res: Q^×/N(K^×) → F⁺^×/N_{F/F⁺}(F^×) be induced by Q ⊂ F⁺. It is well defined because N_{K/Q} = N_{F/F⁺} on K.
1. For x ∈ Q^×, res(x) = 1 iff x > 0 and v_p(x) is even for every prime p ≡ 7 mod 8.
2. Equivalently, for x > 0: res(x) = 1 iff S(x) ⊂ {2} ∪ {q ≡ 5 mod 8}. So **ker res** on Q^×_{>0}/N(K^×) consists of the split class and the nonsplit classes carried by primes ≡ 5 mod 8, such as [5], [13], [29], [65].
3. **Im res** is the group of σ-invariant classes, those whose local symbols agree at σ-conjugate places.

*Proof.*
- *Primes p ≢ 7 mod 8 have trivial image.* N_{F/F⁺} restricts to N_{K/Q} on K and to N_{Q(i)/Q} on Q(i): complex conjugation of F restricts to the conjugation of each subfield. Now:
  - 2 = N(1 + i);
  - p ≡ 1 mod 4 is a norm from Q(i);
  - p ≡ 3 mod 8 is a norm from K.
  So res(p) = 1. The script prints an explicit y with y·ȳ = q for every such q < 120 (Part 0).
- *Primes p ≡ 7 mod 8 have nontrivial image.*
  - Such p splits in F⁺, since 2 is a square mod p, as p𝒪 = 𝔭𝔭′ with F⁺_𝔭 ≅ Q_p.
  - For any x ∈ Q^× this gives (x, −1)_𝔭 = (x, −1)_{Q_p} = (−1)^{v_p(x)(p−1)/2} = (−1)^{v_p(x)}. This is the formula of §5.2 below, specialized to Q_p (Wikipedia "Hilbert symbol", §11).
  - So res(x) is nontrivial at both 𝔭 and 𝔭′ when v_p(x) is odd. Negative x has symbol −1 at both real places.
  - This proves (1).
- *Statement (2).* For p ≡ 5 or 7 mod 8, −2 is a nonresidue mod p, so (x, −2)_p = (−1)^{v_p(x)}. For p ≡ 1 or 3 mod 8, −2 is a residue and the symbol is 1. The membership of 2 is fixed by the product formula.
- *Statement (3).*
  - res(x) is σ-invariant, because x is σ-fixed and σ permutes the places.
  - At odd places of F⁺ not above p ≡ 7 mod 8, the residue field has order ≡ 1 mod 4: p ≡ 1 mod 8 splits, and p ≡ ±3 mod 8 is inert with Np = p². So −1 is a local square and every symbol there is 1.
  - Hence a class c is determined by its symbols at ι₁, ι₂, at the places above p ≡ 7 mod 8, and at (√2). The last one is fixed by the product formula.
  - If c is σ-invariant, take x = ±∏p over the p ≡ 7 mod 8 with symbol −1 (sign − iff the real symbols are −1). Then res(x) has the same symbols as c. By the Hasse norm theorem for the cyclic extension F/F⁺ (CITED, §11), c = res(x). ∎

COMPUTED (Part 0):
- the table for q ∈ {−1} ∪ {primes < 120}: res(q) is trivial exactly for q > 0 with q ≢ 7 mod 8;
- for q ≡ 7 mod 8, the nontrivial symbols are exactly the two primes above q;
- checks on δ ∈ {5, 13, 7, 23, 35, 65, 455, 161}: res is trivial exactly for 5, 13, 65.

---

## 4. Comparison lemma (Lemma 2)

**Lemma 2 (PROVED).** Let (S1)–(S3), together with V realized over K, be a descended source with (G″, U, 𝒞) one of the configurations (d), (e), (f), and let s be any point of the parameter space S. Then:
- there is a tuple T(s) ∈ (G″)^{N′} (our matrix group, §6) of the Nielsen class 𝒞;
- there is an F-linear isomorphism (W_K(s) ⊗_K F, h_K ⊗ 1) ≅ (H¹_par(P¹ ∖ {N′ pts}, 𝕃_{T(s)}), c·h_F(T(s))), with c ∈ F⁺ totally positive.

Consequently res(δ_K(s)) = [δ_F(T(s))]. Nothing about the dimension of S or of the period image is used, so the lemma holds for every source dimension, including N′ = 12 divisors and non-maximal sources.

*Proof.* Each item lists the hypothesis it uses.

1. **U′ is realized over F.**
   - Let e = (u′/|H|) Σ_h χ_{U′}(h⁻¹) h be the central idempotent of U′. Its coefficients lie in Q(χ_{U′}) = F.
   - U′ occurs in Res_H V with multiplicity dim Hom_H(U′, Res V) = dim End_G(V) = 1, by Frobenius reciprocity and the absolute irreducibility of V (H2).
   - So U′_F := e·(V_K ⊗_K F) is an F-form of U′ of dimension u′. *Uses:* V absolutely irreducible and K-rational. No Schur-index hypothesis on U′ is needed.
2. **Orthogonal induction.**
   - V_F := V_K ⊗_K F ≅ Ind_H^G U′_F, as the image of the Frobenius map, and V_F = ⊕_{x∈G/H} x·U′_F.
   - Let h_V be the positive definite G-invariant K-Hermitian form, extended to V_F. Let h_{U′} := h_V|_{U′_F}.
   - The induced form Ind(h_{U′}) makes the summands x·U′_F orthogonal and each isometric to (U′_F, h_{U′}). It is G-invariant and Hermitian.
   - V_F is absolutely irreducible, so G-invariant sesquilinear forms on V_F form a 1-dimensional F-space. Comparing on U′_F gives Ind(h_{U′}) = h_V ⊗ F. Hence the summands are h_V-orthogonal. *Uses:* uniqueness of invariant forms on V.
3. **Shapiro with forms.**
   - Let B° ⊂ B be the complement of the branch points of C → B, B′° := π⁻¹(B°), and π: B′° → B° the finite étale map.
   - Then 𝕍_F = C° ×_G Ind_H^G U′_F = π_*(C° ×_H U′_F) = π_*𝕌′_F. By step 2 the form h_V is the fibrewise orthogonal sum of h_{U′} over π⁻¹(b).
   - π_* = π_! identifies H^•(B°, π_*𝕌′) = H^•(B′°, 𝕌′) and H^•_c likewise, compatibly with H¹_c → H¹. So it identifies the parabolic parts.
   - The cup product on B is H¹_c(B°, π_*𝕌′) × H¹(B°, π_*𝕌̄′) → H²_c(B°, π_*F) → H²_c(B°, F). The last map is the trace π_*F → F.
   - Integration of the trace over B equals integration over B′, so the trace on H²_c carries the fundamental class of B′° to that of B°. Hence S_B(Sh a, Sh b) = S_{B′}(a, b).
   - Puncturing B′ further at points with trivial U-monodromy changes neither H¹_par nor the pairing, since H¹_par = H¹(B′, j_*𝕌′).
   - This is the Hermitian refinement of an1-criterion-v2 Proposition 3.1(2), which is PROVED there with a review rated VALID with repairable GAP R3. *Uses:* finiteness of π and Poincaré duality on B° and B′° (standard, not fetched).
4. **Base change.** H¹_par(B°, 𝕍_K) ⊗_K F = H¹_par(B°, 𝕍_F), and S_K extends F-sesquilinearly to the cup form of (𝕍_F, h_V ⊗ F). So (W_K ⊗_K F, S_K ⊗ 1) ≅ (H¹_par(B′°, 𝕌′_F), S_{h_{U′}}).
5. **Transport to our model.**
   - The pair (G″ ⊂ GL(U′), U′) is isomorphic over C to our matrix group G″ ⊂ GL(U) (§6), via a group isomorphism α with χ_{U′} = χ_U∘α. This is the classification statement of rStation 115 Thm 3 (CLAIMED), and it is the hypothesis "(G″, U, 𝒞) is configuration (d)/(e)/(f)".
   - Two F-forms of an absolutely irreducible representation with the same character are F-isomorphic, because Hom_{F[G″]}(U′_F, U_F) ⊗ C ≠ 0. Let ψ be such an isomorphism.
   - Choose a base point and a geometric basis of π₁(B′°_s). The monodromy of 𝕌′_F, conjugated by ψ, is a tuple T(s) ∈ G″^{N′}, generating, with product one and classes 𝒞. Every component of the Nielsen class, and both orientations, are allowed.
   - ψ_* h_{U′} is G″-invariant, so it equals c·H₀ (H₀ our form) with c ∈ F⁺^×, by the commutant computation of Part 1 (commutants of dimension 1).
   - Both forms are positive definite at every complex embedding: for h_{U′} because h_V(v, v) ∈ Q_{>0} for v ≠ 0 in V_K; for H₀ = I or the Cartan matrix C by inspection. So c is totally positive.
   - Hence the isomorphism of step 4 composed with ψ_* carries S_{h_{U′}} to c·S_{T(s)}.
6. **Determinants.**
   - With the same ε ∈ K on both sides, det_F(h_K ⊗ 1) = det_K(h_K), the Gram matrix of a K-basis, which is also an F-basis.
   - On the other side, a change of F-basis multiplies det by N_{F/F⁺}(det A), and the factor c contributes c⁶.
   - The sign (−1)³ is the same on both sides. So res(δ_K) = [δ_F(T(s))]. ∎

**Remarks.**
- *Flatness.* S_T is flat along Hurwitz components: braid moves act by F-linear isometries of the cocycle model (Fox calculus). So [δ_F] is a component invariant. COMPUTED: the class is unchanged under 30 random Hurwitz moves for one witness of each of the 36 data.
- By Theorem 4 below the class does not even depend on the component.
- *σ-twist.* res(δ_K) is σ-invariant, so the lemma gives a necessary condition: [δ_F(T)] must be σ-invariant. If it were not, the component of T would carry no descended source at all. All computed classes are trivial, so this obstruction never fires here.

---

## 5. Integral lemma and the consequences

### 5.1 Proposition 3 (PROVED)

**Setting.**
- Let F be a CM field with conjugation c, and 𝔏 a prime of F with c(𝔏) = 𝔏, residue field k of characteristic ℓ ≠ 2. Let O = O_{F,(𝔏)} and Λ = O^u.
- Let H₀ ∈ GL_u(O) be Hermitian, so det H₀ is a unit.
- Let T = (g₁, …, g_N) ∈ GL_u(O)^N be H₀-unitary with g₁⋯g_N = 1.

**Assume:**
- (a) ℓ ∤ ord(g_i) for every i;
- (b) ⟨T⟩ has no nonzero fixed vector in k^u.

**Then:**
- the parabolic lattice H¹_par(Λ) := {cocycles with c(γ_i) ∈ (1 − g_i)Λ}/{coboundaries} is O-free of rank h = Σ r_i − 2u, where r_i = rk(1 − g_i);
- H¹_par(Λ) ⊗ k = H¹_par(k^u) and H¹_par(Λ) ⊗ F = H¹_par(F^u);
- the cup form S has unit Gram determinant on an O-basis.

Consequently, in any F-basis, det S ∈ O^×·N_{F/F⁺}(F^×). In particular, if 𝔭 = 𝔏 ∩ F⁺ is inert in F/F⁺, then v_𝔭(det S) is even.

*Proof.* We use the genus-0 cocycle model of `ak2`/`aw3`, the one used by the script. Write Q_i = g₁⋯g_{i−1}, let φ(u_•) = Σ Q_i u_i on ⊕_i (1 − g_i)Λ, and let β(x) = ((1 − g_i)x)_i.

1. **Splitting at each point.** Let m = ord g_i. Since m ∈ O^×, e_i = m⁻¹ Σ_k g_i^k ∈ M_u(O) is an idempotent and Λ = Λ^{g_i} ⊕ Λ_i, with Λ_i := (1 − e_i)Λ = (1 − g_i)Λ free of rank r_i. On Λ_i, where 1 + g + … + g^{m−1} = 0, the identity (1 − g) Σ_{k<m} (k+1) g^k = −m shows that 1 − g_i is invertible over O. Reduction mod 𝔏 preserves the splitting and the ranks.
2. **φ is surjective over every residue or fraction field E ∈ {k, F}.**
   - Suppose y is H₀-orthogonal to every Q_i(1 − g_i)E^u. By unitarity this says (1 − g_i⁻¹)Q_i⁻¹y = 0, i.e. Q_{i+1}⁻¹y = Q_i⁻¹y for all i.
   - Hence y is fixed by every Q_i, and so by every g_i. By (b), and for E = F a fortiori, y = 0. H₀ is nondegenerate mod 𝔏.
   - β_E is injective by (b).
3. **Freeness and base change.**
   - φ ⊗ k is surjective, so φ is surjective (Nakayama). Hence Z_Λ = ker φ is a free direct summand of rank Σ r_i − u, with Z_Λ ⊗ k = Z_k.
   - β ⊗ k is injective, so β is split injective. Hence H¹_par(Λ) = Z_Λ/β(Λ) is free of rank Σ r_i − 2u and commutes with base change.
4. **Identification with topology.**
   - P¹° is a K(π, 1). The cocycle condition c(γ_i) ∈ (1 − g_i)Λ is the kernel of H¹ → ⊕_i H¹(∂_i, Λ) = ⊕ Λ/(1 − g_i)Λ, which is the image of H¹_c → H¹ by the exact sequence of the pair. This holds over any coefficient ring.
   - The cup pairing H¹_par(Λ) × H¹_par(Λ) → H²_c(P¹°, O) = O, built from H₀, is O-valued and reduces mod 𝔏 to the cup pairing of H¹_par(k^u).
5. **Nondegeneracy over k.**
   - Over a field, H¹_c(L) × H¹(L^∨) → k is perfect (Poincaré duality with local coefficients on an oriented surface; standard, not fetched). Here L^∨ ≅ L̄ via H₀ mod 𝔏.
   - Suppose a ∈ H¹_par pairs to zero with H¹_par. Lift a to ã ∈ H¹_c. Then the image of ã pairs to zero with all of H¹_c(L^∨), so it vanishes. Hence the pairing is nondegenerate on H¹_par(k^u).
   - So the Gram determinant on an O-basis is a unit.
6. **Change of basis.** A change of basis A multiplies the determinant by c(det A)·det A = N_{F/F⁺}(det A). For 𝔭 inert in F, v_𝔭(N(a)) = 2v_𝔏(a). ∎

The cup-product *formula* used by the script (Severn G34 Lemma 7.2, as in AK-2) is not used in this proof. It is used only to evaluate S numerically. Its outputs pass the checks of R3 and reproduce the Q(i) class δ = 3 (R13).

### 5.2 Theorem 4: δ_F is trivial on every component (PROVED)

**Theorem 4.** Let T be any generating product-one tuple of G″ in a configuration of rStation 115 Table 1 for (d), (e) or (f), on any Hurwitz component. Then [δ_F(T)] = 1 in F⁺^×/N(F^×).

*Proof.* We go place by place over F⁺.
- **Real places.**
  - The configurations are balanced: h^{1,0}(U^t) = 3 for every Galois conjugate. Chevalley–Weil depends only on the class multiset, and it is COMPUTED for each of the 21 multisets through their witnesses (Part 2). It agrees with rStation 115 §5.3 (CLAIMED).
  - By the Hodge–Riemann relations (standard, not fetched), iS has signature (3,3) at both real places. This is COMPUTED for all 42 witnesses.
  - So (−1)³ det(iS) > 0 at ι₁ and at ι₂.
- **Odd places not above p ≡ 7 mod 8.** These have Np ≡ 1 mod 4 (§3), so −1 is a local square and the symbol is 1.
- **Places 𝔭 above ℓ ≡ 7 mod 8.**
  - 𝔭 is inert in F, and 𝔏 = 𝔭O_F is c-stable. Apply Proposition 3 with Λ = O_{F,(𝔏)}^u. The hypotheses hold as follows.
  - *Integrality.* The entries of the generators lie in Z[ζ₈, 1/2] for G₃₁·μ₈, M·μ₄ and G_F. W(E₈)·μ₈ is integral in root coordinates. COMPUTED assertions in Part 1.
  - *Unimodularity.* H₀ = I for (d) and (f), and H₀ = C (Cartan matrix, det C = 1) for (e).
  - *Condition (a).* Every special class of Table 1 has order dividing 24 (COMPUTED). Reflections have order 2. Since ℓ ≥ 7, ℓ is prime to these orders.
  - *Condition (b).* Let v ∈ k^u be fixed by a reflection s_a = 1 − (2/H₀(a,a))·a·H₀(a, ·) with H₀(a,a) ∈ {1, 2}. Then H₀(a, v) = 0. The roots contain a basis with unimodular Gram matrix: e₁, …, e₄ for G₃₁ and F₄ (Gram I), and the simple roots for E₈ (Gram C). So v = 0, since T generates G″ ⊃ R.
  - Hence v_𝔭(δ_F) is even and the symbol is (−1)^{v_𝔭 (Np−1)/2} = 1.
- **Dyadic place (√2).** The product formula forces symbol 1. ∎

**Remarks.**
- For (d) and (f), no element of G″ has order divisible by a prime ≡ 7 mod 8, since |G₃₁·μ₈| = 2¹¹·3²·5 and |M·μ₄| = 2⁹·3².
- For (e), |W(E₈)| has the factor 7, so the Table-1 restriction to orders dividing 24 is used.
- **Consequence:** component censuses (AX1) are **not** needed for the discriminant question. The 42 witnesses (R3) are a consistency check of Theorem 4, not its proof.

### 5.3 Proposition 5: the K-side screen (PROVED)

**Proposition 5.** Let (G, V, B = P¹) be any source over K with V realized over K, and let q be an odd prime inert in K (q ≡ 5, 7 mod 8) with q ∤ |G|. Then v_q(δ_K) is even, so q ∉ S(δ_K).

*Proof.*
- Since q ∤ |G|, the reduction of a G-stable O_{K,(q)}-lattice Λ of V_K is absolutely irreducible. This is Brauer's theory for q ∤ |G| (standard, not fetched).
- Every G-stable lattice is then q^jΛ. Indeed, if M ⊄ q^{j+1}Λ with M ⊂ q^jΛ, then q^{−j}M + qΛ = Λ by simplicity, so q^{−j}M = Λ by Nakayama.
- So the h_V-dual lattice is Λ^# = q^kΛ, and q^k·h_V is unimodular on Λ. Rescaling h_V by a rational number changes δ_K by a sixth power.
- Condition (b) holds because the reduction is irreducible and nontrivial. Condition (a) holds because the local orders divide |G|.
- Proposition 3 over O_{K,(q)} (q inert, so c-stable) gives v_q(δ_K) = v_q(N(det A)), which is even. For q odd and unramified in K this gives (δ_K, −2)_q = 1. ∎

### 5.4 Theorem 6: what a descended K-structure can be (PROVED)

**Theorem 6.** Let s be any point of a descended source (§2.3) of type (d), (e) or (f), with any Hurwitz component and any period dimension. Then
- res(δ_K(s)) = 1, so S(δ_K(s)) ⊂ {2} ∪ {q ≡ 5 mod 8} (Lemma 2, Theorem 4, Proposition 1);
- moreover S(δ_K(s)) ⊂ {2} ∪ {q ≡ 5 mod 8 : q | |G|} (Proposition 5).

For (d) and (e), 5 divides |G″|, which divides |G|. Indeed, the kernel of G → GL(V) lies in K₀, so H's image surjects onto G″. So q = 5 is never excluded by Proposition 5. For (f), |G″| = 2⁹·3², and a nonsplit class needs some q ≡ 5 mod 8 to divide |G| through K₀ or through the monodromy group of B′ → B.

**Not determined.** Split versus [5] (or [13], [29], [65], …). The F-data cannot separate them. By Proposition 1 every element of ker(res) gives the same F⁺-class.

---

## 6. Witnesses and per-configuration table (COMPUTED)

### 6.1 Models
- **(d)** G₃₁ = ⟨reflections in the 60 lines e_j; e_j + i^k e_l (j < l); (1, i^a, i^b, i^c) with a + b + c even⟩. COMPUTED: order 46080, exactly one class of 60 reflections. G″ = ⟨G₃₁, ζ₈I⟩, of order 92160 with 118 classes. Cosets: G₃₁ (entries in Q(i)) and ζ₈G₃₁.
- **(e)** W(E₈) on root coordinates (Bourbaki labels, Cartan matrix C, invariant form C), elements ζ₈^s·w with s ∈ {0, 1, 2, 3}. Classes of G″ are pairs (W-class, s), and |C_{G″}| = 4|C_W|. W has 112 classes, and (charpoly, |C_W|) separates them (COMPUTED assertion).
- **(f)** W(F₄) = ⟨reflections in e₂−e₃, e₃−e₄, e₄, (e₁−e₂−e₃−e₄)/2⟩ and τ = φ/√2, with M·μ₄ = ⟨W(F₄), τ, iI⟩ of order 4608 and 58 classes. The coset of W(F₄) is read off the entry field: Q, √2Q, iQ or √−2Q, i.e. W, τW, iW or iτW. φ/√2 fuses long and short reflections into one class of 24.
- **G_F** = ⟨W(F₄), iτ⟩, order 2304, 29 classes. The unique rank-2 class outside W(F₄) is an involution class of size 24 in iτW (matches rStation 75 Prop 6.1, CLAIMED).

### 6.2 Construction of witnesses (Python, seeded)
1. Take class representatives:
   - for the 4-dimensional groups, GAP's minimal permutation in the class;
   - for W(E₈), the first element per (charpoly, invariant signature) on a seeded random walk of 400000 steps, plus three explicit elements: w² = −1 in W(D₈) ⊂ W(E₈), and r_α r_β with (α, β) = 0 or −1. GAP gives the centralizer order of each candidate.
2. Take random conjugates of the special points.
3. Factor the remainder X = (∏ specials)⁻¹, which lies in R, into reflections by greedy rank reduction, and pad with pairs (r, r) to the Table-1 count.
4. Apply a seeded braid scramble.

GAP then checks product one and generation of the whole G″ (|⟨T⟩| = |G″|), and checks the centralizer order of each special entry against the census. Python checks spectra (trace formula in Q(ζ₂₄)), cosets and Chevalley–Weil. Every tuple is printed in exportable form in the `.out`: 4×4 matrices over Q(ζ₈), or ζ₈^s·w[reduced word].

### 6.3 Table
Notation:
- **Class labels.** Classes are given as coset:spectrum,|C_{G″}|; "R^k" means k reflections.
- **Signatures.** All 42 witnesses have signature (3,3) at ι₁ and at ι₂.
- **δ_F.** The column gives det S, which equals δ_F for h = iS. Factorizations are in Z[√2] with ε = 1 + √2. 𝔭₁₇ is the prime above 17 in which √2 ≡ 11; 𝔭₁₃₇ is the prime above 137 with √2 ≡ 31.
- **Local symbols.** In every row: no place with symbol −1; the dyadic symbol is +1 both by the product formula and directly; the class is σ-invariant, so lies in Im(res), and is trivial.
- **Allowed δ_K.** For every row: ker(res), i.e. split or S ⊂ {2} ∪ {q ≡ 5 (8)}. With Proposition 5 this narrows to q | |G|.

| config | Table-1 classes (special points) | witness | δ_F = det S | factorization |
|---|---|---|---|---|
| d-I | ζ₈G₃₁:(0₂,½₂),384 ×2; R¹⁰ | d-I#0.1 | 5 + 7√2/2 | ε³·(√2)⁻¹ |
| | | d-I#0.2 | 3/2 + √2 | ε²·(√2)⁻² |
| d-II | 2×L + G₃₁:(0₂,½₂),256; R⁸ | #1.1 | 1/2 | (√2)⁻² |
| | | #1.2 | 1/8 | (√2)⁻⁶ |
| d-II | 2×L + G₃₁:(0₂,½₂),3072; R⁸ | #2.1 | 1/4 + √2/8 | ε·(√2)⁻⁵ |
| | | #2.2 | 1/18 | (√2)⁻²·(3)⁻² |
| d-II | 2×L + G₃₁:(0₂,⅓,⅔),144; R⁸ | #3.1 | 7/8 + √2/2 | ε²·(√2)⁻⁶·𝔭₁₇ |
| | | #3.2 | 1/32 | (√2)⁻¹⁰ |
| d-II | 2×L + G₃₁:(0₂,¼,¾),512; R⁸ | #4.1 | 1/4 | (√2)⁻⁴ |
| | | #4.2 | 1/2 | (√2)⁻² |
| d-III | L + ζ₈G₃₁:(0,¼,½,¾),32; R⁹ | #5.1 | 1 − √2/2 | ε⁻¹·(√2)⁻¹ |
| | | #5.2 | 1/4 − √2/8 | ε⁻¹·(√2)⁻⁵ |
| d-III | L + ζ₈G₃₁:(0,¼,½,¾),64; R⁹ | #6.1 | 2 − √2 | ε⁻¹·√2 |
| | | #6.2 | 2 − √2 | ε⁻¹·√2 |
| d-III | L + ζ₈G₃₁:(0,⅛,½,⅞),128; R⁹ | #7.1 | 3 − 2√2 | ε⁻² |
| | | #7.2 | 1/2 − √2/4 | ε⁻¹·(√2)⁻³ |
| d-III | L + ζ₈G₃₁:(0,⅜,½,⅝),128; R⁹ | #8.1 | 1/16 | (√2)⁻⁸ |
| | | #8.2 | 3/8 − √2/4 | ε⁻²·(√2)⁻⁶ |
| e-I | 1:(0₂,¼₂,½₂,¾₂),768 + 3:(same),768; R¹⁰ | #9.1 | 9 | (3)² |
| | | #9.2 | 1 | 1 |
| e-II | A₁ + A₃ + 0:(0₆,½₂),737280; R⁸ | #10.1 | 1 − 2√2/3 | ε⁻²·(3)⁻¹ |
| | | #10.2 | 3 − 3√2/2 | ε⁻¹·(√2)⁻¹·(3) |
| e-II | A₁ + A₃ + 0:(0₆,⅓,⅔),1244160; R⁸ | #11.1 | 1 | 1 |
| | | #11.2 | 6 − 4√2 | ε⁻²·(√2)² |
| e-III | A₁ + 3:(0,⅛,…,⅞),64; R⁹ | #12.1 | 1 + √2/2 | ε·(√2)⁻¹ |
| | | #12.2 | 23/2 − 7√2 | ε⁻²·(√2)⁻²·𝔭₁₃₇ |
| e-III | A₁ + 3:(0,⅛,…,⅞),256; R⁹ | #13.1 | 12 + 8√2 | ε²·(√2)⁴ |
| | | #13.2 | 1 + √2/2 | ε·(√2)⁻¹ |
| e-III | A₁ + 3:(0,1/24,¼,⅜,½,17/24,¾,⅞),192; R⁹ | #14.1 | 2 | (√2)² |
| | | #14.2 | 5 − 7√2/2 | ε⁻³·(√2)⁻¹ |
| e-III | A₁ + 3:(0,5/24,¼,⅜,½,13/24,¾,⅞),192; R⁹ | #15.1 | 1 + √2/2 | ε·(√2)⁻¹ |
| | | #15.2 | 1/4 | (√2)⁻⁴ |
| e-III | A₃ + 1:(0,⅛,…,⅞),64; R⁹ | #16.1 | 34 − 24√2 | ε⁻⁴·(√2)² |
| | | #16.2 | 2 | (√2)² |
| e-III | A₃ + 1:(0,⅛,…,⅞),256; R⁹ | #17.1 | 12 + 8√2 | ε²·(√2)⁴ |
| | | #17.2 | 3 + √2/2 | ε·(√2)⁻¹·𝔭₁₇ |
| e-III | A₃ + 1:(0,⅛,¼,11/24,½,⅝,¾,19/24),192; R⁹ | #18.1 | 6/5 + 4√2/5 | ε²·(√2)²·(5)⁻¹ |
| | | #18.2 | 13 − 13√2/2 | ε⁻¹·(√2)⁻¹·(13) |
| e-III | A₃ + 1:(0,⅛,¼,7/24,½,⅝,¾,23/24),192; R⁹ | #19.1 | 2 | (√2)² |
| | | #19.2 | 27 − 18√2 | ε⁻²·(3)² |
| f | iW:(0₂,½₂),384 + iτW:(0₂,½₂),192 + τW:(0₂,½₂),64; R⁸ | #20.1 | 1/2 − √2/4 | ε⁻¹·(√2)⁻³ |
| | | #20.2 | 5/2 + 7√2/4 | ε³·(√2)⁻³ |

Abbreviations in the table:
- L = ζ₈G₃₁:(0₂,½₂),384 (Table 1's [76]).
- A_s = s:(0₂,¼₂,½₂,¾₂),768 (Table 1's [21,s]).

Observations on the prime support (COMPUTED):
- The primes that occur are (√2), 3, 5 and 13 (all inert in F⁺, with Np ≡ 1 mod 4) and the split primes above 17 and 137 (≡ 1 mod 8). Each of them splits in F, so the symbol is trivial whatever the valuation.
- Primes ≡ 7 mod 8 never occur, as Theorem 4 requires.

---

## 7. What this means for a descended K-structure

- **(i) Not in the image.** This does not occur. Every computed [δ_F] is trivial, and by Theorem 4 every class is. So the discriminant gives **no** obstruction to descent on any component of (d), (e) or (f). The σ-invariance obstruction of §4, Remark "σ-twist", never fires.
- **(ii) Allowed δ_K.** Exactly ker(res) ∩ {q | |G| at odd places} (Theorem 6):
  - split, or
  - S(δ_K) = a nonempty even subset of {2} ∪ {q ≡ 5 mod 8, q | |G|}.

  Examples allowed a priori: [5] (S = {2, 5}), [13], [65] (S = {5, 13}). Examples excluded: [7], [23], [31], [35] (S = {5, 7}), [455].
- **(iii) Components.** The form is flat on a component, so a single witness certifies only its own component. Theorem 4 makes the conclusion independent of the component, which removes the need for AX1's component census for this question. For Theorem A that census still matters.
- **(iv) Source dimension.** Lemma 2 is pointwise. Theorem 6 therefore holds for N′ = 11 and N′ = 12, for maximal and non-maximal sources, and for divisors.

---

## 8. Severn's inert-prime screen (§5 of the task)

- **Monodromy on B.** Let p ∈ B. The local monodromy g ∈ G has cycles of lengths e_j on G/H; these are the ramification indices of B′ → B over p. For each cycle, g^{e_j} acts on the summand x_j U′ as the U-local monodromy u_j at the j-th point of B′ over p, of order o_j | 24 (or 1). The block of Ind for that cycle is induced from ⟨g^{e_j}⟩ to ⟨g⟩. So **ord(g on V) = lcm_j(e_j·o_j)**, and its eigenvalues are the e_j-th roots of the eigenvalues of u_j (PROVED; elementary).
- **Can the orders acquire 5 or 7?** Yes, as far as counting goes.
  - (H3) on B = P¹ needs N_B ≥ 11, rStation 75 Lemma 7.1 (CLAIMED) gives N_B ≤ b + N′/2, and Riemann–Hurwitz gives Σ_p (n − #fibre) = 2n − 2.
  - Together these allow a point of type (q, 1^{n−q}) at degree n = 6 (q = 5) and n = 7 (q = 7) for N′ = 11, and at n = 5 and n = 7 for N′ = 12 (COMPUTED, Part 5).
  - Whether such covers carry the required group data (G, H, V) is OPEN.
- **What follows. q ≡ 7 mod 8.** Excluded from S(δ_K) **unconditionally** (Theorem 6), even if some e_j is divisible by 7. So for descended sources, Severn's screen is not "if and only if": an order divisible by q is necessary, not sufficient. The F-side argument shows this directly.
- **What follows. q ≡ 5 mod 8.**
  - *PROVED (Proposition 5):* q ∈ S(δ_K) requires q | |G|.
  - *CONDITIONAL (Proposition 5′):* assume (C1) V_K has a G-stable O_{K,(q)}-lattice on which a rational multiple of h_V is unimodular, and (C2) that lattice mod q has no G-invariants. Then the proof of Proposition 5 (= Proposition 3 over O_{K,(q)}) shows that q ∈ S(δ_K) requires some V-local order divisible by q. Since o_j | 24, this means **a ramification index of B′ → B divisible by q**.
  - For (d) and (e), 5 | |G| always, so q = 5 passes the unconditional test. (C1) and (C2) at q = 5 are not automatic (5 | |G₃₁|, 5 | |W(E₈)|): OPEN.
- **Heuristic reading (HEURISTIC).** Severn's prediction "split unless the induced local monodromies acquire orders divisible by 5 or 7" becomes:
  - the 7-part is split regardless (PROVED);
  - the 5-mod-8 part needs q | |G| (PROVED), and under (C1)–(C2) also a ramification index of B′ → B divisible by q (CONDITIONAL);
  - nothing in the counts forbids such an index (OPEN).
  - Consistency check: rStation 279's claimed δ = [5] family (CLAIMED, AW-1 §2) uses 2.S₅⁺, whose order is divisible by 5, as Proposition 5 requires.

---

## 9. Pipeline validation

- **(V1) G_F over K (rStation 75 v2 Thm C, CLAIMED: every balanced G_F family is split).**
  - The datum is (O, O, R¹⁰), with O the unique rank-2 outer class (size 24, |C| = 96).
  - COMPUTED: two generating witnesses, both with δ_K = −det(√−2·S) = 8/3. Since 8 = N(2√−2) and 3 = N(1 + √−2), S_K = ∅: **split, reproducing the claim; no contradiction**.
  - PROVED independently (Proposition 5): |G_F| = 2⁸·3², and no inert prime of K (≡ 5, 7 mod 8) divides it. So S(δ) ⊂ {2}, and |S| is even, which forces S = ∅. This holds for every balanced G_F family over P¹. rStation 75's "every genus" would need the same argument with a surface-group presentation [INFERENCE, not written].
- **(V2) Sign conventions on a known nonsplit case (Q(i), W(E₈)·μ₄; AJ-3 F5 reported δ = 3 for data with an order-12 i-type point).**
  - The census finds 10 balanced classes i·w of rank 8 and order 12. Two witnesses each give 20 tuples.
  - The two classes (⅙,¼₂,⅓,7/12,⅔,⅚,11/12) and (1/12,⅙,⅓,5/12,⅔,¾₂,⅚) (|C| = 288 each) give δ ∈ {3, 6, 12} ≡ 3, with S = {2, 3}, on both witnesses. The other eight classes are split.
  - This reproduces the class [3] with the same code path and the same (−1)³ convention.
- **(V3) A direct test of Proposition 3.** The 4 balanced i-type rank-8 classes whose order (4 or 8) has no prime factor ≡ 3 mod 4 give 8 witnesses, all split. Proposition 3 (with (C1)–(C2) true for the unimodular E₈ lattice) predicts exactly this. In V2, nonsplit classes appear only where 3 divides the local order.

---

## 10. Reproduction manifest

| item | value |
|---|---|
| script | `research/experiments/ax2-q2-descent-discriminants.py` |
| command (repository root) | `python3 research/experiments/ax2-q2-descent-discriminants.py > research/experiments/ax2-q2-descent-discriminants.out` |
| dependencies | Python 3.9.6, python-flint 0.6.0, sympy 1.14 (integer utilities), GAP 4.14.0 at `~/opt/gap-4.14.0/gap` (override with env `GAP`); embedded GAP calls (census, W-centralizers, generation checks) |
| runtime | 88.5 s and 88.8 s (two final runs, `/usr/bin/time -p`); 87.6 s for the committed run (stderr `[total: 87643 ms]`) |
| determinism | random.Random with fixed seeds; GAP output used only through invariants (orders, centralizer sizes, spectra) and canonical representatives (minimal permutation in the class); sorted before use; identical output also with PYTHONHASHSEED = 12345 |
| exactness | Fractions, flint fmpz/fmpq, GAP cyclotomics; no floating point (timings are integer milliseconds on stderr) |
| last line | `ALL ASSERTIONS PASSED` |

Final runs:
- Two runs from the repository root wrote to `/tmp/ax-AX2Discriminant/fin{1,2}.out`. `cmp` found them **identical**, and both are identical to the committed `.out`.
- A third run of the previous script version, which differs only in one docstring line, used PYTHONHASHSEED = 12345 and gave the same bytes.

| file | sha256 |
|---|---|
| `research/experiments/ax2-q2-descent-discriminants.py` | `c4f95a54c912eb162a577089f350f114019db4de84828c317eb7dfccdf5033cd` |
| `research/experiments/ax2-q2-descent-discriminants.out` (933 lines) | `eb9d0212fb36f480157dc53f5004e8c716a507fb750697013a2e8b4a2533d6dd` |

The scratch directory `/tmp/ax-AX2Discriminant/` holds the earlier development runs (not committed).

---

## 11. Sources

**Fetched by the orchestrator on 2026-12-22** (hashes in `research/state/ax-run.md`):
- **rStation 115 v1** (`/tmp/ax-src/r115v1.md`, sha256 `e9dfd815…a10809`), CLAIMED: Thm 3 (d)–(f), Table 1, §5.3 (Chevalley–Weil enumeration), §5.4, §6.
- **Its supplement** (`/tmp/ax-src/supp115/`). We read `certs/g31mu8.g/.out`, `e8mu8.out` and `f4surv.out` only to compare conventions and class lists. None of their code is reused. Our census reproduces their multisets by spectrum and coset.
- **rStation 75 v2** (`/tmp/ax-src/r75v2.md`, sha256 `662728c0…511d47`), CLAIMED: (H2) and its Remark; Lemma 2.3; Cor. 2.2; Lemma 7.1; Thm C; Prop. 6.1–6.2 (G_F).

**Fetched by this worker on 2026-12-22** (curl, sha256 of the HTML):
- Wikipedia, *Hasse norm theorem*, https://en.wikipedia.org/wiki/Hasse_norm_theorem, sha256 `5383734e91cd52fe88f546261fdb8ca2fc41a17c417890db5acc91df63e1cc3f`. Quoted: "the Hasse norm theorem states that if L/K is a cyclic extension of number fields, then if a nonzero element of K is a local norm everywhere, then it is a global norm." CITED, used in Proposition 1(3).
- Wikipedia, *Hilbert symbol*, https://en.wikipedia.org/wiki/Hilbert_symbol, sha256 `541d261eb1c76173175dbccf1d676b7334a430da4964d9c6b5e89f1052d26438`. It contains the formulas for (a, b)_p (p odd, and p = 2: "(−1)^{ε(u)ε(v)+αω(v)+βω(u)}, where ω(x) = (x²−1)/8") and the product formula "∏_v (a, b)_v = 1". CITED, used in `hilbert_int` and in §3.

**Project inputs** (read, not edited):
- `an1-criterion-v2.md` §2 (definition), Proposition 3.1 (Shapiro), Remark 3.3;
- `at2-proposition-am-standalone-v2.md`;
- `aj3-next-proving-target.md` F1, F5, Candidate B;
- `aw1-unresolved-fields-frontier.md` §0, §2 (rStation 279);
- `ak2-qi-18pt-eightfold.py` (the cocycle model and the cup formula, copied and generalized).

**Standard, not fetched (UNVERIFIED as citations):**
- Poincaré duality with local coefficients over a field;
- Brauer reduction mod q for q ∤ |G|;
- Hodge–Riemann relations (signature = Hodge numbers);
- norm compatibility of the Hilbert symbol, used only for the direct dyadic cross-check; the product formula gives the same values.

---

## 12. Ideas for backlog

1. **A general "integral inert-prime screen" note.** Propositions 3 and 5 are field- and group-independent. They turn Severn's heuristic into a lemma: an inert prime can enter δ only through local orders or through |G|. A standalone note with a blind review could replace the HEURISTIC label on the screen everywhere in the project.
   - Example: AJ-3 F5's split order-28 data are consistent with it.
   - Example: G₂₄ over Q(√−7), where 3 | 336, needs the refined form with local orders.
2. **The q = 5 question for (d)/(e).** Decide (C1)–(C2) at q = 5 for G₃₁·μ₈ and W(E₈)·μ₈. These are about the reduction mod 5 of induced lattices. Then study which ramification patterns of B′ → B with 5 | e_j are compatible with the Table-1 data. This is the only remaining door to a nonsplit (d)/(e) descended source, and it couples to AX1's components.
3. **A local-factor formula for induced representations.** Compute the q-part of δ_K from the cycle structure (e_j, u_j) at each p ∈ B. This would be a Seifert–Bruhat-type law (rStation 58's [5], CLAIMED) for Ind_H^G. It would decide whether a 5-cycle with trivial U-monodromy can contribute [5].
4. **Mod-𝔏 numerical check of Proposition 3.** Implement F₄₉ arithmetic and verify, for the witnesses, that dim H¹_par(k^u) = 6 and that the reduced cup form is nondegenerate at ℓ = 7. This is cheap and turns the proof's key step into a COMPUTED check.
5. **G_F in higher genus.** Write the surface-group version of Proposition 3, which would give rStation 75 Thm C's "every genus" splitness for G_F independently of the local-factor law of rStation 58.

## Orchestrator erratum (appended 2026-12-22, Phase AY; text above unchanged)
The blind review `research/reviews/ay2-ax2-discriminants-blind.md` (AY-2, with the independent reimplementation `research/experiments/ay2-ax2-reimpl.py`) rates Theorem 6 VALID (0.85), Proposition 3 VALID (0.9), Proposition 5 VALID (0.87), Lemma 2 VALID (0.85) and Theorem 4 VALID (0.9), and found three repairable gaps. The corrections below supersede the text above.
1. **§5.2, proof of Theorem 4, condition (b).** "with H₀(a,a) ∈ {1, 2}" is false for the 32 roots (1, iᵃ, iᵇ, iᶜ) of G₃₁, which have H₀(a,a) = 4. The argument uses only the reflections in e₁, …, e₄ (norm 1) for G₃₁ and W(F₄), and the simple roots of E₈ (Gram matrix C); the statement is to be read for these roots only.
2. **§6.3, observations on the prime support.** "Primes ≡ 7 mod 8 never occur, as Theorem 4 requires" overstates Theorem 4: through Proposition 3 it forces only an even valuation at the places above ℓ ≡ 7 mod 8, up to N(F^×) on an arbitrary F-basis. The absence of such primes in the table is a property of the chosen bases.
3. **§8 (R11).** In N_B ≤ b + N′/2 (rStation 115 §2.4, citing rStation 75 Lemma 7.1, CLAIMED), b is the number of branch points of B′ → B. With this reading the stated minimal degrees (6 and 7 for N′ = 11; 5 and 7 for N′ = 12) are reproduced by the review.

Scope recorded by the review: Theorem 6 is stated for genus-0 data (B = P¹, B′ ≅ P¹), with (H2) "V realized over K" assumed and the configuration taken from rStation 115 Table 1 (CLAIMED); for (e) the Table-1 restriction that the special local orders divide 24 is genuinely used (7 divides |W(E₈)|). Hypothesis (a) of Proposition 3 cannot be dropped (control at ℓ = 3, review §4.4).

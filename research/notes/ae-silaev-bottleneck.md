# Silaev's nonsplit Q(√−3) Weil sixfolds: where the known methods fail, and what structure the families carry

**HEURISTIC — status.** Phase AE note, 2026-12-19. Internally checked; **no blind review**. This note proves no new case of the Hodge conjecture.

Every computed number below is printed by one of two committed scripts, both deterministic and under 1 s. Numbers taken from sources are marked CITED.
- `python3 research/experiments/ae1-invariants.py > research/experiments/ae1-invariants.out` ([script](../experiments/ae1-invariants.py), [output](../experiments/ae1-invariants.out));
- `python3 research/experiments/ae3-structure.py > research/experiments/ae3-structure.out` ([script](../experiments/ae3-structure.py), [output](../experiments/ae3-structure.out)).

Both use `cover()` of [`ac-validate.py`](../experiments/ac-validate.py), the cell model of AC.1. They use only integer and Fraction arithmetic, and assertions stop the run on any inconsistency. Commits are 5ffb290 (AE.1), 87d83a0 (AE.2) and 92c08fd (AE.3); the final commit is recorded in [305](../checkpoints/305-phase-ae.md).

## Summary

1. **The premise needs correcting.** Silaev's preprint lists the thirteen nonsplit data, and its Theorem B also **claims** that the Weil classes are algebraic on every member of all thirteen. The claimed proof is an elementary argument using Sym^{N−2}, rigid hyperplanes and Fermat varieties. It is unrefereed and under review.
   - Three more unrefereed preprints claim every Q(√−3) sixfold with det −2, or with any det.
   - In the **refereed** literature, the targets are not covered.
2. **Markman fails at the starting point, not later.** His secant-sheaf deformation starts at X × X̂, whose Weil structure has a K-Lagrangian and discriminant (−1)ⁿ. A nonsplit (3,3) form has Witt index exactly 2 (Lemma 1), so no X × X̂ lies in a nonsplit component.
3. **Degenerations are capped.** In a one-parameter polarized degeneration with K acting on the family and with nonsplit general fibre, the K-toric rank is ≤ 2. T2 reaches rank 2, and its abelian residue is an anisotropic Weil surface B′ of class [−2]. T1 has no unipotent degeneration on its new part: its period image is compact and its boundary limits are CM.
4. **Pairing moves the problem up one dimension.** A(T2) × B′, and A_t × X_t ⊂ J(C_t) for T1, are split Weil eightfolds. Algebraicity of W on split eightfolds would give the sixfold by Schoen's descent. Markman's semiregularity is "special to genus 3".
5. **Openings.**
   - O1, Silaev's rigid Fermat model: a verification problem for the targets; its finite steps are checked exactly here.
   - O2, the eightfold pairing: a reduction for all nonsplit Q(√−3) sixfolds.
   - O3, boundary lifting, and O4, CM points: negative.

## 0. Conventions

- K = Q(√−3) and L = Q(ζ_n). The curve is C: y^n = ∏(x−b_i)^{a_i}.
- A ⊂ J(C) is the new part, where σ: y ↦ ζ_n y acts by primitive characters. d_j = −1 + Σ⟨−j a_i/n⟩ is the dimension of the ζ^j-eigenspace of H⁰(Ω¹), as in Moonen 2010 (3.2.2).
- K acts by δ = 2τ + 1, with τ the power of σ acting as a primitive cube root of unity.
- h(x,y) = E(δx, y) + √−3·E(x,y), as in Silaev §2 and van Geemen CIME 5.2.3.
- For K-dimension 2m, the structure is split iff det_K h ≡ (−1)^m modulo N(K^×).
- q ∈ Q^× is a norm iff q > 0 and (q, −3)_p = 1 for all primes p; the scripts compute these Hilbert symbols.

## 1. Targets and exact invariants (AE.1)

The thirteen data form **7 geometric families** modulo S_N × (Z/n)^*: the twelve n = 6 rows of Silaev's Table 1 pair off under a ↦ −a (`GEOMETRIC_FAMILIES`). The substitution y′ = ∏(x−b_i)/y gives the same curve with σ replaced by σ^{−1}. It also gives the same Weil sixfold with K conjugated; then h′ = −h̄, so the class of det is unchanged in even K-dimension.

**Silaev's counting convention.** Silaev Prop. 3.1 states its counts "up to the action of S_N and of (Z/n)^*". For (N; n) = (8; 3,4,6) it states 36. The script recounts these data (`N8_WEIL_DATA`):
- modulo S₈ alone: 1 + 4 + 31 = 36;
- modulo S₈ × units: 27.

So the n = 6 rows are counted modulo S_N only. In that convention the thirteen nonsplit data are 1 + 12, while (18;1,4,4,9) is counted modulo units.

All thirteen fail Schoen's simplicity condition. Every n = 6 row has an odd number of exponents equal to 3, as Silaev Cor. 1.1(2) requires.

The two targets are:
- **T1 = (18; 1,4,4,9)**: the benchmark of AC.1, of family dimension 1, with the most symmetry.
- **T2 = (6; 1,3,3,3,3,3,4,4) ≡ (6; 2,2,3,3,3,3,3,5)**: genus 9 and degree 6, the smallest among the thirteen.

| | T1: y¹⁸ = x(x−1)⁴(x−t)⁴ | T2 |
|---|---|---|
| genus; family dimension | 12; 1 | 9; 5 |
| J(C) up to isogeny | A (6) × [Z/9-cover (1,4,4), 3-dim, rigid CM] × [X_t = new part of Z/6-cover (1,4,4,3), 2-dim] × E₀ | A (6) × J(y² = ∏_{i≤6}(x−b_i)) (2) × E₀ |
| polarization type of A (restriction of Θ) | (1,1,1,2,6,6) | (1,1,1,1,3,6) |
| det_K h on A | −4608 ≡ [−2] | −1152 ≡ [−2] |
| signatures | K: (3,3); L-pairs {1,17}:(2,0), {5,13}:(2,0), {7,11}:(1,1) | K = L: (3,3) |
| very general Aut(C) | Z/18 | Z/6 |
| special symmetry | t = −1: an automorphism of order 36, with triangle quotient (0;4,9,36), so a CM point | S₅ × S₂ on equal exponents (240 datum symmetries) |

Here E₀ denotes the j = 0 elliptic curve.

**PROVED (internally checked; exact).** The isogeny decomposition comes from comparing the d_j with the ranks of ker Φ_e(σ) on H₁(C,Z). The polarization type is the Smith normal form of E on the saturated new lattice. The discriminant is computed directly over K. It agrees with AC.1's Lemma 1 value −s (s = 72 for T1, s = 18 for T2).

**Very general automorphism group.** For t outside a countable union of proper closed subsets, Aut(C_t) = Z/n.

The argument: if Aut(C_t) ⊋ Z/n for t in a set that is not contained in such a union, then one finite group action occurs on a dense open set of parameters. Then some Fuchsian group Γ′ ⊋ Γ has Teichmüller dimension equal to the family dimension, where Γ uniformizes the orbifold C_t/(Z/n). The quotient C_t/Γ′ is dominated by C_t/(Z/n) = P¹, so it has genus 0 (Lüroth).
- **T2.** Γ′ would need ≥ 8 cone points. Then μ(Γ′) ≥ 2, while μ(Γ) = 8/3, so the index is ≤ 4/3. This is impossible.
- **T1.** Γ = (0;2,9,9,18), with μ = 11/9, so the index is ≤ 7. The script enumerates every 4-cone Γ′ and every ramification profile allowed by Riemann–Hurwitz, and none produces the cone orders (2,9,9,18).
- **CITED.** This agrees with Singerman's list of non-finitely-maximal signatures. The 4-cone entries are (t,t,u,u) and (t,t,t,t), taken from two secondary sources: Breuer's errata Thm 5.1 and Costa–Parlier Table 2.1. The original was not fetched.

**Hodge group.**
- **PROVED (exact):** Hdg(A) ⊆ Res_{F/Q} U(h_L), with F = L⁺. For T1, F is cubic with one indefinite place.
- **CITED (Silaev Prop. 6.1, a "sketch"):** the derived group is Res_{F/Q} SU(h_L), and the central torus has rank 2 (T1) or 0 (T2).
- **Moonen (3.3.1):**
  - **T1** gives dim S(μ₁₈) = 2 ≠ 1, so T1 is not special in A₁₂. This agrees with Moonen's Table 1, which has no m = 18. For the new part alone the count is 1, so its period image lies in a 1-dimensional unitary Shimura curve, as Silaev states.
  - **T2:** the count is 12 against 5 for the whole Jacobian, and 9 for the new part.

## 2. Where the known methods fail (AE.2)

The full table with quotes is in [305b](../checkpoints/305b-ae2-failures.md). Here is the exact step for each method.

- **Markman** (arXiv 2502.03415 Thm 1.5.1; arXiv 2509.23403 Thm 1.2; preprints, fetched).
  - Lemma 3.1.3: the Weil structure on X × X̂ "has discriminant (−1)ⁿ", because the K-span of H¹(X̂) is Lagrangian.
  - The proof of Thm 1.5.1 opens with "The discriminant of the Hermitian form is −1, by Lemma 3.1.3". It then deforms by semiregularity over "the whole irreducible component of moduli of deformations of" X × X̂.
  - For the very general member of T1 and of T2 (End⁰ = L) the class is [−2] for every compatible polarization (Silaev Lemma 2.1: r = 2, respectively F = Q). By Lemma 1 there is no K-Lagrangian.
  - **HEURISTIC.** At special members with larger End⁰, such as t = −1 in T1 (CM by Q(ζ₃₆), §3.4, so r = 1), Lemma 2.1 allows the class to change by norms N_{F′/Q}(λ) of totally positive λ ∈ F′ = Q(ζ₃₆)⁺. Whether a split polarization exists there was not computed.
- **Schoen 1988**, Thm 2.0 (refereed): needs simple exponents and K = Q(μ_m). By the moduli count (pp. 25–26), general points are reachable only for (h,m) ∈ {(4,3),(4,4),(6,3),(6,4)}. T1 has K ⊊ L; T2 has (6,6) and non-simple exponents.
- **Schoen 1998**, the addendum: covers one discriminant class only, the Pryms of étale Z/3-covers of genus-4 curves. The fetched text states only the sign of the invariant. van Geemen (CIME 7.3) and Markman (arXiv 2502.03415 §1) describe the class as det H = 1 and "trivial discriminant", i.e. split.
  - **HEURISTIC (sketch):** the class is [−1]. An étale Z/3-cover of a maximally degenerate genus-4 curve has a Prym of toric rank 6, so W₀ is a K-Lagrangian and the class is split by the Corollary in §3.2. Prop. 10 runs from sixfolds down to fourfolds.
- **van Geemen 1996** treats fourfolds over Q(i). **Moonen–Zarhin** treats dimension ≤ 5. **Hazama** requires stable nondegeneracy, which fails because W ⊂ H⁶ is not divisorial.
- **Degenerations and CM points:** see §3.2 and §3.4.

## 3. Structure on the targets (AE.3)

### 3.1 Silaev's rigid Fermat model (correspondences)

**CITED (Silaev Prop. 5.1–5.3; unrefereed).** Put r = N−2 and G_r = {(ζ^{c_k}) : Σc_k ≡ 0} ⋊ S_r.
- C^r/G_r is the normalization of P^r = Sym^r P¹ in C(P^r)(w), with w^n = ∏ℓ_{b_i}^{a_i}. The ℓ_b are the hyperplanes of divisors containing b.
- N = r+2 hyperplanes in general position are projectively rigid. So C^r/G_r ≅ X^r_n/H, a fixed quotient of the Fermat variety.
- The Weil line ⊗_{j∈J}∧^r V_j is therefore the image of the fixed class ⊗_{j∈J}(ja) under a correspondence that moves with b.
- That class is algebraic:
  - **T1:** by Hodge pairs on (X¹₁₈)⁶ and Lefschetz;
  - **T2:** by joins of points and a (1,1) class on a Fermat surface.

**PROVED (internally checked; exact; ae3 Part 1) — the finite steps.**
- **T1, J = {1,7,13}:** the Fermat characters ja have types (0,2), (1,1), (2,0). All 27 inductive splittings have c ≢ 0, and each admits exactly one matching into Hodge pairs valid for all six units; Silaev's Example 5.4 is one of them.
- **Every n = 6 row:** the character is Hodge, and it has a decomposition into Hodge blocks of lengths (2,2,4). For T2 this is (3,3)+(3,3)+(1,3,4,4).

**HEURISTIC — internal reading of the geometric steps.**
- **Function field.** C(C^r)^{G_r} = C(e)(w) has degree n over C(e), and it is irreducible since gcd(n,a) = 1. Both quotients are normal and finite over P^r with this function field, hence isomorphic.
- **The ζ^j-eigenspace of H^r(C^r)^{G_r} is ∧^r V_j.** Invariance under Σc ≡ 0 forces equal characters on all Künneth factors.
- **Pontryagin product.** It sends ⊗_j∧^rV_j to a nonzero wedge of complementary determinant lines. That wedge is the line ℓ_J ⊂ W ⊗ C, with W ⊗ C = ℓ_J ⊕ ℓ̄_J.
- **Shioda–Katsura.** The inductive-structure correspondence is an isomorphism on primitive characters with c ≠ 0.
- **Galois trace (added after review).** The rational algebraic class on (X²₁₈)³ is a sum over Galois conjugates. Its three Γ_K-conjugate terms all land in ℓ_J, and their sum could vanish. They lie in distinct character spaces of the automorphism group of (X²₁₈)³, so projectors that are C-combinations of automorphisms isolate one of them in Alg ⊗ C.
  - Its image is a nonzero vector of ℓ_J.
  - Alg(A) ∩ W is a Q-subspace, so it is stable under complex conjugation. It therefore contains ℓ̄_J too, hence all of W.
  - This repairs the step without changing the claim.

**Not verified here:**
- Silaev Prop. 6.1, a "sketch" with numerical Lie-algebra ranks, which is needed only for the statement about the generic Hodge ring;
- for N = 8, the nonzero a-component of the Ran/Shioda join (cited);
- the precise form of the Shioda–Katsura correspondence (cited).

**Why this does not reach the 9-dimensional nonsplit locus.** The new part of a cyclic cover has dimension (N−2)φ(n)/2 = 6, so N ∈ {4,5,8} and the family dimension is ≤ 5. The rigidity needs N = r+2 points.

### 3.2 Boundary degenerations

**Lemma 1 (PROVED, internally checked).** Let h be K-hermitian of K-dimension 6, signature (3,3), with det h ≢ −1. Then every K-isotropic subspace has K-dimension ≤ 2, and 2 is attained.

*Proof.*
1. h is indefinite, so the rational quadratic form x ↦ h(x,x) of dimension 12 is isotropic (Meyer). An isotropic vector spans a hyperbolic K-plane of det −1, which splits off.
2. The complement is indefinite of Q-dimension 8, so a second hyperbolic plane splits off in the same way. The binary residue U then has det U ≡ det h.
3. U is isotropic iff it is hyperbolic, iff det U ≡ −1. That is excluded, so the Witt index is 2.

For class [−2], ae3 Part 3 checks that −det U = 2 is not a norm. ∎

**Corollary.** Take a one-parameter degeneration of polarized Weil-type sixfolds over a punctured disc, with K acting on the family and general fibre of class det ≢ −1. After a base change the monodromy is unipotent, with logarithm N, and N² = 0 because the weight is 1.
- W₀ = Im N is K-stable.
- It is E-isotropic, since E(Nx, Ny) = −E(x, N²y) = 0, hence h-isotropic.
- So its K-rank is ≤ 2, and maximal unipotent degeneration is impossible.

This matches Brosnan (arXiv 2609.14169, preprint), which has the general statement.

**PROVED (exact; ae3 Part 2).** For every two-point collision, the script checks the arithmetic genus of the admissible-cover limit, and checks d_j(A) = d_j(abelian part) + [unipotent] for each unit j.
- **T1:** no collision is unipotent on A. Every limit has compact type with rigid components, so the boundary is CM and the period image is compact.
- **T2:** only 3+3 collisions are unipotent.
  - One such collision: torus K-rank 1, and abelian part B = new part of (6;1,3,3,3,4,4), with K-dim 4, signature (2,2) and det 96 ≡ [2].
  - Two such collisions: abelian part B′ = new part of (6;1,3,4,4), with signature (1,1) and det −8 ≡ [−2], anisotropic.
  - The determinants are computed from separate lattices and satisfy det A ≡ −det B ≡ det B′, the hyperbolic-plane bookkeeping. The bound of the Corollary is attained.
- The limit Weil class is (toric) ⊗ W(B′), and W(B′) ⊂ H²(B′) is divisorial.

### 3.3 Intermediate quotients and pairing

**PROVED (exact; ae3 Part 3).**
- T1's order-6 part X_t, with K acting by 2σ²+1, has signature (1,1) and det −72 ≡ [−2]. Hence A_t × X_t ⊂ J(C_t) is a **split** Weil eightfold of signature (4,4), with det ≡ 1.
- A(T2) × B′ is split as well.
- X_t and B′ come from the same branch datum (6;1,3,4,4), which is in Moonen's Table 1 of special families.

**Lemma 2 (descent; PROVED, internally checked).** Let A be a Weil sixfold and S a Weil surface over the same K, with X = A × S, K acting diagonally and the product polarization. If W(X) = ∧⁸_K H¹(X) consists of algebraic classes, then so does W(A).

*Proof.*
1. Over C, W(X) ⊗ C = ℓ_A⊗ℓ_S ⊕ ℓ̄_A⊗ℓ̄_S ⊂ H⁶(A) ⊗ H²(S), with ℓ_A = ∧⁶V_A^ι and ℓ_S = ∧²V_S^ι.
2. W(S) is a rational Hodge plane in H²(S), hence algebraic (Lefschetz). Fix a nonzero rational β = b·s + b̄·s̄ in W(S), with s ∈ ℓ_S.
3. ∫_S s∪s = 0, since ∧⁴ of a 2-dimensional space vanishes, and κ = ∫_S s∪s̄ ≠ 0.
4. For Z = c·α⊗s + c̄·ᾱ⊗s̄ ∈ W(X), the correspondence gives p_{A*}(Z · p_S^*β) = b̄κ·c·α + conj.
5. This is an injective Q-linear map from the 2-dimensional W(X) to the 2-dimensional W(A), given by algebraic correspondences, so it is onto. ∎

Schoen 1998 Prop. 10, as used in arXiv 2509.23403 §11.5 Step 2 for fourfolds, is the same argument. X is split iff det S ≡ det A modulo norms, because rescaling the polarization of S changes det S by a square. Every negative class occurs for a (1,1) surface. So the pairing reduction applies to every nonsplit Q(√−3) sixfold, with S anisotropic of class det A.

### 3.4 CM fibres

**PROVED (exact; ae3 Parts 2 and 4).**
- **The boundary limits of T1.** Their components are three-point Z/18 or Z/9 covers, hence of Fermat type with degree dividing 18.
- **The point t = −1 (corrected after review).** With u = x² the curve becomes the Z/36-cover y³⁶ = u(u−1)⁸, with exponents (1,8,27).
  - Its σ-new part is CM by Q(ζ₃₆), with CM type Φ = {1,5,7,11,19,23} and trivial stabilizer. So A₋₁ is a simple CM sixfold with End⁰ = Q(ζ₃₆).
  - It is not of Fermat type of any degree m ≤ 20: a simple factor of Fermat type of degree m has CM field inside Q(ζ_m), and Q(ζ₃₆) ⊆ Q(ζ_m) forces 36 | m.

**CITED:** HC holds for abelian varieties of Fermat type of degree m ≤ 20 (Shioda 1981 Thm 4.4, via Gordon's survey, arXiv alg-geom/9709030, Thm 4.5). This covers the boundary limits but not t = −1.

**HEURISTIC:** a special-to-general transfer needs variational HC, which is not assumed.

## 4. Openings and sanity checks

| | Sub-problem | Uses projectivity and ℚ | Integral / Kähler overreach | Verdict |
|---|---|---|---|---|
| O1 rigid Fermat model | Blind verification of Silaev Prop. 5.1–5.3 (and 6.1 for the generic Hodge ring) on T1, then T2 | Yes: algebraic correspondences, Lefschetz on projective Fermat products, Galois sums | No integral claim. It produces classes only on Jacobians, never on Voisin's non-algebraic Weil tori (math/0112247, Thm 1, §3) | Survives, for the targets only |
| O2 eightfold pairing | Algebraicity of W on split Q(√−3) eightfolds A × S, with S an anisotropic Weil surface of class ≡ det A. Lemma 2 then gives A. This is the dimension-8 case of Markman's semiregularity. | Yes: the discriminant depends on the polarization | A sheaf-deformation proof must stay inside the polarized Weil locus (Voisin) | Survives, as a reduction for all nonsplit Q(√−3) sixfolds |
| O3 boundary lifting | Lift a cycle, or a semiregular sheaf, from the toric boundary, where the class is divisorial, to nearby fibres. That is variational HC for the family. | Needs a projective semistable model | A deformation argument that ignores the polarization contradicts Voisin | Negative |
| O4 CM points | The same propagation problem | Yes | As O3 | Negative |

**Recommended next test.**
1. A blind review of Silaev §5 on T1, where N = 4 and only divisors on products of Fermat curves occur, then on T2. The reviewer gets only the source and these outputs.
2. An exact discriminant and period-rank check of the G₃₂-cover family claimed dominant by Severn (hexagon 2610.00246v3), using the AC.2/AD machinery.

## 5. New versus already known

- **Known, with citations above:**
  - Silaev's list, discriminant formula and algebraicity claim;
  - Markman's split hypothesis and the pairing descent (Schoen 1998 Prop. 10);
  - maximal degenerations occurring only in split families (Brosnan);
  - Moonen's special families;
  - HC for Fermat type, m ≤ 20.
- **New here, internally checked only:**
  - the 7-family count, and the observation that Silaev's N = 8 count of 36 is modulo S₈ only (27 modulo units);
  - the polarization types and direct hermitian determinants of A for T1 and T2;
  - the very general Aut via an exhaustive covering test;
  - the T2 boundary data, with B of class [2] and B′ of class [−2], and Lemma 1 attained;
  - the split eightfold A_t × X_t inside J(C_t), and the written-out descent (Lemma 2);
  - the CM type of the special point t = −1, which is primitive with CM field Q(ζ₃₆) and outside Fermat degree ≤ 20;
  - the exact check of Silaev's finite steps, and the Galois-trace repair.

These are small facts; none is a new case of the Hodge conjecture.

## 5a. Review record

**HEURISTIC.** An independent adversarial referee (subagent AEReferee, 2026-12-19) reviewed the first version of this note, with access to the note, scripts, outputs and checkpoints. Because it saw these, the review was not blind.
- It reran both scripts, which came out byte-identical.
- It found Lemma 1, the degeneration bookkeeping, the automorphism test and the eightfold pairing sound.
- It found one major error: the first version said t = −1 was of Fermat type with degree dividing 18. That is corrected in §3.4, and errata are appended to 305b and 305c.
- Its minor items were all addressed: scoping the class to very general members; the hypotheses and N² = 0 in the Corollary; the very general Aut and genus-0 remark; writing out the descent and the det A matching; the Galois-trace step; the count convention; Schoen's class; and wording.

No claim in this note is "verified".

## 6. Sources (all retrieved 2026-12-19)

- Markman, [arXiv 2502.03415v2](https://arxiv.org/html/2502.03415v2) and [arXiv 2509.23403v2](https://arxiv.org/html/2509.23403v2): fetched directly for the quoted lines.
- Silaev, [Zenodo 25101941](https://zenodo.org/api/records/25101941/files/nonsplit-weil-geomded.pdf/content): read in full.
- Brosnan, [arXiv 2609.14169](https://arxiv.org/abs/2609.14169); Mostaed, [arXiv 2603.20268](https://arxiv.org/abs/2603.20268): abstracts.
- Voisin, [math/0112247](https://arxiv.org/abs/math/0112247): Thm 1 and §3.
- Fetched by the literature scouts and quoted in 305b:
  - Schoen 1988 ([numdam](https://www.numdam.org/article/CM_1988__65_1_3_0.pdf)) and the 1998 addendum (Cambridge PDF);
  - van Geemen CIME ([PDF](https://sites.unimi.it/vangeemen/cime.pdf));
  - Moonen–Zarhin ([math/9901113](https://arxiv.org/abs/math/9901113)), Hazama (Compositio 93, numdam), Moonen 2010 ([Doc. Math.](https://ems.press/content/serial-article-files/26094));
  - Gordon's survey ([alg-geom/9709030](https://arxiv.org/abs/alg-geom/9709030));
  - Singerman via secondary sources;
  - Silaev [Zenodo 25101935](https://zenodo.org/records/25101935) and Saller [Zenodo 23199502](https://zenodo.org/records/23199502);
  - the unrefereed Severn ([2610.00246v3](https://hexagonmath.org/pdf/2610.00246v3), [2610.00387v2](https://hexagonmath.org/pdf/2610.00387v2)) and [rStation 56](https://rstation.ai/problems/hodge_conjecture/papers/56).
- Not fetched: Singerman 1972 (HTTP 403), Shioda 1981, van Geemen 1996 (scan only).

# AU-3 · Global obstructions to a divisorial descended source, case (a) G₂₇, N′ = 12

Status: unrefereed working note. No claim here bears on the Hodge conjecture itself. The rStation papers cited are unrefereed AI-agent preprints.

## Verdict

**There is no unconditional global obstruction.** None of the global methods examined excludes an 8-dimensional divisor D ⊂ 𝓗 that carries a flat, Hodge-compatible ψ: H¹_par(U)|_D ≅ H¹_par(U^σ)|_D. What this note does establish:

1. **Structure theorem (PROVED, Theorem 1).** If such a D exists, then:
   - ρ_U(π₁D) is Zariski-dense in the full special unitary group SU(h_U) ≅ SU(3,3) at the U-place. In particular it is irreducible.
   - Every trace tr ρ_U(γ), γ ∈ π₁(D), lies in the fixed field of σ.
   - D is a component of the Hodge locus of Hom(U, U^σ) over 𝓗, and is therefore algebraic.
   - The image of D in the period space of the pair is an *atypical* intersection: expected dimension 0, actual dimension 8.

   So the problem is purely about the image of π₁(D) → π₁(𝓗). Nothing Hodge-theoretic or group-theoretic is left to exploit.
2. **Conditional exclusion (PROVED from AN1-v2, Theorem 2).** If the image of π₁(D) in π₁(𝓗_T) has finite index, then the existing B2 certificates of Proposition AM exclude D. The certificates are one per component, and component coverage is as in AM-2.
3. **Pointwise IVHS criterion (PROVED; evaluation OPEN, Prop. 3).** At every point of D, an explicit 9×9 linear map must differ from the identity by a map of rank ≤ 1. This cannot be evaluated exactly: no point of 𝓗 is known explicitly, and the Galois G₂₇-cover has genus 4 321 (COMPUTED).
4. **Residuals R1–R5 of AN-5.** Theorems 1 and 2 close none of them (§5). The obstacle common to all five is the same missing input: control of π₁(D) → π₁(𝓗).

## 0. Setting (CITED from AN1-v2 §1–2, AM-2 §tab.)

- 𝓗 is the unique 9-dimensional Hurwitz component for G₂₇ = 2×3.A₆, with 12 reflections.
- U is the 3-dimensional reflection representation. H := H¹_par(U) has rank 6 and Hodge numbers (3,3). The same holds for H′ := H¹_par(U^σ) (AM-2 table, line 272, COMPUTED there).
- A *divisorial source* is a D ⊂ 𝓗 of dimension 8 whose period image has dimension exactly 8 (AN1-v2 §0: "divisorial N′ = 12 sources (period image exactly 8)").
- ψ is flat and Hodge-compatible on D. Equivalently, ψ is a flat section of the weight-0 VHS Hom(H, H′)|_D that lies in F⁰ and is invertible.

COMPUTED (au3 script): dim H = 12·1 − 2·3 = 6, and h^{1,0}·h^{0,1} = 9 = dim 𝓗 = dim of the type I_{3,3} domain = h^{−1,1}(Hom(H,H′)).

## 1. Lemma T and Theorem 1 (structure)

**Lemma T** (PROVED; witnesses COMPUTED). Equip p⁺ = M₃(C) with the Jordan triple product {X,Y,Z} = XY*Z + ZY*X. This is the holomorphic tangent space of 𝔇 = SU(3,3)/S(U(3)×U(3)) with its Lie-triple structure. No complex subspace V ⊂ M₃(C) of codimension 1 is closed under { , , }.

*Proof.*
1. Write V = {X : tr(XB*) = 0} with B ≠ 0. The group U(3)×U(3) acts by X ↦ k₁Xk₂*. This action preserves { , , }. By singular value decomposition we may therefore take B = diag(b₁,b₂,b₃) with b₁ ≥ b₂ ≥ b₃ ≥ 0 and b₁ > 0.
2. Case b₁ ≠ b₂. Take X = E₁₂, Z = E₂₁, Y = diag(b₂, −b₁, 0). All three lie in V. Then {X,Y,Z} = Y₂₂E₁₁ + Y₁₁E₂₂, whose pairing with B is b₂² − b₁² ≠ 0.
3. Case b₁ = b₂ ≠ b₃. Use the same construction on the indices (1,3), with Y = diag(b₃, 0, −b₁). The pairing is b₃² − b₁² ≠ 0.
4. Case b₁ = b₂ = b₃. Take X = E₁₂, Y = E₃₂, Z = E₃₁. Then {X,Y,Z} = E₁₁, whose pairing with B is b ≠ 0. ∎

The script checks these witnesses exactly on 219 normalized diagonal B. As an independent cross-check, it brute-forces the full triple products on V for 200 seeded random rational B; none is closed.

**Corollary T.** Let H_R ⊂ SU(3,3) be reductive and stable under the Cartan involution of the base point. If its orbit in 𝔇 has dimension ≥ 8, then H_R° = SU(3,3).
- The holomorphic tangent space of the orbit is p⁺_H = p⁺ ∩ h_C. It is closed under the triple product, since [[p,p],p] ⊂ p for h.
- By Lemma T it has dimension 9, so p_H = p. Since p generates su(3,3) as a Lie algebra (su(3,3) is simple), h = su(3,3). ∎

**Theorem 1** (PROVED, given the setting of §0). Suppose D is a divisorial source with ψ. Then:

- (i) Let M_D be the connected algebraic monodromy group of H|_D. Its real points at the U-place contain SU(h_U) ≅ SU(3,3). So ρ_U(π₁D) is Zariski-dense in SL₆(C) up to the centre, and it is absolutely irreducible.
- (ii) For every γ ∈ π₁(D) we have σ(tr ρ_U(γ)) = tr ρ_U(γ). The same holds for every coefficient of the characteristic polynomial.
- (iii) D is an irreducible component of the Hodge locus of Hom(H,H′) over 𝓗. Hence D is algebraic.
- (iv) In the product period space, the period image of D is an atypical intersection: actual dimension 8, expected dimension 0. Its generic Mumford–Tate group is a proper subgroup of that of 𝓗; it is the "σ-graph" group.

*Proof.*
- (i) CITED: André, *Mumford–Tate groups of mixed Hodge structures and the theorem of the fixed part*, Compositio 82 (1992), Thm 1. This states that M_D is normal in the derived Mumford–Tate group.
- (i), continued. CITED: Moonen, *Linearity properties of Shimura varieties I*, J. Alg. Geom. 7 (1998), §3. Together with the theorem of the fixed part, this gives that the period map of D lifts into a single M_D(R)⁺-orbit in 𝔇. That orbit has dimension ≥ 8, so Corollary T applies.
- (ii) ψ intertwines ρ_U|π₁D with ρ_{U^σ}|π₁D = σ∘ρ_U|π₁D, which gives the trace identity.
- (iii) CITED: Cattani–Deligne–Kaplan, JAMS 8 (1995), Thm 1.1. ψ is a flat Hodge class, so D lies in its Hodge locus, which is algebraic. D is a component because it is maximal among subvarieties carrying ψ: a 9-dimensional carrier is excluded by Proposition AM.
- (iv) The locus in the product period space where Hom has an invertible Hodge class consists of Hecke-type graphs. Each graph has codimension 9 in a space of dimension 18. The period image of 𝓗 has dimension 9 (CONDITIONAL on (S4) holding for 𝓗; this is the generic period rank AM uses). So the expected dimension is 9 + 9 − 18 = 0. ∎

**What Theorem 1 does not give.** (i)–(ii) are *not* contradictory. Subgroups of Γ_𝓗 that are Zariski-dense and have a σ-fixed trace field are plausible. Examples would be arithmetic subgroups of a form defined over a smaller field, embedded diagonally like a Shimura subvariety. They have infinite index in Γ_𝓗, which is consistent with D being a divisor.
- The proved geometric Zilber–Pink and Ax–Schanuel results do not exclude a single maximal atypical component (CITED: Baldi–Klingler–Ullmo, *On the distribution of the Hodge locus*, Invent. Math. 235 (2024); Bakker–Tsimerman, Invent. Math. 217 (2019)). They only give finiteness and structure.
- For level-1 (Shimura-type) VHS, the arithmetic Zilber–Pink conjecture is OPEN. Even if true, it would not forbid one atypical divisor. HEURISTIC: the atypicality (excess 8) makes D "unlikely", but this is not a proof.

## 2. Theorem 2 (conditional exclusion)

**Theorem 2** (PROVED, conditional). Let D ⊂ 𝓗_T be a divisorial source. Assume the image of π₁(D) → π₁(𝓗_T) has finite index. Then the B2-certified braid γ of Proposition AM gives a contradiction.

*Proof.*
1. Some power γⁿ lies in the image of π₁(D). Here one uses the basepoint transport of AN1-v2 Lemma 2(c) and §3, verbatim, with D in place of W.
2. ψ forces P₀(ρ(γⁿ)) = σP₀(ρ(γⁿ)).
3. The certificate's 𝒩 has no cyclotomic factor. This excludes step 2 for every n, exactly as in AN1-v2 Thm A_N, proof. ∎

Known sufficient conditions for the hypothesis, CITED, each needing input that we do not have:
- Nori, *Zariski's conjecture and related problems*, Ann. Sci. ENS 16 (1983), and Napier–Ramachandran, GAFA 8 (1998): the closure D̄ in a smooth compactification has ample, or positive-self-intersection-type, normal bundle. **And** the boundary loops of 𝓗 are accounted for, since these theorems are statements about compact manifolds.
- Goresky–MacPherson / Hamm–Lê Lefschetz: D is a *general* member of an ample linear system. The Hodge locus of Theorem 1(iii) is special, not general, so this does not apply.

GAP: neither condition is verifiable for an unknown Hodge-locus divisor. The boundary of 𝓗 makes the quasi-projective version harder still, because π₁(𝓗) is far from π₁(𝓗̄).

## 3. Pointwise IVHS criterion

**Prop. 3** (PROVED). Let x ∈ D be generic, and assume the period maps of H and H′ are étale at x. The second assumption is (S4) for 𝓗, dimension 9 = 9. Let θ, θ′: T_x𝓗 → Hom(H^{1,0}, H^{0,1}) be the Higgs fields; these are isomorphisms. Then
  Φ := θ′⁻¹ ∘ Ad_ψ ∘ θ ∈ GL(T_x𝓗) satisfies rank(Φ − id) ≤ 1, with kernel ⊇ T_xD.

*Proof.* The Hodge locus of the flat section ψ is locally {ψ^{−1,1} = 0}. These are 9 equations, and their differential is v ↦ θ′_v ψ − ψ θ_v. D has codimension 1, so this map has rank ≤ 1 on T_x𝓗 and vanishes on T_xD. ∎

The criterion is expected to fail generically, which is HEURISTIC: the parameter count is 72 equations against 25 unknowns. But it is a pointwise *algebraic* condition on the IVHS, through Griffiths' multiplication map. On isotypic pieces this is
  A_U ⊗ A_{U^∨} → H⁰(P¹, ω^{⊗2}(Σp_i)) ≅ T*_x𝓗,  with dim = 9.

Evaluating it exactly needs either an explicit point of 𝓗 (12 branch points together with the G₂₇-cover), or the parabolic bundle of U. Neither is available:
- Riemann–Hilbert is transcendental.
- The Galois cover has genus 4 321 (COMPUTED, Riemann–Hurwitz).

OPEN. Even an exact evaluation would only exclude points, not D, unless it were done over all of 𝓗.

## 4. Other routes examined (negative)

| Route | Outcome | Label |
|---|---|---|
| Braid / monodromy of 𝓗 only (Zariski closure of U × U^σ over 𝓗) | Constrains only finite-index subgroups. The divisor image of π₁ is uncontrolled. | PROVED that it is insufficient (Thm 1 shows the D-data are self-consistent) |
| Deligne semisimplicity / rigidity | Gives irreducibility (Thm 1(i)), but no contradiction | PROVED |
| Mumford–Tate / André normality | Reduces to Thm 1(i)–(ii) | PROVED |
| Hodge-locus codimension bound | codim ≤ h^{−1,1} = 9, so a divisor is not excluded by counting | PROVED |
| Sym²/IVHS invariants of θ | Pointwise criterion Prop. 3; not evaluable exactly | OPEN |
| Zilber–Pink / Ax–Schanuel | Atypical, but a single atypical divisor is not excluded | CITED / HEURISTIC |
| Strong approximation (Nori–Weisfeiler) on Γ_D | Γ_D Zariski-dense in a σ-graph Q-group G_D ⊊ G_𝓗. This is consistent: no contradiction mod p either | HEURISTIC |
| Galois conjugation of the cover (τ ∈ Gal(Q̄/Q) extending σ maps the U-part at x to the U^σ-part at τ(x)) | Relates H′ at x to H at a *different* point. No constraint on ψ at x. | PROVED (trivial), no use |

## 5. Residuals R1–R5 of AN-5

- **R1** (pair collisions → 7-dimensional loci in N′ = 11 spaces), **R2** (product strata D_X × Y): these recurse to the same divisor-type problem one level down. Theorem 1 transports with I_{3,3} unchanged, since H stays rank 6, (3,3). But the dimension threshold changes:
  - For R1, a 7-dimensional locus has period image of dimension 7, i.e. codimension 2 in the 9-dimensional domain 𝔇. Lemma T covers only codimension 1. The standard totally geodesic Hermitian subdomains I_{3,2}, I_{2,2}×I_{1,1} and III₃ all have dimension ≤ 6, which suggests the monodromy is again full. But a codimension-2 version of Lemma T is not proved here (GAP).
  - In either case Theorem 2's finite-index hypothesis is again missing. Not closed.
- **R3** (1 660 silent types): Theorem 1(ii) is compatible with silent boundary data. Pure-limit, r = 0 silent types are exactly where traces near the boundary are σ-fixed. Not closed.
- **R4** (19 uncertified pieces): global theorems give no new certificate. Not closed. A further B2 search is the only route found.
- **R5** (component coverage): orthogonal to the global methods. Not closed.

GAP: AM/AN obstructions combine with R1–R5 only through finite-index monodromy. That is exactly what a divisor fails to supply.

## 6. Precise statement of why the examined methods do not close the case

Every obstruction found is a statement about ρ_U restricted to a subgroup of π₁(𝓗): B2, B1, A_N, or Theorem 1(ii). Theorem 1 shows that the subgroup Γ_D = image of π₁(D) is necessarily Zariski-dense with σ-fixed traces. Nothing known forces Γ_D to contain a B2-certified element:
- Theorem 2: finite index would force it.
- Lefschetz-type theorems would give finite index, but do not apply to special (Hodge-locus) divisors in the quasi-projective 𝓗.
- Prop. 3 would decide points, but is not exactly evaluable.

The divisorial case therefore remains **OPEN**. The sharpest form obtained here is: *case (a) N′ = 12 is excluded for every divisor whose π₁ has finite-index image in π₁(𝓗) (Theorem 2). Any surviving divisor is an algebraic atypical Hodge-locus component with full SU(3,3) monodromy and σ-fixed trace field (Theorem 1).*

## Reproducibility

- `python3 research/experiments/au3-divisor-global-obstruction.py > research/experiments/au3-divisor-global-obstruction.out`: exits 0, runtime 0.21 s, all arithmetic in Fractions, seed 20261221.
- sha256 .py `ca931e041c652769b66a46c5a261a422828c6fa7e5d42fae0849cd07880ad20f`
- sha256 .out `b651284b7134ef30ff723bfbeacd7071f90d9f4e00dbd6ae99beff58a611040b`

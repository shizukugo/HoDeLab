# AV-2 · Explicit points of 𝓗 (G27, 12 reflections) and τ-equivariant IVHS data there

**Phase AV, worker AV-2, 2026-12-21.** This note proves no case of the Hodge conjecture. Target: AU-3 Proposition 3 (rank condition on a 9×9 Higgs-field map), for the N′ = 12 divisor case of family (a) in rStation 115 v1 §6 (unrefereed).

Script: `research/experiments/av2-g27-explicit-point.py` → `.out`.
- Exit 0; about 11 s wall time; deterministic (a rerun is byte-identical, checked with `cmp`).
- No floating point: GAP cyclotomics give the spectra; everything else is Python integers and Fractions.
- sha256 of the script: `5440c8dbba7c3144c15088e6ece9bffeb730a62c8149a537f6dc38125896a683`
- sha256 of the output: `b333c570cec1d7b63e90e15e8be46030b411267f84f0b0a4156c2d4d05edbbfe`

No external sources are cited. I fetched no PDFs.

## 0. Verdict
| item | status |
|---|---|
| Explicit points of 𝓗: families of 12-tuples, with explicit Q-rational branch divisors, built as cyclic pull-backs | **COMPUTED / PROVED** (§1) |
| Explicit function-field equations of the cover X (genus 4 321) | **NOT OBTAINED**; obstruction in §4 |
| τ-equivariant Kodaira–Spencer/IVHS block structure at these points, for H and H′ = H¹_par(U^σ) | **COMPUTED** (§2) |
| At 12 of the 19 symmetric types found, θ is **not** an isomorphism. So the period map is not étale there, and AU-3's hypothesis (S4)-at-x fails. This includes an explicit 1-parameter family where rank θ ≤ 5. | **PROVED** (exact, and independent of conventions) |
| AU-3 Prop. 3 at these points | **OPEN**. Equivariance fixes the zero pattern of θ and θ′ but not their nonzero coefficients. There is also a scope remark on Prop. 3 (§3). |

## 1. The construction (PROVED; witnesses COMPUTED)
Fix m and k with km = 12.

**The cover Y.** Let Y → P¹_u be a G27-cover with branch data:
- g₀ at u = 0;
- reflections r₁, …, r_k at u₁, …, u_k;
- g∞ at u = ∞.

These satisfy g₀ r₁ ⋯ r_k g∞ = 1, the elements generate G27, and g₀^m = g∞^m = 1.

**The cover X.** Pull back along u = t^m and normalize: X := (Y ×_{P¹_u} P¹_t)^~.
- X is a G27-cover branched exactly at the 12 points {t : t^m ∈ {u₁, …, u_k}}. The points t = 0 and t = ∞ are unbranched because the local monodromy there is g₀^m = 1 (resp. g∞^m = 1).
- Its monodromy tuple is T_{i,l} = g₀^i r_l g₀^{−i}, for i = 0, …, m−1 and l = 1, …, k.
- The script asserts that this tuple consists of reflections, has product 1, and generates G27.
- AM-2 proved that 𝓗 is the unique component. So **X is a point of 𝓗**.
- τ: t ↦ ζ_m t lifts to X as id × τ and commutes with G. The script asserts that conjugation by g₀^{±1} shifts the tuple by one block.

**Branch divisors.** For any choice of u_i ∈ Q^× that are distinct, the branch divisor ∏(t^m − u_i) is Q-rational. Examples:
- m = 6: (t⁶ − 1)(t⁶ − λ), with λ ∈ Q ∖ {0, 1}.
- m = 4: (t⁴ − 1)(t⁴ − λ)(t⁴ − μ).

**Types found.** The search is a deterministic dynamic program with 6 witnesses per prefix. g₀ runs over class representatives, and each type is listed by (spec g₀, spec g∞).

| m | k | family dim (k − 1) | types | genus(Y) |
|---|---|---|---|---|
| 12, 11, 10, 5 | 1 or 2 | – | **none found**. m = 12 is exhaustive (GAP scratch search over all g). For m = 11, 10, 5, with 0 and ∞ allowed as reflection points, the scratch search was witness-based and is not in the script | – |
| 6 | 2 | 1 | 2: g₀ of order 3, (0, ⅓, ⅔); or of order 6, (⅙, ½, ⅚) | 361 / 721 |
| 4 | 3 | 2 | 6 | e.g. 811 |
| 3 | 4 | 3 | 7 (some with g₀ or g∞ a central ζ₃) | – |
| 2 | 6 | 5 | 4 | e.g. 1 621 |

The list of types comes from witnesses and is a **lower bound**: there is no exhaustive mod-Inn classification. A μ₁₂-symmetric point (branch points μ₁₂) does **not** exist, COMPUTED: no pair (g, r) with g^{12} = (r g^{−1})^{12} = 1 generates G27.

## 2. τ-equivariant IVHS data (COMPUTED; decomposition PROVED)
**Decomposition of H.** Write φ_*C = ⊕_j L_j, where L_j is spanned by t^j: continuation around u = 0 multiplies by ζ^j, around ∞ by ζ^{−j}. The projection formula then gives
H = H¹_par(P¹_t, U) = ⊕_{j ∈ Z/m} H_j, with H_j = H¹_par(P¹_u, V ⊗ L_j) and τ* = ζ^j on H_j.
- V ⊗ L_j is irreducible, because its projective monodromy is that of G27.
- Its Hodge numbers come from the unitary formula h¹⁰ = Σα − 3 and h⁰¹ = Σ_{α≠0}(1 − α) − 3. This is the convention used in the AU-2/AM-2 scripts and is not re-cited here.
- The script asserts Σ_j(h¹⁰_j, h⁰¹_j) = (3, 3) in every case.
- The same is done for H′, with spectra multiplied by a = 17 and by a = 47. Both restrict to σ, and the script asserts the two results agree.

**Tangent side.** T*_x𝓗 = H⁰(P¹, Ω^{⊗2}(B)) has basis t^e dt²/∏(t^m − u_i), for e = 0, …, 8. The τ*-weight of each basis element is e + 2.

**Rank bound.** θ: T_x → Hom(H¹⁰, H⁰¹) is τ-equivariant, so it maps weight c into ⊕_j Hom(H¹⁰_j, H⁰¹_{j+c}). Hence
rank θ ≤ Σ_c min(T_c, N(c)), where N(c) = Σ_j h¹⁰_j h⁰¹_{j+c}.

**Conventions.** Two sign conventions are possible: the direction of the shift ±j/m, and the inversion ambiguity of the tuple convention. Both are computed. The script asserts that every verdict is the same under both.

**Key results** (all COMPUTED in the `.out` SUMMARY):

**m = 6 family.** Branch points {t⁶ = 1} ∪ {t⁶ = λ}. Both types give:
- H_j = (1, 1) for the three j of one parity, and 0 for the other three;
- T = [1, 1, 2, 2, 2, 1] and N = [3, 0, 3, 0, 3, 0];
- so **rank θ ≤ 5 and rank θ′ ≤ 5** (PROVED). The 4 tangent directions of odd weight are killed by both θ and θ′.

**m = 4, 3, 2.**
- 12 of the 19 types are block-incompatible: rank θ ≤ 8 (m = 4), or ≤ 7 (m = 3).
- 7 types are block-compatible: 2 with m = 4, 1 with m = 3, and all 4 with m = 2. For these θ may be an isomorphism, but this is not decided.

**H versus H′.** The eigen-Hodge data of H and H′ coincide, except for the m = 3 types where g₀ or g∞ is a central ζ₃ (σ moves ζ₃). This is expected: σ moves √5, which shows up only on elements of order 5, 10, 15, 30, and those do not occur as g₀ or g∞ here.

## 3. Consequences for AU-3 Proposition 3
1. **(S4) fails at explicit points (PROVED, given the construction).** At every point of the m = 6 family, and at the 10 other deficient types, the period maps of H and H′ are not étale.
   - Assume (S4) holds generically, so θ is generically an isomorphism (CONDITIONAL on (S4)).
   - Then these points lie on the degeneracy divisor Σ = {det θ = 0}, and Σ is non-empty.
2. **Scope remark on Prop. 3 (PROVED, elementary).** As stated, Prop. 3 needs étaleness at a generic x ∈ D. A hypothetical D ⊂ Σ, i.e. a component of the degeneracy divisor of H or H′, is not covered.
   - The proof of Prop. 3 still yields a convention-free variant, **Prop. 3′**: at every point x ∈ D, the map v ↦ θ′_v A − B θ_v (T_x → Hom(H¹⁰, H′⁰¹)) has rank ≤ 1. Here A = Gr_F¹ψ and B = Gr_F⁰ψ.
   - Reason: the 9 functions ψ^{−1,1} vanish on D, so their differentials vanish on the Zariski tangent space of D, which has dimension ≥ 8.
   - Prop. 3′ does not need θ or θ′ to be invertible.
3. **Prop. 3 / 3′ at the explicit points: OPEN.**
   - At an m = 6 point, Prop. 3′ holds automatically on the odd 4-dimensional part, since θ = θ′ = 0 there.
   - On the even 5-dimensional part it depends on the nonzero block coefficients of θ and θ′ in the τ-eigenbases. Equivariance does not determine these. They are IVHS constants of the rank-3 local systems V ⊗ L_j on 4 points, and computing them needs the Gauss–Manin connection or periods of Y.
   - So no explicit point is excluded from, or placed on, a divisor D. More fundamentally, Prop. 3 constrains points of D, and no explicit point is known to lie on any D.

## 4. Why explicit equations were not obtained (obstruction, COMPUTED)
- X has genus 4 321, and |G27| = 2 160. The quotient Y has genus ≥ 361 for every symmetric type found.
- The degree of 𝓗 over the configuration space of 12 points is the number of generating Nielsen tuples divided by 360. It is bounded by #{12-tuples of reflections with product 1}/360. The numerator is 63 857 943 132 795 945 (COMPUTED, Frobenius formula), so the bound is ≤ 1.77·10¹⁴.
  - A point over a Q-rational divisor is therefore defined over a field of degree at most this number. Its actual degree is not computed.
- **Rigid/Belyi route.** There is no rigid specialization with τ of order 12, 11, 10 or 5 (§1). The smallest symmetric bases are 4-point G27-covers (m = 6), which are not rigid. For them the hypergeometric/Belyi route does not apply directly.
- **Valentiner route** (pull back a curve Γ ⊂ C³/G27 = Spec C[F₆, F₁₂, F₃₀] along the quotient map).
  - A point of 𝓗 needs Δ|_Γ = c · (12 simple roots) · (square).
  - The weighted count for Γ of degree (6, 12, 30) in t gives 51 coefficients − 3 = 48 parameters against 39 square conditions, so 9 = dim 𝓗. This matches (HEURISTIC), but it means solving a system of 39 polynomial equations; I did not attempt it.
  - Pulling back Bessis-type lines (3 reflections plus a Coxeter element at ∞) along any rational map cannot reach 12 reflection points. This follows from Riemann–Hurwitz: 0.5n ≤ k + 4 is impossible for n = 30k (PROVED, elementary).

**Sharpest partial construction.** Explicit Q-rational branch divisors with explicit monodromy tuples, giving explicit points of 𝓗 in 1- to 5-parameter τ-symmetric families. At each of them, the exact Hodge decomposition into τ-eigen-pieces and the exact block pattern of θ and θ′ are known.

## 5. Status
- §1: COMPUTED + PROVED.
- §2: COMPUTED.
- §3 items 1–2: PROVED (item 1's non-emptiness statement for Σ is CONDITIONAL on generic (S4)).
- §3 item 3 and the explicit equations: OPEN.
- No divisor D is excluded by this note, and no claim about the Hodge conjecture is made.

# AR-1 blind review: §§3.1, 3.2, 4 + Errata 1–7 (volume-free Weil-class argument)

- Packet: /tmp/ar-packets/ar1-qi-volumefree-final.md (440 lines)
- Recomputed sha256: `7e44bd7d9eb26782a84236e789e93f72239a80b77775eec3ef8931bed17c9c65` (`shasum -a 256`)
- Isolation: only the packet was read. No HoDeLab file was opened; the only access was writing this file. No prior reviews were read. No web sources were fetched. No accidental exposure.
- Exact-arithmetic script: /tmp/ar-blind/chk.py, sha256 `4db93fb35184d113fa7ba7701a72b3076070c44cc31221d5b2726ea292d951bf`, run with `python3 /tmp/ar-blind/chk.py` using Fraction-based Gaussian rationals.
  Output: N(2+i)=5; ζ=(2+i)/(2−i)=3/5+4/5·i; ζ^a are pairwise distinct for a=0..8; ζ^a≠1 for 1≤a≤1000. Because ζ has denominator 5, it is not an algebraic integer, so it is not a root of unity. Separately, 2g−4+r ≥ 2g−1 ⇔ r ≥ 3 (checked for g≤5, r≤7, and it is trivially true in general).
- Upstream status: rStation 66 v1, rStation 40 v4 and the OpenAI Gale preprint are **unrefereed AI-generated preprints**. Everything below that depends on them is conditional on them: CITED (unrefereed).
- This is not a proof of the Hodge conjecture. At most it is a conditional algebraicity statement for W_K(A_t) on one Hurwitz family.

## §3.1: VALID (conditional on rStation 66 Thm B), confidence 0.85
- At M=2 the Fermat curve F_2 is a smooth conic, genus 0, so J(F_2) is a point. Theorem B ("supplied from the full cohomology of powers of J(F_M)") therefore reduces to supply from a point, which consists of images of H^0(pt) under algebraic correspondences. Those classes are algebraic. PROVED, given Thm B.
- The manuscript's description of the sources follows the proof of Lemma 2.1: projective bundles over the Fermat hypersurface F_2^{r−2}, which is the quadric Σu_j²=0 of dimension r−2, together with points (r=2) and projective spaces (r=0). That description matches (2.4). The cohomology of a smooth quadric is spanned by algebraic classes (cellular; plane classes; two rulings in even dimension), and the projective bundle formula preserves this. The same conclusion therefore holds without Shioda–Katsura. PROVED (standard).
- Placement: Theorem B places D on a power of J(Y), while §3.1 places it in H^r(Y^r). These are the same space: aj^* is an isomorphism on H^1, and the Künneth slot H^1(Y)^{⊗r} is algebraically identified. This is a harmless convention difference.
- The independence of the choice of v (line 25) holds because Q[G]⊗E acts by correspondences. VALID.
- The "Koszul-signed" wording is wrong and is corrected by erratum 1. See below.

## §3.2: VALID, with erratum 2; confidence 0.8
- Steps 1 and 2 are faithful summaries of rStation 66 Lemma 2.1 (2.1)–(2.4) and §2.2. CITED (unrefereed).
- Repair (i):
  - For r≥2, R≠0 and w_j≢0, so each H_j is a proper hyperplane. PROVED.
  - A section vanishes at t_j as a section of K_B(D) exactly when its residue there is 0. Hence "Δ ∋ t_j ⇔ w_j=0". PROVED.
- Repair (ii):
  - For r≥3, w_j and w_k are independent linear forms on R, so H_j≠H_k. PROVED.
  - Strictness of H^0(K(D−2t_j)) ⊊ H^0(K(D−t_j)): the degrees are 2g−4+r and 2g−3+r. Both are ≥2g−1 exactly when r≥3 (COMPUTED). Riemann–Roch gives dimensions g−3+r and g−2+r, so the inclusion is strict. PROVED.
  - Erratum 2's statement is correct. The original "deg ≥ 2g−1 when r≥2" bounds D−t_j, which does not suffice.
  - The separate check for g=0, r≥3 is subsumed: for g=0, deg ≥ −1, and h^0(O(−1))=0 agrees with Riemann–Roch.
- The transverse-disk / moving-divisor step correctly transfers Gale (3.7) to the exceptional fibre. The punctured disk lies in U∩|K_B(D)|, where Gale's rule applies. The result is ord χ(γ_j) = e_j | 2, which gives (2.3): m | 2a_j. Pulling back along s_2 gives the exponents 2a_j, which are multiples of m, so the torsor splits. PROVED (modulo Gale's moving-divisor rule, which is CITED and unrefereed).
- r=1 is impossible (product of meridians = 1 in an abelian group). The r=2 and r=0 cases match the upstream text.

## §4: VALID, with errata 1, 6, 7; confidence 0.85
- **Step 1.** u is a morphism, and u_* is the graph correspondence. The degree shift is 0. Pontryagin product = ∧ on H_*(torus) (standard; the Birkenhake–Lange item number is UNVERIFIED, as erratum 4 says). PROVED.
  - The sign in (4.1) is fixed. Permuting the inputs by τ multiplies β_1∧…∧β_8 by sgn τ.
  - For an *ordinarily* alternating ω, u_*ω = ±8!·PD^{-1}(β_1∧…∧β_8), since Σ sgn(τ)² = 8!.
  - For the Koszul-alternating (that is, ordinarily symmetric) tensor the result would be Σ sgn τ · (…) = 0.
  - Erratum 1 is therefore necessary and correct.
- **Step 2.** Independence of β_k is supplied by erratum 6 (verdict below). An eight-element independent set inside the 8-dimensional K-eigenspace H_1(A,C)_{σ'} is a basis. The K-action comes from the central element iI_8 ∈ G, and PD_Y intertwines g^* with (g^{-1})_*. PROVED.
- **Step 3.**
  - λ=2+i is an actual endomorphism, because i is the central group element iI_8, which commutes with ε.
  - deg λ = N(λ)^8 = 5^8, since det_Q = N_{K/Q}(det_K).
  - The nine characters σ^aσ̄^{8−a} are separated because ζ is not a root of unity (COMPUTED, exact).
  - From λ_*∘PD∘λ^* = deg λ·PD: eigenvalue c maps to N^8/c, so σ^8 ↔ σ̄^8.
  - Conclusion: u_*D(ρ_σ) ⊕ u_*D(ρ̄_σ) = W_K(A)⊗C. PROVED.
  - No compatibility of the polarization with K is needed.
- **Step 4.** Rational descent: (Alg⊗C) ∩ H^8(A,Q) = Alg is linear algebra. PROVED.

## Errata
| # | Verdict | Conf. | Justification |
|---|---|---|---|
| 1 | VALID | 0.92 | Gale §2 says alternation is "ordinary tensor interchange, before the cohomological Koszul sign". Gale before (3.5) and rStation 66 Lemma 2.1 both say geometric S_n-invariance ⇔ ordinary antisymmetry. u∘τ=u, so u_* kills geometric anti-invariants and keeps invariants. The computation in §4 Step 1 above confirms a nonzero image. |
| 2 | VALID | 0.95 | COMPUTED: deg K_B(D−2t_j) = 2g−4+r ≥ 2g−1 ⇔ r≥3. The r=2 and r=1 statements match the upstream text and Gale's "r=0 or r≥2". |
| 3 | VALID (standard; §6 is not in the packet) | 0.8 | i is an automorphism, so E(ix,iy) is a polarization, and a sum of polarizations is a polarization. E′(ix,iy)=E′(x,y) because i²=−1. W_K(A) is defined without E. |
| 4 | VALID (labelling) | 0.9 | Citation numbers are UNVERIFIED. The statements are standard. |
| 5 | VALID (the "not used by §8.2" part is UNVERIFIED: §8.2 text not in packet) | 0.7 | At M=2 all local monodromy eigenvalues are ±1 and real. In the Chevalley–Weil formula the fractional term is therefore symmetric under ρ↔ρ̄, so m_{1,0}(ρ)=m_{1,0}(ρ̄) and D(ρ) has type (a,a). Here it is (4,4), consistent with signature (4,4). For order ≥3 inertia this fails in general (e.g. cyclic covers with non-real characters). Coefficient-field remark: Prop 3.1 is stated over C, so enlarging E is harmless. |
| 6 | VALID | 0.88 | See the detailed argument below. |
| 7 | VALID | 0.95 | Pure wording. It agrees with erratum 1, Gale §2 and Gale (3.5). |

**Erratum 6 in detail.**
- π is surjective and aj^* is an isomorphism, so j^* is injective on H^1. Its image S is a sub-Hodge structure.
- ⟨y, j_*PD_Y(j^*x)⟩ = ±∫_Y j^*x ∪ j^*y.
- A polarization restricted to a sub-Hodge structure is a polarization (Hodge–Riemann), hence nondegenerate. So x ↦ j_*PD_Y j^*x is injective. PROVED.
- Convention robustness (PROVED here): suppose the f_k(v) lay in ε·H^1 for the *other* action convention, i.e. in im ι(ε) with ι(g)=g^{-1}, rather than in S. Cup product is G-invariant, so the adjoint of ε is ι(ε). The pairing im ε × im ι(ε) is then perfect: ⟨εx, ι(ε)y⟩ = ⟨εx, y⟩. So independence of the β_k holds under either identification in (1.1).

## Item 3: new gaps or convention mismatches
None blocking. Two harmless differences:
- (a) Theorem B places the determinant on J(Y)^r; §3.1 places it on Y^r. Identified via aj.
- (b) Theorem B speaks of J(F_M) for the Fermat curve, while §3.1 uses the Fermat quadric hypersurfaces F_2^{r−2}. At M=2 both give algebraic sources: J(F_2)=pt, and quadrics are cellular.

Residual dependence:
- The whole chain is conditional on the unrefereed rStation 66 / rStation 40 v4 / Gale preprints. In particular this covers integral Brauer induction with perfect contractions, and detection on the exceptional Abel fibre via weights (Deligne Hodge III 8.2.5, CITED).
- The definitions-block facts (1.1) and signature (4,4) are taken as given. They are UNVERIFIED here.

## Overall verdict
§3.1 VALID (0.85), §3.2 VALID with erratum 2 (0.8), §4 VALID with errata 1, 6, 7 (0.85). Errata 1–7 are all VALID (confidences above).

**Overall: VALID conditional on the cited unrefereed preprints (confidence 0.8).** The result is that W_K(A_t) is algebraic for t∈H. This is not a proof of the Hodge conjecture.

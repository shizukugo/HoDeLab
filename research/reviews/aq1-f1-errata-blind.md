# AQ1 — Blind referee audit: packet p1 (§3.1, §4, Errata 1–3)

- Packet: `/tmp/aq-packets/p1-f1-errata.md`, 232 lines, sha256 (recomputed) `dfc99dd5e52227bb7ebe7a168629586b361236917ed2ada3c8ee288f682b741b`
- Isolation: I read only this packet (and listed `/tmp/aq-packets/`, so I saw that a file `p2-allpowers-r1-r6.md` exists; I did not open it). I opened no HoDeLab file except to write this report. No git, no sub-agents, no web fetches.
- Scratch: `/tmp/aq-rev-1/chk.py` (sha256 `3d9c6da3e87229f49549351b1cdc329ba97f22ac5b686a5bbe763431a2638b21`), output `/tmp/aq-rev-1/out.txt` (sha256 `e54cb2c35f6d389f401308c78374efa05c46d4c05206d2d78fb6c351a6f066fe`). Command: `python3 chk.py`. Integer arithmetic only.
- Nothing here, and nothing in the packet, amounts to a proof of the Hodge conjecture. At most the packet claims algebraicity of Weil classes on one specific family, and that claim depends on an upstream theorem that is not shown in the packet (see §3.1).

## Verdict table

| Item | Verdict | Confidence |
|---|---|---|
| F1 (Erratum 1) | VALID for the internal sign question; the upstream provenance is a GAP, inherited from §3.1 | 0.85 |
| F2 (Erratum 2) | VALID as arithmetic; the surrounding §3.2 is not in the packet | 0.6 |
| F3 (Erratum 3) | VALID | 0.8 |
| §3.1 (as corrected by Erratum 1) | GAP: the content of the input theorem cannot be checked from the packet | 0.7 |
| §4 (Prop. 4.1) | VALID, conditional on Prop. 3.1 | 0.85 |
| **Overall** | **GAP**: the errata close F1–F3 and add no new convention mismatch. The remaining gap is that "rStation 66 Theorem B" is used unseen. | 0.75 |

## Detailed findings

### Check 2: the convention, and computing u_* on the determinant tensor

**Geometric S_n action.** For the swap s on Y×Y and degree-1 classes a and b, with a⊗b := p₁*a ∪ p₂*b:

s*(a⊗b) = p₂*a ∪ p₁*b = (−1)^{1·1} p₁*b ∪ p₂*a = −b⊗a.

In general, for τ∈S_n acting on H¹(Y)^{⊗n} ⊂ Hⁿ(Yⁿ), the geometric action is the ordinary permutation of factors multiplied by sgn(τ). It follows that:
- an ordinarily alternating tensor ω = Σ sgn(τ) α_{τ(1)}⊗…⊗α_{τ(n)} is geometrically **invariant**;
- an ordinarily symmetric tensor (which is the same thing as the "Koszul-signed alternating" tensor) is geometrically **anti-invariant**.

This is exactly what Gale's (3.5) says: "A geometric permutation of these degree-one factors includes its Koszul sign, so invariance under S_n means ordinary antisymmetry."

**Effect of u_*.** u∘τ = u for every τ, so u_*τ_* = u_*. Hence u_* kills every geometrically anti-invariant class. The Pontryagin computation (4.1) gives

u_*(α₁⊗…⊗α₈) = ± PD⁻¹(β₁∧…∧β₈).

The sign here depends only on the degrees. With all degrees equal to 1, the cross-product/cap sign (−1)^{|b|(dim μ − |a|)} is the same for every ordering of the factors. Applying this to ω:

u_*ω = ± Σ_τ sgn(τ)·sgn(τ) β₁∧…∧β₈ = ±8!·β₁∧…∧β₈ ≠ 0, provided the βₖ are independent.

Applying it to the ordinarily symmetric tensor gives Σ_τ sgn(τ)(…) = 0.

**Exact check (`chk.py`), n = 2, 3, 4.**
- The ordinarily alternating tensor is geometrically invariant, and u_* sends it to n!·e₀∧…∧e_{n−1}: the outputs were 2, 6 and 24.
- The ordinarily symmetric tensor is geometrically anti-invariant, and u_* sends it to 0.
- n = 8 was not enumerated because it takes 8!² steps. The general argument above covers it.

So under the ordinary-alternation convention, u does **not** annihilate D(ρ_σ). Under the original §3.1 wording it would, which is F1.

**The convention forces itself.** The Koszul-alternating "determinant" depends on the choice of basis and is not even well defined up to scalar. For example, e₀e₁+e₁e₀ and (e₀+e₁)e₁+e₁(e₀+e₁) = e₀e₁+e₁e₀+2e₁e₁ are not proportional (computed in `chk.py`). Moreover, the graded r-th power of an r-dimensional odd space is Sym^r, which is not a line. So the phrase "the determinant **line** D(ρ′)" on line 21 only makes sense with ordinary alternation.

**Consistency across §3.1 and §4.** §4 Step 2 already says: "the tensor is alternating for ordinary interchange as in Gale §2". Erratum 1 replaces the only contrary phrase in §3.1, "Koszul-signed alternating tensor on separate slots". After the erratum, both sections use ordinary alternation, and that is also Gale §2's convention ("Symmetry and alternation refer to ordinary tensor interchange, before the cohomological Koszul sign").

One cosmetic point: §4 Step 2 says "(with Koszul sign conventions absorbed; …)". This is harmless but should be deleted, because it echoes the old wording.

### F1 / Erratum 1 — VALID for the sign question (0.85)

Each claim in the erratum checks out:
- "invariant under the geometric permutation action exactly when it is ordinarily antisymmetric": verified above.
- "the addition map u, which is S₈-invariant, does not kill it": verified.
- "(A geometrically anti-invariant class would be killed …)": correct.

**Residual gap.** F1 also asked to "confirm this is the line the upstream results supply". The erratum argues this from the *Gale preprint's* convention. The supplying result, however, is "rStation 66 Theorem B", which is not quoted in the packet. The Gale Lemma 3.4 that is shown is a different statement: it covers cyclic covers with faithful χ and Jac(F_1m) sources, while §3.1 concerns non-abelian G with quadric F₂ sources.

The basis-independence argument above shows that only the ordinary-alternating line is well defined, so any theorem that supplies a *line* must mean that one. That strongly mitigates the gap, but I cannot verify it textually. Separately, the erratum's label "resolution PROVED here" is fair for the sign computation only.

### F2 / Erratum 2 — VALID as arithmetic (0.6)

deg K_B(D − 2t_j) = (2g − 2) + r − 2 = 2g − 4 + r, and 2g − 4 + r ≥ 2g − 1 ⇔ r ≥ 3. Both statements are correct.

"r = 1 cannot occur for a connected cyclic cover" agrees with Gale's proof of Lemma 3.4: "The images of the branch meridians have product one in Δ … Thus r = 0 or r ≥ 2."

I cannot confirm that §3.2(ii) really needs only r ≥ 3, or that r = 2 is "treated separately", because §3.2 is not in the packet. Confidence is lowered for that reason.

### F3 / Erratum 3 — VALID (0.8)

iI₈ ∈ G is central, so it acts on J(Y) by an automorphism that preserves A. Pulling back the positive Riemann form E by the holomorphic automorphism i gives a positive form, and a sum of positive forms is positive. So E′ = E + E(i·, i·) is a polarization, and E′(ix, iy) = E(ix, iy) + E(−x, −y) = E′(x, y), i.e. it is K-compatible.

If E is integral, E′ is already integral, so "an integral multiple" is harmless. W_K(A) = ∧⁸_K H¹ does not involve E, so the claim "does not depend on this choice" is correct.

§6 itself is not in the packet. §4 states, correctly, "No compatibility of a polarization with K is needed".

### §3.1 — GAP (0.7)

- **Line 23 (algebraicity of the sources).** The argument is sound *given* Theorem B: smooth quadrics, projective bundles over them, points and projective spaces all have algebraic cohomology, and correspondences preserve algebraicity.
- **Independence of v.** Changing v by T ∈ E[G] acts by T^{⊗r} on the slots, which is an E-combination of graph correspondences. This is acceptable.
- **The gap.** The packet asserts the content of Theorem B (non-abelian G, inertia 2, F₂ sources) without quoting it. In particular, its tensor convention is only inferred, and so is its applicability to the 18-branch-point G-covers.
- **Proposition 3.1** follows formally once Theorem B is granted.

### §4 — VALID, conditional on Prop. 3.1 (0.85)

- **Step 1.** Correct. The degree shift is 2(8 − 8) = 0. The sign is uniform, as shown above.
- **Step 2.** The parenthetical "(the βₖ are independent)" has no justification in the text, but it holds:
  - β_k = ε·PD_Y(f_k(v)), and PD_Y(f_k(v)) lies in the image of ε^ι, where ι is the positive (Rosati/inversion) involution.
  - ε restricted to im(ε^ι) is injective, because εε^ι ≠ 0 (tr(εε^ι) > 0 for a positive involution) and both images have rank 1 over the matrix factor.
  - Recommended (P3): add this sentence.
- **Step 3.** Checked:
  - (2+i)/(2−i) = (2+i)²/5 = (3+4i)/5. It is not an algebraic integer, so it is not a root of unity, and the nine characters σ^a·σ̄^{8−a} are separated.
  - The Poincaré duality eigenvalue rule c ↦ N(λ)⁸/c sends σ⁸ to σ̄⁸.
  - deg λ = N(λ)⁸.
  - All of this is correct.
- **Step 4.** Correct: rational descent, (Alg ⊗ C) ∩ H⁸(A, Q) = Alg.

## Overall verdict: GAP (confidence 0.75)

Errata 1–3 correctly close F1, F2 and F3 and introduce no new convention mismatch. Ordinary alternation is used consistently across corrected §3.1, §4 and Gale §2/(3.5), and u_* sends the determinant line to ±8!·PD⁻¹(β₁∧…∧β₈) ≠ 0.

The chain is not VALID end to end only because its key input, rStation 66 Theorem B, is asserted rather than shown.

## What remains undecided
1. The exact statement of rStation 66 Theorem B: its tensor convention, its hypotheses, and whether it applies to these G-covers.
2. The §3.2(ii) and §6 contexts behind Errata 2 and 3.
3. The exact Birkenhake–Lange item for the Pontryagin ring, which the packet itself marks "UNVERIFIED". It was not fetched; the fact is standard.

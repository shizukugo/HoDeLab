# 305c · Phase AE.3: exploitable structure and the opening scan

**HEURISTIC — read first.** [AE state](../state/ae-run.md) · [305a](305a-ae1-targets.md) · [305b](305b-ae2-failures.md) · script [`ae3-structure.py`](../experiments/ae3-structure.py) → [`ae3-structure.out`](../experiments/ae3-structure.out). Command: `python3 research/experiments/ae3-structure.py > research/experiments/ae3-structure.out` (0.3 s, deterministic, all assertions pass). This checkpoint proves no case of the Hodge conjecture.

## 1. Correspondence to Fermat varieties (AE.3.2): the structure T1 and T2 have and a general nonsplit sixfold lacks

**CITED (Silaev, Zenodo 25101941, Prop. 5.1, Cor. 5.2, Prop. 5.3; unrefereed).** Put r = N − 2.
- For each target, C^r/G_r ≅ X^r_n/H, a quotient of the Fermat variety.
- N = r + 2 hyperplanes in P^r are projectively rigid, so this quotient does not depend on b.
- So the Weil line ⊗_{j∈J} ∧^r V_j is the image of a fixed Fermat class under a correspondence that moves with b.

**PROVED (internally checked; exact; ae3 Part 1) — the finite steps.**
- **T1 (J = {1,7,13}):**
  - The three characters ja of the Fermat surface X²₁₈ have types (0,2), (1,1) and (2,0), which are the types of ∧²V_j.
  - All 27 choices of inductive splitting have c ≢ 0, and each admits exactly one perfect matching of the six resulting curve characters into Hodge pairs, valid for every unit u. The script prints 27 of 27, with one matching per choice.
  - Silaev's Example 5.4 matching is among them.
- **T2, and every n = 6 row:** the character a is Hodge for both units. It has a decomposition into Hodge blocks of lengths (2,2,4), i.e. points, points and a (1,1) class on a Fermat surface. For T2 it is (3,3) + (3,3) + (1,3,4,4).

**HEURISTIC — internal reading of the geometric steps; no blind review.**
- **Prop. 5.1.** C(C^r)^{G_r} = C(e₁,…,e_r)(w) with w = ∏y_k and w^n = ∏_i ℓ_{b_i}^{a_i}. Its degree over C(e) is n: n^r·r! / (n^{r−1}·r!), and the cover is irreducible because gcd(n, a) = 1. C^r/G_r and X^r_n/H are both normal and finite over P^r with the same function field, so they are isomorphic. With rational coefficients this gives H^r(C^r)^{G_r} ≅ H^r(X^r_n)^H.
- **The eigenspace in Prop. 5.1.** The ζ^j-eigenspace of H^r(C^r)^{G_r} is exactly ∧^r V_j. Invariance under {c : Σc_k ≡ 0} forces every Künneth factor to carry the same character, which rules out the H⁰ and H² factors.
- **Cor. 5.2.** The Pontryagin product sends ⊗_{j∈J} ∧^r V_j to a nonzero wedge of complementary determinant lines in ∧^{6} H₁(A). Projecting to W uses the K-action, which is algebraic.
- **Prop. 5.3.** The inductive-structure correspondence is an isomorphism on primitive character spaces with c ≠ 0 (Shioda–Katsura). Each Hodge pair is a combination of rational (1,1) classes (Lefschetz), and the Galois sum is rational.

I found no gap at this level. Prop. 6.1, the Hodge ring of the generic member, is a "sketch" in the source, with numerical Lie-algebra ranks. It is needed only for "HC holds for the Hodge-generic member", not for "W is algebraic on every member".

**Why this does not reach the 9-dimensional nonsplit locus.**
- **PROVED, the dimension count.** A cyclic cover's new part has dimension (N−2)φ(n)/2, so N ∈ {4,5,8} (Silaev Prop. 3.1), and the family dimension N − 3 is at most 5.
- **HEURISTIC, the rigidity hypothesis.** The method needs N = r + 2, so that the Sym^r model is rigid. A family whose Weil line is not the image of a rigid model gets nothing from it.

## 2. Boundary degenerations (AE.3.1)

**PROVED (internally checked; exact; ae3 Part 2).** For every two-point collision, the script checks the stable limit's arithmetic genus and the relation d_j(A) = d_j(abelian part) + [unipotent], for every unit j.
- **T1:**
  - No collision is unipotent on the new part, and every limit has compact type (b₁ = 0).
  - The components are rigid three-point cyclic covers, so the limit is CM.
  - So the period image of A_t is compact, and the boundary of the Hurwitz curve maps to CM points.
- **T2, unipotent collision:** the new part is unipotent exactly when two exponents 3 collide (c = 0, six nodes, b₁ = 3). The limit is a torus of C-dimension 2, i.e. K-rank 1, extended by the abelian part
  - B = new part of (6;1,3,3,3,4,4): K-dim 4, signature (2,2), det 96, class [2], nonsplit.
- **T2, two such collisions:** the abelian part becomes
  - B′ = new part of (6;1,3,4,4): K-dim 2, signature (1,1), det −8, class [−2], anisotropic.
- **Relation.** det A = −det B = det B′ modulo norms, as the vanishing cycles form hyperbolic K-planes.

**PROVED (exact) — maximality.** The (3,3) form of class [−2] has Witt index exactly 2: the residual binary form of class [−2] is anisotropic, because 2 is not a norm from Q(√−3). So every degeneration of a nonsplit Q(√−3) Weil sixfold has K-toric rank at most 2. T2 attains this bound. This agrees with Brosnan (arXiv 2609.14169, preprint): maximal unipotent degeneration occurs only for (−1)ⁿ.

The limit Weil class is the toric class tensored with W(B′). W(B′) ⊂ H²(B′) is divisorial and algebraic by Lefschetz.

## 3. Intermediate quotients and pairing (AE.3.2)

**PROVED (exact; ae3 Part 3).**
- **T1.** The order-6 part X_t of J(C_t) is the new part of the Z/6-cover (1,4,4,3) at the same t. With K acting by δ = 2σ² + 1 it has K-dim 2, signature (1,1), det −72, class [−2].
  - So A_t × X_t ⊂ J(C_t) (up to isogeny) is a **split** Weil eightfold of signature (4,4).
- **T2.** A(T2) × B′ is a split Weil eightfold.
- X_t and B′ come from the same branch datum (6;1,3,4,4). That datum is in Moonen's list of special families (Doc. Math. 2010, Table 1; scout).

## 4. Special CM fibres (AE.3.3)

**PROVED (exact).** At t = −1 the T1 curve y¹⁸ = x(x²−1)⁴ has an automorphism of order 36. The quotient has signature (0;4,9,36), so the point is rigid and CM. The T1 boundary limits are CM of Fermat type, with degree dividing 18.

**CITED.** Shioda 1981 Thm 4.4, via Gordon's survey Thm 4.5: HC holds for abelian varieties of Fermat type of degree m ≤ 20.

**HEURISTIC.** These points add nothing for the family without a cycle constructed over the family.

## Openings, the sub-problem each reduces to, and sanity checks

| Opening | Sub-problem it reduces to | Projective? | Rational? | Integral or Kähler overreach? | Verdict |
|---|---|---|---|---|---|
| O1 Silaev's rigid Fermat model (T1, T2 only) | Independent verification of Prop. 5.1–5.3 (and 6.1 for the generic Hodge ring). Finite steps checked exactly here. | Yes: algebraic correspondences between projective varieties, and Lefschetz (1,1) on projective Fermat products | Yes: Galois sums, denominators from \|G_r\| | No integral claim. Classes are produced only on Jacobians of algebraic curves, never on the non-algebraic Weil tori of Voisin's counterexample. | **Survives**, as a verification problem for the targets. It does not reach the 9-dimensional locus. |
| O2 Pairing to a split eightfold | Algebraicity of W on split Q(√−3) Weil eightfolds A × S with S an anisotropic surface of class [−2] (a 10-dimensional subfamily), followed by Schoen's Prop. 10 descent. Markman's semiregularity is special to genus 3. Severn 2610.00387 Thm A claims split eightfolds; it is unrefereed. | Yes, the product polarization is essential to the discriminant | Yes | A sheaf-deformation proof must stay in the polarized Weil locus (Voisin). | **Survives**, as a reduction for every nonsplit Q(√−3) sixfold, not only the targets. The open step is in dimension 8. |
| O3 Degeneration (T2) | Lifting a cycle, or a semiregular sheaf, from the boundary, where the limit class is toric ⊗ W(B′) and divisorial, to nearby fibres. This is variational HC for this family. | Needs a projective semistable model | Yes | A log-deformation argument that ignores the polarization would contradict Voisin. | **Negative:** it reduces to a problem at least as hard as the original. |
| O4 CM fibres (T1) | Same propagation problem. | Yes | Yes | Same as O3. | **Negative.** |

**Recommended next test.**
- A blind review of Silaev §5, Prop. 5.1–5.3, restricted to T1 (N = 4: only divisors on products of Fermat curves) and then T2. The reviewer gets only the source and our exact output.
- Second: an exact discriminant and rank check of the dominant G₃₂-cover family claimed by Severn (2610.00246v3), using the AC.2/AD machinery.

**Unverified / pending.**
- No blind review in AE.3.
- Silaev Prop. 6.1 was not re-derived.
- The CM types of the boundary points were not computed.

---

**Erratum (appended 2026-12-19, after the adversarial review recorded in [ae-silaev-bottleneck.md](../notes/ae-silaev-bottleneck.md) §5a; the text above is unchanged).**
1. **§4 and the table row O4.** The point t = −1 is CM by Q(ζ₃₆), with a primitive type, and is not of Fermat type of degree ≤ 20 (`ae3-structure.out` Part 4). Only the boundary limits have Fermat degree dividing 18.
2. **§1, Cor. 5.2 reading.**
   - "Projecting to W uses the K-action" is replaced: the Pontryagin image already lies in the line ℓ_J ⊂ W ⊗ C.
   - A missing step is added: the three Γ_K-conjugate terms of the rational Fermat class can cancel in ℓ_J. They are separated by character projectors built from automorphisms, and rationality of Alg ∩ W then gives all of W.
3. **O2.** The pairing surface S must have class ≡ det A, not only [−2]. The descent is written out as Lemma 2 in the note.

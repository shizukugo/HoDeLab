# AE referee report (independent adversarial review, not blind)

**HEURISTIC — provenance.** Subagent AEReferee (reviewer), 2026-12-19. It had access to the first version of `research/notes/ae-silaev-bottleneck.md`, the AE scripts and outputs, and checkpoints 305a–305c. The report is copied verbatim below. The author's responses are recorded in the note §5a and in the errata appended to 305b and 305c.

---

# Referee report: `research/notes/ae-silaev-bottleneck.md`

**Overall: minor revision.** I found nothing fatal. One labelled-PROVED statement is false (major, §3.4). The other problems are minor.

**Reruns:** I ran both scripts again. `ae1-invariants.out` and `ae3-structure.out` came out byte-identical to the committed files, and all assertions passed.

## Verdict per item

**1. Numbers — minor.** Every number in the table, §1 and §3.2–3.3 matches the outputs: genera, family dimensions, the isogeny factors, the polarization types (1,1,1,2,6,6) and (1,1,1,1,3,6), the dets −4608, −1152, 96, −8 and −72, the classes, signatures, Moonen counts 2/1 and 12/5/9, the bounds μ = 11/9 and 8/3 with index ≤ 4/3, the 240 symmetries, the signature (0;4,9,36), 27/27, and the (2,2,4) blocks. Two problems:
- **Line 5:** "Every number below is printed by one of two committed scripts" is too strong. N ∈ {4,5,8}, the index bound 7, the 9-dimensional locus and m ≤ 20 are cited, not printed.
- **Line 9:** the link `../checkpoints/305-phase-ae.md` points to a file that does not exist.

**2. Lemma 1 and Corollary — OK.**
- Meyer applies: the trace form h(x,x) has dimension 12 and signature (6,6). Two hyperbolic K-planes split off (the second step uses the indefinite dimension-8 complement). Then det U ≡ det h, and a binary U is isotropic ⇔ −det U is a norm ⇔ det U ≡ −1.
- For class [−2], 2 is inert in Q(√−3), so it is not a norm, and the Witt index is exactly 2.
- In the Corollary, E(Nx,Ny) = −E(x,N²y) needs N² = 0. That holds because the weight is 1 (Landman), but the note should say so.
- The Corollary itself is scoped correctly. **Summary item 3 (line 17)** drops the hypotheses "polarized family with K acting, quasi-unipotent monodromy".

**3. ae3 Part 2 bookkeeping — OK.**
- Node counts are right: gcd(n,c), or n when c = 0. Component counts gcd(n, exponents) are right, and the d_j formula holds for disconnected covers when j is a unit.
- [c = 0] is the right toric term. For c ≠ 0 the nodes have a nontrivial stabilizer, so no primitive character occurs in H₁(graph). For c = 0, H₁(graph) consists of the characters j ∈ {1,3,5}, which gives K-rank 1.
- Gr^W₁ with the induced form is H¹ of the normalization with its cup product (Clemens–Schmid). The bubbles have genus 0, so its new part is the new part of J(main).
- The relation det A ≡ −det B ≡ det B′ is the correct splitting W₁ = W₀ ⊕ U with U^⊥ hyperbolic, and the numbers confirm it (−1152/−96 = 12 and −1152/−8 = 144 are norms).

**4. Very general Aut — minor.**
- The necessary conditions in `overgroups()` are correct. Branching lies only over cone points, with local degree e dividing m, and a cone of order m/e when e < m. Riemann–Hurwitz gives 2k+2 preimages, the orbifold Euler characteristic scales by k, and the index is ≤ ⌊(11/9)/(1/6)⌋ = 7.
- The note never says why Γ′ must have genus 0 (P¹ cannot cover a curve of positive genus). That is needed for both "4-cone" (T1) and "≥ 8 cone points" (T2).
- **Line 55:** "on an uncountable set of t" is not enough for T2, whose family has dimension 5: an uncountable set can sit inside a proper subvariety. Replace it with "for t outside no countable union of proper closed subsets", or "on a Zariski-dense set".

**5. Seven geometric families — OK, with a sharpening.**
- a ↦ −a with y′ = ∏(x−b_i)/y gives the same curve with σ replaced by σ⁻¹. Conjugating K gives h′ = −h̄, so det h′ = (−1)⁶ det h: the same class.
- I recounted. Silaev's N = 8 total of 36 is reproduced **only without** identifying units: 1 (n=3) + 4 (n=4) + 31 (n=6). Modulo (Z/n)* the total is 27.
- So his operative convention for n = 6 is "S_N only". The inconsistency is between his stated convention and his counts, and n = 18 is treated differently (there (1,4,4,9) and −a are not Γ_K-equivalent). Say this precisely rather than "13 is inconsistent".

**6. Split eightfolds — minor.**
- On X_t, δ = 2σ²+1 is correct: σ² acts as ζ₃^{±1} on the characters j = 3, 15. Both parts have symmetric signatures (3,3) and (1,1), so either orientation gives (4,4). For even K-dimension the det class does not depend on the orientation.
- A and X are orthogonal isotypic parts, so the det is the product: −4608·−72 = 576².
- Markman §11.5 Step 2 does use [S2, Prop. 10] to go from the split sixfold A₁×A₂ to the fourfold A₁. So "used the same way" is accurate.
- But **line 76** says Prop. 10 "runs from sixfolds down to fourfolds", while **line 132** applies it from eightfolds to sixfolds. Either quote a dimension-free statement, or write out the elementary Künneth argument (contract with W(S) ⊂ NS(S), on which the cup product is nondegenerate) and label it PROVED.
- **Line 147 (O2):** S "of class [−2]" only covers class [−2]. To be "a reduction for all nonsplit sixfolds", S must have class ≡ det A (any negative class occurs for a (1,1) surface).

**7. Internal reading of Silaev Prop. 5.1–5.3 — minor; the HEURISTIC label is appropriate.** The function-field degree n^r·r!/(n^{r−1}·r!) = n, normality, finiteness and the ∧^r V_j eigenspace argument (with Koszul signs) all check. One step is not addressed:
- **Nonvanishing of the W-component of the rational class (T1, |J| = 3).** The rational algebraic class is a Galois-orbit sum. Its three Γ_K-conjugate terms, which permute the J-labels across the three Fermat-surface factors, all land in the same line W_J. Their sum is Tr_{L/K}(cℓ)·ω, which can vanish. The fix is to twist by a Fermat automorphism g (c ↦ cχ(g)) to make the trace nonzero.
- The note's "Pontryagin product … nonzero" covers only a single tensor, not this sum.
- 305c's "Projecting to W uses the K-action" needs a generic α ∈ K. δ alone does not separate: ∧⁶δ = −27 on the (6,0), (0,6), (4,2) and (2,4) parts.
- The note should replace the implicit "no gap" with an explicit list of unverified steps: this trace step, the nonzero a-component of the join for N = 8 (Ran/Shioda), and Prop. 6.1 (a sketch).

**8. Overclaims — one major, the rest minor.**
- **Major, line 136 (PROVED) and the 305b CM row.** "T1 at t = −1 … hence of Fermat type with degree dividing 18" is false.
  - C₋₁ is the Z/36-cover y³⁶ = u(u−1)⁸, with u = x², exponents (1,8,27) and signature (0;36,9,4), so it is a quotient of F₃₆.
  - I computed its CM type: Φ = {1,5,7,11,19,23} ⊂ (Z/36)*, and its stabilizer is trivial. So A₋₁ is a simple CM sixfold with CM by Q(ζ₃₆), and it is not of Fermat type of any degree dividing 18.
  - The m ≤ 20 citation on line 138 therefore does not apply at t = −1. Only the boundary limits (three-point Z/18 covers) have degree dividing 18.
- **Minor, line 74:** "[−2] for every compatible polarization" holds for the very general member, where End⁰ = L. At special members such as t = −1, End⁰ ⊇ Q(ζ₃₆), so r = 1 is odd and Lemma 2.1 allows the class to change by N_{F/Q}(λ) for F = Q(ζ₃₆)⁺. [INFERENCE, not fully checked: 24 ≡ [2] looks like a local norm everywhere, so A₋₁ may carry a split polarization, in which case Markman would apply there.] At minimum, restrict the claim to the very general member.
- **Minor, line 76 (evidence):** "Schoen 1998 covers one class only" is right, but its source (per 305b) gives only the sign of the invariant. The note should say which class this is and why: it is the split class [−1]. An étale Z/3-cover of a maximally degenerate genus-4 curve gives a Prym of torus rank 6, so W₀ is a K-Lagrangian, and the class is split by the note's own Corollary or by Brosnan. This is what "the targets are not covered in the refereed literature" rests on.
- The Brosnan, Markman (Lemma 3.1.3, Thm 1.5.1, "special to genus 3", §11.5) and Voisin attributions match the sources. The note claims no case of the Hodge conjecture.

## Required fixes
1. **Line 136:** split the statement. The boundary limits are of Fermat type with degree dividing 18. The point t = −1 is CM by Q(ζ₃₆) with a primitive type, so it has Fermat degree 36 and lies outside Shioda's m ≤ 20. Apply the same correction to the 305b CM row and the 305c §4 line that repeat the claim.
2. **Line 74:** add "for the very general member", and add a remark on extra polarizations at special points.
3. **Line 17:** restate the Corollary's hypotheses. In the Corollary, state that N² = 0 (weight 1).
4. **Line 55:** replace "uncountable set" with "very general / Zariski-dense", and add that Γ′ has genus 0 because the cover is from P¹.
5. **Lines 132 and 147:** give the 8→6 descent as a proof, or cite a general form of Prop. 10. Change S's class to "≡ det A", or restrict the claim to class [−2].
6. **§3.1:** add the Γ_K-trace nonvanishing step and its twist fix, and list the unverified steps under HEURISTIC.
7. **Line 35:** record that Silaev's 36 equals the S₈-orbit count (1+4+31) and not the unit-orbit count (27).
8. **Line 76:** name Schoen's class (split, [−1]) and give the maximal-degeneration justification.
9. **Lines 5 and 9:** soften "every number printed", and fix or remove the missing `305-phase-ae.md` link.

## Explanation and confidence
The exact computations reproduce, and Lemma 1, the degeneration bookkeeping, the Aut test and the eightfold pairing are sound. The one major error is the claim that the t = −1 CM point has Fermat degree dividing 18; the rest are scoping and evidence gaps.

**Overall correctness:** incorrect as written, because of the major §3.4 error. It becomes correct once that fix is made.

**Confidence:** 0.8.

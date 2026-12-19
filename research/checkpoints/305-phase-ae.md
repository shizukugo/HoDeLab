# 305 · Phase AE: bottleneck analysis of Silaev's nonsplit Q(√−3) Weil sixfolds

**HEURISTIC — read first.** Read in this order:
- [AE state](../state/ae-run.md);
- the note [ae-silaev-bottleneck.md](../notes/ae-silaev-bottleneck.md);
- the sub-checkpoints [305a](305a-ae1-targets.md), [305b](305b-ae2-failures.md) and [305c](305c-ae3-structure.md), each with an appended erratum;
- the review [ae-bottleneck-review.md](../reviews/ae-bottleneck-review.md).

Scripts, all deterministic and each under 1 s:
- `python3 research/experiments/ae1-invariants.py > research/experiments/ae1-invariants.out`
- `python3 research/experiments/ae3-structure.py > research/experiments/ae3-structure.out`

They import `cover()` from `ac-validate.py`, which was refactored with its output unchanged. Commits: 5ffb290 (305a), 87d83a0 (305b), 92c08fd (305c); the final AE commit follows this file.

**This phase proves no new case of the Hodge conjecture.** Phase AF was not started.

## Premise correction

The request treated Silaev's thirteen nonsplit families as cases where known methods fail. Silaev's own preprint, [Zenodo 25101941](https://zenodo.org/api/records/25101941/files/nonsplit-weil-geomded.pdf/content), Theorem B, **claims** that the Weil classes are algebraic on every member of all thirteen. The method is Sym^{N−2}, rigid hyperplanes and Fermat varieties. The paper is unrefereed, under review, and AI-assisted.

Three further unrefereed preprints claim every Q(√−3) sixfold with det −2, or with any det: Severn ×2 on Hexagon, and rStation 56. The precise statement is therefore:
- the targets are not covered in the **refereed** literature;
- for the targets, the bottleneck is verification of Silaev §5;
- the bottleneck for the 9-dimensional nonsplit locus is described below.

## Target invariants (exact; ae1)

The thirteen data form 7 geometric families. Silaev counts the n = 6 rows modulo S_N only: N8 gives 36 modulo S₈, against 27 modulo units.

| | T1 = (18;1,4,4,9) | T2 = (6;1,3,3,3,3,3,4,4) |
|---|---|---|
| genus / family dimension | 12 / 1 | 9 / 5 |
| J(C) up to isogeny | A × (3-dim rigid CM) × X_t (2-dim; datum (6;1,3,4,4)) × E₀ | A × J(genus-2 curve) × E₀ |
| polarization type of A | (1,1,1,2,6,6) | (1,1,1,1,3,6) |
| det_K h | −4608 ≡ [−2] | −1152 ≡ [−2] |
| signatures | L-pairs (2,0), (2,0), (1,1) | (3,3) |
| Hodge group | ⊆ Res U(h_L), exact; derived group Res SU(h_L) per Silaev 6.1 (sketch) | the same; SU(3,3) per Silaev 6.1 |
| very general Aut | Z/18 | Z/6 |
| special points | t = −1: Aut ⊇ Z/36; CM by Q(ζ₃₆) with primitive type {1,5,7,11,19,23} | 240 datum symmetries |

## Failure table (exact step)

| Method | Failing step on T1/T2 |
|---|---|
| Markman (arXiv 2502.03415, 2509.23403) | The start X × X̂ has a K-Lagrangian, so det (−1)ⁿ (Lemma 3.1.3). The very general T1/T2 member has class [−2] for every polarization, and its Witt index is 2 (Lemma 1). |
| Markman plus pairing | Needs split eightfolds, but the semiregularity is "special to genus 3". |
| Schoen 1988 | Needs simple exponents and K = Q(μ_m). All thirteen data are non-simple. |
| Schoen 1998 | Reaches only the split class (Pryms of étale Z/3-covers). |
| van Geemen 1996, Moonen–Zarhin, Hazama | Q(i) fourfolds; dimension ≤ 5; nondegeneracy. None applies. |
| Degenerations | Toric K-rank ≤ 2 for nonsplit fibres (also Brosnan). T1 has none; T2 has the 3+3 collisions, with nonsplit abelian residues B of class [2] and B′ of class [−2]. Transfer needs variational HC. |
| CM specialization | T1 boundary limits: Fermat degree divides 18, so HC holds there (Shioda m ≤ 20). t = −1 has Fermat degree 36. Propagation needs variational HC. |

## Openings

1. **O1, Silaev's rigid Fermat model (targets only).** This is the extra structure the generic nonsplit sixfold lacks. N = r+2 points make C^r/G_r a fixed Fermat quotient, so the Weil line is the image of a fixed class under a moving correspondence.
   - The finite steps are checked exactly: T1 has 27/27 splittings with Hodge-pair matchings; every n = 6 row has a (2,2,4) Hodge decomposition.
   - The geometric chain was read internally, and a Galois-trace step was repaired.
   - **Sub-problem:** blind verification of Prop. 5.1–5.3, and of 6.1 for the generic Hodge ring.
2. **O2, pairing to split eightfolds (all nonsplit Q(√−3) sixfolds).** Lemma 2 (descent) is written out. A × S is split iff det S ≡ det A. For T1 such a pair sits inside J(C_t), as A_t × X_t.
   - **Sub-problem:** W on split Q(√−3) Weil eightfolds of product form, i.e. Markman's semiregularity in genus 4, or the unrefereed Severn 2610.00387 Thm A.
3. **Negative:** boundary lifting (O3) and CM propagation (O4). Both reduce to variational HC for the family.

**Sanity checks.**
- O1 and O2 use projective varieties and rational classes.
- Neither claims integral classes.
- Neither produces classes on non-algebraic Weil tori, so they are consistent with Voisin's counterexample (math/0112247, Thm 1, §3, Weil type).

## Recommended next test

1. A blind review of Silaev §5 on T1, where N = 4 and only Fermat curve divisors occur, then on T2.
2. An exact discriminant and period-rank check of Severn's G₃₂-cover family, the only claimed dominant nonsplit family, using the AC.2/AD machinery.

## Verdict table

| Claim | Label | Evidence |
|---|---|---|
| 7 geometric families; Silaev's N8 count is modulo S₈ (36) and not modulo units (27) | PROVED (internally checked; exact) | ae1 `GEOMETRIC_FAMILIES`, `N8_WEIL_DATA` |
| Invariants of T1 and T2: polarization types, dets, signatures, isogeny decomposition | PROVED (internally checked; exact) | ae1 |
| Very general Aut(C) = Z/18, resp. Z/6 | PROVED (internally checked; exhaustive necessary-condition test); Singerman CITED via secondary sources | ae1 `AUT` |
| Lemma 1 (Witt index 2) and its Corollary (toric K-rank ≤ 2) | PROVED (internally checked; reviewed, not blind) | note §3.2; ae3 Part 3 |
| T2 degeneration data; det A = −det B = det B′ | PROVED (internally checked; exact) | ae3 Part 2 |
| Split eightfolds A(T2) × B′ and A_t × X_t ⊂ J(C_t); Lemma 2 descent | PROVED (internally checked) | ae3 Part 3; note §3.3 |
| t = −1 is a simple CM point with CM field Q(ζ₃₆), not of Fermat degree ≤ 20 | PROVED (internally checked; exact) | ae3 Part 4 |
| Silaev's finite steps (Hodge pairs; (2,2,4) decompositions) | PROVED (internally checked; exact) | ae3 Part 1 |
| W algebraic on every member of T1 and T2 | CITED (Silaev Thm B; unrefereed); not verified here | Zenodo 25101941 §5 |
| Weil classes on all Q(√−3) sixfolds with det −2, or any det | CITED (Severn; rStation 56; unrefereed); not used | 305b |

## New versus already known

- **Known** (citations in the note):
  - Silaev's list, formula and algebraicity claim;
  - Markman's split start and the pairing descent (Schoen 1998 Prop. 10; Markman §11.5);
  - no maximal degeneration for nonsplit classes (Brosnan, preprint);
  - Moonen's special families;
  - HC for Fermat type, m ≤ 20.
- **New here** (small facts, internally checked): the rows labelled PROVED above.

**What this run contributes to the Hodge conjecture.** Nothing new is proved. It locates the obstruction for nonsplit Q(√−3) Weil sixfolds:
- the missing K-Lagrangian;
- toric rank ≤ 2;
- the dimension-8 step of the pairing reduction.

It also finds that the two targets are already claimed, unrefereed, by Silaev's own rigid-Fermat argument, whose finite steps we checked.

## Specialist questions

1. Is Silaev Prop. 5.1–5.3 correct as stated, in particular the isomorphism C^r/G_r ≅ X^r_n/H and the passage to W on the new part (with the Galois-trace repair)? Is Prop. 6.1 correct for T1, where Q-simplicity forces SL₂ at all places?
2. Does Markman's secant-sheaf semiregularity extend to genus 4, at least for split Q(√−3) eightfolds of the form A × S with S an anisotropic Weil surface?
3. For a nonsplit family degenerating to toric K-rank 2 with anisotropic residue B′ (as in T2), is there a log-semiregularity argument that respects the polarization?
4. Is the 9-dimensional nonsplit Q(√−3) locus dominated by any family of curves with a rigid quotient model? Severn's G₃₂ family claims dominance.
5. At the CM point t = −1 of T1, End⁰ = Q(ζ₃₆), so r = 1: does a split compatible polarization exist there?

**Unverified / pending.**
- No blind review of the AE note.
- Singerman 1972, Shioda 1981 and van Geemen 1996 were not fetched directly.
- Silaev Prop. 6.1 was not re-derived.
- The unrefereed general claims were not checked.

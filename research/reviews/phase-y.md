# Phase Y · editorial and referee ledger

The five blind units used the English manuscript and its cited sources, not earlier proofs, reviews or status ledgers. Line anchors in their reports refer to the pre-consolidation English Markdown (SHA-256 `ca8014d57b035a457e8f8816b5b35a0a89c74de386cca3e2107d79d6cfad92f4`). Use section and equation numbers in the [revised text](../manuscripts/elliptic-prym-monodromy.md). Reports are preserved as submitted; internal verification is not specialist acceptance. See [299](../checkpoints/299-phase-y.md) for verdicts and outstanding checks.

## Disposition by unit

- [A](y-a.md), §§2–5: retained. Made equivariance and the finite-kernel argument explicit in (3)–(4), explained the trivial complement of the plumbing annuli and gave the far-index quadratic lower bound. Compare the abstract transvection/product criteria with Lawrence–Venkatesh; the collision comparison is the family-specific step.
- [B](y-b.md), §§6–8: **GAP repaired**, original L158. A fixed extension can ramify over a good point, and continuation on the old base need not fix the generators. First take $K$, then take $U_0$ on the smooth curve of $K$ with good scheme, sections and separated labels. Multiplication is finite étale there, hence so are the selected components; §5 preserves connected monodromy. This is the base assumed in every subsequent step of the report. Also synchronized the multiplier $M_0$ and least denominator, separated André's algebraic and integral conclusions, wrote out the Bessel bound, bounded the degrees of finite jet minors and explained the row rescaling. The fixed-partner proof still uses large finite slopes, not just the limit.
- [Period and descent](y-period.md), §§9–11: retained. Identified the shift and primitive direct image for Saito's theorem. Listed the complement-stable orbits over even fibres, including the four-cycle where the limiting divisor does not distinguish the branches.
- [Marks](y-marks.md), §§12–13: retained. Added the full incidence calculation before restricting to the nonprincipally polarized Prym, the transposition-fixed line and a direct even-subset formula for the invariant refinement on eight letters.
- [Fibre](y-fibre.md), §§16–17: retained. Included the ordinary one-branch local model, scalar rescaling for the stabilizer lift and descent of the four-letter bijection. The marking matters in the comparison of principal classes.
- [§§14–15](../literature/y-hodge.md): source and implication audit. The individual simple factors suffice for (D); joint monodromy separates the lower factors. On distinct positive towers the composite through the common curve generates only the index-two sublattice. Clarified reduction of the two units in the kernel of squaring.

## Marked errata preserved from the superseded manuscript

The standalone erratum was removed from all editions at consolidation. Its corrections are now local:

1. A is an equality for the **connected monodromy of** the direct sum, not an identification of a vector space with a group.
2. Mixed products in C are relative to one fixed hull after finite deletion at a very general common base value, not unrestricted specializations.
3. In the odd-torsion illustration it is $A_3$ that acts trivially; the transposition negates $T$. The affine orbit need not be trivial. In §13 the stabilizer condition concerns each competing edge, not the stabilizer of a unique-sum edge.
4. The Poincaré pullback in §15 uses the product map on $A\times A$, not the graph map from $A$ in §11.

The duplicate JSON names had hidden two file bindings. `IXSeedTransport` and `IXDihedralConstruction` now denote the seed transport and dihedral construction files, respectively. `IXtransport` and `IXdihedral` retain the spin transport and dihedral spaces files. No earlier checkpoint was renumbered.

## Evidence boundaries

The [arithmetic](../experiments/y-arithmetic.md) and [defect counts](../experiments/y-counts.md) test finite identities, not the construction of the variation. The [endpoint calculation](../experiments/y-model.md) is separate and conditional. In particular the bound 504 concerns a descended divisor class, not directly a marked point. Without the field argument, the interval test at multiplier 1512 would be only a finite sieve.

The [monodromy](../literature/y-monodromy.md), [Prym](../literature/y-prym.md) and [Hodge](../literature/y-hodge.md) comparisons give sources and limits. Generic inversion, existing transforms and the generic fibre are not asserted as new. No priority conclusion follows from not finding a match. No K3 mixed-cycle or nonscalar-correspondence investigation was undertaken.

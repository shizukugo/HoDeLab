# 299 · Phase Y — Referee handoff

Read after [298](298-phase-x.md). Next free number **300**. No new theorem or change to the general rational Hodge conjecture. K3 mixed cycles and nonscalar correspondences are **out of scope**: §15 describes the limitation of these constructions.

[TeX](../manuscripts/elliptic-prym-monodromy.tex) · [English](../manuscripts/elliptic-prym-monodromy.md) · [Chinese](../manuscripts/elliptic-prym-monodromy-zh.md) · [Correction and review ledger](../reviews/phase-y.md)

## Verdicts

“Verified” below means internal, informal step review or the indicated exact computation, not external refereeing. The five blind reports address the pre-consolidation text. The edits and their locations are recorded separately. No claim of priority.

| Claim | Status and scope | Evidence |
|---|---|---|
| A, §§2–5 | Verified internally. One positive threshold works for every finite list of distinct indices, for the fixed section and connected single-edge graph. | [A](../reviews/y-a.md), [counts](../experiments/y-counts.md) |
| B, §§6–8 | **GAP repaired** in §6: choose the base on the model of the fixed extension before using étaleness. Remaining steps verified internally. Fixed division hull, including torsion. Finitely many individual failures and finitely many exceptional pairs of individually full sections off (1), not just a finite deletion. | [B](../reviews/y-b.md), [comparisons](../literature/y-monodromy.md) |
| C, §§9–13 | Verified internally for the specified construction: integral plane, descent, six marks, at least one nontorsion triple, fifteen distinct sums and no nonidentity marked symmetry. | [Periods and descent](../reviews/y-period.md), [marks](../reviews/y-marks.md), [arithmetic](../experiments/y-arithmetic.md) |
| C, §§14–15 | Retain as a consequence at a **very general common** value, for the fixed hull after deletion. Nonisogeny needs independence; divisor generation is classical from the individual algebras. The upper Jacobians share the threefold. | [Hodge and Hom audit](../literature/y-hodge.md), [unit and lattice checks](../experiments/y-arithmetic.md) |
| §16 | Verified internally over the geometric function field: smooth coarse fibre $B\setminus\mathcal Q$, fifteen punctures; unmarked upper curves distinguish the parameter. Not the compactified fibre. | [Fibre](../reviews/y-fibre.md), [counts](../experiments/y-counts.md), [prior work](../literature/y-prym.md) |
| §17 | Verified internally. If $\operatorname{End}(JD_S)=\mathbf Z$, only the canonical class of the two is a smooth Jacobian. For arbitrary good $S$ the exclusion concerns forms $(v^2,1)$, not all possible classes with extra endomorphisms. | [Polarizations](../reviews/y-fibre.md), [class count](../experiments/y-arithmetic.md) |
| Optional model | Conditional diagnostic only; no dependence of A–C or §§16–17 on it. A series-defined limiting quartic and marked cubic, not a generic equation or ordinary finite sample. | [Endpoint, descent assumptions and interval certificate](../experiments/y-model.md) |

## Unverified / pending

1. **First priority: B.** Check that André's hypotheses hold on each fixed cover; check the affine shear limits on simultaneous orbits, the constrained real-to-complex identity argument, polynomial jets and the fixed-partner disk. A vertical limit with a constant partner by itself is not that argument.
2. Check A's collision labels under symplectic graph isomorphisms, particularly repeated sums and the uniform separation estimate. Check the sign, orientation, primitive compact-cohomology polarization and integral basis behind (17)–(19), and the descent cocycle of the residual pair.
3. Check the torsion-field argument at three and the transport of the pairing to the dyadic lattice. Arithmetic tests do not establish that these are the geometric lattices. Check smoothness and stabilizers at the specified coarse fibre, normalization at degenerate reverse pencils, and label compatibility in the alternative polarization argument.
4. Independently check the very-general specialization and integral gluing arguments in §§14–15. They have a source and logic audit, not a sixth blind report. Review the revised wording against the reports, including Chinese terminology. For the optional diagnostic only, check the limiting CM identification, marked good reduction, origin and field descent before using the torsion bound. Do not promote this to a theorem about ordinary fibres.
5. No equivalent main result was located in the three searches linked above; this is not an exhaustive priority determination. Ask about overlapping work, particularly on division points and special Prym fibres.

## Next objective

External specialist review. Preserve the original objections and record any subsequent repairs in checkpoint 300 or later. Do not restart a correspondence search from this handoff.

## Cover note

Dear Colleague,

Could you assess the attached manuscript on joint monodromy for hyperelliptic quotients of ramified elliptic double covers? The question is whether pencils on the **same** marked elliptic curve yield independent symplectic factors when the parameters are constrained by the elliptic group law.

For a nonisotrivial elliptic curve over a complex function field, join two marks when their sum occurs only once. Under connectivity of this graph, Theorem A treats all sufficiently large positive multiples of one nontorsion section, with a threshold independent of the length of the list. Theorem B asks more: in a fixed division hull, even the exceptional pairs of individually full sections should be finite once one removes the relations coming from marked symmetries. I would particularly value scrutiny of §§6–8. The proof uses integral relative periods for the unbounded directions, then simultaneous phase orbits and holomorphic rank conditions for bounded coefficients with growing denominators. A link to a fixed partner is treated separately.

Theorem C constructs a six-mark example with cubic real multiplication of discriminant 148. The questions here are whether the integral lattice produces the asserted marked cover and whether the branch action and quadratic refinements really distinguish all fifteen sums. Independence is used to separate isogeny classes. The rational Hodge consequence is an application of Moonen–Zarhin and Hazama to the computed endomorphism algebras, not a new divisor-generation theorem.

For a Prym specialist, §§16–17 can be read with the construction in §§9–13. The general fifteen-puncture fibre is known. The issue is the specified real multiplication point: does the reverse construction exclude every additional smooth cover, and does the labelled gluing exclude the other principal class as a smooth Jacobian under the stated endomorphism hypothesis? The statement concerns the smooth coarse fibre, not a compactification.

I would welcome a report on any one of these questions, particularly a failing implication, a missing hypothesis, or an earlier result with the same quantifiers. The accompanying exact calculations are checks on finite data; none substitutes for the geometric arguments.

With thanks for your time.

# Phase X · Review ledger through 298

Internal mathematical checks only. A positive verdict is confined to the specified assertions, not every extension proposed in a referee note. The original arguments and reports are retained.

## Elliptic towers

* [X.1](x-ix151-audit.md), [ternary](x-ternary-ref.md), [tower](x-tower-ref.md), [arithmetic](x-arithmetic-ref.md): IX.151 survives. The descended incidence needs the translation; polarized dual is not identical polarization. An affine nontorsion orbit cannot be trivialized by the torsion argument. Use actual torsion and odd-primary projectors. See the preserved [292 clarification](../checkpoints/292-elliptic-pencils.md).
* [Collisions](x-collisions-ref.md), [Betti](x-betti-ref.md), [groups](x-groups-ref.md): the positive tail is stronger than the original induction. The count is on one disk, including nearby indices. Count coincident sums once; a doubled mark alone is not a transvection. Ignoring simultaneous collisions or only proving subdirectness would leave gaps. Abstract reflected configurations can obstruct a signed tail.
* [Lattice](x-betti-lattice-ref.md), [affine](x-division-affine-ref.md), [leaf](x-division-leaf-ref.md), [links](x-division-link-ref.md), [final](x-division-final.md): retain the finite-exception and marked-symmetry clauses for division points. The erroneous simultaneous distinct-subsequence shortcut is replaced in manuscript §7 by a fixed repeated combination or finite fibres per combination and a marginal weak-limit argument. Restrict to a cover fixing the partner in §8. No bound uniform over generating groups.
* [Triangle](x-triangle-final.md), [double sums](x-double-collision-ref.md), [inverse](x-inverse-ref.md), [fibre](x-fibre-final.md), [polarizations](x-polar-ref.md), [Jacobian test](x-schottky-ref.md): the actual example has fifteen distinct targets. Keep the lower endomorphism hypothesis for counting principal polarizations. Distinguish the branch fields from the full threefold torsion field.

## Compact and mixed geometry

* [Moving bridge](x-moving-bridge.md), [sheet groups](x-sheet-groups-ref.md), [compact](x-compact-ref.md), [final](x-mixed-final.md): correction at [IX.150 §6](../proofs/ix-bitangent-return.md) changes the full Jordan length, not infinitude. The all-even argument alone misses degree three. The bound $N\le2r$ uses the actual unramified local norm model off a fixed finite set. No transfer to independently ramified twists. Rank nine is not rank 21.
* [Power](x-norm-power-ref.md), [geometry](x-norm-geometry-ref.md), [interior](x-norm-interior-final.md), [boundary](x-norm-boundary-final.md): X.9 low-dimensional equivalences and the controlled repeated-tower construction survive. A rational map from an altered model is not the descent proof. Include all inertia strata and trivial normal characters, and use reduced inverse strata.

## K3 correspondences

* [Spin colours](x-spin-colours-ref.md), [Galois](x-finite-galois-ref.md), [rotor](x-prime-rotor-ref.md): X.6 uses the entire tensor, not only pair traces. The bound counts seed copies per term, not search complexity or a cycle construction from a bare Hodge class.
* [Central geometry](x-k3-seed.md), [enhanced trace](x-enhanced-ref.md), [index geometry](x-index-geometry.md), [index](x-index-ref.md), [seed failures](x-seed-ref.md), [reflection](x-reflection-ref.md): X.7 is sufficient, not an example. An odd length is not the needed odd multiplicity. Isolated attachments do not give the required deformation.
* [Growth](x-orbit-growth-ref.md) and [forms](x-orbit-forms-ref.md): X.8 gives restrictions on a putative irreducible nonscalar component, not the converse. The general-type conclusion concerns a two-step component, not necessarily the original surface.
* [Previous mixed test §§7–8](viii-twist-ref.md) already covers the cubic rank-seven three-plus-one case and more. A new proof of that specialization is not a new K3 correspondence. Keep separate the existence of unpolarized partners, formal generation from a supplied tensor, and existence of an algebraic tensor.

**X.11 scope.** [Explicit construction](../proofs/x-mixed-criterion.md) and [independent signed-permutation proof](x-mixed-criterion-ref.md) agree on the Picard-one conditional implication and on the pure field-rank-four volume obstruction. In the volume formula the four-vector coefficient $x$ becomes $ax$ on lowering the last slot with the second form, so $a\delta x^2=\delta(ax)^2/a$. There is no contradiction between the two normalizations. The full arbitrary-field algorithm and the extra examples in the construction have not had a line-by-line independent audit. No geometric seed or nonalgebraicity assertion follows.

## Fourfolds

* [Independent cross-check](x-blind-cross-ref.md) accepts the lower bounds 81/84 with the order-nine term retained. It does not infer analytic sharpness from the quadratic cone. For the first bound only, [X.10 §4](../proofs/x-blind-sextic.md) adds the separate grouped-family upper bound 81.

* [Geometry](x-quadric-geometry-ref.md) and [periods](x-quadric-period-ref.md) separately check the pencil. The affine loop at infinity is not a generator on the sheet space. Persistence need not exhaust extra special-fibre classes.
* [Grouped](x-grouped-ref.md) and [unequal](x-unequal-ref.md): a common grouped incidence and a single period scheme are different objects. The unequal two-sheet calculation requires cubic terms; the generic ideal after eliminating smooth rows is $(x^2,sx)$ along the indicated divisor, not a description at every point.
* [Hessian](x-blind-hessian-ref.md) checks descent of the quadratic test even with two ideal entries. [Dimension](x-blind-dimension-ref.md) uses that input and a further lower-order equation in the exceptional rank-two case. The plan's $15$ must be $22$; its old estimates are not the final proof. In [X.10](../proofs/x-blind-sextic.md), the third jet excludes a dense open of the nonsine zero stratum only. The matching sine upper bound comes independently from the grouped incidence.

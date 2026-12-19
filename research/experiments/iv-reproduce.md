# Phase IV · Exact checks

Run at the repository root with Node.js v22.23.2, no dependencies:

```sh
node --version
node research/experiments/iv-involution.mjs
node research/experiments/iv-thresholds.mjs
```

* [Rank and shadow source](iv-involution.mjs) / [versioned output](iv-involution.txt). Inputs: six variables with exponent caps four; splitting into the first and last three coordinates; deterministic seed 1 for the functional on the odd degree-twelve block. The script also tests both SG2 equality boxes. The multiplication matrices have integer coefficients. A maximal minor nonzero modulo two is a unit in the localization of the integers at two. Solve the pivot equations there with the same free coordinates; the resulting kernel vectors reduce to the back-substitution basis in the computation. Thus the product minors on those vectors and the tangent multiplication minors lift as well. Upper bounds follow from block dimensions and the known annihilating functional, not from observing a rank in positive characteristic. This certifies an open condition in characteristic zero. It does **not** identify the sampled functional with a rational Hodge vector, and the sextic is not reduced modulo two. See [IR1–3](../proofs/iv-involution.md) and [IR9](../proofs/iv-fixed-center.md) for the separate period and incidence proofs.
* [Threshold source](iv-thresholds.mjs) / [versioned output](iv-thresholds.txt). Independent small integer enumeration: count capped exponents of socles 18 and 15, and the degree-six shadow of the lexicographically smallest 34 degree-nine capped monomials in six variables. For IR11 enumerate **all** even-block-parity sextic exponents and ordered choices of paired and unpaired indices, compute the relevant leading-shift and fixed-tuple counts. No floating point approximation to a period, no statistical sampling. These counts do not prove the matrix-rank argument, limiting-field classification or geometric conclusions on their own.

**Formal status.** No Lean/lake executable or local checked development was available for this project. No formal proof was produced. The main missing integrations for a check of these arguments are the filtered period/residue and family comparison maps, analytic germs with marked integral classes, comparison of support images across singular families, and topological equivariant K-theory in the form used in EQ. No axioms or stubs were substituted. Graph, bibliography and link checks are consistency checks, not mathematical verification.
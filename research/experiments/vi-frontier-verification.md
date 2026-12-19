# Arithmetic for M93-B, M95 and M97

Pure Node.js, v22.23.2 (Windows x64). Run each command from the repository root. Inputs are the explicit forms, monomials, point coordinates or deterministic coefficient rules in each linked source. No random search and no external packages. Compare stdout with the corresponding text file. These tests concern finite arithmetic, not arbitrary Hodge classes.

## Eight planes

`node research/experiments/vi-octic.mjs` · [source](vi-octic.mjs) · [output](vi-octic-output.txt). Integral BigInt determinants on the eight Fourier blocks of the quartic restrictions. Nonzero minors prove the lower ranks over characteristic zero for the [octic example](../reports/VI_BALANCED_GRAPH.md). The period conclusion uses the geometric comparison, not an assertion that every marking splits.

## Decic vertical cusp

`node research/experiments/vi-cusp.mjs` · [source](vi-cusp.mjs) · [output](vi-cusp-output.txt). The six unrestricted support exclusions are direct tests. At the prescribed residue functional over F10009 the compression, critical-auxiliary, and full derivative matrices have ranks 165, 499 and 585 respectively, and the null cubic tests nonzero. Modular minors certify lower bounds on the algebraic rank-open; the two explicit kernel vectors supply the matching upper bound in the middle test. See [construction](../reviews/phase6-critical-blowup.md) and [review](../reviews/phase6-versal.md) for the real structure, submersion to flat cohomology and passage to rational markings. A modular coefficient vector is not a rational Betti cycle.

## Two simultaneous surfaces

`node research/experiments/vi-joint.mjs` · [source](vi-joint.mjs) · [output](vi-joint-output.txt). Over F101, impose the two sets of marked points, check independence and products of cubics, gradients and binary constraints, the fifth polar, both parity blocks and normal equations. The degree-five spanning test on four quadrics rules out a geometric projective base point even after extension of the field. The printed quartics depend on choices of bases. It is the ranks and absence of common zeros that matter. The lifting, deformation and upper bounds in [M97](../hypotheses/vi-joint-germ.md) and [review](../reviews/phase6-joint.md) are separate from these modular lower bounds. No assertion about periods in positive characteristic.

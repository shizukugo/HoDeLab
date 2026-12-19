# Two exact diagnostics: borderline marked curves and a degenerate metric

Run from the project root using Node.js (v22.23.2 in this session):

```sh
node research/experiments/vi-positive.mjs | diff --strip-trailing-cr - research/experiments/vi-positive-output.txt
```

[Source](vi-positive.mjs), [captured output](vi-positive-output.txt). In a product of projective lines the metric is diagonal on the monomials for the chosen split polarization. The exact integer cup matrices are evaluated on full linear combinations by fraction-free elimination, for zero through eight active nef directions. This tests the exponent $b-1$ of [M124](../proofs/vi-lefschetz-ray.md), including cancellation and equality; it is not a universal proof about the metric. The other block checks the sharp degree and marking-cover parity formulas of [M121](../proofs/vi-marked-pencil.md), as well as the positive-sum counterexample in [the mixed review](../reviews/phase6-mixed-kernel.md). No finite-characteristic sample is used to infer a characteristic-zero existence result.

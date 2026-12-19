# Reproducing the sextic cost calculation

Run from the research root:

```sh
node research/experiments/vi-drop.mjs | diff --strip-trailing-cr - research/experiments/vi-drop-output.txt
```

[Exact arithmetic program](vi-drop.mjs), [reference output](vi-drop-output.txt); Node.js v22.23.2. It checks the capped monomial Hilbert recurrence and the finite integer cases needed for the quadric bound and the cap-$85$ estimate; these concern actual codimension via the geometric input, not a substitution of infinitesimal rank for actual codimension. The script does not check generic smoothness, integration of the distribution, or existence of any cycle. See the [first audit](../reviews/phase6-drop.md) and [independent cap audit](../reviews/phase6-cost-85.md).

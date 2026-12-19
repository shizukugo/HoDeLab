# 302b · AB.1 realizability — stop condition 2

**HEURISTIC — decision.** [AB.1 note](../notes/ab-realize.md): no explicit nonsplit Weil sixfold family over $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$ in the literature searched; three design attempts (cyclic covers, pair/bigonal and double-cover Pryms, $F_{21}$ covers) give only split families. The second stop condition applies. No AB.2.

**PROVED — internally checked, not blind-reviewed.** Lemma 1 relates $\det_KH$ to the lattice discriminant; Lemma 2 bounds its prime support by the projector denominator. Every positive-dimensional cyclic family over these fields is split; correspondences with $\varphi^\dagger\varphi$ scalar keep the input's class; the $F_{21}$ sixfolds are split although $3\mid21$ is inert.

**CITED — 2026-12-19 UTC, unrefereed.** rStation 151 has a nonsplit $\mathbf Q(\sqrt{-2})$ family of dimension 18; rStation 175/176 have nonsplit $\mathbf Q(\sqrt{-p})$ families of dimension at least 34; rStation 58 and 75 claim splitness of reflection-type sixfold sources over both fields.

**HEURISTIC — summary check.** Reread the proof file against this summary: claims match its labels; the generic Hodge group of the $F_{21}$ sixfolds stays UNVERIFIED. Exact command: `python3 research/experiments/ab-realize.py` (commit `9dc4ffb`). Read [AB state](../state/ab-run.md) first.

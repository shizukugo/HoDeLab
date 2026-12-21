# Checkpoint 314 · Phase AN · Hardening the Phase AM no-go; first attack on the N′ = 12 divisor case

**HEURISTIC — checkpoint, 2026-12-21.** Phase AN is complete; Phase AO not started.
- Run record: [an-run.md](../state/an-run.md). No new case of the Hodge conjecture is proved.
- Two orchestrations contributed. An earlier AN run (log in an-run.md up to 05:37 UTC) wrote criterion v2, two blind reviews and the Q(√−15) reimplementation script, then stopped before running it. A second run (this checkpoint) ran that script, added independent reviews/reimplementations, and opened AN-b. Outputs are disjoint; nothing was overwritten.

## Verdict table

| claim | label | evidence |
|---|---|---|
| Criterion v2 (errata 1–9 folded; Theorem A_N for N = 12 and N = 11; finite index via Arapura–Dimca–Hain arXiv:1412.1483v2 Thm 2.1) | PROVED; **blind-reviewed VALID after repairs (0.85)** | [an1-criterion-v2.md](../notes/an1-criterion-v2.md), [review](../reviews/an1-criterion-v2-blind.md); parallel write-up [an1-descent-obstruction-v2.md](../notes/an1-descent-obstruction-v2.md) (unreviewed) |
| **Test B1 as stated** | **FALSE for general F** (counterexample τ = 2^{1/4}+2^{−1/4}); VALID when σ(τ) ∈ ℝ, e.g. τ ∈ Q(√5) | review §3.7 |
| Effect of the B1 error on Proposition AM | **none**: every Q(√−15) certificate also passes B2 (COMPUTED, an3 reimpl: a1, a2, c1, c2 all B2 True); every Q(√−5) B1 use has τ ∈ Q(√5) | `an3-q15-reimpl.out`; synthesis 313 |
| One component each: (a) G₂₇ R¹², (c)(I) W(H₄)×μ₃, (b)(I) W(H₄)·μ₄ | PROVED + COMPUTED; **blind-reviewed three times** (an2-components 0.93–0.95; an1-am2 0.87–0.90; an1-am3 0.93); repairable wording gaps only (Lemma C3 conjugation-as-braid; Lemma 3 Schreier formula) | [an2](../reviews/an2-components-blind.md), [am2](../reviews/an1-am2-components-blind.md), [am3](../reviews/an1-am3-components-blind.md) |
| Finite inputs (PF tables, 15 330 060 generating multisets, cores, exchange 207/207, |L| = 60, 17/8/9 pqC split, 66 nodes, all 2772 moves) | COMPUTED, **reproduced by three independent implementations** | `an3-q15-reimpl.py/.out` (exit 0, 32 s, ALL ASSERTIONS PASSED, out sha256 `9e9584b5…6f2d`); [an1-reimplementation.md](../reviews/an1-reimplementation.md); am3 reviewer script |
| Five Q(√−5) N′ = 11 classes, one component each | logic reviewed VALID; connectivity data **not** independently reproduced | an2 review §9 |
| **Proposition AM** (full-domain, N′ = 12) | **working-level VERIFIED**, CONDITIONAL on unrefereed rStation 115/75 inputs (I1), (I2) and the rStation 115 Thm 3 classification | above |
| **AN-b, divisor case for G₂₇** (boundary LMHS induction) | PROVED + COMPUTED, **unreviewed**; partial: 20 Hodge-incompatible boundary types, 136/155 active piece types B2-certified; **induction does not close** | [an5-divisor-boundary.md](../notes/an5-divisor-boundary.md); `an5-divisor-boundary.py/.out` (752 s; out sha256 `f3df4af8…4804`) |
| Boundary-unipotent method (Method 2) | FALSE as a method: local monodromy at a boundary point is quasi-unipotent, so B1/B2 cannot fire | an5 §7 |
| Hodge-locus theorems (CDK, BKU, André–Oort) exclude the divisor | FALSE (they give algebraicity/finiteness only); Ax–Schanuel forces the divisor's monodromy to be the ψ-diagonal SU(3,3) (sketch; subdomain list UNVERIFIED) | scout report, recorded in an-run.md |

## AN-b residuals (exact obstruction)
- **R1** pair collisions (k = 2 or 10, g_I ≠ 1): reduce to the N′ = 11 divisor case, beyond Theorem A₁₁.
- **R2** product strata not dominating the active piece: recursion to a divisor of a smaller Hurwitz space.
- **R3** 1660 silent types (444 with r = 0): boundary fully consistent with a twist.
- **R4** 19 uncertified piece types; **R5** piece-component coverage unverified.

## Unverified / pending
- Blind review of an5 (Prop 2.2 equivariant Clemens–Schmid; Lemma 3.4; Thm 5.4) and a rerun of its script.
- Q(√−5) N′ = 11 connectivity reproduction; an4 (Q(√−5) reimplementation) of the first run was never produced.
- R11 automorphism check for W(H₄) groups; SGA1/Hartshorne inputs UNVERIFIED.
- Carried over from 313.

## Next objective
None authorized. Options: (i) review an5 and attack R3 (silent types) by a global argument, e.g. a pointwise IVHS computation (115 §4.1 analogue); (ii) AN-d (Q(i) [−7] transfer route); (iii) package Proposition AM as a short standalone note.

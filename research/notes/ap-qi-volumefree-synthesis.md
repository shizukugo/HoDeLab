# Phase AP synthesis · Volume-free proof of Weil-class algebraicity on all Q(i)-Weil sixfolds

**HEURISTIC — orchestrator synthesis, 2026-12-21.** Run record: [ap-run.md](../state/ap-run.md); checkpoint [316](../checkpoints/316-phase-ap.md). Not a proof of the Hodge conjecture.

**Attribution.** The transfer route and the statement are rStation 66/67's (unrefereed; rStation 67 Thm A also claims all powers). Ours: the volume-free assembly via the AK-2 rank-15 component $T_5$ (bypassing rStation 67's volume (1.2), disconnected covers and canonical extensions), the written determinant → $W_K(A)$ step, and the (2.3) repair. Proof file: [ap1-qi-weil-volumefree-proof.md](ap1-qi-weil-volumefree-proof.md).

## 1. Verdict table

| item | verdict | conf. | review |
|---|---|---|---|
| **AP-1** stitched volume-free proof, overall | **VALID**, conditional on upstream inputs and one repairable gap F1 | 0.75 | [ap1](../reviews/ap1-qi-weil-volumefree-blind.md) |
| §4 determinant → Weil space (new) | VALID provided F1 is settled correctly | 0.85 | ap1 |
| §3.2 repair of rStation 66 (2.3) | VALID (wording F2) | 0.85 | ap1 |
| §5 rank 15 → smooth hypersurface; §7 interface with Thm 6.1 | VALID | 0.85 / 0.9 | ap1 |
| §6 rStation 67 Thm B | VALID (wording F3) | 0.85 | ap1 |
| No VHC / deformation / specialization / CM-HC | confirmed | 0.9 | ap1 |
| **AP-2** Gale Lemmas 3.1, 3.2, 3.4 | VALID | 0.95 / 0.92 / 0.85 | [ap2](../reviews/ap2-upstream-gale-r40-blind.md) |
| Gale Prop 3.3 | VALID; not needed at M = 2 | 0.88 | ap2 |
| rStation 40 v4 §8.2 (Thm G, Brauer cancellation) | VALID, minor fix (coefficient field) | 0.82 | ap2 |
| rStation 40 v4 §2 | GAP (repairable): "every D(R) has type (a,a)" false for ramified covers; unused by §8.2 and true at M = 2 | 0.85 | ap2 |
| Hypotheses vs rStation 66 use at M = 2 | match | 0.8 | ap2 |
| **AP-3** nonsimple all-powers chain (rStation 67 Prop 6.1 via rStation 56 §9) | **VALID modulo repairable gaps** (R1–R6) | 0.75 | [ap3](../reviews/ap3-allpowers-audit-blind.md) |
| "[16, Cor. 1.11]" | identified: Milne arXiv:2112.12815v2 Cor. 1.11, matches use | — | ap3 |
| rStation 56 mis-citations | "[16, Prop 5]" should be rStation 3 Prop 5 ([17]); "[13, …]" should be Moonen–Zarhin ([14]) | — | ap3 |
| rStation 3 Prop 5 | hypotheses match; only Step 1 needed; UNVERIFIED-UPSTREAM | — | ap3 |

No FALSE step in any audited item of the proof; the one false statement (rStation 40 §2 balance) is unused.

## 2. F1 and its resolution (orchestrator; PROVED, not re-reviewed)
The AP-1 reviewer noted that the addition map $u:Y^8\to A$ kills geometrically anti-invariant classes, so §4 needs the supplied line to be the **ordinarily** alternating tensor. The Gale preprint fixes exactly this convention (§2: alternation "refer[s] to ordinary tensor interchange, before the cohomological Koszul sign"; (3.5): geometric $S_n$-invariance = ordinary antisymmetry). The manuscript's phrase "Koszul-signed" was wrong wording; erratum 1 appended. With the correct convention $u_*$ of the line is nonzero.

## 3. Verification status of the volume-free theorem

**Statement:** for every $\mathbf Q(i)$-Weil abelian sixfold, all of $W_K(A)$ is algebraic (all discriminants, including [−7]; special/CM/decomposable included).

| link | reviewed | computed |
|---|---|---|
| rStation 66 Thm B at M = 2 | AO-1 VALID 0.88; inputs AP-2 VALID | AO-1/AP-2 scratch checks |
| Gale Lemmas 3.1, 3.2 (bundle), 3.4; Companion 2.1(i) closure | AP-2 VALID (closure clauses: immediate from composing correspondences) | — |
| rStation 40 v4 §8.2 | AP-2 VALID | — |
| (2.3) repair | AP-1 VALID | — |
| determinant → $W_K(A)$ (§4) | AP-1 VALID given F1; F1 resolution unreviewed | λ = 2+i check exact |
| AK-2 rank 15 on $T_5$ | AO-3 VALID 0.85 | script rerun by AO-3 reviewer, ALL ASSERTIONS PASSED |
| rStation 67 Thm B | AO-2 VALID 0.85; AP-1 VALID 0.85 | — |

**Status: verified at working level, with one exception** — the F1 resolution (a convention match, not new mathematics) has not yet been confirmed by a second blind reader. Every unrefereed dependency (rStation 66, 67, 40 v4, OpenAI Gale) has now had at least one independent blind review of the parts used. Remaining citation-level items: theorem numbers for Landherr, Pontryagin product, Schmid; Deligne Hodge III 8.2.5 checked from memory by AP-2.

**All powers** (rStation 67 Thm A full claim): simple members AO-2 VALID 0.8; nonsimple members AP-3 VALID modulo repairable gaps 0.75, with Markman's discriminant convention (R5) and rStation 56 eq. (25) (R3) unchecked. Not verified.

## 4. Recommendation for Phase AQ
1. **Close F1 and the errata**: one short blind re-read of §3.1/§4 with errata 1–3 (expected quick).
2. **All-powers repairs**: check Markman arXiv:2502.03415 discriminant convention against Milne Prop. 1.6 (R5); obtain rStation 56 eq. (25) and audit the no-graph step (R3); write out R4, R6.
3. **Packaging**: if (1) passes, a standalone note "Weil classes on Q(i)-Weil sixfolds: a volume-free verification" with explicit attribution to rStation 66/67, suitable for a v2 handoff.
4. Deprioritized: Phase AN divisor case; Proposition AM standalone note.

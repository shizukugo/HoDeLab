# Phase AR synthesis · Q(i) arc close-out and standalone notes

**HEURISTIC — orchestrator synthesis, 2026-12-21.** Run: [ar-run.md](../state/ar-run.md); checkpoint [318](../checkpoints/318-phase-ar.md). Not a proof of the Hodge conjecture.

## AR-1 — [review](../reviews/ar1-qi-volumefree-final-blind.md): overall **VALID, 0.8** (conditional on unrefereed inputs)

| item | verdict | conf. |
|---|---|---|
| §3.1 | VALID | 0.85 |
| §3.2 (with erratum 2) | VALID | 0.8 |
| §4 (with errata 1, 6, 7) | VALID | 0.85 |
| Errata 1 / 2 / 3 / 4 / 5 / 6 / 7 | VALID | 0.92 / 0.95 / 0.8 / 0.9 / 0.7 / 0.88 / 0.95 |

The packet contained rStation 66 Thm B, Lemma 2.1, §2.2 and Gale §2/(3.5) verbatim, so the AQ-1 missing-quote GAP did not recur. Exact checks: ζ = (3+4i)/5 not a root of unity; 2g−4+r ≥ 2g−1 ⇔ r ≥ 3. Definitions block (1.1), signature (4,4) taken as given (COMPUTED in AK-2, reproduced in AO-3).

**Status: the volume-free Q(i) Weil-class theorem is closed at working level**, CONDITIONAL on unrefereed rStation 66/67/40 v4 and OpenAI Gale inputs, each blind-reviewed for the parts used. Attribution: statement and route rStation 66/67; ours the T5 rank-15 volume-free simplification, §4, the (2.3) repair.

## Standalone notes
- **AR-3** (orchestrator, condition met): [ar3-qi-weil-volumefree-note.md](ar3-qi-weil-volumefree-note.md), errata 1–7 folded in, front-matter attribution, dependency/audit table. Not separately reviewed as a whole (it is the AR-1-audited text with errata folded and the AO/AP-audited §§1–2, 5–7).
- **AR-2** (writer): [ar2-proposition-am-standalone.md](ar2-proposition-am-standalone.md) — Proposition AM (original), working-level VERIFIED, CONDITIONAL on rStation 115 (Thm 3 classification, §6 framework) and rStation 75; Douvropoulos–Lewis 2024 Thm 18 published input; Test B1 corrected scope (real σ(τ)); AM′ (N′ = 11) weaker status (single implementation). Writer flagged: B1 labels differ between AM-2 and the AN-3 reimplementation for some Q(√−15) tuples (B2 holds for all, no verdict change); Corollary C assembled from unreviewed `an1-descent-obstruction-v2.md`. Not blind-reviewed.

## Q(i) arc wrap-up
| claim | status |
|---|---|
| Weil classes on every Q(i)-Weil sixfold (all discriminants incl. [−7]) | working-level VERIFIED, conditional on audited unrefereed inputs |
| all powers (rStation 67 Thm A) | not verified: simple members AO-2 0.8; nonsimple R3/R4/R5 CLOSED, R1/R2/R6 citation repairs, rStation 56 §9.1/§9.4(f)/§9.5 partly checked |

## Options for Phase AS
1. Blind review of the two standalone notes (AR-2 especially), then `handoff/v2/` package.
2. Close all-powers citations R1/R2/R6 and audit rStation 56 §9.1.
3. Return to the Phase AN 8-dimensional divisor case (residuals R1–R5).

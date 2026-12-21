# Checkpoint 316 · Phase AP · Volume-free Q(i) Weil-class proof: assembly and blind reviews

**HEURISTIC — checkpoint, 2026-12-21.** Phase AP complete; Phase AQ not started. Run record: [ap-run.md](../state/ap-run.md). Synthesis: [ap-qi-volumefree-synthesis.md](../notes/ap-qi-volumefree-synthesis.md). Proof file: [ap1-qi-weil-volumefree-proof.md](../notes/ap1-qi-weil-volumefree-proof.md).

No proof of the Hodge conjecture is claimed. The statement and route are rStation 66/67's (unrefereed); our contribution is the volume-free assembly via AK-2's rank-15 component $T_5$, the written determinant → Weil-space step, and the (2.3) repair.

## Verdict table

| item | verdict | conf. |
|---|---|---|
| AP-1 volume-free proof (overall) | VALID, conditional on upstream + repairable F1 | 0.75 |
| AP-1 §4 determinant → $W_K(A)$ | VALID given F1 | 0.85 |
| AP-1 §3.2 (2.3) repair | VALID | 0.85 |
| AP-2 Gale Lemmas 3.1/3.2/3.4 | VALID | 0.95/0.92/0.85 |
| AP-2 rStation 40 v4 §8.2 | VALID (minor fix) | 0.82 |
| AP-2 rStation 40 v4 §2 | GAP repairable (false balance claim, unused; true at M = 2) | 0.85 |
| AP-3 nonsimple all-powers chain | VALID modulo repairable gaps R1–R6 | 0.75 |

F1 (ordinary vs Koszul alternation) resolved by the orchestrator from the Gale §2 convention and (3.5); erratum appended; not re-reviewed.

## Status
- **Weil classes on all Q(i)-Weil sixfolds (volume-free):** verified at working level except the F1 resolution awaiting one confirming re-read.
- **All powers:** not verified (Markman convention R5, rStation 56 eq. (25) R3 unchecked).

## Upstream map
OpenAI Gale (rev 1581d4c) Lemmas 3.1, 3.2, 3.4 + Companion 2.1(i) closure — reviewed (AP-2). rStation 40 v4 §8.2 — reviewed. rStation 66 Thm B — reviewed (AO-1). rStation 67 Thm B — reviewed (AO-2, AP-1). Not used: CM-HC [Gale 17], companion [18] Hodge-class clause, rStation 67 volume, rStation 40 §§3.2, 4, the withdrawn OpenAI preprint. All-powers: rStation 56 §9, rStation 3 Prop 5, Milne Thm 1.8/Cor 1.11, Moonen–Zarhin, Markman.

## Next objective (Phase AQ, not started)
1. Blind re-read of §3.1/§4 with errata 1–3 (close F1).
2. All-powers repairs R3, R5 (Markman convention; rStation 56 eq. (25)), R4, R6.
3. If (1) passes: standalone attributed note / v2 handoff.

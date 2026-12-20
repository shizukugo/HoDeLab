# Checkpoint 307 · Phase AG: Severn G32 audit (§4, §5 Lemmas 5.1–5.3, §7) and Silaev close-out

**HEURISTIC / COMPUTED — 2026-12-20.** Flat orchestration: four sibling sub-agents (three blind reviewers and one computational worker), with the orchestrator doing the synthesis. Full synthesis: [ag-severn-silaev-synthesis.md](../notes/ag-severn-silaev-synthesis.md). Run record: [ag-run.md](../state/ag-run.md). Both audited preprints are unrefereed. This run proves no new case of the Hodge conjecture.

## Severn G32 (hexagon:2610.00246v3), full verdict table

| Item | Verdict | Evidence |
|---|---|---|
| §2–3 set-up (Lemma 2.2, Prop. 3.1, Def. 3.2, Lemmas 3.3, 3.4) | VALID | [S4S7 blind review](../reviews/ag1-severn-s4-s7-blind.md) |
| Lemma 3.6 (m_ρ = 6, (3,3), g = 505 441) | VALID + COMPUTED | S4S7 review; `ag2-severn-chars.g` |
| §4.1 / Def. 4.1 | VALID | S4S7 review |
| **Lemma 4.2** | **GAP (repairable)** | The description of Schoen's Sublemma 2.9 is FALSE: it excludes only characters of order p. Repair: apply Lemma 4.3 to all 45 ramified suppliers. The repair is unreviewed. |
| **Lemma 4.3** | VALID (one review) | S4S7 review |
| §4.2, Lemma 4.4, X*(T) = Z^44 ⊕ (Z/2)^4 | VALID + COMPUTED | S4S7 review; `ag2-severn-chars.out` |
| **Prop. 4.5** (51-supplier identity) | COMPUTED | `ag2-severn-table.py`, `ag2-severn-rows.g`, `ag2-severn-match.py`: all 51 rows recomputed from the group; identity holds |
| **Prop. 4.6** (Γ, Milne Thm 3.2, contraction, descent) | VALID (one review) | S4S7 review |
| **Lemma 5.1** | **GAP (repairable)** | [S5 blind review](../reviews/ag1-severn-s5-blind.md): citation [4] lacks the codifferential formula; the "Zariski open" clause needs an algebraic-bundle remark |
| **Lemma 5.2** (Katz hypotheses; monodromy = ρ(G); class datum) | VALID | S5 review |
| **Lemma 5.3** | VALID | S5 review |
| Prop. 5.9(2) / Cor. 5.11 (rank 9) | logic VALID; coefficient COMPUTED | S5 review; AF.2 `af2-severn-g32.py` |
| Prop. 6.3 (class [−2]) | COMPUTED (AF.2); §6 proof text unreviewed | AF.2 |
| **§7** (Lemma 7.1, Thm 7.2, proof of Thm A) | VALID; no variational HC | S4S7 review |
| **Theorem A overall** | no FALSE step, two repairable gaps; **HEURISTIC, not verified** | synthesis §2, §4 |

**Side finding (HEURISTIC).** Schoen 1988's printed Sublemma 2.9 conclusion is H·(F_i)^{Z/m} ≃ H·(F_i)^{Z/(m/p)}. It excludes only characters of order p, so for composite m it does not reach primitive characters. This is based on one reviewer plus the orchestrator's visual check of p. 19, and is recorded as an open question.

## Silaev closure table (T1 = (18; 1,4,4,9), T2 = (6; 1,3,3,3,3,3,4,4))

| Item | T1 | T2 | Evidence |
|---|---|---|---|
| Exact dim 35 (Prop. 6.1, N = 8) | — | **35, COMPUTED exactly** (all 12 families; 66 placements) | `ag2-silaev-dim35.py`; independent scratch reproduction by the second reviewer |
| L0: the Fox/Magnus model is the geometric monodromy | — | UNVERIFIED citation; Menet–Nguyen Thm 5.1 support (statement cited) | [ag-comp-checks.md](../notes/ag-comp-checks.md) §1.5 |
| Cor. 5.2 as printed | GAP (repairable) | GAP (repairable) | [second blind review](../reviews/ag2-silaev-second-blind.md); AF.1 |
| Cor. 5.2 with R1 + R2 | VALID given (H) | VALID given (H) | second review: R1, R2 CLOSED, no new gaps |
| Prop. 6.1 as printed | GAP (repairable) | VALID given dim 35 | second review |
| Prop. 6.1 with R3 | VALID | n/a | second review: R3 CLOSED |
| (H) = Prop. 5.3; Prop. 5.1 | VALID (one review, AF.1) | VALID (one review, AF.1) | AF.1 |

## Go / no-go for Phase AH (Severn G₃₄ eightfolds, 2610.00387)

**GO, conditional.** No structural flaw was found in the shared machinery: Schoen suppliers, the character identity, Milne contraction, exact dominance and Hilbert-scheme spreading. The one shared defect, the scope of Schoen's Sublemma 2.9, is covered by Severn's own general Lemma 4.3.

Recommended order:
1. **AH-0:** close G32.
   - Second blind review of Lemma 4.3 and Prop. 4.6.
   - Blind review of §6 (Lemma 6.2, Prop. 6.3).
   - Write out and review the repairs to Lemmas 4.2 and 5.1.
   - Settle the Schoen composite-m question.
2. **AH-1:** audit G₃₄, focusing on its degeneration / product step. The G32 audit does not cover that step.
3. **AH-2 (optional):** Silaev L0 and the T1 invariant counts, in committed scripts.

## Unverified / pending
- **Severn:**
  - the Lemma 4.2 and Lemma 5.1 repairs are unreviewed;
  - Lemma 4.3 and Prop. 4.6 have one review each;
  - the §6 proof text has not been reviewed;
  - §8 and §9 (Corollary C, Theorem B) are out of scope.
- **Schoen 1988 composite-m:** Sublemma 2.9 scope (open).
- **Silaev:**
  - L0 (citation);
  - Prop. 5.3 has one review, with Shioda checked only via secondary sources;
  - the T1 invariant counts are not committed.
- **Not committed:** the blind reviewers' scratch computations in `/tmp/ag-rev-*`.

## Next objective
None authorized. Phase AH has not been started. If asked: AH-0, then AH-1, as above.

## Specialist questions
See synthesis §7: Schoen's composite m; a reference for the Magnus model for unequal exponents; a reference for the codifferential of an isotypic factor; the G₃₄ degeneration step.

# Phase AQ synthesis · F1 re-read, all-powers gaps R1–R6, standalone note decision

**HEURISTIC — orchestrator synthesis, 2026-12-21.** Run: [aq-run.md](../state/aq-run.md); checkpoint [317](../checkpoints/317-phase-aq.md). Not a proof of the Hodge conjecture. The Q(i) transfer route and statement are rStation 66/67's (unrefereed); ours is the volume-free simplification via the AK-2 rank-15 hypersurface on T5 ([proof file](ap1-qi-weil-volumefree-proof.md)).

## AQ-1 (blind re-read of §§3.1, 4, errata 1–3) — [review](../reviews/aq1-f1-errata-blind.md)

| item | verdict | conf. |
|---|---|---|
| F1 (ordinary alternation; u_* does not kill the line) | VALID (exact check n = 2, 3, 4: 2, 6, 24 vs 0 for symmetric) | 0.85 |
| F2 (Riemann–Roch bound) | VALID as arithmetic (§3.2 context not in packet) | 0.6 |
| F3 (K-compatible polarization) | VALID | 0.8 |
| §4 | VALID given Prop. 3.1; asks for one sentence on independence of the β_k | 0.85 |
| §3.1 | GAP: rStation 66 Thm B used but not quoted in the packet | 0.7 |
| **overall** | **GAP** | 0.75 |

The §3.1 GAP is a packet-scope artifact: the packet (as specified) excluded rStation 66 Thm B, which was blind-reviewed VALID separately (AO-1: VALID 0.85, M = 2 VALID 0.88), with its Gale/rStation 40 inputs reviewed in AP-2. Still, AQ-1 did not return VALID, so the theorem is **not** declared fully verified at working level in this phase. Orchestrator appended erratum 6 (independence of β_k, via nondegeneracy of the polarization restricted to the sub-Hodge structure $j^*H^1(A)$) and erratum 7 (wording); both unreviewed.

## AQ-2 (R1–R6) — [review](../reviews/aq2-allpowers-r1-r6-blind.md)

| gap | verdict | conf. |
|---|---|---|
| R1 rStation 56 "[13, …]" → Moonen–Zarhin [14] | REPAIRABLE GAP (citation) | 0.90 |
| R2 "[16, Prop 5]" → rStation 3 Prop 5 Step 1 (or Milne Thm 1.8 with −d⁴ rescaling) | REPAIRABLE GAP (citation; unrefereed source) | 0.80 |
| R3 eq. (25) no-graph argument → SL₃², kernel in (24) | CLOSED | 0.85 |
| R4 B₄ neat via MZ §5.11 Case 2 | CLOSED | 0.85 |
| R5 Markman det H vs Milne Prop 1.6: discriminant (−1)ⁿ; −1 for sixfolds, +1 fourfolds; rescalings −a², −d⁴ ≡ −1 | CLOSED | 0.85 |
| R6 MZ Prop (2.4)(i),(iii), Remark (1.7) for indefinite quaternionic surfaces | REPAIRABLE GAP (missing citation) | 0.90 |
| **overall, Prop 6.1 nonsimple members** | repairable, expected to close; no structural gap, nothing FALSE | 0.75 |

Remaining undecided: rStation 56 §9.1 type-III volume tensors in all placements; §9.4(f), §9.5 checked at cited-statement level only; simple-member part reviewed earlier (AO-2, 0.8). All powers: **not verified**.

## AQ-3
Condition (AQ-1 = VALID) not met. Standalone note `aq3-qi-weil-volumefree-note.md` **not written**. Obstruction: a single blind read covering §3.1 together with the statement of rStation 66 Thm B, plus errata 6–7.

## Recommendation for Phase AR
1. (Short) One blind reviewer reads §§3.1, 4 with errata 1–7 **and** the verbatim rStation 66 Thm B statement + Lemma 2.1; if VALID, write the standalone attributed note.
2. Then close out this arc (Q(i) Weil classes) and return to either packaging Proposition AM or the AN divisor case; the all-powers claim can be finished by writing the three citation repairs R1, R2, R6 and auditing rStation 56 §9.1.

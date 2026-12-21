# Phase AS synthesis · all-powers closure and standalone-note reviews

**HEURISTIC — orchestrator synthesis, 2026-12-21.** Run: [as-run.md](../state/as-run.md); checkpoint [319](../checkpoints/319-phase-as.md). Not a proof of the Hodge conjecture. Originals: Proposition AM and its criterion; the volume-free T5 simplification, §4 determinant → W_K step and (2.3) repair. Audited unrefereed: rStation 66, 67, 56, 40 v4, 3, 115, 75; OpenAI Gale.

## AS-1 — [review](../reviews/as1-allpowers-closure-blind.md)
| item | verdict | conf. |
|---|---|---|
| R1 (MZ (3.8), (0.2)(g), (5.11)) | VALID; must say k′ in the centre (erratum 1) | 0.85 |
| R2 (rStation 3 Prop 5 Step 1 + Milne Thm 1.8) | GAP repairable: Step 2 used SU(φ) instead of S(A) = U_{L_B}×U_{L_C} (erratum 2); Step 1 recomputed exactly | 0.80 |
| R6 (MZ (2.4)(i),(iii), (1.7)) | VALID | 0.90 |
| rStation 56 §9.1 | GAP repairable: type-III all-powers step sketched; repair via Lefschetz group components + Markman Cor 1.6.1 (erratum 3) | 0.80 |
| §9.4 / §9.4(f) / §9.5 | VALID | 0.85 / 0.90 / 0.88 |
| **rStation 67 Prop 6.1, nonsimple part** | **working level after repairs** (errata 1–3, not re-reviewed) | 0.75 |

**All-powers status (rStation 67 Thm A for Q(i)):** nonsimple part at working level conditional on errata 1–3 (unreviewed) and unrefereed rStation 3 Step 1 / 56; simple part AO-2 VALID 0.8. Overall: **working level, CONDITIONAL; not yet "verified"** until errata 1–3 get one confirming read. Still unverified: Markman Lemma 3.1.3 / §7.4 internals; R2 different-normal-closure case; Lefschetz-group component count (standard).

## AS-2 — AR-2 Proposition AM note — [review](../reviews/as2-prop-am-note-blind.md)
VALID as a conditional working-level note, 0.83. Corollary C VALID 0.85 (use 0.82). B1 discrepancy explained (different tuples/braids; "B1 False" on c1 = both hyperbolic = AM-2's "n/a"); B2 recomputed exactly on all 8 tuples, no cyclotomic factor; no verdict changes. Fixes: define (S4_N) = maximal; state no automorphism merge is used; align numbering; fix §3.3 table (rows mix tuples; 𝒩 = (irreducible quartic)^8, not irreducible); repair-range consistency; dangling sentence; state that conditionality is rStation 115 Thm 3 + un-re-reviewed repairs; check "2733".

## AS-3 — AR-3 Q(i) note — [review](../reviews/as3-qi-note-blind.md)
VALID at working level with repairable gaps, 0.70. All arithmetic recomputed. F1 (P2): §4 Step 2 must show f_k(v) ∈ im j^* — fix ε self-adjoint for g ↦ g⁻¹ or fix the action convention (g⁻¹)^* with PD_Y(g^*α) = (g⁻¹)_*PD_Y(α) (AR-1 had judged erratum 6 convention-independent via the perfect pairing im ε × im ι(ε); state it explicitly). F2 undefined r′; F3 symbol clashes (r, n, Z, N, D, M, Δ, m); F4 dependency table (heading, add Gale Prop 3.3, Deligne Hodge III 8.2.5, Chevalley–Weil, Pontryagin; §3.3 not §3.2; Landherr/Lefschetz are published); F5 drop reference to internal errata; Schmid (4.12) vs (4.9).

## Phase AT checklist (handoff/v2/ packaging; not started)
1. Revise `ar3-qi-weil-volumefree-note.md` → v2 applying AS-3 F1–F5 (F1 with explicit convention); short blind confirm of §4 Step 2.
2. Revise `ar2-proposition-am-standalone.md` → v2 applying AS-2 fixes; verify "2733" and Q(√−5) merges.
3. Fold AS errata 1–3 into an all-powers note (rStation 67 Thm A for Q(i), with attribution), short blind confirm.
4. Verify citation numbers: Schmid (4.12)/(4.9), Scharlau Ch. 10 Landherr, Birkenhake–Lange Pontryagin ring, Markman Lemma 3.1.3.
5. Assemble `handoff/v2/`: README (scope, attribution, status labels, not-a-proof-of-HC statement), the two notes (+ all-powers note if confirmed), reviews index, experiments manifest with sha256 (ak2, am2, am3, an3), BibTeX; leave `handoff/v1/` untouched.
6. Build `handoff/v2.zip`, record its sha256 in the run file; commit (handoff/v1/arxiv/ excluded); no push.

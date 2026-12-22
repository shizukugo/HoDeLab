# Checkpoint 325 · Phase AY · blind reviews with independent reimplementations of Proposition AX and Theorem 6; class (e) W(E₈)·μ₈

**HEURISTIC — checkpoint, 2026-12-22.** Phase AY complete; AZ not started. Run [ay-run.md](../state/ay-run.md); synthesis [ay-q2-synthesis.md](../notes/ay-q2-synthesis.md). Not a proof of the Hodge conjecture.

| item | result |
|---|---|
| AY-1 blind review of AX-1 (packet only, own reimplementation) | Theorem F VALID 0.92; (d) covering argument VALID 0.90; Proposition AX (1) VALID 0.88, (2) VALID 0.87, (3) VALID 0.87 — all CONDITIONAL; no FALSE; two inessential GAPs (withheld artefacts). New: three (d) configurations have exactly one component (unreviewed) |
| AY-2 blind review of AX-2 (packet only, own reimplementation) | Theorem 6 VALID 0.85; Prop. 3 VALID 0.9; Prop. 5 VALID 0.87; validations reproduced; three repairable GAPs (erratum appended to the ax2 note) |
| Status upgrade | Proposition AX and Theorem 6 (+ Props. 3, 5): working-level VERIFIED, CONDITIONAL (rStation 115 Thm 3 relevance, CLAIMED) |
| AY-3, class (e) | (e)(I) and all eight (e)(III): exactly one Hurwitz component each, certified (unreviewed, single implementation); (e)(II) ×2 OPEN; DL24 Thm 18 alone does not settle (e)(I) |
| Question 4 (q = 5) | not decided; (C2) PROVED for the induced lattice, (C1) reduced to a Mackey condition |
| Open in the Q(√−2) route | (e)(II); N′ = 12 divisor cases (d)(I), (e)(I); review of AY-3 |

Scripts (rerun by the orchestrator with a third hash seed; exit 0; byte-identical; `ALL ASSERTIONS PASSED`): ay1-ax1-reimpl.py (`03d30d03…a58f`, .out `f736293b…8b74`, 226 s); ay2-ax2-reimpl.py (`ccff9fc0…4dbaa`, .out `4654343f…6de5a`, 161 s); ay3-e-we8mu8-components.py (`384ae7ee…526fe3`, .out `633908b7…ddb31`, 579 s).

## Unverified / pending
1. AY-3's (e)(I)/(e)(III) one-component results: unreviewed, single implementation; DL24/LR16 inputs CITED (primary sources [BGRW17], [Weg17], [WY23] not fetched).
2. AY-1's three exactly-one-component (d) results: single referee, unreviewed.
3. (e)(II) (two configurations); exact counts for six (d) configurations; divisor cases (d)(I), (e)(I).
4. Theorem 6: Lemma 2's Shapiro-with-forms step checked on paper only; (H2) assumed; standard topology not fetched.
5. Question 4: (C1) for unknown (G, H); existence of a [5]-producing 5-ramified cover.

## Next objective (recommendation; Phase AZ not started)
Close class (e) to working level: blind review with an independent reimplementation of AY-3 §3 (node lemma, escape criteria, pair graph, DL24/LR16 inputs), and in parallel attack (e)(II) (elliptic non-quasi-Coxeter blocks via maximal-rank reflection subgroups). Then a standalone note on the Q(√−2) descent classes (Proposition AX, (e), Theorem 6) with the errata folded in, and one confirming blind read.

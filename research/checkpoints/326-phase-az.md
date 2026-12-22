# Checkpoint 326 · Phase AZ · the Q(√−2) descent arc of rStation 115: blind review of AY-3 for (e)(I)/(e)(III), the two (e)(II) configurations, standalone note

**HEURISTIC — checkpoint, 2026-12-22.** Phase AZ complete; BA not started. Run [az-run.md](../state/az-run.md); synthesis [az-q2-closure-synthesis.md](../notes/az-q2-closure-synthesis.md). Not a proof of the Hodge conjecture.

| item | result |
|---|---|
| AZ-1 blind review of AY-3 (packet only; independent reimplementation) | Lemma 3.2 VALID 0.95; Lemma 3.4 VALID 0.94; Theorem 3.5 VALID 0.92 for (e)(I) and each of the eight (e)(III) configurations; canonical §3.5 numbers all reproduced (0.98); certificates on its own tuples, one per component, VALID 0.96; Proposition AY parts 1–2 VALID as CONDITIONAL 0.88. One FALSE-as-described item, immaterial: "within two rounds" (synchronous rounds 4/3/3/2/2); erratum appended to the AY-3 note |
| Status upgrade | (e)(I) and the eight (e)(III) configurations: one component each, certified — working-level VERIFIED, CONDITIONAL |
| AZ-2, the two (e)(II) configurations | exactly one Hurwitz component each, B2-certified on three tuples each; Corollary C gives no (H3) source — PROVED + COMPUTED + CITED, **unreviewed**, single implementation |
| AZ-3 standalone note | `research/notes/az3-q2-descent-standalone.md`: Proposition AX, class (e) (incl. §4.10 for (e)(II)), Theorem 6 with all AY-2 errata and the AY-3 correction folded in; placeholders filled by the orchestrator; not yet blind-read |
| Q(√−2) list (CONDITIONAL on the CLAIMED rStation 115 Thm 3 and Theorem A v2) | every configuration of (d), (e), (f) has all its components certified at Theorem A level ((e)(II) unreviewed); open: the 8-dimensional divisor cases of (d)(I), (e)(I); q = 5 |

Scripts (rerun by the orchestrator with a third hash seed; exit 0; byte-identical; `ALL ASSERTIONS PASSED`):
- `az1-ay3-reimpl.py` (`9b81769a…aa5c`, .out `17509aa0…eae4`): 581 s.
- `az2-e2-components.py` (`9a8f84a6…dfd5`, .out `c8b6e13f…229c`): 1742 s.

## Unverified / pending
1. AZ-2's (e)(II) result (Theorem 2.9, Proposition AZ-2):
   - unreviewed;
   - single implementation that reuses AY-3 code;
   - rests on [BGRW17] Thm 1.1, Thm 1.2 and Cor. 1.3 (Cor. 1.3 uses Dyer's theorem, not fetched; Thm 1.1 is partly computer-checked).
2. The standalone note has not been read by an independent referee.
3. AY-3's own certified tuples are unchecked; AZ-1 certified every component with its own tuples instead.
4. The three exactly-one (d) results of AY-1 rest on a single referee.
5. Other open cases:
   - the 8-dimensional divisor cases of (d)(I) and (e)(I);
   - exact counts for six (d) configurations;
   - the q = 5 question.
6. Theorem 6 caveats:
   - the Shapiro-with-forms step is on paper only;
   - (H2) is assumed;
   - standard topology was not fetched.
7. Everything depends on the CLAIMED rStation 115 Theorem 3. [Weg17] was not fetched.

## Next objective (recommendation; Phase BA not started)
Close the Q(√−2) arc at working level:
- a blind review, with an independent reimplementation, of AZ-2 §2 and P4–P7;
- in parallel, a confirming blind read of the standalone note;
- then fold the note into a `handoff/v3/` release, prepared locally with no external action.

Alternative: the 8-dimensional divisor cases, or another field on the Phase AW frontier map.

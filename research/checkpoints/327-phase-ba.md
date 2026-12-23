# Checkpoint 327 · Phase BA · Q(√−2) descent arc finalized: blind review of AZ-2 (e)(II), blind review of the standalone note, handoff/v3

**HEURISTIC — checkpoint, 2026-12-23.** Phase BA is complete; BB has not been started. Run record: [ba-run.md](../state/ba-run.md). Synthesis: [ba-q2-final-synthesis.md](../notes/ba-q2-final-synthesis.md). This is not a proof of the Hodge conjecture.

| item | result |
|---|---|
| BA-1: blind review of AZ-2, packet only, with an independent exact reimplementation `ba1-az2-reimpl.py` | Lemma 2.3 VALID 0.92; Lemma 2.4 (reduction to the 54 x′-classes) VALID 0.93; Lemma 2.5 VALID 0.90; Lemmas 2.6, 2.7 VALID 0.95; the six rules of §2.6 VALID 0.90–0.95 (rule D never needed); **Theorem 2.9 VALID, conditional, 0.90 for each of (e)(II)+3780 and (e)(II)+2240**; certificates on 4 own tuples VALID 0.92. **Proposition AZ-2: GAP (repairable) as stated** (F4, the Shapiro factorization of the period map, and F5, Galois twists of U, missing); **VALID as CONDITIONAL 0.85 with them.** F1–F3 are presentational. No FALSE item. Every canonical number of AZ-2 reproduced |
| Status upgrade | (e)(II), both configurations: one component each, certified. Working-level VERIFIED, CONDITIONAL (two independent exact implementations + blind review) |
| BA-2: blind review of the standalone note v1, whole document | **GAP (repairable), 0.80.** No FALSE statement; the four corrections were found folded in. 54 fixes: 1 mathematical (Prop. 3 step 5 wording), 30 clarity, 23 cosmetic |
| Note v2 | `research/notes/az3-q2-descent-standalone-v2.md`: all 54 fixes and the BA-1 outcome applied (F4 in (C1), F5 in §1.6, F3 in §4.10); numbering by section with a concordance. Not re-reviewed. v1 unchanged apart from an appended pointer |
| Q(√−2) arc | All 21 configurations of (d), (e), (f) have every Hurwitz component certified at Theorem A level, verified (working level). This is CONDITIONAL on the CLAIMED rStation 115 Thm 3 / rStation 75 v2 (including F4) and on Theorem A v2 (internal; repairs not re-reviewed). Open: the 8-dimensional divisor cases of (d)(I), (e)(I); q = 5; six (d) counts |
| handoff/v3 | README, REVIEWS_INDEX (AM–BA), EXPERIMENTS_MANIFEST (56 AK–BA files, AST float audit), BIBLIOGRAPHY.bib (32 entries), notes/ (at1 v2, at2 v2, at3, Q(√−2) note v2) |
| handoff/v3.zip | **87 948 bytes, sha256 `bb49f5d043508063b56e219c2dc74827ebcd9b8ba37d27755357412610cd34fb`**; 10 entries under `handoff/v3/`; `unzip -t`: no errors |

**Script runs** (each exited 0, matched byte for byte, and printed `ALL ASSERTIONS PASSED`):
- `ba1-az2-reimpl.py` (`3a379ba6…67f4`, .out `c9ad14a1…9d39`). Three referee runs of about 10.5 min, plus the orchestrator rerun with PYTHONHASHSEED=24680 (615.7 s).
- `ba3-handoff-manifest.py` (`7b08b801…664c`, .out `cf989c66…8f79`). Two runs.

No floating point is used in the mathematics; timings go to stderr.

## Unverified / pending
1. Note v2 has not been read by an independent referee.
2. The three exactly-one (d) results and the (d) covering set rest on a single referee (AY-1); (C3) of note v2 §3.5 is outstanding.
3. Some author material was withheld from BA-1 and is checked only by AZ-2 itself: the tuples 201–203 and 301–303, and the agreement R2 with AY-3.
4. Theorem A v2 / Corollary C: repairs R2–R7 not re-reviewed.
5. Cited literature used as a black box:
   - the computer-assisted parts of LR16 and BGRW17, which have uniform proofs in WY23;
   - Carter 1972, Dyer 1990 and Wegener 2017, none of them fetched.
6. Everything rests on the CLAIMED rStation 115 Theorem 3 and rStation 75 v2, including F4.
7. OPEN: the 8-dimensional divisor cases (d)(I), (e)(I); the q = 5 / class [5] question; exact counts for six (d) configurations.

## Next objective (recommendation; Phase BB not started)
- **Short, packet-only closing task:** a confirming blind read of note v2, and a second referee for the (d) component arguments.
- **Main task:** pivot from the rStation 115 descent list to the Phase AW frontier map, for example the q = 5 question as an explicit cover-existence problem.
- Do not re-attack the divisor cases without a new idea.

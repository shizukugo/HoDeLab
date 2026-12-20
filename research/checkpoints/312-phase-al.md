# Checkpoint 312 · Phase AL · Q(√−5) and Q(√−15): clearance and exact cover scouts

**HEURISTIC — checkpoint, 2026-12-20.** Phase AL is complete and Phase AM has not been started.
- Run record: [al-run.md](../state/al-run.md). Synthesis: [al-q5-q15-synthesis.md](../notes/al-q5-q15-synthesis.md).
- No new case of the Hodge conjecture is proved, and none is newly verified.
- Git: HEAD at start `70a2b44`; one commit at the end; not pushed.
- Context: the user pivoted from the AK recommendation (Q(i) transfer route) to Q(√−5)/Q(√−15).

## Verdict table

| claim | label | evidence |
|---|---|---|
| Each field has exactly one ramified-only nonsplit class R (Q(√−5): [2] = [3] = [7]; Q(√−15): [2] = [3] = [5]); every other nonsplit class involves an inert prime ≥ 11 (resp. ≥ 7) | PROVED + COMPUTED (hand, scratch) | [AL-1](../notes/al1-q5-q15-clearance.md) §1 |
| No refereed result on any Weil sixfold or eightfold over either field; the full 9-dimensional class-R domain, all inert-involving classes and split eightfolds are unclaimed (only one-parameter class-R sub-families are claimed: rStation 133/174/279) | CITED, absence of evidence within the stated coverage | AL-1 §§2, 6 |
| Cyclic covers never give a Q(√−5)- or Q(√−15)-Weil sixfold (8 \| φ(d), 12 ≢ 0 mod 8); eightfold-sized pieces carry Q(ζ_d) and have period dimension ≤ 4 | PROVED + COMPUTED | `al2-qsqrt5-scout.py/.out`, `al3-qsqrt15-scout.py/.out` |
| A K-valued character's pseudo-reflection has eigenvalue −1; none occurs among 146 (Q(√−5)) and 94 + 1020 (Q(√−15)) characters in the searched spaces | PROVED + COMPUTED | same |
| Largest branch count r in the searched spaces: Q(√−5) 11 (sixfold) / 12 (eightfold); Q(√−15) 9 / 10. Needed: 12 / 18 | COMPUTED (search spaces in the synthesis) | same |
| rStation 115 descent tables (b) and (c) reproduced; G₂₇ data computed; product-one generating witnesses; H¹_par of dimension 6 with (3,3) at all embeddings | COMPUTED | same |
| N′ = 12 descent data (the only ones reaching dimension 9): an exact braid-monodromy certificate excludes the flat isomorphism H¹(U) ≅ H¹(U^σ) on the Hurwitz components of all 16 sampled tuples (4 for Q(√−5), 6 + 6 for Q(√−15)) | PROVED (unreviewed; Shapiro, flat-isomorphism and finite-index inputs CITED from rStation 115) + COMPUTED | same |
| Other Hurwitz components of those Nielsen classes | UNDECIDED (about 10¹⁷ tuples) | — |
| Surviving candidate for a full-domain sixfold or split-eightfold source over either field | **none** in the searched spaces; so no Hermitian form or discriminant was computed | — |

## Orchestrator reruns
- `python3 research/experiments/al2-qsqrt5-scout.py > …`: exit 0, 11 min 51 s, "ALL ASSERTIONS PASSED", byte-identical (`.out` sha256 `4b2ba2b3…53b3e5`; script `edced26b…4e1b45`).
- `python3 research/experiments/al3-qsqrt15-scout.py > …`: exit 0, 11 min 17 s, "ALL ASSERTIONS PASSED", byte-identical (`.out` sha256 `f31577dd…bf0960c`; script `892c1fa9…85308c`).

## Decision for Phase AM
- **NO-GO:** a period-map rank and supplier identity over Q(√−5)/Q(√−15). No candidate survives.
- **GO (recommended), AM-b:** settle the descent route on all Hurwitz components of the three N′ = 12 Nielsen classes:
  - Q(√−5): W(H₄)·μ₄ (b)(I);
  - Q(√−15): G₂₇ R¹² and W(H₄)×μ₃ (c)(I).

  Do this by a component-free monodromy certificate or a component count, together with a blind review of the certificate argument. If a component escapes, the single strongest candidate is **Q(√−15), G₂₇ with 12 reflections** (target class R).
- **Optional, AM-c:** extend the reflection-free screen (d ≥ 9 / ≥ 14).
- **NO-GO, AM-d:** other two-ramified-prime fields; the same diagnosis applies.
- **Available if re-prioritized, AM-e:** the Q(i) [−7] transfer route from 311.
- **Diagnosis (HEURISTIC):** the reflection-character fields among imaginary quadratic fields (Q(i), Q(√−3), Q(√−7), Q(√−2)) each have one ramified prime. So class R over these fields needs either a reflection-free source of large degree or a non-Galois descent, and the descent is obstructed on every sampled component.

## New versus already known
See the synthesis, §"New versus already known".
- New to our knowledge: the per-component descent certificates (unreviewed) and the exact screens.
- Sub-family claims and the descent list are rStation's (unrefereed).

**Contribution to the Hodge conjecture:** none new.

## Unverified / pending
- AL-1:
  - journals, MathSciNet, zbMATH and rStation discussions not searched;
  - Benard / Shephard–Todd character fields taken from rStation 75 v2;
  - Markman's journal status unverified (SIAM 403);
  - Floccari–Fu's all-K scope read from the abstract only.
- AL-2/AL-3:
  - Hurwitz components without a sampled tuple undecided;
  - the certificate argument unreviewed;
  - most Schur indices undecided (irrelevant to the verdict);
  - groups outside the searched spaces not covered;
  - eightfold descent outside rStation 115's list not classified;
  - Severn's budget and rStation 75 not re-fetched in AL-2/AL-3.
- Carried over from 311: the Q(i) transfer-route gates (rStation 66 Thm B at M = 2; rStation 67 Thm B; the AK-2 rank-15 review); G34 residuals; Silaev not VERIFIED.

## Next objective
None authorized. Phase AM has not been started. If asked: AM-b above (flat orchestration; blind packet for the certificate argument).

## Specialist questions
1. The three questions in `handoff/v1/proof-steps/03-specialist-questions.md` are unchanged.
2. From 311: does rStation 66 Thm B (M = 2) hold?
3. New: for a non-Galois descent B′ → B with Q(χ_V) = K, is the braid monodromy of H¹_par(U) on every Hurwitz component of rStation 115's N′ = 12 Nielsen classes "big" enough that it is not isomorphic to its Galois twist on any finite-index subgroup?

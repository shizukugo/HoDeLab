# Phase AT synthesis · final notes, confirmations, handoff/v2

**HEURISTIC — orchestrator synthesis, 2026-12-21.** Run: [at-run.md](../state/at-run.md); checkpoint [320](../checkpoints/320-phase-at.md). Not a proof of the Hodge conjecture.

## Confirmations
| review | target | verdict | conf. |
|---|---|---|---|
| [AT-1](../reviews/at1-qi-step2-blind.md) | Q(i) note v2 §4 Step 2 (explicit conventions, self-adjoint ε, f_k(v) ∈ im j^*) | **VALID**; AS-3 F1 closed; remark editorially strengthened afterwards (identity holds for any idempotent) | 0.90 |
| [AT-2](../reviews/at2-allpowers-errata-blind.md) | all-powers note: R1 / R2 / §3.1 type III | VALID 0.85 / VALID 0.85 (cond. rStation 3 Step 1) / **GAP repairable** 0.80 | 0.80 |

AT-2 findings for §3.1: (a) cite MZ Thm (0.1)(ii) for Hg = identity component of index-2 group; (b) pair Hg with S, not a subgroup of L with Hg; (c) Markman Cor 1.6.1 makes the class on B algebraic, not "on powers". Applied to the note after the review; **the repaired paragraph is not re-reviewed**, and its final step (algebraic classes on powers = invariants of the algebraic subgroup) is cited at UNVERIFIED item level.

## Citation checks
Schmid (4.12) = several-variable Nilpotent Orbit Theorem (verified in PDF; (4.9) one-variable). Markman Lemma 3.1.3, Thm 1.5.1, Cor 1.6.1 verified. Scharlau Landherr: Ch. 10 only. Birkenhake–Lange: no item number. "2733": coincidence of two correct figures (am3 moves; an5 boundary types). No automorphism merge in any Q(√−5) count.

## Status
| result | status |
|---|---|
| Weil classes on all Q(i)-Weil sixfolds (volume-free; route rStation 66/67) | working-level VERIFIED, conditional on audited unrefereed inputs |
| Proposition AM (ours) | working-level, conditional (rStation 115 Thm 3 / 75; un-re-reviewed repairs); v2 note not re-reviewed; divisor case open |
| All powers, Q(i) (rStation 67 Thm A) | working level, conditional; §3.1 type-III repair pending confirmation |

## handoff/v2 manifest
- handoff/v2/README.md, REVIEWS_INDEX.md, EXPERIMENTS_MANIFEST.md, BIBLIOGRAPHY.bib (19 entries), notes/{at1-qi-weil-volumefree-note-v2.md, at2-proposition-am-standalone-v2.md, at3-qi-allpowers-note.md}
- handoff/v2.zip: 38300 bytes, sha256 `165c505f92620a3b023fc95aac3f9f429b08604c8f9f72dd5fc955c664307760`, `unzip -t`: no errors.

## Options after AT
1. One short blind read of the repaired type-III paragraph (and the AM note v2) to remove the last caveats.
2. Return to the Phase AN 8-dimensional divisor case.

# HoDeLab handoff v2 (Phase AT, 2026-12-21)

**This package does not contain a proof of the Hodge conjecture.** It contains three working-level notes about specific families of abelian varieties, each conditional on stated inputs, several of which are **unrefereed AI-generated preprints** (rStation papers 3, 40 v4, 56, 66, 67, 75, 115; OpenAI "Gale" preprint). "Reviewed" below means independent blind review by AI agents inside this project, not journal refereeing.

## Our original results vs audited claims

| | ours (original) | audited, not ours |
|---|---|---|
| Proposition AM | the no-go theorem, its descent criterion (Theorem A, tests B1 corrected scope / B2), one-component proofs, exact computations reproduced by three implementations | rStation 115 (descent framework, Thm 3 classification), rStation 75 (source definitions) |
| Q(i) Weil classes | the volume-free simplification (explicit Hurwitz component T5 with period-map rank 15, AK-2); the written determinant → Weil-space step; the repair of rStation 66 (2.3) | statement and transfer route: rStation 66 Thm B, rStation 67 Thm B; upstream OpenAI Gale Lemmas 3.1–3.4, rStation 40 v4 §8.2 |
| Q(i) all powers | written repairs R1, R2, R6 and the type-III step | statement rStation 67 Thm A / Prop 6.1; rStation 56 §§7–9; rStation 3 Prop 5 Step 1 |

## Status of the three notes (`notes/`)

| note | status | last confirmation |
|---|---|---|
| `at1-qi-weil-volumefree-note-v2.md` — Weil classes on every Q(i)-Weil sixfold are algebraic | **working-level VERIFIED, CONDITIONAL** on the unrefereed inputs above (each blind-reviewed for the parts used) | AT-1: §4 Step 2 VALID 0.90; whole note v1 VALID w/ repairable gaps 0.70 (AS-3), all fixed in v2 |
| `at2-proposition-am-standalone-v2.md` — Proposition AM (no maximal descended source for three N′ = 12 families over Q(√−5), Q(√−15); N′ = 11 variant) | **working-level, CONDITIONAL** on rStation 115 Thm 3 / rStation 75 and un-re-reviewed repairs; 8-dimensional divisor case OPEN | AS-2: v1 VALID 0.83 (editorial fixes applied in v2; v2 not re-reviewed) |
| `at3-qi-allpowers-note.md` — HC on all powers of Q(i)-Weil sixfolds | **working level, CONDITIONAL; NOT fully confirmed**: AT-2 returned R1 VALID, R2 VALID, but the §3.1 type-III repair **GAP (repairable)**; repaired text re-written after AT-2, not re-reviewed; one step cited at UNVERIFIED item level; simple part not re-audited since Phase AO | AT-2 overall 0.80 |

## Contents
- `notes/` — the three notes.
- `REVIEWS_INDEX.md` — all blind reviews AM–AT with verdicts.
- `EXPERIMENTS_MANIFEST.md` — SHA-256 of the exact-arithmetic scripts and outputs (AK–AN).
- `BIBLIOGRAPHY.bib` — citations of the three notes.

Citation checks (Phase AT): Schmid (4.12) verified (several-variable nilpotent orbit theorem; (4.9) is the one-variable version); Markman Lemma 3.1.3, Thm 1.5.1, Cor 1.6.1 verified in the arXiv PDF; Scharlau (Landherr) verified at chapter level only (Ch. 10); Birkenhake–Lange cited without item number.

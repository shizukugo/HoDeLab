# 01 · Consolidated verdict summary (checkpoints 307–310)

*HoDeLab handoff v1, 2026-12-20. English only.*

**Attribution.** The theorems audited here are claims in **unrefereed** preprints:
- A. Silaev, Zenodo 25101941;
- B. Severn, hexagon:2610.00246v3 ("G32"), and hexagon:2610.00387v2 = v1.5 ("G34").

Verdicts come from independent blind reviewers, each of whom saw only a fixed text packet and the published sources it cites. Computations are exact and committed (see `../code/MANIFEST.md`).

**Labels.**
- **VALID / GAP (repairable | structural) / FALSE:** verdicts on proof steps.
- **COMPUTED:** exact script output.
- **VERIFIED at working level:** this project's internal standard. Every step has been positively blind-reviewed at least once and every finite input exactly computed. It is not a referee's acceptance and does not make a result "established".

---

## A. Silaev (Zenodo 25101941), families T1 = (18; 1,4,4,9) and T2 = (6; 1,3,3,3,3,3,4,4)

| Item | T1 | T2 | Reviews / evidence |
|---|---|---|---|
| Prop. 5.1 | VALID | VALID | AF blind review |
| Cor. 5.2 as printed | GAP (repairable) | GAP (repairable) | AF and AG blind reviews |
| Cor. 5.2 with repairs R1 + R2 | VALID given (H) = Prop. 5.3 | VALID given (H) | AG second blind review (R1, R2 CLOSED) |
| Prop. 5.3 (H) | VALID | VALID (join route; Shioda only via secondary sources) | AF blind review |
| Prop. 6.1 as printed | GAP (repairable: "by Q-simplicity") | VALID given dim 35 | AF, AG |
| Prop. 6.1 with R3 | VALID | n/a | AG (R3 CLOSED) |
| dim Lie(Mon⁰) = 35 for all twelve N = 8 families | — | COMPUTED | `ag2-silaev-dim35.py`. Conditional on L0, the identification of the Fox/Magnus model with the geometric monodromy (UNVERIFIED citation); Menet–Nguyen Thm 5.1 states the conclusion directly |

**Status:** positively reviewed, **not VERIFIED**: Prop. 5.3 has one review, L0 is not cited from a fetched source, and the T1 invariant counts are not committed.

## B. Severn G32 (hexagon:2610.00246v3): Weil classes on every polarized Q(√−3) Weil sixfold of discriminant −2

| Item | Verdict | Evidence |
|---|---|---|
| §§2–3 set-up (Lemma 2.2, Prop. 3.1, Def. 3.2, Lemmas 3.3, 3.4, 3.6) | VALID; Lemma 3.6 COMPUTED | AG S4S7 review; `ag2-severn-chars.g` |
| Lemma 4.2 | GAP (Schoen's Sublemma 2.9 covers only prime m) → **VALID with repair R-4.2** | AG; AH repairs review |
| Lemma 4.3 | VALID (twice) | AG; AH second review |
| §4.2, Lemma 4.4, X*(T) = Z^44 ⊕ (Z/2)^4 | VALID; COMPUTED | AG; `ag2-severn-chars.g` |
| Prop. 4.5 (51-supplier identity) | COMPUTED (all rows recomputed from the group) | `ag2-severn-{table,rows,match}` |
| Prop. 4.6 | VALID (twice); write-up fix F-4.6 (Milne Remark 1.6) | AG; AH |
| Lemma 5.1 | GAP ×2 → **VALID with repair R-5.1(a), (b)** | AG S5 review; AH repairs review |
| Lemmas 5.2, 5.3 | VALID | AG S5 review |
| Prop. 5.9(2), Cor. 5.11 (rank 9) | logic VALID; COMPUTED | AG; `af2-severn-g32.py` |
| §6: Prop. 6.1, Lemma 6.2, Prop. 6.3 (class −2) | VALID; Lemma 6.2 proof typo (F-6.2); class [−2] COMPUTED | AH second review; `af2-severn-g32.py` |
| §7 (spreading; no variational HC) | VALID | AG S4S7 review |
| **Theorem A** | **VERIFIED at working level**; unrefereed | 307, 308, 309 |

## C. Severn G34 (hexagon:2610.00387v2): Theorem A (every split Q(√−3) Weil eightfold) and Theorem B (every Q(√−3) Weil sixfold)

| Part | Verdict | Evidence |
|---|---|---|
| §§2–3 (Weil type, moduli, Hurwitz spaces, Prop. 3.1, Prym–Tyurin factor, Lemmas 3.3, 3.5) | VALID with 4 minor repairable gaps (convention in Prop. 3.1's second formula; Lemma 3.5 needs only local families; independence of v needs m_σ even, and m_σ = 8; moduli miscitation) | AJ blind review (0.85) |
| §4.1, Lemma 4.3 | GAP (scope: no ramified G34 supplier is covered by Schoen's printed proof) → **VALID with repair R-G34-4.3** | AI blind review; AJ repairs review (0.88) |
| Lemma 4.4 (replacement for Schoen's Lemma 2.8) | VALID | AI |
| §4.2, Prop. 4.6, Cor. 4.7 | VALID (Milne Remark 1.6 for C coefficients) | AI |
| Thm 5.1 (real classes ⇒ (L), Brauer) | VALID; tested on small groups | AI |
| 84-supplier identity (Remark 9.2) | COMPUTED (all rows; X*(T) = Z^60); wording discrepancies only | `ai1-g34-84suppliers.py` |
| §6 (spreading) | VALID; no variational HC | AH |
| §7 (Hermitian form as a parabolic cup product) | VALID; Lemma 7.2 proof compressed (inessential) | AH |
| §8 (dominance at a maximal degeneration; Schmid's nilpotent orbit theorem) | VALID (twice: AH 0.70, AJ 0.88); minor GAP in the common-sign argument, forced anyway by Schmid + (H3) | AH; AJ second review |
| §9 / App. A ((H1)–(H4); 17 ≥ 16; split Gram matrix) | COMPUTED (twice independently) | `ah1-g34-check.py`; AJ reviewer scratch |
| O1 (stabilizer moves I; irreducibility) | resolved, COMPUTED; independently confirmed by the AJ §8 reviewer | `ai0-g34-o1.py` |
| §10 (Theorem B from A via A × E × Ē) | VALID → GAP in a Poincaré-duality line → **VALID with repair R-G34-10** | AI (0.93); AJ repairs review |
| §§11–12 (Theorem C, type III) | NOT AUDITED | — |
| **Theorems A and B** | **VERIFIED at working level** (310); minor presentation repairs outstanding; unrefereed | 308, 309, 310 |

## D. Our own results (not audits)

| Result | Status | Where |
|---|---|---|
| Phase Y: joint symplectic monodromy for bigonal Prym constructions, and the Hodge conjecture for mixed products in an explicit tower (Theorem C there) | internally reviewed by five blind units; unrefereed | paper, Part I |
| Splitness boundary: Weil sixfolds over Q(√−7), Q(√−2) from G-covers of P¹ with Schur index 1 and faithful quotient of order ≤ 168 are split | PROVED, internally checked. Lemmas 1, 2, A, B and Cor. C were blind-reviewed once; Lemma E and Cor. C\* only internally checked. Exhaustive exact computation | paper, Part II |
| Schoen (1988) Lemma 2.8: proof complete only for prime m; repair for all m | blind-reviewed twice | paper, §III.1; `02-repairs-and-findings.md` §1 |
| Written repairs R-4.2, R-5.1 (G32), R-G34-4.3, R-G34-10 (G34), R1–R3 (Silaev) | each blind-reviewed VALID or CLOSED | `02-repairs-and-findings.md` |
| O1 braid and irreducibility certificate | COMPUTED; independently reproduced | paper, §III.4 |

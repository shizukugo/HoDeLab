# HoDeLab handoff v3 (Phase BA, 2026-12-23)

**This package does not contain a proof of the Hodge conjecture.** It contains four working-level notes about specific families of abelian varieties and of hypothetical covers. Each note is conditional on stated inputs, several of which are **unrefereed AI-generated preprints**:
- rStation papers 3, 40 v4, 56, 66, 67, 75, 115, 279;
- the OpenAI "Gale" preprint;
- Severn's Zenodo record 24172736.

"Reviewed" below means an independent blind review by AI agents inside this project, not journal refereeing. "Verified (working level)" means such a review rated the item VALID **and** its computational inputs were reproduced by an independent exact implementation.

Compared with handoff v2, this release adds the Q(√−2) note. The three earlier notes are unchanged.

## Our original results vs audited claims

| | ours (original) | audited, not ours |
|---|---|---|
| Proposition AM (at2) | the no-go theorem; its descent criterion (Theorem A, tests B1 in corrected scope and B2); one-component proofs; exact computations reproduced by three implementations | rStation 115 (descent framework, Thm 3 classification); rStation 75 (source definitions) |
| Q(i) Weil classes (at1) | the volume-free simplification (explicit Hurwitz component T5 with period-map rank 15, AK-2); the written determinant → Weil-space step; the repair of rStation 66 (2.3) | statement and transfer route: rStation 66 Thm B, rStation 67 Thm B; upstream: OpenAI Gale Lemmas 3.1–3.4, rStation 40 v4 §8.2 |
| Q(i) all powers (at3) | written repairs R1, R2, R6 and the type-III step | statement: rStation 67 Thm A / Prop 6.1; rStation 56 §§7–9; rStation 3 Prop 5 Step 1 |
| Q(√−2) descent classes (q2 note v2) | component counts and certificates for all 21 configurations of the classes (d) G₃₁·μ₈, (e) W(E₈)·μ₈, (f) M·μ₄ (Theorem 3.2, Lemma 3.3, Theorems 4.7 and 4.10); the pair-graph reduction for W(E₈)·μ₈ and its (e)(II) extension; Propositions AX / AY / AZ-2 (no descended source of maximal period dimension); Theorem 5.6 ("Theorem 6": discriminant restriction S(δ_K) ⊂ {2} ∪ {q ≡ 5 mod 8, q ∣ \|G\|}) with the integral inert-prime screen (Propositions 5.3, 5.5) | the list of configurations: rStation 115 Thm 3 and Table 1 (CLAIMED); source framework: rStation 75 v2 (CLAIMED); Severn's unproved screen (replaced by Theorem 5.6 for these data). Published inputs used as black boxes: Douvropoulos–Lewis (EJC 2024), Lewis–Reiner (2016), Baumeister–Gobet–Roberts–Wegener (2017), Wegener–Yahiatene (2023) |

## Status of the four notes (`notes/`)

### `at1-qi-weil-volumefree-note-v2.md` — Weil classes on every Q(i)-Weil sixfold are algebraic
- **Status:** working-level VERIFIED, CONDITIONAL on the unrefereed inputs above; each input was blind-reviewed for the parts used.
- **Last confirmation:** AT-1, §4 Step 2 VALID 0.90. The whole of note v1 was rated VALID with repairable gaps, 0.70 (AS-3); all gaps are fixed in v2. Unchanged since handoff v2.
- Phase AX (AX-3) reviewed the analogous chain over Q(√−3) as a conditional deduction (0.75); that chain is not part of this note.

### `at2-proposition-am-standalone-v2.md` — Proposition AM
- **Content:** no maximal descended source for three N′ = 12 families over Q(√−5) and Q(√−15); an N′ = 11 variant.
- **Status:** working level, CONDITIONAL on rStation 115 Thm 3 / rStation 75 and on repairs that were not re-reviewed.
- **8-dimensional divisor case:** OPEN. Phases AU–AW attacked it and closed the arc as OPEN; AU-1 rated the AN-5 boundary note GAP, 0.8.
- **Last confirmation:** AS-2 rated v1 VALID, 0.83. The editorial fixes are applied in v2, which was not re-reviewed. Unchanged since handoff v2.

### `at3-qi-allpowers-note.md` — HC on all powers of Q(i)-Weil sixfolds
- **Status:** working level, CONDITIONAL; **NOT fully confirmed**.
  - AT-2 rated R1 VALID and R2 VALID, but the §3.1 type-III repair **GAP (repairable)**.
  - The repaired text was rewritten after AT-2 and not re-reviewed.
  - One step is cited only at UNVERIFIED item level; the simple part has not been re-audited since Phase AO.
- **Last confirmation:** AT-2, overall 0.80. Unchanged since handoff v2.

### `az3-q2-descent-standalone-v2.md` — the Q(√−2) descent classes of rStation 115 (new in v3)
- **Status:** working level, CONDITIONAL on:
  - rStation 115 Thm 3 and the Shapiro factorization of the period map, rStation 75 Lemma 2.3 (both CLAIMED);
  - Theorem A v2 (internal; repairs R2–R7 not re-reviewed);
  - for Theorem 5.6 also (H2).
- **Review of the note:** version 1 received a whole-document blind review (BA-2): GAP (repairable), 0.80, no FALSE statement, 54 fixes. Version 2 applies all of them but was not re-reviewed.
- **Verified at working level:**
  - Proposition AX (d), (f) (AY-1, 0.87–0.92);
  - Theorem 6 with Propositions 3 and 5 (AY-2, 0.85–0.9; Lemma 5.2 step 3 checked on paper only);
  - (e)(I) and (e)(III) (AZ-1, 0.92);
  - (e)(II) (AZ-2, with the BA-1 blind review and independent reimplementation): Theorem 4.10 VALID, 0.90 for each configuration; Proposition AZ-2 VALID as CONDITIONAL, 0.85, after two added conditions.
- **Open:**
  - the 8-dimensional divisor cases (d)(I) and (e)(I);
  - the class [5];
  - exact counts for six (d) configurations;
  - a confirming blind read of version 2 as a whole.

## Contents
- `notes/` — the four notes.
- `REVIEWS_INDEX.md` — all blind reviews from Phase AM to Phase BA, with verdicts and confidences.
- `EXPERIMENTS_MANIFEST.md` — SHA-256 of every committed exact-arithmetic script and output of Phases AK–BA, with a floating-point audit.
- `BIBLIOGRAPHY.bib` — citations of the four notes.

## Citation checks
- **Phase AT:**
  - Schmid (4.12) verified (the several-variable nilpotent orbit theorem; (4.9) is the one-variable version).
  - Markman Lemma 3.1.3, Thm 1.5.1 and Cor 1.6.1 verified in the arXiv PDF.
  - Scharlau (Landherr) verified at chapter level only (Ch. 10).
  - Birkenhake–Lange cited without item number.
- **Phases AY–BA:** the statements quoted from Douvropoulos–Lewis, Lewis–Reiner (v2), Baumeister–Gobet–Roberts–Wegener (arXiv v1) and Wegener–Yahiatene (arXiv v1) were checked against the fetched PDFs by the blind referees AZ-1 and BA-2 (hashes in `BIBLIOGRAPHY.bib`). Carter (1972), Dyer (1990) and Wegener's thesis (2017) were not fetched; they are used only through the published restatements.

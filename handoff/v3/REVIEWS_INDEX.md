# Blind review index, Phases AM–BA (no review files exist for AK, AL, AV, AW)

**What these reviews are.** They are independent blind referee reports produced inside this project by AI agents. They are **not** journal refereeing. Each reviewer worked from a packet of the material under review and did not see the author's conclusions beyond that material; from Phase AN on, most reviewers also wrote an independent exact reimplementation.

**How to read the table.**
- Paths are relative to the repository root.
- Verdicts and confidences are quoted from each report's own summary.
- "As CONDITIONAL" means the reviewer rated the deduction valid relative to the inputs the report lists.

Phases AM–AT are as listed in `handoff/v2/REVIEWS_INDEX.md` and are repeated here unchanged; AU–BA are new.

| phase | review file | target | verdict | conf. |
|---|---|---|---|---|
| AM | research/reviews/am1-descent-obstruction-blind.md | descent criterion Theorem A (v1) | VALID with repairable gaps | 0.88 |
| AN | research/reviews/an1-criterion-v2-blind.md | criterion v2 (N = 12, 11) | VALID after repairable presentation gaps | 0.85 |
| AN | research/reviews/an1-am2-components-blind.md | Q(√−15) one-component proofs | accepted, wording gaps | 0.87–0.90 |
| AN | research/reviews/an1-am3-components-blind.md | Q(√−5) one-component proof | accepted | 0.93 |
| AN | research/reviews/an1-reimplementation.md | independent reimplementation of finite inputs | reproduced (see file) | — |
| AN | research/reviews/an2-components-blind.md | component proofs (third review) | VALID (logic 0.88; counts 0.93–0.95) | 0.88–0.95 |
| AO | research/reviews/ao1-rstation66-thmB-blind.md | rStation 66 Thm B | VALID; M = 2 VALID | 0.85 / 0.88 |
| AO | research/reviews/ao2-rstation67-thmB-blind.md | rStation 67 Thm B; Thm A application; Prop 6.1 | VALID / GAP repairable / GAP citation | 0.85 / 0.7 / 0.65 |
| AO | research/reviews/ao3-ak2-rank15-blind.md | AK-2 rank 15 on T5 | VALID | 0.85 |
| AP | research/reviews/ap1-qi-weil-volumefree-blind.md | volume-free Q(i) proof | VALID conditional, gap F1 | 0.75 |
| AP | research/reviews/ap2-upstream-gale-r40-blind.md | OpenAI Gale Lemmas 3.1–3.4; rStation 40 v4 §§2, 8.2 | VALID (§2 balance claim GAP, unused) | 0.8 |
| AP | research/reviews/ap3-allpowers-audit-blind.md | all-powers chain (nonsimple) | VALID modulo R1–R6 | 0.75 |
| AQ | research/reviews/aq1-f1-errata-blind.md | F1–F3 errata | F1 VALID; overall GAP (packet scope) | 0.75 |
| AQ | research/reviews/aq2-allpowers-r1-r6-blind.md | R1–R6 | R3, R4, R5 CLOSED; R1, R2, R6 repairable | 0.75 |
| AR | research/reviews/ar1-qi-volumefree-final-blind.md | §§3.1–3.2, 4 + errata 1–7 | VALID | 0.8 |
| AS | research/reviews/as1-allpowers-closure-blind.md | R1, R2, R6; rStation 56 §§9.1, 9.4, 9.5 | R1, R6, §9.4, §9.5 VALID; R2, §9.1 GAP repairable | 0.75 |
| AS | research/reviews/as2-prop-am-note-blind.md | Proposition AM note v1 | VALID (editorial fixes) | 0.83 |
| AS | research/reviews/as3-qi-note-blind.md | Q(i) note v1 | VALID with repairable gaps | 0.70 |
| AT | research/reviews/at1-qi-step2-blind.md | Q(i) note v2, §4 Step 2 | VALID | 0.90 |
| AT | research/reviews/at2-allpowers-errata-blind.md | all-powers note: R1, R2, §3.1 type III | R1 VALID 0.85; R2 VALID 0.85 (cond. rStation 3 Step 1); §3.1 GAP repairable 0.80 | 0.80 |
| AU | research/reviews/au1-an-divisor-note-blind.md | AN-5 boundary / limiting-MHS note (divisor case, G₂₇, Q(√−15)) | GAP: the negative conclusion "the induction does not close" is sound; one structural hidden assumption | 0.8 |
| AX | research/reviews/ax3-rstation66-m6-e3-blind.md | rStation 66 Thm B at M = 6 for the E3 datum; the at1 chain over Q(√−3) | C1 VALID (wording GAP repairable) 0.85; C2 (E3 datum, period rank 15) VALID 0.95; C3 VALID as a conditional deduction 0.75 | 0.75–0.95 |
| AY | research/reviews/ay1-ax1-components-blind.md | AX-1: (d) G₃₁·μ₈ and (f) M·μ₄ components, certificates, Proposition AX (independent reimplementation) | Theorem F VALID 0.92; (d) covering argument VALID 0.90; Proposition AX (1)/(2)/(3) VALID as CONDITIONAL 0.88/0.87/0.87; AX-1's bounds and 279 tuples GAP (repairable, inessential) | 0.87–0.92 |
| AY | research/reviews/ay2-ax2-discriminants-blind.md | AX-2: Theorem 6 (discriminant restriction) and the integral inert-prime screen (independent reimplementation) | Theorem 6 VALID 0.85; Prop. 3 VALID 0.9; Prop. 5 VALID 0.87; Lemma 2 VALID 0.85; Prop. 1 VALID 0.95/0.92; Theorem 4 VALID 0.9; three repairable gaps (errata) | 0.85–0.95 |
| AZ | research/reviews/az1-e-we8mu8-blind.md | AY-3: (e)(I), (e)(III) components of W(E₈)·μ₈, certificates, Proposition AY (independent reimplementation) | Lemma 3.2 VALID 0.95; Lemma 3.4 VALID 0.94; Theorem 3.5 VALID 0.92 per configuration; certificates (own tuples) VALID 0.96; Prop. AY 1–2 VALID as CONDITIONAL 0.88; "within two rounds" FALSE as described, immaterial | 0.88–0.96 |
| BA | research/reviews/ba1-e2-components-blind.md | AZ-2: the two (e)(II) components of W(E₈)·μ₈, certificates, Proposition AZ-2 (independent reimplementation) | Theorem 2.9 VALID (conditional) for each configuration, 0.90; Lemmas 2.3–2.7 and the six rules of §2.6 VALID, 0.90–0.95; certificates on its own tuples VALID, 0.92; Proposition AZ-2 GAP (repairable; conditions F4, F5 missing), VALID as CONDITIONAL with them, 0.85; no FALSE item | 0.85–0.95 |
| BA | research/reviews/ba2-q2-note-blind.md | standalone Q(√−2) note, version 1 (whole document) | GAP (repairable): no FALSE statement; 54 fixes (1 mathematical, 30 clarity, 23 cosmetic), applied in version 2 (not re-reviewed) | 0.80 |

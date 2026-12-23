# Phase BA synthesis · the Q(√−2) descent arc of rStation 115: final status at working level, and handoff/v3

**HEURISTIC — orchestrator synthesis, 2026-12-23. Not a proof file, and not a proof of the Hodge conjecture.** Sources: run record [ba-run.md](../state/ba-run.md); reviews [ba1-e2-components-blind.md](../reviews/ba1-e2-components-blind.md) (BA-1) and [ba2-q2-note-blind.md](../reviews/ba2-q2-note-blind.md) (BA-2); clean note [az3-q2-descent-standalone-v2.md](az3-q2-descent-standalone-v2.md); release `handoff/v3/` and `handoff/v3.zip`. Every number below is copied from those files or from the committed outputs they cite.

## 1. BA-1: blind review of AZ-2 (the two (e)(II) configurations), with an independent reimplementation

| claim | label after BA | evidence |
|---|---|---|
| Lemma 2.3 (block structure: LR16 pairs for ℓ ≤ 6; for ℓ = 8, orbit = Red_{T′}(y) by BGRW17 Cor. 1.3; first-entry claim) | VALID, conditional on the cited results, 0.92 | BA-1 §4.3 |
| Lemma 2.4 (the c-fibre problem depends only on the W-class of x′ = (L₁L₂)⁻¹: 54 classes for the 34 064 transitive pair classes) | VALID 0.93 | BA-1 §4.2; `ba1-az2-reimpl.out` lines 22–24, 169, 172 |
| Lemma 2.5 (search for the stuck reflection subgroups W′) | VALID 0.90; F3: the closure-in-S filter is not stated | BA-1 §4.3; `.out` line 149 (agreement with a naive search on all 13 stuck vertices) |
| Lemmas 2.6, 2.7 (pair graph; the 1718 / 3108 stuck triples all escape) | VALID 0.95 each | `.out` lines 165–166, 169–174 |
| the six rules of AZ-2 §2.6 for the 5184 (+13) non-active pair classes | pair 0.93, hyp 0.95, gen 0.93, gen6 0.92, cmove 0.93, D 0.90, all VALID; D never needed | BA-1 §4.5; `.out` lines 176–200 |
| **Theorem 2.9: Ni(𝒞) is one B₁₁-orbit, for (e)(II)+3780 and for (e)(II)+2240** | **VALID, conditional, 0.90 each → working-level VERIFIED, CONDITIONAL** (blind review + two independent exact implementations, AZ-2 and BA-1) | BA-1 §4.6, §5; `.out` lines 203–204, 258–259 |
| Theorem A certificates in each (e)(II) component | VALID 0.92 on 4 tuples of the referee's own construction (B2 on all four, B1 on three); AZ-2's 6 tuples were withheld and are not checked by BA-1 | `.out` lines 206–255 |
| **Proposition AZ-2** (no (H3) descended source for (e)(II)) | **GAP (repairable) as stated**: two conditions are missing, F4 (period map factors through the 8-dimensional Hurwitz space; rStation 75 Lemma 2.3, CLAIMED) and F5 (Galois twists of U). With them it is **VALID as a CONDITIONAL statement, 0.85**. Both are added in note v2 (§3.5 (C1), §1.6) | BA-1 §4.8 |
| F1 (reflections of G″), F2 (Inn lemma) | deferred to earlier work in the packet; true; re-proved by BA-1, and proved in note v2 (§1.3, Lemma 3.1) | BA-1 §4.1, A1, A3 |
| AZ-2's UNVERIFIED remark on the stuck W′ | holds for 3780 (D₆+2A₁, D₄+4A₁, 2A₃+2A₁, made of reflections commuting with c); fails for 2240 (E₆+A₂, A₅+A₂+A₁); in both cases c commutes with x′ | `.out` lines 150–162 |

No item is FALSE.

**Orchestrator verification.**
- `ba1-az2-reimpl.py` was rerun with PYTHONHASHSEED=24680: exit 0, 615.7 s wall, byte-identical to the committed `.out`, last line `ALL ASSERTIONS PASSED`.
- Float audit (AST flags read by hand): every `/` acts on Fractions; `np.linalg.matrix_power` is applied to an int64 matrix; timing goes to stderr only.

## 2. BA-2: whole-document blind review of the standalone Q(√−2) note (version 1)

**Verdict: GAP (repairable), 0.80.** No FALSE statement was found. The three AY-2 discriminant errata and the AY-3 round-count correction are folded in correctly, apart from a leftover remark that [WY23] was "not fetched". What the referee checked:
- **Re-derived by hand or recomputed exactly:** Proposition 1, Theorem 4, Propositions 3 and 5, Theorem 6, Proposition 5′, and the minimal degrees.
- **Recomputed exactly:** the (d)/(f) group and class data, PF₅ = ∅ for (f) and base PF₆ = ∅ for (d), all rank sums and Chevalley–Weil balances, and all 18 B1 statuses.
- **Checked against the fetched papers:** the statements quoted from DL24, LR16, BGRW17 v1 and WY23 v1.

The 54 fixes are 1 mathematical (the wording of Proposition 3 step 5), 30 clarity and 23 cosmetic. The clarity fixes include:
- labels stronger than the in-note evidence;
- Theorem 6 stated in the abstract without its conditions;
- three dependencies missing from §7;
- missing references (rStation 279, Carter, Dyer, Wegener's thesis);
- numbering and symbol clashes;
- internal jargon.

**Action.** A clean **version 2**, `research/notes/az3-q2-descent-standalone-v2.md` (1154 lines, sha256 `27d4b31b…5ebb9`), applies all 54 fixes and the BA-1 outcome:
- numbering by section, with a concordance (Appendix A) and a change list (Appendix B);
- new labels PROVED-ELSEWHERE and INTERNAL;
- F4 added to (C1), and F5 as a remark in §1.6.

Version 1 is unchanged apart from an appended pointer note. **Version 2 has not been re-reviewed as a whole.** Its mathematics differs from version 1 only by the rewording of Proposition 5.3 step 5 and by short added arguments (Appendix B).

## 3. Final status of the Q(√−2) arc

Over K = Q(√−2), rStation 115 Theorem 3 lists 21 configurations: (d) G₃₁·μ₈ (9), (e) W(E₈)·μ₈ (11), (f) M·μ₄ (1). The status at working level is:
- **Components and certificates.**
  - (f): one component.
  - (d): a certified covering set of 24 tuples meets every component, and three configurations have exactly one component (single referee).
  - (e)(I), (e)(III) ×8, (e)(II) ×2: one component each.
  - Every component of every configuration carries a Theorem A certificate. All of this is verified (working level), from blind reviews AY-1, AZ-1, BA-1 with independent exact reimplementations.
- **Consequence (Propositions AX, AY, AZ-2).** The statement is CONDITIONAL on:
  - (C1) the CLAIMED rStation 115 Theorem 3 and rStation 75 v2 framework, including the Shapiro factorization of the period map (F4);
  - (C2) the internal Theorem A v2 / Corollary C, whose repairs R2–R7 were not re-reviewed;
  - the cited DL24 / LR16 / BGRW17 results, which are computer-assisted for E₈, with uniform proofs in WY23;
  - GAP and python-flint.

  Under these conditions, **no descended source of maximal period dimension N′ − 3 exists for any of the 21 Q(√−2) configurations**. For N′ = 11 this is the (H3) level; for (d)(I) and (e)(I) (N′ = 12) only 9-dimensional sources are excluded.
- **Discriminant (Theorem 6, verified (working level)).** On every component and in every source dimension, S(δ_K) ⊂ {2} ∪ {q ≡ 5 mod 8 : q ∣ |G|}. This needs genus-0 data, (H2) and the CLAIMED Table-1 identification; the topology inputs were not fetched.
- **Open:**
  - the 8-dimensional divisor cases (d)(I), (e)(I);
  - the q = 5 / class [5] question;
  - exact counts for six (d) configurations;
  - a second referee for the (d) component arguments ((C3) of §3.5 of note v2);
  - a blind read of note v2;
  - everything that rests on the CLAIMED inputs.

This closes the Q(√−2) descent list of rStation 115 **at the level of Theorem A, at working level**. It says nothing about Weil classes or their algebraicity, and nothing about whether any configuration is realized.

## 4. handoff/v3 and handoff/v3.zip

**Contents of `handoff/v3/`** (sha256):

| file | sha256 | bytes |
|---|---|---|
| README.md | `d7dc8fcd5cffb3a5faba285867ada6340ad7b294936d98840cdbed4a876ffe34` | 6486 |
| REVIEWS_INDEX.md | `f1c6599518aff74da0c69c3a101ae6a1f4f995791298fb4b007d3ee88e1bbadb` | 5702 |
| EXPERIMENTS_MANIFEST.md | `7392883ad874de7487f7364675c1fd7ac728dc930b4be7ec0ba8e1b17a777779` | 11076 |
| BIBLIOGRAPHY.bib | `95607f34c51e60d51f1fdd71157e08349a530cf8ceb67f8573350f037ded2f14` | 12605 |
| notes/at1-qi-weil-volumefree-note-v2.md | `11136400d880aa7b97049b0d7456419ef79401f1a34aa9af55661d56d92db78e` | 33250 |
| notes/at2-proposition-am-standalone-v2.md | `6532d7e40b697a3a48141f1f662f963685c8faf45f7d422f58f97f14f5275cb5` | 31469 |
| notes/at3-qi-allpowers-note.md | `df3fad24210f917b8fbb2f1287278b3939dad7ab9a32549187822f951cab375e` | 12045 |
| notes/az3-q2-descent-standalone-v2.md | `27d4b31b3ab0e4a8aa695bcf03cb2526888fdf2f2e1b923b471648e7e015ebb9` | 109785 |

The three at notes are identical to the repository and `handoff/v2` copies.

**Archive.** `handoff/v3.zip` was built from the repository root with `zip -r -X handoff/v3.zip handoff/v3`, so the `handoff/v3/` directory structure is preserved.
- 10 entries: 8 files and 2 directories, 222 418 bytes uncompressed.
- Size **87 948 bytes**, sha256 **`bb49f5d043508063b56e219c2dc74827ebcd9b8ba37d27755357412610cd34fb`**.
- `unzip -t handoff/v3.zip`: "No errors detected in compressed data".

**Checks on the parts.**
- `BIBLIOGRAPHY.bib` (32 entries) was checked with a brace-matching parser: braces balanced, no duplicate keys, every key the four notes cite present.
- `EXPERIMENTS_MANIFEST.md` lists the 56 AK–BA files, with sha256 and an AST floating-point audit from `research/experiments/ba3-handoff-manifest.py` (`.out` sha256 `cf989c66…8f79`). Two runs gave byte-identical output.
- The audit found no floating point in the mathematics. The only float-valued constructs are timings, which go to stderr, and two seeded coin flips that choose a braid direction (ak2, ay2).

## 5. New versus already known

**Already known (published; CITED, fetched).**
- Douvropoulos–Lewis, Electron. J. Combin. 31(1) (2024) #P1.27 (Lemma 2, Lemma 4, Prop. 6, Prop. 7, Prop. 8, Cor. 9).
- Lewis–Reiner, arXiv:1603.05969 (Cor. 1.4).
- Baumeister–Gobet–Roberts–Wegener, arXiv:1512.04764 (Thm 1.1, Thm 1.2, Cor. 1.3).
- Wegener–Yahiatene, arXiv:2110.14581 (Thm 1.1, Thm 1.4).
- Carter 1972, Dyer 1990 and Wegener's 2017 thesis, through these papers (not fetched).
- The Hasse norm theorem and Brauer reduction, from the lecture notes in `handoff/v3/BIBLIOGRAPHY.bib`.

**Claimed elsewhere (unrefereed; CLAIMED).**
- The list of 21 configurations: rStation 115 v1 Thm 3, Table 1 (https://rstation.ai/problems/hodge_conjecture/papers/115).
- The source framework: rStation 75 v2.
- An unproved inert-prime screen: Severn, Zenodo 24172736.
- A 2-parameter Q(√−2) family with δ = [5]: rStation 279 v1.

**New (ours; none of it is refereed).** None of the following was found in the sources we read, but no systematic literature search was made:
- the component counts and certificates;
- the pair-graph reduction for W(E₈)·μ₈ and its per-x′-class extension to (e)(II);
- Theorem 6 with the integral inert-prime screen.

**Added in Phase BA:**
- the independent verification of the (e)(II) count;
- the two conditions that repair Proposition AZ-2;
- the clean note v2 and the release `handoff/v3`;
- the observation that the stuck subgroups for 3780, but not for 2240, consist of reflections commuting with c.

## 6. Unverified / pending

1. Note v2 has not been re-reviewed as a whole. It was checked only against the BA-1 / BA-2 fix lists, by the orchestrator.
2. AZ-2's own certified tuples 201–203, 301–303 and its agreement R2 with AY-3 were withheld from BA-1. The components are certified by BA-1's own tuples.
3. The three exactly-one (d) results and the AY-1 covering set rest on one referee; (C3) of note v2 §3.5 is outstanding.
4. Theorem A v2 / Corollary C: repairs R2–R7 were not re-reviewed (INTERNAL).
5. The cited computer-assisted literature (LR16 Cor. 1.4; the E₆–E₈ step of BGRW17 Thm 1.1) is used as a black box; uniform proofs exist in WY23. Dyer 1990, Carter 1972 and Wegener 2017 were not fetched.
6. Everything rests on the CLAIMED rStation 115 Theorem 3 and rStation 75 v2, including F4.
7. The q = 5 question, the 8-dimensional divisor cases and the six (d) counts are OPEN.

## 7. Contribution to the Hodge conjecture (one sentence)

This phase proves no new case of the Hodge conjecture. It independently verifies, at working level, that both (e)(II) configurations have a single certified Hurwitz component. So, conditionally on the CLAIMED rStation 115 classification and the project's Theorem A, no descended source of maximal period dimension exists for any of the 21 Q(√−2) configurations. It also packages this with the three earlier notes as `handoff/v3`.

## 8. Specialist questions

1. For W(E₈)·μ₈ with non-reflection special points, all eleven Q(√−2) configurations turned out to have a single Hurwitz orbit. Is there a general statement, of the type of Douvropoulos–Lewis Conjecture 1, that the class multiset determines the orbit?
2. Why do the stuck reflection subgroups of (e)(II)+3780 centralize c, while those of (e)(II)+2240 (E₆+A₂, A₅+A₂+A₁) do not? Is there a uniform lemma that removes the GAP conjugators from the stuck-triple step?
3. Can an 8-dimensional divisor in the 9-dimensional Hurwitz space of (d)(I) or (e)(I) carry the descent twist? Theorem A does not apply to divisors, because their π₁-image need not have finite index.
4. Does any genus-0 cover B′ → B with a ramification index divisible by 5 (degree 6 for N′ = 11, degree 5 for N′ = 12) carry (d) or (e) data with the Mackey condition of AY-3 §7? This is the q = 5 / class [5] question.
5. Is there a lifting invariant, for instance through a Schur-type cover of S₆, that gives exact Hurwitz-component counts for the six open (d) configurations?

## 9. Recommendation for the next phase (Phase BB; not started)

The Q(√−2) arc is closed at the level of Theorem A. Its open items, the divisor cases and [5], are the same structural obstacles that closed the Q(√−5) / Q(√−15) divisor arc as OPEN in Phase AW. The recommendation is:
- **(a) Short closing task.** A confirming blind read of note v2 and a second referee for the (d) component arguments, which would discharge (C3). Both would be packet-only, with no new mathematics. Then cut `handoff/v3.1` only if fixes are needed.
- **(b) Main task: pivot.** Move away from the rStation 115 descent list to the Phase AW frontier map (`research/notes/aw-new-frontier-synthesis.md`). A concrete candidate is the q = 5 question as an explicit cover-existence problem (question 4 above), or a field with no treatment yet.
- Do not attempt the divisor cases again without a new idea for divisors (backlog).

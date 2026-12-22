# Phase AZ synthesis · the Q(√−2) descent arc of rStation 115: blind review of AY-3 for (e)(I) and (e)(III), the two (e)(II) configurations, and a standalone note

**HEURISTIC — orchestrator synthesis, 2026-12-22.** Run [az-run.md](../state/az-run.md); checkpoint [326](../checkpoints/326-phase-az.md). Worker files: [az1 review](../reviews/az1-e-we8mu8-blind.md) with `research/experiments/az1-ay3-reimpl.py`; [az2 note](az2-e2-components.md) with `research/experiments/az2-e2-components.py`; [az3 standalone note](az3-q2-descent-standalone.md). Reviewed object: [ay3 note](ay3-e-we8mu8-components.md), with its appended "Orchestrator erratum (Phase AZ)". Previous synthesis: [ay-q2-synthesis.md](ay-q2-synthesis.md). **Not a proof of the Hodge conjecture.** Nothing below is stronger than the file it summarizes.

## 1. AZ-1: blind review of AY-3 for (e)(I) and (e)(III), with an independent reimplementation

The referee worked only from the packet `/tmp/az-packets/` (README sha256 `c7ade772…11cc3`; the AY-3 note with 35 logged redactions, the rStation 115 Table 1 rows for (e)(I) and (e)(III), Theorem A / Corollary C / B1 (corrected scope) / B2, and verbatim DL24 and LR16 statements), without the AY-3 script or output. Its code uses its own data structures, anchors, class keys and canonical forms. The pair-class counts were checked a second time by a GAP Burnside sum that does not use the enumeration. All 138 quoted lines of the packet were found verbatim in the referee's own extraction of the fetched PDFs. The referee also fetched [BGRW17] and [WY23].

| item (review Part 3 / Part 5) | verdict | conf. |
|---|---|---|
| G″ structure; the reflections of G″ are the 120 reflections of W; class data, spectra, Chevalley–Weil balance against Table 1 | VALID | 0.98–0.99 |
| pqC classification (67 of 112 classes; 30 elliptic, 9 of them quasi-Coxeter; C₈ not pqC) | VALID | 0.97 |
| DL24 Theorem 18 alone does not settle (e)(I) | VALID | 0.92 |
| Lemma 3.1(a), (c); Lemma 3.1(b) (no proof in the note, supplied by the review) | VALID | 0.97–0.98 |
| **Lemma 3.2** (good-pair node lemma), CONDITIONAL on DL24 Lemma 4, Prop. 6, Prop. 8 | **VALID** | **0.95** |
| moves m, p, q (checked against braid words) | VALID | 0.99 |
| **Lemma 3.4** (escape criteria A, B, C) | **VALID** | **0.94** |
| hidden assumptions on how the braid group acts on the two special points (normal position, anchoring, ±1, order of the specials, choice of u₀, twins) | VALID, no gap found | 0.92 |
| **Theorem 3.5** for (e)(I) and for each of the eight (e)(III) configurations | **VALID** | **0.92 each** |
| §3.5 table, canonical numbers (pair classes, ℓ(x), pqC, transitivity, good, good–good edges, one good class, 0 uncertified) | VALID, all reproduced exactly | 0.98 |
| "certified within two rounds"; the A / B / C split | FALSE as literally described; immaterial, repairable | 0.90 |
| the author's certificates (tuples withheld) | UNVERIFIED; internally consistent | 0.80 |
| certificates on the referee's own tuples, one per component (B2 on 10 tuples, B1 on 6) | VALID | 0.96 |
| **Proposition AY parts 1–2** (scope: (e)(I) maximal sources only; (e)(III) at the (H3) level) | **VALID as CONDITIONAL statements** | **0.88** |

The FALSE item: AY-3 says every non-good pair class is certified "within two rounds" and describes synchronous rounds. Synchronous rounds need 4 (I), 3 (III-A), 3 (III-B) and 2 (III-C, III-D) rounds; a sequential ordered pass needs 2. The theorem needs only finitely many well-founded steps, so nothing changes. The correction is appended to the AY-3 note ("Orchestrator erratum (Phase AZ)") and folded into the standalone note.

Conditions (review Part 5):
- (C1) rStation 115 Theorem 3 (CLAIMED).
- (C2) Theorem A v2 and Corollary C.
- (C3) the cited results: DL24 Lemma 2, Lemma 4 (= LR16 Cor. 1.4), Prop. 6 (resting on [Weg17], not fetched, and [BGRW17]), Prop. 8 (= [BGRW17] Thm 1.1). LR16 and BGRW17 are partly computer-assisted for E₈; [WY23] gives uniform proofs, for Weyl groups, of the two statements used.
- (C4) two independent implementations agree on every canonical input. The code is independent; the mathematics is not, since both follow the same proof architecture.
- (C5) correctness of GAP 4.14.0 and python-flint 0.6.0.

**Status upgrade (AA rule: blind review plus an exact computation).** AY-3's Lemma 3.2, Lemma 3.4, Theorem 3.5 and Proposition AY parts 1–2, for (e)(I) and the eight (e)(III) configurations, are now **working-level VERIFIED, CONDITIONAL**. They are not refereed.

## 2. AZ-2: the two (e)(II) configurations

**Result** (`az2-e2-components.md` Theorem 2.9 and Proposition AZ-2; PROVED + COMPUTED + CITED; **unreviewed, single implementation**).
- **Components.** For (e)(II)+3780 = [L₁, L₂, (3780, 0; 0₆, ½₂), R⁸] and (e)(II)+2240 = [L₁, L₂, (2240, 0; 0₆, ⅓, ⅔), R⁸], Ni(𝒞) is a single B₁₁-orbit. No quotient by Inn or Aut is taken.
- **Certificates.** Each configuration has three tuples certified by B2:
  - 201, 202 and 301, 302 are AY-3's witnesses, reproduced with the same γ and τ;
  - 203 and 303 are new tuples from a non-transitive pair class;
  - B1 also holds on 202, 301 and 302.
- **Corollary C.** For each configuration there is no descended source with period dimension ≥ 8 (the (H3) level, which is maximal for N′ = 11).
- **Uncertified components:** none.

**Method** (AZ-2 §2). The orchestrator suggested a HEURISTIC line of attack, and the worker verified and used it. Its central claim:
- when ⟨w, u₀⟩ is transitive on the reflections, the fibre problem over a pair class depends only on the W-class of x′ = (L₁L₂)⁻¹;
- escapes at the pair level can be made independent of c.

Three additions turned out to be necessary:
1. **Criterion D, with a correctness lemma for a pruned search.** For a block of 8 reflections whose product is elliptic but not quasi-Coxeter, the blocks fall into classes according to the reflection subgroup W′ they generate. Each W′ gives one Hurwitz orbit ([BGRW17] Cor. 1.3), and every reflection of W′ can come first (DL24 Lemma 2 in W′).
2. **Stuck triples.** The D-stuck triples (1718 resp. 3108) escape by pair moves, using GAP conjugators that are asserted.
3. **Non-transitive pair classes.** The 5184 non-transitive pair classes, plus 13 for 2240, are handled one (pair class, c) at a time: about 1.96·10⁷ resp. 1.16·10⁷ cases, by six proved escape rules (pair, hyp, gen, gen6, cmove, D), in three rounds.

**Key numbers** (COMPUTED, `az2-e2-components.out`):

| item | (e)(II)+3780 | (e)(II)+2240 | lines |
|---|---|---|---|
| fibre problems | 54 W-classes of x′ (34 064 transitive pair classes) | same | l. 22 |
| AY-3's undecided triples over P₀ | 185: 184 decided by criterion D, 1 left stuck | 260: all decided by criterion D | l. 30, 32 |
| active pair classes; one giant orbit | 34 064; yes | 34 051; yes | l. 158–159 |
| D-stuck triples left unescaped | 0 of 1718 | 0 of 3108 | l. 164–169 |
| P7 rounds to put every pair class in OKP | 3 | 3 | l. 172–184 |
| certified tuples | 3 (B1 on 1) | 3 (B1 on 2) | l. 235–240 |

AY-3's Stage-2 numbers over its anchor pair (3569 good, 26 escaped, 185 undecided; and 1980, 0, 260) are reproduced exactly (P3).

**Labels and conditions.** Theorem 2.9 is PROVED from the COMPUTED parts P2–P7 and the CITED results:
- DL24 Lemma 2, Prop. 6, Prop. 8, and Carter's Lemma 3 (via DL24);
- LR16 Cor. 1.4;
- [BGRW17] Thm 1.1, Thm 1.2 and Cor. 1.3. Cor. 1.3 also uses a theorem of Dyer, which was not fetched. Thm 1.1 is proved case by case, partly by computer: the E₆–E₈ step and the types F₄, H₃, H₄ (the computer-checked parts are quoted from the same arXiv v1 PDF; both workers fetched it).

The arguments are unreviewed, and the computation is a single implementation that reuses AY-3 code with attribution. One remark in the note, that the stuck subgroups centralize c, is an UNVERIFIED development observation; the proof does not use it.

**Orchestrator's reading (not a review).** I read AZ-2 §2 in full and checked each step at the level of a first reading: Lemma 2.3 (block structure), Lemma 2.4 (equivariance), Lemma 2.5 (the search, hitting set and g-stability), Lemmas 2.6–2.7, the six rules of §2.6, and Theorem 2.9. I found no gap. This does not count as a blind review: the orchestrator proposed part of the method and is not independent of it.

## 3. The standalone note (AZ-3)

`research/notes/az3-q2-descent-standalone.md` (about 565 lines) presents Proposition AX, the (e) results and Theorem 6 in one place.
- **Contents:**
  - scope and attribution (the project's results; CLAIMED inputs rStation 115 v1, rStation 75 v2 and Severn's Zenodo record 24172736; published inputs DL24, LR16, BGRW17, WY23);
  - the setting, Theorem A and Corollary C;
  - Proposition AX, with the AY-1 covering set of 24 tuples and the three exactly-one (d) configurations (single referee);
  - class (e): §4.1–4.9, plus §4.10 for (e)(II);
  - Theorem 6 with Propositions 1, 3, 5, Lemma 2, Theorem 4 and Proposition 5′;
  - a status table, open problems, a list of discrepancies between sources, a reproduction manifest and references.
- **Errata folded in:** the three AY-2 errata (§5.8) and the AY-3 "two rounds" correction (§4.7, §8 item 6).
- **Orchestrator changes after AZ-1 and AZ-2:**
  - all status placeholders filled;
  - §4.10 rewritten for the AZ-2 result, labelled **unreviewed**;
  - both manifest rows completed;
  - a paragraph on AZ-1's own certificates added;
  - conditions updated, [BGRW17] and [WY23] cited.
- **Status:** drafted and orchestrator-checked, with every claim labelled at its source's strength. It has not been read by an independent referee, so it is not "publication-ready" in the AA sense until a confirming blind read is done.

## 4. The Q(√−2) descent list of rStation 115 Theorem 3 after Phase AZ

| class | configurations | components | Theorem A consequence | review status |
|---|---|---|---|---|
| (d) G₃₁·μ₈ | (I) | ≤ 5, all certified | no maximal (9-dim) source; **divisor case OPEN** | verified (AX-1 + AY-1) |
| (d) | (II) ×4, (III) ×4 | 3 of 8 exactly 1 (AY-1, single referee); others ≤ 2, 3, 3, 2, 6; all certified | no (H3) source | verified (AX-1 + AY-1) |
| (e) W(E₈)·μ₈ | (I) | exactly 1, certified | no maximal (9-dim) source; **divisor case OPEN** | **verified** (AY-3 + AZ-1) |
| (e) | (III) ×8 | exactly 1 each, certified | no (H3) source | **verified** (AY-3 + AZ-1) |
| (e) | (II) ×2 | exactly 1 each, certified | no (H3) source | **unreviewed** (AZ-2, single implementation) |
| (f) M·μ₄ | one | exactly 1, certified | no (H3) source | verified (AX-1 + AY-1) |

Discriminant (Theorem 6, verified at working level; genus-0 data, (H2) assumed): any descended source of type (d), (e) or (f) has δ_K split or S(δ_K) ⊂ {2} ∪ {q ≡ 5 mod 8 : q ∣ |G|}.

**Reading** (HEURISTIC). This is conditional on rStation 115 Thm 3 (CLAIMED), on Theorem A v2 and on the cited Coxeter-group results, and for (e)(II) on the unreviewed AZ-2 argument. Under these conditions every configuration of the Q(√−2) list has all of its Hurwitz components carrying a Theorem A certificate. A reflection-type descended source for a nonsplit Q(√−2) Weil sixfold could then only be:
- an 8-dimensional divisor in the (d)(I) or (e)(I) Hurwitz space (N′ = 12); or
- the result of an error in the CLAIMED classification or in an unreviewed argument.

Any such source would have discriminant split or supported at primes q ≡ 5 mod 8 dividing |G|.

## 5. New versus already known
- **Classification.** rStation 115 v1 (CLAIMED; https://rstation.ai/problems/hodge_conjecture/papers/115) lists the configurations but counts no components. The component counts and certificates for (d), (e) and (f) are new to our knowledge; this is absence of evidence, not a literature search result.
- **Published inputs.** The Coxeter-group inputs are published:
  - Douvropoulos–Lewis, Electron. J. Combin. 31(1) (2024) #P1.27 [DouvropoulosLewisPQC];
  - Lewis–Reiner, arXiv:1603.05969 [LewisReinerCircuits];
  - Baumeister–Gobet–Roberts–Wegener, arXiv:1512.04764 [BaumeisterGobetRobertsWegenerHurwitz];
  - Wegener–Yahiatene, arXiv:2110.14581 [WegenerYahiateneQuasiCoxeter].
- **Our methods.** The project's own are the pair-graph and escape reduction (AY-3), its fibre-per-class extension and the criterion-D search (AZ-2).
- **Discriminant.** Theorem 6 and the integral inert-prime screen (AX-2, verified in AY) replace, for genus-0 descended data of types (d), (e), (f), the unproved screen in Severn's Zenodo record 24172736 [SevernTransfer] by a proved statement.

## 6. Orchestrator verification
- **`az1-ay3-reimpl.py`** (sha256 `9b81769a…aa5c`): rerun with PYTHONHASHSEED=27183, concurrent with AZ-2. Exit 0, 581 s wall, byte-identical `.out` (`17509aa0…eae4`), `ALL ASSERTIONS PASSED`.
- **`az2-e2-components.py`** (sha256 `9a8f84a6…dfd5`): rerun with PYTHONHASHSEED=16181. Exit 0, 1742 s wall, byte-identical `.out` (`c8b6e13f…229c`), `ALL ASSERTIONS PASSED`.
- **Worker runs.** Each worker had run its script twice with different hash seeds and compared the outputs with `cmp`.
- **Floating point.** None in the mathematics of either script:
  - integers, Fractions, python-flint, GAP integers/cyclotomics;
  - numpy only for integer or boolean arrays;
  - `random.Random` with fixed seeds, used only to select candidates;
  - timings to stderr.
- **Isolation.**
  - AZ-1 states it read only the packet and touched the repository only to create its three outputs.
  - AZ-2 read the repository inputs listed in its §8 and not the packet or the az1/az3 files.
  - AZ-3 only read files and computed sha256.
  - No sub-agent used git or spawned agents, and the outputs are disjoint.

## 7. Unverified / pending
1. AZ-2's (e)(II) result: unreviewed; single implementation (reusing AY-3 code); [BGRW17] Cor. 1.3 rests on Dyer's theorem, which was not fetched.
2. The standalone note: not read by an independent referee.
3. AY-3's own certified tuples (withheld from AZ-1); every component is certified by AZ-1's own tuples instead.
4. The three exactly-one (d) results of AY-1: single referee.
5. The 8-dimensional divisor cases of (d)(I) and (e)(I).
6. Exact component counts for six (d) configurations.
7. The q = 5 / class [5] question (AY-3 §7).
8. Theorem 6: the Shapiro-with-forms step is checked on paper only; (H2) is assumed; standard topology was not fetched.
9. Everything depends on the CLAIMED rStation 115 Theorem 3 for its relevance; [Weg17] was not fetched.

## 8. What this run contributes to the Hodge conjecture (one sentence)
It proves no case of the Hodge conjecture. It verifies at working level, conditionally, the one-component certificates for (e)(I) and (e)(III), and it adds unreviewed one-component certificates for the two (e)(II) configurations. Conditionally on the CLAIMED rStation 115 classification and on that unreviewed argument, this leaves only the two 8-dimensional divisor cases of the Q(√−2) descent route open at the level of Theorem A.

## 9. Specialist questions
1. For W(E₈)·μ₈ Nielsen classes with non-reflection special points, is there a general statement that Hurwitz orbits on generating tuples are determined by the conjugacy classes, i.e. Conjecture 1 of DL24 extended beyond reflection factorizations (AZ-2 §9, item 5)?
2. Is there a structural reason for the criterion-D stuck triples, for instance that the stuck reflection subgroups centralize c (an UNVERIFIED observation of AZ-2)?
3. Can an 8-dimensional divisor of the (d)(I) or (e)(I) Hurwitz space carry H¹_par(U) ≅ H¹_par(U^σ)?
4. Is there a pair normal form for long reflection factorizations in the non-real group G₃₁ that would turn the (d) bounds into exact counts?
5. For q = 5: is the Mackey condition of AY-3 Q4.3 satisfiable by a group with (d)/(e) data and a 5-cycle on G/H?

## 10. Recommendation for the next phase (not started)
**Primary (Phase BA): close the arc at working level.**
1. A blind review, with an independent reimplementation, of AZ-2 §2 and its computation P4–P7. This is the last unreviewed piece of the Theorem-A-level Q(√−2) exclusion.
2. In parallel, a confirming blind read of the standalone note.
3. Then fold the note into a `handoff/v3/` release, prepared locally; any external action requires the user's approval.

**Alternative:** pivot to the 8-dimensional divisor cases (d)(I) and (e)(I), or to another field on the Phase AW frontier map.

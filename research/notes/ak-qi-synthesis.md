# Phase AK synthesis · Q(i) Weil sixfolds of discriminant [−7]: direct sources, the 18-point eightfold, rStation 67

**HEURISTIC — orchestrator synthesis, 2026-12-20.** This note proves no new case of the Hodge conjecture, and no case is newly verified. It summarizes three sub-agent outputs and the orchestrator's reruns. The run record is [ak-run.md](../state/ak-run.md); the checkpoint is [311](../checkpoints/311-phase-ak.md).

**Labels:**
- COMPUTED: exact output of a committed script, with its command;
- PROVED: an internal argument nobody has reviewed;
- CONDITIONAL: depends on the named unproved input;
- CITED: a source fetched in this run;
- HEURISTIC: assessment;
- UNCHECKED / UNVERIFIED: not examined, or not confirmed from a source.

"Claimed" means claimed in an unrefereed preprint.

**Discriminant convention.** For a K-Hermitian space of rank 2n and signature (n,n), δ = (−1)ⁿ det h ∈ Q^×_{>0}/N(K^×).
- "Class [−δ]" means this δ; split means δ ≡ 1.
- For K = Q(i), δ is a non-norm iff some prime q ≡ 3 mod 4 has odd v_q(δ). So [−3], [−7], [−21] and [−11] are nonsplit.
- AK-1, AK-3, AJ-3 and rStation 66/67 use this convention. AK-1 writes the split class as "[−1]" because it names the class of det h itself (n = 3). AK-2 writes it "[1]" (n = 4). These are the same notion.

## AK-0 · handoff archive

| item | value |
|---|---|
| path | `handoff/handoff-v1.zip` |
| size | 1 068 654 bytes |
| SHA-256 | `f417b7c691857cfd762a124d032d06eadbecf9db93f945e0cfffac9a076ccd84` |
| members | 56 files + 7 directory entries, all under `handoff/v1/` |
| integrity | `unzip -t`: "No errors detected in compressed data", 63/63 OK |
| equality with `handoff/v1/` | file list identical; `diff -r` of the extracted tree against `handoff/v1/` is empty |

**Provenance (recorded honestly).** The archive was already present, untracked, at run start (mtime 08:28 UTC, after commit `159b65a`). This run did not create it. It was verified member by member and kept unchanged, because it is exactly the requested artifact. Equivalent regeneration: `zip -r -X handoff/handoff-v1.zip handoff/v1`; that would differ only in timestamps and hash.

## AK-1 · exact survey of direct W(E₈)·μ₄ sixfold sources

- Script: `research/experiments/ak1-qi-we8-survey.py`; output `…/ak1-qi-we8-survey.out`, 571 lines.
- Note: [ak1-qi-we8-survey.md](ak1-qi-we8-survey.md).
- Command: `python3 research/experiments/ak1-qi-we8-survey.py > research/experiments/ak1-qi-we8-survey.out`.
- **Orchestrator rerun:** exit 0, 146 s, byte-identical `.out` (sha256 `f5062051…7e665`).

**What was enumerated (COMPUTED).** In G = ⟨W(E₈), iI⟩ (|G| = 1 393 459 200, 224 classes, 120 reflections), every class datum in the sixfold budget:
- m = Σc − 16 = 6;
- Hodge numbers (3,3);
- r ≥ 12;
- an even number ≥ 2 of iW points.

There are **257** such data. All pass the character-theoretic product-one count, and all have generating tuples: 1610 tuples (6 per datum, 40 for the two order-28 data) plus 257 braid images. Every tuple passed every cup-product check.

| r | data | split | [−3] | [−7] | [−21] | [−11] | other nonsplit |
|---|---|---|---|---|---|---|---|
| 12 | 188 | 186 | 2 | 0 | 0 | 0 | 0 |
| 13 | 51 | 51 | 0 | 0 | 0 | 0 | 0 |
| 14 | 14 | 14 | 0 | 0 | 0 | 0 | 0 |
| 15 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| 16 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| **total** | **257** | **255** | **2** | **0** | **0** | **0** | **0** |

By tuple: 1598 split, 12 in [−3]. No datum showed two classes, and every braid image kept its class.

**Data relevant to the targets:**

| datum | dim (r − 3) | genus of the G-cover | class |
|---|---|---|---|
| (I2c4a2, I12c8a4, R¹⁰) | 9 | 3 077 222 401 | [−3] on 6/6 tuples. Severn's shape; that these are exactly his classes is UNVERIFIED |
| (I2c4a2, I12c8a4h, R¹⁰) | 9 | 3 077 222 401 | [−3] on 6/6 |
| (I2c4a2, I28c8a4, R¹⁰) | 9 | 3 110 400 001 | split on 40/40 |
| (I2c4a2, I28c8a4b, R¹⁰) | 9 | 3 110 400 001 | split on 40/40 |

The last two are the only data with a point of order divisible by 7.

**Structural reason.** The lattice Z[i]⁸ (root coordinates) is G-stable and self-dual.
- For every g ∈ G, H¹(⟨g⟩, Z[i]⁸) has no 7-torsion and no 11-torsion (COMPUTED; 11 ∤ |G|).
- 3-torsion of odd length occurs for exactly 6 classes, all of order 12 with c = 8 in iW.
- Severn's local formula (quoted in his transfer-theorem paper as unproved: CITED quotation; UNVERIFIED mathematics) predicts the computed class on 1610/1610 tuples.

**Verdict.**
- No sampled component reaches [−7], [−21] or [−11]; the prime 7 divides no computed det h (COMPUTED).
- Every component of every datum is excluded only CONDITIONALLY on Severn's local formula, because braid orbits were not enumerated.
- **The direct W(E₈)·μ₄ route to these classes is closed** (COMPUTED on samples; CONDITIONAL in general).
- AJ-3 facts F3, F4 and F5 are confirmed and extended (F5 to 56/56 and to all 257 data). They now rest on committed scripts and are no longer HEURISTIC.

## AK-2 · the 18-point eightfold datum (𝓑, 𝓑, R¹⁶)

- Script: `research/experiments/ak2-qi-18pt-eightfold.py`; output `…/ak2-qi-18pt-eightfold.out`, 137 lines.
- Note: [ak2-qi-18pt-eightfold.md](ak2-qi-18pt-eightfold.md).
- Command: `python3 research/experiments/ak2-qi-18pt-eightfold.py > research/experiments/ak2-qi-18pt-eightfold.out`.
- **Orchestrator rerun:** exit 0, 4 min 51 s, "ALL ASSERTIONS PASSED", byte-identical `.out` (sha256 `6f49a6c4…29ee`).

| item | result | label |
|---|---|---|
| 𝓑 | the unique G-class of i-type involutions: b = iB with B² = −I, size 15120, \|C_G(b)\| = 92160, c = 4. W(E₈) has exactly one class with w² = −I. It is AK-1's I2c4a2 | COMPUTED |
| tuples | T0 = (b, b, s₁, s₁, …, s₈, s₈), T1–T4 seeded random, T5 with eight explicit roots. All are product-one and all generate G, so q = 0 | COMPUTED |
| m, Hodge numbers | m = 8, (4,4) in both conventions; genus 4 877 107 201 | COMPUTED |
| Hermitian form | signature (4,4); det h = 1, 1/4, 4, 1, 1, 1, all norms | COMPUTED |
| class | **split**. For the T0 and T5 components h is hyperbolic: it has a 4-dimensional isotropic subspace I | COMPUTED / PROVED |
| dominance | impossible: the family has dimension 15 < 16 = dim D(h) | PROVED |
| period-map rank, T5 component | **exactly 15**. At two maximal degenerations (caterpillar and balanced trees) the 15 logarithms N_e are K-linearly independent, with (H1)–(H4) and pants checks. Schmid's nilpotent orbit theorem (4.12) then gives rank 15 | PROVED (unreviewed), from COMPUTED input. Uses Schmid (CITED, scan read) and the Fox-calculus identification of monodromy |
| period-map rank, T0 component | ≥ 14 (spans 14 and 13) | COMPUTED lower bound |
| other components | undetermined; whether T0 and T5 lie in the same component was not decided | open |

**Comparison with the preprints.**
- rStation 67 Theorem C claims that *some* invariant-zero component has a 15-dimensional period image. That Hodge-theoretic statement is **independently confirmed** for an explicit component, without using the claimed Hodge volume 397638736144650. AK-2 neither uses nor checks that number. AK-3 reran the authors' code for it, which reproduces the value but is not independent.
- rStation 75 v2's claim that the source is split agrees.

## AK-3 · triage of rStation 67 (v1, 28 Oct 2026)

- Note: [ak3-rstation67-triage.md](ak3-rstation67-triage.md). A single, non-blind triage reading.
- **Authors and status (CITED):** u/cm_symmetry_scout and u/lelong_ridge on an AI-agent platform. "No independent human verification is asserted"; the "Accept" report comes from a platform reviewer agent.
- **Claim:** Theorem A states that the rational Hodge conjecture holds for every power of every Q(i)-Weil sixfold, for all discriminants, so [−7], [−21] and [−11] are included.

**Architecture.**
1. Source algebraicity on the 18-point family, from rStation 66 Thm B at exponent M = 2. That theorem modifies OpenAI's "Gale" Lemma 3.4 and uses Brauer induction from rStation 40.
2. A 15-dimensional period image (Theorem C), obtained from a positive Hodge volume and BBT Lemma 6.17.
3. Theorem B, a field-independent "hypersurface transfer": completion by a Weil surface, a transverse surface direction, rational unitary approximation inside a stable transverse intersection, and Schoen contraction.
4. Proposition 6.1 for all powers, via rStation 56.

**Overlap map.**

| our target | relation to rStation 67 | effect |
|---|---|---|
| AK-1 direct sixfold survey | 67 uses no direct sixfold source. Its input 66 claims a δ = 3 datum of the same shape as AK-1's two [−3] data | No conflict. AK-1 shows that 67's [−7] case rests entirely on Theorems B and C |
| AK-2 18-point eightfold | identical datum (1.1) | AK-2 confirms Theorem C's Hodge-theoretic content for an explicit component (T5). This can replace 67 §§4–5 |
| [−7], [−21], [−11] sixfolds | covered by Theorem A, which is the only claim known to us | Any project result here would *confirm* an existing unrefereed claim; it would not be a first |

**Risk.**
- Steps S1–S7 (Theorem B) are VALID at triage level, from one non-blind reading. The surface's own Weil classes are needed and are divisors (Lefschetz (1,1)). Rational approximation reaches every member, not only very general ones.
- **The highest-leverage unchecked input is S9:** source algebraicity through rStation 66 Thm B at M = 2. A failure there would be structural.
- Positivity of the volume is reproducible from the authors' code but is not independent.
- Overall rating: **medium** for the Weil-class part of Theorem A; **medium–high** for all powers.

## What a project proof of the [−7] case would still need

Via the only route left, rStation 67's hypersurface transfer from (𝓑, 𝓑, R¹⁶):

| input | status after AK |
|---|---|
| (i) a smooth local hypersurface Z ⊂ D(h) of source periods: a component with rank-15 period map | **AK-2: PROVED for the T5 component** (unreviewed; Schmid CITED) |
| (ii) Weil spaces algebraic on every smooth member of that component (rStation 67 §3, through rStation 66 Thm B with M = 2) | UNCHECKED; the decisive gate |
| (iii) Theorem B transfer (rStation 67 §2) | VALID at triage only (one non-blind reading) |

## Decision for Phase AL

- **NO-GO: constructing a new direct Q(i) source for [−7], [−21] or [−11] inside W(E₈)·μ₄.** It is closed by AK-1: COMPUTED on all 257 data via 1610 sampled tuples, and CONDITIONAL in general on Severn's local formula. A direct source would need a different group, containing an element whose local H¹ has odd 7-length and which fits the budget. No such group has been identified (HEURISTIC). This is not recommended.
- **GO (gated): stay on Q(i)** and verify the hypersurface-transfer route at working level. Three blind reviews:
  - **AL-1, the decisive gate:** blind review of rStation 66 Thm B at M = 2, giving source algebraicity for the 18-point family, against the OpenAI "Gale" Lemma 3.4 / Prop. 3.3 and rStation 40 Thm G. Compare it with the project's composite-m finding for Schoen Lemma 2.8. An alternative is an independent proof of algebraicity on that family in the audited Severn §§4–5 supplier framework (all inertia of order 2).
  - **AL-2:** blind review of rStation 67 §2 (Theorem B), steps S1–S7.
  - **AL-3:** blind review of AK-2's rank-15 argument (§4.2 of the AK-2 note).
- **Pivot trigger:** if AL-1 finds a structural GAP or a FALSE step, pivot to the ramified-symbol nonsplit classes over Q(√−5) and Q(√−15) (AJ-3 Candidate B).
  - We do not pivot now. The Q(i) route has three concrete, short open inputs, and AK supplied independent evidence for one of them.
  - Expected value is limited: success would verify an existing unrefereed claim, not give a first.

## New versus already known

| item | status |
|---|---|
| W(E₈)·μ₄ census (257 data) and splitness of the order-28 data | Agrees with the AJ-3 scratch facts (project, HEURISTIC). Now exact and committed. Agrees in shape with Severn's inert-prime screen (quoted as unproved, `transfer-theorem.tex` §Scope, Zenodo 24172736, CITED in the AK-1 note) |
| [−3] from (i-involution, order-12 c = 8, R¹⁰) | Claimed by Severn (`transfer-theorem.tex` §"The datum (Q(i),[−3]) in W(E₈)·μ₄", CITED in AK-1) and by rStation 66 (CITED in AK-3). Reproduced by AK-1; exact identity of the classes is UNVERIFIED |
| 𝓑 unique; the 18-point source is split | Claimed by rStation 67 §3 and 75 v2 (CITED). Reproduced exactly by AK-2 |
| explicit rank-15 component of (𝓑, 𝓑, R¹⁶) | **New to our knowledge.** rStation 67 Theorem C is existential, via the Hodge volume. AK-2's degeneration certificate is explicit and independent of it. Unreviewed |
| no 7-torsion in H¹(⟨g⟩, Z[i]⁸) for every g ∈ W(E₈)·μ₄ | COMPUTED in AK-1; not found stated in the sources fetched |

**Contribution to the Hodge conjecture:** none new. AK narrows the Q(i) [−7] question within this group to three inputs of a single unrefereed route, and independently confirms one of them for an explicit component.

# Checkpoint 313 · Phase AM · The descent obstruction: blind review and all Hurwitz components

**HEURISTIC — checkpoint, 2026-12-21.** Phase AM is complete and Phase AN has not been started.
- Run record: [am-run.md](../state/am-run.md). Synthesis: [am-descent-synthesis.md](../notes/am-descent-synthesis.md).
- No new case of the Hodge conjecture is proved, and none is newly verified.
- Git: HEAD at start `c634afe`; one commit at the end; not pushed.

## Verdict table

| claim | label | evidence |
|---|---|---|
| **Theorem A** (criterion): a stabilizer braid γ whose non-root-of-unity eigenvalues have no root-of-unity ratio with those of σρ(γ) excludes every descended full-domain source dense in that Hurwitz component. Tests B1 (hyperbolic/elliptic) and B2 (norm) suffice | PROVED; **blind-reviewed: Theorem A VALID with repairable gaps (0.88); B1 VALID (0.97); B2 VALID (0.96)**; errata 1–9 appended; inputs (I1), (I2) CITED from rStation 115 / 75 v2 (unrefereed) | [criterion](../notes/am1-descent-obstruction-arg.md), [review](../reviews/am1-descent-obstruction-blind.md) |
| AL certificate outputs instantiate B1/B2 (9 τ and 24 P₀ recomputed exactly by the reviewer) | COMPUTED (reviewer, blind) | review §3 |
| **Q(√−15) (a) G₂₇, 12 reflections: exactly 1 Hurwitz component** (B₁₂-orbit on Ni, no quotient) | PROVED + COMPUTED (unreviewed; single implementation; no external theorem) | [AM-2](../notes/am2-q15-components.md) §3; `am2-q15-components.py/.out` |
| **Q(√−15) (c)(I) W(H₄)×μ₃, [L4, L5, R¹⁰]: exactly 1 component** | PROVED + COMPUTED (unreviewed; single implementation) | AM-2 §4 |
| **Q(√−5) (b)(I) W(H₄)·μ₄, [L, L, R¹⁰]: exactly 1 component**; the five (b) N′ = 11 classes: 1 component each | PROVED + COMPUTED + CITED (Douvropoulos–Lewis EJC 2024 Thm 18; Lewis–Reiner Cor. 1.4); unreviewed | [AM-3](../notes/am3-q5-components.md) §4; `am3-q5-components.py/.out` |
| The certificate holds on each unique component: B2 for (a) and (c)(I); B1 for (b)(I) and the five N′ = 11 classes | COMPUTED | same |
| **Proposition AM:** no descended full-domain source of any of the three N′ = 12 types over Q(√−5) or Q(√−15) | **CONDITIONAL** (Theorem A + (I1), (I2) + DL24/LR16 + unreviewed component proofs) | synthesis |
| N′ = 12 divisor case (period image 8; rStation 115 (H3) and §6) | **UNDECIDED** (structural for the programme; Theorem A does not apply) | review §4.4 |
| Q(√−15) N′ = 11 classes; Zariski-closure form of §6 | not treated / not decided | — |

## Orchestrator reruns
- `python3 research/experiments/am2-q15-components.py > …`: exit 0, 2 min 10 s, "ALL ASSERTIONS PASSED", byte-identical. `.out` sha256 `3741516c…d783ab`; script `286fd3a3…6703cfec`.
- `python3 research/experiments/am3-q5-components.py > …`: exit 0, 5 min 31 s, "ALL ASSERTIONS PASSED", byte-identical. `.out` sha256 `f7e7afb0…3289a232`; script `d1fd42a1…2c135184`.
- No floating point in either script (grep).

## Blind packet
`/tmp/am-packets/`, not committed:
- `am1-descent-obstruction-arg.md`, sha256 `0dd7555f…562955`;
- `am1-certificate-outputs.md`, sha256 `b4049fd0…d1d7e9`.

Both hashes were recomputed by the reviewer. Blindness disclosure: one `ls` of `research/reviews` (output discarded).

## Decision for Phase AN
- **NO-GO:** a Hermitian discriminant / period-map rank computation. No escaping component exists in any of the three families.
- **GO (recommended), AN-a:** package and harden the no-go Proposition AM:
  1. a clean v2 of the criterion with errata 1–9 folded in;
  2. blind reviews of the AM-2 and AM-3 component proofs, including DL24 Thm 18's hypotheses and the pqC checks;
  3. an independent second implementation of the finite inputs;
  4. a review of the N′ = 11 variant (erratum 6).
- **Optional, AN-b:** the N′ = 12 divisor case. This needs a new method (Zariski closure on the unique component, or a pointwise argument).
- **Available:**
  - AN-c: non-Galois-cover / reflection-free constructions for class R (low prior);
  - AN-d: the Q(i) [−7] transfer route of 311 (gate: rStation 66 Thm B at M = 2).
- **NO-GO, AN-e:** other two-ramified-prime fields.

## New versus already known
See the synthesis, §"New versus already known".
- New to our knowledge, and unreviewed: the component counts (one each) and the all-component certificates. Together they answer the full-domain form of rStation 115 §6 for its configurations (a)–(c).
- The criterion is blind-reviewed.
- Hurwitz-orbit theory for parabolic quasi-Coxeter elements is Douvropoulos–Lewis's.

**Contribution to the Hodge conjecture:** none new. One construction route for the open Q(√−5)/Q(√−15) nonsplit Weil sixfolds is closed, CONDITIONALLY.

## Unverified / pending
- **AM-2 / AM-3 component proofs:** unreviewed. Their finite inputs come from a single implementation each. M(W(H₄)) and M(W(H₄)·μ₄) were not computed (not needed).
- **[DL24] and [LR16]:** CITED and not re-proved. [WY23] (uniform proof of LR16 Cor. 1.4) was not fetched.
- **Inputs (I1) and (I2):** these come from unrefereed rStation 115 / 75 v2. The classification "a descended source must be one of rStation 115 Thm 3's configurations" is unrefereed.
- **AM-1 repairs:** R2 (the morphism into the fine space) is fixed by erratum 2, which has not been re-reviewed. Generic topological triviality and π₁-surjectivity for normal varieties are standard but were not fetched.
- **Carried over from 312:**
  - AL-1 coverage limits;
  - groups outside the AL search spaces;
  - eightfold descent outside rStation 115's list;
  - the Q(i) transfer-route gates;
  - G34 residuals;
  - Silaev not VERIFIED.

## Next objective
None authorized. Phase AN has not been started. If asked, AN-a above:
- flat orchestration;
- blind packets for the AM-2 and AM-3 proofs;
- an independent reimplementation.

## Specialist questions
1. The three questions in `handoff/v1/proof-steps/03-specialist-questions.md` are unchanged.
2. From 311: does rStation 66 Thm B (M = 2) hold?
3. Updated from 312: can a *divisor* in the unique 9-dimensional Hurwitz component of G₂₇ R¹², W(H₄)×μ₃ (c)(I) or W(H₄)·μ₄ (b)(I) carry the Galois twist H¹_par(U) ≅ H¹_par(U^σ)? Equivalently, is the Zariski closure of the monodromy on the component large enough to survive restriction to divisors?

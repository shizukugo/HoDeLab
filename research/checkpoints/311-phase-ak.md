# Checkpoint 311 · Phase AK · handoff archive; Q(i) W(E₈)·μ₄ survey; 18-point eightfold; rStation 67 triage

**HEURISTIC — checkpoint, 2026-12-20.** Phase AK is complete and Phase AL has not been started.
- Run record: [ak-run.md](../state/ak-run.md). Synthesis: [ak-qi-synthesis.md](../notes/ak-qi-synthesis.md).
- No new case of the Hodge conjecture is proved, and none is newly verified.
- Git: HEAD at start `159b65a`; one commit at the end; not pushed.

## AK-0 · `handoff/handoff-v1.zip`
- Size 1 068 654 bytes; SHA-256 `f417b7c691857cfd762a124d032d06eadbecf9db93f945e0cfffac9a076ccd84`.
- 63 entries (56 files + 7 directories), all under `handoff/v1/`.
- `unzip -t`: no errors, 63/63 OK. The file list and the extracted contents equal `handoff/v1/` (empty `diff -r`).
- Provenance: the archive was present untracked at run start (mtime 08:28 UTC), so it was not created by this run's orchestrator. It was verified and kept unchanged.

## Verdict table

| claim | label | evidence |
|---|---|---|
| W(E₈)·μ₄ has exactly 257 Q(i) sixfold class data (m = 6, (3,3), r ≥ 12, ≥ 2 iW points); all are realized by generating tuples | COMPUTED | `ak1-qi-we8-survey.py/.out`; [AK-1 note](../notes/ak1-qi-we8-survey.md) |
| Classes reached on 1610 sampled tuples (+257 braid images): split (255 data), [−3] (2 data); **no [−7], [−21] or [−11]**; 7 divides no det h | COMPUTED (sampled components) | same |
| Same for every component of every datum | CONDITIONAL on Severn's quoted, unproved local formula (1610/1610 agreement) | same |
| H¹(⟨g⟩, Z[i]⁸) has no 7- or 11-torsion for every g ∈ G | COMPUTED | same |
| AJ-3 F3 (no dominant Q(i)-eightfold family in W(E₈)·μ₄), F4, F5 | COMPUTED (formerly HEURISTIC; agree) | same |
| 𝓑 is the unique class of i-type involutions (size 15120) | COMPUTED | `ak2-qi-18pt-eightfold.py/.out`; [AK-2 note](../notes/ak2-qi-18pt-eightfold.md) |
| (𝓑, 𝓑, R¹⁶): m = 8, (4,4), q = 0, det h ∈ {1, 1/4, 4}, i.e. **split** (hyperbolic on the T0 and T5 components) | COMPUTED / PROVED | same |
| Not dominant (dimension 15 < 16) | PROVED | same |
| Period-map rank **15** on the component of the explicit tuple T5; ≥ 14 on the T0 component | PROVED (unreviewed; Schmid (4.12) CITED) from COMPUTED input | same |
| rStation 67 Theorem B (hypersurface transfer) | VALID at triage level (one non-blind reading) | [AK-3 note](../notes/ak3-rstation67-triage.md) |
| rStation 67 source algebraicity (via rStation 66 Thm B, M = 2) | UNCHECKED; decisive | same |
| rStation 67 Hodge volume 397638736144650 | reproduced by rerunning the authors' code; not independent | same |
| rStation 67 Theorem A (all Q(i)-Weil sixfolds, all δ, all powers) | claimed (AI platform, unrefereed); risk medium (Weil classes) / medium–high (all powers) | same |

## Reruns by the orchestrator
- `python3 research/experiments/ak1-qi-we8-survey.py > …`: exit 0, 146 s, `.out` byte-identical (sha256 `f50620512337f3c316a4afa367d40011cec46bce4e952226feb3b708acc7e665`).
- `python3 research/experiments/ak2-qi-18pt-eightfold.py > …`: exit 0, 291 s, "ALL ASSERTIONS PASSED", `.out` byte-identical (sha256 `6f49a6c417b5a20405625849833fc66ab2be62e64a881ef0491e4403cc6329ee`).
- Script hashes: ak1 `79a86969…77bcf2`, ak2 `148c745b…843b1`.

## Decision for Phase AL
- **NO-GO:** a new direct Q(i) source for [−7], [−21] or [−11] inside W(E₈)·μ₄.
- **GO (gated): stay on Q(i)** and verify rStation 67's transfer route at working level:
  - AL-1 (decisive gate): blind review of rStation 66 Thm B at M = 2 (source algebraicity), or an independent proof in the audited Severn §§4–5 framework;
  - AL-2: blind review of rStation 67 §2 (Theorem B);
  - AL-3: blind review of AK-2's rank-15 argument.
- **Pivot** to ramified-symbol classes over Q(√−5)/Q(√−15) if AL-1 finds a structural GAP or FALSE.
- **Caveat:** success would verify an existing unrefereed claim; it would not be a first.

## New versus already known
See the synthesis, §"New versus already known".
- New to our knowledge: an explicit rank-15 component of (𝓑, 𝓑, R¹⁶), from a degeneration certificate independent of the Hodge volume.
- New to our knowledge: the vanishing of 7-torsion in all local H¹ for W(E₈)·μ₄.
- Everything else reproduces claims by Severn (transfer-theorem paper, Zenodo 24172736) or rStation 66/67/75.

**Contribution to the Hodge conjecture:** none new.

## Unverified / pending
- AK-1: braid orbits were not enumerated, so the all-components statement is CONDITIONAL. Our two order-12 classes are not yet identified with Severn's.
- AK-2:
  - the rank-15 argument is unreviewed;
  - whether T0 and T5 lie in the same component was not decided;
  - the other components are undetermined;
  - the Hodge volume was not independently computed.
- AK-3:
  - S9, S10, S13′, S14 and S16 are UNCHECKED;
  - the Theorem B verdict rests on one non-blind reading;
  - Schoen 1998 Prop. 10, BBT Lemma 6.17 and Jarvis–Kimura Thm 5.5 were not read in full.
- Carried over from 310: G34 minor presentation repairs; G34 §§11–12 not audited; Silaev not VERIFIED; the full mode of `run_all.sh` not run end to end.

## Next objective
None authorized; Phase AL has not been started. If asked: AL-1, then AL-2 and AL-3 (above), with flat orchestration and blind packets.

## Specialist questions
1. The three questions in `handoff/v1/proof-steps/03-specialist-questions.md` are unchanged.
2. New: does rStation 66 Thm B (algebraicity of Weil-type determinants for finite covers with all inertia of order 2, via a modified OpenAI "Gale" Lemma 3.4) hold?

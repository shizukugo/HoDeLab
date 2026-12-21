# Phase AN state · AN-a: harden and independently reproduce the Phase AM no-go theorem

**HEURISTIC — run record, not a proof file.** Started 2026-12-21 (UTC). Synthesis checkpoint: 314.

Only the orchestrator writes this file, PROOF_DEPENDENCIES.json, `research/notes/an1-criterion-v2.md`, `research/notes/an-nogo-hardening-synthesis.md`, `research/checkpoints/314-phase-an.md`, the seven principal records and AGENTS.md. Only the orchestrator runs git.

## Versions
- Python 3.9.6, python-flint 0.6.0; GAP 4.14.0 at `~/opt/gap-4.14.0/gap`.
- git HEAD at start: `67af8dc`, working tree clean. Identity: repo-local `shizuku`. No pushing (AD.0 git rule).

## Scope (from the request)
- Before spawning, the orchestrator writes `research/notes/an1-criterion-v2.md`: a clean v2 folding in AM-1 errata 1–9, with Theorem A (maximal period dimension N − 3, covering N = 12 and N = 11), Tests B1/B2, and self-contained proofs of the Shapiro identification and the twist isomorphism V ≅ V^σ. The orchestrator also builds four blind packets in `/tmp/an-packets/`.
- Flat orchestration: four parallel siblings spawned by the orchestrator; no nested spawning; strict NO-GIT rule; disjoint outputs. No sub-agent may open repository files, notes, reviews or AM-2/AM-3 scripts outside its packet.
  - Sub-agent 1 (blind review of criterion v2) → `research/reviews/an1-criterion-v2-blind.md`; packet `p1-criterion-v2.md`.
  - Sub-agent 2 (blind review of the AM-2/AM-3 component proofs) → `research/reviews/an2-components-blind.md`; packet `p2-components.md`.
  - Sub-agent 3 (independent Q(√−15) reimplementation) → `research/experiments/an3-q15-reimpl.py` (+ `.out`), `research/notes/an3-q15-reimpl.md`; packet `p3-q15-targets.md`.
  - Sub-agent 4 (independent Q(√−5) reimplementation) → `research/experiments/an4-q5-reimpl.py` (+ `.out`), `research/notes/an4-q5-reimpl.md`; packet `p4-q5-targets.md`.
- Scope rule: no claim of a proof of the Hodge conjecture. Reimplementations must be exact (no floating point) and written from scratch, without reading the AM-2/AM-3 code.
- Final: the orchestrator reruns both scripts (exit 0, assertions, no floating point, byte-identical `.out`) and cross-checks the counts and certificates against AM-2/AM-3. It then writes the synthesis and checkpoint 314, updates the records and AGENTS.md (next free 315), makes one commit, and stops. Phase AO is not to be started.

## Blind packets (`/tmp/an-packets/`, built 2026-12-21 by Python string slicing and hand-written text; sanitized of repository paths and phase history, grep-checked)
| file | for | lines | sha256 | content |
|---|---|---|---|---|
| `p1-criterion-v2.md` | sub-agent 1 | 264 | `46db8a6391c41018d8cb1fbad404142239244a180182c84998433987ef321cf9` | criterion v2 from §0 up to (not including) `## Provenance`; the intro is replaced by a neutral title and status line |
| `p2-components.md` | sub-agent 2 | 470 | `b550591e2ffd7c67079322b75aad35801ad2cb2ab685db2c1a48d2cd7cb6aef6` | AM-2 note §§1–4 and AM-3 note §§2–5 (lightly edited: file and phase references removed; "the script" → "the exact computation"), plus exact quotes of DL24 Conj. 1, Thm 18, Def. 5, Lemma 2 and LR16 Cor. 1.4 |
| `p3-q15-targets.md` | sub-agent 3 | 107 | `60e16e4494334a29c9c8c522fbac7de3f9239937364541f50d34caa7fa562567` | definitions of G₂₇ R¹² and W(H₄)×μ₃ (c)(I), conventions, tests B1/B2, target claims T3.1–T3.7 (numbers from the AM-2 note) |
| `p4-q5-targets.md` | sub-agent 4 | 116 | `ac885b3fe64f887aeda696f5123ad6ba163cd1f61593b179f9bdb7c4382c345d` | definitions of W(H₄)·μ₄ and its six Nielsen classes, the node method, DL24/LR16 quotes, tests B1/B2, target claims T4.1–T4.5 (numbers from the AM-3 note) |

## Log
- 04:55–05:08 UTC: orchestrator wrote `research/notes/an1-criterion-v2.md` and built the packets (hashes above).
- 05:10 UTC: spawned four parallel siblings (flat, no nesting, NO-GIT, disjoint outputs, packet-only inputs; default `task` agents): `AN1CriterionBlind` (scratch `/tmp/an-rev-1/`), `AN2ComponentsBlind` (`/tmp/an-rev-2/`), `AN3Q15Reimpl` (`/tmp/an3/`), `AN4Q5Reimpl` (`/tmp/an4/`).
- 05:30 UTC: AN1CriterionBlind completed (20 min) → `research/reviews/an1-criterion-v2-blind.md`.
  - Verdicts:
    - Theorem A VALID for N = 12 and N = 11 after repairs (0.85);
    - Proposition 3.1 VALID with a small repairable gap in part (2) (0.90);
    - Proposition 3.2 VALID (0.95);
    - **Test B1 (Lemma 6.1) FALSE as stated** (counterexample τ = 2^{1/4} + 2^{−1/4}, σ(2^{1/4}) = i·2^{1/4}). It is VALID when σ(τ) is real, e.g. τ ∈ Q(√5);
    - B2 VALID (0.95).
  - All nine earlier issues are CLOSED; issues 2 and 7 leave residues.
  - The criterion uses no unrefereed source in any proof.
  - Further repairable gaps: (F5) misstated; Lemma 4.2 Step 3 uses a universal family not among (F1)–(F6) and a "PGL₂-orbit" in a space without PGL₂-action. The review gives a replacement argument on W alone.
- 05:37 UTC: AN2ComponentsBlind completed (27 min) → `research/reviews/an2-components-blind.md`.
  - Verdicts: (a) G₂₇ VALID (0.95); (c)(I) VALID with repairable wording gaps (0.93); Part II, the Q(√−5) classes, VALID with repairable gaps (logic 0.88).
  - DL24/LR16 quotes match the sources, and every hypothesis is met except pqC-ness, which is a computed input.
  - R1: the Lemma 3 Schreier formula is misstated (sL₁ for sL₁⁻¹, L₁² missing), but the conclusion is correct in all six classes.
  - The reviewer reproduced all finite inputs of (a) and (c)(I) independently: PF tables, the Möbius count 15 330 060, a union-find over all 15 890 700 multisets, the cores and the exchange histograms. For (b)(I) it reproduced Table 5.1 (17 classes, 66 nodes, empty escape sets).
  - Not reproduced: node-graph connectivity and the (b)(II)/(III) enumerations.

## Operating rules (appended unchanged from Phase AA)

— Operating rules for this long run (append to Phase AA) —

Scope lock
- Work only on tasks AA.1–AA.4. Before starting any subtask, write one line in the state file naming the AA task it serves. If it serves none, don't do it.
- Log new ideas, tangents and "promising directions" in research/ideas/backlog.md with one paragraph each, and do not pursue them.
- When AA.4 is written or a stop condition triggers, end the run. Do not begin a new phase on your own initiative.

State and resumability
- Keep research/state/aa-run.md current after every completed step. It must list: current task, last completed step, next step, open uncertainties, and the files changed since the last checkpoint.
- A restarted run reads this file first and resumes from it. Never redo completed work without logging why.
- Write a sub-checkpoint (301a, 301b, …) after each AA task, and also after any major correction.

Claim discipline over a long run
- A summary may never state a claim more strongly than the proof file it summarizes. At each sub-checkpoint, reread the proof files and correct any summary that has drifted stronger.
- "Verified" requires both a blind review and, where applicable, an exact computation. Otherwise write "internally checked" or "unchecked".
- Never use "proves the Hodge conjecture", "resolves", "breakthrough" or any equivalent wording. A result is stated as: the Hodge conjecture holds for [these exact varieties, under these exact hypotheses].
- Adding a hypothesis to rescue a proof is allowed only if it is logged in the ledger and the claim's label is downgraded to match.

Failure handling
- If the same lemma fails three attempts, stop that line. Record the failure point and what idea seems to be missing, and move on or stop as the phase's stop conditions say.
- If you notice an error in earlier work, including checkpoints 298–300, record it in the ledger with its location. Do not silently fix earlier records.

Evidence
- Every number or computational claim in a report must come from a script committed to the repo, together with the exact command that produced it. No numbers typed from memory.
- Literature claims need a source fetched in this run, with its retrieval date. A fetch that fails means the claim is UNVERIFIED. Never construct a citation from memory.

Boundaries
- No external actions: no emails, posts, uploads, submissions, account creation or payments.
- Do not edit the Phase Y manuscript. Do not delete or overwrite earlier checkpoints, reviews or ledgers; correct them only by adding new entries.

Final report (keep it short)
- A verdict table: claim → label → evidence file.
- A section "New versus already known", with a citation for every known item.
- One plain sentence on what this run contributes to the Hodge conjecture. If it contributes nothing new, say so.
- The specialist questions from AA.4.

## Second orchestration (takeover, 2026-12-21 ~06:00–07:10 UTC)
- The first run stopped after 05:44 UTC (an3 script written, not run; an4 not produced). No live peer instance (agent://peers empty).
- Independent siblings (no git, disjoint outputs): AN2Review → reviews/an1-am2-components-blind.md; AN3Review → reviews/an1-am3-components-blind.md; AN4Reimpl → reviews/an1-reimplementation.md; AN1Criterion → notes/an1-descent-obstruction-v2.md; ANbScout (report in transcript); ANbBoundary → notes/an5-divisor-boundary.md + experiments/an5-divisor-boundary.py/.out.
- Orchestrator ran `python3 research/experiments/an3-q15-reimpl.py > research/experiments/an3-q15-reimpl.out`: exit 0, 32 s, ALL ASSERTIONS PASSED; py sha256 a54d553d…7fbb, out 9e9584b5…6f2d. All Q(√−15) certificates pass B2, so the B1 counterexample does not affect Proposition AM.
- Checkpoint 314 written; records updated; one commit.

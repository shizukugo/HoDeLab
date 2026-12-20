# Phase AL state · Pivot to Q(√−5) and Q(√−15): clearance (AL-1), exact scouts (AL-2, AL-3)

**HEURISTIC — run record, not a proof file.** Started 2026-12-20 (UTC). Synthesis checkpoint: 312.

Only the orchestrator writes this file, PROOF_DEPENDENCIES.json, `research/notes/al-q5-q15-synthesis.md`, `research/checkpoints/312-phase-al.md`, the seven principal records and AGENTS.md. Only the orchestrator runs git.

## Versions
- Python 3.9.6, python-flint 0.6.0; GAP 4.14.0 at `~/opt/gap-4.14.0/gap`.
- git HEAD at start: `70a2b44`, working tree clean. Identity: repo-local `shizuku`. No pushing (AD.0 git rule).

## Scope (from the request)
- The user overrode the AK recommendation (stay on Q(i)) and pivoted to Q(√−5) and Q(√−15), asking for genuinely open, unclaimed Weil sixfold targets. This run serves only that request.
- Flat orchestration: three parallel siblings spawned by the orchestrator; no nested spawning; strict NO-GIT rule for sub-agents; disjoint outputs.
  - Sub-agent 1 (AL-1, literature clearance) → `research/notes/al1-q5-q15-clearance.md`.
  - Sub-agent 2 (AL-2, Q(√−5) scout) → `research/experiments/al2-qsqrt5-scout.py` (+ `.out`), `research/notes/al2-qsqrt5-scout.md`.
  - Sub-agent 3 (AL-3, Q(√−15) scout) → `research/experiments/al3-qsqrt15-scout.py` (+ `.out`), `research/notes/al3-qsqrt15-scout.md`.
- Scope rule: no claim of a proof of the Hodge conjecture. Every group/cover invariant, dimension count, signature and Hermitian discriminant class must be computed exactly in committed scripts (no floating point).
- Final: the orchestrator reruns both scripts (exit 0, byte-identical `.out`), writes `research/notes/al-q5-q15-synthesis.md` and checkpoint 312, updates the records and AGENTS.md (next free 313), makes one commit, and stops. Phase AM is not to be started.

## Log
- 10:35 UTC: spawned three parallel siblings (flat, no nesting, NO-GIT, disjoint outputs): `AL1Q5Q15Clearance`, `AL2Qsqrt5Scout`, `AL3Qsqrt15Scout` (default `task` agents). Shared context: AJ-3 §§1, 3–4 (Candidate B; rStation 115 descent list), AK synthesis, AD χ-part machinery; scripts must be self-contained, exact, seeded and byte-reproducible; citations fetched in-run.
- 10:47 UTC: AL1Q5Q15Clearance completed (12 min) → `research/notes/al1-q5-q15-clearance.md`. Each field has exactly one ramified-only nonsplit class R (Q(√−5): [2] = [3] = [7]; Q(√−15): [2] = [3] = [5]). No refereed result for any sixfold or eightfold over either field. Class R full 9-dimensional domain: only one-parameter sub-families claimed (rStation 133/174/279). Inert-involving classes and split eightfolds: no claim found. The search coverage is stated in the note; this is an absence-of-evidence result.
- 12:15 UTC: AL2Qsqrt5Scout completed (1 h 42 min) → script, `.out` (254 lines), note. No candidate survives:
  - cyclic covers: sixfolds impossible;
  - 146 K-characters, no pseudo-reflections, max r = 11 / 12;
  - rStation 115 (b) reproduced; per-component monodromy certificates on all 9 tested tuples.
- 12:22 UTC: AL3Qsqrt15Scout completed (1 h 47 min) → script, `.out` (741 lines), note. No candidate survives:
  - cyclic covers: sixfolds impossible;
  - 94 + 1020 K-characters, no pseudo-reflections, max r = 9 / 10;
  - rStation 115 (a), (c) reproduced; per-component certificates on all 12 sampled N′ = 12 tuples.
- 12:28 UTC: orchestrator rerun of `al2-qsqrt5-scout.py`: exit 0, 11 min 51 s, "ALL ASSERTIONS PASSED", `cmp` byte-identical; `.out` sha256 `4b2ba2b3b749006a965a7a790a633fffc95c11eacb15ae42b0c3fcd88f53b3e5`; script sha256 `edced26b822b709bb8e3e6ddf9df3ff88576896af6c6aadc078f995e934e1b45`.
- 12:33 UTC: orchestrator rerun of `al3-qsqrt15-scout.py`: exit 0, 11 min 17 s, "ALL ASSERTIONS PASSED", `cmp` byte-identical; `.out` sha256 `f31577dde968f1b0e38be8ac572f0beb00f36f5f338ff3653e1cbd406bf0960c`; script sha256 `892c1fa9d3094cb8b34450ef1b95a5eb5cd58f2f7059fbfcccfa5b0d9685308c`. Neither script uses floating point (grep).
- Synthesis `research/notes/al-q5-q15-synthesis.md` and checkpoint 312 written. Decision: NO-GO for period rank and supplier identity (no candidate); GO for AM-b (close the N′ = 12 descent components, with a blind review of the certificate); if a component escapes, the candidate is Q(√−15) G₂₇ R¹².
- Scratch (not committed): `/tmp/al1/`, `/tmp/al2/`, `/tmp/al3/`, `/tmp/al-verify/`.

## Status
- Current task: none. Last completed step: AL synthesis, records, commit. Next step: none authorized (AM waits for the user).
- Open uncertainties: see checkpoint 312, "Unverified / pending".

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

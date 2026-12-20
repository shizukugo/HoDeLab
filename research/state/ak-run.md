# Phase AK state · Handoff archive (AK-0), Q(i) W(E₈)·μ₄ survey (AK-1), 18-point eightfold (AK-2), rStation 67 triage (AK-3)

**HEURISTIC — run record, not a proof file.** Started 2026-12-20 08:49 UTC. Synthesis checkpoint: 311.

Only the orchestrator writes this file, `handoff/handoff-v1.zip`, PROOF_DEPENDENCIES.json, `research/notes/ak-qi-synthesis.md`, `research/checkpoints/311-phase-ak.md`, the seven principal records and AGENTS.md. Only the orchestrator runs git.

## Versions
- Python 3.9.6, python-flint 0.6.0; GAP 4.14.0 at `~/opt/gap-4.14.0/gap`.
- git HEAD at start: `159b65a`. Identity: repo-local `shizuku`. No pushing (AD.0 git rule).

## Scope (from the request)
- Flat orchestration: three parallel siblings spawned by the orchestrator; no nested spawning; strict NO-GIT rule for sub-agents; disjoint outputs.
  - Sub-agent 1 (AK-1) → `research/experiments/ak1-qi-we8-survey.py` (+ `.out`), `research/notes/ak1-qi-we8-survey.md`.
  - Sub-agent 2 (AK-2) → `research/experiments/ak2-qi-18pt-eightfold.py` (+ `.out`), `research/notes/ak2-qi-18pt-eightfold.md`.
  - Sub-agent 3 (AK-3) → `research/notes/ak3-rstation67-triage.md`.
- Scope rule: no claim of a proof of the Hodge conjecture. The AJ-3 scratch results (`/tmp/aj-w4/`, HEURISTIC) are to be replaced by exact committed scripts.
- Final: orchestrator reruns both scripts (exit 0, byte-identical `.out`), writes `research/notes/ak-qi-synthesis.md` and checkpoint 311, updates records, AGENTS.md (next free 312), one commit, stop. Do not start AL.

## AK-0 · handoff archive
- At run start the working tree had exactly one untracked path, `handoff/handoff-v1.zip` (mtime 2026-12-20 08:28, after commit `159b65a`). It was not created by this run's orchestrator; treated as user-supplied.
- Checked against `handoff/v1/` before use:
  - member list: 56 files + 7 directory entries, all under the prefix `handoff/v1/`; the file list equals `find handoff/v1 -type f` exactly (diff empty);
  - content: extracted to `/tmp/ak-unz/` and `diff -r /tmp/ak-unz/handoff/v1 handoff/v1` is empty (byte-identical members);
  - `unzip -t handoff/handoff-v1.zip`: "No errors detected in compressed data", 63/63 entries OK.
- Decision: the archive is exactly the requested artifact (folder structure `handoff/v1/` preserved), so it was kept as is rather than regenerated; regenerating would only change timestamps and the hash. Equivalent regeneration command: `zip -r -X handoff/handoff-v1.zip handoff/v1`.
- Size **1 068 654 bytes**; SHA-256 **`f417b7c691857cfd762a124d032d06eadbecf9db93f945e0cfffac9a076ccd84`**.

## Log
- 08:52 UTC: spawned three parallel siblings (flat, no nesting, NO-GIT, disjoint outputs): `AK1QiWE8Survey`, `AK2Qi18ptEightfold`, `AK3RStation67Triage` (default `task` agents). Shared context: AJ-3 scout note §§2–3, 5, 7; scratch `/tmp/aj-w4/` readable but HEURISTIC; scripts must be self-contained, exact, seeded, byte-reproducible; citations fetched in-run.
- 09:06 UTC: AK3RStation67Triage completed (13 min) → `research/notes/ak3-rstation67-triage.md`. Theorem B VALID at triage level (one non-blind reading); source algebraicity (rStation 66 Thm B, M = 2) UNCHECKED and decisive; the Hodge volume was reproduced by rerunning the authors' code (not independent). Risk: medium (Weil classes) / medium–high (all powers).
- 09:25 UTC: AK2Qi18ptEightfold completed (33 min) → script, `.out` (137 lines), note. 𝓑 unique; split; rank 15 on the T5 component (Schmid + degeneration), ≥ 14 on T0.
- 09:30 UTC: orchestrator rerun of `ak2-qi-18pt-eightfold.py`: exit 0, 4 min 51 s, "ALL ASSERTIONS PASSED", `cmp` byte-identical; `.out` sha256 `6f49a6c417b5a20405625849833fc66ab2be62e64a881ef0491e4403cc6329ee`; script sha256 `148c745b5cf5771379b4113d9a5e62dcf6bba3c738cd030aa3986c94d90843b1`.
- 09:58 UTC: AK1QiWE8Survey completed (65 min) → script, `.out` (571 lines), note. 257 data; 1610 tuples; only split and [−3]; no [−7], [−21] or [−11]; no 7-torsion in any local H¹.
- 10:00 UTC: orchestrator rerun of `ak1-qi-we8-survey.py`: exit 0, 2 min 26 s, `cmp` byte-identical; `.out` sha256 `f50620512337f3c316a4afa367d40011cec46bce4e952226feb3b708acc7e665`; script sha256 `79a8696966deb7f88c53a39ec2b1602e1d2d17d035a26ed208442ea7d977bcf2`. Spot check: neither script uses floating point.
- Synthesis `research/notes/ak-qi-synthesis.md` and checkpoint 311 written. Decision: NO-GO for a direct W(E₈)·μ₄ source; gated GO for verifying the Q(i) transfer route (AL-1 rStation 66 Thm B at M = 2 is the gate); pivot to Q(√−5)/Q(√−15) on a structural failure.
- Scratch (not committed): `/tmp/ak1/`, `/tmp/ak2/`, `/tmp/ak3/` (rStation 67 supplement and reruns), `/tmp/ak-verify/`, `/tmp/ak-unz/`.

## Status
- Current task: none. Last completed step: AK synthesis, records, commit. Next step: none authorized (AL waits for the user).
- Open uncertainties: see checkpoint 311, "Unverified / pending".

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

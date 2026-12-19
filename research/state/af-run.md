# Phase AF state · Parallel tracks: Silaev/Severn audit (A) and split eightfolds over Q(√−3) (B)

**HEURISTIC — run record, not a proof file.** Started 2026-12-19 13:40 UTC. Synthesis checkpoint: 306. Only the orchestrator writes this file, PROOF_DEPENDENCIES.json and `research/checkpoints/306-phase-af.md`, and only the orchestrator makes git commits.

## Versions
- Python 3.9.6 and python-flint 0.6.0.
- GAP 4.14.0 at `~/opt/gap-4.14.0/gap`.
- Apple clang 21.0.0.
- git HEAD at start: `2a68be2`.
- Identity: the repo-local configured one, `shizuku`. No pushing.

## Scope (from the request)
- **Track A** writes only to:
  - `research/reviews/af1-silaev-blind-review.md`;
  - `research/experiments/af2-severn-g32.py` and its output;
  - `research/notes/af-track-a-audit.md`.

  It covers AF.1, a blind review of Silaev Prop. 5.1–5.3 and 6.1 (T1 first, then T2), and AF.2, an exact check of Severn's G32 family: discriminant class, family dimension, period-map rank.
- **Track B** writes only to:
  - `research/notes/af-track-b-eightfolds.md`;
  - `research/experiments/af3-eightfold-check.py`, if needed.

  It covers AF.3, the literature and obstruction map for split Q(√−3) eightfolds, and AF.4, candidate mechanisms with a verdict.
- **Orchestrator:** rerun the scripts, write 306, update this file and PROOF_DEPENDENCIES.json, make one clean commit, stop. Do not start AG.

## Progress
- [AF.0] State file created. The configured git identity exists.
- 13:41 [AF.0] Erratum appended to ae-run.md: the AE clock times after 13:40 were estimates.
- 13:45 [AF.1–AF.4] Spawned TrackA (AF.1 blind review via a nested reviewer, AF.2 Severn G32) and TrackB (AF.3, AF.4) in parallel. Their output files are disjoint.
- [AF.1] TrackA reported BLOCKED_SPAWN: no task tool is available to subagents. The orchestrator spawned the blind reviewer SilaevBlindReviewer (type reviewer). Inputs:
  - only /tmp/af1-packet-v2.md, which is TrackA's packet (sha256 afbad8d3…, verbatim Silaev §§2–3, 5–6 plus T1/T2 invariants) with one factual sentence added on the d_j convention (d_j = h^{1,0}_{n−j}); sha256 a29542ae…;
  - sources it fetches itself.
  It has no access to the repository. Ownership of research/reviews/af1-silaev-blind-review.md moves to the orchestrator, which will save the report verbatim.
- [AF.1] SilaevBlindReviewer finished, about 13.7 min. The orchestrator saved its report verbatim to research/reviews/af1-silaev-blind-review.md and forwarded it to TrackA.
- [AF.3, AF.4] TrackB finished: `research/notes/af-track-b-eightfolds.md`, `research/experiments/af3-eightfold-check.py` (132 s).
- [AF.2] TrackA finished: `research/notes/af-track-a-audit.md`, `research/experiments/af2-severn-g32.py` and `.out` (about 105 s).
- [AF.orch] Reruns by the orchestrator:
  - af2: 104.5 s, assertions pass, stdout byte-identical to the committed `.out`;
  - af3: 133.7 s, exit 0, all 57 non-runtime lines appear verbatim in the Track B note.
- [AF.orch] Wrote 306. Updated PROOF_DEPENDENCIES.json (6 AF nodes, 4 file keys), the seven principal records and the AGENTS.md pointer (306, next free 307).
- 14:11 [AF.orch] **Run ended.** One clean commit with the configured identity follows; no push. AG not started.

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

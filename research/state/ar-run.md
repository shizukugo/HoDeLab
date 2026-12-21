# Phase AR state · final Q(i) re-read (AR-1), Proposition AM standalone (AR-2), conditional Q(i) note (AR-3)

**HEURISTIC — run record, not a proof file.** Started 2026-12-21. Checkpoint 318. git HEAD at start: `172ee5a`.

Orchestrator-only: research/notes/ar3-qi-weil-volumefree-note.md, research/notes/ar-synthesis.md, research/checkpoints/318-phase-ar.md, PROOF_DEPENDENCIES.json, this file, principal records, AGENTS.md, git.

## Packet (/tmp/ar-packets/, not committed)
| file | content | sha256 |
|---|---|---|
| ar1-qi-volumefree-final.md | definitions block; §§3.1–3.3, 4 of the AP-1 proof file; Errata 1–7 (review-provenance phrases stripped); rStation 66 v1 Thm B (lines 39–46), §2 incl. Lemma 2.1 and §2.2 (lines 118–284); Gale §2 opening and Lemma 3.4 through (3.5) | `7e44bd7d9eb26782a84236e789e93f72239a80b77775eec3ef8931bed17c9c65` |

Source hashes: rs66.md `dc4eefce…82992e`, openai-gale.pdf `3467c807…fc6c8e8` (ao-run.md). Deviation: §3.3 (the list of invoked upstream statements) is included with §3.

## Log
- Spawning AR1Review (blind reviewer) and AR2Writer (technical writer, non-blind, repo read access) as flat siblings.
- AR-1 overall VALID 0.8 (all items VALID). AR-2 note written (writer flagged B1-label discrepancy and unreviewed Corollary C source). AR-3 condition met; orchestrator wrote research/notes/ar3-qi-weil-volumefree-note.md (errata 1–7 folded). Checkpoint 318 written; Phase AS not started.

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


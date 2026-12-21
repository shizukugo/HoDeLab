# Phase AU state · AN divisor case (G27, 12 reflections, Q(√−15))

**HEURISTIC — run record, not a proof file.** Started 2026-12-21. Checkpoint 321. git HEAD at start: `abf3fec`.

Orchestrator-only: PROOF_DEPENDENCIES.json, this file, research/checkpoints/321-phase-au.md, research/notes/au-divisor-synthesis.md, principal records, AGENTS.md, git.

## Located inputs
- Note: research/notes/an5-divisor-boundary.md (unreviewed). Output: research/experiments/an5-divisor-boundary.out (sha256 `f3df4af8d9042c36b0cf8f2351d9f1fe36e372499970528bc8da127893554804`): 2 733 fine types; 20 INCOMPATIBLE (line 1312); 136/155 certified pieces (§C); SILENT 1 660, by r = dim Gr_0 {0: 444, 1: 643, 2: 454, 3: 119} (line 1642).

## Packet (/tmp/au-packets/, not committed)
| file | for | content | sha256 |
|---|---|---|---|
| au1-an5-divisor.md | AU-1 | AN-5 note (worker/scout/provenance meta removed; internal file pointers replaced) + .out lines 1–200, 1295–1330, 1460–1480, 1625–1642 | `da7ca09239cd08add66c969de67860d8c2966daf2fc9aad226b5f5f02c0b378c` |

## Log
- Spawning AU1Review (blind), AU2Silent (compute), AU3Global (scout+compute) as flat siblings.
- AU-1 GAP 0.8; AU-2: 0/1660 unconditional (96 conditional); AU-3: no global obstruction, Thm 1/Thm 2. Orchestrator reruns: au2 exit 0, 230 s, .out byte-identical; au3 exit 0, identical; float grep empty. Decision NO-GO. Checkpoint 321 written; Phase AV not started.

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


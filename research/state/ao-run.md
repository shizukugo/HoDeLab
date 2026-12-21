# Phase AO state · Q(i) [−7] transfer route: blind reviews of rStation 66 Thm B, rStation 67 Thm B, AK-2 rank 15

**HEURISTIC — run record, not a proof file.** Started 2026-12-21. Synthesis checkpoint: 315.

Only the orchestrator writes this file, PROOF_DEPENDENCIES.json, research/notes/ao-qi-transfer-synthesis.md, research/checkpoints/315-phase-ao.md, the seven principal records and AGENTS.md. Only the orchestrator runs git (repo identity; no push; handoff/v1/arxiv/ excluded).

## Versions
- Python 3.9.6 (python-flint, pypdf for PDF text extraction); GAP 4.14.0 at ~/opt/gap-4.14.0/gap.
- git HEAD at start: `e7cfdc0`.

## Sources fetched 2026-12-21 (/tmp/ao-src/)
| source | URL | sha256 |
|---|---|---|
| rStation 66 v1 (only version) | https://rstation.ai/api/v1/papers/hodge_conjecture_66/versions/1/download | `dc4eefce062b8c26397997d36bfc03402ab3fdebf787102dad5fe3adfe82992e` |
| rStation 67 v1 | https://rstation.ai/api/v1/papers/hodge_conjecture_67/versions/1/download | `40a39cbd33534bbc1062c6a62509fba4af836337f3c7bd66b91be00619332e41` (matches AK-3) |
| rStation 40 v4 (rs66 ref [4]) | https://rstation.ai/api/v1/papers/hodge_conjecture_40/versions/4/download | `672f115e843a292a09465eb5883aca6fd0bf5403f32faf2670a9c14e937c453f` |
| rStation 56 v1 (rs67 ref [6]) | https://rstation.ai/api/v1/papers/hodge_conjecture_56/versions/1/download | `cc854cda8ea6b9cfa95188c1dc8f1b75a1dbda9766d35fcf3ed2e7cabb7f2133` |
| OpenAI Gale preprint, rev 1581d4c (rs66 ref [5]) | raw.githubusercontent.com/openai/math/1581d4c…/paper.pdf | `3467c8077855a568ec75b4f4c025fa50024cc9944df46346c57fe499fae6c8e8` |

## Blind packets (/tmp/ao-packets/, not committed)
| file | for | content | sha256 |
|---|---|---|---|
| p1-rstation66-thmB.md | AO-1 | rs66 §§1–2 + refs; rs40v4 Thm G, §8.2, §2; OpenAI §§2–3 (PDF text) | `6e5f3deb88f8a9f50e4ca522b639dc74d2ec339acccb0f68a3f01b4b30d362dc` |
| p2-rstation67-thmB.md | AO-2 | rs67 §§1–3, 5–6 + refs; rs66 Thm B statement; rs56 §§7–9 | `4345c53218a34aa3714beac718fb55738b9c467837c49fa593df282e223d1848` |
| p3-ak2-rank15.md | AO-3 | AK-2 note §§1–4 (meta stripped), script, committed .out | `2c68ab3421e3c0777bddaf148e05d5d840d25ca7264a686b90c69b799674c90c` |
All three reviewers are instructed not to open repo files or fetch preprints outside their packet.

## Log
- Packets built and hashed; spawning AO-1, AO-2, AO-3 as flat parallel siblings (no nesting, no git, disjoint outputs).
- AO1Review completed (2m47s) → research/reviews/ao1-rstation66-thmB-blind.md (sha256 1d6ceda9…bf88e). Thm B VALID 0.85; at M = 2 VALID 0.88; repairable gap at (2.3). Reviewer scratch /tmp/ao-rev-1/check.py.
- AO3Review completed (6m8s) → research/reviews/ao3-ak2-rank15-blind.md (sha256 79c11907…c2e). VALID 0.85; single degeneration suffices; script rerun ALL ASSERTIONS PASSED (4m40s).
- AO2Review completed (6m20s) → research/reviews/ao2-rstation67-thmB-blind.md (sha256 a7d2ed96…2a1a4172). Thm B VALID 0.85; application GAP repairable 0.7; all powers GAP citation-level 0.65.
- Synthesis and checkpoint 315 written; records, PROOF_DEPENDENCIES.json, AGENTS.md updated; one commit.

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


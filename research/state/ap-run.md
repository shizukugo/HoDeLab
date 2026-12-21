# Phase AP state · volume-free Q(i) Weil-class proof (AP-1), upstream inputs (AP-2), all-powers chain (AP-3)

**HEURISTIC — run record, not a proof file.** Started 2026-12-21. Synthesis checkpoint: 316.

Only the orchestrator writes this file, research/notes/ap1-qi-weil-volumefree-proof.md, research/notes/ap-qi-volumefree-synthesis.md, research/checkpoints/316-phase-ap.md, PROOF_DEPENDENCIES.json, the seven principal records and AGENTS.md, and runs git (repo identity; no push; handoff/v1/arxiv/ excluded).

## Versions
- Python 3.9.6 (pypdf for PDF text); GAP 4.14.0. git HEAD at start: `55b91f7`.

## Pre-spawn work
- Orchestrator wrote research/notes/ap1-qi-weil-volumefree-proof.md: rStation 66 Thm B at M = 2 with the (2.3) repair (§3), a new determinant → W_K(A) proof via the sum map Y^8 → A, Pontryagin product and an eigenvalue/projection-formula argument for Poincaré duality (§4), AK-2 rank 15 on T5 with the "proper analytic subset" fix (§5), rStation 67 Thm B reproduced (§6).
- New sources fetched 2026-12-21 (/tmp/ap-src/): rStation 3 v3 (https://rstation.ai/api/v1/papers/hodge_conjecture_3/versions/3/download, sha256 `0096484a879c18b959e9cb44be938676f90574939da1244a563781a938e59983`); Milne arXiv:2112.12815v2 PDF (sha256 `2a2c2787168aac00c24cb970bb7966c212b4d0a48f999123dcf94b5f3962c739`). Others reused from Phase AO (/tmp/ao-src/, hashes in ao-run.md).
- rStation 56's bibliography resolves "[16, Cor. 1.11]" as Milne arXiv:2112.12815v2, Cor. 1.11.

## Blind packets (/tmp/ap-packets/, not committed)
| file | for | content | sha256 |
|---|---|---|---|
| p1-qi-weil-volumefree.md | AP-1 | manuscript (review history stripped) + ak2 .out | `74903f859929d9ccf868f70d1bb93bc01135ba4d51aa766505202d223d18638f` |
| p2-upstream-gale-r40.md | AP-2 | Gale intro excerpt + §§2–3; rStation 40 v4 Thm G, §2, §8.2, refs; **plus** rStation 66 Thm B, Lemma 2.1, §2.2 as invocation context (deviation from "only Gale and rStation 40": needed to check hypotheses against their use) | `48c2af7d75816fc052c172ef6f4f419f37f87aebce5212c186183c1e2a6b34c4` |
| p3-allpowers-chain.md | AP-3 | rStation 67 Prop 6.1 + refs; rStation 56 §9 + refs; rStation 3 §5 (Prop 5); Milne §1 (PDF text) | `b7793face8453009810f3087ca19c85300e409236a0cc4385ee17dd4bb74814e` |
All reviewers instructed not to open repo files or prior reviews.

## Log
- Spawning AP-1, AP-2, AP-3 as flat parallel siblings (no nesting, no git, disjoint outputs).

- AP-1 VALID 0.75 conditional (F1 repairable); AP-2 upstream VALID (rStation 40 §2 balance claim false, unused); AP-3 nonsimple all-powers VALID modulo R1–R6, 0.75. Review files: research/reviews/ap{1,2,3}-*-blind.md. Orchestrator appended errata 1–5 to the proof file (F1 resolved from Gale §2/(3.5) convention). Checkpoint 316 written; Phase AQ not started.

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


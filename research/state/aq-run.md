# Phase AQ state · close F1 (AQ-1), all-powers gaps R1–R6 (AQ-2), conditional standalone note (AQ-3)

**HEURISTIC — run record, not a proof file.** Started 2026-12-21. Synthesis checkpoint: 317. git HEAD at start: `3a805ff`.

Orchestrator-only: research/notes/aq3-qi-weil-volumefree-note.md, research/notes/aq-synthesis.md, research/checkpoints/317-phase-aq.md, PROOF_DEPENDENCIES.json, this file, the seven principal records, AGENTS.md, git.

## Sources (/tmp/aq-src/, fetched 2026-12-21)
| source | location | sha256 |
|---|---|---|
| Markman arXiv:2502.03415v2 (96 pp.) | https://arxiv.org/pdf/2502.03415v2 | `6e8cb6eb9c01be0246b085a9489e6b1ffa02e24ead76888cccbfee7af92598c1` |
| rStation 3 v3 (refetched) | rstation API | `0096484a879c18b959e9cb44be938676f90574939da1244a563781a938e59983` |
| Milne arXiv:2112.12815v2 (refetched) | arXiv | `2a2c2787168aac00c24cb970bb7966c212b4d0a48f999123dcf94b5f3962c739` |
| rStation 56 v1, 67 v1, OpenAI Gale | /tmp/ao-src (hashes in ao-run.md) | — |

- rStation 56 eq. (25) located: §9 (rs56.md line ~776), the trace-free Hodge spectra {4/3,−2/3,−2/3}, {−4/3,2/3,2/3} in the "no graph" argument for SL₃² (two-module case of a sextic-field factor). It was in rStation 56 all along; AP-3's packet started at line 858 and missed it.
- Markman's discriminant: defined as det H of the Hermitian form (intro, text lines ~118–132); Lemma 3.1.3 relates it to the oriented plane P of (2.4.5); Thm 1.5.1 proof: "The discriminant of the Hermitian form is −1, by Lemma 3.1.3."

## Packets (/tmp/aq-packets/, not committed)
| file | for | sha256 |
|---|---|---|
| p1-f1-errata.md | AQ-1 | `dfc99dd5e52227bb7ebe7a168629586b361236917ed2ada3c8ee288f682b741b` |
| p2-allpowers-r1-r6.md | AQ-2 | `cb2e91ba56dad611ac70e326f73672b3629d96ff7803a236f79aea2e1a873755` |

Deviations from "ONLY": p1 adds a short definitions block (group, factor, W_K) and quotes F1–F3 so §§3.1/4 are readable; p2 includes all of Milne §1 (Prop 1.6 is needed for R5) and rStation 56 from line 700 (to contain (24)–(25)).

## Log
- Spawning AQ1Review and AQ2Review as flat parallel siblings (no nesting, no git, disjoint outputs).
- AQ-1: F1/F2/F3 VALID; §3.1 GAP (rStation 66 Thm B outside packet); overall GAP 0.75. AQ-2: R3, R4, R5 CLOSED; R1, R2, R6 repairable citations; overall 0.75. Errata 6–7 appended to the AP-1 proof file. AQ-3 note NOT written (condition unmet). Checkpoint 317 written; Phase AR not started.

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


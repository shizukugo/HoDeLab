# Phase AT state · final notes, two confirmations, handoff/v2

**HEURISTIC — run record, not a proof file.** Started 2026-12-21. Checkpoint 320. git HEAD at start: `9b60cc7`.

Orchestrator-only: the three AT notes, handoff/v2/, handoff/v2.zip, research/notes/at-synthesis.md, research/checkpoints/320-phase-at.md, PROOF_DEPENDENCIES.json, this file, principal records, AGENTS.md, git.

## Citation and detail checks (pre-spawn)
| item | result |
|---|---|
| Schmid, Invent. Math. 22 (1973) | PDF https://webhomes.maths.ed.ac.uk/~v1ranick/papers/schmid.pdf (sha256 `26f446e0bb5fbd7635ef5d7962fca30740cc17ee8c3e821a7e3d3fef7c284836`): **(4.9)** = Nilpotent Orbit Theorem, one-variable version; **(4.12)** = Nilpotent Orbit Theorem (several variables). Our 15-variable use correctly cites **(4.12)**. |
| Scharlau, *Quadratic and Hermitian Forms* (Grundlehren 270, 1985) | Ch. 10 "Hermitian Forms over Global Fields", pp. 346–390 (Springer chapter page) contains Landherr's classification; **theorem number not verified** (no access). Cited at chapter level. |
| Birkenhake–Lange (Pontryagin ring) | not accessible; cited as a standard fact without item number. |
| Markman arXiv:2502.03415v2 | verified in PDF text: **Lemma 3.1.3** (discriminant of the Hermitian form from the oriented plane P of (2.4.5)); **Thm 1.5.1**; **Cor. 1.6.1** "The Hodge conjecture holds for abelian fourfolds" (§1.6). |
| "2733" in the AM note | coincidence: §3.4 = 2733 explicit Hurwitz moves on 66 nodes (`am3-q5-components.out` line 87); §4.1 = 2733 fine boundary types (`an5-divisor-boundary.out` line 65). Both values correct. |
| Q(√−5) automorphism merges | none: every count is of B_N-orbits on Ni with no Inn/Aut quotient, each exactly one orbit (`am3-q5-components.out` lines 88, 104–163 for N′ = 11; am3 note line 17). R11 vacuous. |

## Notes written (pre-spawn)
- research/notes/at1-qi-weil-volumefree-note-v2.md (AS-3 F1–F5: explicit left-action conventions, PD_Y Q[G]-linear, self-adjoint ε, proof f_k(v) ∈ im j^*, convention-independence remark; r′ → s; §3.2 local notation s, ℓ, 𝒵, B_D, E, d; Nm; 𝐍; hypersurface 𝒮; δ rank 2q; dependency table rewritten; internal errata pointer removed).
- research/notes/at2-proposition-am-standalone-v2.md (AS-2 fixes 1–6).
- research/notes/at3-qi-allpowers-note.md (R1 centre, R2 S(A), R6, §9.1 type-III repair).

## Packets (/tmp/at-packets/, not committed)
| file | for | sha256 |
|---|---|---|
| at1-qi-step2.md | AT-1: §0, §1 (definitions/conventions), §3.1 (for D(ρ′)), §4 | `3646b4f79d9e66b2e3adb2f2acdf39bea0fb1e7698f57f69a2f38971cd8eeecb` |
| at2-allpowers.md | AT-2: at3 note (review phrases removed); rStation 56 §9.1–9.2; rStation 3 Prop 5 + Step 1; Milne §1 (1.1–1.11); Markman Thm 1.5.1, §1.6 | `fd9b014e43379ec6e8db33ed99429626d32d8f8d876a28c8cb7b1c0a49937e33` |
Deviations: packet 1 also contains §0 and §3.1 (needed to define W_K and D(ρ′)); packet 2 includes §9.2 for R1 context and Milne §1 in full.

## Log
- Spawning AT1Review and AT2Review as flat siblings.
- AT-1 VALID 0.90; AT-2 R1 VALID 0.85, R2 VALID 0.85, §3.1 GAP repairable 0.80 (repaired in at3 after review, not re-reviewed; AT-1 remark editorially strengthened). handoff/v2/ assembled; handoff/v2.zip 38300 bytes sha256 `165c505f92620a3b023fc95aac3f9f429b08604c8f9f72dd5fc955c664307760`, unzip -t OK. Checkpoint 320 written.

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


# Phase AB · read first on restart

**HEURISTIC — AB.0.** Current task: source check of Silaev and Saller. Last completed: none in AB. Next: fetch both records, their citation context and Markman's own statement of the nonsplit case. Open uncertainties: whether either OPEN row survives without the two Zenodo preprints. Files changed since checkpoint 301d: this file.

**HEURISTIC — AB.1 (literature).** Last completed: AB.0, filed `research/literature/ab-sources.md` and `research/checkpoints/302a-ab-sources.md`. Nonsplit row OPEN; quartic row UNVERIFIED-OPEN. Current task: search for explicit $\mathbf Q(\sqrt{-7})$ / $\mathbf Q(\sqrt{-2})$ nonsplit families. Next: design attempts with an exact script if none is found. Open uncertainty: whether any construction in the repo can produce an inert prime in the polarization discriminant. Files changed since 302a: this file.

**HEURISTIC — AB.1 (design).** Last completed: literature search. Found unrefereed rStation papers 151, 175/176, 58, 75: nonsplit families over $\mathbf Q(\sqrt{-2})$ (dimension 18) and $\mathbf Q(\sqrt{-p})$, $p\equiv3\bmod4$ (dimensions $\ge34$), and splitness theorems for cyclic, genus-0 and reflection-group sources; no explicit nonsplit **sixfold** family over either field. Current task: three design attempts with an exact script (cyclic covers; pair/bigonal and double-cover Pryms; $F_{21}$ covers). Next: write the script, run it, commit it. Open uncertainty: Hodge groups of the designed families. Files changed since 302a: this file.

**HEURISTIC — AB.3.** Last completed: AB.1 design attempts; script run and committed (`9dc4ffb`); wrote `research/notes/ab-realize.md`, `research/ideas/backlog.md`, `research/checkpoints/302b-ab-realize.md`. Stop condition 2 applies: no AB.2. Current task: checkpoint 302 with specialist questions and ledger entries. Next: none after 302. Open uncertainties: Hodge groups of the $F_{21}$ sixfolds; exhaustiveness of the literature search. Files changed since 302b: this file.

**HEURISTIC — final, 302.** Run ended at AB.3 under stop condition 2. Last completed: wrote `research/checkpoints/302-phase-ab.md`; appended entries to `RESEARCH_STATE.md`, `VERIFIED_RESULTS.md`, `OPEN_PROBLEMS.md`, `FAILED_APPROACHES.md`, `RESEARCH_ROADMAP.md`, `PROOF_DEPENDENCIES.json`, `BIBLIOGRAPHY.bib`; updated the checkpoint pointer in `AGENTS.md`. Checked: dependency JSON keys unique and new paths present; local links resolve; script reruns with all assertions passing. Next step: none authorized. Open uncertainties: generic Hodge group of the $F_{21}$ sixfolds; exhaustiveness of the literature search; refereeing of M2 and of the platform papers.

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

**HEURISTIC — Phase AB reading of these rules.** “AA.1–AA.4” reads as AB.0–AB.3; the state file is this one; sub-checkpoints are 302a, 302b, …; the final handoff is checkpoint 302. Checkpoint numbering is not reused.

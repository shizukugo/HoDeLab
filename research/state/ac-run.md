# Phase AC · read first on restart

**HEURISTIC — AC.0.** Current task: is the AB.1 splitness obstruction (Lemmas 1–2 of `research/notes/ab-realize.md`) already in refereed literature? Last completed: none in AC; tool check run (result recorded below once read). Next: search refereed sources (van Geemen, Schoen, Markman, lattice theory). Open uncertainties: none yet. Files changed since checkpoint 302: this file.

**HEURISTIC — tool check (serves AC.2).** `command -v` finds no GAP, Sage, Magma, Macaulay2 or PARI/GP; Python has `sympy` and `flint` but no small-groups library. AC.2's group enumeration needs a SmallGroups-type library, so AC.2 will stop at the tool requirement unless one is present. AC.0 and AC.1 do not need it.

**HEURISTIC — AC.1.** Last completed: AC.0 (`research/literature/ac-known.md`, `research/checkpoints/303a-ac-known.md`): not KNOWN. Current task: the AB.1 method only bounds the prime support; for $\mathbf Q(\sqrt{-3})$ the prime 2 is inert, so validation needs the actual lattice determinant. Plan: exact cellular model of the cyclic cover, intersection form via the primal–dual subdivision, determinant of the new-part lattice, then Lemma 1. Self-checks: rank $2g$, unimodular, antisymmetric, $\sigma$ preserves the form. Next: write `research/experiments/ac-validate.py`. Open uncertainty: Silaev's exact exponent vectors. Files changed since 303a: this file.

**HEURISTIC — AC.2.** Last completed: AC.1 gate passed (`research/experiments/ac-validate.py`, commit `f094005`; `research/notes/ac-validate.md`; `research/checkpoints/303b-ac-validate.md`). The intersection form was computed by left push-off through the rotation system, not the primal–dual subdivision planned above (smaller, same checks). Current task: AC.2 needs a library of finite groups with character tables and Schur indices. Bound stated up front: $|G|\le168$. The tool check found no GAP, Sage or Magma, so AC.2 stops here. Files changed since 303b: this file.

**HEURISTIC — final, 303.** Run ended: AC.2 stopped for the missing group library; AC.3 written as `research/checkpoints/303-phase-ac.md`. Appended entries to `RESEARCH_STATE.md`, `VERIFIED_RESULTS.md`, `OPEN_PROBLEMS.md`, `FAILED_APPROACHES.md`, `RESEARCH_ROADMAP.md`, `PROOF_DEPENDENCIES.json`, `BIBLIOGRAPHY.bib`; updated the checkpoint pointer in `AGENTS.md`. Checked: dependency JSON keys unique, new paths present, local links resolve. Next step: none authorized. Open uncertainties: a refereed source for Lemma 1; the AC.2 search itself.

## Resume after 303 (GAP installed)

**HEURISTIC — AC.2 setup.** Current task: toolchain check, then AC.2 with $|G|\le168$. Command `~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ac2-setup.g` printed: `GAPInfo.Version = 4.14.0`; `wedderga version = 4.10.5`; `WedderburnDecompositionInfo(QG)` for `SmallGroup(21,1)` = `[ [ 1, Rationals ], [ 1, CF(3) ], [ 3, NF(7,[ 1, 2, 4 ]) ] ]`; contains `[ 3, NF(7,[1,2,4]) ]`: `true`. Check passed. Python has python-flint 0.6.0 (exact integer matrices). Next: write and run the AC.2 search script. AC.0 and AC.1 are not repeated. Files changed since 303: this file, `research/experiments/gap/ac2-setup.g`.

**HEURISTIC — AC.2 first run aborted (logged).** A first run of `ac2-search.g` used the reserved GAP name `last` (error at the witness step); after renaming, the rerun was too slow (33 min, still at $n=126$, because of 20 000 random tries on every data set with no witness) and was stopped by hand. Its output files were deleted and are not used anywhere. Redesign below; the first run is not counted.

**HEURISTIC — AC.2 redesign (stated before running).** (1) Witness search reduced to 3 000 tries. (2) Each survivor is reduced to its faithful quotient $\bar G=G/\ker\chi$: the $\chi$-part of $H^1(C)$ is pulled back from $C/\ker\chi$ with form multiplied by $|\ker\chi|$, so its $K$-Hermitian determinant changes by a square and the class is the same. (3) A separate script lists every realizable Weil datum for faithful $(\bar G,\chi)$ with $|\bar G|\le168$, with an explicit tuple. (4) The class is computed in Python on the $\chi$-part of $H^1(C)^S$ for a subgroup $S$ with $\dim\rho^S=1$ (this is a $6$-dimensional $K$-space carrying $h_W$ up to a square factor), directly from the rational Hermitian form, with the norm test done by Hilbert symbols.

**HEURISTIC — AC.2 v2 run restarted (logged).** The single-process v2 run reached $n=168$ for $\mathbf Q(\sqrt{-7})$ in 33 min and was stopped to avoid the tool's 60-min job deadline; its files were deleted. The script now takes `FIELDNO` and is run as two parallel processes with no deadline (commands in the script header). `research/experiments/ac2-disc.py` self-test passes: Silaev's $\mathbb Z/6$ family $(1,1,1,3,4,4,5,5)$ gives $\det_KH=-18432$, nonsplit, agreeing with AC.1 ($s=288$, $|\det_KH|=64s$). Next: wait for both runs, then run `ac2-disc.py` on `ac2-reduced-1.txt` and `ac2-reduced-2.txt`.

**HEURISTIC — AC.2 progress.** The $\mathbf Q(\sqrt{-7})$ run finished (exit 0, about 106 min; totals in the last line of `ac2-search-1.out`). A first pass of `ac2-disc.py` on its reductions finished; the remaining records without a subgroup $S$ are exactly the degree-6 characters of Schur index 2 in `SmallGroup(168,21)` and `(168,23)`, which give no Weil sixfold (the minimal factor carries a quaternion algebra over $K$); they will be reported as excluded, not computed. Waiting for the $\mathbf Q(\sqrt{-2})$ run; the final `ac2-disc.py` run will be redone on both files once, so that every reported number comes from one committed run. Open uncertainty: the UNVERIFIED data (positive class count, no witness in 3 000 tries).

**HEURISTIC — AC.2 rerun with an exact filter (logged; supersedes the progress note above).** The $\mathbf Q(\sqrt{-2})$ run was at $n=112$ after 140 min, dominated by random witness searches for data whose classes all lie in a proper normal subgroup (so no generating tuple exists). Added the exact test `NormalClosure(G, classes) = G` before the witness search, counted as `in_proper_normal_subgroup`. Because skipping random tries changes the random stream, both fields are rerun with this version and all previous outputs (including the finished $\mathbf Q(\sqrt{-7})$ run and the first `ac2-disc.py` pass) were deleted. Only the rerun is reported.

**HEURISTIC — final, 303-final.** Run ended after AC.3. Last completed: the $\mathbf Q(\sqrt{-7})$ survivor run (10.7 min, exit 0); the $\mathbf Q(\sqrt{-2})$ per-group survivor run stopped by hand at $|G|=160$ (run time; outputs deleted), replaced for the classes by `ac2-faithful.g` (exit 0); `ac2-disc.py` on both (exit 0); names script; commits `5d6cec9`, `c35893c`; wrote `research/notes/ac2-search.md`, `research/checkpoints/303c-ac2-search.md`, `research/checkpoints/303-final-phase-ac.md`; appended entries to `RESEARCH_STATE.md`, `VERIFIED_RESULTS.md`, `OPEN_PROBLEMS.md`, `FAILED_APPROACHES.md`, `RESEARCH_ROADMAP.md`, `PROOF_DEPENDENCIES.json`; updated the pointer in `AGENTS.md`. Checks: dependency JSON keys unique, new paths present, local links resolve. Next step: none authorized. Open uncertainties: 377 unwitnessed data, branch points in $\ker\rho$, orders above 168, Schur-index-2 factors.

**HEURISTIC — housekeeping after 303-final (user request, no new task).** Moved `research/experiments/gap/ac2-search-1.out.gz` to the repository root as `ac2-search-1.out.gz` with `mv -n`; SHA-256 `f27567bd8f5cd05aeb50363d5936931fa0001841a80ce50f3eb76bc1be660568` is the same before and after, and `gzip -t` passes. Updated the two path references in `research/notes/ac2-search.md` and added a marked line there. Checkpoints 303c and 303-final do not name this file. Git currently shows the old path as deleted and the new file as untracked; not committed.

**HEURISTIC — AC.2 search design, stated before running.** Groups: all `SmallGroup(n,i)` with $n\le168$ and $7\mid n$ (needed for character values generating $\mathbf Q(\sqrt{-7})$) or $8\mid n$ (needed for $\mathbf Q(\sqrt{-2})$). Characters: irreducible $\chi$ whose value field equals $K$; Schur index over $\mathbf Q$ by wedderga's `SchurIndexByCharacter`. Branch data on $\mathbf P^1$: multisets of conjugacy classes, every class acting nontrivially on $\rho$ (a stated restriction: points in $\ker\rho$ are not added), with Chevalley–Weil multiplicity of $\chi$ equal to 6 and $K$-signature $(3,3)$; realized by an explicit generating tuple with product 1 (class-structure count, then random search; a positive count with no witness is reported as UNVERIFIED). Survivor test: an inert prime $p\mid|G|$ such that a $p$-element acts nontrivially on some constituent of the complement, and no normal $p'$-subgroup $N$ lies in the kernel of every complement constituent with $\rho^N=0$.

## Operating rules (appended unchanged from Phase AA, again on resume)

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

**HEURISTIC — Phase AC reading of these rules.** “AA.1–AA.4” reads as AC.0–AC.3; the state file is this one; sub-checkpoints are 303a, 303b, …; the final handoff is checkpoint 303.

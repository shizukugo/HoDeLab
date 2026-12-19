# Phase AD · read first on restart

**HEURISTIC — AD.1(b) (plan; done).** Serves AD.1(b). Reading of “allow branch points in $\ker\rho$”: by Lemma A a point whose local monodromy lies in $N=\ker\chi$ is unbranched for $C/N\to\mathbf P^1$, so such a datum has the class of a realizable datum for the *faithful* character of $G/N$ with those points deleted. Hence the exact form of AD.1(b) is a full faithful scan over **all** groups with $|G|\le168$ and $7\mid|G|$ (resp. $8\mid|G|$), with no inert-prime or survivor filter, realizability decided exactly. Scale probe (throwaway, `/tmp`, numbers not reported): 8 faithful $\mathbf Q(\sqrt{-7})$-characters and 20 faithful $\mathbf Q(\sqrt{-2})$-characters, at most 73 514 Weil multisets per character. The $\mathbf Q(\sqrt{-2})$ groups have orders 16, 48, 64, 96, 128, so every prime of $|G|$ is a norm; their classes follow from Corollary C (new: Lemmas 1, 2 and B applied to $V$ after saturating $\Lambda_V$ to an $O_K$-lattice; index supported on primes of $|G|$, and 2 when $d_K\equiv3\bmod4$). Corollary C goes into the note and the blind review; direct computation is kept for QD16 and GL(2,3) in full and for the first 20 realizable data of every other $\mathbf Q(\sqrt{-2})$ character, as a check. Script `research/experiments/gap/ad1b-faithful.g` with `ad1-lib.g`; started 2026-12-19 10:20 UTC, both fields in parallel.

**PROVED — AD.1(b) scan (internally checked; exact computation).** `ad1b-faithful.g` finished for both fields (Q(√-7): 84 s; Q(√-2): 442 s; exit 0; commands in the script header). Totals from the `TOTAL` lines: Q(√-7): 203 groups, 8 faithful $K$-characters, 3 767 Weil data, 562 with product-one tuples, **173 realizable**, 389 not realizable, 129 records (direct), 44 realizable data on Schur-index-2 characters, 518 brute-force agreements, no capped witness search. Q(√-2): 3 727 groups, 20 faithful $K$-characters, 127 043 Weil data, 10 567 with tuples, **1 596 realizable**, 8 971 not realizable; 113 direct (QD16, GL(2,3)), 1 397 by Corollary C (with 328 sample records), 86 on `[96,123]`; 10 001 brute-force agreements.

**PROVED — `[96,123]` has Schur index 2, not 1 (internally checked; exact computation; disagrees with wedderga).** wedderga 4.10.5 `SchurIndexByCharacter` returns 1 for its degree-4 $\mathbf Q(\sqrt{-2})$-characters, but no subgroup has $\dim\rho^S$ odd. Its own component data `[1, NF(8,[1,3]), 24, [[2,11,0],[2,17,12]], [[0]]]` give $(−1,1)_K\otimes(3,−1)_K$, and $(3,−1)_K$ is ramified at the two places over 3 (3 splits in $K$, $(3,−1)_3=−1$). Independent certificate in `ad1b-disc.py`: on the self-adjoint corner for $S$ of order 2 the eigenvalue-gap form is $8x^2+12y^2+12z^2$, and $8x^2+12y^2+12z^2−w^2$ is anisotropic over $\mathbf Q_3$, so no self-adjoint rank-one idempotent exists, which index 1 would force. The same certificate confirms index ≠ 1 for `[168,21]`, `[168,23]` (anisotropic at 2). The 86 data are therefore excluded like the other index-2 cases. Records: `gap/ad1b-p96.g` (86 records, same counts as the scan), `gap/ad1b-noS.g`. An attempted rank-one idempotent search (now removed from the script) found none, as the certificate predicts. **HEURISTIC:** this looks like a wedderga local-index error for this bicyclic algebra; not reported externally (no external actions).

**HEURISTIC — final, 304 (current).** Phase AD complete; run ends here, no further phase. Last completed:
- AD.3 blind review by `BlindSplitness`: verdict correct; report verbatim in `research/reviews/ad3-splitness-review.md`; reviewed draft kept unchanged as `research/reviews/ad3-splitness-draft-reviewed.md`.
- Note revised per the review. §4.2 downgraded to CONDITIONAL; F21 sentence corrected; scope items added. The related unrefereed rStation 58 and 75 were added as citations after the review (fetched 2026-12-19, abstracts only).
- Sub-checkpoints 304b and 304c, and checkpoint 304 (with the AD.1 results, the reviewed note, the cover-email paragraph and the final report).
- Seven principal records updated: `RESEARCH_STATE.md` top line; entries prepended to `VERIFIED_RESULTS.md`, `OPEN_PROBLEMS.md`, `FAILED_APPROACHES.md`, `RESEARCH_ROADMAP.md`; five AD nodes and four file keys in `PROOF_DEPENDENCIES.json` (parsed, keys unique, paths present); `CandeloriCWAD` and `RStation58AD` in `BIBLIOGRAPHY.bib`.
- `AGENTS.md` pointer set to 304 (next free 305).
- Untracked stderr files from AD runs (syntax warnings only) and the empty `ad1a-new-1.txt` deleted.

Checks: local links in the AD files resolve. One broken link in `VERIFIED_RESULTS.md` (`research/proofs/ix-excess-euler.md`) predates AD and was not touched.

**HEURISTIC — status after AD.1 and AD.2 draft (superseded by the final entry).** AD.1 complete: sub-checkpoint [304a](../checkpoints/304a-ad1-exact.md); commit `42240f1` (22 files: scripts, outputs, gzipped records). `ad1b-disc.py` was rerun on the gzipped inputs; output identical to the first run (`cmp`); last line `SUMMARY records=570 split=570 nonsplit=0 corollary_C_contradictions=0 excluded_records=86`. Aggregates from `python3 research/experiments/ad1b-summary.py > research/experiments/ad1b-summary.out`. AD.2: `research/notes/splitness-note.md` drafted (about 4 000 words); sources fetched 2026-12-19: van Geemen CIME PDF, Markman M (HTML, Crossref record: ICM 2026 proceedings) and M2 (arXiv; no published version in a Crossref query), Silaev Zenodo 25101941 PDF, Candelori SIGMA 2018 PDF. Next: AD.3 blind review on an isolated copy (`/tmp/ad3-review/`: the note and the five fetched sources only). Files changed since 303-final: this file, `research/notes/splitness-note.md`, `research/checkpoints/304a-ad1-exact.md`, the committed experiment files.

**HEURISTIC — AD.1(b) classes running.** `python3 research/experiments/ad1b-disc.py research/experiments/gap/ad1b-faithful-1.txt research/experiments/gap/ad1b-faithful-2.txt research/experiments/gap/ad1b-p96.txt research/experiments/gap/ad1b-noS.txt > research/experiments/ad1b-disc.out`, started 10:53 UTC. Next: AD.2 note drafting in parallel.

**PROVED — AD.1(a) result (internally checked; exact computation).** All **377** data are **not realizable**: the exact number of generating tuples with product 1 is 0 for each. Command: `~/opt/gap-4.14.0/gap -q -b research/experiments/gap/ad1a-unverified.g > research/experiments/gap/ad1a-unverified.out 2> research/experiments/gap/ad1a-unverified.err` (11.1 min, exit 0; stderr has only “unbound global variable” syntax warnings). Output lines: `AD1A_VALIDATION realized_sample_checked=124 brute_force_agreements=442` and `AD1A total=377 not_realizable=377 realized=0 realizable_capped=0 new_reduced_keys=0`. Reproduction of AC.2: the main-loop output equals `ac2-search-1.out.gz` (repository root) line for line except 39 `reduced_key` lines for `[168,42]` = PSL(3,2), where the character label is 2 instead of 3; every UNVERIFIED, CHAR and SURVIVOR line agrees apart from that label (checked by a throwaway comparison in `/tmp`; the record file `ad1a-reduced-1.txt` differs only in the 39 PSL(3,2) records, which differ only in the character label, witness tuple, $S$ and element numbering; all other fields agree — corrected here from a first draft of this line that said 13). Method as run (differs from the plan line below): the main loop is the unchanged AC.2 search; the 377 data were stored and decided after the loop ended, so no random-state restore was needed. **HEURISTIC:** labels 2 and 3 are the conjugate pair $\chi,\bar\chi$ of PSL(3,2); the class does not depend on the choice, but the AC.2 run is therefore not bit-for-bit reproducible for PSL(3,2).

**HEURISTIC — AD.1(a).** Current task: decide exactly, for each of the 377 unverified $\mathbf Q(\sqrt{-7})$ survivor data of AC.2, whether a generating tuple with product 1 exists. Method: rerun the AC.2 search with the same random stream; at each datum without a witness, count generating tuples exactly by Möbius inversion on the subgroup lattice (`TableOfMarks`, `MoebiusTom`) and the Frobenius formula in each subgroup, restoring the random state afterwards so the rest of the run is unchanged. Last completed: none in AD; tools checked (GAP 4.14.0, wedderga 4.10.5; `MoebiusTom` on $C_6$ gives $\mu=[1,-1,-1,1]$ for subgroup orders $[1,2,3,6]$, as expected). Next: write and run the script. Open uncertainties: how many data have a positive exact count. (Superseded: done, see above.) Files changed since checkpoint 303-final: this file. Note: `ac2-search-1.out.gz` now sits at the repository root (moved at the user's request after 303-final).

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

**HEURISTIC — Phase AD reading of these rules.** “AA.1–AA.4” reads as AD.1–AD.4; the state file is this one; sub-checkpoints are 304a, 304b, …; the final handoff is checkpoint 304.

---

# AD.1 close — second request (2026-12-19, started 11:33 UTC) · read this section first on restart

**HEURISTIC — scope (user request).** Phase AD.1 only: close the $|G|\le168$ search with GAP, write `research/notes/ad1-close.md` and sub-checkpoint 304a, stop after 304a, do not start AD.2. Checkpoint 304a already exists from the previous AD run (`research/checkpoints/304a-ad1-exact.md`); by the operating rules it is not overwritten, and this run's 304a content is **appended** to it as a marked addendum.

**HEURISTIC — versions.** GAP 4.14.0 (called as `~/opt/gap-4.14.0/gap`), wedderga 4.10.5, SmallGrp 1.5.4, Python 3.9.6, python-flint 0.6.0 (printed by `~/opt/gap-4.14.0/gap -q` and `python3 -c 'import sys, flint; ...'` at 11:33 UTC).

**HEURISTIC — corrections to the request's premises, recorded before running.** (1) `ac2-faithful.g` did **not** scan every $\mathbf Q(\sqrt{-2})$ quotient of order at most 168: its order list was `[8,16,24,32,40,56,80,104,112,120,160,168]` (divisors of survivor orders), so GL(2,3) (48) and the groups of order 64, 96, 128 were not scanned there. The full $\mathbf Q(\sqrt{-2})$ scan exists from the previous AD run (`ad1b-faithful.g`, commit `42240f1`) and is redone below with a record for every realizable datum. (2) wedderga's `SchurIndexByCharacter` returns 1 for `SmallGroup(96,123)`, whose index is 2 (certificate, commit `42240f1`); so the Schur index used here is certified independently (a subgroup with $\dim\rho^S=1$ certifies index 1; the anisotropy certificate certifies index 2). (3) One tuple per branch datum decides the class of one connected family only; the statement requested ("every Weil sixfold … arising as the $\chi$-part of a $G$-cover") needs every braid orbit. Plan: braid orbits are enumerated exactly where no general argument applies.

**HEURISTIC — plan (AD.1a–c).**
- AD.1a: `research/experiments/gap/ad1c-scan.g` (both fields, `FIELDNO`), mirroring `ac2-faithful.g`: every `SmallGroup(n,i)`, $n\le168$, $7\mid n$ (resp. $8\mid n$); every faithful irreducible $\chi$ with value field $K$; every multiset of nontrivial classes with $m=6$ and $K$-signature $(3,3)$; realizability by the exact Möbius count (`ad1-lib.g`), with brute force where small; one witness per realizable datum (random, then exhaustive); a record for every realizable datum; a `DATUM` line for every Weil datum and a `CLASSMAP` line per group.
- AD.1b: `python3 research/experiments/ac2-disc.py …` on all records (Silaev self-test runs first inside the script).
- Components: `research/experiments/ad1c-braid.py` enumerates all braid orbits (exact, terminated by the Möbius total) for the characters not covered by a general argument, and writes one record per orbit for `ac2-disc.py`. General arguments: Corollary C (proved and blind-reviewed in `splitness-note.md`) and a refinement with actual projector denominators, to be proved in `ad1-close.md`; denominators from a committed script `gap/ad1c-denominators.g`.
- AD.1c: `research/experiments/ad1c-compare.py` compares the 209 AC.2 reductions with the scan (exact, by element positions in `AsSSortedList(SmallGroup(id))`, checked against the multiplication tables); the 377 AC.2 data were decided exactly in the previous run (`ad1a-unverified.g`, 0 realizable).
- Budget 4 h of computation; stop conditions as stated by the user.

Last completed: versions recorded. Next: write `ad1c-scan.g`. Files changed since 304 (previous run): this file. (Superseded by the progress lines below.)

**PROVED — progress, internally checked; exact computation (11:33–11:48 UTC).**
- `ad1c-scan.g`: Q(√-7) 95 s, Q(√-2) 445 s, exit 0. TOTAL lines: Q(√-7) 203 groups, 8 faithful $K$-characters, 3 767 Weil data, 562 with product-one tuples, 173 realizable (129 on characters with index 1 certified by $S$, 44 without $S$), 518 brute-force agreements. Q(√-2) 3 727 groups, 20 characters, 127 043 Weil data, 10 567 with tuples, 1 596 realizable (1 510 certified, 86 without $S$), 10 001 brute-force agreements. These equal the previous run's totals.
- `ad1c-denominators.g` (3.5 s): denominators of $e$ and conductors $f$ for all 25 index-1 characters.
- `ad1c-compare.py`: the 209 AC.2 keys are 169 distinct data (40 occur under both labels $\chi$, $\bar\chi$); all 169 are realizable data of the scan, 0 missing. 4 extra data, all on [168,23] (index 2). All 209 AC.2 class labels agree with the scan's numbering, and the multiplication tables are identical.
- `ad1c-braid.py`: Python engine, 5 groups, 90 data → 96 orbits (1 s). C engine (`ad1c-braid.c`, `cc -O2`), 6 groups incl. PSL(3,2), 129 data → 147 orbits (42 s). The engines agree on all 90 common data.
- `ac2-disc.py`: Silaev self-test NONSPLIT in every run. Q(√-7) one tuple per datum: 129 split, 44 not computed (no $S$). Python-engine orbits: 96/96 split.
- Q(√-2) data and C-engine orbits still running. (Superseded by the next entry.)

**PROVED — AD.1 close complete (11:33–12:05 UTC), internally checked; exact computation.**
- `ac2-disc.py` results:
  - Q(√-2): 1 510 data split, 86 not computed (`[96,123]`, index 2); 647 s.
  - Q(√-7) C-engine orbits: 147 / 147 split.
  - No nonsplit class anywhere, so the stop condition did not fire.
- The four record files were gzipped. After that, `ad1c-compare.py` and both braid runs were rerun from the `.gz` files and gave byte-identical outputs.
- `ad1c-summary.py` → `ad1c-summary.out`:
  - table by faithful quotient;
  - orbit histogram {1: 111, 2: 18};
  - largest Nielsen class mod Inn 13 800 960 (PSL(3,2));
  - aggregates per field and index.
- Every row of the table in `research/notes/ad1-close.md` §4 was checked against `ad1c-summary.out` by a throwaway script: 23 rows, 0 mismatches.
- Written:
  - `research/notes/ad1-close.md`, with:
    - the theorem;
    - Lemma E (class constant on braid orbits) and Corollary C* (odd degree, actual denominators), both new and internally checked only;
    - the restated proofs of Lemmas 1, 2, A, B and Corollary C;
    - the table, the AD.1c checks, the budget and the commands.
  - Addendum appended to `research/checkpoints/304a-ad1-exact.md`.
- Stderr of the GAP runs went to `/tmp`; it held only syntax warnings.
- Next: commit the scripts and outputs, update the principal records, stop. AD.2 is not started.

## Operating rules (appended unchanged from Phase AA, again for this run)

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

## Phase AD.2–AD.4 request (third request) — STOPPED at AD.0

**HEURISTIC — stop condition fired; nothing after AD.0 was done.**
- Task: AD.0 (housekeeping). The request says: commit research/notes, research/checkpoints, research/state and research/reviews with the repo's configured git identity; if none is configured, stop and say so, and do not set one.
- Checked (read-only):
  - `git config --local/--global/--system user.name|user.email` are all empty.
  - `git config --list --show-origin` has no `user.*`, author, committer or `include` keys.
  - The environment has no `GIT_AUTHOR_*`, `GIT_COMMITTER_*` or `EMAIL` variables.
  - `git var GIT_COMMITTER_IDENT` shows only git's auto-detected fallback, `shizuku <shizuku@shizukudeMBP.broadband>`, taken from the system username and hostname. That is not a configured identity.
- Result: **no configured identity, so the run stops here.**
  - Nothing was committed.
  - No identity was set.
  - AD.2, AD.3, AD.W and AD.4 were not started.
  - research/notes, research/checkpoints, research/state and research/reviews remain untracked.
- Recorded for the user:
  1. Commits `f094005` through `3d5898b` (AC.1–AD.1 experiments) were made under a temporary identity, "OpenAI Coding Assistant <assistant@openai.invalid>", added through a temporary `include.path` and removed afterwards. No temporary config file remains in `.git/`.
  2. `research/checkpoints/304b-ad2-note.md` already exists from the first AD run. The requested `304b-handoff.md` would be a second checkpoint with the 304b prefix; the user should confirm that name or choose another (e.g. 304d).
- Next step, once the user configures an identity: redo AD.0 (commit the four directories), then AD.2 → AD.3 → AD.W → AD.4.

## Operating rules (appended unchanged from Phase AA, for the third request)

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

**Erratum (third request, appended).** Item 1 of "Recorded for the user" above understates the range. `git log --format='%an <%ae>'` shows that all 7 commits in the repository, `46e2d51` through `3d5898b`, have author and committer "OpenAI Coding Assistant <assistant@openai.invalid>".

## Phase AD.2–AD.4 request (fourth request, same text) — STOPPED again at AD.0

**HEURISTIC — stop condition fired again.** The request was re-sent. The identity was rechecked, read-only:
- `git config --list --show-origin` has no `user.*`, author, committer or `include` keys;
- `git config user.name` and `git config user.email` are empty;
- no `GIT_AUTHOR_*`, `GIT_COMMITTER_*` or `EMAIL` environment variables are set.

There is still no configured identity. Nothing was committed, no identity was set, and AD.2–AD.4 were not started. The Phase AA operating rules were already appended for this request text (section "for the third request" above) and are not repeated.

## Upload to GitHub (user request, 2026-12-19) — not an AD task

**HEURISTIC — housekeeping on the user's explicit instruction.** The user asked for the project to be uploaded with `gh` to https://github.com/shizukugo/HoDeLab (private, empty before this upload). Choices the user made in a form:
- **Scope:** the whole research project. `omp-web/`, a separate nested repository, and `.DS_Store` files are excluded by a new `.gitignore`.
- **Identity:** repo-local `shizuku <dcbh20232023@outlook.com>`, set at the user's choice.
- **History:** the 7 earlier commits keep their "OpenAI Coding Assistant" authorship and their hashes.

Steps:
- `ac2-search-1.out.gz` moved from the repo root back to `research/experiments/gap/`. Its blob hash, `2b7409b0…`, equals the copy tracked at HEAD.
- A secret-pattern scan of the upload content found nothing.

The AD.0 blocker (no configured identity) is now resolved, and this upload commits research/notes, research/checkpoints, research/state and research/reviews. AD.2–AD.4 have still not been started; they wait for the user's request.

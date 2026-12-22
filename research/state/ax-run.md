# Phase AX state · Q(√−2) descent classes of rStation 115 (G₃₁·μ₈, W(E₈)·μ₈, ⟨W(F₄), φ/√2⟩·μ₄); blind review of rStation 66 at M = 6 (E3)

**HEURISTIC — run record, not a proof file.** Started 2026-12-22. Checkpoint 324. git HEAD at start: `c691ff2` (working tree clean apart from the untracked `handoff/v1/arxiv/`, which stays untracked).

Orchestrator-only files: this file, PROOF_DEPENDENCIES.json, research/checkpoints/324-phase-ax.md, research/notes/ax-q2-descent-synthesis.md, research/ideas/backlog.md, the seven principal records, AGENTS.md, git. Only the orchestrator runs git (repo-local identity `shizuku`; no push).

## Versions
- Python 3.9.6 (Fraction/integer arithmetic), python-flint 0.6.0, sympy 1.14.0, pypdf (PDF text extraction only).
- GAP 4.14.0 at `~/opt/gap-4.14.0/gap` (CTblLib loads).

## Scope (from the request and the Phase AX recommendation, aw-new-frontier-synthesis.md §5)
- [AX-1] Sub-agent 1: Hurwitz components and Theorem A (B2/B1) certificates for the three rStation 115 Thm 3 descent classes over Q(√−2): (d) G₃₁·μ₈, (e) W(E₈)·μ₈, (f) ⟨W(F₄), φ/√2⟩·μ₄. Outputs `research/experiments/ax1-*.py/.out`, `research/notes/ax1-*.md`.
- [AX-2] Sub-agent 2: exact split / nonsplit discriminant analysis of the balanced members of the same three classes. Outputs `research/experiments/ax2-*.py/.out`, `research/notes/ax2-*.md`.
- [AX-3] Sub-agent 3: secondary referee task — blind review of rStation 66 (Thm B, Cor. 2.2) at M = 6 for the E3 datum and the at1 chain over Q(√−3) (aw3 R1/R4/R5), from the isolated folder `/tmp/ax-referee/`. Output `research/reviews/ax3-*.md`.
- [AX-4] Orchestrator: rerun every AX script (exact arithmetic, byte-reproducibility), synthesis, checkpoint 324, records + PROOF_DEPENDENCIES.json, one local commit, STOP. Phase AY is not started.

## Sources fetched 2026-12-22 by the orchestrator (/tmp/ax-src/, not committed)
| source | URL | sha256 |
|---|---|---|
| rStation 115 v1 | https://rstation.ai/api/v1/papers/hodge_conjecture_115/versions/1/download | `e9dfd815013de17229eabf776a78b4c7c22ac5b680678b6b36c3cdd10a310809` (= AW-1 record) |
| rStation 115 v1 supplement (zip; `certs/` incl. g31mu8.g, e8mu8.g, e8wit*.g, f4norm_sieve.g, f4surv.g) | https://rstation.ai/api/v1/papers/hodge_conjecture_115/versions/1/supplement | `5064d8d600804a9de6a27e742a52a82317ca26c7f1ded2c8edf5ee63aa0dee6c` |
| rStation 75 v2 | https://rstation.ai/api/v1/papers/hodge_conjecture_75/versions/2/download | `662728c0afc28d500c37c82e4e9e6c1cde96bd77445e7724539682abea511d47` (= AW-1 record) |
| rStation 66 v1 | https://rstation.ai/api/v1/papers/hodge_conjecture_66/versions/1/download | `dc4eefce062b8c26397997d36bfc03402ab3fdebf787102dad5fe3adfe82992e` (= AO record) |
| rStation 67 v1 | https://rstation.ai/api/v1/papers/hodge_conjecture_67/versions/1/download | `40a39cbd33534bbc1062c6a62509fba4af836337f3c7bd66b91be00619332e41` (= AO record) |
| rStation 40 v4 | https://rstation.ai/api/v1/papers/hodge_conjecture_40/versions/4/download | `672f115e843a292a09465eb5883aca6fd0bf5403f32faf2670a9c14e937c453f` (= AO record) |
| OpenAI Gale preprint, rev 1581d4c | https://raw.githubusercontent.com/openai/math/1581d4cbdd69a0faf34b2089614fe2a814316a6a/preprints/Abelian-covers-Gale-correspondences-and-the-Hodge-conjecture-for-powers-October-6-2026/paper.pdf | `3467c8077855a568ec75b4f4c025fa50024cc9944df46346c57fe499fae6c8e8` (= AO record); pypdf text `31a5b93b…8edc7b` |
| Gordon, survey of HC for abelian varieties, arXiv:alg-geom/9709030v1 | https://arxiv.org/pdf/alg-geom/9709030 | `f04823bac26aa44cf962d2b2edb02cea58606165cf17f71fe40a1ebbf837539b`; pypdf text `be8e92a6…7820dc` |

## Blind packet (/tmp/ax-referee/, not committed)
| file | sha256 |
|---|---|
| 00-README.md (task, claims C1–C3 = aw3 R1/R4/R5, minimum checks, isolation rules) | `fb271ce4e2d24420422f03116af8266e9d91bd2a1613275d07be4848920ce33e` |
| author/at1-note.md (at1 v2 with its status line removed; nothing else changed) | `1dc846830bdff0366d6d500293995de341ac28b71879dcbac531e023153eb014` |
| author/aw3-note.md (verbatim copy) | `422eeedabf8330b388db06aaf274418d073a680723e68e7636f4c10293a7dbc1` |
| author/aw3-transfer-and-geometric.py / .out (verbatim) | `e598d0d8…4df98` / `e6a1a39a…cbfab` |
| sources/ r66v1.md, r67v1.md, r40v4.md, gale.pdf/.txt, gordon.pdf/.txt | as in the source table |
No prior review of rStation 66 (AO-1, AP-2) and no verdict line is in the packet.

## Log
- [AX-4] State file created; sources fetched and hash-checked (all previously recorded hashes reproduced); blind packet built and hashed.
- [AX-1, AX-2, AX-3] Spawning AX1Components, AX2Discriminant, AX3Referee as flat parallel siblings (no nesting, no git, disjoint outputs).
- [AX-3] AX3Referee completed (14m28s) → research/reviews/ax3-rstation66-m6-e3-blind.md (sha256 `00548549…f66ed2`, 329 lines). C1 (aw3 R1) VALID for M ∣ 8 or 12, conditional on rStation 66 Thm B, wording GAP (false for general M > 2), 0.85; C2 (R4, E3 datum, rank 15) VALID, independent reimplementation, 0.95; C3 (R5) VALID as a conditional deduction after two trivial repairs (λ = 2+√−3 in at1 Prop 4.1 Step 3; E′ = d·E + E(√−d·, √−d·) in at1 §6 / rStation 67 §1), condition list incomplete (Gale preprint, rStation 40 v4 omitted), 0.75. Isolation statement present; reviewer scratch in /tmp/ax-referee/scratch/ (ax3-e3-indep.py `607ee65a…`, ax3-fermat-misc.py `ebdb1673…`; author script rerun byte-identical, 159.6 s).
- [AX-2] AX2Discriminant completed (51m42s) → research/notes/ax2-q2-descent-discriminants.md (442 lines), research/experiments/ax2-q2-descent-discriminants.py (`c4f95a54…5033cd`) / .out (933 lines, `eb9d0212…92a07a`). Result: discriminant of balanced (d)/(e)/(f) members UNDETERMINED over K but restricted — F-level class [δ_F] trivial for every tuple on every component (Theorem 4, PROVED via an integral lemma, unreviewed; 42/42 witnesses COMPUTED); comparison Lemma 2 (pointwise, any source dimension) ⇒ a descended δ_K lies in ker(res) = split or S ⊂ {2} ∪ {q ≡ 5 mod 8}; with Prop. 5 (inert q ∤ |G| never in S(δ_K)): S(δ_K) ⊂ {2} ∪ {q ≡ 5 mod 8, q ∣ |G|} (Theorem 6). Classes involving q ≡ 7 mod 8 excluded; [5], [13], … open. No discriminant obstruction to descent fires. Validation: G_F split (agrees with rStation 75 Thm C); Q(i) W(E8)·μ4 order-12 data give δ = 3 (agrees with AJ-3 F5).
- [AX-4] Orchestrator rerun of ax2 (two parallel runs, one with PYTHONHASHSEED=987): exit 0 both, ~87 s user each, both byte-identical to the committed .out, last line `ALL ASSERTIONS PASSED`. Float grep: no `float(`, `math.`, numpy, cmath, Decimal; the only `/` on a numeric value is Fraction/int (line 260), exact; timings are integer ms on stderr.
- [AX-4] Appended a marked "Orchestrator erratum (Phase AX)" to research/notes/aw3-transfer-and-geometric.md recording the AX-3 findings (R1 wording restricted to M ∣ 8 or 12; two trivial repairs for the Q(√−3) transport of at1; incomplete condition list; novelty). Text above it unchanged.
- [AX-1] AX1Components completed (1h47m) → research/notes/ax1-q2-descent-components.md (313 lines); scripts ax1-q2-certificates.py (`4e4df778…`), ax1-f-f4mu4.py (`80cb564d…`), ax1-d-g31mu8.py (`bd743baa…`, run per configuration) with 11 outputs (hashes in ax1 §9). Results: Table 1 (d)/(e)/(f) reproduced exactly (AGREE); 42 witnesses certified (B2); (f) exactly one component (Theorem F) and certified; (d) all 9 configurations: finite set meeting every component (fibre method over G″/O₂(G″) ≅ S6; upper bounds 18; 150, 38, 16, 10; 16, 8, 19, 4), all 279 representatives certified; (e) components OPEN. Proposition AX (CONDITIONAL, unreviewed): (f) and (d)(II)/(III) no (H3) source; (d)(I) no maximal source. AM-2 pair-free method fails for G31 (PF₆ ≠ ∅). No DL24/LR16 used or fetched.
- [AX-4] First orchestrator rerun attempt of ax1 was launched with a 60 s tool deadline by mistake; killed after ~2 min and outputs discarded (logged, not a script failure). Relaunched: all 11 ax1 runs in parallel with PYTHONHASHSEED=4242: exit 0, wall 35–717 s, every output byte-identical to the committed .out, last lines `ALL ASSERTIONS PASSED`. Float grep: ax1 scripts use floating point only for stderr timings (`time.time()`); embedded GAP code exact. Cross-check AX-1 vs AX-2 class data: class sizes/centralizer orders agree for every (d), (e), (f) special class.
- [AX-4] Synthesis research/notes/ax-q2-descent-synthesis.md written.
- [AX-4] Checkpoint research/checkpoints/324-phase-ax.md written (with "Unverified / pending" and "Next objective" sections). Records updated: RESEARCH_STATE.md (top line), VERIFIED_RESULTS.md, OPEN_PROBLEMS.md, FAILED_APPROACHES.md, RESEARCH_ROADMAP.md (324 entries), BIBLIOGRAPHY.bib (324 block: re-fetches, rStation115Supplement, two Wikipedia pages used by AX-2), PROOF_DEPENDENCIES.json (6 file keys, 11 AX nodes; JSON validated, all needs resolve), AGENTS.md (pointer → 324, next free 325+), research/ideas/backlog.md (6 AX ideas). Claim-discipline re-read: the state line was tightened to mark the discriminant theorem "PROVED, unreviewed".
- [AX-4] Files changed since checkpoint 323: the AX files above (3 notes, 1 review, 4 scripts + 12 outputs, synthesis, checkpoint, this file), the erratum appended to aw3-transfer-and-geometric.md, the seven principal records, AGENTS.md, research/ideas/backlog.md. One local commit with the repo identity (no push; handoff/v1/arxiv/ left untracked). STOP: Phase AY not started.

## Git rule (AD.0, kept)
Commit research/notes, research/checkpoints, research/state, research/reviews and the scripts with the repo's configured identity. Do not push (no external actions). `handoff/v1/arxiv/` stays untracked.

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

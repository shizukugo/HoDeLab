# Phase AY state · blind reviews with independent reimplementations of AX-1 (Proposition AX) and AX-2 (Theorem 6, inert-prime screen); class (e) W(E₈)·μ₈ components

**HEURISTIC — run record, not a proof file.** Started 2026-12-22. Checkpoint 325. git HEAD at start: `3e51ddc` (working tree clean apart from the untracked `handoff/v1/arxiv/`, which stays out of every commit).

Orchestrator-only files: this file, PROOF_DEPENDENCIES.json, research/checkpoints/325-phase-ay.md, research/notes/ay-q2-synthesis.md, research/ideas/backlog.md, the seven principal records, AGENTS.md, git. Only the orchestrator runs git (repo-local identity `shizuku`; no push).

## Versions
- Python 3.9.6, python-flint 0.6.0, sympy 1.14.0; GAP 4.14.0 at `~/opt/gap-4.14.0/gap` (CTblLib loads).

## Scope (from the request)
- [AY-1] Sub-agent 1 (blind referee + independent reimplementation) on AX-1: (f) one component + certificate (ax1 §4.2), the (d) finite-set covering argument for all 9 configurations (§4.3), Proposition AX and its scope (§6). Outputs `research/experiments/ay1-ax1-reimpl.py/.out`, `research/reviews/ay1-ax1-components-blind.md`. Packet 1 only.
- [AY-2] Sub-agent 2 (blind referee + independent reimplementation) on AX-2: Theorem 6, the integral inert-prime screen (Props. 3, 5), the validation checks. Outputs `research/experiments/ay2-ax2-reimpl.py/.out`, `research/reviews/ay2-ax2-discriminants-blind.md`. Packet 2 only.
- [AY-3] Sub-agent 3 (research worker): class (e) W(E₈)·μ₈, all Table-1 configurations — Douvropoulos–Lewis Thm 18 from the primary source, a finite set meeting every component, Theorem A certificates on every representative; Specialist Question 4 of checkpoint 324 if feasible. Outputs `research/experiments/ay3-e-we8mu8-components.py/.out`, `research/notes/ay3-e-we8mu8-components.md`.
- [AY-4] Orchestrator: rerun the three scripts (exit 0, assertions, no floating point, byte-identical outputs); synthesis `research/notes/ay-q2-synthesis.md`; checkpoint 325; records, PROOF_DEPENDENCIES.json, AGENTS.md (next free 326); one local commit; STOP (Phase AZ not started).

Note: the request names `research/notes/ax2-q2-discriminants.md`; the file in the repository is `research/notes/ax2-q2-descent-discriminants.md` (committed in `3e51ddc`). Packet 2 uses that file.

## Blind packets (/tmp/ay-packets/, not committed)
Built 2026-12-22 by the orchestrator from committed files (source sha256: ax1 note `745518f6…5e075984`, ax2 note `e573df12…73873fd2`, at2 note `6532d7e4…75cb5`, rStation 115 v1 `e9dfd815…10809`). Packet-building script and redaction log kept outside the packets in `/tmp/ay-orch/` (so the reviewers cannot see removed text).

| file | content | sha256 |
|---|---|---|
| packet1/00-README.md | task, minimum checks, reimplementation requirements, isolation rules, output structure | `22caac4368bc75ab46b60c44ad610a365c1e538489b5034489101705a6cd2bf9` |
| packet1/ax1-note.md | ax1-q2-descent-components.md stripped (see redactions) | `cdf6ebfe37f685a8219176ad4eeb6543487d5af948d6e33921f41e82ff77b4fe` |
| packet1/theoremA-propAM.md | at2 §1, §2 (Theorem A v2, B1 corrected scope, B2), §3.5 (Corollary C); review verdicts, confidences, status and provenance removed | `d00d99983eff1fa7a7214d6006c6c579fbdc048df849169e7eb10584a49c0b85` |
| packet1/r115-excerpt.md | rStation 115 v1 verbatim lines 1, 3, 6–7, 11, 24, 28, 30, 32–35, 37, 39, 54–57, 59, 65, 67, 72, 180, 182–183, 190–192, 198–199, 204, 206–209 ((d), (f)) | `a443120144edc4608c9ec1f14b71262ca9e36df7dfc918a892d93c8b531f2c0c` |
| packet2/00-README.md | task, minimum checks, reimplementation requirements, isolation rules, output structure | `99c89bd0805085ce0f886657d7e7d7ce351ed907240cbcc6bee1f169fa38f6bc` |
| packet2/ax2-note.md | ax2-q2-descent-discriminants.md stripped (see redactions) | `6f6729de96a8a0341cb0e4827c62909825e8b0533d323bd947e4f1cd8f12051d` |
| packet2/r115-excerpt.md | as packet 1 plus lines 29, 178, 193–196 ((e)) | `8d81ef8e90a35cdbdb073140f0f62a1fccaf7a2ffd2b82cc530ca72c690ac56c` |

Neither packet contains any AX script or output, any prior review, or any record file. Reviewers are instructed not to open any repository file and not to fetch rstation.ai, zenodo.org, hexagonmath.org or github.com/openai pages.

**Redactions (45, all asserted to match exactly once).**
- ax1 note: worker/date line; status sentences ("Internal, unreviewed … two identical runs … has had no review"); §1 review-history clause about the AM-2 cocycle model (kept: "Item 5 … is inherited from AM-2 rather than re-derived"); §6 (C2) review history (replaced by a pointer to `theoremA-propAM.md`); "(handled by another agent)"; §9 reproduction manifest; §10 provenance paths/hashes (replaced by packet pointers); §11 ideas for backlog.
- at2 extract: Proposition AM status/provenance; AM′ review-status bullets; provenance sentence of §2; every "Review: …" line and review confidence; review attributions of the B1 counterexample; "Effect on Proposition AM" history; erratum/repair labels (R1, R3, R7, R9; erratum 7) neutralized; §0.3 pointers.
- ax2 note: worker/date line; status paragraph; §4 review-history clause; two references to the other worker; "(§5 of the task)"; §10 reproduction manifest; §11 orchestrator paths/hashes and the project-file list; §12 ideas for backlog.

## Log
- [AY-4] State file created; packets built, hashed and isolated from the build files.
- [AY-1, AY-2, AY-3] Spawned AY1Referee (packet 1 only), AY2Referee (packet 2 only), AY3Ecomponents (research worker, repo read access) as flat parallel siblings: no nesting, no git, disjoint outputs, ≤ 4 concurrent processes each.
- [AY-2] AY2Referee completed (53m24s) → research/reviews/ay2-ax2-discriminants-blind.md (433 lines), research/experiments/ay2-ax2-reimpl.py (`ccff9fc0…4dbaa`, 2558 lines) / .out (210 lines, `4654343f…6de5a`). Verdicts: Theorem 6 VALID 0.85 (conditions: genus-0 (S1)–(S3), (H2) assumed, Table-1 configuration CLAIMED — for (e) the order-divides-24 restriction is genuinely used; standard topology not fetched); Proposition 3 VALID 0.9 (direct mod-𝔏 test at ℓ = 7, 23: 88 reductions; control at ℓ = 3 shows hypothesis (a) is needed); Proposition 5 VALID 0.87; Lemma 2 VALID 0.85; Prop. 1 VALID 0.95/0.92; Theorem 4 VALID 0.9; validations V1–V3 VALID. Repairable GAPs: L219 "H₀(a,a) ∈ {1,2}" false for the 32 G₃₁ roots of norm 4 (unused); L328 "primes ≡ 7 mod 8 never occur" overstated (only even valuation is forced); §8 "b" undefined. No FALSE item. Independent cup-product formula validated (unimodular on 7 curves, signatures on 60 rank-one systems). Isolation statement present; fetched lecture notes logged (Assing CFT notes, Bristol Hilbert-symbol handout, Lassueur modular rep notes, IAS exercises).
- [AY-4] Orchestrator rerun of ay2 (PYTHONHASHSEED=31337): exit 0, 161 s wall, byte-identical to the committed .out, last line `ALL ASSERTIONS PASSED`. Float grep: no float(/math./numpy/Decimal; timings to stderr; one seeded coin flip `rng.random() < 0.5` chooses the direction of random Hurwitz moves in the witness scramble (line 1622) — a deterministic pseudo-random selection, not a mathematical quantity; all mathematics exact.
- [AY-1] AY1Referee completed (1h4m) → research/reviews/ay1-ax1-components-blind.md (269 lines), research/experiments/ay1-ax1-reimpl.py (`03d30d03…a58f`, 1709 lines) / .out (220 lines, `f736293b…8b74`). Verdicts: Theorem F VALID 0.92; (d) covering argument (D1–D4 + fibre enumeration, all 9 configurations) VALID 0.90 — re-established with an independent covering set of 24 tuples (5; 2, 3, 3, 1; 2, 1, 6, 1), all generating and B2-certified; Proposition AX parts 1/2/3 VALID, CONDITIONAL on (C1)–(C2), 0.88/0.87/0.87; scope statements accurate. GAPs (repairable, inessential, withheld artefacts): AX-1's upper bounds U and its 279 certified tuples/τ tables cannot be reproduced (superseded by the reviewer's certified set). New (PROVED + COMPUTED by the reviewer, unreviewed): (d)(II) c = (180; 0₂,¼,¾), (d)(III) L′ = (2880; 0,¼,½,¾) and (d)(III) L′ = (720; 0,⅜,½,⅝) have exactly one Hurwitz component (covering set of size 1); bounds for the other six: ≤ 5, 2, 3, 3, 2, 6. L3 proved independently. No web fetch; isolation statement present.
- [AY-4] Orchestrator rerun of ay1 (PYTHONHASHSEED=27182): exit 0, 226 s wall, byte-identical to the committed .out, last line `ALL ASSERTIONS PASSED`. Float grep: no float(/math./cmath/Decimal/random(); numpy is used only for integer index arrays (int16/int32/int64/bool; largest key deg⁴ = 480⁴ < 2⁶³, pair-free codes ≤ 24⁵), so no floating point and no overflow; timings to stderr.
- [AY-3] AY3Ecomponents completed (1h48m) → research/notes/ay3-e-we8mu8-components.md (306 lines), research/experiments/ay3-e-we8mu8-components.py (`384ae7ee…526fe3`, 982 lines) / .out (226 lines, `633908b7…ddb31`). DL24 (EJC PDF sha256 `5c971d74…0ef8`, = AM record) and LR16 (arXiv PDF `a95dba74…a2a0`) fetched and quoted. Results (PROVED + COMPUTED + CITED, unreviewed, single implementation, CONDITIONAL): (e)(I) and each of the eight (e)(III) configurations have exactly ONE Hurwitz component, certified (14 B2 certificates in all, no failure); (e)(II) both configurations OPEN (over one anchor pair: 185 resp. 260 triple classes undecided, x elliptic non-quasi-Coxeter). DL24 Thm 18 alone does not settle (e)(I) (it fixes x; B₁₂ moves the L-points; 10 756 of 39 248 pair classes have x not pqC); the proof uses DL24 Lemma 2, Lemma 4 (= LR16 Cor. 1.4), Prop. 6, Prop. 8 via a good-pair node lemma, a pair graph and escape criteria. Q4 (q = 5): U-lattices absolutely irreducible mod a prime above 5 for (d), (e) (COMPUTED), (C2) for V PROVED, (C1) reduced to a Mackey condition; existence of a [5]-producing cover OPEN.
- [AY-4] Orchestrator rerun of ay3 (PYTHONHASHSEED=16180): exit 0, 579 s wall, byte-identical to the committed .out, last line `ALL ASSERTIONS PASSED`. Float grep: no float(/math./cmath/Decimal/random(); numpy only for integer root-permutation arrays (uint8 for 240 roots, int64/uint64 keys); no true division in Python code; embedded GAP uses integers, GF(5)/GF(25) and cyclotomics (Sqrt(2) in GAP is the exact cyclotomic); timings to stderr.
- [AY-4] Appended a marked "Orchestrator erratum (Phase AY)" to research/notes/ax2-q2-descent-discriminants.md recording AY-2's three repairable gaps and the review's scope statement (text above it unchanged). No erratum to the ax1 note: AY-1 found no error, only two withheld-artefact GAPs.
- [AY-4] Synthesis research/notes/ay-q2-synthesis.md and checkpoint research/checkpoints/325-phase-ay.md (with "Unverified / pending" and "Next objective") written. Records updated: RESEARCH_STATE.md (top line), VERIFIED_RESULTS.md, OPEN_PROBLEMS.md, FAILED_APPROACHES.md, RESEARCH_ROADMAP.md (325 entries), BIBLIOGRAPHY.bib (325 block: DL24/LR16 re-fetch record, four lecture notes fetched by AY-2), PROOF_DEPENDENCIES.json (9 file keys, 10 AY nodes; parsed with a duplicate-key hook: no duplicate keys; every `file` and `needs` link in the whole file resolves; all AX/AY files exist), AGENTS.md (pointer → 325, next free 326+), research/ideas/backlog.md (5 AY ideas). Claim-discipline re-read: the state line's conditions were made explicit (Theorem A v2; genus-0, (H2) for Theorem 6).
- [AY-4] Files changed since checkpoint 324: 2 reviews, 1 note, 3 scripts + 3 outputs, synthesis, checkpoint, this file; erratum appended to the ax2 note; the seven principal records; AGENTS.md; research/ideas/backlog.md. One local commit with the repo identity (no push; handoff/v1/arxiv/ left out). STOP: Phase AZ not started.

## Git rule (AD.0, kept)
Commit research/notes, research/checkpoints, research/state, research/reviews and the scripts with the repo's configured identity. Do not push unless asked (no external actions). `handoff/v1/arxiv/` stays out of every commit.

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

# Phase BA state · finalize and package the Q(√−2) rStation 115 descent arc: blind review of AZ-2 (e)(II), blind review of the standalone Q(√−2) note, handoff/v3

**HEURISTIC — run record, not a proof file.** Started 2026-12-23. Checkpoint 327. git HEAD at start: `f07cc45` (working tree clean apart from the untracked `handoff/v1/arxiv/`, which stays out of every commit).

Orchestrator-only files:
- this file;
- PROOF_DEPENDENCIES.json;
- research/checkpoints/327-phase-ba.md;
- research/notes/ba-q2-final-synthesis.md;
- the update of the standalone Q(√−2) note (a clean v2 if the edits are substantial);
- handoff/v3/ and handoff/v3.zip;
- research/ideas/backlog.md;
- the seven principal records and AGENTS.md;
- git.

Only the orchestrator runs git, with the repo-local identity `shizuku <dcbh20232023@outlook.com>` and no push.

## Versions
- Software: Python 3.9.6, numpy 2.0.2, python-flint 0.6.0, sympy 1.14.0, pypdf 6.21.4; GAP 4.14.0 at `~/opt/gap-4.14.0/gap`; scipy not installed.
- Machine: 12 cores, 24 GiB RAM.
- Limits: BA-1 ≤ 8 processes and ≤ 12 GB; BA-2 is a reading task.

## Scope (from the request)
- **[BA-1] Sub-agent 1** (blind referee + independent reimplementation) on AZ-2, the two (e)(II) configurations of W(E₈)·μ₈. It checks:
  - the reduction of the c-fibres to the 54 W-classes of x′ = (L₁L₂)⁻¹;
  - the reflection-subgroup search for elliptic non-quasi-Coxeter blocks;
  - the pair-level escapes for the stuck triples (1718 / 3108);
  - the six rules for the 5184 non-transitive pair classes;
  - exactly one Hurwitz component per configuration, with valid Theorem A v2 certificates;
  - no (H3) descended source.

  Outputs: `research/experiments/ba1-az2-reimpl.py` and `.out`, `research/reviews/ba1-e2-components-blind.md`. Packet 1 only.
- **[BA-2] Sub-agent 2** (blind referee) on the standalone note `research/notes/az3-q2-descent-standalone.md`, read as a whole document. It checks:
  - clarity, self-containedness and notation;
  - that the three AY-2 errata and the AY-3 round-count correction are folded in;
  - attribution: our results versus the unrefereed rStation 115 / rStation 75 / Severn and the published DL24, LR16, BGRW17, WY23;
  - that the open items are stated accurately.

  Quoted verdicts are to be treated as UNVERIFIED. Output: `research/reviews/ba2-q2-note-blind.md`. Packet 2 only.
- **[BA-3] Orchestrator, verification and packaging.**
  - Rerun `ba1-az2-reimpl.py` with a fresh hash seed: exit 0, assertions passing, no floating point in the mathematics, byte-identical `.out`.
  - Update the standalone note (or write a clean v2) with the BA-1 and BA-2 verdicts and BA-2's minor fixes, flagging any remaining gap.
  - Assemble `handoff/v3/`:
    - `README.md`;
    - `notes/`: at1 v2, at2 v2, at3 and the final Q(√−2) note;
    - `REVIEWS_INDEX.md`, through Phase BA;
    - `EXPERIMENTS_MANIFEST.md`, with sha256 and floating-point audit;
    - `BIBLIOGRAPHY.bib`, covering all four notes.
  - Zip it to `handoff/v3.zip`, preserving the `handoff/v3/` structure; run `unzip -t`; record size and sha256 here and in checkpoint 327.
- **[BA-4] Orchestrator, synthesis and records.**
  - Write `research/notes/ba-q2-final-synthesis.md` and checkpoint 327.
  - Update this file, PROOF_DEPENDENCIES.json (valid JSON, no duplicate keys, all links resolve), the seven records and AGENTS.md (next free checkpoint 328).
  - Make one local commit that includes `handoff/v3/` and `handoff/v3.zip`; then STOP (no new phase).

## Blind packets (/tmp/ba-packets/, not committed)
Built 2026-12-23 by the orchestrator from committed or recorded sources (sha256):

| source | sha256 |
|---|---|
| `research/notes/az2-e2-components.md` (= HEAD) | `c0f6e44d…d818` |
| `research/notes/az3-q2-descent-standalone.md` (= HEAD) | `74004d89…acc3` |
| rStation 115 v1 local copy | `e9dfd815…0809` |
| Theorem A / Proposition AM extract (Phase AZ packet file, unchanged) | `b2886d39…07cb` |
| DL24/LR16 statements (Phase AZ packet file, unchanged) | `01a7693b…39aa` |
| DL24 PDF (pypdf text of the Phase AY fetch) | `5c971d74…0ef8` |
| BGRW17 arXiv:1512.04764v1 PDF | `6c4dc4cd…4b05` |
| WY23 arXiv:2110.14581v1 PDF | `f3498b59…9626` |

The BGRW17 and WY23 PDFs were fetched by AZ-1 in Phase AZ; the build script extracts their text with pypdf. The build script `/tmp/ba-orch/build_packets.py`, the redaction log and the manifest are kept in `/tmp/ba-orch/`, outside the packets.

**Packet 1** (`/tmp/ba-packets/packet1/`, for BA-1):

| file | content | lines | sha256 |
|---|---|---|---|
| 00-README.md | task, scope ((e)(II) only), minimum checks 1–8, reimplementation requirements, isolation rules, output structure | 47 | `653409f8167c63a32209495b19782f6db52670d31dff94738746407493da3687` |
| az2-note.md | az2-e2-components.md stripped (see redactions) | 250 | `3e41d47f534d7b12ed1b786b37699e37c4022aa561cd789b32a70ec8d537cd47` |
| r115-excerpt.md | rStation 115 v1 verbatim lines 1, 3, 6, 7, 11, 24, 29, 32, 34, 37, 39, 54–57, 59, 65, 67, 72, 178, 180, 182, 183, 194, 204, 206–208 (form (II) line 34 and the (e)(II) row 194; forms (I), (III) and their rows omitted) | 53 | `8d4d4d5f5100f00db72a63cee14e81dc63d441cb2eebbadaf30287e3c4aaf55c` |
| theoremA-propAM.md | Theorem A v2, B1 (corrected scope), B2, Corollary C, Proposition AM — the Phase AZ packet file, unchanged | 140 | `b2886d3951e9d35cb1b6e6522645e699078a7eef37e92b24c9c58a90036507cb` |
| dl24-lr16-statements.md | verbatim DL24/LR16 statements — the Phase AZ packet file, unchanged | 219 | `01a7693b53b93b4fc7027af7018dd44607b764db182826145a437316619639aa` |
| supplementary-statements.md | verbatim pypdf text: DL24 Prop. 7 + proof (Carter Lemma 3), Cor. 9 + proof; BGRW17 §1 (pqC, Thm 1.1, Thm 1.2, Cor. 1.3, open question), proof-method remark (computer checks), §2.1, Def. 2.2; WY23 abstract, Thm 1.1 (Lewis–Reiner), Thm 1.4, proof of Thm 1.1, Def. 6.1 | 275 | `7247629ed7d1225e6f94f70bffc0e4475e1d4491eba2d814932feb0e58734461` |

**Packet 2** (`/tmp/ba-packets/packet2/`, for BA-2):

| file | content | lines | sha256 |
|---|---|---|---|
| 00-README.md | task; quoted verdicts UNVERIFIED; checks 1–6 (including the four corrections (i)–(iv) to be found folded in); isolation; output structure | 92 | `7960215dce6c521633f497ec9fe51e36f52519ae95be76a1733b61bc426c23dd` |
| q2-note.md | az3-q2-descent-standalone.md with process wording neutralized (line numbers unchanged) | 561 | `7be3d9d7d6c61e28e8089c9bda98fdf14ba2623971267dfb7fb9904f64814a5a` |

**Redactions and extractions** (59 steps, each asserted to match exactly once or the stated number of times; full list in `/tmp/ba-orch/redaction-log.txt`).
- **az2 note:**
  - worker label in the title; phase/worker/date line;
  - status sentence: review status, script path, run history;
  - "unreviewed" and the script reference in the labels line; CITED pointer → packet files;
  - R2/R10 and §1 references to AY-3 → "the earlier computation" (not in the packet);
  - R3 comparison; row R12 (review status of AX-1/AY-3; other classes);
  - §1 provenance; AX-1/AM-3/at2 lemma labels and the review verdict in §2.2(b);
  - "as in AY-3 / re-read in this run" in §2.1; "AY-3" in the Lemma 2.6 sentence, in P3, including two quoted output lines, and in §3 `par_lines`;
  - §4 code provenance and B1/B2 pointers → `theoremA-propAM.md`; four "AY-3 witness" table cells; AX-1 coordinates;
  - §5 Corollary C pointer, (C2) review history, (C4)/(C5) review status;
  - the §5 status paragraph on the other classes; the §6 review-plan sentence;
  - §7 reproduction manifest (stub kept);
  - local paths and "this run / Phase AY" in §8; §8 repository-input list, §9 backlog and the appended orchestrator note.
  - Final assertion: no AX-1, AM-2, AM-3, at2, an1, AN-5, AY-3, AZ2, worker, review, /tmp/, research/, BIBLIOGRAPHY, orchestrator, checkpoint, "Phase A", unreviewed, VALID, "conf 0", committed or "this run" remains; "AZ-2" occurs once, as the name "Proposition AZ-2".
- **Standalone note:**
  - line 3 header replaced by a neutral description: no worker label, no list of consolidated files, no account of how the status markers were filled in;
  - "Orchestrator erratum" wording in the §4 opening and §5.8; "orchestrator rerun" in five §9 table rows and two §9 sentences.
  - All quoted verdicts are kept; the reviewer is told to treat them as UNVERIFIED.

**Isolation.**
- Packet 1 contains no script or output of AZ-2 (`az2-e2-components.py`/`.out`), no AY-3 material, no review and no record file.
- Packet 2 contains only the note.
- Both reviewers are told not to open any repository file, nor anything else under `/tmp/` except their scratch folders (`/tmp/ba-BA1/`, `/tmp/ba-BA2/`).
- Both reviewers are told not to fetch rstation.ai, zenodo.org, hexagonmath.org or github.com/openai pages.

## Status (final)
- **Phase BA complete.** BA-1, BA-2, BA-3 and BA-4 are done. The only step left is the local commit. Phase BB is not started.

## Status (superseded, kept as history)
- **Current task:** BA-1 (BA1Referee still running); BA-3 drafting done as far as possible without BA-1.
- **Last completed step:** BA-2 review received and logged.
- **Drafted:**
  - note v2;
  - v1 pointer note;
  - `handoff/v3/` notes copies, BIBLIOGRAPHY.bib, REVIEWS_INDEX.md and README.md (the last two with `[[BA1-…]]` tokens);
  - `research/experiments/ba3-handoff-manifest.py`.
- **Next steps, once BA-1 reports:**
  1. Rerun `ba1-az2-reimpl.py` with a fresh hash seed and audit it for floating point.
  2. Replace every `[[BA1-…]]` token (v2 note, README, REVIEWS_INDEX).
  3. Run `ba3-handoff-manifest.py` and write `EXPERIMENTS_MANIFEST.md`.
  4. Zip and test; write the synthesis and checkpoint 327.
  5. Update the records, JSON and AGENTS.md; commit.
- **Open uncertainties:** the BA-1 verdict on the (e)(II) result (AZ-2).
- **Files changed since checkpoint 326 (complete list at the end of the phase):**
  - this file;
  - BA-1: `research/reviews/ba1-e2-components-blind.md`, `research/experiments/ba1-az2-reimpl.py`, `.out`;
  - BA-2: `research/reviews/ba2-q2-note-blind.md`;
  - `research/notes/az3-q2-descent-standalone-v2.md` (new);
  - `research/notes/az3-q2-descent-standalone.md` (pointer appended);
  - `research/notes/az2-e2-components.md` (orchestrator note appended);
  - `research/notes/ba-q2-final-synthesis.md`;
  - `research/checkpoints/327-phase-ba.md`;
  - `research/experiments/ba3-handoff-manifest.py`, `.out`;
  - `handoff/v3/` (8 files) and `handoff/v3.zip`;
  - the seven principal records;
  - AGENTS.md;
  - `research/ideas/backlog.md`.

## Log
- [BA-3] State file created; both packets built, hashed and isolated from the build files (`/tmp/ba-orch/`).
- [BA-1, BA-2] Spawned BA1Referee (packet 1 only; independent exact reimplementation) and BA2Referee (packet 2 only; reading task) as flat parallel siblings. Rules given to both: no nesting, no git, disjoint outputs, isolation, no forbidden sites, exact arithmetic. BA1Referee may use ≤ 8 processes and ≤ 12 GB. Each is told its only permitted repository writes (BA-1: `ba1-az2-reimpl.py`, `.out`, `ba1-e2-components-blind.md`; BA-2: `ba2-q2-note-blind.md`).
- [BA-3] While the referees run, the orchestrator prepares the parts of `handoff/v3/` that do not depend on their verdicts: copies of the three unchanged notes; the experiments manifest with sha256 and a floating-point audit for AK–AZ; the reviews index for AM–AZ; the bibliography.
- [BA-3] Copied into `handoff/v3/notes/` unchanged (sha256 equal to the repository and `handoff/v2` copies): at1 v2 `11136400…b78e`, at2 v2 `6532d7e4…cb5`, at3 `df3fad24…375e`.
- [BA-3] Wrote `research/experiments/ba3-handoff-manifest.py` (orchestrator; integers and strings only). It lists sha256, size and line count of every AK–BA `.py`/`.out` in research/experiments/ and runs a mechanical AST audit that flags float literals, float(), true division, negative powers, non-integer math/cmath, numpy float operations, round(), float-valued random draws and timing calls, printing each flagged line. A trial run (to /tmp, before BA-1 output exists) exited 0. Manual classification of the flags, from reading the flagged lines and their operand types:
  - every true division acts on Fractions or python-flint rationals: ak1 222/716/720/796, ak2 53/132, al2 342, am3 68, an3 346 (fmpq), au3 51, aw3 46/120/449, ax2 76/260, ay1 36/97, ay2 872/996, az1 162/548;
  - the only float literals are two seeded coin flips `rng.random() < 0.5` that choose a braid direction (ak2 270, ay2 1622);
  - every timing call writes to stderr only, including ay1 1510, whose value is logged by `elog`.
  The final run comes after the BA-1 rerun.
- [BA-2] BA2Referee completed (31 min) → `research/reviews/ba2-q2-note-blind.md` (419 lines, `3e202495ee45974ade64136785db15ff4c1d57f872992d3fde00ead5ec33b2e4`).
  - **Isolation:** statement present (packet 2 + scratch `/tmp/ba-BA2/` + four fetched papers). Fetched DL24, LR16 v2, BGRW17 v1 and WY23 v1; the hashes equal the recorded ones. Lecture notes not fetched.
  - **Own exact checks:** six scratch scripts, not committed; integers, Fraction, sympy, integer numpy.
  - **Overall: GAP (repairable), 0.80.** No FALSE statement. The four corrections are stated correctly and applied, with no superseded statement surviving except the WY23 "not fetched" remark at l.231.
  - **Recomputed and agreeing:**
    - Prop. 1 (independent route, 1824 squarefree x ≤ 3000 and −300 ≤ x ≤ −1), Theorem 4 place by place, Props. 3 and 5, Theorem 6, Prop. 5′ and the minimal degrees;
    - the (d)/(f) group and class data; PF₂–PF₅ for (f) with PF₅ = ∅; base PF₂–PF₆ with PF₆ = ∅;
    - all rank sums, Chevalley–Weil balances and all 18 B1 statuses; the moves m, p, q (2000 random instances).
  - **Why GAP:**
    - labels stronger than the in-note evidence: "PROVED" for Theorem 4.11 / Prop. AZ-2 and §7 Q4.2–Q4.3, whose proofs are not reproduced; "verified" for Theorem 6 although Lemma 2 step 3 is paper-only; "PROVED, Theorem 6" in §5.7;
    - the abstract states Theorem 6 without its conditions;
    - §7 omits three dependencies: Theorem A repairs not re-reviewed, the single-referee Cor. 3.3, unfetched topology;
    - l.231 contradicts l.55;
    - missing references: rStation 279, Carter 1972, Dyer 1990, `rStationAKInputs`, full [Weg17];
    - numbering and symbol clashes, internal jargon and paths.
  - **Fixes:** 54 (1 mathematical: wording of Prop. 3 step 5, fix 38; 30 clarity; 23 cosmetic). Decision: the edits are substantial, so a clean v2 `research/notes/az3-q2-descent-standalone-v2.md` will be written after BA-1 reports; v1 stays unchanged apart from an appended pointer.
- [BA-3] While BA-1 runs, the following were drafted.
  - **Note v2** (`research/notes/az3-q2-descent-standalone-v2.md`):
    - all 54 BA-2 fixes applied, listed by number in Appendix B, and numbering by section with an old→new concordance in Appendix A;
    - new label PROVED-ELSEWHERE and new input class INTERNAL (§0.6);
    - Proposition 5.3 step 5 rewritten with the adjointness argument;
    - the III-C/III-D isomorphism stated from `az1-ay3-reimpl.out` line 249;
    - BA-1-dependent statements left as `[[BA1-…]]` tokens, to be replaced after BA-1 and checked by grep.
  - **v1 pointer:** "Orchestrator note (Phase BA)" appended to `research/notes/az3-q2-descent-standalone.md`, with the BA-2 verdict and a pointer to v2; the text above it is unchanged.
  - **`handoff/v3/BIBLIOGRAPHY.bib`:** 32 entries = the 19 entries of handoff/v2 (notes fields of DouvropoulosLewisPQC and LewisReinerCircuits extended) + 13 for the Q(√−2) note. New keys: rStation279, Carter1972Conjugacy, Dyer1990ReflectionSubgroups, Wegener2017Thesis; bibliographic data from the bibliographies of DL24 / BGRW17 (text in `/tmp/ay-AY3/dl24-ejc.txt` lines 579–580 and 632–633; BGRW17 pypdf text line 827) and from `aw1-unresolved-fields-frontier.md` §7 for rStation 279. Checked with a brace-matching parser: braces balanced, no duplicate keys, every key cited by the v2 note present, every handoff/v2 key present.
  - **Drafts with `[[BA1-…]]` tokens:** `handoff/v3/REVIEWS_INDEX.md` (AM–AT unchanged from v2; AU, AX, AY, AZ, BA rows added from each review's own summary) and `handoff/v3/README.md` (four notes, statuses, contents, citation checks).
- [BA-1] BA1Referee completed (3 h 37 min). Outputs:
  - `research/reviews/ba1-e2-components-blind.md` (216 lines, `706bef6f87c4339246dfcb971da254d1491b1e2a75ac2c038b8addc7852792ac`);
  - `research/experiments/ba1-az2-reimpl.py` (1872 lines, `3a379ba68d4a36a784fc1a51dd3fecda7a7036497921e49a6879ab2a112967f4`);
  - `.out` (261 lines, `c9ad14a17ecad25c1bd43366acfc7dff93b1bf3f078fe0031fcb5b2989879d39`).

  The isolation statement is present: packet 1 + scratch `/tmp/ba-BA1/`; repository touched only by writing the three outputs. Fetched BGRW17 v1, LR16 v2, DL24 and WY23 v1 on 2026-12-23 03:28 UTC; all hashes equal the packet values. Referee runs: three, about 10.5 min each (seed unset, 987654321, 1), byte-identical; peak RSS 2.11 GB for the main process; at most 7 processes.

  Reproduced:
  - 39 248 pair classes (Burnside check);
  - 34 064 / 5184 in 54 / 65 x′-classes;
  - all per-class fibre data, stuck vertices and stuck W′;
  - 34 064 / 34 051 active;
  - 1718 / 3108 stuck triples (1628 good + 90 ok-only for 3780);
  - all pair classes in OKP, both with its own rules and with exactly the note's six rules.

  Rule D was never needed. Four own certified tuples: B2 on all four, B1 on three.

  Verdicts:
  - Lemma 2.3 VALID 0.92; Lemma 2.4 (54-class reduction) VALID 0.93; Lemma 2.5 VALID 0.90; Lemmas 2.6, 2.7 VALID 0.95.
  - Rules pair/hyp/gen/gen6/cmove/D VALID 0.93/0.95/0.93/0.92/0.93/0.90.
  - **Theorem 2.9 VALID, conditional, 0.90 for each of 3780 and 2240.**
  - Certificates VALID 0.92.
  - **Proposition AZ-2: GAP (repairable) as stated, because F4 (period map factors through the 8-dim Hurwitz space) and F5 (Galois twists of U) are missing; with them, VALID as CONDITIONAL 0.85.**
  - F1 (reflections of G″) and F2 (Inn lemma) were deferred to earlier work in the packet; true, re-proved.
  - F3: Lemma 2.5's closure-in-S filter is unstated.
  - No FALSE item.

  Observation: the stuck W′ consist of reflections commuting with c for 3780 (D₆+2A₁, D₄+4A₁, 2A₃+2A₁) but not for 2240 (E₆+A₂, A₅+A₂+A₁).
- [BA-3] Orchestrator rerun of `ba1-az2-reimpl.py` (PYTHONHASHSEED=24680): exit 0, real 10 min 15.7 s (615.7 s), user 35 min 26 s; stdout byte-identical to the committed `.out` (`cmp`); last line `ALL ASSERTIONS PASSED`.
  - Float audit (AST flags of `ba3-handoff-manifest.out`, read by hand):
    - `/` at lines 88, 218, 259 acts on Fraction matrices;
    - line 441 (Newton identities) starts from `Fraction(1)`;
    - `np.linalg.matrix_power` at line 1472 acts on an int64 4×4 matrix;
    - timing goes to stderr only; the branch at line 1290 only logs a slow case to stderr.
  - numpy holds uint8/int/bool arrays only. GAP temp files go to `/tmp/ba-BA1/gap-*`, created if missing (line 387).
  - **No floating point in the mathematics.**
- [BA-3] Appended "Orchestrator note (Phase BA)" to `research/notes/az2-e2-components.md` (BA-1 verdicts, F1–F5, observations; the text above it is unchanged).
- [BA-3] Note v2 completed: every `[[BA1-…]]` token replaced (grep: none left); F4 added to (C1) of §3.5; F5 remark added to §1.6; F3 added to §4.10; BA-1 review status, verdicts and observations in §4.10; Proposition 4.11 relabelled; §6 rows, §7 item 3 and §7.1 updated; Appendix B extended; §9 rows for ba1 and ba3. README and REVIEWS_INDEX tokens replaced.
- [BA-3] `research/experiments/ba3-handoff-manifest.py` (`7b08b801…664c`, 8235 bytes) run twice (seed unset and 777): exit 0, byte-identical `.out` (`cf989c66…8f79`, 210 lines, 18355 bytes), `ALL ASSERTIONS PASSED`. Result: 56 files (24 `.py`, 32 `.out`); every output belongs to a script and every script has an output. AK–AN hashes equal the handoff/v2 manifest. `handoff/v3/EXPERIMENTS_MANIFEST.md` written from it, with the hand classification of every flag.
- [BA-3] Final checks on note v2 (1154 lines, `27d4b31b…5ebb9`):
  - grep finds no `[[BA1-` token;
  - old v1 labels occur only in the concordance and in attributions;
  - internal role words removed;
  - "resolves" reworded.
  
  Copied to `handoff/v3/notes/` (same sha256).
- [BA-3] `handoff/v3/` assembled: 8 files, 222 418 bytes. sha256 per file:

  | file | sha256 |
  |---|---|
  | README | `d7dc8fcd…fe34` |
  | REVIEWS_INDEX | `f1c65995…badb` |
  | EXPERIMENTS_MANIFEST | `7392883a…7779` |
  | BIBLIOGRAPHY.bib | `95607f34…2f14` |
  | at1 v2 | `11136400…b78e` |
  | at2 v2 | `6532d7e4…cb5` |
  | at3 | `df3fad24…375e` |
  | Q(√−2) note v2 | `27d4b31b…5ebb9` |

  `zip -r -X handoff/v3.zip handoff/v3 -x '*.DS_Store'` from the repository root: 10 entries under `handoff/v3/`; `unzip -t handoff/v3.zip` reports "No errors detected in compressed data". **handoff/v3.zip: 87 948 bytes, sha256 `bb49f5d043508063b56e219c2dc74827ebcd9b8ba37d27755357412610cd34fb`.**
- [BA-4] Written:
  - synthesis `research/notes/ba-q2-final-synthesis.md`, covering BA-1/BA-2 verdict tables, the final arc status, the handoff manifest, new versus known, pending items, the contribution sentence, specialist questions and the recommendation;
  - checkpoint `research/checkpoints/327-phase-ba.md`, with "Unverified / pending" and "Next objective".
- [BA-4] Records updated with a 327 entry, each inserted after the title line (one entry line plus one blank line; the triple-newline counts are unchanged from HEAD): RESEARCH_STATE.md (top line), VERIFIED_RESULTS.md, OPEN_PROBLEMS.md, FAILED_APPROACHES.md, RESEARCH_ROADMAP.md.
- [BA-4] BIBLIOGRAPHY.bib: 327 block with rStation279, Carter1972Conjugacy, Dyer1990ReflectionSubgroups and Wegener2017Thesis, and a comment on the BA-1/BA-2 re-fetches. 525 entries, no duplicate keys, braces balanced.
- [BA-4] PROOF_DEPENDENCIES.json: 10 file keys (BArev1, BArev2, BAreimpl1, BAmanifest, BAnote, BAsynth, BAfinal, BArun, BAhandoff, BAzip) and 8 nodes (BA.ReviewAZ2, BA.EIIVerified, BA.PropAZ2Repaired, BA.ReviewNoteV1, BA.NoteV2, BA.Q2ListStatus, BA.HandoffV3, BA.Decision). Parsed with a duplicate-key hook: no duplicate keys; 1088 file keys, 1083 nodes; every file path exists, every node's file key and every `needs` resolves.
- [BA-4] AGENTS.md: pointer → 327, next free 328+. research/ideas/backlog.md: 3 BA ideas (two kinds of stuck subgroups; a shorter (e)(II) proof without rule D; Galois twists as a lemma in the criterion note).
- [BA-4] Claim-discipline scan of the new and changed files (forbidden phrasings): only disclaimers and rule text match. Files changed since checkpoint 326: listed under Status. One local commit with the repository identity follows (no push; `handoff/v1/arxiv/` left out). STOP: Phase BB not started.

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

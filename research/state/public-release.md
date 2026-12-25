# Public release (2026-12-25)

**HEURISTIC — release record, not a proof file.** Done at the owner's request after checkpoint 327. No research phase was run, Phase BB has not been started, and the next free checkpoint is still 328.

## Owner's decisions
- **License:** CC BY 4.0 for the whole repository, scripts included. Attribution name: shizuku.
  - `LICENSE` holds the official legal code, https://creativecommons.org/licenses/by/4.0/legalcode.txt, fetched 2026-12-25: 18 657 bytes, sha256 `9ba9550ad48438d0836ddab3da480b3b69ffa0aac7b7878b5a0039e7ab429411`.
  - After whitespace normalization it is identical to GitHub's choosealicense copy (`_licenses/cc-by-4.0.txt`).
- **README:** `README.md` added: scope warning, main outputs, status labels, where to start, layout, reproduction, provenance, citation and license.
- **Privacy:** the local macOS user name occurred in 7 tracked files and in 27 of the 34 commits. It was replaced by "shizuku" everywhere, history included.
- **GitHub:**
  - the private repository holding the original history was renamed `shizukugo/HoDeLab-private-archive` and stays private;
  - the rewritten history was pushed to a new repository `shizukugo/HoDeLab`, which was then made public.
- **AGENTS.md:** one rule added: the repository is public; no absolute local paths, user or host names, or secrets in tracked files, blind packets or reviewer instructions.

## Pre-publication audit (2026-12-25, on the original history)
- **Size:** 34 commits, 1 809 tracked files, 35.2 MiB packed. Largest file `research/experiments/gap/ad1c-scan-2.txt.gz`, 13 496 159 bytes.
- **Secrets:** a pattern scan of the tree and of every diff in the history found nothing. Patterns: API keys and tokens of the usual providers, private-key blocks, and `password`/`secret`/`token`/`api_key` assignments.
- **Third-party documents:** none.
  - The 4 tracked PDFs are the project's own manuscripts (`research/manuscripts/`, `handoff/v1/paper/`).
  - The user name and local paths occur neither in their strings nor in the members of the 3 zip files and the 11 gzip files.
- **Identities:**
  - Commit authors are `shizuku <dcbh20232023@outlook.com>` (the e-mail is public on the owner's GitHub profile) and `OpenAI Coding Assistant <assistant@openai.invalid>`.
  - The user name was the only other personal item. Six blind reviews quoted the repository's absolute path in their isolation statements, and `research/state/ad-run.md` quoted git's fallback identity.
- **Not published:** the untracked `handoff/v1/arxiv/` and the ignored `omp-web/`.

## History rewrite
- **Method:**
  - work in a fresh clone, running `git filter-branch --index-filter` over `main`;
  - in every commit, each text blob containing the user name had it replaced by "shizuku" (perl `s///g`);
  - nothing else was changed.
- **Exact check, all 34 commit pairs:**
  - author, committer, dates and messages are identical, and the parents map to each other;
  - every changed blob equals the old blob with the replacement applied, and every old blob containing the name was changed;
  - only the 7 files below ever changed; trees changed in 27 commits, from `b2eaa31` on;
  - no blob (binaries included), message or identity of the new history contains the name.
- **Changed files, sha256 old → new.** The run records quote some of the old values; they are left as written.

| file | old value quoted in | old sha256 | new sha256 |
|---|---|---|---|
| `research/reviews/an2-components-blind.md` | — | `3d9260b7f77af1f8f5a52046f918ccebabbda0528d24871de55920d193da4f11` | `a80639e8c229028605b824ccb6a2a15824ca1c1312230e3c19986f78135e4c12` |
| `research/reviews/ax3-rstation66-m6-e3-blind.md` | `research/state/ax-run.md` | `005485495917d03133baf0bf95b3e53964d6c819c5c71fb5e8f506dd32f66ed2` | `b0b2e31856b5d2db4bd9eba9ccb35ca45d56a4cc3b6a47e2def2589fff842684` |
| `research/reviews/ay2-ax2-discriminants-blind.md` | — | `313fc61f9023a0b624fa7de1d3f8971fb20d7d62476c01a47c1da3640ed6761c` | `924cb1104633e9aef480fec31b5c5520e39acfae49a84df7ac60f0e57c289893` |
| `research/reviews/az1-e-we8mu8-blind.md` | `research/state/az-run.md` | `08327eedd90708a44a6ea6f95984fd8574b63c860e257229f4f1945ad79ff905` | `827187f85348136859c25c47e5c0a2c97e912eac4672bbf04fba6402132c7c5a` |
| `research/reviews/ba1-e2-components-blind.md` | `research/state/ba-run.md` | `706bef6f87c4339246dfcb971da254d1491b1e2a75ac2c038b8addc7852792ac` | `0e521ffc3e817143177b04b68debd2f31ec0c26beaf8371fd5f0baed38f69863` |
| `research/reviews/ba2-q2-note-blind.md` | `research/state/ba-run.md` | `3e202495ee45974ade64136785db15ff4c1d57f872992d3fde00ead5ec33b2e4` | `656035ca2aa432222d2e0308f89e62c7b4372ec52db1233ba0a6497e0fb8584c` |
| `research/state/ad-run.md` | — | `2331ceee1336c63a5f6c16be6e54ac133886500659ae2ee9b2a5f8e9b85f648e` | `3d807897b6195e7ffd8ded6b43a37528070fbab00e6d442aa5311ba4501eb962` |

No script, output, note, zip or PDF changed. The experiment manifests (`handoff/v3/EXPERIMENTS_MANIFEST.md`, `research/experiments/ba3-handoff-manifest.out`) and the handoff zips stay valid.

## Commit map (old → new, oldest first)
Commit hashes quoted in the records, checkpoints and run files refer to the **old** column. The old commits exist only in the private archive.

| old | new | date | subject |
|---|---|---|---|
| `46e2d51` | `46e2d51` | 2026-12-19 | Record exact AA cyclic signatures and Hodge weight checks |
| `9dc4ffb` | `9dc4ffb` | 2026-12-19 | Record exact AB.1 realizability checks |
| `f094005` | `f094005` | 2026-12-19 | Record exact AC.1 validation of the Weil discriminant method |
| `5d6cec9` | `5d6cec9` | 2026-12-19 | Record AC.2 GAP search, faithful reductions and exact discriminant classes |
| `c35893c` | `c35893c` | 2026-12-19 | Record AC.2 GAP outputs read by ac2-disc.py |
| `42240f1` | `42240f1` | 2026-12-19 | Record AD.1 exact realizability, full faithful scan and classes |
| `3d5898b` | `3d5898b` | 2026-12-19 | Record AD.1 close: exact faithful scans, braid orbits and classes for \|G\| <= 168 |
| `b2eaa31` | `d7522c1` | 2026-12-19 | Add the research records, notes, proofs, reviews and manuscripts |
| `5ffb290` | `6ed1737` | 2026-12-19 | Phase AE.1: targets and exact invariants (305a) |
| `87d83a0` | `05c7bfb` | 2026-12-19 | Phase AE.2: failure table for known methods on T1, T2 (305b) |
| `92c08fd` | `0ddb5a0` | 2026-12-19 | Phase AE.3: exploitable structure and openings (305c) |
| `2a68be2` | `b5d7c75` | 2026-12-19 | Phase AE: note, review, checkpoint 305 and records |
| `bfc4936` | `7951f52` | 2026-12-19 | Phase AF: Silaev blind review, Severn G32 check, split-eightfold obstruction map (306) |
| `b3c9d5f` | `d47e18f` | 2026-12-20 | Phase AG: Severn G32 blind audits (§4, §5, §7), Silaev exact dim 35 and second blind review (307) |
| `e50d6fd` | `e2ad3f0` | 2026-12-20 | Phase AH: close Severn G32 audit, triage Severn G34 (308) |
| `31cd299` | `2f369b0` | 2026-12-20 | Phase AI: O1 resolved (gate PASS), Severn G34 §§4-5, §10 and 84-supplier identity audited, G32 write-up fixes (309) |
| `159b65a` | `277a5e0` | 2026-12-20 | Phase AJ: G34 closed to working level, handoff package v1, next proving target (310) |
| `70a2b44` | `344760c` | 2026-12-20 | Phase AK: handoff zip, exact Q(i) W(E8).mu4 survey, 18-point eightfold rank 15, rStation 67 triage (311) |
| `c634afe` | `104a447` | 2026-12-20 | Phase AL: Q(sqrt-5)/Q(sqrt-15) clearance and exact cover scouts, no surviving candidate (312) |
| `67af8dc` | `098151a` | 2026-12-21 | Phase AM: descent criterion blind-reviewed; one Hurwitz component per N'=12 descent class, all obstructed (313) |
| `e7cfdc0` | `b3101c4` | 2026-12-21 | Phase AN: Proposition AM hardened (three reviews, three reimplementations); B1 corrected; N'=12 divisor case attacked by boundary induction, not closed (314) |
| `55b91f7` | `614d3d2` | 2026-12-21 | Phase AO: blind reviews of rStation 66 Thm B, rStation 67 Thm B, AK-2 rank 15; Q(i) transfer route GO (315) |
| `3a805ff` | `d2b05d1` | 2026-12-21 | Phase AP: volume-free Q(i) Weil-class proof, blind reviews of upstream and all-powers chain (checkpoint 316) |
| `172ee5a` | `f65b5b4` | 2026-12-21 | Phase AQ: F1 blind re-read, all-powers gaps R1-R6, standalone note deferred (checkpoint 317) |
| `c116034` | `baa23a5` | 2026-12-21 | Phase AR: final blind re-read of volume-free Q(i) proof (VALID), standalone notes for Q(i) Weil classes and Proposition AM (checkpoint 318) |
| `9b60cc7` | `408d6ac` | 2026-12-21 | Phase AS: all-powers repairs and closure audit, blind reviews of both standalone notes (checkpoint 319) |
| `abf3fec` | `e61b1b3` | 2026-12-21 | Phase AT: final standalone notes, two blind confirmations, handoff/v2 package (checkpoint 320) |
| `092d085` | `d16a1f0` | 2026-12-21 | Phase AU: divisor case (G27, Q(sqrt-15)) review, infinitesimal and global attacks; NO-GO (checkpoint 321) |
| `c1ca44a` | `665f39d` | 2026-12-21 | Phase AV: divisor case — Zilber-Pink does not apply, explicit points, H1/H2/R6; NO-GO (checkpoint 322) |
| `c691ff2` | `487b6d4` | 2026-12-21 | Phase AW: close divisor arc as OPEN; frontier map, new cover/transfer search (checkpoint 323) |
| `3e51ddc` | `5edc65a` | 2026-12-22 | Phase AX: Q(sqrt-2) descent classes of rStation 115 - components, certificates, discriminants; blind review of rStation 66 at M=6 (checkpoint 324) |
| `a4aa4d2` | `cbfd400` | 2026-12-22 | Phase AY: blind reviews with independent reimplementations of Proposition AX and Theorem 6; class (e) W(E8).mu8 components (checkpoint 325) |
| `f07cc45` | `c55250f` | 2026-12-22 | Phase AZ: blind review of the (e)(I)/(e)(III) components, the two (e)(II) configurations, standalone Q(sqrt-2) note (checkpoint 326) |
| `851a286` | `4e5f4ba` | 2026-12-23 | Phase BA: blind review of the (e)(II) components, blind review of the standalone Q(sqrt-2) note and clean v2, handoff/v3 release (checkpoint 327) |

The release commit that adds `README.md`, `LICENSE`, this record and the AGENTS.md rule follows `4e5f4ba`.

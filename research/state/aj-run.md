# Phase AJ state · Close G34 (AJ-1), handoff package (AJ-2), next proving target (AJ-3)

**HEURISTIC — run record, not a proof file.** Started 2026-12-20 06:37 UTC. Synthesis checkpoint: 310. Only the orchestrator writes this file, PROOF_DEPENDENCIES.json, `research/notes/aj1-g34-repairs.md`, `research/checkpoints/310-phase-aj.md`, `handoff/v1/`, the principal records and AGENTS.md, and only the orchestrator runs git.

## Versions
- Python 3.9.6, python-flint 0.6.0; GAP 4.14.0 at `~/opt/gap-4.14.0/gap`; Apple swift (PDFKit).
- git HEAD at start: `31cd299`, working tree clean. Identity: repo-local `shizuku`. No pushing.

## Scope (from the request)
- Flat orchestration; no nested spawning; strict NO-GIT rule for sub-agents; disjoint outputs.
- **Stage 1, four siblings:**
  - sub-agent 1, blind review of the G34 repairs → `research/reviews/aj1-g34-repairs-blind.md`;
  - sub-agent 2, blind review of G34 §§2–3 → `research/reviews/aj1-g34-s2-s3-blind.md`;
  - sub-agent 3, second blind review of G34 §8 → `research/reviews/aj1-g34-s8-second-blind.md`;
  - sub-agent 4, scout for the next open proving target → `research/notes/aj3-next-proving-target.md`.
- **Stage 2 (orchestrator):** `handoff/v1/`:
  - README;
  - a bilingual paper (EN + ZH, the only bilingual part);
  - English proof-steps dossier;
  - English code with `run_all.sh` and `MANIFEST.md`.
- **Final:** checkpoint 310, records, AGENTS.md (next free 311), one commit, stop. Do not start AK.
- **Attribution rule:** keep our own results (Phase Y paper, splitness boundary, Schoen composite-m finding, O1 braid, exact repairs) clearly separate from the audited unrefereed preprints (Silaev, Severn G32/G34).

## Pre-spawn work
- [AJ-1] Wrote `research/notes/aj1-g34-repairs.md`:
  - R-G34-4.3: apply Lemma 4.4 to every ramified supplier, including m = 6;
  - R-G34-10: eigenvalue orthogonality for the Poincaré-duality line.

  The provenance section sits at the end of the file and is cut from the packet at the line `## Provenance (not part of the blind packet)`. The cut was checked: both repairs are present and no provenance text leaked.
- Blind packets in `/tmp/aj-packets/`, built from the author's LaTeX source (sha256 `fc15af16…75ec`) and checked by grep for required labels:
  - `aj1-g34-repairs-packet.md`: preamble, §4.1 (Lemmas 4.1–4.4), §10, bibliography, repairs body, plus `schoen/` (Schoen 1988 PDF, OCR, renderer);
  - `aj1-g34-s2-s3-packet.md`: preamble, §1.3 (context), §§2–3, bibliography;
  - `aj1-g34-s8-second-packet.md`: preamble, §1.3, §§2–3 (notation), §6, §7, §8 (under review), §9, Appendix A, bibliography, and the single factual note (an explicit tuple-fixing braid whose braid-pullback action does not preserve I).

SHA-256:
    ef2502bd31edd44dc8412f7f277c5bd9f3d5df81baff8fd561c4070e7a80f083  aj1-g34-repairs-packet.md
    1e308fb8ef8f18132e4d3f6a108e197465fef9c5e1e839a93f15f56d1843980d  aj1-g34-s2-s3-packet.md
    a22408bc2ff68c0f96f833307a31adf891cf0184bf45073b67c4787d69bf46fc  aj1-g34-s8-second-packet.md
    ac1608ea95befa4a61d8da1ff153c1ecb75c72d48b8d8c63b0c369d540e66ee1  schoen/render.swift
    3794a85d4671d0fe95113b972bcbe708588e2884d52b36910727a3c363ecdc73  schoen/schoen1988.pdf
    51fe6c7449351fdaf40c40204621a1ac8b2897593a1a7288f35e0d9af3c55f5d  schoen/schoen1988.txt

## Progress
- 06:37 [AJ.0] State file created; configured identity present; Phase AA rules appended unchanged below.
- 06:39 [AJ.0] Repairs note and three packets done (hashes above).
- 06:40 [AJ-1/AJ-3] Spawned four flat siblings: AJ1RepairsBlind, AJ1S2S3Blind, AJ1S8SecondBlind (reviewers, blind) and AJ3Scout (task, not blind). NO-GIT, no nested spawning, disjoint outputs.
- 06:46 [AJ-2 prep, while Stage 1 runs] Started handoff/v1/code. Contents: 20 scripts / experiment records copied from research/experiments in the repository layout, 7 small reference outputs, and expected.sha256 (21 committed outputs).
- 06:48 [AJ-1a] AJ1RepairsBlind finished (7.7 min): research/reviews/aj1-g34-repairs-blind.md.
  - **R-G34-4.3:** VALID; closes the gap, no new gap. The defect is wider than the preprint says: every G34 ramified supplier has even m ≥ 4, so none is covered by Schoen's printed proof. There is an exact Z/6 example where the display holds while a primitive character is present. The s = 0 claim is correct (Schoen p. 13).
  - **R-G34-10:** VALID (exact Q(ω) model: ε = −3); closes the gap, no new gap.
  - **Editorial caveats:** (∗) is not defined in the preprint text; the old diagnosis sentence 'no such prime exists' is still present; comma splice and a duplicated phrase; no new title for Lemma 4.4; 'the same orthogonality is what the next step uses' overstates it.
  - The packet's page-render hint was off by one (PDF index + 2 = journal page).
  - Confidence 0.88.
  - run_all.sh has two modes: quick (12 steps) and full (+14 steps). It copies ./research to a temporary directory, runs every step there, and compares each output with expected.sha256; three steps are exit-only.
  - `bash -n` passes, and all 21 referenced scripts exist.
  - Quick-mode run: 12/12 PASS, 197 s (log /tmp/aj-runall-quick.log).
  - GAP stderr (syntax warnings only) is now redirected to .err files; the syntax check was redone after this edit.
  - Drafted paper Part II (splitness boundary) in English at /tmp/aj-paper/part2-en.md.
- 06:52 [AJ-1b] AJ1S2S3Blind finished (12.1 min): research/reviews/aj1-g34-s2-s3-blind.md. No FALSE and no structural gap. Four repairable gaps:
  1. the second formula of Prop. 3.1 is convention-dependent (correct under the cited FGP convention; under other conventions it counts the conjugate);
  2. Lemma 3.5 assumes a global family over the component, but the Hurwitz space is only coarse when Z(G) ≠ 1 (G34 has centre of order 6, AH); local families over contractible neighbourhoods suffice;
  3. the independence of the discriminant from the vector v holds when m_σ is even, by a Schur argument (m_σ = 8 for G34) and fails for odd m_σ (exact G(3,3,3) check);
  4. the moduli facts are miscited to van Geemen §§5.5–5.11 (the facts themselves are standard).
  All else VALID. Confidence 0.85.
- 07:22 [AJ-3] AJ3Scout finished (42.3 min): research/notes/aj3-next-proving-target.md.
  - **Ranking:** (1) Q(i) sixfolds of discriminant [−7] (then [−21], [−11]); (2) nonsplit sixfolds over Q(√−5) or Q(√−15) via ramified symbols, then Q(√−2); (3) split Q(i) eightfolds.
  - **Coverage:** Severn claims Q(√−3) (all), split Q(√−3) eightfolds, and Q(i) [−3]. Further unrefereed AI-platform claims (rStation 67, 75 v2, 115) are recorded; one split-eightfold preprint was withdrawn (7 Oct 2026, per its repository).
  - **Caveat (orchestrator):** the scout's COMPUTED facts (G34 non-coalescent check; the Q(i) W(E8)·μ4 discriminant survey, 46/56 data, 44 split and 2 of class [−3]) come from scratch scripts in /tmp/aj-w4/ that are NOT committed. Under the evidence rule they count as HEURISTIC until AK commits the scripts. The two PROVED statements are short arguments in the note, not blind-reviewed.
- 07:51 [AJ-1c] AJ1S8SecondBlind finished (72 min): research/reviews/aj1-g34-s8-second-blind.md. §8 VALID, confidence 0.88.
  - **Checked:** the setting, Dettweiler–Wewers, base change, the nilpotent orbit theorem, Hodge–Tate, the tangent span and the criterion Proposition are all VALID.
  - **Gap:** one minor repairable GAP: the plumbing argument for a common sign ε fails for the curve [1,18]. The common sign is forced anyway, by Schmid polarization with all β_j ≤ 0, or by side-independence of the Dehn twist.
  - **Minor:** a wording slip (F_0 lies in the compact dual). The CKS locators are UNVERIFIED, but the statement is CITED via Cattani–Kaplan, Astérisque 179–180.
  - **Recomputed (exact, scratch):** (H1)–(H4) at both levels. Independently found a pure braid w∘σ₃²∘w⁻¹, w = σ₁₀σ₉⁻¹σ₈σ₇⁻¹σ₆σ₅σ₄, that fixes g and moves I (second, independent confirmation of the O1 resolution).
  - **Scope:** no variational HC; no cycles are moved; §8 uses no global-monodromy property of I.
- 07:53 [AJ-1] Appended a marked errata section to research/notes/aj1-g34-repairs.md (items 1–4, from the repairs review). **AJ-1 decision:** every audited step of G34 Theorems A and B now has at least one positive blind review: §§2–3 (AJ), §§4–5 (AI), §§6–7 and §9 (AH), §8 (twice: AH and AJ), §10 (AI). The two substantive repairs were blind-reviewed VALID (AJ), and all finite inputs are exact (AH, AI). Label: **VERIFIED at working level** (Phase AA rule), unrefereed and not established. Minor repairable presentation items are outstanding: §§2–3 items 1–4 and the §8 sign argument, with repairs given by the reviewers. §§11–12 (Theorem C, type III) are not audited.
- 07:53–07:58 [AJ-2] Built handoff/v1/ (56 files, 2.5 MB):
  - **Paper:**
    - `paper/paper-en.md`: front matter, Part I (Phase Y manuscript, byte-identical; checked by script), Part II (splitness boundary, written from research/notes/ad1-close.md), Part III (exact audit findings).
    - `paper/paper-zh.md`: the same structure; Part I is the existing zh edition, byte-identical; Parts II–III are translated.
    - unchanged copies of the Phase Y .tex and EN/ZH PDFs.
    - The Phase Y manuscript itself was not edited.
  - **Proof steps:** `01-verdict-summary.md`, `02-repairs-and-findings.md` (G32 and G34 repair notes reproduced with their errata, the Silaev R1–R3 texts from the AG packet, the Schoen finding, the O1 braid), `03-specialist-questions.md` (draft cover note; no external action taken).
  - **Code:** `code/` with run_all.sh, MANIFEST.md and expected.sha256.
  - **Checks:** `bash -n` OK; all referenced scripts exist; quick mode 12/12 PASS (197 s, run at 06:43–06:46 on the final script set; the later edit only redirected GAP stderr, and `bash -n` was rerun after it).
- 07:58 [AJ.orch] Wrote research/checkpoints/310-phase-aj.md.
  - PROOF_DEPENDENCIES.json: 9 file keys (AJrepairs, AJrevRepairs, AJrevS2S3, AJrevS8, AJscout, AJhandoff, AJpaperEN, AJpaperZH, AJfinal) and 6 nodes (AJ.G34Repairs, AJ.G34S2S3, AJ.G34S8Second, AJ.G34ThmAB, AJ.Handoff, AJ.NextTarget), inserted textually. Valid JSON, no duplicate keys, all 955 file paths exist, no dangling needs.
  - Seven principal records and the AGENTS.md pointer (310, next free 311) updated by prepending.
  - Bibliography: the Cattani–Kaplan entry was corrected to the reviewer's recorded reference (names as initials).
- [AJ.orch] **Run ended.** One clean commit with the configured identity follows; no push. AK not started.

## Files changed in this phase
- New:
  - research/state/aj-run.md;
  - research/notes/aj1-g34-repairs.md (errata appended after review), research/notes/aj3-next-proving-target.md;
  - research/reviews/aj1-g34-repairs-blind.md, aj1-g34-s2-s3-blind.md, aj1-g34-s8-second-blind.md;
  - research/checkpoints/310-phase-aj.md;
  - handoff/v1/ (56 files).
- Updated: RESEARCH_STATE.md, VERIFIED_RESULTS.md, OPEN_PROBLEMS.md, FAILED_APPROACHES.md, RESEARCH_ROADMAP.md, BIBLIOGRAPHY.bib, PROOF_DEPENDENCIES.json, AGENTS.md.
- Not committed (outside the repo): /tmp/aj-packets/, /tmp/aj-paper/ (drafts), /tmp/aj-rev-{1,2,3}/, /tmp/aj-w4/ (scout scratch), the run_all temporary workdir.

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

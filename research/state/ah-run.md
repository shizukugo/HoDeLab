# Phase AH state · Close Severn G32 (AH-0) and triage Severn G34 (AH-1)

**HEURISTIC — run record, not a proof file.** Started 2026-12-20 03:18 UTC. Synthesis checkpoint: 308. Only the orchestrator writes this file, PROOF_DEPENDENCIES.json, `research/notes/ah0-g32-repairs.md`, `research/notes/ah-g32-close-g34-triage.md`, `research/checkpoints/308-phase-ah.md`, the principal records and AGENTS.md, and only the orchestrator runs git.

## Versions
- Python 3.9.6 and python-flint 0.6.0; GAP 4.14.0 at `~/opt/gap-4.14.0/gap`; Apple swift (PDFKit) for PDF text.
- git HEAD at start: `b3c9d5f`. Identity: the repo-local configured one, `shizuku`. No pushing.

## Scope (from the request)
- Flat orchestration: the orchestrator spawns four siblings directly. Strict NO-GIT rule for all sub-agents.
- **Sub-agent 1** (blind; second review of G32 Lemma 4.3 and Prop. 4.6, first review of §6) writes only `research/reviews/ah0-g32-second-blind.md`.
- **Sub-agent 2** (blind; G32 repairs of Lemmas 4.2 and 5.1; Schoen 1988 composite m) writes only `research/reviews/ah0-g32-repairs-schoen-blind.md`.
- **Sub-agent 3** (blind; G34 maximal-degeneration step) writes only `research/reviews/ah1-g34-degen-blind.md`.
- **Sub-agent 4** (computational; G34 dimension, discriminant, period-map rank) writes only `research/experiments/ah1-g34-check.py`, its `.out`, and `research/notes/ah1-g34-comp.md`.
- **Orchestrator:** rerun ah1-g34-check.py, write the synthesis note and 308, update this file, PROOF_DEPENDENCIES.json, the seven principal records and AGENTS.md (next free 309), one clean commit, stop. Do not start AI.

## Pre-spawn work (done before any sub-agent)
- [AH-0] Wrote `research/notes/ah0-g32-repairs.md` (R-4.2: Lemma 4.3 for all 45 ramified suppliers; R-5.1: codifferential formula with fetched citations, Zariski-open clause via the pointed Hurwitz space and algebraic bundle map μ). Sources fetched 2026-12-20: Ghigi arXiv:1809.06315v1; Frediani arXiv:2105.07947v2; Mohajer arXiv:2004.09678v1. Schoen 1988 numdam PDF reused (sha256 `3794a85d…dc73`, fetched in AF).
- [AH-1] Fetched Severn G34: https://hexagonmath.org/pdf/2610.00387v2 (200, application/pdf, 492 267 bytes, sha256 `ee285c82…cccb4`, "version 1.5", 21 Oct 2026); v3 does not exist (404). Text layer `/tmp/ah/g34.txt` (PDFKit, 1702 lines).
- Blind packets in `/tmp/ah-packets/` (outside the repo):
  - `ah0-g32-second-packet.md`: G32 Theorem A, Main notation, §2, §3, §4 complete, §6 complete, Appendix A, references, factual notes (Lemma 5.2 tuple; Prop. 4.5 as assertion).
  - `ah0-g32-repairs-schoen-packet.md`: G32 notation, §3.1, Def. 3.5, Lemma 3.6, §4.1 (Def. 4.1, Lemmas 4.2, 4.3), §5.1 (Lemma 5.1), references, the repairs note without its provenance comment, and `schoen/` (Schoen 1988 PDF, OCR text, page renderer).
  - `ah1-g34-degen-packet.md`: G34 Theorems A–C, §2, §3, Cor. 4.7 (statement and proof), §§6–9, Appendix A, references, factual notes.
  - No packet contains AF/AG/AE conclusions, reviews or verdicts.

SHA-256:
    479c18f1f24df0892f43c27940fee16ae4f4b1e5bdf08adcc7e9a4eb8b8b45d9  ah0-g32-second-packet.md
    9c67f54ebf324ffb409a472fa52bda6f5489349250b3ac9533b60fb9874bf165  ah0-g32-repairs-schoen-packet.md
    f365e6690f7444976349687be3ba3dfce0bd91efacf1a2eeaababd0b1f6e92eb  ah1-g34-degen-packet.md
    3794a85d4671d0fe95113b972bcbe708588e2884d52b36910727a3c363ecdc73  schoen/schoen1988.pdf
    51fe6c7449351fdaf40c40204621a1ac8b2897593a1a7288f35e0d9af3c55f5d  schoen/schoen1988.txt
    ac1608ea95befa4a61d8da1ff153c1ecb75c72d48b8d8c63b0c369d540e66ee1  schoen/render.swift

## Progress
- 03:18 [AH.0] Run started; configured identity `shizuku` present.
- 03:22 [AH.0] Repairs note written, G34 fetched, three packets built (hashes above). Phase AA rules appended unchanged below.
- 03:24 [AH.1–AH.4] Spawned four flat siblings in one batch: AH0SecondBlind (reviewer), AH0RepairsSchoen (reviewer), AH1G34DegenBlind (reviewer), AH1G34Comp (task, not blind). All under the strict NO-GIT rule; blind reviewers restricted to their packet and /tmp/ah-rev-k scratch, no preprint/certificate/companion fetches. Next: wait for all four.
- 03:34 [AH.4] AH1G34Comp finished (10.5 min): `research/experiments/ah1-g34-check.py` + `.out`, note `research/notes/ah1-g34-comp.md`. All printed finite data reproduced exactly: tuple product 1, group order 39 191 040, dim 17 ≥ 16, m_σ = 8, (4,4); Gram matrix S equal to the printed one; signature (4,4), det h = 6561 = Nm(−81ω), class 1 (split), I = K⟨b1..b4⟩ isotropic; 17 N_j reproduced (blocks equal the printed X_j), (H1)–(H4) hold, Q-span 16. UNVERIFIED: Lemma 7.2 = topological cup product, Prop. 7.1, Lemmas 8.1–8.2 (that these are the family's logarithms), the nilpotent-orbit implication. Worker reported: PDFKit text of pp. 28–29 garbles several X_j and the basis table (matrices read from rendered pages). Process slip reported: edited its own script with a python one-liner (own file only).
- 03:35 [AH.orch] Packet erratum for AH1G34DegenBlind: rendered pages 27–31 of the G34 PDF added to the packet (`/tmp/ah-packets/g34-pages/`, hashes below) and the reviewer told that the text layer of pp. 28–29 is unreliable for X_j and the basis table (extraction fact only; no verdict passed).
    6c2e0147…a510  g34-page-27.png; fd612ab3…adab  g34-page-28.png; 4702db61…2027  g34-page-29.png; ab623d7a…ddbfa8  g34-page-30.png; 168c4119…990b  g34-page-31.png
- 03:42 [AH.1] AH0SecondBlind finished (17.8 min): research/reviews/ah0-g32-second-blind.md. Lemma 4.3 VALID (all steps; second review); Prop. 4.6 VALID except Milne Lemma 3.1 used over C (GAP, repairable: citation; Milne Remark 1.6 or a one-line argument); §6: Prop. 6.1 VALID; Lemma 6.2 statement VALID, proof GAP repairable (the line labelled S(b,a) is its conjugate; the identity should read S(a,b) + conj S(b,a) = 0); Prop. 6.3 Gram matrix, det −2/81, signature (3,3), class −2 and four permutation classes COMPUTED in reviewer scratch. Hatcher fetch 404 (UNVERIFIED citation). Confidence 0.85.
- 03:42 [AH.orch] **Orchestrator error found and corrected:** section (b) of `ah0-g32-repairs-schoen-packet.md` was EMPTY. Cause: `sed '/<!-- PROVENANCE/,/-->/d'` with a one-line comment deletes to end of file, because sed looks for the range end only from the next line. The reviewer AH0RepairsSchoen reported 'repairs section empty'. Fix: wrote `/tmp/ah-packets/ah0-g32-repairs-text.md` (the note minus its provenance line; sha256 8d93c81d…b359) and sent it to the reviewer as a packet erratum, asking it to audit R-4.2 and R-5.1 before finalizing. The original packet file is left unchanged for the record (sha256 9c67f54e…f165).
- 03:45 [AH.2] AH0RepairsSchoen finished (21.2 min): research/reviews/ah0-g32-repairs-schoen-blind.md. R-4.2, R-5.1(a), R-5.1(b) VALID; each closes its gap, no new gap. Minor: Frediani citation is in §1/§4, not §2; ρ ≇ ρ̄ should be stated; the inertia wording in fact 2 should be softened; the pointed-Hurwitz-space fact is now CITED (Kanev arXiv:2205.06020; Romagny–Wewers). Schoen 1988: composite m is in scope (p. 5) but the printed proof of Lemma 2.8 (pp. 18–19) works only for prime m; composite m is treated nowhere else (§1, remarks, §3, 1998 Addendum); Schoen's own applications (Thm 3.2, Addendum) use m = 3 étale, so they are unaffected; proof-only gap, repaired by the Lemma 4.3 argument. Confidence 0.85 (Schoen finding 0.95). The orchestrator appended a marked errata section to research/notes/ah0-g32-repairs.md (items 1–4); the text above it is unchanged.
- 04:17 [AH.orch] Rerun by the orchestrator: `python3 research/experiments/ah1-g34-check.py > /tmp/ah-rerun/ah1-g34-check.out` — exit 0, 58.9 s, 64 asserts, last line `ALL ASSERTIONS PASSED`, stdout byte-identical to the committed `.out` (75 lines).
- ~04:45 (approximate; not read from the clock) [AH.orch] Sent AH1G34DegenBlind a time check (≈80 min elapsed): finish within ~15 min and record unresolved points as explicit open items.
- 04:48 [AH.3] AH1G34DegenBlind finished (84 min): research/reviews/ah1-g34-degen-blind.md. §§6–9 VALID: Prop. 7.1; §8 setting; Lemma 8.1 (Dettweiler–Wewers Thm 1.3, fetched); Lemmas 8.2–8.4; Prop. 8.5 (Schmid (4.12), fetched); Lemma 6.1; Thm 6.2; Lemma 9.1; (H1)–(H4) recomputed and matched to the page images. Lemma 7.2 GAP, repairable and inessential. No variational HC. Open item O1 UNRESOLVED: about 450 sampled tuple-stabilizer monodromies all preserve I; (a) sampling bias or (b) wrong operators (FALSE/structural). Confidence 0.70.
- 04:53 [AH.orch] Wrote research/notes/ah-g32-close-g34-triage.md and research/checkpoints/308-phase-ah.md. Decision: CONDITIONAL GO for AI, gated on O1 (AI-0 first). G32 Theorem A labelled VERIFIED at working level (Phase AA rule), unrefereed and not established. PROOF_DEPENDENCIES.json: 7 file keys (AHrepairs, AHsynth, AHcomp, AHrevG32second, AHrevRepairs, AHrevG34, AHfinal) and 8 nodes (AH.G32Repair42, AH.G32Repair51, AH.G32Second, AH.SchoenCompositeM, AH.G32ThmA, AH.G34Finite, AH.G34Degen, AH.G34O1) inserted textually; valid JSON, no duplicate keys, all 940 file paths exist, no dangling needs. Seven principal records and the AGENTS.md pointer (308, next free 309) updated by prepending. Bibliography titles for Kanev 2205.06020 and ADFIO 1507.05710 checked on arxiv.org/abs.
- [AH.orch] **Run ended.** One clean commit with the configured identity follows; no push. AI not started.

## Files changed in this phase
- New: research/state/ah-run.md; research/notes/ah0-g32-repairs.md (errata appended after review), research/notes/ah-g32-close-g34-triage.md, research/notes/ah1-g34-comp.md; research/reviews/ah0-g32-second-blind.md, ah0-g32-repairs-schoen-blind.md, ah1-g34-degen-blind.md; research/experiments/ah1-g34-check.py and .out; research/checkpoints/308-phase-ah.md.
- Updated (prepended / inserted): RESEARCH_STATE.md, VERIFIED_RESULTS.md, OPEN_PROBLEMS.md, FAILED_APPROACHES.md, RESEARCH_ROADMAP.md, BIBLIOGRAPHY.bib, PROOF_DEPENDENCIES.json, AGENTS.md.
- Not committed (outside the repo): /tmp/ah-packets/ (packets, Schoen files, G34 page renders, erratum file), /tmp/ah/ (G34 PDF and text, fetched sources), /tmp/ah-rev-{1,2,3}/ (reviewers' scratch), /tmp/ah-rerun/.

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

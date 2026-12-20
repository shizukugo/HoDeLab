# Phase AI state · Gated: O1 for Severn G34 (AI-0), conditional G34 audit (AI-1), G32 write-up fixes (AI-2)

**HEURISTIC — run record, not a proof file.** Started 2026-12-20 05:04 UTC. Synthesis checkpoint: 309. Only the orchestrator writes this file, PROOF_DEPENDENCIES.json, `research/checkpoints/309-phase-ai.md`, `research/notes/ai-g34-synthesis.md`, the AI-2 addendum in `research/notes/ah0-g32-repairs.md`, the principal records and AGENTS.md, and only the orchestrator runs git.

## Versions
- Python 3.9.6, python-flint 0.6.0; GAP 4.14.0 at `~/opt/gap-4.14.0/gap`; Apple swift (PDFKit).
- git HEAD at start: `e50d6fd`, working tree clean. Identity: repo-local `shizuku`. No pushing.

## Scope (from the request)
- Flat orchestration; sub-agents never spawn sub-agents; strict NO-GIT rule; disjoint outputs.
- **Stage 1 (hard gate):** Sub-agent 1 (O1 stabilizer search) writes only `research/experiments/ai0-g34-o1.py`, its `.out`, and `research/notes/ai0-o1-result.md`. No AI-1 sub-agent is spawned before the orchestrator reruns the script and reads the result.
- **Branch A (PASS):** three siblings — 2A blind review of G34 §§4–5 → `research/reviews/ai1-g34-s4-s5-blind.md`; 2B blind review of G34 §10 and Theorem B → `research/reviews/ai1-g34-s10-blind.md`; 2C computation of the 84-supplier identity → `research/experiments/ai1-g34-84suppliers.py` (+ `.out`) and `research/notes/ai1-g34-84suppliers.md`.
- **Branch B (FAIL):** no AI-1; orchestrator writes `research/notes/ai0-o1-refutation-arg.md`; one blind reviewer → `research/reviews/ai0-o1-refutation-blind.md`.
- **AI-2 (orchestrator):** two G32 write-up fixes (Milne Remark 1.6 with Lemma 3.1; Lemma 6.2 conjugation typo) appended to `research/notes/ah0-g32-repairs.md`.
- **Orchestrator:** rerun new scripts; write the synthesis note and 309; update records; one commit; stop. Do not start AJ.

## Progress
- 05:04 [AI.0] State file created; configured identity present; Phase AA rules appended unchanged below.
- 05:04 [AI-0] Spawned AI0O1Search (task, not blind; NO-GIT; outputs ai0-g34-o1.py/.out and ai0-o1-result.md). No AI-1 sub-agent spawned (hard gate).
- 05:06 [AI-2] Appended "Addendum AI-2" to research/notes/ah0-g32-repairs.md: F-4.6 (Milne Remark 1.6 alongside Lemma 3.1, Q̄ → C) and F-6.2 (Lemma 6.2 conjugation typo; the identity should read S(a,b) + conj S(b,a) = 0). Wording taken from research/reviews/ah0-g32-second-blind.md (lines 61, 100–102, 67, 141–143). Text above the addendum unchanged.
- 05:06 [AI.prep] Fact-finding for a possible Branch A (no sub-agent spawned):
  - G34 LaTeX source fetched from hexagon (API path weil-qsqrt3-v1.5.tex; 108 698 bytes; sha256 fc15af16…75ec). It gives clean packet text instead of the PDFKit layer.
  - Hexagon's file page lists only the .tex and .pdf ("raw download withheld by file policy" for the pdf); it has no supplementary data.
  - Zenodo record 23567073 (G34 v1.5, 2026-10-22, "isIdenticalTo" hexagon 2610.00387) has the files weil-sixfolds-qsqrt3.tex, weil-sixfolds-qsqrt3.pdf and weil-sixfolds-qsqrt3-certificates.zip (61 075 bytes). This is the likely source of the 84-supplier data.
  - Later Severn versions exist and are NOT audited: G32 v0.19 (Zenodo 24239608, 2026-11-15) and a claimed Lean 4 formalization (Zenodo 24241039; github benzsevern/g32-lean). Not checked; no Lean claim is made by this project.
- 06:01 [AI-0] AI0O1Search finished (56.2 min). research/notes/ai0-o1-result.md status line: "AI-0 RESULT: PASS (O1 RESOLVED - I MOVES)".
  - **Witness:** γ = [10, −9, 8, −7, −6, −5, 4, 5, 6, 7, −8, 9, −10] = β σ_4 β⁻¹ with β = [10, −9, 8, −7, −6, −5]. It fixes g exactly (h = 1, checked three ways). Its monodromy is a transvection that preserves S and sends b2 ∈ I outside I (rank 10 → 11).
  - **Search:** 349 of 237 500 tested stabilizer elements move I; braids of length 0–9 never do.
  - **Irreducibility certificate:** 8 stabilizer transvections whose vanishing classes span V_par, with a connected pairing graph; their algebra has dimension 64; trace(T₁T₂) = 7.
  - **UNVERIFIED:** Dettweiler–Wewers / Lemma 8.1 (not fetched by the worker).
- 06:05 [GATE] Orchestrator rerun `python3 research/experiments/ai0-g34-o1.py > /tmp/ai-rerun/ai0-g34-o1.out`: exit 0, 246.8 s, 54 asserts, ends "ALL ASSERTIONS PASSED", byte-identical to the committed .out. **Gate decision: BRANCH A** (AI-0 = PASS). Branch B not executed.
- 06:05 [AI-1] Branch A packets in /tmp/ai-packets/. Both are built from the author's LaTeX source (hexagon API, sha256 fc15af16…75ec, identical to the Zenodo 23567073 .tex), so no page images are needed:
  - `ai1-g34-s4-s5-packet.md`: preamble, §1.3, §2, §3, §§4–5, Remark 9.2 + Example 9.3, bibliography, factual notes;
  - `ai1-g34-s10-packet.md`: preamble, §1.3 + the §1.4 'From eightfolds to sixfolds' paragraph, §2, §10, bibliography, factual note (assume Theorem A).
  No AE–AI conclusions are included. SHA-256:
    9bad6fea5b2e24e7e939c009540cd6245de1f52ce75231c5da4814797a99b365  ai1-g34-s4-s5-packet.md
    41646d217f9331527f129c132104d3619bf2a40f45df8f3f224bca0a7e3e46c7  ai1-g34-s10-packet.md
- 06:06 [AI-1] Spawned three flat siblings: AI1G34S4S5Blind (reviewer; packet 2A), AI1G34S10Blind (reviewer; packet 2B), AI1G34Suppliers (task; 84-supplier identity, archive data only from Zenodo 23567073). NO-GIT, no nested spawning, disjoint outputs.
- 06:13 [AI-1b] AI1G34S10Blind finished (6.5 min): research/reviews/ai1-g34-s10-blind.md. Theorem B follows from Theorem A: Lemma 10.1 VALID; Prop. 10.2 VALID (every discriminant class covered: positive integer representative of [−1/t]; A×E×Ē split since [t][−m] = [1]; contraction nonzero, second class via α = 1+ω) except one GAP, repairable and minor (Poincaré-duality line also needs w_j ⊥ the mixed part of H²; closed by the same eigenvalue argument); proof of Theorem B VALID; no variational HC and no deformation statement. Caveat: §10 needs 'every' in Theorem A for the special non-simple A×E×Ē (orchestrator note: this is what G34 Thm 6.2 + Lemma 6.1 provide, reviewed VALID in AH). Confidence 0.93.
- 06:20 [AI-1a] AI1G34S4S5Blind finished (13.9 min): research/reviews/ai1-g34-s4-s5-blind.md. §§4–5 have no FALSE step and no structural gap. Lemma 4.3 (Schoen) GAP, repairable and expository: G34 has the same scope problem as G32 Lemma 4.2. The replacement lemma (G34 Lemma 4.4) is general and VALID, but the text applies it only to exponents m/2 with 4 | m, and an admissible ramified m = 6 supplier exists (s = 1 036 800, h = 52 773 120). Fix: use Lemma 4.4 whenever s > 0. §4.2, Prop. 4.6 and Cor. 4.7 VALID; Milne Remark 1.6 is needed for C, a citation refinement only. Thm 5.1 VALID; it was tested in GAP on G(3,3,3) and Q8 × G(3,3,3), 2 606 pairs, 0 violations. Example 9.3 arithmetic COMPUTED. Remark 9.2: 60 pairs and no quaternionic τ, from the library table 6_1.U4(3).2_2 (identification assumed). The 84-row identity is UNVERIFIED in the packet and is logically unnecessary given Thm 5.1. Confidence 0.80.
- 06:29 [AI-1c] AI1G34Suppliers finished (22.5 min): research/experiments/ai1-g34-84suppliers.py and .out, note research/notes/ai1-g34-84suppliers.md. Data: Zenodo 23567073 certificates zip (61 075 bytes, sha256 2e1730c9…fabe2e; md5 matches the API). Used only as data (subgroup generators, χ values, n_i); no archive code was run. All 84 rows recomputed from the paper's tuple and agree. X*(T) = Z^60 (60 pairs, no quaternionic τ with m_τ > 0); m_σ = 8. Every row admissible, with all branch exponents = m/2. e_σ = Σ n_i a(χ_i) exact; Σ|n_i| = 231; rows 42–44 are the three with m = 12 and s > 0; Example 9.3 is row 54. Discrepancies, wording only: Remark 9.2's '⟨x⟩ × Syl_p(C_G(x))' is not a direct product in 17 rows; the archive's rebuild script uses a different 20-reflection tuple with the same class datum, so rows are unaffected by Lemma 4.2.
- 06:32 [AI.orch] Orchestrator rerun `python3 research/experiments/ai1-g34-84suppliers.py > /tmp/ai-rerun/ai1-g34-84suppliers.out`: exit 0, 101.1 s, 56 asserts, ends "ALL ASSERTS PASSED", byte-identical to the committed .out (archive present at /tmp/ai-w2c/cert.zip).
- 06:32 [AI.orch] Wrote research/notes/ai-g34-synthesis.md and research/checkpoints/309-phase-ai.md.
  - Verdict: G34 Theorems A/B HEURISTIC, positively reviewed, not VERIFIED (two unreviewed repairs; §§2–3 not separately reviewed; §8 single review).
  - Recommendation for AJ: external specialist handoff (primary); AJ-1 and AJ-2 optional.
  - PROOF_DEPENDENCIES.json: 6 file keys (AIo1, AIsynth, AIsupp, AIrevS4S5, AIrevS10, AIfinal) and 5 nodes (AI.O1Resolved, AI.G34S4S5, AI.G34Identity84, AI.G34S10, AI.G34ThmAB), inserted textually. Valid JSON, no duplicate keys, all 946 file paths exist, no dangling needs.
  - Seven principal records and the AGENTS.md pointer (309, next free 310) updated by prepending.
- [AI.orch] **Run ended.** One clean commit with the configured identity follows; no push. AJ not started.

## Files changed in this phase
- New: research/state/ai-run.md; research/experiments/ai0-g34-o1.py and .out; research/notes/ai0-o1-result.md; research/experiments/ai1-g34-84suppliers.py and .out; research/notes/ai1-g34-84suppliers.md; research/reviews/ai1-g34-s4-s5-blind.md, ai1-g34-s10-blind.md; research/notes/ai-g34-synthesis.md; research/checkpoints/309-phase-ai.md.
- Updated: research/notes/ah0-g32-repairs.md (Addendum AI-2 appended); RESEARCH_STATE.md, VERIFIED_RESULTS.md, OPEN_PROBLEMS.md, FAILED_APPROACHES.md, RESEARCH_ROADMAP.md, BIBLIOGRAPHY.bib, PROOF_DEPENDENCIES.json, AGENTS.md.
- Not created: research/notes/ai0-o1-refutation-arg.md and research/reviews/ai0-o1-refutation-blind.md (Branch B not executed).
- Not committed (outside the repo): /tmp/ai-packets/, /tmp/ai-w1/, /tmp/ai-w2c/ (archive zip), /tmp/ai-rev-2a/, /tmp/ai-rev-2b/, /tmp/ai-rerun/, /tmp/ah/ (G34 .tex and PDF).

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

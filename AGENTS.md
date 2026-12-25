# AGENTS.md

Guidance for agents working in this repository: an open-ended research investigation of the **rational Hodge Conjecture**. This is mathematics, not software.

## Resume procedure
1. Read `RESEARCH_STATE.md`. The top line links the latest checkpoint; currently `research/checkpoints/327-phase-ba.md` (Phase BA; blind review of the (e)(II) components, blind review of the standalone Q(√−2) note and its clean v2, handoff/v3 release).
2. Read that checkpoint's "Unverified / pending" and "Next objective" sections before doing anything else.
3. Continue checkpoint numbering from the next free number (328+). Never renumber or delete old checkpoints.

## Principal records (keep all seven in sync after each milestone)
`RESEARCH_STATE.md`, `VERIFIED_RESULTS.md`, `OPEN_PROBLEMS.md`, `FAILED_APPROACHES.md`, `PROOF_DEPENDENCIES.json`, `RESEARCH_ROADMAP.md`, `BIBLIOGRAPHY.bib`.

## Layout
- `research/proofs/` — proof files (e.g. `x-*.md` for Phase X, `ix-*.md` for Phase IX).
- `research/reviews/` — independent adversarial referee reports.
- `research/hypotheses/` — plans and unreviewed drafts; never cite as established.
- `research/checkpoints/` — numbered recovery points.
- `research/reports/`, `research/experiments/`, `research/manuscripts/` — phase reports, reproducible computations, manuscripts.

## Rules of evidence
- Do not claim a proof or counterexample of the conjecture without complete, independently reviewed arguments. Classify every result (established, conditional, informally reviewed, rejected, open).
- Never assume unresolved conjectures (variational HC, standard conjectures, Tate, Kuga–Satake algebraicity, algebraicity of Hodge similarities) as inputs.
- Do not treat withdrawn results (e.g. the October 2026 K3-products preprint) as dependencies.
- Agreement among agents or numerical checks is not proof. No Lean certification may be claimed without actual successful formal verification.
- Preserve errors: correct by appending marked errata; never silently overwrite historical text.
- Distinguish generic/very-general statements from statements about specified members, and rational from integral coefficients.

## Workflow
- Use subagents for independent proofs and separate adversarial review; reviewers must not adopt the author's conclusions.
- Reports in English; user-facing summaries may be bilingual if requested.
- The repository is public under CC BY 4.0 (`LICENSE`, `README.md`). Never write absolute local paths, user or host names, or secrets into tracked files, blind packets or reviewer instructions; use repository-relative paths. Release record: `research/state/public-release.md`.
- Do not build software infrastructure; ordinary Markdown/JSON files only.

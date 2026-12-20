# HoDeLab handoff package v1 (2026-12-20)

This is a self-contained package for an external specialist. It contains our results on the rational Hodge conjecture for abelian varieties of Weil type, and the results of our audit of three recent unrefereed preprints. Only the paper is bilingual; everything else is in English.

## Attribution and scope

- **Our own results** (unrefereed):
  1. Part I of the paper (Phase Y): full joint connected symplectic monodromy for bigonal Prym constructions, and its Hodge-theoretic consequences for an explicit arithmetic tower.
  2. Part II of the paper: a splitness boundary. Weil sixfolds over Q(√−7) or Q(√−2) arising as χ-parts of Galois covers of P¹, with Schur index 1 and faithful quotient of order ≤ 168, are split.
  3. The finding that the printed proof of Schoen's (1988) Lemma 2.8 is complete only for prime m, and its repair.
  4. Written repairs to the audited preprints, each blind-reviewed.
  5. Exact computations of every finite input, including an explicit braid (O1) settling a monodromy question for Severn's G34 family.
- **Not ours:** the theorems of A. Silaev (Zenodo 25101941) and B. Severn (hexagon:2610.00246v3 "G32"; hexagon:2610.00387v2 "G34") are their authors' unrefereed claims. We report only the status of our audit. Two of them reached our internal standard "verified at working level" (Severn G32 Theorem A; Severn G34 Theorems A and B). That means independent blind review of every audited step plus exact computation of every finite input. It is **not** refereeing and does **not** make them established results.
- **Nothing in this package is a proof of the Hodge conjecture.** Statements about cases of it are made for explicitly described varieties under explicit hypotheses.

## Contents

```
handoff/v1/
├── README.md                      this file
├── paper/
│   ├── paper-en.md                full manuscript, English (Parts I–III)
│   ├── paper-zh.md                full manuscript, Chinese (Parts I–III; Part I is the project's existing Chinese edition)
│   ├── part1-phase-y-en.tex       LaTeX source of Part I (unchanged)
│   ├── part1-phase-y-en.pdf       PDF of Part I (English, unchanged)
│   └── part1-phase-y-zh.pdf       PDF of Part I (Chinese, unchanged)
├── proof-steps/                   English only
│   ├── 01-verdict-summary.md      consolidated verdict tables (checkpoints 307–310)
│   ├── 02-repairs-and-findings.md full repair texts, the Schoen finding, the O1 braid
│   └── 03-specialist-questions.md cover note (draft) and three focused questions
└── code/                          English only
    ├── run_all.sh                 verification runner (quick | full)
    ├── MANIFEST.md                scripts, what they check, runtimes, assert counts
    ├── expected.sha256            hashes of the committed reference outputs
    └── research/experiments/      the scripts (repository layout) and small reference outputs
```

## Reproduction

```
cd handoff/v1/code
bash run_all.sh quick        # about 3.5 minutes; verified 12/12 PASS on 2026-12-20
bash run_all.sh full         # about 45 minutes; adds the long computations and the Part II pipeline
```

Requirements:
- python3 with python-flint;
- a C compiler;
- GAP 4.14.0, at `~/opt/gap-4.14.0/gap` or set with `GAP=...`.

The runner copies `research/` to a temporary directory, runs each step there, and compares each output's SHA-256 with `expected.sha256`. See `code/MANIFEST.md` for the steps that are exit-only.

## Where to start

- **For a referee of the audited claims:**
  - `proof-steps/03-specialist-questions.md`;
  - `proof-steps/01-verdict-summary.md`;
  - `proof-steps/02-repairs-and-findings.md`.
- **For our own results:** `paper/paper-en.md` (or `paper/paper-zh.md`), Parts I and II.

## Provenance

The source repository is HoDeLab. Checkpoints 299 (Phase Y), 304a (splitness boundary), and 307–310 (audit) hold the full run records, blind-review reports and labels. Every number in this package comes from a committed script, with its exact command in the script header.

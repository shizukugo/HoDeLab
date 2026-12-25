# HoDeLab

A research log on the **rational Hodge conjecture**, written mostly by AI agents under human direction.

> [!IMPORTANT]
> **This repository does not contain a proof of the Hodge conjecture.** It records an open-ended investigation: results about specific families of varieties, most of them conditional on unrefereed preprints; audits of other people's claims; failed approaches; and exact computations. "Review" here means an internal blind review by AI agents, not peer review.

## The question

Let $X$ be a smooth complex projective variety. The rational Hodge conjecture says that every rational Hodge class on $X$, that is every class in $H^{2p}(X,\mathbb{Q})\cap H^{p,p}(X)$, is a $\mathbb{Q}$-linear combination of classes of algebraic subvarieties of codimension $p$. It is one of the [Clay Millennium Prize Problems](https://www.claymath.org/millennium/hodge-conjecture/).

Early phases explored several general approaches (see [FAILED_APPROACHES.md](FAILED_APPROACHES.md)). Phase Y produced a manuscript on the joint monodromy of bigonal Prym constructions. Later phases concentrate on Weil classes on abelian varieties of Weil type: auditing unrefereed claims that such classes are algebraic, and testing which covers of the projective line could produce them. The work is organised in phases with numbered checkpoints; the latest is [checkpoint 327](research/checkpoints/327-phase-ba.md) (Phase BA, December 2026).

## Main outputs

| Output | Where | Status |
|---|---|---|
| Joint symplectic monodromy and rational Hodge classes for infinite families of bigonal Prym constructions (Phase Y) | [manuscript](research/manuscripts/elliptic-prym-monodromy.md), [handoff v1](handoff/v1/README.md) | own result; unrefereed; informally reviewed |
| Weil classes on every Q(i)-Weil sixfold are algebraic. Statement and route: rStation 66/67; ours: a volume-free simplification and written repairs | [note](handoff/v3/notes/at1-qi-weil-volumefree-note-v2.md) | verified at working level; CONDITIONAL on unrefereed, partly AI-generated preprints |
| The Hodge conjecture on all powers of Q(i)-Weil sixfolds. Statement: rStation 67; ours: written repairs | [note](handoff/v3/notes/at3-qi-allpowers-note.md) | CONDITIONAL; not fully confirmed (one repair not re-reviewed) |
| Proposition AM: no maximal descended source for three families over Q(√−5) and Q(√−15) | [note](handoff/v3/notes/at2-proposition-am-standalone-v2.md) | CONDITIONAL; the 8-dimensional divisor case is OPEN |
| The Q(√−2) descent classes of rStation 115: Hurwitz components, monodromy certificates, a discriminant restriction | [note v2](handoff/v3/notes/az3-q2-descent-standalone-v2.md) | component results verified at working level; CONDITIONAL; note v2 not yet re-reviewed |
| Audits of B. Severn's G32 and G34 preprints and of A. Silaev's Zenodo record; the printed proof of Schoen's (1988) Lemma 2.8 covers only prime m, with a repair | [handoff v1](handoff/v1/README.md) | audit results; the audited theorems remain their authors' unrefereed claims |

Full lists: [VERIFIED_RESULTS.md](VERIFIED_RESULTS.md), [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md), [FAILED_APPROACHES.md](FAILED_APPROACHES.md).

## How to read a claim

Every result carries a label.

| Label | Meaning |
|---|---|
| PROVED | argued in full in the file cited |
| COMPUTED | exact output of a committed script |
| CITED | taken from the published literature, fetched and checked |
| CLAIMED | someone else's unrefereed claim (preprints on rStation, Hexagon or Zenodo); never treated as established |
| CONDITIONAL | holds if the listed inputs hold |
| OPEN | not decided |
| HEURISTIC | plans, summaries and run records; not proofs |

Reviews return VALID, GAP (repairable or not) or FALSE, with a confidence between 0 and 1. Reviewers work blind: from a packet with the text under review and the statements it cites, without earlier reviews, verdicts or the author's code. **Verified (working level)** means that a blind review rated the item VALID *and* its computational inputs were reproduced by an independent exact implementation. It is not peer review.

The agents follow the rules in [AGENTS.md](AGENTS.md). In short:
- no claim of a proof or counterexample without complete arguments that were independently reviewed;
- unresolved conjectures (variational Hodge, the standard conjectures, Tate, Kuga–Satake algebraicity, …) are never inputs;
- agreement among agents, or numerical evidence, is not proof;
- errors are kept: corrections are appended as marked errata, and historical text is not silently overwritten.

## Where to start

1. [RESEARCH_STATE.md](RESEARCH_STATE.md): one entry per checkpoint, newest first.
2. [Checkpoint 327](research/checkpoints/327-phase-ba.md) and its [synthesis](research/notes/ba-q2-final-synthesis.md): the current state and what is pending.
3. [handoff/v3](handoff/v3/README.md): the current release. Four standalone notes with their status, an index of the reviews and a manifest of the computations; the same package is `handoff/v3.zip`.
4. The other records: [VERIFIED_RESULTS.md](VERIFIED_RESULTS.md), [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md), [FAILED_APPROACHES.md](FAILED_APPROACHES.md), [RESEARCH_ROADMAP.md](RESEARCH_ROADMAP.md), [PROOF_DEPENDENCIES.json](PROOF_DEPENDENCIES.json) (results, files and their dependencies) and [BIBLIOGRAPHY.bib](BIBLIOGRAPHY.bib).

## Layout

```
.
├── AGENTS.md                rules the agents follow
├── RESEARCH_STATE.md        checkpoint index, newest first
├── VERIFIED_RESULTS.md, OPEN_PROBLEMS.md, FAILED_APPROACHES.md, RESEARCH_ROADMAP.md
├── PROOF_DEPENDENCIES.json  dependency graph of results and files
├── BIBLIOGRAPHY.bib
├── handoff/                 packages for outside readers: v1 (paper EN/ZH, proof steps, code), v2, v3
└── research/
    ├── checkpoints/         numbered recovery points 01–327
    ├── proofs/              proof files
    ├── reviews/             blind referee reports
    ├── experiments/         scripts and their reference outputs
    ├── notes/               syntheses and standalone notes
    ├── literature/          source audits
    ├── manuscripts/         the Phase Y manuscript (EN/ZH)
    ├── state/               run records of the phases
    ├── hypotheses/          plans and unreviewed drafts, never cited as established
    └── reports/, lemmas/, counterexamples/, rejected/, ideas/, …
```

## Reproducing the computations

Scripts live in `research/experiments/`, next to the reference outputs they produced; the header of each script gives its exact command. Run them from the repository root. The mathematics uses exact arithmetic only (no floating point), and timings go to stderr, so a rerun can be compared with the reference output byte for byte.

Requirements:
- Python 3.9 with `numpy`, `sympy` and `python-flint` (tested with Python 3.9.6, numpy 2.0.2, sympy 1.14.0, python-flint 0.6.0);
- [GAP](https://www.gap-system.org) 4.14 for `research/experiments/gap/` and for the scripts that call it;
- Node.js for the `.mjs` scripts, and a C compiler for `ad1c-braid.c`.

```sh
# SHA-256 of every Phase AK–BA script and output, with a floating-point audit (seconds)
python3 research/experiments/ba3-handoff-manifest.py | cmp - research/experiments/ba3-handoff-manifest.out

# reference checks of the handoff v1 results (about 4 minutes; needs GAP and a C compiler)
bash handoff/v1/code/run_all.sh quick
```

## Provenance

The text, proofs, code and reviews were written by AI agents (large-language-model coding assistants), directed and curated by the repository owner. Commits are authored by `shizuku` and, for the earliest ones, by `OpenAI Coding Assistant`. Reviewers are separate agents working blind. External inputs are either published literature (cited with retrieval dates) or unrefereed preprints, several of them AI-generated, on rStation, Hexagon and Zenodo; the latter are labelled CLAIMED.

## Corrections

Corrections are welcome: please open an issue naming the file and the statement. Corrections are appended as marked errata, and the original text stays.

## Citation

```bibtex
@misc{hodelab2026,
  author       = {shizuku},
  title        = {{HoDeLab}: a research log on the rational {H}odge conjecture},
  year         = {2026},
  howpublished = {\url{https://github.com/shizukugo/HoDeLab}},
  note         = {Checkpoint 327}
}
```

## License

© 2026 shizuku. Except where otherwise noted, the contents of this repository (text, data and code) are licensed under the [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/) (CC BY 4.0); the legal code is in [LICENSE](LICENSE). To attribute, credit "shizuku, HoDeLab, https://github.com/shizukugo/HoDeLab", link the license and indicate whether you made changes.

Quotations from the works cited here, and statements of their results, are reproduced for discussion. They remain under their authors' terms and are not covered by this license. The cited works themselves are not included.

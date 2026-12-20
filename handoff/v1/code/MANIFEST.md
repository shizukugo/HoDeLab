# Code manifest (HoDeLab handoff v1)

All scripts are copies of the committed scripts in the source repository's `research/experiments/` and keep the same paths. Run them from this directory, which plays the role of the repository root, or use `run_all.sh`.
- `run_all.sh` runs everything in a temporary copy and compares each output by SHA-256 with `expected.sha256`, which holds the hashes of the committed outputs in the source repository.
- **Requirements:** python3 (tested with 3.9.6), python-flint 0.6.0, a C compiler, and GAP 4.14.0. GAP's path is set by `GAP=...` for the runner; `ah1-g34-check.py`, `ai1-g34-84suppliers.py`, and `ai0-g34-o1.py` through ah1, use `~/opt/gap-4.14.0/gap`.
- **Arithmetic:** all of it is exact (fractions, Q(ω) pairs, python-flint, GAP). No floating point enters any claimed check.

"Runtime" is the wall time measured in the source runs on the project machine (Apple silicon, 2026-12-19/20). "assert lines" counts the lines containing the word `assert`, a proxy for the number of distinct assertion statements. For the Phase Y records it counts within their Python fences. GAP scripts signal failure through `Error` or a printed `false` that the paired Python step checks, so they show "—".

| Step in `run_all.sh` | Script (under `research/experiments/`) | Checks | Runtime | assert lines | Compared | Mode |
|---|---|---|---|---|---|---|
| Y arithmetic | `y-arithmetic.md` (Python fences) | Part I finite arithmetic | < 1 s | 60 | exit only | quick |
| Y counts | `y-counts.md` | Part I ramification and defect counts | ~1 s | 50 | exit only | quick |
| Y endpoint model | `y-model.md` | Part I endpoint model calculation | ~3 s | 16 | exit only | quick |
| AE1 invariants | `ae1-invariants.py` (imports `ac-validate.py`) | Silaev T1/T2 genus, Hodge data, polarization, discriminant | ~1 s | 15 | sha256 | quick |
| AE3 structure | `ae3-structure.py` (imports ae1) | T1/T2 structure, finite steps of Silaev §5 | < 1 s | 17 | sha256 | quick |
| AD1 denominators | `gap/ad1c-denominators.g` | denominators for Cor. C\* (Part II) | 4 s | — | sha256 | quick |
| AG2 G32 characters | `ag2-severn-chars.g` | m_τ, (3,3), genus 505 441, X*(T) = Z^44 ⊕ (Z/2)^4 | 2 s | — | sha256 | quick |
| AG2 G32 table | `ag2-severn-table.py` | 51 printed rows consistent; identity by addition | < 1 s | 4 | sha256 if `/tmp/severn.txt` and `/tmp/ag/g32cert` exist, else exit only | quick |
| AG2 G32 rows | `ag2-severn-rows.g` | all 51 suppliers recomputed from the group (archive data only) | 26–32 s | — | sha256 | quick |
| AG2 G32 match | `ag2-severn-match.py` | recomputed rows against printed Table 1 | < 1 s | 0 | sha256 | quick |
| AH1 G34 finite data | `ah1-g34-check.py` | tuple, order 39 191 040, m_σ = 8, (4,4), split Gram matrix, 17 N_j = printed X_j, (H1)–(H4) | 58–59 s | 63 | sha256 | quick |
| AI1 G34 84 suppliers | `ai1-g34-84suppliers.py` | X*(T) = Z^60; all 84 rows; e_σ = Σ n_i a(χ_i); Σ\|n_i\| = 231 | 101–104 s | 55 | sha256 if `/tmp/ai-w2c/cert.zip` exists, else exit only | quick |
| AF2 G32 class and rank | `af2-severn-g32.py` (imports ae1) | class [−2], signature (3,3); rank 9 (two primes, checked divisions) | 104.5 s | 62 | sha256 | full |
| AF3 eightfold check | `af3-eightfold-check.py` | split-eightfold pairings; χ(F,F) for Markman n = 4 | 133.7 s | 26 | exit only (prints its runtime) | full |
| AG2 Silaev dim 35 | `ag2-silaev-dim35.py` | dim Lie(Mon⁰) = 35 for all 12 N = 8 families (66 placements) | 124.6 s | 11 | sha256 | full |
| AI0 G34 O1 search | `ai0-g34-o1.py` (imports ah1) | the O1 braid, irreducibility certificate | 246.8 s | 51 | sha256 | full |
| AD1 scans | `gap/ad1c-scan.g` (reads `gap/ad1-lib.g`) with FIELDNO 1, 2 | Part II enumeration and exact realizability | 95 s, 445 s | — | sha256 | full |
| AD1 braid orbits | `ad1c-braid.py`, `ad1c-braid.c` | Part II: every braid orbit mod Inn, Q(√−7) | 1 s (Python), 42 s (C) | 5 | sha256 | full |
| AD1 classes | `ac2-disc.py` on the scans and orbit files | Part II discriminant classes (self-test NONSPLIT first) | ~3 min, ~3 min, 647 s, ~3 min | 19 | sha256 | full |
| AD1 summary | `ad1c-summary.py` | Part II final table | < 1 s | 0 | sha256 | full |

**Totals.**
- Quick mode: 12 steps, about 3.5 minutes. **Verified on 2026-12-20: 12/12 PASS**, 197 s.
- Full mode: 26 steps (12 quick + 14 more), about 45 minutes. Not run as a whole for this handoff. Each full-mode script was rerun individually in its own phase, with byte-identical output:
  - af2 (AF);
  - ag2-silaev-dim35 (AG);
  - ai0 (AI);
  - the AD pipeline (AD; compressed-input reruns identical).

**Note on the Phase Y records.** `y-arithmetic.md`, `y-counts.md` and `y-model.md` are verbatim copies of the repository records. Their few relative links (to the manuscript and to repository reviews) refer to the source repository layout and do not resolve inside this package. The manuscript itself is `../paper/part1-phase-y-en.tex` and Part I of `../paper/paper-en.md`.

**Not included** (source repository only): the AC.2 search data and `ad1c-compare.py`, a consistency check against AC.2 that needs the 2.7 MB `gap/ac2-reduced-1.txt.gz`; the large scan record files `gap/ad1c-scan-{1,2}.txt.gz`, which the full mode regenerates; and Severn's certificate archives (fetched at run time to `/tmp`, data only).

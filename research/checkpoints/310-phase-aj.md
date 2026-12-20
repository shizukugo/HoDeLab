# Checkpoint 310 · Phase AJ: G34 closed to working level (AJ-1), handoff package v1 (AJ-2), next proving target (AJ-3)

**HEURISTIC / COMPUTED — 2026-12-20.** Flat orchestration: four sibling sub-agents (three blind reviewers and one scout), then the orchestrator built the handoff package. Run record: [aj-run.md](../state/aj-run.md). The audited preprints are unrefereed. This run proves no new case of the Hodge conjecture.

## AJ-1 · Severn G34 (hexagon:2610.00387v2) closure

| Item | Verdict | Evidence |
|---|---|---|
| R-G34-4.3: Lemma 4.4 for every ramified supplier | **VALID**; closes the gap, no new gap. The defect is wider than stated: every ramified G34 supplier has even m ≥ 4, so none is covered by Schoen's printed proof | [repairs review](../reviews/aj1-g34-repairs-blind.md) (0.88); [repairs](../notes/aj1-g34-repairs.md), errata appended |
| R-G34-10: Poincaré-duality line of Prop. 10.2 | **VALID**; closes the gap, no new gap (exact model, ε = −3) | same |
| §§2–3 (set-up, moduli, Hurwitz spaces, Prop. 3.1, Prym–Tyurin factor, Lemmas 3.3, 3.5) | **VALID with 4 minor repairable gaps:** Prop. 3.1 convention; Lemma 3.5 needs only local families (Z(G₃₄) has order 6); independence of v needs m_σ even (holds: m_σ = 8); a miscited moduli fact. No FALSE, no structural gap | [§§2–3 review](../reviews/aj1-g34-s2-s3-blind.md) (0.85) |
| §8 (dominance at a maximal degeneration): second review | **VALID** (0.88); one minor repairable gap (common-sign argument; forced by Schmid + (H3)) and one wording slip. (H1)–(H4) recomputed at both levels. An I-moving stabilizer braid was found independently. No variational HC; no cycles moved | [§8 second review](../reviews/aj1-g34-s8-second-blind.md) |
| **G34 Theorems A and B** | **VERIFIED at working level** (Phase AA rule). Every audited step is positively blind-reviewed (§8 twice); the substantive repairs are reviewed VALID; all finite inputs are exact (AH, AI); O1 is resolved twice independently. Minor presentation repairs are outstanding. §§11–12 (Theorem C, type III) not audited. Unrefereed and **not established**; these are Severn's claims | 308–310 |

## AJ-2 · Handoff package `handoff/v1/` (exact manifest)

```
README.md
paper/paper-en.md            (Parts I–III, English; Part I = Phase Y manuscript, byte-identical; checked)
paper/paper-zh.md            (Parts I–III, Chinese; Part I = existing zh edition, byte-identical; checked)
paper/part1-phase-y-en.tex   paper/part1-phase-y-en.pdf   paper/part1-phase-y-zh.pdf   (unchanged copies)
proof-steps/01-verdict-summary.md   proof-steps/02-repairs-and-findings.md   proof-steps/03-specialist-questions.md
code/run_all.sh   code/MANIFEST.md   code/expected.sha256
code/research/experiments/  : ac-validate.py, ac2-disc.py, ad1c-braid.py, ad1c-braid.c, ad1c-summary.py,
                              ae1-invariants.py, ae3-structure.py, af2-severn-g32.py, af3-eightfold-check.py,
                              ag2-silaev-dim35.py, ag2-severn-chars.g, ag2-severn-rows.g, ag2-severn-table.py,
                              ag2-severn-match.py, ah1-g34-check.py, ai0-g34-o1.py, ai1-g34-84suppliers.py,
                              y-arithmetic.md, y-counts.md, y-model.md, and 18 small reference outputs (.out)
code/research/experiments/gap/ : ad1-lib.g, ac2-faithful.g, ad1c-scan.g, ad1c-denominators.g (+ 2 .out)
```
That is 56 files, 2.5 MB.
- **Language:** only the paper is bilingual (EN + ZH); the proof steps and code are English only.
- **Paper structure:** Parts II (splitness boundary) and III (exact audit findings) were written for the handoff. The Chinese text is a faithful translation of them. Our own results are separated from the audited claims, and the paper says so in its front matter.
- **Checks:**
  - `bash -n code/run_all.sh` OK; all 21 referenced scripts exist.
  - `bash run_all.sh quick`: 12/12 PASS (197 s).
  - Full mode (26 steps, about 45 min) was not run as a whole; each of its scripts had byte-identical reruns in its own phase.

## AJ-3 · Next proving target (scout; [aj3-next-proving-target.md](../notes/aj3-next-proving-target.md))

**Top recommendation for AK: Weil sixfolds over Q(i) of discriminant [−7]**, then [−21] and [−11].
- **Status:** genuinely open in the refereed literature and not claimed by Severn or Silaev.
- **A competing claim exists:** an unrefereed AI-platform preprint (rStation 67) claims every Q(i) discriminant through a "hypersurface transfer" (its Thm B).
- **Invariants:** moduli dimension 9; K = Q(i); a candidate group is W(E₈)·μ₄ (Schur index 1 automatic); m_σ = 6 and (3,3) hold on 257 class data.
- **Direct-source survey:** 46/56 twelve-point data were computed; 44 are split and 2 nonsplit of class [−3]. No direct source of a class involving 7 was found at degree 8.
- **First AK test:**
  1. finish the discriminant survey over all data and braid orbits, in committed scripts;
  2. compute the discriminant and codifferential rank (expected 15) of the 18-point eightfold datum;
  3. blind-review rStation 67 Thm B.
- **Main risk:** Thm B may have a gap, and success would confirm an existing unrefereed claim rather than be first.
- **Alternatives:**
  - (2) nonsplit sixfolds over Q(√−5) or Q(√−15) via ramified symbols, then Q(√−2) through a non-Galois descent list;
  - (3) split Q(i) eightfolds, which have no known source.
- **Evidence caveat:** the scout's COMPUTED facts come from uncommitted scratch scripts (`/tmp/aj-w4/`), so they count as HEURISTIC until AK commits them. Its two short PROVED arguments are not reviewed.

## Unverified / pending
- G34 minor presentation repairs (§§2–3 items 1–4; the §8 sign argument; wording).
- G34 §§11–12 not audited.
- Silaev: not VERIFIED (Prop. 5.3 has one review; L0 citation).
- AJ-3 scout computations uncommitted.
- The full mode of `run_all.sh` was not run end to end.

## Next objective
None authorized. Phase AK has not been started. If asked: the AJ-3 top target and its first test, with the user deciding whether to send the handoff package.

## Specialist questions
See `handoff/v1/proof-steps/03-specialist-questions.md`:
1. the §8 maximal-degeneration dominance criterion;
2. Schoen (1988) Lemma 2.8 for composite m and its repair;
3. the product argument for the non-simple eightfold A × E × Ē.

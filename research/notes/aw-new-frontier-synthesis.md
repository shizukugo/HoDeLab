# Phase AW synthesis · divisor arc closed (OPEN); new frontier map and target selection

**HEURISTIC — orchestrator synthesis, 2026-12-21.** Run [aw-run.md](../state/aw-run.md); checkpoint [323](../checkpoints/323-phase-aw.md). Not a proof of the Hodge conjecture.

## 1. Closure of the AU/AV divisor arc
The 8-dimensional divisor case of rStation 115 §6 (G27, 12 reflections, Q(√−15)) is **closed as OPEN** (checkpoints 321–322). A surviving divisor would be one of finitely many level-1 atypical Hodge-locus components (excess 8) with dense monodromy and infinite-index π₁ image; no local, infinitesimal, finite-index or Zilber–Pink argument excludes it.

## 2. Frontier map (AW-1, [note](aw1-unresolved-fields-frontier.md); δ = Hermitian discriminant class, split = Markman's −1)
| K | split δ | nonsplit δ |
|---|---|---|
| all K | CLAIMED/preprint: Markman arXiv:2502.03415v2 Thm 1.5.1 (not refereed) | — |
| Q(i) | Markman | CLAIMED all δ, all powers (rStation 66/67); our volume-free verification at working level |
| Q(√−3) | Markman | PROVED one class (Schoen 1998); CLAIMED all δ (rStation 56, Severn G34) |
| Q(√−2) | Markman | CLAIMED only a 2-parameter family at δ = [5] (rStation 279); **open** on full domain |
| Q(√−5), Q(√−15) | Markman | CLAIMED only 1-parameter families; Prop AM OBSTRUCTS maximal descended reflection sources; divisor case OPEN |
| Q(√−6) | Markman | small families claimed (rStation 263) |
| Q(√−7), −10, −11, −13, −14, −19, −23 … | Markman | **no claim found** |
Fourfolds: no open Weil-class case modulo refereeing of Markman (Schoen for Q(√−3)).

## 3. Candidate shortlist (AW-2 [note](aw2-new-cover-families.md), AW-3 [note](aw3-transfer-and-geometric.md))
| rank | candidate | K, δ | moduli vs period | descent | cycle supply | status |
|---|---|---|---|---|---|---|
| 1 | rStation 115 descent classes over Q(√−2): G31·μ8, W(E8)·μ8, ⟨W(F4), φ/√2⟩·μ4 | Q(√−2), nonsplit (if non-split) | 9-dim sources (maximal) | descended | via descent framework (rStation 115, unrefereed) | **untreated by Prop AM**; our Theorem A + B2 code applies directly; risk: Severn heuristic predicts split |
| 2 | E3: W(E8)×μ3 eightfold, M = 6, rank 15 (COMPUTED) | Q(√−3), all δ via transfer | 15 / 16 (hypersurface) | descent-free | rStation 66 at M = 6 (CLAIMED; reviewed only at M = 2) | new second route for a field already claimed (rStation 56, Severn) — verification value, low novelty |
| 3 | G24 / 2.L2(7)×C2 sixfold families | Q(√−7) | 9 / 9 | descent-free | M = 2 or 4 | rStation 75 claims split discriminant only — no nonsplit gain |
| 4 | C3≀S5, C4≀S5 non-reflection sixfolds | Q(√−3), Q(i) | 9 / 9 (count only) | descent-free | M | 3, 4 | ρ probably induced ⇒ rank likely too low |
Structural negatives: elliptic/higher-genus bases fail (PROVED, dimension count); no balanced descent-free tuple over Q(√−2), Q(√−11), Q(√−15), Q(√−19) within bounds (COMPUTED); eightfold U(4,4) cover data exist only for Q(i), Q(√−3) when dim ρ ≤ 13 (PROVED modulo unfetched reflection-group classification); non-cover constructions (Kuga–Satake, intermediate Jacobians, Pryms) give no non-circular cycle supply beyond Markman.

## 4. Verification
aw2: exit 0, ~90 s; `.out` made byte-reproducible by the orchestrator (runtime line moved to stderr; erratum appended to the aw2 note); two runs identical. aw3: exit 0, 150 s, byte-identical. Float grep empty for both. AW-1 scratch scripts in /tmp were not committed (labelled in its note).

## 5. Recommendation for Phase AX
**Single target: the three rStation 115 descent classes over Q(√−2)** (G31·μ8, W(E8)·μ8, ⟨W(F4), φ/√2⟩·μ4): compute Hurwitz components and B2/B1 certificates with the Proposition AM machinery, and in parallel determine exactly whether their balanced members have split or nonsplit discriminant (the decisive question for novelty). Outcome either extends Proposition AM to Q(√−2) or identifies an unobstructed nonsplit Q(√−2) source. Secondary (verification): blind review of rStation 66 at M = 6 for E3.

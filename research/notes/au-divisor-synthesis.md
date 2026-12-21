# Phase AU synthesis · the 8-dimensional divisor case (G27, 12 reflections, Q(√−15))

**HEURISTIC — orchestrator synthesis, 2026-12-21.** Run [au-run.md](../state/au-run.md); checkpoint [321](../checkpoints/321-phase-au.md). Not a proof of the Hodge conjecture. Question: rStation 115 v1 §6 (unrefereed), N′ = 12 divisor case for family (a).

## AU-1 — blind review of the AN-5 note — [review](../reviews/au1-an-divisor-note-blind.md): **GAP, 0.8**
- Counts recomputed exactly and matched (2 733 types; 1 660 silent = 444/643/454/119 by r; 20 incompatible); GAP enumeration and 136 certificates not rerun.
- Lemma 1.1 VALID (0.85); §2 limiting MHS VALID (0.8); Theorem 5.4 VALID as a conditional (0.75); §7 conclusion VALID, item 2 heuristic.
- **Main finding:** a 7-dim component S of D̄ ∩ ∂ may be a whole component of a codimension-2 (two-node) stratum; the one-node analysis does not cover it, so the residual list R1–R5 is incomplete — add **R6 (deep strata)**. Minor: Lemma 3.4 must name the character field Q(√−3, √5); k = 6 piece swap; incompatible-type application depends on unshown certification of B pieces.

## AU-2 — exact infinitesimal attack on the 1 660 silent types — [note](au2-g27-silent-infinitesimal.md)
| criterion | ruled out (of 1 660) | status |
|---|---|---|
| G: graded log-IVHS / Kodaira–Spencer rank on hyperplanes ⊃ T_pS | **0** | PROVED vacuous (explicit witnesses on all 1 660) |
| M: normal weights / semisimple local monodromy | **0** | PROVED vacuous |
| X: gluing datum on Gr₂ (Griffiths infinitesimal invariant of the node extension) | 96 on all Nielsen pairs (+137 on some) | CONDITIONAL on unverified (H1) Schur rigidity over S and (H2) injectivity at a general point of S |
Remaining: 444 (r = 0, pure limit), 983 X-matched (incl. all 119 with r = 3), 137 partial. **Unconditionally eliminated: 0.** Script verified by the orchestrator: exit 0, 230 s, byte-identical `.out`, no floating point.

## AU-3 — global obstruction — [note](au3-divisor-global-obstruction.md)
- Lemma T (PROVED, witnesses COMPUTED): no codimension-1 Lie triple system in the SU(3,3) tangent space ⇒ no 8-dim equivariant subdomain.
- Theorem 1 (PROVED, citing André, Moonen, Cattani–Deligne–Kaplan): a surviving D has Zariski-dense SU(3,3) monodromy, σ-fixed traces, is an algebraic component of the Hodge locus of Hom(U, U^σ), and is an atypical intersection (dim 8 vs expected 0). Not contradictory with proved Zilber–Pink-type results.
- Theorem 2 (PROVED, conditional): if π₁(D) → π₁(𝓗) has finite-index image, the Proposition AM certificates exclude D. Finite index is unverifiable for an unknown Hodge-locus divisor.
- Proposition 3 (PROVED; evaluation OPEN): rank ≤ 1 condition on a 9×9 Higgs-field map at a generic point of D; no explicit point available.
- R1–R5: none closed. Script verified: exit 0, byte-identical.

## Decision for Phase AV: **NO-GO** on closing the divisor case by boundary/infinitesimal enumeration
The case is not closing toward a full no-go theorem with current methods. The irreducible obstruction is precisely: **a surviving D is an atypical, algebraic Hodge-locus divisor with Zariski-dense monodromy whose π₁-image has infinite index** — exactly the regime where all local (boundary, IVHS) and finite-index (Theorem A) tests are silent. Possible future directions (not recommended as the next phase without new input): (i) unconditional Zilber–Pink for this VHS; (ii) proofs of (H1)/(H2) to upgrade the 96 conditional exclusions; (iii) an explicit point of 𝓗 to evaluate Proposition 3; (iv) the two-node strata R6. Recommendation: record the divisor case as OPEN with this precise obstruction and pivot (e.g. refereed publication of the Q(i) and Proposition AM notes, or other fields).

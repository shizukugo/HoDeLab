# 301d · AA.4 — Phase AA stop report under the amendment

**HEURISTIC — decision.** Read [run state](../state/aa-run.md) first. [301](301-phase-aa.md) and [301a](301a-aa-gate.md) are historical. The amendment replaces the publication gate, not the dependency warning. [301b](301b-aa-frontier.md) and [301c](301c-aa-candidates.md) record the resumed work. **No OPEN example identified in the tested constructions.** This triggers the first remaining stop. No AA.3 proposal, pilot, or blind review; no new phase.

**CITED / CONDITIONAL — frontier.** Source keys below refer to the [extended register](../literature/aa-frontier.md), fetched 2026-12-19 UTC. Labels concern the stated generators. S and T are unrefereed classifications; the claims of exhaustiveness, especially the product enumeration, have not been independently checked.

| General problem | Status | Evidence |
|---|---|---|
| Split imaginary-quadratic Weil plane and reductions by changing polarization | COVERED-CONDITIONAL | M2 Thm 1.5.1, W Thms 1.1, 3.1; S, T |
| Gaussian and Eisenstein sixfold determinant claims for all discriminants | COVERED-CONDITIONAL | E/Ga Thms A; platform preprints, not referee reports |
| General residual nonsplit sixfolds, including sextic multiplication and quaternionic cases outside criteria | OPEN | S §11, T Thm C, R §1; individual covered families excluded |
| Balanced determinant over a larger CM field on the sixfold itself | COVERED | [Rank argument](../literature/aa-frontier.md); only divisors survive balance |
| Entirely CM case | COVERED-CONDITIONAL | C Thm 1.1 |
| Quartic fourfold–surface mixed classes outside known loci, general matching problem | OPEN | S Thms A–D, §11; not a verdict on every individual point |

**PROVED / CONDITIONAL — tested candidates.** [Exact hypotheses, derivations and limitations](../notes/aa-candidates.md). Group and multiplicity deductions are internally checked only. The summary preserves the good-pencil, full moving branch and genericity restrictions of the proofs.

| Concrete output | Status | Evidence |
|---|---|---|
| Balanced primitive cubic and quartic covers: determinant lines | COVERED | Mo Prop. 4.7(i), Sch Thm 2.0, Cor. 3.1 |
| Picard pair and bigonal products with elliptic repetitions or complementary threefold | COVERED | FF Thm 1.2, [elliptic contraction](../literature/aa-frontier.md), Zr Thm 1.2 for the moving example |
| Cyclic compositum with distinct elliptic CM partners: non-Weil mixed summand | COVERED-CONDITIONAL | S Table 1 and Thm C; G + C at tensor-generic points |
| Original common fibre with stipulated type-I groups | COVERED | MZ (3.2); only divisors needed. Prescribed extra endomorphisms at other fibres UNVERIFIED. |

**HEURISTIC — evidence and sensitivity.** Reread the proof-bearing sections for the summary; no independent review of a new theorem. Exact command: `node research/experiments/aa-weights.mjs` ([committed script](../experiments/aa-weights.mjs)). If M2 were withdrawn, the general low-dimensional attribution through M and the M2-based split, rescaling and quaternionic deductions would lose that justification. W's related secant argument would require a separate assessment. The tested examples have the alternative routes listed above; the stop does not depend on M2.

## Unverified / pending · specialist questions

**UNVERIFIED.** Can the non-CM product enumeration in S be independently checked, including the cyclic surface's transcendental summand rather than its vanishing exterior square over the CM field? Which nonsplit determinant data outside the Gaussian and Eisenstein fields now have full-domain cycle constructions rather than selected Hurwitz loci? Is there a published correspondence for the quartic reflex-surface matching problem beyond S's explicit families?

## Next objective

**HEURISTIC.** None authorized. The Z side result remains parked; neither the manuscript nor K3 work was reopened.

# 302 · Phase AB — stopped at AB.1 (no explicit nonsplit sixfold family)

**HEURISTIC — read first.** [AB state](../state/ab-run.md) · [302a source check](302a-ab-sources.md) · [302b realizability](302b-ab-realize.md) · previous [301d](301d-phase-aa.md). Stop condition 2 applies: the literature search plus three design attempts produced no explicit family of nonsplit Weil sixfolds over $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$. No AB.2 proposal. No further phase.

## Verdicts

| Claim | Label | Evidence |
|---|---|---|
| Silaev and Saller are unrefereed, uncited Zenodo preprints; Saller lists an AI co-author | CITED (2026-12-19 UTC) | [AB.0](../literature/ab-sources.md) |
| Their uses of Moonen–Zarhin and Markman are consistent with those sources; Silaev's cyclic paper cites Markman's Question 11.4 for a statement it does not make | CITED | [AB.0](../literature/ab-sources.md) |
| General nonsplit Weil sixfolds | **OPEN**, without S or T: Markman's published strategy is for split type; M2 lists only split sixfold cases | [AB.0](../literature/ab-sources.md) |
| Quartic-CM non-Weil matching problem | **UNVERIFIED-OPEN**: open status rests on Silaev alone | [AB.0](../literature/ab-sources.md) |
| Explicit nonsplit sixfold family over $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$ in the searched literature | none found; nearest are dimension 18 ($\sqrt{-2}$) and $\ge34$ ($\sqrt{-p}$), unrefereed | [AB.1 §1](../notes/ab-realize.md) |
| Determinant lemma and prime-support lemma | PROVED, internally checked (no blind review) | [AB.1 §2](../notes/ab-realize.md) |
| Positive-dimensional cyclic families over these fields are split | PROVED, internally checked; counts from the script | [AB.1 §3](../notes/ab-realize.md), `python3 research/experiments/ab-realize.py` |
| Pair, bigonal and double-cover Prym outputs keep the input's class | PROVED, internally checked | [AB.1 §4](../notes/ab-realize.md) |
| $F_{21}$ covers give 2- and 3-dimensional families of $\mathbf Q(\sqrt{-7})$-Weil sixfolds, all split | PROVED, internally checked; signatures from the script; generic Hodge group UNVERIFIED | [AB.1 §5](../notes/ab-realize.md) |
| Weil classes of all designed families | COVERED-CONDITIONAL (split, so M2 Thm 1.5.1) | [AB.1](../notes/ab-realize.md) |

## New versus already known

**CITED.** The splitness of cyclic sources over these fields is also claimed in rStation 151, Thm 1, and Silaev's cyclic-cover paper, Thm A (both unrefereed). The splitness of reflection-group sources ($G_{24}$, $G_F$) is claimed in rStation 58 and 75. Nonsplit families over these fields exist in higher dimension in rStation 151 and 175/176. **HEURISTIC.** New in this run: the short lattice proof (Lemmas 1–2), the scaling argument for the pair and bigonal constructions, and the $F_{21}$ case, where an inert prime divides the group order and the class is still split. None of this is a new case of the Hodge conjecture.

## If M2 were withdrawn

**HEURISTIC.** The COVERED-CONDITIONAL label of every designed family would lose its only source; their Weil classes would have no covering result. The AB.0 verdicts and the stop decision would not change.

## Unverified / pending · specialist questions

**UNVERIFIED.**
1. Is any explicit family of abelian sixfolds of nonsplit Weil type over $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$ known, from curve covers, special subvarieties or other sources?
2. Is the obstruction of [AB.1 §§2, 5](../notes/ab-realize.md) standard: when the complement of the $K$-part is pulled back from a quotient by a normal subgroup of order prime to the inert primes, the Weil structure is split?
3. Could the descent cases left open in rStation 75 (Prop. D) give a nonsplit sixfold over these fields?
4. Does Markman's Question 11.4, or a twisted variant of his secant construction, bear on nonsplit discriminants in dimension six?
5. Have the platform's nonsplit families (rStation 151, 175/176) been checked independently?

## Next objective

**HEURISTIC.** None authorized. Ideas are logged in [the backlog](../ideas/backlog.md) and not pursued.

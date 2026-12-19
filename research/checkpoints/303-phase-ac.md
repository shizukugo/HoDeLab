# 303 · Phase AC — gate passed; group search stopped for lack of a group library

**HEURISTIC — read first.** [AC state](../state/ac-run.md) · [303a](303a-ac-known.md) · [303b](303b-ac-validate.md) · previous [302](302-phase-ab.md). AC.0 and AC.1 are complete. AC.2 stopped at its tool requirement: no GAP, Sage or Magma is installed (`command -v` check recorded in the state file), and the instructions forbid approximating. No further phase.

## AC.0 — is the obstruction known?

**HEURISTIC.** Not found. van Geemen (CIME lectures, Lemma 5.2; SIGMA 2022, §7.1) and Markman (M, M2 §1) define the discriminant exactly as AB.1 does but give no general formula relating $\det_KH$ to the lattice determinant of $E$. Lemmas 1–2 of [AB.1](../notes/ab-realize.md) keep the label PROVED (internally checked), not KNOWN. Nikulin's Prop. 1.6.1 could not be fetched (UNVERIFIED as a citation). [Record](../literature/ac-known.md).

## AC.1 — validation

**PROVED — internally checked.** Passed. With the lattice determinant computed exactly, the method reports nonsplit for all thirteen of Silaev's nonsplit cyclic families over $\mathbf Q(\sqrt{-3})$. Test data: the 24 rigid CM points over $\mathbf Q(\sqrt{-7})$ with $n=21,42$ are all split. [Table](../notes/ac-validate.md); command `python3 research/experiments/ac-validate.py` (commit `f094005`).

## AC.2 — candidates

**HEURISTIC.** Bound stated up front: groups of order at most 168. Not run: the enumeration of groups, rational character tables and Schur indices needs a SmallGroups-type library, and none is installed. **Table of candidates: empty (not computed).** No nonsplit family found, so no test case to record.

## Verdicts

| Claim | Label | Evidence |
|---|---|---|
| Lemmas 1–2 in refereed literature | not found; stays PROVED (internally checked) | [AC.0](../literature/ac-known.md) |
| Method reports nonsplit on Silaev's thirteen families | PROVED, internally checked (exact computation, no blind review) | [AC.1](../notes/ac-validate.md) |
| Rigid CM points $n=21,42$ over $\mathbf Q(\sqrt{-7})$ are split | PROVED, internally checked | [AC.1](../notes/ac-validate.md) |
| Inert-prime group search | not run: tool missing | this file |

## Unverified / pending · specialist questions

**UNVERIFIED.**
1. Is the relation $\det_KH\equiv(-1)^n\sqrt{|\det E|_\Lambda|}$ (for $O_K$ a PID acting on $\Lambda$) stated in a refereed source?
2. Among groups of small order with a $\mathbf Q(\sqrt{-7})$- or $\mathbf Q(\sqrt{-2})$-valued irreducible character, which ones let an inert prime act nontrivially on the complement of the $K$-part? (Needs GAP or equivalent.)
3. Are the twelve $(6,8)$ families on distinct components of the nonsplit Shimura variety (Silaev's own open question (i))?

## Next objective

**HEURISTIC.** None authorized. Running AC.2 would require installing a group library, which is outside this phase's instructions.

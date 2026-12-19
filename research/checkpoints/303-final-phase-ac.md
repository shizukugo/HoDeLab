# 303-final · Phase AC — complete; no nonsplit family found

**HEURISTIC — read first.** [AC state](../state/ac-run.md) · [303a](303a-ac-known.md) · [303b](303b-ac-validate.md) · [303](303-phase-ac.md) (superseded only for AC.2) · [303c](303c-ac2-search.md). AC.3 is complete, so the run ends here. No further phase.

## AC.0 — is the obstruction known?

**HEURISTIC.** Not found in the refereed sources fetched (van Geemen's CIME lectures and SIGMA 2022; Markman); Lemmas 1–2 stay PROVED (internally checked), not KNOWN. [Record](../literature/ac-known.md).

## AC.1 — validation

**PROVED — internally checked.** Passed: the exact lattice method reports nonsplit for all thirteen of Silaev's nonsplit cyclic families over $\mathbf Q(\sqrt{-3})$. [Note](../notes/ac-validate.md).

## AC.2 — candidates and classes

**PROVED — internally checked; numbers from committed outputs.** Bound $|G|\le168$, branch points acting nontrivially on $\rho$. [Full note](../notes/ac2-search.md).

| Faithful quotient | Field | Reduced data | Split | Nonsplit | Not computed |
|---|---|---|---|---|---|
| $C_7\rtimes C_3$ | $\mathbf Q(\sqrt{-7})$ | 10 | 10 | 0 | 0 |
| $C_2\times(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 70 | 70 | 0 | 0 |
| $S_3\times(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 15 | 15 | 0 | 0 |
| $C_7\rtimes(C_3\times D_8)$ | $\mathbf Q(\sqrt{-7})$ | 19 | 19 | 0 | 0 |
| $D_8\times(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 16 | 16 | 0 | 0 |
| $Q_8\times(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 14 | 0 | 0 | 14 (Schur index 2) |
| $Q_8\rtimes(C_7\rtimes C_3)$ | $\mathbf Q(\sqrt{-7})$ | 26 | 0 | 0 | 26 (Schur index 2) |
| $\mathrm{PSL}(3,2)$ | $\mathbf Q(\sqrt{-7})$ | 39 | 39 | 0 | 0 |
| QD16 | $\mathbf Q(\sqrt{-2})$ | 17 | 17 | 0 | 0 |

The $\mathbf Q(\sqrt{-7})$ rows cover all 41 660 realized survivors; 377 survivor data had no witness and stay UNVERIFIED. The $\mathbf Q(\sqrt{-2})$ row covers every faithful datum (0 unverified) and hence every survivor within the bound, although the per-group survivor listing for that field was stopped at $|G|=160$.

**HEURISTIC.** No nonsplit family was found, so there is no test case. Had one appeared, it would have been a test case for the open nonsplit Weil problem, not a proof of anything.

## Verdicts

| Claim | Label | Evidence |
|---|---|---|
| Lemmas 1–2 in refereed literature | not found | [AC.0](../literature/ac-known.md) |
| Method reproduces Silaev's 13 nonsplit families | PROVED, internally checked | [AC.1](../notes/ac-validate.md) |
| Faithful reduction preserves the class (Lemma A); $h_W$ from a subgroup fixed line (Lemma B) | PROVED, internally checked | [AC.2](../notes/ac2-search.md) |
| All 186 computed reduced data over $\mathbf Q(\sqrt{-7})$, $\mathbf Q(\sqrt{-2})$ with $|G|\le168$ are split | PROVED, internally checked (exact computation, no blind review) | `research/experiments/ac2-disc.out` |
| Schur-index-2 data (40) give no Weil sixfold | PROVED for the exclusion; HEURISTIC for the description of the 12-dimensional factor | [AC.2](../notes/ac2-search.md) |

## Unverified / pending · specialist questions

**UNVERIFIED.**
1. Is the relation $\det_KH\equiv(-1)^n\sqrt{|\det E|_\Lambda|}$ (for $O_K$ a PID acting on $\Lambda$) in a refereed source?
2. The quaternionic case: for `SmallGroup(168,23)` $=Q_8\rtimes F_{21}$ with its degree-6 character of Schur index 2, what are the Hodge group and exceptional classes of the 12-dimensional factor, and is it covered by known results?
3. Is there a structural reason why every faithful quotient found here gives a split structure, for example a gluing argument at the prime 3 for $\mathrm{PSL}(3,2)$ and $C_7\rtimes(C_3\times D_8)$ like the $F_{21}$ one?
4. Do branch data with points in $\ker\rho$, or groups of order above 168, give nonsplit Weil sixfolds over $\mathbf Q(\sqrt{-7})$ or $\mathbf Q(\sqrt{-2})$?

## Next objective

**HEURISTIC.** None authorized.

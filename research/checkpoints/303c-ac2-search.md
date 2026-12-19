# 303c · AC.2 inert-prime search — survivors exist, all computed classes split

**HEURISTIC — decision.** [AC.2 note](../notes/ac2-search.md). GAP 4.14.0 with wedderga 4.10.5; setup check passed. With the bound $|G|\le168$ fixed in advance, the survivor search finds 41 660 realized survivor data over $\mathbf Q(\sqrt{-7})$, reducing to 209 faithful data. A faithful scan over $\mathbf Q(\sqrt{-2})$ finds 17 data, all on QD16. Of 226 reduced data, 186 have computed classes, **all split**; 40 (Schur index 2) are excluded. No nonsplit family, so no test case.

**PROVED — internally checked, not blind-reviewed.** Lemma A (faithful reduction preserves the class) and Lemma B (class of $h_W$ from a subgroup with one-dimensional fixed space). Exact commands and outputs are in the note; commits `5d6cec9` and `c35893c`.

**UNVERIFIED.** 377 $\mathbf Q(\sqrt{-7})$ survivor data without a witness; branch points in $\ker\rho$; Schur-index-2 characters; the per-group $\mathbf Q(\sqrt{-2})$ survivor listing (stopped at $|G|=160$; its classes are covered by the faithful scan).

**HEURISTIC — summary check.** Reread the note: labels and numbers match the outputs. Stop conditions: survivors exist, so condition 2 does not apply; AC.3 follows and ends the run. Read [AC state](../state/ac-run.md) first.

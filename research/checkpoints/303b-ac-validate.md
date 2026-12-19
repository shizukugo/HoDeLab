# 303b · AC.1 validation gate — passed

**HEURISTIC — decision.** [AC.1 note](../notes/ac-validate.md): with an exact lattice computation, the AB.1 method reports nonsplit for all thirteen of Silaev's nonsplit cyclic families over $\mathbf Q(\sqrt{-3})$ ($(18,4)$ and twelve with $(6,8)$). The AB.1 splitness verdicts are not put in doubt by this test. Continue to AC.2.

**PROVED — internally checked, not blind-reviewed.** Extra test data: the 24 rigid CM points over $\mathbf Q(\sqrt{-7})$ with $n=21,42$ are all split ($v_3(s)=0$). Exact command `python3 research/experiments/ac-validate.py` (commit `f094005`).

**HEURISTIC — summary check.** Reread the AC.1 note: the summary matches its labels; the $F_{21}$ argument of AB.1 §5 was not re-tested. Read [AC state](../state/ac-run.md) first.

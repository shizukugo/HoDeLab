# Checkpoint 321 · Phase AU · divisor case (G27, Q(√−15)): review, infinitesimal and global attacks

**HEURISTIC — checkpoint, 2026-12-21.** Phase AU complete; AV not started. Run [au-run.md](../state/au-run.md); synthesis [au-divisor-synthesis.md](../notes/au-divisor-synthesis.md). Not a proof of the Hodge conjecture.

| item | result |
|---|---|
| AU-1 blind review of AN-5 note | GAP 0.8: residual list incomplete (two-node strata, new R6); counts reproduced |
| AU-2 silent types | 0 of 1 660 unconditionally eliminated (criteria G, M vacuous, PROVED); 96 (+137 partial) conditional on (H1)+(H2); script rerun: exit 0, identical output |
| AU-3 global | no unconditional obstruction; Theorem 1 (structure of a surviving D: atypical algebraic Hodge-locus divisor, dense SU(3,3) monodromy); Theorem 2 (finite-index π₁ image ⇒ excluded); script rerun identical |
| Decision | NO-GO for closing the divisor case with current methods; case OPEN with a precise irreducible obstruction |

Scripts: `au2-g27-silent-infinitesimal.py` (sha256 `47792cb0…cc4a8`, .out `df17b5f1…0e92c1a`, 230 s); `au3-divisor-global-obstruction.py` (`ca931e04…0ad20f`, .out `b651284b…1040b`, <1 s).

## Next objective (Phase AV, not started)
Pivot recommended (see synthesis); the divisor case stays OPEN.

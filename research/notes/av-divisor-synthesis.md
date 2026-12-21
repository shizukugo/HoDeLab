# Phase AV synthesis · divisor case (G27, Q(√−15)): Zilber–Pink, explicit points, H1/H2/R6

**HEURISTIC — orchestrator synthesis, 2026-12-21.** Run [av-run.md](../state/av-run.md); checkpoint [322](../checkpoints/322-phase-av.md). Not a proof of the Hodge conjecture. Question: rStation 115 v1 §6 (unrefereed) N′ = 12 divisor case (a).

## AV-1 — Zilber–Pink — [note](av1-zilber-pink-divisor.md): **DOES NOT APPLY**
- 𝕍 comes from the Q-VHS Res_{F/Q} H¹_par(U), F = Q(√−3, √5); MT derived group Res_{Q(√5)/Q} SU(h), real points SU(3,3)², Q-simple (PROVED); algebraic monodromy = full derived group (CONDITIONAL on (S4) and R4).
- **Level 1** (Shimura type; BKU Def. 4.13/4.15) — so BKU Thm 1.5/3.3 (level ≥ 3) do not apply.
- Period domain dim 18; image of 𝓗 dim 9; σ-graph subdomain codim 9 ⇒ expected intersection dim 0; D would have dim 8: atypical, excess 8.
- Proved results (BKU Thm 3.1, Klingler–Otwinowska Thm 1.5, KOU Thm 1.12, Bakker–Tsimerman Ax–Schanuel, Baldi–Urbanik Thm 1.3/1.10) give **finiteness** of maximal atypical components, never exclusion; even full Zilber–Pink (BKU Conj. 2.5) allows a single D. So no "conditional on ZP" exclusion exists. All six PDFs fetched with sha256 and quoted.

## AV-2 — explicit points — [note](av2-g27-explicit-point.md)
- **Explicit points of 𝓗 (COMPUTED/PROVED):** symmetric pullbacks u = t^m (m ∈ {2,3,4,6}), 19 types found (lower bound), Q-rational branch divisors such as (t⁶−1)(t⁶−λ).
- **IVHS:** at 12 of 19 types the Higgs fields θ, θ′ have rank < 9 (m = 6 family: ≤ 5), so the period map is not étale there; AU-3 Prop. 3 assumes étaleness at a generic point of D — **scope gap** in Prop. 3; a convention-free variant (3′) (rank of v ↦ θ′_vA − Bθ_v ≤ 1 at every point of D) is PROVED.
- **Evaluation of Prop. 3/3′: OPEN** — symmetry fixes the zero pattern but not the values; needs Gauss–Manin data/periods of a genus-4321 cover. No explicit equations (degree of 𝓗 over the configuration space ≤ 63 857 943 132 795 945/360). Two loose ends flagged by the worker (a scratch-only m = 6 type with no ramification at ∞; ramification at 0, ∞ of final witnesses not re-verified).

## AV-3 — H1/H2 and R6 — [note](av3-h1h2-r6-check.md)
| item | result |
|---|---|
| (H1) on the 96 X-obstructed types | PROVED for 24 (r = 2, Gr₁/F¹ a line; Prop. 1.2); 72 (r = 1) not provable from type data; scalar part can fail on point×piece strata |
| (H2) | PROVED for 0; reduced for the 24 to a rank-3 condition needing 8-point S4 period data (OPEN) |
| Unconditional exclusions from X | **0** (24 now conditional on H2 alone) |
| R6 two-node strata | 21 777 types; 6 412 excluded by certified active outer pieces (PROVED Thm 3.2, R5 caveat); 1 089 residual (uncertified/absent active piece); 14 276 residual (both outer pieces silent); middle-piece data not computed |

## Verification (orchestrator reruns)
av2: exit 0, 11 s, byte-identical; av3: exit 0, 258 s, byte-identical; float grep empty for both.

## Decision for Phase AW: **NO-GO** on the divisor case
No route closes it: Zilber–Pink gives at most finiteness (DOES NOT APPLY); the explicit points don't reach Prop. 3's values and expose a scope gap; H1/H2 yield no unconditional exclusion; R6 leaves 15 365 two-node types. The divisor case (a) remains OPEN with the precise obstruction of checkpoint 321, now sharpened: a surviving D is a level-1 atypical component of excess 8, one of finitely many, invisible to all local and finite-index tests. Recommend closing this arc and pivoting.

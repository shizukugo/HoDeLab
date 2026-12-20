# Checkpoint 309 · Phase AI: O1 resolved (gate PASS), Severn G34 §§4–5 and §10 audited, G32 write-up fixes

**HEURISTIC / COMPUTED — 2026-12-20.** Gated flat orchestration: one gate worker, then three siblings. Full synthesis: [ai-g34-synthesis.md](../notes/ai-g34-synthesis.md). Run record: [ai-run.md](../state/ai-run.md). Severn's preprints are unrefereed. This run proves no new case of the Hodge conjecture.

## AI-0 (hard gate): O1
**PASS — O1 RESOLVED, I MOVES. Branch A executed; Branch B not executed.**

| Item | Result | Evidence |
|---|---|---|
| Witness | γ = [10, −9, 8, −7, −6, −5, 4, 5, 6, 7, −8, 9, −10] fixes g exactly (h = 1). Its monodromy is an S-preserving transvection with b₂ ↦ outside I (rank 10 → 11) | `ai0-g34-o1.py` (COMPUTED) |
| Search | 349 of 237 500 stabilizer elements move I; braids of length ≤ 9 never do (this explains AH's sample) | same |
| Irreducibility | 8 stabilizer transvections: vanishing classes span V_par, connected pairing graph, algebra of dimension 64, trace(T₁T₂) = 7 → the braid-pullback action of Stab(g) is absolutely irreducible | same |
| Gate rerun (orchestrator) | exit 0, 246.8 s, 54 asserts, `ALL ASSERTIONS PASSED`, byte-identical | [ai-run.md](../state/ai-run.md) |

## Branch A: G34 verdict tables

| Part | Verdict | Evidence |
|---|---|---|
| §4.1, Lemma 4.2, Schoen quotation | VALID | [§§4–5 review](../reviews/ai1-g34-s4-s5-blind.md) (blind, 0.80) |
| Lemma 4.3, scope of the replacement | **GAP, repairable (expository).** Lemma 4.4 is general but applied only when 4 \| m; admissible ramified m = 6 suppliers exist. Fix: use Lemma 4.4 whenever s > 0 (same as G32 R-4.2) | same |
| Lemma 4.4 | VALID | same |
| §4.2, Prop. 4.6, Cor. 4.7 | VALID (Milne Remark 1.6 needed for C coefficients: citation refinement) | same |
| Thm 5.1 (Brauer ⇒ (L)) | VALID; tested in GAP on two small groups, 0 violations | same |
| 84-supplier identity | **COMPUTED.** All 84 rows recomputed from the paper's tuple and they agree; X*(T) = Z^60; e_σ = Σ n_i a(χ_i); Σ\|n_i\| = 231; rows 42–44 have m = 12, s > 0; Example 9.3 = row 54. Wording discrepancies only: the product is not direct in 17 rows; the archive uses a different tuple with the same class datum | `ai1-g34-84suppliers.py` (rerun: exit 0, 101.1 s, byte-identical); [note](../notes/ai1-g34-84suppliers.md) |
| §10, Lemma 10.1 | VALID | [§10 review](../reviews/ai1-g34-s10-blind.md) (blind, 0.93) |
| §10, Prop. 10.2 | VALID; one minor repairable GAP (Poincaré-duality line: w_j ⊥ the mixed part of H²) | same |
| Theorem B from Theorem A | VALID; no variational HC and no deformation statement. "Every" in Theorem A is supplied by G34 Thm 6.2 + Lemma 6.1 + Lemma 2.2 (VALID in AH) | same; [AH review](../reviews/ah1-g34-degen-blind.md) |
| **G34 Theorems A and B overall** | **HEURISTIC, positively reviewed.** One blind review per audited section, all finite inputs exact, O1 resolved. **Not yet VERIFIED (working level):** two written repairs unreviewed; G34 §§2–3 not separately reviewed; §8 has one review. §§11–12 not audited. | synthesis §2 |

## AI-2: G32 write-up fixes
Both are appended as "Addendum AI-2" in [ah0-g32-repairs.md](../notes/ah0-g32-repairs.md):
- **F-4.6:** Milne Remark 1.6 alongside Lemma 3.1, to pass from Q̄ to C.
- **F-6.2:** Lemma 6.2's conjugation typo; the identity should read S(a,b) + conj S(b,a) = 0.

**Confirmed applied.** G32 Theorem A remains VERIFIED at working level (308) and is now without outstanding presentation fixes.

## Recommendation for Phase AJ
**Primary: external specialist handoff.** Package the 307–309 verdict tables, all repairs, the Schoen composite-m finding, the O1 witness and the specialist questions. Internal audits have reached diminishing returns.

**Optional internal steps before or with the handoff:**
- **AJ-1:** blind-review the two G34 repairs and G34 §§2–3, and do a second blind review of G34 §8. This would bring G34 Theorems A and B to VERIFIED (working level).
- **AJ-2:** diff Severn's later versions against the audited ones: G32 v0.19 (Zenodo 24239608, 2026-11-15) and the G34 record. A Lean 4 formalization is claimed (Zenodo 24241039); it is unchecked, and this project makes no Lean claim.

## Unverified / pending
- **G34:**
  - Lemma 4.3-scope repair and §10 Poincaré-duality repair (written, unreviewed);
  - §§2–3 not separately reviewed;
  - §8 has a single review;
  - §§11–12 not audited;
  - UNVERIFIED citations: Cattani–Kaplan–Schmid, Knudsen, Harris–Mumford, Fried–Völklein;
  - the identification of G34 with the library table 6_1.U4(3).2_2 (used by the §§4–5 reviewer only).
- **AI-0:** Dettweiler–Wewers was not re-fetched by the AI-0 worker (it was CITED in AH).
- **Later versions:** not checked.

## Next objective
None authorized. Phase AJ has not been started. If asked: the specialist handoff, with AJ-1 and AJ-2 optional.

## Specialist questions
See synthesis §6:
1. the §8 dominance criterion and the use of Dettweiler–Wewers;
2. Schoen's composite-m gap and the standard repair;
3. the product argument and the non-simple A × E × Ē.

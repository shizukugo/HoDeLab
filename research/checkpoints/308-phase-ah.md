# Checkpoint 308 · Phase AH: close Severn G32 (AH-0) and triage Severn G34 (AH-1)

**HEURISTIC / COMPUTED — 2026-12-20.** Flat orchestration with four sibling sub-agents: three blind reviewers and one computational worker. Full synthesis: [ah-g32-close-g34-triage.md](../notes/ah-g32-close-g34-triage.md). Run record: [ah-run.md](../state/ah-run.md). Pre-spawn repairs: [ah0-g32-repairs.md](../notes/ah0-g32-repairs.md). Both Severn preprints are unrefereed. This run proves no new case of the Hodge conjecture.

## AH-0 · Severn G32 closure table

| Item | Result | Evidence |
|---|---|---|
| Lemma 4.2 | **VALID with repair R-4.2** (Lemma 4.3 applied to all 45 ramified suppliers); the repair was blind-reviewed VALID, closes the gap, no new gap | [repairs review](../reviews/ah0-g32-repairs-schoen-blind.md) |
| Lemma 4.3 | **VALID**, second blind review (now 2 reviews) | [second review](../reviews/ah0-g32-second-blind.md) |
| Prop. 4.6 | **VALID** (2 reviews); minor citation repair: Milne Lemma 3.1 is stated over Q̄, so use Remark 1.6 for C | second review |
| Lemma 5.1 | **VALID with repair R-5.1** (a) codifferential formula with fetched citations, (b) Zariski-open via pointed Hurwitz space; both blind-reviewed VALID; errata appended | repairs review; [ah0-g32-repairs.md](../notes/ah0-g32-repairs.md) |
| §6: Prop. 6.1 / Lemma 6.2 / Prop. 6.3 | VALID / statement VALID, proof GAP repairable (conjugation typo) / Gram matrix, det −2/81, signature (3,3) and class −2 recomputed (reviewer scratch); class [−2] committed in AF.2 | second review; `af2-severn-g32.py` |
| Schoen 1988, composite m | **Proof-only gap confirmed** (blind, confidence 0.95). The printed Lemma 2.8 proof (pp. 18–19) works only for prime m, and composite m is treated nowhere else. Schoen's own applications (m = 3, étale) are unaffected. Repaired by the Lemma 4.3 argument. | repairs review |
| **G32 Theorem A overall** | **VERIFIED at working level** (Phase AA rule): every step positively blind-reviewed, Lemma 4.3 and Prop. 4.6 twice; every finite input exactly computed in committed scripts; two trivial presentation repairs outstanding. Unrefereed and **not established**; it is Severn's theorem. | synthesis §2 |

## AH-1 · Severn G34 triage table

| Item | Result | Evidence |
|---|---|---|
| Dimension 17 ≥ 16; group order 39 191 040; m_σ = 8; Hodge numbers (4,4) | COMPUTED | `ah1-g34-check.py` (rerun: exit 0, byte-identical) |
| Hermitian form | COMPUTED **split**: S equals the printed one, signature (4,4), det h = 6561 = Nm(−81ω), I = K⟨b1..b4⟩ isotropic | same |
| 17 N_j and (H1)–(H4) (Q-span 16) | COMPUTED; all printed X_j reproduced from page images | same; reviewer scratch |
| §§7–8 degeneration step (Lemmas 8.1–8.4, Prop. 8.5 via Schmid (4.12)) and §6 spreading | **VALID** (one blind review, confidence 0.70). Lemma 7.2 has a GAP, repairable and inessential. No variational HC; no cycles are moved through the degeneration. | [degeneration review](../reviews/ah1-g34-degen-blind.md) |
| **Open item O1** | **UNRESOLVED.** Every one of about 450 sampled tuple-stabilizer monodromies preserves I. Dominance requires that some stabilizer element moves I. Either the sampling is biased, or the braid-pullback operators are not the family's monodromy (FALSE / structural). | degeneration review §4; synthesis §3 |
| §§4–5 (condition (L), Brauer induction, 84-supplier identity) and §10 (Theorem B) | NOT AUDITED | — |

## Go / no-go for Phase AI
**CONDITIONAL GO, gated on O1.**
1. **AI-0:** find one braid in the stabilizer of g whose monodromy on V_par moves I, for example via Schreier generators, using the existing exact code. If it is found, continue. If none exists, **NO-GO**: stop G34 and record its dominance claim as refuted.
2. **AI-1** (only after AI-0 succeeds): full G34 audit.
   - blind review of §§4–5 and §10;
   - exact recomputation of the 84-supplier identity.
3. **AI-2 (optional):** commit the G32 §6 Gram-matrix recomputation; write the two G32 presentation repairs.

## Unverified / pending
- **G32:**
  - the Milne Lemma 3.1 (over C) and Lemma 6.2 (conjugation) presentation repairs are written by the reviewers but not themselves reviewed;
  - the reviewers' §6 Gram-matrix computation is not committed;
  - UNVERIFIED citations: Voisin's book (Lemma 7.1), Hatcher (Lemma 6.2), the Shephard–Todd identification.
- **G34:**
  - O1;
  - §§4–5, §10, §§11–12 unaudited;
  - UNVERIFIED citations: Cattani–Kaplan–Schmid, Knudsen, Harris–Mumford, Fried–Völklein;
  - that Lemma 7.2 equals the topological cup product (tested only).
- **Process:**
  - the repairs packet section was empty at spawn and was delivered by an erratum;
  - the G34 text layer garbles the matrices on pp. 28–29.

## Next objective
None authorized. Phase AI has not been started. If asked: AI-0 first.

## Specialist questions
See synthesis §6: the stabilizer and irreducibility for the doubled G34 tuple (O1); whether Schoen's composite-m gap is known; Milne Lemma 3.1 over C.

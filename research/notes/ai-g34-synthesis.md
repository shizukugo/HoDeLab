# Phase AI synthesis: O1 resolved, Severn G34 §§4–5 and §10 audited, G32 write-up fixes

**HEURISTIC / COMPUTED — synthesis note, 2026-12-20.** Written by the orchestrator from four sub-agents in a gated, flat run: one computational gate worker, then three siblings. Severn's preprints are unrefereed. This note proves no new case of the Hodge conjecture: it records audits of claims made by others.

## 1. AI-0: open item O1 (hard gate)

**Outcome: PASS (O1 RESOLVED — I MOVES). Branch A executed; Branch B not executed.** Evidence: [ai0-o1-result.md](ai0-o1-result.md); `research/experiments/ai0-g34-o1.py`.

- **Witness.** γ = [10, −9, 8, −7, −6, −5, 4, 5, 6, 7, −8, 9, −10] = β σ₄ β⁻¹, with β = [10, −9, 8, −7, −6, −5]. The conventions are those of `ah1-g34-check.py`: right Hurwitz action, pullback u ↦ u∘φ. COMPUTED:
  - γ fixes g exactly (h = 1). This is checked on 6×6 matrices, on the free-group automorphism, and against the Fox-calculus pullback.
  - Its monodromy is a transvection that preserves S.
  - It sends b₂ ∈ I outside I: rank 10 → 11, so dim (γ(I) + I)/I = 1.
- **Search statistics (COMPUTED).** 349 of 237 500 stabilizer elements β σ_j^e β⁻¹ move I. Braids of length 0–9 never do (0 of 95 000), which explains the AH sample. A deeper bias was also found: every element built on β of length ≤ 60 fixes b₁ and a 3-dimensional U ⊂ I and preserves W = U^⊥. Only long braids (lengths 61–120 and 300–600) break this.
- **Irreducibility certificate (COMPUTED).** 8 explicit stabilizer transvections have vanishing classes spanning V_par, and their pairing graph is connected. By an elementary lemma, the group they generate acts absolutely irreducibly. Independently, their algebra has dimension 64 = dim M₈(K), and trace(T₁T₂) = 7, so the group is not unipotent. Hence no proper subspace (I, U, W, K b₁) is invariant under the braid-pullback action of Stab(g).
- **What it does not establish.** It removes the contradiction behind O1. It does not prove dominance and does not compute the Zariski closure. The identification of braid-pullback operators with the family's monodromy (G34 Lemma 8.1) rests on Dettweiler–Wewers Thm 1.3, which the AH reviewer fetched and checked (CITED there). The AI-0 worker did not fetch it.
- **Orchestrator gate check.** `python3 research/experiments/ai0-g34-o1.py > /tmp/ai-rerun/ai0-g34-o1.out`: exit 0, 246.8 s, 54 asserts, ending `ALL ASSERTIONS PASSED`; byte-identical to the committed `.out`.

## 2. Branch A: AI-1 verdict tables for Severn G34 (hexagon:2610.00387v2 = v1.5)

Packets were built from the author's LaTeX source: hexagon API, sha256 `fc15af16…75ec`, identical to the `.tex` in Zenodo 23567073. Packet hashes are in [ai-run.md](../state/ai-run.md).

### 2A. §§4–5, cycle construction — [ai1-g34-s4-s5-blind.md](../reviews/ai1-g34-s4-s5-blind.md) (blind; confidence 0.80)

| Item | Verdict |
|---|---|
| §4.1 definitions, Lemma 4.2 | VALID |
| Lemma 4.3 (Schoen) | **GAP, repairable (expository)** — same scope defect as G32 Lemma 4.2 |
| Lemma 4.4 (replacement for Schoen's Lemma 2.8) | VALID, general: every m, every primitive character |
| §4.2 set-up, U(C), X*(T), a(χ), condition (L) | VALID |
| Prop. 4.6 (Γ, Milne, contraction) | VALID. Milne Remark 1.6 is needed for C coefficients (citation refinement only) |
| Cor. 4.7 (rational descent) | VALID |
| Thm 5.1 (real classes ⇒ (L), Brauer induction) | VALID. Serre's Thm 20 concerns monomial characters and never needs elementarity. Tested in GAP on G(3,3,3) and Q₈ × G(3,3,3): 2 606 pairs, 0 violations (reviewer scratch) |
| Example 9.3 arithmetic | COMPUTED (reviewer) and recomputed in 2C |

**Reliance on Schoen's Sublemma 2.9 (the reviewer's explicit paragraph).**
- Schoen's printed proof (p. 19) rules out only characters of order p, so it is complete only for prime m.
- G34's Lemma 4.4 needs only α_{2i−1} ≢ 0 (mod m), so it covers everything.
- The text, however, applies it only when every exponent is m/2 and 4 | m. Admissible ramified suppliers with composite m and 4 ∤ m exist in G34 (an m = 6 example has s = 1 036 800 and h = 52 773 120).
- **Fix:** apply Lemma 4.4 whenever s > 0. This is the same one-sentence repair as G32 R-4.2, which was blind-reviewed VALID in AH. For G34 the repair is written here but not separately reviewed.

### 2B. §10 and Theorem B — [ai1-g34-s10-blind.md](../reviews/ai1-g34-s10-blind.md) (blind; confidence 0.93)

| Item | Verdict |
|---|---|
| Lemma 10.1 (E × Ē, polarization (1,m): Weil type (1,1), discriminant [−m], Weil classes are divisors) | VALID. The compatibility of Definition 2.1 for Ē is unstated but holds (COMPUTED) |
| Prop. 10.2: choice of the compensating factor | VALID. [−1/t] has a positive integer representative ("squares are norms"), so every discriminant class t of a sixfold is covered, and A × E × Ē is split |
| Prop. 10.2: contraction and independence | VALID except one **GAP, repairable (minor)**: "by Poincaré duality ε_j = ∫ w_j ∪ w̄_j ≠ 0" also needs w_j ⊥ the mixed part of H², which the same eigenvalue argument gives (ι(a)³ῑ(a) ≠ Nm(a)² for a ∉ Q) |
| Proof of Theorem B | VALID; Theorem A applies directly to A × E × Ē |
| Variational HC / deformation | **None used.** Every operation is a correspondence on fixed projective varieties |

The reviewer raised a caveat: §10 needs "every" in Theorem A, because A × E × Ē is special and non-simple. **Orchestrator note:** in G34 this is exactly what Theorem 6.2 provides. With Lemma 6.1 (closed algebraic sets plus Baire on an irreducible M) and Lemma 2.2 (isogeny to a fibre), it covers every point of M, not only general points. All three were blind-reviewed VALID in AH ([ah1-g34-degen-blind.md](../reviews/ah1-g34-degen-blind.md)).

### 2C. The 84-supplier identity — [ai1-g34-84suppliers.md](ai1-g34-84suppliers.md); `research/experiments/ai1-g34-84suppliers.py`

| Claim (Remark 9.2 / Example 9.3) | Result |
|---|---|
| X*(T) = Z^60: 120 non-real τ with m_τ > 0 in 60 pairs, no quaternionic τ; m_σ = 8 | COMPUTED |
| All 84 rows (\|H′\|, m, q, s, h, exponents, admissibility, a(χ)) recomputed from the paper's tuple | COMPUTED; all agree with the archive data (archive vectors equal ours up to a signed coordinate permutation, i.e. the choice of member in 5 pairs) |
| e_σ = Σ n_i a(χ_i) in Z^60; Σ\|n_i\| = 231 | COMPUTED |
| Exactly three suppliers with m = 12 and s > 0 (rows 42–44); Example 9.3 = row 54 (\|H′\| = 4374, m = 3, s = 0, q = 35 841, h = 71 680, n = 3) | COMPUTED |
| Subgroups are "⟨x⟩ × Syl_p(C_G(x))" | **Wording discrepancy.** In 17 rows the product is not direct. All 54 non-cyclic subgroups are Brauer p-elementary, and the identity never uses the shape. |
| The archive's rebuild script uses the paper's tuple | **Discrepancy (harmless).** It uses a different 20-reflection tuple with the same class datum, so by Lemma 4.2 the rows are unaffected. The recomputation used the paper's tuple. |

Data: Zenodo 23567073, `weil-sixfolds-qsqrt3-certificates.zip`, 61 075 bytes, sha256 `2e1730c9…fabe2e`, retrieved 2026-12-20. Only data was used (subgroup generators, χ values, n_i); no archive code was run. Note that all ramified rows have every exponent equal to m/2, so with the 2A fix, Lemma 4.4 covers every ramified row of the identity.

**Orchestrator rerun.** `python3 research/experiments/ai1-g34-84suppliers.py > /tmp/ai-rerun/ai1-g34-84suppliers.out`: exit 0, 101.1 s, 56 asserts, ending `ALL ASSERTS PASSED`; byte-identical to the committed `.out`.

### Overall G34 status after AH and AI

| Part | Status |
|---|---|
| §§2–3 (set-up, Prym–Tyurin factor, Chevalley–Weil) | Not separately blind-reviewed for G34; the G32 analogues were reviewed VALID in AG. Lemma 9.1 VALID (AH) |
| §§4–5 cycles and condition (L) | One blind review, VALID with one repairable expository gap (Lemma 4.3 scope; repair written, unreviewed for G34). (L) holds two ways: Thm 5.1 (VALID) and the exact 84-row identity (COMPUTED) |
| §§6–9 dominance, splitness, spreading | One blind review, VALID (AH; confidence 0.70, reduced only by O1). All finite data COMPUTED (AH). O1 resolved (AI-0, COMPUTED) |
| §10 Theorem B from Theorem A | One blind review, VALID with one minor repairable gap |
| §§11–12 (Theorem C, type III) | Not audited |

**Label for G34 Theorems A and B: HEURISTIC, positively reviewed.** Every audited step has one positive blind review, and every finite input is exactly computed in committed scripts. **Not yet VERIFIED (working level)**, because:
1. the Lemma 4.3-scope repair for G34 and the §10 Poincaré-duality repair are written but not reviewed;
2. G34 §§2–3 were not separately reviewed;
3. the decisive new mechanism (§8) has one review only.

If the theorems are correct, they cover every polarized Weil sixfold for Q(√−3), of every discriminant. That would subsume Severn's G32 Theorem A and Silaev's families. These are Severn's claims, not this project's.

## 3. AI-2: G32 write-up fixes (orchestrator)

Both fixes were appended as "Addendum AI-2" to [ah0-g32-repairs.md](ah0-g32-repairs.md), with the text above it unchanged:
- **F-4.6:** cite Milne's Remark 1.6 alongside Lemma 3.1 to pass from Q̄ to C coefficients in Prop. 4.6.
- **F-6.2:** the conjugation typo in the proof of Lemma 6.2. The displayed "S(b,a)" is its conjugate, so the identity should read S(a,b) + conj S(b,a) = 0.

Neither changes a statement of the paper. They come from [ah0-g32-second-blind.md](../reviews/ah0-g32-second-blind.md) and are not reviewed again. G32 Theorem A remains VERIFIED at working level (308), with no outstanding presentation fix.

## 4. Recommendation for Phase AJ

**Primary: prepare an external specialist handoff.** Internal audits have reached diminishing returns. Every section of the two Severn preprints that matters for Theorems A and B has at least one positive blind review and exact checks of every finite input. What remains is refereeing-level confirmation of three things:
- the nilpotent-orbit dominance criterion at a maximal degeneration (§8);
- the cycle transfer through Milne's theorem;
- Schoen's Lemma 2.8 for composite m (and its replacement).

A handoff package would contain:
- the 307/308/309 verdict tables;
- the repairs (G32 R-4.2, R-5.1, F-4.6, F-6.2; G34 Lemma 4.3 scope, §10 Poincaré duality);
- the Schoen composite-m finding;
- the O1 witness;
- the specialist questions below.

**Secondary (internal, low cost) before or with the handoff:**
- **AJ-1:** blind-review the two written G34 repairs and G34 §§2–3, and do a second blind review of G34 §8. This would bring G34 Theorems A and B to VERIFIED (working level).
- **AJ-2:** diff Severn's later versions against the audited ones and record whether the flagged gaps are already fixed. These are G32 v0.19 (Zenodo 24239608, 2026-11-15) and the G34 record. A claimed Lean 4 formalization exists (Zenodo 24241039); no Lean claim is made by this project.
- **Not recommended:** further O1-type sampling, or auditing §§11–12 before the above.

## 5. New versus already known

- **Known (fetched):**
  - Schoen 1988 and the 1998 Addendum;
  - Milne 1999 (Thm 3.2, Lemma 3.1, Remark 1.6);
  - Serre's *Linear Representations* (Brauer induction);
  - Voisin's Bourbaki exposé 1248 (Lemme 2.9);
  - van Geemen's CIME notes;
  - Dettweiler–Wewers Thm 1.3 (AH).
- **New in this run (audit level):**
  - the explicit stabilizer braid moving I, plus an irreducibility certificate for the braid-pullback monodromy;
  - an independent recomputation of all 84 supplier rows;
  - blind verdicts on G34 §§4–5 and §10;
  - the G34 instance of the Lemma 4.3 scope gap;
  - the two G32 write-up fixes.

**Contribution to the Hodge conjecture:** none new. This run audits unrefereed preprints that claim algebraicity of Weil classes on all Q(√−3) Weil sixfolds and on split Q(√−3) Weil eightfolds. No audited step was found false.

## 6. Specialist questions

1. **§8:** Is the maximal-degeneration criterion valid as applied? That is: logarithms of the local monodromies spanning n_I, plus Schmid's nilpotent orbit theorem, giving full rank of the period map at nearby interior points. Is the identification of the braid-pullback operators with the geometric monodromy (Dettweiler–Wewers) applied correctly to the σ-isotypic part?
2. Is the composite-m gap in Schoen's Lemma 2.8 known? Is the Lemma 4.4-type argument (the χ-part of β_{i*}C on E_i is j_!L, then proper base change and H*_c(C^×, L) = 0) the standard repair?
3. For Theorem B via A × E × Ē: is the dimension-free product argument (Schoen 1998 Prop. 10 / Voisin Lemme 2.9) known to need anything beyond algebraicity of the Weil classes on *every* split eightfold, including the non-simple ones?

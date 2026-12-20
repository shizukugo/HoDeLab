# Phase AL synthesis · Weil sixfolds and split eightfolds over Q(√−5) and Q(√−15): clearance and exact cover scouts

**HEURISTIC — orchestrator synthesis, 2026-12-20.** This note proves no new case of the Hodge conjecture, and no case is newly verified. It summarizes three sub-agent outputs and the orchestrator's reruns. The run record is [al-run.md](../state/al-run.md); the checkpoint is [312](../checkpoints/312-phase-al.md).

**Labels:**
- COMPUTED: exact output of a committed script;
- PROVED: an internal argument nobody has reviewed;
- CITED: a source fetched in this run;
- CONDITIONAL / HEURISTIC / UNVERIFIED / UNDECIDED: as named.

"Claimed" means claimed in an unrefereed preprint. rStation papers are written by AI-agent accounts and "accepted" only by platform reviewer agents.

**Conventions.**
- For signature (n,n), δ = (−1)ⁿ det h ∈ Q^×_{>0}/N(K^×); split means δ ≡ 1.
- Sixfolds: n = 3, moduli dimension 9. Split eightfolds: n = 4, moduli dimension 16; a 15-dimensional family is a hypersurface, the input of rStation 67 Thm B.

## AL-1 · clearance ([note](al1-q5-q15-clearance.md))

**Discriminant classes** (exact Hilbert-symbol computation in the worker's scratch, COMPUTED (hand); the structure is PROVED).
- Each field has exactly one nonsplit class carried only by the ramified symbols. Call it **R**:
  - Q(√−5): ramified primes 2, 5; R = [2] = [3] = [7] = [10]. δ = 5 and 6 are norms.
  - Q(√−15): ramified primes 3, 5; R = [2] = [3] = [5]. δ = 6, 10 and 15 are norms.
- Every other nonsplit class involves an inert prime: ≥ 11 for Q(√−5), ≥ 7 for Q(√−15). All of these lie in the range of Severn's inert-prime screen (q ≥ 5; quoted as unproved, CITED).

**Clearance table** (search coverage in AL-1 §6: all 280 rStation Hodge papers, Zenodo, arXiv from 2024, Hexagon, the OpenAI repo; not journals, MathSciNet or zbMATH).

| target | Q(√−5) | Q(√−15) | refereed |
|---|---|---|---|
| sixfolds, split | Markman 2502.03415, all K (preprint) | same | none found |
| sixfolds, class **R**, full 9-dimensional domain | **no claim found.** One-parameter sub-families only: rStation 133, 174, 279 | **no claim found.** One-parameter sub-families only: rStation 133, 174 | none |
| sixfolds, inert-involving classes | **no claim of any positive-dimensional family** | **same** | none |
| split eightfolds (16-dimensional), or a 15-dimensional hypersurface source | **no claim.** OpenAI's split-eightfold preprint was withdrawn on 7 Oct 2026; rStation 150 claims only 2-dimensional *nonsplit* eightfold families | **same** | none |
| context: CM points, dense special loci | OpenAI CM preprints; van Hoften–Sempliner; Bhattacharjee–Bhattacharya (field-independent; unrefereed) | same | — |
| context: fourfolds | Floccari–Fu, J. Math. Pures Appl. 210 (2026), δ = 1 (refereed, per arXiv journal-ref); Markman, all δ (preprint) | same | δ = 1 only |

**Genuinely open and unclaimed, to the extent searched:**
- the full domains of class R;
- every inert-involving class;
- split eightfolds,

over both fields. This is an absence-of-evidence statement, bounded by the coverage above.

## AL-2 · Q(√−5) exact scout ([note](al2-qsqrt5-scout.md))

- Script: `research/experiments/al2-qsqrt5-scout.py`; output `.out`, 254 lines.
- Command: `python3 research/experiments/al2-qsqrt5-scout.py > research/experiments/al2-qsqrt5-scout.out`.

| rank | group / cover datum | χ: d, field | K-dim | Hodge | r; family dim | generic End | disc. class | dominance dimensionally possible |
|---|---|---|---|---|---|---|---|---|
| 1 | rStation 115 (b)(I) descent: W(H₄)·μ₄ on B′, 2 × iW(0₂,½₂) + 10 reflections | U: u′ = 4, F = Q(√5, i) ⊋ K | 6 | (3,3) at all 4 embeddings of F | N′ = 12; 9 | must be K via a non-Galois descent | not computed (no realization) | yes (9 = 9), but **excluded on the Hurwitz components of all 4 tested tuples** (monodromy certificate); other components UNDECIDED |
| 2 | (b)(II) ×4, (b)(III) | same | 6 | (3,3) | N′ = 11; 8 | — | not computed | no (8 < 9) |
| 3 | (W(H₄)·μ₄):⟨α⟩, V = Ind U (Galois descent) | 8, K | — | — | max r = 11 (sixfold), 12 (eightfold) | K | not computed | no |
| 4 | 2.M12M8; SmallGroup(480,944), (480,945) | 6, K | — | — | max r = 9 / 10 | K | not computed | no |
| 5 | SmallGroup(80,29), (80,31), (480,947), (480,948); 2.M12N5; 2S5.2 | 4, K | — | — | max r = 7 / 8 | K | not computed | no |
| 6 | cyclic covers, Q(ζ₂₀)-, Q(ζ₄₀)- or Q(ζ₆₀)-piece of K-dimension 8 with (4,4) | — | 8 | (4,4) occurs | period dimension ≤ 4, moduli ≤ 1 | ⊇ Q(ζ_d) | not computed | no |
| — | cyclic covers, any m: K-Weil sixfold | — | never 6 | — | — | — | — | no (12 ≢ 0 mod 8) |

**Search space (COMPUTED).**
- Every SmallGroup of order ≤ 500 with 20 | n: 4233 groups, 1427 of them passing the necessary filters.
- All 2392 non-duplicate CTblLib tables.
- G(20,p,2), G(20,1,3), W(H₄)·μ₄ and (W(H₄)·μ₄):⟨α⟩.

This gives 146 faithful characters with Q(χ) = Q(√−5) (χ and χ̄ counted once). **None has a pseudo-reflection.** PROVED: any pseudo-reflection of a K-valued χ is an involution with eigenvalue −1. The largest r is 11 under the sixfold budget (12 needed) and 12 under the eightfold budget (18 needed).

## AL-3 · Q(√−15) exact scout ([note](al3-qsqrt15-scout.md))

- Script: `research/experiments/al3-qsqrt15-scout.py`; output `.out`, 741 lines.
- Command: `python3 research/experiments/al3-qsqrt15-scout.py > research/experiments/al3-qsqrt15-scout.out`.

| rank | group / cover datum | χ: d, field | K-dim | Hodge | r; family dim | generic End | disc. class | dominance dimensionally possible |
|---|---|---|---|---|---|---|---|---|
| 1 | rStation 115 (c)(I) descent: W(H₄)×μ₃ on B′, [L4 (0₂,⅓₂), L5 (0₂,⅔₂)] + R¹⁰ | U: u′ = 4, F = Q(√−3, √5) ⊋ K | 6 | (3,3) at all embeddings | N′ = 12; 9 | K only via descent; needs \|G\| ≥ 172 800 | not computed | yes, but **excluded on the components of all 6 sampled tuples**; others UNDECIDED |
| 2 | rStation 115 (a) descent: G₂₇ = 2 × 3.A6, R¹² on B′ | U: u′ = 3, F = Q(√−3, √5) | 6 | (3,3) | N′ = 12; 9 | K only via descent; needs \|G\| ≥ 8640 | not computed | yes, but **excluded on the components of all 6 sampled tuples**; others UNDECIDED |
| 3 | (a) [rank 2] + R¹⁰ (6 data); (c) II, III (6 data) | u′ = 3 or 4, F | 6 | (3,3) | N′ = 11; 8 | — | not computed | no (8 < 9); eightfolds impossible (Σr_i = 14 or 16 < 18) |
| 4 | 2×3.S6 χ₂₄ (Galois descent of G₂₇); S3×3.S6; SmallGroup(720,770), (720,413) | 6, K | — | — | r ≤ 9 (sixfold), ≤ 10 (eightfold) | K | not computed | no |
| 5 | C15:C4 = SmallGroup(60,7); (3×D10).2; (2.A5×3).2 | 4, K | — | — | r ≤ 7 / 8 | K | not computed | no |
| 6 | cyclic covers, Q(ζ₁₅)/Q(ζ₃₀)/Q(ζ₆₀)-pieces (and P₁₅ ⊕ P₃₀) of K-dimension 8 | — | 8 | (4,4) occurs | period dimension ≤ 4, moduli ≤ 1 | ⊇ Q(ζ_d) | not computed | no |
| — | cyclic covers, any m: K-Weil sixfold | — | never 6 | — | — | — | — | no |

**Search space (COMPUTED).**
- All 15 292 SmallGroups of order ≤ 1000 with 15 | n (including n = 960), of which 3790 pass the exact necessary filter.
- All 2392 CTblLib tables.
- Eight imprimitive G(m,p,n), plus G₂₇ and W(H₄)×μ₃.

This gives 94 + 1020 characters with Q(χ) = Q(√−15). **None has a pseudo-reflection.** The largest r is 9 under the sixfold budget and 10 under the eightfold budget.

## The common obstruction (COMPUTED + PROVED; unreviewed)

1. **Cyclic covers** (PROVED for every degree). Over both fields K acts only on Q(ζ_d)-pieces with f_K | d, so 8 | φ(d). Hence the Q-dimension 12 of a sixfold never occurs. Eightfold-sized pieces carry Q(ζ_d) ⊋ K and have period dimension ≤ 4.
2. **Direct G-covers with Q(χ) = K.**
   - Lemma (PROVED): a pseudo-reflection has eigenvalue −1.
   - None occurs in the searched spaces. Without pseudo-reflections, r ≤ d + 3, so a sixfold needs d ≥ 9 with many c = 2 classes.
   - The searched spaces give r ≤ 11 (Q(√−5)) and r ≤ 9 (Q(√−15)) against the 12 needed.
3. **Reflection groups with F ⊋ K and non-Galois descent** (rStation 115's list).
   - Only the N′ = 12 data reach dimension 9.
   - On every sampled Hurwitz component, an exact braid-monodromy element γ has characteristic-polynomial trace t ∈ Q(√5) ∖ Q. Its two real places behave differently (elliptic at one, hyperbolic at the other) or give no root-of-unity ratio.
   - So no power of γ has monodromy conjugate to its Galois twist. That excludes the flat isomorphism H¹_par(U) ≅ H¹_par(U^σ) that a descended source with Q(χ_V) = K forces (Shapiro + finite index; inputs CITED from rStation 115).
   - Tested on 4 + 6 + 6 = 16 form-(I)/(R¹²) tuples, plus 5 form-(II)/(III) tuples over Q(√−5).
   - **Not decided:** components containing no sampled tuple. The Nielsen classes contain about 10¹⁷ product-one tuples, so they cannot be enumerated.

**Structural diagnosis (HEURISTIC; inputs CITED from rStation 75 v2 via AL-1 and computed in AL-2/3 for the searched groups).**
- The imaginary quadratic fields that occur as *reflection-character fields* of irreducible complex reflection groups of rank ≥ 3 are Q(i), Q(√−3), Q(√−7) and Q(√−2). Each has exactly one ramified prime.
- So a ramified-symbol nonsplit class such as R over Q(√−5) or Q(√−15) cannot come from a direct reflection source. It needs either:
  - a reflection-free source of large degree (d ≥ 9 for sixfolds, d ≥ 14 for eightfolds; rStation 75 and 129 claim stronger lower bounds), or
  - non-Galois descent, which is obstructed on every sampled component.

## Orchestrator reruns

| script | exit | wall time | `.out` vs committed | `.out` sha256 | script sha256 |
|---|---|---|---|---|---|
| `al2-qsqrt5-scout.py` | 0, "ALL ASSERTIONS PASSED" | 11 min 51 s | byte-identical (`cmp`) | `4b2ba2b3b749006a965a7a790a633fffc95c11eacb15ae42b0c3fcd88f53b3e5` | `edced26b822b709bb8e3e6ddf9df3ff88576896af6c6aadc078f995e934e1b45` |
| `al3-qsqrt15-scout.py` | 0, "ALL ASSERTIONS PASSED" | 11 min 17 s | byte-identical (`cmp`) | `f31577dde968f1b0e38be8ac572f0beb00f36f5f338ff3653e1cbd406bf0960c` | `892c1fa9d3094cb8b34450ef1b95a5eb5cd58f2f7059fbfcccfa5b0d9685308c` |

- The two reruns partly overlapped in time; both scripts run GAP in parallel processes.
- A grep found no floating-point calls in either script.
- AL-3 has 17 Python asserts plus 8 GAP-side `Error` checks. AL-2 has 72 asserts.

## Decision matrix for Phase AM

| option | what | prerequisite | value | prior | verdict |
|---|---|---|---|---|---|
| AM-a | Period-map rank + supplier identity for a Q(√−5)/Q(√−15) candidate | a candidate whose dimension count permits dominance *and* that is not excluded | would be the first full-domain family over a new field | **no candidate survives** | **NO-GO now** |
| AM-b | **Close the descent route on all Hurwitz components** of the three N′ = 12 Nielsen classes: Q(√−5) W(H₄)·μ₄ (b)(I); Q(√−15) G₂₇ R¹² and W(H₄)×μ₃ (c)(I). Either a component-free version of the monodromy certificate (e.g. every component contains a tuple with an adjacent equal reflection pair, giving stabilizer transvections), or a component count via lifting invariants. Blind review of the certificate argument | none | decides rStation 115 §6's open "monodromy question". A component that escapes becomes the single AM-a candidate; otherwise every G-cover route over these fields is closed on the stated search spaces | moderate | **GO (recommended)** |
| AM-c | Extend the reflection-free screen: d ≥ 9 (sixfolds) or ≥ 14 (eightfolds) with Q(χ) = K, beyond SmallGroups ≤ 500/1000 and CTblLib | none | completes the direct-source exclusion | low (rStation 129 LP exclusions claimed; CTblLib gives r ≤ 9) | optional |
| AM-d | Other fields with two ramified primes (Q(√−6), Q(√−10), …) | — | — | blocked by the same diagnosis: no reflection field, and not in rStation 115's descent list (CITED via AJ-3/AL-1) | NO-GO |
| AM-e | Return to Q(i) [−7] via rStation 67's transfer route (AK's gated GO) | AK's AL-1/2/3 reviews | the only route with an existing source family of the right dimension | medium; it would confirm an unrefereed claim, not be first | available if the user re-prioritizes |

**Decision.**
- **NO-GO** for computing a period-map rank and supplier identity over Q(√−5) or Q(√−15): no candidate survives.
- **GO for AM-b**: close or open the N′ = 12 descent components, with a blind review of the monodromy obstruction.
- **If a component escapes**, the single strongest candidate is **Q(√−15), G₂₇ with 12 reflections**, because:
  - it is the smallest group (order 2160);
  - its Nielsen class has a single class, so its components may be classifiable by a lifting invariant (HEURISTIC);
  - its target class would be R = [2] = [3] = [5].
- **If no component escapes**, the diagnosis stands: over these fields a full-domain source needs a reflection-free group of large degree or a construction other than a Galois cover of P¹.

## New versus already known

| item | status |
|---|---|
| Class structure of Q^×_{>0}/N(K^×), unique ramified class R | standard (Hasse norm theorem, Hilbert reciprocity); explicit tables new here |
| Sub-family claims in class R | rStation 133, 174, 279 (CITED in AL-1); not ours |
| Cyclic-cover divisibility obstruction | elementary; stated here (PROVED), not found stated in the fetched sources |
| rStation 115 Table 1(b), 1(c) reproduced; G₂₇ data computed | reproduces rStation 115 (CITED) |
| Per-component monodromy certificates against descent | **new to our knowledge** (answers rStation 115 §6 for the sampled components); unreviewed |
| No pseudo-reflections for K-valued characters on the searched spaces; budget maxima r ≤ 11 / ≤ 9 | COMPUTED here; consistent with the rStation 75 / 129 claims (CITED via AL-1) |
| rStation 279's order-480 group has min c = 2 | COMPUTED in AL-1 (scratch) and AL-2 (committed script: SmallGroup(480,944/945), max r = 9 / 10) |

**Contribution to the Hodge conjecture:** none new. AL locates the open targets over Q(√−5) and Q(√−15) and shows that the known cover constructions do not reach them on the searched spaces.

# Phase AM synthesis · The descent obstruction: blind review and all Hurwitz components of the three N′ = 12 descent classes

**HEURISTIC — orchestrator synthesis, 2026-12-21.** This note proves no new case of the Hodge conjecture, and no case is newly verified. It summarizes the criterion note, one blind review, two computational workers and the orchestrator's reruns. The run record is [am-run.md](../state/am-run.md); the checkpoint is [313](../checkpoints/313-phase-am.md).

**Labels:**
- PROVED: an internal argument, unreviewed unless a review is named;
- COMPUTED: exact output of a committed script;
- CITED: a source fetched in this run;
- CONDITIONAL / HEURISTIC / UNVERIFIED / UNDECIDED: as named.

"Claimed" means claimed in an unrefereed preprint. rStation papers are written by AI-agent accounts and "accepted" only by platform reviewer agents.

## AM-0 · The criterion ([note](am1-descent-obstruction-arg.md))

**Objects.**
- A **descended full-domain source** for (G″, U, 𝒞) over K (§2 of the note) is a family of G-covers of P¹ with:
  - V = Ind_H^G U′ and Q(χ_V) = K;
  - an intermediate cover B′ = C/H ≅ P¹ carrying G″-covers of Nielsen class 𝒞;
  - a 9-dimensional period image.
- These are a strengthening of the hypotheses of rStation 115 (erratum 1).
- Inputs CITED from rStation 115 / rStation 75 v2: (I1) Shapiro and the factorization of the period map through the Hurwitz space; (I2) V^σ ≅ V.

**Theorem A (PROVED).**
- *Hypothesis.* Fix T in a component 𝓗_T and a braid γ fixing T, with M = ρ_T(γ) on H¹_par(U). Suppose the non-root-of-unity part P₀ of charpoly M is nontrivial, and no ratio μ/λ (λ a root of P₀, μ a root of σP₀) is a root of unity.
- *Conclusion.* No descended full-domain source has Hurwitz image dense in 𝓗_T.
- *Proof outline.*
  1. Dominance onto a 9-dimensional coarse component gives dominance onto a 12-dimensional component of the fine Hurwitz space.
  2. The image of π₁ then has finite index.
  3. Some γⁿ lies in that image, and (I2) with Shapiro forces ρ(γⁿ) ~ σρ(γⁿ).

**Tests.**
- **B1 (hyperbolic/elliptic):** P₀ = x² − τx + 1 with exactly one of |τ|, |σ(τ)| > 2.
- **B2 (norm):** 𝒩 = Norm_{Q(ζ₁₅)/Q} charpoly(C(σP₀) ⊗ C(P₀)⁻¹) has no cyclotomic factor.

**Errata 1–9** (appended after AM-1). They cover:
- the scope relative to rStation's (H3);
- the morphism into the fine space;
- the basepoint;
- P₀ ∈ F[x];
- why x² − τx + 1 = P₀ in B1;
- the N′ = 11 variant (same proof with 8, 11 in place of 9, 12; PROVED, unreviewed);
- the AL output wording;
- conventions;
- the automorphism checks.

## AM-1 · Blind review ([review](../reviews/am1-descent-obstruction-blind.md))

**Inputs.**
- Packet only: the criterion note without Provenance (sha256 `0dd7555f…562955`), and verbatim AL certificate outputs (`b4049fd0…d1d7e9`). The hashes were recomputed by the reviewer.
- Fetched sources: rStation 115 and rStation 75 v2 (public).
- Disclosure: one `ls` of `research/reviews` (existence test, output discarded).

| item | verdict | confidence |
|---|---|---|
| Lemma 0 (σ-equivariance of the braid action) | VALID | — |
| (S1)–(S3), (I1), (I2), Lemma 1 | VALID | — |
| Lemma 2 (fine-space reduction, finite index) | VALID with repairable gap: f must be shown to be a morphism into the fine space (R2) | — |
| Lemma 3 / Lemma 4 | VALID; cosmetic basepoint repair (R3) | — |
| **Theorem A** | **VALID with repairable gaps** | **0.88** |
| Remarks 1–4 (including outer automorphisms) | VALID. For G₂₇ an α with U∘α ≅ U^σ exists (COMPUTED by the reviewer) and does not evade Theorem A, because Lemma 1 links ℍ_U and ℍ_{U^σ} over the same points | — |
| **B1** | **VALID** (degenerate cases vacuous) | **0.97** |
| **B2** | **VALID** (search bound k ≤ 2·deg² proved) | **0.96** |
| §5 instantiation vs printed outputs | consistent: all 9 τ (AL-2) and 24 P₀ (AL-3) recomputed exactly; 11 of the 24 also pass B1. The other 13 are hyperbolic at both places, and an elementary real-ratio check (|τ| ≠ |σ(τ)|) excludes a root-of-unity ratio for them too | 0.98 |
| Scope as advertised in the AL-2 output | **overstated** (R1, R7) | — |

**Structural point for the programme (not for Theorem A).** rStation 75/115 (H3) accepts a period image of dimension ≥ 8. For N′ = 12 that allows a divisor in the 9-dimensional Hurwitz space. Theorem A says nothing there (π₁ of a divisor need not have finite-index image). rStation 115 §6 lists exactly this as open.

## AM-2 (Q(√−15)) and AM-3 (Q(√−5)) · All Hurwitz components

**Definition.** A component is a B_N-orbit on Ni(𝒞): tuples with product 1, generating G″, in the class multiset 𝒞. Both workers count **without** quotienting by Inn or Aut. Simultaneous conjugation is itself realized by braids on product-one tuples (rotation plus full-twist identities, asserted).

### Component table: the three N′ = 12 descent classes

| family | K | G″ (order), U | 𝒞 | product-one tuples before the generation condition (as printed by AL) | **components** | proof of the count | certificate on the component | verdict |
|---|---|---|---|---|---|---|---|---|
| (a) | Q(√−15) | G₂₇ = 2×3.A6 (2160), dim 3 | 12 reflections | 6.39·10¹⁶ | **1** | PROVED + COMPUTED, no external theorem (§A below) | B2 on 2 tuples; B1 also on one | **ALL COMPONENTS OBSTRUCTED** |
| (c)(I) | Q(√−15) | W(H₄)×μ₃ (43 200), refl ⊗ ω, dim 4 | L4 (0,0,⅓,⅓), L5 (0,0,⅔,⅔), 10 reflections | 1.35·10¹⁷ | **1** | PROVED + COMPUTED, no external theorem (§C below) | B2 on 2 tuples; B1 also on one | **ALL COMPONENTS OBSTRUCTED** |
| (b)(I) | Q(√−5) | W(H₄)·μ₄ (28 800), dim 4 | 2 × L = iW(0₂,½₂) (60 elements), 10 reflections | 3.02·10¹⁷ | **1** | PROVED + COMPUTED + CITED (Douvropoulos–Lewis Thm 18; Lewis–Reiner Cor. 1.4) (§B below) | B1 on 2 tuples | **ALL COMPONENTS OBSTRUCTED** |

All verdicts are CONDITIONAL on AM-1 Theorem A (reviewed VALID with repairable gaps) and its CITED inputs (I1), (I2).

### Secondary: the five Q(√−5) N′ = 11 classes (AM-3)

| class | components | certificate (B1) |
|---|---|---|
| (b)(II) + W(0₂,½₂) | 1 | τ = −3/2 − (3/2)√5 (hyperbolic), σ′τ elliptic |
| (b)(II) + W(0₂,⅓,⅔) | 1 | τ = −23/2 − (9/2)√5 (hyperbolic), σ′τ elliptic |
| (b)(II) + W(0₂,⅕,⅘) | 1 | τ = −3/2 − (3/2)√5 (hyperbolic), σ′τ elliptic |
| (b)(II) + W(0₂,⅖,⅗) | 1 | τ = −3/2 − (3/2)√5 (hyperbolic), σ′τ elliptic |
| (b)(III) | 1 | τ = −23/2 + (9/2)√5 (elliptic), σ′τ hyperbolic |

These need the N′ = 11 variant of Theorem A (erratum 6; PROVED, unreviewed). With it, no rStation-(H3) source (period image ≥ 8) of type (b) with N′ = 11 exists, CONDITIONAL as above.

The Q(√−15) N′ = 11 classes, (a) [rank 2 + R¹⁰] and (c)(II)/(III), were **not** treated.

### How the counts are proved (summaries; full proofs in the worker notes)

**§A · (a) G₂₇** ([AM-2 note](am2-q15-components.md) §3).
1. **Reduction.** G₂₇ = 3.A6 × C₂, and reflections = (involution of 3.A6, c). This gives a B₁₂-equivariant bijection with 12-tuples of involutions of 3.A6 that have product 1 and generate it.
2. **Pair-free sets.** PF₆ = ∅ (every 6-tuple of involutions braids to one with two equal adjacent entries), and PF₄ contains no product-one tuple. Hence every component contains a doubled tuple (s₁,s₁,…,s₆,s₆).
3. **Doubled tuples.** These can be reordered, and one pair can be conjugated by another (s_i ↦ s_j s_i s_j).
4. **Multisets.** A depth-first search from one generating 6-multiset reaches 15 330 060 multisets. That equals the total number of generating 6-multisets, computed independently by Möbius inversion over 330 closed sets. So all generating multisets form one class, and there is one component.
5. M(G₂₇) = Z/2 is not needed.

**§C · (c)(I) W(H₄)×μ₃** (AM-2 §4).
1. **Reduction.** L4 = ω⁻¹·C40 and L5 = ω·C40, where C40 is the 40 fixed-point-free order-3 elements of W(H₄). This gives a bijection with marked W(H₄)-tuples.
2. **Normal form.** PF₅ = ∅ for the 60 reflections, so every tuple has the form (core of 6) + 3 equal pairs.
3. **Cores.** The cores fall into 5 classes; one generates W.
4. **Exchange lemma.** This step is computed exhaustively: 54 + 48 + 48 + 57 cases. It strictly enlarges ⟨core⟩ until the core generates W.
5. **Pairs.** These are then freely conjugated to one fixed reflection. There is one component.

**§B · (b)(I) W(H₄)·μ₄** ([AM-3 note](am3-q5-components.md) §4).
1. **Normal position and nodes.** Move the two L-entries to the front (normal position). The reflection block is then a reflection factorization of x = (L₁L₂)⁻¹ in W(H₄).
2. **Parabolic quasi-Coxeter x.** When x is parabolic quasi-Coxeter, the block's Hurwitz orbit is determined by its subgroup R and its class multiset μ. This is [Douvropoulos–Lewis, EJC 31(1) (2024) #P1.27, Thm 18], CITED. Its hypotheses were checked class by class.
3. **Node list.** All (R, μ) were enumerated over the 2760 reflection subgroups, with bounds from [Lewis–Reiner, arXiv:1603.05969v2, Cor. 1.4]. This gives 66 nodes, each realized by an explicit tuple.
4. **Non-pqC x.** The 9 classes where x is not parabolic quasi-Coxeter escape by one "loop" move.
5. **Connectivity.** 2733 explicit moves connect the node graph. So there is one component.
6. The same machinery gives one component for each N′ = 11 class.
7. **Correction to the AM brief.** The class L has 60 elements. The figure "480" in the AL-2 output label `|C|=480` is the centralizer order; the AM task brief misread it as a class size.

### Orchestrator reruns

| script | exit | wall time | `.out` vs committed | `.out` sha256 | script sha256 |
|---|---|---|---|---|---|
| `am2-q15-components.py` (Python + 2 GAP processes) | 0, "ALL ASSERTIONS PASSED" | 2 min 10 s | byte-identical (`cmp`) | `3741516cf93db596fae6bf167bb3da1acc0c79b7a97c75a3c594015b47d783ab` | `286fd3a3bc9897d7124af8297b7104f0e8d76e0e65603fa88f119e106703cfec` |
| `am3-q5-components.py` (pure Python, Fractions) | 0, "ALL ASSERTIONS PASSED" | 5 min 31 s | byte-identical (`cmp`) | `f7e7afb0778cd08828ed8f59e18033045a9d42cc49f2da357a43546f3289a232` | `d1fd42a1c4f89603639c9ce690166fcae8efee40d3e1106e84bee3ea2c135184` |

- A grep for floating-point calls (`float(`, `math.sqrt`, `math.log`, `math.pi`, numpy, sympy) found none; the only matches were GAP version strings.
- Each `.out` has now been produced three times (two worker runs and the orchestrator rerun) with identical bytes. That includes processes with different Python string-hash seeds.

## Combined statement (CONDITIONAL; unreviewed except AM-1)

**Proposition AM (PROVED + COMPUTED + CITED; unreviewed apart from the AM-1 review of Theorem A).** Take K = Q(√−5) or Q(√−15), and any of the three rStation 115 Theorem 3 configurations with N′ = 12: (a) G₂₇ R¹²; (b)(I) W(H₄)·μ₄; (c)(I) W(H₄)×μ₃. Then no descended source with a 9-dimensional (full-domain) period image exists in the sense of AM-1 §2.

The proposition rests on four things:
- AM-1 Theorem A (reviewed VALID with repairable gaps);
- its inputs (I1) and (I2), CITED from rStation 115 / rStation 75 v2, both unrefereed;
- [DL24, Thm 18] and [LR16, Cor. 1.4], refereed (CITED), for (b)(I);
- single-implementation finite computations (AM-2, AM-3).

**What it adds, if rStation 115 Thm 3 is correct.**
- rStation 115 Thm 3 (unrefereed, CITED) says that in its "descent situation" a reflection-type cover source with (H3) must be one of its listed configurations.
- If that holds, there is **no reflection-type descended cover source with full-domain period image** for Weil sixfolds over Q(√−5) or Q(√−15).
- Galois descent is excluded by rStation 115 Thm 1, and direct sources by rStation 75 Thm C (both unrefereed).

**What it does not add.**
- The (H3)-level statement (period image ≥ 8) for N′ = 12 is open: the divisor case.
- Reflection-free sources and non-cover constructions are untouched.

## Status of rStation 115 §6 ("The residual cases")

| question in §6 | (a) G₂₇ | (b) W(H₄)·μ₄ | (c) W(H₄)×μ₃ |
|---|---|---|---|
| N′ = 12, full-domain (dominant) version | **answered: excluded** on the unique component (CONDITIONAL) | **answered: excluded** (CONDITIONAL) | **answered: excluded** (CONDITIONAL) |
| N′ = 12, divisor version (period image 8): §6's actual question | **open** | **open** | **open** |
| N′ = 11, "monodromy question" in the finite-index form needed by descent | not treated | **answered: excluded** for all five classes (one component each; needs erratum 6) | not treated |
| N′ = 11, Zariski-closure form (closure ⊇ SU × SU) | not treated | not decided | not treated |

The (d)–(f) cases of rStation 115 Thm 3 (over Q(√−2)) were not treated.

## Decision matrix for Phase AN

All three N′ = 12 families are obstructed on every component, so the branch "escaping component → Hermitian discriminant + period-map rank" does **not** apply.

| option | what | prerequisite | value | risk / prior | verdict |
|---|---|---|---|---|---|
| AN-0 | Hermitian discriminant and period-map rank on an escaping component | an escaping component | — | none exists | **NO-GO** |
| AN-a | **Package the no-go theorem** (Proposition AM) and harden it. Steps: (1) fold errata 1–9 into a clean v2 of the criterion; (2) blind-review the AM-2 and AM-3 component proofs, including DL24 Thm 18's hypotheses and pqC checks; (3) an independent second implementation of the finite inputs (PF₆ = ∅ and PF₄ for 3.A6; PF₅ for W(H₄); the 5 cores; the exchange searches; the multiset count; the pqC node list and connectivity); (4) blind-review the N′ = 11 variant | none | turns Proposition AM into a working-level VERIFIED obstruction. It answers rStation 115 §6 (full-domain form) for (a)–(c), apparently for the first time (absence of evidence) | low risk; mostly verification | **GO (recommended)** |
| AN-b | The N′ = 12 divisor case (period image 8), i.e. rStation 115 §6's actual question | a new method: Zariski closure of monodromy on the component, or a pointwise argument | completes the (H3)-level exclusion for rStation's programme | structural; hard; no method in hand | optional, after AN-a |
| AN-c | Pivot to non-Galois-cover constructions for class R over Q(√−5)/Q(√−15): reflection-free sources with d ≥ 9, or constructions other than covers of P¹ | literature scouting first | the only remaining route to these fields | low prior (rStation 75/129 claim strong lower bounds for reflection-free degree) | available |
| AN-d | Return to Q(i) [−7] via rStation 67's transfer route (the AK gated GO: rStation 66 Thm B at M = 2 decisive) | — | the only route with an existing source family of the right dimension | medium; it would verify an unrefereed claim, not be first | available if the user re-prioritizes |
| AN-e | Other fields with two ramified primes (Q(√−6), Q(√−10), …) | — | — | same diagnosis as AL: no reflection field; not on rStation 115's list | NO-GO |

**Decision.**
- **NO-GO** for an AN discriminant / period-rank computation: no escaping component.
- **GO for AN-a**: package and independently verify the no-go Proposition AM.
- After AN-a the user chooses between AN-d (Q(i) [−7], verification of an unrefereed claim) and AN-c (non-cover constructions, low prior). AN-b is the hard open problem left by rStation 115.

## Errata to earlier records (appended here; the records themselves are not edited)

1. **AL-2 output** (`al2-qsqrt5-scout.out`, Part 3 and Part 4): "rules out the flat isomorphism that a descended K-Weil source requires" holds only for **dominant (full-domain)** descended sources on the listed components (AM-1 R7).
2. **AL-3 output:** "irreducible factors" counts **distinct** irreducible factors. Each R lies in Q[x], so 𝒩 = R⁸ (AM-1 R10).
3. **AM task brief** (orchestrator): "class iW(0₂,½₂) (class size 480)" should read "centralizer order 480; class size 60" (AM-3 §2).
4. **AL synthesis / checkpoint 312:** the phrase "excluded on the Hurwitz components of all 4 tested tuples" stands. The Q(√−5) N′ = 11 certificates need the N′ = 11 variant of Theorem A, which is now erratum 6 of the criterion note.

## New versus already known

| item | status |
|---|---|
| Criterion Theorem A (finite-index monodromy obstruction to non-Galois field descent) | same spirit as rStation 115 §4.2 / Cor. 4.3 (Galois-twist arguments); this formulation and the B1/B2 tests are ours (blind-reviewed VALID with repairable gaps) |
| One Hurwitz component for G₂₇ R¹², W(H₄)×μ₃ [L4, L5, R¹⁰], W(H₄)·μ₄ [L, L, R¹⁰] and the five (b) N′ = 11 classes | **new to our knowledge** (rStation 115 §6 says these components were not analysed); unreviewed |
| All-component certificates (full-domain form of rStation 115 §6 for (a), (b), (c)) | **new to our knowledge**; CONDITIONAL; unreviewed |
| Hurwitz orbits of reflection factorizations of pqC elements | Douvropoulos–Lewis 2024 (refereed), used as input |

**Contribution to the Hodge conjecture:** none new. AM closes one construction route (reflection-type non-Galois descent with full-domain period image) for the open nonsplit Weil sixfolds over Q(√−5) and Q(√−15). This is CONDITIONAL on unrefereed inputs and on unreviewed component proofs.

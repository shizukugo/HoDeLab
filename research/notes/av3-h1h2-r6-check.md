# AV3 · (H1)/(H2) of AU-2 criterion X, and the two-node strata R6

**Phase AV, worker AV3H1H2R6, 2026-12-21.** Case (a) of rStation 115 v1 §6 (unrefereed AI-agent preprint), N′ = 12: G₂₇ = 2×3.A₆, U the 3-dim reflection representation, 12 reflections, K = Q(√−15), σ = GaloisCyc(·,17). Question: can an 8-dim divisor D ⊂ 𝓗 carry a flat Hodge-compatible ψ: 𝕄_U ≅ 𝕄_{U^σ}? This note proves no case of the Hodge conjecture and does **not** close case (a).

Labels: PROVED (argument here, unrefereed) · COMPUTED (exact output of `research/experiments/av3-h1h2-r6-check.py`) · CITED (only via the repo notes named; no new primary source was fetched for this note) · CONDITIONAL · HEURISTIC · OPEN.

## 0. Verdict

| item | result | status |
|---|---|---|
| (H1) for the 96 AU-2 X-obstructed types | PROVED, in the form X actually uses, for **24** (all r = 2). Not provable from type data for the other **72** (all r = 1) | PROVED (Prop. 1.2) + COMPUTED (counts) |
| X on the 24 using only H1-proved constituents | still obstructed on every Nielsen pair, for **all 24** | COMPUTED |
| (H2) for the 96 | PROVED for **0**. Not refuted for any: no relevant constituent has h^{0,1} = 0, the one way δ vanishes identically. For the 24, reduced to a rank condition on an explicit 3-functional map (Prop. 2.2) | PROVED reduction; evaluation OPEN |
| unconditional exclusions from (1) | **0**. The 24 types become CONDITIONAL on (H2) alone (previously on H1 + H2) | — |
| R6 two-node strata | **21 777** outer types enumerated | COMPUTED |
| R6, excluded by an AN-5 certificate on an outer piece | **6 412** | PROVED mechanism (Thm 3.2) + COMPUTED; CONDITIONAL on R5 component coverage, as in AN-5 |
| R6, residual: outer active piece uncertified | **1 089** | OPEN |
| R6, residual: both outer pieces silent | **14 276** | OPEN (middle-piece certificates and graded tests not computed) |

## 1. (H1): Schur rigidity / non-mixing

### 1.1 What X needs (PROVED, from the AU-2 model §4.1)

The infinitesimal invariant δ(u) of the Gr₂→Gr₁ extension takes values in Hom(T_pS, Gr₁/F¹) modulo the lifts {θ(·)∘λ}. So X uses Gr₁(ψ_lim) **only through the induced map on Gr₁/F¹ = Gr₁^{0,1}**. The full-scalar form of (H1) stated in AU-2 §4.2 is more than X needs. The weaker form is:

> **(H1′)** For each relevant constrained ψ (π_ψ(K) ≠ 0), the map on Gr₁/F¹ induced by Gr₁(ψ_lim) carries the ψ-part to the α(ψ)-part as c_ψ·(α-induced map), with c_ψ constant, and receives nothing from the other constituents.

Lemma X.1 of AU-2 goes through verbatim under (H1′) + (H2).

### 1.2 Proposition (PROVED)

Hypotheses for a silent type τ with r ≥ 1 and a constrained constituent ψ:
- (i) h^{0,1}(ψ) = 1;
- (ii) ψ is the only constituent of Gr₁(U), over both pieces, with h^{0,1} > 0;
- (iii) Gr₁(U^σ) has exactly one constituent with h^{0,1} > 0.

Then (H1′) holds for ψ on **every** 7-dim component S of type τ, whatever S is.

*Proof.*
1. Gr₁(ψ_lim) is a flat isomorphism over S that preserves F¹ (AN-5 Prop. 2.2(4,5)). So it induces an isomorphism of the quotients Gr₁/F¹. By (ii) and (iii) both quotients are line bundles: H^{0,1}_ψ and H^{0,1}_{ψ′}.
2. The α-induced map β₀: M_ψ(U) → M_{α(ψ)}(U^σ) is a flat isomorphism of VHS (AN-5 §3.4). It therefore preserves Hodge numbers, so α(ψ) has h^{0,1} = 1 and by (iii) is the unique carrier ψ′.
3. Then β₀^{-1}∘Gr₁(ψ_lim) restricted to M_ψ induces on the line H^{0,1}_ψ multiplication by a nowhere-zero function c(p). Non-mixing is automatic, because no other source has a nonzero quotient.
4. In the relation P^σ_ψ Φ = c(p)·α·P_ψ on K, the maps Φ = Gr₂(ψ_lim), α and P are constant and π_ψ(K) ≠ 0. Hence c is constant. ∎

No monodromy or irreducibility input is used. Hypothesis (H2) is still needed to pass from the δ-relation to this linear relation.

### 1.3 Counts (COMPUTED)

The script asserts, on all 1 660 silent types and on both sides, that h^{1,0}(Gr₁) = h^{0,1}(Gr₁) = 3 − r. This gives two cases:
- **r = 2.** Exactly one h^{0,1}-carrier, with h^{0,1} = 1. Hypotheses (i)–(iii) hold whenever it is constrained.
- **r = 1.** h^{0,1}(Gr₁) = 2. Either two carriers or one carrier with h^{0,1} = 2, so (ii) or (i) fails.

On the 96 AU-2 X-obstructed types:

| | count |
|---|---|
| (H1′) PROVED for every relevant constrained constituent | **24** (r = 2: 12 at k = 4, 12 at k = 8) |
| (H1′) PROVED for some but not all | 0 |
| (H1′) not provable from type data | **72** (all r = 1) |
| X re-run using only H1-PROVED constituents: obstructed on all pairs | **24** (every one of the 24 survives) |
| X re-run on all 1 660 silent types with H1-proved constituents only | 24 obstructed, 30 mixed, 1 162 matched, 444 r = 0 |

**The 24 types.** All have g_I = 1 (unramified node).
- A is a zero piece, Gr₁(A) = 0: C2×C2 (#10, #13), D10 (#15) or S3 (#16, #18), k = 4.
- B is σ-symmetric with one constituent of type (1, 1): S4 (#9, #11) or C2×S4 (#5, #6), with 8 reflections.
- The mirror cases have k = 8.

Gr₁ is the single rank-2 VHS M_ψ of B. The full list is in the `.out` (lines `k=4 …`/`k=8 … r=2`).

### 1.4 Why (H1) is not provable for the other 72 (PROVED as a non-implication)

The r = 1 types have one of two shapes:
- **Two h^{0,1}-carriers**, e.g. (1,1)+(1,1) on A and B: 18 + 5 + 5 + 4 + 4 + … types.
- **One carrier of type (2, 2)**: 12 + 12 + 4 + 4 types.

**Two carriers.** A flat map M_χ → M_ψ′ between distinct constituents can be nonzero on Gr₁/F¹ whenever the two local systems over S share a sub-VHS. Over an unknown S, nothing excludes this.

**One (2, 2) carrier.** Scalarity on the 2-dim quotient needs π₁(S) to act irreducibly on M_ψ (Schur). It can fail in two ways:
- *Configuration where it fails.* If the carrier's piece has Hurwitz dimension 1 and S = {a} × X_other (× E), then M_ψ|_S is constant. Any Hodge isomorphism of the fixed HS is then flat, and non-scalar ones exist since h^{0,1} = 2.
- *Configuration where it needs computation.* If S dominates the carrier's piece, Lemma 5.3 of AN-5 gives finite-index image. Scalarity then reduces to irreducibility of every finite-index subgroup of the piece monodromy on M_ψ. That is computable but was **not** computed here (OPEN).

So (H1) for these 72 depends on S, not only on the type.

The suggested route "pairwise non-isomorphic constituents with distinct Hodge numbers ⇒ Schur" does not apply: every relevant constituent of the 96 has type (1, 1) or (2, 2), so distinct Hodge numbers never separate two carriers.

## 2. (H2): injectivity of the infinitesimal invariant

### 2.1 No vacuous constituent (COMPUTED)

δ_ψ ≡ 0 whenever h^{0,1}(ψ) = 0, because then Gr₁/F¹ has no ψ-part (PROVED). In that case (H2) fails outright. On the 96 types, no relevant constituent has h^{0,1} = 0, and filtering to h^{0,1} > 0 leaves all 96 obstructed. So AU-2's 96 are not undermined by this mechanism.

### 2.2 Reduction for the 24 (PROVED)

At p ∈ Δ_I, choose a basis u₁, u₂ of K (dim K = r = 2) and write
Φ_p: T_pΔ_I → C³, v ↦ (δ(u₁)(v), δ(u₂)(v), θ(v)).
Here θ(v) ∈ Hom(F¹, Gr₁/F¹) is 1×1, and the lifts are exactly C·θ.

**(H2) holds on S iff Φ_p|_{T_pS} has rank 3 at a general p ∈ S.**
- If rank Φ_p = 3, this is equivalent to ker Φ_p ⊄ T_pS.
- So (H2) fails for S iff, at a general point of S, rank Φ_p < 3 or T_pS ⊃ ker Φ_p.

**Partial evaluation.** For the node-position direction ∂_b on the B side (g_I = 1):
- θ(∂_b) = 0, since moving an unramified node does not change C_B.
- δ(u)(∂_b) = ⟨ω(b), u⟩, where ω spans F¹ of the dual constituent. This is evaluation of the abelian-integral derivative [HEURISTIC; standard Abel–Jacobi derivative, not re-derived in this note].
- This direction alone gives rank ≤ 1 on K. Injectivity must therefore come from the B-branch-point directions, which need the period data of the 8-point S4 / C2×S4 family.

**Status: OPEN.** No explicit computation of Φ_p was made, so (H2) is PROVED for **0** types.

(H2) is genuinely S-dependent: ker Φ_p is a ≥ 5-dim distribution on the 8-dim Δ_I, and a divisor S tangent to it is not excluded by any argument here.

## 3. R6: two-node strata

### 3.1 Setting (PROVED)

**Structure of the stratum.** In genus 0, a codimension-2 boundary stratum W is a chain A – C – B:
- k_A, k_B ≥ 2 and k_C ≥ 1 reflections, with k_A + k_C + k_B = 12;
- node elements p_A (the product over A) and p_B^{-1};
- the C-block product is q = p_A^{-1} p_B^{-1};
- ⟨J_A, J_C, J_B⟩ = G₂₇.

dim W = (k_A − 2) + (k_C − 1) + (k_B − 2) = 7. A component W ⊂ D̄ is then a 7-dim component S of D̄ ∩ Δ_I (AU-1).

**Limit along a disc.** Take a disc ν with ν(0) = p ∈ W general and ν(Δ*) ⊂ D. The one-variable argument of AN-5 Prop. 2.2 applies unchanged (Gr₁ = H¹ of the normalization, CITED there):
- Gr₁ = V_A ⊕ V_C ⊕ V_B, the parabolic H¹ of the three pieces;
- Gr₁(ψ_lim) intertwines the π₁(W)-actions, with loops in W pushed off into D near W as in AN-5 Prop. 2.2(5).

**Dominance.** S = W is the whole stratum component, a finite quotient of a product of piece-Hurwitz components. So S dominates each factor, with finite-index π₁ image (AN-5 Lemma 5.3).

### 3.2 Theorem (PROVED from AN-5 Lemmas 5.1–5.3; applied with COMPUTED certificates)

**Statement.** If an outer piece (A or B, one node, i.e. an AN-5 piece type) is active and carries one of the 136 AN-5 B2 certificates, and W's factor component contains the certified tuple (R5), then ψ cannot exist with S = W.

**Proof.** Take a loop γⁿ in X_A × {c} × {b}. It acts on V_C and V_B trivially and on Gr₀, Gr₂ with roots-of-unity eigenvalues. So Lemma 5.2 applies with ℓ_C, ℓ_B trivial, and no condition on C or B is needed. ∎

### 3.3 Enumeration (COMPUTED)

**Method.** The script:
- enumerates exact DP states for A (k_A ≤ 9) and B, and for the C block (k_C ≤ 8);
- requires a C block with the right product such that no proper reflection subgroup contains J_A, J_C′ and J_B. Here J_C′ is the reflection group of C; p_A ∈ J_A, so this is exact joint generation;
- records outer types (k_A, k_C, k_B, A-piece key, B-piece key), up to chain reversal. A piece key is (J-class, m, node class, Hodge numbers of U and of U^σ), as in AN-5;
- takes the certificate status from `an5-divisor-boundary.out` (sha256 `f3df4af8…3554804`; 155 active piece types, 19 NOCERT, parsed and asserted).

**Results.** 21 777 outer types:

| outer pieces | types | verdict |
|---|---|---|
| ≥ 1 certified active (cert+silent 6 042, cert+cert 269, cert+nocert 101) | **6 412** | EXCLUDED (Thm 3.2; CONDITIONAL on R5) |
| uncertified active (nocert+silent 1 008, nocert+nocert 15, silent+untested 66) | **1 089** | RESIDUAL (R4-type). "untested" = an active piece key absent from AN-5's list |
| both outer silent | **14 276** | RESIDUAL |

By (k_A, k_C, k_B), excluded/residual counts are in the `.out`. The splits (2,7,3), (2,8,2) and (3,6,3) have no exclusions.

### 3.4 What was not done for R6 (OPEN)

- **Middle piece C.** It has two non-reflection points, and J_C = ⟨p_A, C-reflections⟩ is not in general a reflection subgroup. Its Hodge numbers, s/0/d/active status and any B2 certificate were not computed. A certified active middle piece would exclude further types by the same Theorem 3.2 with A and B frozen.
- **Graded / weight-filtration tests on the 14 276 + 1 089 residual types.** The incompatibility test (piece Hodge multisets) and the X-type gluing on Gr₂ need C's data. Gr₂ = U-part of H¹(Γ) with dual graph G/J_A ⊔ G/J_C ⊔ G/J_B and edges G/⟨p_A⟩ ⊔ G/⟨p_B⟩, so r = dim U^{p_A} + dim U^{p_B} − Σ dim U^{J_•}. By AU-2 Theorem G.2, graded data alone cannot exclude types whose pieces are all s/0/d/rigid.
- **(H1) in R6 is more favourable.** S = W is known and dominates every factor. (H1) there reduces to irreducibility of finite-index subgroups of the piece monodromies, which is computable but not computed. (H2) remains an explicit-period question.
- **Outer types are coarse.** Different middle blocks are aggregated; fine R6 types with the C data would refine, not change, the 6 412 exclusions.

## 4. Reproducibility

- **Command (repo root):** `python3 research/experiments/av3-h1h2-r6-check.py > research/experiments/av3-h1h2-r6-check.out`
- **Run:** exit 0; 253 s wall (GAP glue over 775 167 keys, R6 enumeration); second run 256 s, byte-identical `.out`.
- **Code reuse:** parts E, D, G, M are copied from `au2-g27-silent-infinitesimal.py` (sha256 `47792cb0…62cc4a8`). The GAP glue now also returns the relevant-constituent list.
- **Assertions:** AU-2 counts reproduced (96/137/983/444), h^{1,0} = h^{0,1} = 3 − r, the AN-5 certificate list (155/19), and the GLUECHECK consistency checks.
- **Exactness:** integers, Fractions and GAP cyclotomics only; no floating point.
- **sha256:**
  - `.py`: `aaa6e21a5580a8c78d8d30aa9ed872259acf55fd26640d82ab7e1f664df62636`
  - `.out`: `f99d4a24825827e1edbc1b24f9b57b2440fc73d55d232034347ba0dc45adac77`

### 4.1 Determinism
Second run (256 s) compared with `cmp`: **byte-identical** (COMPUTED).

# Phase AY synthesis · blind reviews with independent reimplementations of Proposition AX and Theorem 6; class (e) W(E₈)·μ₈ components

**HEURISTIC — orchestrator synthesis, 2026-12-22.** Run [ay-run.md](../state/ay-run.md); checkpoint [325](../checkpoints/325-phase-ay.md). Worker files: [ay1 review](../reviews/ay1-ax1-components-blind.md), [ay2 review](../reviews/ay2-ax2-discriminants-blind.md), [ay3 note](ay3-e-we8mu8-components.md). Reviewed objects: [ax1 note](ax1-q2-descent-components.md), [ax2 note](ax2-q2-descent-discriminants.md). **Not a proof of the Hodge conjecture.** Nothing below is stronger than the file it summarizes.

## 1. Consolidated blind-review verdicts

Both referees worked only from their packets (`/tmp/ay-packets/packet1`, `packet2`; hashes and redactions in ay-run.md), without the AX scripts or outputs, and wrote their own exact implementations. Neither found a FALSE item or an unrepairable gap.

### 1.1 AX-1 (Proposition AX) — referee AY1, `ay1-ax1-reimpl.py`

| item | verdict | conf. | note |
|---|---|---|---|
| Groups (d), (f); Theorem A hypotheses for Q(√−2) | VALID | 0.97 / 0.9 | orders 92 160, 4608; ⟨χ_U, χ_U⟩ = 1; Q(χ_U) = Q(ζ₈) |
| Table 1 for (d) (9 twisted + 103 untwisted multisets); (f) single generating multiset, one class of 24 reflections | VALID | 0.96 | — |
| Lemmas L1–L4 | VALID | 0.92 | L3 re-proved independently |
| **Theorem F**: (f) has exactly one Hurwitz component, certified | **VALID** | **0.92** | PF₅ = ∅; 62 976 cores in 4 classes, one generating; exchange cases 20/16/16 reproduced |
| (d) structure (O₂(G″) of order 128, G″/O₂ ≅ S₆), base normal form, fibre sizes | VALID | 0.93–0.97 | all 9 fibre sizes reproduced |
| **(d) covering argument (D1–D4): the finite set meets every component** | **VALID** | **0.90** | no hidden assumption (lift, K-conjugation, marked Γ′, generation); independent certified covering set of 24 tuples |
| AX-1's specific upper bounds U and its 279 certified tuples | GAP (repairable, inessential) | 0.8 / 0.9 | withheld, Γ′-dependent artefacts; superseded by the reviewer's set; R10's conclusion VALID |
| **Proposition AX (1)**: (f), no (H3) descended source | **VALID, CONDITIONAL** | **0.88** | conditions (C1) rStation 115 Thm 3 / rStation 75 v2 (CLAIMED), (C2) Theorem A v2 |
| **Proposition AX (2)**: (d)(II), (d)(III), no (H3) descended source | **VALID, CONDITIONAL** | **0.87** | same |
| **Proposition AX (3)**: (d)(I), no maximal (9-dim) source; divisor case not covered | **VALID, CONDITIONAL** | **0.87** | scope statements accurate |

New in the review (PROVED + COMPUTED by AY1, unreviewed): **(d)(II) with c = (180; 0₂,¼,¾), (d)(III) with L′ = (2880; 0,¼,½,¾) and (d)(III) with L′ = (720; 0,⅜,½,⅝) each have exactly one Hurwitz component** (certified covering set of size 1, Nielsen class nonempty). The other six (d) counts are bounded by 5 ((I)), 2, 3, 3 ((II) c = 30, 360, 640), 2, 6 ((III) L′ = 1440, 720 ⅛) — sharper than AX-1's bounds.

### 1.2 AX-2 (Theorem 6, inert-prime screen) — referee AY2, `ay2-ax2-reimpl.py`

| item | verdict | conf. | note |
|---|---|---|---|
| Proposition 1 (kernel and image of res) | VALID | 0.95 / 0.92 | primes < 400; 1824 squarefree x ≤ 3000 |
| Lemma 2 (comparison; pointwise, any source dimension) | VALID | 0.85 | Shapiro-with-forms step checked on paper only |
| **Proposition 3** (integral lemma) | **VALID** | **0.9** | direct mod-𝔏 test at ℓ = 7, 23 (88 reductions); hypothesis (a) shown necessary at ℓ = 3 |
| Theorem 4 ([δ_F] = 1 on every component) | VALID | 0.9 | 42 independent witnesses |
| **Proposition 5** (inert q ∤ \|G\| never in S(δ_K)) | **VALID** | **0.87** | Brauer step written out from fetched lecture notes |
| **Theorem 6** (S(δ_K) ⊂ {2} ∪ {q ≡ 5 mod 8, q ∣ \|G\|}; classes with a prime ≡ 7 mod 8 excluded on every component, every source dimension) | **VALID** | **0.85** | conditions below |
| Proposition 5′ (CONDITIONAL on (C1)–(C2)) and §8 | VALID as conditional | 0.85 | — |
| Validations: G_F split (rStation 75 Thm C); Q(i) order-12 data δ = 3; order-4/8 data split | VALID | 0.85–0.9 | reproduced on independent witnesses |
| Three repairable gaps: "H₀(a,a) ∈ {1,2}" (false for norm-4 roots of G₃₁, unused); "primes ≡ 7 mod 8 never occur" (overstated); "b" undefined in §8 | GAP (repairable) | 0.75–0.95 | erratum appended to the ax2 note |

Conditions of Theorem 6 (review §5): genus-0 data (B = P¹, B′ ≅ P¹); (H2) "V realized over K" assumed; configuration from rStation 115 Table 1 (CLAIMED) — for (e) the restriction that special local orders divide 24 is genuinely used; standard topology (Poincaré duality with local coefficients, Shapiro/transfer compatibility of cup products) not fetched.

**Status upgrade (AA rule: blind review + exact computation).** Proposition AX and Theorem 6 (with Propositions 3, 5) are now **working-level VERIFIED, CONDITIONAL** — each has a blind review rated VALID and two independent exact implementations. Neither is refereed; both depend on the CLAIMED rStation 115 classification for their relevance.

## 2. Class (e) W(E₈)·μ₈ (AY-3)

| configuration | N′ | components | certificates | Corollary C (CONDITIONAL) |
|---|---|---|---|---|
| (e)(I) [L₁, L₂, R¹⁰] | 12 | **exactly 1** | 2 (B2; B1 on 1) | no maximal (9-dim) descended source; divisor case not claimed |
| (e)(III), all 8 | 11 | **exactly 1 each** | 1 each (B2; B1 on 6) | no (H3) descended source |
| (e)(II) + (3780; 0₆,½₂) | 11 | **OPEN** | 2 witnesses (one component) | nothing |
| (e)(II) + (2240; 0₆,⅓,⅔) | 11 | **OPEN** | 2 witnesses (one component) | nothing |

Labels: PROVED (good-pair node lemma, escape criteria, Theorem 3.5) + COMPUTED (complete pair enumeration: 39 248 pair classes for (I); 113 688, 453 648, 151 584, 151 584 for the four (III) problems; one good class each; every non-good class escapes within two rounds) + CITED (DL24 Lemma 2, Lemma 4 = LR16 Cor. 1.4, Prop. 6, Prop. 8, fetched and quoted); **unreviewed, single implementation**.

**Douvropoulos–Lewis Theorem 18 does not settle (e)(I) by itself:** it classifies Hurwitz orbits of reflection factorizations of one fixed parabolic quasi-Coxeter element, while the B₁₂-action also moves L₁, L₂ (changing x), and x is not parabolic quasi-Coxeter for 10 756 of the 39 248 pair classes. The proof replaces Theorem 18 by its ingredients plus a pair graph.

**(e)(II)** is OPEN: the block of 8 reflections can have x elliptic (no pair); over one anchor pair, 185 (resp. 260) triple classes with x elliptic and not quasi-Coxeter stay undecided, and reaching the anchor pair from every component is not shown.

**Specialist Question 4 (q = 5)** is not decided: the U-lattices of (d), (e) are absolutely irreducible modulo a prime above 5 (COMPUTED), so condition (C2) of Proposition 5′ holds for the induced lattice (PROVED); (C1) reduces to a Mackey double-coset condition (PROVED reduction); the existence of a 5-ramified cover B′ → B with (d)/(e) data and the 5-adic valuation of δ_K there are OPEN. Nothing computable on B′ can detect [5] (res([5]) = 1).

## 3. The Q(√−2) descent list of rStation 115 Thm 3 after Phase AY

| class | configurations | components | Theorem A consequence | review status | discriminant of any descended source |
|---|---|---|---|---|---|
| (d) G₃₁·μ₈ | (I) | ≤ 5, all certified | no maximal source; **divisor case OPEN** | verified (AX-1 + AY-1) | Theorem 6 (verified): split or S ⊂ {2} ∪ {q ≡ 5 (8), q ∣ \|G\|}; 5 ∣ \|G″\| |
| (d) | (II) ×4, (III) ×4 | 3 of 8 exactly 1; others ≤ 2, 3, 3, 2, 6; all certified | no (H3) source | verified | same |
| (e) W(E₈)·μ₈ | (I) | exactly 1, certified | no maximal source; **divisor case OPEN** | **unreviewed** (AY-3) | same; 5 ∣ \|G″\| |
| (e) | (III) ×8 | exactly 1 each, certified | no (H3) source | **unreviewed** (AY-3) | same |
| (e) | (II) ×2 | **OPEN** | none | — | same |
| (f) M·μ₄ | one | exactly 1, certified | no (H3) source | verified (AX-1 + AY-1) | same; \|G″\| = 2⁹·3², so q must divide \|G\| through K₀ or B′ → B |

Reading (HEURISTIC; conditional on rStation 115 Thm 3 (CLAIMED), Theorem A v2 and the review status in the table): a reflection-type descended source for a nonsplit Q(√−2) Weil sixfold could now only be: an (e)(II) source; an 8-dimensional divisor in the (d)(I) or (e)(I) Hurwitz space; or a source in an (e) component missed by an error in the unreviewed AY-3 argument. Any such source would have discriminant split or supported at primes q ≡ 5 mod 8 dividing |G| (Theorem 6).

## 4. New versus already known
- rStation 115 v1 Thm 3, Table 1, §6 (CLAIMED; https://rstation.ai/problems/hodge_conjecture/papers/115) poses the component questions; it does not count components. The component counts and certificates for (d), (e), (f) are new to our knowledge (absence of evidence).
- Douvropoulos–Lewis, Electron. J. Combin. 31(1) (2024) #P1.27, and Lewis–Reiner, arXiv:1603.05969 (New York J. Math. 22 (2016)) supply the Coxeter-group Hurwitz-orbit inputs used for (e); the reduction from components of [L₁, L₂, R¹⁰]-type classes to a pair graph is ours (AY-3), as was the analogous node method of AM-3 for W(H₄)·μ₄.
- The descended-discriminant restriction (Theorem 6) and the integral inert-prime screen (Propositions 3, 5) are new to our knowledge; they turn Severn's unproved inert-prime screen (Zenodo record 24172736, `transfer-theorem.tex`, as cited in AJ-3) into a proved statement for genus-0 Galois covers, and confirm rStation 75 v2 Thm C's G_F splitness claim (CLAIMED there) for genus-0 families.
- rStation 279 v1 (CLAIMED) gives a 2-parameter Q(√−2) family with δ = [5]; Theorem 6 allows [5] and does not decide it for (d)/(e).

## 5. Orchestrator verification
- `ay1-ax1-reimpl.py`: rerun with PYTHONHASHSEED=27182 — exit 0, 226 s wall, byte-identical `.out`, `ALL ASSERTIONS PASSED`.
- `ay2-ax2-reimpl.py`: rerun with PYTHONHASHSEED=31337 — exit 0, 161 s, byte-identical, `ALL ASSERTIONS PASSED`.
- `ay3-e-we8mu8-components.py`: rerun with PYTHONHASHSEED=16180 — exit 0, 579 s, byte-identical, `ALL ASSERTIONS PASSED`.
- Each worker had already run its script twice (one with a different hash seed); every rerun here used a third seed.
- Floating point: none in the mathematics. Timings go to stderr. ay1 and ay3 use numpy only for integer index/permutation arrays (largest key < 2⁶³). ay2 uses one seeded coin flip `rng.random() < 0.5` to choose the direction of random Hurwitz moves in its witness scramble (a deterministic pseudo-random choice, not a mathematical quantity).
- Isolation: both referees state they read only their packets; no web fetch by AY1; AY2 fetched four mathematical lecture notes (logged); AY3 fetched DL24 and LR16. No sub-agent used git or spawned agents; outputs disjoint (`ay1-*`, `ay2-*`, `ay3-*`).

## 6. Unverified / pending
1. AY-3's (e) results: unreviewed, single implementation; they rest on DL24 Lemma 2, Lemma 4 (= LR16 Cor. 1.4, computer-assisted, case-based), Prop. 6, Prop. 8, whose primary sources [BGRW17], [Weg17], [WY23] were not fetched.
2. AY-1's three new exactly-one-component results for (d): single referee, unreviewed.
3. (e)(II) (two configurations): component counts and Corollary C.
4. Exact component counts for six (d) configurations.
5. The 8-dimensional divisor cases of (d)(I) and (e)(I).
6. Theorem 6: the Shapiro-with-forms step of Lemma 2 is checked on paper only; (H2) is assumed; standard topology not fetched.
7. Question 4 (q = 5): condition (C1) for unknown (G, H); existence of a [5]-producing 5-ramified cover.
8. Everything depends on the CLAIMED rStation 115 Thm 3 for relevance.

## 7. What this run contributes to the Hodge conjecture (one sentence)
It proves no case of the Hodge conjecture: it independently confirms, at working level and conditionally, the exclusion of the (d) and (f) descent routes over Q(√−2) and the discriminant restriction for all three routes, and it adds (unreviewed) one-component certificates for (e)(I) and (e)(III), leaving (e)(II) and the two N′ = 12 divisor cases as the only open parts of this route.

## 8. Specialist questions
1. For W(E₈)·μ₈ with [L₁, L₂, c, R⁸] (c of spectrum (0₆,½₂) or (0₆,⅓,⅔)): how should one treat blocks whose product x is elliptic but not quasi-Coxeter (no pair available)? Is there a Hurwitz-orbit classification for factorizations of such x inside the reflection subgroup they generate (DL24 Prop. 7)?
2. Is the reduction "components of [L₁, L₂, R^m] ↔ connected pair graph + escape criteria" (AY-3 §3) known in the Hurwitz-space literature (e.g. as a braid-orbit statement for elements outside the reflection group)?
3. Exact component counts for G₃₁·μ₈ [L, L, R¹⁰]: is there a substitute for Lewis–Reiner Cor. 1.4 (pair normal form) in the non-real group G₃₁?
4. For q = 5: is the Mackey condition of AY-3 §7 Q4.3 satisfiable by a group G ⊃ H with a 5-cycle on G/H that carries (d)/(e) data, and what is the local factor of δ_K at a 5-ramified point?
5. As before for G₂₇: can an 8-dimensional divisor of the (d)(I) or (e)(I) Hurwitz space carry H¹_par(U) ≅ H¹_par(U^σ)?

## 9. Recommendation for Phase AZ (not started)
**Primary: close class (e) to working level.** (i) Blind review, with an independent reimplementation, of AY-3 §3 (good-pair node lemma, escape criteria, the complete pair enumeration and pair graph) and its DL24/LR16 inputs (fetching [BGRW17] Thm 1.1 if possible); (ii) in parallel, attack (e)(II) with "criterion D" (elliptic non-quasi-Coxeter blocks via the maximal-rank reflection subgroups R with x ∈ R, AY-3 backlog 2) or the local certificate lemma (backlog 3).
**Then (Phase BA or a third AZ worker): a standalone note** "The Q(√−2) descent classes of rStation 115: Hurwitz components, Theorem A certificates and the discriminant restriction" consolidating Proposition AX, the (e) results and Theorem 6 with the AY errata folded in, followed by one confirming blind read.
Secondary (low priority): exact (d) counts via Schreier generators or a lifting invariant; Question 4 for the smallest (G, H) with a 5-cycle.

# 306 · Phase AF: parallel audit of Silaev and Severn (Track A); split eightfolds over Q(√−3) (Track B)

**HEURISTIC — read first.** [AF state](../state/af-run.md) · Track A: [audit note](../notes/af-track-a-audit.md), [blind review](../reviews/af1-silaev-blind-review.md), script [`af2-severn-g32.py`](../experiments/af2-severn-g32.py) → [`af2-severn-g32.out`](../experiments/af2-severn-g32.out) · Track B: [eightfold note](../notes/af-track-b-eightfolds.md), script [`af3-eightfold-check.py`](../experiments/af3-eightfold-check.py), whose output is quoted verbatim in the note §5.

**This phase proves no new case of the Hodge conjecture.** Phase AG was not started. Every literature item below was fetched by the tracks on 2026-12-19.

## Orchestrator verification

**COMPUTED.** The orchestrator reran both scripts after both tracks had finished.

| Script | Command | Runtime | Result |
|---|---|---|---|
| af2 | `python3 research/experiments/af2-severn-g32.py > research/experiments/af2-severn-g32.out` | 104.5 s | All assertions pass. stdout is byte-identical to the committed `.out` (`cmp`). |
| af3 | `python3 research/experiments/af3-eightfold-check.py` | 133.7 s | Exit 0. All 57 non-runtime output lines occur verbatim in the Track B note. |

Isolation was kept:
- **Track A** wrote only its note, its script and the script output.
- **Track B** wrote only its note and its script.
- **The blind review file was written by the orchestrator** (see below). Neither track ran git.

**Deviation.** The subagents had no task tool, so TrackA could not spawn the blind reviewer and reported BLOCKED_SPAWN. The orchestrator spawned it instead.
- The reviewer was given only a packet built by TrackA: verbatim Silaev §§2–3 and 5–6, plus the T1/T2 invariants, with no AE interpretation.
- The orchestrator added one factual sentence to the packet, fixing a convention: the d_j printed in the AE outputs equal Silaev's h^{1,0}_{n−j}.
- The reviewer was told not to read any repository file.
- The orchestrator saved its report verbatim.

## Track A

### AF.1 Silaev, Prop. 5.1–6.1: one blind review (HEURISTIC; not "verified")

| | T1 = (18;1,4,4,9) | T2 = (6;1,3,3,3,3,3,4,4) |
|---|---|---|
| Prop. 5.1 | VALID | VALID |
| Cor. 5.2 | GAP, repairable: G1 (the addition map on C^{r\|J\|}, composed to A) and G2 (work in Alg ⊗ C; conjugation stability) | GAP, repairable: G1, G2 |
| Prop. 5.3 | VALID | VALID (join route) |
| Prop. 6.1 | VALID; G5 repairable (Galois transitivity and Goursat instead of "Q-simplicity") | VALID; G6: dim 35 reproduced only numerically |
| W algebraic on every member | follows after G1/G2 | follows after G1/G2 |
| HC for the Hodge-generic member | follows | follows, with the dim-35 caveat |

The reviewer found nothing FALSE and no structural gap; confidence 0.8. Its G2 is the same issue that AE's internal reading found as the "Galois trace" step. AE reached it independently, but AE is not blind. The finite steps are COMPUTED in AE (`ae3-structure.out`).

Open items:
- the exact computation of dim 35;
- a second referee for the repairs G1, G2 and G5;
- Shioda 1979, seen only through secondary sources (not load-bearing).

### AF.2 Severn's G32 family (hexagon 2610.00246v3; unrefereed)

**Definition (quoted in the note).** G is the Shephard–Todd G32 ⊂ GL₄(K), of order 155520, acting by its natural representation ρ. The covers are branched over 13 points: 6 in class R1, 6 in class R2, 1 in class I. The genus of C is 505441, and ρ has multiplicity 6.

| Claim of Severn | AF.2 result | Label | Conditions not re-proved |
|---|---|---|---|
| ρ-factor of Weil type (3,3) | (3,3) by Chevalley–Weil, under both conventions | COMPUTED | — |
| Discriminant −2/81 ≡ [−2] (Prop. 6.3) | **[−2], nonsplit**, for all 4 possible mapping classes of φ. The cell model has genus 487 and degree 1440. Method: the S = Stab(root) Hecke operator, independent of his Lemma 6.2. Controls: T2 gives [−2]; (1,1,1,1,5,5,5,5) gives [−1]. | COMPUTED (exact) | Katz rigidity of the base tuple; Lemma 5.2 (monodromy = G; Atlas indices not fetched) |
| Family dimension 10; rank 9 near C₀ (Prop. 5.9) | dim 10 and rank ≤ 9 (PROVED). rank M(0) = 5 mod p, Smith invariants (0,0,0,0,0,1,2,2,2), all ten 9×9 minors of order exactly θ⁷, ratios equal to Severn's exact values, at **two** primes with p-unit checks. Hence **rank 9**, and the image contains an open subset of the 9-dimensional [−2] locus. | COMPUTED (exact modular, lifted to Q by the p-unit argument) | Lemma 5.1 (codifferential; Frediani–Ghigi–Penegini not fetched); dictionary Lemma 5.3. Same method as Severn, independently implemented. |
| W algebraic on every [−2] sixfold (Thm A) | **not checked**: §4 (51 Schoen suppliers, Milne, the new Lemma 4.3) and §7 (spreading) | UNVERIFIED | — |

**Verdict A.**
- **Silaev:** positive after one blind review, pending the repairs and the exact dim 35.
- **Severn:** the discriminant and dominance inputs are confirmed. The algebraicity mechanism (§4) is the remaining load-bearing step, and Theorem A stays UNVERIFIED.

## Track B: split Weil eightfolds over Q(√−3)

| Route | Reach versus the 16-dimensional split component | Obstruction | Label |
|---|---|---|---|
| Refereed literature (Schoen 1988 Cor. 3.1; Schoen 1998; Koike 2004; van Geemen–Verra 2003) | sub-loci only: étale Z/3 Pryms of genus 5 (dim 12), 20 split simple cyclic families (dim 7), products of fourfolds (dim 8), a quaternionic family (dim 6) | No refereed theorem on the whole component | CITED + COMPUTED |
| Markman, n = 4 (2502.03415, 2509.23403) | would reach the whole component | The secant construction, Hodge-type persistence, disc (−1)ⁿ and spreading hold for all n. Semiregularity via Lemma 11.3 fails: on the K-secant plane χ(F,F) = 0 for n = 3 but 8d(dx²+y²) > 0 for n = 4, so ext² = χ − 2 + 2ext¹ > 12 whenever HT¹ → Ext¹ is injective. For Example 8.2.3, ext² ≥ 30 when d = 3. Needs (N1), Question 11.4, and (N2), an n = 4 secant object; both are open (§12). | COMPUTED (χ); PROVED (bookkeeping); HEURISTIC (the "rank-12 target") |
| Abelian-cover Pryms (Schoen, Patel–Zhang) | ≤ 12 | dimension | PROVED + COMPUTED |
| Cyclic covers of P¹ | ≤ 7 (269 Weil data) | dimension | COMPUTED |
| Hyper-Kähler: Kummer type, OG6, Floccari–Fu | Weil fourfolds only | no eightfold construction in the fetched sources | CITED |
| Severn G₃₄ (2610.00387v2 Thm A) | Hurwitz dimension 17 ≥ 16; multiplicity 8, (4,4) | unrefereed; dominance via maximal degeneration not checked | UNVERIFIED (arithmetic COMPUTED from cited data) |
| Products A × S, with A nonsplit [−2] and S of class [−2] | 10-dimensional locus | W(A × S) is algebraic ⇔ W(A) is (Track B Lemma B + AE Lemma 2), so the products are exactly as hard as the sixfold | PROVED (internally checked) |
| A_t × X_t ⊂ J(C_t) (T1) | 1-dimensional | Circular: W(X_t) is divisorial, and K acts through different elements of Q[Z/18] on the two factors | PROVED (internally checked) |

**Verdict B.**
- **General split Q(√−3) eightfolds:** BLOCKED in the refereed literature. There are two viable openings, (O-A) and (O-B), defined in the AG decision matrix below.
- **Products (i):** BLOCKED as a separate route.
- **A_t × X_t (ii):** BLOCKED, because circular.
- **Sanity checks:** every route uses projective varieties and rational correspondences, and none makes an integral claim. A sheaf deformation must stay on the polarized Weil locus, or it would contradict Voisin's counterexample (math/0112247, Thm 1, §3).

## Decision matrix for Phase AG (not started)

| Option | Payoff if it succeeds | What is already done | Load-bearing unknown | Cost / feasibility | Recommendation |
|---|---|---|---|---|---|
| **AG-1: Severn 2610.00246 §4 + §7** (cycles on the dominant G32 family; spreading) | W algebraic on every Q(√−3) sixfold of class [−2] (unrefereed claim), covering T1, T2 and the whole [−2] component | discriminant and rank 9 (AF.2) | the 51-supplier character identity (finite, exact-checkable); Lemma 4.3, a modification of Schoen's proof (needs a blind review); Milne's theorem (refereed); Katz rigidity and Lemma 5.2 inputs | moderate: finite group-character computations plus one blind review of Lemma 4.3 | **Primary** |
| AG-2: close Silaev | algebraicity on the 7 families, the generic Hodge ring for T1/T2 | one blind review (positive) and AE's exact finite steps | the exact dim 35 (Gassner Lie algebra in exact arithmetic), and a second referee for G1, G2, G5 | low | Secondary: cheap, but covers ≤ 5-dimensional sub-loci only |
| AG-3: Severn 2610.00387 G₃₄ (O-A) | split eightfolds, hence every Q(√−3) sixfold by AE Lemma 2 | arithmetic of the cited data | dominance (17 nilpotent logarithms), the §§4–5 identity, Milne | high: G₃₄ is not built in our GAP setup; same author and machinery as AG-1 | After AG-1 |
| AG-4: Markman Question 11.4 (O-B) | split eightfolds for all K | the obstruction is located exactly | a new semiregularity theorem and an n = 4 secant object | open research | Not recommended for a computational phase |

## Verdict table

| Claim | Label | Evidence |
|---|---|---|
| Silaev Prop. 5.1–5.3 and 6.1 hold for T1, T2 after repairable gaps | HEURISTIC (one blind review) | af1-silaev-blind-review.md |
| Severn G32 ρ-factor is (3,3) with class [−2] | COMPUTED (exact), conditional on Katz rigidity and Lemma 5.2 | af2-severn-g32.out |
| Severn G32 period map has rank 9 near C₀, so its image is open in the [−2] locus | COMPUTED (exact modular), conditional on Lemmas 5.1 and 5.3 | af2-severn-g32.out |
| Severn Thm A (W algebraic on all [−2] sixfolds) | UNVERIFIED | — |
| No refereed theorem on split Q(√−3) eightfolds; cover routes reach ≤ 12 dimensions | CITED + COMPUTED | af-track-b-eightfolds.md §1, §3; af3 |
| Markman's Lemma 11.3 route fails on fourfold factors: χ(F,F) > 0 for n = 4 | COMPUTED + PROVED; target rank HEURISTIC | af-track-b-eightfolds.md §2.3 |
| W(A × S) algebraic ⇔ W(A) algebraic; A_t × X_t circular | PROVED (internally checked) | af-track-b-eightfolds.md §4 |

## New versus already known

- **Known (cited):**
  - Silaev's claims;
  - Severn's claims and certificates;
  - Markman's construction and his Question 11.4;
  - Schoen's moduli count;
  - Floccari–Fu and Markman (JEMS) for fourfolds.
- **New here, small:**
  - an independent blind review of Silaev §§5–6 for T1/T2, with classified gaps;
  - an independent exact confirmation of Severn's discriminant and rank-9 inputs;
  - the computation χ(F,F) = 8d(dx²+y²) on the K-secant plane for n = 4, which locates where Markman's genus-3 count fails;
  - the equivalence W(A × S) ⇔ W(A);
  - the dimension bounds ≤ 12 and ≤ 7 for cover families of split eightfolds.

**What this run contributes to the Hodge conjecture.** Nothing new is proved. It narrows the [−2] question over Q(√−3) to a single unchecked step, §4 of Severn's preprint, and shows that split eightfolds offer no easier route.

## Specialist questions

1. Severn 2610.00246 Lemma 4.3 modifies Schoen's 1988 argument for exponent m/2 with 4 | m. Is this modification correct?
2. Is the 35-dimensional closure of the N = 8 Lauricella monodromy Lie algebra provable exactly, for example by a Zariski-density criterion for reflection groups?
3. Markman's Question 11.4: does semiregularity hold when σ_E is only injective on Im ev_E? Is there an n = 4 K-secant object with ker ev_E = ann ch(E)?
4. Is Severn's G₃₄ maximal-degeneration dominance (2610.00387 §8) correct?

**Unverified / pending.**
- AF.1 is a single blind review.
- AF.2 is conditional on Katz rigidity and Lemmas 5.1, 5.2 and 5.3.
- Severn §4 and §7 and the whole of 2610.00387 are unchecked.
- Track B's "rank-12 target" is HEURISTIC.

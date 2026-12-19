# 305a · Phase AE.1: targets and exact invariants

**HEURISTIC — read first.** [AE state](../state/ae-run.md) · script [`ae1-invariants.py`](../experiments/ae1-invariants.py) · output [`ae1-invariants.out`](../experiments/ae1-invariants.out). Run `python3 research/experiments/ae1-invariants.py > research/experiments/ae1-invariants.out` (under 1 s, deterministic, all assertions pass). It imports `cover()` from [`ac-validate.py`](../experiments/ac-validate.py). That script was refactored in this run: `cover()` now also returns the form, the deck matrix and the kernel basis, and its checks run under `main()`. Its output is byte-identical to the output before the refactor.

## Premise correction (major; recorded before AE.2)

**CITED — the targets are not open in the source that lists them.** A. Silaev, [*Discriminants of Weil structures on cyclic covers and families of non-split abelian sixfolds of Weil type satisfying the Hodge conjecture*](https://zenodo.org/api/records/25101941/files/nonsplit-weil-geomded.pdf/content), retrieved 2026-12-19. It is a preprint, "submitted to a journal (currently under review)", prepared with AI assistance. Theorem B states: "For all 114 families the Weil classes are algebraic on every member." It also states that the Hodge conjecture holds for the Hodge-generic member of each of the thirteen nonsplit families. The proof (§5) uses Sym^{N−2} of the curve, the projective rigidity of N hyperplanes in P^{N−2}, and the inductive structure of Fermat varieties.

So the request's premise, that these are the nonsplit families where known methods fail, does not hold for the method of the same paper. AE.2 and AE.3 analyse that method, together with the refereed methods that do fail.

**CITED — unrefereed general claims.** Three further unrefereed preprints claim the Weil classes of every Q(√−3) Weil sixfold, either with discriminant −2 or with any discriminant:
- Severn, [hexagon 2610.00246v3](https://hexagonmath.org/pdf/2610.00246v3), Thm A;
- Severn, [hexagon 2610.00387v2](https://hexagonmath.org/pdf/2610.00387v2), Thm B;
- [rStation paper 56](https://rstation.ai/problems/hodge_conjecture/papers/56), Thm A.

All three were fetched 2026-12-19 by the literature scout, and none is refereed. They are not used as inputs.

## Census

**PROVED — internally checked; exact computation.** The thirteen data are the twelve n = 6 rows of Silaev's Table 1 plus (18; 1,4,4,9). Modulo S_N and (Z/n)^* they form **7 geometric families**: the twelve n = 6 rows pair off under a ↦ 5a = −a. The script lists the six pairs (`GEOMETRIC_FAMILIES` line).

The curve y^n = ∏(x−b_i)^{a_i} is the same for a and −a; only the generator σ is replaced by σ^{−1}. Silaev's Prop. 3.1 counts families "up to the action of S_N and of (Z/n)^*", and under that convention the count is 1 + 6, not 13. **HEURISTIC:** the 13 is a count of data with a fixed K-orientation. That convention is not stated, and for n = 18 the paper identifies orientation-reversing units.

The data also satisfy two further checks:
- Every datum fails Schoen's simplicity condition (Schoen 1988, p. 11).
- Every n = 6 datum has an odd number of exponents equal to 3, matching Silaev Cor. 1.1(2).

## Targets

The two targets are:
- **T1 = (18; 1,4,4,9).** Silaev's benchmark Shimura curve, tested in AC.1: the lowest-dimensional family (dimension 1) and the one with the most symmetry (E = Q(ζ₁₈) acts on the new part).
- **T2 = (6; 1,3,3,3,3,3,4,4) ≡ (6; 2,2,3,3,3,3,3,5).** It has the lowest genus (9) and the smallest cover degree (6) among the thirteen data, and 240 datum symmetries.

| Invariant | T1: y¹⁸ = x(x−1)⁴(x−t)⁴ | T2: y⁶ = (x−b₁)(x−b₂)³⋯(x−b₆)³(x−b₇)⁴(x−b₈)⁴ |
|---|---|---|
| genus, N, family dimension | 12, 4, 1 | 9, 8, 5 |
| cone orders | (18,9,9,2) | (6,2,2,2,2,2,3,3) |
| d_j (j: d_j, d_{n−j}) | 1:(2,0) 2:(1,0) 3:(1,1) 4:(0,1) 5:(2,0) 6:(1,0) 7:(1,1) 8:(0,1) 9:(0,0) | 1:(3,3) 2:(1,0) 3:(2,2) |
| isogeny decomposition, by order of character (dimension) | order 3: E₀, the j = 0 curve (1, rigid); order 6: new part of the Z/6-cover (1,4,4,3) (2, varies); order 9: Z/9-cover (1,4,4) (3, rigid CM); order 18: A (6) | order 2: the genus-2 curve y² = ∏_{i≤6}(x−b_i) (2, varies); order 3: E₀ (1, rigid); order 6: A (6) |
| Weil sixfold A: polarization elementary divisors | (1,1,1,2,6,6) | (1,1,1,1,3,6) |
| det_K h, class | −4608 = −2⁹·3², class [−2], nonsplit | −1152 = −2⁷·3², class [−2], nonsplit |
| K-signature; L-signatures | (3,3); over Q(ζ₁₈): {1,17}:(2,0), {5,13}:(2,0), {7,11}:(1,1) | (3,3); L = K |
| Moonen (3.3.1) dim S(μ_n), against N−3 | 2 against 1: not special in A₁₂. The new part alone gives 1, so its period map dominates a 1-dimensional unitary Shimura curve | 12 against 5. The new part alone gives 9 (the U(3,3) Weil locus); 5 < 9 |
| generic Aut(C) | Z/18: no 4-cone orbifold overgroup of index ≥ 2 passes the covering test | Z/6: an overgroup needs ≥ 8 cones, which gives index ≤ 4/3 |
| extra symmetry | at t = −1 the map (x,y) ↦ (−x, ζ₃₆y) has order 36; the quotient (0;4,9,36) is a triangle group, so this is a CM point | S₅ × S₂ permutes the equal exponents (240 datum symmetries); generically there is no automorphism beyond Z/6 |

## Notes on the table

**PROVED — internally checked.** In both targets the hermitian determinant is computed directly from the topological intersection form, by Gaussian elimination over K. It is independent of Lemma 1 and agrees with it: det ≡ −s. The Q-dimension of each character part equals the rank of ker Φ_e(σ) on H₁(C, Z).

**CITED — Hodge group.** Exact upper bound: Hdg(A) ⊆ Res_{F/Q} U(h_L), because Hdg commutes with L. For the lower bound, Silaev Prop. 6.1 is a "sketch" giving derived group Res_{F/Q} SU(h_L), with a centre torus of rank 2 (T1) and 0 (T2). van Geemen CIME 6.11 gives SU_H for the general Weil 2n-fold. T2 is not general in that moduli space (dimension 5 < 9), so 6.11 does not apply to it directly.

**CITED — finite maximality.** Singerman's list is cited from two secondary sources, Breuer's errata Thm 5.1 and Costa–Parlier Table 2.1. The original paper was not fetched (HTTP 403). The script's covering test is an independent necessary-condition check.

**Unverified / pending.** No blind review of AE.1. The CM type at t = −1 was not computed.

Next: AE.2, the failure table with sources spot-checked.

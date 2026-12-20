# AL3 scout · K = Q(√−15): cover sources for Weil sixfolds and split Weil eightfolds

**HEURISTIC scouting note with exact computations — Phase AL, worker AL3, 2026-12-20.** It proves no case of the Hodge conjecture.

Labels:
- **COMPUTED**: exact output of `research/experiments/al3-qsqrt15-scout.py`, complete only on the search space stated;
- **PROVED**: a short internal argument, not reviewed;
- **CITED**: checked against rStation 115, fetched in this run;
- **CONDITIONAL**, **HEURISTIC**, **UNDECIDED**: as named;
- **UNVERIFIED**: not checked against a source in this run.

"Claimed" means claimed in an unrefereed preprint.

## 0. Verdict

**No candidate survives, so there is no Hermitian form or discriminant to compute.** For K = Q(√−15), the cover routes examined give no family of K-Weil sixfolds of dimension 9 (the full domain). They also give no family of K-Weil eightfolds of dimension 16, nor of dimension 15 (a hypersurface for rStation 67 Thm B).

| route | result | label |
|---|---|---|
| **Cyclic covers** y^m = ∏(x−t_k)^{a_k}, 15 ∣ m, any m, any r, any exponents | K acts only on the pieces P_d with 15 ∣ d. Their Q-dimension is φ(d)·n_d with 8 ∣ φ(d), so 12 (a sixfold) never occurs, not even as a sum of pieces. The pieces of K-dimension 8 are (d, n_d) = (15, 2), (30, 2), (60, 1), or P₁₅ ⊕ P₃₀ with n = 1 each. They have period dimension ≤ 4 and moduli ≤ 1. Their generic End contains Q(ζ_d), which has degree ≥ 8 | PROVED + COMPUTED (exhaustive over residues) |
| **Direct G-covers**, χ irreducible with Q(χ) = K, on three search spaces: SmallGroups (every n ≤ 1000 with 15 ∣ n, including n = 960), all of CTblLib, and 8 imprimitive G(m,p,n) | 94 faithful characters on 41 SmallGroups, 1020 characters on 189 CTblLib tables, none in G(m,p,n). **No such χ has a pseudo-reflection.** The largest r is 9 under the sixfold budget (need ≥ 12) and 10 under the eightfold budget (need ≥ 18). So the family has dimension r − 3 ≤ 6 (sixfold budget) or ≤ 7 (eightfold budget) | COMPUTED |
| **rStation 115 descent, N′ = 11** (the 6 G₂₇ data and the 6 W(H₄)×μ₃ data of forms II and III) | Hurwitz dimension 8 < 9 | PROVED from CITED factorization |
| **rStation 115 descent, eightfolds** (m = 4) | needs Σr_i = 8 + 2u′ ≥ N′ ≥ 18; G₂₇ gives 14 and W(H₄)×μ₃ gives 16 | PROVED |
| **rStation 115 descent, N′ = 12**: G₂₇ with 12 reflections; W(H₄)×μ₃ with [ω-type, ω̄-type, 10 reflections] | A full-domain source must dominate a 9-dimensional Hurwitz component of (P¹, 12 points, G″) and carry a flat isomorphism H¹_par(U) ≅ H¹_par(U^σ). For the Hurwitz components of **12 explicit seeded tuples** (6 per group), exact braid-monodromy elements show that no such isomorphism exists on any finite-index subgroup. So **no dominant descent source exists over those components**. Other components are **UNDECIDED** | PROVED, with COMPUTED exact input, per component |

**Answer to the phase question (HEURISTIC).** For K = Q(√−15), the full-domain targets are genuinely open and unclaimed:
- *nonsplit sixfolds* (δ classes carried by the symbols at 3 and 5);
- *split eightfolds*.

rStation 115 lists two descent candidates over K and says "We do not know whether any of them is realized" (CITED). This scout closes the cyclic and direct-character routes exactly, on the search spaces stated. It reduces the descent route to Hurwitz components not yet sampled.

## 1. Cyclic covers (Part 1)

**Setting (PROVED; standard Chevalley–Weil).** Take Σa_k ≡ 0 mod m, and write ⟨x⟩ for the fractional part.
- **Eigenspaces.** The eigenspace V_j has dimension #{k : m ∤ ja_k} − 2. Its Hodge numbers are h^{1,0}_j = −1 + Σ⟨−ja_k/m⟩ and h^{0,1}_j = −1 + Σ⟨ja_k/m⟩.
- **Pieces.** For j of order d, these numbers depend only on a_k mod d. The primitive Q(ζ_d)-piece P_d therefore has Q-dimension φ(d)·n_d, where n_d = #{k : d ∤ a_k} − 2. It depends only on the N_d = n_d + 2 visible points, so it has at most N_d − 3 moduli.
- **Where K acts.** K ⊂ Q(ζ_d) iff 15 ∣ d. Then √−15 acts on V_j by χ_K(j)√−15, where χ_K(a) = (a/3)(a/5); the script asserts that ker χ_K = ⟨2⟩ = {1, 2, 4, 8} mod 15.

**Lemma C1 (PROVED; asserted for 15 ∣ d ≤ 6000).** If 15 ∣ d then 8 ∣ φ(d).
- No K-stable sum of pieces has Q-dimension 12. Hence **no K-Weil sixfold is a cyclic isotypic piece or a sum of such pieces**, for any m.
- End⁰(P_d) ⊇ Q(ζ_d), of degree ≥ 8. So the generic endomorphism field is never exactly K.

**Lemma C2 (PROVED; enumerated).** Since φ(d)/2 ∈ {4, 8, 12, …}, K-dimension 8 forces one of the following:
- a single piece with (d, n_d) ∈ {(15, 2), (30, 2), (60, 1)};
- P₁₅ ⊕ P₃₀ with n = 1 each.

All these pieces have at most 4 visible points.

**Exhaustive enumeration (COMPUTED).** Every residue multiset was enumerated:

```
  d = 15, n_d = 2, N_d = 4 visible points:   158 residue multisets; ... with (4,4): 48; max period dimension ... = 4; moduli <= N_d - 3 = 1
  d = 30, n_d = 2, N_d = 4 visible points:  1202 residue multisets; ... with (4,4): 548; max period dimension ... = 4; moduli <= N_d - 3 = 1
  d = 60, n_d = 1, N_d = 3 visible points:   600 residue multisets; ... with (4,4): 388; max period dimension ... = 0; moduli <= N_d - 3 = 0
  sum P_15 (n=1) + P_30 (n=1): 38 x 150 pairs, 1292 with K-signature (4,4); each piece rigid (N_d = 3): period dimension 0
```

K-signature (4,4) does occur, but always with period dimension ≤ 4, at most 1 modulus, and End ⊇ Q(ζ_d).

HEURISTIC caveat: a K-sub-Hodge structure strictly inside a larger P_d could only occur on special loci (for very general members P_d has Q(ζ_d)-action and big Mumford–Tate group). This was not computed.

## 2. Character screen (Part 2)

**Lemma P (PROVED).** Let χ be K-valued and let c(g) = 1, so g has a single nontrivial eigenvalue λ.
- Then χ(g) = d − 1 + λ ∈ K, so λ is a root of unity in K, i.e. λ = −1.
- So every pseudo-reflection is an involutive reflection, of age ½.
- If c_min ≥ 2, then r ≤ Σc/2, i.e. r ≤ d + 3 for the sixfold budget and r ≤ d + 4 for the eightfold budget.

**Budgets.**
- Sixfold: Σc = 2d + 6, Σage_χ = d + 3, r ≥ 12.
- Eightfold: Σc = 2d + 8, Σage = d + 4, and r ≥ 19 (dominant) or r = 18 (hypersurface).

These follow from CW (h(V) = Σc − 2d and h^{1,0} = −d + Σage). They agree with Severn's Cor. "Budget" as quoted in AJ-3 and AK-1; that source was not re-fetched here (UNVERIFIED in this run).

**Columns of the tables.**
- r6bd = ⌊(2d+6)/c_min⌋.
- r6dp is the exact class-level maximum of r over multisets with the required Σc *and* Σage. It ignores product-one, so it is an upper bound for the achievable r.
- r8bd and r8dp are the same for the eightfold budget.

**Exact search space (COMPUTED).**
1. **SmallGroups.** All 15 292 groups of order n ≤ 1000 with 15 ∣ n (n = 15, 30, …, 990, including all 11 357 groups of order 960).
   - Exact necessary filter: nonabelian, cyclic centre, and a non-real class of elements of order divisible by 15. (χ(g) ∈ K∖Q forces K ⊂ Q(ζ_{ord g}), so 15 ∣ ord g, and g ≁ g⁻¹.)
   - 3 790 groups pass. Their faithful characters of degree > 1 with Q(χ) = K were then listed: 94 characters on 41 groups, of degrees 4, 6, 8, 12.
2. **CTblLib.** All 2 392 tables (`AllCharacterTableNames(IsDuplicateTable, false)`), of which 1 533 have 15 ∣ order. Every irreducible χ, faithful or not, with Q(χ) = K was kept: 1020 characters on 189 tables.
   - These include the ATLAS groups 3.A6.2₁, 2×3.S6, S3×3.S6, 6.A6.2₁, (A5×3):2, (2.A5×3).2, 2.(A5×A4).2, A8, A9, 3.J3.2, 3.O'N.2, M23, M24 and McL.
3. **Imprimitive reflection groups**, as permutation groups: G(30,1,2), G(15,15,3), G(15,5,3), G(15,3,3), G(15,1,3), G(30,30,3), G(30,15,3), G(30,10,3). None has a character with Q(χ) = K. Smaller G(m,p,2) with 15 ∣ m and order ≤ 1000 lie inside space 1.
4. **G₂₇ and W(H₄)×μ₃** (Part 3). Neither has an irreducible character with field exactly K (`KCHARS … 0`).

**Results (COMPUTED).**
- **Pseudo-reflections.** Zero pseudo-reflection classes occur over all 1020 CTblLib characters, and zero among the SmallGroups hits.
- **Largest r.** The largest r is 9 under the sixfold budget and 10 under the eightfold budget. The CTblLib histogram of r6bd is {3: 56, 4: 784, 5: 62, 6: 82, 7: 14, 8: 2, 9: 20}.
- **Best direct data**, i.e. those with r6bd = 9 (family dimension ≤ 6) and c_min = 2:
  - 2×3.S6, χ₂₄ and χ₂₆ (d = 6, faithful);
  - S3×3.S6 (d = 6);
  - C2×(A5:S3) = SmallGroup(720,770) and A5:(C3:C4) = SmallGroup(720,413) (d = 6);
  - a few large 2-local CTblLib groups with d = 6, 189 or 216.

  2×3.S6 ⊃ G₂₇ = 2×3.A6 with index 2, and χ₂₄ = Ind U: it is the Galois descent of G₂₇. Its c_min = 2 is the doubling of reflections that rStation 115 Lemma 7.1 and Thm 1 describe (CITED).
- **Smallest example.** SmallGroup(60,7) = C15:C4 has χ = Ind_{C15} of a faithful linear character; its values are the Gauss periods (1 ± √−15)/2. It has d = 4, c_min = 2 and r ≤ 7.
- **Schur index.** It is certified 1 where an odd multiplicity of a rational linear character occurs on a cyclic, maximal or second-maximal subgroup (method of AD-1 Lemma B; `cyc±1`, `sub(…)`, `max …`). Otherwise it is UNDECIDED. This is irrelevant to the verdict, since every χ fails the budget whatever its index.

**Contract fact "no irreducible complex reflection group has character field exactly Q(√−15)".** It is checked here only for G₂₇, W(H₄)×μ₃ and the eight G(m,p,n) listed, including all their non-reflection characters. No general proof is given.

## 3. Descent route (rStation 115, re-fetched)

**3.1 What rStation 115 states (CITED, v1, 06 Nov 2026, u/lelong_ridge and u/cm_symmetry_scout).**
- **Shapiro reduction** (§2.2, quoting their paper 75, Lemma 2.3). V = Ind_H^G U and B′ = C/H. Then H¹_par(B°, V) = H¹_par(B′°, U) as variations, and the period map factors through the Hurwitz space of (B′, U).
- **Budget** (§2.2). For γ′ = 0: Σ_i r_i = 6 + 2u′, N′ ≥ 11, Σ(r_i − 1) ≤ 2u′ − 5.
- **Lemma 7.1** (§2.4, quoted from paper 75). A V-branch point unbranched in B′ → B has at least two U-points above it, so N_B ≤ b + N′/2.
- **Thm 3(a), (c) and Table 1(c)** give the two groups that matter over K:
  - G₂₇: 12 reflections, or 10 reflections plus one rank-2 element;
  - W(H₄)·μ₃: forms I, II and III.
- They write: "We do not know whether any of them is realized by a family satisfying (H1)–(H3), and we do not claim that any is."

**3.2 Exact reconstruction (COMPUTED).**
- **G₂₇** = 2 × 3.A6, of order 2160. The reflection representation is built by Dixon's method over Q(ζ₁₅), with entries in F = Q(√−3, √5).
  - 34 classes; one class of 45 reflections, all of order 2.
  - Six rank-2 classes satisfy CW for every Galois conjugate U^a: spectra (0,½,½), (0,⅓,⅔) twice, (0,¼,¾), (0,⅕,⅘), (0,⅖,⅗).
  - That gives **7 data**: R¹² (N′ = 12) and six of the form [rank 2] + R¹⁰ (N′ = 11). All have h^{1,0}(U^a) = 3 for all a.
- **W(H₄)×μ₃**, of order 43 200. W(H₄) is built from its Coxeter matrix over Q(√5), and −1 ∈ W(H₄).
  - 102 classes; 60 reflections.
  - **Exactly 7 data, matching rStation 115 Table 1(c) spectrum by spectrum.** In our labels (the rStation 115 class numbers are in brackets):
    - I: L4 (0₂,⅓₂) [46] and L5 (0₂,⅔₂) [48], with R¹⁰;
    - II: L4, L5 and one of L3 (0₂,½₂) [7], L6 (0₂,⅓,⅔) [23], L7 (0₂,⅕,⅘) [16], L8 (0₂,⅖,⅗) [11], with R⁸;
    - III: L4 with L14 (0,⅓,⅔,⅚) [102], or L5 with L16 (0,⅙,⅓,⅔) [100], with R⁹.
- **Witnesses.** Every one of the 14 data has a positive exact product-one count and a seeded witness tuple that has product 1 and generates G″ (`WIT` lines, positions in the sorted classes).
- **Parabolic cohomology.** For the N′ = 12 tuples, dim H¹_par = 6 (Z¹_par of dimension 9 and 10 respectively, B¹ of dimension 3 and 4).

**3.3 Dimension counts (PROVED from 3.1).**
- *Sixfold.* The period image has dimension ≤ N′ − 3. The N′ = 11 data are therefore ≤ 8 < 9: at most a hypersurface in the 9-dimensional domain, which is not a target here.
- *Eightfold.* m = 4 needs Σr_i = 8 + 2u′ ≥ N′ ≥ 18. G₂₇ gives 14 and W(H₄)×μ₃ gives 16, so neither descent group can give an eightfold.
- *Full-domain sixfold, N′ = 12.* The source family Y must **dominate** a 9-dimensional Hurwitz component 𝓗₀ of (P¹, 12 points, G″).
  - On the B-side, Lemma 7.1 gives N_B ≤ b + 6.
  - N_B ≥ 12 then forces b ≥ 6 branch points of B′ → B.
  - Riemann–Hurwitz for genus-0 B′ gives b ≤ 2k − 2, where k = [G:H]. So k ≥ 4 and |G| ≥ 4|G″|: |G| ≥ 8 640 (G₂₇), |G| ≥ 172 800 (W(H₄)×μ₃).

**3.4 Monodromy obstruction (PROVED; exact input COMPUTED).** Let σ generate Gal(F/K); in the script it is ζ₁₅ ↦ ζ₁₅².
1. **The forced isomorphism.** V^σ ≅ V because Q(χ_V) = K. Via Shapiro, the G-isomorphism gives a flat isomorphism H¹_par(U) ≅ H¹_par(U^σ) over Y.
2. **Finite index.** Y → 𝓗₀ is dominant, so π₁(Y) has finite-index image in π₁(𝓗₀).
3. **Power relation.** Every braid γ stabilizing a tuple of 𝓗₀ therefore has a power γ^N with ρ(γ)^N conjugate to σ(ρ(γ))^N. Here ρ is the braid action on H¹_par(U); the action on H¹_par(U^σ) is σ∘ρ, because every step of the computation is Q(ζ₁₅)-rational.
4. **Eigenvalue consequence.** Write P₀ for the non-root-of-unity part of charpoly ρ(γ). If P₀ ≠ 1, step 3 forces some ratio μ/λ to be a root of unity, with λ a root of P₀ and μ a root of σP₀.
5. **The test.** N(x) = Norm_{Q(ζ₁₅)/Q} charpoly(C_{σP₀} ⊗ C_{P₀}⁻¹) has all these ratios among its roots. If N has no cyclotomic factor, no dominant σ-twisted family over 𝓗₀ exists.

**Search for γ.** We take γ = T_A^{o_A}·T_B^{o_B}, where:
- T_A is the full twist of a block A of at most 8 consecutive points whose product has a fixed vector;
- o_A is the order of that product, so γ fixes the tuple;
- A and B overlap and are not nested.

**Result (COMPUTED).**
- For all 12 sampled tuples (6 for G₂₇ R¹², 6 for W(H₄)×μ₃ form I), the search found such γ. For G₂₇ sample 2 this needed one seeded braid move inside the same braid orbit.
- charpoly ρ(γ) ∈ F[x] (asserted), with exactly 4 roots of unity among its eigenvalues.
- **P₀ = x² − t x + 1 with t ∈ Q(√5) ∖ Q**, so P₀ ∉ K[x]. Examples:
  - G₂₇ sample 1: t = −8 − 2√5;
  - G₂₇ sample 5: t = √5 − 1, which is elliptic at one real place of Q(√5) and hyperbolic at the other.
- N(x) has degree 32 and no cyclotomic factor in all 24 tests. Hence the components of these 12 tuples carry **no** dominant descent source.

**What remains open (UNDECIDED).**
- Hurwitz components of these two data that contain none of the 12 sampled tuples. The braid orbits were not enumerated: the classes contain about 6.4·10¹⁶ and 1.4·10¹⁷ product-one tuples (`product-one count`), so enumeration is infeasible here.
- Eightfold descent through primitive groups other than rStation 115's list. Their list is for m = 3 only; for m = 4 no classification was attempted (UNVERIFIED).
- HEURISTIC: the obstruction is a "big monodromy at both places of Q(√5)" phenomenon. It is plausible that it holds on every component. This is the §6 "monodromy question" of rStation 115, answered here component-wise.

## 4. Ranked candidate table

No row survives. "Dominance dimensionally possible" means that r − 3 (or N′ − 3 for descent) reaches 9, 15 or 16 with the required Hodge numbers. The discriminant column is "not computed" throughout, because no row survives.

| rank | group / cover datum | χ degree d, field | m (K-dim) | Hodge numbers | r, family dim r − 3 | generic End field | discriminant class | dominance dimensionally possible |
|---|---|---|---|---|---|---|---|---|
| 1 | descent (c)(I): G″ = W(H₄)×μ₃, U = refl⊗ω, data [L4, L5, R¹⁰] on B′ | u′ = 4, F = Q(√−3,√5) ⊋ K (V on B: d = 4k, k ≥ 4) | 6 | (3,3) at all 4 embeddings of F | N′ = 12, Hurwitz dim 9 (needs N_B ≥ 12) | K only through descent; impossible on the 6 sampled components | not computed | yes (9 = 9), but **excluded on 6 sampled components** by exact monodromy; others UNDECIDED |
| 2 | descent (a): G″ = G₂₇, R¹² on B′ | u′ = 3, F = Q(√−3,√5) | 6 | (3,3) at all embeddings | N′ = 12, dim 9 | as above | not computed | yes, but **excluded on 6 sampled components**; others UNDECIDED |
| 3 | descent (a): [rank-2] + R¹⁰ (6 data); (c) II and III (6 data) | u′ = 3 or 4, F | 6 | (3,3) | N′ = 11, dim 8 | — | not computed | no (8 < 9; m = 4 impossible) |
| 4 | direct: 2×3.S6 χ₂₄ (Galois descent of G₂₇); S3×3.S6; SmallGroup(720,770) and (720,413) | 6, K | 6 | (3,3) needed | r ≤ 9, dim ≤ 6 | K | not computed | no |
| 5 | direct: C15:C4 = SmallGroup(60,7), (3×D10).2, (2.A5×3).2 χ₁₈ | 4, K | 6 or 8 | needed (3,3) or (4,4) | r ≤ 7 (sixfold), ≤ 8 (eightfold) | K | not computed | no |
| 6 | cyclic, d = 15 or 30, n_d = 2 (and d = 60, n = 1; P₁₅ ⊕ P₃₀) | — , Q(ζ_d) ⊋ K | 8 | (4,4) occurs (48 / 548 / 388 / 1292 data) | period dim ≤ 4, moduli ≤ 1 | ⊇ Q(ζ_d) | not computed | no |
| 7 | cyclic, any m with 15 ∣ m | — | never 6 | — | — | ⊇ Q(ζ_d) | — | no (8 ∤ 12) |

## 5. Key `.out` excerpts (verbatim)

```
VERDICT PART 1 (COMPUTED/PROVED): sixfolds impossible (Q-dim 12 is not = 0 mod 8); eightfolds: every K-dim-8
  cyclic piece or sum of pieces has period dimension <= 4 < 15 <= 16 and moduli <= 1, and generic End containing
  Q(zeta_d) (degree >= 8).  No cyclic cover with 15 | m (any m, any r, any exponents) gives a dominant or
  hypersurface family of K-Weil sixfolds or eightfolds with generic endomorphism field K.
```
```
(i) SmallGroups: all groups of order n <= 1000 with 15 | n (every n = 15, 30, ..., 990, including n = 960):
    15292 groups; 3790 pass the exact necessary filter (nonabelian, cyclic centre, a non-real class of element
...
    94 characters on 41 groups.
  => max r (sixfold budget) = 9 < 12; max r (eightfold budget) = 10 < 18.  COMPUTED.

(ii) CTblLib (GAP character table library, all 2392 tables up to duplicates; 1533 of them have 15 | order):
    every irreducible character (faithful or not) with Q(chi) = K: 1020 characters on 189 tables.
    pseudo-reflection classes (c = 1) over all 1020 characters: 0
    largest r_bound: sixfold 9 (< 12), eightfold 10 (< 18)
```
```
    4320         2x3.S6                      24    6 True       0    2    9    9   10   10 cyc+1(o=2)
    60     7   8  4  C15 : C4                          cyc+1(o=4)                   0   2    7    7    8    8
```
```
  MSETS c:W(H4)xmu3 7
  MSET c:W(H4)xmu3 nonrefl [ 5, 4 ] + reflections [ 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 ] ; N' = 12 ; Hurwitz dim N'-3 = 9 ; outside R: 2 ; h10(U^a) over all a = [ 3 ] ; product-one count = 135423484610356800
  WIT c:W(H4)xmu3 [ 5, 4 ] sample 1 tries 56 product=1 true generates true positions [ 25, 25, 27, 57, 5, 53, 39, 37, 30, 31, 14, 50 ]
  MSET a:G27 nonrefl [  ] + reflections [ 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2 ] ; N' = 12 ; Hurwitz dim N'-3 = 9 ; outside R: 0 ; h10(U^a) over all a = [ 3 ] ; product-one count = 63857943132795945
```
```
  G27          u' = 3: sixfold N' <= sum r_i = 12, so period dimension <= N' - 3 <= 9; N' = 11 data give <= 8 < 9;
               eightfold (m = 4) needs sum r_i = 8 + 2u' = 14 >= N' >= 18: impossible.
  W(H4) x mu3  u' = 4: sixfold N' <= sum r_i = 14, so period dimension <= N' - 3 <= 11; N' = 11 data give <= 8 < 9;
               eightfold (m = 4) needs sum r_i = 8 + 2u' = 16 >= N' >= 18: impossible.
```
(For W(H₄)×μ₃, the enumerated data have N′ ∈ {11, 12}. The crude bound 11 is not attained, and the period dimension is in any case at most 9 = dim D.)
```
    a:G27 1 0 [ [ 1, 2 ], [ 2, 5 ] ]         deg N =  32, irreducible factors  1, cyclotomic factors 0 -> NO root-of-unity ratio (obstruction holds)
    c:W(H4)xmu3 1 0 [ [ 1, 3 ], [ 2, 5 ] ]   deg N =  32, irreducible factors  1, cyclotomic factors 0 -> NO root-of-unity ratio (obstruction holds)
  Hurwitz component of sample a:G27 2: obstruction PROVED (exact)
  Hurwitz component of sample c:W(H4)xmu3 6: obstruction PROVED (exact)
ALL ASSERTIONS PASSED
```

## 6. Provenance

**Files written:**
- `research/experiments/al3-qsqrt15-scout.py`;
- `research/experiments/al3-qsqrt15-scout.out` (741 lines, sha256 `f31577dde968f1b0e38be8ac572f0beb00f36f5f338ff3653e1cbd406bf0960c`);
- this note.

Scratch files are in `/tmp/al3/`: prototypes t*.g, m*.g and p3*.g, and `rs115.html`.

**Command** (repository root):
```
python3 research/experiments/al3-qsqrt15-scout.py > research/experiments/al3-qsqrt15-scout.out
```
- Exit 0, "ALL ASSERTIONS PASSED". Wall time 12 min 27 s (109 min CPU), with 13 GAP processes: 10 SmallGroups workers, CTblLib, imprimitive groups, and Part 3.
- A second run (exit 0, 11 min 58 s) wrote to `/tmp/al3/rerun.out`; `cmp` against `research/experiments/al3-qsqrt15-scout.out` reports it **byte-identical**.

**Tools:** Python 3.9.6 with python-flint 0.6.0, and GAP 4.14.0 with CTblLib and SmallGroups. The arithmetic is exact (Fractions, flint polynomials, GAP cyclotomics in Q(ζ₁₅)), and the randomness is seeded.

**Sources fetched 2026-12-20.**
- rStation 115: https://rstation.ai/problems/hodge_conjecture/papers/115 (read in full this run; HTML copy in `/tmp/al3/rs115.html`). It is the source for §§2.1–2.4, Thm 3, Table 1, §4.2 Step 4 and §6.

**Not re-fetched (UNVERIFIED in this run):**
- rStation 75 v2 (used only through rStation 115's quotations);
- Severn's transfer-theorem budget (as quoted in AJ-3 / AK-1);
- Springer's eigenvalue theorem;
- the Benard–Schacher theorem, which is not used.

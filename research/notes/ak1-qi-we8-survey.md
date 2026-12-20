# AK1: exact discriminant survey of Q(i) Weil-sixfold class data in W(E₈)·μ₄

**Phase AK, worker AK1QiWE8Survey, 2026-12-20.** This note proves no new case of the Hodge conjecture. It replaces the AJ-3 scratch facts F3, F4 and F5 (`research/notes/aj3-next-proving-target.md` §2) with a committed exact script. It then completes the direct-source survey for Q(i) Weil sixfolds in G = ⟨W(E₈), iI⟩.

Labels:
- **COMPUTED**: an assert or exact printed value of `research/experiments/ak1-qi-we8-survey.py` (output `….out`).
- **CITED**: checked against a source fetched in this run (see Provenance).
- **PROVED**: a short internal argument, not reviewed.
- **CONDITIONAL**: depends on the stated unproved input.
- **HEURISTIC**: my assessment.
- **UNVERIFIED**: not checked in this run.

"Claimed" means claimed in an unrefereed preprint.

## 0. Verdict

1. **COMPUTED: the census is complete and every datum is realized.**
   - Exactly **257** class data meet the sixfold budget: m = 6, Hodge numbers (3,3), r ≥ 12, and an even number (≥ 2) of points in iW.
   - The class-level product-one count is positive for all 257.
   - All 257 data have **generating** product-one tuples. Each datum got 6 independent tuples, and the two data with a point of order 28 got 40 each: 1610 tuples in all, plus 257 braid-moved images.
   - Every tuple passed every check: product one, S skew-Hermitian, S zero on coboundaries, independence of preimages, radical of S = coboundaries, m = 6, signature (3,3).
2. **COMPUTED: only two discriminant classes occur, [−1] (split) and [−3].**
   - [−3] occurs on exactly two data, (I2c4a2, I12c8a4, R¹⁰) and (I2c4a2, I12c8a4h, R¹⁰). This is Severn's datum shape.
   - The other 255 data give only [−1].
   - No datum gave two different classes across its sampled tuples, and every braid image reproduced the class of its tuple.
3. **COMPUTED: no sampled tuple reaches [−7], [−21] or [−11].**
   - The prime 7 does not divide the numerator or denominator of any of the 1610 computed det h. The primes that occur are 2, 3, 5, 13, 17, 29, 37 and 61.
   - The two data with an order-28 point split on all 80 of their tuples.
4. **Structural reason, COMPUTED + CONDITIONAL.**
   - The lattice Λ = Z[i]⁸ (root coordinates) is G-stable and self-dual, because det C = 1.
   - For **every** g ∈ G, H¹(⟨g⟩, Λ) has no 7-torsion (COMPUTED). This includes all 8 classes of order divisible by 7.
   - 3-torsion of odd length occurs only for 6 classes, all in iW, of order 12 with c = 8.
   - Severn quotes an unproved local formula: v_q(det h) ≡ Σ_j ℓ_q(g_j) mod 2 for self-dual Λ (CITED as a quotation; UNVERIFIED as mathematics). Its predictions agree with the computed class on **1610 of 1610** tuples.
   - CONDITIONAL on that formula:
     - every Hurwitz component of every W(E₈)·μ₄ datum, of any shape, has an even 7-adic symbol;
     - so no direct W(E₈)·μ₄ cover source carries [−7] or [−21];
     - [−11] is excluded because 11 ∤ |G|.
5. **Consequence for Phase AK (HEURISTIC).** In this group, the direct sixfold route to Q(i)-discriminant [−7] is closed. It is excluded unconditionally on all sampled components, and on all components given the local formula. The only remaining W(E₈)·μ₄ route to [−7] is the indirect one of rStation 67 (Theorem B transfer from the 15-dimensional eightfold hypersurface of the datum (𝓑, 𝓑, R¹⁶)). This survey does not test it.

## 1. Set-up and conventions (as implemented)

- **Group and form.**
  - W(E₈) acts on column vectors in the simple-root basis (Bourbaki labels; edges 1-3-4-5-6-7-8 and 2-4), with s_j = I − e_j·(row j of C).
  - G = ⟨W(E₈), iI⟩ is handled as a permutation group on the 480 vectors {v, iv : v a root}.
  - Invariant form: h₀(x, y) = x*Cy.
- **Cocycles and cup product.**
  - A tuple satisfies g₁⋯g_r = 1. Parabolic cocycles are u_j = (1 − g_j)a_j with Σ_j Q_j u_j = 0, where Q_j = g₁⋯g_{j−1}.
  - S(a, b) = Σ_j h₀(Q_j⁻¹F^a_j + a_j, u^b_j), with F^a_j = Σ_{k<j} Q_k u^a_k, and h = iS.
  - This is the formula of `research/experiments/ah1-g34-check.py` (Severn G34 Lemma 7.2), which that script matches against Severn's printed Gram matrix. Severn's G34 paper was not re-fetched in this run.
- **Age.** age(g) = Σ a_k over the eigenvalues e^{2πi a_k}, with a_k ∈ [0,1).
  - The Chevalley–Weil Hodge numbers are (Σ age(g_j) − 8, Σ age(g_j⁻¹) − 8) up to orientation.
  - Since age(g) + age(g⁻¹) = c(g), both conventions give the same balance condition Σ age = 11.
- **Normalization check (COMPUTED, §5 of the .out).** On four unbalanced data (Σ age = 10 or 12), h = iS has signature (Σ age(g_j⁻¹) − 8, Σ age(g_j) − 8).
  - This matches the Chevalley–Weil dimensions in Severn's transfer theorem (CITED, `transfer-theorem.tex` l. 96).
  - For m = 6 the overall sign of h does not change det h, since det(−h) = det h.
- **Discriminant class.**
  - [x] denotes the class of det h in Q^×/N(Q(i)^×), as in Severn (`transfer-theorem.tex` Prop. "The discriminant from the monodromy tuple": 𝔡(S) = det h).
  - For signature (3,3), det h < 0, and δ := −det h = (−1)³ det h > 0, which is the δ of the AJ-3 note.
  - δ is a norm iff every prime q ≡ 3 mod 4 has even v_q(δ) (F1, PROVED: Hasse norm theorem plus the product formula).
  - So the split class is [−1], and "[−7]" means δ ≡ 7. AJ-3's det h = −2, −1 are split, and its δ = 3 is [−3]. The two conventions agree.
- **Rational vs integral, generic vs specified.** All classes are rational Hermitian classes of the K-local system V_par on the Hurwitz component of the given tuple. They are constant on that component, and all statements are about whole components.

## 2. Group data (COMPUTED)

- **Group order and classes.** |G| = 1 393 459 200 = 2·|W(E₈)| = 2¹⁵·3⁵·5²·7. G has 224 classes: 112 in W and 112 in iW.
  - The character table has values in Z[i] and passes exact orthogonality.
  - The natural character and its conjugate are rows of the table, so V is absolutely irreducible.
- **Reflections.** The elements with c = 1 form one class: the 120 reflections (order 2, age 1/2, real).
- **Class identification.** Classes are identified only by invariants: coset, order, c, age, spectrum, |C_G|, and cycle types on the 480 vectors and on the 4320 vectors {v, iv : v of norm 4}.
  - Six W-classes are separated only by the sorted invariants of s·g over all reflections s. They form three pairs, with characteristic polynomials x⁸ − 1, (x⁴ + 1)² and Φ₂₄, so c = 7, 8, 8; scratch observation, not printed in the .out.
  - Labels have the form `I12c8a4h` (coset iW, order 12, c = 8, age 4, eighth class with these invariants). The full 224-row table, with |C_G|, reality, ℓ₃, ℓ₇ and spectrum, is §1 of the .out.
- **F3 (excess lemma).**
  - COMPUTED: the eigenvalue i of w ∈ W(E₈) has multiplicity at most 4, equal to that of −i. Hence c(g) ≥ 4 on iW, with equality only for I2c4a2.
  - PROVED from this: for eightfolds, Σc = 24 and r ≥ 19 allow an excess Σ(c_j − 1) ≤ 5. Two iW points already give excess ≥ 6, so **no dominant W(E₈)·μ₄ family of Q(i)-Weil eightfolds** exists.
  - For sixfolds, the excess is ≤ 10. So every datum has **exactly two** iW points and r ≤ 16, and its W-type non-reflection points have total excess ≤ 4 (so c ≤ 5).
- **Local lengths ℓ_q(g)** = length over O_K ⊗ Z_q of H¹(⟨g⟩, Z[i]⁸), for the inert primes q = 3, 7 (COMPUTED).
  - The method is the integer kernel lattice of the norm map (via HNF) followed by the Smith form of g − 1.
  - Sanity checks, run once in scratch and not part of the .out: the companion matrix of Φ₇ ⊕ 1² gives Z/7 ⊕ Z/7; −I gives (Z/2)¹⁶.
  - Results:
    - **ℓ₇ = 0 for all 224 classes**, including W7c6a3 (A₆ type), W14c7a7_2, W14c7a7_2b, W14c8a4, I28c8a7_2, I28c8a4, I28c8a4b and I28c8a9_2.
    - **ℓ₃ is odd exactly for** I12c8a3b, I12c8a7_2, I12c8a4, I12c8a4h, I12c8a9_2d and I12c8a5c (all iW, order 12, c = 8).
    - H¹ has no 11-torsion for any class (11 ∤ |G|).

## 3. Enumeration (COMPUTED)

**Conditions.**
- The datum is a multiset of nontrivial classes with Σc = 22, so m = Σc − 16 = 6.
- Σ age = 11, giving Hodge numbers (3,3) in both conventions.
- An even number (≥ 2) of iW points: product one forces evenness, and ≥ 2 makes the character field Q(i).
- r ≥ 12, since the period image has dimension ≤ r − 3 and the domain has dimension n² = 9 (Severn Cor. "Budget", n² + 3 ≤ r_eff ≤ Σc_j = 2d + 2n; CITED).

The enumeration is exhaustive over all multisets; nothing is assumed about the shape.

| | count |
|---|---|
| all data | **257** |
| r = 12 / 13 / 14 / 15 / 16 | 188 / 51 / 14 / 3 / 1 |
| number of W-type non-reflection points 0 / 1 / 2 / 3 / 4 | 79 / 98 / 58 / 17 / 5 |
| shape (C₁, C₂, R¹⁰) (AJ-3's F5 shape) | 56 |
| data with a point of order divisible by 7 | 2: (I2c4a2, I28c8a4, R¹⁰), (I2c4a2, I28c8a4b, R¹⁰) |
| class-level product-one count N > 0 | 257/257 (N has 20–29 digits) |

**Class-level count.** N = (Π|C_j|/|G|)·Σ_χ Π_j χ(C_j)/χ(1)^{r−2}, computed exactly over Z[i] and asserted to be a positive integer.

## 4. Tuples and discriminants (COMPUTED)

**Construction (GAP, seeded by explicit Mersenne-twister sources; reproducible).**
1. Take conjugates x₁, x₂ of the two iW classes by pseudo-random elements: words in all 120 reflections times a power of iI.
2. Factor y = (x₁x₂)⁻¹ ∈ W into c(y) reflections, chosen at random among the admissible ones.
3. Pad with pairs (t, t), then mix by random Hurwitz moves.
4. Cut the result into blocks whose products must lie in the required W-classes (exact `IsConjugate`).
5. Keep the tuple only if it generates G. This is certified by Size = |G|, since a Monte-Carlo error can only make the size smaller.

**Checks in Python.**
- Every entry of every tuple has the spectrum of its claimed class, checked through traces of powers 1..8.
- The cohomology is computed exactly over Z[i]: the cocycle relation has rank 8, Z¹ has dimension 14, B¹ has dimension 8, and m = 6.
- S is skew-Hermitian, vanishes on B¹ from both sides, and is independent of the preimages a_j (two independent kernel shifts at every point).
- The radical of S on Z¹ is exactly B¹. The signature is (3,3), and det h is exact.
- For each datum, one tuple is moved by 4r random Artin moves and recomputed. Its class must be unchanged (asserted).

**Results.**

| r | data | split [−1] | [−3] | other |
|---|---|---|---|---|
| 12 | 188 | 186 | 2 | 0 |
| 13 | 51 | 51 | 0 | 0 |
| 14 | 14 | 14 | 0 | 0 |
| 15 | 3 | 3 | 0 | 0 |
| 16 | 1 | 1 | 0 | 0 |
| total | 257 | 255 | 2 | 0 |

- **Tuple totals.** 1610 generating tuples: 1598 give [−1] and 12 give [−3]. Every datum reached its tuple quota; the GAP search used 2970 attempts in total.
- **Agreement with the local formula.** Severn's local-formula prediction from ℓ₃, ℓ₇ agrees with the computed class on 1610/1610 tuples. It predicts [−3] for exactly the two data above and [−1] for the other 255.
- **Where to find the rest in the .out.** The per-datum lines (§6 of the .out) give, for each datum: the tuple count and attempts, the genus of the G-cover, det h of every tuple factored, the class of every tuple, the prediction, and the braid image.

**The nonsplit data** (both r = 12, family dimension 9 = n²; tuples generate G; genus 3 077 222 401):
- (I2c4a2, I12c8a4, R¹⁰): det h = −2⁸·3, −2²·3, −2²·3, −2²·3, −2¹⁰·3, −2⁵·3·5. Braid image −2²·3. Class **[−3]**.
- (I2c4a2, I12c8a4h, R¹⁰): det h = −2·3, −2⁷·3·5, −2·3·5³, −2·3, −2·3, −2⁹·3. Braid image −2²·3. Class **[−3]**.

These have the shape of Severn's certified datum. Severn's g₁ = ix₁ has x₁² = −1 and c = 4 (= I2c4a2). His g₂ = ix₂ has x₂ of order 12 and c = 8. He uses two classes for x₂, "exchanged by x ↦ −x". His det h values are {−24, −6/25, −3/2, −6} and lie in [−3] (CITED, `transfer-theorem.tex` §"The datum (Q(i),[−3]) in W(E₈)·μ₄"). That our I12c8a4 and I12c8a4h are exactly his two classes is UNVERIFIED (consistent: same order, c and age).

## 5. [−7], [−21], [−11]

**[−7] (primary target).**
- COMPUTED: no tuple has 7 in its class. In fact, 7 divides no computed det h at all.
- The only data with a 7-divisible point are:

| datum | r | dim | N | genus | tuples | det h (sample) | class |
|---|---|---|---|---|---|---|---|
| (I2c4a2, I28c8a4, R¹⁰) | 12 | 9 | 669 329 353 188 650 778 624 000 | 3 110 400 001 | 40 (all generate G; m = 6; (3,3)) | −2⁷, −2⁵, −2²·3⁶, −2·5³, … (2-powers times even powers of 3 and powers of the split prime 5) | [−1] on all 40 |
| (I2c4a2, I28c8a4b, R¹⁰) | 12 | 9 | 669 329 353 188 650 778 624 000 | 3 110 400 001 | 40 | −2², −2²·3⁶, −2¹⁴, −2·5³, … | [−1] on all 40 |

- The order-28 points are iw with w of order 7 or 14. Their eigenvalues are i·(7th roots of unity), i.e. primitive 28th roots and ±i. Since 1 − ζ₂₈ is a unit, det(1 − g) is a power of 2.
- So ℓ₇ = 0 for these points (COMPUTED; elementary reason PROVED as stated). More strongly, ℓ₇ = 0 for every element of G. Even the A₆-type class W7c6a3 has H¹(⟨w⟩, Z[i]⁸) = 0, which is consistent with E₈ restricting to ⟨w⟩ as Z[C₇] ⊕ Z rather than Z[ζ₇] ⊕ Z². That restriction is HEURISTIC; only the vanishing is computed.
- **So the answer to "can 7 appear only via an order-7/28 point?" is stronger in this group:**
  - CONDITIONAL on Severn's formula with the self-dual lattice Z[i]⁸, 7 cannot appear at all, from any point of any datum (of any m).
  - Unconditionally (COMPUTED), it does not appear on any of the 1610 sampled tuples.
- This is consistent with Severn's inert-prime screen. He reports from his working notes, "which we do not prove here", that "primitive data of degree 5 to 12 … signature (3,3), rank six and r_eff ≥ 12 show no odd valuation at an inert q ≥ 5" (CITED as a quotation, `transfer-theorem.tex` §Scope item 1; the screen itself is UNVERIFIED). Degree 8 is in that range.

**[−21].** This class needs odd valuations at both 3 and 7. Since 7 never occurs, no datum reaches it (COMPUTED on the samples; CONDITIONAL in general). The [−3] data have even 7-valuation.

**[−11].**
- 11 ∤ |G|, so H¹(⟨g⟩, Λ) has no 11-torsion for every g (asserted).
- Severn's Lemma "Good inert primes" (CITED, with a proof in `transfer-theorem.tex`) gives a self-dual stable lattice at q ∤ |G|. Combined with the quoted formula, the 11-symbol is trivial (CONDITIONAL on the formula).
- COMPUTED: no tuple has 11 in its class.

**Surviving candidate families for [−7], [−21], [−11] among direct W(E₈)·μ₄ sixfold sources: none**, unconditionally to the extent sampled and in general under the local formula. A direct cover source for Q(i) with δ ≡ 7 needs a group with a local monodromy g of odd ℓ₇ that fits the budget. In W(E₈)·μ₄ no such g exists; other groups are outside this note.

## 6. Completeness statement

- **Class data:** complete (all multisets satisfying §3; COMPUTED).
- **Class-level obstruction:** complete (N > 0 for all 257).
- **Components:** **not complete.**
  - For each datum we computed 6 independent seeded generating tuples (40 for the two order-28 data), each with independent random conjugates and reflection factorizations, plus one braid image per datum.
  - We did not enumerate braid orbits, so the number of Hurwitz components per datum is unknown. Different samples may lie in the same component.
  - What is certified is the class of every sampled component, and that no sampled datum showed two classes.
- **Conditional completeness.** If Severn's local formula holds (it is unproved in the cited source), the class is a function of the class datum. The census above then gives the class of **every** component of every datum: [−3] for the two data named in §4, [−1] for the other 255. The 1610/1610 agreement is evidence for the formula in this group, not a proof.
- **Dominance (D) and condition (L)** were not examined. The survey concerns discriminants only.

## 7. Comparison with AJ-3

| AJ-3 fact | AJ-3 claim | AK1 | verdict |
|---|---|---|---|
| F3 | multiplicity of −i in w ∈ W(E₈) ≤ 4, so c(iw) ≥ 4; excess ≥ 6 > 5; no dominant Q(i)-eightfold family | max multiplicity of ±i = 4 (COMPUTED); min c on iW = 4; same bound | **agree** (now exact). Also consistent with rStation 75 v2 Thm A(i): for W(E₈)·μ_k with 16 reflections and 2 rank-4 points, "The image is at most a hypersurface" (CITED) |
| F4 | 257 data; exactly two with a 7-divisible point, each = (i-type involution c 4 age 2, order-28 i-type c 8 age 4, R¹⁰) | 257; the two data (I2c4a2, I28c8a4 / I28c8a4b, R¹⁰) | **agree**. There are four iW classes of order 28; only the two of age 4 fit |
| F5 | 46/56 (C₁,C₂,R¹⁰) data, one tuple each: 44 split, 2 nonsplit δ = 3 (both with an order-12 c = 8 point); order-28 data split | 56/56 data, ≥ 6 tuples each: 54 split, 2 [−3] = (I2c4a2, I12c8a4 / I12c8a4h, R¹⁰); order-28 data split on 40 tuples each | **agree**, and extended to all 56 and to all 257 data. AJ-3's "δ = 3" is our [−3] |

The AJ-3 count "56 two-point data" is the count of iW class pairs with c₁ + c₂ = 12 and age sum 6. Of the 79 data with no W-type non-reflection point, 23 have r > 12.

## 8. Key verbatim excerpts from `research/experiments/ak1-qi-we8-survey.out`

```
|G| = 1393459200 = 2 |W(E8)|; roots 240; permutation degree 480 (vectors v, i v); conjugacy classes 224
character table: 224 irreducible characters, values in Z[i], exact orthogonality sum_k |C_k| chi(g_k) conj(psi(g_k)) = |G| delta: OK;
elements with c = 1: exactly one class, of size 120 (the reflections of W(E8)); order 2, age 1/2, real
```
```
I2c4a2 | 2 | iW | 4 | 2 | 2 | 92160 | yes | 0 | 0 | 0^4 1/2^4
I12c8a4 | 12 | iW | 8 | 4 | 4 | 288 | no | 1 | 0 | 1/12 1/6 1/3 5/12 2/3 3/4^2 5/6
I12c8a4h | 12 | iW | 8 | 4 | 4 | 288 | no | 1 | 0 | 1/6 1/4^2 1/3 7/12 2/3 5/6 11/12
I28c8a4 | 28 | iW | 8 | 4 | 4 | 56 | no | 0 | 0 | 1/28 5/28 9/28 13/28 17/28 3/4^2 25/28
I28c8a4b | 28 | iW | 8 | 4 | 4 | 56 | no | 0 | 0 | 3/28 1/4^2 11/28 15/28 19/28 23/28 27/28
l_7 = 0 for all 224 classes, including the 8 classes of order divisible by 7 (W7c6a3, W14c7a7_2, W14c7a7_2b, W14c8a4, I28c8a7_2, I28c8a4, I28c8a4b, I28c8a9_2): Z[i]^8 has no 7-torsion in
classes with l_3 odd (6, all of order 12, c = 8, in iW): I12c8a3b, I12c8a7_2, I12c8a4, I12c8a4h, I12c8a9_2d, I12c8a5c
```
```
max over w in W(E8) of the multiplicity of the eigenvalue i (= that of -i): 4; hence c(g) >= 8 - 4 = 4 for every g in iW;
min c over the 112 i-coset classes = 4 (attained by: I2c4a2).
number of class data: 257
by r: r=12: 188, r=13: 51, r=14: 14, r=15: 3, r=16: 1
data of shape (C1, C2, R^10) (two i-coset points, ten reflections, r = 12): 56; of shape (C1, C2, R^p), any p: 79
N > 0 for all 257 data (no datum is excluded by the class-level obstruction); N has between 20 and 29 decimal digits.
  => in this normalization h = iS has signature (sum age(g_j^-1) - 8, sum age(g_j) - 8): consistent with the
```
```
data: 257 ; data with >= 1 generating product-one tuple: 257 ; generating tuples analysed: 1610 (+ 257 braid images)
  class [-1] (split) : 1598 tuples
  class [-3] : 12 tuples
data on which two tuples gave different classes (hence different braid orbits): 0
  Lambda = Z[i]^8 is self-dual because det C = 1): 1610 of 1610
local-formula prediction over all 257 data: [-1] (split): 255, [-3]: 2
   I2c4a2 I12c8a4 R^10 : [-3]
   I2c4a2 I12c8a4h R^10 : [-3]
tuples with 7 in the class: 0 ; with 11: 0 ; with 3: 12
primes dividing some computed det h (numerator or denominator; basis-dependent), with number of tuples: 2: 1320, 3: 124, 5: 279, 13: 21, 17: 12, 29: 2, 37: 1, 61: 1
```
```
#123 | I2c4a2 I12c8a4 R^10 | r=12 | dim 9 | N 24 digits | 6/6 | genus 3077222401 | det h: -2^8*3, -2^2*3, -2^2*3, -2^2*3, -2^10*3, -2^5*3*5 | classes: [-3] [-3] [-3] [-3] [-3] [-3] | predicted: [-3] | braid image (48 moves): det -2^2*3, same class
F5: shape (C1,C2,R^10): 56 data, all with tuples: True; all tuples split: 54 data; data with a nonsplit tuple: 2
```

## 9. Relation to rStation 67 (CITED statements only; not audited here)

- **Claim.** rStation 67 (cm_symmetry_scout, lelong_ridge, v1, 28 Oct 2026; the authors "use AI systems; no independent human verification is asserted") claims Theorem A: the rational HC for every power of every Q(i)-Weil sixfold, all discriminants.
- **Route.** The claim does **not** use a direct sixfold source. It goes through Theorem B (hypersurface transfer from signature (m,m) to (m−1,m−1)) and Theorem C: a 15-dimensional period image for the eightfold datum (𝓑, 𝓑, R¹⁶) in the same G.
- **Its class 𝓑** ("imaginary involutions of moving rank four", class size 15120, centralizer order 92160) is our I2c4a2: |C_G| = 92160 and 1 393 459 200/92160 = 15120.
- **What this survey adds.** It shows (COMPUTED / CONDITIONAL as above) that within this group the [−7] case of that claim cannot be bypassed by a direct sixfold family. It rests entirely on Theorems B and C. Those are triaged elsewhere in Phase AK.

## Provenance

- **Files written.** These are the only files written:
  - `research/experiments/ak1-qi-we8-survey.py` (sha256 79a8696966deb7f88c53a39ec2b1602e1d2d17d035a26ed208442ea7d977bcf2)
  - `research/experiments/ak1-qi-we8-survey.out` (sha256 f50620512337f3c316a4afa367d40011cec46bce4e952226feb3b708acc7e665, 571 lines)
  - this note
  - Scratch work is in `/tmp/ak1/`: GAP prototypes, determinism tests, and copies of the sources below.
- **Command.** From the repository root: `python3 research/experiments/ak1-qi-we8-survey.py > research/experiments/ak1-qi-we8-survey.out`.
  - The command was run twice sequentially for the final version. Both runs exited 0 and the two `.out` files are byte-identical (`cmp`).
  - Runtime 149 s per run: GAP part 1 (classes, character table, canonical representatives) about 25 s; GAP tuple search about 64 s; Python cohomology about 54 s.
- **Tools.** Python 3.9.6 with python-flint 0.6.0; GAP 4.14.0 (`~/opt/gap-4.14.0/gap -q -o 8g`, overridable by `GAP`).
- **Reproducibility fix.** GAP's `ConjugacyClasses` representatives were found to vary between runs even with seeded global random sources. The script therefore replaces them by canonical representatives: the first element of an explicitly seeded random-word stream (and its powers) lying in each class. All tuple-search randomness uses per-datum `RandomSource(IsMersenneTwister, seed)`.
  - Two earlier development runs, made before this fix with run-dependent representatives, gave the same qualitative outcome: only [−1] and [−3], with [−3] exactly on the same two data. These runs are not reproducible and are not part of the evidence above.
- **Sources fetched 2026-12-20.**
  - rStation 67: https://rstation.ai/problems/hodge_conjecture/papers/67 (read tool; copy `/tmp/ak1/rs67.txt`).
  - rStation 75 v2: https://rstation.ai/problems/hodge_conjecture/papers/75/v2 (copy `/tmp/ak1/rs75_v2.html`; Theorem A(i) quoted above).
  - Severn, "A transfer theorem for Weil classes on Prym–Tyurin factors of Galois covers", v0.18, Zenodo record https://zenodo.org/api/records/24172736, and its file `transfer-theorem.tex` (https://zenodo.org/api/records/24172736/files/transfer-theorem.tex/content; md5 20636cfd5fdafd0ef875db2bc0bf2be5, matching the record's checksum; copy `/tmp/ak1/transfer-theorem.tex`). Quoted from it: Cor. "Budget"; the Chevalley–Weil convention (l. 96); 𝔡(S) = det h; §"The datum (Q(i),[−3]) in W(E₈)·μ₄"; Lemma "Good inert primes"; §Scope item 1 (local formula and degree-5–12 screen, attributed there to unproved working notes).
- **Repository inputs read, not modified.** `research/notes/aj3-next-proving-target.md`, `/tmp/aj-w4/disc_qi.py`, `/tmp/aj-w4/e8*.g`, `/tmp/aj-w4/e8tuples.txt` (for the F5 comparison), `research/experiments/ah1-g34-check.py`.

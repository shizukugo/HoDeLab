# AL-2 · Exact scout for K = Q(√−5): cyclic covers, a character screen, and rStation 115 descent case (b)

*Phase AL, worker AL2Qsqrt5Scout, 2026-12-20. This note proves no case of the Hodge conjecture. Nothing here has had a blind review.*

**Labels.**
- PROVED: a short internal argument, unreviewed.
- COMPUTED: an exact output line of `research/experiments/al2-qsqrt5-scout.py`.
- CITED: a source fetched in this run (Provenance).
- HEURISTIC: an assessment.
- UNVERIFIED: a statement not checked in this run.

## 1. Verdict

**No candidate survives.** Neither a K-Weil sixfold source (K-dim 6, Hodge (3,3), family dim ≥ 9) nor a split-route eightfold source (K-dim 8, (4,4), family dim ≥ 15) over K = Q(√−5) was found in any of the three searched classes. Each class fails for an exact reason.

1. **Cyclic covers of P¹, any degree m** (PROVED; COMPUTED for m = 20, 40, 60).
   - K acts on the Q(ζ_d)-piece of H¹ only when 20 | d, and then 8 | φ(d). So every K-carrying part has Q-dimension ≡ 0 mod 8.
   - A K-Weil sixfold has Q-dimension 12, so it is never a sum of isotypic pieces.
   - Eightfold-sized pieces with K-Hodge numbers (4,4) do exist: (d, N_d) = (20, 4), (40, 3), (60, 3). But they carry Q(ζ_d), of degree 8 or 16, so the generic endomorphism field is not K. Their period image has dimension ≤ N_d − 3 ≤ 1, far below 16.
2. **Character screen** (COMPUTED on the search space of §3).
   - 146 faithful irreducible characters with Q(χ) = Q(√−5) exactly were found, counting χ and χ̄ once: 22 from SmallGroups, 4 named, 120 from CTblLib.
   - **None has a pseudo-reflection** (c = 1). PROVED: any pseudo-reflection of such a χ would have eigenvalue −1.
   - Sixfold budget Σc = 2d+6, Σage = d+3: the largest r over all of them is **11 < 12**.
   - Eightfold budget Σc = 2d+8, Σage = d+4: the largest r is **12 < 18**.
   - Both maxima are attained by the Galois-twisted extension (W(H₄)·μ₄):⟨α⟩ with d = 8, the "Galois descent" group.
   - No product-one count was needed: the budget fails first.
3. **rStation 115, Theorem 3 (b), W(H₄)·μ₄ descent** (COMPUTED + PROVED).
   - Table 1 (b) is reproduced exactly: 6 class multisets.
   - Each has product-one generating witnesses, dim H¹_par(U) = 6, and Hodge numbers (3,3) at all four embeddings of F = Q(√5, i). The cup-product Hermitian form has signature (3,3) at both real places of Q(√5).
   - A source filling the 9-dimensional K-Weil domain must use form (I), with N′ = 12. Its image must then be dense in a 9-dimensional Hurwitz component of (B′, U).
   - **On the Hurwitz component of each of the 4 form-(I) tuples tested, an exact monodromy certificate rules this out**: an element γ of π₁ whose powers are never conjugate to their σ′-conjugates (σ′ fixes K, moves F).
   - The same certificate holds on the components of the 5 form-(II)/(III) witnesses (N′ = 11).
   - **Open:** whether these tuples meet every Hurwitz component. The number of components was not computed.
4. **Survivors:** none. So no Hermitian form on a K-Weil piece, and no discriminant class, was computed: there was nothing to compute it on.

**Status of the targets (HEURISTIC).** Neither direct cover sources nor the rStation 115 (b) descent gives anything over Q(√−5) on the computed range. The full-domain sixfold and eightfold targets stay open and unclaimed.

## 2. Ranked candidate table

"Dominance possible" means the dimension count alone permits a full-domain family. A "no" is a proof that it does not. "Disc." is the K-discriminant class.

| rank | group / cover datum | χ: degree d, field | K-dim m | Hodge | r, family dim r − 3 | generic End field | disc. | dominance possible |
|---|---|---|---|---|---|---|---|---|
| 1 | rStation 115 (b)(I): G″ = W(H₄)·μ₄ on B′ = P¹, 2 × iW(0₂,½₂) + 10 reflections, through a non-Galois B′ → B | U: d = 4, F = Q(√5, i) ⊋ K; V = Ind U would have field K | 6 | (3,3) at each embedding of F | N′ = 12; Hurwitz dim of (B′,U) = 9 | must be K; needs a flat isomorphism H¹(B′,U) ≅ H¹(B′,U^σ′) | not computed: no realization | **yes by dimension (9 = 9); excluded on the 4 tested components by the monodromy certificate** |
| 2 | (b)(II) ×4 and (b)(III) | as above | 6 | (3,3) | N′ = 11; dim 8 | as above | not computed | no (8 < 9). The certificate also kills rStation 115's (H3) ≥ 8 on the tested components |
| 3 | (W(H₄)·μ₄):⟨α⟩, V = Ind U (Galois descent) | 8, K | — | — | sixfold max r = 11 (dim 8); eightfold max r = 12 (dim 9) | K | not computed | no |
| 4 | 2.M12M8 (CTblLib), SmallGroup(480,944), SmallGroup(480,945) | 6, K | — | — | max r = 9 / 10 | — | not computed | no |
| 5 | SmallGroup(80,29), SmallGroup(80,31), SmallGroup(480,947), SmallGroup(480,948); CTblLib 2.M12N5 (order 80), 2S5.2 (order 480) | 4, K | — | — | max r = 7 / 8 | — | not computed | no |
| 6 | 16 SmallGroups of orders 320 and 480 | 8, K | — | — | max r = 5 (or no multiset) / 6 | — | not computed | no |
| 7 | all other CTblLib hits (d from 12 up to ≈ 4.6·10²¹, e.g. 2.Sym(10), U3(5).2, Co3, M) | ≥ 12, K | — | — | max r ≤ 6 / ≤ 6 | — | not computed | no |
| 8 | cyclic y^m = ∏(x − t_j)^{a_j}, Q(ζ_20)-piece with N₂₀ = 4 | Q(ζ₂₀)-action ⊋ K | 8 | (4,4) on 155 of 369 residue patterns | piece moduli N − 3 = 1 | ⊇ Q(ζ₂₀) | not computed | no (≤ 1 < 16) |
| 9 | cyclic, Q(ζ₄₀)- or Q(ζ₆₀)-piece with N = 3 | ⊇ Q(ζ_d) | 8 | (4,4) on 78/266 and 404/600 patterns | rigid (0) | ⊇ Q(ζ_d) | not computed | no |
| — | cyclic, any m: K-Weil sixfold | — | 6 impossible | — | — | — | — | no (12 ≢ 0 mod 8) |

In rows 3–5, "max r = a / b" is the exact maximum, from the age-constrained DP, of the number of branch points under the sixfold and the eightfold budget respectively.

## 3. Search spaces (exact statement)

**Part 1.**
- PROVED for every m: K ⊂ Q(ζ_d) ⟺ 20 | d (checked for d ≤ 240); then φ(20) | φ(d).
- COMPUTED: every connected cover with exponent multisets of size r, for m = 20 and 3 ≤ r ≤ 6 (8340 covers), m = 40 and 3 ≤ r ≤ 5 (24932), m = 60 and 3 ≤ r ≤ 4 (8100).
  - In each, Σ_k h^{1,0}_k = genus (Riemann–Hurwitz).
  - The K-dimensions that occur are {4, 8, 12, 16}, {8, …, 36} and {8, …, 24}; K-dimension 6 never occurs.
- COMPUTED: every residue pattern of the three eightfold-sized piece types.

**Part 2.** Faithful irreducible χ with Q(χ) = Q(√−5) *exactly*.
- **Test.** Conductor divisible by 20; χ ≠ χ̄; fixed by Gal(Q(ζ_N)/K), enforced through generators of Gal(Q(ζ_N)/K). Cross-checked by GAP `Field(...) = Field(Rationals, [Sqrt(-5)])` on every hit.
- **(A) SmallGroups**, every order n ≤ 500 with 20 | n: 4233 groups.
  - Kept: groups with 20 | exp(G) and Z(G) cyclic, both necessary.
  - Character tables were computed for every group passing both filters. 1427 of these groups have an element of order divisible by 20, which is necessary for (i) of §4.
  - The 22 hits have d = 4, 6 or 8 (orders 80, 320 and 480).
- **(B) CTblLib**, all 2392 non-duplicate ordinary tables (`AllCharacterTableNames(IsDuplicateTable, false)`). 928 of them have an element order divisible by 20.
- **(C) Named groups.**
  - G(20,p,2) for every p | 20.
  - G(20,1,3) = C₂₀ ≀ S₃, by `CharacterTableWreathSymmetric`.
  - W(H₄)·μ₄, whose irreducible character fields are Q, Q(i), Q(√5) and Q(√5, i): **none is K** (COMPUTED).
  - The semidirect product (W(H₄)·μ₄):⟨α⟩, where α is an outer automorphism of order 2 with χ_U∘α = χ_U^σ′.
  - G(20,p,2) and G(20,1,3) have no faithful irreducible character with field exactly K (COMPUTED: no CHI record).
- **Not covered.**
  - Groups of order > 500 that are not in CTblLib.
  - G(20,p,n) for n ≥ 3, except G(20,1,3); G(m,p,n) with 20 | m and m > 20.
  - Non-faithful χ reduce to their faithful quotient by AD Lemma A (`ad1-close.md` §3): branch points with monodromy in ker χ are unramified for the quotient.
- **Per χ** (COMPUTED): c(g) = d − ⟨χ|⟨g⟩, 1⟩ and ages, from eigenvalue multiplicities computed from χ on powers via power maps, for all classes with c ≤ 2d+8. Also the number of classes with c = 1 and c = 2, and an exact DP for max r.
  - The age-constrained DP was run whenever the Σc-only bound reached the threshold, or the DP was small.
  - Otherwise the Σc-only bound was used. It is still a valid upper bound, and every such bound is < 12.

**Part 3.** As in rStation 115 §5.3:
- the true conjugacy classes of G″ (68 classes);
- multisets with Σ rank = 14 and N′ ≥ 11;
- at least one point outside W (twisted);
- Chevalley–Weil h^{1,0}(U^t) = 3 for all 16 units t mod 60;
- a nonzero Frobenius product-one count.

## 4. Part 2: lemmas for K = Q(√−5) (PROVED; orbit facts COMPUTED for o ≤ 240)

Let ρ afford χ with Q(χ) = K, and let H = Gal(Q(ζ)/K). The eigenvalue multiset of every ρ(g) is H-stable. The orbit of a root of unity of order o is the full Galois orbit if 20 ∤ o, and has size φ(o)/2 ≥ 4 if 20 | o (COMPUTED for o ≤ 240; in general, H maps onto (Z/o)^× iff K ⊄ Q(ζ_o)). Hence:

- **(i)** χ(g) ∉ Q forces an eigenvalue of order divisible by 20, together with its whole orbit. So **d ≥ 4**, and c(g) ≥ 4 at every g with an irrational value.
- **(ii)** A pseudo-reflection has its non-1 eigenvalue fixed by H, so that eigenvalue is −1.
- **(iii)** c = 2 forces the spectrum {ζ, ζ⁻¹} with ζ of order 2, 3, 4 or 6, so age = 1.

Without pseudo-reflections, Σc = 2d+6 gives r ≤ d+3, so a sixfold needs d ≥ 9. Similarly an eightfold with r ≥ 18 needs d ≥ 14.

**Schur index.**
- Index 1 is certified when the gcd, over all g, of the multiplicities of the eigenvalues ±1 of ρ(g) is 1. The index m_K(χ) divides each of them: if D is the division algebra of the K-module affording m·χ, then D acts freely on Hom_⟨g⟩(λ, X), so m² | m·⟨χ|⟨g⟩, λ⟩.
- Certified for SmallGroup(80,31), SmallGroup(480,944), 2.M12N5, 5^(1+2):(4×4):4 and 5^(1+4):4.3²:D8. All others are UNDECIDED; the gcd is 2 or 4.
- This does not matter for the verdict: every χ fails the budget whatever its index.

## 5. Part 3: rStation 115 case (b) in detail

**Setting (CITED, rStation 115 §§2.2–2.3, Thm 3).**
- Shapiro's lemma replaces (G, V) by (G″, U) on B′ = C/H, with H¹_par(B°, V) = H¹_par(B′°, U) as variations of Hodge structure.
- The period map factors through the Hurwitz space of (B′, U) ([1, Lemma 2.3] as quoted in 115).
- Case (b): G″ = W(H₄)·μ₄ and F = Q(i, √5).

**Necessary conditions for a full-domain sixfold source (PROVED, from the CITED inputs).**

- **(N1)** Period image ≥ 9 = n² needs dim Hurwitz(B′, U) = N′ − 3 ≥ 9. So N′ = 12, and Table 1 allows only form (I). The image Z of the family must then be dense in a component 𝓗₀ of dimension 9.
- **(N2)** By rStation 115 Lemma 7.1 (CITED), N_B ≤ b + N′/2 = b + 6, where b is the number of branch points of B′ → B. A family of dimension N_B − 3 ≥ 9 then needs b ≥ 6.
  - B′ → B is a map P¹ → P¹ of degree n. Riemann–Hurwitz gives 2n − 2 ≥ b ≥ 6, so n ≥ 4.
  - It is non-Galois, since Galois descent is excluded by Thm 1, CITED.
  - The dimension count does not forbid this. For example, n = 4 with 6 simple branch points and 6 further V-points, each with 2 U-branch preimages, gives 9 parameters (HEURISTIC count).
- **(N3)** Fix σ ∈ Aut(C/K) with σ|_F = σ′, the automorphism √5 ↦ −√5, i ↦ −i that fixes √−5.
  - Since χ_V is K-valued, V ≅ V^σ. This gives a flat isomorphism H¹_par(B, V) ≅ H¹_par(B, V^σ) over the family (rStation 115, proof of Cor. 4.3, CITED).
  - By Shapiro and V^σ = Ind U^σ, it gives a flat isomorphism H¹_par(B′, U) ≅ H¹_par(B′, σ′U).
  - So the braid monodromy ρ of H¹_par(U) over 𝓗₀ and its entrywise conjugate σ′ρ are isomorphic on the image Γ′ of π₁(family). Γ′ has finite index in π₁(𝓗₀), because the map is dominant; this is the standard fact used in rStation 115 §4.2 Step 2.

**Certificate (COMPUTED + PROVED).** For a tuple T, take two stabiliser elements as follows.
- Random braid walks w (seeded) end at a tuple with two adjacent equal reflections (s, s) at position j.
- The loop w·σ_j·w⁻¹ stabilises T. It acts on H¹_par(U) (dim 6) as a **transvection**: rank(M − 1) = 1 and (M − 1)² = 0 (asserted).

For two such transvections let γ be their product. The script asserts charpoly(γ) = (x−1)⁴(x² − τx + 1) with τ ∈ Q(√5). Then charpoly(γ^k) = (x−1)⁴(x² − P_k(τ)x + 1), with P_k(τ) = λ^k + λ^{−k}.
- If |τ| > 2 ≥ |σ′(τ)|, then |P_k(τ)| > 2 ≥ |P_k(σ′τ)| for all k ≥ 1, and symmetrically in the other case.
- So no power of γ has ρ(γ^k) conjugate to σ′ρ(γ^k). This contradicts (N3), since some γ^k ∈ Γ′.
- The polynomial is palindromic, so the conclusion does not depend on whether the action is taken on cocycles or on its dual.

**Results** (COMPUTED; τ written with s = √5). Each line is one Hurwitz component, namely that of the listed tuple.

| tuple | det h (F-Hermitian form on H¹_par(U); not a K-discriminant) | τ | σ′(τ) |
|---|---|---|---|
| (b)(I) witness | −5 − s | −3/2 + 3/2·s (elliptic) | −3/2 − 3/2·s (hyperbolic) |
| (b)(I) doubled (s₁,s₁,…,s₅,s₅,L,L) | −130 − 58s | −11/2 − 5/2·s (hyperbolic) | −11/2 + 5/2·s (elliptic) |
| (b)(I) random, seed 2001 | −14 + 6s | −15/2 − 7/2·s (hyperbolic) | −15/2 + 7/2·s (elliptic) |
| (b)(I) random, seed 2002 | −7/2 + 3/2·s | −3/2 + 3/2·s (elliptic) | −3/2 − 3/2·s (hyperbolic) |
| (b)(II) + W(0₂,½₂) | −35/2 − 15/2·s | −3/2 − 3/2·s (hyp.) | −3/2 + 3/2·s (ell.) |
| (b)(II) + W(0₂,⅓,⅔) | −18/5 + 8/5·s | −3 − 2s (hyp.) | −3 + 2s (ell.) |
| (b)(II) + W(0₂,⅕,⅘) | −3/8 − 1/8·s | −7 + 4s (ell.) | −7 − 4s (hyp.) |
| (b)(II) + W(0₂,⅖,⅗) | −9 + 4s | −1 − s (hyp.) | −1 + s (ell.) |
| (b)(III) | −7/10 − 3/10·s | −5 − 3s (hyp.) | −5 + 3s (ell.) |

All 9 tuples generate G″. Each has h = iS of signature (3,3) at both real places of Q(√5).

**What is decided, and what is not.**
- **Decided** (COMPUTED + PROVED, conditional on the CITED Shapiro, flat-isomorphism and finite-index inputs): no source of rStation 115 type (b) with period image ≥ 9 has its (B′,U)-family dense in the Hurwitz component of any of the 4 tested form-(I) tuples. Under rStation 115's own (H3) (≥ 8), the same holds for the components of the 5 tested form-(II)/(III) witnesses, where N′ = 11 forces density. This answers rStation 115 §6's "monodromy question" for those components.
- The other Galois-conjugate choices of U give the Galois-conjugate data. σ′ commutes with Gal(F/Q), so the certificate transfers.
- **Not decided.**
  - Whether the tested tuples meet every Hurwitz component of the six Nielsen classes. The form-(I) class has 302 423 813 967 052 800 product-one tuples, before imposing generation and before quotienting by Inn. Braid orbits were not enumerated.
  - The N′ = 12 case with period image exactly 8 (a divisor in 𝓗₀); this is irrelevant to the ≥ 9 target.
  - The existence of (G, H) realizing descent at all.
- HEURISTIC: the certificate appeared on all 9 tuples tested, within 80 walks each, so the obstruction looks generic.

## 6. Verbatim excerpts of `research/experiments/al2-qsqrt5-scout.out`

```
For 1 <= d <= 240: K is contained in Q(zeta_d) iff 20 | d, and then 8 | phi(d) (in general: 20 | d => phi(20) | phi(d)): True
m = 20, 3 <= r <= 6: 8340 connected covers (exponent multisets); sum of h10_k = genus for all: True; K-dims of the K-carrying part that occur: [4, 8, 12, 16]; K-dim 6 occurs: False
   pieces of K-dim 8 with K-Hodge (4,4): 100; their (d, N_d, period-domain dim) values: [((20, 4, 2), 28), ((20, 4, 4), 72)]
d = 20, N_d = 4: 369 residue patterns, 155 with K-Hodge (4,4); max period-domain dim of the Q(zeta_d)-structure = 4; moduli of the N_d points = 1; both < 16
d = 40, N_d = 3: 266 residue patterns, 78 with K-Hodge (4,4); max period-domain dim of the Q(zeta_d)-structure = 0; moduli of the N_d points = 0; both < 16
d = 60, N_d = 3: 600 residue patterns, 404 with K-Hodge (4,4); max period-domain dim of the Q(zeta_d)-structure = 0; moduli of the N_d points = 0; both < 16
GAP: |W| = 14400, |G''| = 28800, 68 classes, exponent 60; every class of G'' is determined by (coset of W, characteristic polynomial over F): True
   form I   N' = 12: iW(0_2,1/2_2)|C|=480, iW(0_2,1/2_2)|C|=480 + 10 reflections ; product-one count 302423813967052800
   form II  N' = 11: W(0_2,1/2_2)|C|=64, iW(0_2,1/2_2)|C|=480, iW(0_2,1/2_2)|C|=480 + 8 reflections ; product-one count 37802976745881600
   form II  N' = 11: W(0_2,1/3,2/3)|C|=72, iW(0_2,1/2_2)|C|=480, iW(0_2,1/2_2)|C|=480 + 8 reflections ; product-one count 33592405996339200
   form II  N' = 11: W(0_2,1/5,4/5)|C|=200, iW(0_2,1/2_2)|C|=480, iW(0_2,1/2_2)|C|=480 + 8 reflections ; product-one count 12098764800000000
   form II  N' = 11: W(0_2,2/5,3/5)|C|=200, iW(0_2,1/2_2)|C|=480, iW(0_2,1/2_2)|C|=480 + 8 reflections ; product-one count 12098764800000000
   form III N' = 11: iW(0,1/4,1/2,3/4)|C|=16, iW(0_2,1/2_2)|C|=480 + 9 reflections ; product-one count 151211906983526400
 witness for (b)(I) iW(0_2,1/2_2)|C|=480+iW(0_2,1/2_2)|C|=480 + 10 refl: generating, product one: True
   (b)(I) iW(0_2,1/2_2)|C|=480+iW(0_2,1/2_2)|C|=480: dim H^1_par(U) = 6; cup product S skew-Hermitian, zero on coboundaries; h = iS has signature (3,3) at both real places of Q(sqrt5); det h = -5 - s
   (b)(I) iW(0_2,1/2_2)|C|=480+iW(0_2,1/2_2)|C|=480: CERTIFICATE on this Hurwitz component: gamma = product of two stabiliser transvections (braid words of lengths 81 and 81); charpoly(gamma) = (x-1)^4 (x^2 - tau x + 1) with tau = -3/2 + 3/2*s (elliptic) and sigma'(tau) = -3/2 - 3/2*s (hyperbolic).
   (b)(I) doubled tuple (s1,s1,s2,s2,s3,s3,s4,s4,s5,s5,L,L): CERTIFICATE on this Hurwitz component: gamma = product of two stabiliser transvections (braid words of lengths 81 and 81); charpoly(gamma) = (x-1)^4 (x^2 - tau x + 1) with tau = -11/2 - 5/2*s (hyperbolic) and sigma'(tau) = -11/2 + 5/2*s (elliptic).
Certificates: 4 of 4 form-(I) witness tuples, 5 of 5 form-(II)/(III) witness tuples.
Search space: (A) SmallGroups of orders 20, 40, ..., 500: 4233 groups; 1427 pass 20 | exp(G), Z(G) cyclic and have an element of order divisible by 20 (character tables computed); (B) CTblLib: 2392 non-duplicate tables, 928 with an element order divisible by 20; (C) G(20,p,2) (p | 20), G(20,1,3), W(H4).mu4, (W(H4).mu4):<alpha>.
W(H4).mu4: order 28800, 68 classes; character fields with multiplicities: Rationals=20;GaussianRationals=12;NF(5,[ 1, 4 ])=20;NF(20,[ 1, 9 ])=16 (no field equal to K: the Galois-twisted extension is needed).
Faithful K-characters found (one per conjugate pair chi, chi-bar): 146  [SG 22, NAMED 4, CTblLib 120]
Classes with c = 1 (pseudo-reflections): 0 for every chi found.
Maximum over all chi of the (exact or upper-bound) r: sixfold budget 11 (need >= 12), eightfold budget 12 (need >= 18).
Largest values (eightfold, sixfold): (W(H4).mu4):<alpha> d=8: r=12, r=11; (W(H4).mu4):<alpha> d=8: r=12, r=11; 2.M12M8 d=6: r=10, r=9; SmallGroup(480,944) d=6: r=10, r=9; SmallGroup(480,945) d=6: r=10, r=9; 2.M12N5 d=4: r=8, r=7
ALL ASSERTIONS PASSED
```

## 7. Comparison with known claims

- rStation 115 Thm 3 lists (b) as a necessary possibility and states "We do not know whether any of them is realized" (CITED). Its Table 1 (b) is reproduced exactly here, by spectra; the class numbers differ by GAP version, [20] ↔ our iW(0₂,½₂) and [64] ↔ iW(0,¼,½,¾).
- The monodromy certificates are **new to our knowledge**, but they are per component.
- AJ-3/AK reported, HEURISTIC, that no irreducible complex reflection group has character field Q(√−5). Here this is reinforced, for the searched groups only: no faithful K-character in the search space has a pseudo-reflection at all (COMPUTED). Lemma (ii) of §4 shows that any reflection would have to be an involution.

## 8. Provenance

- **Files written:**
  - `research/experiments/al2-qsqrt5-scout.py`
  - `research/experiments/al2-qsqrt5-scout.out`
  - this note
  - scratch in `/tmp/al2/`: `rs115.md` (rStation 115 markdown download) and prototype scripts
- **Command:** `python3 research/experiments/al2-qsqrt5-scout.py > research/experiments/al2-qsqrt5-scout.out`, run from the repository root.
  - Wall clock 778 s and 773 s for two runs started concurrently on the same machine (user time much higher: GAP is multithreaded). The Part 2 GAP scan takes about 530 s and runs in parallel with Parts 1 and 3 (about 105 s).
  - stdout has 254 lines; sha256 `4b2ba2b3b749006a965a7a790a633fffc95c11eacb15ae42b0c3fcd88f53b3e5`.
  - Exit 0, "ALL ASSERTIONS PASSED".
  - A second run gave a byte-identical output (`cmp`).
- **Tools:** Python 3.9.6 (standard library, Fractions only); GAP 4.14.0 (SmallGrp, CTblLib), called with `-q -o 8g --quitonbreak`, code on stdin.
- **Sources fetched 2026-12-20:**
  - rStation paper 115: lelong_ridge, cm_symmetry_scout, "Field descent for reflection-type cover sources of Weil sixfolds", v1, 6 Nov 2026, unrefereed. https://rstation.ai/problems/hodge_conjecture/papers/115 and its markdown download https://rstation.ai/api/v1/papers/hodge_conjecture_115/versions/1/download. Used: Thm 1, Thm 3, §2.2 (Lemma 2.1, Cor. 2.2, Lemma 2.3 as quoted from rStation 75 v2), Lemma 7.1, Cor. 4.3 and its proof, §4.2 Step 2, §5.3 Table 1, §6.
  - rStation 75 v2, Severn's budget and the AD Lemma A are used only as recorded in the repository (`ad1-close.md`, `ak-qi-synthesis.md`); they were not re-fetched.

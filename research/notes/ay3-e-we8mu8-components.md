# AY-3 · Hurwitz components of the Q(√−2) descent class (e) W(E₈)·μ₈ of rStation 115 Thm 3, and Theorem A certificates

*Phase AY, checkpoint 325, 2026-12-22. Worker AY3Ecomponents.*

**Status.** Internal, unreviewed. Every computational statement is COMPUTED by the committed script `research/experiments/ay3-e-we8mu8-components.py` (exact arithmetic, two byte-identical runs, §9). Every argument is PROVED here and has had no review. **This note proves no case of the Hodge conjecture.** It counts Hurwitz components of explicit Nielsen classes and checks a monodromy certificate on them; through Corollary C this excludes, conditionally, certain hypothetical *sources* of Weil classes over K = Q(√−2). It does not show that any Weil class is algebraic.

**Labels.** PROVED (argued here; unreviewed) · COMPUTED (exact output of the committed script; the `.out` section P0–P5 or line number is cited) · CITED (source fetched in this run, quoted, §10) · CLAIMED (unrefereed preprint: rStation 115) · CONDITIONAL (conditions listed) · OPEN · HEURISTIC · UNVERIFIED.

---

## 0. Results

| # | claim | label | evidence |
|---|---|---|---|
| R1 | The 11 configurations of rStation 115 Table 1 for (e) are re-identified by coset, spectrum (recomputed from characteristic polynomials) and W-class size; rank sum 22 in each | COMPUTED | `.out` P1 |
| R2 | W(E₈) has 67 parabolic quasi-Coxeter (pqC) classes of 112; 30 elliptic classes, 9 of them quasi-Coxeter; the class C₈ of (x⁴+1)² (the W-part of L₁, L₂) is not pqC | COMPUTED (+ DL24 Prop. 6 for exactness of the test) | `.out` P0 |
| R3 | DL24 Thm 18 alone does **not** settle (e)(I): it classifies B_m-orbits of reflection factorizations of one fixed pqC element, while B₁₂ also moves and conjugates L₁, L₂ (hence x), L₁, L₂ are not reflections, and 27 % of the pairs have x not pqC. The proof here uses instead DL24 Lemma 2, Lemma 4 (= LR16 Cor. 1.4), Prop. 6 and Prop. 8 to prove a **good-pair node lemma for B_N** (§3.2: for a "good" pair of specials all Nielsen tuples with that pair form one braid orbit) and reduces the component count to a finite pair graph with escape criteria (§3) | PROVED | §§2–3 |
| R4 | **(e)(I): Ni is exactly one B₁₂-orbit** (one Hurwitz component, no quotient by Inn or Aut) | PROVED + COMPUTED + CITED | §3; `.out` P2 [I] |
| R5 | **(e)(III), all eight configurations: each Ni is exactly one B₁₁-orbit** | PROVED + COMPUTED + CITED | §3; `.out` P2 [III-A..D] |
| R6 | (e)(II), both configurations: **component count OPEN**. Partial (Stage 2): over one anchor pair P₀ of L-points, the triples (P₀, c) are analysed; all but 185 (resp. 260) of the 3780 (resp. 2240) triple classes lie in the component of the certified witnesses | COMPUTED + PROVED (partial) | §4; `.out` P3 |
| R7 | Theorem A certificates (B2 over Q(ζ₈); B1 where in scope) on 2 tuples of (e)(I), 1 tuple of each (e)(III) configuration and 2 witnesses of each (e)(II) configuration — 14 tuples, all certified | COMPUTED | §5; `.out` P4 |
| R8 | Corollary C: no maximal (period dimension 9) descended source for (e)(I); no descended source satisfying (H3) (period dimension ≥ 8) for each of the eight (e)(III) configurations | PROVED, CONDITIONAL (§6) | R4, R5, R7 |
| R9 | (e)(II): Corollary C is **not** established (possible uncertified components outside the one containing the witnesses) | OPEN | §4 |
| R10 | Question 4 (q = 5): the U-level lattice conditions hold at a prime above 5 for (d) and (e) (absolutely irreducible reduction, COMPUTED); (C2) for the induced lattice follows (PROVED); (C1) for V and the existence of a [5]-producing 5-ramified cover stay OPEN | COMPUTED + PROVED + OPEN | §7; `.out` P5 |
| R11 | The N′ = 12 divisor case of (e)(I) is not addressed | OPEN (non-goal) | — |

**Uncertified components.** For (e)(I) and the eight (e)(III) configurations there is exactly one component and it is certified: **no surviving component**. For **(e)(II) (both configurations) components other than the one containing the certified witnesses are not excluded**: they are *unexamined*, not certified (R6, R9).

**Sharpening of AX-1 §4.4.** The ordered pairs (L₁, L₂) modulo conjugation are the orbits of C_W(w₁) on C₈; since −1 ∈ C_W(w₁) acts trivially, there are at least 3 628 800/96 = 37 800 of them (AX-1's lower bound 18 900 used |C_W(w₁)| = 192). The exact number is **39 248** (COMPUTED, `.out` P2 [I]).

---


## 1. Setting

**Group and representation** (as AX-1 §1; re-built here). W = W(E₈) acts on row vectors; the script works with root coordinates (Bourbaki labels, Cartan matrix C) and represents every w ∈ W by its permutation of the 240 roots; matrices handed to GAP are in the weight coordinates of AX-1 (s_i = I with row i replaced by e_i − C_i; the conversion M ↦ C⁻¹MC is asserted to reproduce these generators). G″ = ⟨W, ζ₈I⟩; every element is ζ₈^s·w with s ∈ {0,1,2,3} and w ∈ W unique (ζ₈⁴ = −1 ∈ W); a G″-class is (W-class, s). F = Q(ζ₈), K = Q(√−2), σ: ζ₈ ↦ ζ₈³.

**The 11 configurations** (COMPUTED, `.out` P1; spectra recomputed from the characteristic polynomial of the W-part shifted by s/8). C₈ := W-class of (x⁴+1)², |C₈| = 3 628 800, |C_W| = 192.

| name | specials (W-class size, s; spectrum) | refl. | N′ |
|---|---|---|---|
| (e)(I) | L₁ = (C₈, 1; 0₂,¼₂,½₂,¾₂), L₂ = (C₈, 3; same) | 10 | 12 |
| (e)(II)+3780 | L₁, L₂, (3780, 0; 0₆,½₂) | 8 | 11 |
| (e)(II)+2240 | L₁, L₂, (2240, 0; 0₆,⅓,⅔) | 8 | 11 |
| (e)(III) L₁+A | L₁, (10 886 400, 3; 0,⅛,…,⅞) | 9 | 11 |
| (e)(III) L₁+B | L₁, (43 545 600, 3; 0,⅛,…,⅞) | 9 | 11 |
| (e)(III) L₁+C | L₁, (14 515 200, 3; 0,1/24,¼,⅜,½,17/24,¾,⅞) | 9 | 11 |
| (e)(III) L₁+D | L₁, (14 515 200, 3; 0,5/24,¼,⅜,½,13/24,¾,⅞) | 9 | 11 |
| (e)(III) L₂+A | L₂, (10 886 400, 1; 0,⅛,…,⅞) | 9 | 11 |
| (e)(III) L₂+B | L₂, (43 545 600, 1; 0,⅛,…,⅞) | 9 | 11 |
| (e)(III) L₂+C | L₂, (14 515 200, 1; 0,⅛,¼,11/24,½,⅝,¾,19/24) | 9 | 11 |
| (e)(III) L₂+D | L₂, (14 515 200, 1; 0,⅛,¼,7/24,½,⅝,¾,23/24) | 9 | 11 |

The W-parts of the rank-7 specials: A, B have characteristic polynomial x⁸ − 1 (|C_W| = 64, 16); C has (x−1)(x+1)(x⁴+1)(x²+x+1), D has (x−1)(x+1)(x⁴+1)(x²−x+1) (|C_W| = 48 each). The twin configurations L₁+X and L₂+X have the **same W-data** (C₈-part and X-part; s₁ + s₂ = 4): the automorphism φ: ζ₈^s w ↦ ζ₈^{3s} w of G″ (it exists because W is rational) maps one Nielsen class B₁₁-equivariantly onto the other (PROVED). The script nevertheless treats every configuration by its own tuples; the W-level pair graph (§3) is computed once per twin pair (problems III-A … III-D).

**Nielsen classes and components.** Ni(𝒞): tuples with product 1, generating G″, class multiset 𝒞. A component is a B_N-orbit on Ni(𝒞), no quotient by Inn or Aut. Braids: σ_i(…, a, b, …) = (…, aba⁻¹, a, …) (AM-2/AM-3/AX-1); DL24 and LR16 use the inverse move, which gives the same orbits.

**Normal position, the element x.** For (e)(I) and (e)(III) there are two specials: S₁ with W-part w ∈ C₈ (s₁ ∈ {1, 3}) and S₂ with W-part in the second class (s₂ = 4 − s₁). A tuple in normal position is (S₁, S₂, b₁, …, b_m) with m = 10 ((I)) or 9 ((III)) reflections. The block (b_i) is a reflection factorization of
x := (S₁S₂)⁻¹ = −(w·w₂)⁻¹ ∈ W (ζ₈^{s₁+s₂} = −1).
The reflections (rank-one elements) of G″ are exactly the 120 reflections of W (PROVED: if ζ₈^s·w has the eigenvalue 1 with multiplicity 7, then w has the eigenvalue ζ₈^{−s} with multiplicity 7, which forces ζ₈^{−s} ∈ Q since the characteristic polynomial of w is rational of degree 8; so ζ₈^s w ∈ W; also AX-1 R2). det x = (−1)^m, so ℓ(x) ≡ m mod 2; with ℓ(x) ≤ 8 this gives **m − ℓ(x) ≥ 2 in every case** (ℓ(x) ≤ 8 for m = 10, ℓ(x) ≤ 7 for m = 9). COMPUTED distributions of ℓ(x) over pair classes: (I) {0: 1, 2: 9, 4: 446, 6: 14 477, 8: 24 315}; (III-A) {1: 1, 3: 103, 5: 8747, 7: 104 837}; (III-B) {1: 1, 3: 267, 5: 33 215, 7: 420 165}; (III-C), (III-D) {1: 1, 3: 105, 5: 11 015, 7: 140 463}.

**Pair classes.** The pair (S₁, S₂) modulo simultaneous conjugation. Conjugating S₂ to ζ₈^{s₂}u₀ (u₀ a fixed element of its W-class, chosen by a seeded search) leaves the freedom C_W(u₀); so pair classes = C_W(u₀)-orbits on C₈ (the W-part w of S₁ varies). The script enumerates them by breadth-first search from one representative per orbit with the conjugations w ↦ rwr for all 120 reflections r (for w′ = cwc⁻¹, c ∈ C_W(u₀), one has rw′r = c(r′wr′)c⁻¹ with r′ = c⁻¹rc a reflection, so these moves reach every neighbouring orbit, and the graph on C₈ is connected because the reflections generate W), with canonical form = minimal key over C_W(u₀)/{±1}, and asserts Σ orbit sizes = |C₈| (COMPUTED): **39 248** pair classes for (I), **113 688** (III-A), **453 648** (III-B), **151 584** (III-C), **151 584** (III-D).

---

## 2. Primary sources: DL24 and LR16 (CITED, §10) and hypothesis checks

**[DL24]** T. Douvropoulos, J. B. Lewis, *Hurwitz orbits on reflection factorizations of parabolic quasi-Coxeter elements*, Electron. J. Combin. 31(1) (2024) #P1.27 (journal PDF fetched; sha256 `5c971d745fdbd5a053f832dfeb36c78b36809bfb8d0e293f3c1037a6cf3b0ef8`, identical to the hash recorded in `at2` §0.2). Quotations (p. 2, §2.1–2.3, §4):
- Conjecture 1: "Let W be a finite Coxeter group and g∈W an arbitrary element. Then two reflection factorizations of g belong to the same Hurwitz orbit if and only if they generate the same subgroup H ⩽W and have the same multiset of H-conjugacy classes."
- **Theorem 18**: "Conjecture 1 is true whenever g is a parabolic quasi-Coxeter element in the finite Coxeter group W."
- **Definition 5**: "In a finite Coxeter group W, we call an element g ∈ W a parabolic quasi-Coxeter element if it admits a reduced reflection factorization g = t1··· tk whose factors ti generate a parabolic subgroup of W. If the factors ti generate the full group W, we say that g is a quasi-Coxeter element."
- Lemma 2 (Carter's lemma): "Then 𝓁red_W(g) = codim(V^g) and for a reflection t∈W, the following are equivalent: (1) t ⩽T g (2) V^t⊃V^g (3) t∈W_g."
- Lemma 4 ([LR16, Cor. 1.4]): "Then any factorization of g into N reflections (with N >k) lies in the Hurwitz orbit of some tuple (t1,...,tN) such that t1 =t2, t3 =t4, ··· tN−k−1 =tN−k, and (tN−k+1,...,tN) is a reduced factorization of g." DL24 adds: "The proof given in [LR16] relies on the classification of finite Coxeter groups, but recently Wegener and Yahiatene gave a uniform proof [WY23]."
- **Proposition 6** ([Weg17, Prop. 2.4.11] + [BGRW17, Thm. 1.1]): "If W is a finite Coxeter group, g∈W a parabolic quasi-Coxeter element, and g = t1··· tk a reduced reflection factorization, then ⟨t1,...,tk⟩ = W_g."
- **Proposition 8**, (1)⇔(2): "1. The element g∈W is a parabolic quasi-Coxeter element. 2. The Hurwitz action on reduced reflection factorizations of g is transitive." ("The equivalence (1) ↔ (2) is [BGRW17, Thm. 1.1]".)
- §2.2: Hurwitz moves "move any element of a factorization to any prescribed position (possibly conjugating other elements of the factorization)".

**[LR16]** J. B. Lewis, V. Reiner, *Circuits and Hurwitz action in finite root systems*, arXiv:1603.05969v2 (PDF fetched; sha256 `a95dba74693389e8661684e6daadbf25ca323d6eb679f91563e924908c51a2a0`):
- **Theorem 1.1**: "In a finite real reflection group, two reflection factorizations of a Coxeter element lie in the same Hurwitz orbit if and only if they share the same multiset of conjugacy classes."
- **Corollary 1.4**: "If ℓT(w) = ℓ, then every factorization of w into m reflections lies in the Hurwitz orbit of some t = (t1, . . . , tm) such that t1 = t2, t3 = t4, …, tm−ℓ−1 = tm−ℓ, and (tm−ℓ+1, . . . , tm) is a shortest reflection factorization of w."
- Standing assumption (Def. 2.2): "We will assume W has no fixed vector in V". The authors note: "the proof of the crucial Lemma 1.2 is case-based and relies on large computer calculations."

**Hypothesis checks for W(E₈)** (PROVED): W(E₈) is a finite Coxeter (Weyl) group acting essentially on R⁸ (no fixed vector), so DL24 (finite Coxeter group) and LR16 (finite real reflection group without fixed vector) apply; T is the set of its 120 reflections, which is also the set of reflections of G″; every block is a reflection factorization in W of an element x ∈ W; pqC status of x is decided exactly (next paragraph); LR16 Cor. 1.4 is used with m − ℓ(x) ≥ 2 (§1). LR16 Thm 1.1 is **not** used (the x occurring are rarely Coxeter elements). DL24 Thm 18 is **not** used in the final proof (§3.5); its Lemma 2, Lemma 4, Prop. 6 and Prop. 8 (1)⇔(2) are. The statements attributed by DL24 to [BGRW17], [Weg17], [WY23] were not fetched in this run; they enter only through DL24 (CITED as restated there).

**pqC test** (PROVED + COMPUTED). For g ∈ W the script computes a deterministic reduced factorization (Carter: repeatedly multiply by the reflection in the first root orthogonal to the fixed space) and tests whether the factors generate W_g (closure of the factor roots under the factor reflections = all roots orthogonal to V^g). By DL24 Prop. 6, for pqC g *every* reduced factorization generates W_g, so the test is exact. COMPUTED: 67 of the 112 classes are pqC; of the 30 elliptic classes exactly 9 are quasi-Coxeter; C₈ is not pqC (`.out` P0).

### 2.1 What DL24 Thm 18 gives for (e)(I), and what it does not

- *Gives:* for a fixed pair (S₁, S₂) with x pqC, the B₁₀-orbits (braids on the block positions only) of the 10-reflection blocks are classified by (R, μ), R = subgroup generated by the block, μ = multiset of R-classes. This is the "node" structure used by AM-3 for W(H₄)·μ₄.
- *Does not give:* (i) anything about braids that move S₁, S₂ (the other generators of B₁₂): these change the pair, and hence x, by conjugations and by the moves m, p, q of §3.3; (ii) anything for non-pqC x (27 % of the (I) pair classes: 10 756 of 39 248); (iii) the identification of different (R, μ) over the same pair, which in B₁₂ happens through braids around S₁, S₂ (pair twists, Lemma 3.1(c)). So Thm 18 alone does not settle (e)(I); one needs (a) a node lemma valid for B_N, (b) a finite graph on pair classes, (c) an escape argument for pairs that are not nodes. §3 does this; it turns out that Thm 18 itself can be replaced by its ingredients (Lemma 4, Props. 6, 8), because for "good" pairs the pair twists merge all (R, μ).

---

## 3. One component for (e)(I) and for each (e)(III) configuration (PROVED from COMPUTED inputs and CITED theorems)

### 3.1 Braid lemmas (PROVED; asserted in the script where stated)
Let T have product 1.
- (a) *Normal position* (AX-1 L1): σ_j⁻¹ moves the entry at position j+1 one place left unchanged. So T braids to normal position with any prescribed order of the specials, and **any single block entry can be moved to the front of the block unchanged** (it conjugates only the entries it passes).
- (b) *Inner automorphisms* (AX-1 L3, AM-3 Lemma 2): if T generates G″, every simultaneous conjugate of T lies in the B_N-orbit of T. So tuples whose pairs are conjugate are in the same orbit as soon as their blocks correspond.
- (c) *Pairs.* A product-one sub-block (p, p) passes any adjacent entry without changing it (AX-1 L2). The full twist of three consecutive entries (g, p, p) is conjugation by their product g·p·p = g, giving (g, gpg⁻¹, gpg⁻¹). Hence a pair can be conjugated by any entry g of T (and by g⁻¹), all other entries unchanged; iterating, by any word in the other entries. Conjugation acts through W-parts (scalars are central).

### 3.2 The good-pair node lemma
For a pair class P with representative (S₁, S₂) = (ζ₈^{s₁}w, ζ₈^{s₂}u₀) put H_P := ⟨w, u₀, W_x⟩ ≤ W. Call P **good** if x is pqC and H_P is transitive on the 120 reflections.

**Lemma 3.2** (PROVED). If P is good, then
1. all product-one tuples (S₁, S₂, b) with b a reflection factorization of x of length m form a **single B_N-orbit**;
2. they all generate G″;
3. for every reflection r this orbit contains a tuple (S₁, S₂, r, r, …).

*Proof.* (1) By DL24 Lemma 4 (LR16 Cor. 1.4) the block braids to (p₁, p₁, …, p_k, p_k, f) with k = (m − ℓ(x))/2 ≥ 1 and f a reduced factorization of x; by DL24 Prop. 6, ⟨f⟩ = W_x. By 3.1(c) each pair can be conjugated by S₁, S₂ and by each f_j, i.e. by every element of ⟨w, u₀, f⟩ = H_P; by transitivity every p_i can be replaced by one fixed reflection p₀. Moving the pairs behind f gives (S₁, S₂, f, (p₀,p₀)^k). By DL24 Prop. 8 (1)⇔(2), f braids (on its own positions) to any fixed reduced factorization f₀ of x. So every such tuple is in the orbit of (S₁, S₂, f₀, (p₀,p₀)^k). (2) ⟨T⟩ contains p₀ and its conjugates by w, u₀ (conjugation by S_i) and by f₀ (which generates W_x), hence all reflections (transitivity), hence W, hence ζ₈^{s₁} with s₁ odd, hence G″; generation is a braid invariant. (3) Take p₀ = r. ∎

### 3.3 Moves between pair classes
For a tuple (S₁, S₂, r, …) in normal position with first block entry r, three explicit braids give tuples in normal position (same order of specials) with new pair classes; in the anchored picture (S₂ conjugated back to ζ₈^{s₂}u₀) the W-part w of S₁ changes as follows (PROVED; each formula asserted in the script against the braid word applied to (S₁, S₂, r, r) for sampled pairs, product of the 4-tuple asserted preserved):

| move | braid word | new w |
|---|---|---|
| m | σ₂⁻² | r w r |
| p | σ₂² | (u₀r)⁻¹ w (u₀r) |
| q | σ₂⁻¹ σ₁² σ₂⁻¹ | (rwr) w (rwr)⁻¹ |

### 3.4 Escape criteria
Let 𝒪 ⊂ {pair classes} be a set such that every Nielsen tuple with pair class in 𝒪 lies in one fixed B_N-orbit 𝔒. For a pair class v ∉ 𝒪 and a reflection r, say *r escapes from v* if one of the three moves from (S₁, S₂, r, …) lands in 𝒪. Let Bad(v) be the set of reflections that do not escape.

**Lemma 3.4** (PROVED). Every Nielsen tuple with pair class v lies in 𝔒 if one of:
- **(A)** x_v is pqC and some r ∈ T ∩ W_{x_v} escapes;
- **(B)** every orbit of H′_v on reflections contains an escaping reflection, where H′_v = ⟨w, u₀, W_x⟩ if x_v is pqC and H′_v = ⟨w, u₀⟩ otherwise;
- **(C)** Bad(v) = ∅, or ⟨w, u₀, Bad(v)⟩ is not transitive on the reflections.

*Proof.* Let T be a Nielsen tuple with pair class v in normal position. (A) By DL24 Lemma 4 and Prop. 8 the block braids to (f′, pairs) with f′ **any** reduced factorization of x; r ∈ W_x means r ⩽_T x (DL24 Lemma 2), so some f′ starts with r; apply the escaping move. (B) By DL24 Lemma 4 the block braids to (p, p, …); by 3.1(c) the pair can be conjugated by S₁, S₂ and, when x is pqC, by the entries of f (which generate W_x by Prop. 6); so p can be replaced by an escaping reflection of its H′_v-orbit, which then is the first block entry. (C) If some block entry is not in Bad(v), move it to the front unchanged (3.1(a)) and apply its escaping move. Otherwise all entries of T lie in μ₈·⟨w, u₀, Bad(v)⟩; if that group is intransitive on reflections it does not contain W, so T does not generate G″ — impossible for a Nielsen tuple. ∎

The script applies the criteria iteratively: 𝒪 starts as the set of good pair classes (after checking that they form one class, below), and every pair class certified by (A), (B) or (C) is added to 𝒪 for the next round.

### 3.5 Theorem
**Theorem 3.5** (PROVED from COMPUTED inputs (i)–(iii) and the CITED DL24 Lemma 2, Lemma 4 = LR16 Cor. 1.4, Prop. 6, Prop. 8). For (e)(I) and for each of the eight (e)(III) configurations, Ni(𝒞) is a single B_N-orbit (N = 12, resp. 11).

COMPUTED inputs (`.out` P2):
- (i) completeness of the pair enumeration (Σ orbit sizes = |C₈| = 3 628 800 in each problem);
- (ii) the good pair classes form **one** class under the relation generated by the moves m and p (all 120 first entries, Lemma 3.2(3)) between good pair classes;
- (iii) every pair class that is not good becomes certified by Lemma 3.4 within two rounds.

| problem | configurations | pair classes | x pqC | ⟨w,u₀⟩ transitive | good (needing W_x) | good–good edges | good classes | not good | escaped A / B / C | not escaped |
|---|---|---|---|---|---|---|---|---|---|---|
| I | (e)(I) | 39 248 | 28 492 | 34 064 | 27 008 (1451) | 5 031 924 | 1 | 12 240 | 1465 / 10 696 / 79 | 0 |
| III-A | L₁+A, L₂+A | 113 688 | 101 630 | 99 776 | 93 460 (1316) | 19 703 716 | 1 | 20 228 | 8126 / 12 015 / 87 | 0 |
| III-B | L₁+B, L₂+B | 453 648 | 408 616 | 440 464 | 402 068 (2474) | 87 971 624 | 1 | 51 580 | 6533 / 45 026 / 21 | 0 |
| III-C | L₁+C, L₂+C | 151 584 | 136 154 | 147 456 | 133 990 (528) | 29 272 620 | 1 | 17 594 | 2156 / 15 415 / 23 | 0 |
| III-D | L₁+D, L₂+D | 151 584 | 136 154 | 147 456 | 133 990 (528) | 29 272 620 | 1 | 17 594 | 2147 / 15 406 / 41 | 0 |

*Proof.* Let T ∈ Ni(𝒞). Bring T to normal position (3.1(a)) and conjugate its pair to the anchored representative (3.1(b)). If the pair class is good, T is in the node of Lemma 3.2. If two good pair classes are joined by a move m or p from one of them, then (Lemma 3.2(3)) the node of the first contains a tuple (S₁, S₂, r, r, …) whose image under the move has the second pair class, so the two nodes are in one orbit; by (ii) all good nodes are in one orbit 𝔒. By (iii) and Lemma 3.4 (induction on the round), every T with a non-good pair class also lies in 𝔒. Ni(𝒞) ≠ ∅ (representatives of §5). ∎

**Remarks.** No quotient by Inn or Aut is used; Inn enters only through 3.1(b), a braid statement. The twin configurations (L₁+X, L₂+X) share the W-level computation; their Nielsen classes are different and each has its own certified representative (§5). Nothing here depends on lifting invariants, which are constant on a single orbit.

### 3.6 Where AX-1's Schreier criterion went
AX-1 §4.4 proposed the generation test ⟨T⟩ ∩ W = ⟨R, L₁RL₁⁻¹, L₁²RL₁⁻², L₁³RL₁⁻³⟩. It is not needed: for good pairs generation is automatic (Lemma 3.2(2)), and criterion (C) only needs the elementary inclusion ⟨T⟩ ⊂ μ₈·⟨w, u₀, block⟩. Representatives are checked to generate by the line-closure test of the script (the reflection entries, closed under conjugation by all entries, give all 120 reflections, and some entry has odd s).

---

## 4. (e)(II): what is proved and what is OPEN

**Why §3 does not apply.** In normal position (L₁, L₂, c, b₁, …, b₈) the block has 8 entries and x = (L₁L₂c)⁻¹ may be elliptic (ℓ(x) = 8): then the block has no pair (LR16 gives none), the node lemma needs x quasi-Coxeter, and the natural vertices are the triples (pair class, c), about 39 248 × 3780 ≈ 1.5·10⁸ (resp. × 2240 ≈ 8.8·10⁷) classes, out of reach of the runtime budget with this method (HEURISTIC estimate from the counts of §1).

**Stage 2 over one pair (PROVED + COMPUTED, `.out` P3).** Fix the anchor pair P₀ = (ζ₈w, ζ₈³u₀) of the first (e)(II) witness and consider all Nielsen tuples in normal position (L₁, L₂, c, block) with exactly this pair. Triples (P₀, c) are classified modulo C_W(w) ∩ C_W(u₀). A triple is *good* if x_c is elliptic quasi-Coxeter (then the 8-block is a reduced factorization, one orbit by DL24 Prop. 8, every reflection ⩽_T x_c) or x_c is pqC with ℓ(x_c) ≤ 6 and ⟨w, u₀, c, W_{x_c}⟩ transitive (Lemma 3.2 with c added to the specials). Moves on c with first block entry r: σ₃⁻²: c ↦ rcr; σ₃²: c ↦ (cr)c(cr)⁻¹ (asserted). Escapes (A), (B) (only when ℓ(x_c) ≤ 6), (C) (with c added to the group) as in Lemma 3.4.

| configuration | stabilizer C_W(w) ∩ C_W(u₀) | triple classes | ℓ(x_c) distribution | x_c pqC = good | classes of good triples | escaped (A/B/C) | undecided |
|---|---|---|---|---|---|---|---|
| (e)(II)+3780 | order 2 (= ±1) | 3780 | {4: 110, 6: 2077, 8: 1593} | 3569 | 1 | 0 / 26 / 0 | **185** (ℓ = 8, not pqC) |
| (e)(II)+2240 | order 2 (= ±1) | 2240 | {6: 880, 8: 1360} | 1980 | 1 | 0 / 0 / 0 | **260** (ℓ = 8, not pqC) |

So every (e)(II) Nielsen tuple whose pair class (in this normal position) is P₀ and whose triple class is not one of the undecided ones lies in the component of the two certified witnesses. The undecided triples have x_c elliptic and not quasi-Coxeter (no pair; the available first entries are the reflections of the unknown subgroup generated by the block).

**OPEN** for (e)(II): (1) *Stage 1* — that every (e)(II) component contains a tuple whose pair class is P₀ (or another analysed pair); (2) the undecided triples over P₀; (3) hence the component count and Corollary C. **Possible surviving components of (e)(II) are not excluded.**

---

## 5. Representatives and certificates (COMPUTED, `.out` P4)

**Representatives** (PROVED + COMPUTED). For each (e)(I)/(e)(III) problem a good pair (w, u₀) is found by a seeded search (u₀ = the anchor of §3); the tuple (S₁, S₂, f₀, (p₀,p₀)^k) (f₀ the deterministic reduced factorization of x, p₀ the first positive root) is scrambled by a seeded 40-letter positive braid. For (e)(II) the witnesses are (L₁, L₂, c, f(x_c)) with x_c elliptic quasi-Coxeter (good triples over P₀), scrambled likewise. The script asserts for every tuple: product 1, the class multiset of the configuration, generation of G″ (line closure + an odd coset), and GAP re-checks product 1. By Theorem 3.5 the (e)(I) and (e)(III) representatives lie in the unique component; the (e)(II) witnesses lie in the component of §4 (pair class P₀, good triples).

**Certificates.** GAP, with the AX-1 cocycle code copied verbatim (`H1par`, `applyword`, `certify`, …; row-vector convention, Theorem A covers U and U^∨): dim Z¹_par / B¹ / H¹_par = 14 / 8 / 6; Chevalley–Weil Hodge numbers (3,3) for every a ∈ (Z/24)^×; γ = T_A^{o_A} T_B^{o_B} (full twists of two overlapping blocks raised to the orders of the block products), asserted to fix the tuple; P₀ = x² − τx + 1 (four root-of-unity eigenvalues besides); σ(P₀) ≠ P₀; B2: 𝒩 = ∏_{a∈(Z/8)^×} a(R) of degree 16 factored by flint, no cyclotomic factor (in every case 𝒩 = R⁴ with R irreducible of degree 4); B1: τ = a + b√2 ∈ Q(√2) ⊂ R so σ(τ) = a − b√2 is real and B1 is in its valid scope (`at2` §2.4); "holds" = exactly one of |τ|, |σ(τ)| exceeds 2.

γ is written T_[i,j]^o T_[k,l]^p (full twists of the blocks of points i..j and k..l, raised to the orders of the block products); "braid-move" = number of seeded 40-letter scrambles applied by `certify` before a certificate was found (the printed `TUPLE` is the certified one). τ is read off P₀ = x² − τx + 1. 𝒩 has degree 16 and equals R⁴ with R irreducible of degree 4 in every row (B2 line: "distinct irreducible factors 1 [(4, 4)], cyclotomic 0"). `.out` lines 171–184 (B2), the `MON` lines of P4 (γ, P₀, σ(P₀)), and the `TUPLE` lines (exact tuples).

| configuration | GAP name | tuple | braid-move | γ | τ | σ(τ) | B2 | B1 |
|---|---|---|---|---|---|---|---|---|
| (e)(I) | cfg01 | 101 | 0 | T_[1,4]^4 T_[4,9]^8 | −16 − 12√2 | −16 + 12√2 | holds | holds |
| (e)(I) | cfg01 | 102 | 0 | T_[2,9]^8 T_[6,11]^24 | −22 + 12√2 | −22 − 12√2 | holds | n/a (both > 2) |
| (e)(II)+3780 | cfg02 | 201 | 0 | T_[2,4]^2 T_[4,9]^24 | −46 − 24√2 | −46 + 24√2 | holds | n/a (both > 2) |
| (e)(II)+3780 | cfg02 | 202 | 3 | T_[3,5]^24 T_[5,8]^8 | −2 − 2√2 | −2 + 2√2 | holds | holds |
| (e)(II)+2240 | cfg03 | 301 | 0 | T_[1,4]^9 T_[2,6]^8 | −10 + 6√2 | −10 − 6√2 | holds | holds |
| (e)(II)+2240 | cfg03 | 302 | 3 | T_[1,5]^8 T_[3,6]^8 | −8 + 7√2 | −8 − 7√2 | holds | holds |
| (e)(III) L₁+A (10 886 400, s=3) | cfg04 | 401 | 0 | T_[1,4]^24 T_[4,10]^24 | −52 + 36√2 | −52 − 36√2 | holds | holds |
| (e)(III) L₁+B (43 545 600, s=3) | cfg05 | 501 | 0 | T_[1,5]^24 T_[3,6]^2 | −16 − 9√2 | −16 + 9√2 | holds | n/a (both > 2) |
| (e)(III) L₁+C (14 515 200, s=3; 1/24) | cfg06 | 601 | 0 | T_[3,7]^8 T_[6,10]^24 | −4 + 3√2 | −4 − 3√2 | holds | holds |
| (e)(III) L₁+D (14 515 200, s=3; 5/24) | cfg07 | 701 | 0 | T_[1,2]^1 T_[2,4]^24 | −10 + 6√2 | −10 − 6√2 | holds | holds |
| (e)(III) L₂+A (10 886 400, s=1) | cfg08 | 801 | 0 | T_[1,4]^8 T_[2,5]^8 | −4 − 4√2 | −4 + 4√2 | holds | holds |
| (e)(III) L₂+B (43 545 600, s=1) | cfg09 | 901 | 2 | T_[2,5]^24 T_[5,9]^8 | −4 − 3√2 | −4 + 3√2 | holds | holds |
| (e)(III) L₂+C (14 515 200, s=1; 11/24) | cfg10 | 1001 | 1 | T_[1,7]^3 T_[6,10]^8 | −10 − 6√2 | −10 + 6√2 | holds | holds |
| (e)(III) L₂+D (14 515 200, s=1; 7/24) | cfg11 | 1101 | 0 | T_[2,8]^24 T_[4,10]^10 | −40 − 21√2 | −40 + 21√2 | holds | n/a (both > 2) |

(In row cfg07 the first block [1,2] has product 1, so T_[1,2]^1 fixes the tuple (it may still act on H¹_par); γ is a stabilizer braid and the certificate is computed for it as printed.)

**No representative failed**: no `NOCERT` line; every tuple on which a certificate was attempted is certified.

---

## 6. Assembly (Corollary C)

**Corollary C** (`at2` §3.5, from `an1` v2 §6): if every B_N-orbit on Ni(𝒞) contains a tuple satisfying the hypotheses of Theorem A, then no maximal (period dimension N − 3) descended source exists for (G″, U, 𝒞).

**Proposition AY** (PROVED; CONDITIONAL on (C1)–(C4)). Let K = Q(√−2), G″ = W(E₈)·μ₈, U its 8-dimensional representation over F = Q(ζ₈).
1. **(e)(I)** [L₁, L₂, R¹⁰]: there is no descended source of maximal period dimension 9. *Theorem 3.5 (one component) + the B2 certificates on two tuples of it.* The N′ = 12 divisor case (period dimension 8) is **not** claimed.
2. **(e)(III)**, each of the eight configurations: there is no descended source with period image of dimension ≥ 8 = N′ − 3 (rStation 115's (H3) level). *Theorem 3.5 + one B2 certificate per configuration.*
3. **(e)(II)**: nothing is claimed; Corollary C is **not** established (§4).

Conditions:
- (C1) Relevance: rStation 115 Thm 3 (CLAIMED, unrefereed) makes these the configurations of a descended reflection-type source over Q(√−2); the source definitions are those of rStation 75 v2 (CLAIMED).
- (C2) Theorem A and Corollary C in their repaired v2 form (blind review VALID after repairs R2–R7, conf 0.85; repairs not re-reviewed); B2 (VALID 0.95); B1 used only with τ ∈ Q(√2), within its corrected scope.
- (C3) The arguments of §3 (Lemmas 3.1–3.4, Theorem 3.5) are unreviewed; they use the CITED DL24 Lemma 2, Lemma 4 (= LR16 Cor. 1.4, a computer-assisted classification-based proof; a uniform proof [WY23] is reported by DL24, not fetched), Prop. 6 and Prop. 8 (1)⇔(2) (= [BGRW17, Thm 1.1] and [Weg17] as restated in DL24; the original papers were not fetched).
- (C4) The pair-graph computation (`.out` P2) is a single implementation; no independent reimplementation exists yet.

**Per-configuration status.**

| configuration | N′ | Hurwitz components | certified tuples (B2; B1) | what follows by Corollary C (CONDITIONAL on (C1)–(C4)) |
|---|---|---|---|---|
| (e)(I) [L₁, L₂, R¹⁰] | 12 | **exactly 1** (Thm 3.5) | 2 (both B2; B1 on 1) | no maximal (dim 9) descended source; divisor case not claimed |
| (e)(II) + (3780; 0₆,½₂) | 11 | **OPEN** (≥ 1; Stage 2 over P₀: 185 triple classes undecided) | 2 witnesses (B2; B1 on 1), same component | nothing (possible uncertified components) |
| (e)(II) + (2240; 0₆,⅓,⅔) | 11 | **OPEN** (≥ 1; Stage 2 over P₀: 260 triple classes undecided) | 2 witnesses (B2; B1 on 2), same component | nothing (possible uncertified components) |
| (e)(III) L₁ + (10 886 400, s=3) | 11 | **exactly 1** | 1 (B2; B1) | no source with period dimension ≥ 8 ((H3) level) |
| (e)(III) L₁ + (43 545 600, s=3) | 11 | **exactly 1** | 1 (B2; B1 n/a) | same |
| (e)(III) L₁ + (14 515 200, s=3; 1/24) | 11 | **exactly 1** | 1 (B2; B1) | same |
| (e)(III) L₁ + (14 515 200, s=3; 5/24) | 11 | **exactly 1** | 1 (B2; B1) | same |
| (e)(III) L₂ + (10 886 400, s=1) | 11 | **exactly 1** | 1 (B2; B1) | same |
| (e)(III) L₂ + (43 545 600, s=1) | 11 | **exactly 1** | 1 (B2; B1) | same |
| (e)(III) L₂ + (14 515 200, s=1; 11/24) | 11 | **exactly 1** | 1 (B2; B1) | same |
| (e)(III) L₂ + (14 515 200, s=1; 7/24) | 11 | **exactly 1** | 1 (B2; B1 n/a) | same |

**Status of the Q(√−2) list of rStation 115 Thm 3 (with AX-1).** (d) and (f) (AX-1) and now (e)(I), (e)(III) are excluded at the level of Theorem A, CONDITIONAL as above, with (d)(I) and (e)(I) only for maximal (period dimension 9) sources; **(e)(II) (two configurations) remains open.**

---

## 7. Question 4: a 5-ramified cover and the class [5]

**Question.** Can a cover B′ → B with a ramification index divisible by 5 carry (d) or (e) data and produce a descended discriminant class [5] (S(δ_K) = {2, 5})?

**Framework (ax2, quoted from `research/notes/ax2-q2-descent-discriminants.md`).** Theorem 6: S(δ_K) ⊂ {2} ∪ {q ≡ 5 mod 8 : q | |G|}; for (d), (e), 5 | |G″| | |G|, so 5 is never excluded by it. Proposition 5′ (CONDITIONAL on (C1) a G-stable O_{K,(5)}-lattice in V_K on which a rational multiple of h_V is unimodular, and (C2) no G-invariants mod 5): 5 ∈ S(δ_K) requires a V-local order divisible by 5, i.e. a ramification index of B′ → B divisible by 5 (the U-local orders divide 24).

**What is decided here.**
- **Q4.1 (COMPUTED, `.out` P5).** Reduce modulo a prime 𝔮 of F above 5 (residue field F₂₅, ζ₈ ↦ Z(25)³): the natural lattice of U is **absolutely irreducible** mod 𝔮 for (e) (W(E₈)·μ₈ on the E₈ lattice, dimension 8) and for (d) (G₃₁·μ₈ on Z[ζ₈, ½]⁴, dimension 4; |G₃₁·μ₈| = 92 160 rechecked). With the unimodular invariant forms (Cartan matrix, det 1; identity) this gives the U-level versions of (C1), (C2) at 𝔮, and (PROVED, as in ax2 Prop. 5) every G″-stable lattice of U_𝔮 is 𝔮^j·Λ.
- **Q4.2 (PROVED).** (C2) holds for the induced lattice. 5 is inert in K and splits in F/K (F has two primes above 5, of degree 2, and F_𝔮 = K₅), so V_K ⊗ K₅ ≅ V_F ⊗_F F_𝔮 = Ind_H^G U′_𝔮. With Λ′ := ψ⁻¹(Λ ⊗ O_𝔮) (ψ: U′_F ≅ U_F as in ax2 Lemma 2 step 5), M := Ind_H^G Λ′ is a G-stable O_{K₅}-lattice and (M/5M)^G ≅ (Λ′/𝔮Λ′)^H = (Λ/𝔮Λ)^{G″} = 0 (Frobenius reciprocity for induced modules).
- **Q4.3 (PROVED; reduction, not a decision).** (C1) for V is a Mackey condition. The K₅-Hermitian form h_V on V ⊗ K₅ is sesquilinear for θ = Frobenius at 𝔮 (ζ₈ ↦ ζ₈⁵, the extension of the conjugation of K that fixes 𝔮; complex conjugation ζ₈ ↦ ζ₈⁷ swaps the two primes above 5). Since V is absolutely irreducible, Hom_G(V^θ, V^∨) is one-dimensional, and by Mackey it is ⊕_{HgH} Hom_{H∩gHg⁻¹}(U′^θ, (U′^∨)^g), so exactly one double coset contributes. It is **not** H: a G″-invariant θ-sesquilinear form on U would need θ(χ_U(ζ₈^s w)) = χ_U((ζ₈^s w)⁻¹), i.e. ζ₈^{5s}tr(w) = ζ₈^{−s}tr(w), false for ζ₈·I (trace 8 for (e), 4 for (d)). Hence h_V pairs the summand U′ with a different summand gU′, and Ind Λ′ is self-dual up to a power of 5 **if** the reduction mod 𝔮 of U′ restricted to H ∩ gHg⁻¹ (acting through its image in G″) is still absolutely irreducible — for instance if that image is all of G″ (sufficient condition, PROVED). Whether it holds depends on (G, H, g), which Table 1 does not determine: (C1) is **OPEN** in general.
- **Q4.4 (PROVED, from ax2 Prop. 1 and Thm 4).** Nothing computed on the G″-cover X → B′ can decide Q4: res([5]) = 1, the F-side class δ_F is trivial on every component, and the certificates and component counts of §§3–5 are statements about B′ only. In particular the one-component results neither help nor hinder [5].
- **Q4.5 (OPEN).** Whether a cover B′ → B with a ramification index divisible by 5 exists with Table-1 data for (d) or (e) (the counts of ax2 Part 5, from CLAIMED rStation 75 inputs, allow degree n = 6 for N′ = 11 and n = 5 for N′ = 12), and whether at such a cover v₅(δ_K) can be odd. Under (C1) (e.g. under the sufficient condition of Q4.3) and (C2) (Q4.2), Proposition 5′ says a 5-divisible ramification index is *necessary* for [5]; sufficiency needs a local computation at the 5-ramified point (a local-factor law for Ind_H^G, ax2 backlog item 3), which is not attempted.

**Answer.** Not decided. Proved: the U-level lattice hypotheses at 5 hold for (d) and (e), (C2) holds for V, and (C1) reduces to the Mackey condition of Q4.3. Open: (C1) for the unknown (G, H), the existence of a 5-ramified cover with (d)/(e) data, and the 5-adic valuation of δ_K at such a cover.

---

## 8. What remains OPEN
1. **(e)(II), both configurations:** the component count; Stage 1 (reaching an analysed pair) and the 185 / 260 undecided triple classes over P₀ (§4). Possible surviving components are not excluded, so Corollary C is open for (e)(II).
2. The N′ = 12 divisor case of (e)(I) (non-goal).
3. Independent reimplementation of the pair-graph computation of §3 (single implementation, C4).
4. Question 4 beyond §7.
5. rStation 115 §6 in its Zariski-closure form (not decided; Theorem A needs only the weaker statement).

---

## 9. Reproduction manifest

Command (repository root): `python3 research/experiments/ay3-e-we8mu8-components.py > research/experiments/ay3-e-we8mu8-components.out`.
Dependencies: Python 3.9.6, numpy (integer arrays only), python-flint 0.6.0, GAP 4.14.0 (CTblLib not needed) at `~/opt/gap-4.14.0/gap` (override with environment variable `GAP`). Processes: the Python process plus at most two GAP certificate jobs running in parallel (≤ 3).

| item | value |
|---|---|
| script | `research/experiments/ay3-e-we8mu8-components.py`, sha256 `384ae7ee373896614c690a674c5ce9ae3fba2f4b9d1f8dd8a7a9f79bd9526fe3` |
| output | `research/experiments/ay3-e-we8mu8-components.out` (226 lines, last line `ALL ASSERTIONS PASSED`), sha256 `633908b7736e41b37b2fbe87cf9aecc56bd3e30642ba5e69315d607e094ddb31` |
| run A (committed `.out`) | `/usr/bin/time -p python3 research/experiments/ay3-e-we8mu8-components.py > research/experiments/ay3-e-we8mu8-components.out`: real 583.30 s, user 598.55 s |
| run B | `PYTHONHASHSEED=12345 /usr/bin/time -p python3 research/experiments/ay3-e-we8mu8-components.py > /tmp/ay-AY3/runB.out`: real 583.29 s, user 598.68 s |
| comparison | `cmp` of the two `.out` files: identical (same sha256) |
| stage timings (stderr, run A) | GAP class table 1.9 s; pair graph I done 82 s; III-A 184 s; III-B 378 s; III-C 477 s; III-D 577 s; the two GAP certificate jobs run in parallel throughout and end by 583 s |

Earlier development runs (same mathematics, without the sampled pair-identity assertions of Lemma 3.1(c)) gave the same P2 statistics; they are not committed.

**Exactness.** Permutations of the 240 roots as integer numpy arrays, integer matrices, python-flint fmpz/fmpq polynomials and matrices, GAP integers and cyclotomics. The only floating-point values are the stderr timings (`time.time()`). `grep -nE "float\(|math\.|numpy\.float|np\.float"` on the script returns nothing.
**Determinism.** `random.Random` with fixed seeds; GAP Mersenne twisters with fixed seeds; GAP class representatives and centralizer element lists are used only through invariants (keys, sizes, pqC verdicts) and sorted sets; all enumerations are sorted by canonical keys.

---

## 10. Sources

Fetched in this run (curl, 2026-12-22 03:37 UTC; text extracted with pypdf; files in `/tmp/ay-AY3/`):
- **[DL24]** T. Douvropoulos, J. B. Lewis, *Hurwitz orbits on reflection factorizations of parabolic quasi-Coxeter elements*, Electron. J. Combin. 31(1) (2024) #P1.27, https://www.combinatorics.org/ojs/index.php/eljc/article/download/v31i1p27/pdf (BIBLIOGRAPHY.bib `DouvropoulosLewisPQC`), sha256 `5c971d745fdbd5a053f832dfeb36c78b36809bfb8d0e293f3c1037a6cf3b0ef8`. Used: Conjecture 1, Lemma 2, Lemma 4, Definition 5, Proposition 6, Proposition 8, Theorem 18 (quoted in §2).
- **[LR16]** J. B. Lewis, V. Reiner, *Circuits and Hurwitz action in finite root systems*, arXiv:1603.05969v2, https://arxiv.org/pdf/1603.05969v2 (BIBLIOGRAPHY.bib `LewisReinerCircuits`), sha256 `a95dba74693389e8661684e6daadbf25ca323d6eb679f91563e924908c51a2a0`. Used: Theorem 1.1, Corollary 1.4, Definition 2.2 (quoted in §2).
- Not fetched (UNVERIFIED as citations; enter only through DL24's restatements): [BGRW17] Baumeister–Gobet–Roberts–Wegener, Thm 1.1; [Weg17] Prop. 2.4.11; [WY23] Wegener–Yahiatene.

Repository inputs (read, not edited): `research/notes/ax1-q2-descent-components.md` (§1 conventions, §2 Table 1, §4.1 L1–L4, §4.4), `research/experiments/ax1-q2-certificates.py` (lines 75–81 and 328–463 copied verbatim into the GAP part of the script), `research/notes/am3-q5-components.md` and `research/experiments/am3-q5-components.py` (node method), `research/notes/at2-proposition-am-standalone-v2.md` (Theorem A, B1 scope, B2, Corollary C), `research/notes/ax2-q2-descent-discriminants.md` (Theorem 6, Propositions 1, 3, 5, 5′, §8). rStation 115 v1 (CLAIMED) only through these notes.

---

## 11. Ideas for backlog

1. **(e)(II) Stage 1 via block-entry availability.** In (e)(II) any block entry can be moved next to L₂ unchanged (Lemma 3.1(a)); a criterion of type (C) with c added to the group might move every pair class to an analysed hub without enumerating the 10⁸ triples, if one can bound the possible c by orbit arguments. Worth a dedicated phase with a C or GAP kernel.
2. **Criterion D (elliptic non-quasi-Coxeter blocks).** For a node whose x is elliptic but not quasi-Coxeter, the available first entries are the reflections of the reflection subgroup R generated by the block, in which x is quasi-Coxeter (DL24 Prop. 7 applied in R). Enumerating the maximal-rank reflection subgroups R with x ∈ R (conjugates of D₈, A₈, E₇A₁, E₆A₂, A₄A₄ and their full-rank subsystems) would decide the 185 / 260 undecided triples of §4 and strengthen all escape arguments.
3. **Local certificate lemma.** For a braid γ supported on consecutive positions i..j, the non-unipotent part of ρ_T(γ) on H¹_par depends only on the sub-tuple (g_i, …, g_j) up to conjugation (the cocycle model splits as A ⊕ id with A preserving the boundary-value map; argued informally in this run, not written up, not used). A reviewed version would let one certify every component containing a given sub-tuple pattern without counting components — possibly the route to (e)(II).
4. **Independent reimplementation** of §3 (pair enumeration, good set, union-find, escape) in GAP or C, as was done for the Q(√−5) node data; the twin structure (φ: ζ₈ ↦ ζ₈³) and the coincidence of the III-C and III-D statistics are cheap consistency checks.
5. **Exact counts for (d).** G₃₁ is not a real reflection group, so LR16 and DL24 do not apply (AX-1 §4.3). The pair-graph and escape logic of §3 would carry over to G₃₁·μ₈ if a substitute for LR16 Cor. 1.4 (pair normal form of long blocks) were proved for G₃₁, e.g. computationally from AX-1's PF data; it could turn AX-1's upper bounds into exact counts.
6. **Question 4.** Decide the Mackey condition of §7 Q4.3 for the smallest group-theoretic candidates (G, H) with a 5-cycle in the action on G/H (degrees 5, 6), and write the local-factor law at a 5-ramified point.

---

## Orchestrator erratum (appended 2026-12-22, Phase AZ; text above unchanged)

The blind review `research/reviews/az1-e-we8mu8-blind.md` (AZ-1, packet only, with the independent reimplementation `research/experiments/az1-ay3-reimpl.py`) covered §§0–3, the (e)(I)/(e)(III) rows of §5 and §6 parts 1–2. It rates Lemma 3.2 VALID (0.95), Lemma 3.4 VALID (0.94), Theorem 3.5 VALID for (e)(I) and for each of the eight (e)(III) configurations (0.92 each), every canonical number of the §3.5 table reproduced exactly (0.98), a Theorem A certificate on each of the nine components on the referee's own tuples (0.96), and Proposition AY parts 1–2 VALID as CONDITIONAL statements (0.88). §4 ((e)(II)) and §7 were not reviewed. The corrections below supersede the text above.
1. **§3.4–§3.5, input (iii).** "Every pair class that is not good becomes certified by Lemma 3.4 within two rounds" is false for the procedure described in §3.4 (classes certified in a round are added to 𝒪 "for the next round", i.e. synchronous rounds): synchronous rounds need 4 (I), 3 (III-A), 3 (III-B), 2 (III-C) and 2 (III-D) rounds. A sequential ordered procedure (each certification usable at once) certifies every class in 2 passes. The A / B / C column of the §3.5 table depends on the procedure (it differs between the isomorphic problems III-C and III-D) and is not a mathematical invariant. Theorem 3.5 needs only that every non-good class is certified after finitely many well-founded steps; this holds for both procedures (0 classes uncertified). (Review §4.6, item 22: FALSE as literally described, immaterial, repairable.)
2. **§3.1(b)** is stated without proof; a proof is given in review §4.4 (the subgroup Q_T = {g : gTg⁻¹ ∈ B_N·T}, the full twist on strands 2..N, and moving each entry to position 1).
3. **§6, conditions.** (C3) should record that the proofs of LR16 Cor. 1.4 and of [BGRW17, Thm 1.1] for E₆–E₈ are computer-assisted, and that Wegener–Yahiatene (arXiv:2110.14581; J. Comb. Algebra 7 (2023)) give uniform proofs, for Weyl groups, of exactly the two statements used (their Thm 1.1 and Thm 1.4); [Weg17] (behind DL24 Prop. 6) remains unfetched. (C4) is met at the level of independent code, not of independent mathematics: the reimplementation re-executes the same proof architecture. Add (C5): correctness of GAP 4.14.0 and python-flint 0.6.0.
4. **§5.** The author's certified tuples were withheld from the review and remain unchecked by it (consistent, 0.80); the referee certified a tuple of its own on each of the nine components (B2 on all ten tuples, B1 on six).
5. **Remark** (review §4.4, PROVED with DL24 Cor. 9): criterion (A) cannot certify a class in the first round; it only lands in previously certified non-good classes. Harmless.

# AZ-1 blind review and independent reimplementation: Hurwitz components of the W(E₈)·μ₈ configurations (e)(I) and (e)(III), with Theorem A certificates

Referee and implementer: AZ-1 (phase AZ), 2026-12-22. Subject: `ay3-note.md` of the blind packet, §§0–3, the (e)(I)/(e)(III) rows of §5, and §6 parts 1–2. (e)(II) is out of scope; I did not review it or recompute anything for it.

Nothing in this review proves, or is evidence for, any case of the Hodge conjecture. The objects reviewed are counts of Hurwitz components and monodromy certificates. Through Corollary C they exclude, *conditionally*, certain hypothetical descended sources of Weil classes over K = Q(√−2). They say nothing about whether any Weil class is algebraic.

**Labels.** PROVED = argued in this file. COMPUTED = exact output of my committed script; I cite `.out` line numbers of `research/experiments/az1-ay3-reimpl.out`. CITED = a source I fetched in this run (URL, date and sha256 in Part 1). CLAIMED = unrefereed preprint. CONDITIONAL, OPEN, HEURISTIC and UNVERIFIED as usual. Note line numbers are packet line numbers of `ay3-note.md` (written "note l. N").

---

## Part 1. Packet, isolation, sources

**README.** `/tmp/az-packets/00-README.md`, sha256 `c7ade772ff26e341eaa8d2de7b0b7b10981c1048fe36ba821fe719585c311cc3`. I verified this hash. The other packet files:

| file | sha256 |
|---|---|
| ay3-note.md | `832b047fe07ec94d8961f81fa07fbd40a1256d6320a6719468d0d610e1af2677` |
| dl24-lr16-statements.md | `01a7693b53b93b4fc7027af7018dd44607b764db182826145a437316619639aa` |
| r115-excerpt.md | `b162662d12d4fffe599e688dea623345cbe542efc4c734a1823eabb306b979a3` |
| theoremA-propAM.md | `b2886d3951e9d35cb1b6e6522645e699078a7eef37e92b24c9c58a90036507cb` |

**Isolation statement.** I read only the five files in `/tmp/az-packets/`. Scratch work stayed in `/tmp/az-AZ1/`. I did not open, list or grep anything under `/Users/shizuku/Desktop/HoDeLab/`, and I used no git. My only actions in the repository were:
- `mkdir -p` of `research/experiments` and `research/reviews`;
- creating the three output files: the script, its `.out`, and this review.

I did not use sub-agents. I fetched nothing from rstation.ai, zenodo.org, hexagonmath.org or github.com/openai, and nothing about this project. The author's script and output were withheld from me and I did not reconstruct them.

**Web sources (CITED).** All four PDFs were fetched on 2026-12-22, between 14:19 and 14:33 UTC. I extracted their text myself with pypdf.

| source | URL | sha256 of the fetched PDF |
|---|---|---|
| [DL24] Douvropoulos–Lewis, Electron. J. Combin. 31(1) (2024) #P1.27 | https://www.combinatorics.org/ojs/index.php/eljc/article/download/v31i1p27/pdf | `5c971d745fdbd5a053f832dfeb36c78b36809bfb8d0e293f3c1037a6cf3b0ef8` (= packet) |
| [LR16] Lewis–Reiner, arXiv:1603.05969v2 | https://arxiv.org/pdf/1603.05969v2 | `a95dba74693389e8661684e6daadbf25ca323d6eb679f91563e924908c51a2a0` (= packet) |
| [BGRW17] Baumeister–Gobet–Roberts–Wegener, *On the Hurwitz action in finite Coxeter groups*, arXiv:1512.04764v1 (published J. Group Theory 20 (2017) 103–131) | https://arxiv.org/pdf/1512.04764v1 | `6c4dc4cd8b2a9aec474136a1b65bff3ef5a68a83f0c3665a758ebd7c66934b05` |
| [WY23] Wegener–Yahiatene, *Reflection factorizations and quasi-Coxeter elements*, arXiv:2110.14581v1 (published J. Comb. Algebra 7 (2023) 127–157) | https://arxiv.org/pdf/2110.14581 | `f3498b59739f954f757e63f5aa37eaed18824f56a7e5845b2a485ef8594f9626` |

I also ran one web search query, to find the arXiv number of [BGRW17].

**Quotation check.** `dl24-lr16-statements.md` has 13 quoted blocks with 138 lines. All 138 lines occur verbatim in my own extraction of the two PDFs, whose hashes equal the packet's (Part 4.2).

---

## Part 2. Reimplementation manifest

| item | value |
|---|---|
| script | `research/experiments/az1-ay3-reimpl.py`, sha256 `9b81769a822a13c9ca2395b87e88c258e403d14cceed400d234eac1d0657aa5c` |
| output | `research/experiments/az1-ay3-reimpl.out`, 513 lines, sha256 `17509aa032b68c75f2ac3a67ed43b3ccce50332c1d01cd32fefc2bc3d662eae4`; last line `ALL ASSERTIONS PASSED` (`.out` l. 513) |
| command | `python3 research/experiments/az1-ay3-reimpl.py > research/experiments/az1-ay3-reimpl.out`, run from the repository root |
| two runs | run 1: `PYTHONHASHSEED=1`, written to the `.out`. Run 2: `PYTHONHASHSEED=4242`, written to `/tmp/az-AZ1/final2.out`. `cmp` reports the files identical (both sha256 `17509aa0…eae4`). Both exit 0 |
| runtime | 695.5 s and 695.4 s wall (the two runs were concurrent). The P2 pair problems finish at about 467 s and P4 at about 695 s (stderr timings) |
| resources | peak memory footprint 2.72 GB per run (max RSS 2.51 GB). One Python process per run plus short GAP subprocesses, so at most 4 processes in total |
| exactness | Python integers, `fractions.Fraction`, python-flint `fmpz_poly`/`fmpq_poly` (factorization, cyclotomic polynomials), and GAP permutations, integers and rationals. numpy holds only integer or boolean arrays. I audited every `/` in the script: each acts on Fractions or GAP rationals. There is no float anywhere in the mathematics |
| tools | python3 3.9.6, numpy 2.0.2, python-flint 0.6.0, GAP 4.14.0 |

**Design: what is independent of the note.** I chose every data structure, canonical form and anchor myself.
- **Representation.** W(E₈) acts on the 240 roots in simple-root coordinates (Bourbaki Cartan matrix); elements are root permutations.
- **Enumerating C₈.** The class C₈ is enumerated by BFS under conjugation by the simple reflections. Its elements are stored in key order, where the key is the vector of images of the simple roots.
- **Anchors.** The anchors u₀ come from seeded random products of reflections. For (I) the anchor is the first C₈-element found.
- **Canonical form.** The canonical form of a pair class is the minimum key index in its C_W(u₀)-orbit, computed by label propagation with generators of C_W(u₀). The centralizer elements come from GAP and are sorted.
- **Per-pair data, computed exactly in batches with integer arrays:**
  - the characteristic polynomial, by Newton identities;
  - Φ_x, from the projector identity αᵀC·h(X)·α = h(1)|P₁α|², where charpoly = (t−1)^e·h and P₁ is the projector onto V^x;
  - simple systems of Φ_x⁺;
  - orbits on the 120 root lines.
- **pqC per pair class.** The class of x is looked up in a table of the 112 W-classes keyed by (charpoly, |Φ_x|). This key is asserted to separate all 112 classes (`.out` l. 4). pqC is decided per class by one reduced factorization plus a closure test. For every class, a second reduced factorization and a random conjugate are asserted to give the same answer (P0).
- **Escape criteria (Lemma 3.4).** Applied in synchronous rounds. A sequential variant is also printed.
- **Independent cross-check of the counts.** The pair-class counts are recomputed by a GAP Burnside count, class by class, using only the two centralizers (P3).
- **Certificates.** H¹_par over Q(ζ₈) uses my own Q(ζ₈) arithmetic: cocycles are pulled back along the free-group automorphisms of the Hurwitz moves, for both σ_i and σ_i⁻¹. Representative tuples come from seeded random pair classes, a Carter factorization, seeded pairs and a 60-letter random braid scramble.

The proof architecture of the note (node lemma, moves, escape criteria) is reused, because checking it is the purpose of the review. My code therefore re-executes the same argument; it is not an alternative proof.

---

## Part 3. Per-item verdict table

| # | item | verdict | conf. | note lines |
|---|---|---|---|---|
| 1 | G″ = ⟨W, ζ₈⟩; every element is uniquely ζ₈^s·w, s ∈ {0,1,2,3}; G″-class = (W-class, s) | VALID | 0.99 | 33 |
| 2 | the reflections of G″ are exactly the 120 reflections of W | VALID | 0.99 | 57 |
| 3 | class data of the nine in-scope configurations (sizes, centralizers, cosets, spectra from charpolys, rank sum 22) against Table 1 | VALID | 0.98 | 35–51; r115 Table 1 rows |
| 4 | twin automorphism φ: ζ₈^s w ↦ ζ₈^{3s} w, mapping L₁+X onto L₂+X B₁₁-equivariantly | VALID | 0.98 | 51, 148 |
| 5 | parity, so m − ℓ(x) ≥ 2 | VALID | 0.99 | 55–57 |
| 6 | pair classes = C_W(u₀)-orbits on C₈; BFS justification; counts 39 248 / 113 688 / 453 648 / 151 584 / 151 584 | VALID | 0.99 | 26, 59, 134 |
| 7 | ℓ(x) distributions | VALID | 0.99 | 57 |
| 8 | hypotheses of DL24 / LR16 hold for W(E₈) | VALID | 0.97 | 80 |
| 9 | quotations of DL24 / LR16 | VALID (verbatim up to typesetting) | 0.98 | 65–78, 253–255 |
| 10 | pqC test exact (via DL24 Prop. 6); 67 of 112 pqC; 30 elliptic, 9 quasi-Coxeter; C₈ not pqC | VALID | 0.97 | 14, 82 |
| 11 | §2.1: DL24 Thm 18 alone does not settle (e)(I); 27 % (10 756) of the (I) pair classes have x not pqC | VALID | 0.92 | 15, 84–87 |
| 12 | Lemma 3.1(a) normal position; (c) pairs pass entries, and the twist of (g,p,p) conjugates the pair by g | VALID | 0.98 | 95, 97 |
| 13 | Lemma 3.1(b): conjugates of a generating tuple lie in its B_N-orbit | VALID (the note gives no proof; Part 4.4 supplies one) | 0.97 | 96 |
| 14 | Lemma 3.2 (1)–(3), the good-pair node lemma | VALID (CONDITIONAL on the CITED DL24 Lemma 4, Prop. 6, Prop. 8) | 0.95 | 100–107 |
| 15 | move formulas m, p, q (§3.3) | VALID | 0.99 | 110–116 |
| 16 | Lemma 3.4 (A) | VALID | 0.95 | 122, 126 |
| 17 | Lemma 3.4 (B), including x not pqC | VALID | 0.95 | 123, 126 |
| 18 | Lemma 3.4 (C), including its generation argument | VALID | 0.96 | 124, 126 |
| 19 | hidden assumptions: braid action vs. the two special points (normal position, anchoring, canonical form, ±1, completeness of moves, order of specials, choice of u₀) | VALID (no hidden gap found) | 0.92 | 55, 59, 119, 128, 146 |
| 20 | Theorem 3.5: proof structure and induction | VALID | 0.93 | 131–146 |
| 21 | Table 3.5, canonical columns (pair classes, x pqC, ⟨w,u₀⟩ transitive, good (needing W_x), good–good edges, 1 good class, not good, not escaped = 0), all five problems | VALID: every number reproduced exactly | 0.98 | 138–144 |
| 22 | (iii) "certified within two rounds", with rounds as described in l. 128 ("added to 𝒪 for the next round"), and the A/B/C column | FALSE as literally described, but immaterial: with synchronous rounds (I) needs 4 rounds, III-A 3, III-B 3, III-C/D 2. The A/B/C split is order-dependent and matches a sequential procedure. GAP, repairable (wording/procedure) | 0.90 | 128, 136, 140–144 |
| 23 | sharing one W-level computation between twins L₁+X and L₂+X | VALID | 0.97 | 51, 148 |
| 24 | §3.6 generation | VALID | 0.97 | 151 |
| 25 | §5: the author's own certified tuples (101, 102, 401 … 1101) | UNVERIFIED: tuples withheld. Internally consistent: the B1 labels agree with τ, σ(τ) in all 10 in-scope rows, and 𝒩 = R⁴ follows from τ ∈ Q(√2) | 0.80 (consistency only) | 174–199 |
| 26 | every in-scope component carries a Theorem A certificate | VALID: independently established on my own tuples (2 for (I), 1 for each (III) configuration; all B2, B1 on six of the ten) | 0.96 | 19, 222–232 |
| 27 | Proposition AY part 1 ((e)(I), maximal period dimension 9 only) | VALID as a CONDITIONAL statement; scope correct | 0.88 | 208, 222 |
| 28 | Proposition AY part 2 ((e)(III), (H3) level = maximal for N = 11) | VALID as a CONDITIONAL statement; scope correct | 0.88 | 209, 225–232 |
| 29 | condition list (C1)–(C4) | VALID but incomplete: (C3) should record the computer-assisted parts of the cited proofs and their uniform replacements. (C4) is now met at the level of independent code, not independent mathematics. Software trust should be listed | 0.85 | 212–216 |

---

## Part 4. Detailed findings

### 4.1 Setting (README item 1)

**Structure of G″ (PROVED).** ζ₈⁴ = −1 ∈ W, so G″ = (W × ⟨ζ₈⟩)/⟨(−1, ζ₈⁴)⟩ and |G″| = 4|W|. Every element is ζ₈^s w with s ∈ {0,…,3} and w unique. Scalars are central, so ζ₈^s w and ζ₈^{s′} w′ are conjugate iff s = s′ and w ~_W w′.

**Reflections of G″ (PROVED + COMPUTED).** The note's argument (l. 57) is correct.
- If ζ₈^s w has eigenvalue 1 with multiplicity 7, then w has eigenvalue ζ₈^{−s} with multiplicity 7.
- For s odd, the Galois conjugates of ζ₈^{−s} would each need multiplicity 7 in a rational degree-8 polynomial: impossible. The case s = 2 is impossible in the same way (±i).
- Hence s = 0, and w is an orthogonal element with a fixed hyperplane, i.e. a reflection.

COMPUTED: over all 112 × 4 classes (W-class, s), the only rank-one class is (reflections, 0) (`.out` l. 131).

**Class data (COMPUTED, `.out` l. 121–140).**
- C₈ is the *unique* W-class with charpoly (x⁴+1)²: size 3 628 800, |C_W| = 192, ℓ = 8, not pqC (l. 121).
- A and B both have charpoly x⁸ − 1: sizes 10 886 400 and 43 545 600, |C_W| = 64 and 16 (l. 122–123). (Incidentally, A is not pqC and B is.)
- C = (x−1)(x+1)(x⁴+1)(x²+x+1) and D = (x−1)(x+1)(x⁴+1)(x²−x+1) are unique classes of size 14 515 200 with |C_W| = 48 (l. 124–125).
- The spectra of the 18 specials were recomputed from the cyclotomic factorization of the charpoly, shifted by s/8, and asserted equal to the note's table (l. 39, 42–49) and to the r115 Table 1 rows [21,1]/[21,3] and [91|92|109|110, 1|3] (l. 132–140).
- Each configuration has rank sum 6 + 6 + 10 = 22 or 6 + 7 + 9 = 22.
- The Chevalley–Weil numbers (Σ frac(aμ) − 8, Σ_{μ≠0}(1 − frac(aμ)) − 8) = (3,3) for every a ∈ (Z/24)^× (l. 132–140).
- Also COMPUTED: −C₈ = C₈, −A = A, −B = B, −C = D, −D = C (l. 126–130).

**Twin automorphism (PROVED).** φ is entrywise Galois conjugation ζ₈ ↦ ζ₈³ on the matrices of U. It is well defined because W is rational and ζ₈^{3·4} = ζ₈⁴ = −1. It is a group automorphism, so it commutes with the Hurwitz action and preserves product one and generation. It sends (C₈,1) ↔ (C₈,3) and (X,3) ↦ (X,9 mod 8 = 1), (X,1) ↦ (X,3), and fixes the reflections (l. 141). Hence Ni(L₁+X) → Ni(L₂+X) is a B₁₁-equivariant bijection, and component counts agree. Moreover U∘φ = U^σ, so by Lemma 4.1 of `theoremA-propAM.md` the monodromy spectra of φ(T) are the σ-conjugates of those of T. Test B2 is symmetric under exchanging P₀ and σ(P₀) (σ² = id on Q(ζ₈)), so a certificate on T gives one on φ(T).

**Parity (PROVED + COMPUTED).** det x = (−1)^m because x is a product of m reflections; det x = (−1)^{ℓ(x)} because ℓ(x) reflections suffice. Hence ℓ(x) ≡ m (mod 2). Since ℓ(x) ≤ 8, m − ℓ(x) ≥ 2 for m = 10 and for m = 9. Asserted for every pair class of every problem (l. 147, 169, 190, 211, 231).

**Pair classes (PROVED + COMPUTED).** The note's BFS justification (l. 59) is correct: if w′ = cwc⁻¹ with c ∈ C_W(u₀), then rw′r = c(r′wr′)c⁻¹ with r′ = c⁻¹rc.

My enumeration is different: I enumerate all of C₈ (3 628 800 elements, l. 144) and label C_W(u₀)-orbits. The counts are 39 248, 113 688, 453 648, 151 584 and 151 584 (l. 146, 168, 189, 210, 230), each with Σ orbit sizes = |C₈|. Each count is confirmed by an independent GAP Burnside sum (1/|C|)Σ_{c∈C}|C₈ ∩ C_W(c)| (l. 251–255). That sum uses |C₈ ∩ C_W(c)| = |C₈|·|C_W(w₀) ∩ c^W| / |c^W| and does not touch the enumeration. The note's lower bound 37 800 for (I) is l. 146.

**ℓ(x) distributions (COMPUTED).** All match the note (l. 147, 169, 190, 211, 231; comparison lines "MATCH").

### 4.2 Sources, hypotheses, pqC (README item 2)

**Hypotheses (PROVED).** W(E₈) is a finite Coxeter (Weyl) group acting on R⁸ with no nonzero fixed vector, so DL24 (finite Coxeter groups) and LR16 Def. 2.2 (finite real reflection group, no fixed vector) apply. Each block is a factorization *in W* into reflections of W (item 2). DL24 Lemma 4 needs N > k, which holds because m − ℓ(x) ≥ 2.

**Quotations (CITED).** The packet's 138 quoted lines occur verbatim in my extraction of the fetched PDFs. The note's quotations (l. 66–78) agree with them up to typesetting (sub/superscripts, ligatures, elision of the hypothesis sentence before "Then …" in Lemma 2 and Lemma 4). DL24's Lemma 4 statement reads "𝓁red_W(w) = k" with w for g, a typo in DL24 that the note's quote omits. No quotation is distorted.

**Additional primary checks (CITED, beyond the packet).**
- [BGRW17] arXiv v1, Thm 1.1: "Let (W,T) be a finite, dual Coxeter system of rank n and let w ∈ W. The Hurwitz action on Red_T(w) is transitive if and only if w is a parabolic quasi-Coxeter element for (W,T)." This is DL24 Prop. 8 (1)⇔(2). BGRW17 states that for types E₆, E₇, E₈ "we first check by computer that every reflection occurs in the Hurwitz orbit of every reduced decomposition of a quasi-Coxeter element", so this citation is computer-assisted for E₈.
- [WY23] arXiv v1 gives *uniform* proofs of
  - Thm 1.1 (the Lewis–Reiner normal form = DL24 Lemma 4 = LR16 Cor. 1.4, with the pairs placed after the reduced part), and
  - Thm 1.4: "Let W be a Weyl group and w ∈ W be a parabolic quasi-Coxeter element. Then the Hurwitz action is transitive on the set of reduced reflection factorizations of w."
- The note uses only the direction pqC ⇒ transitive of Prop. 8 (in Lemma 3.2(1) and Lemma 3.4(A)). For W(E₈), therefore, both computer-assisted citations have a published uniform replacement.
- DL24 Prop. 6 rests on [Weg17] (a thesis I did not fetch; UNVERIFIED as a citation) plus [BGRW17].

**pqC test (PROVED + COMPUTED).** By definition, g is pqC iff some reduced factorization generates a parabolic subgroup. By DL24 Prop. 6, for pqC g *every* reduced factorization generates W_g. So "one reduced factorization generates W_g" is an exact test.

My implementation: the closure of the factor roots under the factor reflections is the root set of the generated reflection subgroup, compared with Φ_g = roots ⊥ V^g. I justify the closure step as follows: every reflection of a reflection subgroup is conjugate in it to one of any reflection generating set, since the abelianisation separates reflection classes.

For each of the 112 classes, three variants agree: first-root Carter factorization, last-root Carter factorization, and a random conjugate (asserted in P0). COMPUTED: 67 of 112 classes pqC, 30 elliptic, 9 quasi-Coxeter, C₈ not pqC (`.out` l. 118, 121; per-class list l. 6–117, with C₈ at l. 97). Sampled pair classes agree between the batched computation and the direct per-element computation (l. 149, 171, 192, 213, 233).

### 4.3 §2.1: DL24 Theorem 18 alone (README item 3) — VALID

Theorem 18 classifies Hurwitz orbits of reflection factorizations of a *fixed* pqC element g of a Coxeter group, under the braid group of the factorization only. In Ni(𝒞) for G″ the following hold:
- the braid group B_N also moves the two specials, which are not reflections; and G″ is not a Coxeter group;
- every σ involving a special changes the pair and hence x, so orbits of the full B_N are not unions of the B_m-orbits over a fixed x;
- 10 756 of the 39 248 (I) pair classes (27.4 %) have x not pqC (39 248 − 28 492, l. 148), where Theorem 18 is silent.

So Theorem 18 does not settle (e)(I) by itself. The note correctly replaces it by its ingredients.

### 4.4 Braid lemmas, Lemma 3.2, moves, Lemma 3.4 (README item 4)

**3.1(a) (VALID).** σ_j⁻¹(…, c, d, …) = (…, d, d⁻¹cd, …) moves d left unchanged and conjugates only the entry it passes. This also covers moving one block entry to the front of the block without touching the pair.

**3.1(b) (VALID; proof supplied, PROVED).** The note states this without proof. Let T have product 1 and generate G″, and put Q_T = {g : gTg⁻¹ ∈ B_N·T}.
1. B_N commutes with simultaneous conjugation, so Q_T is a subgroup and Q_{βT} = Q_T.
2. The full twist of strands 2..N conjugates entries 2..N by their product g₂⋯g_N = g₁⁻¹, up to orientation. It also fixes g₁, which equals its own conjugate by g₁. Hence g₁^{±1} ∈ Q_T.
3. By (a), every entry can be moved to position 1 unchanged, so every entry lies in Q_T, and Q_T ⊇ ⟨T⟩ = G″.

COMPUTED: on all ten P4 tuples, the full twist of points 2..N was asserted to equal simultaneous conjugation by g₁^{±1}.

**3.1(c) (VALID, COMPUTED).** On each P4 tuple, before scrambling, I asserted for (g, p, p) with g = S₁ that σ₁⁻¹σ₂⁻¹ gives (p, p, g), and that the full twist (σ₁σ₂)³ gives (g, gpg⁻¹, gpg⁻¹).

**Lemma 3.2 (VALID, CONDITIONAL on DL24 Lemma 4, Prop. 6, Prop. 8 (1)⇒(2)).** Step by step:
- (i) DL24 Lemma 4 applies to the block. The braids are on the block positions; m > ℓ(x) and m − ℓ(x) is even. It gives (p₁,p₁,…,p_k,p_k,f) with k ≥ 1.
- (ii) Prop. 6 gives ⟨f⟩ = W_x, because x is pqC.
- (iii) Each pair can be conjugated, by 3.1(c), by w (via S₁, scalars being central), by u₀ (via S₂) and by each f_j, all of which stay unchanged. So it can be conjugated by any word in these, i.e. by H_P. Transitivity of H_P on the 120 reflections then makes all p_i equal to one p₀.
- (iv) The pairs pass f unchanged.
- (v) Prop. 8 (pqC ⇒ transitive) moves f to any fixed reduced factorization f₀, using braids on f's positions only.
- (vi) Generation: the tuple contains p₀ and its conjugates under w, u₀ and W_x, hence all 120 reflections, hence W, hence ζ₈^{s₁} with s₁ odd.
- (vii) For claim (3), take p₀ = r and move one pair (r, r) to the front.

Claim (1) concerns the fixed representative pair, so it needs no anchoring. Extending it to the whole pair class uses 3.1(b), and the generation needed there is supplied by (2). I found no gap.

**Moves §3.3 (VALID, PROVED + COMPUTED).** Convention σ(a,b) = (aba⁻¹, a).
- m = σ₂⁻²: (S₂, r) ↦ (rS₂r, ·). Anchoring by r gives w ↦ rwr.
- p = σ₂²: S₂ ↦ (S₂r)S₂(S₂r)⁻¹. Anchoring by (u₀r)⁻¹ gives w ↦ (u₀r)⁻¹w(u₀r).
- q = σ₂⁻¹σ₁²σ₂⁻¹: S₁ ↦ (S₁r)S₁(S₁r)⁻¹ and S₂ ↦ rS₂r. Anchoring by r gives w ↦ (rwr)w(rwr)⁻¹.

COMPUTED: for 30 random (class, r) per problem and each of the three words, the braid word was applied to (S₁,S₂,r,r). I asserted that:
- the product is preserved and entries 3 and 4 are reflections;
- the anchored S₂ equals S₂ and the s-value of S₁ is unchanged;
- the W-part equals the table formula and its pair class equals my move table (l. 150, 172, 193, 214, 234).

**Lemma 3.4 (VALID).**
- **(A)** Lemma 4 and Prop. 8 give a block (f′, pairs) with f′ *any* reduced factorization of x. r ∈ W_x ⇔ r ≤_T x (DL24 Lemma 2), and r ≤_T x means ℓ(r) + ℓ(rx) = ℓ(x), so r followed by a reduced factorization of rx is reduced and starts with r.
- **(B)** The pair from Lemma 4 sits at the front. It can be conjugated by w and u₀, and also by W_x when x is pqC (Prop. 6). If x is not pqC, the note conservatively uses only ⟨w, u₀⟩. Both are correct.
- **(C)** If some block entry is not in Bad(v), move it to the front with the pair unchanged (3.1(a)). Otherwise ⟨T⟩ ⊆ μ₈·⟨w,u₀,Bad(v)⟩ =: μ₈H. If H is intransitive on reflections, so is ⟨−1⟩H, because −1 acts trivially by conjugation. Hence ⟨−1⟩H ≠ W, so μ₈H ⊉ W and T does not generate.
- **Representative choice.** All three criteria are invariant under changing the representative w ↦ cwc⁻¹ with c ∈ C_W(u₀): the moves transform equivariantly with r ↦ c⁻¹rc, which uses that c commutes with u₀ for move p. So certification is a property of the class.

**Structural remark (PROVED; CITED DL24 Cor. 9 from my fetched PDF, p. 7).** For a non-good class v with x pqC (so H_P is intransitive), no reflection r ∈ W_x escapes *directly into a good class*. Proof:
1. In the tuple (S₁, S₂, f, pairs) with f starting with r, the moves touch positions 1–3 only. So the first ℓ+2 entries keep generating a subgroup of μ₈H_P.
2. The new x′ = r′f₂⋯f_ℓ lies in the reflection subgroup W′ = ⟨r′, f₂, …, f_ℓ⟩ ≤ ⟨H_P, −1⟩.
3. If x′ is pqC, then DL24 Cor. 9 ("if W′ ≤ W is any reflection subgroup that contains g, then W_g ≤ W′") gives W_{x′} ≤ W′. The anchoring conjugator (r or (u₀r)⁻¹) lies in H_P. So H_{P′} ≤ ⟨H_P, −1⟩ is intransitive. If x′ is not pqC, the new class is not good either.

COMPUTED consistency: criterion (A) certifies 0 classes in round 1 of every problem (l. 152, 174, 195, 216, 236). (A) only ever lands in previously certified non-good classes. This is harmless.

### 4.5 Hidden assumptions on the braid action and the two special points (README item 5) — no gap found

- **Normal position.** By 3.1(a), any Nielsen tuple can be braided to (S₁, S₂, block) with the C₈-point first and the second special next. Passing entries are conjugated reflections, so they stay reflections, and the class multiset is preserved. In (I) the two specials are distinguished by s (1 vs 3), which is a braid invariant.
- **Anchoring.** Anchoring needs 3.1(b), hence generation. It is only ever applied to Nielsen tuples (generating by definition) or to tuples produced from them by braids (generation is a braid invariant). Lemma 3.2(1) works with a fixed pair and needs no anchoring.
- **Canonical form and ±1.** −1 ∈ C_W(u₀) acts trivially on C₈. The orbits are C_W(u₀)/{±1}-orbits, the enumeration is complete (Σ orbit sizes = |C₈|), and the count is confirmed by Burnside (l. 251–255). Orbit sizes divide |C_W(u₀)|/2 (asserted).
- **Do m, p, q capture every way B_N changes the pair class?** They need not. The argument is one-sided: it shows every Nielsen tuple is connected to the one orbit 𝔒 that contains all good nodes. Completeness of the moves would matter only for proving that there are *several* orbits.
- **Good–good edges plus the escape induction.** (ii) puts all good nodes in one orbit 𝔒. Every Nielsen tuple has a normal position whose pair class is good, or is certified at some finite step of a well-founded induction; every certification uses only classes certified earlier. This holds equally for synchronous rounds and for sequential processing.
- **Order of specials and choice of u₀.** Any normal position may be used; conjugate anchors give isomorphic problems. My anchors were chosen independently of the author's, and every canonical number coincides (P2 "MATCH" lines). III-C and III-D are isomorphic via (w, u₀) ↦ (−w, −u₀), since D = −C and C₈ = −C₈: x is unchanged and the moves and criteria commute with negation. My canonical computation gives identical data for both, including the per-round splits (l. 249).
- **Twins.** Every ingredient of §3 depends only on the W-parts and on s₁ + s₂ = 4: x = −(wu₀)⁻¹, the moves, H_P, Φ_x, pqC, and the generation step (both twins have an odd s). Sharing the W-level computation is therefore legitimate. Item 4 gives the same conclusion abstractly.

### 4.6 Theorem 3.5 and its table (README item 6)

**Canonical columns (COMPUTED, all MATCH).**

| problem | pair classes | x pqC | ⟨w,u₀⟩ trans. | good (needing W_x) | good–good edges | good classes | not good | not certified | `.out` lines |
|---|---|---|---|---|---|---|---|---|---|
| I | 39 248 | 28 492 | 34 064 | 27 008 (1451) | 5 031 924 | 1 | 12 240 | 0 | 146–166 |
| III-A | 113 688 | 101 630 | 99 776 | 93 460 (1316) | 19 703 716 | 1 | 20 228 | 0 | 168–187 |
| III-B | 453 648 | 408 616 | 440 464 | 402 068 (2474) | 87 971 624 | 1 | 51 580 | 0 | 189–208 |
| III-C | 151 584 | 136 154 | 147 456 | 133 990 (528) | 29 272 620 | 1 | 17 594 | 0 | 210–228 |
| III-D | 151 584 | 136 154 | 147 456 | 133 990 (528) | 29 272 620 | 1 | 17 594 | 0 | 230–248 |

"Good–good edges" is the number of triples (good class, r ∈ 120, move ∈ {m,p}) whose target class is good, counted with multiplicity. This count does not depend on representatives, and it matches the note exactly. One good class: every good class is reached from one good class along m- and p-edges (l. 151, 173, 194, 215, 235).

**Escape rounds: finding.** Note l. 128 says certified classes are "added to 𝒪 for the next round", i.e. synchronous rounds, and (iii) says "within two rounds".
- With synchronous rounds my canonical computation needs 4 rounds for (I) (l. 152–156), 3 for III-A (l. 174–177), 3 for III-B (l. 195–198), and 2 for III-C and III-D (l. 216–218, 236–238). The splits differ strongly from the note's (l. 165, 186, 207, 227, 247).
- A sequential variant (each certification immediately usable, increasing class index) certifies everything in **2 passes** for all five problems. It reproduces the note's split closely:

| problem | my sequential A/B/C | note |
|---|---|---|
| I | 1462 / 10 705 / 73 (l. 166) | 1465 / 10 696 / 79 |
| III-A | 8115 / 12 015 / 98 (l. 187) | 8126 / 12 015 / 87 |
| III-B | 6524 / 45 023 / 33 (l. 208) | 6533 / 45 026 / 21 |
| III-C | 2141 / 15 419 / 34 (l. 228) | 2156 / 15 415 / 23 |
| III-D | 2144 / 15 422 / 28 (l. 248) | 2147 / 15 406 / 41 |

- The note itself gives different splits for III-C and III-D, although the two problems are isomorphic (l. 249). This confirms that the author's procedure is order-dependent.

Conclusion:
- "(iii) within two rounds" is **FALSE as literally described** (synchronous rounds) for I, III-A and III-B. It is true for a sequential procedure and immaterial to the theorem: Theorem 3.5 needs only that every non-good class is certified after finitely many well-founded steps, and that holds in both procedures (not certified: 0, l. 156, 177, 198, 218, 238 and the sequential lines).
- Repair: state the procedure (sequential, ordered) or replace "two rounds" by "finitely many rounds (synchronous: 4/3/3/2/2)". The A/B/C column is not a mathematical claim; I recommend labelling it procedure-dependent.

**Theorem 3.5 (VALID).** The proof (l. 146) is correct given (i)–(iii), Lemmas 3.1–3.4 and the cited results. Inputs (i)–(iii) are reproduced by independent code (above; (iii) in the corrected form). Ni(𝒞) ≠ ∅ also follows from my own tuples (P4).

### 4.7 Certificates (README item 7)

**The author's tuples (UNVERIFIED).** They are withheld, so their certificates cannot be checked. What can be checked:
- **B1 labels.** In all 10 in-scope rows the label "holds" / "n/a" is exactly "one / both of |τ|, |σ(τ)| exceed 2", by exact sign arithmetic in Q(√2) (`.out` l. 512). For example, 401: τ = −52 + 36√2 ≈ −1.09 and σ(τ) ≈ −102.9, so B1 holds. 501: −28.7 and −3.27, so n/a.
- **𝒩 = R⁴ (PROVED).** This is forced when P₀ = x² − τx + 1 with τ ∈ Q(√2). With roots λ^{±1} and μ^{±1}, R = (x² − (μ/λ + λ/μ)x + 1)(x² − (μλ + 1/(μλ))x + 1). The two middle coefficients have sum τσ(τ) ∈ Q and product τ² + σ(τ)² − 4 ∈ Q, so R ∈ Q[x] and 𝒩 = R⁴.
- **(H-b) with both |τ|, |σ(τ)| > 2 (PROVED).** Then λ and μ are real, and μ/λ is a root of unity only if σ(τ) = ±τ, which is excluded because a, b ≠ 0 in every row.

**My own certificates (COMPUTED).** I used ten tuples, all constructed by my code. For each tuple, `.out` asserts:
- product 1, class multiset equal to the configuration, generation of G″ by line closure plus an odd coset;
- Z¹_par / B¹ / H¹_par = 14 / 8 / 6 over Q(ζ₈), computed by my own cocycle code;
- Chevalley–Weil (3,3) for all a ∈ (Z/24)^×;
- that the stabilizer braid γ fixes the tuple;
- P₀ ≠ 1, the remaining factor having only root-of-unity roots, P₀ having none, and σ(P₀) ≠ P₀;
- 𝒩 = ∏_{κ ∈ Gal(Q(ζ₈)/Q)} κ(R) factored over Q by flint, with no cyclotomic factor (B2).

| configuration | tuple / `.out` | γ (B2) | B1 |
|---|---|---|---|
| (e)(I) | 1, l. 257–280 | T_[2,7]^20 T_[4,11]^10 (l. 273) | P₀ not of the form x² − τx + 1 |
| (e)(I) | 2, l. 281–304 | T_[2,5]^30 T_[3,11]^10 (l. 297) | not of that form |
| L₁+A | l. 305–333 | T_[4,7]^18 T_[5,10]^12 (l. 320) | holds with a second γ, τ = −6 + 4√2 (l. 327–333) |
| L₁+B | l. 334–356 | T_[6,7]^8 T_[7,10]^14 (l. 349) | not found among 300 candidates; not needed |
| L₁+C | l. 357–385 | T_[4,10]^18 T_[5,11]^8 (l. 372) | holds, τ = 6 − 4√2 (l. 379–385) |
| L₁+D | l. 386–414 | T_[2,5]^6 T_[3,6]^8, τ = −12 − 7√2, B1 n/a (l. 401–407) | holds with a second γ, τ = −6 + 4√2 (l. 408–414) |
| L₂+A | l. 415–436 | T_[1,4]^6 T_[2,8]^8, τ = −4 + 3√2 (l. 430–436) | holds |
| L₂+B | l. 437–465 | T_[3,8]^12 T_[6,10]^8 (l. 452) | holds, τ = −2 − 2√2 (l. 459–465) |
| L₂+C | l. 466–488 | product of two conjugated block twists (l. 481) | not found among 607 candidates; not needed |
| L₂+D | l. 489–510 | T_[3,5]^10 T_[4,9]^8, τ = −8 − 5√2 (l. 504–510) | holds |

Summary line: l. 511. B1 is applied only when τ ∈ Q(√2), so σ(τ) is real; this is its corrected scope in `theoremA-propAM.md` §2.4. Each B1 verdict above is computed by exact sign arithmetic.

**Theorem 3.5 plus one certificate per configuration gives:** every B_N-orbit (component) of Ni(𝒞) carries a tuple satisfying Theorem A, for (e)(I) and for each of the eight (e)(III) configurations. This is established independently of the author's withheld certificates.

**Observation during development (HEURISTIC; from scratch runs, not part of the committed output).** For the L₂+C tuple of l. 466–479:
- none of the 495 two-block products T_A^{o_A}T_B^{o_B} and none of 3000 seeded three-block products gave a B2 certificate;
- in a sample of 142 two-block products, all eigenvalues were roots of unity;
- products of conjugated twists β·T_A^{o}·β⁻¹ did give certificates, at a rate of about 2 % (9 of 500). A σ-twin comparison tuple gave about 8 % (41 of 500).

The committed script therefore falls back to conjugated twists (l. 480–481). The simple block-twist family is a base-point-dependent sampler, not a property of the component. This matches the note's practice of re-scrambling (its "braid-move" column).

### 4.8 Proposition AY, parts 1–2 (README item 8)

**Part 1, (e)(I) (VALID as CONDITIONAL).** Corollary C needs N = 12 and maximal period dimension N − 3 = 9. One component (Theorem 3.5) plus a certificate on it give: no maximal descended source. The N′ = 12 divisor case (period dimension 8 = rStation's (H3) level) is not covered by Corollary C, and the note correctly does not claim it (l. 208, 222, 244).

**Part 2, (e)(III) (VALID as CONDITIONAL).** For N = 11, maximal means period dimension 8 = N − 3 = m² − 1. The period map factors through the 8-dimensional Hurwitz space (Prop. 3.1 and Lemma 4.2 of the Theorem A packet), so "≥ 8" is the same as "maximal" here. The statement "no descended source with period image of dimension ≥ 8 ((H3) level)" (l. 209) is therefore exactly Corollary C. Nothing is claimed for (e)(II) (l. 210), which is correct.

**Conditions.** The note's list (C1)–(C4) (l. 212–216) is accurate but should be updated and extended as in Part 5.

---

## Part 5. Overall verdicts, conditions, what is not established

**Overall verdicts.**

| object | verdict | confidence |
|---|---|---|
| Lemma 3.2 (good-pair node lemma) | VALID, CONDITIONAL on DL24 Lemma 4 (= LR16 Cor. 1.4), Prop. 6, Prop. 8 (pqC ⇒ transitive) | 0.95 |
| Lemma 3.4 (escape criteria A, B, C) | VALID, same conditions plus DL24 Lemma 2 | 0.94 |
| Theorem 3.5, (e)(I) [L₁, L₂, R¹⁰]: Ni is one B₁₂-orbit | VALID | 0.92 |
| Theorem 3.5, (e)(III) L₁+A: one B₁₁-orbit | VALID | 0.92 |
| Theorem 3.5, (e)(III) L₁+B | VALID | 0.92 |
| Theorem 3.5, (e)(III) L₁+C | VALID | 0.92 |
| Theorem 3.5, (e)(III) L₁+D | VALID | 0.92 |
| Theorem 3.5, (e)(III) L₂+A | VALID (twin of L₁+A via φ; also its own W-level data) | 0.92 |
| Theorem 3.5, (e)(III) L₂+B | VALID | 0.92 |
| Theorem 3.5, (e)(III) L₂+C | VALID | 0.92 |
| Theorem 3.5, (e)(III) L₂+D | VALID | 0.92 |
| Table 3.5: canonical numbers | VALID (all reproduced exactly) | 0.98 |
| Table 3.5: "within two rounds" and the A/B/C split | FALSE as described in l. 128 (synchronous); procedure-dependent; immaterial; repairable | 0.90 |
| Certificates: author's tuples (§5) | UNVERIFIED (withheld); internally consistent | 0.80 |
| Certificates: one per component, on my own tuples | VALID for all nine configurations | 0.96 |
| Proposition AY part 1 ((e)(I), period dim 9 only) | VALID as CONDITIONAL | 0.88 |
| Proposition AY part 2 (each (e)(III) configuration, (H3) = maximal level) | VALID as CONDITIONAL | 0.88 |

The confidences for Theorem 3.5 reflect the following residual risks: a common-mode error in the shared proof architecture (I re-derived each step and found none); the computer-assisted parts of the cited results; and software correctness. They are not discounted for the round-count wording, which is immaterial.

**Exact list of conditions for Proposition AY parts 1–2.**
1. **(C1) Relevance (CLAIMED).** rStation 115 v1 Thm 3 (unrefereed) makes these the configurations of a descended reflection-type source over Q(√−2); source definitions as in rStation 75 v2. Not checked here.
2. **(C2) Theorem A and Corollary C** as stated in `theoremA-propAM.md`, including Lemma 4.2 (dominance and finite index), component invariance, and the corrected scope of B1. Their proofs are not in the packet; taken as given.
3. **(C3) Cited Coxeter-group results.** DL24 Lemma 2 (Carter); DL24 Lemma 4 = LR16 Cor. 1.4; DL24 Prop. 6 ([Weg17], not fetched, + [BGRW17]); DL24 Prop. 8 (1)⇒(2) = [BGRW17, Thm 1.1]; and, for the structural remark only, DL24 Cor. 9.
   - LR16's proof is case-based and computer-assisted (Lemma 1.2), and BGRW17 uses a computer check for E₆–E₈.
   - [WY23] Thm 1.1 and Thm 1.4 (fetched; J. Comb. Algebra 2023) give uniform proofs of exactly the two statements used, for Weyl groups.
4. **(C4) Computation.** Two independent implementations now agree on every canonical input (i)–(iii) and on all class data: the author's (withheld) and mine (`.out` P0–P3). They share the proof architecture, so this is independence of code, not of mathematics.
5. **(C5) Software, new.** GAP 4.14.0 (conjugacy classes, centralizers, class membership in the Burnside check) and python-flint 0.6.0 (factorization over Q, cyclotomic polynomials).

**What is not established.**
- Anything about (e)(II): out of scope here, and OPEN in the note.
- The N′ = 12 divisor case of (e)(I) (period dimension 8).
- rStation 115 §6 in its Zariski-closure form.
- The correctness of (C1) and (C2), and of [Weg17] as a citation.
- The author's specific tuples and certificates (withheld; replaced by mine).
- The note's "within two rounds" in its literal synchronous reading.
- The existence or non-existence of any source beyond the CONDITIONAL exclusions above.
- Any statement about algebraicity of Weil classes or about the Hodge conjecture: none is made or implied.

---

## Backlog ideas (not acted on; recorded here because the backlog file is out of scope)

1. Replace the citation chain LR16 Cor. 1.4 / BGRW17 Thm 1.1 by WY23 Thm 1.1 / Thm 1.4 (uniform, Weyl groups) in the note's (C3), and record DL24 Cor. 9 as the reason why (A) never fires in round 1.
2. In the note, specify the escape procedure (sequential and ordered vs synchronous). Report the A/B/C split as procedure-dependent, or report synchronous rounds (4/3/3/2/2).
3. Exploit the negation isomorphism III-C ≅ III-D (D = −C, C₈ = −C₈) to halve the computation, and the twin automorphism φ to transport certificates (B2 is σ-symmetric).
4. For certificate searches, products of *conjugated* block twists find hyperbolic stabilizer elements on tuples where plain block-twist products fail (an L₂+C tuple here).
5. A full monodromy-group study (Zariski closure on each component) would make the certificates' existence structural rather than search-based.

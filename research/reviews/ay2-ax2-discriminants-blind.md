# AY-2 · Blind referee report on the AX-2 note: discriminants of descended sources (d), (e), (f) over Q(√−2), and the integral inert-prime screen

Phase AY, checkpoint 325, 2026-12-22. Referee: AY2Referee. This report is a blind adversarial review backed by an independent reimplementation. **It does not prove any case of the Hodge conjecture, and neither does the note.** Every positive statement below has the form "… holds for [exact objects] under [exact hypotheses]".

Labels:
- **VALID / GAP / FALSE**: review verdicts, each with a confidence in [0,1].
- **PROVED**: argued in this report, unreviewed.
- **COMPUTED**: exact output of my committed script, cited by `.out` line number.
- **CITED**: source fetched in this run (§6).
- **CLAIMED**: unrefereed preprint.
- **CONDITIONAL**, **OPEN**, **UNVERIFIED**: as usual.

`ax2-note.md` is cited by packet line number (L…) and my output by `.out` line number (O…).

---

## 1. Packet and isolation

**Packet files (sha256):**
- `/tmp/ay-packets/packet2/00-README.md`: `99c89bd0805085ce0f886657d7e7d7ce351ed907240cbcc6bee1f169fa38f6bc`
- `ax2-note.md`: `6f6729de96a8a0341cb0e4827c62909825e8b0533d323bd947e4f1cd8f12051d`
- `r115-excerpt.md`: `8d81ef8e90a35cdbdb073140f0f62a1fccaf7a2ffd2b82cc530ca72c690ac56c`

**Isolation statement.**
- I read only the three files of `/tmp/ay-packets/packet2/`.
- I did not open, list or grep anything under `/Users/shizuku/Desktop/HoDeLab/`. The only exceptions were creating my three output files (with `mkdir -p` of their two directories) and running my own script from the repository root.
- I did not read `packet1`, `/tmp/ay-orch/`, `/tmp/ax-*` or any other agent's files. I used no git command and no sub-agents.
- Scratch work stayed in `/tmp/ay-AY2/`.
- Web: I fetched only the four mathematical lecture notes listed in §6. Nothing came from rstation.ai, zenodo.org, hexagonmath.org, github.com/openai, or anything about this project.
- The author's script and output were withheld. I did not try to reconstruct them. Every number below comes from my own code.

---

## 2. Reimplementation manifest

**Files:**
- `research/experiments/ay2-ax2-reimpl.py`: 2558 lines, sha256 `ccff9fc00c6953d9b12024b11c8aa79f4a5c02b8e80fe20ed9d974d27dd4dbaa`.
- `research/experiments/ay2-ax2-reimpl.out`: 210 lines, sha256 `4654343f29a6fe995ca1fb3385b3601f8d2c5f06e8e03ba7554e971ec576de5a`. The last line is `ALL ASSERTIONS PASSED`.

**Command** (from the repository root):
`python3 research/experiments/ay2-ax2-reimpl.py > research/experiments/ay2-ax2-reimpl.out`

**Runs and determinism:**
- Run 1, default environment: 154.5 s wall.
- Run 2, `PYTHONHASHSEED=987654`: 130.6 s wall.
- A third run from the scratch directory with `PYTHONHASHSEED=1` was also made.
- All three `.out` files are byte-identical (`cmp`), with the sha256 above. Timings go to stderr only.
- Resources: one Python process plus at most one GAP process at a time.

**Toolchain and rules:**
- Python 3.9.6, python-flint 0.6.0, GAP 4.14.0 (called by subprocess).
- Exact arithmetic only: Python integers, `Fraction`, flint `fmpz`/`fmpq`, and finite fields F_{ℓ²} as pairs of residues. No floating point is used anywhere.

**What is reimplemented from scratch (from the packet definitions only):**

1. **Field arithmetic.** Q(ζ₈) with all four automorphisms, F⁺ = Q(√2), and the norm-residue symbols of F = F⁺(i) over F⁺ at every place:
   - real places: by sign;
   - odd places: by valuations computed p-adically;
   - the dyadic place: by (x,−1)_{F⁺_v} = (N x, −1)_{Q₂}, with the product formula asserted for every element as an independent check.

   Also implemented: factorization in Z[√2] (canonical totally positive prime generators, ε = 1+√2), Hilbert symbols over Q, S_K(δ) for K = Q(√−2) and S(δ) for Q(i).

2. **Cup form.** A genus-0 cocycle model of H¹_par, with a cup-product formula that I derived myself (§4.1) and validated against topology:
   - unimodularity on H¹(curve, Z) (O19–O25);
   - Hodge–Riemann/Chevalley–Weil signatures (O26);
   - vanishing on coboundaries, independence of preimages, skew-Hermitian symmetry, and exact isometry under a Hurwitz move (first witness of each of the 36 data, O73–O180).

3. **Groups.** Built from the packet definitions:
   - G₃₁ from its 60 reflection lines, and G₃₁·μ₈;
   - W(F₄), τ = φ/√2, M·μ₄ = ⟨W(F₄), τ, iI⟩, and G_F = ⟨W(F₄), iτ⟩;
   - W(E₈) in Bourbaki root coordinates with form C, and W(E₈)·μ₈ and W(E₈)·μ₄ as (s, w) pairs.

   Permutation actions on vector orbits are computed in Python. GAP computes group orders, class censuses, centralizer orders, generation (`Size`) and `IsConjugate`.

   *Methodological finding.* During development, GAP's ordering of the W(E₈) classes and its choice of representatives were not reproducible between GAP runs, even after resetting both random sources. I therefore made every class representative canonical: a seeded Python search, with each candidate assigned to its class by GAP centralizer order (O37). The keys (coset, spectrum, |C|) and (charpoly, |C_W|) separate all classes (O33–O36).

4. **Witnesses.** 2 generating product-one tuples for each of the 21 Table-1 configurations (42 tuples), for V1 (G_F), for the 10 V2 classes and for the 4 V3 classes: 72 tuples in total (O68). Each is built as follows:
   - random conjugates of the special classes;
   - the remainder factored into reflections by rank reduction (same idea as the note's §6.2, independent code), padded with (r, r);
   - 60 random Hurwitz moves;
   - GAP-checked for generation and for the class multiset.

5. **Per tuple** (O73–O180): dim H¹_par; the Gram matrix of S; signatures of iS at ι₁ and ι₂; det S = δ_F; factorization in Z[√2]; the local symbols at every relevant place; σ-invariance; and, for V1, V2 and V3, δ over K or over Q(i).

6. **Other parts:**
   - Proposition 1 on all primes < 400 and on all 1824 squarefree x ≤ 3000 (O4–O16).
   - Proposition 3 tested directly modulo both primes 𝔏 of F above ℓ = 7 and above ℓ = 23 (O187–O191), plus a control where hypothesis (a) fails (O192–O193).
   - The note's printed table checked exactly (O196–O198).
   - The §8 counting (O201–O205).

---

## 3. Per-item verdicts

| # | item (packet lines) | verdict | conf. | main evidence |
|---|---|---|---|---|
| 1 | Proposition 1(1)(2), kernel of res (L86–102, L109–112) | **VALID** | 0.95 | §4.2; O4–O15 |
| 2 | Proposition 1(3), Im res = σ-invariant classes (L89, L103–107) | **VALID** (uses the Hasse norm theorem, CITED) | 0.92 | §4.2; O16 |
| 3 | Lemma 2, comparison; each hypothesis; pointwise; no maximality (L116–154) | **VALID** (standard topology, not fetched) | 0.85 | §4.3 |
| 4 | Lemma 2 remarks: flatness and σ-twist (L156–159) | **VALID** | 0.85 | §4.3; isometry under a Hurwitz move asserted, O73ff |
| 5 | Proposition 3, integral lemma (L165–200) | **VALID** | 0.9 | §4.4; O187–O193 |
| 6 | Theorem 4: [δ_F] = 1 for every tuple of every configuration, every component (L204–221) | **VALID** | 0.9 | §4.5; O66–O67, O73–O135, O208 |
| 6a | Thm 4 proof, condition (b): "H₀(a,a) ∈ {1,2}" (L219) | **GAP**, repairable and cosmetic: false for the 32 G₃₁ roots (1,iᵃ,iᵇ,iᶜ), which have norm 4. The argument uses only e₁…e₄. | 0.95 | §4.5 |
| 6b | Observation "Primes ≡ 7 mod 8 never occur, as Theorem 4 requires" (L328) | **GAP**, repairable: Theorem 4 forces only *even* valuation at places above ℓ ≡ 7 mod 8, not absence (basis artefact) | 0.9 | §4.5 |
| 7 | Proposition 5, K-side screen (L228–237) | **VALID** (Brauer step justified in §4.6 from CITED facts) | 0.87 | §4.6 |
| 8 | Theorem 6, S(δ_K) ⊂ {2} ∪ {q ≡ 5 mod 8 : q ∣ \|G\|} (L239–247; L16–21, L42) | **VALID**, under the conditions of §5 | 0.85 | §4.7 |
| 8a | "every class involving a prime ≡ 7 mod 8 is excluded on every component and in every source dimension" | **VALID** (same conditions) | 0.85 | §4.7 |
| 8b | "5 ∣ \|G″\| ∣ \|G\| for (d), (e)" (L245) | **VALID** | 0.95 | §4.7; O32 |
| 9 | Proposition 5′ (CONDITIONAL) and order formula ord = lcm(e_j·o_j) (L347, L355) | **VALID as a CONDITIONAL statement**; scope in §4.8 | 0.85 | §4.8 |
| 10 | §8 counting (R11, L349–351) | **GAP**, repairable (presentation): b is undefined in the packet. Under the reading "b = number of branch values of B′→B" the numbers are reproduced; the input is CLAIMED | 0.75 | O201–O205 |
| 11 | V1, G_F split (L367–370, R12) | **VALID** (class); the value 8/3 is witness-dependent and was not reproduced (mine: 1024, 6) | 0.9 | O137–O138, O184, O198 |
| 12 | V2, Q(i) W(E₈)·μ₄: 10 balanced order-12 classes; the two \|C\| = 288 classes nonsplit with S = {2,3}; the other 8 split (L371–374, R13) | **VALID** (on my witnesses) | 0.85 | O63–O64, O139–O168, O182 |
| 13 | V3, the four order-4/8 classes split (L375, R14) | **VALID** (also PROVED via Prop 3, §4.9) | 0.9 | O64, O169–O180, O183 |
| 14 | §6.1 models, class counts, R2 centralizer orders (L253–257, L35) | **VALID** | 0.95 | O29–O39, O42–O62 |
| 15 | §6.3 table, internal consistency of the 42 printed values (L277–321) | **VALID** (arithmetic and triviality); the specific values are **UNVERIFIED** (author's tuples withheld) | 0.9 | O196–O197 |
| 16 | R1, Chevalley–Weil balancedness of all 21 multisets (L34) | **VALID** | 0.95 | O65 |

No item is FALSE. No unrepairable GAP was found.

---

## 4. Detailed findings

### 4.1 My cup-product formula and its validation (independent of the note's "Severn formula")

**Setting.** Model S² minus N open discs as a CW complex Σ:
- 0-cells: x₀ and y₁…y_N;
- 1-cells: e_i (an arc from x₀ to y_i) and d_i (the i-th boundary circle);
- one 2-cell D, with boundary word ∏ e_i d_i e_i⁻¹, so that γ_i = e_i d_i e_i⁻¹ and γ₁⋯γ_N = 1.

**Cocycles.** For a local system with monodromy g_i (g₁⋯g_N = 1) and group cocycles c(γδ) = c(γ) + γ·c(δ):
- A parabolic class c(γ_i) = (1−g_i)v_i lifts to the relative cocycle that is v_i on e_i and 0 on d_i.
- An absolute cocycle c′ is gauged to be 0 on e_i and c′(γ_i) on d_i.

**Formula (PROVED).** Write Q_i = g₁⋯g_{i−1}, c(Q_i) = Σ_{l<i} Q_l c(γ_l), and H₀(x,y) = y*H₀x. The Alexander–Whitney cup product on the fan triangulation of the lifted 2-cell, evaluated on [D] = [Σ, ∂Σ], is

  S(c, c′) = Σ_i [ H₀(v_i, c′(γ_i)) + H₀(c(Q_i), Q_i c′(γ_i)) ],

after using H₀-unitarity.

**Why it is well defined (PROVED, and asserted numerically):**
- It vanishes for c′ a coboundary, by telescoping.
- It is independent of v_i modulo ker(1−g_i), since H₀(w, (1−g_i)v′) = H₀((1−g_i⁻¹)w, v′) = 0.

**Validation (COMPUTED):**
- On permutation local systems Zⁿ, where H¹_par(P¹°, Zⁿ) = H¹(X̄, Z), the Gram determinant on a Z-basis is exactly 1 for 7 covers of genus 2–6 (O19–O25). So S is the topological intersection form, with no stray factor.
- For 60 seeded rank-one systems ζ₈^{k_i}, the signature of iS is (h(1), h(7)) at ι₁ and (h(5), h(3)) at ι₂, with h(t) = −1 + Σ⟨tk_i/8⟩ (O26). This is exactly Hodge–Riemann with Chevalley–Weil, including unbalanced cases.
- On the first witness of every datum: vanishing on coboundaries in both slots, independence of preimages, skew-Hermitian symmetry, and an exact isometry under a Hurwitz move. The move transports cocycles by v′_i = g_i v_{i+1} + (1−g_i)v_i, v′_{i+1} = v_i (O73–O180, "checks").

**Consequence.** My S and the note's S may differ by a rational normalization. That leaves every class in F⁺^×/N(F^×) and in Q^×/N(K^×) unchanged (c⁶ is a norm), but exact values such as "δ_K = 8/3" are not comparable across implementations.

### 4.2 Proposition 1

I re-derived each step.

**(1) The kernel.** The places of F⁺ at which F = F⁺(i) can be locally nontrivial are:
- ι₁ and ι₂;
- the places above p ≡ 7 mod 8 (p splits in F⁺, F⁺_𝔭 = Q_p, and −1 is a non-square there);
- the dyadic place.

At places above p ≡ 1 mod 8 and p ≡ ±3 mod 8, the residue field has order ≡ 1 mod 4, so i lies in F⁺_𝔭 and every symbol is 1. With the product formula and the Hasse norm theorem for the cyclic extension F/F⁺ (CITED, §6), this gives (1) and (2).

**Computed:**
- res(q) is trivial exactly for q > 0, q ≢ 7 mod 8, over all 78 primes below 400 and q = −1 (O4).
- For q ≡ 7 mod 8, the symbol −1 sits exactly at the two places above q; for q = −1 at ι₁ and ι₂ (O5).
- An explicit y with yȳ = q is exhibited for every trivial q.
- The three characterizations agree on all 1824 squarefree x ≤ 3000 (O7).
- The note's list {5, 13, 7, 23, 35, 65, 455, 161} is reproduced (O8–O15).

**(3) The image.** The proof is correct. A σ-invariant class has equal symbols at ι₁/ι₂ and at 𝔭/𝔭′ above each p ≡ 7 mod 8; y = ±∏p reproduces those symbols; the dyadic symbol is fixed by the product formula. Checked on 600 random x ∈ F⁺: the product formula held for every x, which also checks my dyadic formula, and all 87 σ-invariant symbol vectors equal those of the constructed res(y) (O16).

**Verdict:** VALID.

### 4.3 Lemma 2 (comparison): each hypothesis

I re-derived each step. They are sound.

1. **U′ is realized over F.** The central idempotent of U′ has coefficients in Q(χ_{U′}) = F. The multiplicity of U′ in Res_H V is dim End_G(V) = 1 by Frobenius reciprocity and the absolute irreducibility of V (H2). So e·V_F is an F-form of U′, and no Schur-index hypothesis is needed. **Uses:** V absolutely irreducible and K-rational.
2. **Orthogonal induction.** Ind_H^G U′_F → V_F is a nonzero G-map between modules that are absolutely irreducible over C, hence an isomorphism. Invariant sesquilinear forms on V_F form a 1-dimensional space, so Ind(h_{U′}) = h_V⊗F: compare on U′_F, where h_{U′} ≠ 0 because h_V is positive definite. **Uses:** uniqueness of invariant forms.
3. **Shapiro with forms.** Correct, standard, and not fetched here. π is finite étale over B°; π_* = π_! identifies H¹, H¹_c and their parabolic images. The V-pairing is trace∘(U′-pairing) because h_V is the fibrewise orthogonal sum (step 2). Points of B′ with trivial U-monodromy may be filled in, since H¹_par = H¹(B′, j_*). I did not test this step numerically (backlog idea 2).
4. **Base change.** Trivial.
5. **Transport.** Two F-forms of an absolutely irreducible representation with the same character are F-isomorphic (Schur). An invariant Hermitian form is c·H₀ with c ∈ F⁺, and c is totally positive because both forms are positive definite at every complex embedding. In any case c⁶ = N(c³) is a norm, so positivity is not even needed.

   The identification α of the abstract group with the model matrix group may include a Galois twist (U′ ≅ U^σ). I checked that this is harmless:
   - σ(G″) = G″ as matrix groups for (d), since the 60 G₃₁ lines are Galois-stable and ζ₈ ↦ ζ₈³;
   - more importantly, the proof of Theorem 4 uses only Galois-stable properties of the tuple (generation, orders prime to ℓ, balancedness).

   The monodromy tuple T(s) generates G″ because C° → B′° is a connected H-cover, so π₁(B′°) surjects onto H. **Uses:** B′ ≅ P¹ with γ′ = 0 (S3 and rStation 115 Thm 3), and the identification of (G″, U, 𝒞) with a Table-1 configuration (CLAIMED).
6. **Determinants.** Correct. With the same ε on both sides the signs agree, and the note's switch to ε = i changes det by (√2)⁶ = 8 = N(2√2). My script asserts that the class is the same for every tuple.

**Pointwise, no maximality.** Correct. Nothing uses the dimension of the parameter space or of the period image, so the lemma holds at every point of a source of any dimension, including N′ = 12 divisors. (rStation's own classification, Thm 3, assumes (H3). The note correctly makes "type (d)/(e)/(f)" a hypothesis rather than a consequence.)

**Remarks.**
- *Flatness.* VALID. I verified an exact isometry under a Hurwitz move on 36 tuples (§4.1).
- *σ-twist.* VALID and logically correct, but it never fires (all classes trivial).

**Verdict:** VALID (0.85). The residual risk is only the unfetched standard topology of step 3.

### 4.4 Proposition 3 (integral lemma)

I re-derived each step.

1. **Splitting at each point.** e_i = m⁻¹Σg^k is an integral idempotent because m is a unit. Since (1−g)Σ_{k<m}(k+1)g^k = Σg^k − m, the map 1−g is invertible on (1−e)Λ, so (1−g_i)Λ = (1−e_i)Λ is a free direct summand of rank r_i, and reduction preserves the ranks. **Uses (a).**
2. **Surjectivity of φ.** An orthogonal y forces Q_{i+1}⁻¹y = Q_i⁻¹y, so y is fixed by all g_i. **Uses (b)** and the nondegeneracy of H₀ mod 𝔏.
3. **Freeness and base change.** Nakayama, then split injectivity of β. **Uses (b).**
4. **Topology.** The coinvariants of a circle are M/(1−g)M, so "parabolic" equals the kernel to the boundary, which equals the image of H¹_c over any coefficient ring.
5. **Nondegeneracy over k.** A class pairing to zero with H¹_par pairs to zero with all of H¹_c(L^∨), by the symmetry ⟨ã, b⟩ = ±⟨b̃, a⟩, so it vanishes by Poincaré duality over a field (standard, not fetched).
6. **Change of basis.** By N_{F/F⁺}(det A).

The statement as written (hypotheses (a), (b), H₀ unimodular, 𝔏 c-stable, ℓ odd) follows.

**Direct test (COMPUTED).** I reduced the first witness of each of the 21 configurations and V1 modulo both primes 𝔏 of F above ℓ = 7 and above ℓ = 23: 88 reductions, with Frobenius checked to act as complex conjugation (O187–O190). In every case:
- the ranks r_i are preserved;
- there are no invariants mod 𝔏;
- dim H¹_par(k^u) = 6;
- the reduced cup form over F_{ℓ²} is nondegenerate.

In characteristic 0, every det S of the 44 tuples has even valuation at all places above primes ≡ 7 mod 8 (O191).

**Control: (a) is not removable.** For the two V2 classes of local order 12, the prime 3 is inert in Q(i) and divides the order. Modulo 3:
- the ranks r_i are *not* preserved;
- dim H¹_par(F₉⁸) = 5 ≠ 6, so the base change of step 3 fails;
- and indeed v₃(δ) is odd (O192–O193).

**Scope.**
- Genus-0 base P¹ minus N points; any finite-order unitary tuple.
- No Galois-cover hypothesis anywhere.
- The lattice is the standard O^u with a unimodular H₀; any G-stable unimodular lattice works after a change of coordinates.

**Verdict:** VALID (0.9).

### 4.5 Theorem 4

I checked every class of place of F⁺:
- **ι₁, ι₂:** signature (3,3) by Hodge–Riemann and balancedness.
- **Odd places not above p ≡ 7 mod 8:** F splits there.
- **Places above ℓ ≡ 7 mod 8:** Proposition 3, with:
  - integrality: Z[ζ₈, ½] entries, E₈ integral in root coordinates;
  - unimodular H₀: I or C, with det C = 1 (O29);
  - (a): the special classes have orders {2, 3, 4, 8, 24}, all dividing 24 (O66), and every pseudo-reflection of G₃₁·μ₈, M·μ₄ and W(E₈)·μ₈ has order 2 (O33–O39);
  - (b): s_{e₁},…,s_{e₄} lie in G₃₁ and in W(F₄), and the simple E₈ reflections have Gram C (O67).
- **The dyadic place:** the product formula.

This also holds for every Galois twist of the tuple. It does not use the component, so "on every component" is justified.

**Computed consistency.** All 42 witnesses of the 21 configurations have:
- dim 6;
- signature (3,3) at both real places;
- no place with symbol −1;
- a σ-invariant symbol vector;
- hence [δ_F] = 1 (O73–O135, O208).

**Defects found (both repairable, neither affecting validity):**
- **(6a)** L219 asserts H₀(a,a) ∈ {1,2} for the roots used in (b). The 32 G₃₁ roots (1, iᵃ, iᵇ, iᶜ) have H₀(a,a) = 4 (PROVED by inspection: four unit entries). The argument only needs the reflections in e₁…e₄, which have norm 1 (O67), so a one-word fix suffices.
- **(6b)** L328 says "Primes ≡ 7 mod 8 never occur, as Theorem 4 requires." Theorem 4, through Proposition 3, requires only that v_𝔭(det S) be *even* at places above ℓ ≡ 7 mod 8, and only on an O_𝔏-basis up to N(F^×). On an arbitrary F-basis, det S changes by N(det A). Taking det A = 3+√2, of norm 7, makes the prime above 7 appear with exponent 2 (PROVED). The absence of such primes is therefore a property of the chosen bases. In my committed run none occurs either (O191); the odd support of my 42 determinants is (3), 𝔭₁₇, 𝔭₄₁ (O181).

**Verdict:** VALID (0.9).

### 4.6 Proposition 5 (K-side screen)

**The Brauer step.** I re-derived it from CITED facts (Lassueur, §6). If q ∤ |G|, every element is q-regular, so |IBr_q(G)| = |Irr(G)| (Thm 15.5). Each ordinary χ reduces to Σ_φ d_{χφ}φ with integers d_{χφ} ≥ 0 (Prop 16.1), and D has full rank (Prop 16.4(a)). By Maschke (Thm 6.1), kG is semisimple, so Σ_φ φ(1)² = |G| = Σ_χ χ(1)² over a splitting field. Then

  |G| = Σ_χ (Σ_φ d_{χφ}φ(1))² ≥ Σ_φ φ(1)² Σ_χ d_{χφ}² ≥ Σ_φ φ(1)² = |G|,

since every column of D is nonzero. Equality forces each row of D to be a unit vector, so the reduction of an absolutely irreducible V is absolutely irreducible (PROVED here from CITED inputs).

**The rest:**
- The lattice argument (every G-stable lattice is q^jΛ) is correct, by Nakayama.
- Hence Λ^# = q^kΛ, and a rational rescaling of h_V is unimodular, which changes δ by a sixth power.
- (b) holds because the reduction is irreducible and nontrivial (Q(χ_V) = K ≠ Q).
- (a) holds because local orders divide |G|.

Proposition 3 over O_{K,(q)} (q inert, so the prime is c-stable) then gives v_q(δ_K) even, hence (δ_K, −2)_q = 1.

**Hypotheses actually used:**
- B = P¹ (genus-0 model);
- V realized over K and absolutely irreducible;
- |G| is the order of the *image* of G in GL(V);
- q odd and inert in K.

**Verdict:** VALID (0.87).

### 4.7 Theorem 6 (deduction)

Lemma 2, Theorem 4 and Proposition 1(1)–(2) give S(δ_K) ⊂ {2} ∪ {q ≡ 5 mod 8}. Proposition 5 removes every odd inert q ∤ |G|. The deduction is correct.

**"5 ∣ |G″| ∣ |G|" for (d) and (e).** Correct:
- ker(G → GL(V)) = core_G(K₀) ⊂ K₀ ⊂ H, so H/ker surjects onto G″ = H/K₀;
- |G₃₁·μ₈| = 2¹¹·3²·5 and |W(E₈)·μ₈| = 2¹⁶·3⁵·5²·7 (O32).

For (f), |M·μ₄| = 2⁹·3² (O32), and the note's statement about needing q | |G| through K₀ or through B′→B is correct.

**Wording (cosmetic).** In L19 and L242, "split or nonsplit only at primes q ≡ 5 mod 8 that divide |G|" leaves the prime 2 implicit. Theorem 6 itself (L243) is precise.

**Verdict:** VALID under the conditions of §5 (0.85).

### 4.8 Proposition 5′ and §8 (Severn), with exact scope

**The order formula.** "ord(g on V) = lcm_j(e_j·o_j)" (L347) is correct (PROVED). The block of g on a cycle of length e is induced from ⟨g^e⟩, acting as u_j, to ⟨g⟩. Its order is e·ord(u_j), and its eigenvalues are the e-th roots of those of u_j.

**Proposition 5′ (L355): VALID as a CONDITIONAL statement.** It is the contrapositive of Proposition 3(a) over O_{K,(q)}: if (C1) and (C2) hold and no V-local order is divisible by q, then v_q(δ_K) is even. Since o_j | 24 or o_j = 1, and q ≥ 5, q | e_j·o_j forces q | e_j.

**Exact scope of Proposition 5′:**
- base B = P¹ (genus 0);
- B′ → B arbitrary (non-Galois allowed);
- q ≡ 5 mod 8 (inert in K);
- (C1): a G-stable O_{K,(q)}-lattice of V_K on which a rational multiple of h_V is unimodular;
- (C2): that lattice has no G-invariants mod q.

(C1) and (C2) are automatic when q ∤ |G| (that is Proposition 5) and OPEN at q = 5 for (d) and (e), as the note says.

**Not established by §8:** the heuristic reading (L357–361) and the rStation 279 "consistency check" (CLAIMED, outside this packet).

**The counting (L349–351): GAP, repairable.** "b" in "N_B ≤ b + N′/2" is not defined in the packet. Reading b as the number of branch values of B′→B, the minimal degrees are 6 and 7 (N′ = 11) and 5 and 7 (N′ = 12), as stated. Explicit genus-0 transitive permutation tuples (one q-cycle plus transpositions) exist in each case (O201–O205). The input bound itself is CLAIMED (rStation 75 Lemma 7.1). The note's conclusion is weak ("does not exclude") and correct as such.

### 4.9 §9 validations

- **V1 (G_F over K).** The unique rank-2 class outside W(F₄) lies in iτW, has size 24, |C| = 96 and order 2 (O62). My two witnesses give δ_K = 1024 and 6, both split (O137–O138, O184). The note's 8/3 is also split (O198); the exact value depends on the witness and normalization (§4.1).

  The Proposition 5 argument is correct: |G_F| = 2⁸·3² (O32), so no inert prime of K divides it, so S ⊂ {2}, so S = ∅ by parity. Scope: any G_F family over P¹ whose V-monodromy group is G_F. The "every genus" extension is not shown, as the note says ([INFERENCE]).
- **V2 (Q(i), W(E₈)·μ₄).** The i-type involution class is unique: w² = −1, |C| = 92160 (O63). There are exactly 10 balanced order-12 rank-8 classes (O64). On both witnesses each:
  - the two |C| = 288 classes (⅙,¼₂,⅓,7/12,⅔,⅚,11/12) and (1/12,⅙,⅓,5/12,⅔,¾₂,⅚) are nonsplit with S = {2,3}, with δ ∈ {24, 6} and {3/2, 3}, all ≡ 3 (O163–O168);
  - the other 8 classes are split (O139–O162, O182).

  This matches L373 exactly. (I briefly mis-attributed this result during development because of the GAP nondeterminism of §2. The committed, canonicalized run is the one cited.)
- **V3.** The 4 balanced order-4/8 classes give 8 split witnesses (O169–O180, O183).

  The note's "Proposition 3 predicts exactly this" is correct (PROVED). For each inert q ≡ 3 mod 4:
  - the E₈ lattice is unimodular for C;
  - (b) holds via the simple reflections;
  - (a) holds because the local orders are 2, 4, 8.

  So v_q is even, S ⊂ {2}, and S = ∅.

### 4.10 §6 models and table

**Models (§6.1, R2), all reproduced:**
- |G₃₁| = 46080, |G₃₁·μ₈| = 92160 with 118 classes and a single class of 60 reflections;
- |M·μ₄| = 4608 with 58 classes; φ/√2 fuses the 24 reflections into one class;
- |G_F| = 2304 with 29 classes;
- W(E₈) has 112 classes separated by (charpoly, |C_W|) (O30–O39);
- every Table-1 slot has exactly the class count and centralizer orders the note states (O42–O60), so the "bijection" argument of R2 is sound;
- 21 configurations in total (O61);
- Chevalley–Weil gives h^{1,0}(U^t) = 3 for all t ∈ (Z/24)^× (O65).

**Table (L277–321).** All 42 printed values equal their printed factorization exactly and have trivial class (O196), with:
- ε = 1+√2;
- 𝔭₁₇ = (5−2√2), the prime where √2 ≡ 11;
- 𝔭₁₃₇ = (13+4√2), the prime where √2 ≡ 31.

The odd support is (3), (5), (13), 𝔭₁₇, 𝔭₁₃₇ (O197), as stated at L327. The values themselves come from withheld tuples and are UNVERIFIED as numbers. My own 42 values differ, as expected for different witnesses, and are all trivial too.

---

## 5. Overall verdicts, conditions, and what is not established

**Theorem 6: VALID, confidence 0.85.**

The statement is: for every point s of a descended source (§2.3 of the note) of type (d) G₃₁·μ₈, (e) W(E₈)·μ₈ or (f) M·μ₄ over K = Q(√−2), on any Hurwitz component and in any source dimension, S(δ_K(s)) ⊂ {2} ∪ {q ≡ 5 mod 8 : q | |G|}. Every class involving a prime ≡ 7 mod 8 is excluded. That holds under the following conditions:
1. (S1)–(S3): B = P¹, V = Ind_H^G U′, B′ = C/H ≅ P¹ (γ′ = 0), N′ branch points.
2. (H2): V absolutely irreducible, Q(χ_V) = K, V realized over K. The latter is assumed, not proved.
3. The primitive pair and classes (G″, U, 𝒞) are those of a Table-1 configuration of rStation 115 Thm 3 (CLAIMED). For (e), the proof genuinely uses the Table-1 restriction that special local orders divide 24, since 7 | |W(E₈)|. For (d) and (f), any generating balanced tuple suffices, because no prime ≡ 7 mod 8 divides |G″|.
4. Standard facts, not fetched:
   - Poincaré duality with local coefficients over a field (Prop 3, step 5);
   - Shapiro/transfer compatibility of cup products (Lemma 2, step 3);
   - Hodge–Riemann signatures. These are also corroborated numerically: O26, and the (3,3) signatures on all 72 tuples.
5. Fetched facts:
   - the Hasse norm theorem for cyclic extensions;
   - the Hilbert-symbol formulas over Q_p;
   - the Brauer counting inputs (§6).

   The dyadic norm-compatibility formula is used only as a cross-check; the product formula fixes the dyadic symbol (O16).

**Inert-prime screen.**
- **Proposition 3: VALID, confidence 0.9.** Scope: genus-0 base; finite-order H₀-unitary tuple over O_{F,(𝔏)}; 𝔏 c-stable; ℓ odd; (a) and (b). Hypothesis (a) is not removable in general (O192–O193).
- **Proposition 5: VALID, confidence 0.87.** Scope: base P¹; V absolutely irreducible over K; q odd, inert in K, q ∤ |image of G in GL(V)|.
- **Proposition 5′: VALID as CONDITIONAL** on (C1) and (C2) (§4.8).

**FALSE items:** none. **Unrepairable GAPs:** none. **Repairable GAPs:**
- the H₀(a,a) ∈ {1,2} misstatement (L219);
- the overstated "never occur" observation (L328);
- the undefined b in §8 (L349).

**Not established by the note** (and not by this review):
- that any descended source of type (d), (e) or (f) exists (OPEN; nobody claims it);
- whether such a source is split or carries [5], [13], [29], [65], … (OPEN; invisible to the F-side by Proposition 1);
- (C1) and (C2) at q = 5 for (d) and (e) (OPEN);
- the completeness of rStation 115 Table 1 and Theorem 3 (CLAIMED);
- the numerical values of the note's 42-row table and the V1 value 8/3 (the author's tuples are withheld; only their classes and internal arithmetic are checked);
- the §8 input N_B ≤ b + N′/2 (CLAIMED), and whether covers B′→B with ramification index 5 or 7 carry the required (G, H, V) (OPEN);
- any higher-genus extension of Proposition 5 (rStation 75's "every genus").

---

## 6. Sources fetched in this run (2026-12-22, about 04:04–04:08 UTC)

- **E. Assing, *Algebra 2: Class Field Theory*, lecture notes (Bonn, WS 22/23).**
  - https://www.math.uni-bonn.de/people/assing/lectures/algebra2.pdf
  - sha256 `38e5bb59db53f9d0b7601e1fa1027de6b173c7c14d7e0dd5449c31257a0db149`
  - Quoted: "Corollary 8.16 (Hasse Norm Theorem). Let L|K be a cyclic extension. Then x ∈ K^× is a norm if and only if it is a local norm everywhere."
  - Used in §4.2.
- **"The Hilbert symbol", lecture handout based on Serre, *A Course in Arithmetic* (Bristol).**
  - https://people.maths.bris.ac.uk/~malab/PDFs/Algae_are_more_numb_19.pdf
  - sha256 `9694f749690d252ac22d9c3e69ec838a1894b02ca0c5cb852f9ba3cc3124f252`
  - Quoted (Theorem 1): for a = p^α u, b = p^β w, (a,b)_p = (−1)^{αβ(p−1)/2}(u/p)^β(w/p)^α if p > 2, and (a,b)₂ = (−1)^{ε(u)ε(w)+αω(w)+βω(u)}. Theorem 3: the product formula over all places of Q.
  - Used in `hilbert_Q`.
- **C. Lassueur, *A Short Introduction to the Modular Representation Theory of Finite Groups* (YAC '21).**
  - https://classueur.github.io/maths/teaching/SumSchools/YAC21/ModDarYAC21.pdf
  - sha256 `22f8e4f5afc7ea274f06bf1286dc06c84d80ce4581b5e2c9df62c1707f15fa10`
  - Quoted: "Theorem 6.1 (Maschke) If char(K) ∤ |G|, then KG is a semisimple K-algebra."; "Theorem 15.5 … |IBr_p(G)| = … number of conjugacy classes of p-regular elements in G."; "Proposition 16.1 … (c) if V ∈ Irr_F(G), there exist non-negative integers d_{χφ} such that χ_V|_{G_{p′}} = Σ d_{χφ}φ"; "Proposition 16.4 (a) The decomposition matrix Dec_p(G) has full rank".
  - Used in §4.6.
- **IAS, "Exercises and supplemental topics for Lecture 6" (Hilbert symbol).**
  - https://www.ias.edu/sites/default/files/Exercises6.pdf
  - sha256 `267bbcb83530351ab825f60eebfff0fcc6b308e4867796136947597b77fa318d`
  - Fetched and read; not needed for any claim.

**Standard, not fetched (UNVERIFIED as citations):**
- Poincaré duality with local coefficients over a field;
- transfer/Shapiro compatibility of cup products;
- the Hodge–Riemann relations;
- norm compatibility (a,b)_L = (N_{L/K}a, b)_K for b ∈ K.

---

## 7. Ideas for backlog

1. **Integral Gram test of Proposition 3.** Compute an O_{F,(𝔏)}-basis of the parabolic lattice directly (Z[ζ₈] is a PID, so Hermite normal forms over Z[ζ₈] suffice). Check that the Gram determinant is an 𝔏-unit for a few witnesses at ℓ = 7. This tests Proposition 3's conclusion itself, not only its mod-𝔏 shadow (nondegeneracy and dim 6, O187–O190).
2. **Numerical test of Lemma 2, step 3 (Shapiro with forms).** Build an explicit G ⊃ H of index 2 (for example a wreath product G″ ≀ C₂), a genus-0 double cover B′→B, and V = Ind U. Verify by computation that H¹_par(B°, V) and H¹_par(B′°, U) are isometric with the forms h_V and h_U (equal det classes, equal signatures). This would close the one step reviewed only on paper.
3. **Necessity of the Table-1 order restriction for (e).** Hypothesis (a) at ℓ = 7 matters only for W(E₈)·μ₈. A systematic search over balanced, non-Table-1 data with local orders divisible by 7 would show whether a nontrivial symbol at 𝔭 | 7 can actually occur, and so whether Theorem 4 for (e) truly depends on the CLAIMED classification or holds for the group outright. Proposition 3 is sufficient, not necessary, so failure of (a) need not create a nontrivial class.
4. **(C1)/(C2) at q = 5.** For G₃₁·μ₈ and W(E₈)·μ₈, compute the G″-stable O_{(5)}-lattices of U (submodule lattice of the reductions mod the primes above 5), and test whether a unimodular one without invariants exists. This is the first step toward the OPEN split-versus-[5] question, though the full question involves G, not only G″.
5. **Component dependence in the Q(i) example.** V2 is the one setting here where δ need not be a Nielsen-class invariant (3 divides the local order). Enumerate the Hurwitz components of the two |C| = 288 data and of a split datum, and record δ per component.
6. **Reproducibility hazard in GAP.** GAP 4.14's `ConjugacyClasses` for W(E₈) returned different orderings and representatives between runs, even after `Reset` of both random sources (observed here). Any pipeline that prints GAP class numbers or uses GAP representatives (including the author's "first element per (charpoly, signature)" step, L262) should canonicalize as in §2 to be byte-reproducible.
7. **Higher genus.** Extend the cocycle model and Proposition 3/Proposition 5 to a surface-group presentation, to settle rStation 75's "every genus" statement for G_F, which the note leaves as [INFERENCE].

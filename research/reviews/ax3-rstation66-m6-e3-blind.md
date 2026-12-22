# AX-3 · Blind referee report: rStation 66 (Thm B, Cor. 2.2) at inertia exponent M = 6 for the E3 datum, and the at1 chain over K = Q(√−3)

**Referee AX3Referee, Phase AX, 2026-12-22. Adversarial blind review. Not a proof of the Hodge conjecture; nothing below says or implies that the Hodge conjecture is proved or resolved.** Labels: VALID, GAP (repairable / not repairable), INVALID, UNVERIFIED-UPSTREAM (statement rests on an unrefereed or unread source). Inputs the packet does not contain are marked "standard, not checked against a source in the packet".

## 1. Packet, isolation, provenance

- Packet README `/tmp/ax-referee/00-README.md`: sha256 `fb271ce4e2d24420422f03116af8266e9d91bd2a1613275d07be4848920ce33e`.
- **What I read:** only files under `/tmp/ax-referee/`:
  - `00-README.md`;
  - `author/aw3-note.md` (sha256 `422eeedabf8330b388db06aaf274418d073a680723e68e7636f4c10293a7dbc1`) and `author/at1-note.md` (`1dc846830bdff0366d6d500293995de341ac28b71879dcbac531e023153eb014`);
  - `author/aw3-transfer-and-geometric.py` and `.out`. Their hashes `e598d0d8…df98` and `e6a1a39a…cfab` equal the hashes the author records in aw3 §header.
  - `sources/r66v1.md`, whose hash matches the README. I read it completely.
  - `sources/r67v1.md`: §§1–3 and the references.
  - `sources/r40v4.md`: §1 Theorem G, §2, §3 and §8.2.
  - `sources/gale.txt`: Companion results 2.1–2.3, Lemmas 3.1–3.2, Prop. 3.3, Lemma 3.4 and Cor. 3.5. I used the pypdf text and did not open the PDF.
  - `sources/gordon.txt`: Introduction, §1.13 definitions (H(A), D(A)), §3 and the reference list. I used the pypdf text.
- **Isolation.**
  - I opened, listed and grepped no file under `/Users/shizuku/Desktop/HoDeLab/`. The only exception is the creation of this file.
  - No web fetches, no git, no sub-agents.
- **Exposure statement.**
  - My task prompt contained the orchestrator's shared context for Phase AX. That context names project files and describes an unrelated Q(√−2) task (rStation 115, Theorem A certificates). I did not use any of it here.
  - The aw3 note itself says that the project earlier reviewed Theorem B only at M = 2 ("AO-1, AP-2"). I treated that as an unverified statement of the author.
  - I had no other exposure.

## 2. Scratch manifest

Everything was run from `/tmp/ax-referee/` with python 3.9.6 and GAP 4.14.0 at `~/opt/gap-4.14.0/gap`. All arithmetic is exact (Fractions and integers; no floating point). A grep for `float`, `math.` and `sqrt(` in my scripts finds nothing. Runtimes are wall-clock times.

| item | command | sha256 | runtime | result |
|---|---|---|---|---|
| author script rerun | `python3 author/aw3-transfer-and-geometric.py > scratch/aw3-rerun.out 2> scratch/aw3-rerun.err` | out: `e6a1a39a283487ffe7b91162e4cfb80fa8b417a085e702a25c208dca450cbfab` | 159.6 s (script stderr); 2 m 39.6 s wall | `cmp` with `author/aw3-transfer-and-geometric.out`: **identical**; ends `ALL ASSERTIONS PASSED` |
| `scratch/ax3-e3-indep.py` (my independent E3 re-check, written from scratch; only the data are copied: Cartan edge list, 4×2 A₂ roots, 8 roots) | `python3 scratch/ax3-e3-indep.py > scratch/ax3-e3-indep.out` | py: `607ee65a9f9b6f520a82afadc2f0672e5238baa2a490f800f9e08dafafc18133`; out: `9616f539f3e623ccc9592980fb02e30491024cda0a614fe0449056c243607198` | 20.1 s (includes one GAP call) | `ALL ASSERTIONS PASSED`; second run with `PYTHONHASHSEED=7` byte-identical (`ax3-e3-indep.out2`, same hash) |
| `scratch/ax3-fermat-misc.py` (Fermat Jacobians for M = 3, 4, 6, 8, 12; the (2.3) arithmetic; λ for at1 Step 3) | `python3 scratch/ax3-fermat-misc.py > scratch/ax3-fermat-misc.out` | py: `ebdb1673d6c1d64b02514ffbdef3a41cb6e21965bcd3391da08d13fbc43c0ec3`; out: `c5d6345b64998013ff880e519436a4ca3b9c69d2e2a5a918ae15f6bc79cfed16` | 0.08 s | `ALL ASSERTIONS PASSED`; rerun byte-identical |

**What `ax3-e3-indep.py` checks.** Each item is asserted in the script, and each line here is printed in its `.out`.

- **The lattice.** Z⁸ with Gram matrix C⁻¹ is integral, even, unimodular and positive definite. So it is E₈, and its norm-2 vectors are its roots. All 16 data vectors have norm 2. The four A₂ pairs are mutually orthogonal, and within each pair the inner product is −1.
- **The element w.** w = ∏(A₂ Coxeter elements) satisfies w² + w + 1 = 0, and tr w = −4.
- **The element g.** g = ωw, with g³ = I and g ≠ I.
  - Spectrum of g: {0:4, ⅔:4}; spectrum of g⁻¹: {0:4, ⅓:4}.
  - Each reflection r_i has spectrum {0:7, ½:1}.
  - tr g = 2 − 2√−3.
- **The tuple.** The 18-entry tuple has product I, and Σc_j = 24.
- **Chevalley–Weil.** The multiplicity is 8, and (h¹⁰, h⁰¹) = (4,4) in **both** sign conventions.
- **Irreducibility.** The commutant of ⟨g, r_i⟩ in M₈(K) has dimension 1, and so does the commutant of ⟨r_i⟩ alone.
- **Generation.**
  - GAP gives |⟨r₁,…,r₈⟩| = 696729600 = |W(E₈)|, from integer matrices.
  - w is a product of root reflections, so ωI = g·w⁻¹ lies in ⟨tuple⟩.
  - Hence ⟨tuple⟩ = W(E₈)×μ₃. This proof of generation does not use the author's reduction to GF(7).
- **Parabolic cohomology (my own code).**
  - Cocycles: u_i ∈ im(1−g_i) with Σ g₁⋯g_{i−1}u_i = 0. Coboundaries: ((1−g_i)v)_i.
  - dim Z = 16, dim B = 8, dim H¹_par = 8.
- **Twist logarithms.** For a curve around consecutive points a..b with g_a⋯g_b = I, I used N_e(u)_i = (1−g_i)·c_e for a ≤ i ≤ b, where c_e = Σ_{i=a}^{b} g_a⋯g_{i−1}u_i (and N_e(u)_i = 0 otherwise).
  - This formula comes from conjugating x_a,…,x_b by γ = x_a⋯x_b, with ρ(γ) = 1.
  - For both trees (caterpillar and balanced): N_eN_f = 0 for all e, f (including e = f); dim_K Σ im N_e = 4; dim_K span{N_e} = **15**.
  - The rank lists rk N_e are the same as the author's: caterpillar [4,1,1,1,1,1,1,1,1,4,4,4,4,3,2]; balanced [4,1,1,1,1,1,1,1,1,4,2,2,4,3,2].

## 3. Verdict table

| # | step | verdict | confidence |
|---|---|---|---|
| 1a | r66 Lemma 2.1 at M = 6: inertia relation (2.3). The at1 §3.2 repair applies verbatim. | VALID | 0.90 |
| 1b | Power map s₆ : F₆^{r−2} → P(R), bundle (2.4), splitting of the residual torsor | VALID | 0.90 |
| 1c | Rational lifts extend (normality), surjection Y′ → T, all components of T reached | VALID | 0.85 |
| 1d | Cases r = 0, r = 2 (r = 1 impossible) | VALID | 0.85 |
| 1e | M-independent core of Lemma 2.1 (Gale (3.3)–(3.8), (3.12)–(3.13): detection on the exceptional Abel fibre, weights, return correspondence) | UNVERIFIED-UPSTREAM. Unrefereed. I read it at sketch level and found no error. | 0.70 |
| 2a | r66 §2.2 (2.5) for G = W(E₈)×μ₃: inertia of every Brauer cyclic quotient divides 2 or 3, hence divides 6 | VALID | 0.95 |
| 2b | Brauer induction with cancellation by perfect contractions (r66 §2.2 = r40 v4 §§2, 8.2) | VALID at sketch level. Rests on unrefereed r40 §2/§8.2, whose false "(a,a)" sentence is not used. | 0.75 |
| 3a | J(F₆) ∼ E_{√−3}^{10} (also J(F₁₂) ∼ E_i^{27}×E_{√−3}^{28}, J(F₈) ∼ E_i^{9}×E_{√−2}^{12}) | VALID (re-computed) | 0.95 |
| 3b | Sources at M = 6, and HC for them: only powers of J(F₆) ∼ E_{√−3}^{10} (or of J(F₁₂)) need HC. Gordon §3 covers every product of elliptic curves. | VALID (CITED via published survey; primary papers not in packet) | 0.90 |
| 3c | Hodge-preimage step: semisimplicity, Hodge type (4,4) of both determinant lines, field of definition K, rational descent | VALID (semisimplicity: standard, not checked against a source in the packet) | 0.90 |
| 3d | Wording of C1: "at inertia exponent M > 2 does not need the CM Hodge conjecture" | GAP (repairable; wording). It holds only for M dividing 8 or 12, or M in r66 (2.7), and (2.7) is UNVERIFIED. It is not true for general M > 2. | 0.90 |
| 4a | at1 §1 for E3: simple factor M₈(K), centre generated by ωI, ρ ≄ ρ̄, self-adjoint primitive idempotent, A_t a K-Weil eightfold of signature (4,4) | VALID | 0.90 |
| 4b | at1 Prop. 4.1 Steps 1, 2, 4 with K = Q(√−3) | VALID (K-generic) | 0.90 |
| 4c | at1 Prop. 4.1 Step 3 with K = Q(√−3) | GAP (repairable, trivial). The element λ = 2+i is Q(i)-specific. Replace it by λ = 2+√−3: λ/λ̄ = (1+4√−3)/7 is not integral, so it is not a root of unity (COMPUTED). | 0.95 |
| 5a | E3: product one, generation (connected covers), inertia orders 3 and 2, absolute irreducibility, character field K | VALID (independent re-check) | 0.97 |
| 5b | Chevalley–Weil Hodge numbers (4,4); signature (4,4) | VALID. (4,4) was re-checked. The signature equals the author's computed (4,4) and is forced by Hodge–Riemann. | 0.95 |
| 5c | 15 logarithms with (H1), (H2), span 15 at two maximal degenerations | VALID (independent re-implementation) | 0.95 |
| 5d | Schmid argument ⇒ period map of rank 15 on the Hurwitz component of the E3 tuple | VALID. Schmid and Dettweiler–Wewers are standard, not checked against a source in the packet. | 0.90 |
| 6a | at1 §6 / r67 Thm B with K = Q(√−3), m = 4: Landherr completion, density of U(h)(Q), transversality, isogeny, Schoen contraction | VALID (K-generic). Landherr is standard, not checked against a source in the packet. | 0.85 |
| 6b | The step "E′(x,y) = E(x,y)+E(ix,iy)" (at1 §6; r67 §1) | GAP (repairable, trivial). It is Q(i)-specific. For K = Q(√−d), E′ = d·E(x,y) + E(√−d x, √−d y) works (§4.6). | 0.95 |
| 7a | at1 §7 assembly for E3 (K-isogeny of every A′ with period in 𝒮 to some A_t) | VALID | 0.85 |
| 7b | C3 as a conditional deduction | VALID, conditional on the inputs listed in §5. The author's list of conditions is incomplete (§5). | 0.75 |

## 4. Detailed findings

### 4.1 Check 1 — rStation 66 Lemma 2.1 at M = 6

**Where M enters.** r66 Lemma 2.1 changes Gale Lemma 3.4 in two places only:
- the source curve and hypersurface F_m become F_M;
- a divisibility condition is needed to split the torsor.

r66 says so explicitly: "Only the exponent in [5, equations (3.10)–(3.11)] has changed". I checked every M-dependent sentence and re-derived each one.

**(2.3), the inertia relation.**
- *What r66 claims.* r66 §2.1: "The Kummer monodromy at a generic point of H_j is ζ_m^{a_j} … The moving-divisor rule … identifies this monodromy with χ(γ_j) … Consequently m/gcd(m,a_j) ∣ M, m ∣ Ma_j."
- *Gale's setting and the gap.* Gale (3.9) defines a_j as the valuation of the Kummer function f along H_j, and writes f = c·h^m·∏_{j≥2}(ℓ_j/ℓ₁)^{a_j}. Gale's transverse-disk argument (after (3.7), quoted: "Choose a section on one evaluation hyperplane and no other, and take a transverse analytic disk …") is written for the fibres L ≠ L₀. r66 transplants it "inside the exceptional Abel fibre" without proof.
- *The at1 §3.2 repair.* It supplies the two missing genericity statements:
  - (i) a general E ∈ |K_B(D)| avoids D;
  - (ii) a general point of H_j meets D only at t_j.
- *The repair is M-independent.* It uses only Riemann–Roch on B and s ≥ 3. It is written with a general M: "whose order is the inertia order at t_j, a divisor of M. This is (2.3): d/gcd(d,a_j) ∣ M". So it applies verbatim at M = 6. I re-derived (i) and (ii):
  - w_j is a nonzero linear form on R = {Σw = 0}, and w_j, w_k are independent for r ≥ 3;
  - for r ≥ 3, deg K_B(D − 2t_j) = 2g − 4 + r ≥ 2g − 1.
- *A small redundancy.* The "E ≥ 2t_j" half of (ii) is not needed. Gale already notes: "Even if the section has a multiple zero at that branch point, Weierstrass preparation says that the product of the nearby root coordinates is that evaluation times a nonvanishing function". Only "E meets D only at t_j" matters.
- *The arithmetic.* By faithfulness of χ, m/gcd(m,a_j) = e_j is the inertia order. So m ∣ M·a_j ⇔ e_j ∣ M, and this is unchanged when a_j changes by a multiple of m. The equivalence is checked exhaustively in `ax3-fermat-misc.out` for M ∈ {2,3,4,6,8,12} and 2 ≤ m ≤ 360.
- **Verdict: VALID.**

**s_M and the splitting over (2.4).**
- *Setup.* F_M^{r−2} = {Σu_j^M = 0} ⊂ P^{r−1}, and s_M[u] = [u^M] lands in P(R) = {Σw = 0}. It is finite and surjective (Gale: "is finite and surjective"). Y = P_{F_M^{r−2}}(G₀⊗O ⊕ s_M^*O(−1)) is a smooth projective bundle.
- *Splitting.*
  - The tautological line gives a morphism Y → P(G₀⊕R) = |K_B(D)|, dominant and generically finite on each component.
  - The pull-back of ℓ_j/ℓ₁ is (u_j/u₁)^M, so (ℓ_j/ℓ₁)^{a_j} pulls back to (u_j/u₁)^{Ma_j}. This is an m-th power because m ∣ Ma_j.
  - h^m is already an m-th power, and c ∈ ℂ^× has an m-th root.
  - So the torsor splits over the function field of every component of Y. This holds for every M with e_j ∣ M for all j, in particular M = 6.
- *Divisors with nonzero valuation.* Gale's (3.9) accounts for all prime divisors ("This includes all prime divisors"). Along the big diagonal the Δ-torsor is étale: Gale proves "Over U, the map π is a Δ-torsor, including along the diagonals". So there is no hidden discriminant factor.
- **Verdict: VALID.**

**Lifts.**
- A rational section Y ⇢ T over |L₀|, with T finite over |L₀|, extends to a morphism, because Y is smooth, hence normal. Gale gives an integrality argument. I re-derived the same fact from Zariski's main theorem: the closure of the graph is finite and birational over the normal variety Y.
- Every component of T dominates |L₀|, and the components are Δ-translates of each other (Gale §3.2, "Every component is one of those translates"). The m choices of root give lifts permuted by μ_m, so every component of T is hit.
- **Verdict: VALID.** It does not depend on M.

**Cases r = 0 and r = 2.**
- r = 1 is impossible: the branch meridians have product one in the abelian group Δ.
- For r = 2, the single hyperplane gives an empty product in (3.9), so the torsor splits. The source is a union of projective spaces over the M points of F_M^0.
- For r = 0, the torsor lives on |K_B| = P^{g−1}, which is simply connected, so it splits.
- Both cases are independent of M. **Verdict: VALID.**

**M-independent core.** This is the χ-part of H^n(Z) equal to D(V_χ) (3.5), torus vanishing and localization (3.6)–(3.8), Deligne's weight lemma (3.12), and the return correspondence (3.13).
- I read it and found no error at sketch level.
- It is an unrefereed preprint argument, and Deligne Hodge III 8.2.5 is not in the packet.
- **Verdict: UNVERIFIED-UPSTREAM, 0.70.**

### 4.2 Check 2 — r66 §2.2 for G = ⟨W(E₈), ζ₃I⟩

**(2.5).**
- Let K_θ = ker θ. h ∈ H fixes the point yK_θ of Y/K_θ if and only if h ∈ K_θ·Stab_H(y). So the inertia group in H/K_θ is θ(Stab_H(y)).
- Stabilizers of points of Y are cyclic conjugates of ⟨g_j⟩.
- For E3, g and g⁻¹ have order 3 (g³ = I, asserted) and the r_i have order 2. So every cyclic quotient has inertia orders in {1, 2, 3}, all dividing 6.
- This is exactly r66's "They therefore have orders dividing the original inertia orders". The faithful-character requirement of Lemma 2.1 holds, because θ is faithful on H/ker θ and Y/K_θ is connected since Y is.
- **VALID.**

**Cancellation.**
- Integral Brauer induction gives ρ ⊕ R₋ ≅ R₊, with R_± sums of Ind_H^G θ. This is standard, not checked against a source in the packet.
- T(Ind θ) ≅ H¹(Y/ker θ)_θ (r40 §3). So D(R₊) and D(R₋^∨) are supplied by products of the Lemma 2.1 correspondences.
- The cup product is G-invariant and pairs ρ′-isotypic with ρ′^∨-isotypic parts perfectly, so T(R₋) and T(R₋^∨) are perfectly paired. The induced pairing of the two determinant lines is nonzero.
- r40 §8.2 composes the supply maps, the determinant isomorphism (8.5) and the contraction (8.6). The image of D(R₊)⊗D(R₋^∨) is therefore D(ρ) ("negative induction coefficients are cancelled by actual perfect contractions, not by subtraction of cohomology classes", r66 §2.2).
- Nothing here depends on G or on M beyond the inertia divisibility of (2.5).
- r40 §2 contains the sentence "Every D(R) therefore has even degree and Hodge type (a,a)". It is derived from "H^{1,0}(Y) ≃ ℂ ⊕ ℂ[G]^{g−1}", which holds only for étale covers. **It is false for the ramified E3 covers.** It is not used: the cancellation is a statement about correspondences, not about Hodge classes. The Hodge type of D(ρ) is established separately (§4.3).
- **Verdict: VALID at sketch level, resting on unrefereed r40 §§2, 8.2; 0.75.**

### 4.3 Check 3 — r66 §2.3, Cor. 2.2 at M = 6

**(a) J(F₆).**
- The characters of F₆ are the triples (a,b,c) ∈ {1..5}³ with a+b+c ≡ 0 mod 6. There are 20, and 10 of them are holomorphic (Σ = 6).
- Complex conjugation swaps holomorphic and antiholomorphic characters.
- Every orbit under (ℤ/6)^× = {±1} has conductor 3 or 6. The CM field is therefore ℚ(ζ₃) = ℚ(√−3), and each orbit is a 2-dimensional rational weight-one Hodge structure with K-action, that is, a CM elliptic curve.
- Hence **J(F₆) ∼ E_{√−3}^{10}** (COMPUTED, `ax3-fermat-misc.out`). The step from a 2-dimensional piece with CM by K to an elliptic curve isogenous to E_{√−3} is standard, not checked against a source in the packet.
- The author's computation agrees. The same script also confirms r66 (1.1) J(F₁₂) ∼ E_i^{27}×E_{√−3}^{28} and (2.6) J(F₈) ∼ E_i^{9}×E_{√−2}^{12}.
  - It checks the "induced CM type" claim of r66 §2.3 orbit by orbit: each conductor-12 or conductor-8 CM type is stabilized by exactly one non-conjugation automorphism.
  - The step "induced CM type ⇒ isogenous to a power of an elliptic curve" is standard (Shimura–Taniyama), not checked against a source in the packet.
- **VALID.**

**Two ways to apply r66 at M = 6.** Both are legitimate:
1. Theorem B with M = 6. The source is powers of J(F₆) ∼ E_{√−3}^{10}. Then apply the §2.3 Hodge-preimage argument with HC for powers of E_{√−3}.
2. Cor. 2.2 as stated, with M = 12, since 2 ∣ 12 and 3 ∣ 12. The source is powers of E_i^{27}×E_{√−3}^{28}.

The note's phrase "Cor. 2.2 at M = 6" is imprecise, because Cor. 2.2 is stated only for M = 8 and M = 12. Either reading is correct.

**(b) Source varieties and HC.**
- *The source varieties at M = 6.* For every cyclic quotient from §2.2 with r branch points, they are:
  - the components of Y = P_{F₆^{r−2}}(G₀⊗O ⊕ s₆^*O(−1)): projective bundles over the Fermat sextic hypersurface of dimension r−2;
  - finite sets of projective spaces (r = 2, r = 0);
  - points (trivial characters, zero multiplicities).
- *How their cohomology is supplied.* By Gale Prop. 3.3 ("One may take every B_ν to be a power of the CM abelian variety Jac(F¹_n)"; Shioda–Katsura domination (3.2) plus blow-ups) and Lemma 3.2, it is supplied from powers of J(F₆).
- *Where HC is needed.* The Hodge-preimage argument (c) needs HC **only on the final sources**, the powers of J(F₆) ∼ E_{√−3}^{10} (or of J(F₁₂)). It is **not** needed on the Fermat hypersurfaces or on Y, which appear only inside compositions of correspondences.
- *Gordon's theorem.* Gordon, appendix B §3 "Products of Elliptic curves" (gordon.txt lines 1036–1114; printed pp. 328–329), Theorem:
  > "Let A = E₁^{n₁} × ··· × E_r^{n_r}, where the E_i are pairwise non-isogenous elliptic curves. Then 1. Hg(A) = Hg(E₁) × ··· × Hg(E_r). 2. H(A) = H(E₁^{n₁}) ⊗ … ⊗ H(E_r^{n_r}) = D(A)."
  - D(A) is "the ℚ-linear span of p-fold intersections of divisors" (§1.13, line 746). So every Hodge class is algebraic.
  - Gordon attributes the result as follows: Tate checked powers Eⁿ but never published the proof; Murasaki [B.80] (1969) proved Hᵖ(Eⁿ) = Dᵖ(Eⁿ); Imai [B.58] (1976) computed the Hodge group of products of pairwise non-isogenous curves; Murty [B.84] (1990) gave the unified treatment that Gordon summarizes.
- *Coverage.* The theorem covers every power of E_{√−3}^{10} and every power of E_i^{27}×E_{√−3}^{28}, since E_i and E_{√−3} are non-isogenous. HC transfers across isogenies (standard).
- The survey is a published survey (CRM Monograph Series 10, AMS 1999). I did not read the primary papers, which are not in the packet.
- **VALID (CITED via survey), 0.90.**

**(c) The Hodge-preimage step.**
- *Supply, not cycles.* Theorem B gives only supply: D(ρ_σ) ⊂ (Σ_k Γ_{k*}H^*(B_k))⊗E, with B_k powers of J(F₆) and Γ_k rational algebraic correspondences.
- *Hodge type of the two lines.* f ↦ f(v) maps M_σ^{1,0} into H^{1,0}, so the span L_v = {f(v)} has Hodge numbers (4,4), and D(ρ_σ) = ∧⁴L_v^{1,0} ∧ ∧⁴L_v^{0,1} ⊂ H^{4,4}(Y⁸). The same holds for ρ̄_σ. Here M_σ = Hom_G(ρ_σ, H¹) has Hodge numbers (4,4) (re-checked; the result does not depend on the Chevalley–Weil convention, because g and g⁻¹ both occur).
- *Field of definition and rationality.*
  - ρ is realized over K, so D(ρ_σ) is defined over K for a K-rational evaluation vector v.
  - Its Gal(K/ℚ)-conjugate is D(ρ̄_σ), using v̄.
  - So W_Y = D(ρ_σ) ⊕ D(ρ̄_σ) is a 2-dimensional rational subspace consisting of Hodge classes.
  - E-coefficient correspondences have images inside (rational image sum)⊗E, so W_Y lies in the rational supplied space.
- *The semisimplicity argument.*
  - Let Φ: ⊕_k H^{8−2j_k}(B_k)(−j_k) → H⁸(Y⁸) be the direct sum of the supplying maps. It is a morphism of polarizable ℚ-Hodge structures.
  - P = Φ⁻¹(W_Y) is a sub-Hodge structure. By semisimplicity, P → W_Y splits, so each Hodge class of W_Y lifts to a Hodge class on the sources. Semisimplicity is standard, not checked against a source in the packet.
  - That lift is algebraic by Gordon §3, and its image is algebraic.
- *Rational descent.* (Alg⊗ℂ) ∩ H(ℚ) = Alg (at1 §4 Step 4).
- This is exactly r66 §2.3 ("Restrict their direct sum to the Hodge preimage of that subspace … Semisimplicity gives a Hodge preimage of each rational Hodge class. HC on the source makes that preimage algebraic").
- *CM-HC is not used.* Gale's Companion results 2.1(i) contains the sentence "Every rational Hodge class in a CM-supplied subspace is algebraic [18, Lemma 2.1]", which would need CM-HC. It is not used. Only the closure part of 2.1(i) is used (products, permutations, cup products, correspondences), and that part is elementary: Künneth and composition of correspondences.
- **VALID, 0.90.**

**(d) C1's first sentence.** "The cycle source at inertia exponent M>2 does not need the CM Hodge conjecture" is **false as a universal statement**. For M = 35, which is neither a prime power nor twice one and fails (2.7) since c = d = 1, r66 Cor. 2.3 does not apply. Algebraicity would then need HC for powers of J(F₃₅), a CM-HC instance not supplied by the packet. The sentences that follow restrict the claim correctly ("when M∣8 or M∣12; this covers M = 3,4,6"). For M = 6 the claim is correct. GAP (repairable by rewording).

### 4.4 Check 4 — at1 §4 (Prop. 4.1) with K = Q(√−3)

**Group algebra and idempotent.**
- Character field: tr g = 2 − 2√−3 is non-real (re-checked), so Q(χ_ρ) = K and ρ ≄ ρ̄.
- ρ is realized over K, with Schur index 1, so the {ρ, ρ̄}-factor of ℚ[G] is M₈(K). Its centre K is generated by the image of ωI (≡ ζ₃I).
- h₀(x,y) = xᵗC⁻¹ȳ is positive definite and G-invariant: W(E₈) preserves C⁻¹ and ωI is unitary.
- The involution ι: g ↦ g⁻¹ acts on M₈(K) as the h₀-adjoint. It is conjugate-linear on the centre (ωI ↦ ω̄I).
- So the h₀-orthogonal projection onto a line Kv₀ is a self-adjoint primitive idempotent.
- Nothing here uses i specifically. **VALID.**

**Steps 1, 2, 4** use the morphism u : Y⁸ → A, the Pontryagin product, ℚ[G]-linearity of Poincaré duality and linear algebra. All are K-generic (the Pontryagin-ring fact is standard, not checked against a source in the packet). **VALID.**

**Step 3** is the one Q(i)-specific line: "already the single element λ = 2+i separates these nine summands … ζ = (3+4i)/5".
- For K = Q(√−3), use λ = 2+√−3. Then λ/λ̄ = λ²/7 = (1+4√−3)/7 has norm 1, is not an algebraic integer, and so is not a root of unity (COMPUTED).
- The nine characters σ^aσ̄^{8−a} are then pairwise distinct on λ.
- **GAP, repairable (trivial).**

### 4.5 Check 5 — at1 §5 for E3

**Rerun and independent re-check.**
- The author's script reruns byte-identically.
- My independent script (§2) confirms the following:
  - product one;
  - generation of W(E₈)×μ₃ by a different argument (|⟨r_i⟩| = |W(E₈)| in GAP over ℤ, then ωI = g·w⁻¹), so all covers Y_t are connected;
  - inertia orders 3 (g, g⁻¹) and 2 (the 16 reflection entries);
  - multiplicity 8 and Hodge numbers (4,4);
  - absolute irreducibility and character field K;
  - dim H¹_par = 8;
  - for both trees: N_eN_f = 0, dim Σ im N_e = 4, and **dim_K span{N_e} = 15**.

**(H1) holds automatically.**
- I note (and proved while writing the script) that (H1) holds for any set of compatible curves enclosing sub-tuples of product one.
- With c_e as in §2, c_e(N_f u) = (1 − γ_f)c_f = 0 for f ⊆ e, and the dual identity holds for e ⊆ f.
- So N_e² = 0 and N_eN_f = 0. The computed check is a consistency check.

**Signature.**
- I did not re-implement the cup form.
- The author's computed signature (4,4) (rerun identical) is the one forced by Hodge–Riemann from the Hodge numbers (4,4). Hodge–Riemann is standard.

**The Schmid argument (at1 §5).** I re-derived it:
- isotropy of I = Σ im N_e follows from skew-adjointness and N_eN_f = 0;
- F_∞ ∩ I = 0 by definiteness on exp(zN)F_∞ ∈ D;
- dim F_∞ = 4 = dim I, so V_σ = F_∞ ⊕ I;
- so K-independence of the N_e, which equals ℂ-independence, gives 15 independent tangent directions N_e·F_∞;
- lower semicontinuity of rank, applied near the corner, finishes the argument.

The sheet of the Hurwitz space through the tuple maps isomorphically onto (Δ*)^15, because each full twist fixes the tuple (every enclosed sub-tuple has product I, re-asserted).

Inputs: Schmid's nilpotent orbit theorem and the parabolic-cohomology description of the VHS (Dettweiler–Wewers) are standard published results, not checked against a source in the packet.

**Verdict: C2 VALID, 0.95.**

### 4.6 Check 6 — r67 Thm B with K = Q(√−3), m = 4

I re-derived each step of r67 §2 (reproduced in at1 §6):
- **Hermitian completion.** I choose (W_S,h_S) = diag(1, −δ_S) with δ_S = δ(h)/δ(h_A) > 0. Then the sum has signature (4,4), δ is multiplicative, and the sum is ≅ (W,h) by Landherr (standard, not checked against a source in the packet).
- **Rank-one directions.** They span Hom(P_z,Q_z), and U(4)×U(4) acts transitively on them.
- **Density.** U(h)(ℚ) is dense in U(4,4) by the Cayley chart and connectedness.
- **Implicit function theorem.** It applies to F(g·(a₀,s)).
- **Isogeny.** Clearing denominators gives the K-isogeny.
- **Surface Weil lines.** For a K-Weil abelian surface S, W_K(S) is of type (1,1) and algebraic by Lefschetz (1,1).
- **Surjectivity of the contraction (2.4).** det_σS ∪ det_σ̄S ≠ 0, while det_σS ∪ det_σS lies in ∧⁴ of a 2-dimensional space and is therefore 0.

None of this uses i.

The one Q(i)-specific formula is "E′(x,y)=E(x,y)+E(ix,iy)" (r67 §1 line 25; at1 §6). For K = Q(√−d), E′(x,y) = d·E(x,y) + E(√−d x, √−d y) works:
- it is a sum of polarizations (pull-back by an isogeny);
- it satisfies E′(√−d x, √−d y) = d·E′(x,y), hence E′(αx,αy) = N(α)E′(x,y) for α ∈ K.

For d = 3 one may instead average over μ₃. **GAP, repairable (trivial).**

The discriminant of the E3 eightfold (det h = 324, a square) plays no role, since h_S absorbs any δ. So "of any discriminant" in C3 is correct.

### 4.7 Check 7 — does C3 follow?

**at1 §7.**
- Any A′ with K-action, Hermitian space (W,h) and period Φ̃(t) is K-isogenous to A_t, by the equivalence between abelian varieties up to isogeny and polarizable weight-one ℚ-Hodge structures (standard).
- The polarization of A_t, restricted from J(Y_t), is K-compatible: the Rosati involution is g ↦ g⁻¹ on ℚ[G], which is conjugation on the centre.
- Its signature is (4,4).

So the hypothesis of Theorem 6.1 holds on the 15-dimensional hypersurface germ from 4.5, and Theorem 6.1 with m = 4 gives W_K(A) algebraic for every Q(√−3)-Weil sixfold. **The deduction is VALID as a conditional statement**, after the two trivial repairs 4c and 6b.

## 5. Overall verdicts, conditions, and what is not established

| claim | verdict | confidence |
|---|---|---|
| **C1** (R1) | **VALID for M = 6 (and every M ∣ 8 or M ∣ 12), conditional on r66 Thm B.** The Hodge-theoretic input reduces to HC for powers of products of CM elliptic curves, which Gordon §3 covers (published survey; primary papers Murasaki 1969, Imai 1976, Murty 1990 not in the packet). The M-specific modifications (2.3), (2.4) and the Hodge-preimage argument are correct at M = 6. GAP (repairable, wording): the opening sentence "at inertia exponent M>2 does not need the CM Hodge conjecture" is false for general M > 2 and must be restricted to M ∣ 8, M ∣ 12 (or M in (2.7), UNVERIFIED). | 0.85 |
| **C2** (R4) | **VALID.** All listed properties of E3 re-checked by an independent implementation, with generation proved by a different argument; author's output reproduced byte-identically; rank 15 via the at1 §5 Schmid argument. | 0.95 |
| **C3** (R5) | **VALID as a conditional deduction**, with two trivial repairable gaps (λ in at1 Prop. 4.1 Step 3; E′ in at1 §6 / r67). The author's list of conditions is incomplete: it omits Gale's preprint and r40 v4, both of which r66 Thm B rests on. | 0.75 |

**Exact list of inputs that C3 uses, with status.**

1. **rStation 66 v1 Theorem B at M = 6** (or Cor. 2.2 with M = 12). Unrefereed AI-agent preprint. Its M-specific parts were re-derived here and found VALID: Lemma 2.1 (2.3)–(2.4), lifts, r = 0, 2, §2.2 (2.5), §2.3 Hodge-preimage. Within it:
   - (a) OpenAI Gale preprint (rev. 1581d4c; unrefereed): Lemmas 3.1, 3.2, Prop. 3.3 (Fermat supply for degree 6 or 12), Lemma 3.4 (3.3)–(3.13), and the closure part of Companion results 2.1(i). Read at sketch level; no error found.
   - (b) rStation 40 v4 §§2, 8.2 (unrefereed). Its "(a,a)" sentence in §2 is false for ramified covers but unused.
   - (c) the at1 §3.2 repair of (2.3). Proved in the author's note; re-derived here; M-independent.
   - (d) Deligne, Hodge III, Prop. 8.2.5 (published; not in the packet).
   - (e) integral Brauer induction (standard, not checked against a source in the packet).
2. **HC for all powers of products of CM elliptic curves**, needed only for E_{√−3}^N (route M = 6) or E_i^a×E_{√−3}^b (route M = 12). Published: Gordon's survey §3 Theorem (H(A) = D(A)), after Murty [B.84], Murasaki [B.80], Imai [B.58]. Primary papers not in the packet.
3. **Standard inputs, not checked against a source in the packet:**
   - semisimplicity of polarizable ℚ-Hodge structures;
   - Chevalley–Weil;
   - Fermat-curve character decomposition and the CM elliptic-curve identification;
   - parabolic cohomology and braid monodromy (Dettweiler–Wewers);
   - Schmid's nilpotent orbit theorem;
   - Landherr's classification of Hermitian forms;
   - Lefschetz (1,1);
   - Pontryagin ring of a torus;
   - abelian varieties up to isogeny ↔ polarizable weight-one ℚ-HS.
4. **rStation 67 v1 Theorem B** (unrefereed). Its proof is short and was re-derived here as K-generic, after replacing the Q(i)-specific E′.
5. **at1 Prop. 4.1** (proved in the author's note; re-derived; K-generic after replacing λ = 2+i).
6. **The E3 data** (COMPUTED by the author; independently re-checked here).

**Statement in the required form.** Weil classes are algebraic on every abelian sixfold of Q(√−3)-Weil type (any polarization, any discriminant), under the hypotheses that the following are correct:
- rStation 66 v1 Theorem B at inertia exponent 6 (or 12), including the OpenAI Gale preprint Lemma 3.4/Prop. 3.3 and rStation 40 v4 §§2, 8.2 on which it rests;
- rStation 67 v1 Theorem B;

together with the published or standard inputs 2–3 above.

**What is not established.**
- **Upstream proofs.** No unrefereed upstream proof was verified line by line. These are Gale Lemma 3.4's M-independent core, r40 §8.2, and r66 as a whole outside its M-specific lines. My confidence in C3 is limited by these.
- **Primary sources not checked.** Gordon's attributions (Murasaki, Imai, Murty), Landherr's theorem, Schmid and Dettweiler–Wewers were not checked against the original papers.
- **Cup form.** I did not independently recompute the Hermitian cup form. Its signature (4,4) is implied by the Hodge numbers.
- **Other Hodge classes.** Nothing is claimed about other Hodge classes on Q(√−3)-Weil sixfolds or on their powers, and nothing about the general Hodge conjecture.
- **Novelty.** The note's claim that this is "a second route, independent of Severn G34", is not assessable from the packet: Severn is not in it. r67 §1 itself states that rStation 56 "reaches all Eisenstein sixfolds through a family dominating a sixteen-dimensional eightfold domain". So the same conditional statement is already claimed elsewhere, also unrefereed.
- **Other aw3 results.** R2, R3, R6, R7 of the aw3 note were out of scope and not reviewed.

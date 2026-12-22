# AY-1 · Blind review of the AX-1 note (packet 1): Hurwitz components, Theorem A certificates and Proposition AX for Q(√−2) classes (d) G31·μ8 and (f) M·μ4

Referee: AY1Referee (phase AY, 2026-12-22). Blind adversarial review with an independent reimplementation.
Nothing here proves, or is evidence for, the Hodge conjecture. The objects concerned are hypothetical *sources* (families of covers). Under the conditions in §5, the result is that such sources do not exist for the listed data.

## 1. Packet and isolation

- Packet README `/tmp/ay-packets/packet1/00-README.md`, sha256 `22caac4368bc75ab46b60c44ad610a365c1e538489b5034489101705a6cd2bf9`.
- Other packet files read:
  - `ax1-note.md`, sha256 `cdf6ebfe37f685a8219176ad4eeb6543487d5af948d6e33921f41e82ff77b4fe`;
  - `theoremA-propAM.md`, sha256 `d00d99983eff1fa7a7214d6006c6c579fbdc048df849169e7eb10584a49c0b85`;
  - `r115-excerpt.md`, sha256 `a443120144edc4608c9ec1f14b71262ca9e36df7dfc918a892d93c8b531f2c0c`.
- **Isolation statement.** I read only the four files above.
  - I did not open, list or grep any file under the repository, apart from creating my three output files.
  - I did not read packet 2, `/tmp/ay-orch/`, `/tmp/ax-*`, or any other agent's files.
  - I ran no git commands, fetched nothing from the web and used no sub-agents.
  - Scratch files are only under `/tmp/ay-AY1/`.
  - The author's scripts and outputs were withheld and I did not try to reconstruct them. My code was written from the mathematics in the packet.
- Line references below of the form "note L*n*" are line numbers of the packet file `ax1-note.md`. References of the form "out L*n*" are line numbers of my `research/experiments/ay1-ax1-reimpl.out`.

## 2. Reimplementation manifest

| item | value |
|---|---|
| script | `research/experiments/ay1-ax1-reimpl.py`, sha256 `03d30d03d5997fda941ba3e967b9e744677b8ee1eab0dc707a74adbbe866a58f` |
| output | `research/experiments/ay1-ax1-reimpl.out` (220 lines, last line `ALL ASSERTIONS PASSED`), sha256 `f736293ba8f377ccb68a97aa1a1718eda31da349c55861354924bd6b7d618b74` |
| command | from the repository root: `python3 research/experiments/ay1-ax1-reimpl.py > research/experiments/ay1-ax1-reimpl.out` |
| run 1 | PYTHONHASHSEED unset (randomized), wall 2 m 45.6 s |
| run 2 | `PYTHONHASHSEED=12345`, wall 4 m 11.9 s (machine shared with two other agents) |
| reproducibility | `cmp` of the two outputs: identical; both have sha256 `f736293b…8b74` |
| tools | python 3.9.6; python-flint 0.6.0; numpy 2.0.2 (integer arrays only); GAP 4.14.0 (called via subprocess, exact cyclotomics); `multiprocessing` fork pool of 4 workers over the 9 (d) configurations, merged in fixed order |
| exactness | `fractions.Fraction`, Python ints, flint `fmpq_mat`/`fmpq_poly`/`fmpz_poly`, numpy int arrays, GAP cyclotomics. No floating point in the mathematics; wall-clock times go to stderr only. |

Design. Everything below was implemented by me, from scratch.

- **Groups.** Exact matrices over Q(ζ8) = Q[z]/(z⁴+1).
  - Faithful permutation actions on orbits of vectors: degree 480 for (d), 96 for (f).
  - Elements are identified by the images of e1, …, e4.
  - The whole of each group is enumerated.
  - Classes are computed by conjugation closure.
  - GAP computes the spectra (by DFT of traces), the structure constants (character table), PCore, IdGroup and abelian invariants.
- **Certificates.** Matrices act on column vectors, so A = U.
  - The braid action is σ_i: (a, b) ↦ (aba⁻¹, a). Cocycles satisfy c(xy) = c(x) + x·c(y), and the monodromy is the pull-back c ↦ c∘γ on Z¹_par. Here dim Z¹_par = 10, dim B¹ = 4, and γ acts trivially on B¹.
  - γ = Δ_A^{2q_A}·Δ_B^{2q_B} for two overlapping blocks A, B of consecutive points. Here q is the **least** exponent for which the block product P satisfies Pᑫ = z·I (z a scalar), which gives the closed formula u′_m = z·u_m + (1 − t_m)(Σ_{j<q} Pʲ)·c(X).
  - The formula is checked against Fox calculus on the explicit braid words: out L44, L61, L217, L218. The last of these uses z = i.
  - (H-a) is tested by factoring the norm of charpoly(M) over Q with flint. (H-b) is tested by B2: R = charpoly(C(σP₀) ⊗ C(P₀)⁻¹) and 𝒩 = ∏_{t∈{1,3,5,7}} κ_t(R).
  - A factor is declared cyclotomic by comparison with Φ_k for all k ≤ 2e², and this is cross-checked with `is_cyclotomic`.
  - Every γ is asserted to fix its tuple, by applying the explicit braid word.
  - B1 is evaluated exactly when P₀ = x² − τx + 1 with τ ∈ Q(√2).
- **Component arguments.** The AM-2 style normal form is implemented by me: pair-free sets, cores modulo Inn, restricted-move classes, and a BFS exchange search whose braid words are replayed and checked. For (f) this runs on G″ itself. For (d) it runs at the base level Ḡ = G″/O₂(G″). Then come:
  - for (d), an exact meet-in-the-middle enumeration of the fibre F(ḡ) modulo K-conjugation;
  - a family Γ′ of braids fixing the *marked* base tuple ḡ: seeded conjugates w·s·w⁻¹ of local stabilizers s;
  - a vectorised union-find over F(ḡ)/K;
  - a direct generation test and a Theorem A certificate on **every** orbit representative.

## 3. Verdicts per item

| # | item (packet line refs, `ax1-note.md`) | verdict | conf. | evidence (my `.out`) |
|---|---|---|---|---|
| 1 | Field data and σ (L33) | VALID | 0.98 | out L4 |
| 2 | Construction of G″ for (d) and (f) (L36, L38); R1 for (d), (f) (L13): orders 92160 and 4608, ⟨χ_U, χ_U⟩ = 1, Q(χ_U) = Q(ζ8) | VALID | 0.97 | out L5–L8 |
| 3 | Theorem A hypotheses, items 1–8 (L40–L50) | VALID | 0.9 | out L4–L6; §4.1 |
| 4 | Table 1 for (d): 9 twisted multisets (spectra, cosets, sizes, CW for all t, structure constants), 103 untwisted (L65–L72, L79–L82; R2 L14 for (d)) | VALID | 0.96 | out L10–L19, L42 |
| 5 | (f): one class multiset whose cosets generate G″/W(F4); the other 20 lie in W ∪ qW; the 24 reflections form one G″-class; τ swaps long and short (L77, L79, L84–L85; R3 L15) | VALID | 0.96 | out L7, L9, L20–L43 |
| 6 | L1–L4 (L103–L107) | VALID | 0.92 | §4.3; out L62, L219 |
| 7 | (f) inputs F2–F4: PF₂–PF₄ = 4, 26, 199 Inn-classes (552, 11 520, 181 440 tuples), PF₅ = ∅; 62 976 cores; 4 classes of orders 4608/64/256/256, one generating (55 296); exchange cases 20, 16, 16 (L111–L113) | VALID | 0.96 | out L45–L54 |
| 8 | Theorem F proof: exactly one B₁₁-orbit (L115–L124; R6 L18) | VALID | 0.92 | §4.4 |
| 9 | A Theorem A certificate on the (f) component (L243, L217–L218) | VALID (my own certificates; the author's tuples were withheld) | 0.95 | out L55–L60 |
| 10 | (d) structure: K = O₂(G″) of order 128, G″/K ≅ S6, 15 fibres of 4 reflections, lifts per position (L130, table L143–L151) | VALID | 0.97 | out L63–L73 |
| 11 | D1, D2 (base normal form): base PF₂–PF₆ = 2, 8, 44, 216, ∅; base core classes (restricted) / generating; exchange case counts; exactly one generating base core class in each of the 9 configurations (L132–L133, L143–L153) | VALID | 0.93 | out L74–L78; L80–L81, L102–L104, L116–L117, L132–L133, L148–L149, L158–L159, L171–L172, L181–L182, L206–L207 |
| 12 | D3, D4: the finite set meets **every** Hurwitz component (L134–L135) | VALID (no hidden assumption found, §4.6) | 0.92 | §4.6 |
| 13 | Exact enumeration of F(ḡ)/K: 262 144; 491 520, 131 072, 262 144, 65 536; 131 072, 131 072, 32 768, 32 768 (L143–L151) | VALID | 0.95 | out L83, L106, L119, L135, L151, L161, L174, L184, L209 |
| 14 | "The fibre consists of generating tuples only"; the generation shortcut via the Inn-image and G″^ab = C2 × C2 (L137, L153) | VALID | 0.93 | out L8; every orbit representative generates (out L100, L114, L130, L146, L156, L169, L179, L204, L214) |
| 15 | The note's upper bounds U = 18; 150, 38, 16, 10; 16, 8, 19, 4 (R9 L21, L143–L151) | GAP (repairable, inessential): the values depend on the author's withheld Γ′ and cannot be reproduced. They are consistent with mine, which are ≤ them in every configuration. | 0.8 | out L84, L107, L120, L136, L152, L162, L175, L185, L210 |
| 16 | "All 279 representatives certified (B2; B1 on 177)" and the τ multiplicities (R10 L22, L220–L234) | GAP (repairable, and repaired here): the tuples were withheld and are unverifiable. My independent covering set of 24 tuples is fully certified, so the conclusion R10 ("every component of every (d) configuration is certified") is **VALID**. | 0.9 (for R10's conclusion) | out L85–L214, L215 |
| 17 | R8 / part P: PF₂–PF₅ and PF₆ ≠ ∅ at the G31 level (L128) | not re-verified (motivation only; not load-bearing) | — | — |
| 18 | Witness tuples §3 and §5.1 for (d), (f) (L89–L95, L177–L194, L217–L218) | not re-verified (withheld); superseded by out L55–L60 and the fibre representatives | — | — |
| 19 | Proposition AX part 1, (f), (H3)-level (L243) | VALID, CONDITIONAL on (C1), (C2) | 0.88 | §5 |
| 20 | Proposition AX part 2, (d)(II), (d)(III), (H3)-level (L244) | VALID, CONDITIONAL on (C1), (C2) | 0.87 | §5 |
| 21 | Proposition AX part 3, (d)(I), maximal (period dimension 9) only (L245) | VALID, CONDITIONAL on (C1), (C2) | 0.87 | §5 |
| 22 | Scope: the 8-dimensional divisor case of (d)(I) is not covered; nothing about (e) is claimed (L245, L252, R12 L24, R13 L25, L264–L266) | VALID (the scope statements are accurate and are not exceeded anywhere in §§6–8) | 0.95 | — |

No item is FALSE. Both GAPs (#15, #16) concern artefacts withheld from the packet. They do not affect any conclusion, because the independent covering set and its certificates replace them.

## 4. Findings

### 4.1 Setting and Theorem A hypotheses (README check 1)

- **Field.**
  - σ = κ₃ fixes √−2 = z + z³ and negates √2 = z − z³ and i.
  - Gal(F/K) = {1, κ₃}, since κ₅ and κ₇ negate √−2 (out L4).
- **Groups.**
  - (d): ⟨6 reflections, ζ8·I⟩ has order 92160. The reflection subgroup has order 46080, index 2, and contains all 60 reflections, which form one class of order-2 reflections (out L5, L7). Among irreducible rank-4 reflection groups, order 46080 identifies ST 31. This is a standard table fact; I did not fetch a source, so the *name* "G31" is UNVERIFIED here. The mathematics below uses only the explicit group.
  - (f): ⟨W(F4), τ, iI⟩ has order 4608. The orders are |W(F4)| = 1152 and |M| = |⟨W(F4), τ⟩| = 2304 (out L6, L7).
  - In both cases ⟨χ_U, χ_U⟩ = 1, computed exactly from class sums. The character field is all of Q(ζ8), since none of κ₃, κ₅, κ₇ fixes every trace (out L5–L6).
- **Realization and convention.**
  - U is realized over F by construction: all generator entries lie in Q(ζ8), and τ has entries ±√2/2.
  - The note's item 5 inherits a row-vector convention without re-deriving it (note L45, L50). This is harmless: my certificates use column vectors, i.e. A = U, which Theorem A covers. They do not depend on the note's convention.
- **B1, B2 and N′.**
  - B1 scope: F ∩ ℝ = Q(√2) is Galois, so σ(τ) ∈ ℝ. My exact sign test for |τ| > 2 is the same as the note's.
  - B2: n = 8, and 𝒩 is a product of 4 factors.
  - Item 8 (N′ = 12 versus 11) is correct.
- Verdict: VALID.

### 4.2 Class data (README check 2)

- **(d).** The search covers rank sum 14, N ≥ 11, Chevalley–Weil balance (Σ ages = 7) for every t ∈ (Z/120)^× and a nonzero structure constant (GAP character table). It gives:
  - 175 multisets with CW balance, 112 of them with a nonzero constant, of which 9 are twisted and 103 untwisted (out L10).
  - The 9 twisted rows are exactly rStation 115 Table 1 by N and spectra, with the note's class sizes: L = (240; 0₂,½₂) ⊂ ζ8G31; c ∈ {30, 360, 640, 180} ⊂ G31; L′ ∈ {1440, 2880, 720 (⅛), 720 (⅜)} ⊂ ζ8G31 (out L11–L19, asserted at L42).
  - All structure constants are positive integers.
- **(f).**
  - 218 multisets have CW balance, 84 have a nonzero constant, and 21 are twisted (out L20).
  - Exactly one twisted multiset has special cosets generating G″/W(F4) ≅ C2 × C2: A = (12; iW), B = (72; τW), C = (24; i·τW), with 8 reflections (out L33, L43).
  - In the other 20, all specials lie in W ∪ qW (asserted, out L43).
  - The 24 reflections form a single G″-class (out L7). The two W(F4)-classes of 12 are swapped by τ (out L9).
- Verdict: VALID.

### 4.3 L1–L4 (note L103–L107)

- **L1, L2 (derivation).**
  - σ_j⁻¹ moves the entry at position j+1 left unchanged.
  - For a product-one block X = (s, s): (X, t) ↦ (t, X) under σ_{j+1}σ_j, and nothing changes, since (ss)t(ss)⁻¹ = t.
  - (t, X) ↦ (t, t⁻¹Xt) follows in the same way.
- **L3: my proof.** Fix T with product 1.
  1. Δ² on strands 2..N acts as conjugation by (t₂⋯t_N) = t₁⁻¹, and it fixes t₁. Hence c_{t₁⁻¹}(T) ∈ B_N·T.
  2. ρ = σ₁⋯σ_{N−1} sends T to c_{t₁}(t₂, …, t_N, t₁). Both identities are asserted on tuples at out L62 and L219.
  3. H(T) = {g : c_g(T) ∈ B_N·T} is a subgroup, and H(T·β) = H(T) for every braid β.
  4. By step 1, t₁ ∈ H(T). The rotated tuple lies in B_N·T, since rot T = c_{t₁⁻¹}(T)·ρ.
  5. Hence t₂ ∈ H(T), and by induction every t_i ∈ H(T), so H(T) ⊇ ⟨T⟩.
- **L4** is trivial.
- Verdict: VALID.

### 4.4 (f): Theorem F (README check 3)

- **Pair-free sets.** On the 24 reflections, the pair-free tuple counts are 552, 11 520, 181 440 and 0 for k = 2, …, 5 (out L45–L48).
  - The note's "classes modulo Inn" are **Inn-orbits** of pair-free tuples: 4, 26, 199 (out L46–L47), which agrees with the note.
  - The coarser B_k × Inn-orbit counts are 4, 6, 12.
  - **PF₅ = ∅.** This is what the proof uses: every 5-tuple of reflections braids within B₅ to a tuple with two equal adjacent entries.
- **Cores.**
  - Specials A, B, C in any order, then 4 reflections, product 1, modulo Inn: 62 976 canonical forms (out L49).
  - Under the restricted moves (σ^{±1} among specials, σ^{±2} at the special/reflection junction, σ^{±1} in the reflection block) there are 4 classes: (size, |⟨core⟩|) = (384, 64), (1152, 256), (6144, 256), (55 296, 4608). Exactly one class generates, and it has 55 296 forms (out L50).
- **Exchange.**
  - The numbers of reflections outside ⟨K₀⟩ are 20, 16 and 16.
  - Every exchange search succeeds. The braid words were replayed and checked.
  - The new orders are {256, 4608} and {4608} (out L51–L53).
- **Proof steps 1–5 (note L118–L122).** I re-derived each step.
  - Step 2 uses PF₅ = ∅ twice (8 → 6 → 4 reflections) together with L2.
  - Step 3 needs only the equivariance β(g X g⁻¹) = g β(X) g⁻¹ and the fact that ⟨K⟩ ≠ G″ forces some pair s ∉ ⟨K⟩ (T generates).
  - Step 4 uses L3 on the generating core and L2′ with ⟨K₁⟩ = G″, and the 24 reflections form one class.
  - No Inn/Aut quotient is used in the count.
- **Certificates.** These are my own, on two tuples of Ni(f).
  - T₁ = (K₁, s₀, s₀, s₀, s₀) generates G″ and has product 1. It was certified after one seeded braid, i.e. on a tuple in its B₁₁-orbit: P₀ = x² + (−16z − 32z² − 16z³)x − 1, and 𝒩 of degree 16 with factors (4, mult 4), none cyclotomic (out L55–L56).
  - A second tuple of the same orbit is certified with τ = −14 + 8√2 (out L58–L59).
- **Verdict on Theorem F:** VALID. Ni(f) is a single B₁₁-orbit, and it carries a Theorem A certificate.

### 4.5 (d): structure, base normal form and fibre (README check 4)

- **Structure.**
  - GAP's PCore(G″, 2) has order 128 and is normal. IdGroup(G″/K) = IdGroup(S6) = [720, 763].
  - The kernel of the conjugation action on the 15 fibres r·K ∩ {reflections} (each of size 4) is exactly K. Hence K = O₂(G″), since O₂(S6) = 1 (out L63).
  - Lifts per base element: L 16; c: 30 (image 1), 8, 16, 4; L′: 32, 32, 8, 8; reflections 4 (out L64–L73).
  - G″^ab = C2 × C2 (out L8). This confirms the premise of the note's generation shortcut (L137), although I test generation directly anyway.
- **Base level.**
  - Pair-free tuple counts of reflection images in S6 are 210, 2610, 25 920, 155 520 and 0 for k = 2, …, 6. Their Inn-orbit counts are 2, 8, 44, 216, which matches the note's L153. **Base PF₆ = ∅** (out L74–L78).
  - Core classes (restricted / generating) and exchange case counts, all of which agree with the note's table (L143–L151):

    | configuration | c | core classes / generating | exchange cases | out lines |
    |---|---|---|---|---|
    | (I) | 6 | 10 / 1 | 100 | L80–L81 |
    | (II)-30 | 4 | 6 / 0 | — | L102 |
    | (II)-30 | 6 | 10 / 1 | 100 | L103–L104 |
    | (II)-360 | 4 | 13 / 1 | 136 | L116–L117 |
    | (II)-640 | 4 | 4 / 1 | 25 | L132–L133 |
    | (II)-180 | 4 | 13 / 1 | 136 | L148–L149 |
    | (III)-1440 | 5 | 10 / 1 | 98 | L158–L159 |
    | (III)-2880 | 5 | 7 / 1 | 62 | L171–L172 |
    | (III)-720⅛ | 5 | 7 / 1 | 62 | L181–L182 |
    | (III)-720⅜ | 5 | 7 / 1 | 62 | L206–L207 |

  - Every exchange search succeeds, with replayed braid words.
- **Fibre.** The sizes of F(ḡ)/K equal the note's in all 9 configurations (out L83, L106, L119, L135, L151, L161, L174, L184, L209).
  - K acts through 16 distinct conjugation actions.
  - The product-one count is cross-checked by a second meet-in-the-middle split, and sampled products are recomputed exactly.

### 4.6 Does the representative set meet every component? (the crux of README check 4)

I re-derived D1–D4 and looked for hidden assumptions.

- **D2 (base).**
  - The reduction needs at least 6 reflection images in the block at every extraction. The counts work: 10 → 8 → 6 in (I); 8 → 6 in (II)-30; 8 → 6 → 4 in the other (II); 9 → 7 → 5 in (III).
  - Each base tuple of a T ∈ Ni(𝒞) generates Ḡ, so in step 3 some pair lies outside ⟨K̄⟩. The exchange strictly increases |⟨K̄⟩|, and renormalizing the new core by L1 does not change the group.
  - Base conjugation is realized by braids (L3 at base level), because the base tuple generates Ḡ.
  - So every base tuple is B_N-equivalent, up to conjugation, to ḡ = (K̄₁, τ₀, …, τ₀).
- **D3 (lift).**
  - Choose β with π(βT) = h̄ḡh̄⁻¹ and any lift h of h̄. Then h⁻¹(βT)h ∈ F(ḡ), and it lies in the same component by L3 at the top level, because βT generates G″.
  - The step uses no assumption on the lift beyond π being a B_N-equivariant homomorphism. I assert this on 2000 random products in the script (`d_base`).
- **D4 (Γ′ and K).** Each braid of Γ′ fixes the **marked** tuple ḡ, so it maps F(ḡ) to itself.
  - Equal base entries with different marks never occur in ḡ: L̄, R̄, c̄ and L̄′ lie in distinct S6-classes, or are the identity for c = 30. Mark-swapping is therefore not an issue for these data. My code compares marks in any case.
  - K-conjugation preserves both F(ḡ) and components, by L3.
  - One representative per ⟨Γ′, K⟩-orbit therefore meets every component.
  - Generation is constant on these orbits, so testing one tuple per orbit is legitimate.
- **Γ′ need not be the full stabilizer.** This affects only the sharpness of U, not soundness, and the note says so (L155).

My independent covering sets give the following.

- **Representatives:** 5 for (I); 2, 3, 3, 1 for (II) with c of size 30, 360, 640, 180; 2, 1, 6, 1 for (III) with L′ = 1440, 2880, 720 (⅛), 720 (⅜) (out L84, L107, L120, L136, L152, L162, L175, L185, L210). That is 24 in total (out L215).
- **Generation and certificates.** Every representative generates G″ (closure of order 92160), and every one carries a Theorem A certificate by B2 (out L85–L214).
  - B1 also holds on 4 + 0 + 0 + 3 + 0 + 0 + 1 + 3 + 0 = 11 of them.
  - Some certificates use a scalar z ≠ 1 (z = −1, i, ζ8 or ζ8³), for which P₀ need not be of the form x² − τx + 1. Where it is not, only B2 applies, and B2 certifies them.
  - One certificate has a quartic P₀ (out L124).
- **Comparison with the note's U.** All my values are ≤ the note's (18; 150, 38, 16, 10; 16, 8, 19, 4). This is consistent with the note's U being artefacts of a weaker Γ′ (note L155).
- **New consequence.** This is PROVED from the COMPUTED data, here and unreviewed. For (d)(II) with c = (180; 0₂,¼,¾), (d)(III) with L′ = (2880; 0,¼,½,¾) and (d)(III) with L′ = (720; 0,⅜,½,⅝), the covering set has a single element and Ni ≠ ∅. Each of these three configurations therefore has **exactly one** Hurwitz component (out L216).
- **Still OPEN.** The other six counts satisfy 1 ≤ count ≤ 5, 2, 3, 3, 2, 6 respectively.
- **Verdict on the (d) covering argument:** VALID. It is now independently re-established, with a different and smaller certified covering set.

### 4.7 Certificates: sanity of the engine

- The closed twist formula agrees exactly with Fox calculus on the explicit braid words in three cases:
  - an (f) tuple with z = −1, word length 8 (out L61);
  - a (d) tuple with z = 1, word length 10 (out L217);
  - the exact certificate braid of a (d)(II) representative with z = i, word length 96 (out L218).
- The free-group identity Δ²(x_m) = X x_m X⁻¹ and the invariance of x₁⋯x_N are asserted (out L44).
- In every certificate:
  - dim Z¹_par = 10 and H¹_par = 6;
  - (x − 1)⁴ divides charpoly(M), from B¹;
  - charpoly(M_Q) over Q equals the exact norm ∏κ_t(charpoly_F M);
  - the braid word fixes the tuple.

## 5. Overall verdicts, conditions, and what is not established

| statement | verdict | confidence |
|---|---|---|
| **Theorem F**: Ni(f) is one B₁₁-orbit, and it carries a Theorem A certificate | VALID | 0.92 |
| **(d) covering argument** (D1–D4 plus fibre enumeration), for all 9 configurations: the finite set meets every component, and every member is certified | VALID (re-established with my own set of 24 certified tuples; the note's 279-tuple set is unverifiable but not needed) | 0.9 |
| **Prop. AX (1)**, (f): no descended source with period dimension ≥ 8 for (M·μ4, U, (f)) | VALID, CONDITIONAL | 0.88 |
| **Prop. AX (2)**, (d)(II) and (d)(III), all 8 configurations with N′ = 11: no descended source with period dimension ≥ 8 | VALID, CONDITIONAL | 0.87 |
| **Prop. AX (3)**, (d)(I): no descended source of maximal period dimension 9 | VALID, CONDITIONAL | 0.87 |

Precisely: under (C1) and (C2), no descended source of period dimension N′ − 3 exists over K = Q(√−2) for the following data.

- (G″, U, 𝒞) = (M·μ4, natural 4-dimensional U, (f)), with N′ = 11.
- The eight N′ = 11 configurations of (d) with G″ = G31·μ8.
- The single N′ = 12 configuration (d)(I), maximal dimension 9 only.

For N′ = 11, dimension N′ − 3 is rStation 115's (H3) threshold. Since the Hurwitz space has dimension N′ − 3, "≥ 8" and "= 8" coincide.

**Conditions.**
- (C1) The relevance of these configurations rests on rStation 115 Thm 3, and the source definitions on rStation 75 v2. Both are CLAIMED (unrefereed preprints).
- (C2) Theorem A and Corollary C as stated in `theoremA-propAM.md`, with B1 in its corrected scope and with B2. These were inputs to the review, not re-proved here.
- (C3, now partly discharged) The component arguments L1–L4, Theorem F and D1–D4 have been re-derived and re-computed by this referee alone, independently of the author. A second referee's agreement would discharge (C3) fully.

**Not established** (and not claimed by the note):
- the 8-dimensional divisor case of (d)(I);
- anything about the class (e) W(E8)·μ8;
- exact component counts for (d)(I), (d)(II) with c = 30, 360 or 640, and (d)(III) with L′ = 1440 or 720 (⅛). Only the bounds of §4.6 are known.
- anything about Weil classes or their algebraicity;
- the Zariski-closure question of rStation 115 §6.

The following were also not re-verified here:
- the note's R8 (G31-level PF sets);
- its witness tuples and τ tables;
- the (e) parts of R1, R2 and R5.

## 6. Ideas for backlog

- **Exact (d) component counts.** Replace the random Γ′ by Schreier generators of Stab(ḡ). These could be taken from the B_N-orbit of ḡ at the base level, which is 720-element group data. Alternatively, evaluate a lifting invariant (for example in a Schur-type cover of S6 pulled back through G″ → S6) on the 24 representatives. Either route could turn the bounds 5, 2, 3, 3, 2, 6 into exact counts. The computation costs about 3 minutes, so a full stabilizer computation looks feasible.
- **Minimal-central-power twists.** In the committed run, certificates built with the least q such that Pᑫ is scalar needed between 10 and 271 block-pair tries (out L85–L211). In exploratory scratch runs, which are not part of the committed output, full-order powers with Pᵒ = 1 failed on several tuples (HEURISTIC). The cost of the minimal-power choice is a possibly non-reciprocal P₀, so B1 is unavailable and only B2 applies. This may make the 11 (e) configurations cheaper, once a component reduction for (e) exists.
- **Divisor case for (d)(I).** This needs a statement about monodromy restricted to an 8-dimensional subvariety of the 9-dimensional Hurwitz space. One candidate is to restrict to boundary strata where two reflections collide (σ_i² with equal entries) and to test the twist on the induced N′ = 11 data.
- **A second blind referee** on the same three (d) configurations with exactly one component. Their counts here rest only on this script.

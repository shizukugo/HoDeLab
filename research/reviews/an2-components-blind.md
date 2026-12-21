# AN2 · Blind audit of the one-component proofs (packet p2-components)

**Reviewer:** sub-agent `AN2ComponentsBlind` (Phase AN, blind review 2 of 2). Date of run: 2026-12-21.

**Blindness statement.** My only project input was `/tmp/an-packets/p2-components.md`. I did not open, list or grep any other file in `/tmp/an-packets/` or anything under `/Users/shizuku/Desktop/HoDeLab/`, apart from writing this file. I read no notes, reviews, scripts, records or checkpoints, ran no git command and spawned no sub-agents. All scratch work is in `/tmp/an-rev-2/`. Every spot-check script there is my own, written from scratch.

**Packet sha256 (recomputed with `shasum -a 256`):** `b550591e2ffd7c67079322b75aad35801ad2cb2ab685db2c1a48d2cd7cb6aef6`

**Sources fetched in this run:**
- [DL24] T. Douvropoulos, J. B. Lewis, "Hurwitz Orbits on Reflection Factorizations of Parabolic Quasi-Coxeter Elements", Electron. J. Combin. 31(1) (2024), #P1.27.
  - URL: https://www.combinatorics.org/ojs/index.php/eljc/article/download/v31i1p27/pdf
  - Fetched PDF sha256: `5c971d745fdbd5a053f832dfeb36c78b36809bfb8d0e293f3c1037a6cf3b0ef8`.
- [LR16] J. B. Lewis, V. Reiner, "Circuits and Hurwitz action in finite root systems", arXiv:1603.05969v2 (stamped "11 Apr 2016").
  - URLs: https://arxiv.org/pdf/1603.05969v2 (PDF, sha256 `a95dba74693389e8661684e6daadbf25ca323d6eb679f91563e924908c51a2a0`) and https://arxiv.org/abs/1603.05969v2 (title check).
  - Journal version, as listed in the DL24 bibliography: New York J. Math. 22 (2016) 1457–1486.
- No other sources. [WY23] (Wegener–Yahiatene) was **not** fetched.

**Label usage.**
- PROVED (reviewer): an argument I give here.
- COMPUTED (reviewer): the exact output of one of my scratch scripts (listed in §7).
- COMPUTED (packet): a finite fact the packet asserts, whose code I have not seen.
- CITED: from DL24 or LR16 as fetched.
- Step verdicts are VALID / GAP (repairable or structural) / FALSE, each with a confidence in [0, 1].

---

## 0. Verdict

| Family | Overall verdict | Confidence | Main reason |
|---|---|---|---|
| **(a)** G₂₇, 12 reflections, over Q(√−15) (Part I §3) | **VALID** | 0.95 | Every lemma checks line by line. All finite inputs the proof uses were **independently reproduced** by me: the 3.A6 structure; the G₂₇ = ρ(Q) × ⟨−1⟩ model with 45 reflections −q; PF₂–PF₅ counts; PF₆ = ∅; no product-one tuple in PF₄; Möbius count 15 330 060; and a quotient-free union-find showing that one move-class has exactly 15 330 060 generating multisets. |
| **(c)(I)** W(H₄)×μ₃ with [L4, L5, 10 refl.] over Q(√−15) (Part I §4) | **VALID with repairable (cosmetic) gaps** | 0.93 | The logic is sound. Three wording repairs are needed (R2, R3, R5). Reproduced by me: the C1 class data; PF₂–PF₄ counts; PF₅ = ∅; the 5 core classes with exactly the packet's form and tuple counts and orders; and the exchange step for every (K, s) with my own representatives, with the packet's histograms reproduced exactly. |
| **(b)(I), (b)(II)×4, (b)(III)** W(H₄)·μ₄ over Q(√−5) (Part II) | **VALID with repairable gaps, conditional on unreproduced COMPUTED inputs** | 0.88 for the logic; the conclusion also needs the COMPUTED inputs in §9 | The lemmas are correct, and DL24 Thm 18 and LR16 Cor 1.4 are used within their hypotheses. Lemma 3 states a general Schreier formula that is not the Schreier set in general (R1); I prove it gives the correct group in all six classes, so no conclusion changes. For (b)(I) I reproduced the whole Table 5.1 (17 classes, orders, ℓ, pqC, #R, 66 nodes, B = ∅). The connectivity (Lemma 7) and all (b)(II)/(b)(III) data are **not** reproduced. |

No FALSE step was found. No structural gap was found.

The identification "B_N-orbit = connected component of the fine Hurwitz space" is outside this audit (see §11). Whichever of the two standard conventions is used (Ni or Ni/Inn), the count is the same, because L3 and Lemma 2 show that Inn(G″) fixes every orbit.

---

## 1. Part I · family (a): G₂₇ with 12 reflections (packet lines 26–143)

| Item (packet line) | Verdict | Conf. | Line-level justification |
|---|---|---|---|
| L1 (l.28–32) | VALID | 0.99 | σ₂ on (s, t) at positions 2, 3 gives (sts⁻¹, s), so the tuple is (s, sts⁻¹, s). σ₁ then gives (s·sts⁻¹·s⁻¹, s, s) = (t, s, s), using s² = 1. COMPUTED (reviewer): all 45² pairs in Q, and all 60 × 100 (reflection, reflection or C40) pairs in W. |
| L2(1) (l.36–38) | VALID | 0.99 | σ_m, …, σ₁ carry t leftward and conjugate it by x_m, then …, then x₁. Net: (x₁⋯x_m) t (x₁⋯x_m)⁻¹ = t. The x_j are unchanged. COMPUTED (reviewer): m ∈ {2, 3, 4, 6}, 50 random blocks each, in Q and in W. |
| L2(2) (l.36–40) | VALID | 0.99 | σ₁⁻¹…σ_m⁻¹ moves t right; t is conjugated by the product, which is 1, giving (X, t). Then σ_m⁻¹…σ₁⁻¹ moves t back left unchanged, and each x_j becomes t⁻¹x_j t. Checked as for L2(1), plus all 45² cases of the word [−1, −2, −2, −1]. |
| L2′ (l.44) | VALID | 0.97 | A product-one block X passes any entry in either direction with both sides unchanged (L2(1) and its inverse). Next to an entry y, L2(2) conjugates X by y⁻¹. Inverses come from finite order, so the reachable conjugators form all of ⟨Y⟩. Other entries and blocks are not moved. |
| L3 (l.46–54) | VALID | 0.99 | The rotation word moves t₁ right, conjugating it by t₂⋯t_n = t₁⁻¹, so t₁ is unchanged. The second half moves t₁ back, conjugating each t_j by t₁. Result: t₁⁻¹Tt₁. With rotations, conjugation by every entry is available, hence by all of ⟨T⟩. COMPUTED (reviewer): 30 random product-one 12-tuples in Q and in W. |
| L4 items 1–4 and the search (l.56–66) | VALID | 0.95 | (1) A braid on k−1 consecutive strands is a braid on k strands, so sub-blocks of non-reducible tuples are non-reducible. (3) Conjugate x so that its prefix (in PF_{k−1}) becomes canonical. (4) and the use of canonical forms: if β(gxg⁻¹) has an equal adjacent pair, so does g⁻¹β(gxg⁻¹)g = β(x). Hence reducibility is a property of B_k × Inn-orbits. The search's failure test (an equal pair, or a (k−1)-sub-block ∉ PF_{k−1}) is sufficient for reducibility. Success means the whole finite orbit has no equal adjacent pair: for k ≥ 3 every adjacent pair lies in the prefix or the suffix. The candidate set c + (r) is complete by (3). The search is therefore exact. I reimplemented it and cross-checked it against an exhaustive B_k-orbit enumeration for k ≤ 4 (§7). |
| COMPUTED A1 (l.72–76) | reproduced | 0.98 | GAP: the unique perfect group of order 1080 with |Z| = 3 has degree 18, Q/Z ≅ A6, 45 involutions in one class. The Dixon representation of degree 3: ⟨ρ(Q), −I⟩ has order 2160, ρ(Q) ∩ ⟨−I⟩ = 1, det ρ = 1, and there are exactly 45 pseudo-reflections, all of the form −q with q an involution. |
| Lemma A1 (l.78–87) | VALID | 0.97 | Product: c¹² = 1. Hurwitz moves: the C₂-coordinate is central. Generation: if H ∩ (1×C₂) = 1, the projection H → Q is injective and onto, and its inverse composed with pr_{C₂} would give a nontrivial homomorphism Q → C₂, impossible since Q is perfect. Bijectivity on classes follows from A1. |
| Inn(Q) ≅ A6 faithful on C (l.87) | reproduced | 0.99 | The group of conjugation permutations of the 45 involutions has order 360. |
| PF table §3.2 and "no product-one tuple in PF₄" (l.89–99) | reproduced | 0.98 | Mine: 8 / 1980; 230 / 81180; 5304 / 1909440; 864 / 311040; PF₆: 0 surviving candidates. There are 9945 product-one 4-tuples of involutions, and 0 of them lie in PF₄. |
| Prop A2 (l.103–115) | VALID | 0.97 | m ≥ 6: the first six entries of Y form a 6-tuple over C; PF₆ = ∅, so a braid on those strands creates an equal adjacent pair inside Y. By L1 this pair moves right inside Y with the other entries unchanged; Y′ keeps product 1. m = 4: the B₄-orbit of a product-one Y consists of product-one tuples, so Y ∉ PF₄. m = 2: b = a⁻¹ = a. m is always even. The chain 12 → … → 0 terminates. |
| Move (i) (l.121) | VALID | 0.98 | Pairs pass single entries unchanged (L1 and its inverse), so pairs can be permuted. |
| Move (ii) (l.122) | VALID | 0.98 | Explicitly: D --[2,1]--> (s_j, s_i, s_i, s_j, …) --[−1,−2,−2,−1]--> (s_j, c, c, s_j, …) --[−1,−2]--> (c, c, s_j, s_j, …), with c = s_j s_i s_j. COMPUTED (reviewer): asserted on 30 random doubled tuples. |
| Move (iii) (l.123) | VALID | 0.95 | Applying (ii) with a fixed j to every i ≠ j conjugates all pairs by s_j; pair j is fixed by c_{s_j}. Composites give conjugation by any word in the s's, i.e. all of ⟨multiset⟩ = Q. Alternatively use L3. |
| Use of the multiset count A4 (l.125–131) | VALID | 0.96 | Moves (ii) preserve ⟨multiset⟩. The searched set is a union of Inn-orbits (by (iii)), and distinct canonical forms are distinct orbits. So "Σ 360/|Stab| over reached classes = number of all generating multisets" forces "reached = all". Reproduced independently: Möbius count 15 330 060 over the 501 subgroups of A6 (330 involution-generated, including the trivial group). This uses generation in Q ⟺ generation in A6, which holds because Q is perfect with central Z. A quotient-free union-find in C over all 15 890 700 multisets shows that the move-class of a generating start multiset has exactly 15 330 060 elements. |
| Theorem A (l.133–137) | VALID | 0.95 | Upper bound: A2 and §3.4. Lower bound: Ni(a) ≠ ∅ also follows without witnesses, since a generating multiset exists. |
| §3.5 (l.139–143) | not used; spot-checked | — | M(3.A6) = Z/2 and M(A6) = Z/6 were confirmed in GAP; M(G₂₇) was not checked. The equivalence "Ni(a) ↔ A6-tuples with trivial Z/3 lifting invariant" is correct (PROVED by reviewer: unique involution lift, product of lifts ∈ Z, generation transfers since Q is perfect). Not needed, since the upper bound is 1. |

---

## 2. Part I · family (c)(I): W(H₄)×μ₃ with [L4, L5, 10 reflections] (lines 145–240)

| Item (line) | Verdict | Conf. | Justification |
|---|---|---|---|
| Lemma C1 setting (l.151–157) | VALID; data reproduced | 0.98 | W is real and ωI is not, so W ∩ μ₃I = 1. GAP: |W| = 14400. There are 440 elements of order 3: C40 is one class of 40 with charpoly (x²+x+1)², and the other class has 400. |
| C1(1) (l.159, 166) | VALID | 0.97 | ζw has spectrum (1,1,ω,ω), so w has spectrum (ζ̄,ζ̄,ωζ̄,ωζ̄). This multiset is closed under conjugation only for ζ = ω̄. Then w has spectrum (ω,ω,ω̄,ω̄), so w ∈ C40. The converse is immediate. GAP: the elements of G″ with charpoly (x−1)²(x−ω)² are exactly ω⁻¹C40, one G″-class of 40; similarly ωC40. |
| C1(2) (l.160, 167) | VALID | 0.98 | If ζ ≠ 1, ζw would need the non-real eigenvalue ζ̄ of the real matrix w with multiplicity 3, and its conjugate with multiplicity 3 as well; 6 > 4. GAP: the pseudo-reflections of G″ are exactly the 60 reflections of W. |
| C1(3) (l.161–172) | VALID | 0.96 | Scalars are central and travel with their entries, and ω̄ω = 1. Generation: π: G″ = W × μ₃ → W is onto on H, and H ∩ W ⊴ H. So [W : H∩W] divides [H : H∩W] = 3. W is generated by involutions, so it has no normal subgroup of index 3. Hence W ⊂ H, then ω̄ ∈ H, so H = G″. |
| PF table §4.2 (l.173–180) | reproduced | 0.98 | Mine: 4 / 3540; 53 / 199800; 1406 / 9563400 (the exhaustive enumeration agrees for k ≤ 4); PF₅: 0 surviving candidates out of 1406 × 60. |
| Prop C2 (l.184–193) | VALID | 0.96 | Moving L4 then L5 to the front conjugates them, so class and mark are kept. Three rounds of "PF₅ = ∅ on positions 3..7, then L1 to the end of the unpaired block" leave 4 unpaired reflections. The core has product 1. Cosmetic issue: the core is defined here with L4, L5 first, but C3/C4 use cores in every arrangement (R2). |
| §4.4 classification (l.195–207) | reproduced | 0.97 | Mine: 5 classes of B₆ × Inn(W), over all arrangements, with (|⟨core⟩|, forms, tuples) = (36, 360, 2 592 000), (18, 540, 1 296 000), (576, 1620, 11 664 000) twice, and (14400, 16200, 116 640 000). Exactly one class generates. 678 canonical forms have L4, L5 first, and there are 20 340 forms in total. The packet's "678" refers to the former and the column sum to the latter (R5). |
| "Generating cores form one B₆-orbit" (l.209) | VALID | 0.97 | L3 on a product-one 6-tuple with ⟨K⟩ = W realizes every Inn(W)-conjugation by braids. The classes include all arrangements and marks. |
| C4 (l.213–220) | reproduced (with my representatives) | 0.95 | For my representatives and every s ∉ ⟨K⟩ (57, 54, 48 + 48 cases), a witness was found. Histograms: 18 → 36 (3), 576 (18), 14400 (36); 36 → 576 (18), 14400 (36); 576 → 14400 (96). These are identical to the packet's. With my representatives, each already contains an adjacent equal reflection pair, so the witness is at depth 0. The packet's node counts (140, 2481) depend on the representative and are not comparable. |
| Lemma C3 (l.222–229) | VALID | 0.94 | Some s_i ∉ ⟨K⟩, by generation invariance. L1 brings that pair next to K. K = β(gK_rep g⁻¹), so ⟨K⟩ = g⟨K_rep⟩g⁻¹ and s′ = g⁻¹s_i g ∉ ⟨K_rep⟩. "Followed by conjugation" is not a braid on the 12-tuple. It is harmless, because braids commute with conjugation and the target properties (equal adjacent pair; |⟨complement⟩|) are conjugation-invariant; alternatively apply L3 (R3). The B₈-braid leaves positions 9..12 unchanged. The orders strictly increase in {18, 36, 576, 14400}, so the process terminates at W. |
| Theorem C (l.231–238) | VALID | 0.94 | After C3, ⟨K⟩ = W (W-parts). L2′ conjugates each pair by ⟨K⟩ ⊇ W, and the 60 reflections form one W-class, so every s_i can be made s₀. B₆ acting on positions 1..6 does not touch the pairs. The generating cores form one B₆-orbit, covering all arrangements and marks. Lower bound: ⟨K₁⟩ = W gives (K₁, s₀⁶) ∈ Ni(c). |

---

## 3. Part II · W(H₄)·μ₄ = ⟨W, iI⟩ over Q(√−5) (lines 246–470)

| Item (line) | Verdict | Conf. | Justification |
|---|---|---|---|
| Model and class table (l.248–273) | reproduced | 0.98 | GAP: |G″| = 28800 and |Z(G″)| = 4. Each of the 7 rows is the full set of elements of its coset with the stated charpoly, forms a single G″-class, and has the stated size and centralizer order (60/480, 60/480, 450/64, 400/72, 144/200, 144/200, 1800/16). L = {iw : w² = −1}, all involutions. The pseudo-reflections of G″ are exactly the 60 reflections of W. |
| R-classes = component reflection sets; 2760 subgroups (l.287–288) | reproduced | 0.97 | There are 2760 closed reflection sets (reflection subgroups, including the trivial one). For each, the R-conjugacy orbits equal the components of the non-commuting graph. Component sizes are only in {1, 3, 5, 6, 10, 12, 15, 60}, i.e. A1, A2, I2(5), A3, A4, D4, H3, H4. Independently: every rank-2 reflection subgroup lies in a parabolic of type A1², A2 or I2(5), so no even dihedral component occurs. |
| Node (l.289) | VALID | 0.93 | Conjugation by G″ equals conjugation by W, because iI is central. It transports (specials, R, μ) and preserves pqC-ness of x. μ = counts per component is exactly DL24's "multiset of H-conjugacy classes", since each component carries one R-class. |
| pqC test (l.291–294) | VALID | 0.95 | By DL24 Lemma 2 (Carter), t ≤_T x ⇔ t ∈ W_x, and ℓ(tx) = ℓ(x) − 1 is the definition of ≤_T for a reflection. "Some reduced factorization generates W_x" implies pqC by DL24 Def. 5. By DL24 Prop. 6, testing one reduced factorization is decisive in both directions. Misclassifying a pqC x as non-pqC would only cost escape work; the dangerous direction (non-pqC called pqC) is excluded. Spot-check (PROVED by reviewer): x = −1 is non-pqC. Any reduced factorization of −1 into 4 reflections forces pairwise orthogonal roots, hence A1⁴ ≠ W = W_{−1}. This agrees with row (53). |
| Lemma 1 (l.313) | VALID | 0.98 | σ_j⁻¹: (a, b) ↦ (b, b⁻¹ab), so b moves left unchanged. Moving specials left in order passes only block entries, which stay reflections. |
| Lemma 2 (l.315–325) | VALID | 0.97 | (a): as L3. (b): one pass σ₂…σ_{N−1}, applied left to right, maps (h₁, …, h_k) to h₁·(h₂, …, h_k, h₁)·h₁⁻¹. By induction, k passes give conjugation by h₁⋯h_k = g₁⁻¹. COMPUTED (reviewer): asserted on 30 random 12-tuples in Q and in W with the packet's convention. {g : c_g(O) = O} is a subgroup containing every entry, hence all of G″. Minor point: the word-reading convention (left to right) is stated in Part I but not in Part II. The full twist is central in B_{N−1}, so either reading gives conjugation by h^{±1}, which suffices. |
| Lemma 3 (l.327–333) | **GAP (repairable)**; VALID in all six classes | 0.90 | With transversal {1, L₁}, the Schreier generators of a generator s are: for s ∈ W, s and L₁sL₁⁻¹; for s ∉ W, **sL₁⁻¹** and L₁s, and **L₁²** for s = L₁. The packet writes sL₁ and omits L₁². These agree when L₁² = 1, which covers (b)(I), (b)(II) and (b)(III) with L first. For (b)(III) with order (c, L, …), c of order 4: x = (cL)⁻¹ = Lc⁻¹ ∈ R. The packet's group contains Lc and Lc⁻¹, hence c² = (Lc⁻¹)⁻¹(Lc). So it equals the true H ∩ W (PROVED by reviewer). The packet's group is always ⊆ H ∩ W. "H = G″ ⟺ H ∩ W = W" and "order > 7200 ⇒ W" are correct. (b)(I) specialisation: E = {L₂L₁, L₁L₂} = {x, x⁻¹} ⊂ R, correct. See R1. |
| Lemma 4 (l.335) | VALID | 0.92 | The same specials give the same x. The blocks are W-reflection factorizations of x generating the same R with the same per-component counts. DL24 Thm 18 applies (hypothesis table, §5). B_n = ⟨σ_{m+1}, …, σ_{N−1}⟩ moves only block positions and preserves the block product. The extension to conjugate nodes is by Lemma 2: c_g(T) has the same node as T′, so T ∼ c_g(T) ∼ T′. x = 1 (row (0)) is pqC: the empty factorization generates the trivial parabolic. |
| Lemma 5 (l.337–354) | VALID | 0.90 | (i) and (ii) are necessary. (iii): commuting entries swap; R = ∏R_j is an internal direct product, so the R_j-entries multiply to x_j and generate R_j. Parity follows from the determinant. LR16 Cor 1.4 applies in W to x_j. The generated group is a Hurwitz invariant. At least rank R_j reflections are needed to generate R_j. ℓ_j = #(f₀ ∩ R_j) is correct (PROVED by reviewer): grouping f₀ by component gives factorizations of each x_j, so Σℓ(x_j) ≤ ℓ(x) = Σ#(f₀∩R_j) and #(f₀∩R_j) ≥ ℓ(x_j), with equality throughout. "f₀ ⊂ R" holds automatically for pqC x (Carter plus DL24 Cor. 9). Working up to the stabilizer of the special tuple is correct. Completeness also needs the special-tuple enumeration to cover all arrangements of the specials (COMPUTED, packet). The counts are consistent with that: 1074 ≥ 3·60·60·450/7200, and so on. |
| Lemma 6, single move and B (l.356–358) | VALID | 0.90 | Moving r left past s_m, …, s_{k+1} conjugates those specials by r. Then comes σ_k^{±2}, then Lemma 1. The new specials depend only on (specials, r, p, ±), so B depends only on the specials. COMPUTED (reviewer): implementing exactly this reading reproduces B = ∅ for all 9 non-pqC (b)(I) classes. |
| (E1) (l.359) | VALID | 0.95 | If all block entries were in B, then R = ⟨block⟩ ⊆ ⟨B ∩ R⟩ ⊆ R would be an admissible R generated by B ∩ R. Contrapositive. |
| (E2) (l.360–363) | VALID | 0.90 | LR16 Cor 1.4 applies to the block: n − ℓ(x) ≥ 8 − 4 > 0, with even parity, so there is at least one pair. The pair passes entries in both directions unchanged (L1). L2(2) next to a special s conjugates the pair by s⁻¹; inverses come from finite order. So the pair value runs over its ⟨specials⟩-orbit, with every other entry unchanged. That orbit is not contained in B, so some block entry ∉ B, and then (E1)'s single move applies. |
| Lemma 7 (l.366–370) | VALID (logic) | 0.92 | Each tested braid maps rep(N) to some T′ in the same orbit. If T′ ∈ 𝒯₀ has pqC x′, its node is conjugate to a listed N′ (Lemma 5), and rep(N′) ∼ T′ by Lemmas 2 and 4. So the edges are sound. Connectivity itself is COMPUTED (packet), not reproduced. |
| Theorem 1 (l.372–378) | VALID, conditional on COMPUTED inputs | 0.88 | Lemma 1, then Lemma 6, then Lemma 5 (node conjugate to a listed node), then Lemmas 2 and 4, then Lemma 7. Non-emptiness comes from the realized node representatives (asserted generating). |
| Table 5.1 for (b)(I) (l.388–404) | reproduced | 0.95 | Mine: 17 classes, orbit sizes summing to 3600. pqC: x = 1 (orbit 60, #R = 28, 51 nodes); order 2, ℓ = 2 (orbit 1800, #R = 5, 9 nodes); 2 × order 6 and 4 × order 10, all ℓ = 4, #R = 1, 1 node each. Total **66** nodes, counted via Lemma 5 (i)–(iii) up to the stabilizer; realizability not re-checked. Non-pqC: x = −1; 2 × order 3; 2 × order 4; 4 × order 5, all ℓ = 4. B = ∅ for all 9. |
| Table 5.2 arithmetic (l.406–415) | consistent | — | pqC + (E1) + (E2) = total in every row: 8+9 = 17; 957+117 = 1074; 990+158+52 = 1200; 516+122+10 = 648 twice; 30+2 = 32. |
| §5.3, §5.4 (B1 certificates, Hodge data) | not audited (out of scope) | — | Not part of the component question. |

### Answers to the specific checks in the assignment
- **Pair-free search: sound?** Yes. Reducibility is a B_k × Inn invariant, and the candidate set is complete. The failure test is sufficient, and success requires a complete finite orbit. PF₆(Q) = ∅, PF₅(W) = ∅ and the PF₄ product-one fact were all reproduced.
- **Does the reduction to doubled tuples terminate?** Yes: 12 → 0 in steps of 2. m ≥ 6 uses PF₆ = ∅; m = 4 uses the product-one fact; m = 2 is automatic.
- **Do the doubled-tuple moves follow from L1/L2?** Yes, by the explicit word in §1; checked.
- **Does "search count = Möbius count" prove one class?** Yes, given that moves preserve generation and the reached set is Inn-closed. Reproduced independently without the quotient.
- **Does the exchange lemma terminate, and does it cover all marks and orderings?** Yes. Strict growth in a finite set of orders. The §4.4 classes were computed over all arrangements and both marks. L2′ frees the pairs; L3 identifies the B₆ × Inn classes with B₆-orbits for generating cores.
- **Is B_n embedded in B_N correctly?** Yes: σ_{m+1}, …, σ_{N−1} act only on block positions.
- **Is the node-up-to-conjugation definition, with Lemma 2, correct?** Yes.
- **Lemma 5?** Correct; see the table.
- **Lemma 6 and (E2)?** Correct.
- **Do the Lemma 7 edges identify orbits?** Yes.
- **Lemma 3 Schreier argument?** The general formula is misstated (R1). It is harmless in all six classes.

---

## 4. Cited statements: verbatim check (packet Part III)

| Packet claim | Fetched text | Match |
|---|---|---|
| DL24 Conjecture 1, p. 2 | p. 2: "Let *W* be a finite Coxeter group and *g ∈ W* an arbitrary element. Then two reflection factorizations of *g* belong to the same Hurwitz orbit if and only if they generate the same subgroup *H* ≤ *W* and have the same multiset of *H*-conjugacy classes." | verbatim ✓ (CITED) |
| DL24 Theorem 18, §4 | p. 13, §4 "Main result": "Theorem 18. Conjecture 1 is true whenever g is a parabolic quasi-Coxeter element in the finite Coxeter group W." | verbatim ✓ |
| DL24 Definition 5, p. 6 | p. 6: "Definition 5 (Parabolic quasi-Coxeter elements). In a finite Coxeter group *W*, we call an element *g ∈ W* a *parabolic quasi-Coxeter element* if it admits a reduced reflection factorization *g = t₁⋯t_k* whose factors *t_i* generate a parabolic subgroup of *W*." | The packet quotes a verbatim substring; the opening clause "In a finite Coxeter group W," is omitted. Harmless ✓ |
| DL24 Lemma 2 (Carter), p. 4 | p. 4: "ℓ^red_W(g) = codim(V^g) and for a reflection t ∈ W, the following are equivalent: (1) t ≤_T g (2) V^t ⊃ V^g (3) t ∈ W_g." | ✓ |
| DL24 Lemma 4 restates LR16 Cor 1.4; uniform proof by [WY23] | p. 5: "The proof given in [LR16] relies on the classification of finite Coxeter groups, but recently Wegener and Yahiatene gave a uniform proof [WY23]. Lemma 4 ([LR16, Cor. 1.4]). Let W be a finite Coxeter group …" | ✓ ([WY23] itself UNVERIFIED) |
| LR16 Cor 1.4 (arXiv v2, §1) | p. 2: "Corollary 1.4. If ℓ_T(w) = ℓ, then every factorization of w into m reflections lies in the Hurwitz orbit of some t = (t₁,…,t_m) such that t₁ = t₂, t₃ = t₄, … t_{m−ℓ−1} = t_{m−ℓ}, and (t_{m−ℓ+1},…,t_m) is a shortest reflection factorization of w." | verbatim ✓ |
| LR16 setting | Abstract and §1: "In a finite real reflection group …"; §1: "When W is a finite real reflection group of rank n and T is the set of all of its reflections …"; §4 heading "Non-minimal factorizations, and proofs of Lemma 1.3 and Corollary 1.4". | ✓ |
| Hurwitz conventions | DL24 (1.1): σ_i(…, g_i, g_{i+1}, …) = (…, g_{i+1}, g_{i+1}⁻¹ g_i g_{i+1}, …), with the inverse in (2.1). LR16 (1.1): the same, with a^b = b⁻¹ab. | The packet's σ_j is DL24's and LR16's σ_j⁻¹, so the generated groups, and hence the orbits, are the same ✓ |

Dependence notes (CITED):
- LR16's Lemma 1.2 for H₃ and H₄ rests on computer calculations (LR16 §3.6).
- DL24 Thm 18 uses [Ber11] for dihedral groups and an exhaustive computer check in Lemma 13 for exceptional types (DL24 pp. 10–11 and 13).

Both are peer-reviewed publications and are accepted here as CITED.

---

## 5. Cited-theorem hypothesis table

| Theorem | Hypothesis | Status | Note |
|---|---|---|---|
| DL24 Thm 18 | W is a finite Coxeter group | **satisfied** | W(H₄), generated by s_i = I − E_ii A; reproduced |W| = 14400. |
| | "Reflections" = conjugates of the simple generators | **satisfied** | 60 elements, one class (GAP). These are exactly the U-reflections of G″ in both Part I (μ₃) and Part II (μ₄), by GAP and by the C1(2) argument. |
| | Two reflection factorizations of the same g | **satisfied** | g = x = (s₁⋯s_m)⁻¹ ∈ W, and the same specials give the same x. The block is a tuple of W-reflections with product x. x ∈ W because −I ∈ W, so L₁L₂ = −w₁w₂ ∈ W. |
| | g is pqC in W | **satisfied where used, conditional on COMPUTED (packet)** | The test direction is sound (§3). Reproduced for the 17 (b)(I) classes only. |
| | Same generated subgroup H | **satisfied** | By the node definition (R). |
| | Same multiset of H-conjugacy classes | **satisfied** | R-classes = component reflection sets (reproduced over all 2760 subgroups); μ = per-component counts. |
| | Same factorization length | **satisfied** | Implied by the equal multisets. |
| | Hurwitz-move convention | **satisfied** | The packet's σ = DL24's σ⁻¹; identical orbits. |
| | The theorem's own proof (classification-dependent inputs) | CITED | DL24 Lemma 13 (computer check for exceptional types) and [Ber11]. |
| LR16 Cor 1.4 | Finite real reflection group, T = all reflections | **satisfied** | W(H₄) acts on R⁴ and is essential (−I ∈ W), as required by LR16 Def. 2.2. |
| | w arbitrary; m ≥ ℓ_T(w), with m ≡ ℓ mod 2 implicit | **satisfied** | Lemma 5: w = x_j, m = n_j. (E2): w = x, m = n ≥ 8 > ℓ(x). |
| | ℓ_T is the reflection length in W | **satisfied** | The packet's ℓ_j = #(f₀ ∩ R_j) equals ℓ_W(x_j) (proved in §3). |
| | Uniform proof [WY23] | UNVERIFIED | Not fetched. Not needed: LR16's classification-based proof covers H₄. |
| Embedding B_n ⊂ B_N | Moves only inside the block | **satisfied** | ⟨σ_{m+1}, …, σ_{N−1}⟩. |

---

## 6. Required repairs

| # | Where | Type | Repair |
|---|---|---|---|
| R1 | Part II Lemma 3, l.330 | **repairable** (no conclusion changes) | Replace E by the true Schreier set: {s, L₁sL₁⁻¹ : s ∈ W special} ∪ {sL₁⁻¹, L₁s : s ∉ W special, s ≠ L₁} ∪ {L₁²}. Then add the one-line argument that in all six classes the implemented group is the same. For (b)(III) with c first: Lc⁻¹ = x ∈ R, so c² = (Lc⁻¹)⁻¹(Lc) lies in the implemented group. If the code implements the formula as printed, that argument certifies its output; no recomputation is needed. |
| R2 | Part I Prop C2 / §4.4 | repairable (cosmetic) | Define a core as any product-one 6-tuple of type {L4, L5, R⁴} in any arrangement. Lemma C3 produces K′ in arbitrary arrangements, and §4.4 classifies over all of them. |
| R3 | Part I Lemma C3, "followed by conjugation" | repairable (cosmetic) | State that the B₈-braid β′ found for (K_rep, s′, s′) is applied to g(K_rep, s′, s′)g⁻¹ directly. Braids commute with conjugation and the target properties are conjugation-invariant. Alternatively invoke L3 on the 12-tuple. |
| R4 | Part I §1 and Part II §2: "component = connected component of the fine Hurwitz space" | out of scope; repairable | Give a citation or a reference to the criterion's own setup. Note explicitly that Inn(G″) fixes every orbit, so Ni and Ni/Inn give the same count. |
| R5 | Part I §4.4, "678 canonical forms" next to a column summing to 20 340 | repairable (wording) | Say "678 canonical forms with L4, L5 in positions 1, 2; 20 340 over all arrangements". Both are reproduced. |
| R6 | Part II Lemma 5 | repairable (exposition) | Note that "f₀ ⊂ R" is automatic for pqC x (Carter plus DL24 Cor. 9), and that ℓ(x_j) = #(f₀∩R_j) follows from subadditivity. Also note that the special-tuple enumeration covers every arrangement of the specials. |
| R7 | Part II Lemma 2 | repairable (cosmetic) | State the word-reading convention (left to right, as in Part I). |

No structural repairs are required.

---

## 7. Spot-check computations (all mine; exact arithmetic; scratch in /tmp/an-rev-2/)

Commands, each run in `/tmp/an-rev-2`. Every Python and C output ends with `ALL ASSERTIONS PASSED`. Each was rerun and compared with `cmp`; all were byte-identical.

| Script | Command | Wall | What it checks |
|---|---|---|---|
| `spot.g` | `~/opt/gap-4.14.0/gap -q -b spot.g > spot.out` | 22.6 s | 3.A6 structure, multipliers, Möbius count, 330 involution-generated subgroups; W(H₄) classes, C40, L4/L5 (μ₃); Part II class table (μ₄). Exports the permutations. |
| `g27.g` | `gap -q -b g27.g > g27.out` | 1.8 s | Dixon representation of degree 3; G₂₇ = ρ(Q) × ⟨−I⟩; 45 reflections of the form −q. |
| `spot.py` | `python3 spot.py > spot_py.out` | 41.3 s | L1, L2, L3, Lemma 2(a)(b), move (ii); PF_k for Q (k ≤ 6) and W (k ≤ 5) by the recursive search, cross-checked exhaustively for k ≤ 4; PF₄ product-one fact. |
| `core.py` | `python3 core.py > core.out` | 28.3 s | §4.4 classes over all arrangements. |
| `exch.py` | `python3 exch.py > exch.out` (after core.py) | 28.2 s | C4 witnesses for every (K, s). |
| `ms_prep.py`, `ms.c` | `python3 ms_prep.py > ms_prep.out && cc -O2 -o ms ms.c && ./ms > ms.out` | 13.4 s | Quotient-free union-find over all 15 890 700 6-multisets under moves (ii). |
| `rsub.py` | `python3 rsub.py > rsub.out` | 13.0 s | 2760 reflection subgroups; R-classes = components; component types. |
| `bI.py` | `python3 bI.py > bI.out` | 85.2 s | (b)(I) Table 5.1: classes, x, ℓ, pqC, #R, nodes via Lemma 5 (i)–(iii), escape sets B. |

Verbatim key output excerpts:

```
[spot.out]
perfect groups of order 1080 with |Z|=3: [ 1 ]
deg 18 order 1080 perfect true |Z| 3 Q/Z = A6 true
#involutions 45 one class true
Schur multipliers: 3.A6 [ 2 ] A6 [ 2, 3 ]
generating 6-multisets of involutions of A6 (= of Q): 15330060
#involution-generated subgroups of A6 (incl. trivial): 330
|W| = 14400
#order3 440 #C40 40 C40 one class true other 400 one class true
|L4| 40 = om^-1 C40: true one class true
|L5| 40 = om C40: true one class true
pseudo-reflections of G15: 60 = W reflections: true
|G20| 28800 |Z| 4
reflections: #60 expected 60; single class true; |C| 480 expected 480
L: #60 expected 60; single class true; |C| 480 expected 480
W(02,1/2 2): #450 expected 450; single class true; |C| 64 expected 64
W(02,1/3,2/3): #400 expected 400; single class true; |C| 72 expected 72
W(02,1/5,4/5): #144 expected 144; single class true; |C| 200 expected 200
W(02,2/5,3/5): #144 expected 144; single class true; |C| 200 expected 200
iW(0,1/4,1/2,3/4): #1800 expected 1800; single class true; |C| 16 expected 16
L = {iw : w^2=-1}: true all involutions true

[g27.out]
|rho(Q)| = 1080
|G27 model| = 2160
#pseudo-reflections 45 orders [ 2 ] all of form -q with q in rho(Q) an involution: true

[spot_py.out]
L1 (s,s,t) -[+2,+1]-> (t,s,s): checked 8025 pairs
[Q=3.A6] PF_2: classes mod Inn = 8, tuples = 1980 (exhaustive B_k-orbit enumeration agrees)
[Q=3.A6] PF_3: classes mod Inn = 230, tuples = 81180 (exhaustive B_k-orbit enumeration agrees)
[Q=3.A6] PF_4: classes mod Inn = 5304, tuples = 1909440 (exhaustive B_k-orbit enumeration agrees)
[Q] product-one 4-tuples of involutions: 9945; of these in PF_4: 0
[Q=3.A6] PF_5: classes mod Inn = 864, tuples = 311040
[Q=3.A6] PF_6: surviving candidates c+(r) over 864 PF_5 classes x 45 = 0
[W(H4) reflections] PF_2: classes mod Inn = 4, tuples = 3540 (exhaustive B_k-orbit enumeration agrees)
[W(H4) reflections] PF_3: classes mod Inn = 53, tuples = 199800 (exhaustive B_k-orbit enumeration agrees)
[W(H4) reflections] PF_4: classes mod Inn = 1406, tuples = 9563400 (exhaustive B_k-orbit enumeration agrees)
[W(H4) reflections] PF_5: surviving candidates c+(r) over 1406 PF_4 classes x 60 = 0

[core.out]
canonical forms with L4, L5 first: 678
number of B_6 x Inn(W) classes: 5
class: |<core>| =     36  canonical forms =    360  tuples = 2592000
class: |<core>| =     18  canonical forms =    540  tuples = 1296000
class: |<core>| =    576  canonical forms =   1620  tuples = 11664000
class: |<core>| =    576  canonical forms =   1620  tuples = 11664000
class: |<core>| =  14400  canonical forms =  16200  tuples = 116640000
total canonical forms: 20340 ; total tuples: 143856000

[exch.out]
|<K>| =   18: #s =  57; larger |<K'>| found: 36 (3), 576 (18), 14400 (36); max BFS nodes 1
|<K>| =   36: #s =  54; larger |<K'>| found: 576 (18), 14400 (36); max BFS nodes 1
|<K>| =  576: #s =  96; larger |<K'>| found: 14400 (96); max BFS nodes 1

[ms.out]
total 6-multisets of the 45 involutions: 15890700
start multiset: 0 0 0 0 3 16
size of its move-class: 15330060
number of move-classes on all multisets: 1799

[rsub.out]
closed reflection sets (reflection subgroups, incl. trivial): 2760
R-classes = component reflection sets for every reflection subgroup: True
component types (by reflection count), with multiplicity over all subgroups: [('A1', 3180), ('A2', 1000), ('A3', 300), ('A4', 60), ('D4', 25), ('H3', 120), ('H4', 1), ('I2(5)', 504)]

[bI.out]
ordered (L1, L2) classes: 17 ; orbit sizes sum: 3600
class orbit=   60 order(x)=  1 l(x)=0 pqC=True  #R=28 #nodes=51
class orbit= 1800 order(x)=  2 l(x)=2 pqC=True  #R=5 #nodes=9
class orbit=  120 order(x)=  6 l(x)=4 pqC=True  #R=1 #nodes=1     (x2)
class orbit=  120 order(x)= 10 l(x)=4 pqC=True  #R=1 #nodes=1     (x4)
class orbit=   60 order(x)=  2 l(x)=4 pqC=False |B|=0
class orbit=  120 order(x)=  3 l(x)=4 pqC=False |B|=0             (x2)
class orbit=  120 order(x)=  4 l(x)=4 pqC=False |B|=0             (x2)
class orbit=  120 order(x)=  5 l(x)=4 pqC=False |B|=0             (x4)
total pqC nodes (Lemma 5 (i)-(iii), realisability not checked): 66
```

The `(xN)` annotations in the bI excerpt collapse identical consecutive lines; the full lines are in `bI.out`.

Method notes:
- `bI.py` decides "x ∈ ⟨R⟩" by T_x ⊆ R. This is valid for pqC x by Carter and DL24 Cor. 9. It decides pqC by one greedy reduced factorization, using DL24 Prop. 6.
- `exch.py` searches actual tuples, not the quotient by Inn.
- In `ms.c`, union-find runs over all multisets with no quotient. Moves preserve the generated subgroup, so a move-class of size 15 330 060 that contains a generating multiset equals the set of all generating multisets.

---

## 8. Discrepancies

None of substance. All numbers I recomputed agree exactly with the packet. Wording-level items:
1. Lemma 3's printed general E is not the Schreier set when L₁² ≠ 1 (R1). It is harmless in all six classes.
2. "678 canonical forms" versus the column sum 20 340 (R5). Both are correct and refer to different sets.
3. The Prop C2 core definition (L4, L5 first) is narrower than its later use (R2).
4. The quote of DL24 Def. 5 omits the opening clause "In a finite Coxeter group W,", which is harmless.
5. C4 "max search nodes" (140, 2481) depend on the representative. With my representatives they are 1. The histograms of |⟨K′⟩| agree exactly.

---

## 9. COMPUTED inputs the proofs rely on

| Family | COMPUTED input (packet) | Status in this review |
|---|---|---|
| (a) | A1: Q = 3.A6 data; G₂₇ = Q × C₂; 45 reflections = (q, c); det(q, 1) = 1 | **reproduced** |
| (a) | Inn(Q) ≅ A6 acting faithfully on C | **reproduced** |
| (a) | A2: PF₆ = ∅; no product-one tuple in PF₄ (and the PF table) | **reproduced** |
| (a) | A4: generating 6-multisets form one class under (ii) | **reproduced** (Möbius count, plus a quotient-free union-find) |
| (c)(I) | C1 class data: C40 a single class of 40; L4 = ω⁻¹C40 and L5 = ωC40 single G″-classes; 400-class | **reproduced** |
| (c)(I) | C2: PF₅ = ∅ for the 60 reflections | **reproduced** |
| (c)(I) | C3: 5 core classes over all arrangements, exactly one generating | **reproduced** |
| (c)(I) | C4: exchange witnesses for every non-generating class and every s ∉ ⟨K⟩ | **reproduced** with my own representatives (any representatives suffice for Lemma C3) |
| Part II | Class table (sizes, single classes, centralizers, coset/charpoly description) | **reproduced** |
| Part II | 2760 reflection subgroups; R-classes = components; types | **reproduced** |
| Part II | Complete enumeration of special-tuple classes (all arrangements): 17, 1074, 1200, 648, 648, 32 | (b)(I) **reproduced**; others **not reproduced** |
| Part II | pqC status of each special-tuple class: 8, 957, 990, 516, 516, 30 pqC | (b)(I) **reproduced**; others **not reproduced** |
| Part II | Admissible R lists ((i), (ii)) and μ lists ((iii)) per pqC class; node counts 66, 11 145, 4830, 2214, 2214, 508 | (b)(I) count 66 **reproduced** (up to realizability); others **not reproduced** |
| Part II | Realization of every listed node by an explicit tuple of Ni(𝒞) (generating G″) | **not reproduced** |
| Part II | Escape certificates: B sets; (E1) for 9, 117, 158, 122, 122, 2 classes; (E2) orbit checks for 52, 10, 10 classes; n − ℓ(x) ≥ 2 | (b)(I) B = ∅ **reproduced**; others **not reproduced** |
| Part II | Lemma 7 connectivity of the node graph (2733, 82 067, 14 816, 8874, 9858, 5507 moves) | **not reproduced**, for any class |
| Part II | Lemma 2 identities on the representatives; representatives generate G″ | identities proved and checked on random tuples; representative-specific assertions not reproduced |

Everything marked "not reproduced" can only be confirmed by an independent computation. That is not the task of this review.

---

## 10. Scope notes

- §5.3 (Hodge data, Hermitian form) and §5.4 (B1 certificates) of Part II are not part of the component question and were not audited.
- The criterion itself and the identification of components with B_N-orbits ("the criterion, §1") are outside this packet.

## 11. What remains UNDECIDED

1. For Part II (b)(II)×4 and (b)(III), every finite input marked "not reproduced" in §9. The connectivity of the node graph (Lemma 7) is undecided for all six classes, including (b)(I).
2. Whether the packet's code implements Lemma 3 with the printed E or with the true Schreier set. Either way the result is correct in the six classes (R1), so this affects exposition only.
3. The topological identification "B_N-orbits on Ni(𝒞) = connected components of the fine Hurwitz space" (Part I §1, Part II §2). It is uncited in this packet and outside this audit. Because Inn acts trivially on orbits, the count of 1 is the same for the Ni and Ni/Inn conventions.
4. [WY23] (the uniform proof of LR16 Cor 1.4): not fetched (UNVERIFIED). It is not needed.
5. M(G₂₇) = Z/2 (§3.5): not checked. It is not used.

---

## 12. Provenance

- **Packet:** `/tmp/an-packets/p2-components.md`, sha256 `b550591e2ffd7c67079322b75aad35801ad2cb2ab685db2c1a48d2cd7cb6aef6` (recomputed twice, at the start and the end of the run).
- **Sources:**
  - DL24 PDF https://www.combinatorics.org/ojs/index.php/eljc/article/download/v31i1p27/pdf (sha256 `5c971d74…f0ef8`).
  - LR16 https://arxiv.org/pdf/1603.05969v2 (sha256 `a95dba74…a2a0`) and https://arxiv.org/abs/1603.05969v2.
- **Environment:** Python 3.9.6 (pure Python; no floats, numpy or sympy), GAP 4.14.0, Apple clang (`cc -O2`) for `ms.c`. All arithmetic is exact (permutations, integers, cyclotomics in GAP).
- **Commands and wall times:** see §7. Total wall time is about 4 minutes.

**Script and output sha256 (byte-identical reruns, confirmed with `cmp`):**

| File | sha256 |
|---|---|
| spot.g | `f19c0539b8975b9a53d5a62059c869f3c1b82050d9bbeedc76cb3a402997bd09` |
| spot.out | `df737ab261ea51b0f805b351888bdefa6ccde89e993c4154db82f8df8a8261d4` |
| g27.g | `6b2654b5396e745ec8158cdb56facbb37cb965184111f10753c7b2940e7f4a69` |
| g27.out | `0234d32160cbd84e24e67d89b3b5df71e5e26724291e5d0e512b94e6df8b3a12` |
| spot.py | `2625060622498b3597c54e3508c3282f3b9c6292e6ca189b6bb60e515c0e4695` |
| spot_py.out | `a16028c9cf672ad5262b38f6b2689afe4c90a2f6809578a4437809f06ca8573c` |
| core.py | `51303184b8f1880c41efc40d85838b3ce8998145edcef924425cf288894a2352` |
| core.out | `bcf161402fe77c3d95c478ea441388a830402006f9b4d0276b8a4d56567d0142` |
| exch.py | `b4eb902def64e0ff27535fa97c2f33332f0505a4dc4b91f600eadebca08f87f4` |
| exch.out | `61d716c7d12ad0f4f6262feaa526f86d7540405f974adab82865938db8ab8cd6` |
| ms_prep.py | `fa2f2593222b59582eaaf9feaade303fca404777d1b56c2d476b6ce2e2b037d9` |
| ms_prep.out | `bd13a57823fc7a3e0dc8de046e951d28e69e9e8f163fec0f0d6929a80a8a172e` |
| ms.c | `c0832207ea6d59bed8882196c60f33bc1f26194c837a583a0f22a5721593c605` |
| ms.out | `7a44455f14e0aca7f91a7a43d75d21966e752ec4031748a7a653d81d6556d379` |
| rsub.py | `4d394a215a4b58d8b90ecf86160f074296c5ef784a7dc79d065b1450e0ab03ca` |
| rsub.out | `cf466a5f7c4df8fcf39095236cf95f27b257d296c2d7b21ba59f95cf6bf327c2` |
| bI.py | `59d4b3eeb071485dfc26b88573eb8a2821b89b29329150d55be04b855531d62e` |
| bI.out | `fd21b8fc84bad48b31c170375e8d9a0b97305084e6856d3121fa9a787d4db661` |

**Wording.** This review audits finite group-theoretic one-orbit statements for the exact Nielsen classes listed, under the exact hypotheses stated. It makes no claim about the Hodge conjecture.

# AN-1 · Blind adversarial review of `research/notes/am2-q15-components.md`

Reviewer: AN-1, 2026-12-21. Files read: the note; `research/experiments/am2-q15-components.py` (the A2/A4/C2/C3/C4 code paths, the `Labels`/`pairfree` engine and `find_pair_word`); `.out` (excerpts); and the definition sections of `research/notes/am1-descent-obstruction-arg.md` (§1 "Fine Hurwitz space", §3, the referee list). Nothing else from `research/` was opened, so there was no blindness exposure. I did **not** rerun the script.

COMPUTED by the reviewer:
- `shasum -a 256` gives `286fd3a3…3cfec` for the .py and `3741516c…d783ab` for the .out. Both match the note's Provenance.
- C(50,6) = 15 890 700 is the total number of 6-multisets from 45 involutions. The claimed generating count, 15 330 060, is below it, which is consistent.

All other finite facts below are the author's COMPUTED results. I checked the code that produces them by reading it, and did not re-execute it.

## 1. Class (a): G₂₇

| claim | verdict | notes |
|---|---|---|
| G₂₇ = 3.A6 × C₂; 45 reflections = (q, c), q an involution | ACCEPT (COMPUTED by author, GAP) | Standard: G₂₇ = 2 × 3.A6 and it has 45 reflections. |
| Lemma A1: product, equivariance, generation | PROVED (checked) | Product: c¹² = 1. Equivariance: C₂ is central and constant. Generation: if H misses 1×C₂, then H ≅ Q via projection, which gives a homomorphism Q → C₂ that is nontrivial at q₁; this contradicts Q being perfect. The class condition transfers because the reflections form one class ↔ the involutions of Q form one class. |
| L1, L2(1), L2(2), L3 | PROVED (checked by hand) | Signs are consistent with σ_i⁻¹: (a,b) ↦ (b, b⁻¹ab). In L2(2) the entry t is conjugated by x₁⋯x_m = 1 going right, and the x_j are conjugated by t going back. |
| PF-search correctness (`pairfree`) | PROVED/COMPUTED (logic checked) | Canonicalising modulo Inn is legitimate because the equal-pair property is conjugation-invariant. Every PF_k tuple has a PF_{k−1} prefix, so the seeds c+(r) are complete. `bad |= seen` only marks tuples in the same orbit, and `cur |= seen` is used only after the orbit is exhausted. Prefix/suffix pruning is sound by L4(1). |
| PF₆ = ∅; no product-one tuple in PF₄ | ACCEPT (COMPUTED) | The PF₄ check tests canonical representatives for product = e, which is conjugation-invariant. |
| Prop. A2 (every orbit contains a doubled tuple) | PROVED (checked) | The step m ≥ 6 uses PF₆ = ∅ on the first 6 entries of the product-one block. Moving the pair out by L1 keeps the remainder product-one. For m = 4 the PF₄ claim is exactly what is needed; for m = 2, ab = 1 forces b = a. The recursion 12→…→0 is correct, and the seeded executions (A5) agree. |
| Moves (i)–(iii) on doubled tuples | PROVED (checked) | (ii): place pair i inside pair j as (s_j, s_i, s_i, s_j) using L1 or its inverse, apply [−1,−2,−2,−1] with t = s_j (t⁻¹ = t), then move it back. (iii): s_j acts trivially on pair j, so conjugating every pair by s_j is simultaneous conjugation. The s_j generate Q. |
| A4: one class of generating 6-multisets | PROVED/COMPUTED (logic checked) | Details below. |
| Theorem A: Ni(a) is one B₁₂-orbit | **PROVED + COMPUTED, accepted** | |

**Details of the A4 check.**
- **Möbius count.** `f[X] = C(|X|+5,6) − Σ_{closed Y ⊊ X} f[Y]` counts the multisets whose generated closed set is exactly X. Closed sets are enumerated by single-element extension followed by closure, which reaches every closure. `assert closed[top]==1080` pins the top element.
- **DFS moves.** The DFS uses exactly move (ii), `T[i] = s_j s_i s_j`. This move preserves ⟨S⟩, so every multiset it reaches generates Q.
- **Quotient by Inn.** The DFS runs modulo Inn(Q). This is legitimate because simultaneous conjugation of a *generating* doubled tuple is braid-realised by (iii) or L3. So there is no hidden quotient: Inn is used only where it is realised, and Aut/Out is never used.
- **Orbit sizes.** Orbit sizes are 360/|Stab|. Inn acts faithfully on the 45 labels, which is asserted. `stabm` counts each stabiliser element exactly once: every canonical multiset contains the minimal label r₀, and a stabilising p has a unique preimage of r₀ in S.
- **Conclusion.** The reached total equals the generating total, so the reached set is all generating multisets.
- **Same multiset, different tuples.** Different doubled tuples over the same multiset are connected by reordering (i). Different non-doubled tuples reach doubled ones by A2. So "one multiset class" really does imply one B₁₂-orbit.

**Cosmetic (P3).** §3.5 writes M(A6) = Z/6, while the output prints `[2, 3]`. These are the same group, so this is fine.

## 2. Class (c)(I): W(H₄) × μ₃

| claim | verdict | notes |
|---|---|---|
| C1(1): L4 = ω⁻¹·C40, L5 = ω·C40 | PROVED (checked) | ζw having eigenvalues (1,1,ω,ω) means w has ζ̄·(1,1,ω,ω). For real w this multiset must be conjugation-stable, which forces ζ = ω̄, so w has eigenvalues (ω,ω,ω̄,ω̄): order 3 with no eigenvalue 1, i.e. C40. The code asserts this as fixed-point-freeness on the roots. L5 is symmetric. Each is a single G″-class because scalars are central. |
| C1(2): reflections of U are the 60 of W | PROVED (checked) | A non-real eigenvalue of multiplicity 3 is impossible in dimension 4. |
| C1(3): bijection, product, generation | PROVED (checked) | The scalars ω̄·ω multiply to 1. The image of H∩W is normal in W of index dividing 3, and W has no C₃ quotient because it is generated by involutions. Marks travel with entries. |
| PF₅ = ∅ (all 5-tuples, any product) | ACCEPT (COMPUTED) | Same engine as in (a); Inn(W) has order 7200 (asserted). |
| Prop. C2 normal form | PROVED (checked) | Moving L4 and then L5 leftwards only conjugates the moving entry, and entries passed over stay unchanged. Taking PF₅ three times on the reflection block (10 → 8 → 6 needs ≥5 entries, true each time) leaves 4 reflections. The core has product 1 because the pairs have product 1. |
| C3: 5 core classes, one generating | ACCEPT (COMPUTED, logic checked) | Details below. |
| "generating B₆×Inn-class is one B₆-orbit" | PROVED | L3 is applied to the product-one 6-tuple, with ⟨K⟩ = W. |
| Lemma C3 (exchange) | PROVED with a **repairable presentational gap** | Details below. |
| Theorem C: Ni(c) is one B₁₂-orbit | **PROVED + COMPUTED, accepted** | Pairs are conjugated by ⟨K⟩ = W via L2′. The reflections are one W-class, the cores form one B₆-orbit, and Ni(c) ≠ ∅. |

**Details of the C3 check.**
- **Enumeration is complete.** It fixes x₀ = rep(L4), runs over all y ∈ L5, and uses all reflection pairs (a,b),(c,d) with product (x₀y)⁻¹.
- **Closure.** The B₆-closure covers every arrangement.
- **Generated group.** The generated group is constant on B₆×Inn orbits, so `go` per representative is well defined.
- **Wording (P3).** The phrase "678 canonical forms" means cores with L4, L5 first. The table's "canonical forms" column, which sums to 20 340, means all arrangements. The note could say this explicitly.

**The gap in Lemma C3.**
- **Gap (repairable).** Two steps use "conjugation" as if it were a braid move. The first is the step "β⁻¹ … followed by conjugation". The second is C4, which searches the B₈-orbit *modulo Inn(W)*, so the tuple found is only conjugate to a braid image of (K_rep, s′, s′).
- **Why the repair works.** Simultaneous conjugation of the whole 12-tuple T is braid-realised by L3, because T has product 1 and generates W. Conjugation preserves the pair structure and the orders |⟨K′⟩|.
- **Repair.** Add one sentence: "all conjugations are applied to the full 12-tuple and realised by L3".
- The C4 code itself is correct. It requires both pair entries to be reflections (label < 60), and the complement is a product-one core whose class is looked up in `orb`.
- The order chain {18, 36, 576, 14400} strictly increases, so the procedure terminates.

## 3. Is the fine (un-quotiented) count the right notion for AM-1 Theorem A?

Yes.
- **Matching definitions.** AM-1 §1 defines components of the fine Hurwitz space (marked point over ∞, over Conf_N) as B_N-orbits on Ni(𝒞). This is exactly the AM-2 notion.
- **Coarser spaces.** The fine count is the finest one. Inner, absolute and PGL₂/Aut(P¹)-quotiented spaces are images of it, so a fine count of 1 implies a count of 1 in every coarser space.
- **Theorem A applies directly.** Lemma 2 of AM-1 lands its density statement in a component of the fine space, and that component is the unique one.
- **R11 is not triggered.** AM-1's referee item R11 concerns merging components by outer automorphisms. AM-2 does no merging, so R11 does not arise here. AM-2 correctly does not use AM-1 Remark 4.

## 4. Residual risks

- There is a single implementation (as the note says). The decisive finite facts are PF₆(3.A6) = ∅, the PF₄ product-one claim, PF₅(W(H₄)) = ∅, the 5 core classes, the C4 searches, and the A4 counts.
- The A4 count has two independent computations, and these agree. The other facts do not.
- I found no logical error in the code paths. A second implementation (e.g. in GAP) of PF₆/PF₅ would raise confidence.
- Hypotheses B1/B2 and AM-1 Theorem A itself are outside this review's scope.

## Verdict table

| item | verdict | confidence |
|---|---|---|
| Lemma A1 (G₂₇ → 3.A6 reduction, bijection, equivariance, generation) | PROVED | 0.97 |
| Braid lemmas L1–L3, L2′ | PROVED | 0.97 |
| PF engine soundness; PF₆ = ∅, PF₄ product-one empty | COMPUTED, logic sound | 0.9 |
| Prop. A2 (doubled tuple in every orbit) | PROVED | 0.95 |
| Doubled-tuple moves + A4 multiset connectivity ⇒ one orbit (no hidden Inn/Aut quotient) | PROVED + COMPUTED | 0.92 |
| Theorem A: class (a) has exactly 1 component | ACCEPT | 0.9 |
| Lemma C1 (L4 = ω⁻¹C40, L5 = ωC40, reflections, bijection) | PROVED | 0.95 |
| PF₅ = ∅ for W(H₄) | COMPUTED, logic sound | 0.9 |
| Prop. C2 normal form | PROVED | 0.95 |
| Core classes (5, one generating, single B₆-orbit) | COMPUTED/PROVED | 0.88 |
| Lemma C3 exchange | PROVED modulo a GAP (repairable): conjugations must be stated as realised by L3 on the full 12-tuple | 0.88 |
| Theorem C: class (c)(I) has exactly 1 component | ACCEPT | 0.87 |
| Fine B₁₂-orbit count is the right notion for AM-1 Thm A | CORRECT (finest notion; coarser counts follow) | 0.93 |

**Overall:** both component counts (= 1) stand. There is one repairable presentational gap (Lemma C3) and two P3 wording nits. No FALSE items. Overall confidence 0.88.

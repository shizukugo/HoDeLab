# AZ-2 · Hurwitz components of the two (e)(II) configurations of W(E₈)·μ₈ (rStation 115, descent over Q(√−2)) and Theorem A certificates

*Phase AZ, 2026-12-22. Worker AZ2E2.*

**Status.** Internal, unreviewed. Every computational statement is COMPUTED by the committed script `research/experiments/az2-e2-components.py` (exact arithmetic; two byte-identical runs, §7). Every argument is PROVED here and has had no review. **This note proves no case of the Hodge conjecture.** It counts the Hurwitz components of two explicit Nielsen classes and checks a monodromy certificate on them. Through Corollary C this excludes, conditionally, a class of hypothetical *sources* of Weil classes over K = Q(√−2). It does not show that any Weil class is algebraic, and it does not show that any source exists or fails to exist outside the class covered by Theorem A.

**Labels.** PROVED (argued here; unreviewed) · COMPUTED (exact output of the committed script; `.out` section P0–P8 or line number) · CITED (source fetched in this or an earlier run, quoted; §8) · CLAIMED (unrefereed preprint: rStation 115) · CONDITIONAL (conditions listed) · OPEN · HEURISTIC · UNVERIFIED.

---

## 0. Results

| # | claim | label | evidence |
|---|---|---|---|
| R1 | The two (e)(II) configurations are re-identified (cosets, spectra, W-class sizes 3 628 800, 3 628 800, 3780 resp. 2240; rank sum 22) | COMPUTED | `.out` P1 (lines 14–16) |
| R2 | Consistency with AY-3: over AY-3's anchor pair P₀ the fibre statistics of AY-3 `.out` P3 are reproduced exactly (3780: 3569 good, 26 escaped by B, 185 undecided; 2240: 1980 good, 0 escaped, 260 undecided). The new criterion D (§2.4) decides 184 of the 185 resp. all 260 undecided triples; the single remaining one is escaped by the pair-level argument of §2.5 | COMPUTED + PROVED | `.out` P3 (lines 29–32), P6 |
| R3 | Pair classes: 39 248 (as AY-3); 34 064 have ⟨w, u₀⟩ transitive on the 120 reflections (54 W-classes of x′); 5184 do not (65 W-classes of x′) | COMPUTED | `.out` P2 (lines 21–22) |
| R4 | Fibre problem per W-class of x′ (54 classes, both configurations): in every class with a good vertex the good vertices form one class; after the escapes B and D at most 1 (3780) resp. 2 (2240) vertices per class remain ("stuck", with explicitly listed reflection subgroups W′); for 2240, two x′-classes (4480, 37 800; 13 pair classes) have no good vertex | COMPUTED + PROVED | `.out` P4 (lines 35–153) |
| R5 | The giant parts of all active pair classes (34 064 resp. 34 051) lie in **one** B₁₁-orbit 𝔒 | COMPUTED + PROVED | `.out` P5 (lines 158–159) |
| R6 | Every stuck triple of an active pair class (1718 resp. 3108 triples (pair, c, W′)) escapes into 𝔒 | COMPUTED + PROVED | `.out` P6 (lines 164–169) |
| R7 | Every Nielsen tuple whose pair class is not active (5184 resp. 5197 pair classes, about 1.96·10⁷ resp. 1.16·10⁷ pairs (pair class, c)) lies in 𝔒; three rounds suffice | COMPUTED + PROVED | `.out` P7 (lines 172–184) |
| R8 | **(e)(II)+3780: Ni(𝒞) is exactly one B₁₁-orbit** (one Hurwitz component; no quotient by Inn or Aut) | PROVED (Theorem 2.9) from COMPUTED R3–R7 and CITED DL24/LR16/BGRW17 | §2, `.out` P2–P7, SUMMARY (lines 251–257) |
| R9 | **(e)(II)+2240: Ni(𝒞) is exactly one B₁₁-orbit** | same | same |
| R10 | Theorem A certificates: three tuples per configuration (two of them AY-3's witnesses, reproduced with identical τ; one from a non-transitive pair class), all six certified by B2 over Q(ζ₈); B1 (τ ∈ Q(√2), corrected scope) holds on 202, 301, 302 | COMPUTED | `.out` P8 (B2 table, lines 235–240) |
| R11 | Corollary C: for each of the two (e)(II) configurations, **no descended source satisfying (H3)** (period dimension ≥ 8 = N′ − 3, which for N′ = 11 is the maximal dimension) exists for (W(E₈)·μ₈, U, 𝒞) | PROVED, CONDITIONAL (§5) | R8–R10 |
| R12 | With AX-1 and AY-3 (both unreviewed): every configuration of the three Q(√−2) classes (d), (e), (f) of rStation 115 Thm 3 is now excluded at the level of Theorem A / Corollary C, except the 8-dimensional divisor cases of (d)(I) and (e)(I) (N′ = 12, where only maximal, period-dimension-9 sources are excluded) | CONDITIONAL (§5) | this note + AX-1 R11 + AY-3 R8 |

**Uncertified components.** None. Each of the two (e)(II) configurations has exactly one B₁₁-orbit on Ni(𝒞) (R8, R9), and that orbit contains three certified tuples (R10). No component is unexamined and no certificate attempt failed (no `NOCERT` line). This statement is CONDITIONAL on the cited inputs and on the correctness of the unreviewed arguments and the single implementation listed in §5.

---

## 1. Setting and conventions

Reused from AX-1 (`research/notes/ax1-q2-descent-components.md` §1) and AY-3 (`research/notes/ay3-e-we8mu8-components.md` §1, §3.1, §3.3); the code reused from AY-3 is marked in the script header.

- W = W(E₈), acting on row vectors; elements are stored as permutations of the 240 roots (root coordinates, Bourbaki labels). T = the 120 reflections; a reflection is identified with its *line* {±α}. For g ∈ W: Fix(g) its fixed space, ℓ(g) = ℓ_T(g) its reflection length, W_g its parabolic closure (the reflections whose roots are orthogonal to Fix(g)), Red_T(g) its reduced reflection factorizations. pqC = parabolic quasi-Coxeter (DL24 Definition 5).
- G″ = ⟨W, ζ₈I⟩ ⊂ GL₈(Q(ζ₈)); every element is ζ₈^s·w, s ∈ {0,1,2,3}, w ∈ W unique (ζ₈⁴ = −1 ∈ W). The reflections of G″ are exactly T (AY-3 §1, PROVED there). Conjugation acts through W-parts.
- C₈ = W-class of characteristic polynomial (x⁴+1)², |C₈| = 3 628 800. L₁ ∈ ζ₈·C₈, L₂ ∈ ζ₈³·C₈. K₃₇₈₀ = W-class of size 3780 (spectrum (0₆, ½₂)), K₂₂₄₀ = W-class of size 2240 (spectrum (0₆, ⅓, ⅔)); the third special c lies in one of them (s = 0). Configuration (e)(II)+s: 𝒞 = {L₁, L₂, c ∈ K_s, 8 reflections}, N = 11.
- Ni(𝒞): 11-tuples with product 1, generating G″, with class multiset 𝒞. A component is a B₁₁-orbit on Ni(𝒞); **no quotient by Inn or Aut is taken anywhere**.
- Braids: σ_i(…, a, b, …) = (…, aba⁻¹, a, …). Words used: the pair moves m = σ₂⁻², p = σ₂², q = σ₂⁻¹σ₁²σ₂⁻¹ (AY-3 §3.3), the fibre moves σ₃⁻², σ₃², and the c-moves (m, p, q applied with c in position 3).
- **Normal position, pair classes.** A tuple is in normal position if it reads (L₁, L₂, c, b₁, …, b₈). Fix u₀ ∈ C₈ (AY-3's anchor, seed 101). A *pair class* is a C_W(u₀)-orbit on C₈; its representative w_v is the canonical BFS representative of AY-3. A tuple in normal position with L₂ = ζ₈³u₀ and L₁ = ζ₈·w, w in the orbit v, "has pair class v"; conjugating by an element of C_W(u₀) we may and do take w = w_v. Put x′_v = (L₁L₂)⁻¹ = −(w_v u₀)⁻¹ ∈ W and, for c ∈ K_s, y_c = c⁻¹x′_v, the product of the block. det c = det x′_v = 1, so ℓ(y_c) ∈ {0, 2, 4, 6, 8}.
- **Fibres.** F_v(c) = the set of Nielsen tuples (ζ₈w_v, ζ₈³u₀, c, b₁, …, b₈) (b an 8-reflection factorization of y_c).
- 𝔒 = the B₁₁-orbit of AY-3's witness tuple 201 (resp. 301), reproduced here as tuple 201 (resp. 301). A pair class v is in **OKP** if every Nielsen tuple that has a normal position with pair class v lies in 𝔒. For a pair class v and c ∈ K_s, "c is ok for v" means F_v(c) ⊂ 𝔒.
- v is **transitive** if ⟨w_v, u₀⟩ is transitive on the 120 lines; **active** if transitive and its fibre has a good vertex (§2.4).

---

## 2. Method

### 2.1 Cited statements (CITED; sources §8)

**[DL24]** Douvropoulos–Lewis, EJC 31(1) (2024) #P1.27 (journal PDF, sha256 `5c971d74…b0ef8`, as in AY-3; the statements below were re-read in this run from the pypdf text):
- *Lemma 2 (Carter's lemma).* "Let W be a finite Coxeter group, g any of its elements, and W_g the parabolic closure of g. Then 𝓁red_W(g) = codim(V^g) and for a reflection t∈W, the following are equivalent: (1) t ⩽_T g (2) V^t⊃V^g (3) t∈W_g."
- *Proof of Proposition 7* (quoting [Car72, Lem. 3]): "a product of reflections in a finite Coxeter group is reduced if and only if the associated roots are linearly independent."
- *Lemma 4 ([LR16, Cor. 1.4]).* "Let W be a finite Coxeter group and g∈W an element of reflection length 𝓁red_W(w) = k. Then any factorization of g into N reflections (with N > k) lies in the Hurwitz orbit of some tuple (t1,...,tN) such that t1 = t2, t3 = t4, ··· tN−k−1 = tN−k, and (tN−k+1,...,tN) is a reduced factorization of g."
- *Proposition 6 ([Weg17, Prop. 2.4.11] + [BGRW17, Thm. 1.1]).* "If W is a finite Coxeter group, g∈W a parabolic quasi-Coxeter element, and g = t1··· tk a reduced reflection factorization, then ⟨t1,...,tk⟩ = W_g."
- *Proposition 8*, (1)⇔(2): "1. The element g∈W is a parabolic quasi-Coxeter element. 2. The Hurwitz action on reduced reflection factorizations of g is transitive."
- §2.2: Hurwitz moves "move any element of a factorization to any prescribed position (possibly conjugating other elements of the factorization)". DL24 uses the inverse convention; orbits are the same.
- The proof of DL24 Corollary 9 applies Lemma 2 to reflection subgroups W′ ⩽ W; we do the same (Lemma 2.3).

**[LR16]** Lewis–Reiner, arXiv:1603.05969v2 (sha256 `a95dba74…a51a2a0`), Corollary 1.4 (as quoted in AY-3 §2): "If ℓT(w) = ℓ, then every factorization of w into m reflections lies in the Hurwitz orbit of some t = (t1, . . . , tm) such that t1 = t2, t3 = t4, …, tm−ℓ−1 = tm−ℓ, and (tm−ℓ+1, . . . , tm) is a shortest reflection factorization of w." (Computer-assisted, classification-based; DL24 reports a uniform proof [WY23], not fetched.)

**[BGRW17]** Baumeister–Gobet–Roberts–Wegener, *On the Hurwitz action in finite Coxeter groups*, arXiv:1512.04764 (fetched in this run, sha256 `6c4dc4cd8b2a9aec474136a1b65bff3ef5a68a83f0c3665a758ebd7c66934b05`):
- "Theorem 1.1. Let (W, T) be a finite, dual Coxeter system of rank n and let w ∈ W. The Hurwitz action on Red_T(w) is transitive if and only if w is a parabolic quasi-Coxeter element for (W, T)."
- "Theorem 1.2. Let (W, T) be a finite, dual Coxeter system of rank n and let w ∈ W. If w is a quasi-Coxeter element for (W, T), then for each (t1, . . . , tn) ∈ Red_T(w) one has W = ⟨t1, . . . , tn⟩."
- "Corollary 1.3. Let (W, T) be a dual Coxeter system and let w ∈ W. Further let (t1, . . . , tm) ∈ Red_T(w), set W′ := ⟨t1, . . . , tm⟩ and T′ := W′ ∩ T. If W′ is finite, then the Hurwitz action on Red_T′(w) is transitive." (BGRW derive it from Thm 1.1 and Dyer [Dye90, Thm 3.3], not fetched.) The authors state that the sufficiency direction of Thm 1.1 is proved case by case, partly by computer (types F₄, H₃, H₄).

**Hypothesis checks (PROVED).** W(E₈) is a finite Weyl group acting essentially on R⁸, so DL24 and LR16 apply, and (W, T) is a finite dual Coxeter system. A subgroup W′ ⩽ W generated by reflections is a finite group generated by orthogonal reflections, hence a finite reflection group and a Coxeter group (Humphreys, *Reflection groups and Coxeter groups*, §§1.14, 6.4; textbook, not fetched); its reflections are W′ ∩ T and its root set is the closure of the generating roots under the generating reflections (Humphreys §1.14: the reflections of W(Φ) are the s_α, α ∈ Φ). So (W′, W′∩T) is a finite dual Coxeter system, and the closure computed by `closure_lines` is its set of lines. W′ acts faithfully and essentially on the span E of its roots.

### 2.2 Braid toolkit (PROVED; the formulas are asserted against explicit braid words in the script, `.out` P2 line 23–24)

Let T be a tuple with product 1.
- **(a)** σ_j⁻¹ moves the entry j+1 one place to the left unchanged, σ_j moves the entry j one place to the right unchanged. Hence every tuple has a normal position, any block entry can be brought to position 4 unchanged, and c can be brought to position 3 unchanged.
- **(b) Inn** (AX-1 L3, AM-3 Lemma 2; VALID 0.99 in an earlier review, `at2` §3): if T generates G″, every simultaneous conjugate of T lies in its B₁₁-orbit. With (a): every Nielsen tuple lies in the orbit of a tuple in normal position with L₂ = ζ₈³u₀ and L₁ = ζ₈w_v for some pair class v.
- **(c) Pairs** (AY-3 Lemma 3.1(c)): a sub-block (p, p) passes any adjacent entry unchanged; the full twist of (g, p, p) is (g, gpg⁻¹, gpg⁻¹). So a pair can be conjugated by any entry of T and its inverse, the other entries unchanged.
- **(d) First entry to L₂.** σ₃⁻¹(…, c, r, …) = (…, r, rcr, …).
- **(e) Pair moves** (AY-3 §3.3, verified again): applied to (ζ₈w, ζ₈³u₀, r, …) they give the pairs (w, ru₀r) [m], (w, (u₀r)u₀(u₀r)⁻¹) [p], ((wr)w(wr)⁻¹, ru₀r) [q] (W-parts, unanchored); anchored: rwr, (u₀r)⁻¹w(u₀r), (rwr)w(rwr)⁻¹. The script stores, for every pair class v, kind κ and line r, the target pair class TID[v, κ, r].
- **(f) Fibre moves.** σ₃⁻² and σ₃² on (L₁, L₂, c, r, …) keep L₁, L₂ and replace c by rcr resp. (cr)c(cr)⁻¹.
- **(g) c-moves.** m, p, q applied with c in position 3 give the pairs (w, c⁻¹u₀c), (w, (u₀c)u₀(u₀c)⁻¹), ((wc)w(wc)⁻¹, c⁻¹u₀c).

### 2.3 Block structure (PROVED from §2.1)

**Lemma 2.3.** Let y ∈ W with det y = 1 and let b be a factorization of y into 8 reflections.
1. If ℓ(y) ≤ 6, b braids (on its own 8 positions) to (p₁, p₁, …, p_k, p_k, f), k = (8 − ℓ(y))/2 ≥ 1, f ∈ Red_T(y). (LR16 Cor. 1.4.) The entries of f lie in W_y (DL24 Lemma 2). If y is pqC, all such f form one Hurwitz orbit (DL24 Prop. 8) and generate W_y (DL24 Prop. 6).
2. If ℓ(y) = 8, then b ∈ Red_T(y), its roots form a basis of R⁸ (Carter Lemma 3 via DL24), and with W′ = ⟨b⟩, T′ = W′ ∩ T, the Hurwitz orbit of b is Red_{T′}(y) (BGRW Cor. 1.3; ℓ_{T′}(y) = ℓ_T(y) because b has entries in T′). Every element of Red_{T′}(y) generates W′ (generation is Hurwitz-invariant). **Every t ∈ T′ is the first entry of some element of the orbit.** If y is quasi-Coxeter, W′ = W for every b (BGRW Thm 1.2).

*Proof of the first-entry claim.* W′ acts on V = R⁸ faithfully and essentially (the roots of b span V) and V^y = 0. DL24 Lemma 2 for the finite Coxeter group W′ gives ℓ_{T′}(y) = 8 and t ⩽_{T′} y for every t ∈ T′ (V^t ⊃ 0). So y = t·(ty) with ℓ_{T′}(ty) = 7; any (t, f′) with f′ ∈ Red_{T′}(ty) lies in Red_{T′}(y). ∎

### 2.4 The fibre problem over x′ for transitive pairs (PROVED)

**Lemma 2.4 (equivariance).** For g ∈ W, conjugation by g maps the data (K_s, x′, y_c, fibre moves, reflection subgroups) over x′ isomorphically onto those over gx′g⁻¹. Every rule below is defined by group operations, hence commutes with conjugation; so the outcome (which c are ok, which (c, W′) are stuck) depends only on the W-class of x′ and is transported by conjugation. The script solves one problem per W-class of x′ (class representative from GAP) and transports results with GAP conjugators where needed (§2.5); the transported stuck sets are re-verified in the pair's own frame for one pair per class (`.out` P6).

Let v be transitive. Then:
- every tuple of F_v(c) generates G″ (it contains a reflection, whose conjugates under w_v, u₀ are all reflections, so W ⊂ ⟨T⟩; and L₁ has odd s);
- (B-availability) if ℓ(y_c) ≤ 6, every tuple of F_v(c) braids, without changing positions 1–3, to one with any prescribed reflection r in position 4: Lemma 2.3(1) gives a pair (p, p), §2.2(c) conjugates it by w_v and u₀ (transitive), §2.2(c) moves it to positions 4–5;
- (D-availability) if ℓ(y_c) = 8, F_v(c) is the union of the sets F_v(c, W′) (blocks generating W′), each contained in one B₁₁-orbit, and in F_v(c, W′) every t ∈ T′ can be put in position 4 (Lemma 2.3(2)).

**Good vertices.** c is *good* if y_c is pqC with ℓ(y_c) ≤ 6 (including y_c = 1) or y_c is elliptic quasi-Coxeter. Then F_v(c) is contained in one B₁₁-orbit: for ℓ ≤ 6 normalize all pairs to one fixed p₀ (transitivity) and f to one f₀ (DL24 Prop. 8); for elliptic qC use Red_T(y_c) transitive (DL24 Prop. 8). Every reflection can be put in position 4.

**Propagation (the script's `fibre_solve`).** (i) Union-find on the good vertices along the fibre moves with all 120 reflections; the largest class is the *giant*, and the set O_v of tuples over the giant lies in one orbit. (ii) A good vertex with a fibre move into an ok vertex is ok ("edge"). (iii) B: a vertex with ℓ(y_c) ≤ 6 with some reflection r whose fibre move lands on an ok vertex is ok. (iv) D: for ℓ(y_c) = 8 let S(c) = {r : both fibre moves with r land on non-ok vertices}; c is ok iff no W′ generated by some b ∈ Red_T(y_c) has T′ ⊂ S(c) (by D-availability each F_v(c, W′) with T′ ⊄ S(c) has a tuple with an escaping reflection in position 4). The W′ with T′ ⊂ S(c) that remain at the fixpoint are recorded as *stuck* (c, W′). All rules are monotone, so the final ok set is the least fixpoint and does not depend on the processing order.

**Lemma 2.5 (correctness of the search `stuck_R`).** For g ∈ W and a line set S let 𝓡_S(g) = {⟨f⟩ : f ∈ Red_T(g), ⟨f⟩ ∩ T ⊂ S}. The recursion computes 𝓡_S(g):
1. ℓ(g) = 0: {1}. g pqC: every f generates W_g (DL24 Prop. 6), so 𝓡_S(g) = {W_g} if W_g ∩ T ⊂ S, else ∅.
2. g not pqC, W′ = ⟨f⟩ ∈ 𝓡_S(g), E = Fix(g)^⊥. The roots of f are a basis of E (Carter Lemma 3 and DL24 Lemma 2), so W′ acts faithfully and essentially on E with E^g = 0; by BGRW Cor. 1.3 the Hurwitz orbit of f is Red_{T′}(g), and by DL24 Lemma 2 for (W′, E) every t ∈ T′ begins some (t, f′) ∈ Red_{T′}(g), with ⟨t, f′⟩ = W′ and ⟨f′⟩ ∈ 𝓡_S(tg) (⟨f′⟩ ⊂ W′).
3. *Hitting set.* Fix a root β of W_g (β ∈ E); the roots of W′ span E, so some t ∈ T′ has root not orthogonal to β. Hence it suffices to branch over the lines t ∈ S ∩ W_g not orthogonal to β, and W′ = closure(t, R₁) with R₁ ∈ 𝓡_S(tg). Conversely every closure produced is ⟨t, f′⟩ for a reduced (t, f′), so lies in 𝓡(g).
4. *Stability.* g ∈ W′, so T′ is stable under conjugation by g; the recursion replaces S by its largest g-stable subset (and likewise for tg at the next level).
So `stuck_R(y_c, S(c))` is exactly the list of stuck W′. ∎

### 2.5 Pair graph and stuck triples (PROVED)

**Lemma 2.6 (edges).** Let v, v′ be active, c₀ good for v, r a reflection, κ a pair move with TID[v, κ, r] = v′. Take a tuple of F_v(c₀) with r in position 4 (good ⇒ available), apply σ₃⁻¹ (§2.2(d)), the move κ on positions 1–3, and move c₁ = rc₀r back to position 3 unchanged. The result is a Nielsen tuple with pair class v′ and third entry c₁; whether c₁ is good for v′ depends only on the conjugacy class of y = c₁⁻¹(L₁′L₂′)⁻¹, which the script computes in the unanchored frame. If it is good, the result lies in O_{v′} (all good vertices of an active pair lie in its giant: one class, asserted in P4). So O_v and O_{v′} lie in one orbit. The script tests edges until the giant parts form one class (P5). The anchor pair P₀ of AY-3 is active and its witness tuples have elliptic quasi-Coxeter y (good), so 𝔒 ⊇ O_{P₀} and hence **𝔒 ⊇ O_v for every active v**.

**Lemma 2.7 (stuck triples).** Let v be active and (c, W′) stuck. For t ∈ T′ (available by D-availability) and a pair move κ with TID[v, κ, t] active, the construction of Lemma 2.6 sends the tuples of F_v(c, W′) with t in position 4 to a tuple with pair class TID[v, κ, t] and third entry tct. If that triple is good, or is ok in its own fibre (checked in the class-representative frame after a GAP conjugator, Lemma 2.4), then F_v(c, W′) ⊂ 𝔒. The script finds such t, κ for every stuck triple (P6: 1718 resp. 3108 triples, 0 failures). Together with §2.4: **every active pair class is in OKP**.

### 2.6 The other pair classes (PROVED)

Let v be a pair class not (yet) in OKP: a non-transitive pair class, or (2240 only) a transitive pair class whose x′-class has no good vertex. For c ∈ K_s and a reflection r call r *escaping at (v, c)* if
- (E1) TID[v, κ, r] ∈ OKP for some κ, or
- (E2) a fibre move with r lands on a vertex c′ that is already ok for v.

A tuple of F_v(c) with an escaping reflection in position 4 lies in 𝔒 (§2.2(d)–(f)), and by §2.2(a) a tuple escapes as soon as **some** block entry is escaping. Let H_c = ⟨w_v, u₀, c⟩ and Bad(c) the non-escaping lines. The script declares c ok for v by the first applicable rule:
- **pair** (ℓ(y_c) ≤ 6): every H_c-orbit on lines contains an escaping reflection. *Proof:* Lemma 2.3(1) gives a pair (p, p); §2.2(c) conjugates p by w_v, u₀, c, so p can be replaced by an escaping element of its H_c-orbit and moved to position 4.
- **hyp** (ℓ(y_c) = 8): there is a root β with Bad(c) ⊂ β^⊥. *Proof:* the block roots form a basis (Lemma 2.3(2)), so some block root is not orthogonal to β, i.e. some block entry escapes.
- **gen**: ⟨H_c, Bad(c)⟩ is intransitive on lines. *Proof:* otherwise all entries of the tuple lie in μ₈·⟨w_v, u₀, c, Bad(c)⟩, whose W-part would contain W up to ±1, a contradiction with generation (−1 acts trivially on lines, W is transitive).
- **gen6** (ℓ(y_c) ≤ 6): with FB(c) the union of the H_c-orbits without escaping reflection, ⟨H_c, FB(c) ∪ (Bad(c) ∩ W_{y_c})⟩ is intransitive. *Proof:* braid the block to (p₁, p₁, …, f) (Lemma 2.3(1)); if some p_i's H_c-orbit contains an escaping reflection, escape as in **pair**; if some entry of f escapes, escape; otherwise all p_i ∈ FB(c) and all entries of f lie in Bad(c) ∩ W_{y_c} (Lemma 2.3(1)), contradicting generation as in **gen**.
- **cmove**: one of the three c-moves (§2.2(g)) gives a pair whose W-parts generate a group transitive on lines and whose x′ is not in a class without good vertex. Then the new pair class is active, hence in OKP, and the whole fibre F_v(c) lies in 𝔒 (the c-move does not depend on the block).
- **D** (ℓ(y_c) = 8): every W′ generated by some b ∈ Red_T(y_c) with ⟨H_c, W′⟩ transitive has T′ ⊄ Bad(c) (D-availability; Lemma 2.5 enumerates the W′ with T′ ⊂ Bad(c); those with ⟨H_c, W′⟩ intransitive carry no generating tuple, because ⟨w_v, u₀, c, b⟩ = ⟨H_c, W′⟩).

The rules are iterated to a fixpoint inside each pair class (E2 grows with the ok set). A pair class all of whose c are ok joins OKP; this is repeated in rounds (E1 grows with OKP). Soundness is by induction on the order in which ok and OKP statements are established: each rule uses only statements established earlier.

### 2.7 The theorem

**Theorem 2.9** (PROVED from the COMPUTED inputs P2–P7 and the CITED DL24 Lemma 2, Prop. 6, Prop. 8, Carter Lemma 3 (via DL24), LR16 Cor. 1.4, BGRW17 Thm 1.1, Thm 1.2, Cor. 1.3). *For each of the two configurations (e)(II)+3780 and (e)(II)+2240, Ni(𝒞) is a single B₁₁-orbit.*

*Proof.* Ni(𝒞) ≠ ∅ (tuples 201–203, 301–303 of P8: product 1, classes and generation asserted). Let T ∈ Ni(𝒞). By §2.2(a)–(b), T lies in the orbit of a tuple in normal position with an anchored pair class v. By P5–P6 every active pair class is in OKP; by P7 every other pair class enters OKP after at most three rounds; so all 39 248 pair classes are in OKP (asserted: `OKP.all()`), and T ∈ 𝔒. ∎

No quotient by Inn or Aut is used; Inn enters only through §2.2(b), a braid statement.

---

## 3. Computation (COMPUTED; verbatim `.out` lines)

P2 (lines 21–22):
```
  C_W(u0)-orbits on C8: 39248 (sum of orbit sizes = |C8| = 3628800: True) ; x' = (L1 L2)^-1 = -(w u0)^-1
  <w,u0> transitive on the 120 reflections: 34064 pair classes (54 W-classes of x') ; not transitive: 5184 (65 W-classes of x')
```
P3 (lines 29–32): AY-3's Stage-2 statistics over P₀ reproduced; criterion D decides 184 of 185 (3780) and 260 of 260 (2240) undecided triples:
```
  (e)(II)+3780: P0 = pair class 11396 (x' in the class of size 5443200) ; l(y_c) distribution [(4, 110), (6, 2077), (8, 1593)] ; good 3569 (one class: True) ;
    escaped by B (l <= 6) 26 ; undecided before criterion D 185 (AY-3: 3569 good, 26 B, 185 undecided) ; decided by D 184 ; stuck after D 1
  (e)(II)+2240: P0 = pair class 30134 (x' in the class of size 23224320) ; l(y_c) distribution [(6, 880), (8, 1360)] ; good 1980 (one class: True) ;
    escaped by B (l <= 6) 0 ; undecided before criterion D 260 (AY-3: 1980 good, 0 escaped, 260 undecided) ; decided by D 260 ; stuck after D 0
```
P4 (lines 35–153): one row per W-class of x′ (class index in the script's invariant-sorted class list, class size, ℓ(x′), number of transitive pair classes, good vertices, number of good classes, escapes by edge/B/D, stuck vertices, sorted sizes |T′| of the stuck W′). Every class with a good vertex has exactly one good class. Stuck vertices: 3780 — classes 29, 33, 36, 41, 44 (one vertex each; W′ with 14, 14, 16 / 16, 16, 16 / 32 / 32 / 32 lines); 2240 — classes 34, 35, 43, 47 (two vertices each; W′ with 39, 39 / 19 ×6 / 39, 39 / 39, 39 lines). (Development observations in scratch runs, not asserted by the committed script, hence UNVERIFIED in the sense of this note: for the stuck vertex of class 41, c commutes with x′ and no reflection of its 32-line W′ has an escaping fibre move; for the stuck vertex of class 33, c commutes with x′ and every reflection of the examined 16-line W′ commutes with c, so both fibre moves fix c. HEURISTIC reading: the stuck W′ lie in the centralizer of c — for the 32-line case presumably the D₆ + 2A₁ subsystem of reflections commuting with c, which has exactly 30 + 2 = 32 lines.) For 2240 the classes 83 (size 4480, 1 pair class) and 85 (size 37 800, 12 pair classes) have no good vertex:
```
    classes without good vertex (their pair classes are treated in P7): [(83, 4480, 1), (85, 37800, 12)] ; active pair classes: 34051
```
P5 (lines 158–159):
```
  (e)(II)+3780: active pair classes 34064 ; edges tested 127526 ; merges 34063 ; rounds 3 ; classes of giant parts: 1
  (e)(II)+2240: active pair classes 34051 ; edges tested 136607 ; merges 34050 ; rounds 3 ; classes of giant parts: 1
```
P6 (lines 164–169): 3780 — 1610 active pairs with stuck triples, 1718 stuck (pair, c, W′): 1628 escape into good targets (m 747, p 500, q 381) and the remaining 90 (the 30 pair classes of x′-class 33, three W′ each) into ok targets found by lookup; 2240 — 1378 pairs, 3108 stuck triples, all into good targets (m 1737, p 877, q 494). Not escaped: 0 in both.

P7 (lines 172–184):
```
  (e)(II)+3780: pair classes outside OKP at start: 5184 (non-transitive 5184, transitive without good vertex 0)
    round 1: pairs processed 5184 ; fully escaped 4701 ; remaining pairs 483 (remaining (pair, c) 39836) ; ...
    round 2: pairs processed 483 ; fully escaped 465 ; remaining pairs 18 (remaining (pair, c) 4667) ; ...
    round 3: pairs processed 18 ; fully escaped 18 ; remaining pairs 0 (remaining (pair, c) 0) ; rule counts [('hyp', 13843), ('pair', 54197)]
  => (e)(II)+3780: every pair class is in OKP: Ni is exactly ONE B_11-orbit
  (e)(II)+2240: pair classes outside OKP at start: 5197 (non-transitive 5184, transitive without good vertex 13)
    round 1: pairs processed 5197 ; fully escaped 5086 ; remaining pairs 111 (remaining (pair, c) 3608) ; ...
    round 2: pairs processed 111 ; fully escaped 110 ; remaining pairs 1 (remaining (pair, c) 128) ; ...
    round 3: pairs processed 1 ; fully escaped 1 ; remaining pairs 0 (remaining (pair, c) 0) ; rule counts [('hyp', 2240)]
  => (e)(II)+2240: every pair class is in OKP: Ni is exactly ONE B_11-orbit
```
(The elided rule counts are printed in full in the `.out`; each counts (pair, c) decisions by the rules of §2.6.)

SUMMARY (last lines):
```
  (e)(II)+3780   Ni(C) is exactly ONE B_11-orbit (PROVED in the note from P2-P7 + DL24 Lemma 2/Prop. 6/Prop. 8, LR16 Cor. 1.4,
                 BGRW17 Thm 1.1/Cor. 1.3) ; Theorem A certificate (B2) on 3 tuple(s) of it: True
  (e)(II)+2240   Ni(C) is exactly ONE B_11-orbit (PROVED in the note from P2-P7 + DL24 Lemma 2/Prop. 6/Prop. 8, LR16 Cor. 1.4,
                 BGRW17 Thm 1.1/Cor. 1.3) ; Theorem A certificate (B2) on 3 tuple(s) of it: True
ALL ASSERTIONS PASSED
```

**What the script asserts** (beyond the counts): completeness of the pair enumeration (Σ orbit sizes = |C₈|); the pair-move, fibre-move and c-move formulas and the pair lemma against explicit braid words; that `par_lines` agrees with AY-3's definition of W_g on 200 samples; that the first 9 fixed-root counts determine (pqC, ℓ) of a class; one good class per x′-class; that every non-ok vertex of an active fibre is D-stuck with ℓ = 8; every GAP conjugator (b = gag⁻¹); the transported stuck sets against a recomputation in the pair's own frame; that all pair classes end in OKP; product 1, classes, generation and the certificates of the six tuples.

---

## 4. Certificates (COMPUTED, `.out` P8, lines 187–250)

GAP with the AX-1 cocycle code copied verbatim (via AY-3): dim Z¹_par / B¹ / H¹_par = 14 / 8 / 6; Chevalley–Weil Hodge numbers (3, 3) for every a ∈ (Z/24)^×; γ = T_A^{o_A} T_B^{o_B}, asserted to fix the tuple; P₀ = x² − τx + 1 with four root-of-unity eigenvalues besides; σ(P₀) ≠ P₀ (σ: ζ₈ ↦ ζ₈³). B2 (`at2` §2.5, VALID 0.95): 𝒩 = ∏_{a∈(Z/8)^×} a(R) of degree 16, factored by flint: 𝒩 = R⁴ with R irreducible of degree 4, no cyclotomic factor. B1 (`at2` §2.4) only in its corrected scope: τ = a + b√2 ∈ Q(√2) ⊂ R, so σ(τ) = a − b√2 is real; "holds" = exactly one of |τ|, |σ(τ)| exceeds 2 (decided exactly).

| configuration | tuple | origin | braid-move attempts | γ | τ | σ(τ) | B2 | B1 |
|---|---|---|---|---|---|---|---|---|
| (e)(II)+3780 | 201 | AY-3 witness, pair class P₀ | 0 | T_[2,4]^2 T_[4,9]^24 | −46 − 24√2 | −46 + 24√2 | holds | n/a (both > 2) |
| (e)(II)+3780 | 202 | AY-3 witness, P₀ | 3 | T_[3,5]^24 T_[5,8]^8 | −2 − 2√2 | −2 + 2√2 | holds | holds |
| (e)(II)+3780 | 203 | new, non-transitive pair class 22 | 1 | T_[1,3]^18 T_[2,5]^8 | −22 + 12√2 | −22 − 12√2 | holds | n/a (both > 2) |
| (e)(II)+2240 | 301 | AY-3 witness, P₀ | 0 | T_[1,4]^9 T_[2,6]^8 | −10 + 6√2 | −10 − 6√2 | holds | holds |
| (e)(II)+2240 | 302 | AY-3 witness, P₀ | 3 | T_[1,5]^8 T_[3,6]^8 | −8 + 7√2 | −8 − 7√2 | holds | holds |
| (e)(II)+2240 | 303 | new, non-transitive pair class 22 | 1 | T_[2,4]^6 T_[4,10]^8 | −12 − √2 | −12 + √2 | holds | n/a (both > 2) |

γ is written T_[i,j]^o (full twist of the points i..j raised to the order of the block product); "braid-move attempts" = number of seeded 40-letter scrambles applied by `certify` before a certificate was found; the printed `TUPLE` lines are the certified tuples (exact: [s, integer matrix w] per entry, entry = ζ₈^s·w in the AX-1 weight coordinates). Tuples 201, 202, 301, 302 coincide with AY-3's (same construction and seeds) and give the same γ and τ as AY-3 `.out` P4 (consistency check). Since each configuration has one component (Theorem 2.9), one certified tuple suffices; three are given.

---

## 5. Conclusion per configuration

**(e)(II)+3780** [L₁, L₂, (3780, 0; 0₆, ½₂), R⁸]: **exactly one Hurwitz component** (Theorem 2.9), certified by B2 (three tuples; B1 also on 202).
**(e)(II)+2240** [L₁, L₂, (2240, 0; 0₆, ⅓, ⅔), R⁸]: **exactly one Hurwitz component**, certified by B2 (three tuples; B1 also on 301, 302).

**Corollary C** (`at2` §3.5, from `an1` v2 §6): "If every B_N-orbit on Ni(𝒞) contains a tuple satisfying the hypotheses of Theorem A (§2.3), then no maximal descended source exists for that datum." For N′ = 11, maximal means period dimension N′ − 3 = 8, which is rStation 115's (H3) threshold m² − 1 = 8 (m = 3) (AX-1 §1 item 8). Hence:

**Proposition AZ-2** (PROVED; CONDITIONAL on (C1)–(C5)). For each of the two (e)(II) configurations there is no descended source satisfying (H3) (period dimension ≥ 8) for the datum (W(E₈)·μ₈, U, 𝒞) over K = Q(√−2).

Conditions:
- (C1) Relevance: rStation 115 Thm 3 (CLAIMED, unrefereed) makes (e)(II) a configuration of a hypothetical descended reflection-type source over Q(√−2); its source definitions are those of rStation 75 v2 (CLAIMED). rStation 115 itself states that it does not know whether any configuration is realized.
- (C2) Theorem A and Corollary C in their repaired v2 form (`at2`: blind review VALID after repairs R2–R7, conf 0.85; repairs not re-reviewed); B2 (VALID 0.95); B1 used only with τ ∈ Q(√2).
- (C3) The cited results: DL24 Lemma 2, Prop. 6, Prop. 8; Carter Lemma 3 (via DL24); LR16 Cor. 1.4 (computer-assisted, classification-based); BGRW17 Thm 1.1, Thm 1.2, Cor. 1.3 (case-by-case and partly computer-verified; Cor. 1.3 also uses Dyer [Dye90, Thm 3.3], not fetched); the textbook facts on reflection subgroups (§2.1).
- (C4) The arguments of §2 (Lemmas 2.3–2.7, the rules of §2.6, Theorem 2.9) are unreviewed.
- (C5) The computation is a single implementation (no independent reimplementation yet); parts of its infrastructure (root permutations, pqC test, pair BFS, canonical forms, move formulas) are copied from AY-3, whose note is under blind review at the time of writing.

**Status of the Q(√−2) list of rStation 115 Thm 3** (CONDITIONAL on the above, on AX-1 (unreviewed) and on AY-3 (unreviewed, under review)):
- (d): all nine configurations excluded at the Theorem A level by AX-1 (hitting sets, every member certified); (d)(I) only for maximal (period dimension 9) sources.
- (e)(I): exactly one component, certified (AY-3) — maximal (dimension 9) sources only.
- (e)(II): both configurations — this note.
- (e)(III): eight configurations, one component each, certified (AY-3).
- (f): one component, certified (AX-1).

So, under these conditions, the Theorem-A-level exclusion is complete for all three Q(√−2) classes of rStation 115, **except the 8-dimensional divisor cases of (d)(I) and (e)(I)** (N′ = 12, period dimension exactly 8), which Theorem A does not reach.

---

## 6. What remains OPEN

1. **Nothing is open about the component count of (e)(II)** within the stated conditions. What is missing is *verification*: a blind review of §2 (in particular Lemma 2.5, the D-availability argument via BGRW Cor. 1.3, and the soundness of the rules of §2.6), and an independent reimplementation of P4–P7 (C5).
2. The 8-dimensional divisor cases of (d)(I) and (e)(I) (N′ = 12) — non-goal here.
3. Whether any configuration of rStation 115 Thm 3 is realized at all (rStation 115 §6 does not decide it; neither does this note).
4. The quoted literature results enter as black boxes (C3); in particular LR16 Cor. 1.4 and the sufficiency direction of BGRW17 Thm 1.1 rest on computer verification by their authors.

---

## 7. Reproduction manifest

Command (repository root): `python3 research/experiments/az2-e2-components.py > research/experiments/az2-e2-components.out`
Dependencies: Python 3.9.6, numpy 2.0.2 (integer arrays only), python-flint 0.6.0, GAP 4.14.0 at `~/opt/gap-4.14.0/gap` (override with environment variable `GAP`). Processes: the Python process plus at most two GAP certificate jobs (and a short GAP conjugator job) during P4–P6; then the Python process plus three forked workers during P7 (≤ 4 at any time). Peak memory: below 8 GB (HEURISTIC estimate; not measured precisely).

| item | value |
|---|---|
| script | `research/experiments/az2-e2-components.py`, sha256 `9a8f84a6aaeba535d1597eab5e48ca0159a364ca48fda0c2f4f18862a26cdfd5` |
| output | `research/experiments/az2-e2-components.out` (257 lines, last line `ALL ASSERTIONS PASSED`), sha256 `c8b6e13f07fae7b17e4adbcf6efe54ab5f8ff43678be62c8069a42337c48229c` |
| run A (committed `.out`) | `time python3 research/experiments/az2-e2-components.py > research/experiments/az2-e2-components.out`: real 29 min 42.3 s, user 58 min 16 s, exit 0 |
| run B | `time PYTHONHASHSEED=12345 python3 research/experiments/az2-e2-components.py > /tmp/az-AZ2/runB.out`: real 29 min 9.8 s, user 57 min 5 s, exit 0 |
| comparison | `cmp` of the two `.out` files: identical (same sha256) |
| stage timings (stderr, run A) | GAP classes 1.7 s; pair classes 24.8 s; pair-move targets 104.5 s; fibres 3780 / 2240 140.6 / 163.6 s; pair union-find 185.0 / 206.1 s; stuck triples 214.0 / 217.4 s (certificate GAP jobs finished by 217.4 s); P7 3780 rounds 1–3 ended 716.9 / 737.1 / 738.0 s; P7 2240 rounds 1–3 ended 1765.1 / 1782.1 / 1782.2 s |
| development history | a development run with the same mathematics (before two output-formatting changes: sorted stuck-size lists, two-line P8 headers, and a faster but equivalent test in the c-move rule) gave the same counts in P2–P8 |

**Exactness.** Permutations of the 240 roots as integer numpy arrays; integer matrices; python-flint fmpz/fmpq polynomials and matrices; GAP integers, permutations and cyclotomics. No floating point in the mathematics; the only floats are the stderr timings (`time.time()`); `grep -nE "float\(|math\.|np\.float|numpy\.float"` on the script returns nothing.
**Determinism.** Fixed seeds (`random.Random`, GAP Mersenne twisters); all enumerations sorted by canonical keys; GAP class representatives and GAP conjugators enter only through conjugation-invariant results (counts, ok/stuck sets, sorted size lists). A development run exposed one representative-dependent output (the order in which stuck subgroup sizes were listed in P4); it is now sorted. The worker results are collected in input order.

---

## 8. Sources

Fetched in this run:
- **[BGRW17]** B. Baumeister, T. Gobet, K. Roberts, P. Wegener, *On the Hurwitz action in finite Coxeter groups*, arXiv:1512.04764 (journal version not consulted), https://arxiv.org/pdf/1512.04764, retrieved 2026-12-22 15:06 UTC, sha256 `6c4dc4cd8b2a9aec474136a1b65bff3ef5a68a83f0c3665a758ebd7c66934b05` (text by pypdf in `/tmp/az-AZ2/bgrw17.txt`). Used: Theorem 1.1, Theorem 1.2, Corollary 1.3 (quoted in §2.1).

Fetched in Phase AY (local copies re-read and hashed in this run, unchanged):
- **[DL24]** T. Douvropoulos, J. B. Lewis, EJC 31(1) (2024) #P1.27, https://www.combinatorics.org/ojs/index.php/eljc/article/download/v31i1p27/pdf, `/tmp/ay-AY3/dl24-ejc.pdf`, sha256 `5c971d745fdbd5a053f832dfeb36c78b36809bfb8d0e293f3c1037a6cf3b0ef8`. Used: Lemma 2, Lemma 4, Definition 5, Proposition 6, the proof of Proposition 7 (Carter Lemma 3), Proposition 8, Corollary 9 (method), §2.2.
- **[LR16]** J. B. Lewis, V. Reiner, arXiv:1603.05969v2, `/tmp/ay-AY3/lr16-arxiv-v2.pdf`, sha256 `a95dba74693389e8661684e6daadbf25ca323d6eb679f91563e924908c51a2a0`. Used: Corollary 1.4.

Not fetched (UNVERIFIED as citations; enter only through the quoting sources): [Car72] Carter, Lemmas 2–3; [Weg17]; [WY23]; [Dye90]; Humphreys' textbook (§2.1, standard facts on reflection subgroups).

Repository inputs read (not edited): `research/notes/ay3-e-we8mu8-components.md` (§§1–5, 11), `research/experiments/ay3-e-we8mu8-components.py` and `.out` (code reused with attribution; numbers compared in P3 and P8), `research/notes/ax1-q2-descent-components.md` (§§1–2), `research/experiments/ax1-q2-certificates.py` (header; GAP code reached via AY-3), `research/notes/at2-proposition-am-standalone-v2.md` (§§2.1–2.5, 3.5), `/tmp/ax-src/r115v1.md` (rStation 115 v1, CLAIMED; Thm 3, (H3), Table 1 row (e)(II) at line 194; sha256 `e9dfd815013de17229eabf776a78b4c7c22ac5b680678b6b36c3cdd10a310809`).

---

## 9. Ideas for backlog (not pursued)

1. **Independent reimplementation of P4–P7.** A GAP (or C) reimplementation of the fibre problems, the pair union-find and the per-(pair, c) rules, with the stuck counts of P4/P6 (1/2 stuck vertices per class; 1718/3108 stuck triples) and the round structure of P7 as cross-checks. This would discharge (C5), and is cheaper than the original search because the rule set is now fixed.

2. **A structural lemma for the stuck triples.** In the development runs the stuck vertices of x′-classes 33 and 41 (3780) had c commuting with x′, and for class 33 all reflections of the examined W′ commuted with c (UNVERIFIED observation, §3). If all stuck triples are of this "W′ centralizes c" type, a lemma of the form "if every reflection of the block commutes with c, then a pair move with some block reflection reaches a good triple" would remove the GAP conjugators from P6 and might shorten the proof to a few explicit cases.

3. **The method for G₃₁·μ₈ ((d)).** The rules of §2.6 need only (i) a pair normal form for long blocks, (ii) Hurwitz transitivity of reduced factorizations inside the subgroup they generate, and (iii) a first-entry statement. For the complex reflection group G₃₁ none of (i)–(iii) is available from the literature used here; computing them for G₃₁ (AX-1's PF data) would turn AX-1's hitting sets for (d) into exact component counts.

4. **The N′ = 12 divisor cases ((d)(I), (e)(I)).** Theorem A excludes only maximal (dimension 9) sources there. A boundary-induction argument (AN-5 style) adapted to the one-component Nielsen classes now known for (e)(I) might reach the dimension-8 case; the at2 §4.2 warning (boundary unipotents alone cannot fire B1/B2) applies.

5. **A Conjecture-1-type statement for tuples with non-reflection specials.** The computation suggests that, for these W(E₈)·μ₈ configurations, Hurwitz orbits on generating tuples are determined by classes alone. A general lemma reducing such tuples to DL24's Conjecture 1 (via the pair-fibre decomposition of §2.4) would make the per-configuration computations unnecessary.

---

## Orchestrator note (appended 2026-12-22, Phase AZ; text above unchanged)

R12 and the status paragraph of §5 describe AX-1 and AY-3 as "unreviewed". At the time of this phase's commit, AX-1 had been blind-reviewed in Phase AY (`research/reviews/ay1-ax1-components-blind.md`: Theorem F VALID 0.92, covering argument VALID 0.90, Proposition AX VALID as CONDITIONAL; working-level verified, `research/notes/ay-q2-synthesis.md` §1), and AY-3's results for (e)(I) and (e)(III) had been blind-reviewed with an independent reimplementation in this phase (`research/reviews/az1-e-we8mu8-blind.md`: Theorem 3.5 VALID 0.92, Proposition AY parts 1–2 VALID as CONDITIONAL 0.88; working-level verified, `research/notes/az-q2-closure-synthesis.md` §1). The result of this note for (e)(II) remains **unreviewed** and is a single implementation. Orchestrator rerun of `research/experiments/az2-e2-components.py` with PYTHONHASHSEED=16181: exit 0, 1742 s wall, byte-identical `.out`, `ALL ASSERTIONS PASSED` (`research/state/az-run.md`).

## Orchestrator note (appended 2026-12-23, Phase BA; text above unchanged)

**How the review was done.** This note was reviewed blind in Phase BA, with an independent exact reimplementation, in `research/reviews/ba1-e2-components-blind.md` (BA-1).
- The packet contained a stripped copy of this note, without the script, its output or any earlier review.
- The reimplementation is `research/experiments/ba1-az2-reimpl.py` / `.out`. It uses its own anchor u₀, its own canonical forms, its own stuck-subgroup search (cross-checked against a naive search) and its own cocycle code.
- The referee made three byte-identical runs of about 10.5 min each; the orchestrator reran it with a fourth hash seed (`research/state/ba-run.md`).

**What was reproduced.** Every canonical number of §0 R3–R7 and §3 P2–P7:
- 39 248 pair classes;
- the split 34 064 / 5184 into 54 / 65 x′-classes;
- the per-class fibre data and the stuck W′;
- 34 064 / 34 051 active pair classes;
- 1718 / 3108 stuck triples, with the split 1628 + 90;
- all pair classes in OKP.

**Verdicts.**
- Lemma 2.3 VALID (conditional) 0.92; Lemma 2.4 VALID 0.93; Lemma 2.5 VALID 0.90; Lemmas 2.6 and 2.7 VALID 0.95.
- The six rules of §2.6 VALID, 0.90–0.95.
- **Theorem 2.9 VALID, conditional, 0.90 for each of (e)(II)+3780 and (e)(II)+2240.**
- Certificates on four tuples of the referee's own construction VALID, 0.92.
- **Proposition AZ-2: GAP (repairable) as stated, because two conditions are missing.** With them it is VALID as a CONDITIONAL statement, 0.85. The missing conditions are:
  - F4: the factorization of the period map through the 8-dimensional Hurwitz space (rStation 75 Lemma 2.3 / rStation 115 §2.2, CLAIMED);
  - F5: U is the natural representation or a Galois twist of it; certificates transfer to the twists.
- No FALSE item.

**Further repairable gaps.**
- F1 and F2: the reflections of G″ and the Inn lemma were deferred to earlier work in the packet. Both are true and were re-proved by the referee.
- F3: Lemma 2.5 should state that each produced subgroup is also checked to lie in S.

**Observations.**
- Rule D of §2.6 was never needed in the referee's runs, and the round counts depend on the schedule.
- The UNVERIFIED development remark of §3 P4 holds for 3780 (stuck W′ = D₆+2A₁, D₄+4A₁, 2A₃+2A₁, made of reflections commuting with c). It fails for 2240, where the stuck W′ are E₆+A₂ and A₅+A₂+A₁. In both cases c commutes with x′.
- The R12 / §5 status statements above are superseded: (e)(II) is now working-level VERIFIED, CONDITIONAL, with conditions F4 and F5 added to Proposition AZ-2.
- The clean statement, with F1–F5 folded in, is §4.10 of `research/notes/az3-q2-descent-standalone-v2.md`.

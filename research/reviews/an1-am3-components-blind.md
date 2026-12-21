# AN-1 · Blind adversarial review of `research/notes/am3-q5-components.md`

*Phase AN, reviewer AN1, 2026-12-21.*

**Scope.** This review covers the (b)(I) N′ = 12 component count and the five N′ = 11 classes in AM-3.

**What I read.**
- The note itself.
- `research/experiments/am3-q5-components.out` (tail), and `research/experiments/am3-q5-components.py`: `moves`, `single_moves`, `escape_check`, `connect` (lines 665–756).
- The two cited sources, fetched fresh.

**Blindness.** I did not read `am-descent-synthesis.md`, any other file under `research/reviews/`, `research/state/` or `research/checkpoints/`. There was no accidental exposure.

**Labels.**
- PROVED (checked by me), COMPUTED (my own script, output quoted), CITED (fetched by me), GAP, FALSE.
- "Note" means the AM-3 note.

## 0. Artefacts and commands

The committed files match the hashes the note gives:
- `.py`: `d1fd42a1…3135184`
- `.out`: `f7e7afb0…9a232`

I did not rerun the committed script.

**Independent re-derivation.** I wrote a fresh script, `/tmp/an-an1/check_bI.py`, using no code from the repo.
- Pure Python with `Fraction`, working in Q(√5) exactly.
- W(H₄) is built as a permutation group on its 120 roots, with the root-basis model given in the note.
- Command: `cd /tmp/an-an1 && time python3 check_bI.py > check_bI.out`.
- Runtime: real 49.7 s.
- sha256 of the script: `61c815f920237383a6f104b299751948763bd3abc6273f082331c5fa23cb64d9`.
- sha256 of the output: `af992b2ed054c35a8be439e3ad8fc869f50fc3b17fd907d6d53c5d1c9a73e927`.
- A first run stopped on an assertion. The cause was a bug in my own script: I built bitmasks with `sum` over a list containing repeated reflections. I fixed it with `set(...)` and reran; the output below is from the corrected run.

**Sources fetched** (to `/tmp/an-an1/`):
- DL24 PDF: https://www.combinatorics.org/ojs/index.php/eljc/article/download/v31i1p27/pdf, sha256 `5c971d74…cf3b0ef8`.
- LR16 v2 HTML: https://arxiv.org/html/1603.05969v2, sha256 `a61cf2f8…84930720`.

**COMPUTED output** (verbatim):
```
|W| = 14400
#reflections = 60
#{w in W: w^2=-1} = 60
single W-class: True
#reflection subgroups = 2760  t=36s
#ordered pair classes = 17 sizes [60, 60, 120, 120, 120, 120, 120, 120, 120, 120, 120, 120, 120, 120, 120, 120, 1800]
classes (order,ell,pqC,size): [(1, 0, True, 60), (2, 2, True, 1800), (2, 4, False, 60), (3, 4, False, 120), (3, 4, False, 120), (4, 4, False, 120), (4, 4, False, 120), (5, 4, False, 120), (5, 4, False, 120), (5, 4, False, 120), (5, 4, False, 120), (6, 4, True, 120), (6, 4, True, 120), (10, 4, True, 120), (10, 4, True, 120), (10, 4, True, 120), (10, 4, True, 120)]
#pqC classes = 8
admissible R per pqC class: {0: 28, 1: 5, 5: 1, 7: 1, 9: 1, 10: 1, 11: 1, 16: 1}
#nodes = 66 per class {0: 51, 1: 9, 5: 1, 7: 1, 9: 1, 10: 1, 11: 1, 16: 1}  t=46s
|B| over non-pqC classes: [0, 0, 0, 0, 0, 0, 0, 0, 0]  t=46s
moves 2772 landed pqC 2684 components 1  t=50s
```

**How my script differs from AM-3's.** It shares no code with AM-3 and makes its own choices.

| step | how my script does it |
|---|---|
| pqC | Def. 5 directly: some reduced factorisation generates W_x. Here W_x is the set of t with ℓ(tx) = ℓ(x) − 1 (Carter, DL24 Lemma 2), and ℓ = rank(x − 1). |
| μ-enumeration | Counts compositions satisfying Lemma 5(iii). It does not search for realisations. Realisability follows from DL24 Prop. 8(4) plus padding with pairs (t,t); see §3. |
| representative tuples | Built from a reduced factorisation plus rk − ℓ generating pairs. |
| moves | Applied exhaustively: 2 special moves plus 10 × 4 single moves per node, so 2772 in total. |
| completeness check | Each landing tuple is asserted to lie in the enumerated node set. This passed for all 2684 landings with pqC x. |

## 1. Class L = iW(0₂,½₂) has 60 elements

**COMPUTED.** #{w ∈ W : w² = −1} = 60, and these 60 elements form one W-class.

**PROVED (quaternionic check).** Write W(H₄) = {v ↦ a v b, v ↦ a v̄ b : a, b ∈ 2I}/±. Then:
- For the orientation-preserving maps, w² = −1 forces a² = ±1 and b² = ∓1. That gives 30 + 30 = 60 elements.
- No orientation-reversing w has w² = −1. Its square is v ↦ (a b̄) v (ā b), and this fixes v = 1 up to sign +1.
- If w² = −1 then w has eigenvalues ±i, each with multiplicity 2. Hence iw has spectrum (1,1,−1,−1), and iw is an involution.

Since i is central, the G″-class of iw is i·(W-class of w), of size 60. The centraliser order is 28 800/60 = 480. This agrees with the note's explanation that "480" is the centraliser order.

**Verdict: CORRECT.**

## 2. Normal position: Lemma 1 and Lemma 2

**Lemma 1.**
- With σ_j(a,b) = (aba⁻¹, a), the inverse is σ_j⁻¹(a,b) = (b, b⁻¹ab). So σ_j⁻¹ moves the right-hand entry left unchanged.
- Repeating this moves each special entry left in turn, and the order of the special entries is kept.
- The special entries are left unchanged. Block entries are conjugated, but they stay reflections, and the classes are preserved.
- In (b)(I) the "two L entries" are both unchanged, so moving to normal position never changes the special pair. Their relative order does not matter here anyway, because both specials lie in L.

**Lemma 2.** I re-derived it.
- (a) Rotation conjugates g₁ by g₂⋯g_N = g₁⁻¹.
- (b) One pass of σ₂⋯σ_{N−1} maps (h₁, …, h_k) to h₁(h₂, …, h_k, h₁)h₁⁻¹.
- The set {g : c_g(O) = O} is a subgroup. It contains every entry of every tuple in O, because rotations bring any entry to the front. Those entries generate G″, so the subgroup is all of G″.

**Verdict: CORRECT.** Braid moves exist, they preserve the orbit, and conjugation acts trivially on orbits.

## 3. Cited theorems: hypotheses and fit

**[DL24, Thm 18]** (CITED, EJC 31(1) #P1.27, §4, p. 13): "Conjecture 1 is true whenever g is a parabolic quasi-Coxeter element in the finite Coxeter group W."
- Conjecture 1 (p. 2) is quoted exactly in the note.
- Def. 5 (p. 6) is quoted exactly.
- The hypotheses are only: W is a *finite Coxeter group* (= finite real reflection group, §2.1), and g is pqC in W.
- There is no "well-generated" hypothesis. That notion appears only in DL24's introduction and in its footnote about complex groups, where the conjecture fails for some exceptional complex groups [LW22]. The theorem is never applied to the complex group G″ = W·μ₄. It is applied only to the reflection block, which is a reflection factorisation of x ∈ W(H₄). That is correct.
- **Identity case** (class (0), x = 1). The empty factorisation is reduced and generates the trivial parabolic subgroup, so 1 is pqC by Def. 5 and Thm 18 applies.
- **Conventions.** DL24's move σ_i(g_i, g_{i+1}) = (g_{i+1}, g_{i+1}⁻¹g_i g_{i+1}) is the note's σ⁻¹, so the orbits are the same.
- **Hurwitz-invariant data.** The node datum (R, μ = multiset of R-classes) is exactly DL24's pair of invariants.
- **Single-class components.** Every irreducible reflection subgroup type that occurs (A1, A2, A3, A4, D4, H3, H4, I₂(5)) is oddly-laced, so each component has one reflection class (CITED, LR16 Thm 1.1 remark). Hence μ = (n_j) is right.
- **Fit:** satisfied in every place it is used.

**[LR16, Cor. 1.4]** (CITED, arXiv:1603.05969v2, §1 and §4.3): "If ℓ_T(w) = ℓ, then every factorization of w into m reflections lies in the Hurwitz orbit of some t … with t₁ = t₂, t₃ = t₄, …, t_{m−ℓ−1} = t_{m−ℓ}, and (t_{m−ℓ+1}, …, t_m) is a shortest reflection factorization of w."
- The setting is "a finite real reflection group" (abstract, §1, Prop. 4.1). The paper's Theorem 6.1 remark states that "Corollary 1.4 applies to any element of W."
- The proof of Lemma 1.2 is case-based and computer-assisted (stated in LR16 itself). DL24 Lemma 4 restates the corollary for finite Coxeter groups.
- Uses in the note:
  - Lemma 5(iii): applied inside the irreducible component R_j, which is a finite real reflection group, with ℓ_{R_j} = ℓ_W by Carter (DL24 Cor. 9 proof).
  - Lemma 6 (E2): applied to the block in W.
- **Fit:** satisfied.

**Realisability.** Lemma 5's lower bound is attained (PROVED by me).
- Since x_j is pqC in R_j (DL24 Cor. 9), DL24 Prop. 8(4) gives a full factorisation of length 2 rk − ℓ_j.
- Padding with (t,t) keeps the product and the generated group.
- So every μ allowed by (iii) is realised. My enumeration relied on this argument rather than on a search, and still got 66 nodes.

**Minor point (P3, not an error).** The note's §3 says DL24 "notes … a uniform proof was later given by [WY23]". DL24 p. 5 does say this, so the attribution to DL24 is correct.

**Verdict: CORRECT; hypotheses satisfied.**

## 4. Enumeration of the 66 nodes over the 2760 reflection subgroups

All of the following were reproduced independently (COMPUTED above):
- 2760 reflection subgroups;
- 17 ordered-pair classes, with orbit sizes 2×60, 14×120, 1×1800 (total 3600);
- (order, ℓ, pqC) data matching table 5.1 class by class: 8 pqC classes and 9 non-pqC classes;
- admissible R counts of 28, 5 and 1 (×6);
- nodes 51 + 9 + 6×1 = **66**.

In my enumeration, admissibility means: R ⊇ W_x, which is equivalent to x ∈ R for pqC x by DL24 Cor. 9, together with closure(R ∪ w₁Rw₁⁻¹) = all 60 reflections. The second condition is Lemma 3.

**Completeness.** It is guaranteed by Lemma 5, and the logic is sound:
- x ∈ R;
- the generation condition (Lemma 3; its Schreier set reduces for (b)(I) to {x, x⁻¹} ⊂ R, which I checked);
- the bound and parity in (iii);
- all taken up to the stabiliser of the special pair.

As a cross-check, all 2684 pqC landings of my exhaustive move set fell inside the enumerated node set.

**Verdict: CORRECT.**

## 5. Connecting moves (the "2733")

**What 2733 counts.** It is the number of moves *consumed* by the script's lazy union-find (`connect`, lines 717–756). The script stops once all nodes are joined. It is not the full move set of Lemma 7, which has 66 × 42 = 2772 moves.

**Wording issue (P3).** The note's wording ("applies … every single move") slightly overstates what was executed. The logic is unaffected, since fewer moves suffice for connectivity.

**Exact recomputation.** I applied all 2772 moves exactly, with independent move formulas, and asserted product = 1 on every result.
- 2684 landed in pqC nodes.
- The node graph is connected (1 component).

The 2733/2637 versus 2772/2684 difference comes from lazy versus exhaustive consumption; it is not a discrepancy.

**Verdict: CORRECT (independently reproduced).**

## 6. The 9 non-pqC classes: escape moves

**COMPUTED.** |B| = 0 for all 9 classes, using my own formulas for the 4 single moves:
- around L₂: L₂′ = (L₂r)L₂(L₂r)⁻¹ or rL₂r;
- around L₁: after r passes L₂ (giving L₂ ↦ rL₂r), L₁′ = (L₁r)L₁(L₁r)⁻¹ or rL₁r.

So every block reflection escapes in one move, and (E1) applies trivially. This agrees with the note: (E1) for 9 classes, (E2) for 0.

**(E2) logic** (used only for the N′ = 11 classes: 52 + 10 + 10 cases). It is PROVED.
- A pair (p,p) has product 1.
- The pure braid that loops the 2-strand bundle once around s fixes s, because s is conjugated by p² = 1. It also replaces the pair by a conjugate (sps⁻¹, sps⁻¹), or the inverse loop gives the s⁻¹-conjugate.
- So the pair ranges over the whole ⟨specials⟩-orbit of p. If that orbit is not inside B, some block entry leaves B.

The note states this tersely but correctly.

**Gap (repairable, P3).** The note does not write out the pure-braid word for (E2).

**Verdict: CORRECT.**

## 7. The five N′ = 11 classes

**Not independently recomputed** (UNVERIFIED by me).
- The same Lemmas 1–7 apply verbatim, with m = 3 (or m = 2 in (b)(III)), and Lemma 3 is applied in its general Schreier form.
- I checked the general Lemma 3 statement. With transversal {1, L₁}, the Schreier generators are: R; L₁RL₁⁻¹; s and L₁sL₁⁻¹ for special s ∈ W; and sL₁ and L₁s for special s ∉ W with s ≠ L₁ (using L₁² = 1). This is correct.
- From the `.out`: in (b)(III) the B sets have size 2 and (E1) is used, which needs the "no admissible R generated by B ∩ R" check. In (b)(II), (E2) is used in 72 classes.
- The script asserts n − ℓ(x) ≥ 2 wherever (E2) is used, as the (E2) argument requires.

**Repair (optional).** Rerun my script's exhaustive-move and B-set checks for the three-special case.

## 8. Further observations

- **Hypothesis on reflections in G″.** I checked that the 60 W-reflections are the only reflections of G″. An element iw would need three eigenvalues 1, so w would need three eigenvalues −i, which is impossible for real w. So "10 reflections" unambiguously means elements of W, and DL24/LR16 apply.
- **Lemma 5 bound.** It needs only that the roots of a generating set span V_j. That is correct.
- **No FALSE statements found.**

## Verdict table

| # | Claim | Verdict | Confidence |
|---|---|---|---|
| 1 | \|L\| = 60, one class, centraliser 480 | CORRECT (COMPUTED + PROVED) | 0.99 |
| 2 | Lemma 1 (normal position), Lemma 2 (inner automorphisms trivial on orbits) | CORRECT (PROVED) | 0.97 |
| 3 | DL24 Thm 18: hypotheses (finite Coxeter group, g pqC; no well-generated condition; identity included) met for every block | CORRECT (CITED, checked) | 0.95 |
| 4 | LR16 Cor. 1.4: finite real reflection group; applied within W and R_j | CORRECT (CITED) | 0.95 |
| 5 | 2760 reflection subgroups; 17 pair classes; 8 pqC | CORRECT (COMPUTED independently) | 0.98 |
| 6 | 66 nodes, complete (51 + 9 + 6) | CORRECT (COMPUTED independently; realisability via DL24 Prop. 8(4)) | 0.96 |
| 7 | Connectivity of the node graph ("2733 moves") | CORRECT; 2733 is a lazy count (P3 wording) | 0.95 |
| 8 | 9 non-pqC classes escape by (E1), B = ∅ | CORRECT (COMPUTED independently) | 0.97 |
| 9 | (E2) argument | CORRECT; GAP (repairable, P3): braid word not written | 0.9 |
| 10 | Theorem 1 for (b)(I): one B₁₂-orbit | CORRECT, conditional on DL24/LR16 | 0.93 |
| 11 | Theorem 1 for the five N′ = 11 classes | Plausible, not recomputed: UNVERIFIED here | 0.8 |

**Overall.** The (b)(I) count of exactly one Hurwitz component stands. Every finite step was independently reproduced, and the cited theorems apply under their exact hypotheses. Only presentational P3 issues remain. The N′ = 11 counts were reviewed for logic only.

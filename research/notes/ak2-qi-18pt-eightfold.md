# AK2: the 18-point eightfold datum (𝓑, 𝓑, R¹⁶) in ⟨W(E₈), iI⟩ over K = Q(i)

Phase AK, worker AK2, 2026-12-20. Script: `research/experiments/ak2-qi-18pt-eightfold.py`. Output: `research/experiments/ak2-qi-18pt-eightfold.out`.

Labels used here:
- **COMPUTED**: an exact assert or printed value in that script.
- **CITED**: checked against a source fetched in this run (§7).
- **PROVED**: a short internal argument; nobody has reviewed it.
- **HEURISTIC**: my assessment.
- **UNCHECKED**: not examined.

"Claimed" means claimed in an unrefereed preprint. **This note does not prove any case of the Hodge conjecture.** It checks the Hodge-theoretic input that rStation 67 takes from this datum. It does not check the algebraicity of Weil classes on the family, and it does not check the transfer theorem (rStation 67 Thm B).

## 0. Verdict

1. **Discriminant: split.**
   - Convention (same as the AJ3 note): δ = (−1)ⁿ det h mod N(K^×), with n = m/2 = 4, so here δ = det h.
   - det h = 1, 1/4, 4, 1, 1, 1 for the six tuples T0–T5 (COMPUTED). Each value is a sum of two rational squares, and the script prints an explicit certificate. So δ is a norm and the class is **[1] (split)**.
   - For the Hurwitz components of T0 and T5 there is also a structural proof: (V_par, h) contains a totally isotropic K-subspace of dimension 4, so h is hyperbolic (PROVED from COMPUTED data, §3).
   - Hence this datum does not give a nonsplit eightfold. It reaches [−7], [−21] or [−11] sixfolds only through the transfer theorem of rStation 67 (Thm B, Hermitian completion), and that theorem is not checked here.
2. **Period-map rank.**
   - On the Hurwitz component of the explicit tuple T5 (§2), the period map has **rank exactly 15**. Its image is a 15-dimensional germ, a hypersurface in the 16-dimensional U(4,4) domain.
   - Status: PROVED, conditional only on Schmid's nilpotent orbit theorem (4.12) (CITED) and the standard identification of the local monodromy with the Hurwitz/Fox-calculus action. The exact input is COMPUTED: 15 K-linearly independent logarithms at two different maximal degenerations.
   - On the component of T0 = (b, b, s₁, s₁, …, s₈, s₈) the same method gives only **rank ≥ 14** (COMPUTED spans 14 and 13).
   - Other components: undetermined.
3. **Dominance: impossible** (PROVED). The Hurwitz family has dimension r − 3 = 15, which is less than 16 = 4², the dimension of the U(4,4) domain.
4. **rStation 67.**
   - Its Theorem C asserts that some invariant-zero component has a 15-dimensional period image. That Hodge-theoretic conclusion is **independently confirmed**, for an explicit component and by a different method that does not use their fifteenth-intersection number.
   - The number 397638736144650 itself is UNCHECKED.
   - Of the finite inputs of their §§3–4, these are reproduced: the representative b, the class data, the 60 hyperplanes and the flat counts 1, 60, 710, 1500, 1 (§5).

## 1. The datum and the class 𝓑

**Source quotes** (rStation 67, §1 and §3; CITED, fetched 2026-12-20):

> "Let $\mathcal B$ be its class of imaginary involutions of moving rank four, and $\mathcal R$ its class of real reflections. Consider the ordered branch datum $(\mathcal B,\mathcal B,\mathcal R^{16})$."

> "On column vectors use $s_j=I-Ce_je_j^t$ and $h_0=C^{-1}$. … A representative of $\mathcal B$ is $b=iB$, where $B=$ (3.1) … Here $B\in W(E_8)$, $B^2=-I$, and $b^2=I$. The class has size $15120$, centralizer order $92160$, and moving rank four."

**Exact definition.**
- C is the E₈ Cartan matrix with edges {1,3}, {2,4}, {3,4}, {4,5}, {5,6}, {6,7}, {7,8}.
- G = ⟨s₁, …, s₈, iI⟩ ⊂ GL₈(Z[i]), with s_j = I − C e_j e_jᵀ.
- 𝓑 is the G-conjugacy class of b = iB, with B the matrix (3.1) of rStation 67, copied into the script verbatim.
- 𝓡 is the class of the 120 reflections s_α = I − α αᵀ C⁻¹, one for each positive root α in the orbit of the columns of C.

**Uniqueness of 𝓑** (COMPUTED in GAP, and PROVED for the reduction).
- An i-type element is i·w with w ∈ W(E₈) real. Since −I ∈ W(E₈), the coset i·W(E₈) is all of G ∖ W(E₈).
- (iw)² = −w², so i·w is an involution exactly when w² = −I. Then w has eigenvalues ±i, each with multiplicity 4, so c(iw) = 4 automatically.
- Conjugacy of iw and iw′ in G is conjugacy of w and w′ in W(E₈).
- GAP finds exactly **one** W(E₈)-class with w² = −I: size 15120, centralizer 46080, containing B. It also finds exactly one G-class of i-type involutions: size 15120, c = 4, containing b, with |C_G(b)| = 92160.

So "imaginary involutions of moving rank four" is a single class. There is no second class and no mixed datum (𝓑₁, 𝓑₂).

## 2. Group, tuples, Chevalley–Weil, genus (COMPUTED)

```
  GAP |W| 696729600
  GAP |G| 1393459200
  GAP B in W true
  GAP W-classes with w^2=-I 1 sizes [ 15120 ] centralizers [ 46080 ]
  GAP B in that class true
  GAP G classes 224
  GAP G-classes of i-type involutions 1 sizes [ 15120 ] c [ 4 ] b in it true
  GAP |C_G(b)| 92160
  GAP elements with c=1: classes 1 total 120 real true order [ 2 ]
```

**Tuples** (all product-one; every entry is h₀-unitary and an involution).
- **T0** = (b, b, s₁, s₁, …, s₈, s₈).
- **T1–T4** (seeded, `random.Random(20261220+k)`):
  - b₁ and b₂ are conjugates of b by random words in the s_j.
  - (b₁b₂)⁻¹ ∈ W(E₈) is factored greedily into c((b₁b₂)⁻¹) reflections, then padded with pairs (r, r).
  - Finally 200 random Artin moves σ₁, σ₃, …, σ₁₇ are applied.
- **T5** = (b, b, s_{a₁}, s_{a₁}, …, s_{a₈}, s_{a₈}) for eight explicit linearly independent roots a_k. They are printed in the .out, with Gram matrix having 19 nonzero off-diagonal pairs.
  - They were found by a seeded scratch search over random 8-root choices: 4 of the 12 random choices gave span 15.

GAP: `|<tuple>| 1393459200` for all six tuples. So each tuple generates G, V^G = 0, and q = 0 in rStation 67's (3.2).

**Chevalley–Weil.** For every tuple:
- c = (4, 4, 1¹⁶) and m = Σc − 2·8 = 8.
- Every entry is an involution, so every nonzero local exponent is 1/2. Hence h^{1,0} = Σ age(g_j) − 8 = 4 and Σ age(g_j⁻¹) − 8 = 4.
- So the Hodge numbers are (4,4) in both conventions.
- The formula is the standard Chevalley–Weil/age formula. Its use here matches rStation 67 (3.2), CITED as their statement; no primary source was fetched for the formula.

**Genus of the G-cover** (Riemann–Hurwitz, 18 branch points of inertia order 2): g = 1 + |G|(−2 + 9)/2 = **4 877 107 201**.

## 3. The Hermitian form and the discriminant

**Method.** As in `ah1-g34-check.py` (G34 AH audit), adapted to Q(i):
- V_par = (parabolic cocycles u_i ∈ im(1 − g_i) with Σ Q_i u_i = 0) / coboundaries.
- S(a, b) = Σ_i h₀(Q_i⁻¹F_i + a_i, u^b_i), with F_{i+1} = F_i + Q_i u^a_i and (1 − g_i) a_i = u^a_i. This is Severn's G34 Lemma 7.2 formula, as used in AH/AJ.
- h = iS.

**Checks** (asserted for every tuple):
- dim of parabolic cocycles = 16, dim of coboundaries = 8, dim_K V_par = 8;
- S is skew-Hermitian;
- S vanishes on coboundaries in both slots;
- S is unchanged when the preimages a_i are shifted by ker(1 − g_i);
- for T0 and T5, S is invariant under all 17 Artin generators (the pulled-back cocycles of the moved tuple give the same Gram matrix).

```
T0: ... h = iS: signature (pos, neg, zero) = (4, 4, 0) ; det h = 1 = {} / 1
T1: ... det h = 1/4 ;  T2: ... det h = 4 ;  T3, T4, T5: ... det h = 1
det h over the six tuples: ['1', '1/4', '4', '1', '1', '1'] ; all split: True
```

- **Signature** is (4,4) for all six tuples.
- **Discriminant.** δ = det h ∈ {1, 1/4, 4}. These are norms from Q(i) (certificates (1,0,1), (0,2,4), (0,2,1)). It is constant modulo norms across the six tuples.
- **Braid orbits.** T1–T4 come from four independent random constructions, but I did **not** certify that they lie in distinct braid orbits. No orbit invariant was computed. "δ does not vary" is therefore COMPUTED for six tuples, not for six orbits.
- The class is in any case an invariant of a connected component, because S is flat (PROVED, standard).

**Structural splitness** (PROVED from COMPUTED data).
- For the components of T0 and T5, I = Σ_e im N_e (§4) is a 4-dimensional K-subspace with S|_{I×I} = 0 (asserted).
- A nondegenerate 8-dimensional Hermitian space with a 4-dimensional isotropic subspace is hyperbolic: h ≅ H⁴ with det H = −1. So δ = (−1)⁴ det h ≡ 1.
- This matches Brosnan's abstract (cited in AJ3; not re-fetched in this run, so UNVERIFIED here): maximal unipotent degenerations occur only for discriminant (−1)ⁿ.

## 4. Period-map rank

### 4.1 Upper bound (PROVED)

- The period map factors through the Hurwitz space, which is finite étale over M_{0,18} and has dimension 15.
- The target domain D(h) for U(4,4) has dimension 16.
- So the image has dimension ≤ 15 < 16, and the family is never dominant. This agrees with AJ3 F3 and with rStation 75 v2 Thm A(i): "The image is at most a hypersurface" (CITED).

### 4.2 Lower bound: method and justification

The method is the maximal-degeneration (nilpotent orbit) method. It is the same method as Severn G34 §8 (judged VALID in `research/reviews/aj1-g34-s8-second-blind.md`, one blind review) and ADFIO arXiv:1507.05710v3 Lemma 3.4/Remark 3.5. ADFIO's Remark 3.5 reads (CITED): "All we need for the conclusion is the fact that the monodromy matrices M_i are linearly independent". ADFIO §4.2 also uses the same "doubled roots" tree for W(E₆).

**Setup.**
- Choose a trivalent tree of 15 compatible curves (consecutive intervals) on 18 points.
- Near the corresponding corner of M̄_{0,18}, the complement of the boundary is (Δ*)¹⁵, and its π₁ ≅ Z¹⁵ is generated by the full twists τ_e about the curves.
- Every curve used has trivial boundary product (asserted: `prod(tup[a-1:b]) == I`). So each τ_e fixes the tuple. The sheet of the Hurwitz space through the tuple therefore maps isomorphically onto (Δ*)¹⁵, and the period map is defined on (Δ*)¹⁵ with monodromies T_e.
- T_e is computed by Fox calculus on the Artin word of τ_e. It is cross-checked against the closed formula u_i ↦ u_i + (1 − g_i)u(γ_e) for i ∈ e.

**Asserted facts at each degeneration:**
- T_e preserves S; N_e := T_e − 1 satisfies N_e² = 0, so log T_e = N_e;
- (H1) N_eN_f = 0 for all e, f;
- (H2) I := Σ im N_e = im(Σ N_e) has K-dimension 4, is totally isotropic, and N_e(I) = 0;
- N_e is S-skew-adjoint;
- (H3) S(x, N_e y) is negative semidefinite with negative-definite sum on V/I;
- every one of the 16 pairs of pants has parabolic H¹ = 0, so Gr₁ = 0 and the degeneration is maximal;
- (H4) dim_K span{N_e} = dim_Q span{N_e}.

**Argument** (PROVED, unreviewed). Write V_σ = V_par ⊗_{K,σ} C and F = F¹_σ, which has dimension 4.
- (a) **Schmid (4.12)** (CITED, read on the page scan, Invent. Math. 22 (1973), p. 233). The hypothesis is a "holomorphic, locally liftable map with horizontal local liftings Φ: Δ*^l × Δ^{k−l} → Γ∖D" with commuting monodromies (p. 232). The conclusion: "The map Ψ extends holomorphically to Δ^k … the point exp(Σ z_i N_i)∘a(w) lies in D" for Im z_i ≥ α.
  - Hence Ψ(s) = exp(−Σ z_e N_e)Φ̃(z), with s_e = e^{2πi z_e}, is holomorphic on Δ¹⁵ with Ψ(0) = F_∞ ∈ Ď, and exp(zN)F_∞ ∈ D for N = Σ N_e and Im z ≫ 0.
- (b) **F_∞ ∩ I_σ = 0.**
  - Let x ∈ F_∞ ∩ I. Then Nx = 0, so x ∈ exp(zN)F_∞ ∈ D.
  - h is definite on F¹ for points of D, while h(x, x) = 0 because I is isotropic. So x = 0.
  - Since dim F_∞ = 4 = dim I, this gives V_σ = F_∞ ⊕ I_σ.
- (c) **Independence at the limit.**
  - The tangent vector of z_e ↦ exp(z_e N_e)F_∞ at F_∞ is the class of v ↦ N_e v mod F_∞ in Hom(F_∞, V_σ/F_∞).
  - Suppose Σ c_e N_e induces 0. Since im N_e ⊂ I, the image of F_∞ under Σ c_e N_e lies in F_∞ ∩ I = 0. Together with N_e(I) = 0 this gives Σ c_e N_e = 0 on V_σ.
  - K-linear independence implies C-linear independence. So K-independence of the N_e gives independence of the 15 tangent vectors at F_∞.
- (d) **Independence near the boundary.**
  - ∂Φ̃/∂z_e = exp(ΣzN)_*[N_e·Ψ(s) + 2πi s_e ∂_{s_e}Ψ(s)].
  - As s → 0 the bracket tends to N_e·F_∞, because Ψ is holomorphic at 0. Linear independence is an open condition.
  - So dΦ̃ has rank 15 at all points of (Δ*)¹⁵ close to 0. These are points of the Hurwitz component.
  - The rank of the holomorphic period map on an irreducible component is therefore 15 on a dense Zariski-open set, and the image is 15-dimensional.

(b) uses only the nilpotent orbit lying in D, so Cattani–Kaplan is not needed. The positivity check (H3) is a consistency check on the computed S and N_e; the argument does not depend on it.

### 4.3 Exact results

```
T5, caterpillar tree, curves [(1, 2), (3, 4), (5, 6), (7, 8), (9, 10), (11, 12), (13, 14), (15, 16), (17, 18), (1, 4), (1, 6), (1, 8), (1, 10), (1, 12), (1, 14)]
   16 pairs of pants, parabolic H^1 of V on each = 0: True
   every full twist fixes T5 (trivial boundary products); Fox-calculus pullback = closed formula; T_e preserves S; N_e = T_e - 1 with N_e^2 = 0
   rk_K N_e = [4, 1, 1, 1, 1, 1, 1, 1, 1, 4, 4, 4, 4, 3, 2]
   (H1) N_e N_f = 0 for all 15 x 15 pairs: True
   (H2) I = sum im N_e = im(sum N_e) has K-dim 4, is totally isotropic for S, and N_e(I) = 0: True
   (H3) Hermitian forms S(x, N_e y): signatures [(0, 4, 4), (0, 1, 7), ..., (0, 3, 5), (0, 2, 6)] ; sum: (0, 4, 4) (negative semidefinite, sum definite on V/I)
   (H4) dim_K span{N_e} = 15 ; dim_Q span{N_e} = 15
...
spans of the fifteen logarithms: {('T0', 'caterpillar'): 14, ('T0', 'balanced'): 13, ('T5', 'caterpillar'): 15, ('T5', 'balanced'): 15}
```

The balanced tree has curves (1,2), …, (17,18), (1,4), (5,8), (9,12), (1,8), (9,14), (15,18). For T5 it also gives span 15. **Conclusion: the component of T5 has period-map rank 15** (PROVED, modulo CITED (a)).

**Why T0 fails and T5 works** (HEURISTIC explanation; consistent with the numbers). At these "doubled-root" degenerations the cycle space is

Z₁ ≅ {t ∈ K⁸ : Σ t_k a_k ∈ E₋}, with E₋ = im(1 − b).

The 15 forms are:
- |t_k|² for the 8 reflection bubbles;
- h(Σ_k t_k a_k) for the b-bubble;
- h(Σ_{k∈T} t_k a_k) for the 6 spine curves, T a set of bubbles.

For the simple roots (T0) the cross terms involve only the 7 Dynkin edges, and the forms satisfy a linear relation. The scratch run `exp1.py` found one: 2N₍₁,₂₎ + ½N₍₇,₈₎ + ½N₍₁₁,₁₂₎ − ½N₍₁₃,₁₄₎ − 2N₍₁,₄₎ − N₍₁,₁₀₎ + N₍₁,₁₂₎ = 0 (caterpillar tree). For T5, whose roots have many nonzero pairings, the forms are independent.

### 4.4 What remains open here

- **Other components.** Whether *every* invariant-zero component (for example that of T0, or of T1–T4) has rank 15 is undetermined. The T0 component has rank ≥ 14. I did not decide whether T0 and T5 lie in the same braid orbit.
- **The fifteenth Hodge intersection.** I did not reproduce the volume 397638736144650 of rStation 67 (1.2). It needs their rooted stable-tree recurrence (rStation 53 §8) and character-table packet. It is not needed for the rank-15 conclusion above.

## 5. Comparison with rStation 67 and 75 v2

| Claim (source) | Status here |
|---|---|
| B ∈ W(E₈), B² = −I, b² = I, moving rank 4; class size 15120, centralizer 92160 (67 §3) | **Agree** (COMPUTED) |
| ⟨W(E₈), iI⟩ has order 1 393 459 200 (67 §3); 224 classes (67 §4.2) | **Agree** (COMPUTED) |
| Reflection class has size 120 and moving rank 1 (67 §3) | **Agree** (COMPUTED) |
| 𝓑 is "its class" of imaginary involutions of moving rank four (67 §1) | **Agree**: it is the unique such class (COMPUTED) |
| (3.2): dim M = 8 + 2q, signature (4+q, 4+q) (67 §3) | **Agree** at q = 0 for six generating tuples (COMPUTED); q > 0 UNCHECKED |
| 60 hyperplanes in E₊, four roots each; flat counts 1, 60, 710, 1500, 1 (2272) (67 §4) | **Agree** (COMPUTED, exact over K) |
| Möbius table, orbit sizes, coefficients (4.3)–(4.5), the five structural zeros (§4.1), V_G, V_{D₄}, V_{D₆} (4.7), the volume (1.2) = 397638736144650 | UNCHECKED |
| Thm C: some invariant-zero component has a 15-dimensional period image (67 §1, §5) | **Agree**, independently and for an explicit component (T5's); the method avoids (1.2) and BBT Lemma 6.17 |
| Thm C: algebraic Weil spaces on every smooth member, via [4, Thm B] with M = 2 (67 §3) | UNCHECKED (outside scope) |
| Thm B: hypersurface transfer (67 §2) | UNCHECKED here (AK3's task) |
| "Its rational discriminant need not be computed" (67 §1) | Computed anyway: **split** |
| Local factors are norms, so the source is split (75 v2 §1.3, `certs/e8q.out`) | **Agree** (COMPUTED for six tuples; PROVED for the T0 and T5 components); their certificate file was not fetched |
| Thm A(i): 16 reflections and 2 rank-4 points, N′ = 18, "the image is at most a hypersurface" (75 v2) | **Agree** (PROVED); the bound is attained (T5) |

**Bearing on Candidate A of AJ3** (HEURISTIC).
- This datum is a *split Q(i) eightfold* source with a hypersurface image. Its only route to [−7], [−21] or [−11] sixfolds is rStation 67 Thm B (completion by a Weil surface of discriminant δ(h)/δ(h_A), transverse surface direction, rational unitary approximation, Schoen contraction).
- The Hodge-theoretic hypothesis of Thm B for m = 4 (a smooth local hypersurface Z ⊂ D(h)) is now established for the T5 component.
- Two inputs remain for an AK proof of Candidate A:
  - algebraicity of the Weil classes on that family (rStation 67 §3, using rStation 66 Thm B);
  - the transfer argument itself.

## 6. Scratch (not committed; `/tmp/ak2/`)

- `explore.g`: first GAP check of the class count.
- `lib.py`, `exp1.py`: the T0 relation and the T0 spans.
- `exp2.py`: the seeded search over 12 random 8-root choices, with span 15 for 4 of them.
- `exp3.py`: printing of the chosen roots.

The committed script fixes the T5 roots explicitly; it does not repeat the search.

## 7. Provenance

**Files written.**
- `research/experiments/ak2-qi-18pt-eightfold.py`
- `research/experiments/ak2-qi-18pt-eightfold.out` (137 lines)
- this note

**Command** (from the repository root):
```
python3 research/experiments/ak2-qi-18pt-eightfold.py > research/experiments/ak2-qi-18pt-eightfold.out
```
- Exit code 0, "ALL ASSERTIONS PASSED".
- Runtime about 4 min 50 s (GAP about 2 min 20 s). Python 3.9.6 standard library; GAP 4.14.0 via subprocess (`~/opt/gap-4.14.0/gap -q -o 8g`, overridable by `$GAP`).
- Three full runs produced byte-identical stdout (`cmp`). The third run used the final script, whose only changes after the first two runs were to the docstring and to dead code.

**Sources fetched 2026-12-20.**
- rStation 67 v1: https://rstation.ai/problems/hodge_conjecture/papers/67 (text and reviewer report).
- rStation 75 v2: https://rstation.ai/problems/hodge_conjecture/papers/75/v2 (lines 1–300 of 353 read).
- W. Schmid, Invent. Math. 22 (1973) 211–319, scan at https://webhomes.maths.ed.ac.uk/~v1ranick/papers/schmid.pdf. Pages 232–234 (statement of (4.12) and its hypotheses) were read as page images.
- Alexeev–Donagi–Farkas–Izadi–Ortega, arXiv:1507.05710v3, https://arxiv.org/pdf/1507.05710v3: §3.2–§4.4 read (Lemma 3.4, Remark 3.5, §4.1–4.2).
- Cattani–Kaplan (https://numdam.org/item/AST_1989__179-180__67_0.pdf) was downloaded but not read; it is not used.

**Repository files read.**
- `research/notes/aj3-next-proving-target.md`
- `research/experiments/af2-severn-g32.py` (Part B header)
- `research/experiments/ah1-g34-check.py` (the cup-product, Fox-calculus and (H1)–(H4) code adapted here)
- `research/notes/ah-g32-close-g34-triage.md`
- `research/reviews/aj1-g34-s8-second-blind.md`
- `/tmp/aj-w4/disc_qi.py`, `/tmp/aj-w4/e8mu4.g`, `/tmp/aj-w4/e8tuples.g`

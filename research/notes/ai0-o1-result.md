AI-0 RESULT: PASS (O1 RESOLVED - I MOVES)

# AI-0: open item O1 of the G34 degeneration audit (Severn, hexagon:2610.00387v2)

Date: 2026-12-20. Worker: AI0O1Search (computation). Subject: B. Severn's unrefereed G34 eightfold preprint, and the open item O1 of the blind review `research/reviews/ah1-g34-degen-blind.md` §4. The review had sampled about 450 braids fixing the tuple. Every one acted on V_par inside exp(n_I), i.e. preserved I = K⟨b1..b4⟩.

## Status

O1 is resolved. One explicit braid γ (13 Artin letters) fixes the tuple g = (s1,s1,…,s10,s10) exactly, and its braid-pullback monodromy on V_par does **not** preserve I (COMPUTED).

The search went further than O1 asks:
- A finitely generated subgroup of Stab(g) (8 explicit elements) acts **absolutely irreducibly** on V_par (COMPUTED).
- Hence no nonzero proper subspace of V_par ⊗ C is invariant under the braid-pullback action of Stab(g). This removes the contradiction behind O1, i.e. reducibility of the monodromy versus dominance (André + SU(h) absolutely simple).
- The earlier all-in-exp(n_I) sample came from **sampling bias**: short braid words. The same bias recurs at two deeper levels (see "Deeper bias" below). Only well-mixed braids remove it.

## Files and command

- `research/experiments/ai0-g34-o1.py` (sha256 `4fd84a1e7b472d80f3b7d56756fde0580b157071d7e2cd501948468dfd0d5dd5`)
- `research/experiments/ai0-g34-o1.out` (sha256 `4fd12eae4829e92a8c11a184ac37d9a195eff06162eb3acd7ad77a4b3a257c2e`)

Run from the repo root (Python 3.9.6, python-flint 0.6.0; no GAP call; about 4 minutes):

```
python3 research/experiments/ai0-g34-o1.py > research/experiments/ai0-g34-o1.out
```

- I ran it twice; both runs exited 0 and the outputs are byte-identical (`cmp`).
- All seeds are fixed. The output contains no timings and no paths.
- The script copies the K = Q(ω) arithmetic and the Appendix-A data (roots, b1..b8 table, printed S) from `ah1-g34-check.py`; that file is not modified. Python `Fraction` is replaced by `flint.fmpq`, also an exact rational type.
- No floating point is used anywhere, and every claimed check is an `assert`.

## Conventions (identical to `ah1-g34-check.py`)

- Free group and tuple: F_20 = ⟨l_1..l_20⟩ with ρ(l_i) = g_i.
- Artin generator σ_i: l_i ↦ l_i l_{i+1} l_i^{-1}, l_{i+1} ↦ l_i.
- Braid words: a word (a_1,…,a_n) (a = +i for σ_i, −i for σ_i^{-1}) means the automorphism φ = φ_{a_1}∘…∘φ_{a_n}.
- Hurwitz (right) action: t.word = ρ∘φ. Thus t.σ_i = (…, t_i t_{i+1} t_i^{-1}, t_i, …), and a_1 is applied first.
- Cocycles are transported by pullback, u ↦ u∘φ.
- If g.word = g, the monodromy is u ↦ u∘φ on V_par = parabolic cocycles / coboundaries. It is written in Severn's basis b1..b8, with columns = images.
- Composition: for a concatenated word AB, M_{AB} = M_B M_A (right action).
- If g.word = h g h^{-1}, the operator is u ↦ h^{-1}(u∘φ). This is the coefficient twist of Dettweiler–Wewers Thm 1.3 / Severn Lemma 8.1.
- S is Severn's Lemma 7.2 form. The script recomputes it and asserts that it equals the printed S.

## Method

1. **Fast exact transport.** Every tuple in the braid orbit consists of reflections, so each entry is stored as a root normalised to have first nonzero coordinate 1. A Hurwitz step and the pullback of a cocycle under σ_i^{±1} are then explicit local formulas. Exact consistency check: on 40 random words (seed 101) the transport equals the Fox-calculus pullback and `push_tuple` of `ah1-g34-check.py`.
2. **Construction of stabiliser elements, all exact.** For a braid β, put t = g.β. For each adjacent position j, let e ≥ 1 be the least power with t.σ_j^e = t, and set γ = β·σ_j^e·β^{-1}. Then g.γ = g exactly, asserted for every γ.
   - Observed e: 1 (equal entries), 2 (commuting distinct reflections), 3 (⟨a,b⟩ dihedral of order 6). No other value occurred.
   - For e ≥ 2, the local operator at t is the identity **on cocycles** (asserted every time), so γ acts trivially.
   - For e = 1 the local operator is exactly u ↦ u + c(u)·w_t, where w_t is the vanishing cocycle (root r at positions j, j+1). Hence T_γ = 1 + δ·cᵀ, with δ = the class of w_t transported back to g. Both δ and the coefficients c_k are computed exactly.
   - Consequently T_γ moves I iff some c_k ≠ 0 (k ≤ 4) and δ ∉ I.
3. **Search space.** Four strata of random braid words in σ_1^{±1}..σ_19^{±1}, with no immediate cancellation. All 19 positions are tested for each β.
   - short: seed 201, 5000 words, length 0..9;
   - medium: seed 202, 5000 words, length 10..60;
   - long: seed 203, 1500 words, length 61..120;
   - vlong: seed 204, 1000 words, length 300..600.
   - In total **237,500 stabiliser elements γ** were tested. Of these, 50,321 are conjugated half-twists at equal entries (e = 1). Of those, 4,725 join strands from two *different* original pairs ("Hurwitz moves of the pair structure", i.e. pairs split apart). The rest are 60,572 conjugated σ_j^2 and 126,607 conjugated σ_j^3.
4. **Witness.** The search returns the shortest moving β (length 22). Greedy single-letter deletion, keeping the moving property, shortens it. The final γ is then re-verified **independently of the fast transport**:
   - its action on 6×6 matrices;
   - its free-group automorphism, by composing the Artin automorphisms: ρ∘φ_γ = ρ and φ_γ(l_1⋯l_20) = l_1⋯l_20;
   - Fox-calculus pullback of b1..b8, equal to the fast transport.
5. **Up to conjugation by h.** The script considers γ = β·T_[2,20]·β^{-1}, where T_[2,20] = (σ_2⋯σ_19)^19 is the twist about the complement of point 1, for β = ∅ and three random β. These satisfy g.γ = h g h^{-1} with h a non-central reflection. The operator u ↦ h^{-1}(u∘φ_γ) is asserted to be the identity on V_par.

## The witness (COMPUTED)

- β = [10, −9, 8, −7, −6, −5] (length 6), j = 4, e = 1.
- γ = β σ_4 β^{-1} = [10, −9, 8, −7, −6, −5, 4, 5, 6, 7, −8, 9, −10] (13 letters).
- t = g.β has t_4 = t_5 = the reflection in the root (1, 0, 0, 1+ω, 0, 0), i.e. s2. The two strands come from points 4 and 11 of g (pairs 2 and 6). The arc joining them is therefore a Hurwitz move that splits the pair structure.
- g.γ = g exactly, so **h = 1**. This holds with 6×6 matrices and with the free-group automorphism, whose word lengths are at most 13.
- Monodromy matrix M (basis b1..b8, columns = images; Fox calculus = fast transport):

```
    1, -1, 0, 2+w, 1-w, 1-w, -1, 1-w
    0, -2-w, 0, 5+4w, 4-w, 4-w, -3-w, 4-w
    0, 1-w, 1, -3, 3w, 3w, 1-w, 3w
    0, -1, 0, 3+w, 1-w, 1-w, -1, 1-w
    0, 0, 0, 0, 1, 0, 0, 0
    0, -1, 0, 2+w, 1-w, 2-w, -1, 1-w
    0, 0, 0, 0, 0, 0, 1, 0
    0, 1/3-1/3w, 0, -1, w, w, 1/3-1/3w, 1+w
```

- M is the transvection M = 1 + c·δ·S(δ, ·) with c = 1 and δ = (−1, −3−ω, 1−ω, −1, 0, −1, 0, 1/3−1/3ω). Also S(δ,δ) = 0 and (M−1)² = 0.
- **M\*SM = S**: γ preserves S, hence h = √−3·S.
- **Vector of I that leaves I:**
  - Take b2 ∈ I. Then γ(b2) has Severn coordinates (−1, −2−ω, 1−ω, −1, 0, −1, 0, 1/3−1/3ω), with a nonzero component on b6 and b8.
  - Its cocycle representative has λ_3 = 1, λ_4 = 2, λ_7 = 1/3−1/3ω, λ_9 = 1/3+2/3ω, λ_11 = 1/3−1/3ω, and all other λ_i = 0 (u_i = λ_i v_⌈i/2⌉).
  - **Rank certificate:** rank_K[b1..b4, the 6 coboundaries] = 10, and appending γ(b2) gives rank 11. So γ(b2) ∉ I + B^1.
- dim_K (γ(I) + I)/I = 1. This is the rank of the lower-left 4×4 block of M, as expected for a transvection.

## Counts

| stratum | braids β | gammas γ | moving I | moving b1 | not fixing U pointwise | δ ∉ W |
|---|---|---|---|---|---|---|
| short (0..9) | 5000 | 95,000 | 0 | 0 | 0 | 0 |
| medium (10..60) | 5000 | 95,000 | 94 | 0 | 0 | 0 |
| long (61..120) | 1500 | 28,500 | 124 | 1 | 9 | 9 |
| vlong (300..600) | 1000 | 19,000 | 131 | 58 | 82 | 82 |
| total | 12,500 | 237,500 | **349** | 59 | 91 | 91 |

- The search met 331 distinct nonzero vanishing classes δ (up to scalars): 62 inside I and 269 outside. Together they span V_par (dimension 8).
- The movers in the short and medium strata are rare: 0 in 95,000 and 94 in 95,000.
- Most movers come from *cross-pair* equal entries: a strand of one original pair becomes equal to a strand of another pair after braiding.
- Short words almost never produce these. That explains the review's sample: short braids, and exhaustive length ≤ 3 in ±1..±6. The witness uses σ_4..σ_10 and has |β| = 6, so it lies outside that window.

## Deeper bias, and the irreducibility certificate (COMPUTED)

**The auxiliary curve C0.** Let C0 be the curve around points 3..12. Since ρ(C0) = s2 s2 ⋯ s6 s6 = 1, its Dehn twist T_C0 = (σ_3⋯σ_11)^10 fixes g. Then N_C0 = T_C0 − 1 has N² = 0 and rank 3. Its image U is a 3-dimensional totally isotropic subspace of I, equal to the span of the pair classes of pairs 1, 7, 8, 9, 10. In particular b1 ∈ U. Put W := U^⊥, of dimension 5, with I ⊂ W.

**What the strata show.**
- Every γ built on a braid of length ≤ 60 (190,000 elements) fixes b1 and U pointwise and preserves W. This holds even for the 94 elements that move I.
- So the sampled group is still contained in the stabiliser of the isotropic flag U ⊂ W, and it fixes the vector b1 that lies inside I. [INFERENCE] Had this been all of Stab(g), the half-twist T_{b1} = σ_1 would have been a nontrivial unipotent element. It would have been central in the normal subgroup generated by twist-type elements, and the same Deligne-type contradiction as in O1 would have reappeared one level deeper.
- Braids of length 61..120 break this rarely (9 times). Braids of length 300..600 break it routinely (82 times).
- [INFERENCE] This is a sampling effect: the random walk on the huge braid orbit mixes slowly, so short words keep each strand's reflection close to its starting value.

**Certificate.** The script picks 8 stabiliser elements γ_a = β_a σ_{j_a} β_a^{-1}:
- |β_a| = 6, 1, 1, 1, 9, 112, 101, 536, the first being the witness;
- each is recomputed from its word and verified to satisfy g.γ_a = g, T_a\*S T_a = S, and T_a = 1 + c_a δ_a S(δ_a, ·) with c_a ≠ 0;
- the δ_a span V_par, and the graph {a ~ b : S(δ_a, δ_b) ≠ 0} is connected.

The elementary lemma then gives absolute irreducibility:
- Suppose W' ⊂ V_par ⊗ C is invariant under all T_a. Then for each a, either δ_a ∈ W' or S(δ_a, W') = 0.
- Connectivity propagates this: either every δ_a lies in W', or W' is S-orthogonal to all of them.
- In the first case W' = V_par. In the second, W' ⊥ V_par, so W' = 0 because S is nondegenerate.

Two independent checks:
- The K-algebra generated by T_1..T_8 has dimension 64 = dim M_8(K).
- tr(T_1T_2) = 7 ≠ 8, so the subgroup is not unipotent.

**Up to h.** For the four elements γ = β T_[2,20] β^{-1}, g.γ = h g h^{-1} with h a non-central reflection, and u ↦ h^{-1}(u∘φ_γ) is the identity on V_par.
- [INFERENCE] Inner automorphisms of π_1 realise every h ∈ G (ρ is onto), and they are trivial mapping classes of the 20-pointed sphere. So the up-to-h stabiliser adds at most central scalars (μ_6) to the monodromy group, and these preserve every subspace.
- The script checks this only on the four elements above.

## Labels

| Claim | Label |
|---|---|
| fast transport = Fox-calculus pullback of `ah1` (40 words) | COMPUTED |
| γ = [10,−9,8,−7,−6,−5,4,5,6,7,−8,9,−10] fixes g exactly (h = 1) | COMPUTED (three independent ways) |
| γ(b2) ∉ I + B^1 (rank 10 → 11); dim (γ(I)+I)/I = 1 | COMPUTED |
| γ preserves S; γ is the transvection 1 + δ S(δ,·) | COMPUTED |
| 349 of 237,500 tested γ move I; stratum counts as tabulated | COMPUTED |
| all e ≥ 2 local operators are the identity on cocycles (all sampled) | COMPUTED |
| short/medium sample preserves U ⊂ W and fixes b1; vlong does not | COMPUTED |
| 8 explicit elements of Stab(g) act absolutely irreducibly on V_par (lemma + algebra dim 64) | COMPUTED |
| twisted operators h^{-1}(u∘φ) for β T_[2,20] β^{-1} are the identity | COMPUTED (4 cases) |
| up-to-h stabiliser adds only central scalars | [INFERENCE] (argument above; not a finite check) |
| braid pullback (with coefficient twist) = monodromy of the family (DW Thm 1.3 / Lemma 8.1) | UNVERIFIED here (not fetched by me; CITED in the blind review) |
| Deligne semisimplicity, André, absolute simplicity of SU(h): the background of O1 | UNVERIFIED here (not fetched) |

## What this does and does not establish

O1 asked whether the braid-pullback monodromy of Stab(g) could all lie in the parabolic subgroup fixing I. It cannot.
- An explicit 13-letter braid fixing g moves I.
- A group generated by 8 explicit stabiliser elements already acts absolutely irreducibly on V_par.

This removes the contradiction that made the review suspect that the braid-pullback operators are not the family's monodromy (its alternative (b)). The data are now consistent with alternative (a), a biased sample. The bias was real and recurred at deeper levels: short braids also fix the isotropic flag U ⊂ W and the vector b1.

The result does **not** prove dominance (Prop. 8.5 rests on the nilpotent orbit theorem and on Lemmas 8.1–8.4, which are not finite checks). It does not prove that the braid-pullback operators equal the family's monodromy (Lemma 8.1 / Dettweiler–Wewers, not re-verified here). It does not compute the Zariski closure of the monodromy group: irreducibility is necessary for Zariski density in SU(h), not sufficient. It says nothing about Theorem 5.1 / Corollary 4.7, nor about the Hodge conjecture beyond this family.

A longer search would add more distinct vanishing classes, and possibly elements of Stab(g) that are not of twist type. It is not needed for O1, because the certificate above is already exact.

## Verbatim output (`research/experiments/ai0-g34-o1.out`)

```
== 0. setup ==
dim V_par = 14 - 6 = 8; Severn basis b1..b8; Gram matrix S (Lemma 7.2) equals the printed S (p. 28): True
I = K<b1..b4> (S vanishes on I x I): True

== 1. conventions: fast transport = Fox-calculus pullback of ah1 ==
40 random words (seed 101, length 1..8): root-tracked tuple = rho o phi and transported b1..b8 = Fox pullback u o phi: True
(right action: for a concatenated word A B the operator matrices compose as M_{AB} = M_B M_A)

auxiliary: C0 = curve around points 3..12, rho(C0) = s2 s2 ... s6 s6 = 1, Dehn twist T_C0 = (sigma_3...sigma_11)^10 fixes g;
  N_C0 = T_C0 - 1 has N^2 = 0 and rank 3; U := im N_C0 < I is totally isotropic and equals the span of the pair
  classes of pairs 1, 7, 8, 9, 10 (b1 = pair class of pair 1 lies in U); W := U^perp (dim 5) contains I: True

== 2. systematic search over gamma = beta sigma_j^e beta^-1 ==
stratum short  seed 201: 5000 braids beta of length 0..9; gammas tested 95000
    e=1 cross-pair   moves I: False count 151
    e=1 same-pair    moves I: False count 34992
    e=2              moves I: False count 19383
    e=3              moves I: False count 40474
    gammas moving I: 0 ; moving b1: 0 ; not fixing U pointwise: 0 ; with vanishing class outside W: 0
stratum medium seed 202: 5000 braids beta of length 10..60; gammas tested 95000
    e=1 cross-pair   moves I: False count 2968
    e=1 cross-pair   moves I: True  count 91
    e=1 same-pair    moves I: False count 9888
    e=1 same-pair    moves I: True  count 3
    e=2              moves I: False count 25863
    e=3              moves I: False count 56187
    gammas moving I: 94 ; moving b1: 0 ; not fixing U pointwise: 0 ; with vanishing class outside W: 0
stratum long   seed 203: 1500 braids beta of length 61..120; gammas tested 28500
    e=1 cross-pair   moves I: False count 1134
    e=1 cross-pair   moves I: True  count 118
    e=1 same-pair    moves I: False count 685
    e=1 same-pair    moves I: True  count 6
    e=2              moves I: False count 8839
    e=3              moves I: False count 17718
    gammas moving I: 124 ; moving b1: 1 ; not fixing U pointwise: 9 ; with vanishing class outside W: 9
stratum vlong  seed 204: 1000 braids beta of length 300..600; gammas tested 19000
    e=1 cross-pair   moves I: False count 139
    e=1 cross-pair   moves I: True  count 124
    e=1 same-pair    moves I: False count 15
    e=1 same-pair    moves I: True  count 7
    e=2              moves I: False count 6487
    e=3              moves I: False count 12228
    gammas moving I: 131 ; moving b1: 58 ; not fixing U pointwise: 82 ; with vanishing class outside W: 82
TOTAL gammas tested: 237500 ; gammas whose monodromy does not preserve I: 349
distinct nonzero vanishing classes delta (up to K-scalars): 331 ; in I: 62 ; outside I: 269 ; K-span dimension 8

== 3. explicit witness ==
shortest moving beta found: stratum medium, length 22
after greedy letter deletion: beta of length 6
beta = [10, -9, 8, -7, -6, -5]
j = 4, e = 1 ; gamma = beta . sigma_4 . beta^-1 (word of length 13):
gamma = [10, -9, 8, -7, -6, -5, 4, 5, 6, 7, -8, 9, -10]
t = g.beta has t_4 = t_5 = reflection in the root ['1', '0', '0', '1+w', '0', '0']
strands at positions 4, 5 of t come from points 4, 11 of g (pairs 2 and 6)
g.gamma = g exactly (6x6 matrices, and rho o phi_gamma = rho via the free-group automorphism): True ; h = 1
free-group word lengths of phi_gamma(l_1..l_20): [1, 1, 1, 7, 13, 13, 13, 1, 13, 1, 5, 1, 1, 1, 1, 1, 1, 1, 1, 1]
monodromy matrix of gamma on V_par (basis b1..b8, columns = images), Fox calculus = fast transport: True
    1, -1, 0, 2+w, 1-w, 1-w, -1, 1-w
    0, -2-w, 0, 5+4w, 4-w, 4-w, -3-w, 4-w
    0, 1-w, 1, -3, 3w, 3w, 1-w, 3w
    0, -1, 0, 3+w, 1-w, 1-w, -1, 1-w
    0, 0, 0, 0, 1, 0, 0, 0
    0, -1, 0, 2+w, 1-w, 2-w, -1, 1-w
    0, 0, 0, 0, 0, 0, 1, 0
    0, 1/3-1/3w, 0, -1, w, w, 1/3-1/3w, 1+w
M* S M = S (gamma preserves the form S, hence h = sqrt(-3) S): True
M = 1 + c delta S(delta, .) : a transvection; delta = ['-1', '-3-w', '1-w', '-1', '0', '-1', '0', '1/3-1/3w'], c = 1, S(delta,delta) = 0: True
dim_K (gamma(I) + I)/I = rank of the lower-left 4x4 block of M = 1
witness vector: b_2 in I ; gamma(b_2) has Severn coordinates ['-1', '-2-w', '1-w', '-1', '0', '-1', '0', '1/3-1/3w']
  cocycle representative of gamma(b_2): lambda_1..lambda_20 (u_i = lambda_i v_ceil(i/2)) = ['0', '0', '1', '2', '0', '0', '1/3-1/3w', '0', '1/3+2/3w', '0', '1/3-1/3w', '0', '0', '0', '0', '0', '0', '0', '0', '0']
  rank_K [b1..b4, 6 coboundaries] = 10 ; with gamma(b_2) appended = 11  =>  gamma(b_2) not in I + B^1
O1 witness: gamma fixes g exactly and its monodromy does NOT preserve I: True
further independent moving gammas (first 5 by length):  [(22, 5), (22, 8), (27, 6), (29, 6), (29, 10)] (beta length, j)

== 4. diagnostics: short braids are biased at deeper levels too; certificate of absolute irreducibility ==
  short  (length   0..  9): moving I    0 ; moving b1    0 ; not fixing U pointwise    0 ; delta outside W    0
  medium (length  10.. 60): moving I   94 ; moving b1    0 ; not fixing U pointwise    0 ; delta outside W    0
  long   (length  61..120): moving I  124 ; moving b1    1 ; not fixing U pointwise    9 ; delta outside W    9
  vlong  (length 300..600): moving I  131 ; moving b1   58 ; not fixing U pointwise   82 ; delta outside W   82
  => every gamma built on a braid of length <= 60 fixes b1 and U pointwise and preserves W (I < W), although some
     move I: the same sampling bias recurs one and two levels deeper. Longer, better-mixed braids remove it.
  8 stabiliser elements gamma_a = beta_a sigma_{j_a} beta_a^-1, each recomputed from its word:
    a=1: |beta| =   6, j =  4 ; T_a = 1 + c delta_a S(delta_a, .), c = 1   ; delta_a = ['1', '3+w', '-1+w', '1', '0', '1', '0', '-1/3+1/3w']
    a=2: |beta| =   1, j =  3 ; T_a = 1 + c delta_a S(delta_a, .), c = 1   ; delta_a = ['0', '1', '0', '0', '0', '0', '0', '0']
    a=3: |beta| =   1, j =  7 ; T_a = 1 + c delta_a S(delta_a, .), c = 1/3 ; delta_a = ['0', '0', '0', '1', '0', '0', '0', '0']
    a=4: |beta| =   1, j =  9 ; T_a = 1 + c delta_a S(delta_a, .), c = 1/3 ; delta_a = ['1', '3', '-1+w', '1', '0', '0', '0', '0']
    a=5: |beta| =   9, j =  3 ; T_a = 1 + c delta_a S(delta_a, .), c = 1/3 ; delta_a = ['1', '2+w', '0', '0', '0', '0', '0', '0']
    a=6: |beta| = 112, j = 14 ; T_a = 1 + c delta_a S(delta_a, .), c = 7/3 ; delta_a = ['1', '2/7+10/7w', '-2/7-10/7w', '4/7+6/7w', '0', '0', '4/7-1/7w', '3/7+1/7w']
    a=7: |beta| = 101, j =  8 ; T_a = 1 + c delta_a S(delta_a, .), c = 7/3 ; delta_a = ['1', '34/7+23/7w', '-10/7+13/7w', '12/7+4/7w', '2/7+3/7w', '-1/7-5/7w', '-5/7-4/7w', '0']
    a=8: |beta| = 536, j =  4 ; T_a = 1 + c delta_a S(delta_a, .), c = 25/3 ; delta_a = ['1', '22/5+11/5w', '-6-3/5w', '11/5+11/5w', '2/5-1/5w', '0', '4/5+2/5w', '2/5w']
  the delta_a span V_par (rank 8) and the graph {a ~ b : S(delta_a, delta_b) != 0} is connected: True
  lemma: if W' (in V_par (x) C) is invariant under all T_a then for each a either delta_a in W' or S(delta_a, W') = 0;
  connectivity gives all-or-none, so W' = V_par or W' is S-orthogonal to V_par, i.e. W' = 0 (S nondegenerate).
  independent check (Burnside): the K-algebra generated by T_1..T_8 has dimension 64 = dim M_8(K)
  => these elements of Stab(g) act absolutely irreducibly on V_par by braid pullback: no nonzero proper subspace
     of V_par (x) C (I, U, W and K b1 included) is invariant under the braid-pullback action of Stab(g)
  trace(T_1 T_2) = 7 != 8: the subgroup is not unipotent

== 5. braids fixing g up to simultaneous conjugation by h (coefficient twist, DW Thm 1.3 / Lemma 8.1) ==
  beta length  0: gamma = beta . T_[2,20] . beta^-1 has g.gamma = h g h^-1, h = reflection in ['1', '-1-w', '1', 'w', '-1-w', 'w'] (not central); u -> h^-1 (u o phi_gamma) is the identity on V_par: True
  beta length 22: gamma = beta . T_[2,20] . beta^-1 has g.gamma = h g h^-1, h = reflection in ['1', '0', '0', '1+w', '0', '0'] (not central); u -> h^-1 (u o phi_gamma) is the identity on V_par: True
  beta length 23: gamma = beta . T_[2,20] . beta^-1 has g.gamma = h g h^-1, h = reflection in ['1', '1', 'w', '1', '1', '-1-w'] (not central); u -> h^-1 (u o phi_gamma) is the identity on V_par: True
  beta length 17: gamma = beta . T_[2,20] . beta^-1 has g.gamma = h g h^-1, h = reflection in ['1', '-1-w', '1', 'w', '-1-w', 'w'] (not central); u -> h^-1 (u o phi_gamma) is the identity on V_par: True
(T_[2,20] is the twist about the complement of point 1: trivial as a mapping class of the 20-pointed sphere.)

O1 RESOLVED - I MOVES: an explicit braid fixing g has monodromy not preserving I
ALL ASSERTIONS PASSED
```

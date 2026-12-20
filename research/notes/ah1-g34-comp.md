# AH.1: exact check of the finite data in Severn's G34 preprint

Date: 2026-12-20. Worker: AH1G34Comp (computation; not blind). Source: B. Severn, "Weil classes on abelian sixfolds and eightfolds of Weil type for Q(√−3)", hexagon:2610.00387v2 (version 1.5, dated 21 October 2026). It is an **unrefereed preprint**. The orchestrator fetched the PDF on 2026-12-20 to `/tmp/ah/g34-v2.pdf` (sha256 `ee285c82b0a0b864bd63696dc6d701e1fab2c44272afb8747f0beef5d8fcccb4`); the PDFKit text layer is `/tmp/ah/g34.txt`. I did not fetch the supplementary files (`g34_data.json`, `check_g34.py`, the rebuild logs), so nothing below relies on them.

**Status.**
- COMPUTED (exact; every check is an `assert`): (a) the tuple; (b) m_σ = 8 and Hodge numbers (4,4); (c) V_par, the Gram matrix S, the signature (4,4), the discriminant class (split), and a totally isotropic 4-dimensional subspace; (d) the seventeen N_j, (H1)–(H4), the table on p. 28, every printed X_j, and the pants check of Remark 8.6. All of the printed finite data agree **exactly** with my recomputation. I found **no discrepancy** in the numbers.
- Assumed, not verified: the paper's formulas themselves. These are Lemma 7.2 (cup product = Severn's sum), the identification of the family monodromy with the braid pullback (Lemma 8.1, which cites Dettweiler–Wewers), and Lemma 8.2 (unipotence after base change, one common sign ε). I implemented these as stated and tested them only for internal consistency (see "What this does NOT establish"). The identification "this group is G34" rests on the Shephard–Todd classification, which I did not fetch (UNVERIFIED). None of the computations needs that identification.
- I did not judge whether the nilpotent-orbit argument (Lemmas 8.3–8.4, Prop. 8.5, Thm 6.2) is logically valid. That is the blind reviewer's job.

All the numbers here are statements about the explicit matrices s_1,…,s_10 ∈ GL_6(K) printed in Appendix A. This note does not claim, and does not bear on, the Hodge conjecture in general.

## Files and command

- `research/experiments/ah1-g34-check.py` (sha256 `b20269641b9c2e141b5f76c641f73f11aec614b5dc738ada172dd49b7ce356eb`)
- `research/experiments/ah1-g34-check.out` (sha256 `57d15a6599d8b95ec5f96f63d1f9b307db13312cc855d6c5beb09717ebc19970`)

Command, run from the repo root (about 1 minute; Python 3.9.6, Fractions only; it calls GAP 4.14.0 at `~/opt/gap-4.14.0/gap` once):

```
python3 research/experiments/ah1-g34-check.py > research/experiments/ah1-g34-check.out
```

I ran it twice. Both runs exited 0 and the two outputs are byte-identical (`cmp`). The output contains no timings and no absolute paths.

## Source lines (quoted from the text layer; the matrices come from rendered pages)

Text-layer caveat: on pp. 28–29 the PDFKit text layer garbles the 2-D layout. The basis table for b5..b8 loses its columns. In X3, X4, X5, X7 it **swaps rows 3 and 4**. In X6 and X8 it moves the single nonzero entry. I therefore rendered pp. 27–29 with Apple PDFKit (swift, scale 3 and 6) and read every matrix, and the basis table, from the images. Every transcription is self-checking: the b_k satisfy the cocycle relation, every D·X_j is Hermitian, and my independent recomputation reproduces each printed entry.

- §9: "Let g = (s1,s1,s2,s2,...,s10,s10) be the tuple of twenty reflections listed in Appendix A, with si the reflection in the root vi. Its product is 1 because every si is an involution, and the si generate G34 (Appendix A). … let S be its component of the Hurwitz space, of dimension 17."
- §9: "Let σ be its reflection representation on K6, of dimension d = 6 and character field K; it preserves the standard Hermitian form ⟨x,y⟩ = Σ x̄k yk."
- Lemma 9.1: "A reflection has cσ = 1, and its eigenvalues are −1 once and 1 five times, so age σ(g±1 j) = 1/2. Proposition 3.1 gives mσ = −12 + 20 = 8 and 20·1/2 − 6 = 4 for each Hodge number."
- App. A: "The reflections si(x) = x − 2 ⟨vi,x⟩/⟨vi,vi⟩ vi in the roots v1 = (1,−1−ω,1,ω,−1−ω,ω), v2 = (1,0,0,1+ω,0,0), v3 = (0,1,1+ω,0,0,0), v4 = (1,ω,−1−ω,ω,−1−ω,1), v5 = (1,−1−ω,−1−ω,−1−ω,−1−ω,ω), v6 = (1,−1−ω,ω,ω,ω,ω), v7 = (0,0,1,0,0,−1), v8 = (1,ω,ω,−1−ω,1,−1−ω), v9 = (1,−ω,0,0,0,0), v10 = (0,1,0,0,0,−1), with ⟨,⟩ the standard Hermitian form, generate a group of order 39 191 040 with centre of order 6."
- Lemma 7.2: "Put Qi = T1···Ti−1. A parabolic cocycle is given by vectors a1,...,ar with Σi Qi(1−Ti)ai = 0; its value on ℓi is ci = (1−Ti)ai. Put Fi = Σj<i Qjcj. … S(a,b) = Σi hW(Qi⁻¹F^a_i + ai, c^b_i)."
- §8.1(i)–(iii): "If γj encloses the consecutive points a,...,b and c = ga···gb, it acts on tuples by gi → c gi c⁻¹ for a ≤ i ≤ b, and equals (σa···σb−1)^(b−a+1) in the Artin generators." "u′i = u(γc) + σ(c)ui − σ(c gi c⁻¹)u(γc) (a ≤ i ≤ b), u′i = ui otherwise" "The operator Tj is the kj-th iterate of this map" "Let mj be the order of the semisimple part of Tj; then Tj^mj is unipotent, and we put Nj = log Tj^mj."
- (H1)–(H4), p. 19–20: "(H1) NjNk = 0 for all j,k; (H2) I = Σj im Nj is a K-subspace of dimension n, totally isotropic for h, with Nj(I) = 0 for all j; (H3) the Hermitian forms βj(x,y) = S(x,Njy), which descend to Vpar/I, are semidefinite of one common sign, and Σj βj is definite on Vpar/I; (H4) the Nj span a Q-vector space of dimension n²."
- Proof of Thm A: "every βj is negative semidefinite and Σj βj is negative definite on Vpar/I; and the Nj span a Q-space of dimension 16 = n²."
- App. A, basis (p. 28, read from the rendered page). b_k for k ≤ 4 has λ_{2k−1} = λ_{2k} = 1. For b5..b8, with u_i = λ_i v_{⌈i/2⌉} and columns i = 1,3,5,7,10,12,14,16,18,20:
  b5: λ1=1, λ10=1+ω, λ12=1, λ16=−1−ω, λ20=−1+ω;
  b6: λ3=1, λ10=1+ω, λ12=2/3−2/3ω, λ14=−1, λ16=−2/3−1/3ω, λ20=1+2ω;
  b7: λ5=1, λ10=−1/3−2/3ω, λ12=−2/3−1/3ω, λ14=1+ω, λ18=1+ω, λ20=−ω;
  b8: λ7=1, λ10=1+ω, λ12=1, λ14=−2−ω, λ16=−1−ω, λ20=3ω.
- The printed S (p. 28) and X1..X17 (p. 29) are transcribed in the script (`SPRINT`, `XPRINT`) from the rendered pages. The curves and table on p. 28 are in `CURVES` and `TABLE`.

## Method

- **Arithmetic.** K = Q(ω) is represented as pairs a + bω of Python Fractions. Signatures of Hermitian matrices come from exact congruence diagonalisation (an LDL* with the e_i + t e_j trick at zero pivots), so every pivot is rational. Q-ranks come from exact Gaussian elimination. No floating point is used anywhere.
- **(a)** For each s_i I check s² = 1, rank(s − 1) = 1, unitarity, and det = −1, and I check the product of the tuple. Absolute irreducibility follows because the commutant of ⟨s_i⟩ in M_6(K) has K-dimension 1 (linear algebra). For finite groups in characteristic 0, dim End_G = 1 ⇔ absolutely irreducible. GAP computes Size, Size(Centre), conjugacy of the s_i, and the class of s_1.
- **(c)** Parabolic cocycles are the λ ∈ K^20 with Σ Q_i λ_i v_i = 0. Coboundaries are u_i = (g_i − 1)x. V_par is the quotient. The cup product uses Severn's Lemma 7.2 sum with h_W(x,y) = x̄ᵀy and a_i = c_i/2, which is valid because T_i c_i = −c_i for reflections. I did not take this formula on trust; four checks follow:
  - (i) it is skew-Hermitian;
  - (ii) it is unchanged when a_i is shifted by vectors of ker(1 − T_i);
  - (iii) it vanishes on coboundaries in both slots;
  - (iv) **braid invariance.** For each of the 19 Artin generators σ_i, the pulled-back cocycles u∘σ_i are cocycles for the moved tuple σ_i(g), and S_{σ_i(g)}(u∘σ_i, u′∘σ_i) = S_g(u,u′) on all 64 basis pairs.
  
  A topological cup product must satisfy (iv). The check is not tautological, because the formula is evaluated on a different tuple each time.
- **Discriminant.** det h for h = √−3·S is rational. I certify that it is a norm with an explicit element of K.
- **(d)** I implemented the twist action independently of Severn's closed formula 8.1(ii):
  - Free-group automorphisms are words in l_1..l_20. The Artin convention is σ_i: l_i → l_i l_{i+1} l_i⁻¹, l_{i+1} → l_i.
  - The full twist is computed as the composite (σ_a…σ_{b−1})^{b−a+1}. I asserted, as an identity of reduced words, that it equals l_i ↦ γ l_i γ⁻¹ with γ = l_a…l_b. This verifies claim (i) for these 17 intervals.
  - Cocycles are pulled back by Fox calculus (evaluating u on the image words). The return power k_j is the least k with ρ∘φ^k = ρ on generators.
  - The Fox-calculus result was asserted equal to Severn's formula (ii) iterated k_j times.
  - T_j is written in the basis b1..b8 modulo coboundaries. m_j is the least m with T_j^m unipotent. N_j = log T_j^{m_j} is computed as the finite log series.
  - (H1)–(H4) were then checked on the computed N_j, and separately on the printed S and X_j (the "printed level").
- **Remark 8.6.** The 17 intervals form a laminar family, so the pants are the nodes of the inclusion tree plus the root. I asserted that each node has exactly 3 boundary components. Each pants is given its boundary monodromies (products over child intervals), and I computed dim H¹_par of σ there.

## Claims → label → evidence

| # | Claim (Severn) | Label | Evidence (output line) |
|---|---|---|---|
| 1 | s_i reflections of order 2, ⟨v_i,v_i⟩ ∈ {2,6} | COMPUTED | "s1..s10: s^2 = 1, …"; "<v_i,v_i> = …" |
| 2 | product of the tuple is 1 | COMPUTED | "product g_1 ... g_20 = 1: True" |
| 3 | ⟨s_1..s_10⟩ has order 39 191 040, centre of order 6 | COMPUTED (GAP) | "GAP Size 39191040", "GAP Centre 6" |
| 4 | the s_i lie in one conjugacy class (one Nielsen class of 20 reflections) | COMPUTED (GAP) | "all s_i conjugate to s_1 true"; class size 126 |
| 5 | σ absolutely irreducible | COMPUTED | commutant dimension 1 |
| 6 | the group is G34 (Shephard–Todd) | UNVERIFIED | rests on the classification [28], which I did not fetch; not needed for any computation |
| 7 | r − 3 = 17 ≥ 16 = n² | COMPUTED | "family dimension …" |
| 8 | m_σ = 8, Hodge numbers (4,4) (Prop. 3.1, Lemma 9.1) | COMPUTED (formula of Prop. 3.1 as stated); dim V_par = 8 independently COMPUTED from cocycles | (b) lines; "dim V_par = 8" |
| 9 | b1..b8 are parabolic cocycles and a basis of V_par | COMPUTED | "Severn basis b1..b8: …: True" |
| 10 | printed Gram matrix S | COMPUTED (exact equality with my evaluation of Lemma 7.2) | "equal to the printed S (p. 28): True" |
| 11 | Lemma 7.2: independence of a_i, vanishing on coboundaries, skew-Hermitian | COMPUTED (on this tuple and basis) | (c) lines |
| 12 | Lemma 7.2 computes the topological cup product | UNVERIFIED (consistency only: braid invariance under σ_1..σ_19 COMPUTED) | "for each Artin generator …: True" |
| 13 | h has signature (4,4) | COMPUTED | "signature (4, 4, 0)" |
| 14 | discriminant split | COMPUTED | det S = 81, det h = 3^8 = 6561 = Nm(−81ω); I = K⟨b1..b4⟩ totally isotropic |
| 15 | (σ_a…σ_{b−1})^{b−a+1} acts as conjugation by γ_c | COMPUTED (free-group identity, 17 curves, my Artin convention) | "(sigma_a...)… : True" |
| 16 | formula 8.1(ii) = pullback u∘τ_j | COMPUTED (agrees with Fox calculus, all 17 curves, k_j iterates) | "Fox-calculus pullback = Severn formula 8.1(ii) …: True" |
| 17 | 14 curves have trivial boundary product; k_j, m_j, rk N_j as in the table | COMPUTED | per-curve lines; "table of p. 28 … reproduced for all 17 rows: True" |
| 18 | printed X_1..X_17 | COMPUTED (exact equality, sign +1, in Severn's basis) | "computed X_j equal to the printed X_j … common sign 1 : True" |
| 19 | (H1) N_jN_k = 0 | COMPUTED | "(H1) … True" |
| 20 | (H2) Σ im N_j = I, dim 4, isotropic, N_j(I) = 0 | COMPUTED | "(H2) … True" |
| 21 | (H3) β_j ≤ 0 with the table signatures, Σβ_j negative definite (signature (0,4,0)) | COMPUTED | signature dict; "(H3) … True" |
| 22 | (H4) Q-dim span N_j = 16 | COMPUTED | "(H4) Q-dimension … = 16" |
| 23 | N_j ∈ u(h) (skew-adjoint for S); T_j preserves S | COMPUTED | "N_j skew-adjoint …"; "every T_j preserves S: True" |
| 24 | curves nested/disjoint, a maximal pants decomposition; each pants has H¹_par = 0 (Rem. 8.6) | COMPUTED | "Remark 8.6: … True" |
| 25 | monodromy of the family = braid pullback (Lemma 8.1, via [7, 8]); log of the family monodromy = εc_jN_j with one ε (Lemma 8.2) | UNVERIFIED (not a finite check; for the reviewer) | — |
| 26 | supplementary files and the 84-supplier identity (Rem. 9.2) | UNVERIFIED (not fetched; outside this task) | — |

## Discrepancies with Severn's claims

There are none in the finite data. Every printed number I checked agrees exactly: S, all 17 X_j entry by entry with sign +1 in the stated basis, and the whole p. 28 table (k_j, m_j, rk N_j, signatures). The sum Σβ_j has signature (0,4,0), and D·X_1 has first row (−6, −1+ω, −1−2ω, 3ω), both as printed.

The PDF text layer does disagree with the typeset pages (rows swapped in X3, X4, X5, X7; entries moved in X6, X8). This is an extraction artefact, not an error by Severn, but anyone re-transcribing from `g34.txt` would get wrong matrices.

Two minor points on conventions:
- The printed signs (β_j **negative** semidefinite) come out with my choices: σ_i: l_i ↦ l_i l_{i+1} l_i⁻¹, pullback u ↦ u∘φ, ρ(l_i) = σ(g_i) acting on columns, and h_W(x,y) = x̄ᵀy. With the opposite twist direction every N_j changes sign together, so (H3) needs only "one common sign" and is insensitive to the choice.
- The paper's sentence "it acts on tuples by gi → c gi c⁻¹" holds with this convention.

## Which finite inputs the dominance conclusion (Prop. 8.5 → Thm A) uses, and their status

The argument of §8 uses the following finite inputs:
1. g lies in the Nielsen class (product 1, generation of the full group): COMPUTED.
2. m_σ = 2n = 8 and Hodge numbers (n,n) = (4,4): COMPUTED (Prop. 3.1 numerics).
3. V_par and its form S from Lemma 7.2: COMPUTED, given Lemma 7.2.
4. The 17 curves form a maximal pants decomposition: COMPUTED.
5. k_j, T_j, m_j, N_j from formula 8.1(ii): COMPUTED, two ways.
6. (H1)–(H4): COMPUTED.
7. Splitness: COMPUTED (an isotropic 4-dimensional subspace exists, and det h is a norm).

The step from these inputs to dominance and splitness of the family is not finite and is not checked here. It needs Lemma 7.2 = the cup product, Lemma 8.1 (Dettweiler–Wewers), Lemma 8.2, the nilpotent orbit theorem, and Lemmas 8.3–8.4. Theorem A also needs condition (L) (Thm 5.1 and §4, Schoen, Milne) and Thm 6.2. None of those was checked by me.

## What each check does NOT establish

- (a) Order and centre in GAP do not identify the group as G34 by themselves; that needs the classification argument of App. A, which I did not check. Conjugacy of the s_i does not show that the Hurwitz component S is the only one, or that it is irreducible.
- (b) The Prop. 3.1 numerics assume Prop. 3.1 and Lemma 3.3 (Chevalley–Weil); they do not verify that A_σ(C) is the multiplicity space with that Hodge structure.
- (c) Equality with the printed S shows that Severn evaluated his own Lemma 7.2 correctly. It does not prove that Lemma 7.2 equals the topological cup product. Braid invariance, skew-Hermitian symmetry, and choice-independence are necessary conditions only. Splitness of S implies splitness of the family's form only through Prop. 7.1, which I did not check.
- (d) Agreement of the N_j with the printed X_j, and (H1)–(H4), shows that the stated finite conditions hold for the operators defined in §8.1. It does not show that these operators are the logarithms of the family's local monodromies (Lemmas 8.1–8.2), and it does not show that (H1)–(H4) imply dominance (Lemmas 8.3–8.4, Prop. 8.5).
- Pants check: vanishing of H¹_par on each pants is a consistency check (Remark 8.6) and is not used in the proof.

## Verbatim output (`research/experiments/ah1-g34-check.out`)

```
== (a) the tuple ==
s1..s10: s^2 = 1, s != 1, rank(s-1) = 1, s v = -v, unitary, det -1: True
<v_i,v_i> = ['6', '2', '2', '6', '6', '6', '2', '6', '2', '2']
product g_1 ... g_20 = 1: True
K-dimension of the commutant of <s1..s10> in M_6(K): 1 (so sigma is absolutely irreducible)
GAP Size 39191040
GAP Centre 6
GAP all s_i conjugate to s_1 true
GAP class size of s_1 126
GAP reflections (elements with rank(g-1)=1) in that class all of order 2 true
family dimension r - 3 = 17 >= n^2 = 16: True

== (b) Prop. 3.1 / Chevalley-Weil ==
m_sigma = -12 + sum c_sigma(g_j) = 8 ; dim Hom(sigma, H^0(K_C)) = sum age - 6 = 4 ; same for sigma-bar (g_j^{-1} = g_j) -> Hodge numbers (4,4)

== (c) parabolic cohomology and the cup product ==
dim parabolic cocycles = 14 ; dim coboundaries = 6 ; dim V_par = 8
Severn basis b1..b8: each satisfies the cocycle relation; b1..b8 + coboundaries span all parabolic cocycles: True
computed Gram matrix S(b_x, b_y) (Lemma 7.2):
    0, 0, 0, 0, 3, 0, 0, 0
    0, 0, 0, 0, 0, 1, 0, 0
    0, 0, 0, 0, 0, 0, 1, 0
    0, 0, 0, 0, 0, 0, 0, 3
    -3, 0, 0, 0, -3-6w, -3-3w, 4+5w, -6-6w
    0, -1, 0, 0, -3w, -1-2w, 1+4w, -2-4w
    0, 0, -1, 0, 1+5w, 3+4w, -2-4w, 3+6w
    0, 0, 0, -3, -6w, -2-4w, 3+6w, -3-6w
skew-Hermitian: True ; equal to the printed S (p. 28): True
S unchanged when a_i is shifted by vectors of ker(1 - T_i): True
S vanishes on coboundaries (both slots): True

for each of the 17 curves [a,b], (sigma_a...sigma_{b-1})^(b-a+1) (Artin convention l_i -> l_i l_{i+1} l_i^-1, l_{i+1} -> l_i) maps l_i -> gamma l_i gamma^-1 (a<=i<=b), gamma = l_a...l_b, fixes the others: True
for each Artin generator sigma_1..sigma_19: S_{sigma(g)}(u o sigma, u' o sigma) = S_g(u, u') on b1..b8: True
h = sqrt(-3) S: Hermitian, signature (4, 4, 0) ; det S = 81 ; det h = (sqrt-3)^8 det S = 6561
det h > 0 and det h = Nm((0-81w)/1): discriminant class = 1 = (-1)^4 (split)
S(b_x, b_y) = 0 for x, y <= 4: I = K<b1..b4> is a 4-dim totally isotropic K-subspace (a rational Lagrangian)

== (d) twists, logarithms, (H1)-(H4) ==
k_j, m_j, rk_K N_j, boundary product c = 1 ?
  j= 1 [ 1, 8]  k=1 m=1 rk=4 c=1:True
  j= 2 [ 1,18]  k=1 m=1 rk=1 c=1:True
  j= 3 [ 2, 8]  k=2 m=1 rk=3 c=1:False
  j= 4 [ 3, 8]  k=1 m=1 rk=3 c=1:True
  j= 5 [ 4, 8]  k=2 m=1 rk=2 c=1:False
  j= 6 [ 5, 6]  k=1 m=1 rk=1 c=1:True
  j= 7 [ 5, 8]  k=1 m=1 rk=2 c=1:True
  j= 8 [ 7, 8]  k=1 m=1 rk=1 c=1:True
  j= 9 [ 9,10]  k=1 m=1 rk=1 c=1:True
  j=10 [ 9,12]  k=1 m=1 rk=2 c=1:True
  j=11 [ 9,16]  k=1 m=1 rk=4 c=1:True
  j=12 [ 9,17]  k=2 m=1 rk=4 c=1:False
  j=13 [ 9,18]  k=1 m=1 rk=4 c=1:True
  j=14 [11,12]  k=1 m=1 rk=1 c=1:True
  j=15 [13,14]  k=1 m=1 rk=1 c=1:True
  j=16 [13,16]  k=1 m=1 rk=2 c=1:True
  j=17 [15,16]  k=1 m=1 rk=1 c=1:True
number of curves with trivial boundary product: 14
Fox-calculus pullback = Severn formula 8.1(ii) iterated k_j times, on b1..b8, all 17 curves: True
every T_j preserves S: True
every N_j = [[0, X_j],[0, 0]] in the basis b1..b8: True
computed X_j equal to the printed X_j (p. 29) for all 17 j, with common sign 1 : True
(H1) N_i N_j = 0 for all 17 x 17 pairs: True
(H2) sum_j im N_j = K<b1..b4> = I (K-dim 4), totally isotropic (above), N_j(I) = 0: True
   D X_1 first row: ['-6', '-1+w', '-1-2w', '3w']
N_j skew-adjoint for S (N_j in u(h)); beta_j vanishes on I in both slots; beta_j|V/I = D X_j, D = lower-left block of S
signature (pos, neg, zero) of beta_j on V_par/I: {1: (0, 4, 0), 2: (0, 1, 3), 3: (0, 3, 1), 4: (0, 3, 1), 5: (0, 2, 2), 6: (0, 1, 3), 7: (0, 2, 2), 8: (0, 1, 3), 9: (0, 1, 3), 10: (0, 2, 2), 11: (0, 4, 0), 12: (0, 4, 0), 13: (0, 4, 0), 14: (0, 1, 3), 15: (0, 1, 3), 16: (0, 2, 2), 17: (0, 1, 3)}
signature of sum_j beta_j: (0, 4, 0)
(H3) every beta_j negative semidefinite, sum negative definite: True
table of p. 28 (k_j, m_j, rk N_j, signature of beta_j) reproduced for all 17 rows: True
(H4) Q-dimension of span{N_1..N_17} = 16
printed level (S and X_j as printed): D X_j Hermitian with the table signatures, sum (0,4,0), Q-rank 16: True

Remark 8.6: the 17 curves are pairwise nested or disjoint and cut the sphere into 18 pairs of pants; parabolic H^1 of sigma on each pants = 0: True

ALL ASSERTIONS PASSED
```

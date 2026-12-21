# AP-3 blind referee audit: all-powers claim (rStation 67 Prop. 6.1), nonsimple members

- Packet: `/tmp/ap-packets/p3-allpowers-chain.md`, 92446 bytes
- Packet sha256 (recomputed with `shasum -a 256`): `b7793face8453009810f3087ca19c85300e409236a0cc4385ee17dd4bb74814e`
- Scope: nonsimple Q(i)-Weil sixfolds only. As instructed, I take as given that W_K(A) is algebraic for every Q(i)-Weil sixfold. **Nothing in this report claims, or supports a claim of, a proof of the Hodge conjecture.**
- Isolation: I read only the packet. I opened no HoDeLab file except to write this report. I read no prior reviews and used no git. Nothing was accidentally exposed.
- External sources fetched (all on the packet's allowed list):
  - Moonen–Zarhin: fetched from https://arxiv.org/pdf/math/9901113v2 (PDF sha256 `66de41ca6bc194286db11ddb6cd915ea938f2769b9306faa81f22c8139178f9c`) and extracted the text with pypdf.
  - Markman's abstract page: https://arxiv.org/abs/2502.03415v2.
  - I did not fetch van Geemen–Verra or Abdulali, because neither turned out to be load-bearing (see §4).
- Computations: `/tmp/ap-rev-3/checks.py` (sha256 `b4fc215c1436f5325218e97a231b0e7fb14bec1f10e1cbdb518b31f8223567d5`). It uses exact `fractions` and integer arithmetic only, and ran in 0.03 s. Output is quoted in §5.

## 1. Reference disentanglement (rStation 56 §9 against its own bibliography)

rStation 56's bibliography: [2] Markman 2502.03415; [12] van Geemen–Verra; [13] **rStation 55 (Hamilton quaternionic sixfolds)**; [14] Moonen–Zarhin (MZ); [16] **Milne arXiv:2112.12815v2**; [17] **rStation 3 (cm_symmetry_scout)**.

| Citation in 56 §9 | Literal target | Intended target | Status |
|---|---|---|---|
| "[16, Corollary 1.11]" (§9.3, §9.4 twice) | Milne Cor. 1.11 | Milne Cor. 1.11 | **Correct.** P3-D text: "Corollary 1.11. Let A be a simple abelian threefold and B a CM elliptic curve. The Hodge conjecture holds for all varieties A^r×B^s, r,s∈ℕ." This matches every use (B_3×E_k, and B×E_k, C×E_k with B, C simple threefolds). |
| "[16, Proposition 1.6]", "[16, Theorem 1.8]", "[16, Lemma 1.9]" | Milne | Milne | Correct; statements are checked in §3. |
| "**[16, Proposition 5]**" (§9.3, two CM threefolds) | Milne "Proposition 5" — **does not exist**; Milne §1 numbers results 1.x | rStation 3 Prop. 5 = 56's **[17]** (= 67's [15]) | **Collision / mis-citation.** The described content ("joint torus is the fiber product … contraction of Weil-fourfold cycles along a shared CM elliptic curve") is exactly rStation 3 Prop. 5, Steps 1 and 3. |
| "**[13, Theorem 0.2, Proposition 3.8 and Section 5.11]**" (§9.2) | rStation 55 | MZ = 56's **[14]** | **Collision / mis-citation.** I verified in MZ that Theorem (0.2), Proposition (3.8) and (5.11) exist and say what §9.2 needs. |
| "[14, Theorem 0.1 / 0.2 / Lemma 3.4 / 3.7 / 2.7 / §2.2–2.5 / 3.9]" | MZ | MZ | Correct. |
| "[12]" unit orbit | vGV | vGV | Correct. |
| "[2, Section 1.6]" | Markman 2502.03415 | Markman | Correct. |

rStation 67's own numbering is internally consistent: [1] Markman, [6] rS56, [12] MZ, [13] vGV, [14] Milne, [15] rS3. The collisions are confined to rS56.

## 2. rStation 3 Proposition 5 and its use in 56 §9.3 / 67

**Statement used.** 56 §9.3 says: "for two nonisogenous simple CM threefolds sharing k, the joint torus is the fiber product of their full norm tori over U_k … That proposition proves algebraicity on all powers."

**Hypothesis match.** Prop. 5 assumes "C isogenous to a finite product of elliptic curves, abelian surfaces, and simple CM threefolds". It bounds the number of types per normal closure (C_6: one; C_2×S_3: ≤2; order 24/48: ≤3). It states: "In particular, the conclusion holds for any two simple CM threefold types with arbitrary sextic fields."

Two types always satisfy the bounds. In the C_6 case, two nonisogenous types cannot share the (Galois) closure: "A fixed cyclic sextic field has one primitive type orbit". For the use in 56, both fields contain k. A sextic CM field containing an imaginary quadratic field is of the split form FK, because V-full fields contain no imaginary quadratic subfield. A degree-6 field contains at most one quadratic subfield (a biquadratic subfield would need 4 | 6), so K = k is forced. **Hypotheses match: VALID.**

**Proof audit, restricted to two types.**
- Step 1 decomposes X_*(U_L)_Q = χ_K ⊕ (χ_K⊗V_0), with rank 1+2 = 3 = dim U_L. The planes are independent for distinct types: the scalar intertwiner and the "Jx=(1,1,1)×x" argument. The result is Hg(A×B) = U_{L_A}×_{U_K}U_{L_B}, of rank 5. It is connected because the character (1,1,1,−1,−1,−1) is primitive (gcd 1, checked). I found no error at packet level.
- Step 3, the contraction p_{AB*}(p_{AE}^*α ⌣ p_{BE}^*β):
  - Degrees: 4+4 = 8 on the sevenfold A×B×E, then pushforward along E gives degree 6.
  - The f / −f pairing on H^2(E) is nonzero.
  - The matching argument for zero-weight monomials under relation (N) is correct for r = 2.
  - It uses Milne Cor. 1.11 correctly, with m = n_1−n_2 = 1 for a simple threefold (P3-D, after Prop. 1.10: "If A is CM, then n_1,n_2>0 unless A is isogenous to a power of an elliptic curve").

**Verdict on rS3 Prop. 5 (two-type case): VALID at packet level, confidence 0.75.** It remains UNVERIFIED-UPSTREAM because rStation is unrefereed. The statement relied on is: "Hg(A×B)=U_{L_A}×_{U_K}U_{L_B} … with the two norm maps".

**Under the given hypothesis, rS3 is dispensable except for Step 1.** S(B×C) = U_{L_B}×U_{L_C}, and ρ is the (oriented) product of the two k-norms. So ker ρ is exactly the fiber product. Given the Step-1 group, (B×C, k) is almost-neat, and Milne Thm 1.8 together with the assumed algebraicity of W_k finishes the case. Step 1 is the only load-bearing part.

## 3. Milne results: exact statements versus uses (P3-D)

- **Definition of almost-neat** (P3-D §1.d): "(A,Q) is almost-neat if 1→Hg(A)→S(A)→^ρ U_Q→1 is exact."
- **Thm 1.8**: "If (A,Q) is almost-neat and the Weil classes on A are algebraic, then the Hodge conjecture holds for A and its powers."
  - Hodge classes here are *absolute* Hodge classes (§1). For abelian varieties these coincide with Hodge classes (Deligne), so this is harmless.
  - Mixed products of factors are direct factors of powers of A, so "A and its powers" covers all mixed powers.
- **Prop. 1.6**: determinant (−1)^{(n+1)/2}. For n = 5 this is −1 (checked), i.e. the split sixfold case.
- **Prop. 1.10**: A must be **neat simple** and A×B not neat.
- **Cor. 1.11**: quoted in §1.

## 4. Per-case audit (nonsimple Q(i)-Weil sixfolds)

Reduction (56 §9 preamble): "Central isotypic projectors commute with the specified k-action, so k embeds in each M_{e_j}(End^0(B_j)) … Multiplicities can be discarded." **VALID.** Hg(∏B_j^{e_j}) = Hg(∏B_j) (Milne §1.b displays this), and mixed products are factors of powers.

Completeness of the case split, by dimension of the largest simple factor:
- 5+1.
- 4+2 (surface simple; E²). 4+1+1 is impossible for E≁E′, since multiplicity one forces both to carry k, hence both are CM by k, hence isogenous.
- 3+3 (B≁C, or B³ isotypic squared); 3+2+1; 3+1+1+1 (E_k³ or E_k×E²).
- ≤2 only.

I found no missing decomposition type. **VALID.**

| Case | Steps and hypotheses checked | Verdict | Conf. |
|---|---|---|---|
| **9.1 fourfold input** | See below. | **VALID** (upstream: Markman) | 0.8 |
| **9.2a B_5×E** | See below. | **VALID** (upstream: Markman split sixfold; also covered directly by the given Q(i) hypothesis when k = Q(i)) | 0.85 |
| **9.2b B_4×C_2, C_2 simple** | See below. | **VALID** | 0.85 |
| **9.2c B_4×E² (exceptional (g))** | See below. | **VALID** after re-citation; GAP-repairable (citation [13]→[14]) | 0.85 |
| **9.3a B×C neither CM** | See below. | **GAP (repairable)**: depends on unseen (25) | 0.75 |
| **9.3b exactly one CM** | See below. | **VALID** (sketch-level) | 0.75 |
| **9.3c two CM sharing k** | See below. | **VALID after re-citation; GAP-repairable** (wrong reference, unrefereed upstream) | 0.75 |
| **9.3d B_3² isotypic** | MZ (2.7): "Hg(X)=Sp_D(V,φ) and B•(X^n)=D•(X^n) for every n≥1". | **VALID** | 0.95 |
| **9.4a B_3×S×E_k, S quaternionic** | See below. | **VALID** | 0.85 |
| **9.4b B_3×E_k³** | Reduces to B_3×E_k; Milne Cor. 1.11. | **VALID** | 0.95 |
| **9.4c B_3×E_k×E²** | See below. | **VALID** | 0.9 |
| **9.5 surfaces/elliptic only** | See below. | **VALID** | 0.85 |

**9.1 fourfold input.**
- Simple B_4 carrying an imaginary quadratic field. Outside MZ (b) and (c), MZ (0.1)(iv) gives "Hg(X)=Sp_D(V,φ) and B•(X^n)=D•(X^n) for all n". Case (d) (End = Q) is excluded because B_4 carries k.
- MZ (2.5)(ii) confirms that Weil classes are needed only for "Type III … Type IV(1,1) or Type IV(4,1)", i.e. field degree 2 or 8, as 56 claims.
- Degree 2: Hg = SU, the kernel of det. This is almost-neat.
- Degree 8, rank 3: Hg = U_{E/k′} = ker(ρ) on S = U_E. This is almost-neat. Weil type holds because k′ has signature (2,2). The bound 8 ≤ 2^r gives r ≥ 3 (checked).
- Type III: by MZ (0.1)(ii), Hg = Sp_D, so SO-type invariant theory applies. Markman's abstract gives "algebraicity of the Weil classes … for all abelian fourfolds of Weil type (for all discriminants and all imaginary quadratic number fields)", which covers every k⊂D. vGV is then redundant.
- Milne Thm 1.8 applies to each field.

**9.2a B_5×E.**
- B_5 is neat by MZ (2.7).
- Milne Prop. 1.10 applies with m = 1 (signature (2,3)). The graph argument is the same as MZ (5.11) Case 2.
- The polarization is split by Prop. 1.6 with n = 5, giving det = −1. Markman: "Weil classes are algebraic for all abelian sixfold of Weil type of discriminant −1".
- Milne Thm 1.8 finishes the case.

**9.2b B_4×C_2, C_2 simple.**
- C_2 carries k and is simple. MZ (2.2)/(2.4) leaves only an indefinite quaternionic surface: simple CM quartic fields contain no imaginary quadratic subfield, and End = k is impossible for surfaces.
- MZ Lemma (3.4) verbatim: "Assume hg(X_2) is a Q-simple Lie algebra of non-compact type and V_{X_2} is the only irreducible … length 1 representation … Then either Hg(X)=Hg(X_1)×Hg(X_2) or Hom(X_2,X_1)≠0." Here Hom = 0. The second hypothesis (uniqueness of the length-1 representation) is asserted in 56 rather than proved; it is standard for SL_1(D), D indefinite over Q.
- The product group plus Künneth gives mixed powers from 9.1 and the surface.

**9.2c B_4×E² (exceptional case (g)).**
- MZ (0.2)(iv) separates the factors outside (e)/(f)/(g). Case (g) is MZ's: "E … CM by k … X_2 simple fourfold … k acts with multiplicities (1,3)".
- MZ (5.11) Case 2 proves Hg(E×Y) = H = {(u_1,u_2)∈U_k×U_F(V_Y,ψ): u_1²·det_k(u_2)=1}. Here Hg(Y) = U_F(V_Y,ψ) is the full centralizer, so (27) is exact. Since S(E²×Y) = U_k×U_F(V_Y,ψ) and ρ = u²·det, ker ρ = H. **Almost-neat holds.**
- Independent cross-check that B_4 is neat here: if End^0(B_4) is a degree-8 CM field with k′ of odd signature, every other imaginary quadratic k″⊂E also has odd signature (exact enumeration, §5). So no (2,2) field exists and B_4 is not in MZ case (b).
- Split polarization: Milne Prop. 1.6 with A = B_4×E (n = 5) and B = E. Then Markman for arbitrary k′. k′ need not be Q(i), so the given Q(i) hypothesis does **not** cover this case; Markman is genuinely load-bearing.

**9.3a B×C, neither CM.**
- Shimura and MZ (2.4) proof: "An action with multiplicities (3,0) is excluded". So the signatures are (2,1) and (1,2), and Hg(B) = U(2,1).
- The claim that no graph exists between the two SU(2,1)s rests on "the trace-free spectra in (25)". Equation (25) is **not in the packet**, so I cannot verify it.
- Repair: the graph argument can be replaced by MZ Lemma (3.3)/(3.4)-type reasoning (a graph of hg's forces a nonzero Hom, as in the MZ (3.3) proof excerpt: "some multiple of ϕ corresponds to an isogeny").
- If the group is right, ker ρ on U(φ_B)×U(φ_C) gives almost-neat, and the given Q(i) hypothesis (or Markman split, using the d·q³ = −d⁴ rescaling checked in §5) plus Thm 1.8 finishes the case.

**9.3b exactly one CM.**
- The inverse-norm graph is the only common quotient, through the centre U_k, since the semisimple SU(2,1) has no torus quotient.
- ker ρ = graph, so almost-neat holds. Thm 1.8 applies.

**9.3c two CM sharing k.**
- Hypotheses match (§2).
- Under the given hypothesis, rS3 Step 1 plus Milne Thm 1.8 suffices.

**9.4a B_3×S×E_k, S quaternionic.**
- MZ Lemma (3.4) separates S, with the same caveat as 9.2b.
- B_3×E_k is handled by Milne Cor. 1.11, whose hypotheses ("simple abelian threefold", "CM elliptic curve") hold.

**9.4c B_3×E_k×E².**
- Parity: an elliptic factor not carrying k needs even multiplicity, since k⊂M_3(K′) would need 4 | 6.
- Case (f) of MZ (0.2)(ii) applies verbatim: "Hg(X)=Hg(X_0)×Hg(X_1×X_2). For every n≥1 the Hodge ring B•(X^n) is generated by the images of B•(X_0^n) and B•(X_1^n×X_2^n)." Combine with Cor. 1.11.

**9.5 surfaces and elliptic curves only.**
- Branch 1: the reduced product has dim ≤ 4, so MZ (0.1)(iv) applies. Cases (a)–(d) need a threefold or a simple fourfold, so they cannot occur.
- Branch 2: repeated MZ (3.4) (with Hom = 0 between nonisogenous factors), plus neatness of surfaces and of products of elliptic curves (Milne §1.b: "Abelian surfaces and products of elliptic curves are also neat"; MZ (3.9)).

## 5. Exact computations (`python3 checks.py`, 0.03 s real)

```
rescale: d*q^3 == -d^4, and -1*new is a rational square (norm from k): OK
Prop1.6 n=3 target det sign 1
Prop1.6 n=5 target det sign -1
deg-8: k' odd & k'' (2,2) combos: []
deg-4: combos k'=(1,3) with k''=(2,2): [(1, 0)]
balanced count 20 dots [-6, -2, 2, 6]
12<=2^3? False 12<=2^4? True 8<=2^2? False 8<=2^3? True
gcd(1,1,1,-1,-1,-1)= 1
```

- **Degree-4 combo.** A quartic biquadratic field can carry k′ = (1,3) together with k″ = (2,2). MZ (2.5)(ii) rules out (2,2)-Weil non-neatness for type IV with a quartic field, so this does not affect 9.1 or 9.2c. The combo is recorded only as a consistency check.
- **Dot products.** The dot-product set {−6,−2,2,6} confirms 67's simple-CM step ("never zero"). That step is outside the nonsimple scope.

## 6. UNVERIFIED-UPSTREAM (load-bearing)

1. **Markman arXiv:2502.03415v2.** Statements relied on:
   - "Weil classes are algebraic for all abelian sixfold[s] of Weil type of discriminant −1, for all imaginary quadratic number fields."
   - "…for all abelian fourfolds of Weil type (for all discriminants …)."

   Load-bearing for 9.1, for 9.2c (arbitrary k′ ≠ Q(i)) and for 9.2a with k′ ≠ Q(i). I read only the abstract. I did not verify that Markman's "discriminant −1" uses the same convention as Milne's "determinant (−1)^{(n+1)/2} = −1", or that 2502.03415 is refereed.
2. **Milne Thm 1.5 (Markman 2021, det-1 fourfolds).** Inside the proof of Cor. 1.11.
3. **rStation 3 Prop. 5, Step 1.** "Hg(A×B)=U_{L_A}×_{U_K}U_{L_B}". Unrefereed.
4. **rStation 56 eq. (25)** ("trace-free spectra"). Not in the packet.
5. **MZ results.** Lemma (3.4)'s uniqueness-of-length-1-module hypothesis for quaternionic surfaces is asserted but not proved in 56.

## 7. Required repairs

| # | Repair | Class |
|---|---|---|
| R1 | 56 §9.2: change "[13, Theorem 0.2, Proposition 3.8, Section 5.11]" to [14] (MZ). | repairable (citation) |
| R2 | 56 §9.3: change "[16, Proposition 5]" to [17] (rStation 3 Prop. 5). Better, replace it with the Step-1 fiber-product computation plus Milne Thm 1.8 (almost-neatness is immediate, since ker ρ = fiber product). | repairable |
| R3 | 56 §9.3a: give the no-graph argument in self-contained form, or cite MZ (3.3)/(3.6), instead of the unseen (25). | repairable |
| R4 | State explicitly that 9.2c uses MZ (5.11) Case 2's "Hg(Y)=U_F(V_Y,ψ)" (B_4 neat). That is what makes (B_4×E², k′) almost-neat in Milne's sense. | repairable (exposition) |
| R5 | Confirm Markman's discriminant convention against Milne Prop. 1.6, and quote the theorem number rather than the abstract. | repairable |
| R6 | 9.2b/9.4a: justify the length-1-uniqueness hypothesis of MZ (3.4) for an indefinite quaternionic surface. | repairable |

I found no structural gap and no FALSE step.

## 8. Overall verdict

**Nonsimple all-powers claim (67 Prop. 6.1, nonsimple part, via 56 §9): VALID modulo repairable gaps, confidence 0.75.**
- Every decomposition type is covered.
- Each use of Milne Thm 1.8 has a genuinely verified almost-neat hypothesis: from MZ (5.11) or from explicit kernel computations.
- Each use of Milne Cor. 1.11 matches its exact statement.
- The two reference collisions in 56 (§9.2 "[13]", §9.3 "[16, Prop. 5]") are mis-numberings; they do not change the mathematics.
- 67's claim that "Section 9 … is unconditional" means the nonsimple part does **not** use the Q(i) hypothesis. Its real external dependency is Markman's all-field fourfold and split-sixfold theorems (needed for k′ ≠ Q(i) in 9.2c and in 9.1), together with unrefereed rS3 Step 1.

## 9. What remains undecided

- Whether Markman's theorems hold as stated (refereeing status; sign convention).
- The content of 56 eq. (25).
- Full rigour of rS3 Step 1. I checked it at the level of the packet text, not line by line against an independent torus computation for every Galois type.
- The simple-member cases of Prop. 6.1 were out of scope and were not audited.

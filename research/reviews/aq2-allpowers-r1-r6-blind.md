# AQ2 blind referee report: rStation 67 Prop. 6.1 (nonsimple members), repairs R1–R6

- Packet: `/tmp/aq-packets/p2-allpowers-r1-r6.md`, 1576 lines.
- Packet sha256, recomputed with `sha256sum`: `cb2e91ba56dad611ac70e326f73672b3629d96ff7803a236f79aea2e1a873755`
- External source fetched (the packet allows it): Moonen–Zarhin, https://arxiv.org/pdf/math/9901113v2. Command: `curl -sL -o /tmp/aq-rev-2/mz.pdf https://arxiv.org/pdf/math/9901113v2`, then text extraction with pypdf. pdf sha256: `66de41ca6bc194286db11ddb6cd915ea938f2769b9306faa81f22c8139178f9c`.
- Milne arXiv:2112.12815v2 §1 and Markman arXiv:2502.03415v2 (§1.1, §1.5–1.6, §2.4, §3.1, proof of Thm 1.5.1) were read from packet excerpts [D] and [E]. I did not refetch them.
- Isolation: I opened no HoDeLab file other than this output, read no prior reviews, ran no git commands and spawned no sub-agents. Scratch directory: `/tmp/aq-rev-2/`. No accidental exposure.
- Scope: Prop. 6.1 only for **nonsimple** members (56 §9), assuming the stated hypothesis. Nothing here proves the Hodge conjecture. rStation 3, 56 and 67 are unrefereed preprints.

## Verdict table

| # | Item | Verdict | Confidence |
|---|---|---|---|
| R1 | 56 §9.2 cites "[13, Thm 0.2, Prop 3.8, §5.11]"; it should be MZ [14] | REPAIRABLE GAP (citation only). With [14] it closes. | 0.90 |
| R2 | 56 §9.3 two-CM case cites "[16, Proposition 5]"; it should be rStation 3 Prop. 5 [17], or the fiber product plus Milne Thm 1.8 | REPAIRABLE GAP (citation). It closes, but rests on unrefereed rStation 3 Step 1. | 0.80 |
| R3 | 56 eq. (25), the no-graph argument giving SL_3^2, the kernel in (24), and its reuse in §9.3 | CLOSED. (25) is in the packet (56 §8.3) and is correct. Only small exposition can be added. | 0.85 |
| R4 | 9.2c (B_4×E², k′) is almost-neat because of MZ (5.11) Case 2 | CLOSED in substance. The repair is expository (say so explicitly). | 0.85 |
| R5 | Markman's discriminant convention vs Milne Prop 1.6 and its use in 56/67 | CLOSED. The conventions agree. Cite Thm 1.5.1 / Lemma 3.1.3 / §1.6, not the abstract. | 0.85 |
| R6 | The hypothesis of MZ (3.4) for an indefinite quaternionic surface | REPAIRABLE GAP (missing citation). It closes by MZ Prop. (2.4)(i),(iii) and Remark (1.7). | 0.90 |

No STRUCTURAL GAP and nothing FALSE was found in R1–R6.

## Detailed findings

### R3 (main focus): 56 eq. (25)

Packet text (56 §8.3):

> "Each derived projection is SL_3 … If the two derived factors formed a graph, the trace-free Hodge spectra {4/3,−2/3,−2/3}, {−4/3,2/3,2/3} (25) would force the graph to identify the modules dually. Their opposite central characters would then give M_2≃M_1^* … But M_1^* already occurs at the conjugate embedding of F, so the commutant would exceed F⊗C. The derived group is therefore SL_3^2. Its center has just the relation det M_1 det M_2=1."

**(25) by exact arithmetic.**
- Signature (1,2): Hodge-circle weights (1,−1,−1). The mean is −1/3, so the trace-free part is (4/3,−2/3,−2/3).
- Signature (2,1): weights (1,1,−1). The trace-free part is (2/3,2/3,−4/3).
- The two multisets are negatives of each other and are not equal.

**No-graph step.**
- A proper connected subgroup of SL_3×SL_3 that surjects onto both factors is the graph of an automorphism (Goursat; compare MZ (3.1), "graph Γ_φ of the automorphism φ").
- An inner graph would make M_2 ≅ M_1 on the derived group, so the trace-free spectra would be equal. They are not, so the graph is dual (outer).

**Central characters.**
- The connected center lies in U_F (F = KL, quartic CM).
- It is killed by det_K = χ_1^3 χ_2^3, so χ_2 = χ_1^{-1} on the identity component.
- If the center is trivial, the dual identification holds already. 56 does not say this explicitly; it is a one-line addition.

**Conclusion of the step.**
- We get M_2 ≅ M_1^* ≅ M̄_1 as Hg-modules (the polarization gives M̄_1 ≅ M_1^∨).
- This contradicts End⊗C = F⊗C = C^4, which forces four pairwise non-isomorphic constituents.
- The "SL_3 not SO_3" step is the minuscule condition. SO_3 = Sym²(SL_2) has a non-minuscule weight.

**Kernel (24).**
- The group is 1-dimensional center plus SL_3^2, so dim = 1+8+8 = 17.
- The connected kernel of det_K on the centralizer (C-form GL_3×GL_3) has dim 18−1 = 17. Equal dimensions plus containment give equality.

**Use in §9.3 (two non-CM threefolds, End = k).**
- MZ (2.3) Type IV(1,1) gives Hg = U_F(V,ψ), with derived SU_3. MZ (2.4) proof gives signature (2,1) or (1,2), so the two factors are opposite.
- The same spectra force a dual graph. t^3 s^3 = 1 gives opposite central characters, so Hom_Hg(H^1(C)_C, H^1(B)_C) ≠ 0.
- Hodge-invariant Hom is defined over Q, so we get a nonzero rational Hodge morphism, i.e. an isogeny. That contradicts the hypothesis.
- So Hg = {(g,h): det_k g · det_k h = 1}. It is connected (an SU_3×SU_3 extension by {(t,t^{-1})}) and equals ker(ρ: S(B×C)→U_k). That is almost-neat in Milne's sense (Milne §1d, sequence (1)).

**Verdict:** CLOSED. Optional expository repair: add the trivial-center remark and cite MZ (3.1)/(3.3) for the graph structure. The repair note's claim that (25) is "unseen" is wrong: it is printed in 56 §8.3.

### R5: discriminant convention

**Markman's definition (§1.1).** "The determinant of the matrix of H, with respect to some K-basis of H_1(A,Q), is an element of Q^× and its image in Q^×/Nm(K^×) is called the discriminant det H", citing [vG1, W].

**Lemma 3.1.3** (secant examples X×X̂, A of dimension 2n). "the discriminant of the hermitian form H is (−1)^n."
- Its computation: det = (d√−d)^{2n} det Θ = (−1)^n d^{3n} det Θ, where det Θ is a rational square.
- Exact check: d^{3n} ≡ d^n mod squares, and d = Nm(√−d), so the discriminant ≡ (−1)^n mod Nm.

**Proof of Theorem 1.5.1.** "The discriminant of the Hermitian form is −1, by Lemma 3.1.3." So the theorem covers sixfolds (n = 3) with discriminant −1, for every K = Q(√−d).

**§1.6, proof of Cor. 1.6.1.** Gives Weil classes algebraic "for every abelian fourfold of Weil-type, for all imaginary quadratic number fields, and for all discriminants", by degeneration [S2, Prop. 10]. Cite §1.6 / Cor. 1.6.1 for the fourfold input, not the abstract.

**Convention match with Milne.**
- Milne §1c: φ(x,y) = ψ(x,βy) + βψ(x,y), and the discriminant lies in Q^×/Nm(Q^×).
- Markman (3.1.2): H(x,y) = d(x,y)_V + √−d (f x, y)_V. With E := (f·,·)_V and f² = −d anti-self-dual, E(x,fy) = (fx,fy)_V = d(x,y)_V. So H(x,y) = E(x,fy) + √−d E(x,y), which is exactly Milne's form with β = f.
- Any remaining rational scalar or sign c changes det by c^{2n} = Nm(c), which is trivial mod norms.
- Signs agree: Milne's "(−1)^m det > 0" holds for Markman's (−1)^n at signature (n,n) (Lemma 3.1.2).

**Milne Prop 1.6.** "(A×B,Q) … A an abelian n-fold, B an elliptic curve … polarization with determinant (−1)^{(n+1)/2}".
- n = 5 (sixfold) gives −1, which is Markman's sixfold class.
- n = 3 (fourfold) gives +1, which matches both Markman (−1)^2 and Milne Thm 1.5.

**Usage in 56 §9.** Each split rescaling checks out exactly:
- §9.2 (B_5×E): Milne 1.6 with n = 5 gives −1.
- §9.2c (B_4×E²): rescale one elliptic copy (K-dim 1) by c = −a > 0. Then a·c = −a² ≡ −1.
- §9.3: rescale B (K-dim 3) by q = −d. Then d·q³ = −d⁴ ≡ −1.

The discriminant determines the moduli component [vG1 Th 5.2(3)], and Markman's proof covers "the whole irreducible component". So special (nonsimple) members are covered.

**Verdict:** CLOSED. The repair is only to quote Thm 1.5.1 / Lemma 3.1.3 / §1.6 instead of the abstract.

### R1: wrong citation in 56 §9.2

In 56's reference list, [13] is rStation 55 (Hamilton quaternionic) and [14] is MZ. The cited items exist in MZ:
- Theorem (0.2), case (g): "X_1 … elliptic curve with CM by k and X_2 … simple fourfold … k acts on T_{X_2,0} with multiplicities (1,3)".
- Proposition (3.8): "Suppose Hom(E,X)=0. Then either Hg(X×E)=Hg(X)×Hg(E) or End^0(E)=k … embedding of k into the center of End^0(X)".
- §(5.11) Case 1: (2,2) gives a product. Case 2: (1,3) gives H = {u_1^2 det_k(u_2) = 1}, which is (27).

The exception set stated in 56 matches MZ exactly. **REPAIRABLE GAP (citation); it closes cleanly.**

### R2: two CM threefold factors

In 56's list, [16] is Milne, which has no "Proposition 5". The content is rStation 3 v3 Prop. 5, which is ref [17] of 56 and ref [15] of 67:
- Step 1: "Hg(A×B) = U_{L_A} ×_{U_K} U_{L_B} … This fiber product is connected."

I spot-checked Step 1 on the risky case of a cyclic sextic field, where the plane commutant is Q(ζ3), not Q. The isogeny argument still holds: "cyclic rotation and simultaneous negation act transitively on the six nonconstant sign vectors". So two nonisogenous such threefolds cannot share a cyclic sextic field. Different fields give different splitting fields.

The alternative repair works:
- S(B×C) = U_{L_B}×U_{L_C}, since both are neat (MZ 2.7).
- ρ = N_B·N_C, with opposite orientation, so ker ρ equals the fiber product.
- Then Milne Thm 1.8 applies with the −d⁴ split rescaling and Markman Thm 1.5.1. Or use the rStation 3 Step 3 contraction with Milne Cor 1.11 ("Hodge conjecture holds for all varieties A^r×B^s").

**REPAIRABLE GAP (citation).** It is not structural. Residual risk: the step depends on an unrefereed preprint, but the step is a torus character computation and is checkable.

### R4: 9.2c almost-neatness

MZ (5.11) Case 2 says verbatim: "Hg(X) is contained in the subgroup H ⊂ Hg(E)×Hg(Y) = U_k × U_F(V_Y,ψ) … As H is connected … Hg(X) = H". This gives:
- Hg(Y) = U_F(V_Y,ψ) = S(Y), so B_4 is neat.
- S(B_4×E²) = U_F(V_Y,ψ)×U_{k′}, ρ = u²·det_{k′}, and ker ρ = H = Hg. So (B_4×E², k′) satisfies Milne's sequence (1).

Independent check, to confirm MZ's unproved assertion that Hg(Y) is the full torus in the CM degree-8 sub-case. Rank 3 would need a k″ acting with (2,2) (Milne Lemma 1.9; MZ (2.5)(ii)). Parity rules this out:
- Write the CM type over M = k′k″ with x pairs of type (++) and y pairs of type (+−).
- The counts are x+y = 1 (for k′) and x+2−y = 2 (for k″). These force 2x = 1, which is impossible.

**CLOSED; the repair is expository.**

### R6: MZ (3.4) hypothesis for an indefinite quaternionic surface

MZ (2.2) Type II(1) gives Hg = U_{D^opp}, a Q-form of SL_2 (type C_1). The rest of the hypothesis is already in MZ:
- Prop. (2.4)(i): "hg(X) is of non-compact type" for simple g ≤ 3.
- (2.4)(iii): "Hg(X) is a Q-simple algebraic group, except when dim(X)=3 …; If Hg(X) is Q-simple then … exactly one faithful irreducible representation over Q which is of length 1."
- Remark (1.7) gives the same for type C_ℓ.

This is exactly the hypothesis of (3.4). The same applies in 9.4 and 9.5. **REPAIRABLE GAP (missing citation); it closes.**

## Overall verdict

For the nonsimple members (rStation 56 §9 as used in 67 Prop. 6.1), R1–R6 contain no STRUCTURAL GAP and no FALSE step:
- R3 and R5 are mathematically sound as written.
- R1, R2 and R6 need corrected or added citations (MZ [14]; rStation 3 Prop. 5 / Milne Thm 1.8; MZ (2.4)/(1.7)).
- R4 needs one explicit sentence.

After these repairs, the nonsimple part of Prop. 6.1 is **conditionally sound**, given:
- Markman Thm 1.5.1 / §1.6;
- MZ;
- Milne Thm 1.8 / Prop 1.6 / Cor 1.11;
- the unrefereed rStation 3 Prop. 5 Step 1.

**Overall: nonsimple members of Prop. 6.1 are REPAIRABLE (expected to close). Confidence 0.75.**

## What remains undecided (outside R1–R6 or not fully audited)

1. 56 §9.1, type-III fourfold: the claim that "pairings and volume tensors" in all placements are algebraic via the van Geemen–Verra unit orbit. Placement across power factors was not audited.
2. 56 §9.4 case (f) and §9.5. I checked MZ (0.2)(f) and (5.12), "Hg(X)=Hg(X_0)×Hg(X_1×X_2)", only at the level of the statement.
3. Markman's §1.1 "natural hermitian form" is identified with (3.1.2) only up to the rational-scalar argument above. The packet truncates Lemma 3.1.3's proof after "det(Θ(y_i,y_j)) is the square of a rational number"; I reconstructed the remainder (d = Nm(√−d)).
4. The simple-member part of Prop. 6.1 and the hypothesis itself (that W_K is algebraic on all Q(i)-Weil sixfolds) were assumed and not audited.

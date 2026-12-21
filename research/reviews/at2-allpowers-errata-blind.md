# AT-2 blind review: errata R1, R2, §3.1 type-III repair (all powers of Q(i)-Weil sixfolds)

- Packet: `/tmp/at-packets/at2-allpowers.md`, recomputed sha256 `fd9b014e43379ec6e8db33ed99429626d32d8f8d876a28c8cb7b1c0a49937e33` (`sha256sum`, 432 lines).
- External source fetched: Moonen–Zarhin arXiv:math/9901113v2, https://arxiv.org/pdf/math/9901113v2, sha256 `66de41ca6bc194286db11ddb6cd915ea938f2769b9306faa81f22c8139178f9c` (text extracted with `pypdf` into `/tmp/at-rev-2/mz.txt`). Milne arXiv:2112.12815v2 and Markman arXiv:2502.03415v2 were checked only through the excerpts quoted in packet sections [D] and [E]. I did not fetch them.
- Isolation: the only file read outside `/tmp` was none; the only file written in HoDeLab is this one. No git commands and no sub-agents. No accidental exposure.
- Nothing here claims or supports a proof of the Hodge conjecture. All three items are about one family of abelian varieties, and the note is conditional on unrefereed inputs (H), rStation 3/56/67, and Markman.

## Verdict table

| # | Item | Verdict | Confidence |
|---|---|---|---|
| 1 | R1: the centre condition k′ ⊂ Z(End⁰B₄) and the (5.11) case split (§3.2) | **VALID** | 0.85 |
| 2 | R2: S(A)=U_{L_B}×U_{L_C}, the ρ orientation, connectedness, and Milne almost-neatness (§3.3, both CM) | **VALID** (conditional on rStation 3 v3 Prop. 5 Step 1, which is unrefereed) | 0.85 |
| 3 | §3.1 type-III repair (two components of the Lefschetz group + Markman Cor. 1.6.1) | **GAP (repairable)** | 0.80 |
| — | Overall: do the three errata hold? | **VALID after one repairable gap** | 0.80 |

## Findings

### 1. R1: VALID

- The note says: "By [MZ Prop. (3.8)], since Hom(E,B₄)=0, either Hg(B₄×E)=Hg(B₄)×Hg(E), or E has CM by k′ and k′ embeds in the **centre** Z(End⁰B₄)."
- MZ (3.8) says, verbatim from the fetched PDF: "Suppose Hom(E,X)=0. Then either Hg(X×E)=Hg(X)×Hg(E) or End⁰(E)=k is an imaginary quadratic field such that there exists an embedding of k into the center of End⁰(X)." The proof goes through the CM-field factors F_i of the centre and uses Lemma (3.7). The centre condition is therefore quoted exactly. The earlier rStation 56 wording "k′⊂End⁰(B₄)" (packet [B]) was weaker, so this is a genuine correction.
- **Consequence check (my own reasoning).** Write End⁰B₄ = D. If B₄ is of type I, II or III, the centre of D is totally real, so no embedding exists and the product case holds. If B₄ is of type IV with centre F and degree d, Albert's condition e₀d² | g with g=4 rules out d=2 (the condition would need 8 | 4). So D=F is a CM field of degree 2, 4 or 8. This is exactly MZ (5.11)'s setting: "Y is simple (of Type IV). Write k=End⁰(E) and F=End⁰(Y)".
- **(5.11) Case 1 and Case 2.** The note's citations match the MZ text:
  - Case 1, multiplicities (2,2): the product holds ("Hence Hg(X)=Hg(E)×Hg(Y)").
  - Case 2, multiplicities (1,3): MZ give H={(u₁,u₂)∈U_k×U_F(V_Y,ψ) | u₁²·det_k(u₂)=1}, "As H is connected … Hg(X)=H". MZ cite [22, Prop. 14] for these being the only two cases.
- **Parity claim.** The note says a second quadratic subfield cannot act with (2,2) when k′ acts with (1,3). I recomputed this exactly:
  - Let l≠k′ be imaginary quadratic subfields of F, with [F:Q]=8. Then k′l is biquadratic, so it has 4 embeddings (a,b), a,b∈{±1}, and complex conjugation acts as (a,b)↦(−a,−b).
  - Let n(a,b) be the number of embeddings of the CM type above (a,b). Then n(σ)+n(σ̄)=2.
  - Put x=n(1,1) and y=n(1,−1). Signature (1,3) for k′ means x+y=1 (or 3; the 3 case is symmetric).
  - The signature of l is then x+(2−y)=2+x−y. Since x−y=±1, this is 3 or 1, never 2.
  - So Hg(B₄)=SU_{F/l} (rank 3) cannot occur, which supports MZ's Hg(B₄)=U_F(V,ψ). This equals S(B₄), so B₄ is neat.
- **Almost-neatness of (B₄×E², k′).** S(A)=U_F(V,ψ)×U_{k′} and ρ(g,u)=det_{k′}(g)·u². E carries the conjugate k′-action, which gives the Weil orientation (3,3).
  - Hg(B₄×E²)=Hg(B₄×E)=H by MZ (1.2) ("identify Hg(X₁^{n₁}×…) with Hg(X₁×…)").
  - H is ker ρ. It is connected per MZ. My own check: on characters, ρ is (det, 2) and the det coefficient is 1, so the character is primitive.
  - The remaining steps (Mi Prop 1.6 → Ma Thm 1.5.1 → Mi Thm 1.8) are applied as stated in [D] and [E]. Prop 1.6 with n=5 gives determinant (−1)³=−1, which is Markman's "discriminant −1".
- Residual risk: the claim depends on MZ's published proof of (5.11), which I accepted as published.

### 2. R2: VALID (conditional on Step 1)

- **The group S(A).** Packet [D] gives "S(A)=S(A₁×⋯×A_m)=S(A₁)×⋯×S(A_m)". For a simple CM threefold with field L, S is the centralizer of L in Sp(V), with V of rank 1 over L. That centralizer is U_L={x∈L^×: x x̄=1}, a 3-dimensional torus and connected. So S(A)=U_{L_B}×U_{L_C} is correct.
  - The earlier "SU(φ)" is the ambient group of a generic Weil-type variety, not Milne's S(A), so the correction is right.
- **The map ρ and its orientation.**
  - W(A,k)=∧⁶_k H¹. H¹(B) is L_B-rank 1, i.e. k-dimension 3. So u∈U_{L_B} acts on ∧³_k H¹(B) by N_{L_B/k}(u), and ρ(u,v)=N_{L_B/k}(u)·N_{L_C/k}(v)∈U_k.
  - The k-embedding is the one fixed by the Weil structure, with B at (1,2) and C at (2,1). Re-orienting C to excess +1, as rStation 3 does, replaces N_{L_C/k} by its conjugate (inverse on U_k). That turns "product =1" into "N_B=N_C".
  - So ker ρ is exactly rStation 3's U_{L_B}×_{U_k}U_{L_C}. Both conventions agree.
  - ρ is surjective: already N_{L_B/k}:U_{L_B}→U_k is onto.
  - A sextic CM field has at most one imaginary quadratic subfield, since two would generate a degree-4 subfield and 4∤6. So "k is their unique imaginary quadratic subfield" holds.
- **Connectedness.** I recomputed this. X*(U_L) ≅ Z³ via a CM type. N_{L/k} pulls back the generator of X*(U_k)≅Z to a vector with entries ±1 in every coordinate. ρ's character is therefore (±1,±1,±1,±1,±1,±1)∈Z⁶, which is primitive (gcd 1). So coker(X*(U_k)→X*(S)) is torsion-free and ker ρ is connected, of dimension 5.
- **Exactness of Milne's (1).**
  - Hg ⊆ ker ρ always holds by [D] ("Hg(A) is contained in the kernel of ρ").
  - Step 1 gives Hg = the fibre product, of dimension 6−1=5, which equals the connected group ker ρ. Hence 1→Hg→S→U_k→1 is exact, which is Milne's definition of almost-neat in [D] §d.
  - Each factor is neat because "E is CM and dim(A) is prime" ([D] after Prop 1.1), so Hg projects onto both U_L.
- **Condition.** Equality, rather than just containment, rests on rStation 3 v3 Prop. 5 Step 1. That step shows no common quotient of dimension ≥2, via the independence of the three-dimensional modules. It is unrefereed and I did not re-derive all of its Galois cases. The note already lists it in §5.

### 3. §3.1 type-III repair: GAP (repairable)

The mathematical idea is sound, but the write-up has three defects. Each has a concrete fix.

- **(a) The citation is marked "UNVERIFIED" but is available in the published literature.**
  - MZ (0.1)(ii), case (c) ("simple of dimension 4 with D=End⁰(X) a definite quaternion algebra over Q (Type III)"), says: "Hg(X)=Sp_D(V,φ). The Hodge ring B•(X) is generated by the divisor classes together with the spaces of Weil classes W_k⊂B²(X), where k runs through the set of imaginary quadratic fields contained in D." It continues: "in the cases (a), (b) and (c) … D²(X)≠B²(X)".
  - Over C, Sp_D(V,φ) for type III is a form of O₄, which has two components. Hg is connected (MZ (1.2): "The Hodge group Hg(X) is a connected reductive algebraic group"), and D²≠B². So MZ's equality has to be read as Hg = identity component of S(B), with [S(B):Hg]=2.
  - This gives the two-component statement for every simple type-III fourfold, whatever quadratic subfield is chosen. The phrase "with the given quadratic subfield" is unnecessary.
  - Fix: replace the "standard; UNVERIFIED" citation with MZ (0.1)(ii) plus the O₄ component count.
- **(b) The groups are mixed up.** The note says the motivic group is "a closed subgroup of L(B) containing Hg(B) … hence equal to Hg(B)".
  - The group fixing the algebraic classes on all powers contains the homotheties, so it contains MT(B) and cannot equal Hg(B) inside L(B).
  - Fix: use the matching pairs from Milne's (1)/(2) in [D], either Hg ⊆ M' ⊆ S or MT ⊆ M ⊆ L. Use L(B)=w(G_m)·S(B) and the index 2 from (a).
- **(c) Markman's Cor. 1.6.1 is over-applied.** The note says "Exceptional (non-Lefschetz) Hodge classes on powers are Weil classes, algebraic by [Ma, Cor. 1.6.1]".
  - Cor. 1.6.1 ([E]) only gives "The Hodge conjecture holds for abelian fourfolds", i.e. classes on B itself, not on Bⁿ.
  - The argument only needs one algebraic non-Lefschetz class, and MZ (0.1)(ii) supplies it on B itself (D²(B)≠B²(B)). Cor. 1.6.1 then makes it algebraic, and the index-2 argument finishes the proof.
  - Fix: replace "on powers" by "on B (MZ (0.1)(ii): D²(B)≠B²(B))".
- **Repaired argument.**
  1. Hg = S⁰ and [S:S⁰]=2 (MZ (0.1)(ii)).
  2. B has a Hodge class in B²(B) that is not a divisor product (D²≠B²). It is algebraic by Markman Cor. 1.6.1.
  3. Let M' ⊆ S be the group fixing the algebraic classes on all powers. Then S⁰=Hg ⊆ M' ⊊ S, since S does not fix a non-Lefschetz class. So M'=Hg.
  4. Therefore the Hodge classes on Bⁿ, which are the Hg-invariants, equal the algebraic classes. This is the same mechanism as Milne Thm 1.8's proof in [D] ("M(A) … equals MT(A). Thus the Hodge classes on the powers of A coincide with the algebraic classes").
- The repair remains conditional on Markman arXiv:2502.03415v2, which is unrefereed.
- Not structural: every gap is a citation or wording fix, and no new mathematics is needed.

## Overall verdict

- R1 and R2 are **VALID**.
  - R1's centre condition matches MZ (3.8) verbatim, and the (5.11) Case 1/Case 2 split and the parity claim check out exactly.
  - R2's ambient torus, orientation, primitive character (connected kernel) and exactness of Milne's sequence (1) check out. R2 is conditional on rStation 3 Step 1.
- The §3.1 type-III repair is a **GAP (repairable)**: the missing citation is available as MZ (0.1)(ii), and two fixable misstatements remain (Hg versus MT/L, and "on powers" versus "on B").
- Overall confidence: 0.80. Everything remains conditional on (H), Markman (unrefereed), and the rStation preprints. Nothing here bears on the general Hodge conjecture.

## Undecided items

- I did not independently re-check rStation 3 v3 Prop. 5 Step 1's Galois-module case analysis, i.e. the non-existence of a codimension-≥2 Hodge group for B×C. R2's equality depends on it.
- MZ's assertion in Case 2 that Hg(Y)=U_F(V_Y,ψ) for octic F was accepted as published. The parity check supports it but does not prove it in full; for example, the quartic-F case was not re-derived.
- I read Milne and Markman only through the packet excerpts and did not compare them against the fetched PDFs.

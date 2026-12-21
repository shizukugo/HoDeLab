# AU-1 blind review: AN5 boundary / limiting-MHS note (case (a), G27, K = Q(√−15))

- Packet: `/tmp/au-packets/au1-an5-divisor.md` (585 lines). Recomputed sha256: `da7ca09239cd08add66c969de67860d8c2966daf2fc9aad226b5f5f02c0b378c`
- Isolation: I read only the packet. I opened no repo file except to write this one, and I read no prior reviews.
- Recomputation script: `/tmp/au-au1/chk.py` (exact Fractions, no floats), sha256 `ec21cbf68f53114f6324a3565bef5fb2829ca46c163dc53f8f3ab5376e56af52`. Run with `python3 /tmp/au-au1/chk.py`; it takes under 1 s and exits 0 with assertions. I did not rerun GAP, the DP, or the B2 certificates. The 494 reflection subgroups, the 18 classes, the 155 active pieces and the 136 certificates are **UNVERIFIED by me**: only `.out` excerpts were available, and no code was in the packet.
- I did not fetch the external sources (ACV, Arapura). The citations are judged on the stated content, which matches standard results as I know them (ACV: B^bal → M̄ is flat, proper and quasi-finite; Schmid/Steenbrink: the limit MHS with weight = monodromy filtration, and M₁H¹_lim = H¹(Y)). The quote locations are **not checked**.
- Nothing here, and nothing in the note, proves any case of the Hodge conjecture. The note says so itself.

## Overall verdict: **GAP**, confidence 0.8

The negative conclusion ("the induction does not close") is sound, and if anything stronger than stated. The arithmetic I could recompute is all correct. There is one structural hidden assumption:

**Components S of D̄ ∩ ∂ may lie entirely inside a codimension-2 (or deeper) boundary stratum of 𝓗̄.** Those strata are 7-dimensional, the same dimension as S. The note treats only S whose general point lies on a single Δ_I. So the residual list "exactly R1–R5" in §6 is incomplete.

Theorem 5.4 stays correct as a conditional statement once "general point of S lies in exactly one boundary divisor" is added as a hypothesis. Its "Setting" already uses this implicitly.

## Per-section verdicts

### §0 Verdict table — GAP (0.8)
- Every count line matches the `.out` excerpts and my arithmetic (see §3).
- The "Does the induction close? No" line is honest.
- The residual list inherits the §6 omission (deeper strata).
- In the "What is proved" summary, case 2 (INCOMPATIBLE) is not a separate mechanism (see §5).

### §1 Lemma 1.1 — VALID as stated (0.85); hidden assumption downstream
- **φ finite.** Proper + quasi-finite (ACV Cor. 3.0.5, as quoted) gives finite. That is correct on coarse spaces and on the normalization.
- **Boundary is Cartier.** ∂M̄_{0,n} is a normal-crossings divisor, so ∂𝓗̄ = φ⁻¹(∂) is locally principal.
- **D̄ meets ∂.** φ(D̄) is complete of dimension 8. M_{0,12}/S₁₂ is affine, so φ(D̄) cannot lie in it. Correct. ("Proper subvariety" here means *complete*; the wording is ambiguous but the meaning is right.)
- **Krull.** The local equation is a non-zero-divisor on the irreducible D̄ because D̄ ⊄ ∂, so every component has dimension exactly 7. Correct on an étale atlas, so stack vs coarse is harmless.
- **Hidden assumption (not in the lemma, but used from §2 on).** The lemma does **not** say that the general point of a component S lies on only one Δ_I, i.e. has one node on the target.
  - Near a codim-2 stratum W = Δ_I ∩ Δ_J (dim W = 7), the equation of ∂ is f_I·f_J.
  - D̄ ∩ {f_I = 0} can have W itself as a component. Nothing rules this out for an unknown D.
  - Then the general point of S has two nodes. The single-Δ_I limit MHS (§2), the 2 733-type table (§3) and the Setting of §5 all fail to apply.
- **Self-intersections / non-reduced points.**
  - Working on the normalization 𝓗̄ handles self-crossing branches of the boundary image.
  - D̄ may be non-normal along S. Then §2(5) should use the normalization of D̄; flatness over S then holds for a finite-index subgroup, which the "pass to a power" in Lemma 5.1 already absorbs.
  - Non-reducedness of D̄ ∩ ∂ (multiplicity) does not matter for these arguments.
- Fix: add (R0) "S contained in a stratum of codim ≥ 2", or prove that this cannot happen (I see no argument for that).

### §2 Limiting MHS — VALID (0.8) for S whose general point is in the open part of one Δ_I
- **Gr₁.** Gr₁ = H¹ of the normalization (Arapura §2), and the U-isotypic part via Shapiro is H¹_par of the pieces. Correct.
- **Formula for r.** The dual graph has vertices G/J_A ⊔ G/J_B and edges G/⟨g⟩. Frobenius reciprocity gives U-multiplicity of H¹(Γ) = dim U^{⟨g⟩} − dim U^{J_A} − dim U^{J_B} + mult_U H⁰(Γ), and the last term is 0 because U^G = 0 and Γ is connected (joint generation). Correct.
- **Spot checks against Table D1 (by hand):**
  - k=2, g=c0, A=C2, B=C2×(C3.A6): r = 3 − 2 − 0 = 1. Gr₁ = 4 = (2,2), and 4 + 2·1 = 6 ✓.
  - B = D10: r = 3 − 2 − 1 = 0 ✓.
  - k=2, g=c6, A=C2×C2: r = 1 − 1 − 0 = 0 ✓.
- **Gr₂ ≅ Gr₀ via N.** Follows from weight = monodromy filtration with N² = 0. N preserves isotypic parts.
- **(4) Functoriality of ψ.** ψ commutes with T, hence with N after unipotent base change. Since ψ also carries F(t) to F(t), it carries F_lim = lim exp(−zN)F to F_lim. Correct. Applying Schmid to the complex U-isotypic summand of a real VHS is standard.
- **(5) Flatness over S.** "Loops in S pushed into D" give a Gr₁ action because local monodromy preserves W. This is fine, up to the normalization remark above.
- **§2.3.** h^{1,0}(Gr₁) = 3 − r on both sides; correct and vacuous, as the note says.

### §3 Enumeration, 20 incompatible types — VALID where checkable (0.75); exhaustivity COMPUTED, not reproduced
- **Recomputed (exact):**
  - Table D2 sums to 2 733.
  - Silent: 2(12+78+248+295)+394 = 1660. ONE-ACTIVE = 898 = 792+106. TWO-ACTIVE = 155 = 121+34. INCOMPATIBLE = 20.
  - r-split of silent types: 444+643+454+119 = 1660.
  - All match the excerpts.
- **σ-twist (Σα(U) vs Σα(U^σ)) from the printed exponents:**
  - c2: 2 vs 1. c3: 1/2 vs 5/2. c8: 1 vs 2. c18: 2 vs 1. All twisted.
  - c9, c19, c22, c26: equal.
  - This is consistent with "twisted ⇔ incompatible".
- **CW Hodge numbers (A = k reflections + g⁻¹, B = 12−k reflections + g, 3-dim irreducible constituent):**
  - k=4, c2: A (0,1)/(1,0), B (3,2)/(2,3). This matches the note's example.
  - k=4, c8: A (1,0)/(0,1). k=4, c18: A (0,1)/(1,0).
  - k=5, c3: A (2,0)/(0,2), B (1,3)/(3,1).
  - All are integral and non-negative.
- The incompatible (k, g) list (16 pairs; 20 fine types) and the swap-only k=6 list are consistent.
- **Lemma 3.3: VALID.** A morphism of pure HS from type (1,0) to type (0,1) is zero.
  - The wording "(resp. (2,0) for k=5)" is muddled. At k=5, V_A(U) is the (2,0) side and V_A(U^σ) is (0,2), so the argument runs with ψ rather than ψ⁻¹. Same conclusion.
- **Lemma 3.4: VALID.** The character field of the 3-dim G27 representation is Q(√−3, √5), of degree 4, so there are exactly the 4 embeddings listed. With definiteness constituentwise, the monodromy is discrete in a compact group, hence finite.
  - The note's "F = Q(ζ15)" would have 8 embeddings. The argument is right only with F = the character field; the note should say so.
- **Silent ⇒ P₀ σ-stable: VALID** for each of the flags s, 0, d and dim ≤ 0.

### §4 Certificates (136/155) — COMPUTED, UNVERIFIED by me (0.5); component coverage GAP, correctly flagged by the note
- The excerpts show the CERTCHECK lines, the P00–P04 certificates (deg P₀ = 2, deg 𝒩 = 32, no cyclotomic factor) and NOCERT P149–P154.
- I cannot check B2 without code. The 136/19 split is consistent with the listed P25, P26, P29 and P139–P154.
- §4.2 honestly marks one-component coverage as UNVERIFIED.

### §5 Theorem 5.4 — VALID as a conditional (0.75), with three precision issues
1. **Implicit hypothesis.** The general point of S must lie in exactly one Δ_I (see §1). The Setting's local product (X_A × X_B × E)/finite needs this.
2. **Possible piece swap at k = 6.** The finite group in (X_A × X_B × E)/finite can exchange A and B when k = 6 and the pieces have the same type. A loop in S could then permute V_A and V_B, and Lemma 5.1's split into eig(M_A) ∪ eig(M_B) would be meaningless for that loop.
   - Passing to a power fixes this. It is harmless for ONE-ACTIVE types, which have pieces of different kinds, but it should be stated.
3. **Case 3 (INCOMPATIBLE) is not a separate mechanism.**
   - It uses only that A is d, i.e. P₀ = 1, so it is case 1. The Hodge incompatibility plays no role.
   - Whether the 7-/8-point B pieces of the 20 incompatible types are among the 136 certified pieces is not shown in the excerpts: the S-summary lists INCOMPATIBLE 20 without a certified/uncertified split. So "applied with COMPUTED certificates" for case 3 is **UNVERIFIED** in the packet.
- **Lemmas 5.1–5.3:** correct.
  - Lemma 5.3 (a dominant map of normal varieties has finite-index image on π₁) is standard. The note should cite it rather than only transport it.

### §6 Residual — GAP (0.8)
- R1–R5 are correctly described. The R1 classes c6, c12, c14, c16, c26, c30 match Table D1 at k=2.
- The claim "S is not excluded … **exactly** in the following cases" is missing **(R0): S contained in a codim ≥ 2 boundary stratum** (a 7-dimensional stratum, multi-node limit, several-variable nilpotent orbit).
- It also misses TWO-ACTIVE strata that are neither products nor dominate both factors, which R2 mentions only partly.
- The conclusion "does not close" is unaffected; it only becomes stronger.

### §7 Method 2 — VALID in conclusion (0.7); item 2 GAP
- **Item 1: VALID** in substance. The local π₁ is virtually abelian, since stack automorphisms add a finite group (the note says "abelian"). Quasi-unipotence gives eigenvalues that are roots of unity, so P₀ = 1 and B2 cannot fire.
- **Item 2: GAP.** For a single N, equal rank gives conjugacy; that part is fine. For a commuting family at a deeper point, Galois-conjugate tuples (N_i) and (σN_i) need not be simultaneously GL-conjugate: equal individual ranks do not determine the joint orbit.
  - The appeal to "ψ_lim exists on Gr" assumes the ψ under test, so it is circular as a statement about local data.
  - This weakens only a negative claim; the overall diagnosis (Method 2 needs non-local paths in D, i.e. knowledge of Γ_D) stands.
- **Item 4: VALID.** r ≥ 1 gives N ≠ 0, so Γ_D is infinite and its closure is non-compact on the U-factor.

## Required fixes (no change to the overall negative conclusion)
1. Add (R0), deeper-stratum components, to §0 and §6. Add "general point of S in exactly one Δ_I" to Theorem 5.4.
2. Show whether the B pieces of the 20 INCOMPATIBLE types are certified. Otherwise mark Theorem 5.4(3)'s application UNVERIFIED, and note that it is just case 1.
3. Restate Lemma 3.4 with F = Q(√−3, √5), the character field of degree 4.
4. Note the possible A↔B swap at k = 6 in Lemma 5.1.
5. Downgrade §7(2) for commuting families to HEURISTIC.

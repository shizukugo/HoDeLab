# AH-0 blind review: Severn G32 repairs R-4.2 and R-5.1, and the composite-m question in Schoen (1988)

Reviewer: blind adversarial referee (AH-rev-2), 2026-12-20.

Objects audited:
- the unrefereed preprint B. Severn, hexagon:2610.00246v3 (draft 0.16): Lemmas 4.2, 4.3 and 5.1 as reproduced in the
  packet;
- the proposed repairs R-4.2 and R-5.1(a), (b);
- C. Schoen, Compositio Math. 65 (1988) 3-32 (refereed).

## 1. Provenance

**Packet.** `/tmp/ah-packets/ah0-g32-repairs-schoen-packet.md`, sha256
`9c67f54ebf324ffb409a472fa52bda6f5489349250b3ac9533b60fb9874bf165`. This matches the announced `9c67f54e...f165`.
I read it in full (294 lines). Its section "(b) Proposed repairs" was **empty**: it held only the heading at packet
line 282.

**Erratum (the repairs text arrived late).** During the review the orchestrator reported that the packet-building
step had left section (b) empty. The complete repairs text was supplied as
`/tmp/ah-packets/ah0-g32-repairs-text.md`, sha256 `8d93c81d77f956e525fc179d6fdb757a69449e4fa7029668932ae31d0f6cb359`
(checked), 89 lines. I read it in full. All repair verdicts below are on this verbatim text.

**Schoen files** (`/tmp/ah-packets/schoen/`):
- I read `schoen1988.pdf` and `schoen1988.txt` (the OCR) in full for §§0-3 and the references.
- PDF page index = journal page - 2. I rendered PDF indices 8-18 and 24 with `render.swift` (journal pp. 10-20 and 26).
- I viewed journal pp. 10, 11, 12, 13, 15, 16, 18, 19 and 26 as images. This covers the displays on pp. 18-19,
  which the OCR loses.

**Sources fetched (all retrieved 2026-12-20).**
| Source | URL | Used for |
|---|---|---|
| A. Ghigi, arXiv:1809.06315v1 | https://arxiv.org/pdf/1809.06315 | §2.1, p. 3: "The transpose of the map dj_x is the multiplication map S^2H^0(C,K_C) -> H^0(C,2K_C) ≅ T*_x M_g" |
| P. Frediani, arXiv:2105.07947v2 | https://arxiv.org/pdf/2105.07947 | §1 (p. 3) and §4 (p. 11): "multiplication map ... which is the dual of the differential of the Torelli map ... is G̃-equivariant, hence m maps (S^2V)^G̃ to H^0(C̃,K^{⊗2})^G̃" |
| A. Mohajer, arXiv:2004.09678v1 | https://arxiv.org/pdf/2004.09678 | §3.3: "the tangent space of R(G,g,r) ... is H^1(C,T_C(-B)) ≅ H^0(C,ω_C^2(B)) ... The isomorphism is the Serre duality" |
| Frediani-Ghigi-Penegini, arXiv:1402.0973 | https://arxiv.org/pdf/1402.0973 | §2.3: T_g^G ≅ T_{0,r}, of dimension r-3, with a universal family on T_g^G. Proof of Thm 3.9: "(S^2Λ_R)^G is isomorphic to the dual of (S^2H^0(C,K_C))^G". I found **no** codifferential = multiplication statement in §§2-3 (text search for "multiplication" and "codifferential") |
| M. Romagny, S. Wewers, "Hurwitz spaces", Sém. & Congrès 13 (2006) | https://emis.de/ft/47206 | §1.2: Ψ_{r,G}: H_{r,G} -> U_r is finite étale. Thm 2.1: coarse moduli scheme, smooth and of finite type. Cor. 2.2: fine iff the centre of G is trivial |
| V. Kanev, arXiv:2205.06020v6 | https://arxiv.org/pdf/2205.06020v6 | Thm 3.20 and Thm 5.5: for **arbitrary** G, the pointed Hurwitz variety H^G_n(Y,y_0) is a fine moduli variety with an explicit universal family of pointed G-covers |
| V. Kanev, arXiv:2403.12756v4 | https://arxiv.org/pdf/2403.12756v4 | §4.4 restates the universal pointed G-family ([22, Thm 3.20]) |
| C. Schoen, Addendum, Compositio 114 (1998) 329-336 | https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D00460E4E67FC245D3C2943B5758216E/S0010437X98000682a.pdf/addendum_to_hodge_classes_on_selfproducts_of_a_variety_with_an_automorphism.pdf | Checked whether composite m or Lemma 2.8 is revisited: it is not. §13: the codifferential is the multiplication (13.1), citing [Sch, pp. 29-30] |

**Not fetched, therefore UNVERIFIED:**
- Fried-Völklein 1991: I read only the Romagny-Wewers restatement.
- Griffiths' original papers on the derivative of the period map.
- Beauville [B, 7.5], which is Schoen's source for his Lemma 3.11.
- Wewers' thesis.
- Schapira, for proper base change.
- Aoki 1983.
- The identification G_32 ≅ Z/3 × Sp_4(3). It is used only for the GAP cross-check below.
- Preprint material outside the packet: Lemma 3.3, Table 1, and the count "51 suppliers, m ∈ {3,6,12,15}, 6 unramified,
  45 ramified".

**Computations** (scratch directory `/tmp/ah-rev-2/`).
- `schoen_chars.py`: python3, exact integer arithmetic; output in `schoen_chars.out`. All results COMPUTED:
  1. For 2 ≤ m ≤ 60 and every prime p | m, the characters excluded by Schoen's p. 19 display are exactly the
     nontrivial characters of order p. They contain a primitive character iff m = p. There were 0 violations.
  2. Schoen's choice on p. 18 of a prime p | m with p ∤ α is impossible exactly when rad(m) | α. There are 89 such
     pairs with m ≤ 60, including (4,2), (8,2), (9,3) and (12,6).
  3. A primitive character is never trivial on a stabiliser ⟨α_j⟩ with α_j ≢ 0 (checked for m ≤ 30).
  4. χ_n(α) ≠ 1 for every primitive n and every 0 < α < m (checked for m ≤ 60).
  5. h^0(P^1, K^2(B)) = 10 = dim M_{0,13} for |B| = 13, and 3·3 = 9.
- `g32b.g`: GAP 4.14.0 with CTblLib, on the table of 2.U4(2) × C_3. All results COMPUTED:
  - the order is 155520 and the centre has order **6**;
  - there are four 4-dimensional irreducibles with a value 3+ω or 3+ω^2;
  - all four are faithful and non-real, with ⟨χχ̄, 1⟩ = 1.
  - An earlier attempt on the matrix group `DirectProduct(C3, Sp(4,3))` timed out after 600 s and was abandoned.

## 2. Verdict table

| Item | Verdict | Closes the targeted gap | New gap introduced |
|---|---|---|---|
| R-4.2 | VALID. The defect description is exact, the six facts hold for every ramified admissible supplier and every m, and the r = 0 claim is correct. Minor precision notes N1-N3 | yes | no |
| R-5.1(a) | VALID. Steps 1-4 check out. Citation slip: the Frediani quote is in §1/§4, not "§2". Minor implicit premises (ρ ≇ ρ̄; Lemma 3.3) | yes | no |
| R-5.1(b) | VALID. The repair's self-declared UNVERIFIED item (pointed Hurwitz space with universal family) is now CITED (Kanev Thm 3.20/5.5, Romagny-Wewers) | yes | no |

## 3. Schoen (1988): factual finding on composite m

**Finding: composite m is within scope.** Theorem 2.0 explicitly covers composite m:
- p. 5: "m an integer greater than one";
- p. 11: "characteristic prime to a fixed integer m > 1".

§1 handles non-coprime exponents explicitly. p. 10 (rendered): "Suppose that π(c) = b_i, and d_i = gcd(α_i, m) ...
Thus C is locally isomorphic to the normalization of y^{m/d_i} − w^{α_i/d_i} = 0."

**The proof of Lemma 2.8 as printed works only for prime m.** This is the only step of §2 that depends on m in this
way. p. 18 (rendered):
> "To prove the lemma it suffices to show that no primitive G̃/G-character appears in the decomposition of the
> representation H^n(F_i, C). For this, choose a prime p|m such that the Z/p branched cover
> π_p: ⟨σ(p)⟩\C → X is ramified over b_{2i−1}. ... Let F̄_i denote the quotient of F_i by the unique index p
> subgroup of G̃/G."

p. 19, after Sublemma 2.9 (rendered; the display is missing from the OCR):
> "Now the sublemma tells us that  H·(F_i, C)^{Z/m} ≃ H·(E_i, C) ≃ H·(F̄_i, C) ≃ H·(F_i, C)^{Z/(m/p)}
> from which (2.8) follows."

What the display shows:
- It shows only that no nontrivial character of order dividing p occurs (check 1).
- For m = p it excludes every nontrivial character, so the argument is complete when m is prime.
- For composite m it **excludes no primitive character**, so "from which (2.8) follows" fails. This holds even when the
  prime exists.
- When rad(m) | α_{2i−1}, the prime cannot even be chosen (check 2). Examples: m = 4 with α = 2; m = 12 with α = 6.

**Composite m is not treated anywhere else.** I checked §1 and its conventions, Remarks 1.10-1.11 and Aoki's theorem
(which explicitly allows m = 4), Remarks 2.10-2.13, and §3 (pp. 23-31). None of them addresses Lemma 2.8 for
composite m. The 1998 Addendum does not mention composite m or Lemma 2.8. Its only correction to the 1988 paper
concerns the polarisation invariant in Theorem 3.2 (Addendum p. 330: "A hypothesis regarding the polarization
should have appeared in the statement of [Sch, Theorem 3.2]").

**The premise that Schoen uses m = 4 in §3 is not borne out.** He never applies Theorem 2.0 with m = 4:
- p. 26 only lists (h, m) = (4,3), (4,4), (6,3), (6,4) as the pairs for which "the method of proof of (3.1) has a
  chance to establish the Hodge conjecture". It continues: "Most of the remainder of this section is devoted to
  proving the Hodge conjecture in the case (4, 3)."
- Theorem 3.2 uses "a fourfold self-product of a genus seven curve with a fixed point free, order three,
  automorphism", so m = 3 and r = 0.
- The Addendum uses a "finite étale ... Galois [cover] with group Z/3", again m = 3 and r = 0.
- p. 4 says that §3 "essentially depends only on this special case [r = 0] of Theorem 2.0".

So Schoen's applications never invoke Lemma 2.8. If he had applied it with m = 4, his choice p = 2 would exclude
only the order-2 characters, never the primitive order-4 ones. For exponent 2 no prime would exist at all.

**The omission is a gap in the proof only, and it is repairable.** The statements of Lemma 2.8, Theorem 2.0 and
Corollary 3.1 hold for all m. Severn's Lemma 4.3 argument shows H^*(F_i, C)_χ = 0 for every primitive χ, using only
α_{2i−1} ≢ 0 (mod m); I checked it in §4.1. Every other step of §2 is independent of m being prime:
- Lemmas 2.2, 2.4, 2.5 and 2.6;
- the splitting of β_r^{-1}(P_r);
- the Gysin step on p. 18;
- Lemma 1.2.

## 4. Line-level discussion

### 4.1 R-4.2

**The defect description is exact.** The repair's "Defect" paragraph matches pp. 18-19 word for word in substance.
It identifies the failure correctly: "the display ... shows that no nontrivial character of order dividing p occurs
... A primitive character of Z/m is trivial on the subgroup of order m/p only when m/p = 1". It is also right that
the preprint's original scope ("only 'when every exponent is m/2 and 4 | m'") is too narrow. Examples such as
(8,2) or (9,3) fail as well, and so does every composite m with r ≥ 1 (checks 1-2).

**The replacement text** reads: "For every admissible supplier with r ≥ 1, statement (∗) is supplied by Lemma 4.3 ...
For r = 0 ... Lemma 2.8 is not used, and the nonvanishing is the first case of his Lemma 2.6." It is correct.
- **r = 0, CITED from Schoen.** p. 13: "If r = 0, it is now a simple matter ... Since β_0 is étale, P_0 splits into m
  connected components ... By (2.6) the highest Chern class of the normal bundle ... does not vanish, so Q·z_χ ≠ 0".
  p. 16: Lemma 2.6, "Consider first the case r = 0". p. 4: "with the exception of the first case in Lemma 2.6. This
  is sufficient to understand the proof of Theorem 2.0 in the special case r = 0". For r = 0 we have W_r = W_0 and
  there is no Gysin step.
- **(∗) is the right target.** It is the reduction stated on p. 18 ("it suffices to show that no primitive
  G̃/G-character appears ... H^n(F_i, C)"). Given (∗), the χ-part of Schoen's long exact sequence makes φ_i^*
  surjective on χ-parts. That is Lemma 2.8, and it yields [z'_χ] = 0.

**The six facts, each checked for an arbitrary simple tuple, any m and any gcd(α_j, m):**
1. **H^*(F_i)_χ = H^*(E_i, (β_{i*}C)_χ|E_i).** VALID. F_i = β_i^{-1}(E_i), proper base change holds for a finite
   map, and isotypic projection is exact over C.
2. **χ-part of the stalk vanishes on the branch locus.** VALID. Locally, W_i is the normalisation of
   v^m = u·∏_{j∈J} s_j^{α_j} (Schoen Lemma 2.5, p. 15, rendered). The stalk of β_{i*}C is C[Z/m/H] with
   H = ⟨α_j : j ∈ J⟩, and a faithful χ is nontrivial on H ≠ 0 (check 3). Non-coprime exponents are covered.
   - **N1 (precision).** The repair says "Over S_j the inertia is the subgroup of order m/gcd(α_j, m)". That is exact
     only at points lying on S_{j,i} alone. Where several S_{j,i} meet, the stabiliser is ⟨α_j : j ∈ J⟩, which is
     larger. Vanishing still holds, since the stabiliser contains a nontrivial subgroup. Not a gap.
3. **E_i is not a branch divisor.** VALID, CITED. Schoen p. 15: "The exceptional divisor for each blow up ρ_ℓ has
   multiplicity α_{2ℓ−1} + α_{2ℓ} = m ... because (α_1, ..., α_{2r}) is a simple 2r-tuple". No other S_{j,i−1}
   contains K_{i−1}, because the intersections are transverse (p. 14).
4. **The local system L.** VALID. Facts 2 and 3 give (β_{i*}C)_χ|E_i = j_!L. The monodromy is χ(±α_j), depending on
   orientation convention (**N2**, immaterial), and it is ≠ 1 (check 4). The earlier exceptional divisors E_t (t < i)
   have exponent m, so L extends across them.
5. **Two disjoint sections and whole fibres.** VALID, CITED.
   - Blowing up the transverse intersection of two smooth divisors separates them.
   - Schoen p. 19: "The two disjoint sections of the P^1-bundle ρ_i|_{E_i}: E_i → K_{i−1} given by E_i ∩ S_{2i−1,i}
     and E_i ∩ S_{2i,i}"; also "R = (ρ_i|_{E_i})^{-1}(ℛ)", i.e. the other S_{j,i} meet E_i in whole fibres.
   - This is independent of m and gives the dichotomy Π_k ⊂ S_{j,i} or Π_k ∩ S_{j,i} = ∅.
6. **Proper base change and H^*_c(C^×, L) = 0.** VALID. The Euler characteristic is 0, H^0_c = 0, and H^2_c is dual
   to the invariants. Proper base change for the P^1-bundle p gives Rp_*(j_!L) = 0.

**Further notes.**
- **N3 (UNVERIFIED count).** "All 51 suppliers have m ∈ {3, 6, 12, 15}. Of them, 6 are unramified ... 45 are
  ramified" cannot be checked here because Table 1 is not in the packet. The packet does say "Six rows of Table 1 are
  unramified", which is consistent. Suppliers with m = 3 are already covered by Schoen's printed argument; applying
  Lemma 4.3 to them too is harmless.
- **Applicability to suppliers needs no new hypothesis.** Definition 4.1 (m ≥ 3) plus "admissible" (h > 0, α
  simple, h = 2q − 2 + s; Schoen Lemma 1.5) supplies Schoen's hypotheses and m > 2 for Corollary 3.1.
- The repair's open item, "It does not decide whether Schoen 1988 handles composite m somewhere other than Sublemma
  2.9", is answered in §3: he does not.

### 4.2 R-5.1(a)

- **Defect (a) is confirmed.** In the fetched FGP text, §§2-3 contain T_g^G ≅ T_{0,r} and the cotangent
  identification. They do not contain the statement that the codifferential is the multiplication map.
- **Step 1 (tangent space and Serre duality).** VALID.
  - h^0(O(9)) = 10 (check 5).
  - The Mohajer sentence is quoted correctly. Mohajer writes "≅" for what is Serre duality, and the repair correctly
    reads it as the cotangent space.
  - The middle equality H^1(P^1, T(−B)) = H^1(C, T_C)^G is uncited in the repair. It is supported by FGP §2.3
    (T_g^G ≅ T_{0,r}).
  - H^0(P^1, K^2(B)) = H^0(C, K_C^{⊗2})^G is also stated without proof. I checked it directly: an invariant quadratic
    differential pulled back along z = w^e, e ≥ 2, is holomorphic iff it has at most a simple pole downstairs.
- **Step 2 (Torelli codifferential).** VALID, CITED.
  - The Ghigi quote is verbatim (p. 3, §2.1). It sits in a paragraph that begins "If C is a non-hyperelliptic
    curve". The transpose-equals-multiplication identity is the dual of the cup-product formula and does not need that
    hypothesis.
  - **Citation slip.** The Frediani quote is verbatim, but in arXiv:2105.07947v2 it appears in **§1 (p. 3) and §4
    (p. 11)**, not "§2". §2 is "Abelian covers of P^1". This is a repairable citation fix and has no mathematical
    effect.
- **Step 3 (the ρ-factor).** VALID.
  - M_ρ^{1,0} = Hom_G(ρ, H^{1,0}) = D_ρ.
  - The G-invariant polarisation pairs the ρ- and ρ̄-isotypic parts (ρ^∨ ≅ ρ̄) and is zero on H^{1,0} × H^{1,0}. So
    M_ρ^{0,1} ≅ D_ρ̄^∨, and T H_3 = D_ρ^∨ ⊗ D_ρ̄^∨ with dim H_3 = 9.
  - (ρ ⊗ ρ̄)^G is one-dimensional. COMPUTED: ⟨χχ̄, 1⟩ = 1.
  - **Implicit premise.** The block (ρ⊗D_ρ)·(ρ̄⊗D_ρ̄) ⊂ S^2H^0(K_C) is a tensor product, and not S^2 of one block, only
    because ρ ≇ ρ̄. That holds: a reflection in R_1 has trace 3+ω, which is non-real (COMPUTED on 2.U4(2) × C_3). The
    repair should state it.
  - **Wording.** "restriction ... to the summand ... followed by projection to G-invariants" is loose. The cotangent
    space of H_3 is the 9-dimensional invariant part D_ρ ⊗ D_ρ̄ (as the repair itself says), not the whole summand.
    Because the averaging projector commutes with m, the two readings give the same rank, so the statement "equals μ_C
    up to a nonzero constant" holds.
  - **UNVERIFIED.** "By Lemma 3.3, H^1(A_ρ(C), C) = M_ρ ⊕ M_ρ̄" relies on a preprint lemma that is not in the
    packet. It is consistent with §3.1 and Lemma 3.6 (dimension 12 = 2·6, Hodge numbers (3,3)).
  - **Griffiths is not load-bearing.** The repair marks it UNVERIFIED. The same reduction follows from Ghigi's dual
    statement together with the decomposition of the G-fixed Siegel locus (FGP, proof of Thm 3.9), both CITED.
- **Step 4 (submersion).** VALID. The map goes from dimension 10 to dimension 9, and rk μ = 9 means the
  codifferential is injective, so the differential is surjective.

### 4.3 R-5.1(b)

- **Defect (b) is confirmed.** Lower semicontinuity alone gives only an analytic open set.
- **Step 1 (the bundles).** VALID.
  - Marking a point is necessary: the centre of G has order 6 (COMPUTED), so by Romagny-Wewers the unpointed space is
    only coarse ("the group of automorphisms of the pair ... is the center of G"; Cor. 2.2).
  - Kanev 2205.06020, Thm 3.20 and Thm 5.5, gives the fine pointed Hurwitz variety with a universal family of pointed
    G-covers, for **arbitrary** G. The repair's self-declared UNVERIFIED item is therefore now CITED.
  - S′_∞ → S_∞ is finite étale. Tuples are not taken modulo conjugation, and Ψ_{r,G} is finite étale (Romagny-Wewers
    §1.2). Ordered branch points are a finite étale base change.
  - f_*ω and f_*ω^{⊗2} are locally free, since h^0 is constant (g ≥ 2).
  - D_ρ and D_ρ̄ are images of algebraic projectors with constant rank 3, so they are locally free.
  - μ is algebraic.
- **Step 2 (degeneracy locus).** VALID. Z′ is cut out by the 9×9 minors.
  - Its image under the finite map is closed.
  - Z_∞ equals that image, using two implicit but true facts: rk μ does not depend on the marked point, and
    S′_∞ → S_∞ is surjective.
- **Step 3 (gluing).** VALID. rk μ_C is intrinsic and the open sets S_t cover S.
- **Step 4 (conclusion).** VALID. S is a connected component of a variety that is finite étale over the smooth
  configuration space, so S is smooth and therefore irreducible (preprint §3.1). A nonempty Zariski-open subset of S
  is then dense.
- **Still UNVERIFIED citations:** Fried-Völklein 1991, which is superseded here by Kanev and Romagny-Wewers, and
  Griffiths, which is not load-bearing. Neither affects the validity of (b).

## 5. Overall verdict and confidence

- **R-4.2: VALID.** It closes the Lemma 4.2 gap for all ramified admissible suppliers and every m, and it introduces
  no new gap.
- **R-5.1(a): VALID.** It closes the citation and derivation gap. Fix the Frediani section number (§1/§4, not §2) and
  state ρ ≇ ρ̄ explicitly. No new gap.
- **R-5.1(b): VALID.** It closes the Zariski-open gap. Its pointed-Hurwitz-space citation can now be upgraded from
  UNVERIFIED to CITED (Kanev Thm 3.20/5.5; Romagny-Wewers Cor. 2.2). No new gap.

With these repairs, algebraicity of W_{F_χ}(P_χ) holds for every admissible supplier (H′, χ) and every C ∈ Hur, under
the preprint's hypotheses, conditional on Lemma 4.3 as written (checked here) and on the facts not available in the
packet (Table 1, Lemma 3.3).

**Schoen (1988).** Composite m lies within the stated scope of Theorem 2.0. The proof of Lemma 2.8 (the p. 18 choice of
p and the p. 19 display) covers only prime m. Composite m is not treated anywhere else in the paper or in the 1998
Addendum. This is a genuine, repairable gap in the proof only; the statement is true for all m by the Lemma 4.3
argument. Schoen's own applications (Theorem 3.2 and the Addendum) have m = 3 and r = 0, so they never use Lemma 2.8
and are unaffected.

**Confidence:** overall 0.85. By item: Schoen finding 0.95; R-4.2 0.9; R-5.1(a) 0.85; R-5.1(b) 0.85.

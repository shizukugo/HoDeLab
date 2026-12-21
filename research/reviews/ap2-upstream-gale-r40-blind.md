# AP2 blind referee report — upstream Gale (Lemmas 3.1–3.4) and rStation 40 v4 (§2, §8.2) at M = 2

- Packet: `/tmp/ap-packets/p2-upstream-gale-r40.md`, 1109 lines, sha256 recomputed by me:
  `48c2af7d75816fc052c172ef6f4f419f37f87aebce5212c186183c1e2a6b34c4`
- Isolation: I read only the packet. I opened no other HoDeLab file and wrote only this one. I ran no git commands, fetched nothing from the web, and did not read any prior review. Accidental exposure: none.
- Scratch: `/tmp/ap-rev-2/chk.py` (sha256 `1f81e58028adb8119fd43b58c8229c863f3af7f2f0ba5374640714a1ff8ad235`). Command: `python3 chk.py` (sympy and `fractions`, exact arithmetic only). Runtime: 0.22 s real. Output:
  `SK identity n=2,3,4 residual: 0`; `m|Ma check: True`; `M=2 cyclic balance h10=n/2: ok`.
- Scope disclaimer: nothing in this report, or in the audited items, proves the Hodge conjecture. The items concern supply or algebraicity of specific determinant lines and classes.

## Verdict table

| Item | Verdict | Conf. | Load-bearing at M = 2 for [P2-C]? |
|---|---|---|---|
| Companion 2.1(i), closure clauses | VALID as used (elementary; [18] is unavailable, see UNVERIFIED) | 0.85 | Yes, but only composition/external product/conjugation of rational correspondences |
| Companion 2.1(i), "Hodge class in supplied ⇒ algebraic" (rests on CM-HC [17]) | UNVERIFIED-UPSTREAM | – | **No** (Lemma 3.4 says explicitly it is not used; at M = 2 the sources are points anyway) |
| Companion 2.1(ii)–(iv), 2.2, 2.3 | UNVERIFIED-UPSTREAM | – | No (used only for r40 Cor H / Gale tensor theorems, not for supply) |
| Gale Lemma 3.1 (finite quotient) | VALID | 0.95 | Yes |
| Gale Lemma 3.2 (bundle/blowup supply) | VALID | 0.92 | Projective-bundle part: yes. Blowup part: no (only feeds Prop 3.3) |
| Gale Prop 3.3 (Fermat supply) | VALID | 0.88 | No. At n = M = 2, F_2^1 is a conic, Jac(F_2^1) is a point, and smooth-quadric cohomology is classically algebraic |
| Gale Lemma 3.4 (faithful cyclic determinants) | VALID | 0.85 | Yes: (3.1)–(3.8), Kummer (3.9), the Y-construction pattern, normality lifting, Deligne 8.2.5, return correspondence (3.13) |
| r40 §2 (algebraic realizations) | GAP (repairable): Chevalley–Weil/balance paragraph is false for ramified covers. The rest is VALID | 0.85 | Projector/exterior/pairing algebra: yes. Balance paragraph: no |
| r40 §8.2 (proof of Thm G) | VALID (minor repairable imprecision on E) | 0.82 | Brauer-cancellation skeleton: yes. Source choice B_G: no (replaced by 66 Lemma 2.1). CM-HC [11]: no |
| Hypothesis match with [P2-C] 66 Lemma 2.1 / §2.2 at M = 2 | VALID (66 modifies Lemma 3.4; it does not invoke it verbatim, and the modification checks out) | 0.8 | — |

## Detailed findings

### Companion results 2.1–2.3 (cite unavailable companion [18])
Every one of these is stated with "Their proofs belong to the companion paper [18, Section 2]", and [18] is not in the packet. They are UNVERIFIED-UPSTREAM. Below is the exact extent to which each is used.

- **2.1(i), closure** ("CM supply is preserved by external products, permutations, cup products, rational algebraic correspondences, k-linear combinations … and scalar conjugation"). Lemma 3.2 relies on it ("Companion results 2.1(i) prove both supply assertions"). So does Lemma 3.4: "We use only the closure assertions of Companion results 2.1(i), not the Hodge-class conclusion". Given the definition of C^d(X) as a sum of images of Γ_*, these follow from composing correspondences (standard Fulton intersection theory, Ch. 16). I regard them as re-derivable. Confidence 0.85.
- **2.1(i), Hodge-class clause** ("Every rational Hodge class in a CM-supplied subspace is algebraic"). This depends on CM-HC [17, Theorem 1.1] (packet: "The CM Hodge theorem … [17, Theorem 1.1 and Lemma 2.3]"). It is **not used** in Lemmas 3.1–3.4 or Prop 3.3. It is also not used in r40 Theorem G: "[11] … is not an input to Theorem G". It is used only in r40 Corollary H ("Using the additional global CM Hodge conjecture theorem [11, Theorem 1.1]").
- **2.1(ii)–(iv), 2.2 (saturated criterion), 2.3 (transfer)** are not used in any audited supply proof. 2.2 = [12, Thm 2.5] enters r40 only in Corollary H.

### Gale Lemma 3.1 — VALID (0.95)
I checked the proof line by line:
- "fibers of q are finite … R^j q_*Q = 0 for j>0" holds.
- "(q_*Q)^G = Q" holds.
- "Averaging makes invariants exact" holds in characteristic 0.
- Purity holds because H^i(V/G) injects into the pure H^i(V).

This is the standard transfer result (Grothendieck). Note that the quotient V/G exists as a projective variety because V is projective.

### Gale Lemma 3.2 — VALID (0.92)
- The projective-bundle formula (Leray–Hirsch) is standard.
- The blowup formula with the range i = 1..c−1 and shift 2i is correct, and it matches the standard form (e.g. Voisin, Hodge Theory I, Thm 7.31).
- The sign "j^*j_*η = −ξη" is correct, since N_{E} = O_E(−1).
- Every map in the formula is algebraic (pullback, pushforward, cup with ξ).

The supply conclusion needs only the closure clause above. At M = 2 only the projective-bundle half is needed: Y in (3.10)/(2.4) is a projective bundle over a smooth quadric. The blowup half feeds only the Shioda–Katsura induction inside Prop 3.3.

### Gale Prop 3.3 — VALID (0.88)
- **Curve case.** χ-local system on P^1 with r active points has Euler characteristic 2−r, so dim H^1_χ = r−2 ≤ 1. Multiplicity one makes the centralizer a torus, so Jac(F^1_n) is CM. This is classical (Weil, Shioda–Katsura).
- **(3.2) identity.** I verified it exactly for (a,b) = (1,2), n = 2,3,4: Σ(image)^n = y_{b+1}^n F_a(x) − x_{a+1}^n F_b(y) with ε^n = −1, and the residual is 0.
- **Base locus.** If y_{b+1} ≠ 0, then x_0 = … = x_a = 0, which forces x_{a+1} = 0. So the base locus is {x_{a+1} = y_{b+1} = 0}, as claimed. The local units show the base ideal is (x_{a+1}, y_{b+1}). Blowing up this smooth codimension-2 centre resolves the map.
- **Rest of the argument.** Dimensions agree, f_*f^* = e·id, and the induction is correct.
- **At M = 2.** The statement is trivially true without this proof. F_2^{a} is a smooth quadric, and its cohomology is spanned by hyperplane powers and, in even dimension, the two ruling classes, all algebraic. Jac(F_2^1) = Jac(P^1) is a point. So Prop 3.3 and Shioda–Katsura [21] (Gale; [7] in 66) are **not load-bearing at M = 2**.

### Gale Lemma 3.4 — VALID (0.85)
Checks, keyed to the packet text:
- **(3.3) n = 2g+r−2.** "χ is faithful on each nontrivial inertia group", so every branch point is active. r ≠ 1 by the product relation. The cases n = 0 are exactly (g,r) = (0,2) and (1,0). Correct.
- **(3.5) Q^*H^n(Z)_χ = D(V_χ).** Taking δ in a single slot forces the χ-isotypic H^1 in each slot. S_n-invariance with the Koszul sign gives ordinary antisymmetry, and Λ^n of an n-dimensional space is a line. Correct.
- **L is extension by zero.** The stabilizer contains the inertia in that coordinate, and χ is nontrivial on it, so the χ-part of the permutation representation vanishes. The free-action argument along the diagonals is correct.
- **Branched case, L ≠ L_0.**
  - h^1(L) = 0 because deg L = n > 2g−2 (r > 0).
  - The cokernel of (3.6) is dual to H^0 of a nontrivial degree-0 bundle, which vanishes.
  - The kernel has dimension h^0(L(−D)) = g−1.
  - So |L| ∩ U ≅ A^{g−1} × (C^×)^{r−1}.
  - The transverse-disk/Weierstrass argument gives a nontrivial circle monodromy, so H_c^* = 0.
  - The Leray/proper base change step to (3.8) is correct.
- **(3.9) Kummer.** f has m-divisible valuation off the hyperplanes, deg div = 0, and Pic(P) = Z is torsion-free. Correct.
- **(3.10) Y.** A point of Y is a line in G_0 ⊕ s_m(u), so the map is tautological. dim Y = (r−2)+g = dim|L_0|. The pullback of ℓ_i/ℓ_1 is (u_i/u_1)^m. The lifts extend because Y is normal and T is finite over |L_0|. Correct.
- **Unramified case.** h^0(L) = g−1 for L ≠ K_B of degree 2g−2. The Chern-power trivialization of R^{2j}u_*k for j ≤ g−2 is correct. The skyscraper R^{2g−2} sits at K_B. H^*(torus, E) = 0 for nontrivial E. Correct.
- **Detection (3.12).** This is Deligne, Hodge III, Prop. 8.2.5 (Publ. IHÉS 44, 1974). Its statement (ker = W_{n−1} for a proper surjection from a smooth proper variety) matches my recollection; I did not fetch it.
- **Return correspondence.** Degrees: 2d−n = r−2 in the branched case and 0 in the unramified case. Γ ∈ CH^n(Y_0 × X). The projection formula in (3.13) uses Q∘l = p∘h.
- **ρ^{-1}-projector and conjugation.** The ρ^{-1}-projector argument is correct, because the integration pairing pairs ρ only with ρ^{-1}. Conjugation then returns χ.

I found no gap. Two minor notational points, neither a gap:
- (3.13) writes Γ^*β where Γ_*β is meant.
- Here D(V) is realized in H^n(C^n), which agrees with the "separate tensor slots" convention.

### r40 §2 — GAP (repairable, not load-bearing for Theorem G) (0.85)
**Valid parts:**
- E[G] acts algebraically.
- The matrix projectors, exterior powers via tensor powers and Koszul-signed permutation projectors, and the direct-sum determinant formula are all correct.
- The polarization pairing M_ρ ↔ M_{ρ*} and its inverse are algebraic. For curve powers this already follows from the Künneth components of the diagonal of a curve; Lieberman [13] is not needed.

**Gap.** The paragraph "Chevalley–Weil gives H^{1,0}(Y) ≃ C ⊕ C[G]^{g−1}. Consequently dim T(R)^{1,0} = dim T(R)^{0,1} = (g−1)dim R + dim R^G. Every D(R) therefore has … Hodge type (a,a)" is the **étale** Chevalley–Weil formula.
- Theorem G is stated for "any connected finite G-cover … There is no … branch-inversion, balance … hypothesis".
- For ramified covers the displayed formula is false. A cyclic cover with χ(γ_j) = ζ_3 gives unbalanced D(V_χ), as the paper itself concedes: "An unbalanced determinant line is not itself a Hodge class".
- **Repair:** restrict the paragraph to étale covers, or replace it with the ramified Chevalley–Weil formula and drop "Every D(R) … type (a,a)".
- **Load-bearing?** No. §8.2 never uses balance. Its Tate twist in (8.6) comes only from the pairing weight.
- **At M = 2 the conclusion happens to be true.** Every inertia generator is an involution with eigenvalues ±1, so h^{1,0}_ρ = (g−1)dim ρ + ½Σ_j N_j(ρ) + δ_{ρ=1} = h^{1,0}_{ρ*} = h^{0,1}_ρ, where N_j is the multiplicity of −1. I checked the cyclic specialization h^{1,0} = n/2 exactly with fractions for g ≤ 3 and even r ≤ 8.

### r40 §8.2 / Theorem G — VALID (0.82)
- **(8.4) intermediate cover.** It is connected because Y is connected, and its group is im θ.
- **Frobenius reciprocity.** Hom_G(Ind_H^G θ, H^1(Y)) = Hom_H(θ, H^1(Y)). Since θ is trivial on ker θ, this equals H^1(Y/ker θ)_θ by Lemma 3.1, and θ is faithful on H/ker θ. Correct.
- **Gale Lemma 3.4 applies.** Its hypotheses ("connected cyclic cover of smooth connected projective complex curves", χ faithful) hold. The order of θ divides exp(G), so the source is J(F_m) with m | N.
- **Brauer cancellation.**
  - Integral Brauer induction (Serre, *Linear Representations*, §10, Thm 20) gives an actual isomorphism R_+ ≃ ρ ⊕ R_−, hence T(R_+) ≃ T(ρ) ⊕ T(R_−).
  - R_−^∨ is again a sum of induced linear characters, so D(R_−^∨) is supplied.
  - The contraction (8.6) between one-dimensional, perfectly paired spaces is nonzero.
  - No root extraction or division occurs.
- **Minor imprecision (repairable, P3).** "cyclotomic splitting field" must contain μ_{exp G}, so that the θ_i and Ind θ_i are defined over E. The proof partly covers this with "a finite splitting extension of E". Fix: take E ⊇ Q(μ_N).
- **"as in Section 4".** Section 4 is not in the packet. The step it refers to (splitting positive and negative Brauer coefficients) is elementary, so this does not affect the verdict.
- **CM-HC [11] is not used** in Theorem G. The packet says "This proves Theorem G without any global CM-HC input", and I confirm that no step invokes it.

## Hypothesis match with [P2-C] at M = 2

1. **66 Lemma 2.1 is a modification of Gale Lemma 3.4, not a verbatim invocation.** It reuses (3.3)–(3.8) verbatim. These steps are independent of M (66: "they do not use M"); confirmed.
2. **The new step (2.3)** needs: Kummer monodromy at H_j is ζ_m^{a_j}, of order m/gcd(m,a_j). The transverse disk in |K_B(D)| identifies this with χ(γ_j), whose order equals the inertia order because χ is faithful; that order divides M. Hence m | M a_j.
   - I checked the arithmetic implication exhaustively for m ≤ 60 and M ≤ 12: True.
   - The disk argument needs a generic point of H_j lying off the other H_k. This holds because the hyperplanes are distinct for r ≥ 3, which is the stated range.
   - Then (u_j/u_1)^{M a_j} is an m-th power, so the torsor splits over Y. VALID (0.8).
3. **At M = 2:**
   - Every faithful χ has χ(γ_j) = −1, so r is even (the product relation gives (−1)^r = 1).
   - s_2 maps a smooth quadric F_2^{r−2} onto P(R), and Y is a projective bundle over that quadric.
   - The r = 2 and r = 0 cases use points.
   - Hence every source cohomology is algebraic, and "powers of J(F_2)" means powers of a point. The conclusion is that each D(V_χ), and through §2.2 each D(ρ), lies in the k-span of algebraic cycle classes.
   - This is consistent with the balance computation above: those lines are of type (a,a).
4. **66 §2.2.**
   - The inertia of Y/ker θ → Y/H is θ(H ∩ Stab(y)), whose order divides |Stab(y)|, which divides M. Correct.
   - Unramified intermediate covers with |im θ| > 2 fall under the r = 0 case and use points. Correct.
   - The Brauer cancellation is r40 §8.2 verbatim. Correct.
5. **Load-bearing at M = 2:**
   - Lemma 3.1.
   - Lemma 3.2 (projective-bundle half).
   - Lemma 3.4 steps (3.3)–(3.9), the lifting, (3.12)/Deligne 8.2.5, and (3.13).
   - Companion 2.1(i) closure clauses (elementary).
   - r40 §2 projector/pairing algebra and §8.2 cancellation.
6. **Not load-bearing at M = 2:**
   - CM-HC (Gale [17] / r40 [11]).
   - The Hodge-class clause of 2.1(i).
   - Companion 2.1(ii)–(iv), 2.2, 2.3.
   - Prop 3.3's Shioda–Katsura proof and the blowup half of Lemma 3.2.
   - The CM property of Jac(F_m), which is a point when m = 2.
   - r40's B_G source choice.
   - r40 §2's balance paragraph.

## UNVERIFIED-UPSTREAM (exact statements relied on)
- **[18, Lemma 2.1] closure:** "CM supply is preserved by external products, permutations, cup products, rational algebraic correspondences, k-linear combinations … and scalar conjugation." It is used, but it is re-derivable from the definition of C^d by composing correspondences.
- **[17, Thm 1.1] / r40 [11, Thm 1.1] CM-HC:** "rational HC for every finite product and power of CM abelian varieties." Not used at M = 2 or in Theorem G.
- **[18, Thm 2.5] = r40 [12, Thm 2.5] saturated criterion:** not used in the audited supply results. It is used in Cor H only.
- **Published references, recalled and not fetched:**
  - Deligne, Hodge III, Prop 8.2.5. This one is load-bearing.
  - Serre, LRFG §10 (integral Brauer induction).
  - Lieberman 1968.
  - Shioda–Katsura (not load-bearing at M = 2).

## Required repairs
1. **r40 §2:** restrict the Chevalley–Weil/balance paragraph to étale covers, or use the ramified formula. Delete "Every D(R) therefore has … type (a,a)" for general branching. (Repairable; P2.)
2. **r40 Theorem G:** require E ⊇ Q(μ_{exp G}). (P3.)
3. **Optional, for the M = 2 downstream:** cite the classical algebraicity of quadric cohomology in place of Prop 3.3/Shioda–Katsura, and record that no CM input at all is used.

## Overall verdict
Gale Lemmas 3.1, 3.2, Prop 3.3 and Lemma 3.4 are VALID; I found no gap. r40 Theorem G (§8.2) is VALID. r40 §2 contains a false but non-load-bearing balance claim for ramified covers (GAP, repairable).

The use in 66 Lemma 2.1 and §2.2 at M = 2 is hypothesis-consistent. At M = 2 it rests on no CM-HC input and on no unavailable-companion content beyond elementary closure. Overall confidence 0.8.

## Undecided
- Companion [18] is unavailable, so I could not verify the precise wording of the closure lemma. I judged it re-derivable but did not check it against the source.
- I did not fetch Deligne 8.2.5; my check of its statement is from memory.
- r40 §4 and §6 are not in the packet.
- Whether D(ρ) at M = 2 is actually *nonzero algebraic* on the intended placement in 66's downstream use is outside this packet.
- 66 Lemma 2.1 for r ≥ 3 with M ∤ m relies on the transverse-disk identification inside |K_B(D)|. I accept it (0.8), but it is new text, not upstream.

# AJ-1 · Repairs for Severn G34 (hexagon:2610.00387v2 = v1.5): Lemma 4.3 scope and the §10 Poincaré-duality line

**Status: proposed repairs. Not reviewed yet; do not cite them as established.** Notation follows the preprint: K = Q(√−3) (§10 works for any imaginary quadratic K); G = G₃₄; a supplier is (H′, χ), with χ of order m, giving the cyclic cover C′ = C/ker χ → C/H′ with s branch points and exponents α_j; ι and ῑ are the two embeddings of K in C.

---

## R-G34-4.3 · Lemma 4.3 (Schoen) for every admissible supplier

### The defect
The proof of Lemma 4.3 quotes Schoen's Theorem 2.0 and Corollary 3.1 [Schoen 1988, §2] and ends:

> "When every exponent is m/2 and 4 | m, one step of Schoen's proof is replaced by Lemma 4.4 below."

The paragraph before Lemma 4.4 then describes Schoen's nonvanishing step (his Lemma 2.8) as proved by "choosing a prime p | m such that the Z/p-quotient of C′ → X is ramified over b_{2i−1}" (Sublemma 2.9), "When every exponent equals m/2 and 4 | m, no such prime exists."

Schoen's Lemma 2.8 needs

> (∗) no primitive character of Z/m occurs in H*(F_i, C), for 1 ≤ i ≤ r.

His printed proof (Sublemma 2.9 and the display after it, p. 19) gives

  H*(F_i, C)^{Z/m} ≃ H*(E_i, C) ≃ H*(F̄_i, C) ≃ H*(F_i, C)^{Z/(m/p)},

with F̄_i the quotient by the subgroup of order m/p. This identifies the Z/m-invariants with the invariants of the subgroup of order m/p, so it shows only that no nontrivial character of order dividing p occurs. A primitive character of Z/m is trivial on that subgroup only if m/p = 1. **So the printed argument proves (∗) only for prime m.**

In G₃₄ every local monodromy is an involution, so every branch exponent of every supplier is m/2 and m is even. Ramified admissible suppliers with composite m and 4 ∤ m occur, for example m = 6 with exponent 3. For these the text relies on Sublemma 2.9 with p = 2, which does not give (∗) for the primitive characters of order 6.

### The repair
In the proof of Lemma 4.3, replace the last sentence by:

> For every admissible supplier with s > 0, i.e. r ≥ 1, statement (∗) for every i ≤ r is supplied by Lemma 4.4, in place of Schoen's Sublemma 2.9; the rest of Schoen's proof of Theorem 2.0, and his Corollary 3.1, apply verbatim. For s = 0 (r = 0) there are no blow-ups, Schoen's Lemma 2.8 is not used, and nonvanishing is the unramified case treated directly in his §2.

In the paragraph before Lemma 4.4, replace "and 4 | m occurs … For such covers one step of Schoen's proof needs a replacement" by:

> Schoen's printed proof of his Lemma 2.8 (Sublemma 2.9) excludes only characters of order p and is complete only for prime m; for every ramified supplier we use the following replacement.

Lemma 4.4 itself needs no change except its title. It is already stated "for every i ≤ r and every primitive character χ of Z/m", and its last clause ("in particular they hold when every exponent is m/2 and 4 | m") becomes a special case.

### Why Lemma 4.4 applies to every ramified admissible supplier
Its proof uses only the following facts. Each holds for every ramified admissible supplier, for every m.
1. **β_i is finite.** So H*(F_i, C)_χ = H*(E_i, (β_{i*}C)_χ|_{E_i}).
2. **Inertia kills the χ-part.** The stalk of β_{i*}C is the permutation module on the fibre. Its χ-part vanishes wherever the stabilizer contains nontrivial inertia, because a primitive χ is faithful. Along S_j the inertia has order m/gcd(α_j, m) ≥ 2 at points of S_j on no other branch divisor, and contains that subgroup elsewhere; it is nontrivial since α_j ≢ 0 (mod m). In G₃₄, α_j = m/2, so the inertia has order 2.
3. **E_i is not a branch divisor.** By Schoen's Lemma 2.5 its multiplicity is α_{2i−1} + α_{2i} ≡ 0 (mod m). This is simplicity, which holds for admissible suppliers after reordering.
4. **The local system L.** On E_i minus the strict transforms S_{j,i}, (β_{i*}C)_χ is a rank-one local system L whose monodromy around S_{j,i} is χ(α_j) ≠ 1. In G₃₄, χ(m/2) = −1.
5. **Geometry of E_i.** E_i is a P¹-bundle over K_{i−1}. S_{2i−1,i} and S_{2i,i} meet E_i in two disjoint sections; every other S_{j,i} meets E_i in a union of whole fibres [Schoen 1988, §2]. This is independent of m.
6. **Vanishing.** Proper base change together with H*_c(C^×, L′) = 0 for a rank-one L′ with nontrivial monodromy gives Rp_*(j_!L) = 0, hence (∗).

### Consequences
Lemma 4.3 holds for every admissible supplier and every C ∈ Hur, as stated. Corollary 4.7, both routes to condition (L) (Theorem 5.1 and the explicit identity of Remark 9.2), and Theorem A are unaffected in statement. In the 84-row identity every ramified row has all exponents equal to m/2, so the repaired Lemma 4.3 covers every row.

---

## R-G34-10 · Proposition 10.2: the Poincaré-duality line

### The defect
The proof of Proposition 10.2 ("The pairings on Y_j") says:

> "So w_j ∪ w_j, on which a acts by ι(a)⁴, vanishes (take a with ι(a)² ∉ R), and by Poincaré duality ε_j = ∫_{Y_j} w_j ∪ w̄_j ≠ 0."

Poincaré duality says the cup-product pairing on H²(Y_j, C), a 6-dimensional space, is nondegenerate. From w_j ∪ w_j = 0 alone it follows only that w_j pairs nontrivially with *some* class in H². To conclude ∫ w_j ∪ w̄_j ≠ 0, one also needs w_j to pair trivially with the rest of H² apart from the line of w̄_j. The text does not show this.

### The repair
Insert, before "and by Poincaré duality":

> Decompose H¹(Y_j, C) = L_ι ⊕ L_ῑ into the eigenspaces where a ∈ O_K acts by ι(a) and ῑ(a); each is 2-dimensional (one line from E, one from Ē). Then H²(Y_j, C) = ∧²L_ι ⊕ (L_ι ⊗ L_ῑ) ⊕ ∧²L_ῑ, with eigenvalues ι(a)², ι(a)ῑ(a) = Nm(a) and ῑ(a)². The first summand is the line of w_j and the last that of w̄_j. The cup product is equivariant, and a acts on H⁴(Y_j) by deg a = Nm(a)² = ι(a)²ῑ(a)². Hence ∫ u ∪ v = 0 for eigenvectors u, v with eigenvalues λ, μ unless λμ = ι(a)²ῑ(a)² for all a ∈ O_K. For u = w_j this rules out:
> - v = w_j: ι(a)⁴ ≠ ι(a)²ῑ(a)² as soon as ι(a)² ≠ ῑ(a)², i.e. a² ∉ Q;
> - v in the 4-dimensional mixed part: ι(a)³ῑ(a) ≠ ι(a)²ῑ(a)² as soon as ι(a) ≠ ῑ(a), i.e. a ∉ Q.
>
> Taking a ∈ O_K with a² ∉ Q (for instance a = 1 + ω, a² = ω), w_j is orthogonal to every summand except the line of w̄_j. By Poincaré duality w_j ≠ 0 pairs nontrivially with some class, hence ε_j = ∫_{Y_j} w_j ∪ w̄_j ≠ 0.

The same orthogonality is what the next step ("The contraction") uses. There ∫_{Y_j} w_j ∪ y_j = ā_j ε_j for y_j = a_j w_j + ā_j w̄_j, since w_j ∪ w_j = 0. Likewise only the w_j ⊗ w̄_j-components contribute to pr_{A*}, which gives the stated formula for z.

### Consequences
Proposition 10.2 and the proof of Theorem B are unchanged in statement. The repair uses only the O_K-action on E × Ē by endomorphisms (E has CM by O_K), equivariance of cup product, and Poincaré duality.

## Sources
- C. Schoen, Compositio Math. 65 (1988) 3–32 (numdam PDF, sha256 `3794a85d…dc73`): Lemma 2.5 (p. 15), Lemma 2.8 and Sublemma 2.9 (pp. 18–19), the §2 construction.
- The G34 text quoted above is from the author's LaTeX source v1.5 (sha256 `fc15af16…75ec`).

## Provenance (not part of the blind packet)
HEURISTIC — written by the AJ orchestrator on 2026-12-20, before any AJ sub-agent was spawned.
- **What it repairs:** the two GAPs found in AI by [ai1-g34-s4-s5-blind.md](../reviews/ai1-g34-s4-s5-blind.md) (Lemma 4.3 scope; m = 6 example) and [ai1-g34-s10-blind.md](../reviews/ai1-g34-s10-blind.md) (Poincaré-duality line).
- **Analogue:** R-G34-4.3 is the G34 analogue of G32 repair R-4.2 ([ah0-g32-repairs.md](ah0-g32-repairs.md)), which was blind-reviewed VALID in AH ([ah0-g32-repairs-schoen-blind.md](../reviews/ah0-g32-repairs-schoen-blind.md)).
- **Data:** the statement that every ramified row of the 84-row identity has all exponents m/2 is COMPUTED in [ai1-g34-84suppliers.md](ai1-g34-84suppliers.md).
- **Under review in AJ:** [aj1-g34-repairs-blind.md](../reviews/aj1-g34-repairs-blind.md).

---

## Errata appended after the AJ blind review (2026-12-20)
Source: [aj1-g34-repairs-blind.md](../reviews/aj1-g34-repairs-blind.md). It judged R-G34-4.3 and R-G34-10 VALID; each closes its gap and neither introduces a new one (confidence 0.88). The text above is unchanged; the following editorial corrections apply to it.
1. **R-G34-4.3, scope of the defect.** The defect is wider than stated above. Every ramified supplier in G₃₄ has all exponents m/2 with m even, m ≥ 4, hence m composite. So *no* ramified supplier is covered by Schoen's printed proof, not only those with 4 ∤ m. For exponent m/2, a prime with the required ramification exists only when m ≡ 2 (mod 4), and even then the printed display excludes only characters of order 2. The repair is unchanged: Lemma 4.4 for every ramified supplier.
2. **R-G34-4.3, labels and wording.**
   - The label (∗) is defined in this note but not in the preprint, so the replacement text should state (∗) explicitly.
   - The preprint's sentence "When every exponent equals m/2 and 4 | m, no such prime exists" should be replaced by the diagnosis above (item 1).
   - The spliced replacement leaves a comma splice and a duplicated "which we now give".
   - A suitable new title for Lemma 4.4 is "Schoen's Lemma 2.8 for every m".
3. **R-G34-4.3, the m = 6 example.** That a supplier with m = 6 and exponent 3 occurs in G₃₄ rests on data outside the reviewer's packet. It does not affect the verdict, because the repaired Lemma 4.3 covers every admissible supplier.
4. **R-G34-10, wording.** The sentence "The same orthogonality is what the next step uses" overstates the dependence. The contraction step needs only w_j ∪ w_j = 0, ε_j ≠ 0 and ε_j real; the new orthogonality is used only to prove ε_j ≠ 0. The reviewer's exact Q(ω) model of H*(E × Ē) gives ε = −3 in its normalization.

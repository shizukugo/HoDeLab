# M104 and M98-E · Fixed-field invariants and cubic-charge review

DihedralReview. The representation-theoretic verification concerns [M104](../proofs/vi-products.md) and [the arithmetic boundary](../proofs/vi-cubic-charge.md). It is separate from [the new realization argument](../proofs/vi-spare-line.md).

**M104 passes under its stated cyclic-realization hypothesis. The cubic-charge barrier also passes, with one field-notation correction.** No new geometric correspondence is implicitly assumed.

### M104

- The endomorphism argument is sound. Split a rational Hodge endomorphism into its $K$-linear and conjugate-linear parts using a trace-zero generator of $K$. A nonzero conjugate-linear part would be an isomorphism of $K$-simple structures with incompatible signatures. The remaining division algebra embeds through the unique antiholomorphic line, hence is a field.
- The derived-intertwiner descent works: the simultaneous intertwining equations for a rational basis of the derived algebra are linear over $F$. A complex solution at one embedding therefore gives a nonzero $F$-solution. The normalized central traces agree at **all** $F$-places by the determinant equations. Thus this is a Hodge map, contradicting nonisogeny.
- In the CM argument explicitly project the infinitesimal Hodge grading to the **center before Galois averaging**. Its embedding coordinates are normalized signature traces, hence algebraic; the non-CM traceless components need not be algebraic. The distinct quadratic-character argument then works exactly as written.
- The determinant types, crossed orientation and reflection signs are correct. The realization of $U$ after adjoining two positive lines uses precisely the Hermitian classification in [Schoen §7](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D00460E4E67FC245D3C2943B5758216E/S0010437X98000682a.pdf/addendum_to_hodge_classes_on_selfproducts_of_a_variety_with_an_automorphism.pdf#page=4).
- For full Hodge structures, write $\bar V\simeq V^\vee(-1)$ and contraction $V\otimes\bar V\to\mathbf Q(-1)$. The Hodge group ignores these twists. Each contraction is algebraic, concretely diagonal pullback followed by cup product with a complementary polarization power and pushforward. The integer determinant bookkeeping has no hidden parity obstruction.
- The varying-field example’s four norms and sign cancellation check out. Its obstruction is correctly limited to the proposed generators.

### Cubic-charge barrier

**Correct the alternative sextic field** to
$$
E^\dagger=F_0\bigl(\sqrt{-3\,\operatorname{disc}(F_0)}\bigr).
$$
The literal compositum $F_0K(\sqrt{\operatorname{disc}(F_0)})$ is the degree-twelve normal closure $M$, not a sextic field, and contains $E$. The intended $E^\dagger$ is fixed by a diagonal transposition/complex-conjugation subgroup.

The center argument otherwise works. Central Lie elements act through the endomorphism centers since they both commute with the Hodge group and commute with its endomorphism algebra. Their normalized traces give the stated simultaneous Galois module. The signed standard representation has nonzero-vector stabilizers of order at most two. A contributing additional center in the remaining five dimensions must consequently have degree six and arise from a CM threefold. The two possible signature directions are exactly $v_i,w_i$; the alternating-difference matrix implements the sign twist. The group-algebra isolation of $R$ on $B_1$ follows.

The generalized-Weil exclusion holds for ordinary top determinants over a **unital coefficient-field action**, including when its embedded $K$ differs from the central $K$-action. The cubic extension remains irreducible over $L$ unless $L$ contains a conjugate of $E$. Clarify that “abelian CM extensions” means abelian over $\mathbf Q$.

The ninefold equivalence is valid in both directions. The representative with the complementary conjugate pair has type $(2,2)$, and contraction with the [Schoen determinant](https://doi.org/10.1023/A:1000566205021) or its conjugate recovers the opposite tensor with the correct Tate twist. This establishes sharpness of the **source-dimension obstruction**, not algebraicity on the ninefold.

### Additional varying-field extension

There is a broader sufficient criterion than fixed $F$. For each CM factor take its quartic embedding set over $K$, partitioned into pairs over $F_i$. The determinant-zero center module is the two-dimensional kernel of the map from the permutation module on four embeddings to that on the two pairs. Its transitive permutation group is $C_4,V_4$, or $D_4$.

The same all-product proof works if:

1. each $D_4$ normal closure contributes at most two nonisogenous CM factors;
2. the two extra quadratic characters from each $V_4$ factor are pairwise distinct across factors and avoid the elliptic characters already present.

No extra condition is needed on $C_4$ factors. Indeed the $D_4$ module is faithful irreducible, and distinct pointed fields with that normal closure give distinct reflection-fixed lines, hence independent grading vectors for two copies. The $C_4$ modules split into faithful order-four characters, and equal normal closures would already identify the pointed fields. The $V_4$ assertion is ordinary character orthogonality. Different normal closures cannot share these faithful irreducible modules. The non-CM derived-factor independence persists because any diagonal identification survives Galois transport, forcing equality of the pure-versus-balanced event and therefore equality of the corresponding quadratic extension of $K$.

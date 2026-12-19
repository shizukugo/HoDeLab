# M98-D · Algebraic representatives for the alternating block

LiftAlternative, independent verification of FiveFano’s reduction. Here (3) refers to [the tensor classification](../reports/VI_CYCLIC_TRIPLES.md); the actual geometric construction is [the order-six support](../reports/VI_DIHEDRAL.md), not an assumed algebraicity of generalized Weil classes.

**M64 resolves residual case (3), including its all-CM specialization.** The reflection eigenvalue is indeed $-1$. There are two independent signs in the Shioda presentation, and both are needed.

### 1. Exact reflection calculation

Put
$$
X'=X(f,g,g),\qquad Y'=C_f\times C_g\times C_g\times D,
$$
and let $\Gamma$ be the closed graph of the Shioda map in M98 §1. The order-six rotation of the last two binary blocks lifts to
$$
(s_1,s_2,s_3)\longmapsto(s_1,\epsilon s_2,\epsilon^{-1}s_3)
$$
on $D$. The reflection lifts to the simultaneous swap of the two $C_g$'s and of $s_2,s_3$ on $D$. The graph is equivariant.

On the Fermat character lines $(2,2,2)$ and $(4,4,4)$, rotation is trivial and reflection acts by $-1$. Indeed the holomorphic line is represented by the plane residue with numerator $s_1s_2s_3$: the numerator and denominator are symmetric, whereas the projective volume form changes sign. The conjugate line has the same eigenvalue.

On the two curve $H^1$ factors, geometric interchange acts by **minus the ordinary tensor flip**, by graded commutativity. Consequently on the full four-factor tensor the two minus signs cancel:
$$
\boxed{\widehat\tau^*=\operatorname{flip}_{23},\qquad
\widehat r^*=1.}
$$
In particular, the ordinary alternating tensor, not the symmetric tensor, maps to $B_6$.

### 2. Recovering algebraicity upstairs

Let $T$ be any rational $G$-invariant Hodge tensor in the simultaneous $(2,2,2)$ character and conjugate, alternating in the repeated slots. Then
$$
\Gamma_*T\in B_6
$$
is algebraic by M64. On the product of punctured curves the finite étale quotient identity gives
$$
\Gamma^*\Gamma_*T=216T.
$$
After applying the algebraic $H^1$-projector on each curve this equality holds globally: all other degree-four Künneth terms contain an $H^2$ factor and restrict to zero, while restriction is injective on the fourfold $H^1$-tensor. Hence $T$ itself is algebraic.

This proves the stronger statement that **every rational Hodge tensor in the alternating part of the repeated triple-cover slots is algebraic**, without restrictions on their endomorphism fields.

### 3. Transfer to $X(f,g,h)$

In case (3), identify $W_h$ with $W_g=W$ by the $F$-linear Hodge isomorphism from M98 §4. This is an algebraic correspondence between the curves: extend by the rational Hodge projectors onto the summands, then use
$$
\operatorname{Hom}_{\rm HS}(H^1(C_g),H^1(C_h))
\cong
\operatorname{Hdg}^1(H^1(C_g)\otimes H^1(C_h))
$$
via polarization and Lefschetz $(1,1)$. The inverse on the specified summand is algebraic as well.

The separability idempotent for $F/K$ identifies $\bigwedge_F^2W$ with the equal-$F$-embedding, alternating summand of $W\otimes_KW$. It is algebraic, being built from endomorphisms and the flip. Thus every tensor in (3), transported to the repeated presentation, is alternating and algebraic by §2. Transporting back and applying the original Shioda graph gives the desired representatives on $X(f,g,h)$.

### 4. All-CM specialization: symmetric components also recovered

Here the common rank-four summand is a line over a quadratic extension $P/F$. After the identification of M98 §4, the relevant embedding pairs are the **two distinct embeddings of $P$ over the same embedding of $F$**.

Choose $0\ne a\in P$ of trace zero over $F$, and let $J$ act by $a$ in one repeated slot. On this off-diagonal summand, writing $s$ for ordinary flip, one has
$$
sJ=-Js,
$$
because the two embeddings take opposite values on $a$. Both $J$ and $J^{-1}$ are algebraic Hodge correspondences.

For an arbitrary rational Hodge tensor $T$ in this summand, write $T=T_-+T_+$ by flip parity. Then $T_-$ and $JT_+$ are alternating, hence algebraic by §2. Applying $J^{-1}$ recovers $T_+$. This avoids any assumption that a single embedding-orbit projector separates the two orders.

**Conclusion:** the biquadratic generalized Weil obstruction (3) disappears unconditionally for the separated sextics under consideration. The sole residual configuration in M98 is now (2), the complementary non-Galois sextic CM triple. The construction genuinely evades the ordinary Weil-class parity obstruction by using the geometric dihedral Chow projector and the additional Fermat reflection sign.

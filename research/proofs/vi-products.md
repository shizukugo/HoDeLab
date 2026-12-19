# M104 · Products over one biquadratic CM field

SurfaceDefect. The fourfold hypotheses are $K=\mathbf Q(\zeta_3)$, $F=KK'$, $K'$ another imaginary quadratic field, $F$-rank two with the two signatures $(2,0),(1,1)$ over a chosen embedding of $K$, and the indicated $K$-linear cyclic-family realization. The latter is a hypothesis here. The tensor construction uses [M98-D](vi-alternating-triples.md). The final varying-field obstruction is not needed in the fixed-field case.

[Independent representation audit](../reviews/phase6-abelian-products.md). This conditional version is retained to distinguish its input from the removal of the realization premise by [M106](vi-spare-line.md). Tensor contractions below are for the Hodge group, with Tate twists restored for the full Hodge structures: $\bar V\simeq V^\vee(-1)$ and the contraction has target $\mathbf Q(-1)$. It is induced by the polarization, hence algebraic.

**Yes. For a fixed biquadratic CM field $F=KK'$, the conclusion holds for arbitrary products of arbitrary powers of the indicated fourfolds, not just powers of one fourfold.** This includes their non-CM and CM members simultaneously. The only realization hypothesis needed below is that each relevant $K$-simple fourfold occurs up to $K$-linear isogeny in the cyclic sextic ball.

There is a useful simplification in the CM case: one need not classify the possible quartic Galois groups. Restriction to $\operatorname{Gal}(\overline{\mathbf Q}/F)$ supplies independent quadratic characters.

## 1. Statement and preliminary splitting

Let $B_1,\ldots,B_s$ be abelian fourfolds as in the question, for fixed $F$. Let $E_K,E_{K'}$ be the two CM elliptic curves. Then rational HC holds in all codimensions on
$$
\boxed{\prod_{i=1}^s B_i^{n_i}\times E_K^{a}\times E_{K'}^{b}}
$$
for arbitrary nonnegative exponents.

First consider $V=H^1(B)$. In its decomposition as a polarizable $K$-Hodge structure, only one simple summand can have an antiholomorphic direction at $\sigma$. All other summands are positive $K$-elliptic lines. The $F$-action preserves the two isotypic parts, so their $K$-ranks are even.

If $V$ is not $K$-simple, it therefore consists of two positive $K$-lines and an $F$-line of crossed CM type. The latter is induced from $K'$, so as an ordinary rational Hodge structure
$$
V\simeq H^1(E_K)^{\oplus2}\oplus H^1(E_{K'})^{\oplus2}.
$$
Absorb these factors into the elliptic powers.

For a $K$-simple $V$, the division algebra $\operatorname{End}_{K,\mathrm{HS}}V$ embeds in $\mathbf C$ through the unique antiholomorphic line at $\sigma$. It is a CM field, and is either $F$ or an octic CM extension $T/F$ of degree two. Moreover every rational Hodge endomorphism is $K$-linear: a nonzero conjugate-linear part would identify $V$ with its opposite $K$-structure, contradicting signatures $(3,1)$ and $(1,3)$. In particular these fourfolds are simple over $\mathbf Q$ as Hodge structures.

Retain one representative of each isogeny class. We may relabel the $F$-action by its nontrivial automorphism over $K$ so that, for every representative, its two blocks over $\sigma$ are
$$
V_{i,+}:(2,0),\qquad V_{i,-}:(1,1)
$$
in signature notation, with $+$ and $-$ referring to the two embeddings of $K'$. Denote the holomorphic elliptic lines by $k,l$, respectively.

## 2. The actual joint Hodge group

Include both elliptic curves temporarily, even if one exponent in the desired product is zero. Over $\mathbf C$, the connected Hodge group on the direct sum is exactly
$$
\boxed{
\left\{(u,v,(g_{i,+},g_{i,-})_i):
\begin{array}{l}
u,v\in\mathbf G_m,\quad g_{i,\pm}\in H_{i,\pm},\\
\det g_{i,+}=uv,\quad \det g_{i,-}=u/v
\end{array}\right\},
}
$$
where $H_{i,\pm}=\mathrm{GL}_2$ for a non-CM representative and the diagonal two-dimensional torus for a CM representative. The conjugate blocks are contragredient.

The determinant equations follow already from the Hodge types of the four conjugate tensors
$$
D_{i,+}=(\det V_{i,+})\bar k\bar l,\qquad
D_{i,-}=(\det V_{i,-})\bar k l
$$
and their conjugates. They span a rational Hodge space.

**Derived part.** For non-CM $V_i$, the two blocks are irreducible by the endomorphism centralizer. Their derived Lie images are $\mathfrak{sl}_2$. A diagonal identification between a pure and a balanced block is impossible: the traceless Hodge grading is zero in the former and nonzero in the latter. An identification between corresponding blocks of two different representatives would give a nonzero derived intertwiner. The intertwining equations descend over $F$; the matching central Hodge traces then make the descended map a Hodge map. This contradicts the choice of distinct isogeny classes. Thus the derived group is the full product of the indicated $\mathrm{SL}_2$'s.

**CM part.** For every octic $T_i$, let $\alpha_i$ be its distinguished antiholomorphic embedding over $\sigma$, and set $P_i=\alpha_i(T_i)\subset\overline{\mathbf Q}$. These are quadratic extensions of the common embedded field $F$. They are pairwise distinct: if $P_i=P_j$, the field isomorphism $\alpha_j^{-1}\alpha_i$ identifies the two distinguished CM types and gives a $K$-Hodge isomorphism.

In a common normal closure, put $H=\operatorname{Gal}(\mathcal L/F)$. The extensions $P_i/F$ yield distinct nontrivial quadratic characters $\psi_i$ of $H$. First project the grading to the Lie algebra center along the derived ideal. Its coordinates are normalized signature traces, hence algebraic; one need not conjugate any possibly transcendental traceless entries of the non-CM grading. On conjugating this central projection by $h\in H$, the two eigenlines in the balanced block of $V_i$ are exchanged according to $\psi_i(h)$; the pure block is unchanged. Orthogonality of the characters isolates each determinant-zero diagonal torus direction in the balanced blocks individually. Conjugating instead by $\gamma h$, with $\gamma$ over $K$ interchanging the embeddings of $F/K$, isolates the corresponding directions in the pure blocks.

The elliptic projection has dimension two because $K\ne K'$. This proves the lower dimension bound matching the displayed group. The displayed group is connected: its determinant kernels are connected and its projection onto $(u,v)$ has the diagonal section $\operatorname{diag}(uv,1),\operatorname{diag}(u/v,1)$. Hence equality follows.

This argument covers non-Galois octic CM fields and multiple distinct CM fourfolds sharing the same $F$.

## 3. Algebraicity of the determinant tensors

Take
$$
U=F\otimes_{K'}H^1(E_{K'}^-)
$$
with the orientation for which $U$ is antiholomorphic at the $++$ place. Its ordinary rational Hodge structure is two copies of $H^1(E_{K'})$.

The crossed $K$-rank-two structure $U$ occurs as a summand of a cyclic triple-cover Jacobian: adjoin two positive $K$-elliptic lines, adjust the polarization on one line to match the required Hermitian discriminant, and use the ball argument of M98 §7 and [Schoen §7](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D00460E4E67FC245D3C2943B5758216E/S0010437X98000682a.pdf/addendum_to_hodge_classes_on_selfproducts_of_a_variety_with_an_automorphism.pdf#page=4).

For every $V_i$ consider
$$
U\otimes_F\bigwedge_F^2 V_i
 \otimes_F(F\otimes_KH^1(E_K^-)).
$$
This is an $F$-line entirely of type $(2,2)$. By M98-D it is algebraic: the repeated $V_i$ slots are ordinarily alternating, and the two reflection signs in the product presentation cancel exactly as required by M64.

The projection $U\to H^1(E_{K'}^-)$ induced by $\operatorname{Tr}_{F/K'}$ is nonzero on every embedding line. Applying it recovers precisely $D_{i,+},D_{i,-}$ and their conjugates after scalar extension. All the transfers are algebraic: the weight-one maps by Lefschetz $(1,1)$, the equal-embedding operation by the separability idempotent, and the alternating operation by the permutation correspondence.

In the CM case, independent endomorphisms from $T_i$ in the repeated slots project these alternating tensors onto either ordered pair of distinct embeddings above the same $F$-place. Thus all required ordered determinant tensors are available, not just their alternating sums.

## 4. All powers and all codimensions

Work first in tensor powers of $H^1$, after extending coefficients to $\mathbf C$.

For each non-CM block, the $\mathrm{SL}_2$ invariant tensors are generated by pairings and alternating determinants. For each CM block its determinant-one torus requires identical signed multiplicities of its two embedding lines. Cancel dual pairs; the remaining tensor is again assembled from ordered determinants or their duals. All neutral pairings are algebraic divisor tensors.

Let $r_{i,+},r_{i,-}$ count the signed determinant multiplicities, and let $n_K,n_{K'}$ be the signed elliptic multiplicities. The two remaining torus equations are exactly
$$
n_K=-\sum_i(r_{i,+}+r_{i,-}),\qquad
n_{K'}=-\sum_i(r_{i,+}-r_{i,-}).
$$
These are **integral** equations, with no residual parity condition. Supply the required determinant tensors $D_{i,\pm}$ or their conjugates according to the $r_{i,\pm}$. Any surplus elliptic factors now occur in opposite pairs, which can be contracted algebraically using the polarizations. Conversely neutral pairs can be inserted using divisor classes.

Thus every invariant tensor is in the scalar extension of the rational algebraic-cycle span. Rational linear descent gives the rational assertion. Exterior powers are obtained by the rational antisymmetrizers and diagonal pullbacks, proving HC on every product of powers. Unneeded auxiliary elliptic factors are removed by restriction along their origins.

**No additional CM or Kuga–Satake algebraicity theorem is needed.**

## 5. Scope: the common field matters

The non-CM argument also works with several different $F_0$'s and their corresponding elliptic curves: the derived factors remain independent, and distinct quadratic characters are linearly independent. For arbitrary **CM** mixtures with varying $F_0$, the common-field proof cannot simply be repeated.

There is an explicit obstruction to such an extrapolation. Take the four real biquadratic fields
$$
\mathbf Q(\sqrt7,\sqrt{13}),\quad
\mathbf Q(\sqrt7,\sqrt{19}),\quad
\mathbf Q(\sqrt{13},\sqrt{19}),\quad
\mathbf Q(\sqrt{91},\sqrt{133}).
$$
Their three nontrivial quadratic characters form the four triples
$$
(a,b,ab),\quad(a,c,ac),\quad(b,c,bc),\quad(ab,ac,bc).
$$
Every character occurs twice. The corresponding octic CM fields obtained by adjoining $K$ support one-negative-place CM types. These can even be given the required cyclic-ball discriminant: the coefficients $x-\sqrt p-\sqrt q$ for the four displayed pairs, with $x=1,2,1,2$, have exactly one negative embedding and norms $-3,-48,-27,-12$, each minus a $K$-norm. The real biquadratic discriminants are squares.

In the associated fourfold product there is a Hodge tensor using **one slot from each** of the four nonisogenous CM fourfolds. To see this, regard the six characters as the edges of $K_4$, assign signs $s_{ij}=+1$ for $i<j$, $s_{ji}=-s_{ij}$, and put $c_i=\prod_{j\ne i}s_{ij}$. Then $\sum c_i=0$. In each triple the signs $s_{ij}/c_i$ have product one, so they are realized by an embedding of its biquadratic field. Choose that embedding and conjugate it if $c_i=-1$. The four Hodge-sign functions sum to zero under every Galois translate, by cancellation on each edge. Their orbit therefore spans a rational Hodge subspace.

Divisor tensors and the individual repeated-slot determinants cannot generate it: each uses an even number of slots of each simple fourfold, and contraction preserves that parity. This is a limitation of the proposed generators, not a counterexample to HC.

For the requested **fixed $F=KK'$** there is no such exception. Distinctness of the quadratic extensions $P_i/F$ is precisely what eliminates it.

# M98 · Rational markings on separated binary sextics

**Scope after review.** The obstruction list here concerns the initial divisor and ordinary Weil arguments. Case (3) is resolved geometrically by [the alternating-slot transfer](../proofs/vi-alternating-triples.md). The [combined theorem](../proofs/vi-split-sextics.md) leaves case (2) only: the common non-Galois cubic complementary CM types. The positive results do not assume an unverified CM theorem. See [independent classification audit](../reviews/phase6-cyclic.md).

LiftAlternative. $X$ is the smooth sextic fourfold in $\mathbf P^5$ defined by the sum of three square-free binary sextics in disjoint variable pairs. The CM and generalized Weil cases in §§4–5 are a separate obstruction analysis; no unsolved generalized Weil assertion is used in the positive implications.

**Yes for every pair $f_1,f_2$ arbitrary with $f_3=u^6+v^6$.** More strongly, the Hodge conjecture holds if any one of the three relevant triple-cover Jacobians has no extra $K$-linear endomorphisms on its nonconstant $K$-simple part, where $K=\mathbf Q(\zeta_3)$. For unrestricted triples I obtain just two exceptional tensor configurations. One produces genuinely exceptional Hodge classes on actual sextics, so the divisor-product argument cannot prove the unrestricted result.

## 1. Exact reduction to invariant tensors

Let
$$
C_i:\ t_i^6=f_i(u_i,v_i),\qquad
D:\ s_1^6+s_2^6+s_3^6=0,\qquad Y=C_1\times C_2\times C_3\times D .
$$
The map to $X$ is given by the three coordinate blocks $s_i(u_i,v_i)/t_i$. Over the open where every $f_i\ne0$ it is a degree-$216$ quotient by $G=\mu_6^3$, acting simultaneously on $t_i,s_i$.

Resolve its graph by $p:Z\to Y$ through blowups along smooth centers and $q:Z\to X$. For a Hodge class $a$, $p_*q^*a$ is $G$-invariant. If this class is algebraic, then so is $q^*a$: the exceptional summands in the codimension-two blowup formula come only from $H^2$ and $H^0$ of smooth centers, hence are algebraic by Lefschetz $(1,1)$. Push down by $q$.

Conversely, if HC holds on $X$, every invariant rational Hodge tensor in $H^1(C_1)\otimes H^1(C_2)\otimes H^1(C_3)\otimes H^1(D)$ is algebraic. Indeed the graph pull-push equals the group trace over the indicated open; restriction to the product of punctured curves is injective on this Künneth summand, and the projector onto it is algebraic.

On $H^1(C_i)$ the character $k$ has holomorphic dimension $5-k$ and antiholomorphic dimension $k-1$. On the Fermat curve the nonzero character triples, all entries nonzero, have multiplicity one; positive representatives summing to $6$ are holomorphic and those summing to $12$ antiholomorphic. All remaining invariant $H^4(Y)$ summands are algebraic, since a zero character forces the Fermat factor and then all three other factors into even cohomology.

Up to permutation and conjugation the triples on the $C_i$ are
$$
(1,1,4),\qquad (1,2,3),\qquad (2,2,2).
$$
The Fermat character is opposite. In the first two cases a character-1 factor paired with the Fermat factor gives a rational Tate summand. The remaining Hodge pair is algebraic by $(1,1)$. Here and below, character projections are taken together with their complex conjugates, hence are rational algebraic correspondences.

## 2. The only difficult tensor

Let $E$ be the CM elliptic curve for $K$, and orient its $K$-action so $H^1(E)_\sigma$ is holomorphic. Write $E^-$ for the opposite action. Put
$$
A_i=J(y^3=f_i),\qquad V_i=H^1(A_i,\mathbf Q).
$$
The $V_i$ have $K$-rank four and signature $(3,1)$ at $\sigma$. The remaining Hodge problem is precisely
$$
V_1\otimes_K V_2\otimes_K V_3\otimes_K H^1(E^-).
\tag{*}
$$
At $\sigma$, a Hodge tensor has exactly one antiholomorphic slot among the first three factors.

Split each $V_i$ into simple polarizable $K$-Hodge structures. Since its antiholomorphic dimension is one, all except a single summand are copies of $H^1(E)$; denote the exceptional summand by $W_i$, of $K$-rank $r_i$ and signature $(r_i-1,1)$. Any tensor involving a positive $E$ summand is algebraic by cancellation with $E^-$ and $(1,1)$.

**This already proves the requested special case.** If $f_3=u^6+v^6$, $C_3$ is Fermat. Its one-dimensional simultaneous character spaces split $V_3$ over $K$ into three positive and one negative elliptic lines. The positive lines cancel $E^-$. For the negative line, the first two factors must be entirely holomorphic at $\sigma$. The contraction supports of a rational tensor are then $K$-sub-Hodge structures pure holomorphic at $\sigma$, hence sums of positive $E$ lines, again giving products of divisor classes. The same proof works for every $A_3$ splitting into $K$-elliptic lines.

## 3. Strong restriction for arbitrary triples

Put $F_i=\operatorname{End}_{K,\mathrm{HS}}W_i$. This division algebra acts faithfully on the unique antiholomorphic line at $\sigma$, so it is commutative. It is a CM field containing $K$, by the positive Rosati involution. Put $e_i=[F_i:K]$, $m_i=r_i/e_i$.

For the joint Mumford–Tate group, the $\sigma$-part of $W_i$ decomposes into irreducible blocks indexed by embeddings $\tau_i:F_i\hookrightarrow\mathbf C$ over $\sigma$, of dimension $m_i$. Exactly one embedding $\alpha_i$ has an antiholomorphic line.

The central part of the infinitesimal Hodge cocharacter acts on such a block by its normalized trace
$$
1-\frac{\mathbf1_{\tau_i=\alpha_i}}{m_i};
$$
the derived part kills a Hodge tensor. Consequently every embedding tuple in the support of a rational tensor in (*) satisfies
$$
\sum_i\frac{\mathbf1_{\tau_i=\alpha_i}}{m_i}=1.
\tag{1}
$$
All its Galois translates over $K$ also occur. Averaging (1) gives the particularly useful necessary condition
$$
\boxed{\frac1{r_1}+\frac1{r_2}+\frac1{r_3}=1.}
$$
Thus, up to permutation, the only possibilities are $(3,3,3)$ and $(2,4,4)$.

For completeness the derived Lie algebra on each block of dimension $m>1$ is $\mathfrak{sl}_m$. On the distinguished block the Hodge grading has a line and an $(m-1)$-space. The off-diagonal graded components must be the full Hom spaces: otherwise the line together with its image under the lowering component is a proper invariant subspace; apply the dual argument as well. Their brackets generate $\mathfrak{sl}_m$. Galois conjugation handles the other blocks.

### When one $F_i=K$

For $(3,3,3)$, equation (1) forces all $F_i=K$. An invariant in the three standard three-dimensional representations forces a common derived $\mathfrak{sl}_3$ factor and identical orientations. The resulting derived intertwiners descend over $K$ and respect the Hodge decomposition because the central traces agree. Thus the $W_i$ are $K$-Hodge-isomorphic. The invariant is the determinant:
$$
\bigwedge_K^3 W\otimes_K H^1(E^-).
$$
This is the Weil space of a fourfold of signature $(2,2)$ over $K$. It is algebraic by **Schoen’s corrected all-discriminants theorem**, [Compositio 114 (1998), 329–336](https://doi.org/10.1023/A:1000566205021), not merely the original 1988 statement.

For $(2,4,4)$, a constant positive contribution in (1) excludes any $m_i=1$. The possibilities are then $(2,4,4)$, excluded by the isolated $\mathfrak{sl}_2$ factor; $(2,2,4)$, excluded by (1); and $(2,2,2)$, excluded because three standard two-dimensional representations have no invariant under a subdirect product of $\mathrm{SL}_2$'s (some simple factor occurs an odd number of times).

This proves the announced general sufficient condition. For instance, [Zarhin, Theorem 1.1](https://doi.org/10.1017/S0305004103007102) applies if a dehomogenized $f_3$ has Galois group $S_6$ or $A_6$ over a coefficient field of characteristic zero. An explicit choice is $u^6-uv^5-v^6$. No assumptions on $f_1,f_2$ are needed.

## 4. The two residual configurations

The preceding argument reduces the unrestricted question further.

**I. Non-Galois sextic CM field.** In the $(3,3,3)$ case with extra endomorphisms, all three $F_i$ are cubic over $K$, and $m_i=1$. For an embedding tuple, the three sets
$$
S_i=\{g:g\tau_i=\alpha_i\}
$$
partition the finite Galois group into cosets of index-three subgroups. Either all source stabilizers coincide or all target stabilizers coincide. Indeed two disjoint cosets of distinct index-three subgroups force those subgroups to be conjugate point stabilizers in the same $S_3$ quotient; three disjoint conditions there specify either a common source or a common target.

Common target identifies all three Hodge structures, and the tensors are projections of the Schoen determinant above. Common source instead gives a common CM field $P/K$ of degree three and three complementary CM types, distinguished at the three different embeddings over $\sigma$. If $P/K$ is cyclic the types are isomorphic as before. Otherwise the remaining tensor is the generalized Weil line over $P$:
$$
W_1\otimes_P W_2\otimes_P W_3
 \otimes_P(P\otimes_K H^1(E^-)).
\tag{2}
$$

**II. Biquadratic CM field.** In the $(2,4,4)$ case the remaining possibilities for the block dimensions are $(1,2,2)$ and $(1,1,1)$; $(1,2,1)$ violates (1). In the former, the two index-two distinguished-embedding events coincide and are complementary to the first. Thus there is a common quadratic extension $F/K$; the two rank-two $F$-modules are isomorphic by the derived $\mathrm{SL}_2$ intertwiner and matching central traces. In the all-CM case the two index-four cosets partition the complementary index-two coset, forcing equal index-four stabilizers and a common quadratic subfield $F/K$. Interchanging the two embeddings over that subfield likewise identifies the two rank-four structures. In either case the remaining tensors come from
$$
U\otimes_F\bigwedge_F^2 W\otimes_F(F\otimes_K H^1(E^-)),
\tag{3}
$$
and endomorphism projections thereof. Here $F$ is biquadratic CM, $U$ is an $F$-line of crossed CM type, and $W$ has signatures $(1,1),(2,0)$ at the two places over $\sigma$. This is again a generalized Weil class over a field of degree exceeding two.

In particular for any fixed pair $f_1,f_2$, the possible exceptional $f_3$'s form at most a countable set modulo projective changes: either all relevant factors are CM, or the variable non-CM fourfold must be isogenous to an already fixed one. Also **the diagonal family $f_1=f_2=f_3$ satisfies HC** by the rank restriction and Schoen determinant argument.

## 5. The first obstruction genuinely occurs

Take the totally real non-Galois cubic $P_0=\mathbf Q[\theta]$, $\theta^3-4\theta+1=0$ (discriminant $229$), and $P=KP_0$. Choose the three CM types on $P$ having the single antiholomorphic embedding at each of the three different positions over $\sigma$. They give three abelian threefolds $B_i$. Their $H^1$'s are simple and pairwise nonisomorphic: in the embedding basis, a nonzero rational Hodge-map matrix entry must preserve the Hodge signs under every Galois translate. The $S_3$ action makes this impossible between distinct distinguished positions; opposite $K$-embeddings already have unequal sign frequencies. For the same type only diagonal entries survive, giving endomorphism field $P$.

Then (2) is a six-dimensional rational Hodge subspace on $B_1\times B_2\times B_3\times E$, with no nonzero divisor-product component in this fourfold Künneth degree.

These examples occur in the actual triple-cover family up to isogeny. Each $B_i\times E$ has $K$-signature $(3,1)$; scale the polarization on its elliptic factor to match the discriminant of the triple-cover Hermitian space. Classification by signature and discriminant ([Schoen §§6–8](https://doi.org/10.1023/A:1000566205021)) gives a rational $K$-isometry. The triple-cover period image contains an open of its three-ball: both dimensions are three, and fibers are finite by Torelli and finiteness of automorphism groups of genus-four curves. Rational unitary isometries are dense in the real unitary group by the Cayley parametrization, so an isogenous copy lies in that open. Tensor transfer to the curves and back uses algebraic $H^1$-correspondences, by $(1,1)$.

Thus an unrestricted proof would in particular prove algebraicity of (2) on products of three pairwise nonisogenous CM threefolds and a CM elliptic curve. Schoen's imaginary-quadratic fourfold theorem does **not** provide these higher-field generalized Weil classes. I have not established algebraicity of (2) or (3) using verified published results.

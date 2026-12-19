# M72 · A uniform effective detector even with no low polar

## 1. Statement

In the two-binary-block fourfold setting of [M64](VI_DIHEDRAL.md) and [M68](VI_ROTATION_RANGE.md), write $B_m\subset H^4(X,\mathbf Q)_{\rm prim}$ for the rotation-invariant, swap-negative summand. **Every smooth member has a single divisor $D_X\in|\mathcal O_X(e)|$ supporting the entire cohomology $B_m$**, with the following sufficient twists. The divisor need not be smooth or reduced.

| degree $d$ | orders $m$ | $k$ | $\delta$ | covering degree bound $D_*$ | supporting twist $e$ |
|---:|---|---:|---:|---:|---:|
| 6 | 4, 5, 6 | 2 | 24 | 864 | 93,343 |
| 7 | 5, 7 | 6 | 1792 | 210,827,008 | 61,983,140,387 |

These large integers are elimination bounds, not lower estimates. Any primitive rational Hodge class with **nonzero projection** to the summand restricts nontrivially to the same divisor by orthogonality and Hodge–Riemann. Thus it has a nonzero rational normal-function singularity in that complete system, by [NF1](../proofs/iv-normal.md) and the general nonzero vanishing-cycle argument of [V5.11](../proofs/v-singularity.md). This is not a claim about restriction of the singularity to a pencil. The result applies to the actual germs of M65 and M69 by coordinate transport. The absence of a degree below $d$ in the first annihilator does not prevent this construction. The effective estimate is for **cohomological support** only, not for a Chow-projector identity or the degrees of the individual representing surfaces.

## 2. Four affine sheets and two systems of contacts

Use $z_1=1$, $x=(q_0,q_1,q_2,t)=(Q,z_0)$ and $D=q_1^2-4q_0q_2$, $J=PP'$, $R=H^2-4J$ as in M64. On $q_0 D R J\ne0$, the rotation quotient $T$ is the cover with $\delta_0^2=D,\ s^2=R$, and the intermediate covers $S,W$ keep $\delta_0,s$ respectively. All maps are finite étale over this open. For instance choose ordered factors $u=(1,(q_1-\delta_0)/(2q_0)), v=(q_0,(q_1+\delta_0)/2)$; the remaining reciprocal scaling is a root of $c^m=(s-H)/(2P)$, a unit. The swap negates both square roots.

In degree six keep $t$ fixed and take lines through $q$ written with $\mu=\lambda-q_0$ as
$$ Q=(\lambda,q_1+a_1\mu,q_2+a_2\mu). $$
In degree seven vary $t$ as well, using $\mu=\lambda-t$ and
$$ Q_j=q_j+a_j\mu+b_j\mu^2,\quad z_0=\lambda \qquad(0\le j\le2). $$
Write $f(\mu)$ for $R$ on this curve and $g_j$ for $R_{Q_j}$ evaluated there. The number of slopes is $k=2,6$ respectively. The degree of $f$ is at most $N=2k+2$ (ordinary $Q$-degree six in the first case, weighted degree fourteen in the second). Impose membership of its coefficient vector in the affine cone on
$$ \mathcal B_k=\{[L^2 C]:\deg L=k,\ \deg C=2\}\subset\mathbf P^N $$
where forms are homogenized on $\mathbf P^1$. This closed irreducible variety has codimension $k$ and degree $\delta=2^k\binom{k+2}{2}$. Indeed multiplication from $\mathbf P^k\times\mathbf P^2$ is generically one-to-one and pulls a hyperplane back to $2H_1+H_2$. On the exact-degree locus with $k$ simple double contacts and two other simple roots, take $L$ monic. Then $L$ is the monic gcd of $f,f'$ and depends regularly on the coefficients locally by row reduction. Together with monic division this is a local inverse. The differential of $L^2C$ has image exactly the multiples of $L$ in degrees through $N$, by coprimality and dimension.

Define $K$ as determinant of the following columns in the basis of polynomials through degree $3k+2$:

* $\mu^i f$ for $0\le i\le k$ and $\mu^i f'$ for $0\le i\le k+1$;
* $g_1,g_2$ for sextics, and $g_0,\mu g_0,g_1,\mu g_1,g_2,\mu g_2$ for septics.

These columns fit the indicated degrees by construction. On the incidence $K\ne0$ forces exact degree $N$ by the last row, and gcd degree exactly $k$: a larger gcd gives a syzygy $(f'/\gcd,-f/\gcd)$ within the first two blocks. Membership and the gcd equality force the exact-root pattern just used. The first $2k+3$ columns are then all the multiples of $L$ through degree $3k+2$, and the remaining columns form a basis modulo $L$. Conversely these conditions give $K\ne0$. The slope differential in the normal quotient is the latter basis multiplied by $\mu$. Since $f(0)=R(x)\ne0$, this is invertible. Thus the anchored incidence on this open is étale over $x$.

## 3. Nonemptiness in the same system

In the sextic case take $P=u_1^m z_1^{6-m}$ and, in the affine chart, $H=8Q_0^3-6Q_0+Q_1$. Use $q=(2,0,1)$, $t=0$, slopes zero. Then $J=Q_2^m$ and
$$ f=4(\lambda^2-1)(4\lambda^2-1)^2. $$
At $-1/2,1/2$ the last two columns evaluate to rows $(4,-4m),(-4,-4m)$. The determinant is nonzero, and $q_0 D R J\ne0$.

For septics take $q_*=(1,0,1),t=2$ and zero slopes. Use $P=u_1^m z_1^{7-m}$ and
$$ H=2T_7(\lambda)+\sum_{j=0}^2 A_j(\lambda)(Q_j-q_{*,j}),\qquad \deg A_j\le5, $$
where $T_7$ is the first-kind Chebyshev polynomial. All terms homogenize with the allowed weights, including for order five. On the chosen section $J=1$ and $f=4(\lambda^2-1)U_6(\lambda)^2$ with $U_6$ the second-kind polynomial. Its six simple contact parameters $l_i$ avoid $2,\pm1$. Since $T_7(l_i)=\pm1$, interpolate $A_j$ to prescribe the six $Q$-gradients of $R$ there as $e_0,e_0,e_1,e_1,e_2,e_2$: the gradient is $4T_7 A-4m e_2$. Modulo the contact polynomial the last six columns are three invertible blocks with rows $(1,l_i-2)$. Again all the open conditions hold.

The witnesses concern the incidence over the whole invariant vector space of equations. They need not themselves be smooth hypersurfaces. The projection to equation and $x$ is étale at these points. Its open image meets the dense open of smooth equations (nonempty by M64/M68). Consequently for general smooth $F$ there is an irreducible component $Y$ of the closed anchored incidence in $\mathbf A^{4+k}$ dominant and generically finite over $x$, meeting this good open. It is this same component that will be used below.

## 4. A bounded polynomial removing the bad locus

Give $q$ and each slope weight two, $t$ weight one; $\mu$ is only the polynomial variable here. Every coefficient of $f$ has weight at most $2d$ and of $g_j$ at most $2d-2$. Thus
$$ \operatorname{wt}K\le B_*=(2k+3)2d+k(2d-2),\qquad D_*=\delta d^k. $$
The covering degree of $Y$ is at most $D_*$: for fixed general $x$ the coefficient map in the $k$ slopes has degree at most $d$, and the pullback isolated transverse count for a cone of codimension $k$ is at most $\delta d^k$.

More generally for any polynomial $P$ of positive weight bound $b$, the irreducible image hypersurface of $Y$ under $(x,P)$ has an equation of weighted degree at most $bD_*$, assigning the new coordinate weight $b$. Intersect the image with a general polynomial path of degrees $2,2,2,1,b$. Its number of intersections is the weighted degree. General leading coefficients prevent cancellation at infinity; free variation of values and first derivatives ensures transverse hits at smooth points and avoidance of the closed exceptional subsets of codimension at least two in the ambient space, including the closure of the complement of the good image. For each such intersection choose one isolated transverse good preimage. The good projection is étale over $x$, and a general image point is also étale over $x$ by characteristic zero. Replace each slope variable by an independent generic constant plus a square. The preimages acquire $2^k$ distinct transverse lifts. In the resulting $k+1$ variables the coefficient map has degree at most $2d$, and the added equation $P=T$ at most $b$. The number of lifted transverse solutions is at most $b\delta(2d)^k$. To justify this degree estimate even with excess components, homogenize the affine coefficient map with an extra target coordinate, so the closed projective cone has degree $\delta$. Perturb the homogeneous forms to a basepoint-free map and the last equation to a general hypersurface of its degree. The transverse affine solutions persist; the general projective count is given by pullback of the codimension-$k$ class $\delta H^k$ and intersection with $bH$. The same proof without the path gives the preceding covering degree. Division by $2^k$ proves the assertion.

Take the product $M(x)$ of the leading coefficients, in the new coordinate, of the equations for the $k$ separate slopes and the constant coefficient for $K$. The latter is nonzero since $K$ is generically nonzero on $Y$. Thus $\operatorname{wt}M\le(2k+B_*)D_*$. On
$$ V=\{M q_0 D R J\ne0\} $$
all slope generators are integral over the localized base, giving finiteness. Projection is surjective by dominance and closedness, and étale by §2 since $K$ cannot vanish there. A selected component of the good incidence is open and closed there by smoothness. These conclusions would not follow from generic finiteness alone.

## 5. Why the trace vanishes

Pass to unanchored coordinates. For sextics write the lines by their two intercepts and slopes, keeping $t$ as a parameter. For septics use the nine unconstrained coefficients of $Q_j(\lambda)=A_j+B_j\lambda+C_j\lambda^2$. The contact condition and $K\ne0$ are independent of the marked parameter: translation of the polynomial variable preserves the indicated spans by triangular changes. In degree six the two intercepts, and in degree seven the six constant and linear coefficients, have precisely the last-column normal differential in §2 up to these changes. Hence the good unanchored system is a smooth affine threefold $U$ (closed cone condition followed by a principal open), possibly disconnected. The marked incidence is open in $U\times\mathbf A^1$ after the good restrictions, taking a union of components. On $U$ the monic contact polynomial and residual quadratic are regular. The latter defines a smooth projective conic bundle
$$ \mathcal C:\ w^2=C_2\lambda^2+C_1\lambda h+C_0 h^2\quad\text{in }U\times\mathbf P^2. $$
By [Andreotti–Frankel](https://doi.org/10.2307/1970034), $H^4(U)=0$. For the rational fiber basis $1,\xi=c_1(\mathcal O_{\mathbf P^2}(1))$, Leray–Hirsch gives $H^4(\mathcal C)=\xi H^2(U)$, all zero on $h\ne0$. The space $Z=Y_V\times_V W_V$ is an open of this affine chart via $s=L(\lambda)w$ with the matching translation; $R(x)\ne0$ permits division. It is finite étale surjective over $W_V$.

For $\alpha\in H^4(X)$, the pullback to $Z$ of the trace of $\alpha|_{X_V}$ to $W_V$ extends to a class on $\mathcal C$. Indeed close the cycle $X_V\times_{W_V}Z$ in $X\times\mathcal C$; it remains proper over $\mathcal C$ by projectivity of $X$. Over $Z$ the original cycle was already closed in $X\times Z$ by finiteness over $Z$, so its correspondence action restricts to precisely the finite étale base-change trace. It follows that this trace pulls back to zero and is zero by the finite degree formula. We have not extended arbitrary classes from an open. For $S_V$ the same graph argument works over $\mathbf A^4$, since one solves for $q_2$ using $q_0\ne0$.

Let $\pi:X_V\to T_V$ be rotation quotient and $a,b$ the independent sign changes on $T_V$. For $\alpha\in B_m$ the two trace vanishings give on $X_V$
$$ 0=\pi^*(2+a+b)\pi_*\alpha=2m\alpha, $$
since $ab$ acts negatively on $\pi_*\alpha$. Weighted homogenization of $M$ and multiplication by $z_1Q_0 D R J$ thus gives the support, of twist $(2k+B_*)D_*+4d+7$ (fill any unused weight by $z_1$). The open is nonempty by dominance in §2.

## 6. Specialization without assuming good curves at a special equation

On the relative projective bundle of complete systems of this twist over the smooth invariant locus let $p$ denote the pulled-back ambient family and $g$ its universal divisor family. By proper base change and constructibility, the image under $\Pi_m$ of $\ker(R^4p_*\mathbf Q\to R^4g_*\mathbf Q)$ is a constructible subsheaf of the ambient local system. Its nonzero-stalk locus is analytically open: a section nonzero at one point remains nonzero nearby in a local system. Thus its zero locus is Zariski closed by constructibility. Fiberwise, by duality and self-adjointness this is exactly the condition that $B_m$ be in the image of homology from the divisor. Projection to the equation base is projective and its image contains a dense open by §§2–5, hence every smooth member. This specializes existence of a support, not the particular contact polynomial or its rational curves.

**Limitations.** There is no assertion that the twists are minimal. The argument uses a finite cover and a middle-cohomology trace; it does not bound a diagonal decomposition in Chow. Removing both independent sign changes loses the trace cancellation. General high-codimension markings are not known to admit this construction.

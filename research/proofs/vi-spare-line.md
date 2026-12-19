# M106 · An alternating correspondence without the fourfold discriminant constraint

All weight-one structures here and in the consequences are **effective**, with types $(1,0),(0,1)$ only. [Independent audits](../reviews/phase6-spare-line.md) check the argument, including the two divisorial valuations.

**Proposed theorem.** Let $K=\mathbf Q(\zeta_3)=\mathbf Q(\zeta_6)$ with a chosen complex place $\sigma$. For a pure polarizable rational weight-one $K$-Hodge structure write its signature at $\sigma$ as (holomorphic, antiholomorphic). Let $V$ have signature $(3,1)$, $U$ signature $(1,1)$, and $L$ be a negative $K$-line (signature $(0,1)$). Every rational Hodge tensor of type $(2,2)$ in

$$\bigwedge_K^2 V\otimes_K U\otimes_K L\tag{1}$$

is algebraic, with **no Hermitian discriminant condition**. Interpret (1) as the equal-$K$-embedding direct summand, alternating the two $V$ slots in the ordinary tensor convention, on a product of abelian varieties realizing the weight-one structures. A rational Hodge structure of this kind is realized by a complex abelian variety up to isogeny. Slot inclusions, endomorphisms and projections are algebraic by the weight-one isogeny theorem (or Lefschetz $(1,1)$ for curves). The equal-embedding projector is the separability idempotent; the ordinary flip on odd slots is minus the geometric flip.

The purpose is to remove the realization premise of [M104](vi-products.md). The earlier equal-block construction [M98-D](vi-alternating-triples.md) uses the genus-four triple-cover ball, with fixed rational Hermitian determinant in full rank. The new construction gives one spare positive line by replacing both repeated curves. Repeated ramification is essential in the resulting quotient.

## 1. The seven-point period map and the spare line

Let $C$ be the smooth projective normalization of $y^6=f(x)$ for seven distinct finite branch values $b_i$ and $f=\prod(x-b_i)^{a_i}$ with

$$ (a_1,\ldots,a_7)=(4,3,1,1,1,1,1).$$

Write $T:y\mapsto\xi y$, $\xi=e^{2\pi i/6}$. The primitive character pair $1,5$ in $H^1(C)$ is a rational $K$-structure. Put character 1 over $\sigma$. Its holomorphic eigenspaces for 5 and 1 have respective bases

$$\frac{dx}{y},\qquad x^j\frac{\prod_i(x-b_i)^{a_i-1}\,dx}{y^5}\quad(0\le j\le3).$$

Indeed at $b_i$ the orders of $x-b_i,y,dx$ are $6/r,a_i/r,6/r-1$ for $r=\gcd(a_i,6)$, so the indicated factors are minimal. There is no ramification at infinity, where $y$ has pole two. The eigenform decomposition now gives completeness by the allowed polynomial degrees. Thus this block has signature $(4,1)$.

The codifferential of the marked weight-one period map on the two paired types is the product of differentials followed by descent to the marked projective line. Here are details for the family rather than an assumption about the period image. Represent a tangent to the pointed line by a Beltrami differential zero near the branch points (subtract a smooth infinitesimal coordinate change using local primitives vanishing at the points). It lifts away from ramification and extends by zero, representing exactly the induced cyclic-cover deformation: the covering is topologically fixed and holomorphic in the chosen disk coordinates. The Kodaira–Spencer contraction of a holomorphic one-form paired with a second one-form by Serre duality integrates this Beltrami differential against their product. For invariant products the integral is six times the downstairs integral. The products here descend to $x^j(dx)^2/\prod (x-b_i)$, a basis of all quadratic differentials with at most simple poles at the seven points, dual to the four-dimensional configuration space modulo projectivities. The period image thus contains an analytic open of the four-ball of polarized structures.

The same argument for $C_0:t^6=h(z)$ with six simple roots uses the triple-cover quotient $y_0^3=h(z)$. Put character 4 of the sixth-root action over $\sigma$ and character 2 over $\bar\sigma$ (the $K$-action can be selected independently). The bases $dz/y_0$ and $z^j dz/y_0^2$ for $0\le j\le2$ give signature $(1,3)$, with period image open in its three-ball.

Choose $K$-compatible polarizations on the inputs by averaging over the sixth roots of unity; equivalently use Hermitian forms and a fixed imaginary generator in the trace. Enlarge $V$ by one positive line and $U$ by two negative lines. On an added line scale by a positive rational number so that each Hermitian determinant matches that of the indicated family in $\mathbf Q^*/N_{K/\mathbf Q}K^*$: the ratio is positive, and this changes the determinant by that factor. The classification by signature and determinant is stated in [Schoen §7](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D00460E4E67FC245D3C2943B5758216E/S0010437X98000682a.pdf/addendum_to_hodge_classes_on_selfproducts_of_a_variety_with_an_automorphism.pdf#page=4). The rational unitary group is dense in the real one: the Cayley map sends a dense open of its rational Lie algebra to a dense open, and the real unitary group of the indicated signature is connected. Thus the isometry orbit of the required polarized Hodge point meets the marked open period image. This gives actual $K$-Hodge summands, not just complex vector-space identifications.

## 2. A fourfold quotient constructed directly from curves

Take $D:s_1^6+s_2^6+s_3^6=0$ the smooth Fermat curve. Its $(5,5,2)$ character line is antiholomorphic, conjugate to the holomorphic $(1,1,4)$ residue with numerator $s_3^3$. With its conjugate it realizes $L$. Swap of $s_1,s_2$ is minus the identity on both lines because the projective volume form changes sign.

Use $Y=C\times C\times C_0\times D$. Pair the three deck scalings with the same scalings of $s_1,s_2,s_3$ on $D$; let the group of order $6^3$ so obtained act first. Then take the reciprocal rotation scaling $(s_1,s_2)$ by $(\xi,\xi^{-1})$. The tensors (1) are fixed under both operations by the characters $(1,1,4)+(5,5,2)$ and their opposites. The simultaneous interchange $\tau$ of the two repeated curves and the first two Fermat coordinates negates (1): the two geometric signs from odd factors and the Fermat differential cancel, leaving the ordinary tensor flip.

In function fields take $x,x'$ on the two bases of $C$, $z$ on that of $C_0$, and

$$p=\frac{s_1/y_1}{s_3/t},\qquad q=\frac{s_2/y_2}{s_3/t}.$$

After dividing by the three deck scalings the equation is $p^6 f(x)+q^6 f(x')+h(z)=0$. It gives the quotient because above the free open a choice of the three sixth roots reconstructs the point of $Y$. After dividing by rotation the field has generators $x,x',z,w=pq,S=p^6 f(x)-q^6 f(x')$, with

$$S^2=h(z)^2-4w^6 f(x)f(x').$$

The missing $p$ is recovered by one sixth root and $q=w/p$. Over $B=\mathbf C(x+x',xx',z,w)$ the two roots $x-x'$ and $S$ thus give a biquadratic extension: the second radicand is not a square even over $\mathbf C(x,x',z)(w)$ since its six roots in $w$ are simple. The interchange $\tau$ negates both. Its negative rational Hodge space on an equivariant smooth projective model is the sum of the two characters invariant under one or the other individual sign change. One intermediate field is rational, $\mathbf C(x,x',z,w)$. We prove the other one uniruled.

## 3. Negative discrepancies force uniruledness of the other quotient

Put $Q=[Q_0:Q_1:Q_2]=[1:x+x':xx']$, $L_i=Q_2-b_i Q_1+b_i^2 Q_0$ and $J(Q)=\prod_i L_i^{a_i}$. In the other field put $Z=1/w$, $R=S Z^3$. Over the $z$-line the equation is $R^2=h(z)^2 Z^6-4J(Q)$. Adjoin a cube root of $h(z)$ and rescale $Z$ by it. Thus the fourfold is dominated by the product of a curve with

$$T:\ R^2=Z^6-4J(Q)\subset\mathbf P(1,1,1,2,6),$$

where the first three coordinates are $Q$. The degree is twelve. This threefold is integral (simple roots in $Z$ over the general $Q$); it is normal since on the affine cone its singular set has $R=Z=0$ and $dJ=0$, of codimension at least two. Its coordinate ring is a normal graded hypersurface. The nonfree locus of weighted scaling off the cone vertex has $Q=0$ and gives only finitely many projective points. By the homogeneous residue, $K_T$ is $\mathcal O_T(1)$ as reflexive sheaf: the weight is $12-(3+2+6)=1$. Sections of its reflexive integral twists are homogeneous polynomials modulo the equation, by extension over the missing codimension-two locus on the normal cone.

Let $\pi:\widetilde T\to T$ be a smooth projective resolution. We claim $K_{\widetilde T}$ is **not pseudoeffective**. If it were, $K_{\widetilde T}+\epsilon\pi^*\mathcal O_T(1)$ would be big for every rational $0<\epsilon<1/6$, by bigness of the pullback of an ample rational class. Some sufficiently divisible multiple $m$ has a nonzero section. On the smooth free open it is a polynomial of weighted degree $m(1+\epsilon)$ times the local $m$-canonical generator and a local frame of the twist. In its unique normal form it is

$$P=\sum_{j\ge0,\,k=0,1}p_{jk}(Q)Z^jR^k.$$

On a chart at the generic point of $L_1=0$ use $x=L_1$, a complementary coordinate $y$ and the equation $R^2=Z^6-A(x,y)x^4$ with $A$ a unit. Take the divisorial valuation given by $x=t^3 u,Z=t^2 u,R=t^6 v$, $v^2=u^6-A(t^3u,y)u^4$. It is a genuine birational chart since $t=x/Z$; $t=0$ is generically smooth with a quadratic function field extension of $\mathbf C(y,u)$. The form $dx\wedge dZ\wedge dy/R$ has order $-2$ there. Similarly over $L_2=0$ take $x=t^2u,Z=t,R=t^3v$, with $v^2=1-A(t^2u,y)u^3$; the order is $-1$. A regular pluricanonical section on a smooth resolution pulls back regularly on a common resolution, so both valuations constrain it. The twisting line bundle is locally trivial here.

There is no cancellation of lowest order: on the first chart a monomial $x^b Z^j R^k$ has leading term $u^{b+j}v^k$ after removing $t^{3b+2j+6k}$, and at fixed order and $k$ these $u$-powers are distinct. On the second the term is $u^b v^k$ after removing $t^{2b+j+3k}$, again distinct. On both charts $1,v$ are independent over $\mathbf C(y,u)$ since the displayed residual polynomials are nonsquares. Thus each nonzero coefficient with $b_i=\operatorname{ord}_{L_i}p_{jk}$ (here denoting orders, not branch coordinates) satisfies

$$3b_1+2j+6k\ge2m,\qquad 2b_2+j+3k\ge m.$$

The lines are distinct, so this implies

$$ m(1+\epsilon)\ge b_1+b_2+2j+6k\ge\tfrac76m+\tfrac56 j+\tfrac52 k,$$

a contradiction. [Boucksom–Demailly–Păun–Peternell, Corollary 0.3](https://arxiv.org/pdf/math/0405285#page=2) now gives uniruledness. No implication from just $h^{3,0}=0$ is used.

## 4. Returning to the exact rational tensor

A smooth complex uniruled projective fourfold satisfies rational HC in codimension two: resolve a dominant generically finite rational map from $\mathbf P^1\times B^3$ with $B$ smooth projective. The input has HC by hard Lefschetz and $(1,1)$, and the exceptional summands of smooth blowups require only degrees two and zero. Push down and divide by the degree. Both intermediate quotient models therefore have algebraic rational Hodge classes in degree four.

For precision when passing between smooth models, let a finite group act on a smooth projective fourfold $M$ and let $N$ be a smooth projective model of its fixed field. For invariant $\gamma\in\operatorname{Hdg}^2(M)$ the transpose graph applied to the graph push of $\gamma$ equals $|G|\gamma$ on the common open where the quotient is a finite étale torsor. Use opens on which the closed graphs have no extra boundary fibers, by shrinking via properness. If the push is algebraic, the remaining Hodge difference is supported on a proper closed subset, hence algebraic by top weights and Lefschetz $(1,1)$ [F6](../foundations/scope.md). One can instead work modulo algebraic Hodge classes throughout; a projective change of smooth model costs only the same type of boundary term.

Apply this first on a smooth equivariant model of the reciprocal-rotation quotient to the two sign components, then to $Y$ for the combined quotient. The initial rational Hodge tensor pushes to a $\tau$-negative class by equivariance, and hence is algebraic on $Y$. The algebraic projectors and retractions of the four weight-one summands give exactly (1), including the rational coefficient descent. This proves the claim subject to independent review.

**Scope.** In [M104](vi-products.md) replace its rank-four cyclic realization by this argument: $V$ is the required $H^1$ of the fourfold, $U$ the crossed $F$-line over $K$ and $L$ the negative elliptic line. Equation (1) includes the equal-$F$ alternating summand, so all four determinant tensors are algebraic. The other representation-theoretic steps are unchanged. This does **not** supply the unequal non-Galois complementary triple in M98: that tensor has no two isomorphic slots to alternate. There is no assumption that all CM Hodge classes, or Hodge tensors in arbitrary higher tensor powers of abelian varieties, are algebraic.

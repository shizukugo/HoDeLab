# M101-J · A proposed joint reduction to residual cohomology

FiveHodge. The M101 audit is independent; §§2–3 are not premises of M101. The diagonal argument is the direct version of [M48](../reports/VI_SEXTIC_EXTENSION.md). [Independent review, correction and sharpness examples](../reviews/phase6-residual-transfer.md).

**M101 passes the audit.** I also obtain a joint invariant-cycle reduction that improves the support threshold by one, including an unconditional new range in degrees six and eight.

### 1. Audit

- The tilted square calculation is correct. Writing $p'_t=V\cdot(2h\nabla g+g\nabla h)$, reduction gives exactly
  $$
p'_t-\operatorname{div}(ghV)
  =\tfrac12p'_t-g(h\operatorname{div}V+\tfrac12V\cdot\nabla h).
$$
  The determinant-one Koszul shear preserves the trace normalization. Corrections to pure middle type contribute zero against the $g$-annihilated test vectors by the Higgs map. In M100’s singular-pencil argument the quotient loses no real primitive Hodge vector by definiteness; this suffices for all monodromy relations.
- The strict discriminant incidence is proper because it is closed in the product with projective space, despite being an affine bundle over the complement of $V(g)$. Its fibers are finite by ampleness. The varying evaluation normal proves nonlinearity. In fact the generic discriminant member has exactly one ordinary node: two singular points would give identical evaluation hyperplanes, and a degenerate Hessian would give a vertical tangent to the generically unramified incidence map. Thus M89’s nodal argument independently eliminates all strict signs, without the square ODE.
- The good-ray fundamental-group surjection, conjugacy argument, local labeling of distinct roots, and constancy of the resulting rational classes are valid. The graph coefficient and polarization are correct, including the step absorbing $U^k$ into the test before polarization. M89’s translated-square support argument applies without assumptions on singularities of the base.
- M99’s opposite-graph subtraction is valid: the discrepancy after pushforward is supported in the fixed embedded base, whose image has trivial transport. This gives the stated graph coefficient and excludes Jordan blocks in the actual spectral algebra, not necessarily the entire abstract center.

### 2. Joint monodromy and a stronger support reduction

Fix a nonzero M101 summand and a nondegenerate subspace of its form of rank $\rho=2p+\epsilon$, $\epsilon\in\{0,1\}$. Completing squares in (1) gives independent graph variations
$$
X_{M,N,w}:\quad E+\sum_{j=1}^p M_jN_j+\epsilon w^2=0.
$$
All forms have degree $a$. The singular locus of $E$ avoids their simultaneous zero locus, so has dimension at most $\rho-1$.

**The marking is invariant on the entire smooth graph parameter open.** For fixed $N,w$, varying $M$ is a full linear multiplier system; M89 gives fixed support and trivial monodromy. Similarly for $N$. For fixed $M,N$, the $w$-graph has trivial monodromy by M99’s opposite-graph formula: scaling $w^2$ gives $\lambda_t=(1+t)^{-1/2}\lambda_0$, hence precisely the sign component. These arguments apply to every continuation. Every generic discriminant meridian is transverse in some coordinate group, since the groups span parameter space. Their conjugates generate the fundamental group.

**Corrected range.** Before invoking the residual lift, apply M89 to the $M$-systems (interchange $M,N$ if necessary). On general parameters the support $V(M)\cap X$ has dimension at most $2n+1-p$, with equality only if $E+\epsilon w^2$ vanishes identically on the general complete intersection. For $p\le 2n+1$ a fixed nonzero equation cannot contain the general complete intersection, by the incidence of tuples vanishing at a variable point. The nonzero primitive projection requires dimension at least $n$. Hence $p\le n+1$. Equality requires $\epsilon=0,E=0$, and then the support is the smooth $n$-dimensional complete intersection itself. Its top rational homology and the ambient correction suffice. The original dimension and Gysin formula **do not apply** at this endpoint. For $p\le n$ the even case with $E=0$ is impossible by smoothness at the mandatory common zero of the $2p$ coefficients.

For $p\le n$ put
$$
D=\begin{cases}
V(E),&\epsilon=0,\\
\{z^2=-E\}\longrightarrow\mathbf P^{2n+1},&\epsilon=1.
\end{cases}
$$
On a projective resolution $\widetilde D$, use the incidence imposing $M_j(x)=0$ and, in the odd case, $w(x)=z$. Its total space is an affine bundle over $\widetilde D$; homogenizing the independent evaluation equations gives a projective-bundle compactification.

Over a smooth parameter open its fibers map properly onto $X\cap V(M)$, with dimension $2n-p$. M89 support and top-weight homology give a Hodge lift from their $H^{2n-2p}(-p)$, allowing ambient correction. Compose the Gysin map with primitive projection. This is a morphism of polarizable variations; its kernel has a flat orthogonal complement. Consequently the invariant marking has an invariant Hodge lift. [Deligne 4.1.1(ii)](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.1-the-fixed-set-theorem.html) and the affine-bundle description yield the stronger reduction
$$
\boxed{\text{The summand comes, modulo ambient, from }
H^{2n-2p}(\widetilde D,\mathbf Q)(-p).}
$$
An algebraic lift gives an actual relative cycle and specializes back to the original smooth graph. This avoids inferring algebraicity at general graphs from a special factorization.

### 3. Consequences at support codimension $n-2$

Take $p=n-2$.

**Odd rank $\rho=2n-3$.** The branch has singular locus of codimension at least five in the ambient space. [Ein–Mustață](https://arxiv.org/pdf/math/0105113) gives threshold at least $5/d$. Thus for $d=6,8$, and for $d=10$ except the maximal-vertex cone over a smooth decic in $\mathbf P^4$, the double cover is klt by [Kollár, Prop. 99](https://web.math.princeton.edu/~kollar/book/chap3.pdf#page=49), and log Fano since $K_D=(a-2n-2)H$. Its resolution is rationally connected by [Hacon–McKernan](https://arxiv.org/pdf/math/0504330). [Bloch’s diagonal lemma](https://arxiv.org/pdf/math/0502257) supports $H^4$ on a proper subset in **any dimension**, so its Hodge classes are algebraic by Lefschetz $(1,1)$. Therefore rank at least $2n-3$ suffices in degrees six and eight, independently of the original base codimension.

**Even rank $\rho=2n-4$, sextics, $n\ge3$.** Here $\dim\operatorname{Sing}E\le2n-5$. The same conclusion holds unless $E$ is a cone with vertex $\mathbf P^{2n-5}$ over a smooth sextic fourfold. Indeed a general $\mathbf P^6$ section has isolated singularities and is noncone unless this exception occurs: otherwise a dominating component of the incidence of section vertices forces the directional polar at a general such vertex to vanish on every general $\mathbf P^6$ through it, hence identically. The vertex space then attains the singular-dimension bound.

Take the family of these sections through a general fixed $\mathbf P^5$. On its smooth resolved incidence over a dense affine-chart open, M48’s direct secant identity applies relatively to the open $U$ of points lying on no fiber line:
$$
6![\Gamma]=\prod_{i=1}^{5}(ih_1+(6-i)h_2).
$$
Acting on a pulled-back degree-four Hodge class leaves only an ambient multiple on $U$: the other coefficients are positive-degree pushforwards from the projective parameter space restricted to its affine chart, hence zero. The resolved incidence is birational to $\widetilde E$. The remaining proper-support class is algebraic by the divisor argument. This proves the asserted even-rank improvement.

Finally, simultaneous support on the intersection of *all* isotropic bases is false. In the general balanced M90 cylinder $F=G+MN$, the nonzero primitive marking is supported separately on the $M$- and $N$-cuts, whereas their common intersection is a smooth connected complete-intersection surface, contributing only its ambient fundamental class. The joint reduction above retains the necessary residual cohomology.

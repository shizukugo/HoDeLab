# M108 · Determinant supply by a finite Fermat cover

Let $K,m,L,C$ be as in [M107](vi-elliptic-symmetric.md). Write $N=2m-2$. Suppose an effective polarizable Hodge structure $V$ has $K$-rank $2\le r<N$, signature $(r-1,1)$. The rank $r=N$ is also allowed with the compatible rational polarization of the curve ball. Then the entire rational Hodge plane

$$ \det_K V\otimes_K L^{\otimes_K(r-2)}\quad\text{in weight }2r-2$$

is algebraic. This applies in particular to non-CM periods, with no assumption on the actual endomorphism algebra. We give a direct argument in high degree; neither birational invariance of all HC nor a high-codimension boundary assertion is used.

## 1. Two finite covers

As in M107 take a degree-$2m$ branch polynomial on the projective line. In the $N$th symmetric product, identified with $\mathbf P^N$ by coefficients of binary forms up to scale, evaluation at the $2m=N+2$ distinct branch points yields linear forms $L_i$ such that any $N+1$ are independent by interpolation. Consider

$$ Z:\quad T^m=\prod_{i=1}^{N+2}L_i(Q)\subset\mathbf P(1^{N+1},2).$$

Choose the nonzero scalar normalizations so that $T=\prod t_i$ on the monic chart. The quotient map $C^N\to Z$ is a morphism: the pullback of the binary coefficient bundle is $\mathcal O(1,\ldots,1)$ on the product of the base lines; the root product is a section of its square. It is finite since the composition with the finite projection to $\mathbf P^N$ is finite. The source group is $\ker(\prod:\mu_m^N\to\mu_m)\rtimes S_N$. The generic fibers are its orbits, and $Z$ is normal by the reduced branch and hypersurface codimension criterion, so the quotient identification holds everywhere. In particular $\det_K H^1(C)_{\rm prim}$ is invariant. The Künneth signs again give the ordinary exterior power. Compare [Sheng–Xu–Zuo §§3.1–3.2](https://arxiv.org/pdf/1211.3646#page=16) for this symmetric-product quotient mechanism in a different range.

Take a relation $\sum c_i L_i=0$, with all $c_i\ne0$. The smooth Fermat $N$-fold $D_m^N:\sum u_i^m=0$ maps finitely onto $Z$ via

$$c_iL_i(Q)=u_i^m,\qquad T=(\prod c_i)^{-1/m}\prod u_i.$$

Indeed the $m$th powers land in precisely the relation hyperplane, so determine $Q$ linearly. There is no common zero. $T$ has the required relative degree two. Each generic $T$ is obtained by changing one choice of $m$th root.

## 2. Algebraicity on the upper source

All rational Hodge classes on products of Fermat varieties of fixed degree $m=4$ or $6$ and the matching elliptic curve are algebraic. Here are the needed details of the [Shioda–Katsura product construction](https://doi.org/10.2748/tmj/1178229881). To reach the Fermat $(a+b)$-fold from the product of the Fermat $a$- and $b$-folds, $a,b\ge1$, write coordinates $(x,u),(y,v)$ so that $\sum x_i^m=-u^m$, $\sum y_j^m=-v^m$. Send the pair to $[vx:\epsilon uy]$, $\epsilon^m=-1$. This is generically finite and dominant: for a general target the sum on either block is nonzero, and scaling permits the choices $u=v=1$ in the source. Its base ideal is exactly $(u,v)$ in local frames since the other coordinates have no simultaneous zero. Blow up that smooth product of coordinate sections to resolve it. The blowup cohomology adds only a Tate shift of a product of lower-dimensional Fermat varieties, with algebraic maps in both directions. Use generically finite pullback and pushforward divided by degree, and strong induction on the sum of squares of dimensions of nonelliptic factors of dimension $\ge2$. This includes additional factors throughout.

The Fermat curves decompose on $H^1$ into one-dimensional embedding lines for their diagonal groups over $K$; the labels are triples of nonzero residues with sum zero modulo $m$, holomorphic for positive representatives summing to $m$, antiholomorphic for $2m$. This follows by the monomial adjunction basis and conjugation. No triple is self-conjugate: that would require three entries $m/2$. The pairs thus give two-dimensional rational Hodge summands, each isomorphic to the CM elliptic $H^1$ up to labeling. The group projections and all weight-one isomorphisms are algebraic. On a power of that elliptic curve, a Hodge monomial has equal numbers of the two lines; pair these slots by divisors using the polarization and $K$-endomorphism idempotents over $K$. Descent follows because extending coefficients is faithful for the rational space modulo rational cycle classes. This proves the product claim without relying on a general statement about CM varieties.

## 3. Exact invariant transfer and removal of spare lines

Tensor each cover with $E^{N-2}$, and call the two maps $\pi,\tau$ respectively. For the quotient, $\pi^*$ identifies rational cohomology of the quotient with invariants on the smooth product: the fibers are finite, the invariant direct image is the constant rational sheaf and averaging is exact. It is an isomorphism of mixed Hodge structures onto that summand by functoriality and strictness. Thus an invariant rational Hodge tensor descends to $\eta$. Then $\tau^*\eta$ is algebraic by §2. Take a smooth projective resolution of a component of the fiber product dominating the first smooth product, with projections $p,q$. The maps to the quotient agree, so

$$\pi^*\eta=\frac1{\deg p}p_*q^*\tau^*\eta.$$

This is an equality on the entire source by the projection formula. Pullback between smooth varieties and pushforward are algebraic correspondences. The argument used no resolution-invariance of Hodge classes in arbitrary codimension.

By the period-and-spare-line argument in M107, $H^1(C)_{\rm prim}=V\oplus (L^+)^{\oplus(N-r)}$ after choosing a suitable curve, with $L^+$ the positive elliptic $K$-line. Project to one ordered determinant component and contract each spare positive line against a negative one. Each such contraction is nonzero in both embeddings and algebraic, giving precisely the stated plane up to Tate shift. The balanced type is $(r-1,r-1)$, not $(r,r)$.

**Consequence.** Write $P_j(V)=\bigwedge_K^jV\otimes_K L^{\otimes(j-1)}(j-1)$ for $1\le j\le r$. These are effective weight-one structures. The perfect exterior pairing produces $P_{r-j}\simeq P_j^\vee(-1)$ after trivializing the weight-zero determinant by this theorem (with the evident $K$-duality). Algebraic identifications for $P_j$ therefore give algebraic identifications for $P_{r-j}$: use the determinant tensor, coevaluation, polarized contractions and projections of the tensor slots. For $r\le5$ this treats all $j$ by M107, the weight-one identity and the determinant. For $r=6$ the first missing degree is $j=3$, unless extra structure is available. The individual determinant is not a proof for all products of unrelated Hodge structures.

# VI · Two Fano transfers for invariant sextics, and rank-one germs from a common abelian factor

All varieties are complex and cohomology and cycles have rational coefficients, unless a complex eigenspace is indicated. Let $X=(F=0)\subset\mathbf P^5$ be smooth of degree six, $\tau[x:y]=[-x:y]$ with three coordinates in each block, $F(-x,y)=F(x,y)$, and $P=H^4(X)_{\rm prim}$, $H=P^\tau$. Geometric support means vanishing **off** a closed set, not nonzero restriction to it.

**Results.**

1. If $F=f(x)+g(y)$, with arbitrary smooth plane sextics, **all 1,282 dimensions of $H$ are obtained from $H^2$ of smooth projective surfaces by algebraic correspondences of codimension three**. The join contributes 400; the other 882 come by contracting two copies of the same elliptic curve in correspondences from uniruled threefolds. One also gets 882 anti-invariant dimensions. This is the block **sign** involution, not the exchange involution on a sum of identical forms.
2. If $F=f(x_1,x_2)+g(x_3,y)$ with $g$ even in $x_3$, $H$ is geometrically supported on a divisor, now allowing genuine mixed terms. In this statement we do not assert a surface parameterization. In both cases every rational Hodge vector of $H$ is algebraic.
3. In the first family there are fourfolds arbitrarily close to Fermat with $b_2=1$, exactly **one** rational primitive Hodge line, and full infinitesimal Hodge rank **286**. In particular every local branch for this marking in the full sextic space has codimension at least 286. There are also examples of rank 218 on larger parameter germs. The line is algebraic and its primitive integral square can exceed any prescribed bound. No assertion of equality between branch codimension and tangent codimension is needed. We give the actual jet calculations excluding *all* additional rational lines, including anti-invariant ones.

These are special families. They do **not** include the rank-416 test of [IR1–4](iv-involution.md) on the ternary split locus; see VI7. No general invariant coniveau or rational HC is assumed. For context see [Voisin, §3, (16) and Lemma 3.5](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/coniveauchow.pdf), [Diamond, introduction](https://arxiv.org/html/2603.29157#S1) and [van Geemen–Izadi, §§3–4, especially §4.4](https://arxiv.org/pdf/math/0008170#page=11). The last is motivation for using half twists; the transfers below use actual correspondences. We prove surjectivity, not the extra proportionality of polarizations in Voisin's Definition 0.3.

## VI1 · What the quotient does and does not give

Write $F=f(x)+b(x,y)+c(x,y)+g(y)$ with middle bidegrees $(4,2),(2,4)$. The endpoint curves $C_f,C_g$ are smooth plane sextics: the transverse derivatives vanish on the two coordinate planes, so the pure forms cannot vanish identically or have singular zeros. The graph of recording the two projective directions on $X$ is its blowup along the two disjoint curves. In fact near either endpoint this is the blowup of the ideal of the three missing coordinates. It lies in the projective **lines** bundle of $\mathcal O(-1,0)\oplus\mathcal O(0,-1)$ over $B=\mathbf P^2\times\mathbf P^2$. In fiber coordinates $[u:v]$ the map back is $[ux:vy]$. The substituted equation cuts out the graph: along each endpoint it has a simple transverse base derivative, so there is no extra component or multiplicity.

The quotient by $\tau$ is the smooth fourfold
$$
Y:\quad f s^3+b s^2t+c st^2+g t^3=0,\qquad
[s:t]=[u^2:v^2],\qquad
Y\subset W=\mathbf P_B(\mathcal O(-2,0)\oplus\mathcal O(0,-2)).
$$
This follows on the two affine fiber charts by taking invariants; off the endpoints the quotient is étale and at them the same base derivative works. With $a,d$ the plane hyperplanes and $\xi=c_1(\mathcal O_W(1))$, $[Y]=3\xi$, not the pullback of a divisor on $B$. The relative Euler sequence gives $K_W=-2\xi-a-d$. In particular
$$2K_Y=(s=0)|_Y+(t=0)|_Y.$$
So $Y$ is **not** uniruled: a dominant generically finite rational map from a product with $\mathbf P^1$ would pull its nonzero bicanonical section back nontrivially, extending over codimension two on a smooth projective source, an impossibility. Merely projecting to the two planes has not produced a Fano fourfold. By the blowup formula and finite quotient invariants $H^4(Y)$ is $H$ plus five Tate lines (one ambient and two from each curve); the involution acts trivially on the exceptional projective bundles.

## VI2 · Transfer facts used below

For a finite group $G$ acting on a smooth projective $M$, pullback from $Q=M/G$ identifies $H^j(Q)$ with $H^j(M)^G$. Indeed the finite map has no higher direct images of the constant sheaf by proper base change, and the invariant summand of its direct image is constant by transitivity on fibers. If $T\to Q$ is a smooth projective resolution, the graph correspondence of $M\dashrightarrow T$ in the pullback direction maps $H^j(T)$ **onto at least** this invariant space. Resolve the graph, with projections $p$ to $M$ and $r$ to $T$. A class from $Q$ pulled to $T$ and sent by $p_*r^*$ gives its pullback to $M$, since $p_*p^*=1$. This avoids assuming functoriality for arbitrary compositions of rational maps.

When $T$ is uniruled of dimension $j=3$ or $4$, use a generically finite dominant rational map $\mathbf P^1\times L\dashrightarrow T$, $L$ smooth projective of dimension $j-1$ (cut down a dominating family of parametrized rational curves and resolve its compactification). Resolve indeterminacies by smooth blowups. Pushforward from the resolution is onto by the degree formula.

* For $j=3$, $H^3(T)$ comes from $H^1$ of finitely many smooth curves by codimension-two correspondences. Blowups contribute only $H^1$ of curves with a Tate shift. The product contributes $H^1(L)(-1)$ and $H^3(L)$, the latter by hard Lefschetz from the former. Restriction $H^1(L)\hookrightarrow H^1(D)$ to a smooth ample curve splits by polarizability, and any rational Hodge retraction is induced by a divisor on $D\times L$ by duality and Lefschetz $(1,1)$.
* For $j=4$, $H^4(T)$ comes by algebraic correspondences from $H^2$ of smooth projective threefolds with shift $(-1)$ and from Tate classes. Indeed $H^4(L)$ is an ample multiple of $H^2(L)$ and the other product term is $H^2(L)(-1)$. Centers of dimension at most two contribute $H^2(-)(-1)$ or Tate classes; one may enlarge a source by a projective space and use a section if necessary. The correspondence from a threefold has codimension four, hence projects to dimension at most three on the target. This proves support even after further degree-preserving algebraic correspondences of fourfolds, by composing cycles first. It does not require an algebraic inverse Lefschetz operator on a threefold.

In either conclusion, any rational Hodge class in the image is algebraic in the indicated degree: split the map onto its image as rational polarizable Hodge structures, lift and apply Lefschetz $(1,1)$ to the degree-two sources in the fourfold case. We will use this also for products of two curves as sources. To justify uniruledness we use only the log Fano theorem ([Zhang, Theorem 1](https://arxiv.org/html/math/0408301v3#C0.Sx1); uniruledness alone suffices). The weighted **threefold and fourfold quotient models** used below have smooth punctured cones by the displayed equations and smoothness of the forms. The only nonfree weighted charts on them are isolated scalar sign quotients in dimension three: for weights $(1,1,1,2,2)$ at the three simple roots on the weight-two line. These are klt (also seen by blowing up the vertex of the cone over the quadratic Veronese plane, with discrepancy $1/2$). For weights ending in $(2,3)$ both high coordinates must be nonzero if the weight-one coordinates vanish, and for a sole last weight three its coordinate point is avoided. Adjunction gives $K=\mathcal O(6-\sum w_i)$ as a rational divisor, by the weighted volume form on the free locus and extension in codimension at least two. Thus in each instance $-K$ is ample, and smooth projective models are uniruled by birationality.

## VI3 · Two ternary blocks: surfaces for the whole invariant system

Fix $F=f(x)+g(y)$, a primitive sixth root $\zeta$ and $\eta^6=-1$. Put $S_f=(z^6+f(x)=0)\subset\mathbf P^3$ and similarly $S_g$ with coordinate $w$. The deck generator multiplies the extra coordinate by $\zeta$. The map
$$
 S_f\times S_g\dashrightarrow X,\qquad ([x:z],[y:w])\longmapsto[wx:\eta z y]
$$
is generically six-to-one: off the zero blocks and branch divisors one chooses a sixth root for the first coordinate scaling, determining the second, and the diagonal deck group gives all choices. The base ideal is $(z,w)$ in local trivializations near $C_f\times C_g$; blowing up there gives a morphism $m$ with blowdown $p$ to the product. Write $P_k$ for the $\zeta^k$ eigenspace of scaling the $x$ block, subscripts on $S$ cohomology for deck eigenvalues. The two independent deck actions lift to the blowup, inducing inverse and direct $x$ scalings respectively. On the exceptional contribution both act trivially by the projective bundle formula. Thus for $k\ne0$,
$$
 p_*m^*:P_k\ \simeq\ H^2(S_f)_{-k}\otimes H^2(S_g)_k. \tag{1}
$$
Indeed $m^*$ is injective, the only matching Künneth term is displayed, and each side has dimension 441. For clarity, the Griffiths residue counts use $R=\mathbf C[x_1,x_2,x_3]/(x_i^5)$ at Fermat, with dimensions in degrees $0$ to $12$ equal to
$$1,3,6,10,15,18,19,18,15,10,6,3,1.$$
The $k$th surface character has graded pieces $z^{k-1}R_{3-k+6j}$, $j=0,1,2$, $1\le k\le5$, totaling 21. On $X$ the residue numerator of bidegree $(r,6j-r)$ has character $r+3$ modulo six, the extra three from the volume. Convolution gives 400 in character zero and 441 in each other character. The counts persist by smooth connected variation. The inverse in (1) is $m_*p^*/6$ on this summand.

In character zero the join gives
$$H^1(C_f)\otimes H^1(C_g)(-1)\ \simeq\ P_0.\tag{2}$$
Here and below the indicated Tate shift applies to the tensor. On the blown-up $X$ of VI1 the strict transform $J$ of $f=0$ is the projective line bundle over $C_f\times C_g$ joining the two directions. For the bundle map $q$, inclusion $j$ and blowdown $\pi$, take $\pi_*j_*q^*$. The Gysin class $j_*q^*u$ restricts to zero on either exceptional divisor: the intersection is a transverse section in $J$, and on the exceptional side the pushforward uses $H^1(C)\to H^3(\mathbf P^2)=0$ on the opposite factor. Hence the class is pulled back from $X$ by the blowup formula. It pairs trivially with the ambient square, since $q_*j^*\pi^*h^2$ is a sum of plane classes. The strict transform has class $6\pi^*h-6E_f-6E_g$ by order six at each endpoint on $X$; its degree on the ruling is $-6$. Self-intersection therefore multiplies the source intersection pairing by $-6$. This proves injection, hence (2) by the dimension count, as well as support on the join. All these maps vary by algebraic incidences on the smooth split family.

**The other characters.** For $e=2,1$ respectively take the elliptic curves
$$
 E_2:\ u^3=a^3+b^3\ \subset\mathbf P^2,\qquad
 E_1:\ u^6=a^3+b^2\ \subset\mathbf P(1,2,3).
$$
They are smooth of genus one by adjunction (the second avoids the orbifold points). Act on $u$ by $\zeta^e$, fixing $a,b$. At a point $u=0$ the tangent multiplier is $\zeta^e$, so the two $H^1$ characters are $e,-e$, once each. On $S_f\times E_e$ act diagonally, with generator $z\mapsto\zeta z$. Its quotient is birational to the following threefold, in each case:

| $e$ | weighted equation | last two coordinates |
|---|---|---|
| 2 | $-f(x)=r^3+s^3$ in $\mathbf P(1,1,1,2,2)$ | $(z^2a/u,z^2b/u)$ |
| 1 | $-f(x)=r^3+s^2$ in $\mathbf P(1,1,1,2,3)$ | $((z/u)^2a,(z/u)^3b)$ |

The omitted coordinates are $x$. The formulas respect both scalings. Generically each choice of $z$ determines the point of $E_e$ after putting $u=1$; the six choices form one orbit. By VI2 the invariant $H^3$ is obtained from curves. More precisely, compose with the group average so the image is exactly
$$
 (H^2(S_f)_{-e}\otimes H^1(E_e)_e)\ \oplus\ (H^2(S_f)_e\otimes H^1(E_e)_{-e}), \tag{3}
$$
since $H^1(S_f)=H^3(S_f)=0$ by Lefschetz and duality. Do the same for $g$ with the **same** $E_e$. Take exterior products of the correspondences, pull back along the elliptic diagonal and integrate over that elliptic factor. This is algebraic refined intersection and pushforward, changing codimension four to three on the product of two source curves times $S_f\times S_g$. Its cohomological effect on the two elliptic factors is cup product and trace. The two opposite characters pair perfectly, so the image on the tensor of the source $H^1$'s is the sum of the two tensor spaces in (1) for $k=\pm e$. One may precompose with the $H^1$ projectors on the curves, the diagonal minus the two point projectors. Composing with $m_*p^*/6$ proves the assertion. All constructions with an opposite pair of characters are rational: separate eigenlines were used only to check surjectivity after complexification.

Finally $\tau$ is the cube of block scaling, so $H_{\mathbf C}=P_0\oplus P_2\oplus P_4$. Equations (2) and (3) for $e=2$ give the promised surface correspondences. The case $e=1$ covers $P_1\oplus P_5$; $P_3$, which contains $(4,0)$, has not been covered. The surfaces can be taken in a finite disjoint union. Each codimension-three cycle on a surface times $X$ projects to dimension at most three on $X$.

## VI4 · A mixed-term family without a ternary splitting hypothesis

Now split as $f(x_1,x_2)+g(x_3,y)$, $g$ even in $x_3$. Smoothness implies that $f$ has simple projective zeros and $g=0$ is smooth. In particular $g(x_3,0)=a x_3^6$ with $a\ne0$ (otherwise the coordinate point is singular by parity). Use the same degree-six blowup map as above, with $S_f$ a curve and $S_g$ a threefold. Let $\sigma$ negate $x_3$ on $S_g$. Here $\tau$ lifts to the cube of the **second** deck action times $\sigma$. The blowup center is six points times a sextic surface and contributes shifted $H^2$ of surfaces. The non-middle product terms in $H^4$ are algebraic by weak Lefschetz and duality. By $m_*m^*=6$ it remains to support the parts
$$H^1(S_f)_{-k}\otimes H^3(S_g)_k^{\sigma=(-1)^k}$$
for $1\le k\le 5$ (the invariant $H^1$ of $S_f$ vanishes by the quotient $\mathbf P^1$).

* For $k=2,4$ the second factor descends under **both** $w\mapsto-w$ and $\sigma$. With coordinates $v=x_3^2,u=w^2$ the quotient has equation $u^3+g(\sqrt v,y)=0$ in $\mathbf P(1,1,1,2,2)$; the expression is polynomial by parity. These coordinates give the quotient by taking the invariant homogeneous ring. The punctured cone is smooth by the chain rule and smoothness of $g$ (at $v=0$ use smoothness of $g(0,y)$), and the three roots on the weighted line are simple. VI2 gives curve sources for the required $H^3$.
* For $k=3$ quotient $S_g$ just by the order-three deck subgroup. The equation is $u^2+g=0$ in $\mathbf P(1,1,1,1,3)$ with $u=w^3$, again a Fano threefold. These curve sources tensored with $H^1(S_f)$ give surface sources, projecting onto the appropriate rational summands by deck and sign averages.
* For $k=1,5$ the rational pair in $H^1(S_f)$ is four copies of $H^1(E_1)$ respecting deck actions. Indeed ternary residues of degree three give multiplicity four at character 1 and zero at 5 in $(1,0)$; the reversed counts hold in $(0,1)$. A basis over $\mathbf Q(\zeta)$ thus gives the Hodge isomorphism and it is realized by divisors on products of curves. On $S_g\times E_1$ use the same diagonal quotient formula as in VI3 with $-g=r^3+s^2$ in $\mathbf P(1,1,1,1,2,3)$. This time it is a Fano **fourfold**. Apply VI2 in degree four, then the curve correspondences and $m_*p^*$; the required tensor pair is in the resulting span. Künneth projection to the curve $H^1$ and the required finite group projections are algebraic.

Thus all of $H$ comes from supported classes. A closed union of the images of the correspondences is contained in some hypersurface section, of unspecified twist. This both supports $H$ and detects each of its nonzero rational $(2,2)$ classes: the class is a pushforward from the support and its primitive self-pairing is positive. The same statements hold in VI3. Within **each** of these subfamilies some common twist exists even without computing it: at each fixed twist the condition of supporting $H$ by a section is closed in the smooth base. Indeed in the projective bundle of sections the condition is inclusion in the image of $H_4$ of the section by duality and the support exact sequence. It is constructible by proper base change and stratification. The kernel of restriction to a special section is contained, in local flat coordinates, in the nearby kernels: a zero stalk of the restriction of any flat class means zero on a neighborhood, and one takes a finite basis. Dualizing gives the required specialization direction. Projectivity and the impossibility of covering an irreducible complex open by countably many proper closed sets give the assertion. This is the closedness argument of [IR5](iv-coniveau.md), without its generic-detection premise.

## VI5 · Common factors of the two Jacobians: making just one line survive

Return to the ternary split. We construct actual marked germs through $f_0=g_0=x_1^6+x_2^6+x_3^6$ (rename variables on the second side). Two independent isometric copies of a common rational Hodge summand of weight one are used, not an assumed Hodge class on an unspecified fourfold. Here are the relevant dimensions:

| dimension $m$ of the common $(1,0)$ space | dimension of our germ in the product of two local plane-curve slices | infinitesimal rank in the full fourfold space |
|---:|---:|---:|
|2|3|286|
|1|19|218|

### Coordinates, pairings and rational frames

Use the ternary capped ring $R$ of VI3; $[\ ]$ means coefficient of $x_1^4x_2^4x_3^4$ in it, with the analogous convention in the product ring. Each plane equation varies by $\delta\in R_6$ using the capped representatives. This is a local 19-dimensional slice to coordinate changes, since the missing sextics are the linear multiples of the partials. Trivialize cohomology flatly near the center.

We use the classical Griffiths primitive residue theorem and differentiation on fixed tubes, as in [PS1](iv-period-square.md) and [Villaflor Loyola, §§6–7](https://arxiv.org/html/1812.03964v4#S7). At Fermat capped monomials give **pure** classes, not just graded representatives: the diagonal sixth-root characters (exponents plus one) are distinct and occur once on primitive cohomology. Use unscaled residues of the monomial times the projective volume divided by the equation to power $j+1$ for the $j$th piece. On the curve the pieces are $R_3,R_9$. On $S_f$ in characters $k=1,2,3$ they are $R_{3-k+6j}$ with the fixed factor $z^{k-1}$ understood. The graded derivative is multiplication by $-(j+1)\delta$.

In these coordinates the cup pairing $R_3\times R_9$ is a fixed nonzero multiple of $[pq]$. Indeed characters force complementary exponents; differentiating isotropy of $F^1$ identifies the constants for any two cubics whose product divides the socle monomial, using the complementary sextic direction. Any two capped cubics have a common such neighbor: the remaining caps after taking their coordinatewise maximum sum to at least six. Likewise the pairing on $R_6$ in character 3 of the surface is a nonzero multiple of $[pq]$: differentiate orthogonality of the top line and middle piece, using the top generator $z^2$ and the consecutive multiplication maps. For the fourfold the middle pairing is a nonzero multiple of socle multiplication as well: differentiating orthogonality of $(3,1)$ to $F^2$, and of $(4,0)$ to $F^1$, moves two successive sextic factors to the other argument, up to fixed nonzero scalars. Products of two sextics span the middle piece.

The Fermat curve's rational $H^1$ is a sum of ten isomorphic two-dimensional Hodge structures. Indeed the characters of the diagonal group occur in conjugate pairs, with character field $K=\mathbf Q(\zeta)$ (no degree-three numerator gives a self-conjugate character). Each pair gives a rational summand with one holomorphic line; copies of the rank-one $K$-space become isomorphic as Hodge structures by choosing the embedding or its conjugate. Fix a polarized rational subspace $D$ of dimension $2m$ from such summands. On each curve independently choose a rational Hodge isometric embedding of $D$ obtained by acting by a Hodge isometry of $H^1$. In a common basis of $D^{1,0}$ and a dual basis of $D^{0,1}$ scaled to absorb the common residue pairing constant, record the columns of the embeddings by
$$A=(A_1,\ldots,A_m)\in R_3^m,\qquad B=(B_1,\ldots,B_m)\in R_9^m,\qquad [A_i B_j]=\delta_{ij}.$$
Subscripts $x,y$ will distinguish the two frames.

**Density used for the certificates.** These rational choices are Zariski dense in the complex variety of frame pairs with just the displayed duality, independently on both sides. In fact the rational Hodge endomorphism algebra is $M_{10}(K)$: a two-dimensional summand has this quadratic endomorphism field (the real endomorphisms preserving the two types are complex scalars). After extension to $\mathbf R$ this gives all complex matrices on $(1,0)$; the polarization adjoint is defined over $\mathbf Q$. Rational skew-adjoint elements are therefore dense in the real skew-adjoint space. Their Cayley transforms are dense in the unitary group for the positive Hodge metric, since the chart omitting eigenvalue $-1$ is dense. This unitary group is complex Zariski dense in $\mathrm{GL}_{10}$ by complexifying its Lie algebra. The latter acts transitively on the normalized frames by its action on $R_3$ and the dual action on $R_9$ (complete the columns using the common kernel of the covectors). In particular the frame variety is irreducible. A modular computation at general **dual**, not necessarily real, frames can thus prove a nonempty open for rational Hodge embeddings. It does not itself give the Betti marking.

### The germs and the class

Write the varying curve $F^1$ in flat coordinates as the graph of $G(\delta):R_3\to R_9$; this map is symmetric under the trace duality by isotropy. Impose on both curves, with the **same** symmetric $m\times m$ parameter $T$ near zero,
$$G(\delta) A=B T. \tag{4}$$
Equivalently the common varying holomorphic subspace in $D$ is spanned by the columns corresponding to $A+B T$ in each embedding. It and its conjugate are complementary near zero, so the embeddings identify a common rational sub-Hodge structure. There are $10m-\binom m2$ independent target coordinates in (4), since evaluation on the $A_i$ of a symmetric form has only the symmetry constraints on their span. The derivative in $\delta$ is $u\mapsto(-uA_i)_i$. It has full target rank on a nonempty open by the certificates below. Thus (4) gives a smooth germ of the tabulated dimension by the implicit function theorem; forgetting $T$ loses no directions since $B$ has independent columns. For $m=2$, $T$ itself is a local coordinate. No isogeny theorem for general Jacobians is used.

The inverse alternating pairing of $D$ gives a nonzero rational tensor in the two copies of curve cohomology, of type $(1,1)$ throughout the germ. Apply (2) to get the flat primitive Hodge line $\mathbf Q\gamma$. It is algebraic also directly by Lefschetz $(1,1)$ on $C_f\times C_g$ and the join. At Fermat its middle residue vector has the two blocks
$$
 \beta_{3,9}=c\sum_i A_{x,i}\otimes B_{y,i},\qquad
 \beta_{9,3}=c'\sum_i B_{x,i}\otimes A_{y,i},\qquad cc'\ne0. \tag{5}
$$
Here no unproved matching of period normalizations is needed. The join at Fermat is diagonal in the monomial characters on $R_3\otimes R_3$ and the corresponding middle blocks, with nonzero entries by (2); the equivariance uses all coordinate sixth roots. Differentiate the join map as a morphism of variations on the split base. Multiplication in the first factor taking a cubic monomial $p$ to a capped degree-nine monomial $s$ identifies their diagonal constants up to a fixed nonzero ratio from the pole indices. For any two cubic monomials a common $s$ divisible by both exists by extending their coordinatewise maximum within the caps. Thus for fixed second monomial the initial constant is independent of the first, and similarly for the second. Every degree-nine monomial arises by such multiplication. The constants on each of the two middle blocks are consequently uniform. Applying this to the inverse pairing gives (5).

## VI6 · Excluding other flat Hodge vectors: the two-dimensional factor

We first handle $m=2$. Use (1) and (2) to test a rational primitive class Hodge **throughout** (4). Character zero corresponds by the curve cup pairing to a Hodge map $H^1(C_f)\to H^1(C_g)$. For $k\ne0$ use the surface pairing of opposite characters to view its $k$th component as a type-preserving map $H^2(S_f)_k\to H^2(S_g)_k$. These maps are flat in the respective trivializations. For $k=1,2$ testing this one direction suffices since conjugation treats $6-k$. Character 3 is real.

**Graph tests.** For the curve ($k=0$) and characters $k=1,2$, there are two Hodge pieces, of dimensions $(a,b)=(10,10),(6,15),(3,18)$ respectively. At zero a candidate map is block diagonal, say $(U,V)$ in these pieces. If $L_x,L_y$ are the top filtration graph matrices, then on every arc in the common $T$ coordinates, for each coefficient $n\ge1$,
$$ V L_{x,n}=L_{y,n} U. \tag{6}$$
Using the first and second coefficients below gives solution dimensions $1,0,0$, respectively. The first dimension is at least one by the common factor, so these bounds suffice.

**The real self-opposite character.** Here the dimensions are $(1,19,1)$. Write $l_x,l_y$ for the top periods, with the constant numerator $z^2$ or $w^2$. In both factors the values of the line span the entire 21-space: already the coefficients through order four, together with the value at zero, span by the certificate. For a flat real Hodge map $M$ the cup adjoint $M^*$ is also Hodge. On the top line $M^*M$ acts by a continuous eigenvalue, hence a constant $\lambda$. This is nonnegative and zero exactly when the line is killed, by positivity of the pairing with the conjugate on $(2,0)$. If zero, spanning gives $M=0$. Otherwise spanning gives $M^*M=\lambda I$. Then $M l_x(t)=c(t)l_y(t)$ with $c(0)\ne0$. Differentiating and pairing the first derivatives with one another at zero shows their complex bilinear Gram matrices must be proportional: the value of the top line pairs trivially with itself and its first derivatives. The certificate gives **nonproportional** matrices on the three symmetric coordinate directions. Thus there is no nonzero map. We did not assume a period-domain theorem or a standard conjecture for K3 correspondences.

### Exact jet rule and certificate

Here is the reduction used for all four tests. For $k=0,1,2,3$ use each capped top monomial $p$ of degree $3-k$ (omit the extra coordinate for $k=0$, otherwise keep its fixed factor of exponent $k-1$). Along $\delta(t)$ with zero constant term expand the simple pole. In order $n$ and power $1\le s\le n$, for a monomial $x^a$ in $p[t^n]\delta(t)^s$, put $a_i=6d_i+e_i$, $0\le e_i\le5$, and $j=s-\sum d_i$. Discard terms with any $e_i=5$. In piece $j$ add its coefficient times
$$
 (-1)^s\frac{j!}{s!}x^e\prod_{i=1}^3\prod_{h=0}^{d_i-1}\frac{a_i-5-6h}{6}. \tag{7}
$$
Indeed reducing a coordinate power at pole $s+1$ multiplies by $(a_i-5)/(6s)$ and drops the exponent by six, by the exact derivative of the numerator divided by the equation to power $s$. A terminal exponent five gives zero (or use the missing trivial diagonal character). The remaining capped monomial is pure by the Fermat character calculation. Terms outside the available pieces cannot survive. This computes actual flat period coefficients, not successive infinitesimal symbols.

For period blocks $P_0(t),P_1(t)$ with constants $I,0$, use $L=P_1P_0^{-1}$. At order $n$ in (4) first set the unknown coefficient of $\delta$ to zero; it then adds just $-\delta_n A$ to $L_n A$. Solve for it in 19 independent rows, updating also $P_{0,n}$. The code checks the redundant coordinate. The first three arcs use a basis of symmetric $T$, then further lines suffice for the required lower bounds on spans/ranks. We need not assume their jets exhaust all equations.

The following standalone JavaScript is the integer-minor certificate. It works modulo 101 with monomial code $i+32j+1024k$ (each exponent before reduction is $\le19$). Modular inversion uses only nonzero pivots. All intermediate integer operations are exact as numbers: after each multiplication in the reduction the result is reduced, matrix inner dimensions here are at most 21, and even the seed update is below $2^{46}$. The test frames lift over $\mathbf Z_{(101)}$ using the same frame normalization and invertible minors. All jet operations are rational there with unit denominators, so the nonzero minors give characteristic-zero open conditions. In particular this is not sampling real periods. The last two output rows are used in VI7.

```js
const q=101, seq=n=>Array.from({length:n},(_,i)=>i), mat=(r,c)=>seq(r).map(()=>seq(c).fill(0)),
 tr=A=>seq(A[0].length).map(j=>A.map(row=>row[j])),
 mult=(A,B)=>A.map(r=>B[0].map((_,j)=>r.reduce((z,x,k)=>z+x*B[k][j],0)%q)),
 sub=(A,B)=>A.map((r,i)=>r.map((v,j)=>(v-B[i][j])%q));
function inv(x){let i=1;while(i<q&&(x*i-1)%q)i++;if(i==q)throw Error('pivot');return i}
function elim(M,n=M[0].length){let r=0,p=[];
 for(let j=0;j<n;j++){
  let k=r;while(k<M.length&&M[k][j]%q===0)k++;if(k===M.length)continue;
  [M[k],M[r]]=[M[r],M[k]];let b=inv(M[r][j]);
  for(let t=j;t<M[r].length;t++)M[r][t]=M[r][t]*b%q;
  for(let i=0;i<M.length;i++)if(i!==r&&M[i][j]){
   const a=M[i][j];for(let t=j;t<M[i].length;t++)M[i][t]=(M[i][t]-a*M[r][t])%q;
  }p.push(j); r++;
 }return p;
}
function inverse(M){const n=M.length,V=M.map((r,i)=>r.concat(seq(n).map(j=>+(i===j))));
 if(elim(V,n).length!==n)throw Error('singular');return V.map(r=>r.slice(n))}
const rank=M=>elim(M.map(r=>r.slice())).length;
let state=7;const rand=()=>((state=state*16807%2147483647)%q);
const R=d=>seq(5).flatMap(i=>seq(5).map(j=>i+32*j+1024*(d-i-j)).filter(x=>x>=0&&x<5120));
const mask=R(12)[0];
const I=d=>R(d).map((_,i)=>R(d).map((_,j)=>+(i===j)));
const cup=d=>R(d).map(m=>R(12-d).map(n=>+(m+n===mask)));
function times(a,d){const m=R(6),t=R(d),s=R(d+6),n=mat(s.length,t.length);
 for(let i=0;i<m.length;i++)for(let j=0;j<t.length;j++){const k=s.indexOf(m[i]+t[j]);if(k>=0)n[k][j]=a[i]}
 return n
}
function frame(){const A=mat(10,2).map(r=>r.map(rand)), C=mat(10,2).map(r=>r.map(rand)),
 B=mult(C,inverse(mult(mult(tr(A),cup(3)),C)));
 const M=tr(I(6).map(v=>mult(times(v,3),A).flat().map(x=>-x)));
 const piv=elim(tr(M)).slice(),L=inverse(piv.map(i=>M[i]));
 return {A,B,solve:U=>mult(L,piv.map(i=>[U.flat()[i]])).flat()};
}
const X=frame(),Y=frame();
const fact=[1,1,2,6,24];
function coeff(P,s,n){const M=new Map();
 for(let i=1;i<=n-s+1;i++)for(const [m,a] of P[i][1])for(const [l,b] of P[n-i][s-1])
 M.set(m+l,((M.get(m+l)||0)+a*b)%q);return M}
function reduction(P,n,k){const d=3-k,r=R(d),b=[r,R(d+6),R(d+12)],H=b.map(v=>mat(v.length,r.length));
 for(let s=1;s<=n;s++)for(const [m,a] of P[n][s])for(let col=0;col<r.length;col++){
  let x=m+r[col],j=s,t=(s%2?-a:a)*inv(fact[s])%q;
  for(let h=1;h<=1024;h*=32){let u=Math.floor(x/h)%32;
   while(u>=6){t=t*(u-5)*inv(6)%q;u-=6;x-=6*h;j--}
  }if(j<0||j>2)continue;const row=b[j].indexOf(x);if(row===-1)continue;
  const v=H[j][row];v[col]=(v[col]+t*fact[j])%q;
 }return H
}
function arc({A,B,solve},T){const P=[[]],H=[[]],G=[[]];
 const tgt=mult(B,T), k3=[];
 for(let n=1;n<=4;n++){
  P[n]=[null,new Map()];for(let s=2;s<=n;s++)P[n][s]=coeff(P,s,n);
  let V=reduction(P,n,0)[1];
  for(let i=1;i<n;i++)V=sub(V,mult(G[i],H[n-i]));
  const u=solve(sub(n===1?tgt:mat(10,2),mult(V,A)));
  P[n][1]=new Map(R(6).map((m,i)=>[m,u[i]]));
  H[n]=reduction(P,n,0)[0];G[n]=sub(V,times(u,3));
  if(mult(G[n],A).flat().some((a,i)=>(a-(n===1?tgt.flat()[i]:0))%q))throw Error('lift');
  k3.push(reduction(P,n,3).flat(2));
 }
 const graphs=[G.slice(1,3)];for(const k of [1,2]){
 const [U,V]=reduction(P,1,k),W=reduction(P,2,k)[1];graphs.push([V,sub(W,mult(V,U))])}
 return {graphs,k3};
}
function morphism(L,R){const a=L[0][0].length,b=L[0].length;
 const M=L.flatMap((U,k)=>{const V=R[k],C=mat(a*b,a*a+b*b);
 for(let i=0;i<b;i++)for(let j=0;j<a;j++){
  for(let t=0;t<a;t++)C[i*a+j][t*a+j]=-V[i][t];
  for(let t=0;t<b;t++)C[i*a+j][a*a+i*b+t]=U[t][j]
 }return C});return a*a+b*b-elim(M).length
}
const T=seq(16).map((_,i)=>{const [a,b,c]=i<3?seq(3).map(j=>+(j===i)):[rand(),rand(),rand()];return [[a,b],[b,c]]});
function data(Z){const V=T.map(t=>arc(Z,t)), arcs=V.slice(0,3).map(v=>v.k3[0].slice(1,20));
 const gram=mult(mult(arcs,cup(6)),tr(arcs)).flat();
 return {graphs:seq(3).map(k=>V.slice(0,6).flatMap((v,i)=>i<3?v.graphs[k]:v.graphs[k].slice(1))),
 gram,span:rank(V.flatMap(v=>v.k3.map(row=>row.slice(1))))}
}
const L=data(X),M=data(Y);
console.log(L.span,M.span,rank([L.gram,M.gram]));
for(let k=0;k<3;k++)console.log(k,morphism(L.graphs[k],M.graphs[k]));
function blocks({A,B}){
 const J=R(5).map(m=>tr(A).flatMap(col=>R(8).map(n=>col[R(3).indexOf(n-m)]||0)));
 const K=tr(B).flatMap(col=>R(1).map(m=>R(10).map(n=>col[R(9).indexOf(n-m)]||0)));
 console.log(rank(J),rank(K));
}
blocks(X);blocks(Y);
```

The span ranks after deleting the initial top coordinate are $20,20$ and the two flattened Gram matrices have row rank 2. The graph output pairs are $(0,1),(1,0),(2,0)$. The last two rows are both $18,6$.

### The one-dimensional factor: a different jet argument

For $m=1$ write the first column simply as $A$. The kernel $K_A=\ker(A:R_6\to R_9)$ has dimension nine on the open used here. With $T=0$ one can vary either curve alone and keep the selected holomorphic vector flat, with all tangent directions $u\in K_A$ integrating by (4). The next small certificate uses just this larger supply of one-sided arcs. It is independent of the character-3 Gram test.

At Fermat write an arbitrary primitive flat Hodge vector at the center as $\beta\in (R\otimes R)_{12}$ by the middle residue isomorphism. If it stays Hodge, differentiating along the first curve alone gives $u\beta=0$ for $u\in K_A$. For an $x$-degree $0\le r\le6$, pair the second factor of its $(r,12-r)$ component against any element of $R_r$ on the $y$ side to obtain $b\in R_r$ on the $x$ side. Then
$$[b u p]=0\quad (u\in K_A,\ p\in R_{6-r}).$$
For a general $A$ the solution space is exactly $A R_{r-3}$, interpreted as zero for $r<3$. This follows from the first rank table below and the inclusion by multiplication. Now take $r=3+j$, $1\le j\le3$, and write $b=A L$ with $L\in R_j$.

Define the linear operator on ordinary ternary polynomials
$$\mathcal D(x^a)=\sum_{i:a_i\ge6}(a_i-5)x^{a-6\mathbf e_i}.$$
Always take capped lifts before forming the inputs to $\mathcal D$. For an actual arc $f_0+t u+t^2v+\cdots$ with $T=0$, pair the fixed curve vector with the simple-pole residue of $Lp$ for $p\in R_{3-j}$. Its quadratic coefficient gives
$$12[A L p v]=[A\mathcal D(u^2 L p)].$$
Indeed the correction contributes at pole two and the square at pole three, reducing once by (7). For $X$, pair $\beta$ with the pole-two residue with numerator $p$ times the chosen complementary $y$ test. At order two the poles are three and four with factors $-2,3$; the pole-four reduction factor is $1/18$ times $\mathcal D$. The unreduced capped pole-four part has type $(1,3)$ and pairs to zero. There are no high $y$ exponents in the test. Hence
$$12[A L p v]=[A L\mathcal D(u^2p)].$$
The two right sides must agree for every $u,p$. By the second rank table, polarized in $u$, this forces $L=0$ in each positive degree $j$ above. Notice the order of multiplication relative to $\mathcal D$; replacing these quadratic coefficients by graded products would lose the test.

Apply the same argument from the other side. Only $A_x\otimes b_y$ and $b_x\otimes A_y$ in bidegrees $(3,9),(9,3)$ remain. Vary $T$ with nonzero derivative in (4), so $u_x A_x=-B_x$ and $u_y A_y=-B_y$ after choosing the unit direction. The $(9,9)$ component of $(u_x+u_y)\beta=0$ gives $B_x\otimes b_y+b_x\otimes B_y=0$, leaving dimension one.

Here is the scalar-factor certificate, separately executable. The first kernel has dimension nine, so it lifts using a unit minor (the $r=6$ row gives annihilator dimension 10, hence kernel dimension $19-10=9$ by perfect pairing). The second table uses all pairs of basis elements of this kernel. The same unit-minor argument and irreducibility of the normalized frames as above allow simultaneous generic conditions.

```js
const q=101, a=[1,7,41,17,4,99,14,66,87,43];
const R=d=>[0,1,2,3,4].flatMap(i=>[0,1,2,3,4].map(j=>[i,j,d-i-j]).filter(m=>m[2]>=0&&m[2]<=4));
const add=(x,y)=>x.map((n,i)=>n+y[i]);
const tr=x=>x.every(n=>n===4)?1:0;
function elim(mat,n){let r=0,free=[],piv=[];
 for(let j=0;j<n;j++){
 const k=mat.findIndex((v,i)=>i>=r&&v[j]%q);
 if(k<0){free.push(j);continue}
 let inv=1; while((mat[k][j]*inv-1)%q)inv++;
 [mat[r],mat[k]]=[mat[k],mat[r]];mat[r]=mat[r].map(x=>x*inv%q);
 for(let i=0;i<mat.length;i++)if(i!==r&&mat[i][j])mat[i]=mat[i].map((x,h)=>(x-mat[r][h]*mat[i][j])%q);
 piv[j]=r++;
 }
 return free.map(j=>Array.from({length:n},(_,i)=>piv[i]===undefined?+(i===j):-mat[piv[i]][j]));
}
const K=elim(R(3).map(l=>R(6).map(v=>R(3).reduce((s,m,i)=>s+a[i]*tr(add(add(m,v),l)),0)%q)),19);
const prod=(L,P)=>R(3).reduce((s,m,h)=>s+a[h]*tr(add(add(L,P),m)),0)%q;
for(let r=0;r<=6;r++){
 const t=[];for(const u of K)for(const p of R(6-r))t.push(R(r).map(b=>R(6).reduce((s,m,i)=>s+u[i]*tr(add(add(m,b),p)),0)%q));
 const e=r<3?0:R(r-3).length;
 const d=r<3?0:elim(R(12-r).map(p=>R(r-3).map(l=>prod(l,p))),e).length;
 console.log(r,elim(t,R(r).length).length,e-d);
}
const D=(m,l)=>m.reduce((s,x,i)=>x<6?s:s+(x-5)*prod(m.map((y,j)=>y-6*(i===j)),l),0)%q;
for(let j=1;j<=3;j++){
 const t=[];for(let i=0;i<K.length;i++)for(let k=0;k<=i;k++)for(const p of R(3-j))t.push(R(j).map(l=>{
 let s=0;R(6).forEach((x,h)=>R(6).forEach((y,g)=>{const b=add(add(x,y),p);s+=K[i][h]*K[k][g]*(D(add(l,b),[0,0,0])-D(b,l))}));return s%q;
 }));
 console.log(j,elim(t,R(j).length));
}
```

For $r=0,\ldots,6$ the two dimensions printed are both $0,0,0,1,3,6,10$ in order. For $j=1,2,3$ the computed nullspace basis is empty each time. Equivalently the three matrices have full column ranks $3,6,10$. The sums use at most $19^2$ terms each bounded by $2\cdot 101^3$ in absolute value. All finite-field operations in this certificate too are exact.

## VI7 · Full rank calculation and the actual rank-one points

At the center multiplication by (5) on degree six has rank equal to the full Hodge-equation differential rank. In fact the derivative against pole-two numerators is the middle functional on products of two sextics up to a nonzero factor; the top-period derivative pairs to zero by type. The middle pairing established above identifies the functional with socle multiplication by $\beta$. This is the same full-space test as in [IR2–3](iv-involution.md), **not** a rank computed only among split deformations. By parity the symmetric form has zero diagonal blocks and the total rank is twice its rank on odd $x$ degrees. These degrees $1,3,5$ map to disjoint bidegrees in degree 18.

* For input degree $(1,5)$ only $\beta_{9,3}$ contributes. For $m=2$, $R_1^{\oplus 2}\to R_{10}$ by the two $B_x$'s is an isomorphism and $R_5\to R_8^{\oplus2}$ by the two $A_y$'s is injective: ranks 6 and 18 in the last rows of the first certificate. Hence the block has rank $3\cdot18=54$. For $m=1$ the corresponding single maps have ranks 3 and 15 on a nonempty open. For example powers nine and three of the sum of the variables have maximal respective ranks, by the ordinary $\mathfrak{sl}_2$ strings on the tensor of three length-five strings: multiplication by $x$ on $\mathbf C[x]/(x^5)$ raises weight $2i-4$ on $x^i$, with lowering $x^i\mapsto i(5-i)x^{i-1}$. The rank conditions are separately open and nonempty on normalized frames since each column can be completed by a dual one. Thus the block rank is 45. The $(5,1)$ block gives the same ranks with roles reversed.
* For $(3,3)$ take dual images in $R_9\otimes R_9$. They are $\sum_i(v A_{x,i})\otimes B_{y,i}$ and $\sum_i B_{x,i}\otimes(w A_{y,i})$ with $v,w\in R_6$, up to nonzero scalars. Their individual dimensions are $10m-\binom m2$ by (4). Their intersection lies in $\langle B_x\rangle\otimes\langle B_y\rangle$ and consists there of **all symmetric coefficient matrices**: on each side the only constraints are symmetry under pairing with the $A$'s and the $B$'s are dual. The rank is thus 35 for $m=2$, 19 for $m=1$.

The resulting ranks are $2(54+35+54)=286$ and $2(45+19+45)=218$. They persist on small germs: the lower bounds are open by minors, and the same upper bounds hold nearby. To see the latter without fixing Fermat coordinates, let $R(f)$ and $R(g)$ be the moving ternary Jacobian rings. The join identifies the holomorphic tensor with its bidegree $(3,3)$ image up to a scalar also in these rings. Indeed, in each fixed pair of polynomial degrees the map on the graded variation is regular locally; alternatively the following multiplication argument avoids any continuity of a monomial normalization. For fixed $q$ on the second curve, the map from $R(f)_3$ to $R(f)_3\otimes R(g)_3$ commutes, via the middle join map, with multiplication by all sextics in the first block. Contract with any functional of the second factor. Any resulting pair of endomorphisms $L_3,L_9$ satisfying
$$L_9(vp)=v L_3(p)\qquad(v\in R(f)_6,\ p\in R(f)_3)$$
is scalar with the same scalar on both degrees near Fermat. At Fermat this follows as follows: for any cubic monomial $p$, all sextic monomials killing $p$ kill $L_3(p)$. For each distinct monomial $p'$ choose a coordinate where $p$ has larger exponent, and a capped sextic multiplying $p'$ nontrivially but killing $p$ (fill that coordinate up to the cap for $p'$, then distribute the rest; the total available capacity is nine). Multiplication by that monomial cannot cancel a surviving term. Hence $L_3$ is diagonal, and the common-multiple argument of VI5 makes both maps scalar. The property persists by upper semicontinuity of kernel dimension in these graded vector bundles; scalar pairs always exist. The fixed derivative ratio between the join's two levels can be absorbed in $L_9$. Applying the argument in both factors gives the stated scalar identification, and multiplying determines both middle blocks. The curve residue duality is still socle duality up to scalar: the same intertwining argument applies to the map comparing the two pairings, by differentiated isotropy. Thus (5) holds with moving dual bases for the common subspace, up to scalars. Surjectivity onto the constrained target in (4) persists by openness of the corresponding multiplication rank (the restriction symmetry always holds), and the elementary upper bounds in the two bullets apply. For $m=1$ the ranks of the single maps cannot exceed 3 and 15 by target/source dimensions.

For either germ VI6 proves that the rational primitive flat part of type $(2,2)$ throughout is exactly $\mathbf Q\gamma$. On a small connected ball of the germ the Hodge locus of each other rational flat vector is proper analytic. Removing these countably many loci leaves a dense set by Baire. The very general points **of this ball** therefore have precisely the two target ranks ($b_2=1$ by weak Lefschetz), the displayed full differential ranks and an algebraic generator. This statement does not claim the full Hodge scheme is reduced or smooth.

Finally the rational choices can produce infinitely many distinct lines already at the fixed center: in the first tensor factor of the inverse pairing the support subspace recovers the chosen image of $D$, and the good choices are dense in a nonempty open of frames. Varying that image avoids any finite list. The integral Hodge lattice at the center is positive definite in primitive degree four, so the squares of primitive integral generators are unbounded. Flat transport preserves the integral lattice and square. In particular the pure-image bounded-family obstruction of [IR4](iv-involution.md) can coexist here with an actual detecting **join**, whose resolution has two-forms. By contrast if a split ternary example has just one rational invariant primitive Hodge line, the sixth-root block scaling acts on it by $+1$: its cube is $\tau$ and its action on a rational line has finite order. Hence the class belongs to $P_0$. Even without a common-factor presentation its odd $(3,3)$ input maps into only two spaces of dimension 19, while the other two odd inputs have dimension 54 each. Thus its full rank is at most $2(54+38+54)=292$. This is a structural reason these constructions cannot settle the 416 case by specializing the common factors.

**Remaining gap.** Neither split realizes a dominant family of the invariant equations of VI1. The two mixed coefficients of the general cubic over $B$ destroy the independent cyclic covers used in (1)–(3); the effective bicanonical divisor prevents simply treating the whole quotient as uniruled. Special support does not spread to a larger base by closedness. The construction has not supplied support on a general invariant sextic, a cycle on the specified rank-416 germs of IR, or a converse from Hodge coniveau alone.

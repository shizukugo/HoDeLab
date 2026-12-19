# Fixed degree windows: a smooth quadric whose class cannot be moved at the same cost

**Statement.** For every integer $N\ge 3$ there is a smooth projective family of connected complex fourfolds over $\mathbf P^1$, with a projective total space and a very ample line bundle $A$, and an integral flat $(2,2)$ class $\alpha$ given by a global algebraic cycle. At $0$ it is the class of one smooth surface of degree **two**. Nevertheless, every signed rational expression for $\alpha_0$ by individually liftable subschemes needs a term of degree at least **$2(N-1)$**. For individually liftable smooth surfaces the sharp bound is **$2N$**.

There is also a nonzero **primitive** integral flat algebraic class $\beta$ with the same bounds, starting with a signed expression by smooth quadrics. A single nonempty effective surface cannot represent a primitive middle class: its pairing with $A^2$ is positive.

Here the cost of a finite rational expression is the maximum of $A^2\cdot[Z]_2$ over its individual terms, with generic lengths in the top cycle of each two-dimensional closed subscheme $Z$. There is no bound on coefficients, denominators or number of terms. A lift means an embedded flat deformation over a local Artin $\mathbf C$-algebra $R$ with residue field $\mathbf C$, along a map to the base sending the local parameter $t$ to **any nonzero** $\tau\in\mathfrak m_R$. Even the choices of $R,\tau$ may differ between terms. This includes first order and all jets $t=v u^e+\cdots$ with $v\ne0$ and length parameter $L\ge e$ in $\mathbf C[u]/(u^{L+1})$. The upper bounds come from actual families, so they also apply when a common nonconstant jet is prescribed.

| Allowed representatives for either class | Least cost |
|---|---:|
| Central, no lifting required, smooth connected terms | $2$ |
| On any finite fiber $t\ne0$, smooth connected terms or arbitrary subschemes | $2(N-1)$ |
| Central, individually liftable, arbitrary subschemes of any Hilbert polynomial | $2(N-1)$ |
| Central, individually liftable, integral or smooth connected terms | $2N$ |

The construction uses the moving-point idea of [D-6](../lemmas/transport.md), but the argument below treats arbitrary fourfold supports, not only products or a prescribed deformation.

## Family and separating functional

Use coordinates $[u:v]$ on the base, $t=v/u$ on its finite chart, and $[x:y:z]$ on $\mathbf P^2$. Blow up $\mathbf P^2\times\mathbf P^1$ at the disjoint sections

$$
p_i=[u:iu+v:i^2v],\qquad 1\le i\le N,
$$

obtaining $Y$. Distinctness is clear on the finite chart and at infinity the points are $[0:1:i^2]$. For finite $t$ the determinant of three rows $(1,i+t,i^2t)$ is $t$ times the nonzero Vandermonde determinant in the three indices. Thus the points lie on $z=0$ at zero and no three are collinear for $t\ne0$ finite. Nothing requires general position at infinity.

Write $H,T$ for the pullbacks of the hyperplane classes of the plane and the base, and $E_i$ for the exceptional divisors. The family is smooth, with the indicated point blowups as fibers: locally at each center it is the blowup of the origin in a relative affine plane, whose two standard charts also commute with the Artin base changes used below. See [Stacks, 0FUT](https://stacks.math.columbia.edu/tag/0FUT). The bundle

$$
B=(N+1)(H+T)-\sum_i E_i
$$

is very ample on $Y$. Indeed the three minors of the two rows $p_i,(x,y,z)$ generate the ideal of the $i$-th section twisted by $H+T$ (locally one coordinate of $p_i$ is a unit). Their blowup graph gives a closed immersion over the original product into an extra $\mathbf P^2$ factor, with hyperplane bundle $H+T-E_i$, by the Rees algebra construction. The fiber product of these graphs is $Y$ since the centers are disjoint. Take Segre with the original two factors as well.

Set $Q=\mathbf P^1\times\mathbf P^1$, let $F,G$ be opposite ruling classes, $F^2=G^2=0$, $FG=1$, and put

$$
\mathcal X=Y\times Q,\qquad A=B+F+G,\qquad c=H-\sum_i E_i.
$$

Pullbacks are implicit. On a surface fiber $Y_s$ one has $H^2=1$, $HE_i=0$, $E_iE_j=-\delta_{ij}$, so $B^2=N^2+N+1$ and $B\cdot E_i=B\cdot c=1$. On $Y_0$ the strict transform $C$ of $z=0$ is a smooth rational curve of class $c_0$. Take

$$
\alpha=cF,\qquad \beta=(c-E_1)(F-G),\qquad
\lambda_s(w)=\int_{\mathcal X_s} w\,H G.
$$

Products of these global algebraic divisor classes restrict to flat integral Hodge classes: in local differentiable trivializations of the smooth proper map, the fiber inclusions are homotopic. Both values of $\lambda_s$ are **one**. Moreover $A_s\beta_s=0$ since $B(c-E_1)=0$ on the surface and $(F+G)(F-G)=0$. Thus $\beta$ is primitive for this very ample class. The central terms are $C\times F$ for $\alpha$, and the four signed products of $C,E_1$ with $F,G$ for $\beta$, using actual ruling lines. Each has bundle $\mathcal O(1,1)$ and degree two.

## A degree bound that sees nonproduct surfaces

For any two-dimensional $Z\subset\mathcal X_s$ cut by a general member of $|G|$ pulled back from $Q$, obtaining $W$. Its equation avoids the associated points of $Z$, so this is a Cartier cut even for nonpure $Z$. With $p$ the projection to $Y_s$, let $\Delta=p_*[W]_1$, an effective curve cycle, possibly zero. By [Stacks, 02TB](https://stacks.math.columbia.edu/tag/02TB), [02T9](https://stacks.math.columbia.edu/tag/02T9) and [02SU](https://stacks.math.columbia.edu/tag/02SU),

$$
\lambda_s([Z]_2)=H\cdot\Delta\ge0,\qquad
\deg_A Z=(B^2+2BF+2BG+2FG)\cdot[Z]_2\ \ge\ 2B\cdot\Delta. \tag{1}
$$

All discarded terms are nonnegative by basepoint freeness. In particular a term seen by $\lambda$ costs at least two. Since $\lambda$ vanishes on the whole rational span of terms on which it vanishes separately, **every** expression for either class has at least one term seen by $\lambda$.

For a nonexceptional integral curve on $Y_s$, write $m$ for its plane degree and $b_i$ for its multiplicities at the centers. Its $B$-degree is $(N+1)m-\sum b_i$.

* At finite $t\ne0$, a line meets at most two centers. For $m\ge2$, restriction to the line through each pair gives $b_i+b_j\le m$ by Bézout. Hence $\sum b_i\le Nm/2$ and the degree is at least $N+2$. The minimum among all nonexceptional curves is $N-1$, attained by a two-point line. Equation (1) proves the claimed lower bound on these fibers.
* At zero, for every such curve other than $C$, restriction to $z=0$ gives $\sum b_i\le m$, so its degree is at least $N$. Consequently if $\deg_A Z<2N$ and $\lambda_0([Z]_2)>0$, the **actual cycle** of the cut and pushforward satisfies

$$
\Delta=kC+\sum_i \ell_i E_i,\qquad k=\lambda_0([Z]_2)\ge1,\quad \ell_i\ge0,\qquad B\cdot\Delta=k+\sum_i\ell_i<N. \tag{2}
$$

## Why a Hilbert lift forces a divisor lift

Suppose $Z$ has a lift $Z_R$. Cutting by the same ruling gives $W_R$ flat over $R$ by the fiberwise nonzerodivisor criterion [Stacks, 00MF](https://stacks.math.columbia.edu/tag/00MF). We show that $\Delta$ lifts to an effective Cartier divisor on $Y_R$. This step prevents lower-dimensional embedded structures or components contracted by $p$ from invalidating the obstruction.

1. For the projective map $p:W_R\to Y_R$ take $\mathcal F=\mathcal O_{W_R}(a)$ twisted by the remaining $\mathbf P^1$ factor, with $a$ large enough for the higher direct images on the special fiber to vanish ([02O1](https://stacks.math.columbia.edu/tag/02O1)). For every finite $R$-module $U$, the higher direct images of $\mathcal F\otimes_R U$ vanish by a composition series and $R$-flatness. Thus $U\mapsto p_*(\mathcal F\otimes_R U)$ is exact and, by finite presentations, equals $M\otimes_R U$ for $M=p_*\mathcal F$. This coherent sheaf is $R$-flat, with reduction $M_0=p_{0*}\mathcal F_0$. Its special one-cycle is exactly $\Delta$ by [02R6](https://stacks.math.columbia.edu/tag/02R6); the twist does not change generic lengths.
2. On $Y_R$ choose a resolution $0\to V_2\to V_1\to V_0\to M\to0$ by vector bundles. Indeed take two successive bundle surjections by [0B5T(2)](https://stacks.math.columbia.edu/tag/0B5T). The kernels are $R$-flat and reduction stays exact. On the regular surface $Y_0$ the second kernel is locally free, and the first kernel is locally free away from finitely many points, by the local global-dimension bound [00OC](https://stacks.math.columbia.edu/tag/00OC). These freeness statements lift: lift a local basis, use Nakayama for surjectivity, then flatness and Nakayama for the kernel. Off those finitely many points $K=\ker(V_0\to M)$ has the same rank as $V_0$ since $M$ has support of dimension at most one. The determinant of $K\hookrightarrow V_0$ is a section of

$$
\mathcal L=\det V_0\otimes(\det V_1)^{-1}\otimes\det V_2.
$$

3. The section extends uniquely across the missing points. Locally these are open charts of the affine plane over $R$; for two centered coordinates $a,b$ the equality $D_a\cap D_b=D$ inside $D_{ab}$ for the local ring $D$ follows because $b$ is regular modulo every $a^j$ and conversely. This is extension of a section of an **already defined** line bundle. At each codimension-one point of $Y_0$ the order of the reduced determinant is the length of $M_0$ there, by elementary divisors over a DVR. Hence the reduced section is nonzero and cuts out $\Delta$ on the smooth surface. By [00MF](https://stacks.math.columbia.edu/tag/00MF) its lift cuts out a relative effective Cartier divisor.

## A three-point obstruction over every Artin base

In (2), $\mathcal L$ must be isomorphic to

$$
\mathcal O_{Y_R}\left(kH-\sum_i(k-\ell_i)E_i\right).
$$

Indeed it is so after reduction, and $\operatorname{Pic}(Y_R)\to\operatorname{Pic}(Y_0)$ is injective. For each small extension with kernel $I$ killed by the maximal ideal, the kernel sheaf on units is additively $I\otimes_{\mathbf C}\mathcal O_{Y_0}$. Its $H^1$ vanishes: $H^1(Y_0,\mathcal O)=0$ by [Stacks, 0FUU](https://stacks.math.columbia.edu/tag/0FUU) with $a=0$ and the cohomology of the exceptional projective lines and of $\mathbf P^2$.

Away from the exceptional curves the section therefore gives a homogeneous polynomial $P$ of degree $k$ over $R$, extending across the omitted plane points by the same two-coordinate argument. Its reduction is a nonzero scalar times $z^k$. For each $i$ with $\ell_i=0$, $P$ vanishes to order at least $k$ along the moving section $p_i$. Indeed the pullback there is divisible by the $k$-th power of the exceptional equation. In coordinates $w=y-i-\tau$, $r=z-i^2\tau$ on $x=1$, substitution $r=w b$ on the blowup makes it divisible by $w^k$; comparing coefficients of $w^d b^j$ for $d<k$ gives membership in $(w,r)^k$ even over $R$.

Thus $\partial_z^{k-1}P$ is a linear form vanishing at each such $p_i$, with **unit** coefficient of $z$ because $k!\ne0$ in $\mathbf C$. Three indices with $\ell_i=0$ would force the determinant of their three rows to vanish, i.e. a nonzero complex constant times $\tau$ would vanish. We conclude

$$
\tau\ne0\quad\Longrightarrow\quad \#\{i:\ell_i=0\}\le2,
\qquad \deg_A Z\ge 2(k+\textstyle\sum_i\ell_i)\ge 2(k+N-2). \tag{3}
$$

For costs below $2N$ this proves the asserted $2(N-1)$ lower bound for **all** Hilbert points. If the top support is irreducible, its projection to $Y_0$ cannot dominate, since then the $B^2$ term alone costs at least $N^2+N+1$. Nor can it project to a point if $\lambda_0\ne0$. Its curve image must therefore be $C$ by (2), so all $\ell_i=0$, impossible. This proves the improved bound $2N$ for integral supports. Smooth connected surfaces are integral; disjoint smooth components would lift separately, as open and closed pieces over a nilpotent thickening.

**Dominant components and escape order.** At any excluded Hilbert point $h$, take the universal family over each quotient $\mathcal O_{\mathrm{Hilb},h}/\mathfrak m_h^j$. The argument forces $t=0$ in every quotient and hence in the local ring by [Krull intersection, 00IP](https://stacks.math.columbia.edu/tag/00IP). This uses the relative Hilbert scheme for the point's own polynomial ([Grothendieck, Bourbaki 221, Thms. 3.1–3.2](https://www.numdam.org/item/SB_1960-1961__6__249_0.pdf), quotient source $\mathcal O_{\mathcal X}$). No dominant component passes through it. In particular $C\times F$ lies in the nondominating open for every window $D\ge2$ of [D-4](../lemmas/transport.md), so its escape order $q_D$ at zero is positive. For $2\le D<2(N-1)$ not even arbitrary Hilbert terms pass the required individual lifts in a representation; for smooth terms this remains true up to $D<2N$. No claim about the exact nilpotent order of the entire vertical open is needed.

## Attainment and the meaning of the window

Let $L_{12}$ be the relative line through $p_1,p_2$, pulled back to $Y$ and with $E_1,E_2$ subtracted. Its plane equation is the determinant with rows $p_1,p_2,(x,y,z)$; these first two points never coincide. After division by the two exceptional equations the section is nonzero on every fiber, giving a flat Cartier family ([062Y](https://stacks.math.columbia.edu/tag/062Y)). Its fiber class is $H-E_1-E_2$, of $B$-degree $N-1$. At zero the fiber is the reduced divisor $C+\sum_{i>2} E_i$, while at each finite $t\ne0$ it is a smooth strict transform. Use the fiberwise identity

$$
c=[L_{12}]-\sum_{i>2} E_i
$$

in both formulas for the classes, and multiply by ruling lines. These are actual flat relative representatives over $\mathbf P^1$. In particular the reducible central product is one Hilbert term of degree $2(N-1)$, with reduced pure central fiber. Splitting it into quadrics **before** testing individual liftability would not preserve the lift.

For smooth central terms instead take the plane family $u y=(u+v)x$, pull back and subtract $E_1$ only. The resulting $L_1$ has fiber class $H-E_1$ and is again flat. On the finite chart the line passes through precisely $p_1$, so its transform is smooth there. Use $c=[L_1]-\sum_{i>1}E_i$ to attain $2N$. These constructions prove all upper bounds in the table.

## Exact first-order test and finite computation

For the **divisor** $kC+\sum\ell_iE_i$, $k\ge1$, $\ell_i\ge0$, the condition of at most two zero $\ell_i$ is also sufficient over $R=\mathbf C[t]/(t^2)$; no cost restriction is needed for this divisor test. Choose a moving line through the zero indices, adding arbitrary indices to reach two. Its equation $l$ specializes to $z$ after scaling. At the chosen points $l^k$ is in the $k$-th power of the section ideal. At every other point it is in at least the $(k-1)$-st power since the constant term of $l$ in centered coordinates is a multiple of $t$ and $t^2=0$. Divide the pullback by the prescribed exceptional powers $k-\ell_i$ (multiply when negative); the result specializes to the desired divisor. This proves the first-order equivalence, **not** a converse for an arbitrary $Z$ projecting to that divisor.

The independent [exact test](../experiments/window-multiplicity.mjs) solves all Taylor equations in the coefficients of $z^k+t\sum_{a+b\le k} c_{ab}y^az^b$ on $x=1$, not just the differentiated line conditions. It sets the coefficients in degrees $<k-\ell_i$ in $y-i-t,z-i^2t$ to zero. Fraction-free integer elimination tests consistency over $\mathbf Q$, equivalent to consistency over $\mathbf C$ for these rational systems. Run `node research/experiments/window-multiplicity.mjs` from the project root. With Node.js v22.23.2, all 5,878 profiles for $3\le N\le6$, $1\le k<N$, $\sum\ell_i\le N$ agreed with the criterion and the minimum $k+N-2$ for $k+\sum\ell_i$; see [recorded output](../experiments/window-output.txt). This checks finite linear systems only, not the geometric projection argument.

**Limit.** The minimum necessary enlargement is unbounded across these polarized families even though the initial cost is always two. This refutes same-window replacement by individually liftable terms, not the possibility of changing windows, and not any Hodge conjecture. Both classes are algebraic throughout. No conclusion about cancellation in a test that does not require individual embedded lifts follows from this example.

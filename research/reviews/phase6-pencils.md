# M88 · Two independent verifications, nontransverse centers and full-germ suspension audit

The first reconstruction below also independently verifies [M83](../reports/VI_SUSPEND_GERM.md). Transverse and nontransverse cases must be distinguished. The additional weighted model in the second report is not needed to classify the ordinary splittings.

**The transverse-line theorem is correct.** There is a shorter proof without blowing up or slicing, which additionally forces $D$ to be smooth. It extends to every line not contained in $X$, with exactly one possible kind of exception. I also find LinearUpper §§2–4 sound, with the qualifications below.

## 1. Divisorial splitting by polynomial interpolation

Write $F(0,y)=f(y)=\prod_i l_i^{r_i}$, allowing repetitions, and let $u$ be the homogenizing coordinate on the plane over $b\in\mathbf P^3$, whose equation is $F(ub,y)$.

Suppose initially that over the generic point of $D$ the factors have pairwise coprime boundary forms $f_1,\ldots,f_q$, of degrees $k_1,\ldots,k_q$. This is automatic for transverse $\ell$. Every geometric factor descends: its boundary identifies it uniquely among the factors, so Galois fixes it up to scalar.

There are canonical polynomial lifts of the factors, obtained recursively. At horizontal degree $j\ge1$, the new coefficients enter via
$$
\bigoplus_a\mathbf C[y]_{k_a-j}\longrightarrow\mathbf C[y]_{d-j},
\qquad (U_a)\longmapsto\sum_a U_a\prod_{b\ne a}f_b.
$$
This map is injective by reduction modulo each $f_a$. Choose a constant linear left inverse. Applying it to the residual coefficient at each stage constructs $P_a\in S_{k_a}$ with $P_a(0,y)=f_a$, agreeing with the generic factors over $D$. Consequently, if $g$ defines $D$,
$$
F=\prod_aP_a+gR.
$$
Here $R$ is homogeneous of degree $d-e$, $e=\deg D$. It cannot be zero by irreducibility. If $e<d$, the four positive-degree forms
$$
P_1,\quad \prod_{a>1}P_a,\quad g,\quad R
$$
have a common projective zero by height, singular on $X$. Thus **$e=d$**, and $R$ is a nonzero constant. This also gives the degrees of all the global component equations, without any normality assumption on $D$.

**In fact $D$ is smooth.** Over any $b\in D$, the two positive-degree plane forms $P_1(ub,y)$ and $\prod_{a>1}P_a(ub,y)$ intersect by Bézout, and their intersection misses infinity by coprimality. At an intersection point the gradient of $F$ is the gradient of the base equation. A singular point of $D$ would thus produce a singular point of $X$.

The original blowup proof also works. Its self-intersection calculation can alternatively be performed on the unblown smooth surface slice: two different plane components with the same boundary meet with total multiplicity $k$ at infinity, so $dm^2=ek(k+1-d)+e(e-1)k$, while $dm=ek$.

## 2. Nontransverse centers: classification and counterexample

For a repeated boundary root $p_i$, the plane fiber is smooth at $p_i$ unless
$$
b\in T_i=V(\nabla_xF(0,p_i)\cdot b).
$$
The displayed linear form is nonzero by smoothness of $X$. Therefore every divisor $D$ other than these finitely many hyperplanes has the preceding coprime-boundary proof, assigning the entire weight $r_i$ to its unique component.

If $D=T_i$, the generic fiber is **integral over $\mathbf C(D)$**: the corresponding hyperplane section of $X$ is integral, since a factorization $F=AB+\lambda R$ would give the same four-equation singularity argument. Localization away from $\ell$ proves the assertion about its generic fiber.

Hence geometric reducibility in this case requires transitive Galois permutation of the distinct geometric factors. Every factor has the same boundary divisor up to scalar. In particular:

* all $r_i$ are divisible by the number of geometric factors;
* every boundary point is singular on the generic fiber;
* all $T_i$ coincide with $D$.

Thus there is at most one exceptional divisor, of degree one. **If $\gcd_i r_i=1$, the original conclusion holds without transversality.**

The exception is real for every $d\ge3$:
$$
F=y_0^d-x_0^d-x_1^d-x_2^d+x_3y_1^{d-1}+x_3^d.
$$
The partial derivatives verify smoothness directly. At $x=0$ the sole boundary root has multiplicity $d$. Over $D=(x_3=0)$, the generic plane curve is
$$
y_0^d-u^d(b_0^d+b_1^d+b_2^d)=0,
$$
a union of $d$ conjugate lines, irreducible over $\mathbf C(D)$ by valuation at the Fermat curve. Here $e=1$, not $d$.

For centers contained in $X$, even the residual version fails geometrically: take
$$
F=x_0y_0^{d-1}+x_1y_1^{d-1}+\sum_{i=0}^3x_i^d.
$$
This is smooth, contains $\ell$, and its residual degree-$(d-1)$ curve over $x_0=0$ splits into conjugate lines.

## 3. Orthogonality, counts and curves

For distinct ordinary splitting divisors write $F=G+\prod P_a=G'+\prod Q_b$. Choose a plane with $G(b)\ne G'(b)$. The two products differ on it by a nonzero multiple of $u^d$. Therefore $P_a,Q_b$ intersect only at common boundary roots; locally there their intersection ideal is $(P_a,u^d)$ because the remaining factors are units. Bézout gives the **weighted** identity
$$
k_a k'_b=d\sum_{i\in I_a\cap I'_b}r_i.
$$
This proves the proposed orthogonality in the transverse case. If there are $s$ distinct roots, the centered partition-indicator spaces are mutually orthogonal in the weighted $(s-1)$-space. Hence
$$
\sum_{D\text{ ordinary}}(\#\text{components}_D-1)\le s-1.
$$
Including the exceptional hyperplane still gives the bound $d-1$, since its number $q$ of factors satisfies $qs\le d$.

**Extension to integral base curves.** For a transverse line and a prescribed proper partition, the interpolation proof cuts its entire factorization locus by homogeneous obstruction equations of degrees $\le d$. In degree $d$ there is just one scalar equation. If this locus has a divisorial component, all lower obstructions vanish identically and the locus is exactly the smooth degree-$d$ splitting divisor. Otherwise take a nonzero lower obstruction and a general degree-$d$ combination of the obstructions with no common factor. Bézout proves that every integral curve in this locus has degree at most $d(d-1)$. In particular any higher-degree curve with generically reducible plane fibers lies on a smooth splitting divisor.

For a higher-dimensional linear center $\Pi\not\subset X$, $\dim\Pi\ge2$, **there is no divisorial geometric splitting locus**. Two boundary factors necessarily meet in $\Pi$, forcing the divisor to be a tangent hyperplane as above. Its generic fiber is integral over the function field, so geometric factors must all have the same boundary. The entire positive-dimensional boundary then has the same tangent hyperplane on $X$, impossible since the Gauss map of the smooth hypersurface is finite.

## 4. LinearUpper §§2–4 audit

The suspension and full-germ argument pass. Two details worth spelling out:

* The degree-five seed assertion follows from M65’s certificate rather than being an additional computational assumption. For $v\in I_{b,5}/J(G)_5$, every linear multiple lies in the invariant kernel $K$. Each rotation-weight component of $v$ is consequently killed by two independent variables: use the two $z_i$ for nonzero weights and the two $u_i$ for weight zero. In the sextic Jacobian CI of socle 24, the quotient by those two variables has socle bound 16, since four general combinations of the restricted quintics form an Artinian CI. Gorenstein duality therefore excludes any degree-five element killed by both variables. Lower degrees follow too.
* Write $L^\dagger L=(-9)^t$ **on primitive cohomology**. On the ambient line the scalar is $+9^t$. The full integral transpose remains available for the divisibility argument. The residue degree $4t$, determinant identification, two Higgs differentiations, tangent count, and one-dimensional top functional quotient all check out.

The static smoothing and submersive Hilbert selection are valid. For a rank-$N$ bundle take $N-n+1$ general sections, padding rank if necessary. First rank loss has expected codimension $n$, deeper loss has codimension $2(n+1)>2n$; generic smoothness of universal rank strata supplies smoothness. The class is $c_n$, not a higher determinantal polynomial. Connectedness follows by P3, or more directly by [Fulton–Lazarsfeld, as stated by Debarre](https://arxiv.org/pdf/math/9812072#page=1), once the bundle is ample. This last argument is especially useful for the quantitative version: it requires no uncontrolled extra Serre twist. The Hilbert argument provides a local analytic family at a selected very general point; it does not require the entire Hilbert scheme to be smooth there.

The quantitative finite-correspondence argument also works. The five-point count is strict even at $n=2$: $5(n+1)>2n+10$. The finite pushforward has projective dimension $n-1$ by [finite duality](https://stacks.math.columbia.edu/tag/0AU3), without flatness. For the compressed resolution argument, let $C_j$ be fixed successive syzygies of $q_*\mathcal O_J$. After pushing the bounded-rank resolution on $J$, construct the $i$-th kernel on $X$ with filtration consisting of $C_{i-j}(-s_j)$ for $j<i$, with multiplicities, and final quotient $q_*P_i$. Lift each fixed line-bundle cover through the earlier filtration terms using uniform $H^1$-vanishing for sufficiently large successive twist gaps; the snake lemma supplies the next filtration. Only finitely many steps are needed, preserving the linear twist bound. Opposite-parity terminal syzygies give the desired character difference, and one further linear twist makes their sum generated and ample. Thus the claimed $O_n(Q^{n/2})$ smooth moving degree follows, distinct from the sharp unrestricted detector order $\Theta_n(\sqrt Q)$.

## Second independent reconstruction: interpolation, tangency and fractional multipliers

**The degree-$d$ assertion is correct.** In fact a polynomial lifting argument proves it without Picard computations, normality of the discriminant divisor, or any ramification hypothesis. There is one precisely described tangency exception, which itself produces a smooth weighted surface and a cylinder transfer.

## 1. Global lifting from coprime infinity groups

Let $\ell=(x=0)\not\subset X$, with $x$ four coordinates, and write
$$
F_0(y,z)=F(0,y,z).
$$
The plane over a direction $b\in\mathbf P^3$ has equation $F(tb,y,z)=0$. Let $D=V(g)$ be an irreducible divisor of directions where the geometric generic plane curve is reducible.

Suppose its components admit a partition into two groups with relatively prime restrictions $U_0,V_0$ at infinity. This always holds when $F_0$ is squarefree. Then
$$
\boxed{\deg D=d,\qquad F=UV+\gamma g(x),\quad\gamma\ne0.}
$$

Indeed the partition at infinity is fixed, up to the finite choice of partitions of the roots. Normalize the two factors to have these specified leading binary forms. Their remaining coefficients lift recursively to homogeneous polynomials in $x$. At order $j$ in the base variables the equation is
$$
V_0 U_j+U_0 V_j=R_j,
$$
where $U_j,V_j$ have binary degrees $\deg U_0-j,\deg V_0-j$, respectively, and $R_j$ is determined by the previous coefficients. This linear map is injective for $j>0$ by coprimality. Choose a constant linear left inverse on its image, extended to the whole target. Applying it to the polynomial coefficients of $R_j$ produces the required lifts. Their restrictions to $D$ are the original coefficients by uniqueness.

Consequently $F-UV=gP$. If $\deg g>d$, this forces $F=UV$, impossible. If $\deg g<d$, the four positive-degree forms $U,V,g,P$ have a common projective zero in $\mathbf P^5$, singular on $X$. Thus $\deg g=d$.

The same argument lifts every geometric component simultaneously if their infinity groups are disjoint. The resulting base surface $D$ is smooth: over a singular point of $D$, the two complementary plane factors must intersect, necessarily off infinity, producing a singular point of $X$.

This proves the proposed conclusion directly, and also confirms the pencil calculation. In the transverse case the exceptional-section multiplicities are indeed one along the generic point of $D$, since the resolved projection is smooth along each marked section. On a general pencil the two computations of the square are exactly
$$
-e\,k(d-k),\qquad -e^2k(d-k)/d,
$$
with $e=\deg D$.

## 2. Sharp tangency exception

Write $F_0=\prod_p L_p^{n_p}$. At a multiple root $p$, the plane section is singular there exactly for directions in the hyperplane
$$
D_p=\left\{\sum_j F_{x_j}(p)b_j=0\right\}.
$$
This is a genuine hyperplane by smoothness of $X$.

If two geometric components share an infinity point, the general direction in $D$ lies in such a hyperplane, hence $D=D_p$. In particular **every reducible divisor of degree greater than one still satisfies the degree-$d$ conclusion, regardless of tangency.**

Moreover, a hyperplane exception requires all of the following:

* every infinity point is multiple;
* all its tangent hyperplanes $D_p$ coincide;
* the multiplicities $n_p$ have a common divisor $r>1$.

To see this, identify $D$ with $x_0=0$ on the base and set $Y=X\cap V(x_0)$. The Gauss map of $X$ is finite, since it is a morphism pulling back $\mathcal O(1)$ to the ample $\mathcal O_X(d-1)$. Thus $Y$ has at most isolated singularities, and is integral and normal. Its geometric generic plane components form one transitive Galois orbit. They all have equal degree $k=d/r$, and every component has the same infinity divisor, since the individual infinity points are defined over $\mathbf C$. Therefore every $n_p$ is divisible by $r$ and every component passes through every infinity point.

In particular, **one simple infinity point, or just $\gcd_p n_p=1$, suffices** for the original conclusion.

These conditions are sharp in terms of the infinity multiplicities. For any binary form $A(y,z)$ of degree $k$ and $r>1$, take
$$
F=A(y,z)^r+G_d(x_1,x_2,x_3)+x_0Q_{d-1},
\qquad d=rk,
$$
with $G_d$ a smooth plane curve equation and $Q$ general. The tangent hyperplane section has singularities just at the zeros of $A$ on the vertex, and $Q$ can be chosen nonzero there. General $Q$ gives a smooth $X$. Over $D=(x_0=0)$, its generic plane equation splits into the $r$ factors
$$
A(y,z)-\alpha_i t^k.
$$
Taking $A$ not a proper power gives exactly $r$ geometric components. Even a line with many distinct double-contact points can therefore have a degree-one reducible locus.

If $\ell\subset X$, every unreduced plane-section equation already has the fixed line as a component; the residual family is a separate problem.

## 3. The hyperplane exception has a weighted surface model

There is a stronger classification in the exceptional case. With $x'=(x_1,x_2,x_3)$, one has
$$
\boxed{F=x_0Q_{d-1}+P(x',M_k(x',y,z)),}
$$
where $P$ is weighted homogeneous of degree $d$, monic of degree $r$ in a variable $w$ of weight $k$, and
$$
S=V(P)\subset\mathbf P(1,1,1,k)
$$
is a smooth surface finite of degree $r$ over $\mathbf P^2$.

Here is the descent argument. Normalize one geometric factor to be monic in $y$, after choosing the infinity coordinates appropriately. Its coefficients generate a degree-$r$ extension of $\mathbf C(\mathbf P^2)$, the field of the component cover. They are regular on the normalization of the base in that extension: on each affine chart they are integral because the original polynomial is monic in $y$. One can see integrality of the individual coefficients in $z$ by evaluating at sufficiently many constants and interpolating.

A coefficient of base weight $i$ thus gives a section of the pullback of $\mathcal O(i)$. Its pullback to $Y\setminus\ell$ extends across the finitely many omitted points by normality. It is represented by a degree-$i$ polynomial on the ambient $\mathbf P^4$. For $i<k$, this polynomial is constant on the geometric generic degree-$k$ component in the affine plane. Subtracting that constant gives a polynomial of degree less than $k$ vanishing on the component; hence it vanishes identically. The coefficient therefore descends to the base.

Only the weight-$k$ constant term can vary between conjugates. Taking its monic norm gives the displayed $P(x',M)$. Finally a singularity of $S$ would give an entire affine curve of singularities of $Y$, impossible. The weighted vertex is avoided by monicity.

This yields actual geometry, not just an exception: over $S$ take the relative plane curves
$$
M_k(tx',y,z)=t^k w.
$$
Their incidence maps birationally onto $Y$ away from the vertex. Let $T:H^2(S)\to H^4(X)$ be the resulting correspondence.

There is also a useful polarization computation:
$$
\boxed{T^tT=-k(d-1)\operatorname{id}\quad\text{on }H^2_{\mathrm{prim}}(S).}
$$
Indeed the rational map $X\dashrightarrow\mathbf P(1,1,1,k)$, given by $(x',M)$, has finite indeterminacy. The inverse image of $S$ on its graph is the sum of the correspondences from $x_0=0$ and $Q=0$, with their scheme multiplicities. No additional divisor over the finite base set can map into $S$, by dimension. Call the latter transfer $T'$. Since the ambient weighted projective space has rational cohomology generated by its hyperplane class, $T+T'=0$ on the primitive surface part.

The cross-intersection lies off the indeterminacy set and is the diagonal correspondence on $S$ with multiplicity $k(d-1)$: on each plane it cuts the degree-$k$ component by $Q=0$, with no common infinity point because $Q$ is nonzero at the vertex points of $Y$. This proves the formula. In particular rational Hodge classes in this transfer image are represented by the corresponding relative curves over algebraic divisors on $S$.

## 4. What finite projection says about nonconstant multipliers

Return to $H=F-G(x)$, $K$ vertex-free Hilbert–Burch of the prescribed shifts, and suppose $\nabla H\subset K$. Finiteness of $V(K)\to\mathbf P^3$ and smoothness of $X$ force $G$ smooth: over a singular point of $G$, any point of the center would be singular on $X$.

Thus $D=V(G)$ is a degree-$d$ surface, never the tangency exception. If its generic plane fiber is reducible, the first argument gives
$$
F=MN+\gamma G.
$$
In fact $\gamma=1$. The threefolds $V(K)$ and $V(M,N)$ intersect by projective dimension. At a common point,
$$
0=\nabla H=(\gamma-1)\nabla G.
$$
The point is off the vertex and $G$ is smooth, so $\gamma=1$. Hence **the generic plane fiber over $G=0$ is reducible precisely when $H$ itself factors**. The same reasoning works for all its component groups.

For the multipliers there is a useful exact specialization test. Let $q\in(R:J)_0$, and write $qf_i=a_i\bmod H$ with $f_i$ the minimal generators and $\deg a_i=\deg f_i=h_i<d$. Then
$$
q\text{ is componentwise constant on }H
\iff
q|_{C_\eta}\text{ is regular on the normalization of the geometric generic plane fiber over }D.
$$

For the nontrivial implication, regularity gives constants on the projective normalized components. These constants are fixed, not varying with $\eta$, because the multiplier is regular at the fixed infinity points by vertex-freeness. On a component lifted to $L_j$, the polynomial $a_i-c_jf_i$ consequently vanishes over the generic point of $D$. Divide it by $L_j$, choosing $L_j$ monic in $y$. All coefficients of the remainder vanish on $D$, and their base degrees are strictly less than $d$. They therefore vanish identically. This gives $a_i=c_jf_i\bmod L_j$ globally.

So a nonconstant multiplier necessarily retains genuine poles above the finite center on the normalized generic plane fiber. Finite projection does **not** eliminate those poles. In fact, for a monic finite projection in $y$, the first trace of $q$ is automatically constant when $H_y\in K$: Lagrange interpolation expresses it as the coefficient of $y^{d-1}$ in the degree-$(d-1)$ polynomial representing $qH_y$. Higher traces need not be pole-free.

Finally, this is a statement about the actual multiplier, not about an individual period functional after composition with a base functional. The cancellation counterexample from the preceding report survives even with transverse vertex line: geometric splitting need not make the originally selected active multiplier regular.

# M112 · Cayley-bundle audit, quantitative refinements and partial systems

FiveHodge, independent reconstruction of [the simultaneous Cayley argument](../proofs/vi-cayley-colon.md). The quantitative refinements and the restriction to a selection of equations are separate, not assumptions of that argument.

**M105 extends to smooth complete intersections, with an improved all-dimensional Hilbert bound and a quantitative determinantal gap.** The argument applies to the actual reduced marked branch and does not assume first-period annihilation of the multiplier kernel.

### 1. Complete-intersection theorem

Let $X=V(F_1,\ldots,F_r)\subset\mathbf P^N$, $N=2n+r$, be smooth of dimension $2n$, $n\ge2$. Put $d_0=\min d_i$, assume $r\ge2,\ d_0\ge3$, and take $1\le a<d_0/2$. Use the full affine tuple space, actual tangent $W$, and codimension $c$. Write
$$
U=\bigoplus_i S_{d_i-a},\qquad
H_a=\{g\in S_a:gU\subset W\}.
$$
At a smooth general point of the reduced marked branch,
$$
\boxed{\ker(S_a\xrightarrow{\ g\mapsto gu\ }\textstyle\bigoplus S_{d_i}/W)=H_a
\quad\text{for general }u\in U.}
$$
Here the target means $(\bigoplus S_{d_i})/W$. Every nonzero $g\in H_a$ gives exact support on $X\cap V(g)$; the common base $Z=X\cap V(H_a)$ supports the class **modulo ambient**, as in the corrected M105. The corresponding low-degree ideal reconstruction holds.

### 2. Cayley and the mixed induction

Take $Y=\mathbf P(\bigoplus_i\mathcal O(d_i))$, $D=\mathcal O_Y(1)$, $A=aH$, $m=n+r-1$, $\kappa=\sum d_i-N-1$. The Cayley hypersurface $\mathcal F=\sum y_iF_i$ has dimension $2m$. Its canonical test bundles are
$$
K=K_Y+mD=(n-1)D+\kappa H,\qquad s=K+D.
$$
In particular the pole is $m$, **not the original $n$**. For $j:\mathbf P(E|_X)\hookrightarrow V(\mathcal F)$, $p:\mathbf P(E|_X)\to X$, the flat correspondence $j_*p^*$ is injective, since $p_*j^*j_*p^*=(-1)^{r-1}$ by the normal bundle $\ker(p^*E\to\mathcal O(1))$. It carries primitive classes into the ambient-orthogonal part.

Actual pole-$m$ residues span its $F^{m+1}$ tests. One can use [Mavlyutov, Theorem 3.6](https://arxiv.org/html/alg-geom/9710021v3), or directly the filtered logarithmic comparison: the truncation in degrees $j\ge m+2$ uses $\Omega_Y^j((j-m-1)D)$; the higher-pole quotient of the logarithmic complex contracts locally by integrating the transverse principal parts. All positive-twist higher cohomology vanishes by [toric Bott vanishing](https://arxiv.org/html/math/0001142v3). Lower poles are included by multiplying by $\mathcal F$.

For $|\gamma|=n-1$, the coefficient of $y^\gamma$ in $H^0(K-A)$ has polynomial degree $\kappa+\gamma\cdot d-a\ge t_0:=\kappa+(n-1)d_0-a\ge0$. Consequently
$$
S_a H^0(K-A)=H^0(K),\qquad U H^0(K-A)=H^0(s-2A).
$$
These follow monomial by monomial. The displayed nonnegativity is automatic in the stated range.

Now M105’s vertical differentiation and frozen-$\eta$ argument work literally with these line bundles and $h\in H^0(D-2A)$. In particular every spare factor $ghR'$, $\eta hR'$, or $\dot g hR'$ belongs to $U H^0(K-A)$. This proves all even moments and Hodge persistence on the square family.

### 3. Support without an ampleness mistake

$A$ is pulled back, not ample on $Y$; one cannot assert finite singular fibers by intersecting curves with $V(g)$. Instead $D-2A$ is very ample. Off $V(g)$ the singular incidence separates first jets, is irreducible of dimension parameter-minus-one, and is proper by the unchanged derivatives on $V(g)$. If its image has codimension at least two, monodromy is trivial. Otherwise the projection is generically finite separable; the Hessian and evaluation-normal arguments give a unique ordinary node. A pole-$m$ numerator nonzero there exists by global generation of $K$, and its vanishing period has nonzero leading term of order $1/2$.

Apply invariant cycles to the **original tuple incidence**: off $V(g)$ it is an affine bundle over $\mathbf P^N\setminus V(g)$, by independent evaluations in each equation. This gives the required support directly on $X$. The fixed-support converse gives the actual colon. Polarizing the square identities in $g,h$ gives the simultaneous system with directions $\sum g_i^2h_i$; the identical discriminant proof yields common support modulo ambient.

### 4. Quantitative improvement

Write $r_a=\dim S_a/H_a$. Then
$$
\boxed{c\ge r_a+L-1,\qquad
L=1+\min\{t_0,d_0-a,n(d_0-2)-2a\}.}
$$
In particular $L=d_0-a+1$ when $d_0\ge6$.

For the rank-drop incidence of `phase6-general-colon`, each first potentially nonzero moment kills the Cayley Jacobian by pole reduction. This reduction follows by contracting the homogeneous affine divergence identity with the two grading Euler fields. A nonzero coefficient $\beta_\alpha$, $|\alpha|=n$, has degree $q=\kappa+\alpha\cdot d-2a$. It annihilates all $F_i$ and all maximal minors of $(\partial F_i)$: multiply the Cayley $x$-partials by cofactors to obtain each $y_i$ times each minor, using $\alpha_i>0$. These form a basepoint-free ideal in degree $M=\sum(d_i-1)$.

Its degree-$b_i=d_i-a$ catalecticant is a block of the mixed test map. Put $t=q-b_i$. Macaulay nonincrease and M44 strict drop starting at $\max(t,M-1)$, with apolar symmetry, give rank at least
$$
1+\min(t,b_i,q-M+1)\ge L.
$$
Thus a multiplier rank-drop component of codimension $<L$ would force every moment zero by the restricted-vertical argument, contradicting the chosen complementary kernel. Maximal-minor height proves the inequality.

### 5. Stronger all-dimensional implication

For **every integral $k$-fold $T\subset X$ with $k>n$** and $a<d_0$,
$$
\boxed{\dim(S/I(T))_a\ge\binom{a+k+r}{k+r}.}
$$
This improves the single-degree weak-Lefschetz estimate when $r>1$.

Indeed let $h=2n-k$. If $h+1$ degree-$a$ equations of $T$ had independent differentials at its generic point, their restrictions to $X$ would be dependent. The contact incidence with coefficient space $\mathbf P^h$ therefore dominates $T$, and has positive-dimensional general fibers over its image since $k>h$. On a projective fiber with fixed coefficients the differential of that combination is $\sum\lambda_i dF_i$, where the unique $\lambda_i$ are global sections of $\mathcal O(a-d_i)$ on the fiber. Negativity forces all zero, contradicting generic independence.

Choose a linear-form space of dimension $N+1-h$ complementary to that differential span at a general point. Any polynomial relation in those coordinates of degree at most $a$ has all partial derivatives vanishing on $T$, since its differential belongs to both complementary spaces. Descending the degree gives a contradiction.

Consequently the marking is algebraic whenever
$$
\boxed{c<\binom{a+n+r+2}{n+r+2}+L-1.}
$$
The bound with $n+r+1$ instead forces dimension $n$, recovering component representatives of total degree at most $(\prod d_i)a^n$, allowing ambient correction. Algebraicity specializes by the proper-cycle argument. For fourfolds the first bound is exactly $\dim S_a+L-1$.

### 6. Variable ambient and selected equations

The proof works on smooth projective ambient bases with $D$ ample, $D-2A$ very ample, the indicated positive-twist differential-form vanishing, and $H^0(K)\ne0$ generated by $H^0(A)H^0(K-A)$. In fact the induction needs only the product subspace $UH^0(K-A)$. The conclusion is support modulo the ambient Hodge image. If the ambient varies, take smooth general fibers of the marked branch’s projection to ambient parameters; their vertical codimension is at most the total codimension.

One may also select only high equations $J$ with $d_j>2a$, provided $t_0\ge0$, replacing $U$ by their summands. The same mixed proof gives the colon and support modulo the Hodge image of a resolution of the fixed partial intersection $B=V(F_i:i\notin J)$. To handle singular $B$, vary one selected equation at a time: the other equations define an integral variety with isolated singularities, and the image of
$$
x\longmapsto[F_j(x):g(x)^2\nu_{d_j-2a}(x)]
$$
also has only isolated singularities. Away from its vertex its equation is $F_j=z g^2$, smooth over the base intersection. [Di Gennaro–Franco, Theorem 3.1](https://arxiv.org/html/0803.1627v2#S3.Thmtheorem1) generates moving cohomology by ordinary tangent vanishing cycles, excluded by the same Cayley pole test. Coordinate meridians then give joint invariance. The resolved tuple incidence off the common base is an affine bundle over $\widetilde B$.

This last ambient qualification is essential: a cone over a smooth lower-dimensional complete intersection can transfer its primitive cohomology to the moving sections. For smooth partial ambient, weak Lefschetz removes the qualification.

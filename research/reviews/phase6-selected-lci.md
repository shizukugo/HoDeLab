# M96-R · Propagation on generically lci centers and unpointed descent

DihedralReview, [original proof under review](../proofs/vi-selective-nodes.md); for the independent reduced-case proof and §6–9 checks use [the second review](phase6-propagation.md). Retain generic square membership in the statement for nonreduced schemes.

**Verdict: the prime argument passes §§1–4. There is a genuine gap in §5’s fixed-point spreading argument for a linear component, but a uniform repair works even for the nonreduced extension. I also obtain a stronger result: every reduced $P$ suffices, with no lci-in-codimension-one hypothesis.** More generally, generic lci and generic $\Delta\in\mathcal I_Z^2$ suffice: condition 3 in §1 then follows from the given hypotheses.

## 1. The initial comparison and the prime case

The dimension estimate on $\operatorname{Sing}Y$ is correct, by intersecting with the $u$ balanced equations. It implies irreducibility, reducedness and normality of $Y$.

The canonical-module comparison in §2 works. The target resolution has last shift $2d+ue=Ne$, so the comparison coefficient has degree $N(d-1)-Ne=s$. Dualizing gives the injective canonical-module map, whose image is the annihilator of $I/J_F$. Its generator is the prescribed inverse-system element up to scalar.

The reality argument is essential and valid. The precise reference for the complementary-residue cup product is [Carlson–Griffiths, §3, Theorem 2](https://publications.ias.edu/sites/default/files/infinitesimalvariations_0.pdf), not §2. Thus $\lambda(p)\ne0$, in particular $p\notin P$.

At a generic lci point the top comparison is indeed given by the four-row minors, up to a common unit. The localized Koszul resolution is minimal after removing contractible summands; the original resolution’s top rank one means no contractible summand at that degree. Comparison homotopies change its fourth component by terms in $P$.

For prime $P$, generic smoothness gives $\Delta\in P^2$ there. Writing $\Delta=g^tAg$, the minors are those of $2(\partial g)^tA$ modulo $P$. Consequently the normal Hessian cannot be generically singular. This proves the stated prime implication without any additional assumption.

For reduced, reducible $P$, the same argument initially gives a good quadratic form on **at least one** component. It does not directly give all components. The argument below supplies this missing propagation.

## 2. The scheme-sensitive slice calculation passes

For a general four-plane, $B$ is a normal threefold with isolated singularities. The selected finite scheme $\Sigma$ is a regular linear section of the graded Gorenstein ring, and its Artinian reduction has socle degree $2d-4$. Hence the degree-$(2d-5)$ evaluation cokernel has dimension one.

The filtered-algebra proof in §3 correctly establishes the stronger assertion: the relation is a generator of $D^\vee$ over $D=H^0(\Sigma,\mathcal O_\Sigma)$. Indeed the associated-graded complementary element detects the leading symbol of each nonzero element. This proves nondegeneracy over the entire finite algebra, not just its residue fields.

For a nonreduced lci center the ambient blowup $W=\bar A$ is integral, lci and Gorenstein, but need not be normal. Its charts are exactly those in the manuscript, because a regular sequence is of linear type. The relative cotangent calculation gives
$$
0\to\pi^*\Omega_A^1\to\Omega_W^1\to i_*\Omega^1_{E/\Sigma}\to0.
$$
The first map is injective by generic injectivity and the locally free source on an integral scheme. On the chart it is the quotient by the relations $g_i\,dt_j=0$. Restriction to the strict transform stays exact provided the quadratic equation is regular on $E$, as under the stated nonsingularity hypothesis.

The blowup canonical formula follows by lci adjunction on these charts, equivalently from the factor $g_i^3$ in the relative Jacobian. It does not require normality.

The displayed cohomology vanishings in §4.1 are correct. Relative Serre vanishing, the exceptional sequences, and the projective-bundle cohomology of $\mathcal O_E(-k)$ actually give $R\pi_*\mathcal O_W(kE)=\mathcal O_A$ for $0\le k\le3$.

The conormal comparison at an individual reduced quadric is valid: form the morphism from the conormal sequence on $\bar B$ to the **pushforward** of the conormal sequence of $Q_p\subset E_{p,\mathrm{red}}$. Its left vertical arrow is restriction of the Cartier equation. One does not need an assertion that tensoring the original conormal sequence with $\mathcal O_{Q_p}$ is exact.

In §4.2, Serre duality identifies the relation with a generator of the invertible $D$-module
$$
H^2(Q,\mathcal O_Q(-\bar B)).
$$
The identification is $D$-linear by the trace pairing. Reduction to each residue field is the usual base change for the relative quadric’s top cohomology. Thus the relation remains nonzero at each reduced quadric, as claimed.

## 3. Comparison to an integral Chern class

The manuscript’s uniform argument is correct. A precise reference for the natural Kähler-to-Du Bois filtered comparison is [Guillén–Navarro Aznar, §4.1, Theorem (1)–(4)](https://numdam.org/item/10.1007/s102400200003.pdf#page=68). Combine this with [Kovács, Theorem 2.1(2),(4),(5),(8)](https://arxiv.org/pdf/1109.5569#page=5).

The comparison is functorial, and on a smooth quadric is the ordinary Hodge comparison. Therefore the nonzero ruling difference detected in $H^1(\Omega^1)$ survives in $\operatorname{Gr}_F^1 H^2$. In particular the underlying ordinary cohomology map has nonzero ruling-difference projection. As the map is defined over $\mathbf Q$, some integral class has nonzero difference after clearing denominators.

The exponential sequence and $H^2(\mathcal O)=0$ give a line bundle with that Chern class; projective GAGA algebraizes it. No Du Bois singularity assumption is required.

## 4. Stronger theorem: propagate one good quadratic fiber to every selected fiber

This removes the lci-in-codimension-one qualification for reduced $P$. It also treats generic lci nonreduced $P$, assuming $\Delta\in\mathcal I_Z^2$ generically.

### 4.1. One good component in the nonreduced case

The balanced equations form a homogeneous system of parameters on $S/P$, finite free over $\mathbf C[q_1,\ldots,q_u]$. At a generic lci point, the explicit comparison formula strengthens to
$$
p\bmod P
=\text{unit}\cdot 2^4\det(A)
\det\frac{\partial(g_1,\ldots,g_4,q_1,\ldots,q_u)}
{\partial(x_1,\ldots,x_N)}.
$$
This follows by expanding the determinant using (2); the matrix $b$ consists of the derivatives of the partner equations.

Pass to the geometric generic fiber of the parameter map $q$. The nonzero element $p\bmod P$ remains nonzero in some local Artinian factor. In that factor the displayed Jacobian is a socle element, being the ordinary zero-dimensional complete-intersection Jacobian for $g,q-t$. Thus $\det A$ must be a unit there.

For a direct proof of the socle assertion, write equations $f_i$ in divided differences between $x,y$. The determinant $w$ of this divided-difference matrix in $R\otimes R$ satisfies $(a\otimes1-1\otimes a)w=0$, and multiplication sends $w$ to the Jacobian. If $w=\sum u_i\otimes v_i$, the map $T_\phi(z)=\sum v_i\phi(u_i z)$ is $R$-linear. For nilpotent $a$, $\phi(a\sum u_iv_i)=\operatorname{tr}(aT_\phi)=0$. This proves annihilation by the maximal ideal.

Hence a general slice contains at least one selected reduced fiber with nonsingular quadratic form.

### 4.2. Retain the whole Cartier equation, not necessarily the strict transform

On $W=\operatorname{Bl}_\Sigma A$, put
$$
D=\pi^*B-2E.
$$
This is an effective Cartier divisor since $\Delta\in\mathcal I_\Sigma^2$. Before proving nonsingularity everywhere, **do not discard residual exceptional components**. $D$ may be reducible or nonreduced.

The same pushforward calculation gives
$$
R\pi_*\mathcal O_D=\mathcal O_B,\qquad H^2(D,\mathcal O_D)=0.
$$

Using
$$
0\to\mathcal O_W(-2D)\to\mathcal O_W(-D)
\to\mathcal O_D(-D)\to0
$$
and the exceptional sequence from $3E$ to $4E$, obtain an injection
$$
\rho:H^2(D,\mathcal O_D(-D))
\hookrightarrow H^3(E,\mathcal O_E(-2D)).
$$
Indeed the first group identifies with $H^3(W,\mathcal O_W(-2D))$, since the relevant $H^2,H^3$ of $\mathcal O_W(-D)$ vanish. The image is dual to the cokernel of the degree-$(2d-5)$ evaluation: the dual connecting map is restriction of $\mathcal O_W((2d-5)H)$ to $E$, by $K_W=-5H+3E$.

Therefore the source is one-dimensional, and every nonzero element projects nontrivially to
$$
H^3(E_{p,\mathrm{red}},\mathcal O(-4))
$$
at **every** selected point by the Frobenius argument.

### 4.3. Produce the line bundle without assuming conormal injectivity

Embed $W$ in a smooth projective space $T$. For $V=W,D$, use the two-term complex
$$
C_V=[\mathcal I_{V/T}/\mathcal I_{V/T}^2
\longrightarrow\Omega_T^1|_V]
$$
in degrees $-1,0$. Since $W$ is integral lci, $C_W\simeq\Omega_W^1$. The nested regular immersions give
$$
0\to C_W|_D\to C_D\to\mathcal O_D(-D)[1]\to0.
$$
Here no injectivity of the Kähler conormal map on the possibly nonreduced $D$ is presumed.

The blowup differential calculation gives
$$
H^2(W,\Omega_W^1)=H^3(W,\Omega_W^1(-D))=0;
$$
for the second use the exceptional term $\Omega^1_{\mathbf P^3}(-2)$, which is acyclic. Restricting the locally free complex $C_W$ now gives $\mathbb H^2(C_W|_D)=0$. Consequently
$$
\mathbb H^1(C_D)\twoheadrightarrow H^2(D,\mathcal O_D(-D)).
$$

At the one good point, restrict this diagram to the smooth quadric in the reduced exceptional $\mathbf P^3$. The residue projection of $\rho$ there is the restriction to $H^2(Q,\mathcal O_Q(-2))$ followed by its canonical isomorphism with $H^3(\mathbf P^3,\mathcal O(-4))$. Thus some class in $\mathbb H^1(C_D)$ has nonzero ruling difference.

Map through $\Omega_D^1$, then $\Omega^1_{D_{\rm red}}$, then the functorial Du Bois comparison. These maps preserve the detected difference. The exponential sequence works also on a nonreduced complex scheme (use logarithms on nilpotent units), and $H^2(\mathcal O_D)=0$. Obtain an actual line bundle $L$ on $D$ with nonzero ruling difference at the good point.

### 4.4. Its obstruction forces every selected quadric to be good

Take the square-zero lifting obstruction
$$
\delta(L)\in H^2(D,\mathcal O_D(-D))
$$
for $D\subset2D$. At the good point it restricts to the lifting obstruction of $L|_Q$ across $Q\subset2Q\subset\mathbf P^3$. This is the connecting map on $d\log L|_Q$ in the conormal sequence: the diagram follows directly by taking $d\log$ of units modulo the square of the defining equation. Its kernel is the ambient $(1,1)$-line. Thus $\delta(L)\ne0$.

Suppose some selected quadratic form has rank below four. The reduced fiber $F_p$ of $D\to B$ there is respectively a quadric cone, two planes meeting along a line, a plane, or the whole $\mathbf P^3$ if the quadratic form is zero. In every case
$$
\operatorname{Pic}(F_p)=\mathbf Z[\mathcal O(1)].
$$
For the cone this follows by resolving to $\mathbf F_2$ and taking the classes orthogonal to the contracted section; for the pair of planes, glue their line bundles along the common line.

Complete $D$ along this fiber. By $R^1\pi_*\mathcal O_D=0$ and [formal functions](https://stacks.math.columbia.edu/tag/02OC),
$$
H^1(\widehat D,\mathcal O_{\widehat D})=0.
$$
The finite-dimensional systems of $H^0$ of the infinitesimal fibers satisfy Mittag-Leffler. Since $F_p$ is connected and reduced, constants surject onto $H^0(\mathcal O_{F_p})$. Thus the ideal $\mathcal J$ of $F_p$ in the completion satisfies $H^1(\mathcal J)=0$. Formal logarithm identifies $1+\mathcal J$ with $\mathcal J$, proving
$$
\operatorname{Pic}(\widehat D)\hookrightarrow\operatorname{Pic}(F_p).
$$

It follows that $\widehat L$ is the restriction of a power of $\mathcal O_W(E)$. In particular it lifts to the completed $2D$. The completed obstruction is zero, which by naturality of the two coherent connecting sequences defining $\rho$ forces the $p$-projection of $\rho(\delta(L))$ to vanish. This contradicts the full-support relation.

**Every selected quadratic form is therefore nonsingular on the general slice.** Hence it is nonsingular at the generic point of every component. After this conclusion $D$ is the intended strict transform, and the original §4 calculation applies.

For reduced $P$, generic lci and generic square membership are automatic. This proves the stronger reduced criterion.

## 5. Repairing extension off a slice

There is an actual issue in the manuscript’s fixed-$p$ assertion: if the selected component through $p$ is a linear $\mathbf P^{N-5}$, a general four-plane through $p$ meets that component **only at $p$**. The incidence away from $p$ then does not dominate that component. For prime $P$ this specific obstruction cannot occur because the prime ideal has no linear generators. For the general extension use the following uniform replacement.

1. By [Ravindra–Srinivas, Theorem 1](https://arxiv.org/pdf/math/0511134#page=1), successive general hyperplane sections give
   $$
\operatorname{Cl}(Y)\simeq\operatorname{Cl}(B).
$$
   All varieties here are normal and the dimensions before cutting are at least four. Thus $L_B$ on the partial blowup determines a Weil class $E$ on $Y$ agreeing on the regular part of the slice.

2. The same theorem gives an injection $\operatorname{Cl}(B)\hookrightarrow\operatorname{Pic}(B')$ for a general smooth surface section $B'$. Since $H^1(B',\mathcal O)=0$, its Picard group injects into $H^2(B',\mathbf Z)$. In particular $\operatorname{Cl}(Y)$ is countable.

3. Choose a countable algebraically closed field of definition containing the equations and representatives of **all** classes of $\operatorname{Cl}(Y)$. Take a geometric generic four-plane over this field satisfying the preceding generality conditions. The resulting $L_B$, together with its isomorphism to $E$ on the regular open, is finite-presentation data. Spread it over a finitely generated algebra over the parameter function field and take a closed point. This gives the data over a finite extension of the parameter function field, hence over a finite flat cover of an open of the **unpointed** Grassmannian after shrinking.

4. Take the norm of this line bundle along the cover. On the regular incidence its restriction is the pullback of the fixed $E^{\otimes h}$, with $h$ the covering degree. Thus there is no ruling-monodromy cancellation problem. For the intersection calculation one may still use the original $L_B^{\otimes h}$ on the chosen slice, which retains its nonzero difference and agrees with $hE$ away from the exceptional set.

5. The unpointed incidence projection to $Y$ is a smooth Grassmann bundle. Its partial blowup is the base change of the partial blowup of $Y$. On good slices the lci charts and regularity of their quadratic restriction identify its fibers with the required partial blowups. The open parameter incidence now dominates **every** top singular component, including linear ones: a general four-plane meets each such component properly in a nonempty finite set.

6. Over each generic singular point the good open in the Grassmannian has a rational point over its infinite function field. Extend to a rational section on a neighborhood, pull back the norm line bundle, and use its specified regular-locus identification with $hE$. On unselected components this makes $hE$ Cartier; on selected components it gives its line-bundle extension on the partial blowup. Remove the lower-dimensional intersections and glue by the regular-locus identifications. No normality of the partial blowup is necessary.

This removes the defect in §5 without requiring a global choice of rulings.

**Recommended statement:** under the horizontal Gorenstein hypotheses and real marking, the selective-resolution argument through §5 works whenever $P$ is generically lci and $\Delta\in\mathcal I_Z^2$ at every generic point. In particular it works for every reduced $P$, not merely a prime $P$. No restriction is imposed on the unselected singularities. The nonreduced case without generic square membership is not established by this argument.

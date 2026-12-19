# Two-form capacity of bounded sextic supports

**Internal mathematical submission — not a verified dependency.** RationalStein. The last mixed-degree consequence requires the stated simplicity and very-general or finite-stratum hypotheses.

**M71 review.** Both §3 and the last paragraph of §1 are sound. For simultaneous choices take the direct sum over the selected sections on a common finite étale cover. For correlated sums one needs only that the span of the selected component images *contains* the given image. No bound on the degree of a Hilbert point of a representative is implicit.

**New support exclusion.** If $X=V(F_6)\subset\mathbf P^5$ is any smooth sextic fourfold and $D\in|eH|$ is integral, then
$$
h^{2,0}(\widetilde D)\le
\begin{cases}
10,30,65,121 & e=1,2,3,4,\text{ respectively},\\
199 & e=5.
\end{cases}
$$
In particular a simple Hodge summand with $h^{3,1}=200$ cannot be supported by a union of divisors all of twist $\le5$. The borderline improvement from 204 to 199 needs an argument.

### 1. Restriction and the borderline surface

Resolve $D$ by $Y\to D$. For general hyperplane $H_0=(\ell=0)$, put $S=D\cap H_0$, $\widetilde S=Y\times_D S$. This is a smooth resolved hyperplane section by Bertini, taking the resolution isomorphic over the regular locus. Restriction of holomorphic two-forms is injective: a fixed class vanishing on one smooth member vanishes on all general members by parallel transport; its differential form then vanishes on general tangent two-planes in the smooth threefold locus.

Trace embeds $\pi_*\omega_{\widetilde S}$ into $\omega_S$, since $S$ is Gorenstein and trace is an isomorphism over the birational open. Thus
$$
h^{2,0}(Y)\le h^0(S,\mathcal O_S(e+1))=10,30,65,121,204
$$
by the complete-intersection resolution. See [duality and trace](https://stacks.math.columbia.edu/tag/0B6X).

Assume $e=5$ and $h^{2,0}(Y)\ge200$. Write $\pi_*\omega_{\widetilde S}=\mathcal J(6)$. The quotient by $\mathcal J$ imposes at most four conditions in degree six. Its support cannot contain a curve, since powers of two linear forms with nonconstant ratio already impose seven conditions. The resulting finite scheme has length at most four: the Hilbert function of a finite scheme of length $a$ in degree $j$ is at least $\min(a,j+1)$, since on an affine chart the filtration by polynomial degree grows strictly until it generates the coordinate ring. In particular evaluation in degree six is surjective onto this scheme. Also $\mathcal J$ lies in the conductor, since $\pi_*\omega_{\widetilde S}$ is a module over the normalization algebra. Hence the complete-intersection surface $S$ is normal, and
$$
H^1(\widetilde S,\omega_{\widetilde S})=H^1(S,\mathcal J(6))=0
$$
by [surface Grauert–Riemenschneider vanishing](https://stacks.math.columbia.edu/tag/0AXD) and $H^1(S,\mathcal O_S(6))=0$. Thus $q(\widetilde S)=0$.

### 2. Small-codimension syzygy lemma

Let $V$ be five-dimensional, $R_j=\operatorname{Sym}^j V$, and $E\subset\mathbf P(V^\vee)$ an integral nondegenerate surface with general hyperplane section integral and nondegenerate. Let $U\subset R_6$ have codimension at most four. There is a subspace $U'\subset U$ of codimension at most five **in $R_6$** with the following property. For general $p\in E$, any functional $f:U\to\mathbf C$ satisfying
$$
\sum_i M_i B_i=0\quad\Longrightarrow\quad
\sum_i M_i(p)f(B_i)=0,\qquad M_i\in V,\ B_i\in U
$$
restricts on $U'$ to a scalar multiple of evaluation at $p$.

Here is a proof. Use contraction $D_M:R_j^\vee\to R_{j-1}^\vee$ dual to multiplication, put $A=U^\perp$ and $W=D_VA$. The hypothesis exactly gives a functional $P\in R_7^\vee$ extending $M B\mapsto M(p)f(B)$ from $VU$. Thus $D_M P\in A$ for $M\in I_p=\ker p$, and $f=D_tP|_U$ for $p(t)=1$.

For general $L\in V$, $D_L$ and $D_L^2$ are injective on $A$; if $\dim W\le5$, $D_L$ is injective on $W$ too. The elementary fact used here is that $D_L^k$ is generically injective on a space of degree-$j$ dual forms of dimension at most $j-k+1$. Otherwise a rationally varying nonzero kernel vector restricted to a general projective line in the $L$-space would give binary forms vanishing to order at least $j-k+1$ at the moving point. Choose the line through one general point so the restriction there is nonzero. This contradicts the nonzero Wronskian of independent univariate polynomials in characteristic zero.

Fix such $L$, vary $p$ on the general section $C=E\cap\mathbf P(L^\perp)$, and put $A_L=D_LA$, $a=D_LP$. Define
$$
T:A\longrightarrow L^\perp\otimes(W/A_L),\qquad
T(a)(M)=D_Ma\bmod A_L.
$$
Then $T(a)\in p\otimes(W/A_L)$. If nonzero such values occur for general $p$, the image has dimension four and equals $L^\perp\otimes b$ for a fixed nonzero $b$: take four independent points of $C$, then a fifth with all coordinates nonzero in this basis. Consequently $\dim A=4,\ \dim W=5$. All the alternatives below concern general $p$; existence of the stated linear-algebra conditions is constructible.

First suppose $T(a)=0$. On $B=\ker T$ define $R_Ma\in A$ by $D_LR_Ma=D_Ma$. For $M\in I_p$ it equals $D_MP$. Put
$$
\Omega(a)(M,N)=D_NR_Ma-D_MR_Na .
$$
This lies in $\bigwedge^2 L^\perp\otimes W$, is killed by $D_L$, and vanishes on $I_p\times I_p$. If $\dim W\le5$ it is therefore zero.

If $\dim W>5$, the preceding rank argument forces $T(a)=0$, with $\dim B\le3$. Suppose $\Omega(a)\ne0$ is possible for general $p$. For general $N$, the points of $C\cap(N=0)$ span the corresponding plane, and for these points one can take $\iota_N\Omega(a)\in p\otimes W$ nonzero. Indeed for fixed $p$ with such an $a$, a general $N\in I_p$ has nonzero contraction; the incidence of $(p,N)$ is irreducible and generically finite over the $N$-space. Thus $\dim B\ge3$. Necessarily $\dim B=3,\dim A=4$; write $A=B\oplus\mathbf C a_0$ and $R_Ma\bmod B=c_a(M)a_0$. Modulo $A_L$,
$$
\Omega(a)=c_a\wedge T(a_0).
$$
The scalar components of $T(a_0)$ span a space of dimension $\dim W-\dim A_L\ge2$. Since the displayed tensor vanishes on $I_p\times I_p$, either $c_a$ is proportional to $p$ or two fixed independent components lie in $\langle c_a,p\rangle$. The latter puts general $p$ on a fixed line, impossible. The former forces $c_a=0$, since the image of $B\to L^\perp,\ a\mapsto c_a$ has dimension at most three. Hence $\Omega(a)\in A_L\cap\ker D_L=0$, again a contradiction.

In all these zero-$T(a)$ cases, for $M\in I_p$,
$$
D_MD_tP=D_tR_Ma=D_MR_ta,
$$
so $D_tP-R_ta$ is proportional to $p^6$. This gives the desired conclusion with $U'=U$.

It remains to treat the possible nonzero $T(a)$ case. Here $\dim W=5,\dim A_L=4$. Set
$$
\bar A=\{Q\in R_6^\vee:D_VQ\subset W\}.
$$
It contains $A$ and has dimension at most five: $D_L:\bar A\to W$ is injective by injectivity on $W$ and commuting contractions. Write $\lambda=D_tP,\ w=D_L\lambda\notin A_L$. For $M\in I_p$, $D_M\lambda\in W$. The map $w\mapsto(M\mapsto D_Mw\bmod D_LW)$ on $W$ kills $A_L$, so has rank at most one. Its value on $w$ is in $p\otimes(R_4^\vee/D_LW)$, forcing zero for general $p$. Thus $D_VW=D_LW$. Define $R'_Mw\in W$ by $D_LR'_Mw=D_Mw$; it agrees with $D_M\lambda$ for $M\in I_p$. Its alternating derivative
$$
D_NR'_Mw-D_MR'_Nw
$$
kills $A_L$ as a function of $w$, and therefore has rank at most one. It vanishes on $I_p\times I_p$ for general $p$. A fixed nonzero alternating tensor cannot be divisible by three independent $p$'s, so the alternating derivative is identically zero. The symmetric contractions $R'_Mw$ therefore integrate to a $Q\in\bar A$, with $D_MQ=R'_Mw$. It follows that $\lambda-Q$ is proportional to $p^6$. Taking $U'=\bar A^\perp$ proves the lemma. These choices of $U'$ depend only on $A,W$, not on $L,p$.

### 3. Applying the lemma

Let $U$ be the full inverse image in the degree-six polynomials on $H_0$ of the restrictions of $H^0(Y,\Omega_Y^2)$ in $H^0(S,\omega_S)$. Its codimension is at most four. Write $\alpha_B$ for the unique form lifting $B\in U$. Every relation $\sum M_i B_i=0$ gives a section
$$
\sum_i M_i\alpha_{B_i}|_{\widetilde S}
\in H^0(\widetilde S,\Omega_Y^2|_{\widetilde S}(1))
$$
whose image in $\omega_{\widetilde S}(1)$ is zero. The kernel sheaf is $\Omega_{\widetilde S}^1$ by the conormal sequence. Since $q(\widetilde S)=0$, the section is zero. Apply the lemma to each scalar component of evaluation of the $\alpha_B$ at a general point.

Consequently $\alpha_B/B$, for $B\in U'$, gives a common rational section of $\Omega_D^2(-6)|_S=T_D(-1)|_S$ on the smooth locus, since $K_D=\mathcal O_D(5)$. It is regular off finitely many points: the base of $U'$ has no curve by the seven-condition observation. Its normal component under $d\ell$ is one by adjunction. Extend it as a section of $T_{\mathbf P^5}(-1)|_S$ by normality. The Euler sequence and $H^1(S,\mathcal O_S(-1))=0$ identify this section with a constant vector $v$, satisfying
$$
\ell(v)=1,\qquad \partial_vG_5|_S=\partial_vF_6|_S=0
$$
for $D=V(F_6,G_5)$.

This is impossible for a general $\ell$. The first polar $\partial_vG_5$ must be divisible by $\ell$. If the linear system of these polars has vector dimension at most five, its nonzero members' linear factors cannot dominate the five-dimensional dual projective space. If it has dimension six, domination would force the general polar to have a linear factor. But $G$ is irreducible, so its partial derivatives have no common factor. Their rational image is not a curve: a general line would map onto a nondegenerate curve in $\mathbf P^5$ of degree at least five via forms of degree four. Thus the general polar is irreducible by [Bertini–Jouanolou](https://stacks.math.columbia.edu/tag/0G4F). Hence $\partial_vG=0$.

The kernel of the $G$-polar map has dimension at most three, since an irreducible quintic cannot be binary. Now $\partial_vF-cG$ is divisible by $\ell$ for some scalar $c$, in a linear system of vector dimension at most four. The same dimension argument forces $\partial_vF=cG$ identically. In coordinates with $v=\partial_5$, this gives $G=G(x_0,\ldots,x_4)$ and $F=F_0(x_0,\ldots,x_4)+cx_5G$, singular at the vertex. This proves the exclusion.

### 4. Moving-transfer consequence

Suppose $A$ is the simple anti summand at a very general sign sextic. For any integral three-dimensional correspondence $\Gamma\subset Y\times X$ whose degree-two transfer has nonzero projection to $A$, simplicity makes the projected map surjective. It factors through resolutions of both projections' images. The target image must be a divisor $D$ of degree at least $36$ by the result above; a smaller-dimensional image gives only Tate classes. The source image $B$ has dimension two or three and its resolution has $h^{2,0}\ge200$. Hence $\deg B\ge13$: cut by a hyperplane if necessary, project the surface birationally to $\mathbf P^3$, and apply trace to bound its geometric genus by $\binom{\deg B-1}{3}$.

For $\delta_i=\int_\Gamma H^i h^{3-i}$, this gives $\delta_0\ge36$. If $\dim B=2$, then $\delta_2\ge13$ and $\delta_1\ge22$. At a general sign sextic no lines sweep a divisor: lines with either block projection injective form a parameter space of dimension at most eight with restriction rank seven; split lines have dimension four and restriction rank four. Thus the line scheme has dimension at most one. Consequently the general curve fiber over $B$ has target degree at least two, giving $\delta_2\ge26,\ \delta_1\ge31$.

If $\dim B=3$, then $\delta_3\ge13$, and log-concavity gives $\delta_1^3\ge36^2\cdot13$. The value $26$ is excluded by the incompatible inequalities $\delta_2\ge\lceil\sqrt{26\cdot13}\rceil=19$ and $\delta_2\le\lfloor26^2/36\rfloor=18$. Thus in either case **$\delta_1\ge27$**.

The same exclusion holds outside a single proper closed exceptional locus, not just at a very general point. For $\delta_1\le26$ and $\delta_0\delta_2>0$, log-concavity bounds $\delta_0,\delta_2\le26^2,\ \delta_3\le26^3$. Project $B$ generally to $\mathbf P^7$, preserving birationality and multidegrees. The projected correspondence then has bounded total degree. Stratify this finite-type parameter family and resolve its source images and correspondences. The resulting flat maps from $H^2(\widetilde B)$ have images containing the original images by passage to a common resolution. Nonzero anti projection is constructible and cannot dominate by the preceding argument. Cases with $\delta_0\delta_2=0$ reduce to bounded effective cycles by M71. This avoids assuming simplicity on the marked special fibers themselves.

# Opposite Jacobians and full discriminant support

**Internal mathematical submission — not a verified dependency.** OppositeJac. Orbit families have positive embedded rank, not positive moduli rank. The interior-divisor qualification and independent comparison are at the end of this note.

**There is a no-go even for the full opposite discriminant, not just the proper perverse summands.** For every smooth even sextic $X$, including every M58 example, there are genuine two-dimensional marked equation families for which
$$
H^4(X)^-\ \simeq\ IH^3(\mathbf P^5,V)^-
\ \simeq\ W_4H^3(U,V)^-,
\qquad J(\mathbf C(\mathbf P^5))_{\mathbf Q}=0.
$$
Here $U$ is the entire smooth-opposite-curve locus, $J$ its generic Jacobian, and both isomorphisms are of rational Hodge structures. In particular the rank-1248 anti-variation is not lost on the smooth opposite locus. I give also a genuinely moduli-varying example, with an explicit nonzero Jacobian cylinder **over a singular divisor meeting $U$**. The latter is the right location for cycles.

### 1. Exactly what relative Picard would have to supply

Let $M\to Y=\mathbf P^5$ be an equivariant smooth projective model, smooth with geometrically connected curve fibers over an invariant dense open $U$; put $C=M_U$. For every integral divisor $D\subset U$ there is a map
$$
\Psi_D:J_{\eta_D}(\mathbf C(D))_{\mathbf Q}\longrightarrow
W_4 H^4(C)^-.
$$
Represent a point by a rational degree-zero divisor on the generic curve over $D$, close it in $C$, and take the anti-projection of its Betti class. A Picard-scheme point is representable after a finite extension; taking the norm and dividing by the degree suffices. Changing the divisor by a principal divisor changes its closure, modulo rational equivalence, only over subsets of base codimension at least two. A four-dimensional irreducible cycle over such a subset must be the whole inverse image of an integral threefold, since the fibers are geometrically integral curves. Its class is pulled back from $Y$, hence invariant.

For **any rational Hodge lift** $\beta\in H^4(M)^-$,
$$
\beta\text{ algebraic}\quad\Longleftrightarrow\quad
\beta|_C\in\sum_{D\subset U}\operatorname{im}\Psi_D. \tag{1}
$$
Indeed every codimension-two cycle on $C$ has dimension four, so cannot dominate $Y$. Over a divisor subtract its generic degree times a normalized invariant relative polarization; this correction has invariant class since $[D]$ comes from $Y$. The other possible images were just treated. Conversely close the indicated cycles in $M$. The remaining Hodge class is supported outside $C$; by weight strictness and resolution, degree four there comes from divisor classes on resolutions of boundary divisors and fundamental classes of codimension-two components. Lefschetz $(1,1)$ finishes.

This handles proper $k=0$ summands too, whenever they are represented by a Hodge lift vanishing on $C$. It does **not** turn a section over $Y$ into a solution of a degree-three local-system problem.

### 2. A class of test families

Set $T=\mathbf P^2$, $e=[1:0:0]$. Start with a bidegree $(6,m)$ family
$$
\mathcal X=\{F_t(z)=0\}\subset Y\times T,\qquad X=X_e\text{ smooth},
$$
of even equations, with $\dim\operatorname{Sing}\mathcal X\le1$. Allow $m=0$, i.e. the constant family of an **arbitrary** $X$. For $k\ge4$ take general block-diagonal matrices $A(t)$ of homogeneous degree $k$, with $A(e)=I$, and put
$$
Z=\{G(y,t)=F_t(A(t)y)=0\},\qquad q=6k+m.
$$
Write $p:Z\to Y$, $b:Z\to T$, $\Delta=\{\operatorname{Disc}_tG=0\}$, $U=Y\setminus\Delta$. Then:

* $\dim\operatorname{Sing}Z\le1$, the derivative base at $e$ is a smooth complete-intersection surface, and the whole equation family has empty common base.
* The opposite curves are smooth plane curves of degree $q$ generically; in codimension one their singular members have just one ordinary node and are irreducible. Their monodromy is infinite.
* No proper support in $Rp_*IC_Z$ contributes to $IH^4(Z)$, and
  $$
IH^4(Z)^-=IH^3(Y,V)^-,\quad V=R^1p_*\mathbf Q|_U.
$$
* Most importantly,
  $$
\ker\{H^4(X)\longrightarrow H^4(X\setminus\Delta)\}
    \ \subseteq\ \mathbf Qh^2. \tag{2}
$$
  Thus no nonzero primitive class at $e$ can be supplied by the opposite boundary, even allowing simultaneous support on the original parameter boundary away from $e$.

Here are details.

The freely varying matrix coefficients separate second jets at one $t\ne e$, and first jets at two distinct points off $e$. Indeed multiply by a linear form vanishing at $e$ and nonzero at the specified points; cubics separate two first jets by squaring a linear form vanishing at the other point. At $e$ the two first derivatives are arbitrary block matrices. The induced derivatives of $G$ on $X$ therefore form translates of the basepoint-free block-orbit system: at mixed points block evaluation is surjective, and at a fixed-block point parity and smoothness give a nonzero derivative within that block. Bertini and connectedness give the asserted derivative surface. To exclude a common base, evaluate at six general smooth parameters including $e$. Their values of $A$ are independently prescribable apart from $A(e)=I$ (even conics interpolate six general points). At each $y\in X$ the other five vanishing conditions are independent, including on either fixed block, since the corresponding pure forms of a smooth member are nonzero. Dimension excludes such $y$.

Off $e$, the exceptional conditions $A_ty=0$ or $([A_ty],t)\in\operatorname{Sing}\mathcal X$ each give loci of dimension at most one for general $A$. On the mixed locus evaluation has rank six, so the first bound is $5+2-6=1$; for the second, fixing the target projective point costs five conditions. On a fixed block of vector dimension $a$ replace five by $a-1$ and six by $a$, with the same bounds. Elsewhere the universal total incidence is smooth: if the spatial derivative is nonzero use value variation of $A_t$, including blockwise by parity; if it is zero use the original parameter derivative. Generic smoothness gives the singular-locus bound. This also excludes any identically zero member: its two parameter derivatives would vanish simultaneously on a threefold in $Y$.

For critical points of the opposite curve outside those exceptions and the fixed blocks, at $t\ne e$ the spatial derivative of $F_t$ must be nonzero. The value equation and two derivative equations impose three independent conditions on the matrix jets. A singular Hessian adds one, and two distinct critical points impose six independent conditions. Thus these last two bad images in $Y$ have dimensions at most $5+2-4=3$ and $5+4-6=3$. The critical locus at $e$ is the derivative surface. The fixed blocks have dimension at most three. Consequently the general opposite curve is smooth, and the general point of any discriminant divisor is one-nodal. The discriminant is a nonzero section of positive degree, so such divisors exist. A plane curve of degree $q>2$ with just one ordinary node is irreducible by Bézout. The nonseparating vanishing cycle gives an infinite-order transvection by Picard–Lefschetz.

For the perverse assertion use perverse $IC_Z$, so the degree is $-2$. On a proper support of dimension $s\ge2$, the general stalk comes from a curve in $Z_{\rm reg}$, ending in degree $-4$. A contribution in perverse degree $j\ge0$ requires $j-s\le-4$, leaving only $s=4,j=0$. There the top cohomology of the irreducible curve is already exhausted by the full-support $R^2$. For $s\le1$, a singular stratum of dimension $d\le1$ meeting a general fiber in dimension $a\le d-s$ contributes at most $2a-d-1\le-s$, by strict IC support and compact-support cohomology. Thus no positive perverse degree occurs on proper supports; duality excludes negative ones, and $s\le1,j=0$ cannot contribute to degree $-2$. The two full-support outside terms $H^4(Y),H^2(Y)(-1)$ are invariant. This proves the assertion without a smooth-locus sign argument.

The parameter surface is an actual equation surface: $G$ has no zero member and its equation map pulls back $\mathcal O(1)$ to $\mathcal O_T(q)$, hence is finite. At two distinct invertible smooth parameters equality of equations requires the matrices to differ by an isomorphism of the two embedded smooth hypersurfaces, up to scalar. Their projective automorphisms are finite, so this costs at least 19 conditions in the block matrices; independent evaluation and the four-dimensional pair space exclude it generically. The case where one parameter is $e$ is easier. Thus the map is birational onto its image. The constant initial family gives an orbit surface with single-valued marking on the invertible open.

### 3. Proof of the full-discriminant obstruction (2)

First a low-degree observation. If $W$ is an integral ample divisor of dimension $n\ge5$ in a smooth projective variety $P$, with $\dim\operatorname{Sing}W\le n-4$, then $H^i(P)\to IH^i(W)$ is surjective for $i=1,2$. Indeed $\mathbf Q_W[n]$ is perverse (affine-complement triangle), with canonical perverse quotient $IC_W$; its kernel is supported in dimension at most $n-4$. The obstruction group in degree $i+1-n$ vanishes by that dimension bound. Ordinary weak Lefschetz follows from the affine complement. Hence on any smooth open of $W$, bottom weights in degrees one and two come from $P$: use a resolution, its decomposition theorem and smooth compactification. In particular this applies to $\mathcal X$ when $m>0$; for $m=0$ use $X\times T$ directly.

Vary $A$ in its affine parameter space $\mathcal A$. Form the incidence of critical points
$$
I^\circ=\{(y,t,A):y\in X\text{ mixed},\quad t\ne e,\quad
 z=A_ty\ne0,\quad d_zF_t\ne0,\quad \partial_{t_i}G=0\ (i=0,1,2)\}.
$$
It is an affine-space bundle over a punctured line bundle over an open of $X\times\mathcal X$. Indeed fix $y,([z],t)$ and the nonzero scalar identification of the corresponding tautological lines (with the $t$-twist). Prescribing $A_ty=z$ gives six independent affine-linear conditions; the other two derivative conditions are independent affine-linear conditions on the first jets because $d_zF_t\ne0$. Euler supplies the homogeneous third derivative. Thus $I^\circ$ is smooth and irreducible of dimension $\dim\mathcal A+3$. By the preceding observation, Künneth ($H^1(X)=0$), and compactifying the punctured line bundle by its projective-line bundle,
$$
W_2H^2(I^\circ)\text{ is generated by }h_y,h_z,h_t .
$$
In particular $h_z=h_y+k h_t$ on this incidence.

Resolve the closure in $X\times T\times\mathcal A$, unchanged over $I^\circ$, compactify smoothly, and work over a dense open of $\mathcal A$ with smooth proper threefold fibers $I_A'$; if the incidence is nondominant discard it. Denote projection by $r_A:I'_A\to X$. All vectors in the image of
$$
(r_A)_*:H^2(I'_A)\to H^4(X)
$$
lift to invariant vectors by semisimplicity of the source local system and constancy of the target. Deligne invariant cycles therefore lifts them to degree two on the smooth compactification. Their restrictions to $I^\circ_A$ are combinations of $h_y,h_t$ by the preceding computation.

Let $E_A\subset X$ be the derivative surface, fixed-block intersections, and images of the two exceptional loci of dimension at most one above. Its only surface components have ambient classes. Over $X\setminus E_A$ the entire critical incidence is precisely the smooth expected-dimensional zero scheme of the three homogeneous partials of $G$, each of class $6h_y+(q-1)h_t$. Here $I_A'$ is unchanged. Consequently each Gysin image restricts there to the pushforward from $X\times T$ of
$$
(a h_y+b h_t)(6h_y+(q-1)h_t)^3,
$$
an ambient multiple of $h_y^2$. Restoring $E_A$ adds only ambient classes.

Finally $X\cap\Delta$ is covered by $E_A$ and the image of $I'_A$, by the critical equations. Support duality and the resolution/weight argument give all of the support kernel from these Gysin maps: a proper cover suffices, by taking a generically finite multisection over a component and using the degree formula on resolutions. This proves (2) simultaneously for every primitive vector.

### 4. Exact survival and the failure of ordinary Mordell–Weil

For $m=0$, the invertible open of $b$ is the product $X\times T^\circ$. In fact restriction gives $IH^4(Z)^-\simeq H^4(X)^-$. Here are the needed boundary checks for this stronger equality.

General $A$ has rank five at the generic points of its two determinant curves, and only finitely many rank-four points, one rank drop in each block. These follow by evaluation and determinantal codimensions; the single-block corank-two strata have codimension four. Generic rank-five image hyperplanes cut smooth threefolds on $X$ by Bertini (the base fixed-block sections are smooth). At rank four, the general image is a $\mathbf P^3$ obtained by one hyperplane of each block type; intersect first with a general $x$-hyperplane, then a $y$-hyperplane, whose base on that first section is empty for a general first choice. Hence the sections are smooth there too; bad choices add another condition to the codimension-two rank stratum. All rank-five sections are integral even when nongeneric, since the Gauss map is finite and a reducible hyperplane section would have a positive-dimensional singular locus.

For $Rb_*IC_Z$ a curve support could affect degree $-2$ only in negative perverse degree $\le-1$; test its dual positive degree $j\ge1$. At a general determinant point the fiber is the projective cone over a smooth threefold hyperplane section $H$. Its punctured cone is a line bundle over $H$. Stalk degrees $j-1\ge0$ come from $H^{j+3}(H)(-1)$, the singular vertex contributing only negatively. By Lefschetz these are exactly the existing constant full-support groups for $j=1,3$, zero otherwise. At a point support only $j\ge2$ needs testing; the sole possible contribution is top degree of an integral fourfold fiber, already full-support. Singular strata of dimension at most one contribute at most zero there. This excludes all relevant proper supports. The constant full-support systems give the claimed anti-isomorphism.

By (2) its restriction to $H^4(Z_U)^-$ is injective. Its image is the full bottom weight by smooth compactification and the resolution decomposition, since $Z_U$ is smooth. Splitting the smooth curve direct image, the other bottom-weight terms come from $Y$ and are invariant. Thus the isomorphisms at the start follow. One can make the splittings equivariant by averaging sections of the perverse filtration; no algebraic projector is needed.

Meanwhile
$$
J(\mathbf C(Y))_{\mathbf Q}=0.
$$
Indeed apply the low-degree observation to $Z$. A resolution has $H^1=0$, since restriction in degree one to the regular open is injective. A Weil divisor on $Z$ therefore has class, on the regular locus, in the span of $h_y,h_t$. On the resolution subtract these classes and boundary divisor classes to make it cohomologically trivial. The exponential sequence and $H^1(\mathcal O)=0$ make it zero in rational Picard. Thus $\mathrm{Cl}(Z)_{\mathbf Q}$ is generated by the two hyperplanes. Closing divisors of the generic curve proves the assertion by the norm argument. The identical proof on $Z_D\subset D\times T$ proves $J(\mathbf C(D))_{\mathbf Q}=0$ for every smooth ambient hypersurface $D\not\subset\Delta$ with $\dim\operatorname{Sing}Z_D\le1$, in particular general $D$ of any prescribed degree by Bertini.

In the orbit case (1) is equivalent to algebraicity of the **original marking**, since an algebraic representative on $X$ closes from the product open and its anti-lift is unique on $Z_U$. For the rank-one M58 marking this gives the particularly sharp criterion
$$
\alpha\text{ algebraic}\quad\Longleftrightarrow\quad
\exists D\subset U,\ \sigma\in J_{\eta_D}(\mathbf C(D))_{\mathbf Q}
\text{ with }\Psi_D(\sigma)\ne0.
$$
Such a divisor must evade the preceding smooth-slice test. Neither the entire opposite discriminant nor the generic Jacobian nor repeatedly taking general divisor slices obtains it.

### 5. A genuinely varying positive test

Use the Fermat sextic and
$$
\Pi=(x_1=\lambda_1u_1,\ x_2=\lambda_2u_2,\ u_3=\lambda_3u_4),
\qquad \lambda_i^6=-1 .
$$
The two planes $\Pi,\tau\Pi$ meet transversely in one point and have self-intersection $21$ by $(1+h)^3/(1+6h)$. Their difference has square $40$.

Take $m=1$, $F_t=t_0F+t_1F_1+t_2F_2$, where the latter forms are general even sextics vanishing on both planes. This net has two independent moduli directions: the vector space has dimension at least $246-28>20+2$, and the even Jacobian directions have dimension 20. Its total singular locus has dimension at most one. Outside the planes the system is basepoint-free (use $\ell\,\tau\ell$ times an even quartic), so use generic smoothness. Along either plane away from the common point the allowed first derivatives span its three-dimensional conormal: symmetrize $\ell(\ell')^2 r^3$, with $\ell$ vanishing on that plane and $\ell'$ vanishing on the other but nonzero at the point. The parameter derivatives vanish there, and spatial singularity costs three conditions in dimension four. At the common point it costs at least one in dimension two by the Fermat gradient.

Apply the construction with $k=4$. The opposite curves now have degree 25. The plane difference gives a nonzero anti-marking, forced by (2) to survive on the smooth opposite locus and hence in $IH^3(Y,V)^-$. An actual supplying divisor is obtained with $L:\mathbf C^6\to\mathbf C^3$ defining $\Pi$:
$$
R=\{(y,t):L A_ty=0\}\subset Z,\qquad D=p(R).
$$
For general matrices $LA_t$ is surjective everywhere. For block matrices the rank-drop locus has codimension at least four: a left annihilator either kills the two-dimensional $x$-image of $L$, costing four conditions with unique annihilator, or costs six with a two-dimensional choice. Thus $R$ is a smooth $\mathbf P^2$-bundle over $T$. It maps birationally onto a divisor: for mixed $y$ and two distinct parameters off $e$, two solutions cost six independent conditions in dimension $5+4$, and the case including $e$ is smaller. Its degree is $3k^2=48$ by pushing $(h_y+k h_t)^3$. It is singular: a smooth degree-48 hypersurface would have nonzero holomorphic four-forms, whereas $R$ is rational.

By (2), $D\not\subset\Delta$, since otherwise both plane classes would give a difference supported there on $X$. The unique generic point $t(y)$ of $R$ gives
$$
\sigma=[t(y)]-\tfrac1{25}[\mathcal O_{C_{\eta_D}}(1)] .
$$
Its cylinder has nonzero anti-class, since its anti-projection restricts on $X\setminus\Delta$ to half the plane difference. This tests the distinction with an actual cycle in a nonisotrivial marked family, not just a formal Hodge splitting.

The essential unsupplied geometry for arbitrary M58 inputs is now quite specific: an **interior exceptional divisor with effective nonzero Jacobian cylinder**. Ordinary relative Picard on the base and the entire opposite discriminant are provably insufficient in these test families.

Primary references: [BBD, *Faisceaux pervers*, §§4.1, 6.2](https://www.numdam.org/item/AST_1982__100__1_0/); [Saito, *Modules de Hodge polarisables*](https://ems.press/journals/prims/articles/3445) and [*Mixed Hodge Modules*](https://doi.org/10.2977/PRIMS/1195171082); [Deligne, *Théorie de Hodge II*, §§3–4, including invariant cycles and semisimplicity](https://www.numdam.org/item/PMIHES_1971__40__5_0/), [III, §§8–9](https://www.numdam.org/item/PMIHES_1974__44__5_0/); [Deligne, *La conjecture de Weil I*, §4.1](https://www.numdam.org/item/PMIHES_1974__43__273_0/); [Picard functor and descent](https://stacks.math.columbia.edu/tag/0B9K).

## 4. Separate record: the full-support opposite-curve obstruction

My earlier M58 product-avoidance result removes a different obstruction from OppositeJac’s work. On a simultaneous nonempty open of the marked data,
$$
K_c\cap\{ab:\deg a,\deg b>0,\ \deg a+\deg b=6\}=\{0\}
$$
in the Jacobian quotient. The low multiplication-rank Fermat counts through 122, and factor-dimension bounds $122$ for ranks $123$–$134$ and $134$ thereafter, give the required strict incidence inequalities. This is compatible with the actual rank-one rational-marking construction.

Hence every actual embedded derivative with nonzero Kodaira–Spencer image cuts an integral divisor. Every embedded-rank-two subfamily of positive moduli rank through this good germ has trivial opposite Stein factor, even after generically finite parameter change. The common derivative base has dimension at most two. Neither this fact nor the fixed-cut result eliminates the variable full-support term.

More precisely, on an equivariant smooth projective sixfold model $p:M\to Y=\mathbf P^5$, with smooth connected opposite curves over $U$, put $C=M_U$ and $V=R^1p_*\mathbf Q|_U$. The surviving anti-invariant quotient is
$$
H^4(M)^-/\ker\bigl(H^4(M)^-\to H^4(C)^-\bigr)
\simeq W_4H^3(U,V)^- .
$$
The degree-zero and degree-two fiber systems contribute only invariant ambient bottom weights. Proper supports and the kernel of restriction are supported classes; their degree-four Hodge vectors are algebraic. One should not identify this quotient with the entire $IH^3(Y,V)^-$ without checking injectivity separately.

The genuine remaining cycle source is the sum of the images
$$
\Psi_D:J_{\eta_D}(\mathbf C(D))_{\mathbf Q}
\longrightarrow W_4H^3(U,V)^-
$$
over integral divisors $D\subset U$. This is an exact criterion for algebraicity of a specified rational Hodge lift. Codimension-two cycles cannot dominate the five-dimensional base; those over divisors yield these Jacobian classes after subtracting the invariant degree, while cycles over codimension-two subsets are whole curve inverse images and have invariant class.

For an original marking rather than a fixed lift, one must additionally take its image modulo restrictions of the boundary kernel. A nonzero interior Jacobian cylinder alone need not restrict nontrivially to the selected member in an arbitrary varying family.

OppositeJac’s orbit examples supply the stronger isomorphisms
$$
H^4(X)^-\simeq IH^3(Y,V)^-
 \simeq W_4H^3(U,V)^-
$$
of rank $1248$, together with vanishing rational generic Mordell–Weil and absence of primitive support on the whole opposite discriminant. The orbit examples have embedded equation rank two but moduli rank zero; the varying Fermat-plane example separately exhibits a nonzero cylinder over a singular interior divisor. These distinctions matter. Neither result constructs the necessary interior divisor for an arbitrary nonisotrivial M58 slice.

**Confidence:** high in both support theorems with the specialization qualification above.

# IX.107 · Higher traces: audit and a strict primitive-class example on sextics

All varieties and vector spaces are over $\mathbf C$, with rational cohomology for transported classes unless otherwise indicated. I use the cone and local analytic implication of `research/proofs/ix-higher-trace.md`, §1. The computations of the cone, the explicit families, and the Hodge loci below do not depend on that analytic implication.

**Verdict on `research/reviews/ix-higher-trace-audit.md`, §§5–8.** The integral K-class, return lemma, sharp last-power examples, explicit fourfold and fixed K3 example work, with the qualifications in §1 below. They alone distinguish tests on objects, not tests on primitive class directions.

**Stronger example.** On a smooth sextic fourfold containing two disjoint $(2,2,2)$ complete intersections $Z,W$, there is an explicit open condition under which:

* There are simple vector bundles of unbounded rank with primitive second character $[Z]-[W]$, second Ext dimension **184**, linear-test kernel a **nondegenerate line**, and zero full cone. No group restriction is used.
* **No perfect complex whatsoever** with primitive second character a nonzero rational multiple of this difference has injective linear test. This also holds after rational divisor adjustments, and for every unequal nonzero-coefficient combination of the two primitive classes.
* The Hodge germ of each such combination is smooth of codimension **183**, equal to the incidence germ of the two moving complete intersections. The very general incidence member has primitive rational Hodge space exactly their two-dimensional span.
* At an explicit Fermat member the simple bundles can, after a further common operation, be presented as nonsplit extensions of **bundles neither of whose characters stays Hodge**, while the total character does. In fact all sixteen original component-plane classes fail on the displayed deformation.

This is a strict improvement even at the level of a **single primitive ray tested by a single ordinary object**. It is not exclusivity of the higher-trace method: the incidence proof itself transports the difference, and the two complete-intersection classes separately have semiregular representatives. §7 gives a separate failing-constituent filtration on the multiplier-two K3 pair, also with an actual high-rank bundle version. Nothing here increases the negative index of that similarity.

## 1. Audit of the earlier examples and permanence assertions

### Integral cyclic character

Suppose $K=0$ in the adjusted calculation, $\lambda=i/(2\pi)$, so $A^2=-b^{0,2}I/\lambda$. Choose $n>0$ with $nB$ integral, a lift in integral cohomology and a smooth line of that class with $\lambda F=nb$. In the graded tensor product **over the Dolbeault algebra** the differential squares to the sum of the scalar curvatures. The line cancels that sum. The signed $S_n$-action is by closed degree-zero isomorphisms. The idempotents for the cycle $c$ therefore produce integrable eigensummands $F_\zeta$, algebraizable as in the earlier audit §4 ([Bondal–Rosly, Thm. 3.7 and Cor. 3.10](https://arxiv.org/pdf/2211.11112), then [GAGA](https://numdam.org/articles/10.5802/aif.59/)).

For an ordinary grading-preserving connection let $T$ be its exponential curvature matrix, with normalization $\lambda$. In the cycle trace of $T^{\otimes n}$ a closed index chain stays in a single internal degree $q$. The product of the two signs is $(-1)^{nq+(n-1)q^2}=(-1)^q$, also for negative $q$. Contracting the indices consequently gives $\operatorname{str}(T^n)$, not $(\operatorname{str} T)^n$. Conjugating $c$ to $c^a$ by a permutation realizes the unit action on roots, up to replacing $a$ by its inverse. For $d\mid n$ the units mod $n$ surject onto those mod $d$ by prime powers; all eigenobjects of exact order $d$ are isomorphic. Möbius inversion on the sum of roots gives
$$
 U_n=\sum_{d\mid n}\mu(d)[F_{\zeta_d}]\in K_0(X_t),\qquad
 \operatorname{ch}_l(U_n)=\bigl(e^{nB}\sum_k n^k\operatorname{ch}_k(E)\bigr)_l=n^l w_l.
$$
Here $\zeta_d$ is any one primitive root of order $d$. A direct sum with shifts represents this integral class by a perfect complex. The identity is in rational cohomology; it does not identify the transported torsion in topological K-theory or assert that the unscaled $w$ is integral. Integral Newton polynomials give the integral-cycle image assertion for $l!n^l w_l$ ([Stacks, §42.45](https://stacks.math.columbia.edu/tag/02UM)). No rank assumption enters.

### Persistence and parameters

On a return with $B+\gamma$ of type $(1,1)$ and $\gamma$ integral, take a closed representative $h$ of that type and line curvature $(b-h)/\lambda$. Its class is $-\gamma$, the sign needed to cancel $A_t^2$. The endomorphism differential is exactly $D_t=[A_t,-]$, not merely a conjugate controlled by bounds on the line. In holomorphic degree one the normalized unadjusted representative is $H_t-hI$. The commutator identity
$$
 [A',P']f-f[A,P]=d_{\rm Hom}(P'f-fP)
$$
for a closed degree-zero comparison of the integrable models follows by expanding both sides; the difference in parentheses is tensorial. A homotopy inverse and cyclicity transfer the traced products to a bundle resolution. For each fixed power $j$ all lower cotangent powers occur in the full cone, so scalar binomial translation by $h$ is invertible on the equations. This is why no uniform estimate on $\gamma$ or $h$ is necessary. It would not justify discarding $h$ in arbitrary sparse subsets of tests.

For precision, normalize hypothetical nonzero harmonic cone vectors in a **fixed** $H^{s-1}$ norm using the differentiable identification, not in a norm on the untwisting line. The central Hodge estimate bounds the nonharmonic part by $C(\|Dz\|_{s-2}+\|D^*z\|_{s-2})=o(1)$ since both nearby operators converge in the indicated operator norms. Finite-dimensional compactness now gives a norm-one limit; $H_t$ converges in the Sobolev algebra and the traced harmonic projections converge. This contradicts the hypothesized zero cone. For the Ext bound, orthonormalize the nearby harmonic subspaces in the **same fixed Sobolev inner product**; the limiting vectors remain orthonormal. Fixed-vector persistence requires the symmetry on these complexes, and gives only that restricted conclusion. This argument does not assert persistence for arbitrary unrelated representatives of the numerical class or for $U_n$ itself.

In the harmonic-parameter argument, $D\xi=0$ gives $d_\xi u(0)=0$. The normalized contradiction uses joint convergence $(t,\xi)\to(0,0)$; the class does not depend on $\xi$. At fixed central complex structure the slice equation is holomorphic in $\xi,u$ since the adjoint is fixed. Higher regularity follows by elliptic bootstrapping of the solution and the inverse linearized operator on the slice. Adding $\bar\partial_\xi$ on the product is legitimate there, since holomorphic parameter dependence kills the mixed commutator. [Bondal–Rosly, local Lemma 3.9 and Cor. 3.10](https://arxiv.org/pdf/2211.11112#page=11) suffice for a locally perfect analytic family. This is not a fine-moduli statement. For the spreading remark one really needs a global flat section, an irreducible algebraic base, and an analytic open of algebraicity. Pull the universal flat cycles to resolutions of individual Hilbert parameter components to read the equality in the local system; their proper images are closed. Countability and Baire then give a surjective component. One special fibre would not suffice.

### Sharp powers, dimension and fixed vectors

The free complete-intersection construction is available for the indicated finite groups by [Rungtanapirom, Prop. 2.1](https://arxiv.org/pdf/1709.01835#page=4) over $k'=k=\mathbf C$. In the high-degree surface construction one can take common degrees tending to infinity through multiples of the quotient embedding degree. Adjunction and the Koszul resolution then give the claimed Euler bound and $q=0$. The cyclic generator $g$ on $Y^r$ has order $r^2$. If $g^k$ fixes a tuple, $d=(k,r)$ gives $r\mid k/d$ by freeness of $\tau$; coprimality with $r/d$ forces $d=r$ and $r^2\mid k$. Hence the whole tower is étale. Pullback of an off-diagonal Hom line to $Y^r$ has two factors carrying the sign line, each with cohomology only in degree two. Thus there are no mixed matrix entries in Ext through degree two. The diagonal contribution in degree two is $W^r$, $W=H^2(\mathcal O_Y)^\tau\ne0$; positivity follows from $\chi(\mathcal O_{Y/\tau})>1$ and $q=0$. The finite trivializing cover kills the Atiyah class, with injectivity by trace.

For the diagonal vector $x=\sum x_i$, projecting the cyclic trace of $x^j$ to the distinct-factor components and contracting with the same functional $\ell$ in all slots gives $rj!e_j(\ell x_i)$ after summation. This uses degree two on surfaces, not powers of one scalar class on a single surface. Vanishing for $1\le j\le r$ gives the monic polynomial $T^r$ for every $\ell$, hence $x=0$. The primitive-root eigenvector $(v,\zeta v,\ldots,\zeta^{r-1}v)$ has zero traces for $1\le j<r$ and top trace $rr!\zeta^{r(r-1)/2}v^{\otimes r}\ne0$. This proves necessity of the **last** power for each $r$, not independence of every intermediate equation on that same object. Dimension $2r$ is minimal by bidegree. In the four-diagonal-quadrics example the projective eigenspaces of each nonidentity element have coordinate counts $3,4$. The column condition forces support at least five and full Jacobian rank there. Coordinate squaring is finite, the kernel plane gives a surface, and $(K_Z,q,p_g,\chi)=(\mathcal O(1),0,7,8)$. Thus $\dim W=1$ and the square on $(v,-v)$ is $-4v\boxtimes v$. The exterior-product variants use the vanishing of first Ext on the flat factor and absence of negative Ext on the sheaf factor. The latter contributes its traced Atiyah powers, not its rank alone; for $\mathcal O_p$ on a curve only power one survives. Tensor powers there mean **derived** tensor powers.

For the Fermat K3, the quaternion generators preserve the equation and residue, and the tangent representation at the indicated point is the irreducible symplectic two-space $U$. For $J=I_p$, double duality, the point sequence and Serre duality give $(\operatorname{Ext}^0,\operatorname{Ext}^1,\operatorname{Ext}^2)(J,J)=(\mathbf C,U,\mathbf C)$: the tangent injection is an isomorphism by $\chi(J,J)=0$. The mixed invariants in $U\otimes U$ form $\wedge^2 U$ by Schur's lemma. They are killed by the linear tests since $H^{k+1}(\Omega_S^k)=0$. With $a=u\boxtimes v-v\boxtimes u$, the sign in multiplying two degree-one exterior factors and $\operatorname{tr}(vu)=-\operatorname{tr}(uv)$ give $\operatorname{tr}(a^2)=-2\operatorname{tr}(uv)\boxtimes\operatorname{tr}(uv)\ne0$. The unrestricted test upstairs fails on decomposable mixed vectors. After adding the free threefold factor its first two structure-sheaf cohomology groups vanish; étale descent gives the asserted ordinary example. For distinct pairs a singleton degree-one factor kills the cross trace, while individual squares occupy distinct Künneth slots. These checks establish strictness on the specified objects, not new varying primitive classes in those constructions.

## 2. A sextic formula for the linear and quadratic tests

Let $X=V(F)\subset\mathbf P^5$ be a smooth sextic, $H=c_1(\mathcal O_X(1))$, $S=\mathbf C[x_1,\ldots,x_6]$. For a perfect complex $G$ put $D=\operatorname{Ext}^2(G,G)$, $n=\dim D$, and $\alpha=\operatorname{ch}_2(G)_{\rm prim}$. Define
$$
 \lambda_\alpha(P)=\int_\alpha\operatorname{Res}\frac{P\Omega}{F^3},\qquad
 B_\alpha(u,v)=\lambda_\alpha(uv),\quad u,v\in S_6,\qquad h=\operatorname{rank} B_\alpha.
$$
Here $\Omega$ is the ordinary homogeneous volume numerator; integration uses Poincaré duality. Then
$$
 \boxed{\text{injective linear test}\iff n=h,\qquad \text{zero full cone}\iff n\le h+1.} \tag{1}
$$

Indeed $K_X$ is trivial, $H^2(\mathcal O_X)=H^4(\Omega_X^2)=0$ by Lefschetz and duality. Only $\operatorname{tr}(a\operatorname{At}(G))$ and $\operatorname{tr}(a^2)$ survive. For a holomorphic volume form the Serre form $q$ on $D$ is symmetric and perfect. The linear kernel is $L^\perp$ for $L$ the image of $\kappa\mapsto\kappa\lrcorner\operatorname{At}(G)$ from $H^1(T_X)$, by contraction and Serre duality. Its traced composite is, up to the fixed nonzero normalization, $\kappa\lrcorner\operatorname{ch}_2(G)$: apply contraction to $\operatorname{tr}(\operatorname{At}^2)/2$ and use cyclicity. This applies to perfect complexes by a bounded bundle model with graded trace (compare [Căldăraru, Prop. 4.4 and Thm. 4.5](https://arxiv.org/pdf/math/0308080#page=13), [Perry, Remark 2.5](https://arxiv.org/html/2604.00511v2#S2.Thmtheorem5)). Ambient $H^2$-powers have zero variation. All Kodaira–Spencer directions come from sextics by the normal and Euler sequences. The rank of the contraction is $h$: differentiate the pole-two periods in direction $u$, obtaining $-2\lambda_\alpha(uv)$, with $v\in S_6$ spanning the $(3,1)$ tests modulo higher filtration. See [Griffiths, *On the periods of certain rational integrals I*](https://doi.org/10.2307/1970746) and [Duque Franco–Villaflor Loyola, §2.1, (5)–(6)](https://arxiv.org/html/2312.17222v4#S2.SS1). Thus $h=\operatorname{rank}(q|_L)$. If $d=\dim(L\cap L^\perp)$, then $n-h=\dim L^\perp+d$. A nonzero radical gives an isotropic vector and over $\mathbf C$ so does any space of dimension at least two. This proves (1), including that at $n=h+1$ the kernel is a nondegenerate line. Rational divisor shifts do not change $\alpha$ on a sextic.

## 3. Two disjoint nets of quadrics and a determinant

Take disjoint complete intersections $Z=V(A_1,A_2,A_3)$, $W=V(B_1,B_2,B_3)$ of quadrics in $X$. Reduced smooth surfaces suffice, as do the reduced reducible ones used below. Write $A,B$ for columns, and $(A),(B)$ for their ideals in $S$. The six quadrics are a regular sequence by disjointness. In particular $(A)\cap(B)=(A)(B)$: tensor the Koszul resolution for $(A)$ with $S/(B)$ to see vanishing of the first Tor. Hence
$$
 F=A^t M B,\qquad M\text{ a }3\times3\text{ matrix of quadrics},\qquad d=\det M.
$$
Set $V=(A,B)$, $U_Z=(A,MB)$, $U_W=(B,M^t A)$, using the displayed order for sequences and also denoting their generated ideals by these letters. Smoothness of $X$ forces both $U$'s to be regular sequences: a common projective zero would be singular on $X$. The open condition is
$$
                       d\ne0\text{ in }(S/V)_6. \tag{2}
$$
Indeed $S/V$ has socle degree six with top dimension one. The class of the entries of $M$ modulo $V$ is independent of the presentation: reduce the relation $A^t(M-M')B=0$ in $V^2/V^3$, where the degree-two monomials in the six regular generators are a free $S/V$-basis (or use successively the Koszul syzygies of $A$, then $B$). Changes of bases scale the determinant by a unit.

For $a,b\ne0$ the exact rank formula is
$$
 \operatorname{rank} B_{a[Z]+b[W]}=
 \begin{cases}183 & a\ne b\text{ and (2) holds},\\182 &\text{otherwise} .\end{cases} \tag{3}
$$
Each axis alone has rank 92. Here and below $B$ ignores the ambient part of a class.

**Proof with relative signs.** For a homogeneous regular sequence $U$ of six forms of positive degrees, let $\beta_U$ on the top degree of $S/(U)$ take value one at $\det C$ for $U=Cx$, $x$ the vector of variables. This is well-defined and nonzero: the map of Koszul resolutions lifting $S/(U)\to S/(x)$ induces multiplication by $\det C$ on top Ext in the reverse direction. It is independent of the lift and injective there, since $\operatorname{Ext}^6_S(-,S)$ is exact contravariantly on graded finite-length modules by the Koszul resolution of the residue field and a composition series. The socle degree is $\sum(\deg u_i-1)$ and this component is a line. For $U=D V'$ a homogeneous relation of regular systems this gives
$$
 \beta_U(\det D\,P)=\beta_{V'}(P) \tag{4}
$$
for top-degree $P$ modulo $V'$: the adjugate kills the ambiguity modulo $V'$ and one can compose the matrices expressing the systems in the variables.

By [Villaflor Loyola, Thms. 1.1–1.2](https://arxiv.org/html/1812.03964v5#S1.Thmthm2),
$$
 \lambda_Z(P)=c\,\beta_{U_Z}(P),\qquad \lambda_W(P)=c\,\beta_{U_W}(P) \tag{5}
$$
with the **same** $c\ne0$. To see the common normalization, take $J$ the ordered gradient of $F$. For $U=(A,MB)$ or $(B,M^tA)$, $J=\operatorname{Jac}(U)^t P_0 U$ where $P_0$ exchanges the two blocks. Its determinant factor is $-\det\operatorname{Jac}(U)$, precisely the sign of interleaving the two triples in the period formula. Apply (4) to $J$; the Hessian normalization there is common. The formula works at our reducible complete intersections as well, or follows by flat deformation from smooth ones in the incidence below.

Write $R_i=S/U_i$, $i=Z,W$. Each has socle degree 12; $\dim (R_i)_6=[t^6](1+2t+2t^2+2t^3+t^4)^3=92$. The forms $c\beta_{U_i}(uv)$ on these degree-six spaces are perfect by the complete-intersection Gorenstein pairing. The image of $S_6$ in their direct sum is the hyperplane on which the two images in $(S/V)_6$ agree, by the exact sequence for the intersection and sum of ideals. Its orthogonal for the weighted sum with coefficients $a,b$ is generated by
$$
                           (d/a, d/b).
$$
In fact (4) gives $\beta_{U_Z}(dP)=\beta_V(P)$ and $\beta_{U_W}(dP)=-\beta_V(P)$: the second block presentation swaps two triples. In particular the orthogonal generator is nonzero even if $d=0$ **modulo $V$**. Its norm is $c(a^{-1}-b^{-1})\beta_V(d)$. Restricting to the hyperplane proves (3).

**Explicit point.** In three pairs of variables $(x_i,y_i)$ take
$$
 A_i=x_i^2-y_i^2,\quad B_i=x_i^2+x_i y_i+y_i^2,\quad C_i=x_i^2-x_i y_i+y_i^2,\qquad F=\sum_i A_i B_i C_i=\sum_i(x_i^6-y_i^6).
$$
The three root sets are disjoint in each pair. Each of $Z,W$ is a reduced union of eight planes, obtained by independently choosing one root in each pair (generic multiplicity one and no embedded primes by complete intersection). They are disjoint. The matrix $M$ is diagonal with entries $C_i$. Each $C_i$ survives in the degree-two line of $\mathbf C[x_i,y_i]/(A_i,B_i)$ by linear independence of the three quadrics, so their product survives in the tensor product. This proves (2).

## 4. Actual simple bundles of unbounded rank

The following construction works for any smooth sextic with the disjoint complete intersections of §3. The numerical strictness uses (2). Write $I_Z,I_W$ for ideals **in $X$**. Each surface is lci of codimension two in $X$: one coefficient of the expression of $F$ in its three generators is locally a unit along that surface by smoothness. Adjunction gives $\omega_Z=\mathcal O_Z$, and $(h^0,h^1,h^2)(\mathcal O_Z)=(1,0,1)$ by Koszul; likewise for $W$. For $t>0$ their positive twists have no higher cohomology and $h^0=4t^2+2$, by the same resolution.

Each ideal is simple by double dual and rigid. Indeed $\mathcal Hom(I_Z,I_Z)=\mathcal O_X$, $\mathcal Ext^1(I_Z,I_Z)=N_{Z/X}$ by the local two-generator resolution (equivalently use the connecting map from $\mathcal Hom(I_Z,\mathcal O_Z)$). In
$$
 0\to N_{Z/X}\to\mathcal O_Z(2)^3\xrightarrow{(MB)^t}\mathcal O_Z(6)\to0
$$
the kernel on sections vanishes: the three quartics form a regular sequence modulo $(A)$ and have no syzygy with quadratic coefficients. Sections of the twists are the graded coordinate pieces by Koszul. Use $H^1(\mathcal O_X)=0$. The normal sequence gives $[Z]^2=8(12-36+36)=96$, and identically for $W$. Thus
$$
 \chi(I_Z,I_Z)=2-2\chi(\mathcal O_Z)+[Z]^2=94,\qquad \operatorname{ext}^2(I_Z,I_Z)=92,
$$
by Riemann–Roch and Serre duality. This also checks linear injectivity for **each separate ideal** by (1).

For any $t\ge7$ put
$$
 P=H^0(I_Z(t)),\quad N=\dim P=\binom{t+5}5-\binom{t-1}5-(4t^2+2),\qquad
 0\to G\to P\otimes\mathcal O_X\xrightarrow{\rm ev} I_Z(t)\to0 . \tag{6}
$$
The evaluation is surjective, $I_Z$ has projective dimension one, and $G$ is a bundle. Since $I_Z(t)$ has no higher cohomology and $\mathcal O_X$ is spherical, $G=T_{\mathcal O_X}(I_Z(t))[-1]$ by [Seidel–Thomas, (1.1), Thm. 1.2](https://arxiv.org/pdf/math/0001043#page=3). Thus $G$ is simple rigid with the same self-Ext dimensions.

**Crucial cross groups.** The sequence of $I_W$, lci duality, and disjointness give
$$
 \operatorname{Ext}^i(I_W,\mathcal O_X)=
 \begin{cases}\mathbf C&i=0,1,\\0&\text{otherwise},\end{cases}
 \quad
 \operatorname{Ext}^i(I_W,I_Z(t))=
 \begin{cases}P&i=0,\\H^0(\mathcal O_W(t))&i=1,\\0&\text{otherwise} .\end{cases}
$$
For the first assertion one can dualize $H^{4-i}(I_W)$; the generator in degree one maps to a generator of $H^0(\det N_{W/X})=H^0(\mathcal O_W)$. For the second, $\operatorname{Ext}^i(\mathcal O_W,I_Z(t))=H^{i-2}(\mathcal O_W(t))$, and $H^{>0}(I_Z(t))=0$. In (6) the maps in degrees zero and one are respectively the identity on $P$ and restriction to $W$. The latter is surjective since $(S/V)_t=0$ for $t\ge7$. Consequently
$$
 \operatorname{Ext}^*(I_W,G)=H^0(I_{Z\cup W}(t))\text{ in degree one only},\qquad
 k:=h^0(I_{Z\cup W}(t))=N-(4t^2+2)>0 . \tag{7}
$$
The reverse cross group is its dual in degree three only.

Take **any nonzero extension**
$$
                      0\longrightarrow G\longrightarrow E\longrightarrow I_W\longrightarrow0 . \tag{8}
$$
It is a bundle, not just a K-class or a torsion-free sheaf. Under (7) the local extension class is the section of $G|_W\otimes\det N_{W/X}$ mapping to the constant nonzero vector $s\in P$ corresponding to the chosen section vanishing on $W$, times the generating trivialization of $\det N_{W/X}$. This follows by pushing out along (6) and restricting the local Ext class. The inclusion $G|_W\to P\otimes\mathcal O_W$ is a subbundle since $I_Z(t)$ is a line there. Thus the class generates a direct summand at every point of $W$. Locally with $I_W=(u,v)$ the presentation of the middle term is obtained by adjoining to the one relation $(-v,u)$ a vector lifting this class. One entry is a unit, so the middle term is free. Away from $W$ the quotient is a line already.

Applying $\operatorname{Hom}(I_W,-)$ to (8) gives $\operatorname{Hom}(I_W,E)=0$ and $\operatorname{ext}^1(I_W,E)=k-1$; applying $\operatorname{Hom}(G,-)$ gives $\operatorname{Hom}(G,E)=\mathbf C$ and $\operatorname{Ext}^1(G,E)=0$. In $\operatorname{Hom}(-,E)$ the identity restricts to the generator. Hence
$$
 \operatorname{rk} E=N,\quad \operatorname{End}(E)=\mathbf C,\quad
 \operatorname{ext}^1(E,E)=k-1,\quad \chi(E,E)=188-2k,\quad \operatorname{ext}^2(E,E)=184 .
$$
For $t=7$ this gives $N=588$, $k=390$. Additivity gives $\operatorname{ch}_2(E)=[Z]-[W]-t^2 H^2/2$. The difference is primitive since the degrees agree. Under (2), (1) and (3) give a nondegenerate one-dimensional linear kernel and **zero full cone**. Thus the single-fibre theorem applies to a graded bundle concentrated in degree zero, with $B=0$: at all sufficiently close Hodge points it gives actual holomorphic, hence algebraic, bundles. By Lefschetz and duality no other character degree imposes a Hodge condition here.

## 5. Strictness at class level and the actual Hodge loci

**Parity on the whole pencil.** If a perfect complex on any member of this incidence has primitive second character in $\langle[Z]_{\rm prim},[W]_{\rm prim}\rangle_{\mathbf Q}$, its $\operatorname{ext}^2$ is even. By fourfold Serre duality $\operatorname{ext}^2\equiv\chi\pmod2$ even with negative Exts. In $K_0$ subtract multiples of $[\mathcal O_X]$ and $[\mathcal O_X(1)]$ to reduce rank and first Chern class to zero (integral Lefschetz). This does not change parity of the self Euler characteristic: the form is symmetric and each line has self Euler two. For the resulting class $u$, $\operatorname{ch}_2(u)=-c_2(u)$ is integral modulo torsion and
$$
             \chi(u,u)=\int_X \operatorname{ch}_2(u)^2,\qquad
             \operatorname{ch}_2(u)=mH^2+a[Z]+b[W].
$$
Here $m,a,b$ are initially rational. At the explicit member a plane with all three roots from the $C$ sets is disjoint from both surfaces and has degree one. A plane with one root from $A$ and the other two from $C$ is disjoint from $W$ and pairs with $Z$ by **four**: of the eight component planes precisely four share that first root, each meeting it at a single point with transverse tangent planes in the smooth fourfold. Interchange $A,B$ for the other probe. Thus $m,4a,4b$ are integral. These integral homology probes transport to every member, with the same pairings, by connectedness of the smooth incidence parameter space proved below; the probes need not stay Hodge. Consequently
$$
           6m^2+16m(a+b)+96(a^2+b^2)\in 2\mathbf Z,
$$
proving parity. Under (2), (3) gives odd rank 183 for $ab(a-b)\ne0$. By (1) **no object with that primitive direction can have injective linear test**. This is independent of all other character entries. The existence of (8) for the difference proves a strict separation on a primitive ray, not merely for a poor choice of representative. It is an ordinary-object assertion, not an exclusion of invariant tests, auxiliaries on other varieties or sums of separate arguments.

**Incidence and germ.** The ordered disjoint pairs of nets form a nonempty open of $\operatorname{Gr}(3,21)^2$ of dimension 108. The degree-six condition of containing both has constant codimension $2\cdot146-1=291$ by the exact sequence for $(A),(B)$ and $\dim(S/V)_6=1$. Thus the incidence over this open is a projective bundle restricted to smooth sextics, smooth and irreducible, nonempty by the explicit member. The two universal complete intersections are flat by their Koszul resolutions with fixed Hilbert polynomials, so give flat cycle classes. Both may be smooth K3 surfaces: smoothness of both is dense open in the net parameter space by Bertini and the smooth-sextic incidence projects to a nonempty open. Condition (2) is nonempty open there too.

The projection to the space of smooth sextics is immersive locally at each pair: the relative tangent injects into $H^0(N_{Z/X})\oplus H^0(N_{W/X})=0$ (each net is recovered as the space of quadrics cutting out its surface). The local image branch has codimension $291-108=183$. It is contained in both Hodge germs. At (2) for $ab(a-b)\ne0$, (3) supplies 183 independent first derivatives of period equations for the combination. Their common smooth germ is already filled by the incidence branch of that dimension; hence all other equations vanish on it. Thus the **scheme of period equations** is smooth and reduced there, equal to the simultaneous incidence germ. In particular the two primary constituents $[Z],[W]$ stay Hodge there. This is also an independent geometric proof of algebraicity, not a deduction of any global Hodge conjecture from a local existence criterion.

**Very general member.** The tangent to the incidence image in the affine equation chart equals $(U_Z\cap U_W)_6$: it is contained by the two separate Hodge conditions and the codimension is 183 on both sides by the hyperplane calculation. Write $g=MB$, $f=M^t A$. Then
$$
                     U_Z\cap U_W=((A)(B),g,f).
$$
Indeed $g\subset(B)$ and $f\subset(A)$ in ideal notation; subtracting the $g$ and $f$ terms from an element in the intersection reduces to $(A)\cap(B)$. All displayed generators have degree four. A primitive class remaining Hodge on the incidence therefore has its period functional zero on $(U_Z\cap U_W)_6 S_6=(U_Z\cap U_W)_{12}$. The quotient in degree 12 has dimension two: each $S/U_i$ has top dimension one and $(S/V)_{12}=0$. The period functional separates primitive classes by the residue description and primitive nondegeneracy. The two primitive classes are independent, e.g. by (5) and the distinct degree-six kernels. By [Cattani–Deligne–Kaplan, Thm. 1.1](https://arxiv.org/html/alg-geom/9402009v1), outside a countable union of proper closed subsets of this smooth incidence, each rational Hodge class remains Hodge locally: clear denominators and discard the proper images of the bounded-norm components, whose maps are finite and locally are graphs in the local system. Thus the primitive rational Hodge space there is exactly the two-dimensional span. Since the projection is quasi-finite the same very-general assertion holds on its image. The remaining even cohomology is ambient by Lefschetz and duality, so the rational Hodge conjecture holds on those very general members.

## 6. A filtration that actually loses both constituents

At the explicit sextic deform only the first term initially by
$$
 F_s=(A_1+s y_2^2)(B_1+s y_2^2)C_1+\sum_{i=2}^3 A_i B_i C_i.
$$
Both nets deform, remain disjoint for small $s$, and the sextic stays smooth. For each plane in $Z$ or $W$, with $x_i=r_i y_i$, the tangent condition for its class is membership modulo its three linear equations in $(y_1^5,y_2^5,y_3^5)_6$. This follows by (4)–(5) for the plane and its three complementary quintics (each restricts to a nonzero multiple of $y_i^5$), or by the complete-intersection period ideal in [Movasati–Sertöz, §2](https://arxiv.org/html/1908.03221#S2). But $\dot F_0$ restricts to a nonzero multiple of $y_1^4 y_2^2$ on **each** of the sixteen planes. Thus all sixteen flat classes fail to be Hodge for all sufficiently small $s\ne0$ by the nonzero first derivatives. The same holds for general tangents to the incidence, and one can also move to smooth pairs.

This loss is visible in an actual filtration, not just a written sum of cycles. Choose one component plane $\Pi\subset W$, and put $P_0=H^0(I_{Z\cup\Pi}(t))\subset P$. Let $G_0$ be its evaluation kernel, as in (6). The union is disjoint, its ideal is generated in twists at most three by products of the equations, and the ideal has projective dimension one. Thus $G_0$ is a bundle contained in $G\subset E$. The restriction $P\to H^0(\mathcal O_\Pi(t))$ is surjective by the restriction to $W$ and polynomial restriction to the plane. The snake lemma gives
$$
  G/G_0=\ker\bigl((P/P_0)\otimes\mathcal O_X\to\mathcal O_\Pi(t)\bigr),\qquad
  0\to G/G_0\to E/G_0\to I_W\to0.
$$
Both quotients are torsion-free of projective dimension at most one (the plane is lci of codimension two in $X$). In the resulting saturated filtration the two primitive second characters are
$$
                 ([Z]+[\Pi])_{\rm prim},\qquad (-[W]-[\Pi])_{\rm prim}.
$$
Neither stays Hodge along $F_s$. The filtration (8) and this one are **different**.

To have bundles on both sides apply to the entire sequence $0\to G_0\to E\to E/G_0\to0$ the operation
$$
             R_j(D)=\ker\bigl(H^0(D(j))\otimes\mathcal O_X\longrightarrow D(j)\bigr),\qquad j\gg0 .
$$
For a common sufficiently large $j$, Serre vanishing and global generation give exactness on that sequence; projective dimension at most one gives vector bundles in all three places. This operation is the same twist, spherical equivalence and shift as in (6), so it preserves self-Exts, simplicity and nonsplitting. It negates each primitive second character. The resulting simple middle bundles have unbounded ranks, the strict cone, and an actual subbundle and quotient bundle neither of which can deform with its own flat character on the displayed arc. The middle bundle does deform: besides the cone theorem, (6)–(8) work relatively along the incidence, since the section spaces and kernels of restriction have constant ranks, so a nonzero extension parameter extends locally. More explicitly the relative degree-one Ext in (7) identifies by the same sequences with the bundle of kernels of restriction after trivializing the relative determinant line locally. On an affine base chart degree-one sections lift to extensions by the local-to-global spectral sequence. A further common sufficiently positive evaluation commutes with base change there.

## 7. A second, graph-specific failing filtration on the K3 pair

Use the actual quartic, conic $A$, automorphism $g$, hyperplane $H$, $\Gamma=\Gamma_g$, $Z=\Delta\cup\Gamma$, $L=\mathcal O(-A)\boxtimes\mathcal O(-H)$ of `research/reviews/ix-one-excess-audit.md`, §3. Here $S$ is $u^4+x^2y^2+z(x^3+y^3+z^3)=0$, $g(u)=iu$, and $A$ one of the two conics over $z=0$. The input calculation there gives for any nonzero extension of $L$ by $I_Z$ a simple sheaf with $n=32$, restricted Serre rank 31, and squared-adjoint two-eigenspace $W\perp\mathbf Q(0,H,-2)$, where $W=H^2(S)^{g^2=-1}$ has signature $(2,12)$. The graph-ideal calculation is also in [IX.68 §2](../proofs/ix-semireg-seed.md). Here is a choice of the extension with a **different** saturated filtration.

In $0\to\Gamma_*\mathcal O_S(-H)\to\mathcal O_Z\to\mathcal O_\Delta\to0$, take $s:L\to\mathcal O_Z$ through the first term, via the nonzero section of $\mathcal O_S(A)$ on $\Gamma$ using the first projection. Its connecting class is nonzero: any ambient section of $L^{-1}$ vanishing on $\Delta$ is zero because restriction multiplies $H^0(H)$ by the unique nonzero section of $A$ up to scale. The fibre product
$$
       E=\{(f,l)\in\mathcal O\oplus L:f|_Z=s(l)\}
$$
is that extension. Projection onto the **first** coordinate instead gives
$$
 0\to L I_\Gamma\to E\to I_{Z'}\to0,\qquad
 0\to\Gamma_*\mathcal O_A(-H)\to\mathcal O_{Z'}\to\mathcal O_\Delta\to0.
$$
Indeed $\ker s=L I_\Gamma$ since multiplication by the section on the integral graph is injective; $\mathcal O_{Z'}=\mathcal O_Z/\operatorname{im}s$. Thus the two codimension-two graph terms of the graded pieces are $-[\Gamma]$ and $-[\Delta]$, with only a divisor-product adjustment in the first middle block. The residual curve changes no second character.

Take periods $([z],[(1+g_*)z])$ in the local graph for $W$, using [K3 local Torelli, Huybrechts, Ch. 6](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). Both $H$'s and $A$ stay Hodge; the total character stays Hodge by the orthogonal similarity blocks. Neither $z$ nor $g_*z$ is proportional to $(1+g_*)z$ unless $z$ is a $g_*$ eigenvector. Those eigenloci are proper: $g_*^2=-1$ on $W$, both eigenvalues occur, and the open period quadric spans $W_{\mathbf C}$. Hence on the general nearby graph **neither graded character stays Hodge**. The primitive projection in $H_X^\perp\otimes H_Y^\perp$ of the total middle block is $-(1+g_*)$ on $W$ and zero on the other seven directions. It is primitive for the product polarization and has nonzero period action. This does not contradict preservation of $I_Z,L$ in the original filtration.

For a bundle version let $q$ be the second projection. Apply twice, with successively sufficiently large $m$, the relative evaluation kernel
$$
 D\longmapsto\ker\bigl(q^*q_*D(m,0)\to D(m,0)\bigr)
$$
to the latter three-term sequence. Here are the local-freeness details. The ideals of $\Gamma,Z$ have projective dimension one and $I_{Z'}$ at most two by the residual-curve sequence (the curve is smooth of codimension three). The pushforwards of $\mathcal O_{Z'}(m,0)$ are extensions of a line by a line on the smooth divisor $gA$, hence have projective dimension at most one on the base; these supports are finite over the base. Thus $q_* I_{Z'}(m,0)$ is locally free for $m\gg0$ by its evaluation from the ambient sections and relative Serre vanishing. The line-twisted graph ideal has locally free direct image the same way, and so does $E$ by extension. For the next step the direct images of the first kernels after a large twist are kernels of surjections between those locally free direct images, by applying $q_*$ to their defining sequences. Relative generation and higher direct-image vanishing give exactness at each step. Two kernels therefore suffice to obtain three vector bundles. Each step is the first-factor twist by $mH$, spherical twist by $\mathcal O_S$ and shift $[-1]$ (take the exterior product of its kernel with the other diagonal; convolution with the exterior inverse gives the identity). It is an equivalence by [Seidel–Thomas, Thm. 1.2](https://arxiv.org/pdf/math/0001043#page=3). It acts by an invertible Mukai isometry up to shift, Hodge throughout this graph since $H$ stays algebraic. Thus both losses of Hodge type, the total cone test, and simplicity persist; ranks are unbounded by the fibre Hilbert polynomials. Unlike §5, this K3 application is not a no-linear-representative assertion for the primitive projection: the original graph ideal already supplies that projection.

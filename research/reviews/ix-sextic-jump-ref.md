# IX.147c · Grouped branches and a plane-free algebraic jump near a nodal branch

I audited §§5–7 of `ix-nodal-holonomy-ref.md` and §5 of `ix-nodal-residue-ref.md` against `research/proofs/ix-nodal-cyclic.md`. I find both geometric claims valid, with the stated restrictions on the marking and on what the local counterexample disproves. I get two further results.

1. **All three grouped-sheet codimensions are attained by actual reduced branches**, not just by smooth subgerms of possibly larger branches. For a nonzero rational exact-order-six marking on the six planes over a split plane they are **57, 51, 48**, for multiplicities $1^6,2^2 1^2,2^3$ respectively. Every reduced branch through this cyclic point has codimension at least **48**. I do not prove that every branch has the grouped codimension, or that there is only one branch. The grouped-branch argument also gives actual branches for the analogous split quadric and cubic surfaces, and the rational Hodge conjecture for the very general fourfold in each of these full grouped incidences.
2. At the 25-node centre in the residue report there are arbitrarily close smooth cyclic fibres with **no split plane anywhere**, not just none close to the limiting plane. One can arrange that the *entire* rational exact-order-six Hodge space is two-dimensional, lies in the local vanishing span, and comes from divisors on a sextic surface. One can simultaneously arrange that **all rational Hodge classes on the fourfold are algebraic**. This last strengthening uses a further deformation keeping a cone fixed; no assertion about all smooth jumps of all pencils is involved.

Here and below a branch in the full space is a branch of the Hodge equations of the specified locally flat marking on the open set of smooth sextic equations in six variables, not their restriction to the cyclic family, and not an abstract count of tangent dimensions. I identify homology and cohomology by duality as needed, using pushforward characters for cycles and pullback characters for forms that pair with them.

## 1. Period conventions and the first-order audit

Write $S$ for the ambient polynomial ring and $f$ for the equation. For a primitive Hodge marking use the same tube normalization for the functionals $\Lambda$ on $S_{12}$ at pole three and $\Theta$ on $S_{18}$ at pole four. The double-pole periods of $C\in S_6$ give the Hodge equations for a real marking: they span the tests against $F^3$, including pole one by multiplication by $f$. The pole-three classes project onto primitive middle type. These facts follow from the filtered pole complex and residue twist in [Deligne, Hodge III, §9.2, especially (9.2.2)–(9.2.4)](https://translations.thosgood.net/hodge-theory/hodge-theory-iii/9.2-hodge-theory-of-smooth-hypersurfaces-following-Griffiths.html). Keeping a tube fixed for sufficiently small variations gives
\[
 \operatorname{per}_{f+T}(C)=-2\Lambda(TC)+3\Theta(T^2 C)+O(T^3),\qquad
 3\Theta(f_j N)=\Lambda(\partial_j N) .                                     \tag{1}
\]
The second formula is integration of a total derivative; the preceding pole reduction gives $\Lambda(J(f)_{12})=0$. The vectors in the radical $K_0$ of $(T,C)\mapsto\Lambda(TC)$ are precisely the tangent vectors to the period equations, not necessarily to the reduced germ.

For the split plane, or a split degree-$r$ surface in a linear three-space downstairs ($r=2,3$), let $L$ be the splitting linear form. In the latter case write the ideal downstairs as $(n,Q_r)$ and write $F=L^d+n\widetilde G+Q_r\widetilde H$, of degree $d\ge6$; use the analogous two linear normals for a plane. After restricting to the plane, or to $n=0$, denote the coefficient restrictions by $G,H$. The period algebra of one sheet is
\[
 A=\mathbf C[X_0,X_1,X_2]/(G,H,L^{d-1})\quad\text{or}\quad
 A=\mathbf C[X_0,\ldots,X_3]/(Q_r,G,H,L^{d-1}),\qquad B=A/(L).
\]
For the higher-degree examples take the downstairs surface smooth. These sequences are regular by absence of a common projective zero (a common zero would be singular upstairs); $L$ is regular before imposing its power. The socle degrees are $3d-6$ for $A$ and $2d-4$ for $B$. The functional at pole three on the sheet $z=L$ is restriction followed by a nonzero socle functional $\lambda$ of $A$.

Here is also the argument for this description in the more general complete intersections used below. For a presentation $f=\sum_{i=1}^3 a_i b_i$ with homogeneous complementary degrees between 1 and $d-1$, let the cycle be cut out by the $a_i$. Varying any of the six factors transports a flat family of complete intersections on the varying smooth hypersurface. Thus differentiating the double-pole periods kills each factor times arbitrary forms of complementary degree to $3d-6$: products of the factor velocities with the degree-$(2d-6)$ tests span all these multiples. In particular one really gets $H$ itself by moving $Q_r$, rather than just the products with its partials. The six generators are a regular sequence by smoothness and the quotient has one-dimensional socle in degree $3d-6$. The primitive cycle is nonzero: writing $a'_i=\deg a_i$, the normal sequence gives its square
\[
 (\prod a'_i)[t^2]\frac{\prod(1+a'_i t)}{1+dt}-\frac{(\prod a'_i)^2}{d}
 =\frac{\prod a'_i(d-a'_i)}{d}>0,
\]
where the product on the right is over the three pairs. This uses the regular embedding in the smooth hypersurface, locally eliminating one equation by a unit $b_i$. Nondegeneracy of middle pairing and residue spanning give the nonzero functional. Taking one pair to be $(z-L,(z^d-L^d)/(z-L))$ proves the asserted description.

Translation to $z=aL$ multiplies a $z^j$ numerator by $a^{j+1}$ including the volume. For a nonzero rational exact-order marking the $j=0$ Fourier coefficient is nonzero by Galois conjugacy. On cyclic equation velocities the rank is exactly $\dim A_d$ by the complementary pairing with the $z$-free tests; all other tests factor through the same quotient. Moving the linear normals, the equation $Q_r$ where applicable, $L$, and the free coefficients gives precisely the annihilating ideal in degree $d$. The geometric incidence is smooth by restriction surjectivity, and the projection to equations is immersive: for a plane there is no degree-one syzygy of the three degree-$(d-1)$ forms. For $r=2,3$ the only degree-$d$ Koszul relation on $Q_r,G,H,L^{d-1}$ is the one for $Q_r,H$, accounting for rescaling $Q_r$. Thus the cyclic germ equals the smooth geometric germ by the implicit function theorem. Its codimension is $\binom{d+2}2-9$ for the plane and $\binom{d+3}3-\binom{d-r+3}3-\binom{r+3}3-7$ otherwise. On the full varying *cyclic incidence* the very general exact-order Hodge space is precisely the orbit module: a persistent marking's $z$-free functional kills the indicated tangent ideal times every test, hence its degree-$(3d-6)$ piece, leaving just one socle line. This functional is injective on the matching Hodge character since $z^{d-1}$ is Jacobian and no other $z$ power can match there. Apply Galois conjugacy to recover all exact characters. For very-general algebraic assertions here and below one may use [Cattani–Deligne–Kaplan, Thm. 1.1 and Cors. 1.2–1.3](https://arxiv.org/pdf/alg-geom/9402009#page=2), after clearing denominators and twisting.

For $d=6$ only exponents 0 and 4 contribute to $\Lambda$. Normalize the first coefficient to 1 and write $\kappa\ne0$ for the other. On $\sum z^j p_j,\sum z^j q_j$ one gets
\[
 \lambda\left(p_0 q_0+\kappa L^4\sum_{i+j=4}p_i q_j\right).
\]
The $0,4$ block has rank $\dim A_6$ by adding $\kappa L^4p_4$ to $p_0$ on both sides, since $L^8=0$. Multiplication by $L^4$ identifies $B$ with $L^4 A$ shifted by four. Hence $1,3$ give $2\dim B_3$ and $2,2$ gives $\dim B_4$. The complete-intersection Hilbert series give

| support | cyclic rank $\dim A_6$ | $\dim B_3$ | $\dim B_4$ | full rank |
|---|---:|---:|---:|---:|
| plane | 19 | 4 | 5 | 32 |
| quadric | 32 | 7 | 8 | 54 |
| cubic | 37 | 8 | 9 | 62 |

I also agree with the separate 340 comparison in the holonomy report. In the blind space the degree-six $z^1$ block of size 121 can pair only with the size-35 $z^3$ block, giving defect at least 86 out of 426. At Fermat the multiplier $l^{12}+z^4l^8$ with $l$ the sum of the five other variables gives on each Lefschetz string starting in degree $t$ the matrix $\mathbf1_{j+k=4}+\mathbf1_{j=k=0}$ for $0\le j,k\le\min(4,6-t)$ times the perfect primitive pairing. Indeed the five truncated one-variable strings are the tensor factors for the raising operator $l$ and lowering operators $x^j\mapsto j(5-j)x^{j-1}$, and different starting degrees pair to zero by string length. Only sizes 2 and 3 have defect one, with total multiplicity $(121-70)+(70-35)$. The exponent complement $i\mapsto4-i$ preserves total middle degree 12 and inverts the diagonal character, the only nonidentity cyclotomic conjugation in degree six. Thus this middle-type blind subspace is defined over $\mathbf Q$ and the maximal-rank open meets its rational points. This calculation is not a branch bound.

## 2. Why the grouped subgerms are actual branches

A rational exact-order vector is represented by plane or surface coefficients $(a,b,b-a,-a,-b,a-b)$ in cyclic order, not both $a,b$ zero. They are values of a real linear functional at the vertices of the regular hexagon. A repetition forces a reflection axis, through vertices or through edge midpoints, giving exactly the three multiplicity patterns above, including the case of no repetitions. Group equal values, writing $c_1,\ldots,c_s$ for the distinct values and $d_i$ for their multiplicities. Put $q_i=\prod_{a\text{ in group }i}(z-aL)$ where the indexing $a$ in this product means a sheet root, not a coefficient. Then $d_i=\deg q_i\in\{1,2\}$, $\sum d_i=6$.

I give a uniform calculation for $r=1,2,3$. In $\mathbf P^5$ the common threefold $W$ is a linear $\mathbf P^3$ for $r=1$, and for the other supports is the cone $V(n,Q_r)$ in the original cyclic frame. Allow $W$ to become a general complete intersection $(1,r)$, and $q_i$ arbitrary nonzero sections of $\mathcal O_W(d_i)$ up to scale. Write $R$ for the homogeneous coordinate ring of $W$, $h(j)=\dim R_j=\binom{j+4}4-\binom{j-r+4}4$ (negative-degree terms are zero). In the linear case regard $W$ as cut by two linear forms, without keeping a distinguished flag. Use the notation
\[
 q=\prod_i q_i,\qquad Q_i=q/q_i,\qquad f=nG+Q_r H+q,\qquad \deg G=5,\quad \deg H=6-r.                 \tag{2}
\]
Here $Q_r$ in the term $Q_r H$ denotes the equation of $W$ in its hyperplane, not a complementary product; in expressions indexed by the groups $Q_i$ always means the complementary product. Polynomial lifts of sections and a nonzero scale for $q$ are implicit. All cycles $W\cap V(q_i)$ are flat complete intersections near the original data; the central quadrics on $W$ count their two sheets. The transported combination is therefore the desired one. The sum of the group classes is $r h_X^2$.

### 2.1. Incidence dimension and immersion even at the cyclic point

The parameter space is smooth here: $W$ has $h(1)+h(r)$ parameters (8 for a linear three-space, otherwise 5 for the hyperplane and $h(r)$ for its projective hypersurface), the factors contribute $\sum_i(h(d_i)-1)$, and a scale contributes one. Restriction onto $R_6$ is onto. Thus the predicted codimension of its image is
\[
 c=h(6)-h(1)-h(r)-\sum_i(h(d_i)-1)-1.                              \tag{3}
\]
Its tangent image in $S_6$ is the inverse image of $(G,H,Q_1,\ldots,Q_s)_6$ in $R_6$. To check the projection, first let $I=(Q_1,\ldots,Q_s)\subset R$. Both at the cyclic point and for general data $R$ is a domain and $q_i,Q_i$ form a regular pair for each $i$: distinct sheets intersect in dimension one on $W$, and likewise for general sections. There is an exact resolution
\[
 0\to R(-6)^{s-1}\longrightarrow\bigoplus_i R(-(6-d_i))\xrightarrow{(Q_i)} R\to R/I\to0.
\]
In fact a relation $\sum A_i Q_i=0$ implies $q_i\mid A_i$ by reduction modulo $q_i$, and the quotients sum to zero. The quotient has dimension two and is Cohen–Macaulay by the resolution. The two forms $G,H$ are parameters on it since a common projective zero on the pairwise intersection locus makes (2) singular. Consequently the tangent codimension is the degree-six coefficient of
\[
 \frac{(1-t^r)(1-t^5)(1-t^{6-r})}{(1-t)^5}
 \left(1-\sum_i t^{6-d_i}+(s-1)t^6\right).                              \tag{4}
\]
It is exactly (3): the first possible degree of a product of $G$ or $H$ with a complementary product is $3+4>6$, and $5+(6-r)>6$. Thus the projection is immersive at the cyclic point. This argument includes the issue that the threefold cone is singular at its vertex; no smoothness of $W$ was used there. The image is a smooth embedded subgerm carrying the marking.

### 2.2. A finite-set residue identity

For a reduced zero-dimensional projective complete intersection in $\mathbf P^m$ of degrees $b_1,\ldots,b_m$, choose an affine chart containing it and let $J(p)$ be the ordered affine Jacobian. Put $a=\sum(b_i-1)$. Degree-$k$ evaluation has dimension the sum of coefficients through $k$ of $\prod(1+\cdots+t^{b_i-1})$ by the Hilbert series. In degree $a-1$ the unique relation, up to scalar, has coefficients $1/J(p)$. One direct proof is to write each affine equation difference $F_i(x)-F_i(p)=\sum_j A_{ij}(x,p)(x_j-p_j)$ by telescoping the coordinates, with $\deg_x A_{ij}\le b_i-1$ and highest homogeneous part independent of $p$. The determinant vanishes at all the other points and has value $J(p)$ at $p$. All these determinants have the same degree-$a$ part, nonzero modulo lower-degree evaluations since their evaluations span all functions. Interpolating proves the stated relation. This proof fixes consistent weights for different triples below; just knowing that each triple has some relation would not suffice.

### 2.3. The radical at a general grouped member

Take $W$ smooth and the $q_i$ general with simple normal crossings and no four concurrent. Take $G,H$ general. These data can be completed to a smooth $X$: on $W$ smoothness follows by avoiding common zeros of $G,H$ on the union of pairwise curves, and off $W$ the higher terms in $(n,Q_r)^2(6)$ are base-point-free, so apply Bertini. Put
\[
 D=V_W(G,H,q)=\coprod_i D_i,\qquad D_i=V_W(G,H,q_i).
\]
These are reduced disjoint sets for general choices. In the hyperplane $\mathbf P^4$, $D$ is a complete intersection of degrees $(r,5,6-r,6)$ with $a=13$ in §2.2. On each $D_i$ the last degree is $d_i$ instead, so $a=7+d_i\le9$. For the group cycle its pole-three functional $\Lambda_i$ factors through evaluation on $D_i$ by §1, and is nonzero. These evaluations are onto in degree 12. Since $\sum_i\Lambda_i=0$ and the relation on $D$ in degree 12 is unique, their coefficients are the respective restrictions of a *common* nonzero multiple of the Jacobian weights. In particular there are no missing points and no undetermined relative constants.

Let $E$ be the degree-six evaluation space on $D$. It is totally isotropic for the diagonal bilinear form with the Jacobian weights, and $\dim E=|D|/2$ by symmetry of the degree-13 Hilbert numerator. Thus $E=E^\perp$. A sextic $T$ on $W$ is in the radical for $\sum_i c_i\Lambda_i$ exactly when there is $M\in R_6$ whose values on $D_i$ are $c_i T$. By saturation of the complete-intersection ideals this is equivalent to
\[
 M-c_i T\equiv a_i G+b_i H\pmod{q_i},\qquad
 a_i\in(R/(q_i))_1,\quad b_i\in(R/(q_i))_r.                              \tag{5}
\]
The decisive point is to control these coefficients simultaneously on the triple points.

Let $\mathcal T$ be the set of all triple points of the $q_i$ on $W$, of cardinality $N=r\sum_{i<j<k}d_i d_j d_k$. For $j=1,r$ define a map from $\bigoplus_i (R/(q_i))_j$ to functions on $\mathcal T$, in a fixed affine chart, by
\[
 \Delta(a)(p)=(c_l-c_m)a_i(p)+(c_m-c_i)a_l(p)+(c_i-c_l)a_m(p),\qquad p\in V_W(q_i,q_l,q_m).
\]
Use a fixed order for each triple and write $U_j$ for the image. Its kernel consists precisely of restrictions $a_i=A+c_i B$ for $A,B\in R_j$. To see this, on double curves take the slopes $(a_i-a_l)/(c_i-c_l)$. The triple condition says the slopes agree there at their crossing points. On each surface $V_W(q_i)$ they glue to a section on its divisor $Q_i=0$; it lifts uniquely to a degree-$j$ section on that surface since $j<6-d_i$ and $H^1(\mathcal O(j-(6-d_i)))=0$ on a complete-intersection surface. These lifts agree on double curves and glue on $q=0$, then lift to $B\in R_j$ by the same vanishing on $W$. Subtracting $c_i B$ gives matching values which likewise lift to $A$. The gluing statements are local for normal crossings: in regular coordinate hyperplanes the functions agree on their union exactly when their pairwise restrictions agree, by successively correcting by the product of earlier parameters. The slope lifts were unique, as are the lifts from $q=0$ since $j<6$; hence the kernel has dimension $2h(j)$. Thus
\[
 \dim U_j=\sum_i(h(j)-h(j-d_i))-2h(j),\qquad \dim U_1+\dim U_r=N.            \tag{6}
\]
For clarity, the pairs of dimensions for the three patterns in order are $(10,10),(6,6),(4,4)$ for $r=1$; $(14,26),(8,16),(5,11)$ for $r=2$; $(14,46),(8,28),(5,19)$ for $r=3$.

**Complementary coordinates.** These images are orthogonal complements under a diagonal form with no zero entries. At a point on factors $i,l,m$ give it weight
\[
 \frac{1}{J(Q_r,q_i,q_l,q_m)(p)\,\prod_{k\notin\{i,l,m\}}q_k(p)\,
 (c_i-c_l)(c_l-c_m)(c_m-c_i)}.                                           \tag{7}
\]
In this formula $Q_r$ is the equation of $W$ in $\mathbf P^4$, and the ordering signs of the Jacobian and the differences cancel. For inputs supported on distinct factors $i,l$, the weighted product of their images sums to $1/(c_i-c_l)$ times the Jacobian sum of their product on the complete intersection
\[
 (Q_r,q_i,q_l,\prod_{m\ne i,l}q_m).
\]
Indeed the gradient of the last equation at a triple point is the gradient of its vanishing factor times the remaining product. The degrees sum to $r+6$, so $a=r+2$ and the product has degree $r+1$; §2.2 gives zero. For inputs on the same factor extend one input to a global form and restrict it to all factors. This full tuple is in the kernel and the off-diagonal terms just proved zero, so the diagonal term vanishes too. Equation (6) gives complementarity.

At the triple points (5) implies
\[
             G\,\Delta(a)+H\,\Delta(b)=0.                                 \tag{8}
\]
For general $G,H$ this forces both images to vanish. Indeed select a set of $\dim U_1$ coordinates on which $U_1$ projects isomorphically. The complementary coordinates project $U_r$ isomorphically by (7): a vector in $U_r$ supported on the first set would pair to zero with all functions there. Choose $H$ nowhere zero on the finite set, and specialize $G$ to be nonzero on the first set and zero on its complement. Then (8) first kills $\Delta(b)$ and then $\Delta(a)$. Such a specialization of $G$ is available: for a given triple multiply by all factors outside it, leaving degree $d_i+d_l+d_m-1$ for interpolation on the triple complete intersection, whose stabilization degree is $r+d_i+d_l+d_m-4\le d_i+d_l+d_m-1$. The outside product is invertible at this triple and zero at every other triple. Thus the determinant is nonzero on an open set, compatible with all the earlier general choices. There is no need to interpolate $H$ independently.

Subtracting the resulting common affine-in-$c_i$ coefficients times $G,H$ from (5) gives $M',T'$ with $M'-c_i T'$ divisible by $q_i$ for every $i$. Therefore $T'$ vanishes on each double curve, since $c_i\ne c_l$. It belongs to $I=(Q_1,\ldots,Q_s)$: this is the saturated ideal of that union, as seen locally at double and triple crossings from $(x,y)$ and $(xy,yz,zx)$, and globally from the positive depth of $R/I$. This proves that the radical is contained in $(G,H,I)_6$. The reverse inclusion already follows by transporting the cycles. We have proved that the full period rank at general grouped data is exactly (3).

### 2.4. Consequences for branches and for algebraicity

The labelled incidence is locally open in an irreducible parameter space (base of threefolds, projective bundles of factors, scale and affine restriction fibres). Its general data as above occur arbitrarily close to the original cyclic point. At these points the period rank equals the codimension of its smooth image, so this image is the whole local period germ there by the implicit function theorem. At the cyclic point the embedded image germ is irreducible and lies in a reduced Hodge branch. Such a branch cannot have larger dimension: take a pure-dimensional representative and the arbitrarily close points of equality just proved. Equal dimension then makes this image germ a reduced branch itself. In particular the following table gives **attained full branch codimensions**:

| original support | $1^6$ | $2^2 1^2$ | $2^3$ |
|---|---:|---:|---:|
| plane | 57 | 51 | 48 |
| quadric | 96 | 86 | 81 |
| cubic | 111 | 99 | 93 |

Further, on the very general grouped full incidence the entire primitive rational Hodge space has dimension $s-1$ and is generated by the group cycles modulo their common sum. Indeed the tangent ideal in the ambient ring is generated by the equations of $W$, $G,H$ and the $Q_i$, all of degrees at most six. The pole-three functional of any persistent primitive marking must kill its degree-six part times $S_6$, hence its full degree-12 part. The degree-12 coefficient of (4) is $s-1$: the three geometric sums for degrees $r,5,6-r$ have total degree 8, and the last parenthesis divided by $(1-t)^2$ has degree 4 and leading coefficient $s-1$. The functionals of the group classes have just the one relation by the disjoint evaluations on $D_i$ and the unique relation on $D$. Residue injectivity and the very-general principle give equality. Adding $h_X^2$ and using Lefschetz outside the middle degree proves the rational Hodge conjecture there. These are actual families of cycles, not the claim that a period criterion guarantees existence for an arbitrary marking.

## 3. The lower bound 48 at every cyclic split plane

This part uses only the plane case, not the generic calculation in §2. I give the details of the obstruction audit because first-order rank alone would give only 32. Write
\[
 f=z^6-L^6-u\widetilde G-v\widetilde H,
 \quad B=\mathbf C[x,y]/(g,h),\quad g=G|_{L=0},\quad h=H|_{L=0}.
\]
Here $g,h$ are coprime binary quintics, and $\lambda_B(N)=\lambda(L^4N)$ gives the socle trace in degree 8. By (1), the tangent cone of any reduced branch lies in $K_0$ and satisfies $\Theta(T^2 C)=0$ for all $C\in K_0$: for these tests the linear term vanishes identically. This uses the initial terms of equations, not an assumption that all Zariski tangents lift. Consider the 24-dimensional subspace
\[
 U=\left\{zL\sum_{i=0}^3 z^i(P_i+L Q_i):\ \deg P_i=4-i,\ \deg Q_i=3-i\text{ in }x,y\right\}\subset K_0.
\]
The inclusion follows from the factor $L^5$ in every potentially matching first-order term. On $U$ the branch cone is contained in the critical locus of the cubic $\Theta(T^3)$.

Weight the coefficients of $P_i,Q_i$ by $i,i+1$. A $z$ exponent $m$ in the cube can contribute only for $4,6,10,12$ by the volume character. For $m\ge6$ the $z$ reduction is $\Theta(z^m N)=(m-5)\Lambda(z^{m-6}N)/18$ for $N$ free of $z$. Thus 10 vanishes because of the $L^3$ already present and 12 by the Jacobian. At $m=6$ at most one extra $L$ can contribute, and at 4 at most three, giving highest weight four. For the extreme term at 4 one needs
\[
                  \Theta(z^4 L^6 N)=-\kappa\lambda_B(N)/18,
                 \qquad N\in\mathbf C[x,y]_8.                             \tag{9}
\]
Indeed apply (1) to $f_L$ with multiplier $z^4 L N$. The terms from $u\widetilde G_L,v\widetilde H_L$ need not be dropped formally. Factor each monomial $N=N_1N_7$ by degree and vary the equation by $u\widetilde G_L N_1$. It keeps all sheets and $f_z$ unchanged. On each sheet $z^4 L N_7$ restricts to a multiple of $L^5$, still in the restricted Jacobian. Its pole-three period vanishes throughout the variation. Differentiating kills the correction, and likewise the other one. The remaining term $-6L^5$ gives (9).

Write $P=\sum w^i P_i,Q=\sum w^i Q_i$ in $B[w]/(w^4)$. The weight-four cubic times 18 is
\[
 \lambda_B\left(3[w^3]P^2 Q-\kappa [w^1]Q^3\right).
\]
Rescaling coordinates by $t^{-\mathrm{weight}}$ and multiplying by $t^4$ specializes to this cubic. Projective common zeros of the partials form a proper family over the parameter, so fibre dimension semicontinuity bounds the original critical dimension by that of this limit (add one for the affine cone). Perfect binary pairings make the gradient equations $PQ=0$, $P^2=\kappa w^2 Q^2$ modulo $w^4$. Rescale $Q$ to remove $\kappa$.

Here is my check that the limiting critical locus has dimension at most eight, including the small-rank strata. Write $P=a+wb+w^2 c+w^3 d_1$ and $Q=p+wq+w^2r+w^3 s$ in descending binary degrees starting at 4 and 3. Take $b_\pm=b\pm ip$, $c_\pm=c\pm iq$, $d_\pm=d_1\pm ir$. Then $a^2=0$, and on each signed triple, suppressing its sign,
\[
 ab=0,\quad b^2+2ac=0,\quad ad+bc=0\quad\text{in }B.                     \tag{10}
\]
These are the equations from $(P\pm iwQ)^2$; one must also keep the last $PQ$ coefficient, the **polynomial** identity
\[
 b_+d_+-b_-d_-+(c_+^2-c_-^2)/2+2ias=0.                                  \tag{11}
\]
The Hilbert function of $B$ is $(1,2,3,4,5,4,3,2,1)$. Only finitely many projective members of the pencil of $g,h$ have a repeated root, since a repeated root ramifies the finite separable map $(g:h)$ on the line.

* If $a=0$, a nonzero $b$ yields at most two parameters for $(b,c)$. The rank of $b:B_2\to B_5$ is at least two (at most one independent pencil member divisible by $b$). At rank three $c=0$ and the differential of $b^2=0$ on $B_3$ has rank three by duality, leaving at most one parameter. At rank two write a generator $bD$, $\deg D=2$. In $b^2=bD U+h'V$ with linear $U,V$, coprimality gives $V=0$, so $b=DU$ and $bD$ has a multiple root. There are only finitely many projective $b$, and at most one parameter for $c$. If one signed $b$ is nonzero, (11) determines its $d$ given the rest, hence dimension at most $2+3+2+1=8$. If both vanish, $c_+=\pm c_-$, giving $3+4+1=8$.
* If $a\ne0$, let $t,u$ be the ranks of multiplication by $a$ on $B_1,B_2$. On $B_3$ the rank is $t$. Both are positive by generation and perfect pairing. For $t=2$ one has $u\ge2$, since two independent annihilating quadrics have at least three independent linear multiples, impossible in a kernel of dimension two in degree three. The condition $a^2=0$ permits at most four parameters by perfect pairing. Per sign (10) permits at most $4-t,3-u,2-t$ successive parameters; (11) determines $s$. This gives eight for $t=2,u=3$.
* For $t=u=2$ let $k$ generate the annihilating quadrics. Then $b=k l$ for a linear $l$. Testing $b^2+2ac=0$ against $k$ gives $\lambda_B(k^3 l^2)=0$. For $k^3\ne0$ this nonzero quadratic by polarization saves a parameter per sign, giving eight. There are only finitely many projective $k$ with $k^3=0$ in $B_6$: if multiplication by $k^2$ has rank two on $B_1$, it has rank at least two on $B_2$ by the preceding kernel argument, so the differential of $k^3$ leaves zero projective tangent dimension. Otherwise a pencil member is a linear form times $k^2$, giving finitely many possibilities by ramification. For fixed such $k$, $ka=0$ leaves only two parameters by duality with the injection $k:B_2\to B_4$. This gives $2+2(2+1)=8$.
* For $t=1$ take a linear annihilator $x$ and pencil basis $xa,h$ with $x\nmid h$. We have $ay^4\ne0$ by perfect pairing, so $a^2=0$ implies $x\mid a$. The multiple root of $xa$ makes the projective possibilities finite. Here $u=1$, $b=xD$ for a quadratic $D$. For fixed $a$ there is at most one parameter for $b$. Indeed
\[
 x^2D^2+2ac=xa U+\gamma xh,\qquad xD^2\equiv\gamma h\pmod{a/x}
\]
with $U$ linear and $\gamma$ scalar. If $x\nmid a/x$, set $x=1$ in the length-three algebra modulo the cubic $a/x$. The possible quadrics identify with that algebra and $h$ is a unit. For nonzero $\gamma$ there are finitely many square roots up to scale, while the square-zero elements have dimension $\sum\lfloor m/2\rfloor\le1$ in the local factors of lengths $m$. If $x^2\mid a$, then $\gamma=0$ and $a/x^2$ divides $D^2$. Two distinct roots force $D$ proportional to this quadratic. Otherwise write $a=x^2j^2$, $D=jl$ with $j,l$ linear. The equation gives $c=-l^2/2+xV$ with $V$ linear. Now $ad+bc$ is a multiple of $xa$ because it is in the pencil and divisible by $x$, so $xj\mid lc$, forcing $x\mid l$ modulo $x$. This proves the one-parameter assertion.

  So far the last stratum gives $1+2(1+2+1)=9$ with $s$ determined. If either $xb$ is not proportional to $a$, variation of that $d$ by $x$ in (11) modulo the line $\langle a\rangle$ saves a parameter. Otherwise write $xb=\beta a$ for each sign. Then $c=xC$ by $a\mid bc$ for $\beta\ne0$, or by $ac=0$ for $\beta=0$. Also $d=-\beta C+x\delta$ by (10). Modulo the line of $a$ the signed contribution in (11) is $-\beta b C+x^2 C^2/2$. Even if $C$ is allowed freely this is nonconstant, since its quadratic terms span the three-dimensional space $x^2\mathbf C[x,y]_2$. Thus (11) again saves at least one parameter.

If $Z$ is the tangent cone of any reduced branch, $\dim(Z\cap U)\le8$. The intersection inequality in $K_0$ gives $\dim Z\le\dim K_0-24+8$, hence actual codimension at least $32+16=48$. Combined with §2 this is sharp for the three-pair markings. Neither the second-order argument nor the incidence-rank argument excludes other branches in general.

## 4. The 25-node example: periods and actual nonsplitting

Return to the residue report's notation, using $f$ now for a ternary sextic. Set
\[
 F_f=f(X,Z,u)+v(Y^5-Z^5)+2v^6,\quad f_0=u(X^5-Z^5)+u^6,\quad f_t=f_0+t Z^6,
 \qquad X_f:\ z^6=F_f.                                                     \tag{12}
\]
At $Z=0$ the two tangential and two normal partials of $F_{f_0}$ force all coordinates zero. At $Z=1$ one needs $u+v=0$; nonzero $u,v$ would imply $X=Y=0$ and $6u^5=12v^5=1$, impossible. Thus there are exactly the 25 nodes $u=v=0$, $x^5=y^5=1$ in this chart, with invertible mixed Hessian. The central pair $X^5-Z^5,Y^5-Z^5$ fails the eighteen-column test (some derivatives vanish). The values of the continuing affine critical points are $t$, so all sufficiently small nonzero $t$ give smooth fibres by compactness. These nodes are below $30$, not below $25$.

### 4.1. Six independent period equations

Use the rotations $T:z\mapsto\zeta_6 z$, $U:Y\mapsto\zeta_5Y$ throughout (12), and $S_\xi:X\mapsto\xi X$ for $\xi\in\mu_5$ at $f_t$. Take an integral matching cycle $\delta$ in the ball at $(1,1)$ with nonzero constant test and use $e_1=\tfrac16\sum_{j=0}^5\zeta_6^{-j}T_*^j$. Put
\[
 E_\xi=\sum_{b=0}^4 U_*^b(S_\xi)_* e_1\delta,\qquad v(w)=\sum_{\xi\in\mu_5}w_\xi E_\xi.
\]
The matching cycles in each ball have the nonsingular $A_5$ intersection matrix; disjoint balls are orthogonal. Thus the five $E_\xi$ are independent, $U$-invariant, in the character $\zeta_6$, with coefficients in $K=\mathbf Q(\zeta_6)$. Continue them flatly in a small smooth neighbourhood in the 28-dimensional ternary equation space. The use of unnormalized tube periods here is important for the rational structure.

The volume characters force $Y$ exponent 4 modulo 5 and $z$ exponent 0 modulo 6 on double-pole tests for $v(w)$. Hence the only possible monomials have $Y^4$ and no $z$. Those with $v$ vanish by $\partial_Y F_f=5vY^4$ and integration by parts, with the remaining factor independent of $Y$. The tests reduce in $Z=1$ to
\[
                  y^4 x^p u^q,\qquad p,q\ge0,\ p+q\le2.                 \tag{13}
\]
Call the resulting vector of periods $\Phi(f,w)$. The conjugate vector requires simultaneous $z$ and $Y$ exponents at least four, impossible in degree six; all its $F^3$ tests vanish automatically. At $w^0_\xi=\xi$, (13) has zero period at $f_t$ by the sum of $\xi^{p+2}$. No rationality of this auxiliary $w^0$ is needed.

For an equation velocity $x^n u^m$ homogenized to degree six, the differentiated tests have factor $2$ and pole three. They vanish unless $n+p\equiv3\pmod5$. In the blocks used below $n+p=3$. At the $(1,1)$ ball take $g=x^5-1+u^5$, $h=y^5-1+2v^5$. With $D=z^6-ug-vh-t$ the Jacobian times $x^3y^4$ is $\tfrac1{25}(1+g-u^5)^{-1/5}$. The entry is, up to a common nonzero constant, the $t$ derivative of the double-pole moment with density $u^{q+m}(1+g-u^5)^{-1/5}$. There is no varying coordinate density in this differentiation.

More explicitly, $I_j=\int(ug)^jD^{-2}$ with coordinate volume satisfies $I_0=c t^a$, $a=1/6$, $c\ne0$, and $I'_j=-j I_{j-1}$ by integration by parts. Scaling yields $I_j=c(-1)^j j!t^{a+j}/(1+a)_j$, with rising factorials. The reciprocal circle in $u,g$ keeps only equal exponents. For $l=q+m$, the first balanced term has $j=l$ with coefficient $(-1)^l(1/5)_l/l!$ and further balanced terms have $j\ge l+5$. The convergent rescaled expansion gives the differentiated entry, up to the same factor,
\[
 t^{a-1+l}(C_l+O(t^5)),\qquad C_l=a(1/5)_l/(a)_l.                       \tag{14}
\]
The leading Hankel determinants of $(C_{q+m})$ of sizes 1, 2 and 3 are $1/6,-1/175,75168/17208953125$; the shifted size-two one $C_1C_3-C_2^2=-216/398125$. For each $p=0,1,2$, take $n=3-p$ and $m=0,\ldots,2-p$. After row and column powers of $t$ are removed, this gives invertible blocks of sizes $3,2,1$. Thus $\mathrm d_f\Phi$ is onto for sufficiently small $t>0$. The shifted determinant in the $p=1$ block gives a velocity
\[
 R=x^2+b_1 x^2u+b_2 x^2u^2\in\ker\mathrm d_f\Phi(f_t,w^0).              \tag{15}
\]
The $b_i$ are chosen for each fixed $t$, not asserted bounded as $t\to0$.

### 4.2. Escaping all planes, not just planes near the limit

The residue report's local argument also checks out: substituting graphs $u=A,v=B$ over the central plane, grid evaluation and injectivity of $(A,B)\mapsto A(X^5-Z^5)+B(Y^5-Z^5)$ give $\|A\|+\|B\|=O(|t|)$ and $\|\ell\|=O(|t|^{1/6})$ in a small fixed closed graph neighbourhood. Any limit $M$ of $t^{-1/6}\ell$ satisfies $M^6=1$ on the grid. In the reduction modulo $x^5-1,y^5-1$, the $x^2y^4$ coefficient rules out two nonconstant variables and the square coefficient rules out a mixed constant and variable. A pure variable does not work. Thus $M=cZ$, $c^6=1$, and $A/t,B/t\to0$. The rescaled equations have injective derivative in these unknowns by grid evaluation and coprimality, so the known graph exhausts this neighbourhood by the implicit function theorem. Its tangent restrictions give linear evaluations on the grid, unlike (15).

For a stronger conclusion one can avoid the local graph restriction altogether. Let $V$ be the three-dimensional vector space of the coordinates $(X,Z,u)$, and project any candidate plane downstairs, viewed as a three-dimensional vector subspace, to $V$.

* Rank one is impossible: its kernel would be the entire $(Y,v)$-space, where $vY^5+2v^6$ is not a sixth power.
* At rank three the plane is the graph of two linear forms on $V$. Then $f=\ell^6-vY^5+vZ^5-2v^6$ for three linear forms $\ell,Y,v$ on $V$. The closure of this locus in ternary sextics has dimension at most nine.
* At rank two write $V'$ for the image. If $v$ is nonzero on the kernel, the plane has a section over $V'$ with $v=0$, forcing $f|_{V'}$ a sixth power. If $v$ vanishes on the kernel, use its $Y$ coordinate as a free variable. Comparing the coefficients of $Y^6$ and $Y^5$ first kills the free coefficient of $\ell$ and then forces $v=0$ throughout the plane. Again $f|_{V'}$ must be a sixth power.

The surface $Y_f=\{z^6=f(X,Z,u)\}\subset\mathbf P^3$ is smooth whenever $X_f$ is: a singularity lifts at $v=0,Y^5=Z^5$. Thus the ternary plane curve is smooth and contains no line. The rank-two condition is exactly the existence of a line with nonzero sixth-power restriction of $f$, equivalently a line upstairs on $Y_f$. The incidence of these restrictions has only finitely many solutions at $f_t$. Indeed at $f_t|_{V'}=\ell^6$ the fixed-equation tangent satisfies $A N=6\ell^5 B$ for linear $A,B$ on $V'$ and the normal derivative $N$ of $f_t$. Here $N$ does not vanish at $\ell=0$ by smoothness; thus the tangent is zero. The incidence is smooth by restriction surjectivity, the projection immersive, and the solutions are finite by compactness (the $\ell$ are bounded by their sixth powers in local frames). Its local image germs have tangent restrictions contained in $N\cdot\operatorname{Sym}^1(V')^*+\ell^5\cdot\operatorname{Sym}^1(V')^*$, of dimension at most four out of seven.

The smooth 22-dimensional germ $\Phi(f,w^0)=0$ at $f_t$ is not contained in any of these finitely many line germs. If $V'$ does not contain the $X$ axis, all binary sextics in $u,Z$ are in $\ker \mathrm d_f\Phi$ by rotation and restrict surjectively to $V'$. If $V'$ contains the $X$ axis, the absence of $X^6$ forces $\ell$ independent of $X$, and the $X^5$ coefficient forces $u=0$ on $V'$. There the tangent restrictions are in $(X^5-Z^5)\langle X,Z\rangle+Z^5\langle X,Z\rangle$, whereas (15) restricts to $X^2Z^4$. Compactness excludes additional approaching lines. Avoid these germs and the dimension-nine closure, retaining submersivity and smoothness. This gives nearby $f'$ with no split plane at all. Absence of split planes is open at a smooth branch: use the closed pure-power cone, including zero, and project from the Grassmannian; a smooth sextic branch threefold cannot contain a plane since its two quintic normal derivatives would have a common zero there.

Now solve $\Phi(f,w)=0$ near $f'$ for every $w$ sufficiently close to $w^0$ by submersivity in $f$. Take nonzero $w\in K^5$ there, possible since $K=\mathbf Q+\mathbf Q\sqrt{-3}$ is dense in $\mathbf C$. The vector
\[
                \eta=v(w)+\overline{v(w)}\in p_6D_F(\mathbf Q)
\]
is rational by the two embeddings of $K$, nonzero by the two distinct characters, and Hodge by (13), the automatic opposite-character vanishing, and reality. Its deck orbit spans at least two rational dimensions. The perturbations may be made arbitrarily small for each sufficiently small $t>0$. This is an actual smooth-fibre counterexample to omitting the planar test, not a tangent-only example and not one fixed rational marking on a punctured disc.

## 5. The cone correspondence and the size of the exact-order jump

### 5.1. Algebraicity of the original examples

In (12), $v=0$ cuts out the projective cone over $Y_f$ with vertex $P_Y$. Blow up $P_Y$ in $X_f$, write $\pi$ for the blowup, $E$ for the exceptional divisor, $H$ for the hyperplane pullback, and $j:\widetilde D\hookrightarrow\widehat X$ for the strict transform of the cone. It is the ruled resolution $q:\widetilde D\to Y_f$. The chart $Y=1$ solves for $v$ with leading homogeneous term $z^6-f$, so $[\widetilde D]=H-6E$. On $\widetilde D$, $H=E+q^*h$ with $h$ the surface hyperplane class and the exceptional section has normal bundle $\mathcal O_{Y_f}(-1)$. Consequently $q_*(E^2|_{\widetilde D})=-h$, $q_*(H^2|_{\widetilde D})=h$. For $\alpha\in H^2_{\rm prim}(Y_f)$ the class $j_*q^*\alpha$ is orthogonal to $E^2,H^2$ and descends by the blowup formula to primitive $H^4(X_f)$. Self-intersection gives, for the descended map $\psi$,
\[
 (\psi\alpha,\psi\beta)=-5\int_{Y_f}\alpha\beta,
\]
since the fibre degree of $H-6E$ is $-5$. Thus $\psi:H^2_{\rm prim}(Y_f)(-1)\to H^4_{\rm prim}(X_f)$ is injective and $T$-equivariant, and its image is $U$-invariant.

The Euler characteristics of smooth sextics of dimensions 4, 3 and 2 are $2610,-516,108$, from $6[t^n](1+t)^{n+2}/(1+6t)$. Every nontrivial power of $U$ fixes the vertex and the hyperplane section $Y=0$, smooth because the $Y$ partial vanishes there. The finite-order Lefschetz number is $1-516=-515$. Removing the four nonmiddle classes leaves trace $-519$ on the dimension-2606 fourth cohomology. The invariant dimension is $(2606-4\cdot519)/5=106$, primitive dimension 105, exactly $b_2(Y_f)-1$. This proves the image is the whole primitive invariant space. The rational $(2,2)$ classes there are images of rational $(1,1)$ classes, hence algebraic by Lefschetz $(1,1)$. In particular the constructed vanishing classes are algebraic, with a support different from a split plane.

### 5.2. Exactly one exact-order module in the cone for suitable $f$

I give an additional rank argument to control the other possible invariant Hodge vectors. Fix the rational $w$ above and work on its smooth 22-dimensional germ of solutions, still with no planes. Let $P_j=\mathbf C[X,Z,u]_j$ and set
\[
 L(A)=\Lambda_{v(w)}(Y^4 A),\quad A\in P_8,\qquad
 L_j:P_j\to P_{8-j}^*,\quad L_j(A)(B)=L(AB).
\]
Here $L$ is a functional, unrelated to the earlier sheet form. It determines a $U$-invariant Hodge vector of matching deck character uniquely. Indeed at pole three the $z$ exponent must be zero modulo six and $z^5$ is Jacobian, while $Y$ exponent is 4 or 9. Use $Y^5=Z^5-12v^5$ and $vY^4=0$ in the Jacobian quotient. Only $Y^4 P_8$ remains; primitive residue nondegeneracy gives injectivity.

By the submersion $L_2$ is injective. In addition one can retain $\operatorname{rank}L_3\ge9$ throughout all the above perturbations. At $(f_t,w^0)$ pair the cubic rows $x^p u^q$, $0\le p\le3$, with quintic columns $x^{3-p}u^m$. The bounds $q\le3-p$, $m\le2+p$ give square subblocks of sizes $3,3,2,1$ from initial indices. The other selected blocks vanish by rotation, and (14) gives nonzero determinants, the pole-three normalization differing only by a common scalar. This is an open condition and $\dim\ker L_3\le1$.

Choose $f$ off the countably many proper local Hodge loci in this smooth solution germ. Any rational $U$-invariant exact-order Hodge class there persists on the germ. Project to the matching character and write $L'$ for its analogous functional. Differentiating the tests along the tangent space $\ker(L_2^t)\subset P_6$ yields $\operatorname{im} L'_2\subset\operatorname{im}L_2$. Thus $L'_2=L_2 A$ for a linear endomorphism $A$ of $P_2$. For the three coordinate variables $x_i$ of this ternary ring and any linear $b$,
\[
 D_{ij}=x_i A(x_j b)-x_j A(x_i b)\in\ker L_3,
\]
by testing against arbitrary quintics. If the kernel is a line, the polynomial identity $x_1D_{23}+x_2D_{31}+x_3D_{12}=0$ forces each scalar coefficient of a generator to be zero. The zero-kernel case is immediate. Hence $A(x_i b)=x_i C(b)$ with a common linear form $C(b)$, by coprimality. Symmetry in $x_i,b$ now forces $C$ and $A$ scalar. Products $P_2P_6$ span $P_8$, so $L'$ is proportional to $L$. Injectivity and conjugacy give at most two rational dimensions, and $\eta,T_*\eta$ supply both. Equivalently the exact-order part of $NS(Y_f)_{\mathbf Q}$ has dimension two. This argument does not bound all other deck orders of the surface.

### 5.3. Removing other Hodge contributions on the fourfold while preserving the jump

Fix this $f$ and enlarge the family to
\[
 z^6=f(X,Z,u)+v A_5(X,Y,Z,u,v),\qquad [Y^5]A_5=1,                         \tag{16}
\]
with all other coefficients free. The cone at $v=0$ is unchanged; the coefficient condition avoids a singularity at the vertex. Elsewhere along $v=0$ smoothness follows from smoothness of $Y_f$. The correspondence $\psi$ and its pairing remain valid, although $U$ need not act. Its image from the fixed surface is flat, by the simultaneous resolution or the fixed maps from the ruled cone. I claim the very general rational Hodge space in degree four of (16) is exactly
\[
         \mathbf Q h_X^2\ \oplus\ \psi\big(NS(Y_f)_{\rm prim,\mathbf Q}\big).       \tag{17}
\]
This requires trivial monodromy on persistent Hodge classes, not just finite monodromy.

In the chart $v=1$ the free coefficients supply arbitrary two-jets at one point and separate one-jets at two points of the four-dimensional branch chart (already cubics suffice for the latter by squaring a separating linear form). The missing $Y^5$ does not affect these tests. A singular point costs five independent conditions before moving it, a degenerate Hessian one more, and two distinct singular points cost ten before moving them. Thus away from codimension at least two each bad branch has just one node, and the discriminant is smooth there by varying a constant. Based meridians at such points normally generate the fundamental group of the smooth open: span loops by discs in the affine parameter space, perturbing the discs to avoid the higher-codimension strata and cross the smooth discriminant transversely.

For one such node the local vanishing packet has **no** Hodge vector sufficiently near the meridian, in any of its five characters. In the affine Morse model $z^6+\sum_{j=1}^4 q_j^2=\rho$, test by the global double-pole numerators $z^j v^{6-j}$, $0\le j\le4$. The simple-pole local moment with $z^j$ and constant Morse density has leading factor $\rho^{1+(j+1)/6}$ times a nonzero multiple of $(1-\zeta_6^{j+1})\int_0^1 s^j(1-s^6)\,ds$, by taking the difference of two radial thimbles. Differentiating the level with density frozen gives the double pole with nonzero leading coefficient of $\rho^{(j+1)/6}$; the analytic coordinate density has nonzero constant and higher-order corrections by rescaling. Each test sees just its corresponding one-dimensional character. By excision a meridian difference belongs to this packet. For a locally persistent rational Hodge vector both continuations remain Hodge everywhere on the smooth universal cover by analytic continuation, so their difference must vanish. The conjugate meridians give trivial monodromy on every such vector.

By [Deligne, Hodge II, §4.1, (4.1.1)(ii)](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.1-the-fixed-set-theorem.html) each invariant lifts to a smooth projective compactification of the smooth family. Resolve the compactified incidence preserving both that family and the entire open $v\ne0$ at finite coefficients. The latter open is affine space: set $v=1$ and solve for the coefficient of $v^5$ in $A_5$. Thus the restriction of the lift to a fibre vanishes off the cone $D$. By duality with supports it is in the image of $H_4(D)$. This group is covered by $H_4(\widetilde D)$: the resolution collapses the exceptional section $Y_f$ to one point, and $H_3(Y_f)=0$ by Lefschetz and duality. The projective bundle formula gives as image precisely the ambient line and $\psi(H^2_{\rm prim}(Y_f))$; the exceptional section maps to zero and a hyperplane on the cone maps to $h_X^2$. The injective Hodge correspondence and Lefschetz $(1,1)$ now prove (17) for persistent classes, hence for very general coefficients by the Hodge-locus theorem. The reverse inclusion is given by the fixed cycles themselves.

Choose these coefficients arbitrarily close to those in (12). Smoothness and absence of planes persist; on a sufficiently small smooth chart the local vanishing span at the original nodal centre is a flat subspace (transport the cycles in the disjoint balls). The two transported cone classes therefore remain in $p_6D_F$. By §5.2 and (17) they exhaust the exact-order rational Hodge space of this fourfold, and (17) proves algebraicity also in the remaining middle characters. Outside middle degree use weak and hard Lefschetz. In particular one obtains actual nearby *plane-free* fibres satisfying rational HC and carrying a nontrivial algebraic vanishing jump.

**Scope.** The lower bound 48 concerns the specified exact-order plane-orbit markings. The new grouped-branch equalities prove existence of branches of those codimensions, not a classification of every branch. The nonsplit constructions fail the central planar test and do not contradict the local theorem with that test, nor the pencil theorem for admissible pencils. The choice of rational marking can change as one approaches the nodal centre. No conclusion that all Hodge classes on arbitrary smooth sextics are algebraic follows from either calculation.

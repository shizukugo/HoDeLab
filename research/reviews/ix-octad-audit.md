# IX.103a · Audit: the smoothed octad is alternating, not affine

Reproduce with [the independent enumerator](../experiments/ix-octad-check.mjs). The corrected [IX.103](../proofs/ix-hamming-sextic.md) now retains the surviving geometry and the corrected sign.
**Verdict.** The smooth marked sextics, the fifteen distinct pairs of finite critical points and the rank-21 period computation in `ix-hamming-sextic.md` survive independent checking. The geometric group of that smoothing is **$A_8$**, not $\operatorname{AGL}(3,2)$. Its very general double plane really does have $\rho=1$ and $\operatorname{End}_{\rm HS}T=\mathbf Q$, but the moving octad does **not** have a rational Hamming kernel. These two conclusions are compatible.

There is a stronger local obstruction. In a neighborhood of the stated central **marked** curve, even allowing all nearby sextic coefficients and different ramification profiles, no smooth Picard-one double plane has affine octad monodromy in this pencil. There are genuine nearby smooth affine families; three explicit ones below have group of order 192, very general $\rho=9$, $\dim T=13$, $\operatorname{End}_{\rm HS}T=\mathbf Q$. Two realize both a planar and a nonplanar split partition on the *same* pencil with different affine structures. This is a local result, not an exclusion of other sextic centers or of other pencils.

**Reproduction.** Save the accompanying `ix-octad-check.mjs` and run `node ix-octad-check.mjs` (Node.js 18 or newer, only built-in `node:assert/strict`; no packages). I ran it with Node 22.23.2. It enumerates the affine structures and generated groups, checks the local second jet and computes the period ranks by finite-field polynomial arithmetic, not by point counting. The final ranks are $18,21$ in the original family and $13,13,13$ in the three affine families. The details below specify what those computations certify.

## 1. The geometric error and the two special fibres

On $z=1$ set $u=x+y$, $v=x-y$, $t=xy=(u^2-v^2)/4$, $A=t-c$, $f=\prod_{j=1}^3(t-r_j)$, $r_j=x_j^2$, $(x_1,x_2,x_3,c)=(2,3,13,1)$. The central equation is $F_0=A v^4+f$. At a base point outside the branch discs write
\[
 v=i^j v_0,\qquad v_0^4=-f/A,\qquad u=(-1)^k U_{j\bmod 2},\qquad U_r^2=(-1)^r v_0^2+4t.
\]
Use physical numbers $j+4k$, $0\leq j<4$, $0\leq k<2$. Put $r=j\bmod 2$, $d=\lfloor j/2\rfloor$. The affine label proposed in (5) is $L_2=(r,s,k)$, $s=d+rk$, written numerically as $r+2s+4k$. Choices of continuation in the central cover change $j$ by a common shift and $k$ by a function of $r$. These changes are affine for $L_2$; the same path labels work in the exterior of the branch discs in every sufficiently small smoothing.

The crucial point is that **$j$ and $j+2$ have the same chosen $u$-root and opposite $v$**. Near $c$, $u/v$ tends to a sign. Its sign bit is
\[
 \chi=k+d+\delta_r=k+s+rk+\delta_r,
\]
not $k+r$. Here $\delta_r$ reflects the two root choices. With $\delta_r=0$, one sign chart has physical numbers $0,1,6,7$ and $L_2$ labels $0,1,6,5$. Their XOR is $2$. A set of four distinct points of $\mathbf F_2^3$ is an affine plane exactly when its XOR vanishes. The other chart has the same nonzero XOR. The conclusion is unchanged by changing the two root choices.

* At each $r_j$ the matched quartics in the original construction give a diagonal $S_4$: on the positive chart the three transpositions generate $S_4$ since their product is a four-cycle; on the negative chart they agree under the identification by the rotation $j\mapsto j+1$. In $L_2$ that identification is translation, with difference 7 or 5 according to choices. At a root of $G=f+16t^2A$, both $k$-bits in a parity class flip. The boundary four-cycle interchanges the parity classes. Even just one diagonal $S_4$ and such a flip generate a group of order 1344, all affine in $L_2$ (script, both odd rotations). Thus the lower-bound argument works.
* At $c$, each **separated** outer meridian of the smoothing is a double transposition supported on just one sign chart. An affine double transposition fixes an affine plane, hence is supported on the complementary plane. Neither sign chart is a plane in $L_2$. Moreover a central opposite pair $j,j+2$ in a fixed sign chart toggles $k$ too; its difference is $(0,1+r,1)$, not $(0,1,0)$. The outer meridian alone disproves the affine upper bound.
* The script adjoins each of the three possible double transpositions on that four-set to the preceding 1344-element group. In every case the order becomes 20160. All finite local generators are even, and the infinity loop is the inverse of their product. This proves $A_8$ without any subgroup-classification assumption. The larger group also rules out an alternative relabeling. In the even-subsets-modulo-complement model of $J[2]$ the two nonzero $A_8$-orbits have sizes 28 and 35, so even an arbitrary invariant three-space (seven nonzero vectors) is impossible. In particular the quotient in §6 of the proposed construction cannot be formed over $\mathbf C(t)$ from this kernel.

**Infinity, the double line.** Both $v$ and $u$ are asymptotic to nonzero constants times $\sqrt{t}$ ($v^2/t\to\pm i$). Inertia is $(j,k)\mapsto(j+2,k+1)$, i.e.
\[
 (r,s,k)\longmapsto(r,s+1+r,k+1)
\]
in $L_2$. It is fixed-point free of type $2^4$ but not a translation: the two numerical differences are 6 and 4. On the genus-three curve itself set $t=\xi^{-2}$, $X=\xi x$, $V=\xi^3 X^2 W$ for the original double-plane coordinate $W^2=F$. Then $V^2=X^4\xi^6 F(X/\xi,1/(\xi X))$ extends to a binary octic smooth at $\xi=0$ by the four simple nonmark roots on the line at infinity. The induced involution is $(X,V)\mapsto(-X,-V)$, free also at $0,\infty$ since the limiting constant and leading terms are nonzero. Its quotient has genus two. The invariant and anti-invariant dimensions on $H^1$ are 4 and 2, respectively.

**Zero, the split conic.** The residual octad is unramified. Which component a point lies on is given by $u/v=\pm1$, precisely the same sign bit $\chi$ as above. The split partition is **not** a plane in $L_2$. This holds for paths continued through the central exterior; in the $A_8$ smoothing there is no global affine meaning independent of arbitrary paths. On the hyperelliptic curve the two components are elliptic double covers (four residual branch points each); the conic node is off the branch and lifts to two nodes, both locally $xy=t$. Their disjoint vanishing cycles are homologous up to sign and primitive, so the monodromy on integral $H^1$ is a squared transvection, trivial modulo two. The mod-two vanishing class is the four-plus-four partition: an arc between branch points lifts to the corresponding two-point class, and its intersection with one lift of a separating circle is odd exactly when the endpoints are on opposite sides. These two-point classes generate.

## 2. Checking that the nonaffine smoothing actually exists

Here and below plane polynomials are homogenized to degree six. The mark tangencies at $p=[1:0:0]$, $q=[0:1:0]$ remove $2p+2q$ from the conic pencil. At the center the top degree is $xy((x-y)^4+x^2 y^2)$ with six simple roots on $z=0$: off the marks the two factors $(x-y)^2\pm ixy$ have nonzero discriminants and no common root. There are four double poles. At finite points with $u\ne0$ use $t,v$; on the curve the only critical points there are $v=0$, $t=r_j$, $u=\pm2x_j$, each index four. At $u=0$ use $t,u$; the equation is $A(u^2-4t)^2+f$, giving the two simple critical points over each root of $G$. The origin is off the curve. At the marks put $w=1/v$, $u/v=\sigma\sqrt{1+4tw^2}$. The strict equation is $w^4F_0=A+fw^4$, smooth of index four over $c$ in each chart. All root separations and the needed nonvanishings already hold at 101: the triples are $4,9,68$ and $17,24,36$. This checks smoothness; the defect $18+6+6+4=34$ is correct for a degree-eight map from a genus-ten curve.

For clarity the perturbation is
\[
 F=F_0+Bv^3+Cv^2+Dv+u(av^2+b+gv^3+hv),
\]
where $B,a$ are linear with slopes $\epsilon,\alpha$, $C,D,b,h$ have degree at most two in $t$, and $g$ is constant. Normalize the local quartic maps as $T=t_*+\lambda y^4+d_2y^2+d_1 y+d_0$ with central coordinate tangent to the identity. This is a holomorphic normalization: first take the central fourth root of the unit, then solve for the substitution and lower coefficients on a smaller closed disc. At the center the map on the substitution variable is multiplication by $y^3$ times a unit; the lower Taylor polynomial is complementary, and division on the boundary is bounded. The analytic implicit function theorem applies. The same argument for degree two normalizes the simple pairs. At the quartic centers the central substitution is $y+O(y^5)$ because the maps depend on the fourth power.

For the original matching impose equality of the two simple critical values near each root of $G$; at $r_j$ identify $y_-=i y_+$; at $c$ impose $d_{1,+}=d_{1,-}=0$ and $d_{0,+}=d_{0,-}$. The first variation $-\dot F/F_{0,t}$ in each chart (strict equation at the marks) gives
\[
 D=4tB,\quad b(r_j)=C(r_j)=0,\quad h(r_j)=2i x_j B(r_j),\quad g=B(c)=a(c)=0.
\]
Here the first equality follows by vanishing of a quadratic at the three roots of $G$. This is invertible in the fifteen dependent coefficients. The resulting first directions are $X=Auv^2$ and $Y=A u^2v+uvH$, with $\deg H\le2$ and $H(r_j)=2i x_j A(r_j)$. All these equations are in the actual coefficients of smooth plane curves.

I checked the second jet as follows. Take $\alpha=0$, write $F=F_0+\epsilon Y+\epsilon^2 Z+\epsilon^3 W_3+\cdots$ and $M=(H^2+4tA^2)/f$ (a polynomial of degree at most one by the three evaluations). The involution $v\mapsto-v$ exchanges $\epsilon$ with $-\epsilon$ by uniqueness; the sign charts at $c$ exchange and both normalized coordinates at $r_j$ negate. At $c$ the first variation of $T$ starts with $-\sigma H(c)w^2$ and has zero cubic coefficient. The translation of the normalized origin therefore starts in degree two in $\epsilon$. Evaluating at this shifted critical point changes $T(0)=c-\sigma g$ by $O(\epsilon^4)$ and $T_w(0)$ by $O(\epsilon^3)$. Thus $g=O(\epsilon^4)$ and the constant $a$ has no quadratic coefficient. Parity and the fixed slopes now give $Z=u b_2+v^2 C_2$ and
\[
 W_3\in\langle v^3,t^j v,t^j uv:0\le j\le2\rangle.
\]

At $r=x_j^2$ put $s=2x_j$, $q=f'(r)$, $\lambda=-A/q$, evaluating coefficients at $r$. The coefficients of $v,v^3,v^5$ of $Y_\pm$ at fixed $t$ are $l_\pm=4rA\pm sH$, $n_\pm=A\pm sH/(8r)$, $k_\pm=\mp sH/(128r^2)$. Write $l'_\pm=4(A+r)\pm s(H'+H/(2r))$. Comparing the two equations along the positive map with $v_-=iv+\epsilon(p_0+p_2v^2+\cdots)+O(\epsilon^2)$ gives
\[
 p_0=\frac{n_++i n_-}{-4iA},\qquad p_2=\frac{k_+-i k_-+\lambda(l'_+-i l'_-)}{-4i A}.
\]
The second coordinate correction is multiplied by $v^3$ and drops out through degree two. The remaining constant and quadratic coefficients are
\[
 2s b_2=l_-p_0,\qquad 2C_2=-6Ap_0^2+l_-p_2-3n_-p_0+(l'_+-i l'_-)l_+/q.
\]
In particular the last term includes the change of $t$ along the first perturbed map. Substitution of $H=i s A$ and $qM=2HH'+4A^2+8rA$ yields
\[
 b_2=3H/8,\qquad C_2=5A/16+3tM/2
\]
by interpolation. The script checks the unsimplified equations as well as the simplified evaluations at 101.

Each quartic near $r_j$ has a nonzero linear first variation, proportional to $4r_j A(r_j)(1+i)$. Scaling $y$ by $\epsilon^{1/3}$ leaves a quartic plus nonzero linear term, with three simple critical points of distinct values, exactly matched across signs. For $c$ write $h_c=H(c)$ and $f_c=f(c)$, both units (residues 54 and 8). For $w=O(\sqrt\epsilon)$ the strict equation gives
\[
 T_\sigma-c=-(f_c+2\sigma c\epsilon h_c)w^4-(\sigma\epsilon h_c+\epsilon^2 C_2(c))w^2+o(\epsilon^3).
\]
For example $\epsilon A w=O(\epsilon^{7/2})$ on this scale, and the $w^4$ correction comes from expanding $u/v$. The two even normalized quartics have common central value $c+O(\epsilon^4)$; each has one outer value of multiplicity two. The outer values minus $c$ are
\[
 \frac{\epsilon^2 h_c^2}{4f_c}+\sigma\epsilon^3\frac{h_c}{2f_c}\left(C_2(c)-\frac{c h_c^2}{f_c}\right)+o(\epsilon^3).
\]
The parenthesis is $c h_c^2/(2f_c)\ne0$. Stationary substitution is justified after the square-root scaling since the limiting outer critical points are simple. Hence the outer values really are separated, as used in §1. The simple pairs at $G$ persist. This exhausts the thirty finite defects. The central germ intersects the simple algebraic incidence open: label the thirty critical points and impose the fifteen equalities. At a three-value quartic the derivative of critical values in the three lower coefficients is Vandermonde. At an internal double value the depressed quartic minus that value is a square of a quadratic, so is even; locally the equality is transverse since the two critical points are distinct. Thus near a splitting these incidence equations give the constructed germ. One may take the smooth open of its algebraic component, rather than assuming an analytic period image is algebraic.

## 3. Period computation, independently of the octad group

A double cover of the plane branched in a smooth sextic is a K3: its canonical bundle is trivial and the finite pushforward of the structure sheaf is $\mathcal O\oplus\mathcal O(-3)$. Use the smooth surface $Q=F_0(u,v,z)-w^6=0$ in ordinary $\mathbf P^3$. Its quotient by $w\mapsto\zeta_3w$ is the double plane via $W=w^3$. Pullback gives rational cohomology of the quotient as invariants by finite pushforward and averaging, also on primitive parts since hyperplanes pull back to hyperplanes. With $\Omega$ the projective volume numerator put
\[
 R_n(P)=\frac{n!}{(1/2)_n}\operatorname{Res}\frac{w^2P\,\Omega}{Q^{n+1}},\qquad \deg P=6n.
\]
Here $R_0(1)$ spans the holomorphic line. The divergence identity for the derivative of a numerator over $Q^n$ gives
\[
 R_n(PF_{0,j})=\frac{2}{2n-1}R_{n-1}(\partial_jP),\qquad j=u,v,z.
\]
For the pole-order reduction compare [Lairez, *Computing periods of rational integrals*, §1.3, Theorem 3 (Griffiths)](https://arxiv.org/pdf/1404.5069#page=6). One can avoid relying on independence from the pole filtration here. The complement of $Q$ is affine, and algebraic de Rham and the residue exact sequence identify its top cohomology with primitive surface cohomology up to twist. Regular top forms there have homogeneous numerators over powers of $Q$. Average under $\mu_3$: the $w$ exponent is $2\bmod3$; powers at least 5 reduce by $Q_w=-6w^5$ and the same divergence identity. The remaining ring modulo the three plane partials has Hilbert series $(1+s+\cdots+s^4)^3$ since the smooth plane equation makes them a regular sequence. The possible dimensions in degrees $0,6,12,18,\ldots$ are $1,19,1,0,\ldots$. They span by successive reduction and their sum is the known primitive dimension 21. Thus a basis chosen by this elimination really is a basis, not merely a list of formal residues.

Expanding $(Q+E)^{-1}$ on fixed tubes in a local flat marking gives the period vector
\[
 \sum_{n\ge0}{-1/2\choose n} R_n(E^n),\qquad E=F-F_0.
\]
The script uses characteristic 101 only to detect a nonzero characteristic-zero minor, with $i=10$. The central charts have unit leading coefficients and simple separated roots modulo 101 (allow unramified extensions for the chart roots). Taking the fourth root of a unit with fixed initial coefficient and recursively solving for the coordinate corrections uses divisions by units, as does the fifteen-equation linearization above. Therefore the jets, including the unknown coefficients of $W_3$, are integral at this place. The residue denominators through level 3 are units. The Hilbert series holds also in this characteristic, so the nonzero elimination pivots and free columns lift.

Here is a description of the verification that also explains the order of the matrix. Sort monomials in each degree by increasing $(\deg_u,\deg_v)$ and eliminate the partial-derivative relations with their already reduced right hand sides. Use free columns in reverse order: coordinate 0 is $R_0$, coordinates 1–19 have exponents

```
6,0 5,1 5,0 4,2 4,1 4,0 3,3 3,2 3,1 3,0 2,4 2,3 2,2 2,1 1,5 1,4 0,6 0,5 0,4
```

and 20 is $R_2(u^{12})$. Along each axis $x_j\mapsto x_j+2s$ or $c\mapsto c+s$, let $E_s$ be the change of central equation, $\Delta_s=(r_1-r_2)(r_2-r_3)(r_1-r_3)$ evaluated there. Take coefficients through $s^3$ of the central periods, through $s^1$ of the $X_s$ derivative and through $s^2$ of the $\Delta_sY_s$ derivative. The derivative in direction $U$ uses $(n+1){-1/2\choose n+1}R_{n+1}(E_s^nU)$. The implementation uses polynomial evaluations at $s=0,\ldots,12$ and Lagrange recovery, avoiding any divisions at coinciding shifted roots by computing $\Delta_s H_s$ directly. For example the three terms of $\Delta_s H_s$ have factors $2ix_j(r_j-c)(r_{j+1}-r_{j+2})\prod_{\ell\ne j}(t-r_\ell)$ with cyclic indices; their degrees in a single shifted axis are at most 4. All truncated expressions have degree below 13 in $s$. The resulting rank is 18 and the right nullspace has basis
\[
 8e_2+4e_7+e_9,\qquad39e_3+e_{10},\qquad21e_3+e_8+e_{16}.
\]
The remaining tests use the $\epsilon^2$ and $\epsilon^3$ coefficients and the first $x$-axis $s\epsilon^2$ coefficient after multiplication by $\Delta_s$. More explicitly, in the order used as columns, they are
\[
 -R_1(Z)/2+3R_2(Y^2)/8,
\]
\[
 [s]\,\Delta_s\left(-\frac3{16}R_1(uH_s)+\frac34R_2(P_s V_s)+\frac9{32}R_2(E_s uH_s)-\frac{15}8R_3(E_sP_s V_s)\right),
\]
\[
 \frac34 R_2(YZ)-\frac5{16}R_3(Y^3),\qquad P_s=A_s u^2v,\quad V_s=uvH_s.
\]
In the middle column the other terms are even in both $u,v$ and vanish against the displayed kernel by parity. The two terms involving $E_s$ are essential: the center of residue evaluation moves. In the last column each of the seven allowed summands of $R_1(W_3)$ separately annihilates that kernel, as checked in the script. The evaluation matrix, with kernel vectors as rows, is
\[
 \begin{pmatrix}0&0&44\\50&63&0\\65&83&0\end{pmatrix},\qquad\det=97\pmod{101}.
\]
This proves rank 21, without assuming the actual smoothing is a linear system.

A primitive rational divisor extending on an open is orthogonal to this entire period span. A nonscalar rational endomorphism extending as a Hodge endomorphism has all period lines in a finite union of proper complex eigenspaces, hence in a single one by analyticity. Both are impossible; the span persists on every subopen by analytic continuation. Countability and [Cattani–Deligne–Kaplan, Theorem 1.1 and Corollary 1.3](https://arxiv.org/pdf/alg-geom/9402009#page=2) applied to the primitive Tate twist and the endomorphism variation give the very general algebraic assertion on the incidence component. The ample class of square two is primitive. This proves the stated Picard-one and scalar-endomorphism claims for this actual **alternating** family, not for each individual complex parameter.

The unmarked automorphism conclusion still follows: a smooth plane sextic automorphism is projective ([Harui, beginning of §2](https://arxiv.org/pdf/1306.5842#page=2)) and lifts to the double plane by a square root of the scalar on the defining polynomial. On $T$ it is a scalar isometry, thus $\pm1$; it fixes the ample generator. Faithfulness on $H^2$ ([Huybrechts, Chapter 15, Proposition 2.1](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=313)) leaves only the identity and covering involution, neither inducing a nontrivial projective transformation.

## 4. A local classification allowing all affine structures

This part does not presuppose the matching in §2. Allow every sufficiently small deformation of the sextic with the two tangencies normalized. The same coefficient form applies, **allowing the leading coefficient of $f$ to vary**. Indeed before normalization $g$ may be linear, $A$ linear with arbitrary leading term and $f$ cubic with arbitrary leading term. These 24 coefficients span the permitted sextics: the degree-six part is divisible by $xy$, the degree-five part has no pure fifth powers, and lower terms are unrestricted. One may fix the leading coefficient of $A$ by scalar and kill the slope of $g$ by $x\mapsto\lambda x,\ y\mapsto\lambda^{-1}y$, whose infinitesimal change on $F_0$ is $4Auv^3$. These choices are locally invertible in the two normalization variables. The central root parameters, the leading scalar on $f$ and $c$ can vary freely for this argument.

On the exterior of the discs any affine structure must be invariant under the central group generated by $j\mapsto j+1$ and flipping $k$ on one parity. Indeed both appear by the $r_j$ and $G$ loops, up to root choices (a local $r_j$ shift can be chosen as base). They generate the 16 changes $j\mapsto j+n,\ k\mapsto k+\delta_r$. Of the $8!/1344=30$ structures only four are invariant. The following table gives the physical-to-binary label strings on physical numbers $0,\ldots,7$. The two right columns apply at each of the three finite quartic pairs $r_j$ and at the mark quartic pair $c$. Integers denote powers of $i$ matching normalized coordinates, $I$ denotes both quartics even with common central value. At $c$ the rotation exponent in $j$ is the negative of the exponent on $w$; every listed set is stable under negation.

| label | string | allowed at $r_j$ | allowed at $c$ |
|---|---|---|---|
| $L_1$ | `01234567` | $0,2,I$ | $0,2,I$ |
| $L_2$ | `01234765` | $1,3,I$ | $2$ |
| $L_3$ | `01245376` | $2$ | $1,3,I$ |
| $L_4$ | `01247653` | $0$ | $0$ |

**Why the table suffices.** A finite branch fibre all of whose indices are even gives a contact conic: including the two even mark contributions, the branch divisor on the smooth conic is even. All finite branch discs here avoid $0,\infty$. The binary restriction is a square and the double-plane preimage contains a section over the conic, a rational curve of hyperplane degree two and self-intersection $-2$, incompatible with Picard number one. This excludes in particular a proposed repair merging the two outer values into a single $2^4$ inertia. If the merge is instead arranged at the split conic with its node off the branch, both lines are contact lines, again impossible at Picard one.

Apart from such contacts, in a quartic-pair disc an affine generator can only be $2^2 1^4$, $3^2 1^2$ or $4\cdot2\cdot1^2$. Indeed all affine permutations are even (translations and elementary linear generators are), they preserve the two four-sheet charts locally, a nonidentity affine permutation fixes at most four points, and order six with a fixed point is impossible: a linear element of order divisible by three in dimension three over $\mathbf F_2$ has a two-dimensional irreducible order-three part and a fixed line, hence order three. The two-chart restriction gives the stated list. Over $G$ the two ordinary critical points must have equal value.

* If each chart has three distinct simple critical values and all meridians are double transpositions, the two lists of values coincide. The three edges on each chart form a tree. Matching meridians have equal difference vectors because their products are affine double transpositions. If the charts are parallel planes, identify them first by any translation. A tree on four points is a star with three different directions, or a path with the end edges parallel. In the first case identify centers and in the second orient by the matched end edges; equal directions then give a translation matching every edge. If the chart is nonplanar, its four points are affinely independent, all six differences are distinct, and translation by their XOR carries it to its complement. Hence the matching is that translation. In both cases the branch representations on the two charts are isomorphic via a translation. The local normalized polynomials have all their finite branch values in the disc, so the same representation identifies their covers of the punctured sphere, extending across branch points by the local power models. Their sole pole is infinity; an isomorphism over the target is affine in the source coordinate. Equal leading coefficients and zero cubic coefficient force $y_-=i^n y_+$. The boundary identification is the corresponding rotation by continuation from the central fourth powers. Merely matching the unordered critical values without the representation argument would not suffice.
* A $3^2 1^2$ value uses two defects in each chart, leaving one simple transposition in each over a second value. The two depressed quartics are again related by a rotation: with a double critical point $b$ they are $\lambda(y^4-6b^2y^2+8b^3y)+d$ and the other critical point is $-2b$; the critical-value difference is $27\lambda b^4$ up to the fixed ordering. The resulting $S_4$ identification must be a translation. For parallel planes the affine permutations on the two planes have the same linear part; the conjugating map has linear part commuting with the full $\mathrm{GL}_2(2)$ (every permutation of four points is affine), hence identity. For nonplanar charts their stabilizer acts diagonally via translation by the chart XOR, and the centralizer of $S_4$ on four letters is trivial.
* In the remaining simple case an internal pair of critical points has the same value in one chart. This forces that depressed quartic to be even, and the other chart likewise, with common central critical value, unless the latter has a single index-four point. A $4\cdot2\cdot1^2$ value is exactly that exception: the other two defects must be an internal double transposition. A pure fourth power plus a constant is also even, so the equations $I$ still hold. Internal double transpositions require a plane chart. For the common central value the opposite pairs must have equal direction: the deck involution of an even quartic is $y\mapsto-y$, opposite on the boundary, commuting with its central transposition. In the index-four exception the square of its four-cycle exchanges opposites and has difference equal to the image line of the linear part minus identity on the plane. This is also the direction of the transposition on the parallel plane, since the two linear parts agree.

To enumerate, normalize three physical labels to $0,1,2$ and the first label outside their plane to 4; these choices remove exactly the affine change of basis. Test the two exterior generators. For a rotation test the three synchronized transpositions from a star on the first chart (they generate the synchronized $S_4$). For $I$ test a double transposition on each plane and the two opposite exchanges together. The code gives precisely the table above. Label changes along exterior paths lie in the order-16 group, so these are also valid local tests at different discs.

**Consequences of the linearization.** In every case the ordinary pairs yield $D=4tB$, the three constant equalities at $r_j$ yield $b=0$, and that at $c$ gives $g=0$ at first order. At an $r_j$ the remaining first-order conditions are

| type | equations at $r_j$ |
|---|---|
| $0$ | $a=h=0$ |
| $2$ | $a=B=0$ |
| $I$ | $B=h=0$ |
| $1,3$ | $C=0$, $h=\pm 2i x_j B$ |

At $c$ the conditions for $0,2,I$ are respectively $a=h=0$, $B=h=0$, $B=a=0$. The odd rotations there will not need further equations. These are the lower coefficients of the same local variation used in §2.

For $L_1$ each of the four sites permits at most one of $a,B,h$ to be nonzero there. A nonzero $a$ or $B$ of degree at most one needs at least three sites and $h$ of degree at most two needs at least two. Thus for any fixed list of local matching types **at most one** of the three channels is allowed on the whole tangent space. The other free coefficients are invariant under both sign changes. The matching equations are invariant under either sign change because the rotations here are self-inverse. The single permitted channel is invariant under $v\mapsto-v$, $u\mapsto-u$ or $(u,v)\mapsto(-u,-v)$, respectively. The same argument covers $L_4$. For $L_3$ all $r_j$ have type 2, so $a=B=0$; simultaneous negation preserves also the odd rotations at $c$ (both $w$ coordinates negate without exchanging charts). For $L_2$, $B(c)=h(c)=0$. Any $I$ at an $r_j$ forces $B=0$ identically and then $h=0$. Otherwise a nonzero $B$ is proportional to $t-c$, and $h/B$ would be linear taking values $\pm2i x_j$ at $x_j^2$. This is impossible: its square plus $4t$ would vanish at three distinct roots and hence identically. Therefore $B=h=0$, and $v\mapsto-v$ preserves the chosen equations, including the odd rotations at the $r_j$.

The tangent-space argument is scheme-independent: if the analytic equations have differential injective on the anti-invariant variables, take independent rows on these variables and solve them uniquely in terms of the invariant variables by the implicit function theorem. A solution of the full sign-stable system and its sign transform have the same invariant variables and solve those rows; uniqueness forces equality. Thus even at singular incidence points the entire local solution set is fixed by the indicated involution. There are only finitely many lists of types.

In the $v$-even case the two fixed points near each $r_j$ lie at $v=0$ and must have equal $t$-value by $I$ (an odd rotation between even quartics also identifies their central values). Consequently $b$ vanishes at three distinct values and is identically zero. In the $u$-even case the $G$ pairs lie at $u=0$ and force $D-4tB=0$ identically. Simultaneous negation needs no further constraint. This yields exactly the three forms below as containing families. Their primitive holomorphic eigenspaces have dimension 13, so the other eight primitive dimensions are rational $(1,1)$, as established next. This finishes the local Picard-one exclusion, not just a failure of one choice of affine coordinates.

## 5. Three actual affine smoothings and their ordinary periods

In the following let $A=t-c$, let $f$ be a nearby monic cubic, $C,h$ arbitrary small quadratics and $a,B$ small linear polynomials (all degree bounds are upper bounds). Start with $A v^4+f+C v^2$ and add one of the three displayed terms. In this table “translation” concerns the infinity inertia; “plane” concerns the split partition at zero.

| added term | deck involution | affine structures and special data |
|---|---|---|
| $a u v^2$ | $v\mapsto-v$ | $L_1$: plane, translation; $L_2$: nonplane, nontranslation |
| $B u^2v$ | $u\mapsto-u$ | $L_1$: plane, translation; $L_4$: nonplane, nontranslation |
| $h uv$ | simultaneous negation | $L_1,L_3$: plane, translation |

Allowing a nearby leading coefficient on $f$ makes no difference to the conclusions. Here are explicit one-parameter splittings, using the original central coefficients. In row one take $a=C=\eta$, in row two take $B=\eta,C=0$, and in row three take $h=\eta,C=2\eta$. For sufficiently small nonzero $\eta$ all sextics are smooth by openness. Each has the fifteen-pair finite profile:

* In row one, $r_j$ has even local quartics with common central value $r_j$ and quadratic first variations proportional to $1\pm2x_j$. Both are nonzero with different squares; their outer values separate at order two. At $c$ the linear first variations are opposite nonzero, and the global involution matches the quartics by $w\mapsto-w$.
* In row two, the linear terms at $r_j$ are proportional to $4r_j$, and at $c$ to 1. They split as three distinct values at each site, matched by $u\mapsto-u$. At $u=0$ the equation remains $G=0$ and the two critical points at each root have the same value.
* In row three the linear terms at $r_j$ are proportional to $\pm 2x_j$, matched by simultaneous negation. At $c$ the strict equations are even in $w$, with common central value $c$ and quadratic first variations proportional to $2\pm1$. The two outer values separate. In rows one and three the ordinary $G$ pairs are interchanged by the involution and persist.

In each case the deck involution $T_0$ on the octad is fixed-point free, and the group is contained in its even centralizer of order $2^3\cdot24=192$. The crossed quartics (at $c$ in row one, at $r_j$ otherwise) give an $S_4$ on the four blocks of the deck pairing. A common central transposition pair at an internal site (or the $G$ pair in row two) flips just two blocks internally. Its $S_4$ conjugates generate all even block flips. This proves order 192. The script also enumerates the invariant structures directly, testing all 30. For instance $L_2$ in row one is genuine precisely because the sign charts at $c$ are matched by $j\mapsto j+2$, not separated into two outer transpositions. The same $L_2$ failed in §1. The two affine structures need not carry the same four-plus-four class. Each invariant structure does give a rational non-pair Hamming subgroup (affine planes modulo complement, isotropic by even intersections), though here there also is an invariant pairing.

For the period assertion use the same central residue table. The involution on the ambient coordinates fixes $w,z$; the holomorphic form acquires the determinant sign. Hence its primitive eigenspace is spanned by the residue basis with numerator parity even in $v$, even in $u$, or even in total $u,v$ respectively. In each case there are eleven such degree-six columns, plus $R_0$ and $R_2(u^{12})$. This eigenspace is rational and locally constant, contains the conjugate holomorphic line too, and the complementary eight-dimensional primitive eigenspace is of type $(1,1)$, hence algebraic by the Lefschetz $(1,1)$ theorem.

For a lower bound on the span take the common linear directions
\[
 1,t,t^2,v^4,v^2,tv^2,t^2v^2
\]
and adjoin respectively $(uv^2,tuv^2)$, $(u^2v,tu^2v)$, or $(uv,tuv,t^2uv)$. In these linear systems $R_0(1)$, $R_1(P)$, $R_2(PP')$ for all directions $P,P'$ are period jets up to nonzero scalars. The script obtains ranks $(9,13)$, $(9,13)$, $(10,13)$ through first and second order. Thus each span is the whole rational eigenspace. The same Hodge-locus argument as in §3 gives precisely $\rho=1+8=9$ and scalar Hodge endomorphisms of the rank-13 transcendental structure very generally. In particular these are not a substitute for a rank-21 mixed correspondence or an example of cubic multiplication.

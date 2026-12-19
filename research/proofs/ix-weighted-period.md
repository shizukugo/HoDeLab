# IX.104 · A two-parameter conductor-13 experiment: a rank-seven jet, its exact analytic lift, and the polynomial obstruction

A finite jet and a convergent analytic family do not constitute an algebraic surface of periods satisfying the polynomial test.
The two parameters below are **independent in moduli**. The second is not a motion of the coordinates of the first pencil. It enters terms with a single factor of $z$, not just terms divisible by $z^2$. I work on $V=h^\perp$ with $h^2=2$ throughout.

**Result.** There is a constructive family of polynomial double planes $F(t,v)$ of IX.46 §4 with the following properties:

* $\deg_{t,v} F_{ijk}\le k$ for $x^iy^jz^k$; the general branch is smooth, the period map has rank two, and very generally $\mathrm{NS}=\mathbf Z h$. In particular the cost is at most two with $(\alpha,\beta)=(0,1)$. IX.46 gives rational HC on the very general square.
* In a specified marking at $t=s^{-26}$, the holomorphic period vector through $s^{39}$ lies in **one seven-dimensional eigenspace of an explicit self-adjoint rational action of the cubic of conductor 13 on all of $V$**. Its coefficients already span that eigenspace through $s^{27}$ for general $v$. All eight forbidden transcendental character projections of the central K3 vanish through $s^{61}$. These are exact identities in the second parameter, not floating-point period fits.
* This jet has a convergent, exact cubic-RM lift by adding $\sum_{j\ge1}G_j(v)t^{-j}$ near infinity, **retaining even the constant sextic**. The lifted surfaces have Picard number one and precisely this cubic very generally in the analytic sense. But the tail cannot be deleted: I prove a transverse highest-degree obstruction to all-orders RM on the polynomial surface of parameters, also for a larger class of sweeps than the construction. This distinguishes two quite close geometric problems. I do not obtain a nonscalar algebraic correspondence; IX.46 is not applied to the analytic lift.

The local method combines a compact vanishing-sphere calculation with torus periods on the complement. Neither a trinomial period calculation alone nor Galois multiplicities of local inertia would control the nine algebraic directions at this degeneration. I also give two obstructions for different, genuinely non-square-axis leading forms in §8.

## 1. Germ, lattice and candidate action

Write $ijk$ for $x^iy^jz^k$, $i+j+k=6$. Use weights
$$
 K=j+5k-13q\ge0 \quad\text{on}\quad t^q x^iy^jz^k,\qquad q\ge0.
$$
Put $u=s^2$, $t=u^{-13}$, and replace the old coordinates by $(x,uy,u^5z,w)$. In this chart the displayed term has coefficient $u^K$. The weight-zero polynomial is
$$
 F_0=x^6+xy^3z^2+yz^5
$$
(in the original coordinates use $600+t\,132+t^2\,015$). The only singularity of $w^2=F_0$ is $D_7$ at $y=1,x=z=0$. Indeed the exponent matrix is invertible on the torus, the other coordinate strata are smooth, and the germ there is $w^2=x^6+xz^2+z^5$. Use its minimal resolution. Denote the transcendental lattice over $\mathbf Q$ by $T_0$, and the primitive algebraic complement by $N$.

I use the usual marked simultaneous-resolution description: vanishing roots are identified with the exceptional root lattice up to Weyl action; off it one can use cycles disjoint from a Milnor ball (the link is a rational homology sphere). The local period space for the polarized ADE model, with central identification, is the polarized period germ modulo the exceptional Weyl group. See [Alexeev–Engel, Thm. 5.5 and proof](https://arxiv.org/html/2505.22557v4#S5), applied with rank-one positive polarization and the ample singular model, and [Casalaina-Martin–Laza, §2](https://arxiv.org/html/1007.0265v2#S2) for the Weyl-cover conventions. Here varying double-plane coefficients do give that germ: the map from the affine space of sextics, modulo the nine infinitesimal $\mathrm{GL}_3$ directions including scaling, has injective tangent map. A trivial first order polarized deformation gives a trivial map by the complete $|h|$ up to change of basis, hence a trivial branch up to plane change and scaling. Formation of sections commutes with first-order deformation since $H^1(h)=H^1(\mathcal O_{\mathbf P^2}(1)\oplus\mathcal O_{\mathbf P^2}(-2))=0$. The stabilizer is finite (it lifts up to the finite covering group to the polarized model, and there are no vector fields on the resolution). The target is smooth of dimension 19 by the Weyl quotient; this proves the local assertion by the inverse function theorem. One works before quotienting by residual automorphisms of the central pair.

Use negative orthonormal coordinates $e_1,\ldots,e_7$ in $D_7\otimes\mathbf Q$, roots $\pm e_i\pm e_j$. The lines $y=0,z=0$ split, and their positive sheets $L_y,L_z$ with $w=x^3$ meet once over $x=1$. Only $L_z$ meets the exceptional locus and it meets a spin end once. For instance on successive $x$-charts dividing $w,z$ by $x$ one gets right hand sides $x^4+xz_1^2+x^3z_1^5$, $x^2+xz_2^2+x^6z_2^5$, $1+xz_3^2+x^9z_3^5$; the complementary charts have the connecting ordinary nodes. The strict positive sheet ends transversely at $w_3=1,z_3=0$ on one of the two last branches. Project $L_y,L_z$ off $h,D_7$ and call the results $p_y,p_z$. Their Gram matrix for the **negative** of cup product is
$$
 \begin{pmatrix}5/2&-1/2\\-1/2&3/4\end{pmatrix},
$$
since the spin weight has squared length $7/4$. This is rationally $\langle1,26\rangle$: diagonalize to $\langle5/2,13/20\rangle$, and note that $(8/3,1/3)$ has norm 10 for $\langle1,26\rangle$, with matching determinant square classes.

Let $\zeta=\exp(2\pi i/13)$. The automorphism $g=(1,\zeta^{-1},\zeta^{-5},1)$ has holomorphic multiplier $\zeta^7$. Consequently $T_0$ has dimension at least 12; the preceding nine primitive algebraic directions force equality. Thus $N$ consists of exactly those directions, $g$ is trivial on $N$, and $\operatorname{End}_{\rm HS}(T_0)=\mathbf Q(\zeta)$ (simplicity and evaluation on the holomorphic line give the field and its dimension bound). The only possible persistent cubic is its unique cubic subfield. Explicitly set
$$
 H=\{1,5,8,12\},\qquad a=\sum_{i\in H}\zeta^i,\qquad f(X)=X^3+X^2-4X+1.
$$
Multiplication of the three coset sums gives $f(a)=0$, and $f$ has no rational root. Choose the cubic generator on $T_0$ by averaging **without division** the powers of $g^*$ with exponents in $7^{-1}H$, so that its eigenvalue on the holomorphic line is $a$. A coefficient of $u^K$ in the off-root period has character $\zeta^{7-K}$: the coordinate change $g$ carries the $u$ fibre to the $\zeta u$ fibre and pulls its two-form back with multiplier $\zeta^7$. Thus the active residues for $T_0$ are
$$
 K=0,1,3,11\pmod {13};\qquad K=7\pmod {13}\text{ is off-root algebraic.} \tag{1}
$$
The other eight must vanish.

For clarity about persistence: on a connected smooth algebraic family a very general rational Hodge endomorphism persists on the universal cover by the Hodge-locus theorem ([Cattani–Deligne–Kaplan, Thm. 1.1 and Cor. 1.2](https://arxiv.org/pdf/alg-geom/9402009#page=2), applied to the weight-zero endomorphism variation after clearing denominators). At Picard one evaluation on the holomorphic line is injective; its scalar is locally constant among the eigenvalues of a fixed matrix. Hence the monodromy conjugates agree, even for a normal cubic. After simultaneous resolution the limiting matrix preserves $T_0,N$, by Hodge type and simplicity. Restriction of a field to $T_0$ is unital and injective. Odd dimension 21 excludes CM, and totally real multiplication is self-adjoint (or use the positive adjoint involution on the field). These arguments do not posit that the generic cubic is normal: here normality would be forced by the central field. In particular the only possibilities at a very general Picard-one point in this family are scalars or this cubic, since $\gcd(12,21)=3$.

On $N_-=\langle e_1,\ldots,e_6\rangle$ take $M\oplus M$; on $N_+=\langle e_7,p_y,p_z\rangle$, written with negative metric $\operatorname{diag}(1,1,26)$, take $M_+$ or a rational orthogonal conjugate, where
$$
 M=\begin{pmatrix}-2&-1&-1\\-1&0&0\\-1&0&1\end{pmatrix},\qquad
 M_+=\frac16\begin{pmatrix}-4&-10&-26\\-10&0&-26\\-1&-1&-2\end{pmatrix}.
$$
Both are self-adjoint with characteristic polynomial $f$. No integral maximal-order action is being asserted. Put
$$
 b_*=(1,-1/a,1/(1-a)),\quad A=(b_*,\sqrt2\, b_*),\quad r_i=A_i^2,\quad
 P(X)=\prod_{i=1}^6(X-r_i)=X^6+\sum_{i=1}^6 P_i X^{6-i}.
$$
Here $M b_*=a b_*$. The entries of $b_*$ are rationally independent (clear the two denominators); $\sqrt2\notin\mathbf Q(a)$. So $A$ has six rationally independent entries and the $r_i$ are distinct and nonzero. Choose a real $a$-eigenvector $n$ on $N_+$; its entries in any rational basis are rationally independent by conjugation and irreducibility. We will use the freedom of rational orthogonal conjugacy in choosing it.

## 2. The exact Fourier test on the twelve-dimensional summand

Write the remaining terms in the scaled chart as $p_\mu(v)u^{K_\mu}x^{i_\mu}y^{j_\mu}z^{k_\mu}$, $K_\mu>0$. For a multiset $m_\mu$ let $L=\sum m_\mu$, $K=\sum m_\mu K_\mu$ and $(i,j,k)=\sum m_\mu(i_\mu,j_\mu,k_\mu)$. Solve
$$
 6A_0+B=1+i,\quad 3B+C=1+j,\quad 2B+5C=1+k.
$$
Thus $B=(4+5j-k)/13$, $C=1+j-3B$, $A_0+B+C=L+1/2$. Their fractional parts depend only on $K\bmod13$; for $K\ne7\bmod13$ all are nonintegral. Define, for those $K$,
$$
 R_K=\sum_{\sum m_\mu K_\mu=K}(-1)^L\prod_\mu\frac{p_\mu^{m_\mu}}{m_\mu!}
 \prod_{D=A_0,B,C}\frac{\Gamma(D)}{\Gamma(\{D\})}. \tag{2}
$$
All the multipliers are rational; evaluate by $\Gamma(x+1)=x\Gamma(x)$ also for negative shifts.

**Why these are actual compact K3 period coefficients.** On $y=1$ put $U=z^2/x^5$, $V'=z^5/x^6$, a torus cover of degree 13; $w=x^3\sqrt{1+U+V'}$ centrally. On putting $U=-p,\ V'=-(1-p)q'$, lift a product of Pochhammer commutators about $0,1$ in each variable. The loops close upstairs because the cover is abelian, and one may transport the compact cycle off the branch for small $u$. Expansion of $dx\wedge dz/w$ gives, up to fixed sign and $1/13$, the factor $(-1)^L(1/2)_L$ times the product of factorial-normalized coefficients, times
$$
 U^B(V')^C (1+U+V')^{-1/2-L}d\log U\wedge d\log V'.
$$
The two beta integrals have arguments $(B,C+1/2-L)$ and $(C,1/2-L)$. Their product is $\Gamma(B)\Gamma(C)\Gamma(1/2-L)/\Gamma(1-A_0)$, with commutator factors depending only on fractional classes and nonzero in the indicated residues. The binomial and half-integer gamma signs cancel. The phases from $(-1)^{B+C}$ and $\sin(\pi A_0)$ in reflection give the remaining $(-1)^L$ up to a nonzero factor fixed in the residue. This proves (2) up to a fixed nonzero scalar in each character. The cycle detects each such one-dimensional eigenspace: in each residue one can test a single monomial using the weight table below (or $K=0$), with nonzero linear beta coefficient, independently of the eventual choices. The off-root marking can be made over the entire small coefficient ball by excision, so this test uses the same functional. Thus (2) is necessary and sufficient for vanishing of that component at that order.

## 3. Inner periods and a genuine second axis

Here is the complete support used. The entry $m$ in row $K$ means $t^q m$ with $q=(j+5k-K)/13$. In particular the four other allowed slots $042$ at 1, $006$ at 4, $501$ at 5 and $132$ at 13 are set to zero.

    K   monomials             K   monomials
    1   510                  13   015
    2   303 420              14   042
    3   213 330              15   303
    4   123 240              16   213
    5   033 150              17   006 123
    6   411 060              18   033
    7   204 321              20   204
    8   114 231              21   114
    9   024 141              22   024
    10  402 051              25   105
    11  312                  26   015
    12  105 222              30   006

Set the binary coefficients in weights 1 to 6 to $P_i$ in order. In the $y=1$ chart now set $x=s^2X,z=s^5 Z,w=s^6 W$, and $\lambda=s^{13}$. The inner equation is
$$
 W^2=P(X)+XZ^2+\lambda(Z^5+B(X)Z^3+C(X)Z)
 +\lambda^2(E(X)Z^4+F(X)Z^2)+O(\lambda^3). \tag{3}
$$
Indeed the inner exponent of $\lambda$ is $(2i+5k+2K-12)/13=k-2q$. Here $B,C,E,F$ denote polynomials in $X$ of degrees at most $3,4,2,4$ respectively, coefficients denoted by subscripts starting at zero. For example $C_3$ is $321$ at 7, $C_2$ is $231$ at 8, $C_1$ is $141$ at 9, $C_0$ is $051$ at 10, and $F_3,F_2,F_0$ are $312,222,042$ at $11,12,14$. The scaled two-form is $s\,dX\wedge dZ/W$ up to a constant.

All small nonzero $s$ give smooth surfaces locally uniformly in bounded $v$. The affine inner surface at $\lambda=0$ is smooth by the simple nonzero roots of $P$. No new singular points escape the scaled chart to the intermediate annulus: if they did, divide $x,z,w$ by powers $2,5,6$ of $\rho=\max(|x|^{1/2},|z|^{1/5},|w|^{1/6})$ with $\rho/|s|\to\infty$, $\rho\to0$. Only $W^2-X^6-XZ^2$ survives in the equation and scaled first derivatives on the unit shell, contrary to its isolated singularity. Away from this germ use central smoothness.

Here are details fixing the rational coordinates, not just the eigenvalues, of the vanishing periods. Start with the conic model $W^2=P(X)+XZ^2+\tau Z$. For small generic $\tau$ the seven simple critical fibres away from zero are at $4XP(X)=\tau^2$. Write their signed square roots as $a_i(\tau)$ with $a_i(0)=A_i$ for $i\le6$, $a_7(0)=0$. Over a matching path the circle integral of $dZ/W$ is $2\pi i/\sqrt X$ up to sign (take the large circle on one sheet). Thus the sphere integral is a single common nonzero constant times the difference of the signed square roots at the ends. Winding around zero changes the relative sign. These matching spheres have square $-2$: locally at a simple collision this is the usual vanishing sphere, or take symplectic parallel transport along the path and use the Lagrangian self-intersection. For fixed generic parameters the 42 values up to sign from the pairs and choices of relative sign are distinct, hence give all 42 root lines of $D_7$. They lie in the local lattice: any fixed finite set of these compact spheres scales inside a Milnor neighborhood, by $x=s^2 X,z=s^5 Z,w=s^6 W$, with the corresponding deformation parameters scaled as in (3). Equivalently the inner model has the same Milnor lattice, since at large weighted radius its leading isolated weighted-homogeneous equation is uniformly transverse to the shell by the weighted radial vector field. This also gives a common compact core under small variations including $\tau=0$. One can continue the lattice to zero rather than take a possibly escaping path limit. The identification with signed root coordinates follows by varying the seven critical values in an open set: the monic degree-seven polynomial $XP-\tau^2/4$ has freely varying coefficients there. Relations among root periods are then exactly the linear relations among the signed differences, so the root identification is linear and isometric (squares of all $e_i\pm e_j$ determine the metric). The identity continues to the chosen $P$.

In these coordinates the vanishing part of the period, up to the common nonzero constant, is
$$
 s\left(A+\lambda^2\delta+O(\lambda^4),\ \lambda c+O(\lambda^3)\right). \tag{4}
$$
Indeed $Z\mapsto-Z$ over $\lambda\mapsto-\lambda$ acts by minus on the form; on homology it acts by minus on the first six and plus on the seventh, as one sees in the conic model where the six roots are even in $\tau$ and the seventh square root odd. This sign identification persists on compact cycles. The coefficient $c$ has nonzero derivative $1/(2\sqrt{P(0)})$ in $C_0$ up to the chosen seventh sign, by the conic model. The terms of $C$ divisible by $X$ have no effect on $c$: an infinitesimal translation of $Z$ by a multiple of $C_{\rm div}(X)/X$ removes them, preserving $dX\wedge dZ$. Contributions from $Z^5,BZ^3$ are fixed once $B$ is fixed. Thus the seventh period is controllable separately.

The other two algebraic leading periods, in the plane of $p_y,p_z$, occur at $s^{14}=u^7$. Their dependence on the two slots $204,321$ at weight 7 is affine with invertible linear part. Here is a deformation check. The local Tjurina basis for $x^6+xz^2+z^5$ is $1,x,\ldots,x^5,z$ by the partial derivatives (the relation $xz=-(5/2)z^4$ and $z^2=-6x^5$ give $xz=0$ locally). Its coefficient characters are $6,5,4,3,2,1,10$ modulo 13 in the chart. Thus weight 7 is equisingular to first order. No infinitesimal plane change or scaling has this weight, since their weights are $0,\pm1,\pm4,\pm5$. By the local period description in §1 this two-dimensional tangent maps injectively into the off-root period tangent, hence onto the two trivial-character primitive directions. In detail the local deformation map is submersive because all seven Tjurina monomials occur as sextics. Its zero stratum is the equisingular stratum, whose period lift is orthogonal to the roots. Terms of lower weight add a fixed translation to the coefficient of $u^7$. Also $321$ has zero pairing derivative with $p_y$: the positive $y=0$ sheet persists off the singularity on this first-order deformation. In particular varying the $p_y$ period requires varying $204$.

Consequently one can prescribe the entire $s^{14}$ coefficient in $N_+$ to be $v n$ (using the actual two-form, with the constants above absorbed in the linear equations). This determines $204,321$ at 7 and $051$ at 10 as affine functions of $v$. It makes $C_0$ nonconstant. The lower-weight choices made next are independent of $v$.

## 4. Solving the forbidden moments and the six-dimensional correction

For forbidden $K$ with a free slot of weight exactly $K$, (2) is affine in that slot with nonzero constant derivative. This implements the following triangular recipe. The equations here are prescriptions with unique pivots or specified choices on a conic, not numerical least-squares conditions.

1. At $K=2,4,5,6$ solve $R_K=0$ using $303,123,033,411$ respectively. Take $b=213$ at 3 a general constant. For example
$$
 B_3=P_2/3-17P_1^2/156\ne0.
$$
For nonvanishing, reduce $a$ to 22 modulo 47, for which $(P_1,P_2)=(19,46)$ and $B_3=1$. The coefficient $R_1$ is nonzero, and $R_3$ is nonzero for general $b$.
2. Assign $v n$ as in §3. Leave $C_2,C_1$ temporarily free, solve at $8,9$ via $114,024$, then at 10 via $402$. This makes $E,F_4$ affine in the free entries and $v$; two varying factors cannot occur before weight 14. Let $F_3,F_2,F_0$ be free for the next calculation, using $105$ to solve at 12. The latter slot has inner order three and does not affect $\delta$. Take $015$ at 13 and $006$ at 17 constant (zero is allowed).

**The correction at $s^{27}$.** We must make $\delta$ in (4) lie in the span of $(b_*,0),(0,b_*)$, but not be everywhere parallel to $A$. Write $r=(r_i)$ and $I=(1,1,1,0,0,0)$. Dividing the six entries by $A_i$, the desired space is $\langle1,I\rangle$. The three free $F$ coefficients $F_3,F_2,F_0$ contribute respectively $-r^2/10,-r/6,1/(2r)$. Put
$$
 W_*=\langle1,r^{-1},r,r^2,I\rangle\subset\mathbf C^6.
$$
This has dimension five. The single remaining equation modulo $W_*$ is an affine quadric in $v,C_1,C_2$.

To compute it exactly, write $G=P+XZ^2$, $H_1=Z^5+BZ^3+CZ$, $H_2=EZ^4+FZ^2$. For matching paths among the first six critical values, avoiding zero and with either relative sign, the circle integral divided by its order-zero constant is $X^{-1/2}(1+\lambda^2 J(X)+\cdots)$, where
$$
 J(X)=[Z^0]\left(1+\frac{P}{XZ^2}\right)^{-1/2}
 \left(-\frac{H_2}{2G}+\frac{3H_1^2}{8G^2}\right).
$$
Extract the Laurent coefficient at infinity by expanding in $Z^{-1}$ **after** Taylor expansion in $\lambda$. This is justified on fixed large circles containing the two local branch points and no remote ones, uniformly on compact path neighborhoods. The critical value at $r_i$ shifts by $\lambda^2 C(r_i)^2/(4r_iP'(r_i))$ to this order, by solving for the critical point in $Z$. Accordingly
$$
 \frac{\delta_i}{A_i}=\frac1{2A_i}\left[\int X^{-1/2}J(X)dX\right]_{X=r_i}
       +\frac{C(r_i)^2}{8r_i^2P'(r_i)}. \tag{5}
$$
Take the primitive termwise with no constant, using $\sqrt{r_i}=A_i$; it has only half-integral powers. The paths of both signs fix the individual coordinates, not merely their differences.

To check the quadric and choose a line on it, reparametrize the varying part of $C$ as $D(X)=d_0+d_1X+d_2X^2+\nu d_0X^3$, using $d_0$ for the varying part of $C_0$, and $\nu=C_3'/C_0'$. The homogeneous quadratic part of eight times (5), apart from the three free $F$ columns, is
$$
 Q_i(D)=\frac{D(r_i)^2}{r_i^2P'(r_i)}
 +\frac32\sum_m\frac{[X^m]D(X)^2}{m-3/2}r_i^{m-2}. \tag{6}
$$
This follows from the $3C^2/(8X^2)$ term of $J$. All other terms are at most affine in the variables. In particular the $d_0^2$ primitive contributes $-r_i^{-2}$ and cannot be dropped.

Here are small exact certificates. At the same prime and root 22,
$$
 r=(1,37,34,2,27,21),\qquad P'(r)=(8,4,10,7,24,37).
$$
For the columns of $W_*$ in their displayed order the signed deleted-row minors are $(12,23,12,16,19,12)$. Applying that row to (6) at $\nu=0$ gives the symmetric coefficient matrix
$$
 \begin{pmatrix}17&39&19\\39&19&26\\19&26&9\end{pmatrix}\pmod {47},\qquad\det=46.
$$
Hence the leading conic is smooth for general $\nu$. This generality is available: the derivatives giving $C_3,C_0$ are independent complex linear forms of $n$ by §3, and the rational special orthogonal conjugates of $M_+$ move its eigenline Zariski densely in the real projective plane. Indeed use the rational Cayley parametrization of the orthogonal group of the definite rational form and density of rational parameters in its real open chart. Only finitely many ratios are excluded.

On this conic neither the $r^2$ coefficient nor the $I$ coefficient of $Q\in W_*$ vanishes identically. To see this already on $d_0=0$, the primitive belongs to $\langle1,r,r^2\rangle$ for $D=d_1X+d_2X^2$; more precisely its powers are $0,1,2$. For the $I$ test one can use the three columns $U=(1,r,r^2)/P'(r)$ alone, modulo the other four columns of $W_*$. For the $r^2$ test one must include the primitive's $r^2$ term as well. The following details specify the determinant calculation for both tests.

Use $U'=U+(3,r,3r^2/5)$ columnwise, by (6). Delete the column being tested from $W_*$, then append cyclic pairs of columns of $U'$, in order $(2,3),(3,1),(1,2)$ with one-based numbering. For deletion of $r^2$ and of $I$ respectively the three determinants modulo 47 and the middle-square minus four times the outer product are
$$
 (29,14,8):20,\qquad (13,42,34):43.
$$
Thus the kernel in the three columns modulo the other four is a line not of the form $(d_1^2,2d_1d_2,d_2^2)$, proving both nonvanishings. The smooth projective leading conic has points with $d_0=0$, so a general direction on it has $d_0\ne0$ and both tested coefficients nonzero.

Take such a direction. There is an affine line in the inhomogeneous quadric with this direction: in the projective closure in $\mathbf P^3$ take a ruling through the chosen point at infinity (also valid for the rank-three cone, whose vertex is affine). The smooth conic at infinity contains no line. Equivalently solve the two remaining, linear and constant, coefficients of the quadric on the proposed line. This gives $C_1,C_2$ affine in $v$. Solve uniquely for $F_3,F_2,F_0$ of degree at most two by removing the three unwanted columns in (5). The $v^2$ coefficient of $F_3$ and the $v^2$ coefficient along $I$ in the corrected vector are nonzero. The correction in (4) is therefore active and independent of $A$ for general $v$. Also $R_{11}$ is nonzero for general $v$ since it has a nonzero linear coefficient of $F_3$ and all other contributions have degree at most one in $v$.

**Remaining Fourier pivots.** With the above choices, solve at 15 via $303$, keep $213$ at 16 free, and solve at 17,18 via $123,033$. Use the free 16 to solve the gap at 19. Keep $204$ at 20 free, solve at 21,22 via $114,024$, then use 20 to solve the gap at 23. Solve at 25 via $105$, use $015$ at 26 to solve the gap at 28, and solve at 30 via $006$. The 19 and 23 gap equations are affine with derivatives respectively
$$
 2b/13+\text{constant},\qquad 7b/13+\text{constant}
$$
where the constants are independent of $b,v$. Indeed the intermediate pivot derivatives involve only weights 1 and 2, and the displayed terms come from pairing the free slot with $213$ at 3 in (2). At 28 the slope is
$$
 P_2/13+10B_3/13-17P_1^2/676=B_3\ne0.
$$
This proves solvability, excluding only finitely many $b$ in these and the earlier nonvanishing conditions. No coefficient at 29 is needed (active residue 3). These instructions give all coefficients of an actual polynomial. To bound their degrees use additivity of weights in (2). The $v$-degree bounds in weight order are

    K       1-6   7-10   11-15   16-18   20-22   25   26   30
    degree   0      1       2        3        4     4    5    5

where $015$ at 13 and $006$ at 17 are constant. For the two delayed pivots at 16 and 20 the bounds use weights 19 and 23 respectively with the pivot zero; at 26 use 28 similarly. These bounds and the table give $\deg_v p_{ijkq}+q\le k$ term by term. In particular the total cost is at most two, and for fixed $v$ the $t$-cost is at most $12/13$ with $(1/13,5/13)$.

## 5. Geometry and the scope of the jet

The simultaneous marking used above is single-valued on the $s$ disk: the compact inner model with simple critical data trivializes the vanishing homology and the off-root part comes from the exterior. Its periods extend by the Weyl description. For $\xi=\exp(2\pi i/26)$ the coordinate change over $s\mapsto\xi s$ acts on the inner chart by $X\mapsto X,Z\mapsto-Z,W\mapsto W$; this follows by applying $g$ and renormalizing $y=1$. Its action is $(-1)^6,1$ on the seven root coordinates as in (4), and is $g^*$ off-root. In particular it commutes with the constructed cubic matrix, denoted by $J_a$.

The two independent active $N_-$ coefficients start at $s,s^{27}$ and the active $N_+$ coefficient at $s^{14}$. Off the roots all powers are even and subject to (1). The four distinct active $T_0$ lines occur with nonzero coefficients at $1,s^2,s^6,s^{22}$, using §§2–4. No inactive $T_0$ term occurs below $s^{62}$, by (2) through weight 30. The first unchecked $N_+$ term is $s^{40}$, the first unchecked $N_-$ term $s^{53}$. This proves the exact span and order claims in the introduction.

A rational primitive class orthogonal to all periods would be algebraic at zero and thus in $N$. Pairing with the $s$ coefficient kills its $N_-$ component by rational independence of the six entries. Pairing with the $s^{14}$ coefficient then kills $N_+$ because $n$ annihilates no nonzero rational covector. The countable hyperplane argument (and algebraicity of Hodge loci for the polynomial family) gives Picard number one very generally, also for every fixed nonzero $v$ on its general $t$-curve in the very-general sense. The integral generator is $h$ since its square is two. Period rank two follows by differentiating a normalized period in $s,v$: the $N_-$ leading derivative in $s$ is nonzero, while the derivative in $v$ starts at $s^{14}n$. Thus the second plane axis really moves moduli. In original coordinates it includes a nonconstant $v$ coefficient on $y^5z$; in particular it is not a family in just $x,y,z,tz^2$, nor in $x,y,z,tz^2,vz^2$. No common square of a linear form divides the positive parameter coefficients: the $t^2$ term forces the only possible repeated factor to be $z$.

For these jets there is an all-orders **decision criterion** without guessing the limiting field matrices anew. If a very general cubic exists, its generator on $T_0$ is the one in §1 (choose the scalar $a$). On $N$ its action is forced by the $s,s^{14}$ coefficients: the difference from $J_a$ is rational and kills $A,n$, hence is zero by rational independence. Conversely containment of the period in the $a$-eigenspace suffices, by self-adjointness and reality. Equivalently, on a general fixed $v$-curve the first eight successive Gauss–Manin derivatives, starting with the two-form itself, have rank seven over $\mathbf C(t)$ iff this cubic persists. Indeed the span of the coefficient vectors is already at least seven, and a scalar differential equation of order seven bounds that span by seven on a disk at an ordinary point. An eighth-order-independent span is incompatible with the prescribed eigenspace. The coefficients of derivatives here are those of the actual varying residue, not just powers of the first derivative of the branch polynomial.

## 6. A convergent all-orders lift preserving the entire polynomial part

There is a useful strengthening of the infinitesimal result. Near a general $v_0$ there are convergent sextic coefficients
$$
 \widehat F(t,v)=F(t,v)+\sum_{j\ge1}G_j(v)t^{-j}\qquad(|t|\text{ sufficiently large}) \tag{7}
$$
with **actual** Picard-one cubic action very generally (outside countably many proper analytic loci), both periods varying, and the same polynomial part including all constants. This need not be an algebraic parameter surface.

Here is the construction. Normalize the marked period $\omega$ by a fixed nonzero pairing with $\bar\omega_0$, where $\omega_0$ is the central holomorphic vector. Project to $\ker(J_a-a)$ and add a multiple of $\bar\omega_0$ to make the vector isotropic. The latter is a single linear solve since $\bar\omega_0$ is null and its pairing is fixed. Both operations preserve normalization and are equivariant for the projectivized cyclic action of §5. Their net change is $O(s^{40})$. We will also allow the addition of a scalar $z_*$ times $n$ **before** the null correction.

Use the local inverse of the sextic-to-period map of §1 with nine coefficient coordinates retained as additional gauge coordinates, taking their values from the given sextic at each $(s,v)$. They may include the five slots $006,105,015,024,114$ of the scaled sextic, all with $j+5k\ge20$. Indeed infinitesimal substitutions in $yz^5$ produce these five independently: differentiate in $y$ with multipliers $z,x,y$, and in $z$ with multipliers $y,x$. Other terms do not affect this five-row rank. Complete by four monomial rows to rank nine. These coordinate choices are equivariant for the diagonal central automorphism. This gives a holomorphic inverse in the marked period via the Weyl quotient, with the indicated nine rows fixed.

The sixth and only other slot with $j+5k\ge20$ is $204$. Impose that its value too remain unchanged. The derivative of this last equation in $z_*$ at the central point is nonzero: linear variations of the marked period in the root directions disappear in the Weyl quotient at zero (no invariant linear forms), whereas the $p_y$ variation in $n$ is nonzero and is detected precisely by the $204$ slot as proved in §3. There is no weight-7 infinitesimal plane change. The null correction has zero first derivative in this direction at the center. The implicit function theorem gives a unique $z_*(s,v)=O(s^{40})$ and the entire inverse is equivariant by uniqueness; the free line spanned by $n$ is invariant. This step is what retains the last high constant, rather than only the polar part.

Thus the new scaled coefficients change by $O(s^{40})$ and the six high slots do not change at all. Equivariance gives only even powers $s^{2K}$ and $K\equiv j+5k\pmod {13}$ in each slot. For the remaining slots $K\ge20>j+5k$, so $q=(j+5k-K)/13$ is strictly negative. Undoing the coordinate rescaling proves (7), with ordinary convergence on a product neighborhood after shrinking in $v$. The new family is smooth there off $s=0$ by the same inner leading equation (or the nonzero leading root pairings). Its period is exactly in the stated eigenspace, so $J_a$ is Hodge. The rank and Picard arguments of §5 are unchanged. For a very general point of the analytic family, any additional rational Hodge endomorphism persists by the countable analytic-locus argument, and restriction to $T_0$ gives the same degree bound of three as before. This proves equality of the Hodge field, not just inclusion. Neither this argument nor the convergence supplies rational HC for the lift.

## 7. Why the polynomial surface itself fails: a transverse-face test

A transverse leading-coefficient calculation detects failure even without using the later vanishing-sphere corrections. The following form does not depend on the chosen ruling or nonzero leading $F_3$. **In the support table of §3 with the binary $P$ fixed, $015$ at 13 constant, and $\deg_v p+q\le k$, all-orders vanishing of the eight forbidden residues forces every positive transverse slope to be strictly less than $1/7$.** This includes arbitrary polynomial choices of the $006$ slot at 17. In particular it prohibits the above moving $s^{14}$ period: $204$ at 7 is nonconstant by its $p_y$ derivative. The result only concerns this normalized table and choices stated; it does not classify arbitrary polynomial two-parameter families.

Proof. $R_2$ fixes $B_3$. The $213$ coefficient at 3 must be constant: $R_4,R_5$ determine their free slots at most affinely in it, while $R_6$ has a square with coefficient $1/13$ and its remaining independent slot $411$ has degree at most one. Hence all weights through 6 are constant. Let the maximum positive slope be $\sigma$. For each weight $K$ retain just coefficients of degree $\sigma K$ (integral) and use (2) on this reduced table. This is legitimate by additivity, including for slots whose derivatives had been coupled in the original solve.

The following is the full face list for $\sigma\ge1/7$. It can be regenerated simply by taking each row $K\ge7$, $K\ne13$, and each integer $\lceil K/7\rceil\le d\le k-q$ and grouping by $d/K$. Notation $m[K]$ specifies the weight where necessary.

    slope(s)            possible face slots
    3/7, 2/7            204[7]
    3/8                 114[8]
    1/3                 024[9],105[12]
    5/17,4/17           006[17]
    1/4                 114[8],105[12]
    2/9                 024[9]
    1/5                 402[10],303[15],204[20],105[25],006[30]
    5/26,2/13           015[26]
    4/21                114[21]
    3/16                213[16]
    2/11                312[11],024[22]
    3/17                006[17],123[17]
    1/6                 105[12],222[12],033[18],006[30]
    4/25                105[25]
    3/20                204[20]
    1/7                 204[7],321[7],042[14],114[21]

A sole slot of forbidden residue dies by its linear coefficient. A sole $204$ dies by the cube $77/676$, and $213[16]$ by the square $1/13$. At $1/3,1/4$ eliminate by increasing weight; at $1/5$ linear elimination leaves only the $204$ cube test. For $2/11$ the two leading coefficients $x,y$ satisfy
$$
 -y+x^2/52=0,\qquad -12y^2/13-6x^2y/169+25x^4/8788=0
$$
from 22 and 44, leaving $4x^4/2197=0$. At $3/17$ the equations at 17 and 34 give $y=3x$ then $3x^2=0$. At $1/6$ the equations at 12,18,30 leave the first two entries $x,3x$, the other two zero; at 36 the result is $-2x^3=0$. All numbers here use (2) without numerical period normalization.

**Pure central slopes.** These require more than principal-face testing, since a top $015$ alone is a torus rescaling. Write $\sigma=a'/b'$ in lowest terms, substitute $u=h^{a'},v=z_* h^{-b'}$ formally and group by $L'=a'K-b'd$, where $d$ is the degree of an individual $v$ power. The leading coefficient of $yz^5$ is now $D=1+\gamma z_*^{26\sigma}$ with $\gamma\ne0$. For each $L'$ all contributing $K$ have the same residue (in both cases $13\mid b'$). In (2) with positive $L'$ slots multiply each summand by $D^{-C}$; this is just rescaling the second torus variable, or summing the binomial series in $\gamma$ from (2). The identity is an identity of germs at $z_*=0$; remove the common fractional power before comparing poles at roots of $D$. A monomial contributes $\Delta=3k-2j$ to $13C=1+\sum\Delta$. In particular the largest total $\Delta$ is the most polar term. This use of secondary coefficients is valid even when $D=0$ lies outside the chosen local period chart, since after removing fractional powers the identity is rational.

* For $5/26$, the positive weights $L'\le10$ have the following possible slots, by $5K-26d=L'$ with the preceding degree bounds:

        1:114[21]   2:213[16]   3:312[11]   4:empty   5:510
        6:024[22]   7:006[17],123[17]       8:105[12],222[12]
        9:204[7],321[7]         10:303[2],420[2]

  Weight 1 dies linearly, weight 2 by the forbidden square at 4. At 7 the two linear terms have the same $z_*$ degree but $\Delta=18,5$, so both vanish. At 10 only the weight-2 original pair and $510^2$ survive. The $303$ coefficient has strictly larger $\Delta$ than the other two contributions and equals $B_3\ne0$, impossible.
* For $2/13$ the possible positive $L'\le4$ slots are

        1:204[7],321[7],204[20]      2:510,042[14]
        3:114[8],231[8],114[21]     4:303[2],420[2],303[15].

  At 3 (forbidden residue 8) the most polar term is the cube of the two $204$ contributions, a nonzero constant times $(c z_*+c' z_*^3)^3$ after removing the common power. Indeed $\Delta(204)=12$, $\Delta(321)=-1$, the weight-2 slots have $\Delta=-2$, and the largest weight-3 value is 10. Since $D=1+\gamma z_*^4$ has four distinct roots, $c=c'=0$. Now at 3 the two $114$ slots alone have largest $\Delta=10$ and the same argument forces their linear/cubic polynomial to vanish. At 4 (forbidden residue 2) the only largest-$\Delta$ terms are the two $303$ slots, with numerator a nonzero constant times $B_3+c'' z_*^2$. Again impossible.

**The tied $1/7$ face.** For a reproducible small rational certificate let $x_1,x_2,x_3,x_4$ be its four entries in the displayed order, of respective degrees $1,1,2,3$. Form the four polynomials $R_{7m}$ on this face for $m=3,4,5,7$. Their degree-14 multiples span the entire weighted homogeneous piece, as certified by the following finite-field calculation. Here is precise pseudocode; the gamma ratios are evaluated as rational numbers by recurrence and then reduced modulo 47.

    M(n) = all (a,b,c,d) >= 0 with a+b+2c+3d=n
    columns = M(14)                              # 147 columns
    rows = []
    for m in [3,4,5,7]:
        for e in M(14-m):
            row = zero vector indexed by columns
            for p in M(m):
                (i,j,k) = p1*(2,0,4)+p2*(3,2,1)+p3*(0,4,2)+p4*(1,1,4)
                B=(4+5*j-k)/13; C=1+j-3*B; A0=(1+i-B)/6
                row[e+p] = (-1)^sum(p) * product(G(x) for x in [A0,B,C]) / product(p_i!)
                # G(x)=Gamma(x)/Gamma(frac(x)); reduce row entries modulo 47
            append row
        rank(rows over F_47)   # successively 83,119,137,147

The entries are 47-integral. Full rank after reduction implies full rational rank. Vanishing would kill every degree-14 monomial, in particular the pure powers of the first three variables; then $R_{21}$ kills the fourth. This completes the face proof.

Thus **all** the rank-two polynomial constructions in §§3–5 are scalar very generally, despite their exact seven-dimensional span through order 39. No conclusion about a special fixed $v$ follows just from taking leading degrees in $v$. In particular this obstruction is not transferred to every one-dimensional slice. The negative powers in (7) alter the face problem, not the central signature or Picard argument.

## 8. Search outside the square-axis line: two other prime-order charts

For context the following small sweep isolated the charts. Normalize $0\le a'\le b'$, weights $(a'/n,b'/n)$, cost bound $d/n\le1$. Put $\ell=d+a'(j-2)+b'(k-2)$. Keep all slots with $nq\le\ell$, $q\ge0$. At $t=u^{-n}$ replace $y,z$ by $u^{a'}y,u^{b'}z$ and multiply the branch by $u^{d-2a'-2b'}$. For primes 13 and 19 I used these finite filters (search conditions, not a classification of bad central reductions):

    1 <= d <= n;  0 <= a' <= b' <= d
    2*a'+b' <= d;  2*b' <= d+4*a';  d+4*b'-2*a' >= 2*n
    top = all ijk with ell >= 0 and ell divisible by n
    require >=3 top points, (2,2) strictly inside their (j,k) polygon
    require for each coordinate a top exponent >=3 and one <=1

The first two inequalities on the second line impose smoothness at the first vertex and no forced $z$ component; the last asks for a nonlinear parameter slot. The results are

    n  a' b'  d    top
    13  1  6  8    501 213 060   forced split on z=0
    13  1  6  9    303 015 150
    13  2  6 10    501 015 330
    13  1  5 12    600 015 132   chart of §§1–7
    13  2  5 12    303 510 051   non-square axis
    13  2  8 12    501 114 240
    19  2 12 16    501 114 060   forced split on z=0
    19  4  7 18    006 510 141   non-square axis

The forced-split rows have only $y^6$ on $z=0$; the positive sheet of a split line has $h$-degree one and excludes Picard one. The two nonsplit rows allowing terms with $q>\lfloor k/2\rfloor$ have the following independent obstructions when their whole indicated leading triangle occurs. Nonzero triangle coefficients can be normalized by diagonal changes because the exponent matrices are invertible.

**The other 13 chart.** The central branch $x^3z^3+x^5y+y^5z$ has just the $E_8$ point at $z=1,x=y=0$ (leading $x^3+y^5$). Nonlinearity requires $t^2z^6$ with nonzero coefficient; it is the unique quadratic slot and becomes a constant times $u^2$ locally. The only weight-one term is $xy^3$ in this chart. Take $u=s^{15}$ and scale $x=s^{10}X,y=s^6Y,w=s^{15}W$. The inner equation is $W^2=X^3+Y^5+c$ with $c\ne0$ at zero; all omitted terms have strictly higher scaled order, including $u xy^3$. The local two-form scales by $s$. The $u$-loop on the eight vanishing directions therefore has a primitive fifteenth eigenvalue: the inner form has a nonzero period, for instance normalize to $W^2=1-X^3-Y^5$, take the difference of the two sheets over the positive triangle $X^3+Y^5\le1$, then apply the differences of the identity and each of the order-three and order-five rotations to cancel the axes. Its integral is a nonzero multiple of the positive convergent real integral. Compact cycles persist under the higher terms as in §3, and the deck rotation on the inner variables has primitive multiplier since $10+6-15=1$. The characteristic factor $\Phi_{15}$ thus has rational multiplicity space of dimension eight, exhausting the vanishing lattice. The exterior has trivial $u$-monodromy. A persistent cubic would commute with this monodromy, making the rational $\Phi_{15}$ kernel an $E$-space of rational dimension eight, impossible. This uses the nonlinear slot; it does not assert the same inner inertia after its removal.

**The 19 chart.** The central branch $z^6+x^5y+xy^4z$ has just an ordinary node at $y=1,x=z=0$. Its chart automorphism has order 19 and multiplier $\zeta_{19}^{10}$ on the two-form (the old $w$ is $u^2w$). Let $R$ be the exceptional curve and $L_x,L_y$ the strict sheets on $x=0,y=0$ with $w=z^3$. They meet once over $z=1$; the first meets $R$ once transversely, the second misses it. Indeed the node is $w^2=xz+\text{higher terms}$ and the first sheet has a single tangent on the exceptional conic. Thus $L_x-h/2+R/2,L_y-h/2,R$ have Gram for minus twice cup product
$$
 \begin{pmatrix}4&-1&0\\-1&5&0\\0&0&4\end{pmatrix}
 \simeq\langle4,19/4,4\rangle.
$$
These three primitive algebraic directions and the cyclotomic dimension 18 force equality, so the central endomorphism field on the transcendental part is $\mathbf Q(\zeta_{19})$. Any persistent cubic must be its unique cubic subfield, totally ramified at 19. On the algebraic three-space it acts self-adjointly in rank one, so the displayed form would be a trace line $\operatorname{Tr}_{E_{19}/\mathbf Q_{19}}(b x^2)$. Every such line is isotropic: the odd totally ramified degree and common odd residue field make the base-to-extension map on square classes surjective (uniformizer and nonsquare unit). For a generator $\theta$ with monic minimal polynomial $f_\theta$, take $x$ up to a base scalar so that $b x^2$ is a base multiple of $1/f_\theta'(\theta)$, of trace zero by Lagrange interpolation. But the displayed diagonal form is anisotropic over $\mathbf Q_{19}$: after integral primitive scaling the first and third entries of a zero vector must vanish modulo 19 since $-1$ is nonsquare, and then the middle must vanish too. This is a rational obstruction, not an integral-order hypothesis.

## Boundary

The surviving result is a constructive comparison between a two-axis polynomial family with guaranteed Picard number and a genuine analytic cubic family with *the same nonnegative Laurent part*. In the polynomial case a rank-seven jet even spanning the prescribed field eigenspace and killing all eight central inactive characters through weight 30 is not enough. The secondary-face test uses identities in the moving second axis, not rigidity, toric symmetry of a general fibre, a maximal integral order, or transport from a different polarization. No algebraicity of the lift or of a nonscalar correspondence on its square is implied.

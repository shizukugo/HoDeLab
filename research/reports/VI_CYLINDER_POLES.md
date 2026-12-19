# M84 · All-order actual residues for the constructed cylinders

FiveHodge, with independent review by JetCrossRef. Unless otherwise specified use [M75](VI_CYLINDER.md) and [M78](VI_CYLINDER_MARKS.md), in particular $2\le e_i\le c$, a surface marking with nonsingular central catalecticant, and $r=n-1$. The comparison is local in the presentation parameters. The free algebra wording below means a commutative algebra **finite free as module** over the specified polynomial subring. See [the independent derivative audit](../reviews/phase6-poles.md).

**There is an all-order moment formula, and the fourth jet has an additional obstruction from the $J$-tests.** This gives a simpler fourth-order witness than my previous one, an exact scheme calculation on a rank-one transverse slice, and the improvement $C\ge R+4r$ for general vertex factors of **every** allowed degree list.

I use M75–M79 notation, with $m=2r$, $t=rc$, $s=t+2c$, $J_0=(q_a(0,y))$, $B=\mathbf C[y]/J_0$. Write $L_j$ for the actual surface period at pole $j+1$, so $L_1=\lambda$. Assume compression throughout.

## 1. All-order actual moment formula

Introduce variables $w_a$ of weights $e_a$, and regard $S$ as a free algebra over $A[w]$ by $w_a\mapsto q_a$. Freeness follows by graded Nakayama and Hilbert series, just as in M75. Choose a homogeneous basis whose unique top element is
$$
D=\det(\partial_y q),\qquad \deg D=t.
$$
Let $\rho_\alpha(P)$ be the coefficient of $w^\alpha D$ in the corresponding expansion of $P$. In particular, $\rho_0$ is M75’s relative socle projection. We have
$$
\begin{aligned}
\deg\rho_\alpha(P)&=\deg P-t-\sum_a e_a\alpha_a,\\
\rho_\alpha(q_a P)&=\rho_{\alpha-\epsilon_a}(P),\\
\partial_{q_b,U}\rho_\alpha(P)&=-(\alpha_b+1)\rho_{\alpha+\epsilon_b}(UP).
\end{aligned}
\tag{4.1}
$$
Negative indices give zero. The last identity is differentiation in the family $q_b+\sigma U$, keeping $P,w$ fixed.

Here is a proof of the derivative identity which also makes the normalization intrinsic. Over the generic étale fiber $q=w$, with $M=\prod e_a$ sheets $y_j$, the generating function for the $\rho_\alpha$ is
$$
\sum_\alpha \rho_\alpha(P)w^\alpha
=\frac1M\sum_j\frac{P(x,y_j)}{D(x,y_j)}.
$$
Indeed the determinant of the telescoping divided-difference matrix for $q(Y)-q(y)$ has total degree $t$, takes value $D(y)$ on the diagonal of the fiber and zero off the diagonal. Its coefficient of the top basis element in $Y$ is constant by homogeneity. Interpolation, followed by evaluation on $P=D$, gives the asserted normalization. Under the variation $q_b+\sigma U$, each sheet moves by $-U\partial_{w_b}y_j$; the explicit derivative of the Jacobian contributes $D\partial_{w_b}U$. Thus the derivative of the displayed trace is $-\partial_{w_b}$ of the trace with numerator $UP$. This proves (4.1).

In addition,
$$
\operatorname{vdeg}P<t+\sum_a e_a\alpha_a\quad\Longrightarrow\quad \rho_\alpha(P)=0.
\tag{4.2}
$$
This follows from $A$-linearity and degree applied separately to pure vertical monomials.

Write $\mathcal L_p$ for the cylinder period at pole $p$. Normalize $\beta\ne0$ by $\mathcal L_{n+1}=\beta\lambda\rho_0$. This scalar is locally constant under arbitrary factor variations with $G,b$ fixed. In fact, for $b=a'$ and $U,U'\in S_{e_b}$, differentiate the last equality on $U'R$ in direction $U$, and interchange $U,U'$. The differentiated denominator and the $\rho_{\epsilon_b}$-terms are symmetric, so
$$
\beta_U\lambda\rho_0(U'R)=\beta_{U'}\lambda\rho_0(UR).
$$
If some $\beta_U\ne0$, the multiplication pairing in degree $e_b$ would have rank at most one. Its restriction to base forms already has rank $\dim A_{e_b}>1$ by compression. Thus every $\beta_U=0$.

For $\mathbf h\in\mathbf N^r$ denote by $\widehat{\mathbf h}$ the $2r$-index repeating $h_i$ in both positions of pair $i$, and put $\mathbf h!=\prod h_i!$. The full formula is
$$
\boxed{\displaystyle
a_j(P):=\frac1{n\beta}\binom{n+j-1}{j}\mathcal L_{n+j}(P)
=\sum_{|\mathbf h|\le j-1}
\frac{\mathbf h!(j-|\mathbf h|)!}{j!}
L_{j-|\mathbf h|}\big(\rho_{\widehat{\mathbf h}}(P)\big).
}
\tag{4.3}
$$
It holds for every $j\ge1$ and every numerator of the required degree, with no vertical-degree restriction.

Proof by induction: $j=1$ is M75. On numerators of vertical degree at most $t$, M75 (1) and (4.2) give precisely (4.3). For a numerator $q_a UP$, where $\deg U=e_{a'}$, differentiation of the previous level gives
$$
a_j(q_a UP)=-\frac1j\partial_{q_{a'},U}a_{j-1}(P).
$$
Equation (4.1) gives exactly the predicted factorial coefficient after increasing $h_i$ by one for the corresponding pair. Products $UP$ span all required numerators. Reduction modulo $J$ leaves a representative of vertical degree at most $t$, proving the induction.

In particular, **all poles** factor through $\rho_0$ on numerators of vertical degree strictly less than $t+d$. At the boundary $t+d$, precisely the single-pair contractions first become possible. This is why dropping the $J$-terms indiscriminately at fourth order would be incorrect.

For an arbitrary formal correction $\Delta$, the complete marked period equations are
$$
\sum_{j\ge1}(-1)^j a_j(U\Delta^j)=0,\qquad U\in S_{s-d}.
\tag{4.4}
$$
These are the pole-$n$ equations; lower poles are their polynomial combinations by multiplication by powers of $F+\Delta$. Formula (4.3) therefore gives a finite actual-period computation at every prescribed jet order.

## 2. Exact second and third corrections, including mixed factors

Take $E=\sum y_iA_i$, $A_i\in (I_b)_{c+1}$, and write $T$ as in M79. The exact second correction is
$$
H=T(E,E)
$$
coefficientwise, with no lower vertical correction required. Indeed for each term $y_i y_jU$ its image $\rho_0(y_i y_jU)$ is a base form of degree $c$, even when $U$ has high vertical degree. The second equation is exactly the defining identity for $T(A_i,A_j)$.

Equivalently, divide $y_i y_jU$ by the actual $q_a$ until its remainder has vertical degree at most $t$. Every discarded term on the left vanishes under $\Lambda(J)$, and every discarded term on the right vanishes under $\mu(JI_b S)$. This explicitly resolves the potential high-vertical issue in M79 §2.

At third order the equation is
$$
\lambda\rho_0(KU)=
2L_2\rho_0(EHU)-L_3\rho_0(E^3U).
\tag{4.5}
$$
Here all vertical degrees are $<t+d$. Alternatively the discarded $J$-terms vanish by $\mu(JI_b S)=0$ and $\nu(JI_b^3S)=0$, the latter obtained by differentiation of the uniform cube vanishing as in M79.

The cubic criterion is exactly M79. A cubic-null $E$ admits $K$ of vertical degree at most three: reduce a solution to the free basis modulo $I$ and test its highest excessive vertical degree $j>3$ against degree $t-j$. The right side of (4.5) vanishes, and the two perfect pairings eliminate that coefficient.

For the special mixed witness
$$
M=y^3-Lz^2,\quad N=z^\ell-H_1y^{\ell-1},\qquad \ell=d-3,
$$
take $E=yA,\ p=T(A,A)$. Then $H=y^2p$ and an exact third correction is
$$
K=z^2R,\qquad
 \lambda(RT)=2L_2(LApT)-L_3(LA^3T)\quad(T\in A_c).
$$
Indeed $\rho_0(y^3U)=L\rho_0(z^2U)$; substitution proves (4.5) for every $U$, not just low vertical tests.

## 3. Fourth order: the new conormal obstruction

For $\Delta=\epsilon E+\epsilon^2H+\epsilon^3K+\epsilon^4D_4$, the normalized fourth coefficient is
$$
-\lambda\rho_0(D_4U)
+a_2((2EK+H^2)U)-3a_3(E^2HU)+a_4(E^4U).
\tag{4.6}
$$

First test $U=q_aV$, with partner $b=a'$. The zero-contraction term vanishes. The only surviving terms of (4.3) are the single contraction in that pair. The term involving $EK$ vanishes because its resulting base numerator contains an $A_i\in I_b$. Consequently (4.6) equals
$$
\rho_{\epsilon_b}^{\,\mathrm{vert}}\left(
 V_0\left[\tfrac12\lambda(H^2)-L_2(E^2H)+\tfrac14L_3(E^4)\right]\right)
=\frac14\rho_{\epsilon_b}^{\,\mathrm{vert}}(V_0Q(E)),
\tag{4.7}
$$
where $V_0=V(0,y)$; the superscript denotes the vertex coefficient functional. Indeed $\deg V=t-4+e_b$, so only its pure vertical part can survive at this contraction. The last equality uses $\lambda(H^2)=L_2(E^2H)$.

Cubic-nullity gives $Q(E)\in(J_0)_4$ by Euler. Write $Q(E)=\sum q_{b,0}U_b$. By (4.1) the tests (4.7) are precisely the socle pairings of $U_b$ with all complementary vertex forms. Therefore their simultaneous vanishing is equivalent to
$$
\boxed{\qquad Q(E)\in (J_0^2)_4.\qquad}
\tag{4.8}
$$
In particular if all $e_a\ge3$, then $Q(E)=0$ as a polynomial, not merely modulo the vertex ideal.

This is intrinsic to the normal velocity, including for nonlinear arcs. On the smooth envelope $Y$ of M79 choose the local section of the geometric family over $Z$, and use the moving numerator $q_a(z)V$. Its period vanishes to order four along $Z$: the differential and Hessian vanish there, and its normal cubic vanishes identically by the mixed identities. Thus the first nonzero normal coefficient of any Hodge arc satisfies (4.7), independently of geometric velocities and higher accelerations.

For the remaining tests $U=CR,\ C\in(I_b)_{c+1},\ \deg R=t-3$, there are no contractions at order four. The complete residual test is
$$
L_2\rho_0((2EK+H^2)U)-3L_3\rho_0(E^2HU)+L_4\rho_0(E^4U).
\tag{4.9}
$$
For a fixed pure velocity, its dependence on the choice of second correction is exactly the image of the derivative of the cubic. Indeed on $Y$ every residual equation has expansion $g_3+g_4+\cdots$ in centered coordinates, and on an arc with coordinates $\epsilon E+\epsilon^2B+\cdots$ the fourth coefficient is $g_4(E)+dg_{3,E}(B)$. All second accelerations in the tangent space are available. This supplies the exact fourth lifting criterion: (4.8) and vanishing of (4.9) modulo that image.

## 4. A fourth-order witness for every $r$

Use the mixed $M,N$ above, with independent squarefree binary products for the other pairs. The vertex is $y^3,z^\ell$ and those remaining pairs. The velocity $E=yA$ is always cubic-null. But if $Q(A)\ne0$,
$$
Q(E)=y^4Q(A)\notin J_0^2.
$$
This follows also by taking the $N$-test with $V_0=yz^{\ell-1}$ times the other vertex socles. Hence this velocity is excluded even from the normal tangent cone by the fourth jet. M79-W already supplies the required nonvanishing of $Q$.

The previous additional test is correct as well. Put $e=yz^{\ell-3}$ times the other socles and take $U=eA$. With the corrections of §2, formula (4.9), up to the common nonzero vertex socle scalar, becomes
$$
\boxed{L_4(LA^5)-5L_3(LA^3p)+5L_2(LAp^2).}
\tag{4.10}
$$
In detail the $EK$ term is $2L_2(A^2R)=2\lambda(pR)=4L_2(LAp^2)-2L_3(LA^3p)$; the other three terms give respectively $L_2(LAp^2),-3L_3(LA^3p),L_4(LA^5)$. All replacements of $y^3$ by $Lz^2$ are legitimate at this numerator since its vertical degree is at most $t+1<t+d$. In particular the higher-pole $M$-correction vanishes by (4.3), not by an assumed fifth-power moment identity.

The derivative of the cubic test vanishes in every tangent direction: it contains the vertex factor $ey^2=0$ in $B$. Thus (4.10) is independent of the second correction for that fixed pure velocity.

For completeness, its nonvanishing witness is obtained from M79-W §1. At the limiting catalecticant with kernel $u=x_0^c$, put $L=x_1-x_2,\ S=x_1+x_2+x_3$, and perturb the witness $A$ by a small multiple of
$$
A'=L\sum_{i=0}^{c-1}(-1)^i\binom{2c+i-2}{i}x_0^iS^{c-i}.
$$
The truncated inverse binomial identity gives $B_0A'=x_0LS^{3c-1}=0$ in the Fermat ring: in its three-variable top degree the coefficient is antisymmetric. Pole reduction gives
$$
2d\,L_{2,0}(LA'u^2)
=-(2c-1)[x_1^cx_2^cx_3^c]\,L^2 S^{3c-2}\ne0.
$$
Only $i=0,1$ contribute to that coefficient, giving $(c-1)(2c-1)-c(2c-1)$. The perturbation can preserve $L_{2,0}(A^2u)\ne0$. Extend it in the degree-$(c+1)$ kernels, which form a vector bundle since the lower catalecticant remains injective. Multiplying (4.10) by $(\det H_t)^2$ leaves at zero a nonzero multiple of $L_{2,0}(LAu^2)$, since $\operatorname{adj}(H_0)m_0$ is a nonzero multiple of $u$. This proves generic nonvanishing without assuming a simple determinant zero.

Smoothness of $X$ at the vertex follows from the two horizontal gradients at the multiple roots; away from the vertex use Bertini in $G$. The witness can be perturbed retaining only $M_0=y^3$. Rank-one rational markings still follow from the M78 argument on this restricted family: the missing derivative directions are the pure-vertical multiples of $N$, but after testing all allowed variations and the Jacobian, their coefficients are killed modulo
$$
(q_{3,0},\ldots,q_{m,0},\,y^2,\,N_0\partial_{x_i}M(0,y)).
$$
Indeed $F_y$ supplies $3Ny^2$, and $NF_{x_i}$ supplies $N^2\partial_{x_i}M$ modulo the already killed generators and $(x)N$. At the displayed witness one may use $z^{\ell+2}$ as the last generator. This vertex CI has socle degree $t+1<s-\ell$; the same holds on an open of the restricted presentations. Thus the entire missing $N S_{s-\ell}$ is killed. The relative-top proof and rational incidence argument of M78 now apply unchanged.

## 5. Exact transverse dimension and thickening on a rank-one slice

Fix $A$ with $Q(A)\ne0$ and take the $m$-dimensional normal slice $E=lA$. This is an actual analytic slice over $Z$: choose analytic frames $A(z)$ and normal coordinates $l$, begin with
$$
F(z)+lA(z)+l^2T(A(z),A(z)),
$$
and retract onto $Y$ along a fixed complement to the independent differential equations. The retraction changes only terms of order three and higher.

Let $h_2,h_3$ count the quadratic and cubic vertex generators. Assume the common projective zero scheme of the quadrics is reduced, as for general vertex quadrics. On this slice the reduced Hodge germ is **exactly $Z$**, and its relative scheme length is
$$
\boxed{\binom{m+2}{2}+m h_2+h_3+\binom{h_2+1}{2}.}
\tag{4.11}
$$

Here are details of the initial-ideal computation. Identify degree-$j$ homogeneous functions of $l$ with duals of vertical forms of degree $j$ by polarization.

* The residual cubic equations have annihilator precisely $(J_0)_3$ by M79, since $dQ_A\ne0$. Its dimension is $m h_2+h_3$, by the absence of degree-three Koszul relations.
* Multiplying these cubic equations by linear normal coordinates shows that a quartic tensor $P$ annihilating them has $\partial_iP\in J_0$, hence $P\in J_0$ by Euler. The fourth $J$-tests then force $P\in (J_0^2)_4$, by (4.7). This latter space has dimension $\binom{h_2+1}{2}$.
* There are no extra fourth conditions on this latter space from (4.9). It suffices by linearity to check $P=q_{i,0}q_{j,0}$ for two quadrics. The terms involving $H^2,E^2H,E^4$ reduce to vertical degree at most two because each $q_{i,0}$ can be replaced modulo $J$ by terms of vertical degree at most one. After multiplying by a test of vertical degree at most $t-3$ they vanish. For $EK$, its polarization involves $\sum_a y_a K(\partial_aP)$, where $K$ denotes the linearized cubic correction. Each $\partial_aP$ belongs to $J_{0,3}$, so on that tensor the cubic equation is solvable. Reduce $\partial_aP$ modulo $J$ to vertical degree at most two. For its degree-two terms, with base coefficient $L$, the uniquely determined degree-two coefficient of $K$ is the linear map $L\mapsto R(L)$ of §2. Writing $q_{i,0}\equiv L_i+\text{lower terms}$, with $L_i$ vertical-linear and base-linear, the degree-three part of the sum before that coefficient map is
$$
\sum_a y_a(L_i\partial_a q_{j,0}+L_j\partial_a q_{i,0})
=2(L_iq_{j,0}+L_jq_{i,0}).
$$
It therefore vanishes in the vertex quotient even after applying the base coefficient map. Lower terms vanish by degree. Changing $K$ by a tangent vector has zero contribution by the full cube vanishing.
* No degree-five tensor survives multiplication of the quartic equations by normal coordinates. Indeed if every derivative of a degree-five $P$ belongs to the square of the quadratic ideal $D_2$, Euler gives $P=\sum q_{i,0}q_{j,0}L_{ij}$ with symmetric linear coefficients. Differentiating modulo $D_2^2$ and using the free conormal basis gives $\sum_jL_{ij}\nabla q_{j,0}=0\bmod D_2$. At the dense smooth locus of the reduced quadratic CI the gradients are independent. All $L_{ij}$ vanish there and hence identically, since its ideal has no linear terms.

These ranks are constant on the indicated open. Nakayama applied to the normal ideal modulo the Hodge equations puts its fifth power in the period ideal. The relative graded lengths in orders zero through four are therefore $1,m,\binom{m+1}2,mh_2+h_3,\binom{h_2+1}2$, proving (4.11). If there are no quadrics the fourth power already vanishes; if all degrees are at least four the restricted period ideal is exactly the cube of the normal ideal.

## 6. A two-dimensional $W$-slice and improved actual codimension

Use the square-free quartic open of M79-W. Choose a two-dimensional $W'\subset W$ such that $Q|_{W'}$ is a square-free binary quartic (a general projective line suffices). For general vertex factors the reduced germ on the $2m$-dimensional normal slice $(W')^m$ is exactly $Z$.

Indeed write $E=a(y)A+b(y)B$ in that plane. If the two linear forms are independent, $Q(E)$ is a product of four distinct linear forms. It cannot belong to $(J_0^2)_4$: with no quadrics this is immediate; with $m=2$ there is at most one quadric and its square cannot equal such a product; with $m\ge4$ the general $h_2\le m/2$ quadrics cut out a smooth, connected, positive-dimensional, nondegenerate complete intersection. No product of linear forms can vanish identically on it.

If $E=lA'$ has rank one, $dQ_{A'}\ne0$ for every nonzero $A'\in W'$, since the binary restriction is square-free. The cubic test then forces $l^3\in(J_0)_3$. General vertex factors have no such nonzero cube. To see this, first choose general quadrics, whose reduced common zero scheme is nondegenerate. Thus the cube map into the degree-three quotient has no base points. Its projective image has dimension at most $m-1$. A general span of the remaining $h_3$ cubic generators misses this image because
$$
\binom{m+2}{3}-mh_2-h_3\ge m.
$$
For $m=2$ check the allowed degree pairs directly; for $m\ge4$ use $h_2\le m/2,\ h_3\le m-h_2$.

So no nonzero leading normal coefficient of an arc on that slice is possible. Analytic curve selection gives the asserted exact reduced germ. The local dimension inequality inside $Y$ consequently proves
$$
\boxed{C\ge R+2m=R+4r}
$$
**without the degree-$\ge4$ restriction** in M79. All the additional vertex requirements are nonempty open conditions and are compatible with the simultaneous rational-rank-one and bounded-witness avoidance construction in M78.

This does not assert that the entire excess space has no integrable directions. It gives exact dimensions on the specified nontrivial slices, a uniform actual codimension improvement, and the complete higher-pole recursion needed for further normal jets.

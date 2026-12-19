# M97 · Independent audits of the joint marked germ

[Joint construction](../hypotheses/vi-joint-germ.md) · [independent arithmetic](../experiments/vi-joint-output.txt). Both audits predate independent reproduction; their numerical provisos are addressed by the new script. The fixed-volume projection comparison, real selection by submersion and the normal expansion are essential.

## Geometry and mixed residue calculation · LinearUpper

**Verdict: §§1–4, 6 and 7 pass, conditional on the stated numerical certificates.** I find no fatal gap in the actual-germ argument. There is a useful strengthening of the pole calculation: the correction functional $\mu(E^2\,\cdot)$ has an exact low-vertical-degree formula here, even though compression of the three surface markings has not been assumed. This removes a potentially delicate uniformity argument.

## 1. Shape, calibration and geometric rank

For roots $1,a,-1-a$, one has $p=-(a^2+a+1)$. The identity
$$
zA_s=(y-sz)^3-P
$$
is exact. Multiplying and reducing modulo $P$ gives $z^3\prod A_s\equiv z^3B^3$, and cancellation of $z^3$ is legitimate since $z\nmid P$.

The six leading binary roots are $s$ and $-p/(3s)$ for the three indicated $s$. The ordered cross ratio of $1,a,-1-a,-p/3$ is
$$
\frac{(1-(-1-a))(a+p/3)}
 {(1+p/3)(a-(-1-a))}
=\frac{a-1}{2a+1}.
$$
Its derivative is $3/(2a+1)^2$, nonzero at $a=2$. Thus the shape variation cannot be a binary infinitesimal coordinate change, even modulo scaling and pure base variations.

For smooth $F$, the partial derivatives are a regular sequence, so the degree-six Jacobian space has the full 36 coordinate-change dimensions, divided $20+16$ by parity. If a coordinate variation is pure base, its vertical-to-vertical block kills the simple binary leading form and hence is zero. The leading binary part of $H_B$ is nonzero (its $y^4$ coefficient is $9p$). Thus the base infinitesimal change must annihilate $B$. These six orthogonal directions preserve both surface markings by simultaneous coordinate transport.

Consequently the claimed dimensions are exact:
$$
\dim TZ^+=54+20-6+1=69,\qquad
\dim TZ^-=16.
$$
Keep the simultaneous surface rank, the simple-root and shape conditions, and the relevant transfer normalizations nonzero on a common open; then the parameter map has constant rank and admits the claimed smooth slice.

The normalized $\rho_i(z^4)=1$ differ from M75’s Jacobian-determinant normalization by fixed nonzero constants determined at the vertex. Their survival is an open condition. Since the factors depend on the base only through the weight-two variable $B$, the relative projection of a binary monomial is exactly the asserted scalar times $B^{(j+k-4)/2}$, and is zero in odd vertical degree.

## 2. The normal space and uniform cubic vanishing

Let $r_0\le4$ be the rank of the four binary-cubic conditions as combinations of the six surface contractions in $A_3^*$. The remaining degree-five tests restrict those combinations to $BA_1$, giving the bound
$$
20r_0+4(6-r_0)\le88.
$$
The degree-one tests vanish by vertical degree, and parity excludes even tests. Hence $\dim N\ge24$ without needing the numerical rank.

The independence of the four binary quintics and the nondegenerate base quadric exclude $N\cap J(F)_6^-$. The displayed ranks therefore give
$$
\dim\ker\Lambda^+=246-177=69,\qquad
\dim\ker\Lambda^-=216-176=40,
$$
and the direct decomposition $\ker\Lambda_6=TZ\oplus N$. These dimensions persist along the geometric family: the geometric and normal lower bounds hold throughout the open, and the certified nonzero minors give the opposite bounds nearby.

This uniformity is sufficient to differentiate the Hessian kernel. For any geometric velocity $v$, take two moving kernel sections $u,w$ along $Z$. Differentiating $\operatorname{Hess}f(u,w)=0$ leaves only $D^3f(v,u,w)$. For three normal inputs the answer vanishes because both the marking and the volume form are invariant under $\tau$, whereas the product is odd. Each chosen cylinder is individually invariant: $A_s$ is even, $P$ changes sign but its zero scheme is preserved. Moving coordinate changes conjugate the involution and preserve this argument.

## 3. Potential and normal quartic

The unscaled Taylor coefficients of the potential are indeed $+\Lambda,-\mu,+\nu$: ordinary geometric-series coefficients, not differentiated periods with extra factorials. Euler gives $df_F(F)=-f(F)$. The pole-two equations suffice because the simple-pole equation is included by Euler.

On a nondegenerate Hessian complement the second correction is
$$
2\Lambda(H,\cdot)=3\mu(E^2\,\cdot).
$$
Substitution gives
$$
\Lambda(H^2)-3\mu(E^2H)+\nu(E^4)
=\nu(E^4)-\frac94\Lambda^{-1}(\mu(E^2\cdot),\mu(E^2\cdot)).
$$
The sign and $9/4$ are correct.

Choose the envelope using derivatives along this fixed complement. Along $Z$, its tangent coincides with the Hessian kernel by constant rank. The restricted potential, its first and second derivatives, and its third derivative all vanish there. Thus it belongs to $\mathcal I_Z^4$ **uniformly**, not just at the starting point. The leading normal quartic is intrinsic and given by (1).

An equivalent strengthening of the curve-selection argument is that projective smoothness of $\mathcal Q$ gives a positive lower bound on $\|\nabla\mathcal Q\|$ on the unit sphere. Continuity and the higher-order remainder then give $\|\partial_w f_{\rm elim}(z,w)\|\ge c\|w\|^3$ locally. The reduced critical germ is exactly $Z$.

## 4. Nodal invariant periods

The bounded invariant-period lemma is sound. The following details justify its less automatic steps.

### Topology and Gauss–Manin exponents

For a surface node the link is a rational homology three-sphere. Mayer–Vietoris gives the direct splitting into exterior cycles and the disjoint local vanishing spheres; their self-pairings are $-2$. The hyperplane class can be represented away from the nodes. Thus the invariant primitive complement is nondegenerate of dimension $105-h$.

Exterior cycles admit fixed nearby tubes avoiding the singularities; their residue integrals extend holomorphically to zero. This does not require obtaining a smooth central fiber.

Near $p_j$, put $g=\partial_\sigma G_\sigma$, nonzero there. In the local ball,
$$
\operatorname{Res}\frac{U\Omega}{G_\sigma^p}
=\frac{(-1)^{p-1}}{(p-1)!}
\partial_\sigma^{p-1}\operatorname{Res}
\frac{(U/g^{p-1})\Omega}{G_\sigma}
$$
under Gauss–Manin transport. Holomorphic Morse coordinates give the simple-pole exponent $1/2$; differentiating gives $3/2-p$, with nonzero leading factors. Therefore assigning coefficients $\sigma^{3/2}c_j$ produces contributions of orders
$$
\sigma^2,\quad \sigma,\quad 1,\quad \sigma^{-1}
$$
at surface poles $1,2,3,4$, respectively. The leading fourth-pole weights are independently adjustable.

### Invariant projections and the inverse cup matrix

The invariant projections of the ten holomorphic forms have independent limits: a nonzero quadratic numerator gives a nonzero holomorphic form on some compact smooth patch of the central integral sextic, with a positive limiting contribution to its norm. A zero invariant limit together with vanishing components tending to zero would contradict this.

In a hypothetical relation $\beta_v^I(0)\in\operatorname{span}\alpha^I(0)$, pair with all simple-pole forms. The full simple/pole-two cup products vanish identically by filtration. The limiting vanishing-part pairings give the product of the degree-two evaluation matrix, an invertible diagonal matrix and $Ev$. Thus $Ev=0$. Degree-eight evaluation is also surjective because the degree-two evaluations are surjective and one can multiply by a sixth power nonvanishing at the nodes.

The regularity of $M^{-1}$ is justified by the divided-difference argument. For the smooth Jacobian complete intersection the Bezout determinant is the Casimir tensor up to a constant: the diagonal-annihilator in total degree 16 is one-dimensional by Frobenius duality. Multiplication sends the determinant to the Hessian and sends the cup Casimir to $5^4$ times the cup-normalized socle generator. The normalization is independent of $\sigma$ by [Villaflor Loyola, Proposition 5](https://arxiv.org/html/1812.03964v4#Thmprop5). In his convention the cup trace of the Hessian is $-6(2\pi i)^2 5^4$, so the divided-difference tensor is $-6(2\pi i)^2$ times the cup Casimir. Only the nonzero constant matters. The $(8,8)$ block has regular coordinates in the chosen basis because its elimination pivot stays nonzero.

It follows from $M=\sigma^{-1}E^tDE+O(1)$ and surjectivity of $E$ that
$$
M^{-1}(0)E^t=0.
$$
For $Ev=0$, $M(\sigma)v$ is bounded. Its limit annihilates $\ker E$ under the hypothetical invariant relation, hence belongs to $\operatorname{im}E^t$. Applying the limiting inverse gives $v=0$, as required.

Thus all 95 invariant projections are independent, including the borderline ten-node case $105-h=95$. A nonsingular minor gives the bounded right inverse needed to prescribe the middle functionals while cancelling the imposed vanishing-coordinate contributions.

## 5. Exact pole calibration and a simplification of the correction estimate

Write $L_{1,i},L_{2,i},L_{3,i}$ for the unscaled surface poles $2,3,4$, and $c_i$ for the transfer constant in the $z^4$-normalization. Thus $\lambda_i=c_iL_{1,i}$.

M75 gives
$$
\Lambda_i=c_iL_{1,i}\rho_i,\qquad
\nu_i(E^4)=\frac12c_iL_{3,i}\rho_i(E^4).
$$
The second formula uses vertical degree four. The factor $1/2$ is the ratio of the pole-three and pole-five comparison constants, and is absorbed in the chosen weights.

In fact here one also has
$$
\boxed{\mu_i(E^2U)=\frac23c_i L_{2,i}\rho_i(E^2U)}
$$
for every $U\in S_6$, with no need to assume compression of the individual surface markings.

To check this, vary the partner of a factor $q$ by a pure-base form $V$ of degree $e'=6-\deg q$. First the scalar derivative vanishes. Differentiate $\Lambda_i(V'z^4r)$ in direction $V$, and interchange $V,V'$, where $r\in A_{8-e'}$. The denominator derivatives agree, and the normalized relative projection of $z^4$ stays one. Hence
$$
(\partial_V c_i)L_{1,i}(V'r)
=(\partial_{V'}c_i)L_{1,i}(Vr).
$$
A nonzero scalar derivative would force the degree-$e'$ pairing to have rank at most one. But simultaneous rank 30 gives $h_2=10$ for each surface functional, hence $h_6=10$ by apolar symmetry. A standard graded algebra with a one-dimensional homogeneous piece has at most one-dimensional subsequent pieces. This excludes rank one for all $e'=2,3,4$.

Next divide $E^2U$ by the two factors. It has vertical degree at most eight and base degree at least ten. For a discarded multiple $qVR$, the fixed degree-twelve numerator $R$ has vertical degree at most $8-\deg q<4+e'$. Thus the top projection of $R$ is unchanged by the partner variation: a discarded partner multiple in its division has remaining vertical degree below four. Its differentiated middle functional is therefore zero. The exact identity
$$
-3\mu_i(qVR)=\partial_V\Lambda_i(R)
$$
kills the discarded multiples. The remainder has vertical degree at most four, where M75 gives the stated $2/3$.

Consequently the correction functional is bounded directly from the bounded surface pole-three periods. The transfer constants are independent of the varying base by M75. A fixed symmetric Hessian complement nondegenerate at the certified limiting matrix stays nondegenerate with bounded inverse. The normal kernels also vary continuously through the limit by the sharp rank-88 condition.

This proves that (4) really is the limit of $\sigma\mathcal Q$; no uncontrolled higher-vertical contribution survives.

The final Bertini/rescaling argument is valid. The first ten nonzero binary square-free summands give a smooth quartic on the twenty evaluation coordinates. The four basepoint-free restrictions give a smooth general quartic on $K_4$. Under scaling of $K_4$ by $\epsilon^{-1/4}$, mixed terms vanish in the limit and the surviving disjoint-variable sum is projectively smooth.

## 6. Real selection and arithmetic passage

The rank conditions depend on the middle covectors, not on all the holomorphic components of the auxiliary complex markings. At a fixed smooth surface the real $(1,1)$ space is dense in the complex middle-covector space after complexification. This gives real points of the rank open, but is **not** itself enough to transfer quartic smoothness.

The simultaneous rank-30 derivative supplies precisely the needed extra step: the full complex $F^1$-incidence is submersive onto the three flat vector spaces. The preimage of their real forms is a uniqueness set in local submersion coordinates. If the quartic discriminant contained the real rank open, it would contain a complex open and then the entire connected fixed-fiber rank open, contradicting the constructed degeneration. Rational nearby choices preserve all open conditions.

One small clarification for the characteristic-zero node construction: the cubic system’s asserted absence of extra base points follows from degree-three evaluation surjectivity. If a point outside the fourteen were a cubic base point, its evaluation would be a linear combination of the fourteen evaluations. Multiply a corresponding Lagrange cubic by a linear form vanishing at its tagged point but not the extra point. This gives a quartic vanishing at the fourteen but not there, hence also a sextic, contradicting generation of the degree-six vanishing space by the cubic products. The ordinary-node and Bertini argument then works as stated.

## 7. Quartic fourfold obstruction

The parameter dimension is $8+35+\max(61,41)=104$. It includes the entire Grassmannian of transverse lines, so uncountably many choices of a line do not escape the dimension bound. Grouping any multifactor product into two factors is sufficient.

A quartic fourfold has $H^{4,0}=0$ and $h^{3,1}=\dim S_2=21$. The local marked equations have at most 21 components, so every branch in affine equation space has dimension at least $126-21=105$. Thus no branch is exhausted by these splittings.

**Conclusion:** subject to the numerical ranks and node certificates, the actual reduced germ has dimension $85$, codimension $377$, and its marking is represented throughout by the three moving cylinders. The nonreduced tangent excess is $24$. I did not reproduce the numerical ranks or edit any files.

## Invariant periods near the nodes · SurfaceDefect

**The analytic argument in §§3, 4 and 6 is sound, conditional on the characteristic-zero rank and basepoint-free assertions of §5.** In particular, the degeneration controls the actual quartic, not merely its associated graded. I found a simplification giving an exact mixed-pole identity, so the boundedness assertion need not rely on estimating derivatives of transfer constants.

## 1. The bounded invariant-period lemma

Let $V$ be the orthogonal complement of the vanishing spheres in the primitive surface cohomology. Its dimension is $105-h$.

The link of each node is a rational homology three-sphere. Mayer–Vietoris therefore splits the middle homology of the nearby fiber into the homology represented outside the Milnor balls and the vanishing summands. The latter are mutually orthogonal, with squares $-2$. This proves the claimed exterior representation of $V$. For holomorphic extension of the invariant periods, one can fix compact Leray tubes around exterior cycles at the central smooth locus. They remain disjoint from all sufficiently nearby hypersurfaces and represent the transported tubes. Integration over these fixed tubes is holomorphic at zero, for every pole order.

In a chart where $g(p_j)\ne0$, apply the analytic Morse lemma to $G_0/g$. The equation becomes $Q+\sigma$, with $Q$ a nonsingular quadratic form in three variables. For pole $p$, hold the local numerator $U/g^p$ fixed and differentiate the corresponding simple-pole integral $p-1$ times in $\sigma$. This gives
$$
c_{p,j}\sigma^{3/2-p}\bigl(U(p_j)+O(\sigma)\bigr),
\qquad c_{p,j}\ne0.
$$
The half-integral exponent ensures the leading coefficient never disappears.

The crucial independence argument is correct, including the non-invariant contributions. Write $v^V$ for invariant projection. Then
$$
\langle v,w\rangle
=\langle v^V,w^V\rangle
-\tfrac12\sum_j\langle v,\delta_j\rangle\langle w,\delta_j\rangle .
$$
The simple-pole projections have independent limits by the positive compact-subset norm argument. If $\beta_v^V(0)$ is a linear combination of those limits, the full identity $\langle\beta_v,\alpha_u\rangle=0$ gives
$$
\sum_j c_{1,j}c_{2,j}v(p_j)u(p_j)=0
$$
for every quadratic $u$. Thus $Ev=0$. Dropping the vanishing terms in this pairing would have been incorrect; the proposed proof retains exactly the necessary terms.

For the inverse cup matrix, the Bézoutian argument is rigorous. The divided-difference determinant $\Delta$ has total degree 16 and satisfies $(X_i-Y_i)\Delta=0$ in $R_G\otimes R_G$. Perfect pairing identifies such tensors in total degree 16 with scalar multiples of the Frobenius coevaluation tensor. Normalizing the socle functional by $\operatorname{tr}(\det\operatorname{Hess}G)=1$, multiplication of the coevaluation tensor gives $5^4\det\operatorname{Hess}G$, whereas multiplication of $\Delta$ gives $\det\operatorname{Hess}G$. Hence the scalar is constant. [Villaflor Loyola, Proposition 5](https://arxiv.org/html/1812.03964v4#Thmprop5) supplies the fixed cup-product normalization. Reduction of the $(8,8)$ component is regular by the assumed nodal pivot minor.

Consequently
$$
M^{-1}(0)E^t=0,
$$
since $E$ is surjective and the principal-part diagonal is nonsingular. For $v\in\ker E$ satisfying the hypothetical relation, $\lim Mv$ annihilates $\ker E$, so lies in $\operatorname{im}E^t$. Applying the limiting inverse proves $v=0$.

The 95 independent invariant projections now give a bounded holomorphic right inverse. Prescribing vanishing coefficients $\sigma^{3/2}c_j$ changes the simple- and middle-pole equations by $O(\sigma^2)$ and $O(\sigma)$, respectively. The invariant solution remains bounded, pole three remains bounded, and pole four has exactly the prescribed $\sigma^{-1}$ principal part.

**Clarification:** these auxiliary markings vary with $\sigma$; they are not required to be flat along the smoothing. Flatness is used separately at each smooth fiber when differentiating the equations with respect to factor variations.

## 2. Exact mixed-pole identity

Fix one of the three presentations $F=G+MN$, and its cylinder marking $Lb$, $b\in F^1$. Write its middle functional as
$$
\Lambda(R)=c\,\lambda_b(\rho(R)),
$$
using the $z^4$-normalized top projection.

This identity holds for complex $F^1$ inputs: the $H^{2,0}$ component transfers to $F^3$ and is invisible to the pole-three functional. The remaining component is covered by M75.

In fact **$c$ depends only on the vertex forms**. M75 proves independence of the smooth base $G$ with factors fixed. Substitute $x\mapsto tx$, so the presentation becomes
$$
t^6G+M(tx,y,z)N(tx,y,z).
$$
On the numerator $z^4R_8(x)$, the coordinate pullback contributes $t^{12}$ to the fourfold residue and the same $t^{12}$ to the surface residue. Thus $c$ is unchanged for $t\ne0$. Replace $t^6G$ by a fixed smooth reference base using M75, then pass to $t=0$. The pure vertex product is square-free, so this reference presentation is smooth at zero. The assertion follows.

Now write
$$
R=R_{\le4}+M H_M+N H_N,\qquad R\in S_{12},
$$
by relative division. For $V\in A_{\deg N}$, vary $N\mapsto N+tV$. The vertex data, base, and $R_{\le4}$ period are fixed. Differentiating the exact middle functional gives
$$
\boxed{3\mu(MVR)=\Lambda(VH_N).}
$$
The corresponding identity with $M,N$ exchanged also holds. Here the derivative is of the **fourfold** middle functional, not the fixed surface covector.

For $E^2U$ in §4 the initial base degree is at least ten. Vertical reduction never reduces base degree, so one can always extract the required pure-base multiplier from each factor coefficient. The displayed identity bounds the factor terms using only the bounded middle periods. The remainder is controlled by M75 (1) and the bounded surface pole-three periods. This proves the entire correction in (1) is $O(1)$.

The degree-four vertical numerator $E^4$ is covered directly by M75 (1) at pole five, with surface pole four. Thus (4) is indeed the limit of $\sigma\mathcal Q$.

The rank-88 normal matrix and rank-353 Hessian minor give holomorphic normal and complement frames up to the limit. The separated-quartic/Bertini argument is then valid.

## 3. Quartic obstruction and actual reduced germ

The Hessian is $2\Lambda$ and the cubic is $-\mu$. When the Hessian has constant rank along the geometric germ, differentiation against two moving kernel sections proves that the cubic vanishes whenever one kernel argument belongs to $TZ$. The remaining case of three normal arguments vanishes because the cylinders are invariant under $\tau$, the volume form has determinant character $+1$, and the normal arguments are odd.

Eliminate a fixed nondegenerate complement. Its $353$ gradient equations define a smooth $109$-dimensional envelope $Y$, with $TY=\ker\Lambda_6$ at every nearby point of $Z$. The eliminated potential has zero derivatives through order three along $Z$, hence belongs to $\mathcal I_{Z/Y}^4$. Substitution of $2\Lambda(H,\cdot)=3\mu(E^2\,\cdot)$ yields precisely the coefficient $-9/4$ in (1).

In adapted coordinates $(z,w)$ with $Z=(w=0)$, an off-$Z$ critical arc with first nonzero normal term $w_m t^m$ gives at order $3m$
$$
\nabla\mathcal Q(w_m)=0.
$$
Projective smoothness excludes this by Euler homogeneity. Analytic curve selection proves equality of **reduced** germs. The argument does not require any inference from finite-order liftability.

## 4. Real and rational selection

The distinction between the middle covector and the full $F^1$ space is essential and is handled correctly. Real Hodge vectors are dense algebraically in the middle covector space, not in the full complex $F^1$ space. They provide a real rank-open starting point, not directly a real smooth-quartic witness.

At that starting point the rank-30 condition makes projection from the simultaneous complex incidence to the three flat primitive vector spaces a holomorphic submersion. In submersion coordinates its real preimage is locally
$$
\mathbf R^{315}\times\mathbf C^{54}\subset
\mathbf C^{315}\times\mathbf C^{54},
$$
a uniqueness set. If every nearby real triple had singular quartic, the analytic discriminant would vanish on a complex neighborhood. Restricting to the fixed-base fiber and using connectedness of its nonempty Zariski rank-open subset contradicts the constructed complex witness. Submersivity and openness then yield nearby rational triples.

For those triples the critical equations are precisely the Hodge equations: the pole-two residues span $F^3$, including the simple pole by Euler, and the marking is real. The local surface divisor representatives exist by the relative exponential sequence, followed by positive twisting and base change. Their cylinder pushforwards supply the asserted relative cycles.

Finally,
$$
462-85=377,\qquad109-85=24.
$$
The moduli codimension is unchanged on removing the 36 affine coordinate-orbit directions. A finite stabilizer may affect smoothness of a coarse quotient, but not this dimension count.

**Verdict:** no analytic correction to the claimed reduced codimension is needed. The remaining prerequisite is independent validation of the finite certificate in §5; I did not run the arithmetic.

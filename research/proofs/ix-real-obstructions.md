# IX.78 · Real obstruction cones on fourfolds

**Dependencies and review.** IX.73 for the complex trace estimates and algebraization; index theorem as cited in §2. See [IX.78a](../reviews/ix-real-index-ref.md) for a direct symbol calculation and [IX.78b](../reviews/ix-real-geometry-ref.md) for the examples, the full three-row inertia and additional nonzero actions. §5 is a separate holomorphic strengthening.
## 1. A real transport theorem

Throughout, a real structure on a complex manifold is an antiholomorphic involution $c$. On Dolbeault and bundle tensors use $C=c^*\bar{\phantom{x}}$, including the specified antilinear lift on the bundle. Let $X$ be a smooth projective complex **fourfold**, and $F$ a perfect complex represented by a bounded complex of holomorphic bundles with compatible real structures squaring to one. Let $B$ be rational of type $(1,1)$ with $c^*B=-B$. Write
\[
 K_F=\{a\in\operatorname{Ext}^2(F,F):\operatorname{tr}(a\operatorname{At}(F)^p)=0,\ p=0,1,2\}.
\]
This subspace is stable under $C$, whether one uses the jet convention or the normalized Atiyah class (a nonzero scalar in each row makes no difference). **Assume**
\[
 a\in K_F,\qquad Ca=a,\qquad \operatorname{tr}(a^2)=0\text{ in }H^4(\mathcal O_X)\qquad\Longrightarrow\qquad a=0.       \tag{1}
\]

In a smooth local family of Kähler manifolds with compatible real structures over conjugation on the base, the transported adjusted character $w=e^B\operatorname{ch}(F)$ is algebraic at all sufficiently close **real projective** fibres where it stays Hodge. Here “real projective fibre” means a complex projective fibre over a real base point, and algebraicity is over $\mathbf C$ with rational coefficients. If the family is locally projective over a smooth complex base with a real form through the centre and $w$ stays Hodge throughout, algebraicity holds on a complex neighbourhood. More generally impose this hypothesis on a smooth conjugation-stable analytic subgerm having a smooth real point at the centre. For a smooth projective morphism over a connected smooth complex algebraic base with a global flat Hodge section, a full-dimensional real open of this base suffices to conclude everywhere; a real open only in a proper subgerm does not. No real form on distant fibres and no global field of definition of the cycles are needed.

**Proof.** Use the gauge and trace calculation of [IX.73 §1](ix-higher-trace.md), with the following real choices. Trivialize differentiably by an invariant horizontal distribution, restrict to real paths on the base, and average the auxiliary Hermitian metrics and grading-preserving connections using conjugation. Take a closed real representative $b$ of $B$, of type $(1,1)$ at the centre and anti-invariant under $c$, by antisymmetrization. The real structure on bundle coefficients is antilinear, not an assertion that a form of Chern–Weil normalization is real under $C$. In particular, for $\lambda=i/(2\pi)$, $CA=A$ implies
\[
          C(\lambda A^2+b^{0,2}I)=-(\lambda A^2+b^{0,2}I).
\]
The central adjoint, coexact gauge space and type identifications respect $C$. The gauge equation is carried to itself up to a sign, so uniqueness of the small solution gives $CA_t=A_t$ on the real base. For a sequence of Hodge points with nonzero adjusted curvature the normalized harmonic limit $a\ne0$ of IX.73 is therefore **anti**-fixed. The first-power trace equations give $a\in K_F$ and the $(0,4)$ equation gives $\operatorname{tr}(a^2)=0$. Thus $ia$ violates (1). Consequently the adjusted square vanishes at the required nearby points. The integral or tensor endomorphism comparison of IX.73 gives algebraicity, with the same rank-zero provision if needed. Only the real limit was used, not a false anisotropy claim over $\mathbf C$.

For the complex extension take a small simply connected analytic ball in a projective chart, with a relative embedding. For each degree and each pair of nonnegative coefficient lists of cycles with integer denominators cleared, the product of relative Chow parameter spaces is proper over the ball. One may instead use products of relative Hilbert spaces, with top-dimensional fundamental cycles. Take the countably many irreducible components, keeping those on which the rational combination gives the prescribed flat class. This equality is locally constant by flatness of the universal subschemes and the cycle-class map (for a connected analytic component restrict along paths, or use the continuous family of cycles). The proper analytic images cover a neighbourhood in the real slice. By Baire one contains a relatively open part there, hence is the whole ball by uniqueness for holomorphic functions on a maximal totally real open. Treat the degrees separately. Properness and the same continuation, or the algebraic Chow argument of IX.73, prove the global assertion. No inference from mere density of isolated real points is involved.

If $K_X$ is trivial, choose a nowhere zero holomorphic volume form $\Omega$ with $c^*\Omega=\bar\Omega$, possible for connected $X$. Then
\[
          Q_F(a,b)=\int_X\Omega\operatorname{tr}(ab)
\]
is real, symmetric and nondegenerate on the real fixed subspace of second Ext by Serre duality (the integral denotes wedge product). Condition (1) is exactly definiteness, of either sign, on the real part of $K_F$, including the zero-space case. Unlike the complex condition, this can allow more than one dimension.

## 2. The signature is linear in the object

For this section assume $X$ connected, $K_X$ trivial, with $c,\Omega,F$ as above. Give each component of the real fixed four-manifold $L=X^c$ the orientation of $\Omega|_L$. Then
\[
 \boxed{\displaystyle \operatorname{sign} Q_F
     =\int_L \left(\operatorname{ch}_2(F)+\frac{\operatorname{rk}F}{24}\,c_2(X)\right).}                       \tag{2}
\]
Here the signature is positives minus negatives, and is zero for empty fixed locus. In particular this formula uses the middle **Mukai component**, not the self-Euler pairing. Replacing $\Omega$ by its negative reverses both signs.

### Vector bundles

First let $F=V$ be a bundle. Use an invariant Ricci-flat Kähler metric, obtained by uniqueness in an anti-invariant Kähler class (average $\omega$ with $-c^*\omega$ before applying the Calabi–Yau theorem). Rescale $\Omega$ by a positive constant to unit norm. The volume form is parallel. Use an invariant Hermitian metric on $V$ and the Chern connection. The Dolbeault Dirac operator on $\Lambda^{0,*}\otimes\operatorname{End}V$ is the spin Dirac operator for the volume trivialization, twisted by $\operatorname{End}V$. Here and below $\operatorname{End}V$ in a differential operator means the smooth coefficient bundle.

To track the lift explicitly, write $J_p$ for the antilinear Hodge complement on $(0,p)$-forms relative to $\bar\Omega$, together with Hermitian adjoint on matrices. Thus $u\wedge J_p v$ after trace is the pointwise Hermitian pairing times $\bar\Omega$ and $J_{4-p}J_p=(-1)^{p(4-p)}$. It commutes with $C$. On degree $p$ use the complex-linear lift
\[
             T_p=-(-1)^{p(p+1)/2}J_p C .
\]
It squares to one and preserves even and odd parity. It intertwines the Clifford actions over $c$ and preserves the connection, hence commutes with the Dirac operator. For detail, in unitary frames at a point and its conjugate chosen using $dc$ and the volume form, the spinor part sends a basis form to its signed complement with the indicated prefactor. With real and imaginary Clifford generators $\varepsilon_j-\iota_j, i(\varepsilon_j+\iota_j)$ (creation and contraction), this is minus the product of the four imaginary generators in order. The product changes sign on imaginary generators under conjugation and fixes real ones. The formula is parallel because the complement, the coefficient adjoint and pullback under the real isometry are parallel. This frame calculation applies on and off the fixed locus. On the harmonic spaces only degree two contributes to the supertrace, since other degrees are exchanged. On degree two $T_2=J_2 C$, so this trace is exactly $\operatorname{sign}Q_V$: on the real fixed part the positive Hermitian metric identifies the bilinear form with the involution $J_2$, up to the positive volume normalization. The trace on the complexification is unchanged.

Use the closed-manifold equivariant index theorem for the spin Dirac symbol. See [Atiyah–Segal, The index of elliptic operators II](https://doi.org/10.2307/1970716) for localization and [Wermelinger, (2.8), Theorem 2.3.8, (2.10)](https://homeweb.unifr.ch/dessaia/pub/Wermelinger_PhD_Version_13Dez2021.pdf#page=26) for the spin convention; a twist multiplies by the equivariant Chern character since the restricted symbol is tensored by the coefficient bundle. In our specialization the normal bundle of $L$ is $J_{\rm complex}TL$ with the transported orientation: the concatenated tangent and normal orientations agree with complex orientation since $(-1)^6=1$. The two oriented normal planes have angle $\pi$. The lift given by the product of the four imaginary generators has denominator $(2i)^2\prod_{j=1}^2\cosh(x_j/2)$, with $x_j$ the formal tangent roots of $L$. The extra minus of $T$ cancels this negative sign. Equivalently, in the two normal planes the supercharacter of the chosen spin lift for the normal determinant contributes the two factors $2i\cosh(x_j/2)$, with the single overall minus. This determines the relative sign on **each** component, since the oriented frames use $\Omega|_L>0$.

On the fixed coefficient space the action is matrix transpose in a real orthonormal frame. Thus the equivariant Chern character is that of $\operatorname{Sym}^2 V-\wedge^2 V$ restricted to $L$: the complexified real metric there identifies $V^*$ with $V$. For Chern roots $y_i$ it is $\sum e^{2y_i}$, in particular its degree four is $4\operatorname{ch}_2(V)|_L$. The other factor is
\[
   \frac{\widehat A(TL)}{4\prod_j\cosh(x_j/2)}
     =\tfrac14\prod_{j=1}^2\frac{x_j}{\sinh x_j}
     =\tfrac14(1-p_1(TL)/6)
\]
through degree four. The complex tangent of $X$ restricted to $L$ is $TL\otimes\mathbf C$, so $c_2(X)|_L=-p_1(TL)$. The degree-four term of the product is exactly (2).

### Bounded complexes

Here is a way of passing to a complex without assuming Ext dimensions constant in a family. Filter the Dolbeault endomorphism bicomplex by internal degree. Its first page is $\bigoplus_{i,j,q} H^q(\mathcal Hom(F^i,F^j))$, with total degree $j-i+q$. Supertrace and $\Omega$ integrate to a pairing with opposite internal degree and complementary total degrees adding to four, and the differentials are graded skew for that pairing. The filtration is bounded and self-dual. On the first page the pairing is perfect by bundle Serre duality, hence remains perfect on every page; the argument works on real fixed parts. In middle degree the boundaries on any page are totally isotropic and their perpendicular is exactly the cycles. Taking the next page deletes a metabolic summand, leaving the signature unchanged. Self-duality of the limiting filtration yields the same signature as on its associated graded by the same isotropic reduction, removing the strictly positive filtration paired with the negative. In the first-page middle form the off-diagonal $i\ne j$ terms are paired hyperbolically (each bundle has its own real structure). The diagonal summand has sign $(-1)^i$ from supertrace. Thus the signature is the alternating sum of the bundle signatures, proving (2) for $F$.

## 3. Unbounded genuine excess (even for rigid sheaves)

Here is an infinite family where the real improvement is strict, not the one-dimensional complex exception. Let $S$ be any projective K3 surface, $H$ ample. Take $X=S\times\bar S$ with real involution exchanging the conjugate factors. Give $X$ volume $z\boxtimes\bar z$ with $0\ne z\in H^{2,0}(S)$. Put $D=H\boxtimes\bar H$ in additive line bundle notation, so $c_1(D)=h_1+h_2$. For any $N\ge4$ use the real bundle
\[
                      F=\bigoplus_{j=1}^N D^j .
\]
Different summands have no first or second Ext in either direction by Kodaira vanishing and Serre duality. Diagonal first Ext vanishes as well. Each diagonal second Ext is $H^2(\mathcal O_X)=\mathbf C\bar z_1\oplus\mathbf C z_2$, writing $z_2$ for the conjugate factor's $(0,2)$-form. The fixed vectors are $(x,\bar x)$, and the real trace square is a positive multiple of $|x|^2$. Thus $Q_F$ is positive definite of dimension $2N$ without using (2). Independently $L\simeq S$ with complex orientation, $D|_L$ has zero rational first Chern class, and $c_2(X)|_L=2c_2(S)$, so (2) gives $2N$.

For $p=0,1,2$ the trace equations for a diagonal vector with entries $(x_j,y_j)$ are exactly
\[
           \sum_j j^p x_j=0,\qquad \sum_j j^p y_j=0.
\]
Indeed multiplication of the first $(0,2)$ class by a positive power on the same K3 vanishes, while $h_2^p$ is nonzero, and conversely for the other summand. The two Künneth positions are independent also for $p=2$. The Vandermonde rank is three per factor. Thus $\dim_{\mathbf C}K_F=2N-6$, unbounded. The complex kernel even contains nonzero square-null classes (take only $x$'s). Linear semiregularity and the complex higher-trace criterion both fail, while (1) holds. This is an example separating sufficient criteria, **not** a claim that algebraicity of this particular sum of line-bundle characters was unknown.

There is also a simple rank-one test case. Take a projective elliptic K3 $S$ and smooth fibre $D$, $Z=D\times\bar D\subset S\times\bar S$ with the same real structure, and $F=I_Z$. Its normal bundle is trivial of rank two, $\operatorname{ext}^1(F,F)=2$ because the lci ideal sequence and $H^1(\mathcal O_X)=0$ inject it into the two-dimensional space of normal sections and independent motion of the two smooth fibres gives both generators. Its self-Euler characteristic is $4-2\chi(\mathcal O_Z)+Z^2=4$, and $\operatorname{ext}^0=\operatorname{ext}^4=1$; hence second Ext has dimension six. The scalar directions are a positive two-space. The first Atiyah trace on the traceless part has rank two: contraction of $-[Z]$ varies the two divisors independently; also its image is contained in the two indicated directions, as explained next. The conclusion about the real cone here can be obtained directly, without assuming this last upper bound.

In fact $\int_L[Z]=D^2=0$ (the two divisor classes restrict to opposite signs). Hence $Q_F$ has signature two by (2). Subtracting the scalar two-space leaves real dimension four with signature zero. In it, the two-dimensional complex space of first Atiyah evaluations from the two deformations transverse to the two fibre divisors has **negative definite real form**. To see this, write $a=\operatorname{At}(F)$ normalized by $\operatorname{tr}(a^2)/2=-[Z]$ and $\operatorname{tr}a=0$. The degree-zero contraction derivation gives
\[
     \operatorname{tr}((\iota_\xi a)^2)=-\iota_\xi^2[Z]
              =-2(\iota_{\xi_1}h_1)(\iota_{\xi_2}h_2).
\]
Use variations with conjugate pair of Kodaira–Spencer classes. Both normalized divisor classes are interchanged with a minus sign by $C$. Thus $\iota_\xi a$ is anti-fixed; for the **real** vector $i\iota_\xi a$ the two factors on the right before multiplying by $-2$ are negatives of conjugates and multiplication by $i^2$ restores the negative sign. The first contraction can have arbitrary complex coefficient by K3 local Torelli. The two-slot upper bound for the evaluation space follows since the line bundles $\mathcal O(D)$, $\mathcal O(\bar D)$ and their sections giving the two equations extend along every first-order deformation preserving their two types. On an elliptic pencil $H^1(\mathcal O(D))=0$ by Riemann–Roch and $h^0=2$, so sections extend once the bundles do. All first-order deformations of the product come from the factors. The evaluation is precisely the first-order obstruction, equivalently computed by contracting the bundle resolution's jet cocycle with the Kodaira–Spencer class. Its rank is the rank of the first trace by Serre duality.

The orthogonal complement of the scalar and negative two-spaces is therefore positive definite of dimension two. It is the entire trace kernel. Indeed the ideal resolution is pulled back from the ideal of a point on $\mathbf P^1\times\overline{\mathbf P}^1$ by the two elliptic pencils: pull back the Koszul resolution by the flat product fibration. The Atiyah class of a pulled-back bundle complex factors via pullback of differentials from the base, e.g. by pulling back the connection cocycle. Its second exterior power in the differential indices can therefore only have one index from each factor. In $\operatorname{tr}(u\operatorname{At}^2)$ this mixed summand of $H^4(\Omega_X^2)$ is zero by Künneth and $H^2(\Omega_S^1)=0$. Thus $\dim_{\mathbf C}K_F=2$ in this simple example as well.

## 4. A directly usable test on irreducible symplectic fourfolds

Let $X$ be of $\mathrm{K3}^{[2]}$ type, $F$ as in §1 with nonzero rank $m$. Write $D=c_1(F)/m$, $w=\operatorname{ch}_2(F)-c_1(F)^2/(2m)$ and $q(B_w x,y)=\int_X wxy$; $q$ denotes the Beauville form. Normalize $q(z,\bar z)=1$, $c^*z=\bar z$ for the symplectic form $z$, and take $\Omega=z^2$. Put $B_w z=\mu z$. On $P=(z,\bar z)^\perp\cap H^2(X,\mathbf C)$ use the real structure $x\mapsto c^*\bar x$.

For the normalized traceless Atiyah class $a=\operatorname{At}(F)-DI$, the real first-trace test vectors may be taken as $i\iota_\xi a$ with $x=\iota_\xi z\in P$ real in this sense. Then their Serre form is
\[
        -2q\big((B_w-\mu)x,x\big).                                        \tag{3}
\]
Indeed $\operatorname{tr}((\iota_\xi a)^2)=\iota_\xi^2 w$ since contraction is a derivation of total degree zero with square zero on a one-holomorphic-index class. For $y\in H^{1,1}$, contracting $z^2y\bar z=0$ gives $\iota_\xi y=-q(x,y)\bar z$ by Fujiki. Contract $wzy=0$ once and $wz^2=0$ twice to get $\int(\iota_\xi w)zy=-q((B_w-\mu)x,y)$ and $\int(\iota_\xi^2w)z^2=2q((B_w-\mu)x,x)$. Finally $Ca=-a$ with this normalization. This proves (3), including the minus sign for real representatives.

Let $r_+,r_-$ be the two inertia counts of (3) on $P^C$, ignoring zero eigenvalues. Omit a radical by choosing a real complement in the space of test **inputs**. Together with the scalar direction this gives a nondegenerate subspace of second Ext of dimension $r_++r_-+1$ and signature $r_+-r_-+\operatorname{sgn}m$, since $\int z^2\bar z^2>0$. The trace kernel is perpendicular to this subspace by the two linear trace equations. Consequently a sufficient numerical condition for (1) is
\[
 \left|\int_L v_4(F)-(r_+-r_-)-\operatorname{sgn}m\right|
                  =\operatorname{ext}^2(F,F)-r_+-r_--1,                  \tag{4}
\]
where $v_4(F)=\operatorname{ch}_2(F)+m c_2(X)/24$. In this case the orthogonal complement itself is definite. One does not assume that a cap vector with isotropic image is zero, or that one may freely diagonalize on the integral lattice.

For an induced real structure on $X=S^{[2]}$, write $c_S$ for the involution on $S$, $\ell=[S(\mathbf R)]$ oriented by the real holomorphic two-form, and $L=X^c$. On the ordinary K3 summand
\[
          B_{[L]}=1+c_S^*+\ell\otimes q(\ell,-),\qquad B_{[L]}\delta=0.      \tag{5}
\]
In fact the open reduced real configurations consist of two distinct real points, covered with degree two by the ordered real product, and conjugate pairs covered with degree two by the complement of the real locus in $S$. Their orientations from $z_X^2$ agree with the product and complex orientations, respectively. The diagonal strata have measure zero. For $x,y$ in the K3 summand represented by smooth forms, pullback on the ordered blowup is the sum from the factors in cohomology. To justify using these representatives through the diagonal, pull back the integration chains: the two open covers close in the ordered blowup, with real projective normal directions over the diagonal. Each is a closed real blowup of its original four-manifold, generally **nonorientable**. The individual chains therefore need a boundary check. Equivalently use the following cohomological computation avoiding separate relative integrals. In the double cover $\eta:\mathrm{Bl}_\Delta(S^2)\to X$, the inverse image of the real chain is the sum of the two ordered chains away from the exceptional divisor, with opposite boundaries cancelling. In real coordinates transverse to the branch $w=t^2$, the oriented preimage of the real axis is both axes: two outgoing real rays and two incoming imaginary rays (or all orientations reversed). This is a closed oriented chain, pushes down by degree two, and after blowdown gives $[S(\mathbf R)^2]+[\Gamma_{c_S}]$ with the just computed orientations. Pair the sum with the two pulled-back classes and divide by two to obtain (5). Finally $\delta$ is anti-invariant and restricts to zero on $L$.

In particular with $B=B_w$,
\[
       \int_L w=\tfrac12\left[\operatorname{tr}(BB_{[L]})-
                  \operatorname{tr}(B)\operatorname{tr}(B_{[L]})/25\right].
\]
This follows by polarized Fujiki on $H^4=\operatorname{Sym}^2H^2$. It is a formula for a cohomological real signature test, **not** a claim that a real structure exists on every candidate complex or every variation.

## 5. No common polarization is necessary

The real test in §1 in fact works on a **complex, possibly unpolarized** local Hodge germ. Suppose the analytic deformation of the complex manifold is a proper holomorphic submersion over a smooth complex germ, equivariant for conjugation fixing the centre. Work in the real-compatible coordinates of a complex polydisc (average a coordinate map with the conjugate using a real basis at zero). More generally take a reduced analytic Hodge subgerm therein whose real points are analytically Zariski dense as germs, i.e. every holomorphic germ vanishing on these real points vanishes on that subgerm. This includes real smooth subgerms of full real dimension in their complexification. The character in §1 is algebraic on **each projective fibre of this complex subgerm** sufficiently near zero. There need be no projective real fibres other than the central one. With $B=0$, there is an integrable superconnection for the original graded bundle, not just an object for a character multiple. The proof also takes all small central harmonic degree-one inputs, not just zero.

**Coordinates.** A useful elementary detail is the following compatible trivialization. On a finite collection of submersion charts near $X$ write $z_i$ for the vertical coordinates. Include conjugate charts. Choose a smooth partition of unity $\rho_i(x)$ on $X$ with compact supports inside those charts, invariant as a collection. For $y$ in the total space near $(x,0)$ set
\[
 H_x(y)=\sum_i\rho_i(x)(d_X z_i|_x)^{-1}(z_i(y)-z_i(x))\quad\in T^{1,0}_x X.
\]
Near the central diagonal the expression is well-defined, omitting terms off their supports, smooth in $x$ and holomorphic in $y$. The vertical derivative in $y$ is the identity. Solve $H_x(y)=0$, $p(y)=t$ near $x$ by the implicit function theorem, with smooth parameters, uniformly by compactness. Local solutions agree by uniqueness and give a real-compatible smooth identification $y=j_t(x)$ holomorphic in $t$ for fixed $x$. It is a diffeomorphism on each nearby fibre, by openness of diffeomorphisms on a compact manifold in any smooth local trivialization. This is not a fibrewise biholomorphism.

The bundle $T^{0,1}_t$ on the fixed manifold is the kernel of the forms $d_x z_i(j_t(x))$ in each chart; hence its graph over $T^{0,1}_0$ varies **holomorphically** in $t$. Use these graphs to identify forms by restriction, not by orthogonal projection. The differentials, all covariant $(0,1)$ parts and restrictions of the fixed $b$ then vary holomorphically as operators between the indicated Sobolev spaces. For example the Dolbeault differential is the Lie-algebroid differential on the graph: the frame, its brackets and the projection onto the central frame in this expression have holomorphic coefficients in $t$. This observation avoids any conjugate derivative of the moving complex structure.

**Parameters and vanishing.** In the proof in [IX.78a §1](../reviews/ix-real-index-ref.md) use the fixed $D^*$ on the central manifold. Write the initial superconnection in graph coordinates as $A_t^0+\xi$ for an arbitrary small $D$-harmonic input of total degree one. The coexact unknown $u$ in
\[
 D^*\bigl(\lambda(A_t^0+\xi+u)^2+b^{0,2}_t I\bigr)=0
\]
has invertible derivative $\lambda D^*D$ on the coexact slice, independently of the harmonic parameters. The analytic implicit function theorem gives $u$ holomorphic jointly in $t,\xi$ with $d_\xi u(0,0)=0$. The same elliptic regularity as in IX.78a applies; the extra term has smooth coefficients. The adjusted curvature is holomorphic into the fixed Sobolev target. On the product of the real Hodge points and the real harmonic slice it vanishes, by the normalized-curvature proof of §1: for sequences approaching $(0,0)$, the harmonic term just tends to zero in the initial operator, and no algebraicity of the fibre was used to prove vanishing. For all real Hodge points near zero it thus vanishes identically in $\xi$ by holomorphic uniqueness. Taylor coefficients in $\xi$ now vanish on the complex Hodge subgerm by the density hypothesis. To see the assertion on one uniform neighbourhood, take a small representative with finitely many irreducible components, all through the centre. Continue each coefficient along each component by the identity principle, after applying arbitrary continuous linear functionals. This proves vanishing there for all small complex $\xi$.

The algebraization step on an individual projective fibre, including a nonzero rational adjustment or rank zero, is exactly the one in [IX.73](ix-higher-trace.md). On a bundle with zero adjustment, the result gives the ordinary deformed Dolbeault operators in all harmonic first-order directions. For a complex the assertion is about actual integrable superconnections; it does not identify their parameter space with a fine moduli scheme. This argument neither moves through a merely formal real point of a nonreduced Hodge locus nor infers analytic density from a positive-dimensional real subset alone.

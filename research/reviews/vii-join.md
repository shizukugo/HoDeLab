# Integral join and effective costs on two-block hypersurfaces

**Verdict.** The proposed blowup calculation, Riemann–Roch bound, and very-ampleness argument are correct for all $d\ge3$, provided “invariant” means the **full order-$d$ rotation**, not just its involution. There is a stronger statement: **the denominator is one**. The mixed source lattice is saturated, and its form scales by $-d$. Hence the relevant source square is $-a^2/d$ rather than $-d a^2$. The proof is integral topology over $\mathbf C$, not an arithmetic assumption or an integral Chow projector. The geometric bounds below include an effective representative at Euler characteristic zero and a sharper one-smooth-curve construction.

## 1. Geometry and the proposed pushforwards

Let $X:f(x)+g(y)=0\subset\mathbf P^5$ with smooth plane curves $C,D$ of common degree $d$, genus $g_0=(d-1)(d-2)/2$. Write $G=\mu_d$ rotating $y$, $h=c_1(\mathcal O_X(1))$, $S=C\times D$, $F=\{p\}\times D$, $G_1=C\times\{q\}$, $H=F+G_1$, and

$$ B=H^1(C,\mathbf Z)\otimes H^1(D,\mathbf Z)\subset H^2(S,\mathbf Z). $$

All pairings on $B$ mean the product-surface cup pairing, including the odd Künneth sign. With $Y_f:u^d=f(x)$, $Y_g:v^d=g(y)$, blow up $S$ in their product, $p_W:W\to Y_f\times Y_g$, $j:E\hookrightarrow W$, $q_E:E\to S$. The map $m:W\to X$ resolves $[vx:\epsilon uy]$, $\epsilon^d=-1$, and has degree $d$. The exceptional divisor maps by the joining lines. Put $J=m_*j_*q_E^*$.

Write $h_i$ for the pulled back hyperplane classes on the product and $T_u,T_v$ for the strict transforms of $u=0,v=0$. Then $m^*h=h_1+h_2-E$, $h_1=m^*h-T_v$, $h_2=m^*h-T_u$. The $T$'s map to the endpoint curves, so every codimension-two term involving them pushes to zero by dimension. Thus $m_*h_1^2=m_*h_1h_2=m_*h_2^2=d h^2$. Also $J(F)=J(G_1)=h^2$: each is the reduced cone cut out by imposing the two linear conditions that one block lie in a specified root direction, and the map has degree one there. On $E$, integration of the square of the joining hyperplane gives

$$ (q_E)_* j^*m^*h^2=c_1(\mathcal O_C(1))+c_1(\mathcal O_D(1))=dH $$

in cohomology. This follows directly on $\mathbf P_S(\mathcal O_C(-1)\oplus\mathcal O_D(-1))$ in the lines convention. In particular $J(B)$ is primitive, and $J$ is invariant under the rotation since it acts along the ruling.

For any **integral primitive invariant** $a$, even before imposing Hodge type, $m^*a$ is invariant under both deck groups. The product summand of the integral blowup formula has invariant **rational span** $h_1^2,h_1h_2,h_2^2$, by the finite quotients to $\mathbf P^2$. Do not call these an integral basis: $h_i^2$ on a covering surface is $d$ times the point. The product span is nondegenerate and orthogonal to the exceptional summand. By the three pushforwards it pairs trivially with $m^*a$. The two fiber classes in the exceptional summand also pair trivially by the cone calculation. Thus

$$ m^*a=j_*q_E^*z,\qquad z\in B,\qquad J(z)=d a,\qquad z^2=-d a^2. \tag{1} $$

Here integrality comes from the integral blowup formula, or explicitly $z=-(q_E)_*j^*m^*a$; the exceptional self-intersection is $-1$ on each ruling. Moreover

$$ (a,J(v))_X=-(z,v)_S\quad(v\in B). \tag{2} $$

The original argument through (1) is correct. The crucial extra divisibility is not a formal consequence of these rational identities.

## 2. Integral saturation: a short equivariant proof

**Lemma.** Any two classes in $H^4(X,\mathbf Z)^G$ pair in $d\mathbf Z$.

Use integral Borel cohomology and $e=c_1$ of the standard character, so $H^*(BG,\mathbf Z)=\mathbf Z[e]/(d e)$, $|e|=2$ (also immediate by viewing $S^\infty/\mu_d$ as the circle bundle of degree $d$ over $\mathbf P^\infty$). Every invariant class in degree four admits an equivariant lift. In the Serre spectral sequence $H^i(G,H^j(X,\mathbf Z))\Rightarrow H_G^{i+j}(X,\mathbf Z)$ there are no incoming differentials at $(0,4)$ and all outgoing targets vanish: $H^1(X)=H^3(X)=0$ and $H^0,H^2$ are trivial free rank-one modules with zero odd group cohomology.

The fixed locus $Z=C\sqcup D$ is fixed pointwise; the action is free everywhere else, also for composite $d$. Let $h_G$ be the equivariant hyperplane class. At a point of $C$ and a point of $D$ its two weights are $0,-1$. Subtract multiples of $e^2,e h_G$ from an equivariant lift to make its restriction to both points zero, without changing the ordinary class. Thus the restriction to each curve lies in $e H^2(\text{curve},\mathbf Z)$, by Künneth. The product of **two** such normalized lifts restricts to zero on $Z$. It therefore comes from $H_G^8(X,Z;\mathbf Z)$.

Excise an invariant tubular neighborhood of $Z$, replacing the pair by the compact free complement $U$ with boundary $\partial U$. Equivalently, first enlarge $Z$ to its tubular neighborhood by equivariant deformation retraction and then excise a smaller interior. The Borel relative group is $H^8(U/G,\partial U/G;\mathbf Z)$. Forgetting equivariance pulls back along the oriented degree-$d$ covering of pairs $U\to U/G$. Evaluation on the ordinary fundamental class is a multiple of $d$, as asserted. This does not require degeneration of the whole spectral sequence, a prime order action, or localization after rationalizing.

**Consequence.** By (2), $(z,B)\subset d\mathbf Z$. The lattice $B$ is unimodular, so $z=d u$ integrally. By (1) and torsion-freeness of $H^4(X,\mathbf Z)$, $J(u)=a$. The hyperplane summand also splits integrally since $(a',h^2)/d\in\mathbf Z$ for all integral invariants $a'$. To see there is no kernel of $J$ on $B$, an elementary dimension count suffices. Away from the join, $X/G$ is $(\mathbf P^2\setminus C)\times(\mathbf P^2\setminus D)$; the open join away from the endpoints is a $\mathbf C^*$-bundle even after quotient and contributes zero compactly supported Euler characteristic. Thus

$$ \chi(X/G)=(1+2g_0)^2+4-4g_0=5+4g_0^2. $$

Rational quotient cohomology is the invariant cohomology, and the four nonmiddle even degrees contribute four. Hence the invariant primitive rank is $4g_0^2=\operatorname{rank}B$. The surjection is an isomorphism, and (2) yields

$$ H^4(X,\mathbf Z)^G=\mathbf Z h^2\ \perp\ J(B),\qquad (J(u),J(v))_X=-d(u,v)_S. \tag{3} $$

This is an integral Hodge identification with $B(-1)$, with the indicated scaling of forms. In lattice notation the full invariant lattice is $\langle d\rangle\perp U(d)^{\oplus 2g_0^2}$, where $U(d)$ is the hyperbolic plane scaled by $d$; symplectic bases on the two curves exhibit the hyperbolic pairs. Its discriminant group is $(\mathbf Z/d)^{1+4g_0^2}$. As another consequence $H^4(X,\mathbf Z)^G=N_G H^4(X,\mathbf Z)$: the fixed lattice is primitive in the unimodular middle lattice; for $a'$ invariant extend its integral functional $(a',-)/d$ on the fixed lattice to the full lattice, represented by $b$. Then $N_G b=a'$ by pairing with the fixed lattice. None of this claims an integral average projector on the whole cohomology.

For a Hodge class, $u$ is an integral $(1,1)$ class on $S$, so an actual divisor class by Lefschetz. This proves integral algebraicity for the invariant Hodge lattice. Equivalently the primitive Hodge lattice is the homomorphism lattice of the Jacobians with form $d\operatorname{Tr}_{H^1}(T_v^\dagger T_u)$. Here $T_u:H^1(C)\to H^1(D)$ is push-pull by $u$, and $\dagger$ uses the principal polarizations; integral homomorphisms of weight-one Hodge structures are induced by homomorphisms of the Jacobians up to the usual contravariance. In symplectic bases $-(u,v)_S=\operatorname{Tr}_{H^1(C)}(T_v^\dagger T_u)$. For nonzero $a$ let

$$ M=-u^2/2=a^2/(2d)\in\mathbf Z_{>0}. $$

Evenness follows from $B$, positivity from Hodge index. For instance the reduced diagonal $u=\Delta-F-G_1$ for $C=D$ has $M=g_0$, hence $J(u)^2=2dg_0$, verifying the signs.

## 3. Effective representatives and total degree, including the boundary $\chi=0$

For a mixed divisor class $w$ and $L$ with $c_1(L)=w+kF+lG_1$,

$$ \chi(L)=(k+1-g_0)(l+1-g_0)+w^2/2. $$

This follows by $K_S\equiv(2g_0-2)H$, $\chi(\mathcal O_S)=(1-g_0)^2$. With $w=z$, $k=l>2g_0-2$ and $(k+1-g_0)^2>d a^2/2$, Serre duality gives $h^2(L)=0$ by negative fiber degree, so $L$ has a section. This verifies the proposed denominator-$d$ result, total cleared degree $4dk$ and twist $d$ (for sextics $24k$ and twist six). The proposed symmetric bound for $d=6$ is exactly $k\ge19$, $(k-9)^2>3a^2$.

**Improvement, using (3).** It suffices to take $w=u$, $k,l\ge g_0$ and $(k+1-g_0)(l+1-g_0)\ge M$, allowing a choice of line bundle with the indicated Chern class. For $p_C:S\to C$, twist on the $D$ side so that the restriction to one fiber is nonspecial. This is possible: a general line bundle of degree $l\ge g_0$ is nonspecial since the dual residual degree is $\le g_0-2$. By semicontinuity $R^1p_{C*}L$ is torsion, and $V=p_{C*}L$ is a vector bundle of rank $l+1-g_0>0$. It has $\chi(V)=\chi(L)+\operatorname{length}R^1p_{C*}L\ge0$. If $\chi(V)>0$ there is a section. If $\chi(V)=0$ and every degree-zero twist had no section, then all those twists would also have zero $H^1$. For any point $p\in C$ one would have $h^0(V(p))=\operatorname{rank}V$ and evaluation would be injective at every $q$ since $H^0(V(p-q))=0$. Thus $V(p)$ would be trivial, contradicting $\deg V(p)=g_0\operatorname{rank}V>0$. Some twist pulled back from $C$ therefore supplies a section even at equality.

For an effective curve cycle $B'\in|L|$ its ruled image $J(B')$ has degree $d(k+l)$, by the ruling integral above. The class

$$ [J(B')]-(k+l)h^2=a $$

has denominator one and **total signed numerator degree counting multiplicities** $\le2d(k+l)$. Represent the correction by cones, so all surfaces lie on $f(x)=0$ in $X$, a single divisor of twist $d$. Symmetrically take $k=l=g_0-1+\lceil\sqrt M\rceil$. Optimizing this nonnegative-$\chi$ construction asymmetrically gives $k+l=2g_0-2+\lceil2\sqrt M\rceil$: split the latter ceiling into its two nearest halves, whose product is $\lfloor\lceil2\sqrt M\rceil^2/4\rfloor\ge M$. Thus the degree bound is

$$ 2d\big(2g_0-2+\lceil\sqrt{2a^2/d}\rceil\big). $$

For $d=6$ this is $12(18+\lceil\sqrt{a^2/3}\rceil)$, or $24(9+\lceil\sqrt{a^2/12}\rceil)$ symmetrically. The zero class needs no surface.

## 4. One smooth irreducible curve and a sharper very-ampleness test

The proposed estimate with $w=z$ is valid. If an integral curve $B'\subset S$ has $c=B'\cdot F$, $e'=B'\cdot G_1$, then $B'_0=B'-e'F-cG_1$ lies in the negative-definite mixed Néron–Severi space. Hence

$$ |w\cdot B'|\le\sqrt{-w^2}\sqrt{2ce'-B'^2}. $$

Adjunction with $p_a\ge0$ gives the proposed weaker bound by $\sqrt{(-w^2)(2g_0+1)}(c+e')$. The claimed Nakai argument includes positive square. Since $dH$ is represented by the very ample $\mathcal O_C(1)\boxtimes\mathcal O_D(1)$, Kodaira vanishing for $L-2dH$ and $L-3dH$ gives regularity of $L-dH$ and hence very ampleness of $L$. Only numerical equivalence of $K_S$ and $(2g_0-2)H$, and of the chosen Segre polarization and $dH$, is needed; do not require that $d$ copies of an arbitrary point on either curve give its hyperplane bundle.

**Sharper.** For a nonfiber curve both $c,e'$ are positive. On its normalization Riemann–Hurwitz bounds the genus below by $1+(g_0-1)\max(c,e')$. Thus

$$ B'^2\ge-(2g_0-2)\min(c,e'),\qquad 2ce'-B'^2\le 2g_0 c e'. $$

For $w=u$ this gives $|u\cdot B'|\le2\sqrt{g_0 M c e'}\le\sqrt{g_0 M}(c+e')$. Fibers have zero mixed pairing. The last constant is sharp for the diagonal and its mixed part. By AM–GM and Nakai, $u+\alpha F+\beta G_1$ is ample whenever $\alpha,\beta>0$ and $\alpha\beta>g_0M$; its square is $2(\alpha\beta-M)>0$.

Let $L$ now have class $u+kH$ and put $t=k-2g_0+2$.

* **Smooth irreducible member is enough:** if $t>1$ and $t(t-1)>g_0M$, then $L-K_S-F_p$ is ample for every fiber of the first projection. Kodaira gives surjective restriction of sections to every fiber. Their degree $k\ge2g_0$ gives generation there, hence $L$ is generated. It is ample, so a general member is smooth by Bertini and connected by $H^1(L^{-1})=0$, thus irreducible.
* **Very ample:** if $t>2$ and $t(t-2)>g_0M$, the same argument works after subtracting any two fibers of the first projection, allowing a double fiber. Here $k\ge2g_0+1$ gives very ampleness on each fiber. Distinct fibers admit independent restrictions. At a point a section of $L(-F_p)$ nonvanishing there as a section of that bundle exists by the double-fiber vanishing; as a section of $L$ it detects the transverse tangent. Together with vertical tangent separation this proves very ampleness. Equivalently take

$$ k>2g_0-1+\sqrt{1+g_0a^2/(2d)}. $$

A smooth irreducible member of positive bidegrees has finite maps to both factors. Its joining $\mathbf P^1$-bundle maps birationally onto one integral surface, injectively off the endpoints and with finite fibers over both endpoint curves. It is therefore the normalization. The surface has class $a+2k h^2$, degree $2dk$, and the corrected signed representative has degree cost $4dk$, still supported on the twist-$d$ join. No smoothness of the image surface itself follows.

As a scale check, in any signed representation **using joining curves** the triangle inequality for $\sqrt{-B_0^2/2}$ and the preceding genus estimate force total degree at least $2d\sqrt{M/g_0}$. For a single effective joining cycle corrected by ambient cones this doubles to $4d\sqrt{M/g_0}$, attained for positive multiples of the reduced diagonal. This is not a lower bound for arbitrary nonjoin surfaces.

## 5. Optional integral extension to two odd-dimensional endpoint hypersurfaces

The saturation argument has an odd/odd version beyond curves. Let the smooth endpoints be hypersurfaces $C^p,D^q$ of the same degree $d$, with $p=2a_0+1$, $q=2b_0+1$, and let $X$ be the split hypersurface of dimension $n=p+q+2=2m$, $m=a_0+b_0+2$. Then

$$ H^n(X,\mathbf Z)_{\rm prim}^{\mu_d}\simeq (H^p(C,\mathbf Z)\otimes H^q(D,\mathbf Z))(-1) $$

via the join, scaling the product form by $-d$. This is an integral cohomological identification, **not** automatic algebraicity of higher Hodge tensors.

For the divisibility lemma every invariant middle class again lifts: all lower cohomology is ambient in even degrees. Normalize by the classes $e^{m-i}h_G^i$ for $0\le i<m$. On $C$ eliminate all terms of ordinary degrees $0,2,\ldots,2a_0$, and on $D$ all through $2b_0$. Indeed, writing $T$ for the formal variable $h_G/e$ merely to record coefficients of these monomials, the two restrictions are reduction modulo $T^{a_0+1}$ and $(T+1)^{b_0+1}$ over $\mathbf Z/d$. The lower hyperplane powers are integral generators by weak Lefschetz. The ideals are comaximal and the total degree is $m$, so Chinese remaindering gives the correction simultaneously. No actual division by $e$ is needed. Products of normalized restrictions vanish by dimension; the same free-pair argument implies $d$ divides every invariant pairing.

In the product blowup, the invariant product summand is ambient by the two projective quotients. In $H^{n-2}(C\times D)$ the only nonambient rational Künneth term is $H^p(C)\otimes H^q(D)$, since the two middle degrees are odd. All ambient generators on the product and on the exceptional base push to multiples of $h^m$ rationally: away from the endpoints the block hyperplanes restrict to $h$, and the join divisor has class $dh$. Corrections supported on an endpoint are ambient by the Gysin sequence, since for the endpoint $C$ the source degree is $p-q-2<p$ and $[C]=h^{q+2}$, and symmetrically for $D$. Thus the orthogonality and unimodularity proof of (1)–(3) applies verbatim. For the rank count put $b_C=b_p(C)$, $b_D=b_q(D)$; then $\chi(\mathbf P^{p+1}\setminus C)=1+b_C$, similarly on the other side. The quotient Euler characteristic is $(1+b_C)(1+b_D)+\chi(C)+\chi(D)=n+1+b_C b_D$, giving the required invariant primitive rank. No even-endpoint analogue is presumed.

# IX.24 · Stable bundles on the cubic-action O'Grady tenfold: constructions and the remaining equality

**Scope after review.** The field acts by similitudes of the **$E$-valued** form; only its norm-one group is used for rational isometries. The strict nonscalar test associated to (5) requires the stated nonscalar target and generic active ray. Use the [direct signed curvature and reflexive argument](../reviews/ix-og-transport-ref.md), not the sign or the unrestricted equality wording in the secondary references discussed there. The [index audit](../reviews/ix-og-index-ref.md) strengthens the good-prime and exceptional-open assertions. The [modification audit](../reviews/ix-og-mod-ref.md) distinguishes one reduced-divisor quotient from thickenings and gives genuine false positives even under complete interpolation. There is no exact semistable nonscalar transport object here.
## Result and limit

I do not get a bundle with the required discriminant. I get actual stable bundles, not just virtual classes, and several ways of reducing the remaining problem to explicit algebraic geometry. In particular:

* On the CM tenfold below, for a good completely split prime \(p\), **every** Brauer class of period \(p\) has index \(p^5\). There are locally free representatives of rank \(r=p^5\); every torsion-free representative of that rank is slope-stable at **every** Kähler class. The proof of the lower bound uses the CM plane, not maximal Mumford–Tate group. On the O'Grady exceptional divisor the generic index drops to exactly \(p^4\).
* Write \(\beta=-\kappa_2=\Delta/(2\operatorname{rk})\), with conventions specified below. After clearing the cycle denominators, for any target \(T_*=C(a)\) there are two actual stable twisted bundles of the same rank, twist and determinant with **difference** of \(\beta\)'s equal to \(rT_*\). There is also an actual untwisted, zero-first-Chern, all-polarizations polystable bundle with \(c_2=2r^2T_*+bH^2\), \(b>0\), for a very ample \(H\). In particular its entire error is one square. There is an actual stable factor with nonscalar transcendental coefficient if \(a\notin\mathbf Q\). The positive square is a genuine error, not a harmless algebraic correction.
* I give an exact, fixed-determinant Plücker-section criterion for removing an error by a single quotient on the exceptional divisor. Rank drops and negative corrections really occur. There are strong fibre and mixed-direction sign obstructions; changes supported over a proper subset of the support-fibration base cannot fix the positive-square example. An arbitrary minimal-rank reflexive representative can be sought as a kernel of a pure divisorial quotient of a fixed reference bundle, up to line twist.
* In the untwisted problem it suffices to construct a **semistable torsion-free** sheaf with one numerical equality and a scalar exclusion at a generic active ray. There are two exhaustive constructions reducing this to rank tests on sections. A convexity argument forces unexpected interpolation equalities on the data; merely realizing the cycle by a degeneracy locus is insufficient. The untwisted test also detects a solution coming from any twisted reflexive sheaf via its endomorphism sheaf.

The distinction is between transporting an actual projectively hyperholomorphic object and subtracting the Chern classes of two objects which need not be hyperholomorphic. No transport of such a difference, variational Hodge assumption, or unobstructed all-order deformation is used.

## 1. The marked tenfold and the degree-four test

Start with a degree-two Picard-one K3 surface \((S,h)\) with Hodge endomorphism field of \(T=h^\perp\) a totally real cubic \(E\). Let \(X=\widetilde M_{(2,0,-2)}(S,h)\) be the O'Grady resolution. In the marking write \(V=H^2(X,\mathbf Q)=T\perp N\), \(N=\langle2\rangle\perp A_2(-1)\) over \(\mathbf Q\). The form \(q\) is the primitive Beauville form, positive on Kähler classes, and \(q(x)=q(x,x)\). We use the self-adjoint action of \(E\) on all of \(V\): the extra rank three is a trace line for \(E\), isometric to \(U\perp\langle-6\rangle\) over \(\mathbf Q\). For example take trace coefficient \(-6/f'(t)\) for a primitive element with minimal polynomial \(f\), its middle root at the distinguished embedding. In the basis \(1,t,t^2\) the trace pairing has isotropic first vector, \(q(1,t^2)=-6\), \(q(t)=-6\); splitting the hyperbolic plane gives the claimed form. Conjugate by a rational isometry to put the positive eigenline in the Kähler cone. This uses real transitivity and density near the identity by the orthogonal Cayley transform. The three real summands \(V_i\) have dimensions 8 and signatures \((3,5),(0,8),(0,8)\); index 0 is active. The original oriented period \(P\subset T_0\).

Take an \(E\)-plane \(F\subset T\) positive at 0 with \(Q=F_0\) sufficiently close to \(P\), and take the corresponding nearby marked tenfold \(Y\). Here “plane” means dimension two over \(E\). This is a CM specialization. Indeed no nonzero rational vector of \(F\) has zero projection to \(F_0\). Thus \(F=T(Y)\) has rational dimension six and \(M=\mathrm{NS}(Y)_{\mathbf Q}=F^\perp\) has dimension eighteen. Diagonalize the \(E\)-bilinear form on \(F\) as \(\langle d_1,d_2\rangle\); the quadratic extension \(K=E(\sqrt{-d_1d_2})\) acts by similitudes of the $E$-valued form and its norm-one elements by isometries. The rational algebraic envelope of the Hodge circle on \(F\) is the product of the three special orthogonal groups of the conjugate planes after splitting. Indeed the real circle rotates just \(F_0\); the corresponding algebraic Lie line and its Galois conjugates give all three factors, and the circle lies in the restriction of scalars of the orthogonal torus. This proves also that the self-adjoint Hodge endomorphisms of \(F\) are precisely \(E\). There is no Hodge cross term \(F\leftrightarrow M\).

We may take \(Y\) to be the nearby resolution for a marked genus-two K3 \(S'\) of period \(Q\). Here is care about the chamber. The polarization remains ample, and for \((2,0,-2)\) a nonproportional equal-polynomial rank-one summand would have first Chern class \(D\ne0\), \(D\perp h\), \(D^2\ge-4\) by the Mukai bound. These bounded-norm negative hyperplanes are locally finite in the polarized period domain (on a compact set the negative norms on the negative complements are uniformly definite); none passes through the old point. Use the relative reduced blow-up and Mukai marking in [Perego–Rapagnetta, §§2.2, 3, in particular Propositions 2.22–2.23 and Theorems 1.6–1.7](https://arxiv.org/pdf/1008.0190). Equivalently restrict the local polarized deformation to a small disk joining the two periods. The relative local-product and blow-up argument is local on that disk. The Mukai map is compatible with parallel transport. Local Torelli in the chosen chart gives this branch of the marked period, not just a model with a Hodge isometry. For claims using only birational invariants one can instead use [Onorati, Theorem 5.4 and the global Torelli corollary](https://arxiv.org/pdf/2002.04129). The exceptional-divisor calculations below concern the actual resolution, not a tacit identification of strict transforms through arbitrary flops.

For a \(q\)-self-adjoint rational operator \(B\), let \(C(B)\) be the cup product of its symmetric tensor obtained by raising an index with \(q^{-1}\). In particular \(C(v\otimes q(v,-))=v^2\). Write \(A_a\) for multiplication by \(a\in E\), \(a_i\) its conjugates, \(C(a)=C(A_a)\), and \(C(1)=C(\mathrm{id})\). The lattice has rank 24 and absolute determinant 3; \(b_4=300\) and the Fujiki constant is \(c=945=9!!\). See [Rapagnetta, table and OG10 computation](https://arxiv.org/pdf/math/0606409) and [de Cataldo–Rapagnetta–Saccà, Theorem A](https://arxiv.org/pdf/1905.03217). Pairing the ten factors in Fujiki's identity gives
\[
 \int C(B)v^8=\frac c9 q(v)^3\bigl(\operatorname{tr}(B)q(v)+8q(Bv,v)\bigr). \tag{1}
\]
The right side detects \(B\) (trace the putative kernel); by dimensions \(C:\operatorname{Sym}^2 V\to H^4\) is an isomorphism. Consequently the rational Hodge classes here are exactly \(C(E)+\operatorname{Sym}^2M\), a direct sum. The decomposition of a class \(Z\) as \(C(a)+R\) is unique: read \(a\) off on \(F\), then subtract its action on **all** of \(V\). In particular a scalar on \(F\) is not a nonscalar solution.

All these seed classes are algebraic. On the K3 with transcendental space \(F\), the norm-one isometries of \(K/E\), extended by the identity on the algebraic part, are algebraic by [Buskin, rational Hodge isometry theorem](https://arxiv.org/abs/1510.02852). Their rational span contains \(E\): for instance the torus acts with six distinct characters after splitting, and its rational points are Zariski dense by the Cayley parametrization. The algebra spanned by the group therefore separates the six coordinates. Use the algebraic projectors off divisors and off degrees 0 and 4 on the K3. The Donaldson/Mukai map is induced on the transcendental part by a correspondence: take the normalized quasi-universal expression on the stable open set as in [Perego–Rapagnetta, §3.2](https://arxiv.org/pdf/1008.0190), then close the cycle in the product with the resolution. A degree-two ambiguity supported on the complement is a divisor class and receives no Hodge map from \(F\). Apply the correspondence to both factors of the isometry tensor and cup on the tenfold. Complete the algebraic block by divisor products. This argument is special to the CM seed.

Choose an active Kähler class \(\omega\in M_0\) close to the old one, normalize \(q(\omega)=1\), and take a unit \(p_0\in Q\). Write
\[
 d(L)=q(\omega,L),\qquad
 \epsilon(Z)=\frac9{8c}\int Z(\omega^8-p_0^8).
\]
The slope used below is \(d(c_1)/\operatorname{rk}\); the usual Kähler slope differs by the positive constant \(c\). Then
\[
 \epsilon(L_1L_2)=d(L_1)d(L_2),\quad
 \epsilon(C(a))=0,\quad
 \epsilon(C(B))=q(B\omega,\omega)-q(Bp_0,p_0). \tag{2}
\]
The first identity is for divisor classes. We often take the coordinates of \(\omega\) in an algebraic basis of \(M_0\) linearly independent over \(\overline{\mathbf Q}\), possible in any open cone, unaffected by normalization. Call this a generic active ray. In particular \(d(D)\ne0\) for every nonzero rational divisor. This is a choice of nearby ray, **not** an assertion about the original rank-three eigenline at a Picard jump. All-polarization constructions work at that original ray too. Stability of a fixed sheaf at a ray persists nearby: embed the untwisted sheaf in a sum of \(\mathcal O(mH)\)'s, so for a rank-\(j\) subsheaf the class \(jmH-c_1\) is effective. Degrees of effective divisors bound their norms locally uniformly, by evaluating against \(\omega\pm t e_i\) still Kähler for a basis \(e_i\) of the real divisor space and using Fujiki. Only finitely many possible first Chern classes can destabilize in a small neighborhood. For a twisted sheaf apply this argument to \(\mathcal Hom(G,G')\subset\mathcal End(G)\), the ordinary slope test for twisted stability. No such general openness assertion is needed for a merely semistable sheaf.

## 2. What suffices to transport

Use \(\kappa(G)=\mathrm{ch}(G)\exp(-c_1(G)/r)\), \(r=\operatorname{rk}G\), and
\[
 \beta(G)=-\kappa_2(G)=\frac{c_1(G)^2}{2r}-\mathrm{ch}_2(G)
   =c_2(G)-\frac{r-1}{2r}c_1(G)^2 . \tag{3}
\]
For twisted sheaves use the root of the character of the ordinary derived \(r\)-fold tensor times inverse determinant, with positive constant term. In degrees at most four a reflexive sheaf can be computed on its bundle locus, whose complement has codimension at least three. In particular \(\Delta(G)=c_2(\mathcal End G)=2r\beta(G)\) for reflexive \(G\). For torsion-free nonreflexive sheaves use (3), not the underived endomorphism formula. Tensoring bundles gives \(\beta(G\otimes J)=\operatorname{rk}(J)\beta(G)+r\beta(J)\), and dualizing a bundle preserves \(\beta\).

**Signed inequality.** For a slope-stable, possibly twisted reflexive \(G\), \(\epsilon(\beta(G))\ge0\), with equality implying projective hyperholomorphicity for the metric of \(\omega\). Here and below the twistor forms are normalized for the *same* metric. One way to see the sign is to use the admissible Hermite–Einstein connection and its trace-free curvature, an endomorphism-valued primitive \((1,1)\) form. The rotated \((1,1)\) piece is still primitive, since the original curvature is orthogonal to the other two Kähler forms. In the real primitive degree-two pairing against a Kähler form to the eighth power, the \((1,1)\) and real \((2,0)+(0,2)\) pieces have opposite signs. With (3) the original integral is a positive constant times squared norm; the rotated one subtracts twice the rotated non-\((1,1)\) norm. Vanishing of the difference leaves curvature of type \((1,1)\) for both structures, hence invariant under the generated quaternionic rotations. One only needs the signed inequality, not an equality claim for an absolute value. See [Verbitsky, §3.4, Claims 3.21–3.23 and Corollary 3.24](https://arxiv.org/abs/alg-geom/9712012) and [Markman, §§2 and 6, notably Proposition 6.6, Construction 6.9, Corollary 6.12 and Remark 6.13](https://arxiv.org/pdf/1105.3223) for the reflexive, endomorphism and twisted formulations. Equivalently apply the untwisted curvature argument to the polystable endomorphism sheaf of slope zero. Do not reverse \(\kappa_2\) and \(-\kappa_2\).

For \(\beta(G)=C(a)\), nonzero, stable at an active class, the following are necessary:
\[
 a_0\ge a_i\ (i=1,2),\qquad 2a_0+a_1+a_2>0. \tag{4}
\]
Indeed vary \(\omega\) to \(\sqrt{1+s^2}\,\omega+s e_i\) with \(q(e_i)=-1\), \(e_i\in M_i\), using stability openness. The difference (2) becomes \(s^2(a_0-a_i)\). The second inequality is the positive curvature energy at \(\omega\) by (1); a zero energy implies zero class. For a nonscalar the first two inequalities are strict since \(E\) is cubic. For a nonzero rational isotropic \(\lambda\),
\[
 q(A_a\lambda,\lambda)=\sum_{i=1,2}(a_i-a_0)q(\lambda_i)>0,
 \quad \int C(a)\lambda^5 H^3=\frac{8c}{63} q(A_a\lambda,\lambda)q(\lambda,H)^3. \tag{5}
\]
All conjugate projections of a nonzero rational vector are nonzero. The coefficient follows from the \(t^3\) term of (1) at \(\lambda+tH\) divided by \(\binom83\). Thus a fibrewise projectively flat bundle for an actual Lagrangian fibration cannot be the answer. This is not a claim that minimal twisted rank implies fibrewise projective flatness.

**The rational rotation envelope.** For a generic active ray the smallest rational algebraic group containing the rotations of \(Q+\mathbf R\omega\), acting trivially on its orthogonal, has connected Lie algebra \(\operatorname{Res}_{E/\mathbf Q}\mathfrak{so}(V,\Phi)\), where \(q=\operatorname{Tr}\Phi\). Indeed its Lie algebra contains \(p_j\wedge\omega\) for an algebraic basis \(p_1,p_2\) of \(F_0\). Every rational linear equation defining the Lie algebra then annihilates \(p_j\wedge M_0\) by the independence of the coordinates. Brackets give all \(\mathfrak{so}(V_0)\), and Galois gives the other factors. The reverse inclusion follows from the action. In particular \(V\) is rationally irreducible and the rational fixed degree-four classes are precisely \(C(E)\). The same conclusion for a stable sheaf at equality follows even without calculating the group: write \(\beta=C(B)\), \(B|_F=a\), and minimize (2) over nearby Kähler directions. Equality forces \(B\omega=a_0\omega\); coordinate independence and Galois force \(B=A_a\).

**Semistable reduction.** Let \(J\) be untwisted torsion-free slope-semistable at a generic active ray. Take a saturated slope Jordan–Hölder filtration, denote the quotient hulls by \(G_i\), their ranks by \(r_i\), their normalized first classes by \(x_i\), and that of \(J\) by \(x\). Then
\[
 \beta(J)=\sum_i\beta(G_i)+[Z]-\frac12\sum_i r_i(x_i-x)^2, \tag{6}
\]
with \(Z\) the effective codimension-two defect of the quotients in their hulls. This is additivity of \(\mathrm{ch}_2\). Equal slope removes the square terms in \(\epsilon\); genericity removes them as classes. Wirtinger's inequality gives \(\epsilon([Z])\ge0\); equality forces each component trianalytic, since the tangent planes on the regular loci are complex for both structures. Thus \(\epsilon(\beta(J))\ge0\), with equality forcing each \(G_i\) projectively hyperholomorphic.

Here the trianalytic error in (6) is **scalar**. For clarity, the argument is as follows. By the trianalytic normalization theorem and the hyperkähler decomposition, normalize an irreducible component and take a finite étale cover which is a product of a torus and irreducible hyperkähler manifolds, with the induced triholomorphic immersion; see [Soldatenkov–Verbitsky, §§1–2, including Theorems 1.2, 1.12, 1.13](https://arxiv.org/pdf/1409.1100) and [Verbitsky on trianalytic subvarieties](https://arxiv.org/abs/alg-geom/9403006). On any positive-dimensional factor the restriction of \(V\) is injective: the rational kernel is rotation-invariant, and the Kähler form restricts nontrivially. A K3 factor is impossible by \(22<24\). A torus factor of complex dimension at most 8 is impossible too. The rational algebraic envelope of rotations on its \(H^1\) preserves the rational subspace \(V\subset\wedge^2 H^1\); its image there is the envelope just computed (algebraic group images are closed and minimality gives both inclusions). A Levi algebra therefore contains over \(\mathbf C\) a copy of \(\mathfrak{so}_8^3\) acting faithfully on \(H^1\). Even the smallest faithful representation has dimension at least 24: each simple factor costs at least 8, and nontrivial tensor factors only increase the cost. But \(\dim H^1\le16\). The remaining dimension partitions are 8 and 4+4. Thus \(\int_Z v^8\) for one component is a nonzero constant times a square polynomial by Fujiki on the factors. By (1) it is \(q^3\) times a quadratic polynomial. Irreducibility of \(q\) forces the latter to be a multiple of \(q\). Equation (1) now proves the scalar assertion.

Consequently **it suffices that \(\epsilon(\beta(J))=0\) and \(\beta(J)\notin\mathbf Q C(1)\)**. One stable reflexive hull then has the required class. Conversely the endomorphism sheaf of any successful twisted stable reflexive object is an untwisted polystable witness (if needed perturb the active ray first). This is why the semistable tests below lose no candidate of the requested type.

**Justification of the transport implication.** At the generic active starting point each summand of the slope-zero polystable endomorphism sheaf has first class zero, by genericity. Along a twistor line whose real three-space is in \(V_0\), every \(C(a)\) stays Hodge. Use [Markman, Definition 6.16, Lemma 6.15, Proposition 6.17(1), and §§6–7](https://arxiv.org/pdf/1105.3223). One may work with the reflexive endomorphism algebra, with reflexive restrictions on subsequent fibres. The statement needed is parallel transport of its degree-four class and projective stability at the Picard-zero joints, not flatness of all naive restrictions of a singular family. Codimension at least three is invisible to degree four. The destination ordinary coherent endomorphism sheaf is algebraic by GAGA and its Chern class is algebraic.

Explicitly one can take orthonormal bases \(q_1,q_2\) and \(p_1,p_2\) of the close periods \(Q,P\) in close correspondence, and \(u=\omega+q'\) for a sufficiently small \(q'\in Q\) avoiding all rational orthogonality hyperplanes. This is possible since no nonzero rational vector is orthogonal to \(Q+\mathbf R\omega\). Use successively \(Q+\mathbf R u,\langle q_2,p_1,u\rangle,P+\mathbf R u\) with joints \(\langle q_2,u\rangle,\langle p_1,u\rangle\). They are positive, the joints have Picard zero and hence no wall, and the projected Kähler directions at the endpoints lie in the prescribed open cones by closeness. The marked lifts agree at the Picard-zero joints. This transports to the original branch \(X\). For ample \(H\) on \(X\), polarizing (1) gives for \(x,y\in T\)
\[
 \int_X C(a)H^6xy=\text{a rational scalar}\ q(x,y)+\frac{2c}{63}q(H)^3 q(A_ax,y).
\]
Compose the algebraic Donaldson correspondence and its transpose with the diagonal on \(X\) capped by the transported class and \(H^6\). Subtraction of a scalar and the elementary projectors on the K3 recovers a nonscalar algebraic self-correspondence if the seed is found.

## 3. A source of automatic stability at this CM point

We give the proof because a rank equal to the **period** is not available here. Fix a sufficiently large rational prime \(p\) splitting completely in the normal closure of \(K\). Exclude primes dividing the lattice discriminants, the finite gluing indices, denominators of the decompositions and orders, torsion in \(H^3\), and the fixed degrees specified below. Such primes exist by Chebotarev. In particular \(p>5\). We give formulas for period \(p\); the index argument works with \(p^m\) throughout. The Brauer classes are cohomological torsion, algebraic by Kummer comparison; [de Jong's proof of Gabber's theorem, Theorem 1.1](https://www.math.columbia.edu/~dejong/papers/2-gabber.pdf) supplies a twisted vector bundle. At these primes Kummer and the exponential sequence identify period-\(p\) classes with nonzero elements of \((H^2(Y,\mathbf Z)/\mathrm{NS})/p\).

### 3.1. The lower bound from three split CM pairs

Let \(G\) be an \(\alpha\)-twisted vector bundle of rank \(s\). Lift the twist to a \(\mu_p\)-cocycle and choose a smooth untwisting; it exists because the topological obstruction in \(H^3\) vanishes. Write \(\widehat G\) for the ordinary smooth bundle and \(u=c_1(\widehat G)/s\). The \(F\)-projection of \(u\) has exact denominator \(p\) over \(\mathbf Z_p\). Indeed the smooth untwisting line on the gerbe has \(p\)-th power an ordinary smooth line with class \(b\) representing the chosen Kummer lift up to sign; thus \(\mathrm{ch}(\widehat G)e^{-b/p}\) is Hodge. This follows also by taking the \(p\)-th tensor power, now algebraic after removing that smooth line, and taking the positive root of the character. In particular \(u-b/p\) is a rational divisor class. The sign of the lift is immaterial. Independently \(\kappa_i(G)\) are Hodge by the determinant normalization.

Over \(\mathbf Z_p\) the three \(F_j\) are orthogonal unimodular hyperbolic planes after the finite exclusions: the CM quadratic algebra splits at each place. Choose an isotropic basis vector \(w\) of one such pair for which \(q(u,w)\) has valuation \(-1\). Since a Hodge class \(Z\) of degree \(2i\) yields a Hodge-circle-invariant polynomial \(\int Z x^{10-i}\), on splitting it is a polynomial in the quadratic norms of the three pairs and the coordinates in \(M\). In particular a monomial with five occurrences of \(w\) requires at least five other arguments in the opposite weight of that same pair. Expanding \(\mathrm{ch}(\widehat G)=e^u\kappa(G)\) gives
\[
 \int_Y \mathrm{ch}_5(\widehat G)w^5=\frac{s}{5!}\int_Y u^5 w^5=s q(u,w)^5 . \tag{7}
\]
The last identity counts the \(5!\) pairings; all other terms have too few opposite weights. The left hand side is \(p\)-integral. Hence \(p^5\mid s\). The same proof gives \(p^{5m}\) for period \(p^m\).

This bound applies to the generic division-algebra index. Indeed the index is the gcd of locally free twisted ranks here: a generic simple module of twisted rank the index extends to a coherent lattice using the Azumaya algebra, and resolves by twisted locally free sheaves. For the latter, use a fixed twisted bundle \(P\), apply global generation to \(P^*\otimes J(nH)\), and iterate the evaluation surjections by sums of \(P(-nH)\). After at most the dimension many syzygies local regularity gives a locally free kernel. The other divisibility is immediate at the generic point. This avoids inferring existence of a minimal vector bundle merely from the definition of index. The calculation (7) is specific to the CM seed; compare the more general Hodge-index strategy in [Bottini–Huybrechts, §§2–3](https://arxiv.org/pdf/2512.15131). It does not assume their maximal-group hypotheses here.

### 3.2. Upper bound and actual bundles

A support-fibration model is \(R=\widetilde M_{(0,2h,2)}(S',H')\), with \(H'\) generic. The generic condition is available: for a nontrivial equal-reduced-polynomial summand the support class is effective with effective complement bounded by \(2h\), hence has finitely many possibilities, and the Euler characteristic must be 1. Avoid the resulting nontrivial slope hyperplanes. Over a smooth member \(C\in|2h|=\mathbf P^5\) the fibre is \(\mathrm{Pic}^6 C\), genus 5. The degree-two polarization is the nearby double-plane polarization, so general conic pullbacks are smooth. See [de Cataldo–Rapagnetta–Saccà, §§3–4](https://arxiv.org/pdf/1905.03217) for the support model; the generic smooth-curve statement does not require Picard rank one. Tensor by \(e^h\) sends \((1,0,-1)\) to \((1,h,0)\) and swapping first and last coordinates gives \((0,h,1)\). These integral Mukai Hodge isometries put a unimodular \(H^2(S',\mathbf Z)\) into the orthogonal used for \(R\). Its complement in the OG10 lattice is negative even rank two of determinant 3, hence \(A_2(-1)\). Thus \(R\) and \(Y\) are birational by the Torelli corollary cited in §1.

[Huybrechts, Theorem 0.3 and §2.5](https://arxiv.org/pdf/2411.17604) gives the upper bound for the support fibration after excluding its fixed integer; the base here is smooth. Here is a more elementary alternative keeping the coprimality transparent. There is a dominant generically finite rational map
\[
 (S')^5\dashrightarrow R,\qquad (x_1,\ldots,x_5)\mapsto
 (C,\mathcal O_C(2x_1+x_2+\cdots+x_5)).
\]
Five general points determine the member of \(|2h|\). Conversely on a general smooth \(C\), five general points impose independent conditions on \(H^0(K_C)\); the restriction of \(|2h|\) modulo the defining section is canonical. The weighted Abel map has full differential there, since the evaluation columns have simply been scaled by nonzero integers. This proves the assertion; exclude the degree of this map. Pull back to the product, using the unramified Brauer group, or extend a Kummer lift over the codimension-two indeterminacy set by purity. By Künneth and \(H^1(S')=0\) the class is a sum from the five surfaces. The surface period-index theorem of de Jong gives index dividing \(p\) on each; tensor the generic representatives and use index divisibility under finite extension of degree prime to \(p\). Compare [Huybrechts, Corollary 3.7 and §3.5](https://arxiv.org/pdf/2411.17604), which also give this argument for products of surfaces and the Hilbert-scheme bound used below. In both arguments index and period are unchanged by passing between smooth projective birational models, by the unramified description. These are good-prime arguments, not an unrestricted period-index conjecture; see [Belmans–Hotchkiss for counterexamples to the latter](https://arxiv.org/abs/2608.09436).

Combining gives \(r=\operatorname{ind}(\alpha)=p^5\). Write a twisted algebraic K-class of rank \(r\) as \([P]-[Q']\) with both locally free by the resolution just described. For large \(m\) a general morphism \(Q'(-mH)\to P\) is a subbundle injection: the ordinary Hom bundle is generated, and the bad matrix locus has codimension \(r+1>10\) in every fibre. Incidence dimension gives an empty bad locus. Its quotient is an actual twisted vector bundle \(U\) of rank \(r\). Every nonzero torsion-free twisted subsheaf has generic rank a multiple of \(r\), so stability is automatic at every Kähler class. Analytic subsheaves do not give extra tests on the projective manifold, by GAGA after Morita. **The negative twist has changed the K-class.** The rank, not the originally chosen higher character, has been realized.

### 3.3. Integral filters on a prospective minimal solution

For \(s=r\), use \(w^4 y\), \(y\in M_{\mathbf Z_p}\), instead of \(w^5\) in (7). The normalized first term \(\kappa_1\) vanishes, and all \(i\ge2\) have too few opposite weights. Thus \(r q(u,w)^4 q(u,y)\) is integral. Consequently \(pu\) is integral in the full lattice, or \(p^4\mid c_1(\widehat G)\). Write \(\beta(G)=C(B)\) and \(B|_{F_j}=\lambda_j\). Now test with \(w^3 y^2\), taking \(y\) in \(M\) or in another CM pair. The leading \(r u^5/5!\) is integral and the only other possible term is \(-\beta u^3/3!\). In (1) polarized, each \(w\) pairs with a different \(u\). The distinguished \(B\)-pair can be any one of the three such pairs or the \(y,y\) pair. Hence
\[
 (\operatorname{tr}B+6\lambda_j)q(y)+2q(By,y)\in p^3\mathbf Z_p . \tag{8}
\]
For a target \(B=A_a\), the restriction to \(M\) already sees all three eigenvalues. Subtracting the tests in unimodular directions makes them congruent modulo \(p^3\); the common coefficient is then killed by \(24+6+2=32\), a unit. Thus \(A_a\in p^3\operatorname{End}(V_{\mathbf Z_p})\). The same conclusion for general \(B\) holds if the period lift has a nonzero residue in at least two of the split pairs: each chosen \(j\) forces the other two eigenvalues and \(B|_M\) congruent to one scalar, by polarization. These tests use no conjectural integral Hodge result. They apply to reflexive sheaves as well by a twisted resolution, with topological Chern characters of the resulting K-class.

## 4. Giving the stable bundles a controlled nonscalar coefficient

Here and below \(T_*\) denotes an integral algebraic cycle class after clearing denominators, not the K3 transcendental space. Choose it to be a nonscalar \(C(a)\), with signs as in (4) if desired (weak approximation in \(E\)). For **any** integral algebraic codimension-two cycle class \(T_*\), write a K-class of rank zero, first class zero and second character \(-T_*\) as \([A]-[B']\), with \(A,B'\) ordinary bundles of equal rank \(N\). Use signed structure sheaves of the components and finite resolutions; the degree-four character is the cycle with its generic lengths. Add the same inverse determinant line to both to arrange \(c_1(A)=c_1(B')=0\). Equalize ranks for different choices of \(T_*\) by adding trivial summands on both sides. For the fixed minimal twisted \(U\) of §3, form the general map
\[
 U\otimes B'(-kH)\longrightarrow U\otimes(A\oplus\mathcal O_Y).
\]
As before, for \(k\gg0\) it has an everywhere locally free cokernel \(V_{T_*}\) of rank \(r\), automatically stable. In K-theory the ordinary multiplier has rank one, first class \(NkH\), second character \(-T_*-Nk^2H^2/2\). Therefore
\[
 \boxed{\ \beta(V_{T_*})=\beta(U)+rT_*+\frac{rN(N+1)}2 k^2H^2.\ } \tag{9}
\]
Taking the same \(N,k\) for \(T_*\) and for 0 gives the claimed difference and equal determinants. In particular at least one has nonscalar transcendental coefficient; more generally (9) realizes a translate of a full cleared lattice there. This is not an assertion of exact divisibility of an arbitrary unscaled prescription.

Let \(m=2r^2\), \(D_U=c_2(\mathcal End U)\). Take one bundle in (9) for the integral cycle \(T_*-D_U\) and \(m-1\) for 0. The ordinary direct sum \(J\) of their endomorphism bundles is polystable of slope zero for each polarization by [Markman, Proposition 6.6](https://arxiv.org/pdf/1105.3223). Addition gives exactly
\[
 c_1(J)=0,\qquad c_2(J)=2r^2T_*+bH^2,\qquad b=m r^2 N(N+1)k^2>0. \tag{10}
\]
There must be a stable summand with nonscalar coefficient on \(F\), since at a generic active class all summands have first class zero. This last assertion concerns the coefficient, not zero defect. The error in (10) has strictly positive \(\epsilon\) and cannot be subtracted in the hyperholomorphicity criterion.

There is a useful no-go even for small twists. If the **ordinary** map \(B'(-kH)\to A\oplus\mathcal O\) can be chosen injective with full fibre rank outside codimension two, its cokernel is rank-one torsion-free (the one-step locally free resolution rules out higher-codimension torsion). Its \(\beta\) is an effective codimension-two class. In (9) the increment over \(\beta(U)\) is then \(r\) times that class. Equality of the final defect to zero requires both the old defect and the effective defect to vanish; the increment is scalar by §2. The argument applies to the K-class regardless of the actual amplified map. Thus a genuinely new amplified construction at equality would need the ordinary matrix problem to fail this rank condition. For large twists the ordinary condition holds generically, exactly as the explicit positive sign predicts.

## 5. Divisorial modifications: real index drop, signs and an exact test

### 5.1. General criterion without any new stability question

Fix \(U\) as above. Any pure ordinary-dimension-nine twisted quotient \(U\twoheadrightarrow A\) has a reflexive kernel \(V'\) of rank \(r\). Indeed purity gives depth at least one at non-generic support points, and the depth lemma gives \(S_2\) for the kernel. It is stable for all classes. Conversely **every** minimal-rank twisted reflexive sheaf occurs this way up to line twist, allowing the zero quotient: choose an isomorphism at the generic point with \(U\), clear poles by twisting the source by \(-mH\), and extend across codimension two by reflexivity. The cokernel is pure by the same depth argument for two reflexives. No smoothness or reducedness of the support is required.

For an entirely ordinary calculation fix any locally free twisted \(P\) of rank \(e\), \(b_1=c_1(P^*\otimes U)\), \(D_A=c_1(P^*\otimes A)\). Then
\[
 \beta(V')-\beta(U)=\frac1e\left(\mathrm{ch}_2(P^*\otimes A)-\frac{b_1D_A}{er}+\frac{D_A^2}{2er}\right). \tag{11}
\]
This follows by subtracting (3) for the two ordinary rank-\(er\) terms and canceling \(r\beta(P)\). One can take \(P=U\). Thus the full minimal-rank problem for this twist is a quotient problem with one real numerical equality (2) and a scalar exclusion, not a stability problem. It is not asserted to be bounded over all Hilbert polynomials.

For a prime Cartier divisor \(i:D\hookrightarrow Y\), smooth in codimension one on itself, let \(A=i_*J_D\), \(J_D\) torsion-free of generic twisted rank \(k\) on \(D\). In degrees at most four one can discard subsets of codimension at least two on \(D\). Put
\[
 \xi=\frac{1}{r}c_1(U^*|_D\otimes J_D)=c_1(J_D)-\frac{k}{r}c_1(U)|_D
\]
where the latter expression uses compatible local lifts. GRR gives the correction
\[
 \boxed{\ \beta(V')=\beta(U)+i_*\xi-\frac{k(r-k)}{2r}D^2.\ } \tag{12}
\]
Indeed the degree-four term of a divisor pushforward is \(i_*c_1-kD^2/2\), and the square of the new determinant contributes \(+k^2D^2/(2r)\) in addition to the mixed term. The negative coefficient is real. For \(k=r\) the generic quotient on the reduced divisor is the whole restriction, so the kernel is \(U(-D)\) when the quotient is torsion-free on \(D\); the correction vanishes as it should.

### 5.2. The O'Grady divisor on the actual seed and on the support model

Write \(D\) for the reduced O'Grady exceptional divisor, \(M'\) for the primitive half-vector moduli space. On \(Y\), \(M'=(S')^{[2]}\); on \(R\), \(M'=M_{(0,h,1)}(S',H')\), birational to \((S')^{[2]}\) by the ordinary degree-two Abel map on the unique genus-two curve through two general points. The choice of \(H'\) can avoid the half-vector walls as well. The singular stratum is \(\operatorname{Sym}^2 M'\). Off its diagonal, \(D^\circ\) is a smooth conic bundle (analytically a \(\mathbf P^1\)-bundle); over the diagonal the fibre is a smooth three-dimensional quadric. Thus the omitted part has dimension 7, codimension two on \(D\) and three on the tenfold. See [Lehn–Sorger, §4](https://arxiv.org/pdf/math/0504182) and [de Cataldo–Rapagnetta–Saccà, Fact 4.1.1](https://arxiv.org/pdf/1905.03217). In particular \(D\) is normal by the Cartier and codimension-one smoothness properties. The generic ruling \(C\) satisfies \(D\cdot C=-2\), and \(q(D)=-6\); see [Perego, Theorem 2.2](https://arxiv.org/pdf/0903.3211) and [Onorati, §1](https://arxiv.org/pdf/2002.04129). On \(R\) this divisor is vertical over the reducible conics: the support of a direct sum is the union of the two genus-two members.

Restriction \(H^2(Y,\mathbf Q)\to H^2(D^\circ,\mathbf Q)\) is an isomorphism, and similarly on \(R\). It is injective by cupping with \(D\): the omitted set has codimension three in the tenfold and multiplication by a nonzero degree-two class is injective into \(\operatorname{Sym}^2V\). The off-diagonal base has second Betti number 23 by the ordered degree-two cover and Künneth, since the diagonal upstairs has codimension four and \(H^1(M')=0\). Leray for the conic adds at most one. These are maps of Hodge structures, so every rational \(\xi\) in (12) comes from a unique \(L\in M\). In particular **this divisor cannot change the coefficient on \(F\) at all**, not even the scalar part.

Here is the exact index calculation on \(D\). Pull a Kummer lift to the ordered cover over \((M'\times M')\setminus\mathrm{diag}\). The mod-\(p\) cohomology of degree two on the conic bundle comes from the base plus an algebraic fibre-degree generator: \(-D\) has degree 2, a unit mod \(p\), so this follows directly from Leray–Hirsch. On the base, omission of the diagonal does not affect \(H^2\) and there is no \(H^1\otimes H^1\). The Brauer class is therefore a sum of two pulled-back classes on \(M'\), each of index dividing \(p^2\) by [Huybrechts, Corollary 3.7](https://arxiv.org/pdf/2411.17604) and birational invariance. The ordered cover has degree two. Thus the generic index divides \(p^4\).

For the opposite divisibility, more generally let \(D\) be any prime divisor with \(q(D,H_0)\) a \(p\)-unit for some integral divisor \(H_0\). Resolve it, \(f:\widetilde D\to Y\), and work with any twisted vector bundle of rank \(k\) there. Take the lift \(b/p\) of §3 so that \(q(b/p,w)\) has valuation \(-1\). The positive-degree terms of \(\mathrm{ch}(\widehat J)e^{-f^*b/p}\) are Hodge. Push them to the tenfold after multiplying by \(f^*H_0\): in the test with \(w^4\) they have at most three remaining opposite weights and contribute zero. Therefore
\[
 \int_{\widetilde D}\mathrm{ch}_4(\widehat J)f^*(w^4H_0)
 =\frac{k}{4!}\int_Y D H_0 (b/p)^4 w^4
 = k q(D,H_0)q(b/p,w)^4 . \tag{13}
\]
The only pairings match all four \(w\)'s to the lift and the two divisors to each other. Integrality and the rank-gcd argument give \(p^4\mid\operatorname{ind}(\alpha|_{\mathbf C(D)})\). For the exceptional divisor take \(H_0=D\). This proves equality, on both models. For an arbitrary ample divisor (13) is only a lower bound.

### 5.3. What a negative correction does and does not show

There are actual elementary transformations of rank \(0<k<r\) here. Extend a generic rank-\(p^4\) module to a torsion-free twisted sheaf on \(D\), and take its hull there. A general map from \(U|_D\) to this sheaf twisted by \(nH\) is onto outside codimension two on \(D\) for \(n\gg0\): Hom is generated and the failure locus in a fibre has codimension \(r-k+1\). Take the image to have a true pure quotient without changing (12). Its correction has \(\epsilon\) tending to \(+\infty\) as \(n\) increases, with leading term \(kn d(D)d(H)\). Conversely if its kernel is \(V'\), there is an exact sequence
\[
 0\longrightarrow U(-D)\longrightarrow V'\longrightarrow
 i_*\ker(U|_D\to J_D)\longrightarrow0.
\]
This is a rank-\(r-k\) quotient on \(D\) with the **negative** correction, between two actual all-polarization stable reflexive sheaves. The inverse example starts with the specially produced \(V'\); it does not supply a negative quotient of a prescribed donor. Large twist on the *outgoing* quotient has the wrong sign.

On the support model any modification supported over a proper closed part of the base leaves the generic smooth-fibre restriction unchanged. In particular it preserves \(\int\beta\lambda^5H^3\) for \(\lambda\) the pullback of a hyperplane. This alone excludes fibre-flat starts by (5). For repeated modifications on the O'Grady divisor the target \(C(a)\) is already determined by the \(F\)-block. An error \(bH^2\), \(b>0\), cannot be corrected: \(H^2\notin D\cdot M\) and its integral against \(\lambda^5H^3\) is positive for ample \(H\). More generally the same fibre argument works for any family of vertical changes **preserving the \(F\)-block**. Without this last condition the required value of \(a\) could change and should be tested afresh. No inference that the fibre of a rational map on a flopped model represents the same ordinary cup power is needed.

### 5.4. Exact Plücker test on the exceptional divisor

For a fixed locally free minimal \(U\), write \(\beta(U)=C(a)+R_U\) as in §1. If \(a\) is scalar or fails (4), or if \(R_U\notin D\cdot M\), this one-divisor method is impossible. Otherwise write \(R_U=D L_U\) uniquely. There are just \(p-1\) possible nonzero proper quotient ranks \(k=t p^4\), \(1\le t<p\). At rank \(k\) the forced normalized determinant is
\[
 L=\frac{k(r-k)}{2r}D-L_U. \tag{14}
\]
On \(D^\circ\) test the twisted determinant lines \(B_k\) of weight \(k\) with
\[
 c_1(B_k^{\otimes r}\otimes(\det U)^{-k})=rL|_{D^\circ}.
\]
Twisted lines of this weight exist before the Chern constraint since \(p\mid k\); the displayed line is ordinary. There are only finitely many candidates up to isomorphism: the Picard group of the smooth open is finitely generated with finite rational-Chern kernel here. Indeed the base off the diagonal has Picard group injecting up to finite kernel into that of \(M'\times M'\) by the degree-two cover (units are constant), and these compact factors have \(H^1(\mathcal O)=0\). On the conic bundle the kernel of fibre degree is pulled from the base by cohomology and base change. The corresponding rational cohomology maps on the base are injective. This also proves the stated finite-kernel property.

For one such line the necessary and sufficient test is a section
\[
 s\in H^0\bigl(D^\circ,(\wedge^k U|_{D^\circ})^*\otimes B_k\bigr) \tag{15}
\]
which is nonzero, decomposable at the generic point and has no divisorial zero. The bundle in (15) is ordinary. Sections are finite-dimensional by reflexive extension to the normal projective divisor. Decomposability is the usual Plücker quadrics; the last test says that the coordinate ideal has no codimension-one component. A genuine quotient gives its exterior determinant, proving necessity. Conversely the generic section defines a rank-\(k\) quotient by the Grassmannian, with determinant identified with \(B_k\) at every codimension-one point by primitivity. Saturate the generic kernel in \(U|_D\), giving a torsion-free quotient with exactly that determinant on the smooth open. One way is to intersect with the generic kernel inside the generic module; locally this is the kernel of finitely many equations after clearing denominators, compatible with the twisting. Its pushforward yields a reflexive stable kernel on \(Y\). Formula (12) and (14) give **exactly** \(C(a)\); §2 applies. This is a finite algebraic test for a fixed donor and the specified exceptional modification, not just a numerical matching condition.

Two restrictions on (15) are worth imposing before computing sections.

1. On a general ruling \(C\simeq\mathbf P^1\) split an untwisting of \(U|_C\) with degrees \(a_1'\le\dots\le a_r'\), mean \(\bar a'\). The rank-\(k\) quotient has normalized degree at least the sum of the bottom \(k\) deviations. The bad subset of codimension two on \(D\) misses a general ruling. Thus necessarily
\[
 -\frac{k(r-k)}r-L_U\cdot C\ \ge\ \sum_{i=1}^k(a_i'-\bar a'). \tag{16}
\]
In particular for projectively trivial general ruling restriction, a positive error \(D\) times an ample divisor is impossible, regardless of the negative square term in (12).
2. There is a transverse sign test. Put \(K_0=\omega-d(D)D/q(D)\), so \(K_0\perp D\), and \(\beta(U)=C(B_U)\). Then
\[
 q(A_aD,K_0)=\left(a_0-\frac{q(A_aD,D)}{q(D)}\right)d(D)>0,
 \quad q(L,K_0)=\frac{2}{q(D)}\bigl(q(A_aD,K_0)-q(B_U D,K_0)\bigr). \tag{17}
\]
The first sign follows from \(q(D)<0\) and \(q(A_aD,D)-a_0q(D)>0\) as in (5). For the second, a product \(DL\) acts as \((D\otimes q(L,-)+L\otimes q(D,-))/2\). For a donor pulled back as a bundle from the singular contraction, \(q(B_U D,K_0)=0\): \(D^\perp\) is the pullback degree-two subspace, and \(\int\beta(U)D K_0^7=0\) by projection formula since the centre has dimension eight. Polarize (1). Hence a quotient would need **strictly negative** \(q(L,K_0)\), not just low fibre slope.

Here is a conditional geometric way to apply the last veto. On the ordered open base, suppose the ruling is presented as \(\mathbf P(\mathcal E)\) of lines for a rank-two bundle, the pulled-back \(K_0\) is the pullback of a Kähler class \(K_B\) on \(M'\times M'\), and the donor on the divisor is pulled from a bundle \(U_B\), up to line twist. Suppose \(\mathcal E\) and \(U_B\) extend reflexively and are slope-semistable for \(K_B\), using compatible twists. Then \(q(L,K_0)\ge0\). In fact write \(z=c_1(\mathcal O_{\mathbf P(\mathcal E)}(1))+c_1(\mathcal E)/2\); by adjunction \(D|=-2z\) on this open since the base has trivial canonical class. If \(L|=\ell z+\pi^*L_b\), then \(\ell\ge0\) by (16). The Plücker section pushes down to a map from \(\wedge^k U_B\) to a line times \(\operatorname{Sym}^\ell\mathcal E^*\), with slope difference precisely \(L_b\cdot K_B^7\) (the \(\ell c_1(\mathcal E)/2\) cancels). It extends across the diagonal by reflexivity. Semistability forces a nonnegative difference. Finally \(\int_D L(-D)K_0^7\) has the sign of \(L_b\cdot K_B^7\) since \(\pi_*z=1,\ \pi_*z^2=0\); equivalently polarize Fujiki using \(D\perp K_0\), obtaining the sign of \(q(L,K_0)\). For this intersection calculation one can cut the base by seven general high divisors first, avoiding the diagonal, and extend by multilinearity and continuity on real divisor classes. If the ruling presentation is the modular relative Ext bundle, its semistability for a symmetric product Kähler class is supplied by [Markman, Theorem 1.2](https://arxiv.org/pdf/1608.05798). This paragraph is a **conditional veto**, not a claim that every donor descends, every projected class is ample, or every base restriction is semistable. The unconditional tests are (14)–(17).

## 6. A vanishing mechanism at the equality face

The following supplies rather restrictive tests for ordinary constructions without an index hypothesis. Use a generic active \(\omega\). For any torsion-free \(J\), let \(\lambda_1,\ldots,\lambda_s\) be its HN slopes repeated with rank. Then
\[
 2\epsilon(\mathrm{ch}_2 J)\ \le\ \sum_{i=1}^s\lambda_i^2 . \tag{18}
\]
Apply the semistable inequality of §2 to each HN factor and use additivity. Existence of these slope filtrations also follows from the determinant boundedness in §1. For tensor semistability and reflexive exterior powers one can use [Greb–Kebekus–Peternell, §§2–4, Theorem 4.2](https://arxiv.org/pdf/1408.4308); the real complete-intersection curve class is movable.

**Splitting lemma.** If \(A,B\) are semistable reflexive, \(\epsilon(\beta(A))=\epsilon(\beta(B))=0\) and \(\mu(A)<\mu(B)\), then \(\operatorname{Ext}^1(B,A)=0\). In an extension the middle HN slopes lie between the endpoints by the maximal-subsheaf and minimal-quotient tests. Their sum is fixed. The chord bound for the strictly convex square gives
\[
 \sum\lambda_i^2\le \operatorname{rk}(A)\mu(A)^2+\operatorname{rk}(B)\mu(B)^2
   =2\epsilon(\mathrm{ch}_2 J).
\]
Equality in (18) forces exactly the endpoints with the stated multiplicities. The top piece has rank \(\operatorname{rk}(B)\) and maps injectively to \(B\): a nonzero kernel in \(A\) would force the image to have slope larger than \(\mu(B)\). Equal degree makes this map an isomorphism off codimension two. Its inverse followed by inclusion into the extension extends by reflexivity (the middle term is reflexive by the depth lemma), giving the splitting. In particular
\[
 H^1(A)=0\quad\text{if }\mu(A)<0,\qquad
 \operatorname{Ext}^1(B,\mathcal O)=0\quad\text{if }\mu(B)>0 \tag{19}
\]
for the indicated zero-defect semistables. Line twists preserve (3) and the hypotheses except for the predictable slope change. This proof does not assume smoothness of the stable hulls.

We also use the line-bundle vanishing \(H^i(\mathcal O(D))=0\) for \(d(D)<0\), \(i<5\), from [Verbitsky, quaternionic Kodaira identities, Proposition 5.1 and Remark 5.3](https://arxiv.org/pdf/math/0604303). The sign is negative degree for low-cohomology vanishing. For a smooth projectively hyperholomorphic Hermite–Einstein bundle the same identity applies: only the weight-two curvature term enters, the trace-free part is invariant, and the trace is the harmonic determinant form divided by the rank. Its weight-two projection is the degree multiple of the Kähler form. The Laplacian difference on degree \(i\) is a positive normalization of \((i-5)\mu\), giving the same low-degree vanishing for negative slope. We do not apply this smooth Laplacian calculation across a singular locus.

## 7. Two exhaustive cycle-to-sheaf tests

Fix very ample \(H\). A bound on \(d(D)\) for effective \(D\) gives only finitely many line bundles by §1 and \(\mathrm{Pic}^0(Y)=0\). Hence every list of matrices below for fixed data is finite. These are alternatives to trying to prove stability by rank alone.

### 7.1. Syzygies (minus the base cycle)

Choose a line bundle \(L\), \(\ell=d(L)>0\), and a subspace \(W\subset H^0(L)\) of dimension \(r+1\), no fixed divisor. Let \(I_ZL\) be its image and \(J\) the kernel of the evaluation from \(W\otimes\mathcal O\). The kernel is reflexive by depth; with \([Z]_2\) the codimension-two cycle,
\[
 c_1(J)=-L,\qquad \beta(J)=\frac{r+1}{2r}L^2-[Z]_2. \tag{20}
\]
For each \(1\le j<r\) and effective \(D\) with \(d(D)<j\ell/r\) test injectivity of contraction
\[
 \wedge^j W\otimes H^0(D)\longrightarrow
 \wedge^{j-1}W\otimes H^0(L+D). \tag{21}
\]
These tests are **equivalent to semistability**. The kernel is the space of sections of the reflexive exterior power of \(J\) twisted by \(D\), as seen off codimension two and then by extension. Semistability implies vanishing by exterior-power semistability. Conversely a destabilizing rank-\(j\) subsheaf gives its determinant section with the indicated bound, and the inclusion in a trivial bundle forces effectivity. With \(\le\) in the bound the tests suffice for stability; equality in slope needs only the generically decomposable sections, not every wedge. At the strict bound (21) plus \(\epsilon\) of (20) zero and nonscalarity suffices by §2.

This construction is exhaustive up to twist. Given a successful semistable reflexive \(J_0\), take \(r+1\) general sections generating \(J_0^*(mH)\) off codimension two for large \(m\), by the rank-drop incidence bound on its bundle locus. The dual inclusion of \(J_0(-mH)\) into a trivial bundle has rank-one quotient with no divisorial torsion; depth excludes embedded torsion in codimension at least two. It is \(I_ZL\) for the determinant \(L\) above. The resulting sections are independent since the kernel is negative semistable. If the initial witness was twisted, first take its ordinary endomorphism sheaf.

There is a sharper necessary condition than the first injectivity test. From (19) applied to \(J(D)\), for **every** divisor \(D\) of \(d(D)<\ell/r\) one must have
\[
 W\otimes H^0(D)\ \xrightarrow{\sim}\ H^0(I_Z(L+D)). \tag{22}
\]
In particular \(W=H^0(I_ZL)\); no lower-degree divisor contains the base scheme. Restricting to a fixed smooth member of \(|H|\) gives \(r+1=O((1+\ell)^9)\): restriction is injective by (22) at \(-H\), and \(L\) embeds on the member in \(\mathcal O(kH)\) with \(k=O(1+\ell)\). For this last uniform statement express \(L\) in a lattice basis, bound its coordinates as in §1, and choose fixed multiples of \(H\) compensating each signed basis vector to be globally generated. For a smooth stable equality kernel, the smooth vanishing at the end of §6 and the Koszul complex for four general cuts give the stronger \(O((1+\ell)^6)\): the obstruction groups to injectivity on the complete intersection are \(H^j(J(-jH))\), \(1\le j\le4\), and \(H^0(J)=0\). Thus coarse automatic-injectivity estimates demanding \(h^0(D)\le j\) for every tested divisor cannot work asymptotically: take \(j=r-1\), \(D=\lfloor\ell/(3d(H))\rfloor H\), for which \(h^0(D)\) has order \(\ell^{10}\). Compare [Coandă, Lemma 1.2](https://arxiv.org/pdf/0909.4435) for the point-evaluation estimate. The actual matrices, not that coarse estimate, matter.

### 7.2. Universal codimension-two extensions (plus the base cycle)

Take a reduced pure codimension-two \(Z\), \(\ell=d(L)>0\), and
\[
 \mathcal C=\mathcal Ext^2(\mathcal O_Z,\mathcal O_Y)(-L),\qquad
 W=H^0(\mathcal C),\quad r=1+\dim W\ge2.
\]
Here \(\mathcal C=\omega_Z(-L)\) in the canonical-sheaf sense; it is a line generically on each component. Require \(W\) to generate at those generic points. The negative-degree line vanishing in §6 and the local-to-global sequence identify \(\operatorname{Ext}^1(I_Z L,\mathcal O)=W\). Take the identity extension
\[
 0\to W^*\otimes\mathcal O\to B\to I_Z L\to0,
 \qquad \beta(B)=[Z]-\frac{r-1}{2r}L^2 . \tag{23}
\]
It is free in codimension two by the local Koszul description and generation. At points of codimension at least three the ideal has depth at least two by purity, so \(B\) is reflexive. For lci \(Z\) and generation everywhere it is locally free; compare [Arrondo, Theorem 1.1](https://arxiv.org/abs/math/0610015). The sign is opposite to (20).

For every \(1\le j<r\) and effective \(D\) with \(d(D)<j\ell/r\), test injectivity of the alternating multiplication
\[
 \wedge^j W\otimes H^0(D)\longrightarrow
 \wedge^{j-1}W\otimes H^0(\mathcal C(D)), \tag{24}
\]
where one can test the output at the generic points of \(Z\). These are equivalent to semistability of \(B\). Indeed outside codimension three, dualize (23) to get \(B^*\to W\otimes\mathcal O\to\mathcal C\), kernel of the first arrow \(L^{-1}\). Near good points of \(Z\) the first map is \((x,y):\mathcal O^2\to\mathcal O\) plus an identity on the remaining factors. Its \(j\)-th exterior image consists of wedges with the distinguished-coordinate coefficient in \((x,y)\), exactly the kernel of the contraction on \(Z\). The kernel sheaf of this wedge map is reflexive (the image is torsion-free), and is \(L^{-1}\otimes\wedge^{j-1}W\) by restriction off \(Z\). Its \(H^0,H^1\) after twisting by \(D\) vanish on the codimension-three open by depth and §6. Thus the kernel on sections in (24) is precisely \(H^0((\wedge^j B^*)^{**}(D))\). Use the determinant and exterior-power criterion of (21) for \(B^*\). The \(j=r-1\) test in particular prohibits low-degree divisors through \(Z\).

Fullness of \(W\) is necessary at equality, not just convenient. Starting with any generating subspace defining a semistable zero-defect extension (23), apply \(\operatorname{Hom}(-,\mathcal O(D))\), use the splitting lemma for \(B\) and \(\mathcal O(D)\), and negative line vanishing. One obtains
\[
 W\otimes H^0(D)\ \xrightarrow{\sim}\ H^0(\mathcal C(D)),\qquad d(D)<\ell/r . \tag{25}
\]
At \(D=0\) this is precisely fullness. Conversely every successful reflexive semistable object of rank at least two arises up to a large positive twist by taking \(r-1\) general sections. On the free locus the rank-drop locus is generically smooth of codimension two by generatedness and generic transversality; worse rank drops have higher codimension. The quotient is rank-one torsion-free by depth, hence \(I_Z L\). At codimension at least three this quotient has depth at least two (the source of the inclusion was free), so \(Z\) has no embedded or extra higher-codimension components; it is generically reduced, hence reduced. Generation at the generic points and (25) recover exactly (23). An empty \(Z\) would contradict fullness. Thus (23)–(24) are a second exhaustive route, including singular hulls.

### 7.3. An extension test with a different donor

Let \(P_0\) be an ordinary stable bundle of rank \(n\), \(c_1=0\), scalar \(\beta\); for example take \(T_Y\), stable by irreducible hyperkähler holonomy, with \(c_2(T_Y)=\tfrac32 C(1)\) by [Beckmann–Song, §4.3](https://www.math.uni-bonn.de/people/beckmann/Files/Second_Chern_class_HK.pdf). Let \(\rho>0\) be a lower bound for the absolute values of strictly negative total degrees of subsheaves of \(P_0\), including full rank. Such a gap follows from the determinant bound in §1. The same bound works for \(P_0^{\oplus m}\) by filtering along the summands; it is at most the degree of any nonzero effective divisor after decreasing it if necessary. Let \(B_0\) be torsion-free of rank \(s\), determinant \(L\), \(\ell=d(L)>0\), and put \(r=s+mn\). Suppose

* every positive lower-rank subsheaf of \(B_0\) has slope less than \(\ell/r\), and \(mn\ell/r<\rho\);
* \(m\) independent classes of \(\operatorname{Ext}^1(B_0,P_0)\) define a reflexive middle term \(J\) with subbundle off the bad locus \(P_0^{\oplus m}\) and quotient \(B_0\);
* for \(m>1\), either \(B_0\) is reflexive or every pushout by a surjection of multiplicity spaces \(\mathbf C^m\to\mathbf C^u\), \(0<u<m\), has middle term reflexive in codimension two.

Then \(J\) is stable and
\[
 \beta(J)=m\beta(P_0)+\beta(B_0)-\frac{mn}{2sr}L^2. \tag{26}
\]
Indeed a destabilizer must project to full rank in \(B_0\). Loss of a divisor there, or a negative-degree kernel in \(P_0^{\oplus m}\), costs at least \(\rho\), more than allowed even at rank \(s\). Saturating the destabilizer, its degree-zero kernel is a direct sub-sum \(P_0^{\oplus t}\) up to a change of multiplicity basis, by polystability and saturation. Here \(t<m\). Off codimension two the quotient extension by the remaining summands splits. Its middle term \(J/P_0^{\oplus t}\) is reflexive: for \(t=0\) this is assumed, for \(t>0\) the last hypothesis gives it in codimension two (an extension of reflexives is reflexive), and in higher codimension it follows by depth from the free subobject and reflexive \(J\). Consequently the splitting map from \(B_0\) extends across the omitted set, contradicting independence. Torsion-freeness of \(B_0\) alone would not justify reflexivity of a proper pushout. Instead of the last hypothesis one can also require that no nonzero multiplicity projection splits on any complement of codimension two. For \(m=1\) no extra condition beyond reflexivity of \(J\) is needed.

For \(B_0=I_Z L\) and \(m=1\) there is no lower-rank test. For \(P_0=T_Y\) the smooth negative-degree vanishing of §6 gives \(\operatorname{Ext}^1(I_ZL,P_0)=H^0(\mathcal C\otimes P_0)\). A section nonzero generically on each component gives reflexivity by the local depth test. The numerical prescription in (26) then reads \([Z]-nL^2/(2(n+1))\) plus the scalar tangent term. This is a particular small-slope geometric criterion; it does not assert existence of such \(Z,L\).

## 8. Why the easy exact-class construction does not pass the tests

For comparison, an actual **unstable** bundle with exact \(\beta=T_*\) can be made without any Brauer twist. Start with an ordinary K-class of rank 20, \(c_1=0\), \(\mathrm{ch}_2=-T_*\), and write it \([A]-[B']\) of ranks \(s+20,s\). For \(k\gg0\), put \(P=\mathcal O(-kH)^{s+10}\). A general map \(P\to B'\) is surjective and a general \(P\to A\) a subbundle injection, since the bad loci have codimension 11. Take the direct sum of the first kernel and second cokernel. This is locally free of the exact given class, but the second summand has very positive degree and the first negative. General large twists and sections of this example realize the class identities (20) and (23), and even fullness at \(D=0\) by Serre duality and Serre vanishing. The positive summand or its dual supplies a determinant violating the relevant wedge test. Thus the class and completeness tests alone are insufficient.

A possible attempted repair is to reuse the same degeneracy cycle at a different rank. Here is a restriction on that strategy. For a fixed rank-\(n\) bundle \(G\) of determinant zero and \(\beta(G)=T_*\), take \(Z\) from \(n-1\) general sections of \(G(mH)\), \(m\gg0\). Then \([Z]=T_*+n(n-1)m^2H^2/2\). A rank-\(r\) extension (23) of determinant \(kH\) with the desired class would require
\[
 (r-1)k^2/r=n(n-1)m^2 .
\]
For \(r<n\), \(k>nm\); dualizing the original sequence and twisting by \((nm-k)H\) gives no sections of \(\omega_Z(-kH)\) by negative twisting and Serre duality. For \(r=n\) fullness recovers the original extension, including its instability if \(G\) was the split example. For \(r>n\), \((r-1)k/r>(n-1)m\) by a gap linear in \(m\), uniformly for integral \(r\ge n+1\). Yet \(Z\) lies on a divisor of class \(((n-1)m+O(1))H\): twist the original quotient map until the source is \(G(cH)\) for fixed globally generating \(c\) and take a section nonzero in the quotient. This violates the top wedge test (24). In the first case the dualization uses the exact complex from \(G^*(-mH)\to\mathcal O^{n-1}\to\omega_Z(-nmH)\), with initial kernel \(\mathcal O(-nmH)\); its negatively twisted low cohomology vanishes as asserted. These obstructions concern this fixed-locus repair, not every codimension-two extension.

## 9. Remaining geometric problem

The strongest actual output (9)–(10) puts a nonscalar CM coefficient on the stable side of the problem, and §5 proves that low-rank twisted modifications are genuinely available. Their two shortcomings are different: the ample square is not transportable, and a negative transform with a freely chosen *incoming* sheaf is not a negative transform of the requisite *fixed* sheaf. In particular (14)–(17) give a way to reject or certify a concrete exceptional quotient without a further stability conjecture. Outside that divisor the unrestricted test is (11); for ordinary data one can instead use (20)–(25). I have no case meeting the zero-defect nonscalar test. The actual seed cycles, differences of stable Chern classes, and conditional transport of an individual equality object must not be identified with one another.

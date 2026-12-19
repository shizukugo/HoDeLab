# IX.35 · Quartic dihedral K3 surfaces, the canonical ratio and the rank-one obstruction

See the [independent verification and supplements](../reviews/ix-dihedral-ref.md) for the two exact-field examples, integral decompositions, and the distinction between marked and unmarked transport.
Work in characteristic zero, with Betti statements over the complex numbers. Here $D_n$ has order $2n$. The requested $D_7$ incidence on a Picard-one K3 **cannot exist**, even as a rational covering. This part is already in `research/reviews/viii-maps.md`, §§1–2; see also [discussion 81, N1–N3](https://rstation.ai/r/hodge_conjecture/posts/81). There is, however, an ordinary smooth quartic construction with a different rational quadratic type from the weighted conductor-seven donor, and a companion conductor-nine construction. The main results are:

* An explicit smooth quartic over $\mathbf Q$ of geometric Picard rank **four**, with integral Picard lattice $J_4-3I_4$ (absolute discriminant **27**) and an algebraic $\mathbf Q(\zeta_7)^+$-action on its rank-18 transcendental structure. Its family has **three** moduli. At very general parameters the endomorphism field is exactly the indicated cubic. The Picard proof uses the whole characteristic polynomial at 2, not a parity conjecture or a guessed discriminant.
* A companion ordinary quartic family with $D_9$ covering, including a rational intermediate cubic surface field which isolates the primitive characters. It has **two** moduli, very general Picard rank **ten**, integral discriminant **$3^6$**, transcendental rank **twelve**, and endomorphism field exactly $\mathbf Q(\zeta_9)^+$. Thus it has a full-dimensional period open for its quadratic type, unlike the preceding family. The rational lattice here has the same underlying quadratic space as the usual $U\perp A_2(-1)^4$ case; a new rank or new rational $E$-type is not asserted for conductor nine.

The two constructions use an odd variable $b$ and its invariant $s b^2$, rather than a monic septic or nonic equation in a coordinate of a weighted projective K3. Both maps have base loci. Neither assumes the algebraicity of any endomorphism of a K3.

## 1. What is forced by a dihedral covering

Let $S\dashrightarrow B$ be a generically finite covering of degree $n=7$ or $9$, with the vertex action of $D_n$ as monodromy and $B$ rational. On an étale open label the roots cyclically and close the incidence of distance one in $S^2$. The stabilizer of a vertex swaps its two neighbors, so this is **one irreducible symmetric integral surface** $Z$, generically of degree two over each factor. Its matrix in the cover is $A=P+P^{-1}$ for the permutation $P$ of a rotation. These calculations pass to $T(S)$: path counts agree there over an open, and every discarded component projects nondominantly to at least one factor, so acts trivially on $T$ by restriction to curves or by having algebraic image. All correspondences under discussion preserve $T$ by the projection formula and transposition. Likewise the all-ones matrix acts trivially by factorization through the rational base. If $W$ is a resolved normal closure, $r$ a rotation and $\pi:W\to S$ the degree-two quotient by the chosen reflection (resolving as necessary), then
$$Z_* = \pi_*r_*\pi^*,\qquad \pi^*Z_*=(r_*+r_*^{-1})\pi^*\quad\text{on }T.$$
The graph pushes down with generic multiplicity **one**, not two: the two lifts of a general point have distinct adjacent images. These are also the normalizations in [van Geemen–Schütt, §§4.6–4.8](https://arxiv.org/abs/2310.05196) after accounting for the two equal graph images, and [rStation 140, Proposition 3.1](https://rstation.ai/problems/hodge_conjecture/papers/140).

For $7$, $m_7(A)=A^3+A^2-2A-I=\sum_{j=-3}^3P^j$ is all-ones. For $9$, $m_9(A)=A^3-3A+I=I+P^3+P^{-3}$ is the incidence through the intermediate degree-three quotient of the nine sheets. Thus $m_9(Z_*)=0$ if that intermediate quotient also has $p_g=0$; otherwise the nonconstant spectrum may include $-1$. Both cubics are irreducible even mod 2. The actions in the two primitive cases generate the real cubic integrally, are self-adjoint, and supply algebraic inverse images of every element of that field by rational polynomials in $Z$.

For a Picard-one K3, $T_{\mathbf Z}$ is primitive in the unimodular K3 lattice with cyclic discriminant group of order $h^2$, even. An integral self-adjoint action preserves $T_{\mathbf Z}^\vee$ and induces an endomorphism of the one-dimensional group $A_T/2A_T$. Neither cubic has a root there. Equivalently the radical of $T_{\mathbf Z}/2$ has dimension one over $\mathbf F_2$ and would be stable under $\mathbf F_8$. This excludes the $D_7$ covering itself and excludes the primitive $D_9$ character, not all $D_9$ actions with scalar image. For $9$ with only the rational full quotient assumed, $(A+I)m_9(A)$ is all-ones, and by simplicity of $T$ and the field property of its Hodge endomorphisms only the scalar $-1$ can remain. At either conductor a proper order at 2 in the unramified cubic completion reduces inside $\mathbf F_8$ to $\mathbf F_2$: full image would imply the full order by Nakayama. Thus its index is at least **four**, not two. One cannot fix either incidence by taking twice that surface: the unscaled surface would still be integral. These tests do not exclude a different correspondence whose integral image is intrinsically smaller.

## 2. The ratio of two forms: a forced normal form, including exceptional divisors

Suppose first $n=7$. On $W$, the translates of $\pi^*\omega_S$ span exactly one two-dimensional irreducible complex representation. Indeed the reflection-invariant holomorphic forms form the one-dimensional pullback from $S$, the full group invariants vanish, and every nontrivial two-dimensional irreducible has one reflection-fixed line; any sign representation contributes none. Here invariants descend on a resolution since quotient singularities are rational. Write $\pi^*\omega_S=\alpha+\beta$ in opposite rotation characters $\zeta,\zeta^{-1}$, with the reflection interchanging $\alpha,\beta$. Then
$$y=\alpha/\beta,\qquad r^*y=\zeta^2 y,\qquad \tau^*y=1/y,\qquad u=y+y^{-1},\qquad z=y^7+y^{-7}.$$
The function $y$ is nonconstant and has trivial stabilizer. The functions $u,z$ belong respectively to the surface and base fields, and $\mathbf C(S)=\mathbf C(B)(u)$, $\mathbf C(W)=\mathbf C(B)(y)$. Thus even a nonmonic or birational presentation is a pullback on function fields of the standard Dickson map $z=D_7(u)$, $D_n(x+x^{-1})=x^n+x^{-n}$. No connectedness of the pencils cut out by $z$ or $u$ is presumed.

Put $R(u)=u^3-u^2-2u+1$. There is a rational two-form $\eta$ on $B$ with
$$\alpha=\frac{y^4}{1+y^7}\eta,\qquad \beta=\frac{y^3}{1+y^7}\eta,\qquad \omega_S=\frac{\eta}{R(u)},\qquad z+2=(u+2)R(u)^2.$$
Indeed $\beta(1+y^7)y^{-3}$ is group-invariant. The equivariant zero divisors satisfy $(\alpha)-(\beta)=\operatorname{div}y$ and the reflection exchanges them. More explicitly if $p:W\to B$ is resolved, then $(\beta)=p^*(\eta)+K_{W/B}+3\operatorname{div}y-\operatorname{div}(1+y^7)$ with $K_{W/B}$ the Jacobian divisor, and the coefficient 3 becomes 4 for $\alpha$. This formula includes divisors contracted by $p$.

On a smooth rational base model resolve the pencil $z$. For a prime $D$ with $a=\operatorname{ord}_D\eta$, the orders on the normalization in $\mathbf C(S)$ are as follows, using ramification index $e$ over $D$. These are codimension-one statements, not assumptions of a smooth finite model.

* Off $z=2,-2,\infty$ the order is $a$.
* At $z=2$ with multiplicity $m$ the unramified branch has order $a$, and the three originally double roots have order $ea+e-1$ where $e=2/\gcd(2,m)$.
* At $z=-2$ with multiplicity $m$ the single root has order $a$, the other roots have order $ea+e-1-em/2$ with the same $e$.
* At $\infty$ with pole order $m$, set $d=\gcd(7,m)$, $e=7/d$. The order is $ea+e-1+3m/d$.

These follow from the local power maps, the Jacobian factor $e-1$ and the displayed expression for $\omega_S$. In particular $a\ge0$ except at infinity, $a\ge\lfloor m/2\rfloor$ at $-2$, and $a\ge-\lfloor(6+3m)/7\rfloor$ at $\infty$. Strictly positive orders upstairs are allowed: on a common smooth model they are precisely zeros of a pullback from the minimal K3, hence exceptional for that morphism. In particular one must not force all those orders to vanish. The argument applies mutatis mutandis to a primitive order-nine character, with powers 5 and 4 in the two numerators.

### A canonical-ring obstruction independent of the integral one

There is a geometric reason to permit bad branch models. Let $n\ge7$ be odd, and suppose the reflection double extension over the minimal K3 is a normal double cover branched in a reduced divisor of class $2L$, with $L$ **big and base-point-free**, and the finite double model has only rational double points. Then it cannot be the reflection extension of such a dihedral quotient. In this statement the full quotient need only have $p_g=0$.

Indeed the canonical ring of a resolution of the double model is
$$
R=R(S,L)[w]/(w^2-F_2),\qquad \deg w=1,
$$
by the double-cover formula, crepancy, and the projection formula. On degree $d$ polynomials from $R(S,L)$ the canonical lift of the reflection acts by $(-1)^d$ (locally the canonical generator uses $1/w$), and the new degree-one generator $w$ is fixed. The birational group acts on the canonical ring. In degree one the representation consists of exactly one two-dimensional summand, with opposite rotation eigencharacters, and sign copies: the reflection-fixed line comes from the K3 and there is no trivial representation. In every higher degree the space of minimal generators has scalar reflection $(-1)^d$, hence trivial rotation because the rotation has odd order and is conjugated to its inverse. Choose equivariant lifts by averaging. The pair in degree one must have primitive rotation characters: otherwise a nonidentity power acts trivially on the ring and therefore on the function field, since the canonical divisor is big.

Here is a short bound on presentations, to specify the hypotheses precisely. A smooth connected member $C$ of $|L|$ exists by Bertini and bigness (or connectedness from vanishing); adjunction identifies $L|_C=K_C$. Modulo the section cutting out $C$, $R(S,L)$ is its canonical ring, by $H^1(S,mL)=0$ for $m\ge0$ (K3 regularity and big-nef vanishing). On $C$ choose a pencil of canonical forms without common zero. Its two forms are a regular sequence in the section ring: divisibility by the first can be tested on its zero divisor, where the second is a unit in a local frame. The quotient has no degrees $\ge4$ by the two-section Koszul sequence and $H^1(C,(d-2)K_C)=0$ for $d\ge4$. Thus in $R(S,L)$ three degree-one forms constitute a regular sequence with quotient spanned in degrees at most three. Lifts of a homogeneous basis of the quotient give a free basis over the polynomial ring on the three forms: generation is by induction and the regular-sequence Hilbert series gives independence. Multiplying pairs of the other basis elements and expressing the results in this basis gives defining relations of degrees at most six, since these relations reduce every product to its unique basis expansion. Eliminating redundant generators does not raise these bounds.

Consequently minimal relations of $R$ occur in degrees at most six and the reflection on the space of minimal relations of degree $d$ acts by $(-1)^d$: in the displayed presentation all come from the old ring or the degree-two double equation. This description is intrinsic for equivariantly lifted minimal generators. More explicitly the original reflection-compatible generators from $R(S,L)$ together with $w$ can be changed to any equivariant lifts by a reflection-compatible triangular change of polynomial generators, as the change on indecomposables is invertible and corrections are products of lower degrees. Thus rotation is trivial on the minimal relations too. Choose invariant relation lifts. With only the pair of degree-one variables of weights $1,-1$ nontrivial after relabelling, and all relations of degree $<n$, rotation invariance of each monomial forces **equal** exponents in that pair. The entire ring then carries the nontrivial torus scaling those two variables inversely, contradicting finiteness of the automorphism group of a canonical model of general type. This proves the claim, without a finiteness hypothesis on the original rational map from the K3. In the quartics below the reflection branch indeed has a non-negligible singularity; applying the smooth double-cover ring on the minimal K3 there would be incorrect.

## 3. Two quartic constructions

Use ordinary homogeneous coordinates $[A:B:C:D]$ (the coordinate $B$ no longer denotes the base). Let $G(C,D)$ be a binary cubic. Set
$$R_3(A,D)=A^3-7A^2D+14AD^2-7D^3,\qquad R_4(A,D)=(A-3D)\big(A(A-3D)^2-3D^3\big).$$
Take respectively
$$X_7:\ C R_3(A,D)+AB^3+B G(C,D)=0,\qquad X_9:\ R_4(A,D)+AB^3+B G(C,D)=0.$$
Both are K3 on their nonempty smooth opens. For $7$ an explicit good integral member is checked below. For $9$, Bertini away from the base locus of the linear span suffices. At $B=0$ there are four lines from the simple roots of $R_4(A,1)$; at their common point $[0:0:1:0]$ use $G(1,0)\ne0$, elsewhere the binary form has nonzero gradient. If $B\ne0$ and $C=D=0$, $A(A^3+B^3)=0$ has simple roots.

Here is how to obtain the equations. Put $s=A/D$, $b=B/D$, $c=C/D$, $g=G(c,1)$, $t=s b^2$; take $(d,\lambda)=(3,c)$ for $7$ and $(4,1)$ for $9$. Then the equation is
$$\lambda R_d(s,1)+b(t+g)=0,\qquad sR_d(s,1)^2=D_n(s-2)+2=\frac{t(t+g)^2}{\lambda^2}.$$
The Dickson identity follows by substituting $s=x+x^{-1}+2$. In particular $b=-\lambda R_d(s,1)/(t+g)$, so no quadratic extension is added in making this substitution. It is the factorization of the shifted Dickson polynomial as a linear factor times a square which makes the ordinary quartic possible.

The map to $(t,c)$ has degree exactly $n$ and monodromy $D_n$. Work over $k=\mathbf C(c)$ and put $f=x^n+x^{-n}+2$. The field $k(x)/k(f)$ is Galois dihedral by rotations and inversion. The cubic subextension $k(t)/k(f)$ given by $f=t(t+g)^2/\lambda^2$ is linearly disjoint: at $7$ this follows by coprime degrees; at $9$, containment in $k(x)$ would force branching only over $0,4,\infty$, whereas $t=-g/3$ gives branch value $-4g^3/(27\lambda^2)$, distinct for general $G$. Indeed the value is $(-g/3)(2g/3)^2/\lambda^2$. Since the cubic is prime degree and the other extension Galois this proves disjointness. The fixed field of the reflection is generated by $s$, and the equation recovers $b$ as above. This also proves the assertion for $G=C^3+D^3$. The maps generally are not morphisms to a smooth plane on these quartics.

For $9$, put $v=D_3(s-2)+2=s(s-3)^2$, so $v(v-3)^2=t(t+g)^2$. With $q=(t+g)/(v-3)$ we get $v=tq^2$ and $t(q^3-1)=g+3q$. Thus $\mathbf C(c,t,v)=\mathbf C(c,q)$ is rational. This is precisely the degree-three intermediate field in §1, by $D_9=D_3\circ D_3$. The adjacencies therefore give the two primitive cubic actions with no scalar contamination. On the torus a single neighboring sheet satisfies for $a=s-2,a'=s'-2$ the equation $a'^2-\theta aa'+a^2+\theta^2-4=0$ with $\theta=\zeta_n+\zeta_n^{-1}$, plus equality of $(t,c)$. Taking the closure of the étale incidence avoids extraneous boundary components in these equations.

One can see the **actual canonical ratio** directly. Write $F=\lambda R_d(s,1)+s b^3+b g$, $\Omega=ds\wedge dc/F_b$ on the surface. Along it
$$dt\wedge dc=(b^2 F_b-2sbF_s)\Omega=-\lambda b(R_d+2sR_d')\Omega=\frac{\lambda^2 f'(s)}{t+g}\Omega.$$
Thus on the closure
$$\Omega=\frac{x-x^{-1}}{n(x^n-x^{-n})}\eta_0,\qquad \eta_0=\frac{t+g}{\lambda^2}dt\wedge dc.$$
The two terms with numerators $x,-x^{-1}$ are holomorphic, being rotation-character projectors of the pulled-back quartic form. The canonical $y$ of §2 is $-x^2$ and $z=2-(f-2)^2$. For $7$ the form $\eta$ there is $-\eta_0/7$. The adjacency eigenvalue on $H^{2,0}$ is exactly $\zeta_n+\zeta_n^{-1}$.

### Why the obvious coefficient enlargement cannot supply the fourth modulus

Within this polynomial construction even allowing a **rational** right-hand function before squaring does not add moduli. On the affine torus keep $(s,b,c)$, $t=sb^2$ and the character split $R_d(s,1)U(c,t)+b V(c,t)$, with coprime polynomial $U,V$ after clearing rational denominators. Suppose the displayed expression itself is an ordinary quartic of total degree at most four. Even and odd powers of $b$ cannot cancel. The even part has degree $d+\max(i+3j)$ over monomials $c^i t^j$ in $U$, the odd part degree $1+\max(i+3j)$ in $V$. Hence $U$ is affine in $c$ for $7$, constant for $9$, and $V=g(c)+\mu t$ for both. For $7$ a nonconstant $U$ can be changed to $c$ by translating and scaling $c$; for either level $\mu\ne0$ can be absorbed by scaling $b$ and dividing the equation by a constant. The remaining cases are specializations. This is a bound on the specified split ansatz, not on unrelated birational constructions or deformations of a cohomology tensor.

### A stronger fourth-modulus obstruction via the actual canonical model

For $7$ there is a useful strengthening **without a fixed affine coordinate or fixed pencil assumption**. A smooth deformation of the minimal resolved normal closure, carrying the same $D_7$-action fibrewise, cannot furnish a fourth modulus of reflection quotients. Here is the argument, including why a smoothing of the canonical map cannot supply it.

The canonical model of the normal closure at a general parameter is the nonic
$$
M:\quad W^3+W G(C,UV)+C(U^7+V^7)=0
\quad\subset\mathbf P(1,1,2,3)_{U,V,C,W}.
$$
The rotation acts by $(\xi U,\xi^{-1} V,C,W)$, the reflection swaps $U,V$. Indeed $A=(U+V)^2$, $D=UV$, $B=W/(U+V)$ recover the quartic on a dense open since $(U+V)R_3((U+V)^2,UV)=U^7+V^7$. Simultaneous degree-two scaling in the four quartic coordinates is harmless. The ratio $x=U/V$ has $s=x+x^{-1}+2$ and recovers the normal closure field (choose $\xi$ so that $\xi^2=\zeta_7$ for the rotation used above).

For general $G$ this model is quasismooth. On $U+V\ne0$ set $U+V=1$: this is the double cover of $A=1$ given by the roots of the quadratic with sum 1 and product $D$. Its branch curve $A=4D$ there is smooth generically: in this chart $D=1/4$ and the coefficients of $B G(C,1/4)$ vary freely to order one in $C$ when $B\ne0$, while at $B=0$ use $R_3(4,1)=1$. Equivalently apply Bertini off $B=0$. On $U+V=0$, $W\ne0$ gives derivative $2W^2$ in $W$. At $W=0$ use $G(C,UV)$ or $7C U^6$ (assume $G(0,1)G(1,0)\ne0$). There is exactly the $A_1$ at the $C$-vertex, with $W$ eliminated. Weighted adjunction gives $K_M=\mathcal O_M(2)$ ample Cartier, $K^2=6$, $p_g=4$, $q=0$ (intermediate line-sheaf cohomology vanishes). The canonical system has no base point and maps three-to-one to the cone with coordinates $U^2,UV,V^2,C$. Resolution is crepant. In particular the two rotation eigenforms have ratio a constant times $U^2/V^2$; the canonical cone explains the extra square in the ratio.

In a smooth equivariant deformation of the minimal resolution, $H^0(K)$ and $H^0(2K)$ have locally constant representations by invariance of plurigenera and the finite character formula. Write $V_i$ for the two-dimensional representation with rotation weights $\pm i$ relative to $\xi$. By the residue character (determinant divided by the character of the equation), $H^0(K)=V_2\oplus 2\,\mathrm{sign}$. The degree-four monomials compute $H^0(2K)$ without the sign twist: they give $3\,\mathbf1+2V_2+V_4+V_1$. The invariant dimension in $\operatorname{Sym}^2 H^0(K)$ is **four**, that in $H^0(2K)$ only **three**. Thus a quadric equation for the canonical image persists even if one varies the canonical ring. Base-point-freeness is open. The image is a nondegenerate irreducible surface in $\mathbf P^3$, hence the quadric itself, and the canonical degree is three. A smooth quadric is impossible: pulling back a ruling would give $F^2=0$, $KF=3$, violating adjunction.

For completeness, use the canonical triple-cover classification only at this point: [Bauer–Catanese–Pignatelli, introduction pp. 2–3, Remark 1.1 and Lemmas 2.5–2.6](https://pignatelli.maths.unitn.it/papers/k26pg4.pdf#page=3) identify these type-II canonical models with degree-nine hypersurfaces in $\mathbf P(1,1,2,3)$. Their semicanonical degree-one class is the pullback of the unique ruling of the cone as a Weil class. It is preserved by the action. Its section ring admits a $D_7$-linearization: lifts of the two generators on the rank-one reflexive sheaf are unique up to constants, and the relations can be normalized on the two-dimensional degree-one space, which detects any scalar discrepancy. Explicitly normalize the rotation to seventh power one, then multiply by a seventh root to arrange the two eigenvalues inverse (squaring permutes the seventh roots), and scale the reflection to square one. Conjugation now takes the rotation to its inverse, since it does so projectively, and the two eigenvalues have product one and order dividing seven. The projective rotation is nontrivial: otherwise the three-dimensional space of quadratic products in degree two would have a common rotation character, incompatible with $H^0(K)$ even after an overall character twist. Diagonalize and use swapped coordinates $U,V$. In degrees two and three choose invariant complements to the products of lower generators by averaging. The extra generators $C,W$ have one-dimensional characters, trivial on rotations. The reflection on $C$ is positive: if negative the degree-two trace would be zero even after twisting, instead of $-2$ on $H^0(K)$. Changing the lift of the reflection by $(-1)^{\text{degree}}$ if necessary and readjusting one eigenbasis sign makes $W$ fixed as well.

The coefficient of $W^3$ is nonzero, since otherwise the $W$-vertex would be a canonical base point. Consequently the relation is invariant. The **whole** invariant degree-nine space is
$$
a W^3+ W G(C,UV)+(b C+d UV)(U^7+V^7).
$$
Indeed the exponent difference of $U,V$ is $0$ or $\pm7$. At $ab\ne0$ a triangular change of $C$ and scalings give exactly the displayed family $M$. The residual one-dimensional rescaling acts nontrivially on general $G$ as on the quartic. The full parameter space of invariant equations is irreducible, so its open of canonical models with rational double points has moduli image of dimension at most three, including the smaller coefficient strata (equivalently count the general orbit of the equivariant coordinate group). Quotienting by a specified reflection cannot increase this dimension. This establishes the claimed deformation bound. It applies also after simultaneous resolution of canonical double points when there is an equivariant smooth family of minimal models. It does **not** assert that every unrelated degree-seven function-field covering must have this normal-closure type, nor that an algebraic cohomology class cannot deform in some other manner.

The companion $9$ has the same type-II description, with $C(U^7+V^7)$ replaced by $U^9+V^9$ and $\xi$ of order nine. This follows from $(U+V)R_4((U+V)^2,UV)=U^9+V^9$; at $U+V=W=0$ one now uses $9U^8$ or $G(1,0)$. The same $A=4D$ argument works since $R_4(4,1)=1$. The invariant monomials are exactly $W^3$, $W G(C,UV)$ and $U^9+V^9$. In each case one sees directly why a mild double model on the minimal quartic would fail: the quadratic extension is obtained by adjoining the square root of $A(A-4D)$ in a homogeneous trivialization. At $[0:1:0:0]$ on the sevenfold quartic, $A$ is solved by the equation with leading cubic $-G(C,D)$, so the two branch hyperplanes together have an ordinary quadruple point for general $G$. On the ninefold quartic the same leading cubic occurs there, with the quartic $R_4$ higher order.

## 4. Exact parameter dimensions

The four directions $BC^i D^{3-i}$ in a quartic equation are denoted $W_0$. The tangent to a graded linear coordinate orbit, including equation scaling by Euler, is spanned by the 16 forms $X_j\partial_i F$ in row-major order $i,j$ with coordinates $(A,B,C,D)$. Modulo $W_0$ their rank is at least 15 for $7$ and at least 14 for $9$. The following are reproducible minors at $G=C^3+D^3$. A four-digit code records exponents in the order $(A,B,C,D)$; index the columns from zero. For $7$ take columns 0 through 14 and rows

```
1012 1111 1021 3010 1003 1300 0013 1201 1030 1102 0301 0004 2011 2110 2020
```

The determinant is $1\bmod 5$. For $9$ use columns $0,1,2,3,4,5,6,7,8,9,12,13,14,15$ and rows

```
1003 1102 1012 3001 4000 1300 0013 0004 1120 0220 2101 3100 2011 0301
```

The determinant is $2\bmod 7$. Each entry is obtained by replacing the exponent vector $v$ of a monomial by $v-e_i+e_j$ and multiplying its coefficient by $v_i$, adding contributions with the same vector. No smoothness in the auxiliary minor characteristic is required. Thus the orbit intersections in the parameter space have dimension at most one and two on suitable nonempty opens. Conversely for $7$, replacing $B$ by $aB$ and $C$ by $a^3 C$ preserves the shape after equation scaling and gives one effective dimension on general $G$; for $9$ use affine changes $C\mapsto aC+dD$. These account exactly for the apparent redundant coefficients.

The period ranks are therefore **three** and **two**. Indeed on a marked ball a fixed period locally fixes the K3 and its hyperplane class by local Torelli. The complete hyperplane series recovers the embedding, so its local fibre lies in one projective orbit. The reverse rank bounds follow from the displayed continuous families of coordinate changes. Alternatively use the tangent quotient for polarized quartic deformations. The computations use only nonzero minors in characteristic zero, not period calculations in finite characteristic.

## 5. Rank eighteen and discriminant 27 at conductor seven

The plane $B=0$ on $X_7$ cuts out four lines: $C=0$ and the three lines from $R_3=0$. On a smooth member they are distinct and every pair intersects once. Their Gram matrix is $N=J_4-3I_4$ with $J_4$ all-ones, of determinant $-27$. Their sum is the hyperplane class.

### One good reduction establishes the entire upper bound

Set $G=C^3+D^3$. Modulo 2 the equation is $C(A^3+A^2D+D^3)+AB^3+B(C^3+D^3)$. Write $R=A^3+A^2D+D^3$. At a singularity the partials would give $CA^2+B^3=0$, $AB^2+C^3+D^3=0$, $R+BC^2=0$. The equation minus $B F_B$ gives $CR=0$. For $B\ne0$ these force $C=0$ and then $B=0$. For $B=0$ the equations $CA^2=0$, $C^3+D^3=0$, $R=0$ force all coordinates zero. This proves smoothness even over the algebraic closure. It gives good reduction and smoothness over $\mathbf Q$ by properness.

The counts for $j=1,\ldots,9$ over $\mathbf F_{2^j}$ are

```
7 21 109 273 1057 4209 16513 65793 265537
```

Here is stand-alone JavaScript for the count (no dependencies). Field elements are bit-polynomials and the moduli are given in the same encoding. The projective charts normalize the last nonzero coordinate to 1.

```js
const mod = [0,3,7,11,19,37,67,131,285,529];
for (let j=1;j<=9;j++) {
  const q=1<<j, M=new Uint16Array(q*q);
  for (let a=0;a<q;a++) {
    let y=a;
    for (let k=1;k<q;k*=2) {
      for (let b=0;b<k;b++) M[a*q+b+k]=M[a*q+b]^y;
      y<<=1; if(y>=q) y^=mod[j];
    }
    if(a && !M.subarray(a*q,(a+1)*q).includes(1)) throw Error('not a field');
  }
  const mul=(a,b)=>M[a*q+b];
  const sq=Array.from({length:q},(_,i)=>mul(i,i));
  const cube=sq.map((a,i)=>mul(a,i));
  let N=0;
  for(let d=0;d<=1;d++) for(let c=0;c<(d?q:2);c++)
    for(let b=0;b<(c||d?q:2);b++) for(let a=(b||c||d?0:1);a<(b||c||d?q:2);a++)
      if(!(mul(c,cube[a]^(sq[a]*d)^d)^mul(a,cube[b])^mul(b,cube[c]^d))) N++;
  console.log(N);
}
```

Take geometric Frobenius on $H^2_{\acute et}(1)$ for an auxiliary prime $\ell\ne2$. Its four-dimensional line subspace has trace $1+3[3\mid j]$ on the $j$th power, since $R(A,1)$ is irreducible cubic mod 2. On the nondegenerate 18-dimensional orthogonal complement the unnormalized traces $N_j-1-2^{2j}-2^j(1+3[3\mid j])$ are
$$0,0,12,0,0,-144,0,0,1344.$$
Divide by $2^j$ for the Tate twist. Newton's recursion $k c_k=-\sum_{j=1}^k c_{k-j}p_j$, $c_0=1$, gives the first nine coefficients of $\det(1-z\operatorname{Fr})$: the only nonzero ones after the constant are $c_3=-1/2$, $c_6=1/2$, $c_9=-1/2$. Orthogonality makes the polynomial reciprocal or anti-reciprocal; **the nonzero middle coefficient forces the positive sign**. Consequently it equals
$$\tfrac12 P(z^3),\qquad P(X)=2X^6-X^5+X^4-X^3+X^2-X+2.$$
No root is a root of unity. A cyclotomic factor of $P$ has degree at most six. Degree six is impossible by primitivity and leading coefficient. In orders $1,2,3,4,6,5,8,10,12$ the respective remainders are $3$, $9$, $3$, $-X$, $3$, $-2X^3$, $1-X^2-X^3$, $2-2X$, $-1+2X^2-2X^3$. This tests $P(z^3)$ as well because a cube of a root of unity is one.

Smooth proper base change and the cycle class map inject the characteristic-zero geometric Picard space into the cohomology of this reduction, with every algebraic class fixed by some power of Frobenius (divisors are defined over a finite extension after specialization). Equivalently apply the same reasoning to the unramified $\ell$-adic representation of the good lift. The count above leaves exactly four available dimensions, all already occupied. Thus the complex quartic has $\rho=4$; this is also the very general rank by the persistent four lines and the countable period hyperplanes. No use of the Tate conjecture, Picard parity, or reconstruction of a discriminant from the point count occurs.

Finally $N$ has no proper saturation in the rank-four Picard group. The only possible proper index is 3, giving absolute discriminant 3. In that case the transcendental discriminant group has order 3 by unimodularity. It cannot carry the integral self-adjoint operator annihilated by $m_7$, which has **no root mod 3**. This argument works on every smooth rank-four member for which the displayed covering is defined. Hence $\operatorname{NS}=N$ integrally. In particular $\dim_{\mathbf Q}T=18$ and the cubic action is actual, not inferred from numerical evidence for real multiplication.

### What the new rational type does and does not give

An orthogonal Hadamard change of basis divided by 2 gives $N_{\mathbf Q}=\langle1,-3,-3,-3\rangle$. The isotropic vector $(3,1,1,1)$ and the orthogonal vectors $(0,1,-1,0),(0,1,1,-2)$ give
$$N_{\mathbf Q}\simeq\mathbb H\perp\langle-6,-2\rangle.$$
Its determinant square class differs from the discriminant-seven donor of `research/proofs/ix-dihedral-spaces.md`. This is not a specialization of that rank-18 rational type. It too fails the full $E$-linear isometric transfer to a degree-two rank-21 target, this time **at 3**. Indeed the necessary orthogonal remainder is $\langle-2,-6,-2\rangle$ by cancelling the square-two class from a hyperbolic plane. This ternary form is anisotropic over $\mathbf Q_3$ by reduction of $x^2+z^2+3y^2$ and primitive descent. Every trace of a line over the unramified cubic $E_7\otimes\mathbf Q_3$ is isotropic: remove a scalar power of 3 from the coefficient, then its unit trace form is unimodular of dimension three, hence isotropic by reduction and Hensel. The present three moduli also do not fill the four-dimensional rank-18 orthogonal period domain.

## 6. The conductor-nine lattice and rank

For $X_9$, label $L_0$ the line $B=0,A=3D$, and $L_1,L_2,L_3$ the other three lines at $B=0$. For each $\epsilon^3=1$ the plane $B=\epsilon(3D-A)$ cuts out $L_0$ and three more lines
$$T_{\epsilon,j}:\quad B=\epsilon(3D-A),\quad C=c_{\epsilon,j}D,\qquad G(c_{\epsilon,j},1)=-3/\epsilon.$$
Indeed the residual factor is $-3D^3-\epsilon G(C,D)$. Work on the open where all triples are simple. The four $L_i$ meet pairwise once. Each $T$ meets only $L_0$ among them, lines in its own triple meet pairwise once, and different triples are disjoint. The four $L$'s and two members of each other triple have Gram determinant $-3^6$: the leading block is $J_4-3I_4$, the other diagonal blocks $\left(\begin{smallmatrix}-2&1\\1&-2\end{smallmatrix}\right)$ and the cross entries only hit $L_0$; the $(0,0)$ entry of the inverse leading block is zero. Thus $\rho\ge10$.

On a marked ball the rational Hodge actions and very general rational $(1,1)$-spaces can be fixed after deleting the countably many nonidentical period hyperplanes (or use countably many rational choices and Baire). A fixed rank-$r$ transcendental space with self-adjoint cubic multiplication has period dimension at most $r/3-2$, by the active real eigenspace quadric. Thus the two moduli force $r=12$ here. The period map is open in this fixed rank-four-over-$E_9$ domain locally at a regular point. The field is exactly the real cubic very generally: a strictly larger field would have degree at least six and hence period dimension at most $12/6-1=1$ even in the CM case. Likewise for the preceding rank-18 family the three moduli exceed $18/6-1=2$. These are the standard period bounds from [Zarhin](https://doi.org/10.1515/crll.1983.341.193) and [van Geemen–Schütt, §2](https://arxiv.org/abs/2310.05196). Thus rational HC for the square follows at very general members in both families by Künneth and divisors. No larger-field exclusion for the specific good-reduction member is needed for its rank or its cubic correspondence.

**Integral saturation for $9$.** In the lattice just generated use the basis $e=L_0$, $F=H-L_0$ ($H$ the hyperplane), and two members $u_i,v_i$ from each of the four residual triples ($i=0$ the $L_1,L_2,L_3$ triple). The third is $F-u_i-v_i$. We have $F^2=0$, $Fe=3$, $e^2=-2$, $F$ perpendicular to each pair, and $e u_i=e v_i=1$. The class $F$ is primitive: $h^0(F)=2$ by hyperplanes through the line. If $F=mD$, $m>1$, Riemann–Roch and $HD>0$, $D^2=0$ give at least two independent sections of $D$, whose degree-$m$ monomials give at least $m+1$ sections of $F$.

If there were a nontrivial saturation, some $x/3$ would be integral for $x$ in the line lattice nonzero mod 3. Write $x=a e+bF+\sum(r_i u_i+s_i v_i)$ mod 3. Pairing shows $r_i+s_i=-a$ for all $i$. The saturation subgroup is monodromy stable. For each $i=1,2,3$ there is monodromy cycling that triple alone. Indeed restrict $G(c,1)$ to $c^3-3p c+d$ with fixed general nonzero $p$ and moving $d$. The two branch values for the roots of each equation $G=-3/\epsilon$ are distinct and disjoint across the triples. The cubic polynomial cover is connected and the two simple branch transpositions generate a transitive group, so their product cycles the triple; the other triples are unaffected. Extra parameters for which the surface is singular can be removed without losing these permutations. Equivalently one can take a general additive-constant line in the full space of binary cubics, avoiding any containment in the bad locus, and use the same two critical values argument. This monodromy applies to the primitive closure in integral cohomology of the line span, which is itself a local system regardless of Picard jumps.

For the cycle $u_i\mapsto v_i\mapsto F-u_i-v_i$ the difference of $x$ and its translate, up to sign, is congruent to $a(u_i-v_i)+s_i F$ mod 3. If $a\ne0$, division by three gives nonintegral square $-6a^2/9$ modulo integers, impossible (adding an integral vector does not affect integrality here since the difference already pairs integrally after division). If $a=0$, primitivity of $F$ forces $s_i=r_i=0$ for all three moving triples. The remaining vector is $bF+r_0(u_0-v_0)$, and the same square and primitivity tests force $r_0=b=0$. Thus the line lattice is saturated. In particular the very general absolute discriminant is $729$, not $81$ as in an integral $U\perp A_2(-1)^4$ lattice. Rationally the two agree, by splitting off the hyperbolic plane spanned by $F,e$ and correcting the eight roots by multiples of $F$.

**Boundary.** These are explicit monodromy and period constructions, not a four-dimensional family at conductor seven and not a rank-21 correspondence. The integral obstruction in §1 rules out the latter by the requested dihedral mechanism, regardless of canonical-model choices. The canonical-model argument in §3 excludes an extra modulus in smooth equivariant deformations of this resolved normal closure; an abstract extra direction in a Hodge domain does not deform the incidence automatically.

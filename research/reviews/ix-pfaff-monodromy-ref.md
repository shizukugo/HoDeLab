# IX.84a · Pfaffian fourfolds: fixed cycles, integral saturation and monodromy

The claimed fivefold statement holds (with the Hodge-class assertion **very general**, not pointwise). The simultaneous complete-intersection version also works. In particular the corank-four local sphere pairs with the kernel Chern class by **one**, not two. It is not a reflection root for the parameter monodromy. The distinction between these spheres and the ordinary tangency roots is essential.

## Statement and hypotheses

Let $Y$ be smooth connected complex projective of dimension $n=4+c$, $c\ge1$. For each $i\in\{1,\ldots,c\}$ put
\[
 e_i=2m_i\ge2,\qquad A_i=\wedge^2 E_i^*\otimes L_i,\qquad D_i=\det E_i^*\otimes L_i^{m_i},\qquad V_i\subset H^0(Y,A_i).
\]
Use independently variable sections, with parameter space $B=\prod_i\mathbf P(V_i)$ (lines), $N=\dim B$. Write $X=\bigcap_i\{\operatorname{Pf}(s_i)=0\}$ scheme-theoretically, $U\subset B$ for smooth complete intersections of dimension four, $a:X\hookrightarrow Y$, $J=\{j:e_j\ge4\}$, and $K_i=\ker s_i|_X$. A rank-two slot is an ordinary divisor and does not contribute an extra generator.

It suffices that each $V_i$ generate first jets everywhere and separate values at every pair of distinct points. In fact the following weaker hypotheses suffice:

1. Each $V_i$ generates values everywhere.
2. For every $y$ and every nonzero decomposable $\rho\in A_{i,y}^*=\wedge^2 E_{i,y}\otimes L_{i,y}^*$, contraction gives a surjection
   \[
     \ker(\operatorname{ev}_{i,y})\longrightarrow T_y^*Y,\qquad w\longmapsto\langle\rho,d_y w\rangle .
   \]
   This derivative is intrinsic because $w(y)=0$.
3. The map $\tau:T=\prod_Y\operatorname{Gr}_Y(2,E_i)\to\prod_i\mathbf P(V_i^*)$ taking the kernel planes to their projective Plücker evaluations is generically one-to-one. One generically injective slot suffices. This condition is needed below for uniqueness of the tangency, not for fixed cycles or saturation.

For instance, it is sufficient that $\mathbf P_Y(A_i^*)\to\mathbf P(V_i^*)$ be a closed immersion for every $i$: injectivity of its differential modulo the vertical tangent gives condition 2 by duality. No full matrix of first derivatives needs to be prescribed. The $D_i$ are automatically ample: the span of the Pfaffians is basepoint free, and at a fixed corank-two value the differential of the Pfaffian is a nonzero decomposable covector, so condition 2 lets the Pfaffians vanishing at $y$ have arbitrary first derivatives there. The associated morphism is immersive, hence finite onto its image. See the last section for a further weakening of condition 1.

Then $U$ is nonempty and connected. For every fiber over $U$,
\[
 H^4(X,\mathbf Z)^{\pi_1(U)}=F_{\mathbf Z}:=a^*H^4(Y,\mathbf Z)\ \oplus\ \bigoplus_{j\in J}\mathbf Z\,z_j,
 \qquad z_j=c_2(K_j).
\]
This subgroup is saturated and contains all torsion. On rational cohomology, with $q$ the middle intersection form,
\[
 H^4(X,\mathbf Q)=F\perp W,\qquad F=F_{\mathbf Z}\otimes\mathbf Q,\quad W=F^\perp,
 \qquad r=\dim W=b_4(X)-b_4(Y)-|J|.
\]
Here $F\simeq H^4(Y)\oplus\mathbf Q(-2)^{|J|}$ as Hodge structures, not in general orthogonally in the displayed generators. The variation $W$ is primitive. If $W\ne0$ it is absolutely irreducible as a monodromy representation. If $h^{3,1}(X)>h^{3,1}(Y)$ then $r\ge3$ and its monodromy is Zariski dense in $\mathrm O(W,q)$. In the complementary case monodromy is finite and $W$ is of type $(2,2)$. The very general Hodge tensors in the dense case are described below, including what changes at $r$ slots.

## 1. Rank strata and the discriminant

At a skew form of corank $k$, eliminate an invertible skew block by congruence. In block notation the effective skew block is $b=C+B^t A^{-1}B$ for original blocks $A,B,-B^t,C$. The Pfaffian is a unit times $\operatorname{Pf}(b)$; the normal space to the corank-$k$ stratum is $\wedge^2(\ker s)^*\otimes L$, of dimension $\binom{k}{2}$. At corank two the Pfaffian differential is, up to a nonzero scalar, restriction to the kernel plane. At corank at least four the Pfaffian differential vanishes. Thus $K_i$ is everywhere rank two on a smooth complete intersection.

Work over $Y\times B$, or first on the affine section cones and then remove zero sections and projectivize. The exact value strata have the expected codimensions by value generation. Among tuples with all Pfaffians zero, two drops from corank two to four impose $c+10$ conditions, and a corank at least six imposes at least $c+14$. These loci project to codimension $>1$ in $B$.

**Tangency.** At exact corank two in every slot the $c$ equations on values cut a smooth irreducible incidence. Keeping values fixed, the $c$ differentials $d_y f_i$, $f_i=\operatorname{Pf}(s_i)$ in local frames, vary independently and arbitrarily by condition 2. Their matrix has rank $<c$ in codimension $n-c+1=5$. The rank-$c-1$ locus is smooth irreducible of dimension $N-1$ if nonempty: over the value strata one has affine kernels over the irreducible rank-matrix stratum, before removing zero sections and taking the projective quotients. Rank at most $c-2$ has matrix codimension $2(n-c+2)=12$. At a general rank-$c-1$ point all coefficients of the unique relation $\sum\lambda_i d_y f_i=0$ are nonzero. The kernel-plane tuple is general in $T$ since arbitrary exact corank-two values and arbitrary differential matrices occur on the affine cones. The possible empty incidence (e.g. ordinary hyperplanes) causes no problem.

Let $D_{\rm tan}$ denote the closure of the projected tangency locus. If it is a divisor, generic smoothness in characteristic zero makes the above incidence generically unramified over it. Its conormal at a general image point is the line represented by
\[
 (\lambda_i\,d\operatorname{Pf}_{s_i(y)}\circ\operatorname{ev}_{i,y})_i .
\]
Indeed differentiate $f_i=0$ and use the relation to remove the $y$-variation. These functionals descend to the projective tangent spaces because scaling the sections preserves the zeros. Each component is nonzero. Their projective classes recover $\tau(y,(K_i)_i)$, hence the singular point is unique for general parameters on this divisor by condition 3. Exceptional subsets in the incidence have dimension $<N-1$ and cannot add further tangencies there.

Locally eliminate $c-1$ independent equations. In five remaining coordinates $x$ the incidence is $g=0$, $d_xg=0$ for a scalar equation $g(x,s)$. This describes the smooth rank-$c-1$ critical incidence scheme: parameter variations control the value and first derivatives by conditions 1–2. The vertical kernel of its projection is the nullspace of $\operatorname{Hess}_x g$. Generic unramifiedness makes the Hessian invertible, and the above nonzero conormal makes the critical value vanish to first order on a transverse disc. This is one ordinary double point with ordinary smoothing, without requiring second-jet generation or simultaneous first jets at a pair of points.

**A single drop in slot $j$.** The incidence of corank four there and corank two elsewhere is irreducible of dimension $N-1$ and nonempty. At rank four of $E_j$ the required value is zero, and the space of zero-value sections is nonzero by condition 2. The other equations are independent at the general incidence point, cutting a smooth local fivefold $Z$. The Schur block $b$ in slot $j$ now takes values in the six-space $M=\wedge^2\mathbf C^{4*}$ with smooth nondegenerate quadratic form $Q=\operatorname{Pf}_4$. The image of $d_y b|_{T_yZ}$ is a nondegenerate hyperplane for general data. Here is the check under the weaker jet assumption. For each decomposable line $[\rho]\in\mathbf P(M^*)$ (a four-dimensional Plücker quadric), annihilating $d_y b(T_yZ)$ imposes five independent affine conditions on the variations of $s_j$ with value fixed, by condition 2. The union of these bad loci is proper. A projective line in $\mathbf P(M^*)$ meets the quadric, so the annihilator is exactly one-dimensional and its generator is nonisotropic. Equivalently the image is a nondegenerate five-plane. This is a statement about the derivative on $Z$, not on all of $Y$.

Consequently the projection of this incidence has injective differential generically and its image closure $D_j^{\rm drop}$ is a divisor. Write $\mu_j$ for the generator just obtained, a rank-four bivector in the kernel four-space. On all of $T_yY$ write
\[
 \mu_j d_y b+\sum_{i\ne j}\mu_i d_y f_i=0.
\]
The parameter conormal has slot $j$ the rank-four evaluation $\mu_j d_{s_j}b$, and slots $i\ne j$ the evaluations $\mu_i d_{s_i} f_i$ of rank two or zero. **These other components generally need not vanish.** A transverse disc can vary slot $j$ alone.

Under the original pair-value separation in every slot, evaluation subspaces from different base points are disjoint projectively, and evaluation on the dual fiber is injective. Comparing just the $j$-th component of the conormal proves that the general drop point is unique, its divisor is distinct from every other drop divisor, and it is distinct from the tangency divisor. With only conditions 1–3, several drops may be simultaneous or may accompany one tangency. This causes no change in monodromy or saturation: at a general point of each divisor the singularities are finitely many disjoint nodes of the types just described, at most one of tangency type. Indeed bad subsets of the incidences project to codimension at least two; each dominant projection of equal dimensions is generically finite. The local contributions of disjoint nodes multiply.

The dimension estimates also give $U\ne\varnothing$: the bad images have positive codimension, and the intersection cannot be empty since the product of the ample divisor classes is nonzero. It is a connected Zariski open in $B$.

## 2. The drop sphere and the order-two smoothing

This argument is local and works for each slot separately. At a general drop choose a transverse disc through the parameter varying only $s_j$, keeping $Z$ fixed near the point. In local coordinates $x$ on $Z$ and disc coordinate $t$, the map $(x,t)\mapsto b(x,t)\in M$ is a local biholomorphism: its five $x$-directions have the image just computed and the transverse parameter supplies the missing normal. Thus the fibers are
\[
 Q(b)=0,\qquad g(b)=t,\qquad \lambda=dg_0\ne0,
\]
with $\ker\lambda$ nondegenerate. The $x$-Hessian of $Q(b(x,t))$ is nonsingular at zero. After shifting to its moving critical point, its critical value has an exact double zero in $t$: the full six-variable Hessian is invertible, so the Schur complement of its five-variable Hessian is nonzero, and the linear term is zero. By the parameterized Morse lemma the smoothing is a quadratic base change up to a unit. The ordinary dimension-four Picard–Lefschetz transformation is a reflection, so its square is the identity. This proves the local contribution, not an assertion that the total space over this disc is smooth.

To evaluate the Chern class, choose $n_0\in(\ker\lambda)^\perp$ with $\lambda(n_0)=1$ and scale $Q$ and choose coordinates on $\ker\lambda$ so that
\[
 Q(x+u n_0)=x_1^2+\cdots+x_5^2-u^2.
\]
For $x\in S^4\subset\mathbf R^5$ solve $g(a(n_0+x))=t$. The derivative in $a$ at zero is **one for every $x$**, so compactness and the implicit function theorem give a smooth solution $a(x,t)=t+O(t^2)$ uniformly. For small $t\ne0$ this gives an embedded shrinking sphere in $X_t$ whose projectivization is **exactly** $x\mapsto[n_0+x]$, not merely its first-order approximation. On the punctured Pfaffian cone the kernel of the full skew form is isomorphic, by the graph from block elimination, to the kernel of $b$. The projective quadric $Q^4=\{Q=0\}\subset\mathbf P(M)$ is isomorphic to $\operatorname{Gr}(2,4)$ by $[b]\mapsto\ker b$ (decomposable two-form followed by annihilator). Hence the sphere tests the tautological subbundle $S$ on this Grassmannian.

The sphere in $Q^4$ is totally real in the affine quadric $\sum x_i^2=1$. Its normal bundle is $iTS^4$ with sign $(-1)^{4\cdot3/2}=+1$, so its self-intersection is $\chi(S^4)=2$. Its pairing with the Plücker square $h^2$ is zero since $H^2(S^4)=0$. In $H^4(\operatorname{Gr}(2,4),\mathbf Z)$ use $\alpha=c_2(S^*)=c_2(S)$ and $\beta=c_2(\mathbf C^4/S)$, the two Schubert planes (planes contained in a hyperplane, respectively containing a line). They form an integral basis, $\int\alpha^2=\int\beta^2=1$, $\alpha\beta=0$, and $h^2=\alpha+\beta$. Thus the sphere's Poincaré dual in the quadric is $\pm(\alpha-\beta)$ and
\[
 \int_{S^4}c_2(K_j)=\pm1.
\]
Ambient degree-four classes vanish on the sphere since it lies in a small ball of $Y$. The other kernel bundles extend on the contractible local piece of $Z$ because their ranks are constant there. Their $c_2$ also test zero. Choose the orientation to obtain $+1$, and transport the homology class to any desired smooth fiber along a path in $U$. All classes tested are flat. This gives integral functionals $\ell_j$ annihilating the ambient image, with $\ell_j(z_i)=\delta_{ji}$. The drop sphere is therefore **not** in the moving orthogonal complement.

## 3. Integral weak Lefschetz and the fixed part

Do not assume the intermediate Pfaffian intersections are smooth: above dimension five their corank-four loci can already be present. Instead cover $Y\setminus X$ by the $c$ complements of the divisors. Every nonempty finite intersection is the complement of the support of an ample effective sum, hence is smooth affine of dimension $n$. By [Andreotti–Frankel, e.g. Milnor, *Morse Theory*, Theorem 7.1](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/milnmors.pdf) it has the homotopy type of a CW complex of dimension at most $n$. The homological Mayer–Vietoris spectral sequence has $0\le p\le c-1$, $0\le q\le n$. Thus homology vanishes above $n+c-1$, and the group in degree $n+c-1$ is free: its sole graded piece is a subgroup of the top homology at $(c-1,n)$, with no incoming differential. Relative duality gives
\[
 H^k(Y,X;\mathbf Z)=H_c^k(Y\setminus X;\mathbf Z)\simeq H_{2n-k}(Y\setminus X;\mathbf Z).
\]
These groups vanish for $k\le4$ and are free for $k=5$. Consequently restrictions are isomorphisms below degree four and $a^*:H^4(Y,\mathbf Z)\to H^4(X,\mathbf Z)$ is injective with free cokernel. In that cokernel the $\ell_j$ split off the free summand spanned by the $z_j$. This proves integral independence and saturation, including when $Y$ has torsion.

For a single slot with $A$ ample there is also the direct check from [Debarre, *Lieux de dégénérescence*, Theorem 4.1](https://arxiv.org/pdf/math/9812072): his index is $m-1$, expected dimension four, and the deeper locus is empty. The only positive partition at degree four is $(1)$ and $\Delta_{11}(c(K)^{-1})=c_2(K)$. Injection over $\mathbf Q$ and each $\mathbf F_p$, together with integral weak Lefschetz and the natural injections $H^4(-,\mathbf Z)/p\hookrightarrow H^4(-,\mathbf F_p)$, gives the same conclusion. No integral global invariant cycle theorem or mod-$p$ degeneration of Leray is needed.

For rational fixed cycles, over $T$ with tautological planes $S_i$ impose $S_i\subset\ker s_i(y)$ independently. Each condition is the kernel of a surjective evaluation onto the quotient of $A_i$ by the subbundle of forms on $E_i/S_i$ twisted by $L_i$; this quotient has rank $2e_i-3$. The resulting incidence $\mathcal P$ is a product of projective bundles over $T$, smooth projective. Over $U$ it is the smooth universal family itself, since each kernel plane is unique and varies algebraically. Thus it is a smooth projective compactification to which [Deligne's global invariant cycle theorem, in the form of de Cataldo, Theorem 1.2.2](https://arxiv.org/pdf/1506.03642) applies. The rational invariants are exactly the image of $H^4(\mathcal P,\mathbf Q)$ on a fiber.

The projective-bundle hyperplane classes come from the parameters, so restrict to zero. The relative Grassmannian formula leaves ambient classes and degree-four expressions in $c_1(K_i),c_2(K_i)$ with ambient coefficients. The quotient $E_i/K_i$ on $X$ has a nondegenerate $L_i$-valued skew form, giving $\det(E_i/K_i)\simeq L_i^{m_i-1}$. Hence $c_1(K_i)$ is ambient; when $e_i=2$ also $K_i=a^*E_i$. The invariant image is precisely $F$. Every displayed integral generator is flat (the kernel of the family form is globally defined despite the parameter twist). Saturation therefore gives $H^4(X,\mathbf Z)^{\pi_1(U)}=F_{\mathbf Z}$.

Fix an ample class $h$ restricted from $Y$. Both the ambient middle image and $F$ are sub-Hodge structures containing $hH^2(X)$ by weak Lefschetz. The latter Lefschetz summand is nondegenerate by hard Lefschetz on $X$, and its orthogonal complement is primitive, on which the intersection form polarizes. Thus both subspaces are nondegenerate, and $W$ is primitive. The $z_j$ after orthogonal projection off the ambient subspace span a positive definite $(2,2)$ summand. No algebraic inverse Lefschetz operator or integral orthogonal splitting is implicit. In particular $h^{3,1}(W)=h^{3,1}(X)-h^{3,1}(Y)$.

## 4. Reflection group and density

Since $B$ is simply connected, $\pi_1(U)$ is normally generated by meridians at general smooth points of the divisorial components: perturb a null-homotopy in $B$ transverse to their smooth parts and off the codimension-two exceptional sets. Meridians of a single irreducible component are conjugate. The drop contributions are identities. By [Picard–Lefschetz, e.g. Looijenga, §4, Theorem 4.1 and Corollary 4.2](https://webspace.science.uu.nl/~looij101/Topalgvar.pdf), an ordinary transverse tangency gives
\[
 s_\delta(v)=v-q(v,\delta)\delta,\qquad q(\delta,\delta)=2.
\]
If there is no tangency divisor, monodromy is trivial and $W=0$ by the invariant calculation. Conversely a tangency divisor gives a nonzero root in $W$. Hence $W\ne0$ forces its existence, avoiding any unsupported nondefectivity assertion. Then the group $\Gamma$ is generated by one conjugacy orbit of these reflections. The signed integral roots $R$ are a single orbit since a reflection changes its own root's sign. They span $W$ because their common orthogonal is exactly the invariant part. Any nonzero invariant complex subspace of $W_{\mathbf C}$ pairs nontrivially with some root; subtracting that reflection puts the root in the subspace, then the whole orbit. This proves absolute irreducibility.

When $h^{3,1}(W)>0$, Hodge–Riemann supplies negative directions, and a root supplies a positive one, so $r\ge3$. The group is infinite: otherwise an averaged positive definite invariant form and absolute irreducibility would force $q$ to be definite. Here is a short integral-root proof of density, avoiding any need to regard the Pfaffian family as a full linear system of hypersurfaces.

The infinite set $R$ contains $a,b$ with $|q(a,b)|>2$: otherwise integral pairings against a fixed basis from $R$ would leave only finitely many roots, and the faithful permutation action on that spanning set would make $\Gamma$ finite. Write $P=\langle a,b\rangle_{\mathbf Q}$ and $m=q(a,b)$. This is a hyperbolic plane over $\mathbf R$ with **no rational null line**, since $m^2-4$ is not a square for integral $|m|>2$. The product $s_a s_b$ on $P$ has determinant one and trace $m^2-2>2$, and is the identity on $P^\perp$. Its powers are Zariski dense in the one-dimensional torus $\mathrm{SO}(P_{\mathbf C})$. Let $\mathfrak g$ be the Lie algebra of the complex Zariski closure of $\Gamma$, identified inside $\wedge^2 W_{\mathbf C}=\mathfrak{so}(W_{\mathbf C},q)$. It contains $\wedge^2P_{\mathbf C}$. Set
\[
 S=\{v\in W_{\mathbf C}:v\wedge P_{\mathbf C}\subset\mathfrak g\}.
\]
It contains $P_{\mathbf C}$. If a root $d$ is not orthogonal to $P$, the difference $\operatorname{Ad}(s_d)(a\wedge b)-a\wedge b$ is $d\wedge u$ with $u=q(d,b)a-q(d,a)b\ne0$. The vector $u$ is rational and nonisotropic. Subtracting the $P$-component of $d$ inside this wedge and acting by $\mathrm{SO}(P_{\mathbf C})$ gives $d\in S$, because the orbit of $u$ spans the plane. If $d\perp P$ but $q(d,v)\ne0$ for some $v\in S$, reflect $v\wedge p$ for each $p\in P$ and subtract to get $d\wedge p\in\mathfrak g$ again. Thus every root lies in $S$ or is orthogonal to it; $S$ is invariant and equals $W_{\mathbf C}$. Taking brackets of $x\wedge a$ and $y\wedge a$ for $x,y\perp a$ now gives all $x\wedge y$, so $\mathfrak g=\mathfrak{so}(W_{\mathbf C})$. A reflection supplies the other component. This proves full orthogonal Zariski closure.

If $h^{3,1}(W)=0$ the form on $W$ is positive definite by primitivity, hence the integral monodromy is finite. After a connected finite étale cover trivializing it, all rational middle cohomology is fixed. Global invariant cycles on a smooth projective compactification of the pulled-back family express this variation as a quotient of a constant Hodge structure with constant kernel, so the Hodge structure is flat. The original finite monodromy preserves its Hodge decomposition. Absolute irreducibility and conjugation imply that nonzero $W$ is entirely $(2,2)$. This branch does not assert algebraicity of that summand.

## 5. Exact very general splitting, powers and mixed products

In the dense case, put $C^4=F$; take $C^d=a^*H^d(Y,\mathbf Q)$ for $d<4$ and $C^d=h^{d-4}a^*H^{8-d}(Y,\mathbf Q)$ for $d>4$. By weak and hard Lefschetz these last two ranges are all the cohomology in their degrees. Thus $C$ is constant as a graded Hodge structure and $H^*(X,\mathbf Q)=C\oplus W$ with $W$ placed in degree four.

For very general parameters and any fixed smooth projective auxiliary variety $Z$, put $I_t=(W^{\otimes t})^{\mathrm{SO}(W)}$, $I_0=\mathbf Q$. With $\operatorname{Hdg}^p$ denoting rational type $(p,p)$ in degree $2p$, the exact formula, with tensor factors placed in the indicated slots, is
\[
 \operatorname{Hdg}^p(X^k\times Z)=
 \bigoplus_{S\subseteq\{1,\dots,k\}}
 I_{|S|}\otimes \operatorname{Hdg}^{p-2|S|}\!\left(C^{\otimes(k-|S|)}\otimes H^*(Z,\mathbf Q)\right).
\]
Indeed [Cattani–Deligne–Kaplan, Theorem 1.1](https://arxiv.org/html/alg-geom/9402009v1) for the Tate-twisted integral variations of the product family implies that a Hodge class at a very general point has finite monodromy orbit. After clearing denominators, use the algebraic finite spaces of bounded polarization norm in that theorem. Remove the images of nondominating components for all integer bounds, powers and degrees. On a dominating component the local flat branch stays Hodge near the point (the local component has the dimension of the base), hence along continuation; the bounded integral Hodge orbit in a fiber is finite by positivity. Therefore the connected Zariski closure $\mathrm{SO}(W)$ fixes the class, not necessarily the disconnected group.

By the [special orthogonal tensor FFT, Lehrer–Zhang, §§2–4](https://arxiv.org/html/1612.03998v1), $I_t$ is spanned by all placements of pairings $q_W^{-1}\in W\otimes W$, and by one volume tensor $\wedge^r W\subset W^{\otimes r}$ with the remaining positions paired. This holds over $\mathbf Q$ by scalar extension. These tensors are themselves Hodge: the inverse form has type $(4,4)$ and the rational determinant line has type $(2r,2r)$ by conjugation. Hence $I_t$ is of pure type $(2t,2t)$, proving both directions of the formula. For $t<r$ there are only pairings, none in odd degree. At $t=r$ the determinant line is genuinely extra, as a reflection changes its sign. Its algebraicity does not follow from this argument. For independent parameter tuples take the product base and apply the formula separately to the slots for each tuple, since the monodromy groups act independently. Repeated copies of the same fiber count together.

In particular for very general $X$ one has $\operatorname{End}_{\mathrm{HS}}(W)=\mathbf Q$ by the two-slot case, and
\[
 \operatorname{Hdg}^2(X,\mathbf Z)=a^*\operatorname{Hdg}^2(Y,\mathbf Z)\oplus\bigoplus_{j\in J}\mathbf Z z_j
\]
by the one-slot case and integral saturation, with integral Hodge classes defined as the inverse image of rational Hodge classes. For rational algebraicity on powers, ambient Hodge classes must not simply be declared algebraic. If rational HC holds on the relevant ambient powers (and their products with any auxiliary factors used), all constant-part Hodge tensors lift to algebraic classes by the displayed description of $C$, restriction, powers of $h$ and insertion of $z_j$. For $k\ge2$, subtracting the constant-part inverse Poincaré tensor from the full diagonal of $X$ then makes $q_W^{-1}$ algebraic; the constant tensor here requires the ambient square. Consequently this proves rational HC under those ambient hypotheses for $k<r$. The statement about $H^4$ alone requires only the corresponding ambient degree-four hypothesis. There is no claim that individual special smooth fibers have no additional Hodge classes.

## 6. Optional weakening of value generation

Even condition 1 can be replaced by: for each $i,y$ the annihilator of $\operatorname{ev}_{i,y}(V_i)$ in $A_{i,y}^*$ contains **no nonzero bivector of rank at most four**. Retain conditions 2 and 3. This allows projection away from higher-rank bivectors. Here are the adjustments, including the case of jumping evaluation rank.

* For a plane $P\subset E_{i,y}$ the dual of the quotient imposing $P\subset\ker s_i(y)$ is $(P\wedge E_{i,y})\otimes L_{i,y}^{-1}$, all of rank at most four. The quotient evaluation is still surjective, so the compactification is unchanged. At coranks two and four the normal evaluation remains surjective. At corank $k\ge4$, its rank is at least $4k-10$: the rank-at-most-four cone in $\wedge^2\mathbf C^k$ has dimension $4(k-4)+6$, and a linear annihilator disjoint from it off the origin has codimension at least that large. Hence the exact corank-$k$ stratum has at least this codimension by its tangent equations. This gives all the required estimates for deeper strata independently in each slot.
* Over fixed $y$, on the affine cone of sections, the incidence of a plane in the kernel is a vector bundle over $\operatorname{Gr}(2,e_i)$ of total dimension $\dim V_i-1$. The deeper corank-$k$ part has dimension at most $\dim V_i-(4k-10)+2(k-2)=\dim V_i-(2k-6)$, strictly smaller. Thus exact corank-two values exist densely in this incidence, their value locus is irreducible, and their planes are general. Nondegenerate values exist too, by dimension of the image of the incidence. The same argument for $e_i=2$ just says the zero value defines one hyperplane. At $e_i\ge6$ exact corank-four values exist because the value image has dimension at least $4e_i-10$ and its projectivization meets the codimension-six Pfaffian rank locus by projective dimension, while deeper loci have codimension at least fourteen. At $e_i=4$ the required value is zero as before.
* The affine rank-$c-1$ tangency incidence is smooth over $Y$: at corank two variations in each section control the Pfaffian value and its scalar first derivatives independently. Its fibers over $Y$ are irreducible by the fixed-$y$ argument on values and the affine kernels over the rank-matrix stratum. Thus it is irreducible (smooth components are open, their images open, and the fibers connected); removing zero sections and projectivizing preserves irreducibility if nonempty. The drop incidences are smooth of the expected dimension, possibly with several components. The five-condition argument for the Plücker quadric works in every fixed-value fiber and hence generically on every component. Their images therefore give only the same identity contributions. The proofs above apply without a global vector bundle of zero-value sections.

This last variant is unnecessary under the original hypotheses. It isolates how much positivity the argument actually uses.

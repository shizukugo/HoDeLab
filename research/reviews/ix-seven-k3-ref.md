# Referee report: the nonsplit 28-sheet elliptic K3

**Verdict.** The example and the stated uniqueness of its Jacobian in §§5–6 of `ix-seven-quotient.md` hold over complex numbers. In fact the genus-one pullback problem is rigid: the lower torsor itself is trivial. Neither the signature nor vanishing of the lower geometric genus needs to be assumed in the genus-one case. The three returns have irreducible symmetric supports of bidegree $(9,9)$. The resulting K3 has
\[
 \rho=16,\qquad T_{\mathbf Z}\simeq U\oplus U(3)\oplus A_2(-1),\qquad
 \operatorname{End}_{\rm Hdg}(T_{\mathbf Z})=\mathcal O_{\mathbf Q(\zeta_7+\zeta_7^{-1},\zeta_3)}.
\]
The integral orbital order is smaller. An additional construction with a product of curves realizes the **full** Hodge order by integral cycles. This K3 has a singular double-plane model but **no ample class of square two**. None of these conclusions proves a Hodge statement for a Picard-one K3.

## 1. The cover, its signature and the hypothesis on a pencil

Write $G=\mathrm{SL}_2(8)=\mathrm{PSL}_2(8)$, $|G|=504$, $H=D_{18}$ the stabilizer of a nonsplit pair (dihedral of order 18). Write $P\to B$ for the map of rational lines, $Y\to B$ for its Galois closure. The cycle types for orders $2,3,7,9$ on $G/H$ are respectively
\[
 1^4 2^{12},\quad 1\,3^9,\quad 7^4,\quad 1\,9^3.
\]
Indeed a nonidentity nonsplit rotation fixes just its own pair, a split odd-order element none, and for translation by $a\ne0$ the fixed pairs solve $z^8-z=a$, with two solutions per pair. These exhaust the possible nonidentity orders. Thus $2a+3b+4c=9$ for the branch counts of orders $2,3,\{7,9\}$.

The argument of §5 for arbitrary smooth geometrically connected generic curves is sound. On a smooth equivariant model $W$ over $Y$, the multiplicities of the three principal constituents $P_i$ of $\mathbf C[G/H]$ in $H^1(\mathcal O_W)$ vanish by $q(S)=0$. Under the zero-trace hypothesis for the top form, their multiplicities in $H^2(\mathcal O_W)$ are $1,0,0$ in some order: take $H$-invariants, then $G$-invariants, using descent of holomorphic forms to smooth quotient models and complex conjugation. A nonscalar return implies this trace condition since the constant projector acts as zero on the simple transcendental structure. If no inertia has order seven, each order-seven subgroup acts freely on $Y$ and hence on $W$. The virtual structure-sheaf trace at its nonidentity elements is zero; alternatively, the eigensheaves of the free cyclic quotient are torsion line bundles with equal Euler characteristic by Riemann–Roch. Off order seven the three induced characters agree. Their three virtual multiplicities would therefore be equal. Thus $c$ includes a seven and the equation forces $(2,3,7)$. The bound in the vertical-involution argument also checks: a birational image of bidegree $(2,2)$ on a product of two genus-$h$ curves has square at most eight by index against the sum of the two fibres, canonical degree $8h-8$, and arithmetic genus at most $4h+1$. The geometric uniqueness then gives descent in characteristic zero. Application to the original Picard-one double plane here is conditional on the separate non-descent assertion of §4.

For the proposed matrices $A,B$ the trace of $AB$ is $s+s^{-1}$ and its determinant is one. They generate: a subgroup containing elements of orders $2,3,7$ has order a multiple of 42. Indices two and three in $G$ are impossible since $G$ is perfect (the upper and lower elementary groups are commutators with a nontrivial diagonal element and generate $G$). The remaining proper possibilities $42,84,126$ have a normal Sylow seven by the Sylow count, impossible inside its normalizer of order 14. Riemann existence now gives the cover, with $g(P)=0$ by the cycle types.

There is just **one** such cover up to isomorphism after labeling the three branch values by their orders. For any branch triple put $r=\operatorname{tr}(AB)$. The three possible $r$ for order seven are permuted transitively by field Frobenius, which acts on the set of nonsplit pairs. Conjugate $A$ to the upper unipotent with upper entry $1+r\ne0$. Since $\operatorname{tr}(B)=1$, the trace condition forces the lower left entry of $B$ to be one. Conjugation by an upper unipotent centralizing $A$ makes the upper left entry of $B$ zero; the determinant fixes the rest. This proves rigidity in the permutation group, not uniqueness of a marked $G$-triple under inner conjugation alone.

## 2. Genus-one pullbacks: no extra torsors

Assume only that a smooth geometrically integral genus-one curve over $\mathbf C(B)$ becomes, over $\mathbf C(P)$ by the stated nonsplit cover, the generic fibre of a surface birational to a K3. Use relatively minimal smooth fibrations. A rational genus-one pencil on the K3 has no base points: on resolving, a general fibre has canonical intersection zero by adjunction, whereas each base-point blowup contributes its positive multiplicity to that intersection.

The resulting K3 fibration has no multiple fibre. If a fibre were $mD$, $m>1$, then $D^2=0$ and Riemann–Roch gives $h^0(D)\ge2$, hence $h^0(mD)\ge m+1$, contradicting connected fibres and $h^0(F)=2$. It follows that the generic curve has a point over every completed base field. In fact at a general smooth point of each component of multiplicity $n$ a formal transverse arc gives a point over an extension of degree $n$ (the base parameter is a unit times the $n$th power of a parameter). The gcd is one, giving a degree-one divisor by norms and integer combinations, then a rational point by genus-one Riemann–Roch.

Consequently the upper relative Jacobian has the same fibres and Euler number 24: locally over each complete DVR the curve and Jacobian are isomorphic and their minimal regular models are unique ([Stacks, Lemma 55.10.1](https://stacks.math.columbia.edu/tag/0C6B)). Thus its fundamental degree is two. This argument requires no identification of integral cohomology of a torsor with its Jacobian. Jacobians commute with generic field extension.

Let $d$ be the fundamental degree of the **lower Jacobian**. For minimal short coefficients $a_4,a_6$ of degrees $4d,6d$ as sections set
\[
 u_v=\min\{\operatorname{ord}_v(a_4)/4,\operatorname{ord}_v(a_6)/6\},\qquad 0\le u_v\le 5/6,
\]
with infinite order for an identically zero coefficient. The loss at local index $e$ is $\lfloor eu_v\rfloor$ by scaling $x,y$ by powers of weights two and three. Hence
\[
 28d-2=\sum_{w\in P}\lfloor e_w u_{v(w)}\rfloor\le\sum_w(e_w-1)=54.
\]
For the Weierstrass conventions and reduction, see [Tate, §§3, 7–8](https://wstein.org/Tables/antwerp/tate/tate.pdf), [Schütt–Shioda, §§4.5, 4.8, 5.2](https://arxiv.org/html/0907.0298#S4.SS5), [Theorem 6.8](https://arxiv.org/html/0907.0298#S6.ThmTheorem8) and [§8.2](https://arxiv.org/html/0907.0298#S8.SS2).

Thus $d=1$ or 2. For $d=2$ equality holds everywhere, excluding indices seven and nine. The possible signatures are $(2,2,2,3)$ and $(3,3,3)$. In the first, $u_2\ge1/2$ at each two and $u_3\ge2/3$, requiring zero orders totaling at least $9>8$ for $a_4$ and $13>12$ for $a_6$, impossible. The second has solvable monodromy: for $X^3=Y^3=(XY)^3=1$, put $a=YX^{-1}$ and $b,c$ its next two conjugates by $X$. Then $abc=bac=1$, so the normal subgroup generated by $a,b,c$ is abelian with cyclic quotient.

For $d=1$ the loss is 26. Without a seven it would be divisible by three by the cycle types. Hence again the signature is $(2,3,7)$. Place the seven at $0$, three at $\infty$, two at $1$. The three floors in order $2,3,7$ satisfy $12i+9j+4k=26$, giving $(0,2,2)$ by reduction modulo four. Therefore $u_3\ge2/3$, $u_7\ge2/7$ and in fact $u_7\ge1/3$ by the available fractions. The degree-four section needs at least $3+2$ zeros and vanishes identically. The degree-six section has exactly the orders four at infinity and two at zero. The lower Jacobian is
\[
 J_0:\qquad y^2=x^3+t^2.
\]

**The lower class is zero.** Away from zero every place has an unramified point above it and the completed residue fields are complex, so local solubility descends there. At zero the class over $K_v=\mathbf C((t))$ is killed by seven by restriction–corestriction. But $H^1(K_v,J_0[7])=0$: after $v^3=t$, $x=v^2X,y=v^3Y$ makes the curve constant, and a generator of procyclic inertia acts on its seven-torsion by an order-three automorphism or its inverse, with no fixed nonzero point. Indeed the fixed points of $(X,Y)\mapsto(\zeta_3X,Y)$ on $Y^2=X^3+1$ are the origin and $(0,\pm1)$ of order three. Thus generator minus identity is invertible; every cocycle is a coboundary. Kummer gives $H^1(K_v,J_0)[7]=0$.

For clarity, the global step can be proved without invoking a Tate–Shafarevich group calculation. Write $X_0$ for the relatively minimal lower torsor surface and $F$ for a fibre. It has $K_{X_0}\sim-F$: transport a rational top form of divisor minus a fibre on $J_0$ using the canonical identification of generic relative differentials. Local trivializations by points differ by translations, so preserve that differential and the resulting top form; uniqueness of the minimal models at every completion gives the same vertical divisor. There are no horizontal zeros or poles. Also $q(X_0)=0$ by dominance from the K3, hence $p_g=0$ and $\chi=1$. The exponential sequence identifies $\operatorname{Pic}(X_0)$ with $H^2(X_0,\mathbf Z)$. There is no nontrivial torsion line bundle: it and its Serre dual would both have zero sections, contradicting Riemann–Roch. The fibre is primitive: if $F\sim mD$ with $m>1$, Riemann–Roch gives an effective representative of $D$ since $D^2=K D=0$ and $K-D$ has negative ample degree. Then $|F|$ contains a multiple fibre, impossible with local sections. Unimodularity now gives a divisor of fibre degree one, and Riemann–Roch on the generic curve gives a section. This proves actual uniqueness, not just uniqueness up to torsors, for this base-change problem.

Conversely $J_0$ is rational by $(y-t)(y+t)=x^3$, with fibres IV and IV* at zero and infinity. Above zero the four indices seven reduce order 14 to two; above infinity the nine indices three reduce order 12 to zero and one unramified IV* remains. The upper elliptic surface $S$ has $4\,\mathrm{IV}+\mathrm{IV}^*$, Euler number $4\cdot4+8=24$ and fundamental degree two, hence $K_S=0$, $q=0$. It is the required K3.

## 3. The incidence surfaces and faithfulness

Geometric connectedness of the generic elliptic curve preserves the normal closure group under this extension of base fields. A rotation subgroup $C_9\subset H$ acts freely on the other 27 letters. A reflection fixes four letters, so must preserve each of the three length-nine blocks: it fixes at most one point per preserved block, besides the distinguished letter. Hence the other suborbits have lengths $9,9,9$ and ordered-pair stabilizers have order two. Symmetry follows either from the real multiplicity-free decomposition or because the centralizer of the common involution is the translation group, acting transitively on its four fixed letters by involutions.

Over the smooth unbranched open each ordered orbit is a connected cover with geometrically integral elliptic fibres after pulling back $J_0$. Its closure in $S\times S$ is irreducible, with both projections generically of degree nine. No assertion of finiteness over the boundary is needed. A smooth relatively minimal model of each incidence is the minimal elliptic pullback of $J_0$ to $D=Y/C_2$ for such a stabilizer. Indeed $g(Y)=7$, and each involution fixes four points of $Y$ (252 points with order-two inertia distributed among 63 conjugate involutions), so $g(D)=3$. The degree-252 map $D\to B$ has only full indices over zero and infinity, giving 36 IV fibres and no other bad fibres. Thus $\chi=12$, $q=3$, $p_g=14$, and Kodaira dimension one by the canonical formula. The three models are isomorphic over $B$ since all involutions are conjugate, not identical as incidences in the square.

For the action one can avoid any issue with boundary terms in products. On holomorphic two-forms composition over the étale open is ordinary multiplication of the orbital matrices, by summing over intermediate sheets. The result determines the action on the rational transcendental space: a Hodge endomorphism killing $H^{2,0}$ kills its conjugate, so has rational image of type $(1,1)$ in $T$, necessarily zero. Algebraic correspondences preserve $T$ by transposition and preservation of divisors. The orbital algebra is $\mathbf Q\oplus F$, $F=\mathbf Q(\zeta_7+\zeta_7^{-1})$, by the three multiplicity-one, Galois-conjugate degree-nine principal constituents and the constants. The constant projector acts by zero because it is normalized trace and pullback through rational $J_0$. The remaining factor acts **unitally**, so faithfully. The whole product algebra does not act faithfully on $T$.

For each adjacency the traces on the 28 letters give $\operatorname{Tr}_{F/\mathbf Q}(x)=-1$ and $\operatorname{Tr}_{F/\mathbf Q}(x^2)=(28\cdot9-81)/9=19$. With $\theta_i=\zeta_7^i+\zeta_7^{-i}$, $1\le i\le3$, the integral basis has trace-pairing matrix $7I-2\mathbf1\mathbf1^t$. Hence the three coefficients of $x$ sum to one and have square sum three: $x=-1-2\theta_i$. All three occur since the trivial eigenvalue nine is the same and distinct adjacency matrices cannot agree in both factors. Their integral image with the diagonal is $\mathbf Z+2\mathcal O_F$.

The fibre, section and root components give $U\oplus A_2(-1)^4\oplus E_6(-1)$ of rank 16. The automorphism $\tau:x\mapsto\zeta_3x$ acts by $\zeta_3$ on $H^{2,0}$ and commutes with the incidences. Since action on this line embeds the rational Hodge endomorphism ring in $\mathbf C$, the compositum $K=F L$, $L=\mathbf Q(\zeta_3)$, of degree six acts. Thus $6\mid\operatorname{rk}T\le6$, forcing equality and $\rho=16$. All Hodge endomorphisms commute with $K$, and on a one-dimensional $K$-space this gives precisely $K$.

## 4. Determinant, integral order and polarized lattice

Restriction of divisors to the generic fibre, subtracting the degree times the section, identifies the quotient of $\operatorname{NS}(S)$ by the displayed trivial lattice with the Mordell–Weil group ([Schütt–Shioda, Theorem 6.3](https://arxiv.org/html/0907.0298#S6.ThmTheorem3)). It is finite by rank. On adjoining a cube root of $t$ on the upper line the curve becomes constant, and the extension still has degree three by the order-seven zeros. Torsion on the constant curve is constant over the complex numbers, hence must lie in the three fixed points already described. All three descend. Thus the index is three, and
\[
 |\det T|=|\det\operatorname{NS}(S)|=3^5/3^2=27
\]
by primitivity and unimodularity of K3 cohomology.

The coprime discriminants $49,-3$ give $\mathcal O_K=\mathcal O_F[\zeta_3]$, $|d_K|=7^4 3^3$. The integral actions so far give $R=\mathcal O_L+2\mathcal O_K$, of index 16. Identify $T_{\mathbf Q}$ with $K$. Adjoint is conjugation, by symmetry on $F$ and the isometry $\tau$. Thus the form is $\operatorname{Tr}_{K/\mathbf Q}(\alpha x\bar y)$ with $\alpha\in F^\times$, by the nondegenerate trace pairing. Set $M=\mathcal O_K T_{\mathbf Z}$. Then $2M\subseteq T_{\mathbf Z}\subseteq M$. Two is inert in $K$ (residue degrees three and two in the factors), so $M/2M$ is one-dimensional over $\mathbf F_{64}$. The image of $T_{\mathbf Z}$ is a nonzero $\mathbf F_4$-subspace by generation and $\mathcal O_L$-stability. Hence $[M:T_{\mathbf Z}]=4^r$, $r=0,1,2$. Locally at two $M$ is free of rank one over the unramified degree-six integer ring, so its trace-form determinant has valuation divisible by six, by taking the norm of the multiplier in a local basis. Yet this valuation is $-4r$ by $|\det T|=27$. Thus $r=0$. This proves the maximal order claim, including the unscaled real integers; integrality alone is not a claim of algebraicity.

Here is an explicit polarized description, also avoiding genus-uniqueness assumptions for lattices. Choose $\theta$ among the $\theta_i$ positive at the embedding on $H^{2,0}$, and put $p=2-\theta$. Then
\[
 (T_{\mathbf Z},(\ ,\ ))\simeq\left(\mathcal O_K,\ (x,y)\mapsto
 \operatorname{Tr}_{K/\mathbf Q}\left(\frac{\theta}{p^2}x\bar y\right)\right).
\]
The top line belongs to the embedding just specified with $\zeta_3$ acting as on the top form. Indeed the Minkowski class bound $(4/\pi)^3(6!/6^6)\sqrt{7^4 3^3}$ is less than nine. No prime above $2,3,5$ has norm at most eight. The two primes of norm seven are principal, generated by $\theta-\zeta_3$ and its complex conjugate: evaluating $z^3+z^2-2z-1$ at $\zeta_3$ gives $-1-3\zeta_3$ of norm seven, and the difference of the two generators is prime to seven. Thus $T_{\mathbf Z}$ is free of rank one over $\mathcal O_K$. In a free basis integrality puts $\alpha$ in the codifferent of $F$ since $\operatorname{Tr}_{K/F}(\mathcal O_K)=\mathcal O_F$. Its absolute norm in $F$ is $1/49$ by the determinant, so it generates that codifferent, $(p)^{-2}$ since seven is totally ramified and $N(p)=7$. The signature is positive at the top embedding and negative at the other two real places. Hence $\alpha p^2/\theta$ is a totally positive unit, necessarily a square: the signatures of $-1$ and two conjugates of $\theta$ span all signs, and the unit group modulo squares has order eight by Dirichlet. Changing basis proves the formula.

Explicitly the form is the tensor product of the positive $A_2$ trace form for $L$ with the ternary form $\operatorname{Tr}_F(\theta xy/p^2)$ on $\mathcal O_F$. On $1,p,p^2$ the latter has matrix
\[
 \begin{pmatrix}2&1&-1\\1&-1&-7\\-1&-7&-28\end{pmatrix}.
\]
With $a=1+p$, $b=p^2-7p$, the basis $p,2a+b,5a+2b$ has squares $-1,1,-1$ and is orthogonal. Finally $A_2\oplus A_2(-1)$ splits $U$: for simple roots $e,f$ and their negative copies $E,F'$, use $e+E$ and $e+E+F'$. The orthogonal complement has discriminant group $(\mathbf Z/3)^2$, so dividing its form by three gives an even unimodular plane of signature $(1,1)$, namely $U$. This yields the lattice in the verdict.

## 5. Integral algebraic correspondences beyond the orbitals

In fact every $D\in\operatorname{End}_{\rm Hdg}(T_{\mathbf Z})$ is induced by a cycle with integer coefficients. The orbital and automorphism calculations already give $2D$. To get an odd multiple let $C$ be the smooth curve $v^3=t$ over the upper line $P$ (four zeros and one pole ramify, so $g(C)=3$), and $E:Y_1^2=X_1^3+1$. There is a degree-three rational quotient
\[
 q:E\times C\dashrightarrow S,\qquad x=v^2X_1,\quad y=v^3Y_1
\]
by $(\tau_E,\sigma):(X_1,v)\mapsto(\zeta_3 X_1,\zeta_3 v)$. Use graphs and transposes for the integral maps. On $T$, $q_*q^*=3$: on resolving the graph, pullbacks of transcendental classes are orthogonal to every exceptional class on the source side by projection formula. The image of $q^*T_{\mathbf Q}$ lies in
\[
 W_{\mathbf Q}=\big(H^1(E,\mathbf Q)\otimes H^1(C,\mathbf Q)\big)^{(\tau_E,\sigma)}
\]
by invariance and orthogonality to factor classes. This is equality by rank six, since $C/\sigma$ has genus zero and the two nontrivial eigenspaces on $H^1(C)$ have dimension three each. In particular $q_*W_{\mathbf Z}\subset T_{\mathbf Z}$ by rational equality and primitivity, where $W_{\mathbf Z}$ denotes integral invariants.

Write $a=\tau_E^*$, $b=\sigma^*$. Choose a $\mathbf Z[\zeta_3]$-basis $e$ of $H^1(E,\mathbf Z)$, possible since the Eisenstein integers are Euclidean. There is an integral isomorphism
\[
 H^1(C,\mathbf Z)\longrightarrow W_{\mathbf Z},\qquad z\longmapsto -e\otimes bz+ae\otimes z.
\]
Indeed the coefficients on $e,ae$ of an invariant tensor must be $-bz,z$. Under this isomorphism $a\otimes1$ corresponds to $b^{-1}$. The integral operator $q^*Dq_*$ on $W_{\mathbf Z}$ commutes with $a\otimes1$ by equivariance. It therefore corresponds to an integral endomorphism $D_C$ commuting with $b$, and is the restriction of $1\otimes D_C$. Moreover $D_C$ is Hodge: on each $b$-eigenspace the identification tensors with a fixed one-dimensional $a$-eigenline of inverse eigenvalue, hence shifts Hodge type uniformly there.

By integral Poincaré duality and Lefschetz $(1,1)$, $D_C$ comes from a divisor on $C\times C$. Take its exterior product with the diagonal of $E$, then compose with $q^*$ and $q_*$ on the two sides. The resulting integral cycle on $S\times S$ acts by $9D$ on $T$. Subtract four copies of the cycle for $2D$. No division of a cycle or presumption of a saturated cycle-class map is involved.

It follows also that integral cohomological Hodge classes on **this square** are algebraic. In degree four remove the two factor classes. The remaining integral Hodge tensor acts on $T_{\mathbf Z}$ integrally; subtract the above cycle with that action, again removing any factor classes. What remains is rationally in $\operatorname{NS}^{\otimes2}$ by the absence of cross Hodge maps, and integrally there by primitivity of $\operatorname{NS}$ in $H^2$. Products of divisors suffice. All other degrees follow directly from Künneth and Lefschetz $(1,1)$.

## 6. Square two: a singular plane model, never an ample one

For any $h\in\operatorname{NS}(S)$ of square two the positive definite even lattice $N=-(h^\perp\cap\operatorname{NS})$ has rank 15 and determinant $54/\operatorname{div}(h)^2\le54$, by taking the index of $\mathbf Zh\oplus h^\perp$ in $\operatorname{NS}$. It must have a root. Indeed if its minimum squared length were at least four, the translates by $N$ of $f(x)=\max(1-|x|^2/2,0)$ would sum to at most one. For $r$ contributing centers $p_i$, one has $r\sum |x-p_i|^2\ge\sum_{i<j}|p_i-p_j|^2\ge 2r(r-1)$. Integration over a fundamental domain would give
\[
 \sqrt{54}\ \ge\ \operatorname{covol}(N)\ \ge\ \int_{\mathbf R^{15}}f
 =\frac{(2\pi)^{15/2}}{\Gamma(19/2)}\ >\ \sqrt{54}.
\]
Here the final strict inequality already follows from $\pi>3.14$. One sign of a perpendicular $(-2)$-class is effective by K3 Riemann–Roch. Thus no such $h$ is ample.

There is nevertheless a concrete base-point-free **nef** example. Put the unramified pole at $u=\infty$ on $P$. Modulo cubes $t$ is a squarefree quartic $f(u)$ by the ramification data. Rescale to $y^2=x^3+f(u)^2$, and put $v=(y+f)/x$, $w=2x-v^2$. Then $w^2=v^4-8vf(u)$, birationally. Homogenizing gives the sextic double plane
\[
 w^2=zv\big(zv^3-8 f_4(u,z)\big),\qquad [v:u:z]\in\mathbf P^2,
\]
where $f_4$ is the homogeneous quartic. The quartic component is smooth, transverse to $v=0$ at four points and tangent to $z=0$ with contact four at $[1:0:0]$. The two lines meet off the quartic. Thus the double plane has five $A_1$ singularities and one $A_7$ (locally the two branches at the tangency give a square minus an eighth power). Its minimal resolution is the K3 above; the pullback of a line contracts the exceptional curves. This explicitly distinguishes a degree-two map from a degree-two ample polarization.

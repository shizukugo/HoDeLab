# VI · Algebraic Euler traces and the cost of extending a class over a curve

All varieties are complex. Cohomology, homology, Chow groups and K-groups in the argument have rational coefficients. An algebraic class means a **Betti** cycle class. A perfect complex is locally quasi-isomorphic to a bounded complex of finite rank vector bundles. The word *perfect* at a singular point is important here.

There are two different results.

* **KT1–KT2.** For a family of fourfolds over a curve with $b_3=0$, the failure of invariant Hodge classes to come from the total space has two parts: a radical of the algebraic Euler pairing **after** Betti realization, and a degree-six Hodge defect on a smooth projective fivefold. The second part vanishes given algebraicity on one fiber, but also under a condition on exceptional fourfolds which requires **no** such initial value. For nodal total spaces KT5 measures the first part by an excess in negative homotopy K-theory.
* **KT3–KT6.** For a degree-$e$ curve of hypersurfaces with nodal total space, a bounded coherent complex inducing a nonambient middle character on the smooth fibers must fail to be perfect over **more than $e/2$ distinct base points**. A weighted version holds for ordinary multiple points. There are moving families through a **single fixed fourfold and marking**, with no common base point, for which every successful complex must fail at **every** one of $3es^5$ total-space nodes. The degree of the fourfold is $2s$; for sextics its marked Hodge germ in the full equation space is smooth of codimension 141. The obstruction persists under trace from arbitrary finite covers of the curve.

These are statements about actual families, not lifts to any order. No bound on the ranks of bundles, length of resolutions on the smooth part, or degrees of supporting cycles enters. No claim that a given marked germ admits a compactification with ordinary singularities is made. Neither an arbitrary algebraic representative nor a counterexample to rational HC is obtained.

## KT1 · A trace exact sequence without a hypersurface assumption

For a smooth projective variety $T$ put
$$
D^j(T)=H^{2j}(T,\mathbf Q)\cap H^{j,j}(T),\qquad
A^j(T)=\operatorname{cl} CH^j(T)_{\mathbf Q}.
$$
Use the rational Chern character on complex topological K-theory, $K^0_{\rm top}(T)_{\mathbf Q}\simeq H^{\rm even}(T,\mathbf Q)$. Inside it the image $B(T)$ of algebraic $K_0(T)_{\mathbf Q}$ is exactly $\bigoplus A^j(T)$. For the latter assertion one can resolve structure sheaves: the leading character of a codimension-$j$ structure sheaf is its fundamental cycle, and higher terms can be subtracted by descending induction on $j$. Equivalently use the rational Chow character. See [Atiyah–Hirzebruch, *Vector bundles and homogeneous spaces*](https://hirzebruch.mpim-bonn.mpg.de/id/eprint/87/1/27_Vector%20bundles%20and%20homogeneous%20spaces.pdf), [Borel–Serre, *Le théorème de Riemann–Roch*](https://www.numdam.org/item/BSMF_1958__86__97_0/) and the [character statement in Friedlander, Thm. 1.1](https://dornsife.usc.edu/ericmfriedlander/wp-content/uploads/sites/233/2023/06/lectures4.pdf).

The trace pairing is
$$
\chi(b,c)=\int_T b^\vee c\,\operatorname{td}(T),\qquad (b^\vee)_j=(-1)^j b_j
$$
in character coordinates. This is the algebraic Euler characteristic of derived Hom for algebraic inputs. It is perfect on the full rational topological group. Write $\mathfrak R(T)$ for its radical on $B(T)$, **not** on the raw Chow or algebraic K-group. Indeed the graded radical for ordinary integration on $\bigoplus A^j$ is an ideal preserved by $\vee$, and the Todd class is a unit there. Thus the left and right Euler radicals both equal that graded radical.

Let $f:\mathcal X\to U$ be a smooth projective family of connected fourfolds over a smooth connected algebraic curve. Let $Y$ be a smooth projective compactification of $\mathcal X$, mapping to the smooth completed curve $C$. Fix a fiber $i:X\hookrightarrow Y$, write $r=i^*$, and use a relative polarization $h$ on the smooth family. It extends as a divisor class by closure. Define
$$
W=H^4(X,\mathbf Q)^{\pi_1(U)}\cap D^2(X)\cap\ker(h\cup-),\qquad R=W\cap rA^2(Y).
$$
Write $q$ for the positive definite middle intersection form on $W$. The fixed part is constant as a Hodge structure by [Deligne, *Théorie de Hodge II*, 4.1.1–4.1.2](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf#page=39) ([text](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.1-the-fixed-set-theorem.html)).

**Trace sequence.** If $H^3(X,\mathbf Q)=0$, there is an exact sequence
$$
0\longrightarrow \mathfrak R(Y)\longrightarrow W/R
 \xrightarrow{\ [w]\mapsto [i_*w]\ } D^3(Y)/A^3(Y)\longrightarrow0. \tag{1}
$$
In particular, if $W$ is algebraic on one smooth fiber, then $D^3(Y)=A^3(Y)$ and the entire obstruction to relative algebraicity is a failure of numerical equivalence to imply Betti homological equivalence **on algebraic surface classes of $Y$**. The same conclusion holds if only $i_*W\subset A^3(Y)$ is known. A nonzero radical here would contradict a case of the standard conjecture on numerical equivalence; its absence is not assumed.

**Proof.** Let $L$ be ample on $Y$. The form $\int_Y Lxy$ is nondegenerate on $D^2(Y)$ and on $A^2(Y)$. Both contain the whole nonprimitive Hodge summand $L D^1(Y)$ by hard Lefschetz and the divisor theorem. That summand is nondegenerate by the divisor index theorem, and the orthogonal primitive Hodge part is positive definite. Hence $L A^2(Y)$ pairs perfectly with $A^2(Y)$. Classes in degrees zero, two, eight and ten satisfy HC by the divisor theorem and hard Lefschetz. Consequently
$$
D^3(Y)=L A^2(Y)\oplus N,\qquad N=D^3(Y)\cap A^2(Y)^\perp,\qquad
\mathfrak R(Y)=N\cap A^3(Y).
$$
Here the perpendicular uses integration against degree four. In particular $\dim N=\dim D^2(Y)/A^2(Y)$.

Restriction maps $D^2(Y)$ onto the invariant Hodge part by Deligne's theorem and splitting of polarizable rational Hodge structures. Its nonprimitive summand already comes from $A^2(Y)$: the inverse Lefschetz decomposition on the fiber is monodromy-equivariant, and an invariant Hodge divisor lifts to a Hodge divisor by the same fixed-part argument in degree two. This is an algebraic lift by Lefschetz $(1,1)$.

The kernel on $D^2(Y)$ is algebraic. Shrink $U$ to be affine around the chosen point. The edge map $H^4(\mathcal X_U)\to H^0(U,R^4f_*\mathbf Q)$ is injective: the affine curve has homotopy dimension at most one and $R^3f_*=0$. A kernel class therefore comes from $H_6$ of the boundary by support duality. The image in $H_6(Y)$ is the sum of the images from projective resolutions of the components: for a proper source only the bottom weight contributes to the smooth projective target, and this weight comes from resolutions. A Hodge vector lifts to a Hodge vector in the sum by semisimplicity. The sources have dimension at most four, so this uses only divisors on fourfolds and degree zero on threefolds. For this homology-image argument see [Deligne, *Théorie de Hodge III*, §§8–9](https://www.numdam.org/item/PMIHES_1974__44__5_0/) and [Voisin, Thm. 4.4 and Cor. 4.5](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/JOMP_V01N01P02Paper.pdf). Thus $D^2(Y)/A^2(Y)\simeq W/R$.

Put $W_0=W\cap R^{\perp_q}$. By the projection formula $i_*W_0\subset N$. This map is injective: pair $i_*w$ with any Hodge lift of $w$ to get $q(w,w)$. Equality of dimensions now identifies $i_*W_0=N$. Also $i_*R\subset A^3(Y)$ by algebraic restriction and pushforward. Identifying $W/R$ with $W_0$, the left arrow in (1) is the inverse of this Gysin isomorphism on $\mathfrak R(Y)$. This proves (1). Without $b_3=0$ the injection $i_*W_0\hookrightarrow N$ still holds; the edge-map proof of surjectivity does not.

**Pointwise scope.** $R$ consists of relative classes, not of all classes algebraic at $X$. Restriction of any class on $Y$ is flat on $U$. Conversely if the same flat class is algebraic at uncountably many points of $U$, it comes from $Y$: take countably many products of relative Hilbert schemes with rational coefficients, and on each irreducible component use constancy of the fiber class in the pulled-back local system. One successful component must dominate the curve. Close a generic multisection there and push forward its cycles divided by the generic degree; take closure in $Y$. On a dense open this is the average of the same flat class and hence gives it on all smooth fibers. This uses neither the deformation of a prescribed initial cycle nor a variational HC theorem. In particular a missing relative direction may still be algebraic at the specified point.

## KT2 · Eliminating one side of (1) without an initial algebraic value

Let $C\to |\mathcal O_{\mathbf P^5}(d)|$ be nonconstant from a smooth connected projective curve, with smooth general fiber; $e>0$ is the degree of the pulled-back parameter hyperplane bundle. Let $Z\subset M=\mathbf P^5\times C$ be the total hypersurface and $Y\to Z$ a projective resolution isomorphic over the regular locus. Use the smooth family over $U\subset C$. Thus $Y$ is a fivefold, $b_3(X)=0$, and $Z$ is ample of class $d h+e f_0$ in cohomology, where $h$ comes from projective space and $f_0$ is the pullback of a point. No condition on the singularities is needed in this paragraph. For the four-dimensional components of the preimage of $Z_{\rm sing}$ choose smooth projective resolutions $T_j$.

**Boundary implication.** Proper pushforward induces a surjection
$$
\bigoplus_j D^2(T_j)/A^2(T_j)\ \longrightarrow\ D^3(Y)/A^3(Y). \tag{2}
$$
Indeed $H_4(Z)\to H_4(M)$ is injective: by duality for the smooth affine complement of dimension six, $H^j(M,Z)=0$ for $j<6$. The image of $i_*w$ in $H_4(M)$, using Poincaré duality on $Y$, is zero for $w\in W$: test against $h^2,h f_0$. It is therefore zero in $H_4(Z)$. The relative homology of the resolution modulo the exceptional preimage agrees with that of $Z$ modulo its singular locus, by contraction of the closed sets and properness. The pair sequence places $i_*w$ in the image of $H_4$ of that preimage. Apply the weight and Hodge lifting argument of KT1; components of dimension below four contribute only algebraic Hodge classes. Now (1) gives (2).

Thus for **any** such marked curve a failure of relative algebraicity forces either a nonzero $\mathfrak R(Y)$ or a failure of fourfold HC on a resolution of an exceptional component. For instance the latter alternative is absent for uniruled $T_j$: dominate by $\mathbf P^1\times T^3$, resolve indeterminacy by blowups with centers of dimension at most two, and use the degree formula and HC in dimensions at most three. It is also absent for ordinary points of multiplicity at most five resolved by one blowup: the exceptional varieties are smooth degree-at-most-five hypersurfaces in $\mathbf P^5$ (for the line-correspondence argument see [FC2](complete-intersection-cylinders.md)).

Here is one sufficient input for the **other** side, not requiring HC on the dominating fourfold. If $Y$ is dominated generically finitely by $P^4_0\times B$, where $P^4_0$ denotes any smooth projective **fourfold** with $H^3(P^4_0)=0$ and $B$ a smooth projective curve, then $\mathfrak R(Y)=0$. On the product all algebraic even classes are sums of algebraic classes from the fourfold times $1$ or a point, in the two critical degrees four and six: the cross terms vanish by $H^3=H^5=0$, and the other coefficients are obtained by restriction and integration over $B$. The fourfold intersection pairing on its algebraic classes is nondegenerate by the same primitive and divisor argument as above. The product therefore has zero radical. Resolving a rational map by smooth blowups adds only shifted cohomology of centers of dimension at most three, all of whose Hodge classes are algebraic; the blowup maps and inverse decompositions are algebraic. Equivalently in dimension five the radical dimension is $\dim A^3-\dim A^2$, unchanged by these blowups since the added algebraic ranks in complementary degrees agree. A numerically zero class pulls back to one by the projection formula, while pullback on Betti cohomology is injective by the generic degree. This proves the assertion. Together with (2) this gives a sufficient condition for all invariant middle Hodge classes, without supplying such a domination in general.

## KT3 · Local traces for isolated ordinary total-space singularities

Assume now that every singular point $p$ of $Z$ is an ordinary multiple point of multiplicity $m_p\ge2$: its projectivized tangent cone $E_p\subset\mathbf P^5$ is smooth. Blow up the points in $M$, writing $j:Y\hookrightarrow\widehat M$ for the smooth strict transform, $E_p$ also for the exceptional divisor on $Y$, and $H_p=c_1(\mathcal O_{E_p}(1))$. Its normal class is $-H_p$. The fibers of $Z\to C$ need **not** be nodal or even have isolated singularities. Letters $h,f_0$ also denote their pullbacks.

For $y\in H^4(Y)$ take the unique normalization $x$ modulo $h^2,h f_0,E_p^2$ with
$$
\int_Y x h^2 f_0=\int_Y xh^3=0,\qquad \int_{E_p} x|_{E_p} H_p^2=0\quad(\text{each }p). \tag{3}
$$
Indeed $\int_Y h^4 f_0=d$, $\int_Y h^5=e$, $E_p^2|_{E_p}=H_p^2$, and all positive-degree ambient restrictions to $E_p$ vanish. Write $P$ for this normalized space, $\rho x=i^*x$ for the smooth-fiber restriction, and
$$
\lambda_p(y)=x|_{E_p}\in H^4(E_p)_{\rm prim}.
$$
Thus $\rho x$ is precisely the primitive projection of $i^*y$. The joint $\lambda$ is injective on $P$: by the pair sequence for contraction of the $E_p$, a class restricting to zero comes from $H^4(Z)$, which is ambient by the same affine argument as in KT2. Deligne gives $\rho(P)=H^4(X)_{\rm prim}^{\pi_1(U)}$. In particular for nodes **every** primitive invariant is Hodge, since $E_p$ is then a quadric fourfold with only diagonal cohomology. The Hodge statement uses that these normalizations and restrictions are Hodge maps.

**Where algebraic and topological K-theory differ.** Any rational topological K-class on $Y$ gives local vectors by applying $\lambda$ to $\operatorname{ch}_2$. If $b$ is such a class and $u\in A^2(E_p)_{\rm prim}$, choose an algebraic K-class $z_p(u)$ on $Y$ whose Betti character is just $(j_p)_*u$ in degree six, $j_p:E_p\to Y$. Then
$$
\chi(b,z_p(u))=\int_{E_p}\lambda_p(\operatorname{ch}_2 b)\,u. \tag{4}
$$
Indeed the terms from degrees zero and two of $b$ give multiples of $H_p^2$ against $u$: the Todd class restricts to a polynomial in $H_p$ by the tangent and normal sequences and $H^2(E_p)=\mathbf Q H_p$. In the nodal case take $u_p$ equal to the difference of the two ruling plane classes. They sum to $H_p^2$, have squares one and mutual product zero, so $u_p^2$ integrates to two. These facts also follow from $Q^4=\operatorname{Gr}(2,4)$ by intersecting the planes of lines through a point and of lines in a plane. Write $\lambda_p(y)=l_p(y)u_p$; (4) is then $2l_p(\operatorname{ch}_2 b)$.

For an actual bounded coherent complex $F$ on $Z$, work in $G_0$, the Grothendieck group of coherent sheaves. Restrict its class to $Z_{\rm reg}$ and lift to $G_0(Y)=K_0(Y)$, possible by localization (extend coherent sheaves and take alternating sums). Define $\lambda_p(F)$ using this lift. It is independent of the lift: a difference is a sum of pushforwards from the $E_q$, and by Riemann–Roch its degree-four character is a sum of pushes of degree-two classes there. These restrict at $p$ to multiples of $H_p^2$. In particular this definition is additive and agrees with the smooth-fiber character after primitive projection via (3).

If $F$ is perfect near $p$, then $\lambda_p(F)=0$: near $E_p$ use its derived pullback, which restricts to a constant virtual bundle there. The difference from the chosen lift on this open is again supported on $E_p$. No converse is needed. In particular a perfect complex on the entire singular $Z$ can never supply a nonambient character. The same last obstruction applies to topological bundles **on $Z$** by $H^4(Z)=H^4(M)$; it does not apply to all topological bundles on $Y$.

## KT4 · A strict lower bound on the number of affected fibers

For a bounded coherent complex $F$ with nonzero primitive degree-four character on a smooth fiber, let $S(F)$ be the set of points of $C$ over which at least one $\lambda_p(F)$ is nonzero. Set $m_t=\max_{p\mapsto t} m_p$ among total-space singularities over $t$. Then
$$
\boxed{\displaystyle\sum_{t\in S(F)} m_t> e.} \tag{5}
$$
In fact (5) holds for **any** normalized rational Hodge class $x$ with $\rho x\ne0$, using its nonzero local vectors. Thus it applies to topological K-lifts whose degree-four character on the resolution is Hodge. For nodes this Hodge condition is automatic. The result is about the number of distinct fibers, not the number of points in a single bad fiber. In particular even a rational sum of arbitrarily many complexes, each nonperfect over at most $\lfloor e/2\rfloor$ base points in the nodal case, cannot work. Their exceptional sets need not agree.

**Normal identity.** For $x,y\in P$ one has
$$
d\int_Y hxy+e\,q(\rho x,\rho y)=\sum_p m_p\int_{E_p}\lambda_p(x)\lambda_p(y). \tag{6}
$$
Here $q$ denotes the fiber intersection pairing also before imposing Hodge type. In fact $j_* x=0$ in $H^6(\widehat M)$ by (3): the test space is spanned by $h^3,h^2f_0$ and the exceptional cubes by the point blowup formula. Pull back by $j$ and multiply by $y$; the normal class is $d h+e f_0-\sum_p m_p E_p$.

**Strict positivity of the first term.** For $0\ne x\in P$ of Hodge type, $\int_Y h x^2>0$. A general projective hyperplane gives a smooth section $D$ avoiding all exceptional divisors. It is ample as a hypersurface in $\mathbf P^4\times C$, so $H^2(D)$ is spanned by $h,f_0$. By (3) the restriction of $x$ is primitive for $h+c f_0$ there, $c>0$. It remains to check injectivity on $P$; $h$ itself need not be ample on $Y$.

Put $V=Z\setminus D$ with projection $V\to\mathbf A^5$. This projection is proper, finite off the common base $B\subset\mathbf A^5$ of the equations, and has preimage $B\times C$ over $B$. Two distinct smooth equations have no common factor, so $\dim B\le3$. In the Stein factorization $V\to V'\to\mathbf A^5$, $V'$ is affine of dimension at most five, $B'=V'\times_{\mathbf A^5}B$ is affine of dimension at most three, and the first map is an isomorphism off $B'$. Hence
$$
H_6(V,B\times C)=H_6(V',B')=0,\qquad H_6(B\times C)=0.
$$
The first equality uses proper contraction of closed subsets (the quotient spaces agree, and the algebraic pairs are triangulable). The vanishings use the affine homotopy dimension theorem, [Hamm, *Zum Homotopietyp Steinscher Räume*, Satz 1](https://geodesic.mathdoc.fr/item/JRAM_1983__338_152496/) ([statement and references](https://arxiv.org/pdf/2410.04291#page=1)). Thus $H_6(V)=0$. Contracting the exceptional divisors shows $H_6(Y\setminus D)$ comes from $\bigoplus H_6(E_p)$. By support duality the kernel of restriction $H^4(Y)\to H^4(D)$ is therefore spanned by exceptional squares, since $H^2(E_p)=\mathbf Q H_p$. It misses $P$. Hodge–Riemann on $D$ proves strict positivity.

**Removing vertical terms before estimating a fiber.** This step prevents a false positivity assertion for an arbitrary lift on the resolution. Put $V_0=\ker(\rho:P\to H^4(X))$. The proof of KT1 using $b_3=0$ shows that the entire restriction kernel in degree four is supported over finitely many fibers. Its Hodge part is algebraic. More precisely $V_0$ is the sum of the normalized images of $H_6$ of individual fibers; these are Hodge substructures by properness and strictness. Normalizing a class supported over $t$ subtracts only a multiple of $h f_0$ and exceptional squares over $t$, since its smooth-fiber restriction is zero. Its $\lambda$ therefore has no entries outside $t$.

Choose an ample rational polarization $L=h+c f_0-\epsilon\sum m_p E_p$ with $c>0$ and $0<\epsilon<1/d$ sufficiently small, by the point blowup construction. On $P$ the form $\int_Y Lxy$ polarizes the primitive part in degree four: $H^2(Y)$ is spanned by $h,f_0,E_p$ by contraction and weak Lefschetz, so (3) implies $L^2x=0$. For $v\in V_0$ equation (6) gives
$$
\int_Y Lxv=(1/d-\epsilon)\sum_p m_p \int_{E_p}\lambda_p(x)\lambda_p(v).
$$
Consequently the normalized vertical images for distinct fibers are orthogonal, with nondegenerate restriction to each by polarization. Replace $x$ by its orthogonal projection $x'$ away from $V_0$. This preserves Hodge type and $\rho x$, and **cannot introduce a nonzero entry over a new fiber**. It can change individual entries over one fiber. By (3) we have $\int_Y Lx'v=0$ for the full restriction kernel, including $h f_0$ and all $E_p^2$.

For every reduced irreducible component $T$ of a fiber of $Y\to C$, the image of $x'$ in $IH^4(T)$ is primitive for $L|_T$. Indeed for any $b\in IH^2(T)$ its homological push to $Y$ lies in degree-four cohomology by duality and is supported on this fiber. It is in the restriction kernel. Pairing it with $Lx'$ therefore gives zero, which tests primitivity by intersection duality. Here the push is the dual of ordinary restriction followed by $H^*(T)\to IH^*(T)$, not a conjectural algebraic correspondence. The latter map is compatible with Hodge structures, the ordinary cohomology action, and the fundamental-class pairing: for two ordinary classes of complementary degrees their intersection pairing is integration of the cup product on $[T]$. Equivalently use the map from constants to the intersection complex and its dual; their composite is the fundamental class, as seen on the dense smooth open. Thus
$$
\int_{[T]} (x')^2\ge0
$$
by the middle Hodge–Riemann relations for intersection cohomology, [de Cataldo–Migliorini, Thm. 2.2.3 and §7](https://arxiv.org/pdf/math/0306030#page=12). For smooth components this is just ordinary Hodge–Riemann. Multiplicities in the fiber are positive; every $E_p$ over $t$ is among its components. Hence
$$
\sum_{p\mapsto t}\int_{E_p}\lambda_p(x')^2\ \le\ q(\rho x,\rho x).
$$
All summands are nonnegative by primitivity on $E_p$. Insert this in (6) for $x'$ and use the strict positivity already proved. Dividing by $q(\rho x,\rho x)>0$ gives (5).

There is also a rank bound. Take the orthogonal lifts of $W$ just constructed, and write $r_t$ for the rank on them of the joint restriction over $t$. The sum of local pairings over $t$ is a positive semidefinite form bounded by $q$; in a $q$-orthonormal basis its trace is at most $r_t$. Taking the trace of (6) therefore yields $\sum_t m_t r_t>e\dim W$ if $W\ne0$. For nodes in particular the number of total-space nodes exceeds $e\dim W/2$. The rank here is a rank of **invariant classes**, not a period derivative rank.

## KT5 · Exactly what negative K-theory would have to supply at nodes

Suppose all $k$ singular points of $Z$ are nodes. Use the coordinates $l=(l_p)$ of KT3. Write
$$
T_{\rm top}=l(H^4(Y)),\qquad T_{\rm alg}=l(A^2(Y))\subseteq T_{\rm top}\subseteq\mathbf Q^k,\qquad v=\dim V_0.
$$
Then
$$
\begin{aligned}
\dim T_{\rm top}&=v+\dim W,& \dim T_{\rm alg}&=v+\dim R,\\
KH_{-1}(Z)_{\mathbf Q}&\simeq\mathbf Q^k/T_{\rm alg},&
\operatorname{Gr}^W_4H^5(Z,\mathbf Q)&\simeq\mathbf Q^k/T_{\rm top}.
\end{aligned} \tag{7}
$$
In the last formula coordinates are for rational vector spaces; the Hodge structure has type $(2,2)$. In particular there is a natural surjection from this negative **homotopy** K-group to the weight-four piece, in character coordinates, and its kernel has dimension $\dim\mathfrak R(Y)=\dim W/R$. Equality of ranks would suffice **without an initial algebraic fiber**. No comparison of ordinary negative K-theory with homotopy K-theory is used. Compare the general proposed weight formula in [Burke–Popa–Shen, *Negative K-theory and Hodge theory*, Conjecture C](https://people.math.harvard.edu/~mpopa/papers/NegativeK.pdf#page=4); no conjecture there is an input.

Indeed $P$ is entirely Hodge by injection into the quadrics, so $V_0$ is algebraic by KT1. This proves the first line. For the second, apply [Cisinski, Thm. 3.9](https://arxiv.org/pdf/1003.1487#page=18) to the abstract blowup square with center the nodes $\Sigma$ and exceptional preimage $E$. The three other schemes are smooth, hence $KH_{-1}$ vanishes on them and $KH_0=K_0$. The desired group is the cokernel of $K_0(Y)\oplus K_0(\Sigma)\to K_0(E)$. On each quadric Chow and even Betti cohomology agree by Schubert cells. Ranks are supplied by $\Sigma$, and all positive powers of $H_p$ separately by exceptional divisor classes and their powers on $Y$. What is left is exactly the ruling coordinate modulo $T_{\rm alg}$. For topological $K^0$ the analogous cokernel is $\mathbf Q^k/T_{\rm top}$ by the rational character. The ordinary cohomology contraction sequence identifies it with the image of $H^4(E)\to H^5(Z)$; the next term $H^5(Y)$ is pure of weight five, proving (7) by strictness. In particular this is not a claim that the entire topological odd K-group is the indicated cokernel.

By (4) a vector $b\in T_{\rm alg}^\perp$ gives an Euler-invisible algebraic class $\sum_p b_p z_p(u_p)$. It is Betti zero **exactly** for $b\in T_{\rm top}^\perp$, by pairing with topological classes. The resulting quotient is the entire radical by (1), (2) and dimension. Consequently passing from algebraic to topological tests can lose precisely the question being asked, even though all the local plane classes are algebraic.

**Simplification for nodal fibers.** If in addition every singular fiber of $Z$ has only nodes, then $v=0$. Such a fiber has $H_6$ generated by a hyperplane cut. Indeed the link of a fourfold node is the unit tangent sphere bundle of $S^4$, a rational homology seven-sphere by the Euler number two. In a smoothing the replacement retracts onto $S^4$ by the affine quadratic equation, so Mayer–Vietoris leaves $H_6$ unchanged. One may smooth in the full hypersurface system, not necessarily along $C$. Contracting $E$ on a fiber of $Y$ now shows that its $H_6$ image in $Y$ is spanned by $h f_0$ and exceptional squares: the hyperplane cut avoiding the nodes lifts and all other terms come from the exceptional quadrics. Normalization kills these. If $\dim W=1$, the two possible dimensions of $KH_{-1}(Z)_{\mathbf Q}$ are therefore $k-1$ and $k$. **Any one nontrivial dependence among the $k$ local ruling generators in that group** gives an actual relative class spanning the line: lift the relation through the displayed algebraic cokernel, restrict its degree-four character, and subtract the ambient part. KT4 shows why looking for a dependence confined to a few fibers cannot do this.

## KT6 · A fixed marking requiring nonperfection at every node

For every $s\ge3$ fix a sufficiently general smooth degree-$2s$ fourfold
$$
X=(\textstyle\sum_{i=1}^3 A_i^0 B_i^0=0)\subset\mathbf P^5,
\qquad S=(A_1^0=A_2^0=A_3^0=0),
$$
where all six forms have degree $s$. Choose $S$ smooth and write $a=[S]-(s^3/(2s))h^2$. We will choose the tuple once, with primitive rational Hodge space exactly $\mathbf Q a$. The normal sequence gives $c(N_{S/X})=(1+s h)^3/(1+2s h)$, whence $q(a,a)=s^5/2$. The examples have the following properties for **every** $e\ge12$:

1. There is a degree-$e$ family over $\mathbf P^1$ through this same $X$, with no common point of the equations. The total space has precisely $k=3es^5$ nodes, over distinct points, and all singular fibers are nodal.
2. The primitive class has a relative algebraic representative. Nevertheless **every** bounded coherent complex on the total space with nonzero primitive degree-four character at $X$ is nonperfect at **all** $k$ nodes. Even the span of complexes each perfect at just one node of its own choice misses the line.
3. After any finite surjective change of smooth connected projective base curves, a successful complex must be nonperfect at some point over **each original node**, even allowing ramification there.

**Rank of the marking.** In the full degree-$2s$ equation space the marked Hodge germ is smooth of codimension
$$
[z^{2s}](1+z+\cdots+z^{s-1})^6
=\binom{2s+5}{5}-6\binom{s+5}{5}+15. \tag{8}
$$
This is 141 for sextics and asymptotic to $13/16$ of the full equation dimension as $s$ increases. To see both the rank and the choice of tuple, let $J$ be the ideal of all six factors in the polynomial ring $D$. Smoothness rules out a common projective zero, so $D/J$ is Gorenstein with socle degree $b=6s-6$. The primitive middle period functional $\lambda_a$ on $D_b$ is nonzero. The derivative of the Hodge equations tests $\lambda_a(gD_{b-2s})$ for a change $g$ of equation, by differentiating the pole-two residue; see [Griffiths' description in Deligne, §9.2](https://translations.thosgood.net/hodge-theory/hodge-theory-iii/9.2-hodge-theory-of-smooth-hypersurfaces-following-Griffiths.html) and [PS1](iv-period-square.md). Varying the six factors preserves the cycle locally and gives every $g\in J_{2s}$. Hence $\lambda_a$ kills $J_b=J_{2s}D_{b-2s}$. The socle pairing gives derivative kernel exactly $J_{2s}$. A slice of the factor variations has differential isomorphic onto this kernel; applying the inverse function theorem inside the zero set of a maximal independent subset of the period equations proves **actual** smoothness and (8).

Any second rational primitive direction Hodge throughout a small ball of tuples must likewise kill $J_b$ at the center and is therefore proportional to $a$ by residue duality. In a flat trivialization each other rational direction consequently has proper analytic Hodge locus. Baire gives the required rank-one choice. Smooth tuples exist by taking a general smooth complete intersection $S$, then general complementary factors, using Bertini away from $S$ and absence of simultaneous zeros on $S$.

**Moving the equations.** Write $e=u+v$ with $u,v\ge6$. On $\mathbf P^5\times\mathbf P^1$ take general forms $A_i,B_i$ of bidegrees $(s,u),(s,v)$ respectively, prescribing the chosen tuple at a fixed $t_0$. Use $F=\sum_i A_iB_i$ as equation. At each point away from $t_0$ the six sections have freely variable first jets, and freely variable second jets in the projective-space directions, by multiplying the variable part by a base linear form vanishing at $t_0$. The six common zeros are transverse, since vanishing costs six conditions and dependent derivatives at least one more on the six-dimensional product. Their number is
$$
\int (s h+u f_0)^3(s h+v f_0)^3=3 e s^5.
$$
Two distinct common zeros over the same base point cost twelve conditions on eleven parameters by independent point evaluation. At each common zero the six factors are local coordinates, giving a total node. The fiber quadratic form there is also nondegenerate for a general choice: degeneracy on the fixed five-dimensional tangent hyperplane is one further proper condition on the invertible first-jet matrix.

Away from the common zeros, varying the factor paired with a nonzero value gives arbitrary jets of $F$ of the indicated orders by the product rule. Thus a total singularity costs seven conditions, and a singularity of a fiber with degenerate spatial Hessian also costs at least seven (value, five spatial derivatives, Hessian determinant). Both are avoided. This excludes any identically zero equation on a fiber as well. The map to equations has degree $e$ since its coefficient sections have no common zero. Finally evaluate at six fixed distinct times other than $t_0$. At any fixed spatial point the evaluations of the six factors at these times are independent, even with their prescribed central values. Simultaneous vanishing of the six equations costs six conditions on five spatial parameters. Thus there is no common base point.

**The exact support.** The threefold $A_1=A_2=A_3=0$ in $Z$ supplies a coherent structure sheaf restricting near $t_0$ to the desired surfaces. Its strict transform in $Y$ meets each $E_p$ transversely in a plane: in the local coordinates above the threefold is one of the two coordinate three-spaces in the quadric cone. Its degree-four character is its fundamental cycle, so its ruling coordinate at every node is $\pm1/2$. As $W=\mathbf Q a$ and $V_0=0$, the entire topological coordinate image in (7) is this one line. Every nonzero primitive restriction has a nonzero coordinate at each node. KT3 proves assertion 2. In these examples (7) gives $\dim KH_{-1}(Z)_{\mathbf Q}=3es^5-1$; after choices of signs the unique relation uses every generator.

For assertion 3 the base change $Z'\to Z$ is finite flat. A bounded coherent complex on $Z'$ restricts over the smooth family to a perfect complex. If it detects at one lift of $t_0$, its primitive character there is $c a$, $c\ne0$, by the rank-one choice. By flatness of the cohomology class on the connected smooth-family open it is the same $c$ times the pulled-back marking throughout. On the étale locus the pushforward to $Z$ adds the sheets, so its primitive character is the degree times $c a$, transported back to $t_0$. If the complex were perfect at every point over one original node, the finite pushforward would be perfect near that node: remove the closed image of the nonperfect locus and use restriction of scalars for finite locally free algebras. This contradicts assertion 2.

The fixed marking in KT6 is already algebraic. The unbounded cost is imposed on **extensions over these compactified curves**, not on representatives on $X$ or even on the open smooth family. In particular one cannot infer it for arbitrary compactifications by counting singularities of the fibers alone. For an unanchored high-rank marking on a positive-dimensional algebraic marked locus, (1) applies on a smooth marked curve through the point; (2) applies to nonconstant curves of equations. The further hypotheses of KT3–KT5 must be checked on the total space of that curve. Neither the existence of a favorable curve nor the vanishing of the indicated radical follows from smoothness of the marked period germ.

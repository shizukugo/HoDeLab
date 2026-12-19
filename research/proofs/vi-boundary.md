# VIB · A cubic obstruction to finding a boundary point by moving zeros

**Result for review.** The obstruction applies to *arbitrary algebraic families* of smooth sections, not just linear ones. Its local version also applies to real flat lifts on analytic germs. The geometric estimate behind it concerns the entire common part of two Cartier cuts, with multiplicities. It is sharp in degree order even for smooth surfaces. We do not claim sharpness of the constant, or a matching construction for a nonzero primitive cohomology class.

Let $X$ be a smooth connected complex projective fourfold, $A$ very ample, $h=c_1(A)$, $R_i=H^0(X,A^i)$, $P_d=\mathbf P R_d$, and $U_d\subset P_d$ the smooth divisors. Write $P_X=\ker(h:H^4(X,\mathbf Q)\to H^6(X,\mathbf Q))$. For a smooth connected parameter space $S\to U_d$ let $p:W\to S$, $q:W\to X$ be the pulled-back incidence and put
$$
\ell_S:P_X\longrightarrow H^1(S,R^3p_*\mathbf Q)
$$
for the Leray class of $q^*\alpha$. The fiber term vanishes by weak Lefschetz and duality. On rational Hodge classes this is the topological invariant of the normal function, up to twist and clearing denominators; see [BFNP, §§1–2, 6](https://www.math.umd.edu/~pbrosnan/Papers/gg-current.pdf#page=2) and [NF1](iv-normal.md). No algebraic lift of $\alpha$ is assumed.

There are $\epsilon>0$ and $d_0$ depending only on $(X,A)$ such that for $d\ge d_0$:

1. If $S\to U_d$ is algebraic and the closure of its image has codimension $<\epsilon d^3$ in $P_d$, **$\ell_S$ is injective**. In particular every component of every torsion-order zero locus of a nonzero primitive Hodge input has codimension at least $\epsilon d^3$. The same obstruction holds for a rational splitting without pointwise torsion.
2. Even locally, let $0\ne\alpha\in P_X\cap H^{2,2}$ and take a real flat lift to $H^4(X,D;\mathbf R)$ on a simply connected chart of smooth sections. Every actual analytic branch where it lies in $F^2$ has codimension at least $\epsilon d^3$. There is **no algebraicity hypothesis on this branch**. For smooth hypersurfaces $X\subset\mathbf P^5$ of arbitrary degree $r\ge6$ with $A=\mathcal O_X(1)$, both bounds hold with the common lower bound
$$
\frac{1}{8^5}\binom{\lfloor d/16\rfloor+3}{3}\qquad(d\ge4r).
$$
In particular the bounds do not deteriorate with the Hodge codimension of an input marking on those fourfolds.
3. For a linear system meeting $U_d$, a nonzero primitive kernel on its smooth open requires codimension at least $\frac{19}{162}d^3-O_X(d^2)$.

This strengthens the quadratic exclusion for zeros in [NF4–5](iv-normal.md) and the fixed quadratic budget for linear systems in [VB5](v-boundary.md). The mechanism is different from estimating the dimension of the detecting locus. It uses a **relative** period, then an actual affine family of sections forced by those periods, then an obstruction to cancellation as *cycles* on a smooth member. We first prove the last obstruction.

## VIB1 · Weighted secants bound simultaneous contact

Embed by $A$ in $\mathbf P(V)$. Fix $k\ge0$ with $K_X+kA$ nef (additive notation for line bundles). Let $D=(f=0)\in U_d$ with $d+3>k$, and define $q_d=\max(1,d/(d+3-k))$. If $Y,Z\subset X$ are **distinct integral surfaces**, neither contained in $D$, of degrees $b_Y,b_Z$, let $m_{Y,C}$ denote the coefficient of $C$ in $D\cdot Y$. Then
$$
\boxed{\quad\sum_C\min(m_{Y,C},m_{Z,C})\deg C\ \le\ 3q_d b_Yb_Z.\quad} \tag{1}
$$
The sum runs over the common curves of the two cuts. This includes arbitrary singular branches of the surfaces. Merely bounding the degree of the reduced intersection would not give (1).

**One projection and two intersection budgets.** Take a general linear projection $\pi$ to $\mathbf P^2$ whose center misses both surfaces. It is finite on them, by ampleness, and on their normalizations $\bar Y,\bar Z$. Form
$$
\bar Y\times_{\mathbf P^2}\bar Z.
$$
Take the disjoint union of resolutions of its normalized dominant components, resolving also the secant map below; write $M$ for the resulting smooth projective surfaces together, and $x,y:M\to X$ for the two points. The product has general degree $b_Y b_Z$, with no generic multiplicities by separability. In particular $H=\pi(x)^*\mathcal O(1)$ satisfies $H^2=b_Y b_Z$ on the union. Over the generic point of any curve in the plane the finite normal covers are flat (torsion-free over a DVR), so the fiber product there has no components lost on passing to the dominant reduced components: its algebra is flat with reduced generic fiber.

The projected coordinates identify $x^*A$ and $y^*A$ with $H$. Subtract the two homogeneous coordinate vectors using these identifications. This is a vector of sections of $H$ in the kernel of the linear projection $V\to\mathbf C^3$, not identically zero on any component since $Y\ne Z$. Its projective direction is the secant map. On $M$ let $L$ be the pullback of the target hyperplane bundle. Thus $L$ is nef and $H=L+E$ for the effective common zero divisor $E$ of the differences. For a prime curve $R$ mapping to a curve of coincidences $x=y$, put $u_R=\operatorname{ord}_R E$. We will spend both
$$
H\cdot E=H^2-H\cdot L,\qquad L\cdot x^*D=d H\cdot L. \tag{2}
$$
Using the second with its **contact multiplicities**, rather than bounding the degree of one limiting direction, is essential.

**Branches.** Fix a common curve $C$, a prime $P$ above it on $\bar Y$ and a prime $Q$ above it on $\bar Z$. Let $a_P,b_Q$ be the orders of $f$ there and $n_P,n_Q$ the residue degrees over $C$. Then $m_{Y,C}=\sum_P n_P a_P$ and likewise for $Z$, by [the finite birational order formula](https://stacks.math.columbia.edu/tag/02MJ). Consider the primes $R$ on $M$ mapping to $P,Q$ with $x=y$ over $C$, and put $n_R=[\mathbf C(R):\mathbf C(C)]$. They satisfy
$$
\sum_{R\mid P,Q}n_R\ge n_P n_Q,\quad H\cdot R=n_R\deg C,\quad
v_R(x^*f)\ge a_P,\quad v_R(y^*f)\ge b_Q. \tag{3}
$$
Indeed the product of the two residue fields over $\mathbf C(C)$ is here the tensor product, a product of fields of total degree $n_P n_Q$. Each gives a generic point in the plane fiber product by imposing equality over $C$ (base change from the image curve to the diagonal copy of $C$). Each lifts to the normalization and strict transform, by the flatness above and finiteness of normalization. The last two inequalities use the positive ramification indices of the divisorial valuations. No assumption that the residue degrees are one is made.

At the generic point of $R$, divide the vector of coordinate differences by a uniformizer to power $u_R$ and reduce. Its direction gives a nonzero vector up to scale in $T_X(-1)$ at the common point: in an affine chart of a nonvanishing projected coordinate this follows by subtracting the equations of $X$ and retaining the first term. It lies in $\ker d\pi$ up to twist. More precisely, on the normalization of $R$ we have a generically nonzero map $L^{-1}\to x^*T_X(-1)$, using the tautological line of the secant map and $V\otimes\mathcal O\to T_{\mathbf P(V)}(-1)$. The image lies in the indicated subbundle by the generic calculation. If
$$
u_R<\min(v_R(x^*f),v_R(y^*f)), \tag{4}
$$
then $df$ kills that direction, by the same subtraction applied to a local representative of $f$. Here $u_R$ is the order of the differences, not an order of $f$.

**Three projections.** Choose three projections successively so that for each $C$ any three directions as above, one for each projection over a common geometric generic point of $C$, are linearly independent. To see this, there are only finitely many common curves. At the generic point of each, the kernel of the differential of the next projection on $T_X$ is a general two-plane in dimension four: in an affine chart two independent linear differentials can be prescribed there. It can avoid each of the finitely many previously obtained lines at step two, and each of the finitely many spans of two at step three. These open conditions over algebraic closures of function fields can be met by constant complex projection coefficients, since a nonzero polynomial over an extension field cannot vanish on all complex tuples. This also works simultaneously with the open condition of finiteness. Write subscripts $j=1,2,3$ for the three constructions.

Choose any $R_j$ lying over $P,Q$ for each projection. If (4) holds for all three, pass to a smooth projective curve dominating their normalizations over $C$ (take a component of the normalized product dominating $C$). The exterior product of the three line maps lands generically in the conormal direction of $D$ under
$$
\bigwedge^3(T_X(-1))=\Omega_X^1\otimes K_X^{-1}\otimes A^{-3}.
$$
Since $D$ is smooth, $df:A^{-d}|_D\hookrightarrow\Omega_X^1|_D$ is a subbundle. Thus the nonzero map from $\bigotimes_j L_j^{-1}$ factors everywhere through $A^{-d-3}\otimes K_X^{-1}$ on that curve. Comparing degrees and dividing by its degree over $C$ gives
$$
(d+3-k)\deg C\le\sum_j\frac{L_j\cdot R_j}{n_{R_j}}. \tag{5}
$$
No bound on the genus or on jets of equations of $C$ is needed.

Put $m=\min(a_P,b_Q)$. If even one (4) fails then its $u_{R_j}\ge m$. Otherwise use (5) and (3). Both cases give
$$
m\deg C\le\sum_{j=1}^3\left(u_{R_j}\deg C+
 \frac{v_{R_j}(x_j^*f)\,L_j\cdot R_j}{(d+3-k)n_{R_j}}\right).
$$
Average independently over the choices for each $j$ with probabilities proportional to $n_{R_j}$, then multiply by $n_Pn_Q$. By (3) and nonnegativity the right side is bounded by the sum over all these $R$ of
$$
u_R H_j\cdot R+\frac{v_R(x_j^*f) L_j\cdot R}{d+3-k}.
$$
Sum over $P,Q,C$. Each $R$ in a fixed projection is used only once. By (2) its projection's total budget is at most
$$
H_j^2-H_j\cdot L_j+\frac{d}{d+3-k}H_j\cdot L_j\le q_d b_Yb_Z
$$
since $0\le H_j\cdot L_j\le H_j^2$. Finally $\min(\sum_P n_P a_P,\sum_Q n_Q b_Q)\le\sum_{P,Q}n_Pn_Q\min(a_P,b_Q)$ by subadditivity in each argument, or by repeating each entry according to its residue degree. This proves (1).

**Consequences and sharp scale.** Suppose $\sum_i t_i[D\cdot Y_i]=0$ as a formal one-cycle on $D$ for distinct integral surfaces meeting $D$ properly and nonzero coefficients. Take $i$ of maximal $|t_i|$. Along every curve, $m_{i,C}\le\sum_{j\ne i}m_{j,C}$, hence $m_{i,C}\le\sum_{j\ne i}\min(m_{i,C},m_{j,C})$. By (1)
$$
d b_i\le 3q_d b_i\sum_{j\ne i} b_j. \tag{6}
$$
Thus total degree $\le d/(3q_d)$ gives independence, uniformly even for growing lists and unbounded coefficients. Also an integral surface contained in a smooth $D$ has degree a positive multiple of $d$: its divisor class on $D$ lifts integrally from $X$ by weak Lefschetz. In particular no such surface occurs in this small-degree range.

The power of degree in (1) and the linear scale in (6) cannot be improved in general. On $\mathbf P^4$ take a hyperplane $T$, smooth $D=(f=0)$ and general degree-$d$ form $g$. The integral surfaces $Y=T\cap V(g)$ and $Z=T\cap V(g+f)$ have degree $d$ and identical cuts of degree $d^2$ on $D$ (take $D$ transverse to $T$). The same construction on a fixed smooth hyperplane threefold of $X$ gives total surface degree $2d\int_Xh^4$. These are sharpness tests for **formal** cancellation; $[Y]-[Z]=0$ on $X$, so they do not assert a split nonzero invariant.

## VIB2 · From a splitting to forbidden cancellation

Use the following implication of [VB1](v-boundary.md), proved there by relative hard Lefschetz and the decomposition theorem for the intersection complex of the changed incidence. On a smooth algebraic parameter space meeting $U_d$, if $\ell$ vanishes over its smooth-member open and the locus of nonzero restrictions of $\alpha$ contains no divisor, then $q^*\alpha$ vanishes on the **regular locus of the total incidence**. This is stronger than vanishing over the smooth-member open, and allows a singular total space. We use that implication, not any assertion that a nonzero global invariant must have a nonzero germ.

Consider an affine system $f+K$, $K\subset R_d$ a vector space, $D=(f=0)$ smooth, $f\notin K$, and $B=\operatorname{Bs}K$ reduced of dimension $\le2$. Suppose its total surface degree is at most $d/(3q_d)$, and no divisor of parameters detects $\alpha$. Then $\ell_{(f+K)\cap U_d}(\alpha)=0$ implies $\alpha=0$ (we identify the affine system with its projective chart).

Indeed use $M=\{(x,s):f(x)+s(x)=0,\ s\in K\}$ with map $\lambda$ to $X$. The inverse image $M'$ of $X\setminus B$ is an affine bundle there by evaluation, and lies in $M_{\rm reg}$, as does $D\times\{0\}$. If $\ell=0$ then $\lambda^*\alpha|_{M_{\rm reg}}=0$ by VB1. As in [VB5](v-boundary.md), $\alpha$ lifts to $z\in H^4(X,X\setminus B)$ with zero image in $H^4(M_{\rm reg},M')$: lift first using the affine bundle isomorphism, then subtract the boundary of the class in $H^3(X\setminus B)$ corresponding to a boundary preimage in $H^3(M')$. Restrict along $D\times\{0\}$. By duality with supports the resulting zero in $H^4(D,D\setminus(B\cap D))$ is exactly the Cartier cut of $z\in H_4(B)$ in $H_2(B\cap D)$. Both are top homology groups on their possible components of dimensions two and one, respectively. The coefficients are Cartier multiplicities by cap with the Thom class of $D$, or by resolving the surfaces and adding the branch orders as in (3). Thus this is a zero *formal cycle*, not just a vanishing in $H_2(D)$. Equation (6) gives $z=0$.

Two useful applications follow.

* **Linear cost.** For $L\subset P_d$ linear of codimension $c$ meeting $U_d$, it suffices to consider $c+5(d+1)<\binom{d+3}3$, since otherwise the claimed bound already holds. By [VB2](v-boundary.md) the divisorial components of the detecting locus on $L$ are hyperplanes, at most $d$ of them. Intersect their vector hyperplanes to get $K$, using any one hyperplane of $L$ instead if there are none. Choose $f$ smooth outside the listed hyperplanes and $K$. Then $f+K$ avoids those divisors; to apply the previous argument one must also exclude new divisors after restriction. Use VB1 **on $L$ minus the listed hyperplanes**: its regular incidence contains the images both of $M'$ and of $D\times\{0\}$. In the preceding relative-pair argument replace $M_{\rm reg}$ by the inverse image of that regular locus. Thus the conclusion holds without needing any further slicing assumption. The base of $K$ has dimension at most two, and its total surface degree $E$ satisfies
$$
\binom{d+3}3-\binom{d-E+3}3\le c+d
$$
with negative twists contributing zero, by finite birational projection of the union to $\mathbf P^3$ as in VB2. Hence a nonzero kernel forces $E>d/(3q_d)=d/3-O_X(1)$, giving $c\ge (1-(2/3)^3)d^3/6-O_X(d^2)$ as stated.
* **Products with a spare twist.** Suppose $K=G R_{d-a}$, the span of products, $G\subset R_a$ nonzero, $d-a\ge2$, and $V(G)$ has dimension at most two and total surface degree $\le d/(3q_d)$. Then **there is no divisorial detecting locus** on $f+K$ if $f\notin K$. In fact if there were one, take a general parameter on it lying on no other component of the discriminant of the affine system. It is a discriminant component since smooth members do not detect. At any singular point $x$ of this member, the affine first-jet kernel through that parameter is contained in the component by irreducibility. Its projective closure is a positive-dimensional linear system entirely detecting, by closedness of nonzero restrictions ([L1](detecting-families.md)). Its base lies in $(D\cap V(G))\cup\{x\}$: away from $V(G)$ and $x$ use products with a factor double at $x$ but nonzero at the test point. On $V(G)$ the affine members agree with $f$. The base has dimension at most one by the degree observation following (6). This contradicts the [fixed-base theorem B1](linear-base.md), which applies to singular members as well. The kernel has positive dimension since the first jet costs at most five and $K$ contains a copy of $R_{d-a}$ of dimension at least $\binom{d-a+4}4$ by projection. If $f\in K$ instead, $V(G)\subset D$ forces $\dim V(G)\le1$. The same first-jet argument on $\mathbf P(K)$ excludes divisorial detection, and the incidence over $X\setminus V(G)$ is a projective bundle in the regular locus. For a splitting, VB1 and injectivity of projective bundle pullback force $\alpha|_{X\setminus V(G)}=0$, hence $\alpha=0$ by $H_4(V(G))=0$.

In particular in the second case a nonzero primitive input cannot split on the smooth open of $\mathbf P(\mathbf C f+G R_{d-a})$. The proof never prescribes an algebraic surface for that input.

## VIB3 · Relative periods and actual moving families

For $D$ smooth the exact sequence of the pair gives local systems with their mixed Hodge structures
$$
0\to V_D:=H^3(D)/H^3(X)\to E_D:=H^4(X,D)\to P_X\to0. \tag{7}
$$
Here the quotient notation uses weak Lefschetz, and the final image is exactly the primitive space by dual weak Lefschetz. $V_D$ is pure of weight three. Under $E_D=H_c^4(X\setminus D)$, duality pairs it perfectly with $H^4(X\setminus D)$ into $\mathbf Q(-4)$. We use functoriality and strictness for the Hodge filtration, also for relative cohomology of algebraic pairs ([Deligne II](https://www.numdam.org/item/PMIHES_1971__40__5_0/), [III](https://www.numdam.org/item/PMIHES_1974__44__5_0/)).

**From splitting to relative lifts.** Suppose $S\subset U_d$ is smooth locally closed algebraic and $\ell_S(\alpha)=0$. For every connected affine algebraic curve $C\to S$ the class $q^*\alpha$ on $W_C$ is zero: in Leray the fiber term and degree-one term are zero, while $C$ has homotopy dimension at most one. It suffices throughout to use smooth affine curves and finite unions of them meeting in finitely many points, for which this dimension bound follows also by normalization and gluing. Hence the pullback of $\alpha$ to $X\times C$ lifts to $H^4(X\times C,W_C)$. Its restrictions to the fiber pairs are flat by local topological triviality. The same holds for each Hodge component of $\alpha$, with an $F^p$ lift for a component of type $(p,4-p)$: the kernel of $H^4(X)\to H^4(W_C)$ is a Hodge substructure, and one uses strictness in the relative sequence.

For a real $(2,2)$ input there is at each smooth $D$ a **unique real lift in $F^2$**: strictness supplies a complex lift $b$, and $v=b-\bar b\in V_{D,\mathbf C}$ has $v=v_+-\bar v_+$ with $v_+\in F^2 V_D$, because $V_{D,\mathbf C}=F^2\oplus\overline{F^2}$. Subtract $v_+$; uniqueness follows from the same decomposition. This lift varies real analytically (equivalently use the filtered duality and holomorphic period equations below). On a curve as above it is flat. Indeed, for an $F^2$ lift over the total pair, its difference with its conjugate comes from $H^3(W_C)$. At one fiber the image of that group in $V_D$ is a pure Hodge substructure, so the correction $v_+$ there comes from $F^2 H^3(W_C)$ by strictness. Subtract the corresponding relative boundary globally. The restrictions are flat, real at that fiber and therefore real throughout, and still in $F^2$. This proves flatness on $S$: at each point any prescribed nonzero tangent direction is realized by cutting a local affine open by regular functions with suitable independent differentials, then taking a smooth affine curve open through the point. The covariant derivative of the unique lift therefore vanishes.

For a nonzero rational input not of type $(2,2)$ choose a nonzero component with $p\ge3$ by conjugation. At any point of $S$ take a union of affine curves in an affine open through that point whose tangent lines span its tangent space (take closed cuts there, shrinking the common affine open as needed). The preceding argument supplies **one** $F^p$ lift at the point continuing flatly in $F^p$ along all those curves. This weaker conclusion will suffice for $p\ge3$.

**From a flat lift to splitting.** A monodromy-invariant lift in (7), even over $\mathbf R$, implies $\ell_S(\alpha)=0$ for our rational input. Here is a direct check avoiding assumptions about extension classes. Restrict to a connected finite graph mapping to $S$ surjectively on $\pi_1$ (for a smooth algebraic base choose generating loops). Degree-one local-system cohomology injects on that graph by the crossed-homomorphism description. Leray for the pair over the graph surjects in total degree four onto the invariant relative sections, since there are only columns zero and one. The image of a lift in absolute cohomology of the product of $X$ with the graph is $\alpha+u$, where $u\in H^1(\text{graph})\otimes H^3(X)$, and it restricts to zero on the incidence. Push this restriction back by the fiberwise divisor Gysin map. The incidence class is $dh$ since the base has $H^2=0$, so $dh\,u=0$, hence $u=0$ by hard Lefschetz. This Gysin computation uses the ordinary complex normal line of the family of smooth divisors, or its Thom class pulled back to the graph. Thus the Leray class dies on the graph, proving the claim.

## VIB4 · The cubic cost of a flat $F^2$ lift

We give the period argument because an estimate on the tangent to an ordinary Hodge locus on $D$ does **not** answer this relative question. Put $M_l=H^0(X,K_X\otimes A^l)$. For a locally flat $\beta\in E_D$ and $D=(f=0)$, use its compact homology class in $H_4(X\setminus D)$ and define
$$
L_j(\omega)=\int_\beta\frac{\omega}{f^{p+j}},\qquad \omega\in M_{(p+j)d},\qquad j\ge0.
$$
For $d$ large the pole-$l$ forms span $F^{5-l}H^4(X\setminus D)$, **before** quotienting by primitive ambient cohomology, by the Griffiths–Green calculation in [Schnell, §1.2, p. 729, preceding (2)](https://www.math.stonybrook.edu/~cschnell/pdf/papers/residues.pdf#page=5). The required positive-twist vanishings follow by Serre. Hence $L_0=0$ means exactly $\beta\in F^p$, and $L_1\ne0$ if the image of $\beta$ has nonzero type $(p,4-p)$ and is not in $F^{p+1}$. Derivatives are ordinary denominator derivatives on fixed compact chains in a sufficiently small chart.

Use the affine cone of an actual reduced analytic branch as in assertion 2, with $p=2$, and suppose its codimension is $c$. At a smooth point let $W\subset R_d$ be its tangent, including the scaling direction. For $p\ge3$ use instead the tangent of the algebraic family of VIB3, with the common lift on spanning curves, again including scaling. In both cases
$$
L_1(W M_{pd})=0. \tag{8}
$$
For $p=2$ work on a nonempty smooth open of the branch where the first kernel below has constant rank. A single such point will suffice for the contradiction. No identification of $W$ with the full kernel of the differentiated equations is used.

Choose $a=\lfloor d/16\rfloor$. There are fixed $K,e_0$ such that
$$
\dim M_l/(W M_{l-d})\le Kc\qquad(d+e_0\le l\le7d). \tag{9}
$$
Indeed use finitely many generators of $K_X\otimes A^{e_0}$ and the polynomial ring of the embedding. In high degrees copies of its degree-$(l-e_0)$ piece surject onto $M_l$ by Serre vanishing, and the polynomial preimage of $W$ in degree $d$ has codimension $c$. The quotient dimension by its multiples grows at most by the ratio of the two full polynomial dimensions, bounded by $7^{\dim\mathbf P(V)}$. For this normalized Hilbert monotonicity pass to an initial monomial ideal and delete a uniformly chosen variable occurrence in a uniform monomial of degree $t+1$. The output is uniform in degree $t$, by summing the exponents plus one, and deletion preserves standard monomials. Compare [V5.28](v-density.md).

For $T\in M_s^*$ write $I_a(T)=\{g\in R_a:T(g M_{s-a})=0\}$. Whenever $T$ annihilates $W M_{s-d}$ and $s-a$ is in (9), transposing the pairing gives $\operatorname{codim} I_a(T)\le Kc$. Suppose
$$
Kc<\binom{a+3}3. \tag{10}
$$
Then the base of every such $I_a(T)$ has dimension at most two and total surface degree $\le a$. Indeed a threefold imposes at least the right side by linear projection. A reduced union of surfaces of total degree $e$ imposes at least $\binom{a+3}3-\binom{a-e+3}3$ conditions with the second term zero for $e>a$, by projection to distinct hypersurfaces in $\mathbf P^3$ as in VB2. In particular $I_a(T)$ is nonzero.

We use a fixed $p_0\ge0$ and a base-point-free space $U_f\subset R_{d+p_0}$ of first-order derivatives of $f$ including operators of order zero. Namely twist the bundle of differential operators $A^d\to A^d$ of order at most one by $A^{p_0}$ and apply global sections to $f$. A common twist suffices by the symbol sequence with ends $\mathcal O_X,T_X$ and $H^1(A^{p_0})=0$. Smoothness gives base-point-freeness. As in [V5.31, §2](v-ambient.md), if $g\in R_a$ and the preceding moment vanishes with multiplier $g^{j-1}$, then
$$
T(\omega)=L_j(g^j\omega),\quad s=(p+j)d-ja
\quad\Longrightarrow\quad T(U_f M_{s-d-p_0})=0. \tag{11}
$$
Indeed locally write the operator as $\xi+u$. Adding $\mathrm d(\iota_\xi(g^j\eta)/f^{p+j-1})/(p+j-1)$ to the form with numerator $g^j\eta(\xi+u)f$ (operator applied to $f$) lowers the pole by one and leaves a numerator divisible by $g^{j-1}$. The exact correction is global by the symbol and cancellation of twists; so is the resulting numerator after division. The same reduction gives $L_1(U_f M_{pd-p_0})=0$ from $L_0=0$ without any $g$.

Here is the key vanishing test. If $T$ as above kills the multiples of both $U_f$ and $W$, $s-a$ is in (9), and
$$
s-2a-3(d+p_0)
$$
is sufficiently positive, then $T=0$. Take two general sections of $I_a(T)$ and three of $U_f$. They have no common zero: the first two cut to dimension at most two outside their base, and the last three have no base. The exact Koszul complex twisted to target $K_X A^s$ has acyclic terms by Serre, since the displayed difference is the smallest twist. Their multiples therefore span $M_s$. If $s>7d$, the same proof uses just five sections of $U_f$ and needs neither $W$ nor the first kernel.

For $p=3,4$ apply the test immediately to $T=L_1$ with $s=(p+1)d$ using (8). This contradicts $L_1\ne0$. For $p=2$ let $G=I_a(L_1)$, a holomorphic kernel bundle on the chosen open by (8)–(10) and the rank choice. We claim
$$
L_j(g^j M_{r_j})=0,\qquad r_j=(2+j)d-ja,\qquad g\in G,\quad j\ge1. \tag{12}
$$
The first identity is the definition. Induct on the open, taking $g$ varying holomorphically in the bundle. To differentiate the $(j-1)$-st identity at a point test it on $g_{\rm fixed}Q$ with $g_{\rm fixed}$ equal to the value of $g$ there, $Q\in M_{r_j-d}$. The numerator derivative still has $j-1$ factors of that value thanks to the fixed one, so vanishes by the preceding identity. The denominator derivative says exactly that $T=L_j(g^j\,\cdot)$ kills $W M_{r_j-d}$. It kills the derivative space by (11). The vanishing test applies since $r_j-2a-3(d+p_0)\ge d-4a-3p_0$ for $j\ge2$, and $r_j-a\ge d+e_0$ for $d$ large. This proves (12) in every order. The argument adapts the absolute filtration method of [V5.38](v-filtration.md), but its consequence here is a splitting rather than a supported class on the smooth member.

Freeze one point $f$ of this open. Polarization of (12) and Taylor expansion on compact chains give $L_0=0$ for the flat continuation over $f+G R_{d-a}$ near $f$: in order $j$ each product of $j$ factors from $G$ may carry the remaining $j$ factors of degree $d-a$ in the numerator. By analytic continuation on the universal cover of the smooth open of $\mathbf P(\mathbf C f+G R_{d-a})$, the real lift remains in $F^2$. By uniqueness in (7) it is monodromy invariant. VIB3 gives zero Leray class there. But $V(G)$ has surface degree at most $a<d/(3q_d)$ for $d$ large, so the product case of VIB2 forbids this for $\alpha\ne0$. This contradiction proves assertion 2. It also proves assertion 1 for smooth locally closed subvarieties using VIB3 and the separate $p\ge3$ contradiction. For instance $\epsilon=1/(6\cdot16^3 K)$ works after increasing $d_0$.

For a general algebraic map, shrink to a smooth open of the image and cut the source to a generically finite dominant multisection (equivalently close a closed point of the generic fiber). Over a smaller open this gives a finite étale cover; trace descends vanishing of $\ell$. This proves assertion 1 as stated. Apply [Brosnan–Pearlstein, Cor. 1.3](https://arxiv.org/html/0910.0628v2) to $k\nu$ for each positive integer $k$: on the smooth open of each zero component the rational invariant is zero. For each fixed $k$ a general projective slice of dimension $<\epsilon d^3$ therefore misses even the closure of the zero locus. Simultaneous avoidance for all orders uses a **very general** slice, not a single Zariski-open assertion over countably many orders.

## VIB5 · Uniformity and the boundary question

For $X=V(F)\subset\mathbf P^5$ of degree $r\ge6$ take $d\ge4r$. Here $K_X=A^{r-6}$, so $k=0$ in (1). The needed vanishings of $H^q(X,\Omega_X^i(t))$ for $q>0$, $t\ge d$ follow for $i\le3$ by iterating the exterior conormal sequences, using the restriction sequences on $\mathbf P^5$ and the Euler resolution of its forms (or Bott). At the last degree-zero form one needs just $H^q(\mathcal O_X(t-3r))=0$; here $t-3r\ge r$. For $i=4$ use adjunction. In (9) take $e_0=0$, $K=8^5$: $M_l=R_{l+r-6}$, the polynomial pieces surject in all nonnegative degrees, and $l+r-6\le8d$. We may take $p_0=r-2$ using the homogeneous operators $F_i\partial_j-F_j\partial_i$, with $F_i$ the partial derivatives. They preserve the equation ideal, descend as twisted first-order operators, and span tangent directions to the punctured affine cone at every point by smoothness. Applied to $f$ they have no simultaneous zero, using also the Euler direction away from $D$. All Koszul twists are positive since $d-4a-3(r-2)>0$ and $7d-5(d+r-2)>0$; positive twists of $K_X$ are acyclic in higher degrees. The base bounds and first-jet argument already apply at these sizes. Thus failure of (10) gives the explicit uniform estimates asserted above.

**Interpretation.** For a nonzero primitive rational Hodge input, an algebraic family with **positive-dimensional image** and zero rational invariant would force a nonzero local singularity somewhere on the boundary in the full system, by the curve argument of [Schnell, Prop. 1 and Lemma 2](https://arxiv.org/html/0904.0235v2#S1) as in [NF3](iv-normal.md) and the nonvanishing-cycle comparison in NF1. For such a family the detecting boundary has codimension one in its projective image closure by cutting a general curve. The result here excludes this entire moving mechanism below a **cubic** codimension, not just families contained in linear spaces of quadratic codimension. For the local real-lift assertion there need not be a projective closure of the same dimension or an algebraic zero curve; that implication to a boundary point is not made. The codimension is measured in the parameter space of sections of the fixed fourfold, not in a space deforming the fourfold. In particular no fixed subdegree support or low Hodge codimension of the given fourfold was used. These are obstructions to a proposed way of finding the first point; they do not show that a normal function with nonzero global invariant has any nonzero rational germ, or settle rational HC.

# Moving split quadrics: independent geometry review and an exact divisor detector

**Verdict.** I find no exceptional degree or parity failure for $d\ge6$ in §§1–3, 6–7 of the moving-quadric pencil, with $N,H$ varying in the **full** form spaces and $A,Q$ allowed to involve only $x$. The upper bound on persisting periods is a separate input from §§4–5, not implied by the incidence counts. There are two strengthenings: **no smooth member has a plane** for general choices (§2 below), and **the moving hyperplane section has fourth Betti number exactly $d$ and supports exactly the sheet space** on every smooth member (§§4–5 below). The second assertion includes the exceptional parameters where the hyperplane section acquires an extra singularity. Neither strengthening uses the period upper bound. All cohomology and homology below have rational coefficients unless complexified.

## 1. Pencil, general position, singularities

Use the notation of the candidate. On $W=tu+v=0$, $s=tv=-t^2u$, the recurrence gives
\[
(s^2-sA+Q)\sum_{j=0}^{d-2}D_js^{d-2-j}=s^d-sG+R.
\]
Here $s^d=(-1)^dt^{2d}u^d$ and $uQ+v^2A-tv^3=uL$. Thus $F_t|_W=Tu^d-LM$, with exactly the sign and power in the candidate. The ambient $L_t$ has parameter degree two, not four. After eliminating $v$, the top coefficient of the Schur complement is $1-A_0^t C^{-1}A_0/4$ because the mixed column starts with $t^2 A_0$ and the pure $u^2$ term with $t^4$. This works also with $A,Q$ in $x$ alone, when the complement is a constant times $t^4$; in that case the rank-three cone at $t=0$ must not be ruled out. All quadrics in the moving three-space have rank at least three and hence are geometrically integral. The exceptional parameters of the Schur complement can be avoided by all roots of $T$ simultaneously.

Pairing inverse roots gives the factors $A^2-(2+\zeta+\zeta^{-1})Q$; $-1$ is unpaired and supplies $A$ once, not $A^2$. Distinct pairs have distinct constants and orders dividing $d$ and $d-1$ give disjoint lists. Also $D_j(A,0)=A^j$. Hence after the indicated finite exclusions on scaling a nontangent $A_0$, $G|_{B_0},R|_{B_0}$ are reduced, individually smooth along their vanishing loci outside $P=\{A_0=Q_0=0\}$, with common support there exactly $P$. In particular $dR=0$ at $P$ even in the ambient variables. Choose $N$ as stated, and for the additional divisor result also $H(P_i)\ne0$ at both points.

* On $B_0$ the finite branch gradients are nonzero at the zeros of $R$ away from $P$ by tangent restriction, and at $P$ by the row $(tN,N)$. At infinity the normal row $(N,G)$ vanishes at $e^2$ transverse intersections outside $R=0$. The two-by-two mixed Hessian block is invertible and the tangential block zero. Thus these are nodes off the base. Independence of the two base gradients at every base point on $B_0$ follows because no pencil combination has zero gradient there.
* Off $B_0$ on $Y_t$, $u\ne0$. At a root of $T$ the two arbitrary surface jets of $M,J=\partial_v F_t|_W$ are triangular in $H,N$, respectively, with units $u,1$. Two zero values plus rank drop cost three conditions against two positions. There are no lost intersection points at $u=0$: there $L=M=0$ forces $P$ and $J=N\ne0$. Bézout gives $2e(e-1)$ reduced points. Extend $L,M$ independently of the normal coordinate $W$ in this chart. Then $F_t=-LM+W\widetilde J$ with $L,M,W,\widetilde J$ local coordinates at each point. Differentiation on the moving hyperplane gives $F_\infty=T'u^d$ there since the spatial gradient is zero; this excludes base nodes.
* Away from the coefficient-zero sets the first-jet rank is five and second jets are free. Two simultaneous first jets at distinct points are available even for $d=6$: for each varying form use the square of a separating linear form times a linear form, homogenizing by a unit at the prescribed point. The two varying forms can be prescribed separately. The bad incidences cost $6>4+1$ (degenerate Hessian) and $10>8+1$ (a pair); an unwanted singularity at a fixed prescribed value costs $5>4$. The single-point incidence has dimension at most that of the coefficient space, hence has finite or empty general fibre. These dimension statements on locally closed sets suffice by constructibility and generic fibre dimension; no assumption of properness of the open strata is required.
* For the base the variation determinant is $v^4+u^2Q+uv^2A$. Where invertible, two zero values and gradient dependence cost $2+3>4$. At its zeros off $B_0$ one has $u\ne0$, $t=-v/u$, and the determinant is $u^2 L_t$. A base point thus lies on a prescribed $Y_t$. The gradient of $F_t$ there is nonzero and kills $TY_t$; $F_\infty$ has transverse zero locus on $Y_t\setminus B_0$ by the free $N$ jets. This gives the missing rank-two check. The common zero scheme is consequently smooth of codimension two. At any critical point the other generator is nonzero, giving a simple smoothing in a regular frame, not necessarily a distinct discriminant value for each node.

Euler identifies the spatial polar ideal locally with the branch equation and its four affine derivatives. The Hessian and the parameter derivative give reduced points, and the coefficient of $h^4 k$ in $(eh+k)^5$ is $5e^4$. Subtraction gives $5e^4-e^2-4de(e-1)$ singleton values. Upstairs a node produces $z^d+\sum_{i=1}^4 y_i^2=0$, not an ordinary double point of the fourfold for these $d$. At $d=6$ the three contributions are $25,480,2620$.

## 2. A stronger plane exclusion by incidence

Fix $A,Q,c$ as above. For **all finite $t$ at once**, a plane upstairs would project isomorphically from the external vertex onto a plane $E\subset\mathbf P^4$, with linear graph $z=\ell$ over $E$. Include even $\ell=0$. For fixed $(t,E,\ell)$ the equation is $F_t|_E=\ell^d$.

* If $E\not\subset W_t$, variation in $N$ alone has rank $h^0(\mathbf P^2,\mathcal O(d-1))=\binom{d+1}{2}>1+6+3$, the dimension of $(t,E,\ell)$.
* If $E\subset W_t$ and $E\ne B_0$, the product $uL|_E$ is nonzero: no plane lies on a rank-at-least-three quadric surface in $\mathbf P^3$. Variation in $H$ alone thus has rank $\binom{d-1}{2}>1+3+3$, including $10>7$ at $d=6$.
* On $B_0$ the equation would say $-R|_{B_0}=\ell^d$, impossible since the left side is nonzero and reduced.

The first two incidences have nondense projection, so a Zariski general choice has no plane on any finite member. Infinity is singular and contains the branch plane; do not extend the conclusion to it. This argument avoids any period-support inference. The alternative in §6 also checks out: modulo $(Q_0,A_0^{d-2})$ both $G|_{B_0}$ and $\partial_v R|_{B_0}$ vanish, leaving $J=N$. Thus the $q=1$ functional from §5 has only the two linear annihilators $u,v$. For a plane, differentiation along all equations containing it kills the three graph linear forms on the full triple-pole functional, because $(d-1)+(2d-6)=3d-7$. In the $z^{d-2}$ test one may replace $\ell$ by $z$ and use $z^{d-1}$ in the Jacobian ideal. Together with the two projected plane equations this gives at least three independent spatial annihilators. The plane orbit has row sum $1$, off-diagonal $2-d$ and augmentation eigenvalue $(d-1)^2$, so the tested Fourier component would indeed be nonzero.

## 3. Sheets and monodromy conventions

Write $Z_t=X_t\cap\{W_t=L_t=0\}$. It is the union of the $d$ integral quadrics $S_b$, generically reduced on each since $u\ne0$ generically and $T\ne0$. The defining divisors intersect properly on $X_t$, and $\sum_b[S_b]=2h^2$. Locally label the $d$ roots. Each sheet is a relative quadric Cartier divisor in a moving linear three-space with no identically zero fibre, so is flat. Its cycle in the smooth fourfold family restricts with multiplicity one even over a cone: at the generic point of that quadric the family is smooth over the disc. Thus the classes are parallel there too.

On a general smooth fibre the common conic has scheme ideal obtained by summing the two sheet ideals (subtract $z-bu$ and $z-b'u$). This proves clean intersection. The excess line has degree $2((6-d)-2-2+1)=2(3-d)$, using the conic degree two. The row sum is $4$ and the diagonal is $4-2(d-1)(3-d)$. The two eigenvalues are $4$ and $2(d-1)(d-2)$, both positive. By parallel transport these numbers hold even at the cones. Consequently the sheet representation is regular, its primitive part the augmentation representation. The full invariant $H^4$ is $\mathbf Q h^2$ by finite quotient transfer. Multiplicity one for nontrivial characters refers **only** to the sheet space, hence also to the persisting Hodge space given the upper bound in §§4–5, not to all middle cohomology. Countably many rational markings on a countable atlas and one-dimensional analyticity justify the very-general assertion.

**Frame qualification.** At each finite root the sheet permutation is a generator. In a *regular local pencil frame* at infinity, $Z=z/t^{1/d}$ has coefficient $b/t^{1/d}$ with $d$th power of pole order $2d-1$, also giving a generator. In contrast, in the original affine cyclic family $b^d=T$ has pole order $2d$, so the affine infinity loop acts **trivially on the sheets**. A regular-frame identification uses a sectorial root, not a single-valued family isomorphism on the punctured disc. Retain that qualifier in any global statement.

## 4. More geometry: singularities of the detecting hyperplane

For a smooth $X_t$ (thus finite $t$, $T(t)\ne0$) put
\[
D=X_t\cap\{W_t=0\}=\{f=z^d+LM-Tu^d=0\}\subset\mathbf P^4_{x,u,z}.
\]
This $D$ is a threefold, not one of the recursion polynomials. The following uses further simultaneous dense open conditions on $H$ only. Any singular point has $z=0$. For $u=0$ the branch restriction $R|_{B_0}$ excludes all but $P_1,P_2$, which are indeed singular. Off $u=0$ we must have $L\ne0$ at a branch zero; $uL$ is a unit multiplying the varying $H$. On this three-space the same jet count as above costs $4$ for a singularity, $5>3+1$ for worse than a node and $8>6+1$ for two at the same $t$. Thus there is at most one extra point per parameter, with local form $z^d+y_1^2+y_2^2+y_3^2$, and only finitely many such parameters. This count is for $D$, not for the singular fibres of the original fourfold family.

At either $P_i$ use an affine frame by a spatial linear form nonzero there. Put $a=A$ in this frame. Then $L,u,a$ are coordinates by transversality on $B_0$. At $L=u=0$ one has $M=a^{d-2}$, and $dM=H(P_i)du$ at the origin: in the other terms of $M$ every monomial of weighted degree $d-2$ in $(s,A,Q)$ of weights $(1,1,2)$ has ordinary order at least two. Hence $L,M,a$ are coordinates, and $u=\psi(L,M,a)$ with $\psi(0,0,a)$ of exact order $d-2$. Indeed $M|_{L=0}=a^{d-2}+u\cdot\text{unit}$.

Split the nondegenerate $L,M$ block of $LM-T\psi^d$ by the holomorphic Morse lemma with parameter $a$. Along its critical section $L,M=O(\psi^{d-1})$, giving $\psi=\psi(0,0,a)+O(\psi^{d-1})$ there. The critical value therefore has exact order $k=d(d-2)$, since $T\ne0$ and $LM$ has higher order. Taking a root of its unit factor, one obtains coordinates with
\[
 f=y_1^2+y_2^2+z^d+w^k,
 \qquad A=\alpha w+\cdots,\qquad u=\beta w^{d-2}+\text{higher weight},\quad \alpha\beta\ne0.
\]
Here $w$ depends only on $a$, $z$ is unchanged, and weights are $(1/2,1/2,1/d,1/k)$. The leading term for $u$ follows from the critical section, since any term involving a $y_i$ has weight at least $1/2>1/d$. These are isolated singularities; in particular $D$ is reduced and irreducible (distinct hypersurface components would meet in positive dimension). No smoothness assumption on $Y_t$ was used here.

## 5. Exact fourth Betti number of $D$, including the even-degree extra point

**Claim.** $b_4(D)=d$, and $H_4(D)\to H_4(X_t)$ is injective with image spanned by the fundamental classes of the sheets.

Choose one spatial linear form $\lambda(x,u)$ nonvanishing at all singular points and smooth by $D_\epsilon:\ f=\epsilon\lambda^d$. In the charts $\lambda=1$ this is the level smoothing of §4; away from small Milnor balls smoothness persists by compactness. Let $M_i$ now denote the compact local Milnor fibres, and $M_*=\coprod M_i$. The exterior with boundary is smoothly trivial over a disc. By excision, conical neighbourhoods at level zero and the relative sequence of the finite singular set, $H_4(D_\epsilon,M_*)\simeq H_4(D)$. In particular relative monodromy is trivial. The pair sequence gives
\[
 H_4(D_\epsilon)\longrightarrow H_4(D)\longrightarrow \bigoplus_i H_3(M_i)\xrightarrow{\iota}H_3(D_\epsilon).
\]
The first space has dimension one by Lefschetz and Poincaré duality. The kernel of $\iota$ is contained in the **local monodromy fixed** spaces, by equivariance and triviality on the relative group.

Here is an explicit calculation of those spaces and the tests used below. For a local form $\sum_{i=1}^4 y_i^{p_i}=\epsilon$ the coordinate rotations act on $H_3$ with one line for each tuple $1\le r_i<p_i$, character $\prod\xi_i^{r_i}$ for the rotations $y_i\mapsto\xi_i y_i$. Indeed for positive $\epsilon$ take the real nonnegative simplex in the powers $y_i^{p_i}$, and apply $\prod(1-g_i)$ with $g_i$ the individual primitive rotations; its boundary cancels. The simple-pole residue with numerator $\prod y_i^{r_i-1}$ and standard volume integrates over that cycle to a nonzero constant times
\[
 \prod_i(1-e^{2\pi\mathrm i r_i/p_i})\,\epsilon^{\sum r_i/p_i-1}.
\]
This is the positive Dirichlet integral after dividing by the $p_i$ and rescaling the simplex. Thus each indicated character occurs. Their number is the Milnor number $\prod(p_i-1)$, which is the middle rank by [Milnor's bouquet theorem, e.g. Brasselet–Sebastiani, Theorem 2.1](https://centerofmath.org/journalofsing/volume18/brasselet-sebastiani.pdf). Simultaneous rotation is local monodromy by weighted scaling. Project the simplex cycle onto the indicated characters to obtain cycles on the individual lines. The same integral for a **double pole** is the level derivative with density fixed: transport a tube and differentiate its closed-form period. In particular it has nonzero constant leading value when $\sum r_i/p_i=2$. A density monomial of weight $b$ including the volume contributes $O(\epsilon^{b-2})$ to the double pole. For analytic densities this estimate for a higher-weight remainder follows by scaling a fixed compact tube at level one and uniform convergence of the series. These arguments apply in the affine chart $\lambda=1$ without varying the density with $\epsilon$.

At each $P_i$ the fixed characters have indices $(1,1,j,(d-j)(d-2))$, $1\le j\le d-1$, in the order $(y_1,y_2,z,w)$: the only integral sum is $2$. Hence each point contributes $d-1$ possible fixed dimensions. The extra point, when present, has powers $(2,2,2,d)$, so it has **one** fixed line for even $d$, with $z$-index $d/2$, and none for odd $d$. Neglecting this line would leave a gap for sextics.

To bound the kernel, it suffices to show that $\iota$ is injective on the sum of the fixed space at $P_1$ and the extra fixed line if present. Use global double-pole forms
\[
 \frac{P\,\Omega_{\mathbf P^4}}{(f-\epsilon\lambda^d)^2},\qquad \deg P=2d-5.
\]
For $1\le j<d$ take
\[
 P_j=z^{j-1}u^{d-j-1}A^{d-3}.
\]
In the normalized coordinates at $P_1$ their density leading terms are nonzero multiples of $z^{j-1}w^{(d-j)(d-2)-1}$ times standard volume, since the coordinate Jacobian is a unit. These have weight exactly two with the volume. Their periods on the fixed cycles there tend to an invertible diagonal matrix by the calculation above. At the extra point, when its fixed line occurs, these periods are bounded: for $j\ne d/2$ they vanish on that line by $z$-rotation, and for $j=d/2$ the density has weight at least two.

If needed add one row, $j=d/2$ and
\[
 P_*=z^{j-1}u^{2d-4-j}.
\]
At the extra point $u\ne0$, so this has nonzero leading period on the fixed line ($3/2+j/d=2$). At $P_1$ its weight with volume is $1+(2d-4)/d+1/k>2$, so its periods tend to zero there. The matrix is therefore invertible for small positive $\epsilon$ by the block triangular limit. Global tube periods vanish on a cycle mapping to zero in $H_3(D_\epsilon)$, proving the asserted injectivity on that subspace.

Projection to the fixed space at $P_2$ is now injective on $\ker\iota$. Consequently $b_4(D)\le1+(d-1)=d$. The $d$ sheets on $D$ already have independent images in $X_t$ by §3. This gives equality and the claim. This proof needs neither a global resolution of $D$ nor a defect formula for threefolds with non-nodal singularities.

## 6. Sextic ranks and incidence

The two proper quotient averages for $d=6$ kill precisely the simultaneous exact-order-six part, characters $1,5$ modulo six. In the persisting space this part has dimension two, and a nonzero rational vector in it has both components nonzero. This wording does not exclude further markings at Hodge jumps. Assuming (6) of the candidate, the two exponent tests are $z^0,z^4$. In the four-variable ring $L,M,J,u$ have no common projective zero, so they form a regular sequence. In particular $u$ is regular modulo the first three. For $U$ of degrees $(2,4,5,5)$ and $V=U/(u)$ of degrees $(2,4,5)$ in three variables, $u^4V\hookrightarrow U$ means the map $[a]\mapsto[u^4 a]$, injecting the socle of degree eight into that of degree twelve. The perfect pairing therefore gives the two traces with nonzero constants $c_0,c_4$ as stated.

In the two degree-six inputs, the invertible shear $p_0\mapsto p_0+(c_4/c_0)u^4p_4$ and its partner absorb the $0,4$ terms, with no residual square since $u^8=0$. All needed quotient pieces are independently hit. Indices $1,3$ pair across $V_5,V_3$, and index $2$ with itself on $V_4$. Thus
\[
 \dim U_6=84-35-10-8+1=32,\quad \dim V_3=10-3=7,\quad \dim V_4=15-6-1=8.
\]
The full rank is $32+14+8=54$; varying only the spatial sextic leaves rank $32$ since its $U_6$ component is tested perfectly already by index zero. The full split-plane comparison also gives $32$: replace $U$ by the three-variable degree $(5,5,5)$ ring and $V$ by the binary $(5,5)$ ring to obtain $(28-9)+2\cdot4+5$. The rank is a first-derivative statement, not equality with reduced Hodge-locus codimension.

For the ordered incidence, a hyperplane, a projective quadric therein, six projective sections and scale give $5+14+6\cdot4+1=44$ parameters. Restriction has rank $210-70=140$ also for the rank-four cone, by the hypersurface sequence; the incidence is locally a smooth affine bundle on the stated open. A smooth section surface is a $(1,1,2)$ complete intersection. The derivative map in the normal sequence has entries of degrees $5,5,4$ without common projective zero since the sextic is smooth. They are parameters in the three-dimensional Cohen–Macaulay homogeneous ring of the surface, hence regular, and the first Koszul syzygy has degree at least nine. Degree-six syzygies vanish, so the surface cannot move infinitesimally in the fixed sextic. Its linear ideal in degree one recovers the span also over the dual numbers. Two distinct spans recover the four-space. The infinitesimal quadric variation restricted to the original integral quadric would vanish on six distinct hyperplane divisors, impossible for a nonzero section of degree two (degree four versus at least twelve after cutting by two general hyperplanes). This fixes the projective quadric and then the scale. Thus the incidence maps immersively here; the resulting smooth analytic germ has codimension $96$ and carries the transported marking. The legitimate bounds on local Hodge-locus codimension are $54\le\operatorname{codim}\le96$, not a determination of its components.

## 7. Exact support conclusions and limitations

Let $S$ denote the rational sheet span in $H^4(X_t)$. The codimension-two subset $Z_t$ supports it, and §5 proves, for every smooth member of a generally chosen pencil,
\[
 \ker[H^4(X_t)\to H^4(X_t\setminus D)]
 =\operatorname{PD}_{X_t}\operatorname{im}[H_4(D)\to H_4(X_t)]
 = S
 =\ker[H^4(X_t)\to H^4(X_t\setminus Z_t)].
\]
The outside equalities use duality with supports and the sheet cycles. **Detection** is a different map: $H^4(X_t)\to H^4(D)$ has kernel $S^\perp$ and restricts to an isomorphism on $S$, by the Gram matrix and $b_4(D)=d$. Likewise on $Z_t$, whose top homology has one generator per irreducible surface. The primitive projected image for this degree-one divisor is exactly the $(d-1)$-dimensional augmentation. An explicit algebraic orthogonal projector on $S$ is $\sum_{b,b'}(G^{-1})_{bb'}[S_b\times S_{b'}]$ for the sheet Gram matrix $G$; its coefficients are invariant under simultaneous permutation. The primitive projector onto this sheet summand is obtained by subtracting $h^2\times h^2/d$. This supplies a supported correspondence, not just a numerical character count.

With the upper bound of §§4–5 of the candidate, on the very general fibre $N^2H^4=H^4(\mathbf Q)\cap H^{2,2}=S$: geometric coniveau two in degree four is spanned by codimension-two cycle classes, and these already span all rational Hodge classes. This says nothing about possible additional classes at special smooth points beyond the exact image of this particular divisor. It does **not** equate $N^1H^4$ with $S$, prove generalized Hodge for arbitrary level-two subsystems, or put the whole exact-order-six cohomology on a divisor. Indeed the latter includes $H^{4,0}$ for sextics, by the volume character. The proper-order sextic blocks have separate coniveau-one support from the smooth Fano quotients and diagonal decomposition in [VIII.6 §§1,3](../proofs/viii-rigids.md), not from the sheet count. No integral saturation, statement about powers, or universal conclusion from the node counts follows.

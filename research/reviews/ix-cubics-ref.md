# Phase IX · independent review of the nodal cubics and the fourth multiple

**Verdict.** Profile B is nonempty on *every* smooth complex double plane with smooth sextic branch, in each of the four contact patterns below. Under the degree-two Picard-one cubic-RM assumptions its generic Jacobian has **End over the original function field equal to Z**. The eleven-cycle obstruction does not require a symmetric or alternating Galois group. For profile C the actual fourth multiple excludes the selected cubic block, whether or not its support is smooth or reduced. That argument alone says nothing about the existence of C pencils.

## Hypotheses and conventions

Write $\pi:S\to\mathbf P^2$ for the double plane $w^2=F_6$ with smooth branch $R$, $H=\pi^*\mathcal O(1)$. We discuss moving pencils with fixed divisors removed, resolved by point blowups $p:Y\to S$ at the positive base multiplicities, with smooth geometrically connected generic curve over $K=\mathbf C(t)$. In a blowup basis use **total** exceptional classes $e_i$, not proper transforms. A general fibre is smooth integral on $Y$, not necessarily on $S$. If its moving class on $S$ is $kH$, then $F^2=2k^2-\sum m_i^2=0$ and $2g-2=K_YF=\sum m_i$. A direction with multiplicity $m$ above a point requires its predecessor to have multiplicity at least $m$; more precisely the sum at proximate centres cannot exceed the predecessor multiplicity, by intersecting the fibre with the strict exceptional curve.

For the obstruction assume $\operatorname{Pic}(S)=\mathbf ZH$ and $\operatorname{End}_{\mathrm{HS}}(T(S))=E$ totally real cubic, normal or not. We use the [generic closure theorem VIII.3](../proofs/viii-pencils.md) and [its independent verification, §§1–2](viii-pencil-ref.md): closing relative divisors gives a **unital algebra homomorphism** $\operatorname{End}^0_K J\to E$ preserving adjoints. Briefly, over a pointed finite extension the divisor is obtained from the Abel and Poincaré maps; norm and divide by the degree. Factor pullbacks and vertical ambiguities kill $T$. Composition over the smooth open uses two independent equal-base equations on three factors, hence generic divisor convolution; remaining discrepancies are vertical. The generic diagonal gives the identity. A nonscalar image is all of $E$; the unique simple algebra block surviving in the field must be $E$ itself, of multiplicity one. Its polarization makes $E$ self-adjoint (the restriction of Rosati has order at most two and the cubic has no order-two automorphism). Its rational homology is even-dimensional over $E$, by the nondegenerate alternating $E$-form obtained via the trace pairing. In genus five it therefore has rank two over $E$, leaving rational rank four. All assertions use **$K$-endomorphisms**, not geometric ones defined only after a finite cover.

## B.1. Why a profile $(3H;3,2,2,1)$ must come from the plane

The triple centre is proper. Since $H^0(S,3H)=H^0(\mathbf P^2,\mathcal O(3))\oplus\mathbf Cw$, a non-pullback pencil has affine members $w=A+tB$ and special member $B=0$. The former are smooth at ramification: the differential on the kernel of $d\pi$ is nonzero. Thus the triple point is étale and $B$ is a cone of three lines about its image $P$. Distinct proper base points have different images, since the equation $w=A$ chooses at most one sheet. Each proper multiple centre away from the triple, or first double directly above it, needs a repeated ray $L$ of that cone; the triple blowup has subtracted exactly three, so contributes no exceptional excess. There is only one repeated ray. If the second double is above the first, the special member there, just after subtracting the first double, consists locally of the strict $r\pi^*L$ plus exceptional excess $r-2\le1$ ($r=2,3$). A second double therefore still lies on the strict pullback line. A simple predecessor cannot lead to a double. This covers disjoint, successive and satellite possibilities. Both doubles and the triple thus contribute at least $3+2+2>6=H\cdot3H$ to intersection with that line, impossible since there is no fixed component.

In a pullback pencil the plane cubic is geometrically integral, because its scheme-theoretic pullback is. It has no triple point. A smooth plane germ pulls back with multiplicity at most two, also at tangency: in local coordinates $y=w^2$ the normal linear term supplies $w^2$. Hence the triple lies over a singular point $P\in R$ of the plane cubic, of multiplicity two. Its tangent cone contains $T_PR$ (otherwise an $x^2$ term survives), and its normalization is rational over $K$ by projection from $P$. In fact *both* pencil generators vanish to order at least two at $P$ and have tangent cone divisible by the branch tangent, allowing zero quadratic part in a special member.

## B.2. Ruling out all other branch profiles, including a moving cusp

Let $k_R$ be the fixed length of the pencil on $R$. The residual degree $d=18-k_R$ is a single transitive moving set: the two restrictions are independent (a cubic cannot contain $R$) and after removing fixed zeros give a nonconstant morphism $R\to\mathbf P^1$ from a smooth connected curve. Generic residual zeros are simple by characteristic zero, and avoid the fixed points. They all ramify in the double cover of the normalized cubic.

At $P$ use analytic coordinates $R:(y=0)$, and choose general plane generators $f,g$ with $r=\operatorname{ord}_x f(x,0)$ the minimum order on $R$. Subtracting $u(x)f$ from $g$, for $u=g(x,0)/f(x,0)$, yields $yh$ with $h\in (x,y)$. By additivity of local intersection,
\[
 I_P(f,g)=r+I_P(f,h)\ge r+2.
\]
At any other fixed point on $R$, local intersection is at least the fixed order, by quotienting also by $y$. The plane base intersection is nine, so $k_R\le7$ and $d\ge11$. If the general singularity were a cusp, the quadratic parts of both generators would be multiples of $y^2$. Then $h$ has order at least two or linear part proportional to $y$, so $I_P(f,h)\ge3$ by common tangency. This would give $d\ge12$ **plus** an odd fixed branch: a cuspidal integral plane cubic has contact three with its tangent line (Bézout), unchanged on replacing the line by $R$ because the correction is of order at least four on the cusp normalization. The smooth genus-five double cover has exactly twelve branch points by Riemann–Hurwitz. Thus the cusp is impossible, including a pencil all of whose generic members are cuspidal. The singularity of the plane generic cubic is a node.

The transverse branch at that node has order one on $R$ and contributes a fixed ramification point. Hence $d=11$, $k_R=7$, and *every* other fixed contact on the normalization has even order. Write $2a$ for the contact of the tangent branch and $2b_j$ at the other distinct fixed marks $Q_j$ on $R$. The complete list is
\[
 a+\sum b_j=3,\qquad (a;b_j)=(1;1,1),\ (1;2),\ (2;1),\ (3;\varnothing).
\]
Here the fixed divisor on $R$ is $(2a+1)P+\sum 2b_jQ_j$. In particular one must **not** count both branches above $P$ as odd, or require the two doubles to be distinct proper points. Equality in Bézout also leaves no other proper plane base points.

## B.3. Actual pencils, not just counts of conditions

Fix any such smooth sextic. For one of the four rows choose distinct general marks $P,Q_j$ on it. Blow up the plane at $P$ with weight two, then at $2a-1$ successive simple centres on the strict $R$ over $P$, and in chains of length $2b_j$ on $R$ starting at the proper $Q_j$. These are six blowups, five of weight one; write $X$ for the resulting rational surface, $L$ for the line class, and
\[
 D=3L-2e_0-\sum_{i=1}^5e_i,\qquad D^2=0,\quad K_XD=-2.
\]
The virtual conditions on ten plane coefficients cost at most $3+5=8$, so $h^0(D)\ge2$. This inequality does **not** yet prove a moving pencil.

Here is a short plane proof of nefness avoiding a del Pezzo general-position assumption. Strict exceptional curves pair nonnegatively with $D$ by the displayed chain weights. Any $D$-negative nonexceptional irreducible curve would be fixed, hence of degree at most two: a fixed cubic leaves at most one independent plane section. A line of negative intersection must pass through at least three of the six centres (through $P$ and at least two more, or through at least four away from $P$). An irreducible conic would have to pass through all six. Meeting initial portions of these chains is precisely imposing the corresponding jet lengths along $R$. For general marks neither contingency occurs: the independent spaces of restricted lines and conics have dimensions three and six, and at successively chosen general points a length-$s$ jet imposes $\min(s,\dim V)$ conditions on any remaining nonzero linear series $V$. Indeed, locally trivialize, choose a basis with distinct vanishing orders by elimination, and the leading coefficient of its Wronskian is a nonzero Vandermonde in those orders in characteristic zero. Thus the full Wronskian is nonzero at a general point. Apply to the finitely many relevant initial portions, including the one-mark case. This proves nefness. For special marks the exact same proof gives a criterion: exclude just the stated **negative** lines and conics; each would force a fixed divisor.

For completeness write $|D|=Z+|M|$ with $Z$ fixed. Nefness and square zero give $DM=0$, and $M^2\ge0$ by moving two divisors. The Hodge index theorem makes $M$ numerically proportional to $D$; the coefficient is a positive integer by primitivity in the blowup basis, and at most one by plane degree. Thus $Z$ is numerically trivial and effective, so zero. Two members without common components have intersection zero, so there are no base points left. A generating pair gives a morphism to the line, connected by Stein factorization and primitivity of the fibre class. Hence $h^0(D)=2$, and the generic member is smooth rational by Bertini and adjunction. This proves actual dimension as well as existence; no smooth del Pezzo model was assumed.

The first exceptional curve over $P$ has strict degree one against $D$. A general member avoids its intersection with the next exceptional curve. Under blowdown this gives two distinct directions at $P$, one prescribed and one transverse: more explicitly the first transform has total intersection two with the first exceptional line, one accounted for at the prescribed point and one free away from it. Thus it is a node; there is no other singularity because the plane arithmetic genus is one. The map on the strict $R$ has degree $D\cdot\widetilde R=11$, so a general fibre meets it simply away from all exceptional curves. The fixed orders are exactly those asserted (each blowup on $R$ subtracts its assigned weight). The normalized pullback is connected since there is odd branching, and has genus five.

Locally on $S$ the transverse germ at $P$ pulls back to a smooth germ tangent to $\ker d\pi$. The tangent germ gives two smooth germs $w=\pm x^a v(x)$ with $v(0)\ne0$: after the triple blowup these require $a-1$ successive doubles, in a direction distinct from the transverse germ. At each $Q_j$ there are $b_j$ doubles including the proper one, from two smooth germs of contact $b_j$. All these centres lie successively on the strict ramification curve; after the triple there is also a simple point in the kernel direction common to all members. Their squares already total $9+4(a-1+\sum b_j)+1=18$, exhausting intersection, so these are exactly the centres with no hidden extra ones. In particular **the residual simple point is infinitely near the triple**, not another plane base point. The same computation applies to any profile B by §B.2. On $S$ the virtual count $h^0(3H)-(6+3+3+1)=11-13$ obscures the actual vector dimension two, which also follows from $\mathcal O_Y(F)=f^*\mathcal O(1)$ and connected fibres.

### Optional check on reducible members

On $X$ projection from $P$ has class $N=L-e_0$, with $ND=1$. The lines through $P$ vertical for $D$ are precisely $T_PR$ and $PQ_j$: each passes through exactly one of the additional centres since two would contradict nefness. They are distinct. The strict first exceptional over $P$ is not vertical for $D$, and all other exceptional curves have $N$-degree zero. Every $D$-fibre thus has one plane component of $N$-degree one with multiplicity one; any others must be lines through $P$. A conic of $N$-degree one passes through $P$ and a line of $N$-degree one misses it. In the latter case $D$-degree zero requires that line to pass through three of the centres away from $P$, so $a=1$. The two remaining rays must account for the prescribed direction over $P$ and one missing simple condition in a $Q$-chain, hence they are distinct. Concretely, intersect the exceptional difference of total and strict plane components with the terminal horizontal exceptional of each chain: the total number of prescribed centres on that chain, counted by all plane components with multiplicity, must equal its length. This also precludes a doubled ray. Thus two reducible values can coincide as a three-line member, and counting distinct through-$P$ rays gives total plane-component excess $1+\#\{Q_j\}$.

On a Picard-one double plane no integral plane curve of degree at most three here splits on pullback: any decomposition of class $nH$, $n\le3$, consists of classes $H,2H$ or their sums, and the lower systems are entirely plane pullbacks. On $Y$ the vertical exceptional count is $\mathbf1_{a\ge2}+\max(0,a-2)+\sum_j(b_j-1)=2-\#\{Q_j\}$ by intersecting strict exceptional curves with $F$. Consequently $\sum_s(\#\operatorname{Irr}F_s-1)=3$ including exceptional components. This count is not used in the obstruction.

## B.4. The eleven-cycle excludes even a proper $K$-factor

The normalized cubic is $\mathbf P^1_K$ by projection, and the transverse branch at $P$ is rational (the other tangent direction is prescribed). Send this unique fixed branch to infinity. The remaining eleven points are one transitive orbit under $\operatorname{Gal}(\overline K/K)$ because the residual map from $R$ is connected. Its image in $S_{11}$ has order divisible by eleven and contains an eleven-cycle by Cauchy's theorem. No assertion of simple ramification of that map, or of full symmetric group, is needed.

By the [odd-degree hyperelliptic two-torsion description, Zarhin §4](https://arxiv.org/html/math/9909052v2#S4), $J[2]$ is the even-sum subspace of $\mathbf F_2^{11}$ as a Galois module. Equivalently take even subsets of the twelve branch points modulo complement, representing each uniquely by the subset avoiding infinity. The cycle has characteristic polynomial $\Phi_{11}$ on that subspace, irreducible over $\mathbf F_2$ since $2^5\equiv-1\pmod{11}$ and $\operatorname{ord}_{11}(2)=10$. Thus a proper positive-dimensional abelian subvariety over $K$ is impossible: its own two-torsion injects into $J[2]$ as a nonzero proper stable subspace. This also treats rational isogeny factors by taking the image of a cleared-denominator inclusion. No integral splitting of an isogeny or of the polarization is implicit.

So $J$ is $K$-simple. Under the target hypotheses the unital closure theorem injects the division algebra $\operatorname{End}^0_K J$ into $E$. The only options are $\mathbf Q,E$; the latter cannot act on a rational space of dimension ten. Hence $\operatorname{End}^0_K J=\mathbf Q$ and integrally $\operatorname{End}_K J=\mathbf Z$ by preservation of the Betti lattice. This is **not** a claim about $\operatorname{End}_{\overline K}J$ and does not invoke the large-Galois-group theorem of Zarhin.

## C. Independent test of $(4H;4,4)$

Let $F=4p^*H-4e_1-4e_2$ and $D=p^*H-e_1-e_2$. The plane line system has three sections and the two *successive* simple conditions cost at most two, so $D$ has an effective representative $D_0$, even for a direction over the first point. It may include exceptional components. Connectedness gives $h^0(Y,F)=2$, so the member $4D_0$ of this complete system is an **actual fibre**, not a divisibility claim only in the lattice. For example, $h^0(D)>1$ would already contradict $h^0(F)=2$ by taking fourth powers and their mixed products. The virtual vector count on $S$ is $18-20$; existence is a separate issue.

Let $M$ be local monodromy on rational $H^1$ about this fibre and $P(z)=\det(1-zM)$. Then
\[
 \frac{P(z)}{(1-z)^2}\in\mathbf Q[[z^4]].
\]
This is the multiple-fibre specialization of the [normal-crossings zeta argument used in VIII.12](../proofs/viii-genus-four.md); compare the **local** [A’Campo formula, Ebeling Thm. 3.2](https://arxiv.org/html/math/0507171v1#S3.Thmlemma2). Here is an independent global proof of just the required assertion. Over a small disk, resolve the support of the central fibre to normal crossings; its multiplicities are still divisible by four. Normalize the base change $t=u^4$. Locally $t$ is a fourth power of a monomial times a nonvanishing unit admitting a fourth root. Thus the normalization is locally four disjoint smooth sheets over the resolved surface, with a free deck transformation $\tau$ sending $u$ to $iu$. The central support upstairs is normal crossings and the map in local coordinates is monomial up to an absorbed unit.

For a fixed positive integer $n$ not divisible by four, transport one lifted smooth fibre through angle $n\pi/2$ in the $u$-disk. This transport can be chosen to move points uniformly by $o(1)$ as $|u|\to0$. Indeed in monomial charts $u=\prod z_j^{a_j}$ lift the angular vector by the complex velocity
\[
 v_j= i\,\overline{a_j/z_j}\Big/\sum_\ell |a_\ell/z_\ell|^2
\]
for coordinates with positive exponent, zero for the others. It has $du(v)=iu$ and norm tending uniformly to zero near the central support on relatively compact charts. Patch by a partition of unity on a finite cover of a neighbourhood of that compact support; properness puts all sufficiently small fibres there and the angular interval has bounded length. To identify the endpoint with the original lifted fibre apply $\tau^{-n}$. This gives the $n$-fold monodromy downstairs (each nonzero lifted fibre maps isomorphically onto the downstairs fibre). It has no fixed points: on the compact inverse image of a closed smaller disk the free deck power has displacement bounded away from zero. Consequently $2-\operatorname{Tr}(M^n)=0$ by Lefschetz; $H^0,H^2$ each contribute one by connectedness and orientation. Taking the formal logarithm gives the assertion. This proof permits arbitrary singularities of the original support, including exceptional intersections; no semistable family on the original base is assumed.

The rational function $P(z)/(1-z)^2$ is therefore invariant under $z\mapsto iz$; its only possible pole at one is removable because there is no pole at $i$. It is a degree-eight polynomial in $z$ with constant and leading coefficients one by symplecticity. Hence
\[
 P(z)=(1-z)^2(1-cz^4+z^8),\qquad
 z^{-5}P(z)=(X-2)(X^4-4X^2+2-c),\qquad X=z+z^{-1}.
\]
Here $c$ is integral; the argument does **not** need a list of possible $c$ or any finite-order assumption on $M$.

If a multiplicity-one simple threefold over $K$ with endomorphism field $E$ existed, its rank-two $E$-local system would be preserved over a smooth open after spreading. The polarization is the trace of an alternating $E$-form: define $\phi$ by $\operatorname{Tr}_{E/\mathbf Q}(b\phi(v,w))=\langle bv,w\rangle$ for every $b\in E$, and use self-adjointness. Hence the loop acts there by $\operatorname{SL}_2(E)$, with three reciprocal-pair traces the conjugates of some $a\in E$. The orthogonal complement is rational symplectic of rank four, so the displayed degree-five trace polynomial must contain either an irreducible cubic or a triple rational root. Neither can occur. The even quartic cannot contain an irreducible cubic: the remaining rational root would have its negative as another root, or zero with multiplicity at least two. Its derivative is $4X(X^2-2)$, so no root has multiplicity above two, and $2$ is simple whenever present in that quartic. Adding $X-2$ still gives no triple rational root. This proves the spectral contradiction without imposing any splitting of two in $E$, a section, or a choice of integral projector.

**Scope.** The proof rules out nonscalar returns from these two connected genus-five pencil types, not arbitrary correspondences on the square. It constructs actual B pencils, not a nonscalar. The C test presupposes a pencil and is independent of any proposed parameter count or specialization proving existence of C. Nothing here proves or disproves the rational Hodge conjecture.

## Appendix. C construction: the ordinary diagonal in the osculating-conic parameter space

This is an independent boundary calculation for a **possible existence proof**, not an input to the spectral exclusion. The diagonal here concerns two contact points of a conic with the branch sextic, **not** necessarily the two base centres on $S$. The distinction matters when passing to a limit.

### The finite determinant test

Let $F$ now denote the plane sextic form. On a line $x=0$ with binary coordinates $y,z$, take a conic $U$ cutting that line in a divisor $A+B$ and having contact at least $3A+3B$ with $R$. Near an ordinary diagonal $A=B=T$ the limiting conic is smooth: a reducible conic has contact at most four at a nonflex of a smooth curve. Put $u=U|_{x=0}$ and $V=F|_{x=0}/u$. In this paragraph suppose $u$ and $V$ are coprime. Use the normalization
\[
 V=g^2+u\lambda^2,\qquad H_1=(F_x-U_x V)/u,\qquad K_1=H_1-U_x\lambda^2,
\]
where the derivatives are restricted to the line, $g$ is binary quadratic and $\lambda$ binary linear. The quotient defining $H_1$ is polynomial: for distinct roots of $u$ use tangency, and for the double root use $F|_{U=0}$ vanishing there to order at least six while $x$ has order two there, or take the limit. Consider the determinant on binary cubics
\[
 \mathcal D=\det(gy,gz,u\lambda,K_1).
\]
For finite data at the ordinary diagonal $u=t^2$ in an affine coordinate based at $T$, $V$ cannot be a square on a Picard-one double plane: otherwise $F|_L$ would be a square and the pullback line would split. Thus $\lambda\ne0$, and $g$ is coprime to $u$. The first three columns are independent since $g\nmid u\lambda$. The finite decompositions are described by factoring $V=(g+it\lambda)(g-it\lambda)$ into two quadratics with the same constant term, normalized by a chosen square root of $V(0)$. Up to signs and exchange these come from the three partitions of four **labelled** roots into pairs; different partitions can coincide for a repeated root.

If $\mathcal D=0$, the dependence supplies normal coefficients extending $g,\lambda$ to a conic $G$ and a line $\Lambda$ with $F-U(G^2+U\Lambda^2)$ divisible by $x^2$: the derivative equation is $K_1=2gG_x+2u\lambda\Lambda_x$. Write the remainder $x^2Q_4$. On the conic, $Q_4$ vanishes along its intersection with $x=0$, because the original contact is at least three times that divisor. Thus $Q_4\in(x,U)$, so
\[
 F=U(G^2+U\Lambda^2+x^2P_2)+x^3R_3.
\]
No root of $g$ can annihilate $\lambda$, because that would make $F$ and all its derivatives zero there. The degree-two scheme $Z=(x,G)$ is therefore away from the branch and from $U\Lambda=0$. Choose a linear form $l$ with $2Ul=R_3$ on $Z$ (linear forms restrict surjectively to this length-two scheme). Then
\[
 A_4=(G^2+x^2P_2)/2+U\Lambda^2+x^3l,
 \qquad A_4^2-\Lambda^2 F\in (x,G)^4.
\]
Indeed the square difference before adding $x^3l$ is $(G^2+x^2P_2)^2/4-x^3\Lambda^2R_3$, and the new cubic-order term vanishes on $Z$. The pencil $\langle x^4,A_4-w\Lambda\rangle$ has no common component by restriction of the square difference to the line. At the two chosen lifts of $Z$ (choose $w=A_4/\Lambda$) the other factor is a unit, so each base multiplicity is at least four. For a double root the ideal is locally $(x,t^2)$, whose fourth power imposes four at the point and four in the indicated first-near direction after subtracting the first four. The squares already exhaust $32$, so there are no other centres. Finally a disconnected Stein factor would have degree dividing four by the fibre class, and the connected moving class downstairs would be $H$ or $2H$. Such a system is entirely pulled back, whereas $(A_4-w\Lambda)/x^4$ is not deck invariant. To spell out this last step, the Stein base has genus zero since $q(Y)=0$, so its connected fibres do give a pencil. Thus a finite determinant zero here really constructs profile C.

### Divergent decompositions at a nonflex diagonal

Follow any analytic or Puiseux arc approaching such a diagonal with the conic normalized to have nonzero limiting restriction $u$. Choose centred affine line coordinates so $u=t^2-r^2$, $r\to0$, $V(0)$ tends to a nonzero constant, and $U_x(0)$ has nonzero limit. All coefficients of $H_1$ stay bounded by polynomial division. Orders below are relative to $r$ (fractional powers permitted). Write
\[
 g=\alpha u+\beta t+\gamma,\quad \lambda=lt+m_1,\quad V=\sum v_i t^i.
\]
The values $g(\pm r)$ are signed square roots of $V(\pm r)$. Coefficient comparison gives
\[
 l^2=v_4-\alpha^2,\quad lm_1=v_3/2-\alpha\beta,\quad
 2\alpha\gamma-\alpha^2r^2=v_2+v_4r^2-(\beta^2+m_1^2).
\]
For unbounded $\alpha$ use also
\[
 \beta^2+m_1^2=\frac{v_4\beta^2-v_3\alpha\beta+v_3^2/4}{v_4-\alpha^2}.
\]
For two distinct roots $a,b$ of $g$, using bounded nonzero homogeneous representatives, write $g=c\ell_a\ell_b$ with $\ell_a(y,z)=z_a y-y_a z$. Direct evaluation modulo $g$ gives, up to a fixed sign,
\[
 \mathcal D=\frac{c^2}{\det(a,b)}\Big(u(a)\lambda(a)K_1(b)-u(b)\lambda(b)K_1(a)\Big).
\]

* **Same signs** relative to one local square-root branch: $\beta$ is bounded and $\gamma$ has nonzero limit. Divergence requires $\alpha\sim 2\gamma/r^2$, $l\sim\pm i\alpha$, $m_1$ bounded. The roots are asymptotic to $\pm r/\sqrt2$, their $u$ values have the same leading term $-r^2/2$, and the $\lambda$ values have opposite nonzero leading terms of order $r^{-1}$. The $K_1$ values have the same nonzero leading term of order $r^{-2}$. Thus the determinant has **exact pole order six**.
* **Opposite signs**: $\beta\sim b_0/r$, $b_0\ne0$, $\gamma=O(r)$. The identities above force $\alpha=O(1/r)$: otherwise the term $\alpha^2r^2$ dominates. In the limit $rg\to t(At+b_0)$, $r\lambda\to\pm i(At+b_0)$, allowing the second root at infinity. One root $a=O(r^2)$ tends to $T$; the other $b$ tends to $B'\ne T$. In the determinant $c$ has order $-1$, $\det(a,b)$ is a unit, $u(a)\lambda(a)$ has order one and $K_1(a)$ order $-2$. At $b$, $u(b)$ is a unit, $\lambda(b)$ and $K_1(b)$ stay bounded by $V(b)=u(b)\lambda(b)^2$. If $\lambda(b)\to0$, then $K_1(b)$ tends to $F_x(B')/u(B')$; it is nonzero whenever $B'$ is a multiple branch intersection by smoothness. Cancellation of the two leading terms towards a determinant zero therefore requires $\lambda(b)$ of order three: indeed if its order is at least three, $V'(b)=O(r^2)$ because $\lambda'=O(1/r)$, so $B'$ is necessarily a multiple intersection. In particular a **divergent determinant-zero arc cannot end on an ordinary tangent with no further tangency**. In fact the bounded derivative of $V$ implies $\lambda(b)=O(r)$: in a chart at $B'$ the derivative of $\lambda$ has a nonzero leading term of order $-1$, and $u(b)$ is a unit. Thus $B'$ is always a root of the limiting quartic. For a simple root $\lambda(b)$ has exact order one, and the determinant has **exact pole order three**; no uniform order is asserted at a multiple root.

### Necessary resonance at a second tangency, for fixed sextic

Here the sextic is fixed and the arc varies the two marks on it with the conic-contact condition throughout. This calculation is **not** uniform under arbitrary variation of the sextic. Set $T=[0:0:1]$, $B'=[0:1:0]$, and put the osculating conic at $T$ in the form $xz=y^2$ (the stabilizer of the marked conic and point can put a second point of its tangent at $B'$). Write the two local branch graphs in the respective charts as
\[
 x=t^2+\phi(t),\quad \phi(t)=\sum_{d\ge n}c_dt^d,\ n\ge6,\ c_n\ne0;
 \qquad x=\psi(s)=c_*s^j+\cdots,\quad j=2\text{ or }3.
\]
Here $t=y/z$ near $T$, $s=z/y$ near $B'$; $j=4$ would make the line section everywhere even, impossible in Picard rank one. Let the chord have equation $x=h y+k z$ at the marks $t=m\pm r$ and normalize $u=(y-mz)^2-r^2z^2$. The preceding $U_x(T)$ now tends to $-1$. With $\lambda(a)\sim L/r$, $L^2=-\lim V(T)$, leading cancellation in the bracket requires
\[
 \lambda(b)\sim-F_x(B')r^3/L,\qquad V'(b)\sim -2F_x(B')r^2,
\]
where $b$ and the derivative are now in the $s$ chart; indeed $\partial_s\lambda\sim L/r$. Thus $h+kb-\psi(b)=O(r^6)$ and $k-\psi'(b)\sim-2r^2$ by smoothness and the local graph equation. Put $\rho=|m|+|r|$. The chord formulas give $h=2m+O(\rho^{n-1})$, $k=r^2-m^2+O(\rho^n)$. Consequently $b=O(\rho^{2/(j-1)})$ and $m=O(r^3)$ (already $O(r^4)$ for $j=2$).

The conic condition further forces **even $n$ and $c_{n+1}=0$**. To see it, reduce the restrictions $1,t,t^2,xt,x^2,\phi$ modulo $W=((t-m)^2-r^2)^3$. The last column lies in the span of the first five precisely when the conic condition holds. The coefficient of $t^5$ in the remainder of $t^d$ is $S_{d-5}$, where
\[
 \sum_{i\ge0} S_i z^i=((1-mz)^2-r^2z^2)^{-3}.
\]
This follows by division, or the recurrence from $W$. The coefficient at $t^i$ has order at least $d-i$ by homogeneity. Eliminating the first five columns therefore gives $\sum c_d S_{d-5}=O(r^{2n-7})$: the corrections in $xt=t^3+t\phi$ and $x^2=t^4+2t^2\phi+\phi^2$ cost respectively orders at least $(n-3)+(n-4)$ and $(n-4)+(n-3)$. At $m=0$ the even $S_i$ have nonzero multiples of $r^i$ and the odd ones vanish with first term a nonzero multiple of $m r^{i-1}$. Since $m=O(r^3)$ this first rules out odd $n$, then forces $c_{n+1}=0$, and then gives $m=O(r^4)$ by comparing the next terms. Hence $k\sim r^2$ and $\psi'(b)\sim3r^2$. For an ordinary second tangency $j=2$ one must have $h\sim3r^4/(4c_*)$. In the case $n=6$ the same remainder equation yields $m\sim-(c_9/c_6)r^4$ when that coefficient is nonzero, so necessarily $c_9/c_6=-3/(8c_*)$.

**Boundary of the calculation.** These are necessary conditions, not a proof that tuned resonances exist or are impossible. In particular the calculation does not bound the order of a determinant zero at every such exceptional resonance. A global degree argument that counts all zeros as finite nondegenerate pencils without controlling these and the other boundary strata would be incomplete. The C spectral contradiction above is unaffected.


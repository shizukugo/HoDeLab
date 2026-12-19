# Sextic extension from the actual tangent: a quadratic obstruction and its symbol

This is a proposed independent sufficient test for [M48](../reports/VI_SEXTIC_EXTENSION.md). It uses the geometry of a moving tangent space, not smoothness of the period scheme. In particular **the higher costs of [M49](../proofs/vi-extension-cost.md) can all disappear even when its first cost exceeds the entire parameter budget**. The result applies on a smooth moving marked subfamily; it need not be a maximal Hodge component. The example below distinguishes those notions.

## 1. A test with only first syzygies

Let $S=\mathbf C[x_1,\ldots,x_6]$. Let $B\subset S_6$ be a smooth locally embedded family of smooth sextics carrying a flat nonzero primitive rational Hodge marking, and write $W=T_FB$. All bundle and rank hypotheses are on an open of $B$. Choose **any** holomorphic subbundle
$$D\subset (W:S_1)_5,\qquad D\not\subset J(F)_5.$$
Take a complement $N$ of $S_1D$ in $W$. Write
$$P=S(-5)\otimes D\ \oplus\ S(-6)\otimes N,\qquad R=\ker(P\xrightarrow{\rm mult} S).$$
Here and below these spaces are computed at the varying $F$.

**Sufficient criterion.** If $\dim R_7\le 4$, every $g\in D$ integrates, with first coefficient $g$, to a sextic $P_g(x,w)$ such that all nearby graphs $P_g(x,\ell(x))$ lie in $B$. Another sufficient condition is $R_6=0$ and
$$\dim\ker(S_1\otimes R_7\longrightarrow P_8)<3.$$
For $g\notin J_5$ the extension is not a cone. Consequently M48 gives a detecting divisor and algebraicity of the marking. Neither criterion uses an apolar Hilbert comparison or an upper bound on tangent excess. In particular it is not necessary that $D$ be the entire quintic apolar kernel.

Here is a more general test, followed by a proof including the syzygy shortcuts.

## 2. Actual-tangent obstruction

Allow $b=1,2$, put $V=S_b$, $r=6/b$, and choose $D\subset (W:V)_{6-b}$. Use the coefficient spaces
$$A_0=S_6/W,\qquad A_1=S_{6-b}/D,\qquad A_j=S_{6-jb}\quad(j\ge 2),$$
with negative pieces zero. Write $\delta$ for the Koszul coboundary, multiplying by the argument in $V$ and alternating, and $K^p_j$ for cohomology at $\bigwedge^p V^*\otimes A_j$. Thus $K^1_1$ is the space of maps $a:V\to A_1$ satisfying $u a(v)=v a(u)$ in $A_0$, modulo $a(u)=u h$ for $h\in A_2$.

Assume
$$ (D:V)_{6-2b}=0,\qquad K^1_2=0. \tag{1}$$
For $j\ge3$, $K^1_j=0$ automatically: the exchange identity holds in the polynomial ring and one can compare against two coprime elements of $V$. For $b=2$, (1) follows already from $\dim D<20$. Indeed, a nonscalar map $a:S_2\to S_2$ has an eigenvalue $t$ with $0<\operatorname{rank}(a-t)<21$. The span of its exchanges contains $\ker(a-t)\cdot\operatorname{im}(a-t)$, of dimension at least $21-1$ by the elementary product bound (take the increasing staircase of leading monomials in two echelon bases). A nonzero colon element alone would give $\dim D\ge21$.

For $g\in D_F$, extend $g$ locally as a section $s$ of $D$. The **actual quadratic obstruction** is
$$ Q_F(g)=\big[u\mapsto d s_F(ug)\bmod D_F\big]\in K^1_1. \tag{2}$$
Independence of the extension follows by differentiating its zero difference at $F$. This is quadratic in $g$ in a local frame. The bracket of the two base fields $u s,v s$ is tangent to $B$, giving the cocycle identity. Put $L_F=\langle Q_F(D_F)\rangle\subset K^1_1$. Shrink to constant ranks. The relevant symbol is
$$\sigma: V^*\otimes L_F\longrightarrow K^2_1,\qquad \xi\otimes[a]\longmapsto[\xi\wedge a]. \tag{3}$$
It is well-defined since wedging with a constant one-form anticommutes with $\delta$.

**Quadratic integration theorem.** Under (1), if $\sigma$ is injective then every root $Q_F(g)=0$ integrates to an actual graph in $B$. This includes singular roots and nonreduced quadratic schemes. In particular a noncone exists if $\dim(D/(D\cap J_{6-b}))>\dim L_F$. When $b=2$ substitute $z=w^2$ in the weighted graph. There is no higher-order test if $L_F=0$.

**Finite-symbol variant.** Even without injectivity put $L^{(0)}=L_F$ and
$$L^{(k)}=(\operatorname{Sym}^k V^*\otimes L_F)\cap((V^*)^{\otimes(k-1)}\otimes\ker\sigma),\qquad k\ge1.$$
Then a noncone preserving the marking exists if
$$\boxed{\displaystyle \dim(D/(D\cap J_{6-b}))>\sum_{k=0}^{18/b-2}\dim L^{(k)}.} \tag{4}$$
Here the conclusion is Hodge persistence, not necessarily membership in the chosen subfamily. In (3)–(4) one needs the **span of the actual quadrics**, not the whole Koszul group. The projective-dimension argument for (4) takes place on one fiber; no smooth variation of roots over $B$ is required.

## 3. Proof by almost commuting lifts

Choose a bundle lift $R_u Q$ of the cocycles in $L$ to $S_{6-b}$, linear in $u$ and in $Q$ (the letter $R_u$ here denotes a splitting, not the relation module in §1). On the total space of $D$ define vector fields $X_u$ by
$$ X_u F=u g,\qquad X_u g=2u G_2+R_u Q. \tag{5}$$
The coefficient $G_2$ is the unique solution mod $D$ given by (1)–(2): the difference between the derivative in (2) and the lift of $Q$ is a coboundary. Thus (5) really is tangent to the total space, not just to the linearized Hodge equations. It is holomorphic and homogeneous of fiber degree two in the second slot. Each $X_u$ raises fiber weight by one.

In a local frame of $L$, let $\mathfrak a_k$ be the ideal generated by the components of $Q$ and all their iterated $X$-derivatives through order $k$. Changing frames gives the same ideals. In particular $X\mathfrak a_k\subset\mathfrak a_{k+1}$. The $F$-component of $[X_u,X_v]$ belongs to $\mathfrak a_0$ by (5). Since the bracket is tangent to the total space of $D$, its $g$-component modulo $D$ also belongs to $\mathfrak a_0$ (use a bundle frame). Expanding this component gives
$$2(vX_uG_2-uX_vG_2)+R_v X_uQ-R_u X_vQ=0\pmod{D+\mathfrak a_0}. \tag{6}$$
Hence $\sigma(XQ)=0\bmod\mathfrak a_0$. If the symbol is injective, a local left inverse gives $X\mathfrak a_0\subset\mathfrak a_0$. No assertion about tangent spaces to the reduction of a quadratic zero locus has been used.

Modulo $\mathfrak a_1$, (6) says that $u\mapsto X_uG_2$ is a cocycle for $K^1_2$. By (1) there is a homogeneous cubic $G_3$ with $X_uG_2=3uG_3\bmod\mathfrak a_1$. To make the coefficient everywhere defined, take a linear inverse on the coboundary space extended linearly to the full space of maps; holomorphic splittings exist locally at constant ranks. Substitution into the actual bracket formula gives
$$[X_u,X_v]\in\mathfrak a_1\,T(D). \tag{7}$$
Both ambient components now lie in the ideal, not just the second modulo $D$.

Inductively obtain homogeneous $G_j$ of fiber degree $j$ in $S_{6-jb}$, with $G_0=F,G_1=g$ and $G_j=0$ for $j>r$, satisfying
$$ X_u G_j=(j+1)u G_{j+1}\pmod{\mathfrak a_{j-1}},\qquad j\ge1. \tag{8}$$
Indeed, bracket the preceding identity, using (7) and $X\mathfrak a_{j-2}\subset\mathfrak a_{j-1}$. For $j\ge3$ this gives $vX_uG_j-uX_vG_j=0$ modulo $\mathfrak a_{j-1}$ in the polynomial ring. Use $K^1_j=0$ and the same linear splitting. This includes the last step with zero target. All ideal computations are componentwise on finite-dimensional spaces; applying a holomorphic bundle map preserves the ideal.

If $\sigma$ is injective all $\mathfrak a_j=\mathfrak a_0$. Each flow of $X_u$ preserves its zero set, since the components of $Q$ satisfy a homogeneous linear ODE there. Along the flow through a root, (8) is exact and gives
$$ F(t)=\sum_{j=0}^r t^j u^j G_j(F,g). \tag{9}$$
This proves the quadratic theorem. In particular the lift does not need a section of a root incidence.

For the finite variant, on the previous zero set $V(\mathfrak a_{k-1})$ the order-$k$ derivatives of $Q$ lie in $L^{(k)}$. Indeed interchanging adjacent fields inserts (7); at most $k-2$ preceding derivatives of its coefficients contribute, all in $\mathfrak a_{k-1}$. Differentiating $\sigma(XQ)=0\bmod\mathfrak a_0$ another $k-1$ times gives the kernel condition; derivatives of $\sigma$ multiply lower jets. On the fixed fiber these are homogeneous polynomials of degree $k+2$ in $g$. Thus at most $\dim L^{(k)}$ equations are needed on that previous zero set. Use a linear projection onto $L^{(k)}$ at the fixed base point. The projective dimension theorem on a complement of $D\cap J_{6-b}$ gives a nonzero common solution under (4).

For $l\ge2$ equation (8) gives $X_u^l F=l!u^l G_l\bmod\mathfrak a_{l-2}$. At the selected solution, the graph (9) therefore agrees with an actual marked arc through order $18/b$ for every $u$. Its pole-two coefficient moments on $S_{6+lb}$ vanish to those orders: test first on $u^l S_6$ and vary $u$, since powers span products by polarization. Every subsequent first unverified moment kills the Jacobian by [M46 §3](../reports/VI_NONLINEAR_FLOW.md): the pole-one coefficient is zero by the formal derivative using lower pole-two moments, then apply coefficientwise pole reduction. Its degree is $>24$, the Jacobian socle, so it is zero. Convergent period expansion and multiplication by the current equation give Hodge persistence on all graphs. M48 applies; for $b=2$ the coefficient of $w$ is zero and the nonzero $w^2$ coefficient excludes a cone. All conclusions use only the actual moving family and specialize for the marking as in M49.

## 4. Proof of the syzygy shortcuts in §1

Use $b=1$. In the first shortcut $R_6=0$ since any nonzero relation would have six independent linear multiples in $R_7$. In either shortcut $R_6=0$ forces $(D:S_1)_4=0$: a nonzero $h$ there gives the nontrivial relation $x_i(x_jh)-x_j(x_i h)$. It also gives $K^1_2=0$. In fact for a cocycle $a:V\to S_4$, lift $\delta a$ to $\bigwedge^2 V^*\otimes P_5=\bigwedge^2 V^*\otimes D$. Its coboundary belongs to $\bigwedge^3 V^*\otimes R_6=0$. Koszul exactness on the free module $P$ and $P_4=0$ force the lift to be zero; $a$ is an ordinary Euler tuple.

For $K^1_1$, lift a cocycle to $a:V\to S_5$ and then lift $\delta a$ to $z\in\bigwedge^2 V^*\otimes P_6$. We have
$$T=\delta z\in\bigwedge^3 V^*\otimes R_7,\qquad \delta T=0.$$
If $T=0$, free Koszul exactness gives $z=\delta h$ with $h\in V^*\otimes P_5$; subtracting its image from $a$ proves the class zero. The second shortcut forces $T=0$ immediately: if $T_{123}\ne0$, the equations $(\delta T)_{123j}=0$, $j=4,5,6$, give three independent relations in $\ker(V\otimes R_7\to P_8)$ by the distinct $x_j$ coefficients.

For the first shortcut suppose $T\ne0$. In $\bigwedge^3 V^*$ let $U$ be the span of its coefficient vectors, of dimension $t\le4$. Evaluate $T$ as a polynomial vector in the free module $P$. For general $x\in\mathbf P(V^*)$ some component $A(x)\in U$ is nonzero and satisfies $x\wedge A(x)=0$. For nonzero $A$, the space of such $x$ has projective dimension at most two, with equality precisely for decomposable $A$ (each independent such vector is an exterior factor). The incidence over $\mathbf P(U)$ therefore forces $t=4$ and every nonzero element of $U$ decomposable. Indeed the locus of decomposables is closed, and a proper locus would have dimension at most two, too small to cover $\mathbf P^5$ even with the two-dimensional fibers.

For clarity, a linear space of decomposable triples of this size has either a common two-dimensional factor or is contained in the exterior cube of a fixed four-space. The corresponding three-planes meet pairwise in dimension at least two, since otherwise the sum of the two decomposable vectors is not decomposable (factor out the intersection and contract by linear forms). Fix two distinct such planes with intersection $C$ and sum $M$. Every third either contains $C$ or lies in $M$, by looking at its two intersections. A plane containing $C$ but not in $M$ cannot meet one inside $M$ not containing $C$ in dimension two. This proves the alternatives. The fixed four-space case cannot cover $\mathbf P^5$.

In coordinates the common factor is $e_1\wedge e_2$, so the only coefficients of $T$ are $T_{12j}$ for $j=3,\ldots,6$. Closedness gives $x_i T_{12j}=x_j T_{12i}$ for these indices. In the free module this means $T_{12j}=x_j h$ for one $h\in P_6$. Since $x_jh$ is a relation and $S$ is a domain, $h\in R_6=0$, a contradiction. This proves $K^1_1=0$ and hence the criterion.

## 5. Nonvacuity well outside the degree budget

Take $F=\sum_{i=1}^6 x_i^6$, choose $\eta^6=-1$, and take the plane $\Pi$ given by $x_{2i-1}=\eta x_{2i}$ for $i=1,2,3$. Put
$$g=x_1x_2x_3x_4(x_5-\eta x_6),\qquad h=x_1x_2x_3(x_5-\eta x_6).$$
Consider the local image of the coordinate changes and the graphs of $F+wg+w^2h$. This is a marked family: the graphs contain $\Pi$ and coordinate changes transport it. Its primitive plane class is nonzero, for example by the degree-one intersection with $h_X^2$ and integrality of self-intersection. At the origin its tangent is $W=S_1D$ with $D=J_5+\mathbf Cg$ of dimension seven. The seven quintics have no relation through coefficient degree two: the six pure fifth powers have disjoint supports after quadratic multiplication, and every monomial of $gS_2$ has exponents at most three. Thus the parameter differential has rank $42$ (the full source dimension), and these statements persist on a sufficiently small embedded open, using the moving $w$-derivative and polars.

The marked **subfamily** has codimension $420$; this is not the codimension of the full plane Hodge locus. M49's positive-excess first cost with this tangent is at least
$$\dim S_8-7\dim S_3-\dim S_4=1287-392-126=769,$$
whereas even its whole input budget is at most $455$. The criterion in §1 recovers integration from first-order ranks alone. Here the input is deliberately explicit to check nonvacuity, not an unknown class. No claim is made that arbitrary high-codimension Hodge branches admit a nonpolar actual colon; M49's necessary condition still applies at their ordinary points.

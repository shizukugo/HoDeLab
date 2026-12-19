# IX.108 · The short arc at an ordinary double centre of the remaining cubic pencil

## 1. Additional conditions for a nonscalar return

Use the original-base test of [IX.102](ix-six-nonplane.md), with [IX.102a §§1–4](../reviews/ix-six-nonplane-ref.md). Let $S$ be a smooth degree-two K3 with $\operatorname{Pic}(S)=\mathbf ZH$. Take a non-plane genus-six pencil
\[
                t=x^3/f_0,\qquad f_0=w-A,
\]
using an affine presentation and local trivializations of the line and cubic. Assume the line lifts to a smooth genus-two curve $C$, that
\[
     \operatorname{div}_C(f_0)=3P+2Q+R
\]
with **three distinct points**, the proper multiplicities are three at $P$ and two at $Q$, and the double at $Q$ of $f_0$ is **ordinary**. Use a transverse coordinate $x$ cutting out $C$ and a coordinate $y$ on $C$ centred at $Q$. Thus in the blowup chart $y=xu$ we have
\[
        f_0(x,xu)=x^2 G(x,u),\qquad G(0,u)=a(u-b)(u-c),\quad a(b-c)\ne0.     \tag{1}
\]
Ordinariness for $f_0$ does not depend on adding a multiple of $x^3$. No assumption on the tangent cone at the triple is needed beyond the stated multiplicities. Write $P'$ for the hyperelliptic conjugate. In this case $2Q+R\sim3P'$ as before.

Suppose a nonscalar original-base return is detected. Denote by $J$ the generic Jacobian, $A_*$ its selected cubic-real-multiplication threefold, $B_*$ the complementary threefold up to isogeny. Here these letters are not polynomial coefficients. The following conclusions hold simultaneously:

1. The parabolic dimension per selected complex rank-two plane is **eight**, not seven. The entire Mordell–Weil space over $\mathbf C(t)$ has rational rank three, belongs to $A_*$ and has dimension one over its cubic field. The complementary parabolic cohomology is zero. Every fibre other than the specified triple-line fibre is irreducible on the minimal base resolution.
2. With $O$ **any** Weierstrass point on $C$, the points $P-O,Q-O,R-O$ are all torsion on its Jacobian. This is a simultaneous torsion condition, not the statement that $2Q+R\sim3P'$ alone has torsion consequences. For $C$ fixed it leaves only finitely many such triples, by Manin–Mumford.
3. On the good-reduction curve $X_0\to C$ with $z^3=h$, $\operatorname{div}h=2Q+R-3P'$, in the minus orientation of [IX.102a, (6a)](../reviews/ix-six-nonplane-ref.md) the forced equianharmonic elliptic quotient has the exact ramification divisor (4). The elliptic map is ramified at the point above $Q$. Its degree is a multiple of three, at least six, with the further plus restrictions of that review at six.
4. The seven-dimensional space of adjoint sections of $K_{\widetilde S}+F$ has a linear short-arc period map of rank at most **four**. Its Taylor rows at $t=0$ can be computed directly from (1) without a period basis or a choice of field. A nonzero five-row minor is therefore an obstruction. This is a test on the ordinary-double stratum; a repeated tangent need not give two sections.

## 2. The local integral is not zero

The pencil at $Q$ has two **separate degree-one sections** $s_b,s_c$. Indeed after the first blowup its equation is $x=tG(x,u)$, and the two remaining base points on that exceptional curve are simple at $b,c$. The two points in the moving normalized curve are $u=b,c$, $x=0$ in this chart; resolving the pencil does not change them as points of that curve. Take the path over a fixed compact segment from $b$ to $c$, lifting by the implicit solution $x=tG(x,u)$. If $\Omega=\phi(x,y)dx\wedge dy$ is a nonzero K3 form, $\phi(0,0)\ne0$, the fibre form determined by $dt\wedge\eta=\Omega$ restricts on it to
\[
                    \eta=\phi(x,xu)\,x x_t\,du.
\]
In particular
\[
         \int_{s_b}^{s_c}\eta
         =t\phi(0,0)a^2\frac{(c-b)^5}{30}+O(t^2).                       \tag{2}
\]
This is the integral on a specific arc. Nonvanishing of an arbitrarily chosen Abel integral, without control of its period ambiguity, would not suffice.

After $t=s^3$ these arcs contract inside a **smooth coordinate disk of the stable family**. To see this precisely put $v=su$ and $x=sU$, $y=Uv$. The implicit equation is
\[
        U=s^2G(sU,v/s)=\sum_{m\ge2} U^{m-2} f_{0,m}(s,v),               \tag{3}
\]
where $f_{0,m}$ are the degree-$m$ homogeneous Taylor terms at $Q$. The right side is convergent near zero and has zero $U$ derivative at the origin. At $s=0$ it has solution $U=a v^2+O(v^3)$, so $y=a v^3+\cdots$ there. This is the uniformizing coordinate above $Q$ on the normalized cyclic cover of $C$. For $s\ne0$ this chart maps into the smooth moving normalization by the blowup coordinate $u=v/s$ and $x=sU$. It has no other sheet in this local graph. To relate it to the stable model one can resolve the rational graph with the smooth stable family at the centre of the disk: along the generic central curve the identification is the identity on its normalization; all exceptional rational curves map to points on the smooth genus-six special fibre, so the graph descends at the centre by normality and properness. Its central map is an isomorphism of local parameters by the displayed expansion, hence the identification is analytic locally by the inverse function theorem. This uses the smooth stable reduction of IX.102a §4, which follows from the genus-six component accounting for the entire genus. The endpoint coordinates in (3) are $sb,sc$.

It follows that the Abel logarithm of $\sigma=s_c-s_b$ given by these arcs tends to zero in a regular frame of the extended Jacobian. Indeed the family is smooth there and integrals of a regular frame of fibre differentials over this shrinking arc are $O(s)$. Rational projectors onto the two factors extend after taking an integral multiple on the good reduction: they are endomorphisms of the abelian scheme over the punctured curve and extend by the Néron mapping property. Equivalently use the flat integral maps on the extended local system and their compatibility with the extended Hodge filtration. If the projection to $A_*$ were torsion, a nonzero integral multiple of the projector would kill $\sigma$. The image of the chosen logarithm would then be a lattice vector tending to zero in a nonsingular family of lattices and therefore identically zero for small $s$. In particular the integral of every selected holomorphic form along the arc would vanish. Since $\eta$ belongs to that summand on the punctured disk by the original-base test, this contradicts (2). Thus $\sigma$ has nontorsion selected projection.

## 3. Rank and the torsion packet

There are seven positive base centres: $P$, $Q$, the two simple points of (1), and the three successive simples at $R$. They exhaust the intersection $18=9+4+2+3$. At $P$ the strict cubic has no common tangent with $x^3$ since its restriction to $C$ has order exactly three. At $Q$ the exceptional with coefficient one remains in the triple-line fibre. At $R$ use the coordinates $x,f_0$ and the pencil $(x^3,f_0)$: the two vertical exceptionals have multiplicities two and one, the final one is horizontal. The triple-line fibre therefore has four irreducible components and contributes three to the excess $c_{\rm tot}$. The rank formula of [IX.101a §1](../reviews/ix-bundle-ref.md) gives
\[
       \dim_{\mathbf Q} J(\mathbf C(t))_{\mathbf Q}=7-1-c_{\rm tot}\le3.
\]
The nontorsion selected projection gives at least three because the field acts over the original base. Thus equality holds throughout. In particular $c_{\rm tot}=3$. Under the rational parabolic identification the selected dimension is $21+3=24$, the complementary one zero, proving assertion 1. All section and rational multisection differences of degree zero project to torsion on the complement.

On $X_0$ the projection $\pi:X_0\to C$ gives a trace $J(X_0)\to J(C)$ killing the selected summand, since order-three inertia acts there without invariants. It follows that the trace to $C$ of the special value of **any** rational degree-zero divisor from the generic curve is torsion. This uses an integral multiple of the complementary projector, not an assumption on saturation of the isogeny decomposition. The two points in (1) limit over $Q$, and the section over $R$ limits over $R$. The exceptional at $P$ cuts out a rational divisor of degree three specializing to points over $P$ with total multiplicity three: locally $x=s f_0^{1/3}$ has three smooth branches in the blowup of $P$ after base change since $f_0|_C$ has order exactly three and its leading coefficient is nonzero. More explicitly put $x=y u$ in coordinates centred at $P$, divide $f_0$ by $y^3$, and solve $u^3=s^3(f_0/y^3)$, whose three solutions $u/s$ at $(0,0)$ are distinct. At $R$ one may set $x=sU$, $U^3=f_0(sU,y)$ and solve for $y$ by the nonzero tangential derivative. These give the stated special values in the normalization.

Subtract the section over $R$, respectively three copies of it. We obtain that $Q-R$ and $3P-3R$ are torsion in $J(C)$, hence so is $P-R$. The relation $2Q+R\sim3P'$ implies $P'-R$ torsion too. Since $P+P'\sim2O$, also $2R-2O$ is torsion, giving assertion 2. The Abel curve in its Jacobian is not a translate of a positive-dimensional abelian subvariety, so the torsion set on it is finite by the Manin–Mumford theorem. No uniform effective list is used.

## 4. Ramification of the compulsory elliptic map

All holomorphic forms of the complementary summand vanish at the point above $Q$. Indeed their integrals between $v=sb,sc$ vanish identically by §3 and the period-lattice argument of §2, and division by $s$ gives $(c-b)$ times the value in the local frame $dv$. Each complement form extends locally by the smooth Hodge bundle and the projector. This applies in particular to the equianharmonic factor supplied by [IX.102a §4](../reviews/ix-six-nonplane-ref.md).

Denote by $D$ the elliptic quotient, $g:C\to\mathbf P^1$ the map of the same degree $n$ on quotients, $\pi:X_0\to C$ the triple cover, and $\widetilde Q,\widetilde R$ the points above $Q,R$. Use $v_D^3=g(g-1)$, with $Q,R$ both over zero. Recall the argument: in each of the three special fibres all local degrees except those at $Q,R$ are divisible by three; the remaining fibre with neither point forces $3\mid n$, so the two exceptions are in the same fibre. The elliptic holomorphic form $dg/v_D^2$ has the character of $v_D$, and the local degree of $X_0\to D$ at a branch point of $\pi$ equals that of $g$ downstairs by the two index-three vertical maps. Thus the plus orientation ($v_D$ of character $z$) requires local degree at least two at $Q$ and the minus orientation ($z^2$) requires at least **four**. One cannot exclude the latter just from vanishing of the differential. In particular the degree-three alternative is excluded: it would have to be plus, already impossible by [IX.102a, (6a)](../reviews/ix-six-nonplane-ref.md).

There is a more precise restriction in the minus case. Denote by $Q'$ the conjugate of $Q$. The degree-three linear system for the coefficient $\alpha$ of a holomorphic form $z^2\alpha$ on $X_0$ is
\[
          K_C+2Q+R-2P'\sim K_C+P'.
\]
At $Q$ the residual ramification-adjusted order of $z^2\alpha$ is zero before adding three times the order of the section of this system; at $R$ it is one. These numbers follow from $\operatorname{ord}_{\widetilde Q}(z)=2$, $\operatorname{ord}_{\widetilde R}(z)=1$ and the two additional zeros in pulling back a differential through a totally ramified cubic. The degree-three system has the fixed point $P'$ by Riemann–Roch, with remaining canonical pencil. Vanishing at $\widetilde Q$ therefore forces its unique divisor through $Q$, namely $P'+Q+Q'$. The points $P',Q,Q',R$ are distinct: $P'$ is not among the marks (the marked cubic has no conjugate pair here), $Q$ cannot be Weierstrass and $R\ne Q'$ since either would give $2Q+R$ a canonical sub-divisor, making $|3P'|$ have a base point. For the latter argument note that $P$ is not Weierstrass since a triple centre is impossible at ramification for a section with nonzero $w$ term. A degree-three pencil $|3P'|$ with a base point would be $|K_C|$ plus that point, contradicting its member $3P'$. The absence of $P'$ from $2Q+R$ follows also by base-point freeness and $3P'$ being a different fibre. We conclude that **the entire ramification divisor of the minus elliptic quotient** is
\[
                 3\widetilde Q+\widetilde R+\pi^*(P'+Q').              \tag{4}
\]
Its degree is ten as required. In particular the two local degrees at the distinguished points are exactly four and two. At $n=6$ this exhausts $g^*0$. Writing $g^*1=3B$, $g^*\infty=3D_0$, the nonzero three-torsion class $T_0=B-D_0$ of IX.102a then gives
\[
               D_0\sim 2P'+T_0,\qquad B\sim2P'-T_0
\]
by the minus relation there with the remaining point $A=Q$ and $2Q+R\sim3P'$.

In the plus case at $n=6$ that review shows $g^*0=2Q+R+3P$ and $B,D_0$ conjugate. The hyperelliptic involution $\iota$ therefore gives $(g-1)\circ\iota=\lambda/(g-1)$ for $\lambda\ne0$. The zero fibre and its conjugate are distinct: otherwise the unique triple point $P$ would be fixed. Their contributions to Riemann–Hurwitz are three each. The two triple-divisible fibres at one and infinity contribute at least four each. This consumes $14=2g(C)-2+2n$ exactly, so $B,D_0$ are reduced and the full branch list of $g$ is
\[
                     (3,3),\ (3,3),\ (3,2,1),\ (3,2,1).
\]
These assertions are necessary, not a claim that the specified elliptic quotient or detecting pencil exists.

## 5. A period-free minor test from the same two points

Let $p:\widetilde S\to S$ be the minimal resolution and $F$ the fibre class. The adjoints $H^0(K_{\widetilde S}+F)$ are cubic sections $D$ with a double at $P$ and a simple at $Q$, by the blowup formula in total transforms. The dimension is seven: restriction to a smooth fibre is onto by $H^1(K_{\widetilde S})=0$ with kernel of dimension one. On the affine chart of the pencil using infinity $f_0=0$, these sections give fibre differentials
\[
                          (D/f_0)\,\eta .
\]
This is the usual adjunction identification: multiply the pullback of $\Omega$ by $D/f_0$ to obtain a meromorphic top form with at most the specified fibre as pole, then divide by $dt$. Equivalently the seven sections give all sections of $\mathcal F(-1)$, $\mathcal F=f_*\omega_{\widetilde S/\mathbf P^1}$, here $f$ denotes the resolved fibration. The complementary summand supplies three of them: the full splitting is $\mathcal O(2)\oplus\mathcal O(1)^5$ and the selected rank-three part contains the unique $\mathcal O(2)$, by [IX.101a](../reviews/ix-bundle-ref.md). Rational projectors split the extended Hodge bundle: on a disk the locally square-integrable forms are preserved by a flat orthogonal projection, by the Hodge metric, as in the original-base argument. Thus the complementary part is $\mathcal O(1)^3$.

For each adjoint set $D(x,xu)=x L_D(x,u)$ in the chart (1). The entire map to analytic arc integrals has coefficient functionals
\[
             M_j(D)=\int_b^c [x^j]\ \phi(x,xu) L_D(x,u) G(x,u)^j\,du,
             \qquad j\ge0.                                            \tag{5}
\]
Indeed on $x=tG$ the integrand of the fibre form is $\phi L_D/(1-tG_x)$, with cancellation also at the two endpoints. The coefficient identity follows by taking the residue in $x$ of $\phi L_D\,dx/(x-tG)$, or by Lagrange inversion on a compact segment. The integrands of (5) are polynomials in $u$ and use only finite jets for each row. In particular $M_0$ evaluates the linear term at the midpoint times $(c-b)\phi(0,0)$. By §3 the complementary three sections vanish on every arc. Thus **every $5\times5$ minor of these rows is zero** if the pencil detects. This uses no choice of elliptic quotient or cubic marking. The two sections $D=f_0,x^3$ give the nonzero function of (2) and its product by $t$, so the rank is at least two. The test leaves genuine room between these bounds; it does not turn any finite list of vanishing minors into a sufficient condition.

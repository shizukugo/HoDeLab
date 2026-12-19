# Even weighted transfer and the excess divisor

**Internal mathematical submission — not a verified dependency.** LiftMultiRef. This is the specialized weighted calculation related to M74. The separate audit below distinguishes specialization from a radial graph on a singular member.

**The quadric supports the entire character summand.** The weighted multiplicity and predicted normal degree are correct. In even degree there is exactly one excess anti-invariant Tate direction on the proposed double cover; it is killed by the cylinder. The weighted exceptional surface itself eliminates this direction automatically.

More strongly, the resulting polarized substructure extends to **all smooth equations $F=G+MN$, with arbitrary $N$**, without requiring a group action on the new fourfold.

## 1. Statement and ranks

Normalize
$$
M=yy'-T(q,z),\qquad T=\lambda q+Q_2(z),\qquad q=xx',
$$
and write $H=H_d(q,T,z)$, now regarded as a weighted polynomial in $q,z$. Put
$$
G=H+A(x^by^h+x'^by'^h),\quad
E=V(M,G)\subset X=V(G+MN).
$$
Use $c=d-2,\ h=0,1$ in odd and even degree respectively, $b=d-h$.

For odd degree put
$$
\Sigma=\{H(xx',z)+A(x^d+x'^d)=0\}\subset\mathbf P^3.
$$
Let $V\subset H^2(\Sigma)$ be the order-$d$ rotation-invariant, swap-anti-invariant summand.

For even degree put
$$
\Sigma=
\{H(xx',z)+A(x^b+x'^bT(xx',z))=0\}
\subset\mathbf P(b+1,b-1,b,b).
$$
Let $V=H^2(\Sigma,\mathbf Q)_{\rm prim}$, using the rational weighted hyperplane class.

There is an algebraic cylinder correspondence $\Phi$, supported on $\Sigma\times E$, inducing
$$
\Phi:V(-1)\hookrightarrow H^4_{\rm prim}(X,\mathbf Q).
$$
It satisfies the exact pairing identity
$$
\boxed{\langle\Phi v,\Phi w\rangle_X=
\begin{cases}
-2(d-2)\langle v,w\rangle_\Sigma&d\text{ odd},\\
-2b(d-2)\langle v,w\rangle_\Sigma&d\text{ even}.
\end{cases}}
$$
On the original smooth dihedral family its image is exactly $B_m$. The ranks are
$$
\boxed{
\dim B_m=\dim V=
\begin{cases}
(d-1)(d-2)&d\text{ odd},\\
(d-1)^2+1&d\text{ even}.
\end{cases}}
$$
Moreover $h^{3,1}(B_m)=\lfloor(d-2)^2/4\rfloor$. For instance the octic gives rank $50$, with Hodge numbers $9,32,9$; degree nine gives rank $56$, with Hodge numbers $12,32,12$.

## 2. Singularities and the weighted blowup

First take general parameters. In even degree the base locus of $G|_M$ consists of the two skew lines
$$
L=\{x=y'=z=0\},\qquad L'=\{x'=y=z=0\}.
$$
Indeed the common zero condition on the balanced forms is $q=z=0$, and then $yy'=0$ and the remaining equation gives precisely the two lines. Away from them Bertini applies.

On $L$, in the chart $x'=1$, write $w=y$. The equations become
$$
y'=-H/A-q^bw,\qquad
\lambda q+Q_2(z)+(H/A)w+q^bw^2=0.
$$
For $\lambda\ne0$ this is smooth along $L$ away from its endpoint $p=[y]$. Swap gives the other endpoint $p'=[y']$.

On $y=1$ the equation of $E$ after eliminating $y'$ is
$$
G_0=H(xx',z)+A(x^b+x'^bT(xx',z)).
$$
It is weighted homogeneous of degree $db$ in weights
$$
(b+1,b-1,b,b).
$$
Also, in the local ring of $X$,
$$
G_0=-M(N+Ax'^b).
$$
The second factor is a unit at $p$ by smoothness of $X$. Thus $G_0$ is genuinely the local equation of the divisor $E$ in smooth coordinates of $X$, not merely its weighted initial term. The swapped assertion holds at $p'$.

The odd case is the ordinary cone of degree $d$ over $\Sigma$ at either endpoint. For general $T,\Sigma$ the remaining possible singularities at $y=y'=0$ are excluded by smoothness of the curve $T|_\Sigma=0$.

Consequently the appropriate ordinary/weighted blowups at $p,p'$ give a smooth strict transform $\widehat E$ in the orbifold sense, with exceptional surfaces $\Sigma,\Sigma'$. Working with smooth weighted-blowup stacks, or rational cohomology of their quotient spaces, gives
$$
[\widehat E]=2f^*h-\mu(B_p+B_{p'}),\qquad
\mu=\begin{cases}d&d\text{ odd},\\db&d\text{ even}.\end{cases}
$$
The relevant weighted-blowup conventions and exceptional class formulas are in [Arena–Obinna, §§5–6](https://arxiv.org/pdf/2307.01459).

There is an important qualification: **two isolated singularities are a general-member assertion, not automatically an all-smooth-$X$ assertion.** For example common zeros of $H(0,z)$ and $Q_2(z)$ can produce additional singularities at $x=x'=y=y'=0$. Specialization below avoids needing a classification of those.

## 3. The even quotient and its one excess class

Consider
$$
W=\mathbf P(2,1,1),\qquad
S=\{u+u'=-H/A,\ uu'=q^bT\},
$$
with $u,u'$ of weight $d$. This is the double cover in the question, with involution $\sigma:u\leftrightarrow u'$.

For general parameters its singularities are:

* $d$ points of type $A_{b-1}$ at $q=H=0$, since $T\ne0$ there;
* two $A_1$ points above the vertex of $W$;
* no further singularities.

At $T=H=0$ with $q\ne0$, the equation $uu'=q^bT$ instead gives smooth points. General smoothness away from these loci follows by varying $H$; where $qT\ne0$ and the branch equation holds, $H\ne0$, so the universal branch equation is a submersion in the $H$-parameters.

Let
$$
D=\{T=u=0\},\qquad D'=\{T=u'=0\}.
$$
Both are smooth rational curves. If $l$ is the pullback of the rational hyperplane class of $W$, then
$$
D+D'=2l,\qquad l^2=1,\qquad
lD=1,\qquad DD'=d.
$$
The last equality follows at the $d$ simple zeros of $H|_{T=0}$, where the local parameters $u,u'$ make the two curves transverse. Hence
$$
D^2=D'^2=2-d=-c,\qquad (D-D')^2=-4b.
$$
The desired source is
$$
V_S=H^2(S)^-\cap(D-D')^\perp.
$$

Here is why precisely that source appears. Taking the $b$-th Veronese of the weighted exceptional surface at $p$ gives coordinates $q,z,u=x^b,v=x'^b$ and equations
$$
uv=q^b,\qquad u+Tv=-H/A.
$$
Thus $\Sigma$ has one distinguished point $P=[q:z:u:v]=[0:0:0:1]$, and
$$
\Sigma\setminus\{P\}\simeq S\setminus D.
$$
The inverse on the right is $v=u'/T$ where $T\ne0$, or $v=q^b/u$ where $u\ne0$. These opens cover $S\setminus D$.

Consequently $\Sigma$ is the contraction of $D$, at least topologically as the one-point compactification of the common open. Its local quotient at $P$ is $1/c(1,1)$, also immediate from the $x'=1$ chart. Rationally
$$
H^2(\Sigma)=D^\perp\subset H^2(S).
$$
The primitive hyperplane complement on $\Sigma$ corresponds precisely to $V_S$: the pulled-back weighted polarization is proportional to $l+D/c$, the class orthogonal to $D$ restricting to $l$ off $D$.

This explains the missing Tate direction geometrically. The two endpoint surfaces contract opposite curves $D,D'$, not the same curve.

## 4. The pairing calculation, including the indeterminacy locus

In even degree the $ \mathbf C^*$-action has coordinate weights $1,-1,-b,b,0,0$. Its invariant quotient map on $E$ is given by
$$
[q:z:u:u']=[xx':z:x^by:x'^by'].
$$
It is indeterminate along $L,L'$, so one should not simply assert a global morphism $\widehat E\to S$.

Instead remove $D\cup D'$, and optionally the finitely many singular points, from $S$, obtaining $S^\circ$. Every $\alpha\in V_S$ has a compactly supported lift
$$
\widetilde\alpha\in H_c^2(S^\circ).
$$
Indeed $\alpha D=\alpha D'=0$ and $H^2(D\cup D')\simeq\mathbf Q^2$, so this follows from the exact sequence of the pair.

The graph of the quotient above $S^\circ$ is a proper map from an open of $\widehat E$. To check that no hidden limit over the indeterminacy contributes, use the $x'=1$ equation from §2. It gives $q\in(z)^2$ along $L$; after writing $z=r\zeta,\ q=r^2\bar q$, the limiting image has
$$
\lambda\bar q+Q_2(\zeta)=0,\qquad \bar u=0.
$$
Thus it lies on $D$. The same chart in the weighted exceptional surface gives the identical conclusion at the end of the strict transform of $L$. The other line limits to $D'$. Equivalently, blow up these lines to resolve the map there; the new exceptional loci map into the deleted curves.

Pull back compactly supported lifts, extend by zero to $\widehat E$, and push by the divisor inclusion $j:\widehat E\hookrightarrow\widehat X$. This agrees with the closed graph correspondence; the compact-support computation avoids any ambiguity concerning the indeterminacy.

A general orbit closure has degree $2b$. Explicitly its homogeneous parameterization has exponents $b+1,b-1,0,2b,b,b$, after shifting the weights by $b$. The weights have gcd one, so each endpoint meets its weighted exceptional divisor with multiplicity one. Therefore
$$
\deg(\mathcal O_{\widehat E}(\widehat E)|_{\overline{\mathcal O}})
=4b-2db=-2b(d-2).
$$
The divisor self-intersection formula and projection formula now give
$$
\int_{\widehat X}j_*\pi^*\alpha\,j_*\pi^*\beta
=-2b(d-2)\int_S\alpha\beta.
$$

Finally, descending from $\widehat X$ to $X$ introduces no missing correction on $V_S$. The exceptional part of $H^4(\widehat X)$ has one generator at each endpoint, since the weighted projective exceptional threefold has one-dimensional $H^4$. Pairing with this generator is, up to a nonzero scalar, pairing the class restricted to the endpoint surface with its weighted hyperplane. Both vanish: at one end the polarization pulls back to a multiple of $l+D/c$, at the other to a multiple of $l+D'/c$. Our source is orthogonal to all three classes $l,D,D'$.

Thus the displayed negative scalar is also the pairing on $X$, proving injectivity. On the original invariant family the image is rotation-invariant because $r$ belongs to the orbit torus, and swap-anti-invariant because the quotient involution exchanges $u,u'$.

In fact the extra anti-Tate direction is killed by the direct cylinder: away from lower-dimensional boundary sets, the inverse images of $D,D'$ are $E\cap\{y=0\}$, $E\cap\{y'=0\}$. Their pushes both have class $2h_X^2$. The omitted boundary projects into lines or points, so contributes no surface class.

For odd degree the proof is easier. The ordinary blowups resolve the projection to $\Sigma$; a general orbit closure is a conic through the two endpoints, so the normal degree is $4-2d$. The exceptional correction vanishes on its anti-invariant source because the hyperplane class is invariant. This gives the stated odd pairing.

## 5. Independent rank calculation

Write
$$
e_2=d(d^2-4d+6),\qquad
e_4=d(d^4-6d^3+15d^2-20d+15)
$$
for the Euler characteristics of smooth degree-$d$ hypersurfaces of dimensions two and four.

By the topological Lefschetz formula and cancellation of ambient cohomology,
$$
2m\dim B_m=\sum_i e(X^{r^i})-\sum_i e(X^{\tau r^i}).
$$

**Odd degree.** Here $m=dc$. The nonidentity rotations fixing the $y$-pair or the $x$-pair give respectively $e_2$ or $e_2+2$, with counts $d-1,c-1$. The remaining $(d-1)(c-1)$ have Euler number $d+2$. Each reflection fixes a degree-$d$ surface and the whole negative eigenspace line, hence contributes $e_2+2$. Therefore
$$
2dc\dim B_m
=e_4+(d-1)e_2+(c-1)(e_2+2)
 +(d-1)(c-1)(d+2)-dc(e_2+2).
$$
This simplifies to $2dc(d-1)(d-2)$.

On $\Sigma$, the order-$d$ rotations other than the identity fix the $d$ roots on the $z$-line. Each reflection fixes a plane curve of Euler number $d(3-d)$ and one additional point. Thus its required character rank is
$$
\frac{e_2+(d-1)d-d\{d(3-d)+1\}}{2d}
=(d-1)(d-2).
$$

**Even degree.** Parameterize the rotations by $\lambda\in\mu_{bc}$, with weights $1,-1,-b,b$. The identity contributes $e_4$; $\lambda=-1$ contributes $e_2+d$; the other $b-1$ elements with $\lambda^b=1$ contribute $e_2+2$; the other $b-1$ with $\lambda^b=-1$ contribute $2d+2$. All remaining $m-2b$ contribute $d+4$. In particular, when $\lambda^c=1$ the four isolated coordinate points combine into two contained lines, leaving their total Euler contribution unchanged. Every reflection contributes $e_2+d$. Hence
$$
2m\dim B_m=e_4+(e_2+d)
 +(b-1)(e_2+2)+(b-1)(2d+2)
 +(m-2b)(d+4)-m(e_2+d),
$$
giving $\dim B_m=(d-1)^2+1$.

Independently the branch curve of $S\to W$ has arithmetic genus $(d-1)^2$ and $d$ unibranch singularities of delta invariant $(b-1)/2$. Consequently
$$
e(\mathrm{branch})=-d(d-2),\qquad e(S)=6+d(d-2).
$$
The quotient singularities are rational and $H^1(S)=0$, the latter also following from $\mathcal O_W\oplus\mathcal O_W(-d)$. Rational Poincaré duality gives $b_2(S)=4+d(d-2)$. The invariant part is $H^2(W)$, of rank one. Removing the anti-Tate direction $D-D'$ leaves exactly
$$
\dim V_S=d(d-2)+2=(d-1)^2+1.
$$
This proves equality with the whole character image, not merely a lower bound.

In either parity the holomorphic surface summand is represented by the weighted degree-$(d-4)$ polynomials in $q,z$, giving $\lfloor(d-2)^2/4\rfloor$, in agreement with SignChow's independent Jacobian calculation.

## 6. All smooth inputs and arbitrary symmetry-breaking $N$

The following observation makes specialization particularly clean.

**The endpoint exceptional surface is quasismooth for every smooth $X=V(G+MN)$.** Suppose otherwise, so that the weighted cone $G_0$ has a nonzero singular point in the $y=1$ chart. Its whole contracting torus orbit is singular in $E$. Along that orbit
$$
\nabla F=\eta\,\nabla M,\qquad \eta=F_{y'}
$$
because $M_{y'}=1$. Evaluated along the weighted scaling, $\eta$ is a polynomial in the parameter, nonzero at zero by smoothness of $X$ at the endpoint, and nonzero everywhere else by smoothness of $X$. It is therefore constant. Homogenizing gives along the entire projective orbit
$$
\nabla F=\eta(0)y^{d-2}\nabla M.
$$
At the opposite limit of the orbit $y=0$, implying $\nabla F=0$, a contradiction. The odd ordinary scaling proof is identical.

This also proves that the family of endpoint surfaces is a proper smooth orbifold family over the entire smooth parameter open. In even degree $\lambda=0$ cannot occur for smooth $X$: on $L$ the derivative condition reduces to $A+wN|_L$, a nonconstant polynomial because $N(p)\ne0$, and a root would be singular.

Now form the relative cylinder by taking the closure of the graph of the weighted radial projection from the $y=1$ chart, in the product of the endpoint surface family and the fourfold family. Its support lies in the relative $E$. The correspondence class defines a morphism of rational local systems; equivalently one can use the smooth weighted stacks and refined fiber restriction. The source $V$ is a flat summand, defined by the group projector in odd degree and by the hyperplane complement in even degree.

The entire smooth coefficient open in $(H,A,T,N)$ is connected. The pairing identity proved on the general open therefore holds throughout, including fibers where the other points of $E$ have acquired singularities. On the invariant subfamily, equality with $B_m$ also persists by equality of the flat subbundles. For fixed $G,M$ the endpoint surface does not change at all as $N$ varies, so this identifies a **constant polarized Hodge substructure** throughout its smooth $N$-family. The correspondence remains supported on the very same quadric section.

Accordingly every rational Hodge vector of this continued substructure is algebraic, by Lefschetz $(1,1)$ on the resolved surface and the cylinder push. This does not require choosing a symmetry of the deformed equation.

The calculation establishes the cohomological splitting and explicit support; upgrading equality of the group projector with a cylinder projector to an identity modulo rational equivalence requires a separate Chow argument. No edits or computational runs performed.

## ContactTransfer · review of Chow localization and singular-fiber corrections

**Verdict: both proposed theorems check out.** The exact Chow support argument is valid. The all-$X$ cylinder argument is also valid **with the relative graph and refined specialization specified by LiftMultiRef**. There is a genuine trap in replacing that specialization by the graph constructed separately on each fiber. I obtain explicit correction terms, including a counterexample at the even smooth witness itself.

## 1. Exact Chow support on the specified quadric

Write $D=X\cap\{M=0\}$. I agree that
$$
\Pi_\chi\in\operatorname{im}
\left(CH_4(D\times D)_{\mathbf Q}\longrightarrow
CH^4(X\times X)_{\mathbf Q}\right)
$$
for every smooth invariant member.

The points requiring care in DihedralReview’s argument all work:

- On $M=1$, after the three indicated surfaces are removed in even degree, both auxiliary maps are quasi-finite. For example, when $y'=0$ the removals force $x,y\ne0$, and $p=x^by$ determines the remaining $x$-choices. The cover adjoining $\eta^b=y'$ is finite flat and Cohen–Macaulay. Miracle flatness applies to the auxiliary maps.
- The compactification of the **graph**, rather than a purported proper trace of the auxiliary map, is justified. A proper boundary subset of the graph has dimension at most three, and its inverse image by the flat quasi-finite map cannot supply a four-dimensional cycle.
- The infinity divisor of the two-chart target pulls back to the principal divisor of $\eta$, since $x,\eta$ never vanish together. Thus the extra Chow generator of that target disappears.
- With rotation **averages** on the first factor, the precise generic multiplicities of the resulting pair cycles are
  $$
\frac{2}{c}C_w,\qquad
  \frac{2}{b}C_p\quad(h=0),\qquad
  2b C_p\quad(h=1).
$$
  The factors account for the two $M=1$ lifts, and in the last case the $b$ choices of the second $\eta$. Every compatible first-factor point has exactly one compatible $\eta=x/\alpha$. These scalars may safely be divided out rationally. The partial-swap cancellation then gives the claimed projector identity.
- The restoration of $Y,L,L'$ is valid in Chow, not just in cohomology. In particular the rotation-averaged contributions on $L$ descend to the open of the $z$-line, and $[L]=h_X^2=0$ in $CH^2(U_0)_{\mathbf Q}$ because $M$ trivializes $\mathcal O(2)$ there. The remaining supports of dimension at most one are killed by the first-factor projector using the divisor decomposition on $X\times\widetilde C$.
- Specialization from $B\ne0$ preserves the specified relative quadric product. In even degree $B=0$ is actually impossible for a smooth invariant member; in odd degree the deformation argument covers it.

Finally the composition of the one-sided supported representative with its transpose has support on $D\times D$ by refined intersection. Self-adjointness and idempotence recover $\Pi_\chi$.

## 2. Geometric extension and pairing

I independently obtain LiftMultiRef’s ranks and pairing:
$$
\begin{array}{c|c|c}
&\dim V&\Phi^*\langle\, ,\,\rangle_X\\ \hline
d\text{ odd}&(d-1)(d-2)&-2(d-2)\langle\, ,\,\rangle_\Sigma\\
d\text{ even}&(d-1)^2+1&-2b(d-2)\langle\, ,\,\rangle_\Sigma.
\end{array}
$$

The quasismoothness argument for arbitrary $N$ is especially useful. At a putative nonzero singular point of the weighted cone, substitute the contracting orbit into
$$
\nabla F=\eta\,\nabla M.
$$
In the $y=1$ chart, $\eta$ is a polynomial in the orbit parameter, nonzero everywhere including zero. It is constant. The homogeneous identity
$$
\nabla F=\eta(0)y^{d-2}\nabla M
$$
then gives a singular point of $X$ at the opposite projective limit. This excludes every such singular point. In even degree evaluating quasismoothness at the $x'$-axis already forces $A\lambda\ne0$.

The even contraction may also be made explicitly algebraic, not merely topological. On the double surface $S$ the inverse coordinate $1/v$ near $D$ is given by
$$
\frac1v=\frac{T}{u'}\quad(u'\ne0),\qquad
\frac1v=\frac{u}{q^b}\quad(q\ne0).
$$
These expressions agree and vanish along $D$. For general parameters these opens cover $D$. In the degree-zero coordinate ring of the $v\ne0$ chart of the Veronese model they extend the contraction to $P$. Thus the identification $H^2(\Sigma)=D^\perp$ is a Hodge identification; the primitive complement is precisely the anti-invariant complement of $D-D'$.

The compactly supported lift argument on $S\setminus(D\cup D')$ correctly handles the indeterminacy. The normal degree is $4b-2db$, and the two exceptional corrections vanish on $V$. The even Euler calculation gives $b_2(S)=4+d(d-2)$; subtracting the invariant line and the excess anti-Tate line gives the asserted rank. The odd calculation agrees independently.

The universal coefficient open of smooth fourfolds is connected, and the endpoint surface is a proper smooth orbifold family throughout it. Hence the relative correspondence gives the pairing and injection everywhere, including arbitrary symmetry-breaking $N$. When $G,M$ are fixed, this is a constant polarized substructure of the smooth $N$-family.

## 3. Important correction if using a fiberwise radial graph

The distinction between relative and fiberwise closure is substantive, in both parities.

### Odd degree

Take the smooth witness with $T=0$, so $M=yy'$. The quadric section is the union of the two cones over $\Sigma$.

Closing the graph from $y=1$ **on that fiber alone** sees only the cone $y'=0$. Its pairing on the primitive source is $1-d$: the cone is a hyperplane section of $X$, with multiplicity $d$ at its vertex, and a general generator is a line.

The relative specialization contains both cone correspondences. Each diagonal pairing is $1-d$ and their cross pairing is $1$, giving
$$
2(1-d)+2=-2(d-2).
$$
The single-cone pairing is not the desired one.

### Even degree: an explicit correction formula

Write $g(z)=H(0,z)$, $T=\lambda q+Q_2(z)$, and use the Veronese variables $u=x^b,\ v=x'^b$ on the endpoint surface. For each common root $\zeta$ of $g,Q_2$, define
$$
C_\zeta=\{q=u=0,\ z\parallel\zeta\}\subset\Sigma,\qquad
\Pi_\zeta=\{x'=y=0,\ z\parallel\zeta\}\subset E.
$$
Here $C_\zeta$ is a weighted line and $\Pi_\zeta$ is a plane.

Let $\Phi_{\rm fib}$ be the graph closed on the individual fiber from $y\ne0$, and $\Phi_{\rm rel}$ the specialization of the universal graph. On degree-two cohomology I obtain
$$
\boxed{\displaystyle
\Phi_{\rm rel}(\alpha)=\Phi_{\rm fib}(\alpha)
  +\sum_{g(\zeta)=Q_2(\zeta)=0}
       (\alpha\cdot C_\zeta)[\Pi_\zeta].}
$$

Here is the multiplicity check. Near the generic point of $\Pi_\zeta$, put $x'=\xi,\ y'=\beta\ne0$, with $x\ne0$, and normalize one $z$-coordinate. Then
$$
y=T/\beta,\quad q=x\xi,\quad
H+A(x^bT/\beta+\beta\xi^b)=0.
$$
On the graph the remaining coordinate satisfies
$$
Tv=\beta\xi^b.
$$
Varying $Q_2$ transversely to the common-root condition makes $T,\xi$ independent local parameters. On the special fiber $T=\xi l$ with $l$ a unit at this generic point. Indeed $g'\ne0$, and
$$
\lambda g'-H_q Q_2'\ne0
$$
by quasismoothness of the endpoint cone: failure with $Q_2'\ne0$ would give a nonzero singular point with $x=0$ by choosing $Ax'^b=-g'/Q_2'$.

The graph equation therefore specializes to
$$
\xi(lv-\beta\xi^{b-1})=0.
$$
The first component is exactly the additional $C_\zeta\times\Pi_\zeta$, with multiplicity one. Where $x'\ne0,y=0$, the map extends to $P$ by $1/v=y/x'^b$. The other indeterminacies project into curves or points on $X$, so cannot affect this degree-two-to-degree-four action.

### This is visible at the smooth even witness

Take
$$
T=-q,\quad H=z_0^d+z_1^d,\quad A=1,\quad N=y^c+y'^c.
$$
Every root of $g$ is a common root. Put $v_{ij}=C_i-C_j$ and $e_{ij}=[\Pi_i]-[\Pi_j]$. The weighted lines meet pairwise at $P$ with intersection $1/c$, and their sum is the divisor of $x$. Therefore
$$
v_{ij}\in V,\qquad
v_{ij}C_i=-d/b,\qquad v_{ij}C_j=d/b.
$$
Consequently
$$
\Phi_{\rm rel}(v_{ij})-\Phi_{\rm fib}(v_{ij})
=-\frac db e_{ij}.
$$
This difference is nonzero. In fact each plane has square $d^2-3d+3$, and distinct planes in this collection meet along a line with excess intersection $2-d$, so
$$
e_{ij}^2=2b^2.
$$
Moreover $e_{ij}\cdot\tau e_{ij}=2$, since corresponding opposite planes meet transversely at one point and differently indexed opposite planes are disjoint. Thus $e_{ij}$ is not swap-negative.

In particular the individual-fiber graph does **not even land in the desired character summand** in this example, whereas the relative specialized graph does. This is not a counterexample to LiftMultiRef’s stated relative construction. It is a reason to retain its full-coefficient specialization step explicitly, before restricting to a family with fixed $G,M$.

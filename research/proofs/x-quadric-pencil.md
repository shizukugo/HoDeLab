# Moving split quadrics: a transverse pencil with every Hodge character determined

## 1. Result

Over $\mathbf C$ put $d\ge6$, $e=d-1$, and use coordinates $(x_0,x_1,x_2,u,v)$ on a five-space, with $B_0=\{u=v=0\}\subset\mathbf P^4$. Let $A,Q$ be general linear and quadratic forms, respectively. In
\[
 D_j=\frac{X^{j+1}-Y^{j+1}}{X-Y},\qquad X+Y=A,\quad XY=Q,
\]
$X,Y$ are **formal roots**, not prescribed linear forms on the five-space. Thus $D_0=1,D_1=A,D_j=AD_{j-1}-QD_{j-2}$. Write $G=D_{d-1}$, $R=QD_{d-2}$. Choose general $c\in\mathbf C^*$, $N$ of degree $e$ and $H$ of degree $d-3$. Consider the branch pencil
\[
 F_t=(tu+v)N+tvG-R+cu^d-(uQ+v^2 A-tv^3)H,\qquad
 F_\infty=uN+vG+v^3H.
\]
The choices below work also with $A,Q$ general in just $x_0,x_1,x_2$.

**Theorem.** The base is a smooth scheme-theoretic complete intersection. The complete singularity list for the branch is:

* $e^2$ nodes on $B_0$ at infinity;
* $2e(e-1)$ nodes on a smooth quadric at each of the $2d$ roots of $T(t)=(-1)^dt^{2d}+c$;
* one node at each of $5e^4-e^2-4de(e-1)$ further distinct parameters.

On the smooth cyclic fourfolds $X_t=\{z^d=F_t\}\subset\mathbf P^5$, the **entire persisting rational degree-four Hodge space** has dimension $d$ and basis the classes of the $d$ sheets
\[
 S_{t,b}:\quad W_t=tu+v=0,\qquad L_t=Q-tvA+t^2v^2=0,\qquad z=bu,\qquad b^d=T(t).
\]
The sum is $2h^2$, $h$ the hyperplane class. Every nontrivial complex character of the deck group occurs once, so every exact-order-$r$ rational part for $r\mid d$, $r>1$, has dimension $\varphi(r)$. The very general fibre has **no plane** and satisfies the rational Hodge conjecture in all degrees. Persistence refers to flat classes Hodge on a parameter neighbourhood, not to arbitrary additional classes at special points. No integral spanning assertion is made.

In particular for sextics the counts are $25$, twelve times $40$, and $2620$ singletons. The part invisible to both quotients of [VIII.6 §3](../proofs/viii-rigids.md) is two-dimensional; its nonzero rational markings have infinitesimal period rank **54** in full sextic equation space, not the split-plane value $32$. The conclusion is for this pencil geometry, not for all pencils with these node counts. The members with $2e(e-1)$ nodes are beyond the strict interpolation bounds in [IX.148a](../reviews/ix-polynomial-rank-ref.md). The proof replaces simultaneous diagonalization in [IX.148 §3](../proofs/ix-polynomial-pencil.md) by a vanishing argument on a finite cover; it also works for the small orders.

## 2. Restriction and general choices

On $W_t=0$ use $(x,u)$, with $v=-tu$ and $s=tv=-t^2u$. Put
\[
 L=L_t|_{W_t}=s^2-sA+Q,\qquad
 M=M_t=\sum_{j=0}^{d-2} D_j s^{d-2-j}+uH
\]
with restrictions understood. Multiplication by $s^2-sA+Q$ telescopes the sum without $uH$ to $s^d-sG+R$. Also $uQ+v^2A-tv^3=uL$ there. Hence
\[
 F_t|_{W_t}=T(t)u^d-LM. \tag{1}
\]
We use the degree-**two** expression in $t$ for $L_t$ in the ambient space and the term $t^4u^2$ in its restriction. They have different roles.

Write $A_0,Q_0$ for restrictions to $B_0$. We require $Q_0$ nonsingular and $A_0=Q_0=0$ transverse (two points $P$). Each $D_j$ factors as a possible single $A$ (for odd $j$) times factors $A^2-\kappa Q$, one for every inverse pair of nonidentity $(j+1)$st roots $\zeta\ne-1$, with $\kappa=2+\zeta+\zeta^{-1}$. This follows by pairing the factors $X-\zeta Y$. The nonzero $\kappa$ are distinct within one product; consecutive products share no factor. Choose all the resulting conics on $B_0$ for $G,R$ smooth. Thus both restrictions are reduced, smooth away from $P$ on their respective zero loci, and their common zeros are precisely $P$. At $P$ the full differential of $R$ vanishes, since $R=QD_{d-2}$ and both factors vanish.

In the chart $W_t=0$ write
\[
 L=Q_0(x)+u\ell_t(x)+a_tu^2,
 \qquad \deg_t\ell_t\le2,\quad a_t=t^4+O(t^3).
\]
If $Q_0=x^t Cx$ and $\ell_t$ is viewed as a column of coefficients, the Schur complement $a_t-\ell_t^t C^{-1}\ell_t/4$ has leading coefficient $1-A_0^t C^{-1} A_0/4$. Require this nonzero. All restrictions just made are simultaneous nonempty open conditions: for a nonsingular $Q_0$ choose a nontangent line and scale its equation away from finitely many scalars. The quadric $Y_t=\{W_t=L_t=0\}$ is then smooth for general $t$, always of rank at least three. Choose $c\ne0$ so the $2d$ simple roots of $T$ avoid its finitely many singular parameters. Choose $N$ nonvanishing at $P$ and cutting $G|_{B_0}=0$ transversely away from $P$. In particular the intersection $N=G=0$ on $B_0$ is disjoint from $R=0$.

## 3. Branch singularities and smoothness of the base

All further generality requirements on $(N,H)$ are simultaneous dense open conditions. We give the incidence checks because neglecting infinity or the rank drop of the variations of the two generators would not establish transversality of the pencil.

**On $B_0$.** At infinity the two normal derivatives are $N,G$, so there are exactly $e^2$ singular points there. They are nodes: the tangent-tangent block of the Hessian is zero and the mixed block is invertible by transversality. None is on the base. At finite $t$, the restriction to $B_0$ is $-R$; away from $P$ this is smooth at its zeros, and at $P$ the normal row is $(tN,N)$, nonzero. In particular no member is singular on a base point here.

**On $Y_t$ off $B_0$.** Now $u\ne0$. By (1) only roots of $T$ contribute branch points. There $Y_t$ is smooth. Put
\[
 J_t=(\partial_v F_t)|_{v=-tu},
\]
using $W_t$ as the normal coordinate, keeping $x,u$ fixed. The singular points on $Y_t$ are exactly $M=J_t=0$ there. On $Y_t$ with $u\ne0$, varying $H$ supplies free first jets of $M$ and varying $N$ independently supplies free first jets of $J_t$ after $H$ is fixed. Thus the intersection is transverse: at a fixed point two zero values and dependent differentials on a surface have codimension three. On $u=0$ common zeros of $L,M$ lie in $P$, where $J_t=N\ne0$. The intersection is therefore a reduced complete intersection of degrees $(2,e-1,e)$ in $\mathbf P^3$, with $2e(e-1)$ points. Locally $F_t=-LM+W_t\widetilde J_t$ with $\widetilde J_t|_{W_t}=J_t$, and these four factors are coordinates at the intersection. This gives nodes. At each, differentiating (1) at fixed $(x,u)$ gives $T'(t)u^d\ne0$; the motion of the point has zero contribution to the derivative of $F_t$ since it is critical. Thus none is in the base.

**Off the preceding loci.** For fixed finite $t$ the coefficients of the variations of $N,H$ are $W_t,-(uQ+v^2 A-tv^3)$, simultaneously zero only on $B_0\cup Y_t$. At infinity the coefficients are $u,v^3$, simultaneously zero only on $B_0$. A nonzero coefficient makes arbitrary two-jets available at a point. At two distinct points of this open, arbitrary first jets at both are available even if different coefficients are needed: prescribe independent first jets of each varying form, possible in degree at least three by multiplying a linear jet by the square of a separating linear form and homogenizing. The dimensions for a singular point and a worse-than-nodal singular point at a specified position are codimensions five and at least six, respectively. A pair of singular points costs ten. Varying the parameter and positions gives dimensions five and nine for the single and pair incidences before imposing these conditions. Hence there are at most finitely many such singularities in total (generic fibre dimension at most zero), all single nodes at distinct parameters, none at any of the finitely many prescribed parameters including infinity (only four position dimensions there).

**Base away from $B_0$.** The matrix of variations in $N,H$ for $(F_0,F_\infty)$ has determinant
\[
 \Delta=v^4+u^2 Q+uv^2 A.
\]
Off $\Delta=0$ both equations have independent arbitrary first jets, so a common zero with dependent differentials costs $2+3=5$ conditions against four position dimensions. On $\Delta=0$ off $B_0$ we have $u\ne0$ and $t=-v/u$ gives $W_t=0$, $\Delta=u^2 L_t$. A base point there is on $Y_t$ at a root of $T$. The differential of $F_t$ is nonzero there by the node calculation and annihilates the tangent space of $Y_t$. But $F_\infty|_{Y_t}$ has smooth zero locus on $u\ne0$ for general $N$ since the coefficient $u$ permits free first jets on this surface, and there are only finitely many such quadrics. Thus the two base gradients are independent there as well. This proves the scheme-theoretic assertion, and every node consequently has a simple critical value in a regular parameter frame.

Finally on $\mathbf P^4\times\mathbf P^1$ the five homogeneous spatial derivatives have bidegree $(e,1)$, with finite common locus. In local coordinates their ideal is the equation and its four affine spatial partials by Euler. The node Hessian and the nonzero parameter derivative give reduced intersections. Their total number is $5e^4$ by the product of the five divisor classes, as in [IX.148b §7](../reviews/ix-polynomial-flags-ref.md). Subtracting the two prescribed types gives the count in §1. Upstairs the only singularities lie over these nodes at $z=0$ and have local equation $z^d+\sum_{i=1}^4 y_i^2=0$.

## 4. Finite-cover period bounds without commuting meridians

We detail the input from [IX.148a §§4–5](../reviews/ix-polynomial-rank-ref.md). Identify classes with homology by duality and use deck **pushforward** on homology. Let $W$ be the primitive rational space of classes persisting of type $(2,2)$ on the universal cover of the smooth affine parameter open. Persistence on a neighbourhood suffices by analytic continuation of the Hodge equations. This space is stable under monodromy and deck transformations. Its monodromy is finite: it preserves the full lattice obtained by intersection with integral cohomology modulo torsion and the positive definite real form given by primitive Hodge–Riemann. Pass to a connected finite cover trivializing it, also adjoining $T^{1/d}$, and compactify to a smooth projective curve. We can work throughout with individual flat vectors on this cover. No claim that their continuations around distinct punctures commute is needed.

Take any $1\le q\le d-1$, $j=d-q$, $\alpha=q/d$, and $w\in W_{\mathbf C}$ of character $\zeta_d^j$. Write $m=3d-5-j=2e-3+q$. On the cover form the **unscaled** functional on degree-$m$ forms in the five spatial variables
\[
 B(t)(P)=\int_{w(t)}\operatorname{Res}
 \frac{z^{j-1}P\,\Omega}{(z^d-F_t)^3}. \tag{2}
\]
We write $fB$ for contraction, $(fB)(P)=B(fP)$. On every smooth fibre this functional determines $w$ injectively and is killed by the spatial first partials of $F_t$. Indeed by [Deligne, *Théorie de Hodge III*, §9.2](https://www.numdam.org/articles/10.1007/BF02685881/), the triple poles modulo lower ones test primitive $(2,2)$, double poles lie in $F^3$, and Jacobian numerators reduce to lower poles. Hodge duality and deck averaging leave exactly the numerator exponent $j-1$ since the volume contributes one to the weight and $z^{d-1}$ is Jacobian.

The local facts we need in a regular pencil frame are these:

1. At a nodal value $a$, the functional is a sum of a holomorphic term and $(t-a)^{-\alpha}$ times a holomorphic term whose constant coefficient is a combination of evaluations at the nodes. These statements apply on every sector and to every continuation.
2. At a singleton node the second term can be omitted for these persisting vectors.

Indeed in disjoint Morse balls the smoothing has form $z^d+\sum y_i^2=\rho(t)$ with $\rho$ a local uniformizer. The vanishing groups are independent nondegenerate $A_{d-1}$ lattices up to intersection sign, one line per nontrivial character in each; the local action is deck on these and identity on the exterior orthogonal. Equivalently the matching spheres between consecutive roots of $z^d=\rho$ give the reduced permutation representation, the four quadratic coordinates changing by $-1$ with orientation preserved. The exterior part has regular periods using tubes outside the balls, by the relative pairing with the local groups. For the local part the simple-pole constant-density thimble difference is proportional to
\[
 (1-\zeta_d^j)\rho^{1+j/d}\int_0^1 a^{j-1}(1-a^d)\,da,
\]
with nonzero coefficient. Scaling the analytic density gives integral additional powers since the odd quadratic-coordinate terms cancel. Differentiating in the level with the density frozen once and twice gives the nonzero leading coefficients for double and triple poles, respectively of powers $j/d$ and $j/d-1=-\alpha$, times node evaluation and a nonzero Jacobian. See [IX.148a §§4–5](../reviews/ix-polynomial-rank-ref.md) for the local topology and convergence. For a singleton, the projection onto the local line is the meridian minus identity divided by $\zeta_d^j-1$, hence preserves $W_{\mathbf C}$ on this character. A nonzero vector in that line cannot persist: a double pole with spatial numerator of degree $2d-5-j\ge d-4$ nonzero at the node gives a nonzero period near it. This proves both facts. More generally the same exclusion works if evaluations on a remaining nodal set are independent in degree $d-4$, by the same double-pole test in all characters.

At a finite root of $T$, both $W_t$ and $L_t$ vanish at every node. Thus $W_t B$ and $L_t B$ are bounded there, since killing the leading coefficient gains a full power and $0<\alpha<1$. They have no other finite poles. At infinity use $\tau=1/t$ and $z=t^{1/d}Z$ on a sector. The factor in (2) is $t^{j/d-3}=t^{-2-\alpha}$ including the volume. In the regular frame $F_\infty+\tau F_0$ the worst growth is $O(\tau^{-\alpha})$ and its leading coefficient is supported on $B_0$. Consequently
\[
 B=O(t^{-2}),\qquad v^2 B=o(t^{-2}). \tag{3}
\]
It follows that $W_t B\to0$ and **also** $L_t B\to0$, the latter because its quadratic leading coefficient is $v^2$. Each scalar component extends across the compactifying points by boundedness and is constant on the compact cover. Hence
\[
                       W_t B=L_t B=0. \tag{4}
\]
Replacing infinity by a smooth parameter without transforming the support data would lose the second estimate in (3).

## 5. A degree gain and the exact period line

By (4) we may evaluate in the ring of $(x,u)$, substituting $v=-tu$. For $0\le i\le m$ let $B_i(P)=B(u^iP(x))$ with $\deg P=m-i$. Using $u^i=(-v/t)^i$ in this quotient and (3) gives $B_i=O(t^{-2-i})$. The restricted quadric gives the recurrences
\[
 Q_0 B_i+\ell_t B_{i+1}+a_t B_{i+2}=0\qquad (0\le i\le m-2).
\]
Since $\deg_t\ell_t\le2$ and $a_t\sim t^4$, induction gives
\[
                    B_i=O(t^{-1-2i})\qquad (0\le i\le m).
\]
Indeed the initial bounds suffice for $i=0,1$, and the two terms before division are both $O(t^{-1-2i})$. Now $T^\alpha B_i$ has no finite pole by §4 and is $O(t^{2q-1-2i})$ at infinity. For $i\ge q$ it vanishes there and hence identically by compactness. Equivalently
\[
                              u^q B=0. \tag{5}
\]
This is the second use of compactness; the estimate $O(t^{-2-i})$ alone does not suffice in general.

The normal derivative gives $J_t B=0$. Differentiating (1) in the three $x$ directions, with (4), gives $(\partial_{x_i}L)MB=0$. For general $t$ the three partials and $L$ generate an ideal whose quotient is $\mathbf C[u]/(u^2)$: eliminate $x$ using $C$ invertible, then use the nonzero Schur complement. But $MB$ has degree $m-(e-1)=e-2+q>1$, so $MB=0$. This extends over every smooth parameter by analyticity, including where $Y_t$ is a cone.

Thus (2) factors through the top degree of
\[
 \mathcal A_{t,q}=\mathbf C[x_0,x_1,x_2,u]/(L,M,J_t,u^q). \tag{6}
\]
This really is an Artinian complete intersection. A common projective zero would have $u=0$, $Q_0=0$, then $M=D_{d-2}=A_0^{d-2}=0$ modulo $Q_0$, hence lie in $P$, where $J_t=N\ne0$. The socle degree is $2+(e-1)+e+q-4=m$. Its dimension there is one, by the Koszul Hilbert series, so injectivity in §4 proves **at most one** persisting dimension in each nontrivial character. For a nonzero vector the full annihilator in the spatial ring is precisely the lifted ideal of (6) together with $W_t$, by perfect socle pairing.

This upper bound only uses the restriction (1), the displayed general-position and complete-intersection conditions, simple nodal smoothings, nodal support on $Y_t$ at the roots of $T$ and on $B_0$ at infinity, and the exclusion of local Hodge projections elsewhere. In particular one can replace the singleton condition by the degree-$(d-4)$ interpolation hypothesis of §4. It is not a consequence of an upper bound on the number of nodes alone.

## 6. Sheets, nonplane periods and Hodge classes

Equation (1) gives the stated sheets. On the root cover of the smooth locus they form flat families: in the moving linear three-space cut out by $W_t=0,z=bu$ the remaining equation is a quadric with fixed nonsingular $x$-part. The classes are flat also through a cone fibre: the relative cycle in the smooth total family restricts to the fibre cycle with multiplicity one by proper intersection with the parameter divisor (at its generic point the quadric is smooth and the family submersive). Equivalently pull back its cohomology class locally over a disc; the restrictions correspond under smooth parallel transport. The sum is the complete intersection on $X_t$ of $W_t,L_t$, with multiplicity one on every sheet, hence $2h^2$.

On a general smooth fibre distinct sheets intersect cleanly exactly along the smooth conic $C_0=\{u=v=z=Q_0=0\}$. Indeed the sum of their ideals cuts out this reduced conic, so the tangent intersection is its tangent bundle. The [excess line formula](https://stacks.math.columbia.edu/tag/0FV9) gives intersection number
\[
 \deg_{C_0}\big(c_1(TX_t)-c_1(TS_{t,b})-c_1(TS_{t,b'})+c_1(TC_0)\big)
 =2\big((6-d)-2-2+1\big)=2(3-d).
\]
The row sum is four by $2h^2$, so the diagonal is $4-2(d-1)(3-d)$, and the Gram matrix on the augmentation space has eigenvalue $2(d-1)(d-2)$. Thus every character occurs, and the classes are independent. The invariant space of $H^4$ is $\mathbf Qh^2$: pull-push for the finite quotient to $\mathbf P^4$ is the sum of deck graphs (on the dense étale locus with multiplicity one, and no additional top-dimensional components since the maps are finite). Together with §5 this proves the asserted basis. In a regular frame all $2d+1$ special meridians act nontrivially on every nontrivial character: at a finite root the sheets rotate by a generator, and at infinity the coefficient for $Z$ satisfies $(b/t^{1/d})^d=T(t)/t$ with pole order $2d-1$, coprime to $d$.

For $q=1$ the period line is particularly transparent: in the spatial ring its quotient is
\[
             \mathbf C[x_0,x_1,x_2]/(Q_0,A_0^{d-2},N|_{B_0}). \tag{7}
\]
Indeed $J_t|_{B_0}=N+tG-\partial_v R$ there, and the last two terms are in $(Q_0,A_0^{d-2})$. This socle functional has exactly two independent linear annihilators in the five variables, $u,v$, so its minimal vector support has dimension **three**, not two. This distinguishes it even though the support is a fixed projective plane.

For comparison any plane on $X_t$ projects isomorphically from the external vertex to a plane downstairs, with graph equation $z=\ell$. One cannot have $\ell=0$: a smooth branch threefold contains no plane since the two normal polars would have a common zero. The orbit of this plane has sum $h^2$, off-diagonal pairing $2-d$ by clean excess on the common line (the tangent Chern coefficients are $6-d,3,3,2$), hence nonzero Fourier projections in every character. Its $j=d-1$ triple-pole functional is supported on the two-space under $\ell=0$. In fact the three linear graph equations annihilate the full triple-pole functional by differentiating double-pole periods along equations containing the plane: products of degree-$(d-1)$ cofactors and degree-$(2d-6)$ numerators span degree $3d-7$. After testing $z^{d-2}P$, the extra factor $\ell$ may therefore be replaced by $z$, giving zero by the Jacobian generator $z^{d-1}$. This proves the support assertion, also used in [IX.148b §4](../reviews/ix-polynomial-flags-ref.md).

On a countable atlas of simply connected charts there are countably many rational flat markings; each has discrete Hodge locus unless it persists. At a very general parameter all rational Hodge classes thus persist. A plane there contradicts (7) by its nonzero $j=d-1$ projection. The basis already proved supplies all rational middle Hodge classes there, and weak and hard Lefschetz give the remaining degrees. This is a statement about the individual fourfold, not its powers or arbitrary Hodge jumps.

## 7. Sextic rank and a geometric incidence

Let $d=6$ and fix a smooth fibre. For a nonzero rational persisting vector of exact order six, both conjugate components are nonzero. Put $U=\mathcal A_{t,5}$ and $V=\mathcal A_{t,1}=U/(u)$. Their socle degrees are $12,8$. Multiplication by $u^4$ embeds $V$ into $U$ shifted by four since $u$ is regular modulo $(L,M,J_t)$ by §5. By (6) the two components of the triple-pole functional on degree twelve are therefore nonzero multiples of a trace on $U$ and that trace after multiplication by $u^4$ on $V$. For the full sextic infinitesimal period test one evaluates on products of degree-six polynomials, by differentiating the double-pole equations as in [VIII.6 §3](../proofs/viii-rigids.md) and [IX.147 §7](../proofs/ix-nodal-cyclic.md). On inputs $\sum z^i p_i,\sum z^i q_i$ restrict spatial variables to $W_t=0$. The form is
\[
 \operatorname{tr}_U\left(c_0p_0 q_0+c_4 u^4\sum_{i+j=4}p_iq_j\right),\qquad c_0c_4\ne0,
\]
since higher exponents are Jacobian. These polynomial inputs surject onto the indicated quotient pieces; coordinate-change directions are already in the kernel. Completing the square in indices $0,4$ by adding $(c_4/c_0)u^4p_4$ to $p_0$ and similarly for the other input uses $u^8=0$. Perfect pairing then gives rank
\[
 \dim U_6+2\dim V_3+\dim V_4
 =(84-35-10-8+1)+2(10-3)+(15-6-1)=54.
\]
Here $U$ has defining degrees $(2,4,5,5)$ in four variables, $V$ degrees $(2,4,5)$ in three. The rank on cyclic variations alone is $32$.

For comparison, at a general smooth parameter there is an actual Hodge family of codimension **96** in full sextic equation space through this example. Choose a hyperplane $\mathbf P^4\subset\mathbf P^5$, a quadric threefold in it, six ordered distinct hyperplane sections of that threefold, and a nonzero scale. Require the sextic restriction to the threefold to be their product times the scale. The given data are $W_t=0$, the quadric $L_t=0$ independent of $z$ (a rank-four cone), and the six sections $z=bu$. Work in the open of integral quadrics with smooth section surfaces and smooth ambient sextic. The scale is taken in local frames. There are $5+14+24+1$ parameters and $\binom{10}{4}-\binom84=140$ independent restriction conditions, by the hypersurface sequence in the hyperplane. This is a smooth incidence with the indicated dimension difference.

Its projection has injective differential here. Each smooth section surface in a smooth sextic is infinitesimally rigid: the normal sequence maps $\mathcal O(1)^2\oplus\mathcal O(2)$ to $\mathcal O(6)$ by forms of degrees $5,5,4$ with no common zero on the surface by smoothness. They are a regular sequence in its Cohen–Macaulay homogeneous quadric ring, and no Koszul syzygy has degree six; global sections in these degrees are the homogeneous pieces. Thus a tangent vector with sextic fixed fixes each surface. Its span is its section three-space, and any two such spaces span the chosen four-space, recovering all these linear spaces also infinitesimally. The quadric is determined up to scale: another quadric form containing the sections restricts on the integral threefold to a degree-two section vanishing on six distinct hyperplane divisors, necessarily zero (intersect with two general hyperplanes to compare degrees). This also applies to first-order variations with the surfaces fixed. The product scale is then fixed. The local image therefore supplies a smooth germ of codimension $140-44=96$ carrying the transported combination of surfaces. This gives an upper bound on actual Hodge-locus codimension, not a claim that the germ is an entire component or that the infinitesimal rank is attained by a reduced branch.

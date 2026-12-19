# Beyond the critical cut: lines and lower-dimensional images

RationalStein. The focal bound and explicit quadric example are separate from the proposed complete classification in §2. The classification requires further independent review; it is not used to infer algebraicity.

**The focal bound generalizes to complete intersections. For sextic defect $\delta=6$ I obtain a classification of the covered hypersurface case:** apart from cones and rational varieties, it is either an affine-line fibration over a weighted fivefold or an affine-quadric fibration over a weighted Calabi–Yau fourfold. The second possibility genuinely occurs and carries the full fourfold Hodge problem.

### 1. Complete-intersection focal bound

Let $Y^\delta\subset\mathbf P^{\delta+t}$ be the general section in the question. Then $\sigma=\dim\operatorname{Sing}Y\le\delta-5$. On a general covering line $L$, let $c$ be the degree of the common divisor of the maximal minors of the normal derivative matrix. Equivalently it is the length of the torsion cokernel of
$$
\mathcal O_L(1)^{\delta+t-1}\longrightarrow\bigoplus_i\mathcal O_L(e_i).
$$
The kernel is a subbundle of rank $\delta-1$, degree $c-1$, by taking the locally free image on the smooth curve. The residual Plücker Gauss degree is $e=\delta-c$.

As in M55, a generically étale marking of each distinct singular intersection point $p_j$ gives a traced locus $T_j$. The characteristic determinant gives the stronger simultaneous inequality
$$
c-1\ge\sum_j(\delta-1-\dim T_j).
$$
In particular the line meets the singular locus, $e\le\dim T_j\le\delta-5$, and **$c\ge5$**. The argument requires neither smoothness of the Fano scheme nor transversality of the intersections. For $\delta=6$ the line meets exactly one singular point and its residual Gauss degree is at most one.

### 2. Septic sixfold classification

Let $Y=(F=0)\subset\mathbf P^7$, $\deg F=7$, $\dim\operatorname{Sing}Y\le1$. Suppose it is covered. If a fixed singular point serves as the marked point, $Y$ is a cone. Otherwise the marked points trace an integral curve $T$. If $D_p^2F=0$ for some nonzero direction $p$, then either it is a cone or projection from $p$ is birational to $\mathbf P^6$. Below exclude these alternatives.

Write $U=\langle T\rangle$ for its vector span, with coordinates $y$, and $x$ complementary. I get precisely the following necessary forms:

* **Line case:** $\dim U=2$,
  $$
F=G(x,A(x)y_0+B(x)y_1),
$$
  where $A,B$ are coprime of equal positive degree. This is birational to an affine-line fibration over $G(x,z)=0$ in $\mathbf P(1^6,b)$, $b=1+\deg A$. Only $b=2,3$ need remain, since $b\ge4$ makes $G$ linear in $z$.
* **Conic case:** $\dim U=3$,
  $$
F=G(x,Q(y)),\qquad Q\text{ a nonsingular ternary quadratic}.
$$
  The traced curve is the smooth conic in $\mathbf P(U)$; the base is a quasismooth weighted septic $Z\subset\mathbf P(1^5,2)$.

Here is the proof. After a finite parameter cover choose an integral swept component $D(p)$ for lines through $p$. It has dimension at least five by incidence dimension, and cannot have dimension six without a cone. It is a cone divisor. The homogeneous affine cone ring of $Y$ is factorial at the vertex by [SGA 2, XI, Corollary 3.14](https://jcreinhold.github.io/sga/ii/11-application-to-the-picard-group.html), since it is a complete intersection regular in codimensions through three. Graded Nakayama makes the homogeneous prime principal globally. Thus $D(p)=V(F,Q_p)$, and
$$
D_pF=Q_p A_p,\qquad D_p Q_p=0,
$$
where $Q_p$ is irreducible, varies nontrivially, and has constant degree $q\le6$. The second identity follows from the cone property and degree.

The unique gradient basepoint and Gauss degree bound imply $\nabla F(z+tp)$ is affine in $t$ on $D(p)$. Consequently $Q_p^2\mid D_p^2F$: both this polynomial and its gradient vanish on $D(p)$, and their degrees are below seven. Hence $q\le2$. The same degree argument extends the affine-gradient identity to the whole ambient $V(Q_p)$.

If all $Q_p$ are independent of $U$, the pure $y$-part of $F$ is zero by divisibility of every directional derivative. Its term linear in $x$ is also zero: immediately for $q=2$; for $q=1$ write this term $F_1$, so $D_pF_1=Q_p(x)H_p(y)$. Commuting $D_r,D_p$ for general $p,r$ with independent $Q_p,Q_r$ forces $D_rH_p=0$. Thus $\mathbf P(U)\subset\operatorname{Sing}Y$, giving $\dim U=2$. For general $x$ some $Q_p(x)=0$, so $F(x,y)$ is invariant under translation by that direction. Over $\mathbf C(x)$ it is univariate in a linear form in $y$; normalize its coefficients to coprime homogeneous $A,B$ and use Gauss's lemma to obtain the line case.

Otherwise $B_{p,r}=D_pQ_r\ne0$ for general $p,r$. Restrict $D_rF=Q_rA_r$ to $z+tp$ on $V(Q_p)$. Its degree is at most one; its first factor is nonconstant by degree. Therefore
$$
D_p^2Q_r=0,\qquad Q_p\mid D_pA_r.
$$
In this case the Gauss degree is one and $A_p$ is nonzero generically on $Q_p$. Varying a line $z+tp$ inside its ruling and taking the quadratic coefficient in $\nabla F(z+tp)\cdot(\dot z+t\dot p)=0$ gives $D_{\dot p}Q_p=0$. In particular $U$ cannot have dimension two.

I claim $B_{p,r},B_{r,p}$ are proportional over $\mathbf C$. For $q=1$ they are constants. For $q=2$, write $D_pA_s=Q_p L_{p,s}$ with $L$ linear. Commuting two derivatives and differentiating once more in $p$ gives
$$
B_{r,p}D_pL_{p,s}=2B_{p,r}D_pL_{r,s}.
$$
This proves proportionality unless $D_pL_{p,s}$ vanishes identically for general parameters. Then all $L_{r,s}$ are independent of $U$, and the original commutation gives $B_{r,p}L_{p,s}=B_{p,r}L_{r,s}$. Some $L\ne0$, since otherwise $D_p^2F=0$. If the $B$'s have nonzero $y$-parts, the equality forces proportionality of the linear forms. If all are horizontal, $Q_p$ has $y$-degree at most one and $A_s$ at most two, forcing $\mathbf P(U)\subset\operatorname{Sing}Y$, impossible.

Now commuting the derivatives of $F$ modulo $Q_p$ shows $A_r/A_s$ is constant on $V(Q_p)$ for general $r,s$. This constant is independent of $p$: a general line $z+tp$ there meets every other general $V(Q_{p'})$ since its restriction is linear nonconstant, and $A_r,A_s$ remain constant on the line. Thus all $A_p$ are proportional globally.

Normalize $D_pF=A Q_p$. Now $Q_p$ depends linearly on $p\in U$. Also $D_pA=LQ_p$ for a common polynomial $L$: for general $z$ the two linear forms in $p$ on $T$ have the same degree, and the second vanishes at every zero of the first. The zero divisor of $Q_p(z)$ is generically reduced by separability of the reduced incidence $Q_p(z)=0$ over $z$. Hence they are proportional; remove denominators using the gcd-one family of $Q_p$'s. Commutation now makes the $Q_p$'s the directional derivatives of a common homogeneous polynomial $H$ of degree $q+1$. Iterating $d_yA=L\,d_yH$ (the gradients have gcd one) gives $F=G(x,H)$.

If $q=2$, the degree forces $F=G_7(x)+G_4(x)H+G_1(x)H^2$. Then $V(H|_U)\subset\mathbf P(U)$ is singular on $Y$, forcing $\dim U=3$ and $H|_U\ne0$. But $D_p^2H=0$ for $p\in T$ implies this plane cubic is singular along the nondegenerate curve $T$, impossible (a repeated plane cubic component must be a line). Thus $q=1$. The same singular-locus argument forces $\dim U=3$ and $H|_U$ a nonsingular quadratic containing $T$. Complete the square and absorb the horizontal term into $G$. This proves the classification.

### 3. The conic obstruction is real

For **every** quasismooth septic $Z=(G=0)\subset\mathbf P(1^5,2)$ with smooth $G(x,0)$, take the conic construction above. Differentiation shows the singular locus is exactly $x=0,\ Q(y)=0$. Conversely quasismoothness in the classified case follows because any nonzero singular weighted-cone point would produce a singular locus of dimension at least two upstairs. Each general $y$ admits an isotropic $p\perp y$, yielding a covering line preserving $Q$. There is no cone direction, for instance for
$$
G=\sum_{i=0}^4x_i^7+x_0z^3.
$$

The morphism $Y_{\rm reg}\to Z,\ [x,y]\mapsto[x,Q(y)]$ restricts on a general fourfold linear section to a finite degree-two map. Hence **every rational Hodge class of $Z$ is inherited**, and an algebraic representative upstairs pushes down to twice its class. Conversely on a chart with $x_0y_0\ne0$, split $Q=y_0y_1+y_2^2$; the chart is a product over an open of $Z$ with $\mathbf G_m\times\mathbf A^1$. Weight four comes from the base, and the complementary divisor contributes only algebraic classes in degree four by support duality and Lefschetz $(1,1)$. Thus this exceptional geometry retains a genuine weighted CY fourfold problem, not merely a failure of the focal estimate.

For higher $\delta$, the same noncone phenomenon occurs with five $x$'s, $\delta-3$ vertical variables, and $F=G(x,Q(y))$ of degree $\delta+1$. The singular locus has dimension $\delta-5$, and lines preserve the quadric value. More generally a smooth degree-$a$ vertical form works for $2\le a\le\delta-4$ whenever $G$ is quasismooth: imposing constancy along a direction gives $a$ homogeneous equations in $\mathbf P^{\delta-4}$, hence a solution. The fourfold base has canonical weight $\delta-4-a$. The focal bound alone therefore cannot reduce higher dimensions to cones or rational fibrations over a base of dimension below four.

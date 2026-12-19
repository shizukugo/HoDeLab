# IX.121 · Independent control of the genus-two period block in the quartic inverse construction

## 1. Linear variation at one fixed boundary

Use [IX.115](ix-quartic-inverse.md) and write $B=b_4$, $T=T_0+xA_2$. All six coefficients of the plane quadratic $A_2$ are free extension parameters. Fix the separating-fibre coordinate $t=x(w-T)/(z(w-T)-B)$, the marked components and their differential ratio. Consider the symmetric first period derivative on $H^0(K_{C_2})\oplus H^0(K_{C_4})$ at $t=0$; this is a first derivative **along the individual pencil**. We describe how that derivative varies with the extension. No generic endomorphism is assumed.

Write a difference of the extension quadratics as
\[
             U=a z^2+z L_1(x,y)+L_2(x,y),\qquad p(r)=U(0,1,r).
\]
The period derivative depends affinely on $A_2$. Its off-diagonal block is fixed and nonzero, of rank one. The changes of its diagonal blocks are exactly the hyperelliptic period derivatives represented by the following binary sextic and decic variations (use the respective branch polynomials in IX.115):
\[
 \boxed{\quad 2 T_0(r)\,r p(r),\qquad
       4B\big(V L_1-2aW-4B L_2\big).\quad}                           \tag{1}
\]
In particular **the whole three-dimensional first period derivative of the genus-two component can be prescribed**, with three remaining free coefficients. This assertion is about the linear map of extension data to jets. The construction guarantees smooth Picard-one K3 surfaces for very general data, not for every special prescribed derivative.

Here are details at the node, where it would not suffice simply to differentiate an eliminated singular plane equation. Put $h=w-T$ and take the chart $y=1$ with $s=x/y$, $r=z/y$. On the genus-two side away from the base and node we have $s=tr+O(t^2)$, by $s=tr-tB/h$. The first-order change of the branch polynomial is $2T_0 r p$. On the other side $h=-t B/s+O(t^2)$, so $N=h(2T+h)$ gives a difference of first-order **equations** $2B U$ added to $N$ on the left. The resulting quadratic in $r$ has coefficients varying by $2aB,2B L_1,2B L_2$. Taking the derivative of $V^2-8BW$ gives (1).

For justification of these component deformation calculations use their pointed open charts. At $Q$ the two local coordinates $s,h$ are independent, since the residual intersection with the line is simple. Writing $r$ as an analytic function of them, the equation is $s h=t(rh-B)$. At the direction of the line component on the blowup use $s=h v$: $v=t(r/h-B/h^2)$ with the right side regular after substitution. Thus along this branch $s'=r$ extends. The comparison with the double-cover curve in $r,w$ is regular there ($Q$ unramified). At the other direction use $h=s v$: $v=t((r/s)v-B/s^2)$ and $h'=-B/s$ extends. At other points of the quartic component away from the node use its proper plane model: on a direction not on the line, the equation $(x-tz)h=-tB$ solves for $h$ to first order with that same quotient. This also gives a regular comparison on the radial blowup at the other tangent directions over $P$ by dividing $h$ by the fourth radial power: if the direction is $s\ne0$ and the radius is $u$, $H=h/u^4$, then $(us-t)H=-tB(s)$, and on the central strict curve $B(s)/u$ is regular by $2B+uV+u^2 W=0$. More explicitly $(H-B)/u$ is regular in the surface chart and the pencil equation is $sH=t(H-B)/u$. Remaining simple base blowups do not change the pointed curve germ: a transverse parameter and a coordinate on the member give the usual chart of the resolved pencil. On the genus-two component away from $Q,P$, $s'=r$ holds wherever $h\ne0$, including at the conjugate point over $Q$. At the point opposite $P$ use $z=1$ instead: $x=t(1-B/h)$ has derivative one on the line, giving the homogenized same variation.

At the separating node use $x=us,y=u,z=1$, $H=h/u^4$, $K=(H-B(s,1))/u$. Here $H_u(0,0)=K(0,0)=v/2\ne0$ with $v=V(0,1)$, and $t=sH/K$. The local coordinates $s,H/K$ give exactly a plumbing product. Along the line component $H/K=u$ since $B(0,1)=0$. Along the other component $s$ is the direction coordinate. Hence the smoothing parameter and both component coordinates at the node are independent of $A_2$. In calculating the **difference** of two first deformations, the common smoothing cancels. The comparison on the punctured line component keeps its coordinate $u$ at the node, and on the other it keeps $s$. More explicitly, on the line component holding $H/K$ fixed gives $\dot u=0$ there for the plumbing lift since $H/K=u+B/K$ and $B$ has a double zero. On the other component hold $s$ fixed and differentiate $2B+uV+u^2W=(2T+u^4H)H$. The possibly polar term of the first equation is $2TB/(us)$ on the left; its difference is exactly $2UB$, regular even at the node. The derivative with respect to $u$ of the unperturbed left side is a unit there. These lifts thus give the same difference cocycles as the two regular curve deformations in (1), without an extra variation supported at the node. This proves the assertions about the diagonal blocks by infinitesimal Torelli pairing; the cross block is the fixed product of evaluations by [IX.102a (7a)](../reviews/ix-six-nonplane-ref.md).

## 2. Surjectivity and a full six-parameter example

For a squarefree binary form $f$ of degree $2g+2$ the hyperelliptic period derivative detects the variation modulo linear changes of its two coordinates and scaling. Indeed the quotient by these changes is the tangent to the moving branch configuration; a trivial deformation of the curve gives a trivial branch deformation by the canonical hyperelliptic quotient. Equivalently, by duality the products of canonical differentials span the whole invariant quadratic part, since products of binary forms of degree $g-1$ span degree $2g-2$. In an affine coordinate the trivial variations are
\[
                    H f'+(c-(2g+2)h_2 r)f,
                 \qquad H=h_0+h_1 r+h_2 r^2.                      \tag{2}
\]
This follows by differentiating fractional linear changes with their homogenizing factor.

Apply (2) to $f=T_0^2+v r$. If $2 T_0 r p$ is trivial, reduction modulo $T_0$ gives $H+(c-6h_2r)r=0$ because a quadratic divisible by the cubic is zero. Thus $h_2=0$ and $H=-cr$. The equation becomes $2 r p=c(T_0-2rT_0')$. The constant term forces $c=0$ and then $p=0$. This proves the claimed isomorphism on the three restrictions, without assuming genericity of $T_0$.

In the remaining kernel $U=x(\alpha z+\ell_1(x,y))$. The second block varies through the three forms spanned by $xBV$ and $x B^2$ times a binary linear form. For a nonempty Zariski open of boundary data all three directions are independent in the branch quotient (2). Indeed take
\[
       T_0=r^3+1,\quad B=s^2(s^2-1),\quad V=1,\quad W=s^6.
\]
Use homogenizations of the indicated degrees. The two branch polynomials $(r^3+1)^2+r$ and $1-8s^8(s^2-1)$ are squarefree: modulo three the first has derivative one, the second derivative $s^7(s^2+1)$ has no common root with the polynomial. There is no branch root at infinity for either polynomial. The three remaining variations have different initial orders $3,5,6$ at zero. Any trivial variation of the decic vanishing at least twice there has $c=h_2=0$ by (2), so vanishes to order at least seven. This proves independence and hence full rank six of the combined period-derivative map for these data and on an open. The example satisfies all the inverse boundary hypotheses.

## 3. Application to a prescribed action

For a specified rational self-adjoint action on the limiting Jacobian, its first-order preservation imposes **affine linear** equations on these six coefficients: the mixed terms between its different eigenspaces must vanish. This follows from the graph description of the period derivative in [IX.113 §2](ix-trigonal-tangents.md). In the three-copy setting of IX.115, for an action through the multiplicity space, the fixed node evaluation is an obstruction *prior* to choosing any coefficients. If it is compatible, specifying the first diagonal block and the fixed cross block determines at most one balanced full derivative. Indeed the difference would annihilate all pairs with first argument in the first copy; applying the action moves that copy to a spanning collection because the nonzero first multiplicity vector is cyclic over the cubic field. Thus for the full-rank open, at most three parameters can preserve a given such action to first order. This is a necessary first-order test, not a claim that the chosen isogeny decomposition occurs on that open or that a derivative satisfying it integrates.

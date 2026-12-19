# Two unequally weighted quadrics: the reduced Hodge germ and its nonreduced divisor

## 1. Result

Fix a smooth affine fourfold of the [moving split-quadric pencil](../proofs/x-quadric-pencil.md), with general data as there. For sextics take also $H(P)\ne0$ at the two points $P$ of $Q_0=A_0=0$, as in the [geometry review, §4](x-quadric-geometry-ref.md). Choose distinct sheets $S_1,S_2$ and nonzero rational weights $a_1,a_2$ with $a_1\ne a_2$. Work locally in the **full affine equation space**, transporting the markings, and put $w=a_1[S_1]+a_2[S_2]$. Adding a multiple of the square of the hyperplane class does not matter.

**Conclusion.** For every $d\ge6$ the reduced Hodge germ of $w$ is exactly the smooth joint Hodge germ of $[S_1],[S_2]$. It is the incidence of equations admitting a presentation
\[
                   WJ+LM+H_1H_2 B,                                      \tag{1}
\]
with moving factors of degrees $1,d-1,2,d-2,1,1,d-2$ respectively. The tangent rank for $w$ at the pencil point is **five less** than the joint codimension; for sextics these numbers are **54 and 59**. In particular the single-marking period scheme is nonreduced there, with no additional smaller reduced branches. For sextics its nonreduced support on the joint germ is a single irreducible divisor, with generic local ideal $(x^2,sx)$ after eliminating 58 smooth equations (§7).

The quadratic obstruction alone does **not** prove this for the pencil sextic: it leaves exactly one projective normal direction. Two cubic tests, with the quadratic correction eliminated by other period equations, exclude that direction. The proof applies at conical sheets as well. It uses no assertion about the absence of other Hodge classes at special parameters.

## 2. Quotients, joint smoothness and the rank gap

At the central equation $F$ take $H_i=z-b_i u$, with $b_i$ distinct, $f=\prod_{i=1}^d H_i=H_1H_2B$, and $W,L,J,M$ spatial, so $F=WJ+LM+f$. Use the sign of $J$ appropriate to the equation upstairs. Denote the six-variable polynomial ring by $S$. For a nearby presentation (1), not necessarily cyclic, write
\[
 A=S/(W,L,J,M),\qquad U_i=A/(H_i,H_jB),\qquad V=A/(H_1,H_2),\qquad \{i,j\}=\{1,2\}.
\]
Write $I_i$ for the inverse image of the ideal defining $U_i$ in $S$. At the centre put $A_* = S_{\rm spatial}/(W,L,J,M)$. Then $A=A_*[z]$, $U_i\simeq U=A_* /(u^{d-1})$, $V=A_* /(u)$, and $u$ is regular on $A_*$ by [the pencil proof, §5](../proofs/x-quadric-pencil.md). The required complete intersections persist on an open neighbourhood. In particular $H_1,H_2$ are regular on $A$ in either order, $H_jB$ is regular on $A/(H_i)$, and $U_i,V$ are Artinian Gorenstein of socle degrees $3d-6,2d-4$ respectively.

Let $\Lambda_{p,i}(N)$ mean the integral on the transported sheet of the residue of $N\Omega/F^p$, $\deg N=pd-6$, at the equation under discussion; put $\Lambda_p^w=\sum_{i=1,2}a_i\Lambda_{p,i}$. A subscript indicating the base equation will be added as needed. Differentiation in the equation direction $D$ gives $-p\Lambda_{p+1,i}(DN)$ for fixed numerator. Double-pole tests for all $Q\in S_{2d-6}$ cut out the marked Hodge locus for these real markings, by the residue filtration; see the [period review, §2](x-quadric-period-ref.md). Simple poles are included by multiplying their numerators by the varying equation.

On a presentation (1), $\Lambda_{3,i}$ is a nonzero socle trace on $U_i$. Indeed varying either factor in each of the three products $WJ,LM,H_i(H_jB)$ while holding the other fixed preserves the corresponding sheet class, allowing the cofactor to vary freely when considering that one sheet. Differentiating the double-pole tests annihilates every generator of $I_i$ times all complementary forms: degree-$d$ variations times degree-$(2d-6)$ tests span the required multiples. The sheet has nonzero primitive class by the intersection calculation in [the pencil proof, §6](../proofs/x-quadric-pencil.md), and the triple poles detect it. These flat cycle arguments work for integral quadric cones by specialization. The traces remain nonzero nearby.

At the central point fix a socle trace $\operatorname{tr}_U$, and normalize $\operatorname{tr}_V(T)=\operatorname{tr}_U(u^{d-2}T)$. This is well defined and perfect by regularity of $u$. For all central sheets we have
\[
 \Lambda_{3,i}(N)=\frac{\kappa}{D_i}\operatorname{tr}_U N(b_i u),\qquad
 D_i=\prod_{l\ne i}(b_i-b_l),\qquad \kappa\ne0.                         \tag{2}
\]
In fact the unknown trace scalars sum to zero against $b_i^r$ for $0\le r\le d-2$, since the sum of the sheets is ambient and $u^r$ pairs nontrivially with a complementary spatial form in $U$. The Vandermonde kernel is spanned by $(1/D_i)_i$. No differentiability of this particular normalization off the central configuration is needed.

At every nearby presentation the restriction map in degree $m$ has image
\[
 E_m=\ker\big[(U_1)_m\oplus(U_2)_m\xrightarrow{\ \pi\ } V_m\big],
 \qquad \pi(p_1,p_2)=p_1|_V-p_2|_V.                                   \tag{3}
\]
This is the two-ideal exact sequence, as $S/(I_1+I_2)=V$. The joint derivative kernel is $(I_1\cap I_2)_d$ by perfect pairing. But
\[
          I_1\cap I_2=(W,L,J,M,H_1H_2,H_1B,H_2B).
\]
For example in $A$ write a member as $H_1r+H_2Bs$; membership in $(H_2,H_1B)$ implies $r\in(H_2,B)$ since $H_1$ is regular modulo $H_2$. The displayed ideal in degree $d$ is precisely the image of the differential of the polynomial presentation map (1). Restrict its parameter space to a transversal linear slice of that differential's kernel. The inverse function theorem gives a smooth image germ of codimension
\[
                  c=2\dim U_d-\dim V_d,                                 \tag{4}
\]
with holomorphic presentations on it. As this germ lies in the joint Hodge locus and has its full tangent dimension, selecting $c$ independent joint period differentials proves equality, also scheme-theoretically. Denote this smooth germ by $\mathcal J$. This proves exactly the pair incidence without counting the fibres of the space of presentations.

Now test the single class against a $Q$ vanishing on the other sheet quotient, for instance a multiple of $H_j$. In $U_i$ the annihilator of $H_j$ is $(B)$, and multiplication by $B$ identifies $V$ with that ideal shifted by $d-2$, by cancellation in $A/(H_i)$. Hence a vector in the single kernel must restrict to $B R_i$ in $(U_i)_d$, $R_i\in V_2$. At the centre the two restrictions match automatically, since $B|_V=0$. Put
\[
 B_i=B(b_i,1),\quad \delta_i=b_i-b_j,\quad D_i=\delta_i B_i,\quad c_i=1/a_i.
\]
By (2) the remaining tests impose $a_1R_1=a_2R_2$ in $V_2$, since $V_{2d-6}$ is its perfect partner. Thus modulo the joint kernel the single kernel has representatives
\[
                    P=G(z,u)R(x),\qquad R\in V_2,                       \tag{5}
\]
where $G$ is any fixed binary form of degree $d-2$ with $G(b_i,1)=c_i B_i$, and $R$ is lifted in a fixed linear complement of $(Q_0)_2$ in the ternary quadrics. The dimension is $\dim V_2=5$. For sextics $\dim U_6=32$ and $\dim V_6=\dim V_2=5$, giving (4) equal to 59 and single rank 54. This is not a computation for a generic exact-order-six marking.

## 3. Quadratic obstruction and the moving-base issue

Choose a fixed linear complement to $T_F\mathcal J$ containing all representatives (5). If there were other reduced points arbitrarily close, write such equations uniquely as $Y+D$ with $Y\in\mathcal J$ and $D$ in this complement. Pass to a sequence with $Y\to F$, $t=\|D\|\to0$, $t>0$, $D/t\to P$ of norm one. The first-order equations force $P$ to have form (5), $R\ne0$. Here $t$ is a norm, not the original pencil parameter. Use the holomorphic presentations of $Y$ from §2. There is no assumption that $Y-F=O(t)$.

For bounded tests $Q$, Taylor expansion of the double-pole periods at $Y$, divided by $-2$, gives uniformly
\[
 0=\Lambda_{3,Y}^w(DQ)-\tfrac32\Lambda_{4,Y}^w(D^2Q)
                      +2\Lambda_{5,Y}^w(D^3Q)+O(t^4\|Q\|).              \tag{6}
\]
The tests $Q=H_1H_2 C_{2d-8}$, with the **moving** factors, kill the first term exactly. Dividing by $t^2$ gives $\Lambda_{4,F}^w(P^2H_1H_2 C)=0$.

For clarity, factor $C$ linearly as a sum of products $C' C''$ with degrees $d-2,d-6$; take spatial factors, which suffice. Vary $B$ by $\tau C'$ and differentiate $\Lambda_{3,i}(P^2 C'')$. In the sheet quotient the relation is
\[
              D_i u^{d-1}+\tau\delta_i u C'=0.
\]
The restriction of $P^2$ is $G(b_i,1)^2 u^{2d-4}R^2$. Substituting the relation once produces a factor $-\tau\delta_i u^{d-2}C'/D_i$, so no derivative of a choice of trace is involved. Consequently
\[
 \Lambda_{4,F}^w(P^2H_1H_2 C)
 =\frac{\kappa}{3(b_1-b_2)}(1/a_1-1/a_2)\operatorname{tr}_V(R^2 C).
                                                                            \tag{7}
\]
It follows that $R^2=0$ in $V_4$. For $d\ge7$ this means zero already modulo $Q_0$; the conic is integral, so $R=0$, impossible. For $d=6$ the same argument works unless $M_0=M|_{u=W=0}$ is proportional modulo $Q_0$ to the square of a quadric. In the pencil $M_0=A_0^4\bmod Q_0$, and $R$ must be proportional to $A_0^2$ modulo $Q_0$. The square root line is unique since the conic ring is a domain. We choose the lift space in (5) to include this representative.

## 4. Cubic tests without assuming the branch is transverse

For the rest of the obstruction proof $d=6$. Fix either ordering $(i,j)$ of $(1,2)$, write $h=H_i$, $k=H_j$ at $Y$, and let $C=C_3(x)$ be an arbitrary cubic. The test $q=h k^2 C$ will remove one sheet from a fourth-pole expression. We must control its **entire** quadratic term, not merely evaluate it at the limiting direction.

Equation (6) with $Q=k A_5$ for arbitrary quintics gives $kD=O(t^2)$ in $(U_i)_7$ by the perfect pairing against $(U_i)_5$. Constant ranks and the kernel calculation in §2 give lifts $R_i$ of degree two in the chosen fixed space such that
\[
 D=B R_i+O(t^2)\text{ in }(U_i)_6,\quad R_i=O(t),\quad R_i/t\longrightarrow c_iR.  \tag{8}
\]
Indeed the kernel of multiplication by $k$ in degree six is exactly $B V_2$ at every presentation, and local linear splittings of the quotient maps and the constant-rank multiplication maps are bounded. The limit follows from (5) and injectivity of multiplication by $B$ on $V_2$. Write $E=D-BR_i$ as an actual form. Modulo $h$ it is $o(t)$ **as a polynomial**, since $G-c_i B$ is divisible by the central $h$. In $U_i$ it is $O(t^2)$.

The following identities use only deformations preserving one or both sheets:

* $\Lambda_{4,j}(qD^2)=0$: fourth poles kill multiples of $k^2$ by differentiating the annihilation of $k$ at triple poles along arbitrary $k A_5$.
* Varying $h\mapsto h+\tau k$ with $kB$ fixed, differentiate the annihilation of $h+\tau k$ against $C R_i D$. This gives
\[
             3\Lambda_{4,i}(q B R_i D)=\Lambda_{3,i}(k C R_i D).
\]
For $D=B R_i$ the right side is zero, since $kB=0$ in $U_i$.
* $\Lambda_{4,i}(q E^2)=o(t^3)$. In fact the bilinear form $\Lambda_{4,i}(q\,\cdot\,\cdot)$ ignores multiples of $h$ in either input and kills pairs of inputs in $(I_i)_6$. To see this, differentiate the triple trace along $B\mapsto B+\tau k C$. Its quotient still kills $h$, and each of two fixed elements of $I_i$ has class $O(\tau)$ there, so the product has class $O(\tau^2)$. Modulo $h$, split $E$ as an element of $I_i$ of size $o(t)$ plus a lift of size $O(t^2)$, by (8). The bound follows by bilinearity.

All periods in this list are at $Y$. Expand $D^2=2B R_iD-B^2R_i^2+E^2$ to obtain
\[
 \tfrac32\Lambda_{4,Y}^w(qD^2)=a_i\Lambda_{3,Y,i}(k C R_i D)+o(t^3).
\]
In (6) now take the further test $Q=k C R_i=O(t)$: its triple term is exactly the right side without the error, and equals $\tfrac32\Lambda_{4,Y}^w(D^2 k C R_i)+O(t^4)$. Using (6) first for $q$ and then this substitution, divide by $t^3$ and take the limit. For **each** ordering we obtain the central constraint
\[
 \boxed{\quad \tfrac32 c_i\Lambda_{4,F}^w(P^2 k C R)
                -2\Lambda_{5,F}^w(P^3 h k^2 C)=0.\quad}                \tag{9}
\]
In particular no uncontrolled $O(\|Y-F\|t^2)$ term survives. Merely computing a third derivative along the straight line $F+tP$ would not justify (9).

## 5. An elementary binary pole calculation

Let $T$ be spatial of degree nine. For binary homogeneous $N(z,u)$ of degree $3+6s$, $s=0,1,2$, and any central sheet $l$,
\[
 \Lambda_{3+s,F,l}(N T)=\kappa\frac{2}{(s+1)(s+2)}
 \operatorname{tr}_U(u^3T)\operatorname*{Res}_{z=b_l}
             \frac{N(z,1)\,dz}{f(z,1)^{s+1}}.                           \tag{10}
\]
This restricted formula is not an assumption about arbitrary higher-pole reductions. For $s=0$ it is (2). Both sides kill $H_l^{s+1}$ multiples: on the left differentiate $s$ times the triple trace of a numerator containing $H_l$, along degree-six variations $H_l A_5$ which preserve that sheet. Products of the remaining homogeneous factors span the required degree. On the remaining binary basis $H_l^r u^{3+6s-r}$ for $0\le r\le s$, use pole reduction
\[
  (s+2)\Lambda_{3+s,F,l}(f_z N' T)
             =\Lambda_{2+s,F,l}((\partial_z N')T),
 \qquad \deg N'=3+6s-5.
\]
Here $F_z=f_z$, and $T$ is independent of $z$. This is the usual exact-form identity, as in the [period review, §2](x-quadric-period-ref.md). Multiplication by $f_z$ modulo $H_l^{s+1}$ is triangular on the corresponding binary bases with diagonal $D_l\ne0$; the input degree is at least $s$. The residue of the derivative of $N'/f^s$ is zero, giving precisely the same recursion with successive factor $s/(s+2)$. This proves (10).

Apply (10) with $T=R^3 C$. In the affine binary coordinate put $v=G(z,1)/B(z,1)$, $h=z-b_i$, $k=z-b_j$, $\delta=b_i-b_j$. Then $v(b_l)=c_l$ for $l=1,2$. After removing the common trace factor, the two weighted residues in (9) come from
\[
      \frac{v^2}{h^2 k},\qquad \frac{v^3}{h^2 k}.
\]
For the exponent $m=2,3$ the weighted residue is
\[
 A_m=a_i\left(\frac{m c_i^{m-1} v'(b_i)}\delta-\frac{c_i^m}{\delta^2}\right)
                         +a_j\frac{c_j^m}{\delta^2}.
\]
Since $a_i c_i=a_j c_j=1$, the derivatives cancel and
\[
       \tfrac12 c_i A_2-\tfrac13 A_3
            =-\frac{(c_i-c_j)(c_i-2c_j)}{6\delta^2}.                   \tag{11}
\]
With unequal weights the two orderings cannot both have zero coefficient; using only one ordering would leave a spurious weight-ratio exception. We conclude
\[
                     \operatorname{tr}_U(u^3 R^3 C)=0
                             \quad\text{for all cubics } C.             \tag{12}
\]

## 6. Evaluation of the remaining trace

Normalize a representative $R_0$ on the surviving line so that $M_0=R_0^2\bmod Q_0$. Modulo $W$ write
\[
                       M=R_0^2+L D_2+uK_3.                              \tag{13}
\]
Then $R_0^3=-uR_0 K_3$ in $A_*$, so (12) and perfect pairing on $V$ imply $R_0 K_3|_{u=0}=0$ in $V_5$. In the ternary conic ring this means
\[
                  R_0 K_3|_{u=0}=R_0^2\ell+\gamma J_0.
\]
At a zero of $R_0$ on the conic, $J_0$ is nonzero by the regular sequence condition, so $\gamma=0$. Cancelling $R_0$ shows that a necessary condition for any extra reduced branch is
\[
                     K_3|_{u=0}\in (R_0,Q_0).                           \tag{14}
\]
Thus nondivisibility suffices in the general square case, even when the zero divisor of the square root is not reduced. The condition is unchanged modulo $(R_0,Q_0)$ by changing the lift of the square root or the decomposition (13), as is also clear from $R_0^3/u$ in $A_*$ modulo $u$.

In the pencil take $R_0=A_0^2$. At either point $P$ with $A_0=Q_0=0$, $D_2(P)=0$: $D_4(A_0,Q_0)-A_0^4=Q_0(-3A_0^2+Q_0)$ in the notation of [the pencil proof, §2](../proofs/x-quadric-pencil.md). Moreover $dM(P)=H(P)\,du$ on $W=0$, because every monomial of weighted degree four in $s,A,Q$ of weights $1,1,2$ has ordinary order at least two there. Differentiating (13) at $P$ gives $K_3(P)=H(P)\ne0$. This contradicts (14), at every smooth affine parameter simultaneously. Nonvanishing at just one of the two points would suffice.

This excludes the normalized sequence of §3 and proves reduced equality, not merely uniqueness of the largest component. For other split sextics with (14) satisfied the cubic calculation gives no such conclusion: it supplies a necessary condition, not a construction of an extra branch.

## 7. The nonreduced divisor for sextics

Here assume reduced equality as established above. At any nearby joint presentation let $B_0$ denote the class of $B$ in the moving $V_4$; this notation in this section is unrelated to the fixed plane in the branch pencil. Write $\mu_{B_0}:V_2\to V_6$ for multiplication. The exact excess tangent dimension on $\mathcal J$ is
\[
                       \dim\ker\mu_{B_0}.                               \tag{15}
\]
Indeed for a local choice of trace on $V$ there are nonzero analytic scalars $\tau_i$ such that $\Lambda_{3,i}(B R Q)=\tau_i\operatorname{tr}_V(R Q|_V)$ for $R\in V_2$, $Q\in S_6$. This follows from the shifted ideal $B V\subset U_i$ and its socle. At the centre $\tau_i=\kappa/\delta_i$. The tests of §2 impose $a_1\tau_1 R_1+a_2\tau_2 R_2=0$ and matching requires $B_0(R_1-R_2)=0$. The two $R_i$ are thus related by a scalar different from one near the centre, proving (15).

The sextic simple-pole period $\Phi$ of $w$ is a holomorphic potential: its differential consists of the negative double periods and its Hessian is twice the triple pairing. Its critical scheme is the single Hodge scheme. On $\mathcal J$, the determinant of the Hessian on the rank-59 normal bundle is a unit times $\det\mu_{B_0}$. In fact the normal space is $E_6$ of (3); the pairing there is the restriction of the nonsingular direct sum $K=\bigoplus_i a_i\Lambda_{3,i}$ on $(U_1)_6\oplus(U_2)_6$, ignoring the constant two. In bases adapted to the kernel of $\pi$, the complementary minor identity gives $\det(K|_{E_6})=\det K\cdot\det(\pi K^{-1}\pi^*)$ up to basis units. Identifying $V_6^*$ with $V_2$ by trace, the latter map is $((a_1\tau_1)^{-1}+(a_2\tau_2)^{-1})\mu_{B_0}$, with scalar nonzero at the centre. This proves the determinant assertion including multiplicity.

The leading homogeneous term of that determinant at the pencil point is the degree-five determinant with argument the linearized $B_0$, which ranges over all of the central $V_4$: vary $B$ alone by arbitrary quartics. For precision about the choice of presentation slice, the intrinsic normal Hessian determinant pulls back to this same formula, up to a unit, on the full factor parameter space. Its variation along $B$ there has nonzero degree-five leading term as shown below, and the presentation map is submersive onto $\mathcal J$. Equivalently one can choose the local slice to include eight independent such variations: $H_1H_2$ times lifts of a basis of $V_4$ are independent as actual equation variations. The moving $V_4$ is a vector bundle, and $B_0$ vanishes at the centre.

Here is a direct irreducibility check for this leading determinant. Identify the conic with $\mathbf P^1$, so $V_2$ is the space of binary quartics and $V_4$ is binary octics modulo the line $\langle M_0\rangle$. By perfect pairing $B_0$ ranges equivalently over functionals $\lambda$ on binary octics killing $M_0$, and the matrix is the Hankel pairing $(R,C)\mapsto\lambda(RC)$. Five evaluations at distinct points away from the zeros of $M_0$, with all five coefficients nonzero and satisfying the single relation killing $M_0$, give an invertible pairing by interpolation. Four such evaluations give rank four and a kernel generated by a quartic $R$ vanishing at those four points. This is a simple determinant zero, since $R^2$ is not a multiple of $M_0$, so the first variation in the kernel direction can be nonzero.

For $[R]\in\mathbf P^4$ the equations $\lambda(RC)=0$ for all quartics $C$ impose five conditions on the eight-dimensional functional space, except when $R$ divides $M_0$, when they impose four. The exceptional projective set is finite, even for a repeated-root octic. Thus the incidence away from it is an irreducible rank-three vector bundle over an open of $\mathbf P^4$, while the exceptional part has dimension four and cannot contribute a hypersurface component. The determinant hypersurface is irreducible, and the simple zero proves that the polynomial is reduced. Pullback by a surjective linear map preserves this irreducibility. Hence the analytic determinant germ on $\mathcal J$ is irreducible and reduced, with order five at the centre. By (15) and reduced equality it is exactly the support of the nilpotents: off it the independent differentials already cut out $\mathcal J$, while on it the tangent dimension is strictly larger.

Finally at a generic point of this divisor the normal Hessian has rank 58 and the determinant has a simple zero. Solve 58 gradient equations with nonsingular Hessian block by the implicit function theorem. The remaining equations are the gradient of the restricted potential by the chain rule. With $y$ coordinates on $\mathcal J$ and $x$ the remaining transverse coordinate, the restricted potential is $x^2 g(y,x)$ since it and its differential vanish along $x=0$. The Schur complement shows $g(y,0)$ is a unit times the determinant on $\mathcal J$. Hence $s=g(y,x)$ is a coordinate together with $x$ and the remaining tangential parameters. The gradient ideal becomes $(x^2,sx)$. This generic description does not claim the same local normal form at the rank-54 centre.

The assertions concern a fixed unequal pair, not arbitrary sums on three or more sheets, or all markings of the same infinitesimal rank. Equal weights and zero weights have different incidence problems. All conclusions here are local in the space of smooth projective hypersurfaces; none uses a global Hodge conjecture assumption.

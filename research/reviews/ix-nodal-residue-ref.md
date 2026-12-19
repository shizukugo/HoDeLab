# IX.147a · Sharp circuits, the exact first-order test and a nonsplit local example

**Audit of IX.147 §§2–4.** The point bound (2), holomorphic normalization, (4), elimination of the off-plane coefficients, double-divisor residue, and (6)–(9) under (1) are valid. There are two improvements and one limitation.

* For finite degree-$e$ base locus the sharp nonplanar circuit bound is **$2e(e-2)$**, not just $e(e+1)$. The off-plane interpolation still works at the enlarged strict threshold. For branch nodes one can include equality at this enlarged threshold if $e\ge6$.
* The exact excess tangent dimension is the nullity of a **12-column** map for each $[L]$. There is a single coordinate-invariant rank test for all $[L]$, strictly weaker than (1).
* One cannot simply erase (1). Below I give both an excess tangent and a separate **actual smooth-fibre counterexample** to the unqualified local splitting assertion. Arbitrarily close to one 25-node sextic branch with a plane there are smooth cyclic fourfolds with a nonzero **rational** Hodge class in $p_6D_F$ but no split plane in a fixed neighbourhood of that plane. The rational class is algebraic by a different construction. This neither contradicts the statement with (1) nor disproves rational HC or a pencil assertion.

Throughout $d=e+1\ge6$, $K=2e-4$, $k=e-2$, and the equation upstairs is $z^d-F=0$. Comparisons are with `research/reports/VI_NODAL_RECOVERY.md` §§2–3, `research/proofs/vi-branch.md` M20–21, `vi-square.md` M27–30, `vi-weights.md` M26 and `ix-cyclic-contact.md` §3. I use the smooth hypersurface pole theorem in [Deligne, Théorie de Hodge III, §9.2](https://www.numdam.org/item/PMIHES_1974__44__5_0.pdf) ([translation, in particular the filtered complex and (9.2.2)–(9.2.4)](https://translations.thosgood.net/hodge-theory/hodge-theory-iii/9.2-hodge-theory-of-smooth-hypersurfaces-following-Griffiths.html)): on $\mathbf P^5$ the double-pole top forms represent $F^4$ of the complement and their residues span $F^3$ of primitive $H^4$, accounting for the Tate twist. This decreasing-filtration formulation avoids any ambiguity about inequality signs in the translation's closing summary.

## 1. A sharp replacement for the circuit estimate

Let $Z$ be a circuit of evaluations in degree $s-1$ on distinct points, their degree-$e$ equations having finite base locus. Take infinity disjoint from the base locus. For affine evaluations through degree $i$ write $F_i$. Minimality makes $F_{s-1}$ a hyperplane with annihilating functional $\lambda$ having no zero weight. Then $F_s$ is full, since otherwise the hyperplane would be stable under coordinate multiplications and contain the constants. On the polynomial ring in affine variables take the graded apolar algebra $A$ of the degree-$s$ functional evaluation followed by $\lambda$: divide in degree $i$ by the annihilator against every degree-$(s-i)$ partner, and kill degrees above $s$. Thus $A$ has perfect pairings to $s$. The associated graded evaluation algebra surjects onto $A$, since replacing a degree-$i$ evaluation by lower degrees kills all its products against the indicated partners. Consequently $|Z|\ge\sum h_i$, $h_i=\dim A_i$. The leading degree-$e$ equations give no common projective zero of its ideal $I_e$. Moreover $h_1$ equals the projective span dimension: a linear form in the annihilator multiplies the weights to another relation through $s-1$ (lower products already vanish), hence is constant on $Z$, and conversely.

Here are elementary versions of all the growth inequalities needed; they also check the use of [Green and Macaulay, as stated in Ahn–Migliore–Shin, Theorem 2.5](https://arxiv.org/pdf/1609.04650). Write $V=A_1$, $A=\operatorname{Sym}V/I$, $q_i=\dim(A/l)_i$ for a simultaneous general $l\in V$.

1. If $q_i\ge1$, then $h_i\ge i+1$; if $q_i\ge2$, then $h_i\ge2i+1$. In fact $W_i=A_i^*\subset\operatorname{Sym}^i V^*$ and $q_i=\dim\ker(\partial_l|W_i)$. Extend one or two independent elements $w$ of this kernel holomorphically in the kernel for $l+t u$, by constant rank. For $0\le m\le i$,
   \[
   \partial_l^m w^{(m)}(0)=(-1)^m m!\,\partial_u^m w(0),\qquad \partial_l^{m+1}w^{(m)}(0)=0.
   \]
   Choose $u$ so one form does not vanish there; for two choose it also so their gradients there are independent. The latter is possible by Euler's identity, since otherwise their ratio would have zero differential. Then for $m<i$ both $m$-th directional derivatives are independent (apply $\partial_u^{i-1-m}$), and at $m=i$ at least one is nonzero. The successive kernels of $\partial_l^{m+1}$ give the asserted counts.
2. In any such Gorenstein algebra with base-point-free $I_e$, for $1\le i\le\lfloor s/2\rfloor$ one has
   \[
       h_i\ge \min(i+1,s-e+2),\qquad q_i>0\quad\text{if }i\le s-e+1.
   \]
   Indeed surjectivity from $i-1$ to $i$ persists in higher degrees. Symmetry forces isomorphisms from $i-1$ through $s-i+1$. On $A_i$ the operators $l^{-1}v$ using the bijection to $A_{i+1}$ commute, since on $lx$ their ordered product is $l^{-1}(uvx)$. A common eigenvector $lx\ne0$ gives $v x=v(p)lx$ for every $v$, $l(p)=1$. All degree-$j$ products on $x$ are evaluations at $p$ times $l^jx$, nonzero for the latter power through $s-i+1$ by perfect pairing. This contradicts base-point-freeness if $e\le s-i+1$. Beyond that range, either $q_i>0$ or $h_i=h_{i-1}$, giving the bound by induction. The same argument with any normalizing linear form shows there is **no** nonzero element in degree $i-1$ with linear multiples spanning a line when $s-i+1\ge e$.

Now $s=2k+1$, $e=k+2$. We recover $|Z|\ge(k+1)(k+2)=e(e-1)$. If $h_1\ge3$ I claim
\[
                 h_i\ge2i+1\ (1\le i<k),\qquad h_k\ge2k.                 \tag{A}
\]
Suppose $h_j\le2j$ for some $j<k$. Then $q_j=1$, and $q_j=\cdots=q_k=1$: a one-dimensional nonzero graded piece of a standard graded algebra in positive degree has next dimension at most one (write a spanning monomial as $vM$ and commute any multiplier past $v$). Hence $h_k\le k+j\le2k-1$. For general $l$ the dual of $(A/l)_k$ is generated by a pure power $p^k$ with $p(l)=0$, since all its first partials lie in the same one-dimensional dual piece in degree $k-1$. Thus the projective base of $I_k$ meets a general hyperplane and has a positive-dimensional component. If such a component is not a line, choose $2k+1$ points on it no three collinear, by successively avoiding finitely many secants. Products of $k$ hyperplanes through pairs separate these points, contradicting $h_k\le2k-1$. There is therefore a line in the base.

Choose $0\ne m\in V$ vanishing on this line. Restriction onto its binary forms gives
\[
   \dim m A_{k-1}\le h_k-(k+1)<k.
\]
But $A/(0:m)$ is Gorenstein of socle $2k$ by the pairing with one factor $m$, still with base-point-free degree $k+2$. Part 2 gives dimension at least $k$ in degree $k-1$, a contradiction. This proves (A) below $k$. If $h_k\le2k-1$, Part 1 and symmetry give $q_{k+1}\le1$, so the kernel from $k$ to $k+1$ has dimension at most one. A nonzero kernel element in degree $k-1$ would have all its linear multiples in that kernel, impossible by Part 2. Thus $h_k\ge h_{k-1}+q_k\ge2k$, as claimed. In particular the two extra units $h_2\ge5$, $h_3\ge6$ of IX.147 hold even for $k=3$; no unproved Lefschetz property is involved.

Summing gives
\[
      |Z|\ge 2(k^2+2k)=2e(e-2)=e(e+1)+e(e-5).                         \tag{B}
\]
Equality forces a complete intersection $(2,k,e)$ in a $\mathbf P^3$. Indeed then $A$ equals the associated graded algebra and has $h_1=3$, a unique quadric $Q$ and one additional independent equation $B$ in degree $k$ modulo $Q$. They have no common factor: if $Q=mL$, $B=mC$, then $C\notin(L)$ and $\dim mA_{k-1}\le\dim(\mathbf C[x,y,z]/(L,C))_{k-1}=k-1$, contradicting the colon bound just proved. A general degree-$e$ equation avoids their finitely many projective intersections at infinity. Lift all three leading forms to equations of $Z$ in its span. There are no common zeros at infinity, so their intersection is finite and its degree equals the number of distinct points. Sharpness already follows from an affine Cartesian grid of sizes $2,k,e$ in $\mathbf P^3$. The product univariate Lagrange leading-coefficient functional vanishes through degree $(2-1)+(k-1)+(e-1)-1=K$ and has full support; modulo the three grid equations only the single top monomial is missing in these degrees.

**Nodal refinements.** For $k\ge4$ a branch with only nodes and at most $2e(e-2)$ of them cannot realize this equality case. In the span $\mathbf P^3$ write $F_0|=QU+BV+CW$ with $C$ the degree-$e$ equation, and coefficients of degrees $k+1,3,1$. Singularity and transversality force each coefficient to vanish on the complete intersection. Hence $W=0$, $V$ is divisible by $Q$, and $U\in(Q,B)$. Thus $F_0|=QT$, $\deg T=e-1$. Where $Q=T=N=0$ for the remaining normal partial $N$, the branch is singular. The three differentials in $\mathbf P^3$ must be independent there, or a nonzero tangent vector annihilating them would be in the full Hessian kernel. This gives $2e(e-1)$ distinct nodes, too many. For $e=5$ the distinction is real: take the grid above in a hyperplane $n=0$ with equations $Q,B,C$ of degrees $2,3,5$. The sextic $Q^2 U_2+B^2+nC+n^2 W_4$ for general $U_2,W_4$ has exactly these 30 nodes. On $n=0,Q\ne0$ general $U_2$ gives smoothness by first jets, on $Q=0$ the singular points are exactly the grid and the quadratic part there is nondegenerate since $U_2\ne0$ there, and off the hyperplane use $W_4$.

Therefore under the enlarged strict threshold in (B), or including equality if $e\ge6$, every circuit is planar. A general polar on the plane has no common component with a nonzero restriction of $F_0$ because the partials have finite base. At the circuit its intersection count would be at least $2e(e-1)>e(e+1)$, impossible. On a contained plane the tangent Hessian block is zero, so its mixed $2\times2$ block is invertible at every singular point. Thus the plane nodes $S$ are the transverse $(e,e)$ intersection of the normal partials $G,H$. Two such planes meet in at most $e$ nodes by the finite base on their intersection, so cannot coexist under this bound. Write $J_{\rm off}$ for the other nodes. Originally $|J_{\rm off}|\le e-1$; even now $|J_{\rm off}|\le e(e-4)$. A circuit in degree $K-2$ would have $s=2e-5$ and Part 2 gives length at least
\[
    2\left(\sum_{i=0}^{e-4}(i+1)+(e-3)\right)=e(e-3).
\]
Thus a general linear normal equation $N$ nonzero at every off-plane node, **squared** and multiplied by degree-$(K-2)$ forms, still interpolates them all. This checks the off-plane requirement rather than merely substituting a new point bound.

## 2. The two residue sums, including the borderline derivative

Use an affine plane chart $x,y$ avoiding $S$ at infinity and $J_i=\det(\partial(G,H)/\partial(x,y))^{-1}_{p_i}=\lambda_i$. For the translated solutions $G=b,H=c$ near $(0,0)$ put $T_W(b,c)=\sum W/\det\partial(G,H)$. Then
\[
   T_W=0\quad (\deg W\le2e-3),\qquad T_W\ \text{is constant in }(b,c)\quad (\deg W\le3e-3).       \tag{C}
\]
Here is a direct proof so no residue-at-infinity cancellation is implicit. The top binary parts $G_e,H_e$ are coprime; the affine quotient has associated graded $\mathbf C[x,y]/(G_e,H_e)$ by the surjection and equality of lengths $e^2$. Its Hilbert series is $(1+\cdots+t^{e-1})^2$. For a solution $q=(a_1,a_2)$ use the determinant of the two rows
\[
  \left(\frac{U(x,y)-U(a_1,y)}{x-a_1},\ \frac{U(a_1,y)-U(a_1,a_2)}{y-a_2}\right),\qquad U=G,H.
\]
It is zero at the other solutions and equals the Jacobian at $q$. Its degree-$(2e-2)$ part does not depend on $q,b,c$, and its top class is nonzero since these determinants span the quotient. Lagrange interpolation now proves the zero sum and identifies $T_W$ for degree $\le2e-2$ with a fixed top coefficient. For degree $\le3e-3$ write $W=W_0+AG+BH$ with $\deg W_0\le2e-2$ and $\deg A,\deg B\le2e-3$ by reducing higher leading terms. At the translated roots the extra terms have sums $b T_A+c T_B=0$. This proves (C).

Symmetry of the Hilbert series now gives exact weighted annihilators: degree $m$ evaluations on $S$ have orthogonal equal to degree $2e-3-m$ evaluations for these weights. Thus the degree-$K$ relations are precisely $\lambda_i L_i$ with $L$ plane linear, extended by zero off $S$ by the interpolation above. For the derivative in IX.147 take $W=LrP$, $\deg P=K-1$, $\deg r=d$. Its degree is **$3e-3$**, so the trace need not be zero. Its $b$ derivative is zero, namely $\sum_i\partial_g(J L r P)_i=0$ in $g=G,h=H$ coordinates with $J=\det\partial(x,y)/\partial(g,h)$. This is exactly the local residue for $G^2H$; the $c$ derivative gives the other one. In particular one must not use the simple zero-sum range for $LrP$ itself.

## 3. Cyclic local homology and the normalized rows

At each moving critical point $p_i$ the holomorphic Morse lemma with parameters puts $F=\rho_i-\sum q_j^2$, $\rho_i=F(p_i)$ in an affine chart common to the nodes. The cyclic singularity is a suspension, not the ordinary node of VI.M32. For completeness, over fixed $z$ the fibre $\sum q_j^2=a=\rho_i-z^d$ retracts for $a\ne0$ to $\sqrt a\,S^3$: write $q=\sqrt a(x+iy)$ with $x\perp y$, $|x|^2=1+|y|^2$, shrink $y$ by $t$ from $1$ to $0$ and rescale $x$ to length $\sqrt{1+t^2|y|^2}$. At $a=0$ use $q\mapsto tq$, continuously since the discrepancy from $tq$ is $O(\sqrt{|a|})$. This preserves a small closed ball; the base $|z|^2+|\rho_i-z^d|\le\epsilon^2$ is a disc by radial monotonicity for small $\epsilon$. The resulting oriented sphere bundle off the roots is trivializable (base homotopy a graph, transitions in $SO(4)$), with each root fibre collapsed separately. Thus relative homology of the product disc times $S^3$ modulo the root fibres gives in degree four the kernel of the sum on the $d$ copies of $\mathbf Z$. Deck rotation permutes them without signs. Consecutive matching arcs along an embedded path through the roots give the successive differences. Their spheres are totally real, of square $+2$ by the complex normal identification, neighbours meet once transversely at the root and others are disjoint. Orienting successively gives the $A_{d-1}$ matrix, determinant $d$. It follows that these local groups inject in the smooth global fibre and are orthogonal for different balls. Rotation of $\rho_i$ scales $z$ by $\zeta_d$ and negates all four $q$'s, the latter orientation preserving on $S^3$. Along a disc use the corresponding contact power. Excision and trivialization outside the balls give identity modulo their span.

For the deck pushforward character paired with the $z$-independent numerator, use a nonzero projection of a matching cycle. On each ball the simple-pole tube with constant Morse-coordinate density scales as $c\rho^{1+a}$, $a=1/d$, $c\ne0$: after rescaling, the real quadratic residue over the sphere is a nonzero constant times $1-z^d$, and the difference of the two radial paths contributes $(1-\zeta_d)\int_0^1(1-t^d)dt$. Differentiation in the level **with density frozen**, on a fixed nearby closed tube, gives the double pole. The analytic density in the branch coordinates is independent of $z$. Scaling by $\rho^{1/d}$ and $\sqrt\rho$ on the fixed compact model and using $q\mapsto-q$ removes the odd terms; the convergent expansion is $\rho^{a}$ times a holomorphic row in the parameters. For the affine constant numerator the leading term is a unit. The ratio $B_i$ is holomorphic through $\rho_i=0$ and equals evaluation at the moving critical point modulo $\rho_i$. No tie between different smoothing rates is needed. The $z$-independent residues have deck pullback eigenvalue $\zeta_d$ and are in $F^3$; a nonzero rational vector in the exact-order part has nonzero projection to this character by Galois conjugacy.

For a numerator vanishing with its differential at a node, the general quadratic calculation in this convention gives
\[
   \dot B_i(P)=-\frac{\dot\rho_i}{2(1+a)}\operatorname{tr}\big((\operatorname{Hess}F_0)^{-1}\operatorname{Hess}P\big)_i.
\]
Indeed the ratio for $q_j^2$ is $\rho/(2(1+a))$ by integration by parts, and the Morse linear part $M$ satisfies $MM^t=-2(\operatorname{Hess}F_0)^{-1}$. VI.M32 instead takes $F=\sum q_j^2-\rho$ in five variables, exponent $1/2$ and opposite Hessian sign, giving its $+\dot\rho/3$. In the cyclic plane problem the inverse normal-normal block is **zero**, since the mixed block is square invertible. This is why the rank-one normal moment of M26 must not be imported, and why squared normals work here in contrast to the cubic interpolation used in VI.M32 §3.

At a plane node write $F_0=u\widetilde G+v\widetilde H$, use coordinates $u,v,g=\widetilde G,h=\widetilde H$, and let $J$ be the full volume Jacobian there, restricting to the previous plane Jacobian up to a common orientation. At $F_0+\rho$ (constant in the affine chart) set $D=z^d-ug-vh-\rho$. For velocity $R$, $r=R|_\Pi$, differentiation of the unnormalized numerator for $uP$ uses $2uD^{-3}=\partial_g D^{-2}$. Integration by parts then division by the original constant row gives limit $-\partial_g(JP r)/J$. In the undifferentiated ratio only $ug$ contributes at quadratic order, by the reciprocal scalings of the two hyperbolic pairs; $\int ugD^{-2}=-\int D^{-1}$ with coordinate volume. Hence
\[
 B_i(uP)=-\frac{\rho}{1+a}\frac{\partial_g(JP)}{J}+O(\rho^2).
\]
The logarithmic derivative of the constant integral is $a r_i/\rho+O(1)$ since $\dot\rho_i=r_i$. Subtracting this normalization term yields exactly
\[
  \dot B_i(uP)=-P_i\partial_g r-\frac{r_i}{1+a}\frac{\partial_g(JP)}{J},                   \tag{D}
\]
and interchange of the hyperbolic partners gives the other three versions. Squared linear normals have zero derivative at $S$ by the inverse-block calculation. The last assertion is **not** needed or claimed at an off-plane node.

## 4. All tangent equations and a weaker, exact test

Fix central coefficients $a_i=\lambda_i L_i$ on $S$, zero elsewhere. Testing $N^2P'$ forces $\dot a_j=0$ for $j\in J_{\rm off}$: only their evaluation terms remain. Put $Q_R(P)=\sum_S\lambda_i L_i\dot B_i(P)$. Formula (D) and (C) give
\[
 Q_R(uP)=-\frac1{d+1}\sum_S J_iP_i\big(L\partial_g r-d r\partial_g L\big)_i,
\]
with the $v,h$ analogue. Since $2e-3-(K-1)=2$, the two functions in parentheses are evaluations of quadrics $A,B$ exactly when these tests vanish. Homogenizing, with $\mathrm d$ the differential, gives
\[
   L\,\mathrm dr-d r\,\mathrm dL=A\,\mathrm dG+B\,\mathrm dH+G\eta+H\theta.               \tag{E}
\]
Indeed Euler contraction gives the missing coefficient at all nodes and each residual coefficient has degree $d$ in the saturated ideal $(G,H)$. The forms $\eta,\theta$ have linear coefficients. This argument uses the original chart containing all nodes, not a tacit assumption that $L$ has no zeros on $S$.

In fact (E) gives **all** projected tangent conditions. The degree-$K$ forms vanishing on $S$ are generated in that degree by $u,v,\widetilde G,\widetilde H$. For $gP$ with $\deg P=e-4$ denote the ordinary fixed-$x,y$ partials $\widetilde G_u,\widetilde H_u$ on the plane by $b,c$. At fixed $g,h$ we have
\[
 R_{u|g,h}=R_u-b r_g-c r_h,\qquad (JP)_{u|g,h}=J P_u-\partial_g(J bP)-\partial_h(J cP).
\]
The latter follows by differentiating the inverse coordinate Jacobian, whose plane-coordinate velocity is $-b\partial_g-c\partial_h$. Apply (D) with $g,u$ exchanged. The ordinary terms $L P R_u$ and $Lr P_u$ have degree at most $2e-3$ and zero weighted sums. What remains is $Q_R(gP)=-Q_R(u bP+v cP)$, using any extensions of the plane coefficients. Similarly for $hP$. Thus $Q_R$ annihilates the entire kernel of evaluation on $S$ iff (E) holds. It then factors through that evaluation, so a coefficient velocity exists, unique modulo the three central relations before projectivizing.

**Exact excess.** On the chart $L=1$ (now an identity of polynomials, regardless of which nodes lie outside) put $\alpha=\eta-\mathrm dA$, $\beta=\theta-\mathrm dB$. Then
\[
     \mathrm d(r-AG-BH)=G\alpha+H\beta,\qquad \mathrm d(G\alpha+H\beta)=0.                \tag{F}
\]
Both one-forms have affine-linear coefficients. Writing $\alpha=V_1\,dy-V_2\,dx$, $\beta=W_1\,dy-W_2\,dx$, the second equation is the 12-column map
\[
                  T_L(V,W)=\operatorname{div}(GV+HW)=0.                                  \tag{G}
\]
The kernel of the map from allowed $r$ to $(\alpha,\beta)$ consists exactly of the six motions plus the pure power
\[
                        r=CG+DH+c L^d,\qquad C,D\text{ linear}.                           \tag{H}
\]
Indeed $A,B$ are unique from their evaluations and $\eta,\theta$ by coprimality. Euler contraction in (E) gives $\eta(\mathcal E)=-eA$, $\theta(\mathcal E)=-eB$ by coprimality and $e>2$. If the two affine differences vanish their homogeneous versions are multiples of $\mathrm dL$; therefore $L\mid A,B$ by contraction, and (F) integrates to (H). The converse is immediate with $A=LC,B=LD$. The seven dimensions are independent by evaluating on $S$ and using coprimality.

Conversely any solution of (G) has a polynomial primitive $f$ of $G\alpha+H\beta$ of degree at most $e+2$, by integrating along radial segments. Write $E=x\partial_x+y\partial_y$ and use the linear-coefficient parts $\alpha_1,\beta_1$ to set $A=-\alpha_1(E)/(e+2)$, $B=-\beta_1(E)/(e+2)$. The degree-$(e+2)$ part cancels in $r=f+AG+BH$. Homogenize $r$ to $d$, $A,B$ to two. The affine coefficients of $\eta=\mathrm dA+\alpha$ and $\theta=\mathrm dB+\beta$ homogenize to linear coefficients; the missing $\mathrm dL$ coefficients exist by the Euler equations above, since the degree-two part of $-eA-\eta(E)$ on the affine chart vanishes by construction, and likewise for $B$. The two affine differential coefficients and Euler then give (E) globally. This proves surjectivity, even when $L$ passes through nodes.

Consequently the actual tangent dimension of (5) at this projective coefficient is
\[
                  M-\binom{d+2}{2}+9+\dim\ker T_L.                                         \tag{I}
\]
To test every $L$ at once, let $\mathcal K$ consist of pairs of $3\times3$ matrices $(P,Q)$ with $(PX)\cdot\nabla G+(QX)\cdot\nabla H=0$, and put $P^\circ=P-\operatorname{tr}(P)I/(e+3)$, similarly for $Q$. The exact sufficient test for the original tangent bound everywhere is
\[
              \operatorname{rank}[P^\circ\mid Q^\circ]=3\quad\text{for every }0\ne(P,Q)\in\mathcal K.    \tag{J}
\]
In coordinates $L=X_2$, homogenize an affine vector field $V$ as a matrix $M_V$ with last row zero. Then $P=M_V+(\operatorname{div}V/e)I$ represents $\operatorname{div}(GV)$ by Euler, and $P^\circ=M_V$. Conversely $LP^\circ=0$ gives exactly such a field. Thus failure of (J) is precisely a common left annihilator $L$ giving a nonzero kernel of (G). Hypothesis (1) says $\mathcal K=0$, which suffices. This independently verifies the coefficient comparison in (8). The same tangent input to §5 holds with (J) replacing (1).

There are transverse pairs satisfying (J) but not (1) for every $e\ge5$. Use plane coordinates $X,Y,Z$ and
\[
    H=X^2Y^{e-2}+Z^e,\qquad G=X^e+Y^e+tXYZ^{e-2}
\]
for sufficiently small nonzero $t$. At zero the intersection is transverse with all coordinates nonzero. The $H$ columns span the eight monomials $X^2Y^{e-2},XY^{e-1},XY^{e-2}Z,X^3Y^{e-3},X^2Y^{e-3}Z,Z^e,XZ^{e-1},YZ^{e-1}$. Modulo them the nine $G$ columns have pivots $X^e,X^{e-1}Y,X^{e-1}Z,X^2Z^{e-2},Y^e,Y^{e-1}Z,X^2YZ^{e-3},XY^2Z^{e-3},XYZ^{e-2}$ (use the first six columns before the last three). Hence $\mathcal K$ is generated by $(0,\operatorname{diag}(e-2,-2,0))$; subtracting $(e-4)I/(e+3)$ in the second matrix makes it invertible. Such normal pairs can be realized with only the plane nodes by general higher terms in $(u,v)^2(d)$, which supply first jets off the plane.

In contrast $G=X^e-Z^e,H=Y^e-Z^e$, $L=Z$ have excess: on $Z=1$ take $r=x$. On the grid $r_g=x/e,r_h=0$, already quadratic evaluations. This is a genuine tangent by the sufficiency above, not of form (H) for this $L$. Alone it proves **no** failure of geometric splitting: indeed $X Z^e=X^d-XG$ is a pure power modulo motion in another direction. The following argument concerns actual smooth fibres, not that tangent inference.

## 5. An actual counterexample to removing the planar test

Set $e=5,d=6$ and consider, in coordinates $X,Y,Z,u,v$,
\[
 F_f=f(X,Z,u)+v(Y^5-Z^5)+2v^6,\qquad
 f_0=u(X^5-Z^5)+u^6,\qquad f_t=f_0+t Z^6 .                                                \tag{K}
\]
At the centre the only branch singularities are the 25 transverse plane nodes $u=v=0$, $Z=1$, $x^5=y^5=1$ ($x=X/Z,y=Y/Z$). Indeed at $Z=0$ the equations $uX^4=vY^4=0$ and the two normal partials force all coordinates zero. At $Z=1$ one needs $u+v=0$; if nonzero this would force $X=Y=0$, $6u^5=12v^5=1$, impossible. The mixed Hessian block at each grid point is invertible. This centre meets the original strict node bound $25<30$, with (1) failing. The $f_t$ for all sufficiently small $t\ne0$ give smooth fourfolds: each moving critical value in the common chart is $t$ and there are no other limiting singularities.

### 5.1. Local uniqueness of the split plane at the reference smooth fibre

For $F_{f_t}$ take a graph $u=A,v=B$ of linear forms over $\Pi_0$ and solve
\[
             AG+BH+A^6+2B^6+tZ^6=\ell^6.                                                \tag{L}
\]
Write $b=\|A\|+\|B\|$. Since $(A,B)\mapsto AG+BH$ is injective and evaluation of linear forms on the grid is injective, (L) and its grid values imply $b\le C(|t|+b^6+\|\ell\|^6)$ and $\|\ell\|^6\le C'(|t|+b^6)$. In a fixed sufficiently small closed graph neighbourhood $b=O(|t|)$ and $\ell=O(|t|^{1/6})$. Divide by $t$, using $A=tA',B=tB',\ell=t^{1/6}M$. Every limiting $M$ has $M^6=1$ on the grid, forcing $M=cZ$, $c^6=1$. Indeed in $(ax+by+c)^6$ reduced modulo $x^5-1,y^5-1$ the $x^2y^4$ coefficient rules out $ab\ne0$, then the second power coefficient rules out a nonconstant term together with a nonzero constant, and $x^6=x$, $y^6=y$ exclude the remaining nonconstant cases. Consequently $A',B'\to0$. At each such limit the scaled equations have injective differential in $A',B',M$, by evaluating on the grid and then using coprimality. The implicit function theorem on independent equations and the known solutions imply that for all sufficiently small $t\ne0$ **only** $A=B=0$ occurs in this neighbourhood.

For fixed such $t$ the split-plane incidence in the full equation space near this solution is smooth (restriction onto the plane is surjective) and projects immersively by the same injectivity. The six choices of sixth root have the same image. Compactness in the fixed closed graph neighbourhood, with $\ell$ bounded by its sixth power, excludes any other limiting solutions as the equation approaches $F_{f_t}$. In particular any tangent to this local split locus has restriction in
\[
                 G\cdot S_1+H\cdot S_1+Z^5 S_1,                                           \tag{M}
\]
where $S_1$ denotes plane linear forms. Its values on the grid are linear evaluations. This will provide a transverse escape from the **actual** split locus.

### 5.2. Only six periods for the chosen local subspace

Let $T$ rotate $z$ by $\zeta_6$, $U$ rotate $Y$ by $\zeta_5$, and at $f_t$ only let $S_\xi$ rotate $X$ by $\xi\in\mu_5$. Take an integral matching cycle $\delta$ in the ball at $(x,y)=(1,1)$ with nonzero constant test period, and the homology idempotent $e_1=\frac16\sum_{j=0}^5\zeta_6^{-j}T_*^j$. Put
\[
                E_\xi=\sum_{b=0}^4 U_*^b (S_\xi)_* e_1\delta .
\]
These five vectors are independent by the disjoint ball decomposition, defined over $K_0=\mathbf Q(\zeta_6)$, $U$-invariant and of deck eigenvalue $\zeta_6$. Transport them flatly on a small smooth neighbourhood of $f_t$ in the 28-dimensional ternary sextic space. Here $T,U$ persist, though $S_\xi$ need not. Use **unnormalized** tube periods (or residues throughout), so the coefficient field of the flat vectors is not changed.

For $w\in\mathbf C^5$ put $v(w)=\sum w_\xi E_\xi$. In a degree-six double-pole numerator, $U$-invariance requires the exponent of $Y$ to be $4$ modulo $5$ because the volume contributes one. Pairing with $v(w)$ requires the exponent of $z$ to be zero modulo six, hence zero here. Terms $y^4vP$ have zero period identically by $\partial_y F_f=5vy^4$ and integration of $\partial_y(P/(z^6-F_f))$ on the closed tube, with $P$ independent of $y$. Thus the only tests needed in $Z=1$ are
\[
                   y^4 x^p u^q,\qquad p,q\ge0,\ p+q\le2.                                 \tag{N}
\]
Call their six periods $\Phi(f,w)$. For $\overline{v(w)}$ the opposite deck eigenvalue requires $z$ exponent $4$ modulo six simultaneously with $Y$ exponent $4$ modulo five, which is impossible in degree six. All its $F^3$ periods therefore vanish automatically. Simple poles are included by multiplying the numerator by the equation.

At $w^0_\xi=\xi$ one has $\Phi(f_t,w^0)=0$: rotation contributes $\xi^{p+1}$ from the test and volume, and $\sum_{\xi\in\mu_5}\xi^{p+2}=0$. This special complex vector is **not** being asserted rational. At this point there is still a split plane.

### 5.3. Submersion and a direction transverse to every nearby split plane

Take the velocity $R=x^n u^m$ homogenized to degree six in $f$. Differentiation on a fixed tube gives $2R(z^6-F_{f_t})^{-3}$ times the test. The rotation sum is zero unless $n+p\equiv3\pmod5$. We will only use $1\le n\le3$, so the surviving blocks have $n+p=3$. All entries in such a block are a common nonzero constant times the following local moment for $l=q+m$.

At $(1,1)$ take $g=x^5-1+u^5$, $h=y^5-1+2v^5$; then $D=z^6-ug-vh-t$ and
\[
     x^3 y^4\frac{\partial(x,y)}{\partial(g,h)}=\frac1{25}(1+g-u^5)^{-1/5}.
\]
Ignoring common constants, the required moment is the derivative in $t$ of the double-pole integral with numerator $u^l(1+g-u^5)^{-1/5}$. Put $a=1/6$ and $I_j=\int (ug)^jD^{-2}$ with coordinate volume. Then $I_0=c t^a$, $c\ne0$, $I_j'=-j I_{j-1}$ by integration by parts, and scaling gives
\[
                I_j=c\frac{(-1)^j j!}{(1+a)_j}t^{a+j},
\]
where $(b)_j$ is the rising factorial. Only equal $u,g$ exponents contribute by the reciprocal circle action. The first such term has $j=l$ and coefficient $(-1)^l(1/5)_l/l!$; all others have $j\ge l+5$. The convergent scaled expansion therefore gives the differentiated entry, up to one common nonzero factor,
\[
              t^{a-1+l}\big(C_l+O(t^5)\big),\qquad C_l=a\frac{(1/5)_l}{(a)_l}.              \tag{O}
\]
This calculation is on a sector, for instance $t>0$ small; no derivative of a moving density was dropped, since $g,h$ here are independent of $t$.

For each $p=0,1,2$ choose $n=3-p$, $m=0,\ldots,2-p$. After removing row and column powers of $t$, the three blocks have leading matrices $(C_{q+m})$ of sizes $3,2,1$. In sizes $1,2,3$ their determinants are respectively
\[
              \frac16,\qquad -\frac1{175},\qquad \frac{75168}{17208953125}.
\]
For example the first five moments are $1/6,1/5,36/175,2376/11375,228096/1080625$. Thus $\mathrm d_f\Phi$ is onto for small nonzero $t$. Moreover for $p=1$, $n=2$, the alternative columns $m=1,2$ have leading determinant $C_1 C_3-C_2^2=-216/398125$. Hence there are constants $b_1,b_2$ (for each fixed $t$) such that
\[
                    R=x^2+b_1x^2u+b_2x^2u^2\in\ker \mathrm d_f\Phi(f_t,w^0).
\]
All other blocks vanish by the rotation condition. Its grid values $x^2$ are not linear evaluations, so it is outside (M).

The holomorphic implicit function theorem now gives a genuine arc in $\Phi(f,w^0)=0$ with this velocity, leaving the local split locus. Choose a nearby point $f'$ on the arc still smooth with surjective differential and **no** split plane in the fixed closed graph neighbourhood. These latter properties are open there. By the same submersion in $f$, every $w$ sufficiently close to $w^0$ has a solution $f$ near $f'$ retaining those properties. The field $K_0=\mathbf Q+\mathbf Q\sqrt{-3}$ is dense in $\mathbf C$; choose $0\ne w\in K_0^5$ in this open set. Then
\[
                   v(w)+\overline{v(w)}\ \in\ p_6 D_F(\mathbf Q)
\]
is rational by the two embeddings of $K_0$, nonzero by the distinct characters, and annihilates all $F^3$ periods by §5.2. Reality and Hodge decomposition make it a Hodge vector. The argument works for arbitrarily small $t>0$ with the subsequent perturbations arbitrarily small for each such $t$. This proves the claimed **local** counterexample. The markings may vary with $t$; there is no assertion of one marking persisting down a fixed punctured disc, or about split planes remote from $\Pi_0$.

### 5.4. Why these rational Hodge vectors are nevertheless algebraic

In fact the entire $U$-invariant primitive $H^4$ of a smooth fourfold (K) comes from a sextic surface. Write $Y_f=\{z^6=f(X,Z,u)\}\subset\mathbf P^3$; it is smooth, since any singularity would lift at $v=0$, $Y^5=Z^5$ to one of the fourfold. The divisor $v=0$ is the cone over $Y_f$ with vertex the $Y$-coordinate point. Blow up that point on the fourfold, with map $\pi$, exceptional $E$, and hyperplane pullback $H$. The strict transform $j:D\hookrightarrow\widehat X$ is the ruled resolution $q:D\to Y_f$. Its class is $H-6E$: in the chart $Y=1$ the equation solves for $v$ with leading term $z^6-f$ of order six. On $D$ the exceptional section has normal bundle $\mathcal O_{Y_f}(-1)$ and $H|_D=E|_D+q^*h$, $h$ the surface hyperplane class, by projection from the vertex.

For $\alpha\in H^2_{\rm prim}(Y_f)$ the class $j_*q^*\alpha$ is orthogonal to $E^2,H^2$, since $q_*(E|_D)^2=-h$ and $q_*(H|_D)^2=h$. By the blowup decomposition it descends to primitive cohomology of $X$, and is $U$-invariant. The intersection of two such classes is $-5\int_{Y_f}\alpha\beta$ by self-intersection and $q_*((H-6E)|_D)=1-6$. This yields an injection of Hodge structures with the indicated degree shift.

For the dimension check, a smooth sextic of dimension $n=4,3,2$ has Euler characteristic $6[t^n](1+t)^{n+2}/(1+6t)$, respectively $2610,-516,108$. Each nonidentity $U$ power fixes the vertex and the smooth hyperplane section $Y=0$ (there $\partial_Y F_f=0$, so singularity of the section would imply singularity of $X$). Its Lefschetz number is their Euler characteristic $-515$, by the finite-order fixed point formula, equivalently by an equivariant triangulation. Weak Lefschetz and duality give $b_4(X)=2606$ and trace $-519$ on $H^4$ for such a power. Thus the invariant dimension is $(2606-4\cdot519)/5=106$, primitive dimension 105, exactly $b_2(Y_f)-1$. The injection is onto that primitive invariant space. Rational Hodge vectors there come from rational $(1,1)$ classes on the surface, hence divisors by Lefschetz $(1,1)$, and the ruled correspondence gives algebraic cycles. In particular the failure above is specifically one of **recovery by a nearby split plane**, not of algebraicity.

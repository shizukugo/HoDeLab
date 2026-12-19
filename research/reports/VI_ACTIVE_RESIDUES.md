# M86 · Only the active fractional multipliers are needed

Use [M80](../proofs/vi-conductor.md) and [M81](VI_MULTIPLE_CYLINDERS.md), retain the vertex and truncation assumptions but omit the ring test. Let $K'$ be the conductor of the grouping by **all irreducible factors** of $H$. If there is only one, the nonconstant space is zero. The top functional tensor is unique for each center separately by its homogeneous free basis. Its active multipliers are the images of contractions against the other factor. Componentwise constancy of all the active multipliers suffices: compare in the common dual via §1 below. Indeed $R:J'$ consists of the grouped ring, whose degree-zero part is exactly all componentwise constants. Hence $\lambda$ kills $K'$ and the joint cylinder conclusion of M81 applies. When $\partial H\subset K$ this is checked by forming $\sum f_i\,dz_i/H$, $f_i$ the degree-$(d-1)$ lift of $q\partial_i H$ for each active $q$. This form is closed if and only if the residues are constant: take its exterior derivative at the generic smooth point of each component; conversely subtract the constants times logarithmic derivatives and use numerator degree $<d$. No integrality of individual Betti periods is postulated.

**Independent challenge.** The following argument and counterexamples are by RationalStein. They reject the converse for one functional and supply a precise injectivity repair.

**The simultaneous-multiplier identification is correct, but the claimed converse for a single $\lambda$ is false.** The problem is that applying base functionals to the $A$-valued multipliers loses information. There are actual rational Hodge classes exhibiting this failure even with $\nabla H\subset K$, smooth base surface, balanced cubic generators, and unobstructed period-tangent directions. There are also examples with irreducible $H$ and nonclosed active multiplier.

### 1. Where the equivalence breaks

Write $T=S/K$. The natural identification
$$
(R:J)_0/\mathbf C\simeq\operatorname{Hom}_A(T,A)_{-c}
$$
is valid, including its naturality under the use of $K\cap K'$. One elementary justification for the nonflat case is to choose common homogeneous monic annihilators $f(y),g(z)$ over $A$ for the finite modules in question. Change of rings through the free relative complete intersection $B=S/(f,g)$ gives
$$
\operatorname{Ext}^2_S(T,S(-d))
=\operatorname{Hom}_B(T,B)(\deg f+\deg g-d)
=\operatorname{Hom}_A(T,A)(2-d).
$$
The last equality uses the relative top-coefficient Frobenius pairing on $B$. All these identifications are natural with the common choice of $B$.

Consequently simultaneous multipliers do identify the intersection of the two $A$-valued spaces. But the evaluation map
$$
A_{2c}^{*}\otimes(D_K+D_{K'})
\longrightarrow S_{3c}^{*},\qquad
\beta\otimes\rho\longmapsto\beta\circ\rho
$$
need not be injective, despite being injective separately on each summand. Differences of $A$-valued outputs can disappear in the annihilator of $\beta$.

Thus active componentwise constants are **sufficient**, not necessary, for the cylinder-span conclusion.

### 2. A single sextic family demonstrating both failures

Take $x=(u,v,s,t)$, let
$$
Q=z^3+y^3+s^3+t^3+vz^2,\qquad K=(Q,y^3),
$$
and choose a general smooth sextic
$$
G=uB+vC
$$
with $B,C$ quintics in $x$. Define
$$
H_\tau=Q(Q+y^3)+\tau u y^5+(1-2\tau)u^2y^4,\qquad F_\tau=G+H_\tau.
$$
The ideal $K$ is vertex-free, a perfect $(3,3)$ complete intersection, and for every $\tau$
$$
H_\tau\in K,\qquad \nabla H_\tau\subset K.
$$
The vertex restriction is $(z^3+y^3)(z^3+2y^3)$, squarefree. For general $G$, the fourfolds at $\tau=0,1$ are smooth: off $u=v=0$ use Bertini, and on that subspace the restricted equation is the product of two smooth cubic surfaces. At their intersection $Q=y=0$, the differential of $G$ is nonzero because $B,C$ have no common zero on the base line.

Each fourfold contains the same smooth cubic surface
$$
\Pi=V(u,v,Q)\subset\mathbf P^5.
$$
Its primitive class $a=[\Pi]-\frac12h^2$ is nonzero and rational: otherwise the integral self-intersection of $\Pi$ would be $3/2$.

**Actual period annihilator.** Write
$$
F_\tau=u\big(B+\tau y^5+(1-2\tau)uy^4\big)+vC+Q(Q+y^3).
$$
The middle period of $\Pi$ kills all six factors in this presentation. Indeed deform either member of any pair while keeping its companion fixed; the complete intersection moves or remains fixed accordingly. Differentiate the identically zero pairing with pole-two residues. The resulting products span the required complementary degrees.

It follows that
$$
I_\lambda=(u,v,B,C,Q,y^3).
$$
For equality, the displayed ideal is a regular sequence with socle degree $12=3c$, and $\lambda\ne0$. In particular $K\subset I_\lambda$ and $(x)^9\subset I_\lambda$.

The base functional is proportional to the genuine primitive line-class functional of $V(G)$ for the line $u=v=0$: its annihilator is $(u,v,B,C)$, by the same complete-intersection argument on the surface. This is not an arbitrary complex tensor chosen to satisfy first-pole equations.

The unique nonconstant multiplier direction for $K$ is represented by
$$
q=\frac{Q+y^3}{y^3}.
$$
Indeed $qy^3=Q+y^3$, and in $R$,
$$
qQ=-\tau u y^2-(1-2\tau)u^2 y.
$$
Since $m=2$ and $\lambda\ne0$, this multiplier direction is active.

**At $\tau=1$, the claimed necessity fails.** Here
$$
H_1=(Q+uy^2)(Q+y^3-uy^2)=MN.
$$
Both cubics are irreducible, for example by their primitive linear presentations in $v$. Their vertex restrictions are coprime. The actual annihilator contains $K'=(M,N)$. Indeed $\Pi$ is exactly the cylinder on $M$ over the base line, so its primitive class belongs to the claimed cylinder span.

Nevertheless the active multiplier restricts on the two components to
$$
q|_M=1-u/y,\qquad q|_N=u/y.
$$
Neither is constant. Thus even the *only* active multiplier fails the proposed criterion, despite the actual class being a cylinder transfer.

**At $\tau=0$, closedness itself fails even when there are no factors to group.** Now
$$
H_0=Q(Q+y^3)+u^2y^4
$$
is irreducible. As a quadratic in $v$ it is primitive and has nonsquare discriminant $z^4 y^4(y^2-4u^2)$. The active $q$ is nonconstant on this irreducible hypersurface, since a degree-three polynomial $Q+(1-\gamma)y^3$ cannot be divisible by $H_0$. Hence its logarithmic form is not closed. The actual class is still represented by $\Pi$, but no transfer from irreducible factors of this $H_0$ can account for it.

These failures persist under variation: the surface $\Pi$ is fixed throughout the smooth parameter open. The whole period tangent $I_{\lambda,6}$ lifts by varying the six complete-intersection factors. In particular the usual polarized next-pole condition $\mu((I_\lambda^3)_{18})=0$ also holds. It cannot force closedness without additional hypotheses.

### 3. Isolated singularities and possible repairs

If $V(K)$ itself has only isolated singularities and $\nabla H\subset K$, perfection forces $K$ radical, so M80 already proves closedness of every multiplier. Smoothness of the **reduced support** is not enough: in the family above one may replace $Q$ by a general cubic; irreducibility at $\tau=0$ is open by the exhibited example, and smoothness of $V(Q,y)$ is then automatic.

If $\nabla H\subset K$ is omitted, even smoothness of $V(K)$ does not repair necessity. Take general cubics $M,N$, $F=G+MN$ as above, and $K=(M,N+uP_2)$ for a general quadric. The actual cylinder over the base line kills $K$, which is smooth, but its active multiplier restricts to $N/(N+uP_2)$ on $M=0$, nonconstant.

There is a precise positive repair to the intersection argument. Let $W\subset A_{2c}^*$ be the active base-functional space. Suppose the joint catalecticants
$$
W\otimes A_j\longrightarrow A_{2c-j}^*,\qquad
\beta\otimes b\longmapsto \beta(b\,\cdot)
$$
are injective for $0\le j\le\min(\max_i h_i,\max_i h_i')$, where $h_i,h_i'$ are generator degrees of $K,K'$. Then equality of the two period functionals forces equality of their $A$-valued lifts. Indeed evaluation on vertical degree $c$ first identifies their active base spaces and matches multiplier restrictions. Test a generator of the lower-maximum-degree ideal against an $A$-basis of the other quotient, of degrees at most $c$; each resulting output has degree at most that generator degree. Joint injectivity forces each output individually zero. The multipliers therefore descend to both quotients, and their degree-$c$ restrictions identify them.

For a single active base functional this amounts to an initial-degree bound on its annihilator. Without such a faithfulness hypothesis, the exact finite criterion remains $\lambda(K'S)=0$, not componentwise constancy of the original active multipliers.

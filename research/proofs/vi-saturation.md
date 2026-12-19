# M42 · Escaping the auxiliary point scheme: saturation of the low period kernel

**Aim.** Propagate the *whole* low annihilator, rather than guess components of an ambient complete intersection. Only the actual tangent and two ordinary ideal computations are used. They concern an infinitesimal obstruction, not an assumed algebraic representative. The resulting family of supports is the base of a varying vector bundle of equations; there is no supplied nodal limit, CI presentation, or fixed equation over the Hodge locus.

## 1. Statement

Fix a nonzero primitive rational middle Hodge marking on a smooth degree-$d$ hypersurface in $\mathbf P^{2n+1}$ with $n\ge2$, $d\ge2n+2$. Let $B$ be a reduced irreducible local Hodge branch in affine equation space. At smooth general points use [V5.27](v-tangent.md) with $m=n$: $W$ its **actual tangent**, $I$ the apolar ideal of the first period $\lambda=L_1$, $A=S/I$, $J=(F_i)$, $s=(n+1)d-2n-2$, $K=s-d$. Then $J_d\subset W\subset I_d$, $J\subset I$ and $A$ is Gorenstein of socle $s$.

Choose $1\le a<d/2$, $b=d-a$, $G=I_a\ne0$ at general points, $r=s+d-2a$. For $g\in G$ put
$$ U_g=\{u\in S_b: gu\in W\},\qquad V_g=(U_g,J)\subset S. $$
Suppose at general points for general $g\in G$ there is a fixed integer $i$ with
$$ d-1\le i,\qquad 2i+2\le r,\qquad (V_g)_i=S_i. \tag{A} $$
Set $t=i-d+2a$, $Q=(I_{t+1})$ (generated in that one degree). Check
$$ \dim\big((Q:J_i)_t/I_t\big)\le i. \tag{B} $$
Here the colon is against the whole degree-$i$ Jacobian space. It contains $I_t$ in degree $t$ by multiplication, and is contained in the saturation $Q^{\rm sat}$ because $J_i$ has empty projective base. Thus it suffices to bound the low saturation defect $\dim(Q^{\rm sat}_t/I_t)$ by $i$. In particular **zero defect suffices**. One natural range is $d-1\le i\le 2b-3$, where $t+1<d-1$ and the middle inequality in (A) holds. All tests refer to generic values on $B$, not to an incidental rank drop at its center.

**Conclusion.** At such a general point, for **every** $g\in G$ and every $j\ge1$,
$$ L_j(g^j S_{K+jb})=0. \tag{C} $$
Consequently the marking is supported modulo the ambient power on the explicitly defined scheme $Y_F=X_F\cap V(G)$. This works without requiring that the Hodge scheme itself be reduced. In particular:

* For fourfolds this proves algebraicity, and supplies a nonzero rational normal-function singularity in the complete degree-$a$ system under the hypotheses of [V5.11](v-singularity.md). If $G$ has no common divisor, it gives the surface components themselves, of total degree at most $da^2$.
* In all dimensions $\dim Y_F\ge n$. If $\dim Y_F\le n+1$ the marking is algebraic. For $\dim Y_F=n$, it is recovered from the $n$-dimensional components and the ambient power, with total component degree at most $d a^n$. For instance $n-1$ equations in $G$ cutting properly on $X_F$ suffice for algebraicity.
* These algebraicity conclusions specialize to the original marked fiber. They do **not** depend on retaining the dimension of the base of a newly computed, possibly larger, period kernel on that fiber.

When the actual codimension equals the period rank generically, (A) holds with $i=d-1$ for all $g$ since $W=I_d$. Condition (B) then involves only $I_{2a-1}, I_{2a}$ and $J_{d-1}$. No upper bound on the actual codimension occurs. In particular it suffices that $(I_{2a})$ be saturated in degree $2a-1$ modulo the known part $I_{2a-1}$. Equality of tangent and actual codimensions is **not** deduced from smoothness of the reduced branch.

## 2. Rank floor independent of cap conjectures

Let $T$ be a nonzero functional of degree $r$ killing $J_r$. The degree-$i$ catalecticant has rank at least $i+1$ if $i\ge d-1$ and $2i+2\le r$. Otherwise the apolar Gorenstein quotient $D$ of $T$ has $h_i\le i$. By [Green's hyperplane restriction theorem as in V5.39](v-compression.md), a general linear form $l$ gives $(D/lD)_i=0$: the Macaulay expansion is a sum of $h_i$ unit binomials. The quotient is generated in degree one, so multiplication by $l$ is surjective onto every degree from $i$ on. Symmetry $h_i=h_{r-i}$ forces equal dimensions throughout that interval, in particular multiplication by $l$ is an isomorphism across degrees $i,i+1,i+2$. On $D_i$ the operators $M_x=l^{-1}x$ for the variables commute: multiply twice by $l$ and use commutativity of multiplication and injectivity. A common eigenfunctional $\chi$ exists over $\mathbf C$ by simultaneous triangularization, with eigenvalue vector $z$ satisfying $l(z)=1$. For $P\in S_{i-1}$,
$$ \chi(xP)=\chi(M_x(lP))=x(z)\chi(lP). $$
Iterating gives $\chi(R)=R(z)\chi(l^i)$ for all $R\in S_i$, with $\chi(l^i)\ne0$. But $J_i$ is zero in $D$ and has no projective base point by smoothness. Contradiction. This is a lower bound on one functional, not a monomial comparison assumption.

## 3. Prolonging the good directions and swapping factors

Work over a smooth rank-constant open of the reduced branch. Fix $g$ in a general fiber of $G$ and extend it locally holomorphically in this kernel bundle. The section is selected **before** any differentiation. Set $T=L_2(g^2\,\cdot)$ of degree $r$. It kills $J_r$: the pole identity differentiates a numerator divisible by $g^2$, leaving a factor $g\in I$. For $u\in U_g$ the velocity $gu$ lies in $W$. Differentiating the identity $\lambda(gR)=0$ with fixed $R\in S_{s-a}$ gives
$$ (n+1)T(uR)=\lambda(\dot g(gu) R). \tag{1} $$
There is no differentiation along a merely linearized Hodge direction. No uniqueness of the lift of $g$ is needed.

It follows for $P\in (V_g)_i$ that $T(P\,\cdot)$ on $S_{r-i}=S_{s-t}$ has a unique representative $\phi(P)\in A_t$ via $\lambda$. Indeed multiply (1) by the missing monomial factors on the test side; for $J_i$ use zero. A sum of representations is independent of its presentation by the perfect pairing in $A$. The same holds one degree later. By (A) both domains are full, and by uniqueness $\phi_{i+1}(xP)=x\phi(P)$ for every variable $x$.

For any degree-$(i-1)$ monomial $R$ this gives
$$ x\phi(yR)-y\phi(xR)\in I_{t+1} $$
using any polynomial representatives. Swapping one variable at a time between two degree-$i$ monomials therefore gives
$$ P\phi(P')-P'\phi(P)\in Q \qquad(P,P'\in S_i). \tag{2} $$
The use of the full domain at this step is essential. For $P'\in J_i$, $\phi(P')=0$ in $A_t$. Equations (2) and $S_i I_t\subset Q$ show that the image of $\phi$ lies in the quotient of (B). Its dimension is precisely the degree-$i$ catalecticant rank of $T$ by the perfect pairing with $S_{s-t}$. The rank floor and (B) force $T=0$.

The conclusion holds for general $g$ and extends by polynomiality to every $g\in G$. Rank-constant spaces here can be obtained by shrinking the branch: (A) is a statement about the general fibers of a finite-rank holomorphic kernel on the total space of $G$; on charts of constant rank the image and colon in (B) are ordinary matrices. Equivalently take the hypotheses throughout a dense smooth open, with (A) on a dense open of each fiber. This is not an assertion about an isolated tuple.

## 4. The higher equations cost nothing more

At this point (1) shows $\dot g(gu)\in G$ for every $u\in U_g$, for every lift. Suppose (C) established for $j-1\ge2$ on the same open and all $g$. Differentiate it with fixed test in $S_{K+(j-1)b}$ along $gu$, $u\in U_g$. The derivative of the numerator pairs with $g^{j-2}\dot g(gu)$, which vanishes by polarizing the preceding identity on the whole linear space $G$. Hence $L_j(g^j\,\cdot)$ kills the multiples of $U_g$. It kills $J$ by the pole reduction using the preceding identity. Its degree $K+jb$ is at least $r\ge i$, so (A) makes the functional zero for general $g$, then for all $g$ by polynomiality. This proves (C) by induction on the same open, with no new incidence or genericity choices.

Polarize (C) in $G$ and expand the periods of all equations in $F+G S_b$; as in V5.27 all mixed terms vanish and lower poles are obtained by multiplying by powers of the varying equation. Thus this entire local linear system is Hodge, not merely tangent to the Hodge locus. The open where a Veronese block is nonzero recovers the original point, with the target restriction in [V5.20](v-radon.md). Apply [V5.30](v-density.md) to a basis of $G$ (the open argument does not require a prescribed number of generators or a proper CI). It gives support modulo the ambient power on $Y_F$. There is no assertion that $g$ stays fixed as the starting $F$ moves in $B$.

## 5. Geometric extraction and specialization

A base of dimension below $n$ has no homology in degree $2n$, contradicting the nonzero primitive marking. For dimension $n$ use the top-dimensional integral components; choose $n$ general linear combinations of elements of $G$ cutting properly on $X_F$ by avoiding successive components, so Bézout bounds their total degree by $d a^n$. For dimension $n+1$, use the image from resolutions, Hodge splitting and Lefschetz $(1,1)$ as in V5.30. In dimension four, any nonzero $G$ gives dimension at most three, and the no-common-factor argument of [V5.21](v-radon.md) works verbatim for $a<d$.

In the bounded component case, proper relative Chow spaces of the indicated degrees and local discreteness of transported integral homology classes specialize the rational span and the bound, as in V5.21. In the $n+1$ case one can either use Baire and proper Chow spaces, or specialize the supporting equations when they remain proper. For the first method, choose a small simply connected marking chart, and enumerate finite lists of relative Hilbert polynomials of $n$-dimensional subschemes and tuples of rational coefficients. On each product of the projective relative Hilbert spaces the required homology equality is constant on connected analytic components, by flatness of the universal families; their leading cycles give the indicated classes. The good union of components is closed and locally finite as a union of analytic components, and its proper image in the irreducible branch is closed analytic. The countably many images cover a nonempty open by the general-point argument. Baire gives one containing an open, hence the whole irreducible branch after choosing an irreducible representative. This proves specialization without a uniform degree hypothesis and gives a fixed relative Hilbert incidence dominating the branch. It never propagates algebraicity from just one special fiber. In dimension four one may more directly specialize any nonzero $g$ along convergent projective limits via [V5.2](v-propagation.md); all moments are closed, so V5.11 applies at the original fiber under its stated hypotheses.

**Limits.** Large actual codimension is permitted, but absence of low annihilators is not remedied. Nor do (A)–(B) follow solely from knowing that $g$ is a first annihilator. When $t+1\ge d-1$, $Q^{\rm sat}=S$ and the saturation relaxation can lose all force. The hypothesis is a small **defect**, not a small parameter codimension.
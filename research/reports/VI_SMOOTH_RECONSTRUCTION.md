# M40 · From two period levels to a moving algebraic representative on the input fiber

**Internal research manuscript.** No nodal degeneration or algebraic representative of the input is assumed. This is a sufficient test, not the general rational Hodge conjecture. It allows a non-complete-intersection period ideal. The construction uses a complete intersection of **points in the ambient space** from the first period kernel. These points are not required to be on the hypersurface. A pole identity forces the relevant ones onto it with prescribed tangency. The proof then constructs middle-dimensional cycles.

## 1. Intrinsic test

Let $X=V(F)\subset\mathbf P^{2n+1}_{\mathbf C}$ be smooth of degree $d$, $n\ge2$. Let $0\ne\alpha\in H^{2n}(X,\mathbf Q)_{\rm prim}\cap H^{n,n}$. Put $N=2n+2$, $S=\mathbf C[x_0,\ldots,x_{N-1}]$, $s=(n+1)d-N$, $K=s-d\ge d$. With one tube normalization use
$$ \lambda(P)=\int_\alpha\operatorname{Res}\frac{P\Omega}{F^{n+1}},\qquad
 \mu(P)=\int_\alpha\operatorname{Res}\frac{P\Omega}{F^{n+2}},\quad
 I_j=\{u\in S_j:\lambda(u S_{s-j})=0\}. $$
The numerators are of degrees $s,s+d$ respectively. These are actual periods, not arbitrary choices of representatives of a graded Jacobian quotient. As in [PS1](../proofs/iv-period-square.md), $\lambda\ne0$, $F_i=\partial_iF\in I_{d-1}$, and
$$ (n+1)\mu(F_i U)=\lambda(\partial_i U),\qquad U\in S_{s+1}. \tag{1} $$

Choose a positive degree $a$, a nonzero $L\in I_a$, and $2n$ forms $r_j\in I_{u_j}$ satisfying
$$ 2a\le u_j\le d-2a,\qquad \sum_{j=1}^{2n}u_j\le nd. \tag{2} $$
Assume $Z=V(L,r_1,\ldots,r_{2n})$ is a transverse projective complete intersection of points. Assume $L=\prod_{k=1}^t P_k$ with distinct smooth irreducible factors of degrees $p_k$, each two meeting transversely and no third containing a component of their intersection. For one factor only smoothness is required. The proof also works if the components are normal and the indicated crossing properties hold generically along every codimension-one intersection inside a component, with no multiple pairwise divisors; extension of the coefficient across the remaining codimension at least two then uses normality.

Test the following finite next-pole equations, with $J_0=(r_1,\dots,r_{2n},L)$:
$$ \mu(Lr_j S_{s+d-a-u_j})=0\quad\forall j,\qquad \mu(L^2 S_{s+d-2a})=0. \tag{3} $$
One may instead assume the second-jet test $\mu(I_d I_d I_K)=0$. It follows, for example, if the scheme of marked period equations is smooth at the input, or if every tangent vector to those equations lifts to second order. Smoothness of its reduction alone does not suffice. Only (3) is essential in this manuscript.

**Theorem.** Under these hypotheses $\sum u_j=nd$, and after ordering increasingly, $u_i+u_{2n+1-i}=d$ for $1\le i\le n$. For some nonempty subset $A\subset\{1,\ldots,t\}$ there is an identity
$$ F=\sum_{i=1}^n f_i g_i+P_A B,\qquad P_A=\prod_{k\in A}P_k,\qquad
 (f_1,g_1,\ldots,f_n,g_n)=(r_1,\ldots,r_{2n}) \text{ as ideals}, \tag{4} $$
with homogeneous complementary degrees. The input is in the **rational span** of the primitive classes of the scheme-theoretic complete intersections
$$ Y_k=V(f_1,\ldots,f_n,P_k)\subset X\quad(k\in A). $$
These schemes need not be smooth. No assertion that $L$ or the $r_j$ are fixed over a Hodge branch is made. The test uses neither a bound on its codimension nor a degeneration. The hypotheses are algebraic equalities and open conditions on forms computed from the periods, not assumptions on the existence of a cycle pairing with $\alpha$.

## 2. Evaluation duality and the role of second jets

Write $\Delta=\sum u_j-nd\le0$, $q=K+a+\Delta=\sum u_j+a-N$. The ring $S/J_0$ is saturated. In a chart containing $Z$ let $E_j$ be degree-$j$ evaluations on $Z$ (zero for negative degrees). The first differences of their ranks are the coefficients of the product of strings of lengths $a,u_1,\dots,u_{2n}$. This follows by artinian reduction by the chart linear form. The socle of that reduction is in degree $q+1$. In particular $E_{q+1}=\mathbf C^Z$ and $E_q$ is a hyperplane with relation $\nu$ nonzero at every point. Indeed, if a point idempotent first occurred in degree $j\le q$, its image in $E_j/E_{j-1}$ would be a nonzero socle element because multiplication by each chart coordinate sends it back into $E_j$. This contradicts the complete-intersection socle. Symmetry and multiplication now give
$$ E_j^\perp=\operatorname{diag}(\nu) E_{q-j}. \tag{5} $$
These arguments also apply with a linear $L$. As $s\ge q+1$, we have unique weights $w_z$ with $\lambda(P)=\sum_Z w_z P(z)$, since $J_0\subset I$.

To prove the alternative jet implication, take a degree-$(d-1)$ linear combination of the partials nonzero at all points of $Z$, possible by smoothness and finiteness. Adjoin it to $J_0$; the resulting artinian complete intersection has socle $q+d-1$. The test-polynomial degrees in (3) are at least $s+a\ge q+d$ by (2). Thus these spaces are spanned by multiples of $L,r_i$ and that polar. Each of the resulting three generator factors lies in $I$ with degree at most $d$, and the remaining monomial can be split to fill slots $d,d,K$. Hence $\mu(I_d I_d I_K)=0$ implies (3), without any condition on higher minimal generators of $I$. The implication from actual second-order lifts follows by the fixed-tube derivative and polarization in PS1. In fact for (3) one need only test the two directional slots from $(J_0)_d$ with the third slot in $(J_0)_K$: terms with a polar are zero by (1), as differentiating a product of two ideal factors leaves one in $I$.

## 3. Recover tangencies, not just vanishing points

By (3), $(n+1)\mu(L\,\cdot)$ kills $J_0$ in its test degree $s+d-a$, hence factors through evaluations with weights $v_z$. Apply (1) to $U=L R$ for arbitrary $R$ of degree $s+1-a$. These tests interpolate independently, since $s+1-a\ge q+1$. The terms $L\partial_iR$ vanish against $\lambda$. Thus
$$ v_z\nabla F(z)=w_z\nabla L(z)\quad(z\in Z). \tag{6} $$
In particular where $w_z\ne0$ the gradients are proportional and nonzero. Homogeneous Euler then puts that point on $X$. This implication does not assert that every point of $Z$ lies on $X$.

Independently $F_i\in I_{d-1}$ says $w_z F_i(z)$ annihilates $E_{K+1}$. By (5) there are homogeneous forms $H_i$ of degree $a+\Delta-1$ (all zero in negative degree) with
$$ w_z\nabla F(z)=\nu_z H(z),\qquad H=(H_0,\ldots,H_{N-1}). \tag{7} $$
At **all** points, including zero weights, $H\wedge\nabla L$ is zero. The minors have degree $2a+\Delta-2<\min u_j$. By saturation and the displayed generators of $J_0$, they are divisible by $L$.

On the smooth part of each component $P_k=0$ away from the others, $H$ is proportional to $\nabla P_k$. The minors with $\nabla P_k$ vanish on the whole component by density. The gradient cover gives a section $h_k$ of $\mathcal O_{P_k}(a+\Delta-p_k)$ with $H=h_k\nabla P_k$ there. At the generic intersection with $P_l$ the two independent gradients force both corresponding coefficients to vanish. Transversality makes the divisor cut by $P_l$ reduced there; no irreducible divisor is counted twice by the no-triple-component hypothesis. Dividing $h_k$ by $L/P_k$ therefore gives a regular section of $\mathcal O_{P_k}(\Delta)$, since there are no codimension-one poles on the normal variety. If $\Delta<0$ all these sections vanish, forcing $H=0$ by degree, contrary to (7), smoothness and $\lambda\ne0$. Hence $\Delta=0$ and the sections are constants $c_k$. Again by degree this gives a polynomial identity
$$ H=\sum_k c_k (L/P_k)\nabla P_k. \tag{8} $$
No point of $Z$ is on two components, by transversality of the original complete intersection. Thus (7) and smoothness show that $w_z\ne0$ exactly on the complete subsets $Z_k=V(r_1,\ldots,r_{2n},P_k)$ with $c_k\ne0$. These indices form the nonempty $A$ in (4).

## 4. From tangency to a split equation

On the transverse finite complete intersection $Z_A=V(r,P_A)$ the equation $F$ vanishes, and its gradient is proportional to $\nabla P_A$ by (6). Write $F=\sum r_j V_j +P_A B_0$ by saturation. Differentiating at each point, the independence of the $dr_j,dP_A$ implies $V_j=0$ there. A second use of saturation gives
$$ F\in(r)^2+(P_A),\qquad F=\sum_{i,j}r_i M_{ij}r_j+P_A B, \tag{9} $$
where $M$ is symmetric with entry degrees $d-u_i-u_j$, negative degrees meaning zero.

Order $u_i$ increasingly. If $u_i+u_{2n+1-i}>d$ for some $i\le n$, the last $i$ forms cannot occur together in any product in (9), and can pair only with the first $i-1$ forms. Set the first $2n-i$ forms to zero, also $P_A,B$, and impose the $i-1$ row sums $\sum_{j>2n-i} M_{kj}r_j=0$ for $k<i$. These are at most $2n+1$ homogeneous equations of positive degrees in $\mathbf P^{2n+1}$, so have a common zero. There $F$ and every first derivative vanish, impossible. Thus the ordered pair sums are at most $d$ and their total forces equality.

The constant matrix blocks pairing each degree $u<d/2$ with $d-u$ must have full rank, and the middle-degree constant block must be nonsingular. One direct simultaneous argument is as follows. The number of forms of each low degree equals the number of its high complements. All higher-than-middle forms pair only with low ones. If the constant middle block is singular, diagonalize it and impose vanishing of all low forms, all middle forms except one null direction, $P_A,B$, and the coefficients paired with each low form in the gradient of (9). There are $2n+1$ equations, giving a singular point. If the constant matrix for degree $u$ has rank defect, choose a nontrivial null direction among the forms of degree $d-u$. More explicitly take the whole set of $t$ high forms of degree $\ge d-u$. They pair only with the $t$ low forms of degree $\le u$. For the rows of degree exactly $u$, the row equations in these $t$ high variables are dependent by the defect, since they use only the constant block. Vanishing of the other $2n-t$ forms, $P_A,B$, and at most $t-1$ independent row equations again forces singularity. All imposed coefficients have positive total degree $d-u_i$; this argument counts equations, not just expected dimensions.

Collect terms containing a low form as $\sum_{u_i<d/2}r_i G_i$. The replacements of the high forms by the $G_i$ are triangular when ordered by degree, with invertible constant diagonal blocks and lower-degree terms. They preserve the generated ideal together with the low and middle forms. Split the nondegenerate middle block into hyperbolic pairs over $\mathbf C$. This proves (4).

## 5. Identify the class and field of definition

For $k\in A$, put $B_k=(P_A/P_k)B$ and retain only the weights in $Z_k$ to obtain $\lambda_k$. The factors $(f_i,g_i,P_k,B_k)$ are a regular sequence: a common projective zero would make (4) singular. On $Z_k$ the gradient of $F$ is $B_k\nabla P_k$. Combining (7) and (8) gives
$$ w_z B_k(z)=c_k\nu_z (L/P_k)(z). $$
Consequently $\lambda_k$ kills $B_k S_{K+p_k}$: multiply the right hand side by the test, extend the sum to $Z$ by zeros, and use $\nu$ in degree $K+a=q$. It also kills the $r_i$ and $P_k$. It is nonzero by full interpolation. The socle of $(f,g,P_k,B_k)$ is $s$. By [PS3](../proofs/iv-period-square.md), the corresponding one-dimensional functional space is spanned by the middle period of $[Y_k]_{\rm prim}$. Thus $\lambda=\sum_{k\in A}\lambda_k$ is in their complex span. The nondegenerate primitive pairing and the residue isomorphism recover $\alpha$ in that same complex span. Since $\alpha$ and the cycle classes are rational, solving the linear system in rational Betti coordinates gives a rational solution. The primitive corrections are rational multiples of the algebraic hyperplane power. This proves algebraicity.

## 6. Scope, finite search and moving families

For fixed $n,d$ the tests involve finitely many degree lists. Given exact periods, the requirements on the forms, their factorization, the transverse point scheme, and (3) are polynomial equalities and constructible conditions on finite-dimensional spaces. They can be tested by elimination over the exact coefficient field with algebraic extensions. No numerical oracle or effective recovery of exact periods from approximations is presumed. Once a tuple passes, (5)–(9) and linear algebra supply representatives; if none passes, this is a failed criterion, not a failure of algebraicity. No Hilbert scheme of the sought middle-dimensional cycles is assumed nonempty in this test.

In the balanced case $d=2c$ with all $u_i=c$, (9) reduces to an ordinary nonsingular quadratic form in the $2n$ generators modulo $P_A$. For a general separated pair in [M38](VI_MOVING_CI.md), take $L=uv$ and the other factors $f_i,g_i$ as $r$. They annihilate the difference by PS3. The node-free **input** has $Z=V(f,g,uv)$ transverse when the two sections are sufficiently close general separations of the original $w$, and $u,v$ are smooth transverse for general $L$-direction; this follows from transversality at the original grid, compactness and Bertini. Conditions (2) hold and [M39](../proofs/vi-ci-rank.md) gives the jet hypothesis. This verifies that the test covers genuine high-relative-codimension germs. Unlike M38, the proof of this theorem does not assume any limiting equation. The test is not known to hold on arbitrary Hodge loci. In particular an absence of low-degree annihilators is a real obstruction.

For relative application take a simply connected chart of a locally Hodge marking on a connected smooth complex algebraic parameter variety, and assume that the test passes throughout some nonempty parameter open. The degree lists and the active subsets are finite; the rational coefficient tuples are countable. The product of the projective relative Hilbert schemes of the finitely many possible complete-intersection Hilbert polynomials, with an ambient correction, has on the universal cover a closed union of connected components with any prescribed flat rational equality. Proper analytic image and Baire category give one fixed tuple whose incidence fills the connected cover. A generically dominating algebraic component is obtained on the finite marking cover when the marking has finite orbit: on this cover transport makes the equality constant on connected incidence components. A multisection and trace give a rational relative cycle on a dense open, followed by proper specialization. No implication from a single isolated algebraic member to every other member is used.
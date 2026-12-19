# M44 · Negative-degree transfer and all linear and quadratic annihilators

This argument was proposed independently by DepthCheck. It distinguishes an apolar fact from its application at smooth general points of a marked period scheme. The input is **not** a complete-intersection presentation of the period ideal. There is no upper bound on the ratio of the marked codimension to the dimension of equation space.

## 1. Low-degree computation of the obstruction

Take the notation of [M42](vi-saturation.md), $N=2n+2$, $D=d-2$, $n\ge2$, $d\ge2n+2$. Thus $s=(n+1)D$. These first statements hold for *any* nonzero functional $\lambda$ of degree $s$ with $J\subset I=\operatorname{Ann}\lambda$, where $J$ is base-point-free in degree $d-1$. Put
$$ 1\le a<d/2,\quad k=s-a,\quad e=d-2a,\quad H_j=(I_{\le j}),\quad C=S/H_{a+1},\quad \mathfrak m=(x_0,\ldots,x_{N-1}). $$
For every integer $E>0$, $p=a+E$ there is a canonical identification relative to $\lambda$:
$$ \mathcal P_E=(S_{s+E}/I_k S_p)^*\ \simeq\ \operatorname{Hom}_S(\mathfrak m^p,C)_{-E}. \tag{1} $$
Indeed for $T\in\mathcal P_E$, $P\in S_p$ define $\phi(P)\in A_a=C_a$ by
$$ \lambda(\phi(P)R)=T(PR)\qquad(R\in S_k). $$
Existence and uniqueness use $A=S/I$ Gorenstein. Then $x\phi(yU)=y\phi(xU)$ in $C_{a+1}=A_{a+1}$ for $U\in S_{p-1}$, by testing against all $S_{k-1}$. These exchanges generate the relations of the monomial generators of $\mathfrak m^p$: at each common product monomial its degree-$p$ divisors are connected by single swaps. Conversely any such map defines $T$ by this formula, since the same swaps remove dependence on the splitting; it kills $I_k S_p$. No choice of high minimal generators is necessary.

For $v=\phi(P)$ and $1\le j\le k$ these exchanges give, in polynomial representatives,
$$ v I_j\subset H_{\max(a+1,j-E)}. \tag{2} $$
For $j\le p$ exchange $j$ factors of a monomial $P$ with a member of $I_j$; its image with the remaining factors is zero since $T$ kills all multiples of $I_j$ in the indicated top degree. For $j>p$ split a member of $I_j$ into degree-$p$ factors times complementary monomials. Exchange to obtain $P$ times their total image, which lies in $I_{j-E}$ by pairing with $S_{s-j+E}$. At a projective point of $V(H_{a+1})$ choose the first $j$ at which some annihilator is nonzero there. Such $j\le d-1\le k$ exists. Equation (2) forces $v$ to vanish. Thus $(\sqrt{H_{a+1}})_a=I_a$ suffices for $\mathcal P_E=0$ for every $E>0$. The radical condition concerns the **early** ideal, not a saturation after inserting the Jacobian. If $H_{a+1}$ has depth at least two in the sense $\operatorname{depth}_{\mathfrak m} S/H_{a+1}\ge2$, then all negative maps in (1) vanish as well: a homomorphism is multiplication on the punctured cone, and depth two extends that homogeneous function to the entire cone, which has no negative degrees.

## 2. The last prolongation has two disjoint rank costs

Suppose some $\mathcal P_E$ is nonzero for $E\ge e$, and choose the largest such $E$. It exists since the quotient vanishes in degrees above $2s$ by the Jacobian regular sequence (or by $N$ general degree-$(d-1)$ members). Choose nonzero $T$ there. Let $t_j$ be the Hilbert function of its apolar algebra of socle $r=s+E=k+p$; $h_j$ that of $A$.

Every image $v=\phi(P)$ kills $T$. Otherwise
$$ T'(P Q)=T(\phi(P)Q),\qquad P\in S_p,\quad Q\in S_{k+E}, $$
defines a nonzero functional of degree $s+2E$. This time the exchanges work because $T$ kills $I_{a+1}$ in products of its top degree ($a+1\le k$). The result kills $I_k S_{a+2E}$: put the degree-$p$ factors on the side disjoint from $I_k$. This violates maximality. In particular
$$ t_p+t_a\le h_a. \tag{3} $$
Indeed $\operatorname{rank}\phi=t_p$, and the image lies inside $(\operatorname{Ann}T)_a/I_a$ since $T$ kills multiples of $I_a$. This second cost does not follow just from the dimensions of source and target of a general catalecticant.

Here is the strict-drop principle used below. For the Hilbert function $z$ of a homogeneous quotient containing $J$, if $m\ge d-2$ and $0<z_m\le m$, then $z_{m+1}<z_m$. By Green's restriction bound multiplication by a general $l$ is onto from degree $m-1$ to $m$ and in all subsequent degrees. If the next map is an isomorphism, put $M_x=l^{-1}x$ on degree $m$. For any $u=lP$ in that piece,
$$ M_xM_y(lP)=M_x(yP)=l^{-1}xyP=M_yM_x(lP). $$
A common eigenfunctional, as in M42, gives a point of evaluation killing the ideal in degree $m$, and in degree $m+1$ by extending via the inverse of $l$. This contradicts $J_{m+1}$ having no projective base. Thus for $t_k=t_p\le k$, apolar symmetry and iteration give
$$ t_j+p-j\le t_p\qquad(0\le j\le p). \tag{4} $$
All values through the socle are positive. No persistence of an ideal with uncontrolled high generators was assumed.

## 3. Quadrics in all dimensions

**Claim.** If $a=2$ and $I_2\ne0$, then $\mathcal P_{d-4}=0$. Thus no higher prolongation in this range exists. The implication for $a=1$ in the geometric application follows by taking all quadratic multiples.

Suppose otherwise and keep the last $T$ above; $p\ge D$, $r\ge(n+2)D-2$. We show
$$ t_2\ge\binom{n+3}{2}. \tag{5} $$
If the projective base of the quadrics annihilating $T$ has dimension at least $n+1$, this follows by taking $n+2$ linearly independent Noether-normalization coordinates on an irreducible component. Otherwise choose $n+1$ quadrics from the kernel, then $n+1$ elements from $J_{d-1}$, forming a regular sequence by successive general cuts. The resulting CI socle is $s+n+1$. Unless $(n,d)=(2,6)$, this is at most $r$ since $D\ge n+3$. A strict inequality is impossible, and equality forces the entire CI quotient, since every nonzero ideal meets its socle. Its degree-two value $\binom{2n+3}{2}-(n+1)$ is greater than the proposed bound.

For $(n,d)=(2,6)$ that CI has socle 15 and $r\ge14$. At equality its quadratic rank is 18. In the remaining case the functional is the CI trace multiplied by a nonzero linear form. Its quadratic rank equals the rank of multiplication from degree two to degree three by that form. The degree-three dimension of the CI is $56-3\cdot6=38$. On the hyperplane the images of the three quadrics contain a regular pair, since quotienting by the extra linear form can lower the codimension of their ideal relative to the hyperplane by at most one. Thus the hyperplane quotient in degree three has dimension at most $35-2\cdot5=25$. The rank is at least 13, proving (5) in this case too.

By (3),
$$ t_p\le\binom{2n+3}{2}-1-\binom{n+3}{2}=(3n^2+5n-2)/2\le k=(n+1)D-2. $$
The last inequality uses $D\ge2n$. At $n=2$ this gives $t_p\le10$, contradicting (4) with $j=2$, since $p\ge4$ and $t_2\ge10$. For $n\ge3$ a parallel base argument yields
$$ t_3\ge\binom{n+3}{3}. $$
Otherwise the cubic base has dimension at most $n-1$; $n+2$ cubics and $n$ Jacobian combinations have CI socle $2(n+2)+nD\le(n+2)D-2$. As above equality forces the CI, with a degree-three value $\binom{2n+4}{3}-(n+2)$ larger than the bound. Combining (4) at $j=3$ with $p\ge2n$ gives $t_3\le(3n^2+n+4)/2$, strictly below $\binom{n+3}{3}$ for $n\ge3$ (subtract and multiply by six to get $n^3-3n^2+8n-6>0$). This proves the claim.

## 4. Consequence for the actual Hodge germ

Assume the **generic actual codimension is equal to** $h_d$ on the reduced branch, so $W=I_d$ there. More generally it suffices that $I_a S_{d-a}\subset W$ on a rank-constant open. Take $I_a\ne0$. If $\mathcal P_{d-2a}=0$, then every $g\in I_a$ satisfies all the simultaneous moments of M42. Indeed (1) of M42 with $U_g=S_{d-a}$ shows the next obstruction kills $I_k S_{d-a}$, so is zero. Now $\dot g(gu)\in I_a$ for every $u$, and the higher polarization induction in M42 applies with no missing directions. Apply its geometric and specialization argument. For $a=2$ the apolar vanishing was just proved unconditionally. Thus all the quadrics in the general kernel propagate, including the entire subsystem generated by all linear annihilators since each of their degree-$d$ multiples lies in the quadratic subsystem. The support of the latter subsystem is computed from the common linear base by the same Radon argument.

In particular for fourfolds this gives algebraicity and a detecting singularity when the actual tangent contains the quadratic directions and a nonzero such kernel exists. For higher dimensions the base dimension condition for algebraicity is as in M42. No hypothesis is made that every Hodge locus is generically reduced as a period scheme. Neither (1) nor the failure of one upper estimate implies the existence of a nonzero obstruction in the actual Gauss–Manin derivative.
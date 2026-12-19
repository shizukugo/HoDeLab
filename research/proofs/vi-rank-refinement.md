# M51 · Recovering a moving kernel at arbitrary tangent excess, and the sharp asymptotic rank floor

**Problem.** The sufficient test of [M45](vi-unbounded.md) charges the missing directions for a general low equation. When that cost is large, can one instead recover a nonzero space of equations whose multipliers all lie in the actual tangent? The first result below answers this using a maximal-rank pencil and differentiation on its moving kernel. The second improves the leading constant in M45 optimally for arbitrary Jacobian-killed functionals. Neither proof uses a monomial comparison theorem.

## 1. Setting and finite statements

Let $X_F\subset\mathbf P^{2n+1}$ be smooth of degree $d\ge2n+2$, $n\ge2$, and let $\alpha$ be a nonzero primitive rational middle Hodge marking. Work on a smooth general open of a reduced irreducible local branch $B$ of its Hodge locus in affine equation space, away from other branches. Use [V5.27](v-tangent.md) notation:
$$
N=2n+2,\quad S=\mathbf C[x_1,\ldots,x_N],\quad
D_i=\dim S_i=\binom{i+N-1}{N-1},\quad D=d-2,
$$
$$
s=(n+1)D,\quad K=s-d,\quad
L_j(P)=\int_\alpha\operatorname{Res}\frac{P\Omega}{F^{n+j}},
\qquad P\in S_{K+jd}.
$$
Put $\lambda=L_1$, $I=\operatorname{Ann}\lambda$, $h_i=\dim(S/I)_i$, $J=(F_i)$ and $W=T_FB$. Thus $J\subset I$, $J_d\subset W\subset I_d$, and $S/I$ has perfect complementary pairings in socle degree $s$. The actual tangent excess is $q=\dim I_d/W$. Smoothness of the reduced branch does **not** assert $q=0$.

Fix $1\le a<d/2$ and put
$$
G=I_a\ne0,\quad b=d-a,\quad e=d-2a,\quad
k=s-a,\quad r_j=K+jb,\quad r=r_2=s+e=k+b.
$$
Define
$$
p_r=\dim S_r/(I_k S_b),\qquad
F^u:G\longrightarrow I_d/W,\quad g\longmapsto[gu],
\qquad
\delta=\max_{u\in S_b}\operatorname{rank}F^u.
$$
Also write $\rho_g=\operatorname{rank}(S_b\to I_d/W,\ v\mapsto[gv])$ and $q_*=\max_{g\in G}\rho_g$. Both $\delta$ and $q_*$ are at most $q$, but the two maxima need not coincide.

For $i=2,3$ let $R_i$ be any uniform lower bound on the degree-$b$ catalecticant rank of a nonzero degree-$r_i$ functional annihilating $J$. The same $R_2$ can always be used for $R_3$: contract a nonzero higher functional to degree $r$ by a suitable monomial. This preserves Jacobian annihilation and cannot increase its degree-$b$ rank. The same observation applies at every later pole. All hypotheses below refer to generic values on the branch; shrink to constant ranks for the finitely many spaces used.

**Moving-kernel theorem.** Suppose
$$
\delta<\dim G,\qquad p_r=0,\qquad \delta<R_3. \tag{1}
$$
Then the subspace
$$
G_*=\{g\in G:g S_b\subset W\}
$$
has dimension $\dim G-\delta>0$. For **every** maximal-rank $u$ one has $\ker F^u=G_*$. Every $g\in G_*$ satisfies
$$
L_j(g^j S_{r_j})=0\qquad(j\ge1). \tag{2}
$$
In particular the joint subsystem $F+G_* S_b$ stays Hodge locally. No upper bound on $q$ occurs.

The test $p_r=0$ can be replaced by $h_a<R_2$. Indeed a nonzero functional on that quotient kills $J$ since $k\ge d-1$, and has degree-$k$ rank at most $h_k=h_a$. Its degree-$b$ rank is the same by symmetry. Thus a convenient sufficient condition for (1) is
$$
\delta<\dim G,\qquad \max(h_a,\delta)<R_2. \tag{3}
$$
In particular, if $D_a\le R_2$, failure of injectivity of a general $F^u$ suffices.

For comparison, the whole-kernel conclusion $G_*=G$ follows under
$$
h_a+q_*<R_2 \tag{4}
$$
by M45's propagation proof with this rank floor. The point of (1) is that it can start without the small missing-direction hypothesis (4), and recovers the actual common kernel rather than just one successful equation.

## 2. The maximal-rank pencil and the second pole

Let $u$ have rank $\delta$ and put $G_u=\ker F^u$. Work over the open of maximal-rank pairs $(F,u)$; the $G_u$ form a vector bundle there. For $g\in G_u$ and any $v\in S_b$,
$$
F^v(g)\in\operatorname{im}F^u. \tag{5}
$$
Indeed extend $g$ locally as a kernel vector for $F^{u+tv}$ with the equation fixed, and differentiate. In particular $\rho_g\le\delta$ on $G_u$.

For $g\in G$ define
$$
C_g:I_d/W\longrightarrow I_k^*,\qquad
C_g([w])(P)=L_2(wgP).
$$
To see that this descends, extend $g$ holomorphically in the degree-$a$ kernel bundle on $B$. Differentiate $\lambda(gP)=0$ along $w\in W$, with $P\in I_k$ fixed at the starting point. The derivative of $g$ pairs to zero against $P$ by its membership in the complementary annihilator. Hence $L_2(wgP)=0$. This uses actual branch velocities, not arbitrary elements of $I_d$.

Symmetry gives $C_gF^v(h)=C_hF^v(g)$ for all $g,h\in G$. Thus for $g\in G_u$, $C_g$ kills $\operatorname{im}F^u$. By (5),
$$
L_2(g^2 vP)=0\qquad(v\in S_b,\ P\in I_k).
$$
This is the maximal-rank argument of [V5.39](v-compression.md), now with a moving kernel. Since $p_r=0$, the entire second test for $g$ vanishes. It vanishes on the whole kernel bundle over the maximal-rank open, not only at one tuple.

Fix such a tuple and extend $g$ along $B$ in this bundle with $u$ fixed. For $v\in S_b$ with $gv\in W$, differentiation of the first test gives
$$
(n+1)L_2(g^2 vP)=\lambda(\dot g(gv)P)\qquad(P\in S_k).
$$
Consequently $\dot g(gv)\in G$. There is no assertion that it belongs to $G_u$.

## 3. Vertical differentiation saves the missing rank

Suppose (2) holds through $j-1\ge2$ on the total moving kernel bundle. Fix a point $(F,u,g)$ there. With $F$ fixed, the tangent vectors to the bundle of pairs $(u,g)$ are precisely
$$
(v,\eta)\in S_b\oplus G,\qquad F^u(\eta)+F^v(g)=0.
$$
This is the actual tangent space since the kernel is a vector bundle on the maximal-rank open. The image of these tangent vectors in $G$ is
$$
P_{u,g}=\{\eta\in G:F^u(\eta)\in\operatorname{im}(v\mapsto F^v(g))\}.
$$
By (5) the image on the right is contained in $\operatorname{im}F^u$. Therefore
$$
\operatorname{codim}_G P_{u,g}=\delta-\rho_g. \tag{6}
$$

Differentiate the preceding test vertically along these pairs. It follows that the linear map
$$
G\longrightarrow S_{r_{j-1}}^*,\qquad
\eta\longmapsto L_{j-1}(g^{j-2}\eta\,\cdot)
$$
kills $P_{u,g}$, hence has rank at most $\delta-\rho_g$.

Now set $T=L_j(g^j\,\cdot)$. For $v$ in the codimension-$\rho_g$ subspace $U_g=\{v:gv\in W\}$, differentiation along $gv$ with the kernel section chosen in §2 gives
$$
(n+j-1)T(vP)=(j-1)L_{j-1}(g^{j-2}\dot g(gv)P)
\qquad(P\in S_{r_{j-1}}).
$$
The derivative belongs to $G$ by the second test. Thus the full degree-$b$ rank of $T$ is at most
$$
\rho_g+(\delta-\rho_g)=\delta.
$$
Pole reduction kills $J$: differentiating $g^j$ leaves at least $j-1$ factors of $g$ at the preceding pole. A nonzero $T$ contradicts $\delta<R_3$, by contraction to degree $r_3$ if necessary. This proves (2) inductively on the same open.

For fixed $u$, polarize (2) on the vector space $G_u$ and expand the pole-$n$ periods of equations in $F+G_uS_b$. All mixed coefficients vanish. Lower poles follow by multiplying their numerators by powers of the varying equation. The convergent expansions give actual local Hodge persistence. At an ordinary point of the reduced Hodge locus away from the other branches the resulting subsystem must be in $B$. Hence $G_u S_b\subset W$, giving $G_u\subset G_*$. The reverse inclusion holds by definition. This proves the moving-kernel theorem.

For (4), use instead the entire moving space $G$ from the start. The second rank is at most $h_a+\rho_g$ by the derivative of the first test on $U_g$. After its vanishing the derivative belongs to $G$, and ordinary polarization on $G$ gives upper rank $\rho_g$ at every subsequent pole. This recovers the stated whole-kernel criterion.

## 4. A two-degree rank floor

Let $T\ne0$ be any degree-$r$ functional killing $J$, and write $t_i=\dim(S/\operatorname{Ann}T)_i$. Choose integers $1\le l\le m\le b$ such that
$$
n(l-1)+(m-1)<e. \tag{7}
$$
Then
$$
t_b\ge
\min\left\{
\binom{l+n+2}{n+2}\frac{D_k}{D_{r-l}},
\quad
\binom{m+n+1}{n+1}\frac{D_k}{D_{r-m}}
\right\}. \tag{8}
$$
If $l\ge2$, equality in (7) is also permitted.

Indeed otherwise $t_b=t_k$ and normalized Hilbert monotonicity [V5.28](v-density.md) from $k$ to $r-l,r-m$ give
$$
t_l<\binom{l+n+2}{n+2},\qquad
t_m<\binom{m+n+1}{n+1}.
$$
By linear Noether normalization on a component of the projective base, the respective annihilator spaces have heights at least $n$ and $n+1$. Choose $n$ general degree-$l$ members, then one degree-$m$ member, then $n+1$ degree-$(d-1)$ partial combinations. These form a regular sequence: at each step avoid the finitely many maximal components of the preceding complete intersection, using the height bound for the current space and finally the empty base of the partials. The socle degree of the resulting Artinian CI is
$$
s+n(l-1)+(m-1)<r,
$$
contrary to survival of $T$.

At equality the CI maps onto the apolar quotient with the same socle degree, so is that quotient: any nonzero ideal in the CI meets its socle. For $l\ge2$ the degree-$l$ value of the CI is $D_l-n-\mathbf1_{l=m}$, since $l<d-1$ by the degree constraint. This is at least $\binom{l+n+2}{n+2}$: the difference $D_l-\binom{l+n+2}{n+2}$ is nondecreasing in $l$ by multiplication by a fixed variable on the omitted monomials, and at $l=2$ is $(n-1)(3n+6)/2\ge n+1$. This contradicts the first strict bound. The equality argument is not claimed for $l=1$.

Thus the ceiling of the right side of (8), maximized over admissible pairs, can be used for $R_2$, and by contraction for all later stages. The benefit over the single low degree in M45 is that the first $n$ equations can be substantially cheaper than the last one.

## 5. Optimal leading constant for fixed dimension

Fix $n$ and let $a=o(d)$. Put
$$
\gamma=\frac{n+1}{n+2},\qquad
C^{n+2}>(n+2)\left(\frac{n+2}{n+1}\right)^{2n+1},
\qquad
l=\lceil C d^\gamma\rceil,\qquad m=e-n(l-1).
$$
For sufficiently large $d$ these choices satisfy (7) and $l\le m\le b$. Since $m=d-o(d)$, $k\sim(n+1)d$, $r-l\sim(n+2)d$, $r-m\sim(n+1)d$, the two terms of (8), divided by $d^{n+1}$, tend respectively to
$$
\frac{C^{n+2}}{(n+2)!}\left(\frac{n+1}{n+2}\right)^{2n+1}
\quad\text{and}\quad \frac1{(n+1)!}.
$$
The first is strictly larger. Hence the uniform lower bound is
$$
t_b\ge (1-o(1))\frac{d^{n+1}}{(n+1)!}. \tag{9}
$$

The leading constant cannot be increased for arbitrary Jacobian-killed functionals. On the smooth Fermat hypersurface take $T$ to extract the coefficient of
$$
x_1^D\cdots x_{n+1}^D x_{n+2}^e.
$$
This has degree $r$, and all exponents are at most $D$, so the degree-$(D+1)$ partials annihilate it. Its apolar quotient is the monomial box with the indicated exponents, and its degree-$b$ rank is exactly
$$
[z^b](1+\cdots+z^D)^{n+1}(1+\cdots+z^e)
=\begin{cases}
\binom{b+n+1}{n+1}-\binom{a+n}{n+1},&a\ge2,\\
\binom{b+n+1}{n+1}-(n+2),&a=1.
\end{cases}
$$
For $a\ge2$ the first $n+1$ caps cannot be exceeded at degree $b\le D$; subtract the monomials exceeding the last cap. For $a=1$ all $n+2$ caps equal $D=b-1$, excluding just the pure powers. Both formulas give the leading term in (9). This sharpness calculation does **not** realize $T$ as the second period error of a rational marking.

For the whole kernel, (4) and (9) imply the sufficient asymptotic condition
$$
\limsup_{d\to\infty}\frac{q_*+h_a}{d^{n+1}}<\frac1{(n+1)!}
\qquad(a=o(d)).
$$
In particular, with $\theta=(n+1)/(2n+1)$, it suffices that
$$
\limsup_{d\to\infty}\left(
\frac{q_*}{d^{n+1}}+
\frac{(a/d^\theta)^{2n+1}}{(2n+1)!}
\right)<\frac1{(n+1)!}, \tag{10}
$$
using $h_a\le D_a$. One can replace $q_*$ by the larger actual excess $q$. The constant in (9) is optimal for the rank input, not an optimality assertion about the sufficient Hodge criterion (10).

For the moving subspace, (3) instead suffices whenever $\delta<\dim G$ and $\limsup\max(h_a,\delta)/d^{n+1}<1/(n+1)!$. In particular, for $a=o(d^\theta)$, $G\ne0$, and sufficiently large degree, a noninjective general $F^u$ suffices, with no restriction on $q$.

## 6. Growing dimensions and near-full actual codimension

Here is a range where the numerical hypothesis can hold at actual codimension tending to the full coefficient-space dimension, with the annihilator degree itself unbounded. It needs only the elementary single-degree bound [M45 (4)](vi-unbounded.md).

Take integers $u\to\infty$ and put
$$
n=4u,\qquad d=8u+2,\qquad a=u,\qquad b=7u+2.
$$
Thus $D=8u$, $k=32u^2+7u$ and $r=32u^2+14u+2$. In M45 take $l=2u$ and $m=\lfloor8u/3\rfloor+1$. Its socle constraint holds because
$$
(N-l)(m-1)+lD\le (6u+2)\frac{8u}{3}+16u^2<r.
$$
Therefore one has the uniform rank floor
$$
R_2=\left\lceil\binom{m+2u}{2u}\frac{D_k}{D_{r-m}}\right\rceil.
$$
The ratio $D_k/D_{r-m}$ tends to $\exp(-13/12)$: in its product of $8u+1$ factors the degree difference is $b-m=13u/3+O(1)$ and $k=32u^2+O(u)$. Meanwhile $D_a=\binom{9u+1}{u}$. Stirling's formula gives
$$
\lim_{u\to\infty}\frac1u\log\frac{\binom{m+2u}{2u}}{D_a}
=\frac13\log\frac{112^{14}}{3^{60}}>0,
$$
the strict inequality following from $112^7>3^{30}$. Hence $R_2>D_a$ for all sufficiently large $u$. In particular (3) holds for every such marking with noninjective general $F^v$, and (4) holds at zero excess.

To realize the growing range geometrically, split each of the $n+1$ binary summands of a Fermat equation into two factors. Take degrees $a,d-a$ in $n$ pairs and $d/2,d/2$ in the last pair. The complete intersection of one factor from each pair has a nonzero primitive rational class by the self-intersection calculation of [PS3](iv-period-square.md). Its period ideal is the CI of all $N$ factors. Their variations fill its period tangent $I_d$, so a transverse slice of the factor family fills the smooth envelope of the period equations. Thus this is a smooth full period germ with actual codimension $c=h_d$ and $q=0$. The same presentations persist on an open of that germ. The first nonzero annihilator degree is $a$ and its $n$ generators cut properly on $X$: after setting them to zero the remaining binary summand is not identically zero on any component.

Since the ideal has $N$ generators, each of degree at least $a$,
$$
\frac c{D_d}\ge1-N\frac{D_{d-a}}{D_d}
\ge1-N\left(\frac d{d+N-1}\right)^a\longrightarrow1.
$$
This proves nonvacuity at near-full relative codimension, not the existence of positive-excess examples of every possible size. The dimension is varying. If instead $n$ is fixed, $a=o(d)$ and $q=o(D_d)$, the existence of a nonzero degree-$a$ annihilator already implies $c\le D_d-D_{d-a}+q=o(D_d)$.

## 7. Support and scope

For either theorem take the recovered general subspace $L=G_*$ or $G$. The joint subsystem and the common-base argument [V5.30](v-density.md) give support modulo the ambient power on $X_F\cap V(L)$. As in [M42 §§4–5](vi-saturation.md), the support has dimension at least $n$; dimension at most $n+1$ implies algebraicity, and dimension $n$ recovers representatives from integral components of total degree at most $da^n$, allowing the ambient power. In particular a nonzero recovered subspace suffices for algebraicity on fourfolds.

At a special marked fiber take Grassmannian limits of the moving subspaces. The moment identities pass to the limit, and the algebraicity conclusions obtained generically specialize as in M42. Newly appearing special-fiber annihilators are not asserted to satisfy the tests.

Neither the rank floor nor the maximal-rank pencil supplies a first annihilator where none exists. If the general pencil is injective, the moving-kernel theorem gives no equation. If its rank condition holds, the theorem does not assert that every element of $G$ propagates unless the recovered subspace is all of $G$. The distinction between the actual reduced tangent and the tangent of the period equations remains essential throughout.

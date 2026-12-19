# VII.18 · The fixed character in every degree, and a norm bound for all rank-one split sextics

Let $C,D\subset\mathbf P^2$ be smooth curves of the same degree $d\ge3$, of genus $g=(d-1)(d-2)/2$, with equations $f,g_D$. Let $X:f(x)+g_D(y)=0$ and let $a\ne0$ be an integral primitive $(2,2)$ class fixed by scaling the second block by a primitive $d$th root. Here primitive first means perpendicular to $h^2$; no indivisibility assumption. Write $N=\int_Xa^2>0$. Then $a$ has a signed representative with denominator $d$ and cleared total degree at most $4dk$ for any integer

$$ k>2g-2,\qquad (k+1-g)^2>dN/2.$$

It is supported on the twist-$d$ join divisor. For $k>2g-2+3d+\sqrt{dN(2g+1)}$, one can take **one** irreducible surface ruled over a smooth curve, minus an ambient correction. Every one-block test of twist below $d$ misses $a$. These are rational-cycle results, not an integral Hodge assertion.

## 1. Integral transfer

Use the degree-$d$ cyclic surfaces $Y_f:u^d=f$, $Y_g:v^d=g_D$, their product blown up along $C\times D$ with blowup map $p$, exceptional inclusion $j$ and projection $\pi:E\to C\times D$. Use $m=[vx:\epsilon uy]$, $\epsilon^d=-1$. The base ideal is generated locally by $u,v$ since both plane blocks are nonzero, so this is a morphism of generic degree $d$. Write $H_1,H_2$ for the pullbacks to the blowup of the plane hyperplane classes; their sum minus $E$ is $m^*h$. The strict transforms $T_u,T_v$ of the branch divisors have classes $H_1-E,H_2-E$, and $m$ contracts each onto a curve. Thus $H_1=m^*h-T_v$ and $H_2=m^*h-T_u$. It follows by the projection formula, including dimension drop on either contracted divisor, that

$$m_*(H_iH_l)=d h^2\quad (i,l=1,2).$$

For $F=\{c\}\times D$ and $G=C\times\{d_0\}$, the images of the exceptional bundles over them are the cones over the opposite plane curve with the specified vertex. Each is the intersection of $X$ with a linear three-space and the map is birational, giving $m_*j_*\pi^*F=m_*j_*\pi^*G=h^2$ in cohomology.

Since $a$ is fixed, $m^*a$ is invariant under both deck groups. The blowup decomposition in degree four is orthogonal between the pullback from the product and the negative exceptional copy of $H^2(C\times D)$. On the product the invariant part is generated rationally by the three hyperplane monomials by taking finite quotients to the planes. On the exceptional part the group acts trivially on the base. The five pushforward identities and primitivity kill the product summand and both fibre directions (each of these two subspaces is nondegenerate). Hence

$$m^*a=j_*\pi^*z,\qquad z\in H^1(C,\mathbf Z)\otimes H^1(D,\mathbf Z),\quad z^2=-dN.$$

Integrality follows also from $z=-\pi_*j^*m^*a$ and integral Künneth for curves. The negative sign is the exceptional normal degree $-1$, and the norm follows from degree $d$. By Lefschetz $(1,1)$ take a line bundle of class $z$.

### Integral improvement, including composite degree

Actually $z=d\,u$ with $u$ integral. Let $G=\mu_d$ act on $X$ by rotation. Its fixed locus is $C\sqcup D$; off it the action is free. Every invariant integral class in degree four lifts to integral equivariant cohomology: in the Serre spectral sequence out of $(0,4)$ the targets have zero odd fibre cohomology or positive odd group cohomology of a trivial free module in fibre degrees two and zero. With $e$ a generator in $H^2(BG,\mathbf Z)$ and $h_G$ the linearized hyperplane class, subtract multiples of $e^2$ and $eh_G$ so the lift evaluates to zero at a point of each fixed curve (linearization weights differ by one). What remains on each curve is in $eH^2(\text{curve})$, so any two such normalized lifts have product restricting to zero there. Their product lifts relatively. Excision of invariant tubes identifies this relative equivariant group with the relative cohomology of the quotient of the free complement with boundary. Forgetting equivariance pulls back the relative top class by an oriented covering of degree $d$. Hence every integral invariant pairing is divisible by $d$.

For every integral mixed tensor $t$ on $C\times D$, the integral join $J(t)=m_*j_*\pi^*t$ is invariant and $(a,J(t))=-(z,t)$. Unimodularity on the mixed tensor proves the divisibility, and $J(u)=a$ integrally since $H^4(X,\mathbf Z)$ is torsion free. Moreover $u^2=-N/d$. Thus in §2 one may use $u$ instead of $z$, replace $dN$ by $N/d$ in the bounds, and replace $da$ by $a$ in the output: **denominator one suffices**. See the [independent cyclic spectral-sequence proof](../reviews/vii-cyclic.md) and [further Riemann–Roch refinements](../reviews/vii-join.md). Only this invariant packet is asserted to be integrally algebraic.

## 2. Producing a bounded numerator

Put $H=F+G$. For the line bundle of class $z+kH$, surface Riemann–Roch gives $\chi=(k+1-g)^2-dN/2$, since $K_{C\times D}\equiv(2g-2)H$. The second cohomology vanishes by negative degree of the Serre-dual bundle against $H$. Thus take an effective divisor $Z$ in this class. Its join surface cycle $m_*j_*\pi^*Z$ has class $d a+2k h^2$, by projection and the two cone formulas. Subtract $k$ copies of each cone: the resulting signed numerator has total degree $4dk$, supported on $f(x)=g_D(y)=0$ in $X$. This is a twist-$d$ divisor, even for singular or reducible $Z$.

For the smooth version, let $B$ be any integral curve on the product, $c=B\cdot F,e=B\cdot G$. Subtract the fibre part of $B$ and apply the negative definite Hodge index form perpendicular to $H$. Adjunction gives

$$|z\cdot B|^2\le dN(2ce-B^2)\le dN\big(2ce+2+(2g-2)(c+e)\big)\le dN(2g+1)(c+e)^2.$$

Here $c+e\ge1$. Consequently $z+(k-3d-2g+2)H$ is ample for the larger stated $k$, by positive square and intersection with every curve. For a line bundle $L$ of class $z+kH$, $L(-dH)$ is 0-regular with respect to a very ample bundle of numerical class $dH$ (use the product plane embedding, not an arbitrary choice of degree-$d$ bundles on the two curves). Indeed the two vanishings use Kodaira on the twists of numerical classes $z+(k-2d)H$ and $z+(k-3d)H$. Thus $L$ is very ample. Bertini gives a smooth irreducible base curve, and the join is birational to the projective-line bundle over it since both endpoints can be read off where both blocks are nonzero.

## 3. Blindness below the one-block threshold

For $0<\deg P<d$, $V(P)$ in the first plane meets $C$ in a finite set. On the blowup, $m^{-1}V(P(x))$ lies in the union of $T_v$ and the inverse image of the plane equation on the first cyclic surface. This follows from $m^*h=H_1+T_v$ and the displayed coordinate map. The latter part meets the exceptional bundle only above finitely many first endpoints. After $\pi_*j^*$ its supported classes therefore have no $H^1\otimes H^1$ projection. For the other part, $T_v\simeq Y_f\times D$ since the blowup center is Cartier there. Its degree-four support image is Gysin from $H^2(T_v)$, which restricts on $E\cap T_v\simeq C\times D$ without any cross term because $H^1(Y_f)=0$ by weak Lefschetz. The section meets $E$ transversely. Pure support images add over the two pieces by proper descent. Thus $\pi_*j^*m^*$ of **any** supported degree-four class has zero cross term. Pairing with $m^*a=j_*\pi^*z$ and dividing by $d$ shows that $a$ annihilates the support image, equivalently $a|_{V(P(x))}=0$. Positive square excludes support as well. Exchange the blocks for the other assertion.

## 4. Consequence for every split rank-one sextic

Let now $d=6$, and let $a$ generate the saturated integral primitive Hodge line. Its minimum complete-system singular twist, minimum support twist and minimum nonzero restriction twist agree by [VII.12](vii-minimum.md). A computable bound depending only on $N=a^2$ is the maximum of

* $6$ for the fixed character;
* $2\lceil (N/6)^{1/4}\rceil$ for the product of primitive divisors, by [VII.17](vii-unary.md);
* $\Delta(n)$ from [VII.14](vii-extremal-twist.md) if $N=126n^2$ for a positive integer $n$ (omit this term otherwise).

The cases are exhaustive by [VII.8](vii-hecke.md). This use of the norm is insensitive to multiplying a prescribed rational marking by a scalar because one first takes the saturated integral generator. It does not assert a uniform degree bound over all norms; those fail by VII.9. No comparable bound is proved for the unsplit rational Hodge problem.

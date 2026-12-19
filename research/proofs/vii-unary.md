# VII.17 · Sharp one-block supports and the two Picard regimes

Let $X$ be a smooth split sextic as in VII.8, $S_f,S_g$ the double planes, $K$ the reduced block correspondence. A **first-block** member means a divisor $P(x)=0$ cut out by a nonzero homogeneous polynomial solely in the first three variables. Smoothness of the divisor is not assumed. Its twist is $\deg P$.

**Claim.** If the negative primitive Hodge tensor is an isometry between the primitive $H^2$ of two Picard-one double planes, then first-block and second-block members, of **any degree**, cannot detect it by restriction or support it. If both Picard numbers are two, let $v,w$ be primitive generators of the two integral algebraic perpendiculars to $h_f,h_g$, with $v^2=-2u,w^2=-2s$. For the product marking $K(v\otimes w)$ the minimum first-block twist for support equals the minimum for nonzero restriction. It is

$$b_f=\begin{cases}2\lceil\sqrt{u-1}\rceil&\operatorname{div}_{M_f}(v)=1,\\ \text{least odd positive integer }b\text{ with }b^2\ge u-4&\operatorname{div}_{M_f}(v)=2.\end{cases}$$

The second minimum uses $w,s$ instead. Here divisibility is in the primitive K3 lattice, not the full unimodular K3 lattice. In contrast with the ambient rank-one minimum of VII.12, these statements concern only the block systems, and need not assume the entire primitive Hodge space has rank one.

**Necessity.** Use $W$ with blowup $p$, degree-six map $m$, and product of quotient maps $q$ as in [VII.8](vii-hecke.md). In $m=[v_g x:\epsilon u_f y]$ write $u_f,v_g$ for sixth-root coordinates, unrelated to the divisor classes above. If a rational degree-four class on $X$ is supported on $P(x)=0$, then $q_*p_*m^*$ of it is supported on

$$\big(\pi_f^{-1}V(P)\times S_g\big)\ \cup\ \big(S_f\times B_g\big),$$

where $\pi_f$ is the double cover and $B_g$ the ramification curve. This follows off the blowup center by substitution; its center maps into the second set too. Pullback respects support by restriction, proper pushforward by homological localization. The image of the pure support part from a curve times a surface in degree four is obtained from resolution by Gysin. In the $H^2\otimes H^2$ component this gives just the span of the curve component classes tensored with $H^2$ of the other surface, by Künneth and the product embedding. The ramification term projects to zero on the second primitive space as $[B_g]=3h_g$. The other term projects to zero on the first primitive space unless some component over $V(P)$ has a nonambient class. Since the primitive tensor projection of $q_*p_*m^*$ is $3K^t$ there, this proves the necessity for **restriction** by adjunction and duality with the support image. Support of the marking implies restriction by positive square. For a Picard-one first surface all curve components are ambient; the second factor need not be Picard-one for that vanishing argument.

An integral curve above an irreducible component of $V(P)$ that has nonambient class must map birationally to that component: degree two gives the whole pullback, and a ramification component also has ambient class. Its degree against $h_f$ is thus at most $\deg P$. In the Picard-two case its class is $(b h_f+t v)/2$, with $b>0,t\ne0$. Indeed the orthogonal projection to $\mathbf Qv$ has at worst a half denominator by the determinant-two gluing. Its square is $(b^2-ut^2)/2\ge-2$ by adjunction on the K3. Conversely any such integral class with these numerical constraints is effective by Riemann–Roch, since its negative has negative degree.

**Sufficiency and the minimum.** Use an effective divisor $Z$ in this class. The plane support of its image has degree at most $b$. The product with the signed algebraic divisor $w$ on the second double plane gives under $K$ exactly $(t/2)K(v\otimes w)$ in cohomology: $K(h_f\otimes w)=0$ by simultaneous deck symmetry. Its image is supported on the first-block divisor cut out by the plane image. Indeed in the graph of the resolved map the first coordinate block is proportional to the plane coordinates of the first factor, or zero; this is a closed condition, also on the exceptional divisor. Intersection with a product class may be taken with support by refined pullback. This proves attainment and excludes a hidden transversality assumption.

The square-two polarization is ample, hence $u\ge2$ (no perpendicular root). For divisibility one both $b,t$ must be even. For divisibility two, gluing allows exactly matching parities and $u\equiv1\pmod4$ by the discriminant form, so $u\ge5$. In each parity use the least positive $|t|$, namely two or one. In the second case the least odd bound is smaller than the least even bound: it is at most $\sqrt{u-4}+2<2\sqrt{u-1}$ for $u\ge5$. These are the displayed formulas.

The [complement calculation](../reviews/vii-unary.md) explains why the minimum for a general vector at higher Picard rank cannot be read off from a single primitive divisor. The [independent lattice and realizability argument](../reviews/vii-remaining.md) proves that in the two rank-one perpendiculars the common one-block upper bound can even be sharpened to $1+\lceil(2a^2/3)^{1/4}\rceil$, with equality in the family there. The coarser estimate below suffices for the subsequent all-marking bound.

**Integral cost.** Write $a$ for the saturated integral generator of this product tensor on $X$. By [the saturated lattice identity](../reviews/vii-discriminant.md),

$$a=\pm K(v\otimes w)/\varepsilon,\qquad a^2=24us/\varepsilon^2,$$

where $\varepsilon=2$ if either vector has divisibility two, and one otherwise. In fact $v\otimes w$ is primitive in $M_f\otimes M_g$, and the enlarged lattice is killed modulo the original by two. The half tensor belongs to it precisely when the reduction of the tensor lies in $\operatorname{rad}(M_f/2)\otimes(M_g/2)+(M_f/2)\otimes\operatorname{rad}(M_g/2)$ by Smith bases. A nonzero decomposable tensor lies there exactly if one factor maps to zero after taking both quotients. Thus

$$\min(b_f,b_g)\le 2\lceil (a^2/6)^{1/4}\rceil.$$

This is an upper bound on the **unrestricted** supporting twist, not an equality for arbitrary mixed divisors. In the rank-one negative case with both Picard numbers exceeding one their product of primitive Picard dimensions is at most one by injectivity of the return, so both are two. If only one Picard number exceeds one a primitive transcendental isometry is impossible by dimension, and simplicity precludes a nonzero Hodge map. Hence the above and the isometry case of VII.13 exhaust the negative rank-one alternatives.

# Unary support and detection — exact calculation

**Verdict: the proposed minimum is correct** when $v$ is a primitive generator of $\mathrm{NS}(S_f)\cap h_f^\perp$ of rank one. It needs no extra genericity, nor Picard rank two on the other side for the stated nonzero product. There is a direct complement argument that avoids decomposing the cohomology of a singular union of supports. It also describes what changes at Picard jumps.

## 1. Exact support subspace for any unary divisor

Write $D=X\cap\{P(U)=0\}$, $B=\{P=0\}\subset\mathbf P^2$, $F=\pi_f^{-1}|B|\subset S_f$ and $R_g\subset S_g$ the ramification curve, with $\pi_i$ the double-plane maps. Use the smooth resolution $W$ of the block map, $r_0=(q_f\times q_g)p:W\to S_f\times S_g$ and $m:W\to X$. Then $K=m_*r_0^*/3$, $K^\dagger=r_{0*}m^*/3$, and $K^\dagger K=6$ on $V_f\otimes V_g$ by the degree calculation in VII.10. On the exceptional bundle as well as elsewhere the block coordinates of $m$ are proportional to $[\lambda x:\epsilon\mu y]$ with $[\lambda:\mu]$ given locally by the resolved ratio $[v_g:u_f]$. Consequently

$$r_0^{-1}(F\times S_g)\subset m^{-1}|D|\subset r_0^{-1}\big((F\times S_g)\cup(S_f\times R_g)\big).$$

Indeed $\lambda=0$ requires $v_g=0$. In particular the endpoint where the first block vanishes lies on the **second** ramification side, and the center over both branch curves is already included there.

Let $W_D=\ker(H^4(X,\mathbf Q)\to H^4(X\setminus |D|,\mathbf Q))$ and

$$L_B=V_f\cap\operatorname{span}_{\mathbf Q}\{[C]:C\text{ an irreducible component of }F\}.$$

Then exactly

$$\boxed{W_D\cap P_3=K(L_B\otimes V_g).}$$

If $K(z)$ is supported, pullback and proper pushforward preserve the indicated supports, so $6z$ restricts to zero on $(S_f\setminus F)\times(S_g\setminus R_g)$. The kernel in degree two on either surface is the span of the removed curve components by localization and duality. Since $R_g$ is irreducible of class $3h_g$, restriction on $V_g$ is injective. Künneth over $\mathbf Q$ gives $z\in L_B\otimes V_g$. Conversely these tensors are supported on $F\times S_g$, so the first inclusion and $K$ give support on $D$. This deals also with nonreduced $P$.

The rotation preserves $D$; its self-adjoint sign projector therefore takes $W_D$ to $W_D\cap P_3$. Ordinary restriction to $D$ is nonzero precisely for nonzero pairing with $W_D$, by homology duality. Thus for $z=v\otimes w$, $w\ne0$, **support** means $v\in L_B$; **detection** means $(v,L_B)\ne0$. If $\rho_f=2$ and $v$ spans the primitive divisor line, these are equivalent since $v^2<0$. If $\rho_f=1$, $L_B=0$ for every $B$: no unary $P(x)$ even detects **any** sign-three class, in particular an isometry line. More generally a full isometry tensor is never supported by $P(x)$ at any Picard rank, because its first-factor span is all $V_f$, not contained in the divisor space. At a Picard jump it can pair nontrivially with a nonzero $L_B\otimes V_g$.

## 2. The minimum at Picard rank two

An irreducible plane component $B_0$ of degree $c$ contributes nothing primitive when its inverse image is irreducible, including the branch case. Otherwise it lifts to two conjugate irreducible curves $C,jC$, each birational to $B_0$, and

$$h.C=c,\qquad C+jC\sim c h,\qquad [C]-[jC]=2[C]-c h=t v.$$

Here $h=h_f$, $v^2=-2u$, and $t\in\mathbf Z$ by primitivity. **Splitting alone is insufficient:** the two components could have equal cohomology classes. One needs $t\ne0$. The primitive differences of all the splitting components span $L_B$. Adjunction for the integral, possibly singular, lift gives $C^2\ge-2$. Hence a successful unary equation of degree $b$ supplies a candidate with $c\le b$ in

$$\mu_f=\min\{c\in\mathbf Z_{>0}:\exists t\in\mathbf Z\setminus\{0\},\ L=(c h+t v)/2\in\mathrm{NS}(S_f),\ c^2-u t^2\ge-4\}.$$

Conversely a candidate has $L^2=(c^2-u t^2)/2\ge-2$ and $h.L=c>0$. K3 Riemann–Roch and ampleness make $L$ effective. For any effective representative $C$, take the plane cycle $B=\pi_{f*}C$, of degree $c$ by the projection formula. Its inverse image supports $C$ and $jC$, and $[C]-[jC]=t v$ since the covering involution fixes $h$ and negates $V_f$. The support criterion now gives the required product. This proof does not assume irreducibility from Riemann–Roch. At the minimum any effective representative is necessarily reduced irreducible: otherwise a component with nonzero primitive part has smaller positive $h$-degree and satisfies adjunction. It maps birationally to a splitting plane curve. The number is a **twist**, not degree $6\mu_f$ on $X$. All larger unary twists work by multiplication; the displayed lattice condition need not hold at each larger degree separately.

## 3. Closed forms and parity

Use $d=\operatorname{div}_{M_f}(v)$ in the primitive K3 lattice $M_f=h^\perp$, not divisibility of $h$ in $\mathrm{NS}$. Since the discriminant is two, $d=1$ or $2$. The value $u=1$ is forbidden: a perpendicular root or its negative would be effective against ampleness.

* **$d=1$.** Pairing with $M_f$ forces $t$ even, then primitivity of $h$ forces $c$ even. Both even suffice. The best $|t|$ is 2, hence $\boxed{\mu_f=2\lceil\sqrt{u-1}\rceil}$. Here $\mathrm{NS}=\mathbf Zh\oplus\mathbf Zv$ and $\operatorname{div}_{\mathrm{NS}}(h)=2$.
* **$d=2$.** The nontrivial dual class $v/2$ has square $-u/2\equiv-1/2\pmod{2\mathbf Z}$, so $u\equiv1\pmod4$ and $u\ge5$. Unimodular gluing gives $(h+v)/2$ integral; precisely $c\equiv t\pmod2$ works. The even option is as above. The odd option uses $|t|=1$, and wins strictly: if $e=2\lceil\sqrt{u-1}\rceil$, then $e-1>\sqrt{u-4}$. Thus $\boxed{\mu_f=2\lceil(\sqrt{u-4}-1)/2\rceil+1}$, the least odd positive integer at least $\sqrt{u-4}$. Here $\operatorname{div}_{\mathrm{NS}}(h)=1$.

The analogous formulas for the other block replace $u,d$ by $s,\operatorname{div}_{M_g}(w)$. For the choice of either unary block take the smaller value; $w^2$ does not affect the first-block minimum.

## 4. Picard jumps: exact replacement and a strict example

At higher $\rho_f$ and for a fixed nonzero primitive divisor direction $v$, put $p(L)=2L-(h.L)h$. Allow all integral $L\in\mathrm{NS}$ with $h.L>0$ and $L^2\ge-2$. The same proof by adjunction in one direction and effective representatives in the other gives

$$\mu_{\rm supp}=\min\{\textstyle\sum_i h.L_i:v\in\operatorname{span}_{\mathbf Q}\{p(L_i)\}\},\qquad \mu_{\rm det}=\min\{h.L:(v,p(L))\ne0\}.$$

The multi-class upper bound uses the sum of their plane pushforwards. In the lower bound use at most one lift per contributing plane component. Thus the old one-direction expression remains an upper bound but need no longer be sharp.

For a concrete jump, use the three hyperbolic planes of the K3 lattice with bases $e_i,f_i$ and put $h=e_0+f_0$, $v_i=e_i-2f_i$ for $i=1,2$. A generic period perpendicular to these three vectors gives exactly $\mathrm{NS}=\langle2\rangle\oplus\langle-4\rangle^{\oplus2}$ by primitivity. No perpendicular Hodge root occurs, so $h$ can be chosen ample by the polarized period theorem; all its intersections are even, hence members of $|h|$ are integral and the degree-two model is a smooth double plane. Take $v=2v_1+v_2$, of divisibility one and square $-20$. Nearby on the locus preserving only $h,v$ the rank-two answer is 6. At this jump $h+v_1,h+v_2$ give two splitting conics. A single one detects $v$, and both together support it. No degree below 4 can support it: any nontrivial splitting lift of degree at most 3 has degree 2 by parity, and adjunction on $h+a v_1+b v_2$ gives $a^2+b^2\le1$, so one such plane component cannot span $v$. Therefore detection drops to 2 and support to 4. This illustrates the jump of the marked product, not persistence of full Hodge rank one after the jump.

No project files changed.

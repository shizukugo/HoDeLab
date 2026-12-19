# IX.75p · Hilbert-square placement and return for the order-seven seed

Independent derivation of the conditional placement step for [IX.75](../proofs/ix-hilbert-cubic.md). The required actual object is supplied by [IX.74](../proofs/ix-hilbert-residues.md) and its numerical identities there. The notation for the effective exceptional half is as in IX.75; changing its sign exchanges the two axis conventions but leaves the full lattice unchanged.
**Conditional conclusion.** The placement works. It is enough to have the actual object and extended operator in [the order-seven construction §§2–3](../proofs/ix-hilbert-cubic.md), with the indicated signatures and movable-object hypothesis. In particular, for the operator there, an actual perfect complex with that Mukai vector and $\operatorname{ext}^2\le17$ suffices. I do not assume that a numerical class has such a representative. The output is a Picard-one K3 of degree two and a rational algebraic correspondence inducing $b=2+\zeta_7+\zeta_7^{-1}$ on its entire transcendental space, of dimension seven over $E=\mathbf Q(b)$. No rational isometry is used as a derived equivalence.

Write $X=S^{[2]}$, $\widetilde V=\mathbf Q\alpha\perp_{\rm hyp}\mathbf Q\beta\oplus H^2(X,\mathbf Q)$ with $(\alpha,\beta)=-1$ and both axes null; use $q$ for the pairing. Put $K=\mathbf Q(\zeta_7)$, $t=b-2$, $f(T)=T^3+T^2-2T-1$. The places are ordered by decreasing $b$, with the first active. The input is the self-adjoint operator $A$ for **minus** the object's Mukai vector, modulo adding scalars, normalized by $xy\mapsto xq(y,-)+yq(x,-)$ on the symmetric square. It has the rational orthogonal decomposition
$$
 \widetilde V=R\perp W',\qquad R=\mathbf Qr,\quad r^2=-13/2,\quad Ar=5r/2,
$$
where $A$ acts by $b$ on $W'$ and its $E$-signatures are $(3,5),(0,8),(1,7)$. The $E$-form $h$ is specified by $\operatorname{Tr}_{E/\mathbf Q}(e h(x,y))=q(ex,y)$ for all $e\in E$; it is symmetric and $E$-bilinear by self-adjointness. On $V=(H^2(S)^g)^\perp\subset W'$ of rank 18 the action is $2+g^*+(g^*)^{-1}$. The invariant surface lattice contains the integral hyperbolic plane on $F,F+O$; see [Artebani–Sarti–Taki, Example 6.1 and Table 3](https://arxiv.org/html/0903.3481#S6).

## 1. The initial open of actual Hilbert squares

Use the order-seven period ball, not arbitrary periods in $W'$. On $V$ the action makes $V\simeq K^3$. In $L=V_{\zeta_7}\subset V_{\mathbf C}$ the form $q(z,\bar z)$ has Hermitian signature $(1,2)$: a positive line is the starting period, it and its conjugate use up both positive real directions of $V$, and the eigenspace pairs perfectly with its conjugate. Also $q(L,L)=0$. A neighbourhood of the starting positive line in $\mathbf P L$ is realized by marked K3s by local Torelli. All are projective because the invariant positive classes stay algebraic. Take their actual Hilbert squares, keeping $\delta$ and the indicated integral hyperbolic plane algebraic. The argument only needs the flat action of $g^*$ here. See [Huybrechts, §§1–2 and Theorem 8.1](https://arxiv.org/html/alg-geom/9705025#S1) and the [corrected projectivity criterion, Theorem 2](https://arxiv.org/html/math/0106014).

The whole Mukai vector is flat Hodge along this ball. Indeed $Az=b_{\rm act}z$ and similarly for $\bar z$, and self-adjointness preserves their perpendicular. For a fourfold of $\mathrm{K3}^{[2]}$ type all cohomology is the Verbitsky component; [Taelman, §§3.2, 4.2](https://arxiv.org/html/1906.08081v5#S3.SS2) identifies it with the trace-free symmetric square via $\Psi(1)=\alpha^2/2$, $\Psi(x)=\alpha x$, $\Psi(xy)=xy+q(x,y)\alpha\beta$. This is a Hodge identification after the degree-wise Tate shifts, flat since defined by the pairing and cup product. The Todd factor is flat and Hodge as well.

Here and below the nonlinear input is the **single-fibre Kähler-family** statement of `research/proofs/ix-higher-trace.md` §1, with the chart and upper-semicontinuity argument of `research/reviews/ix-one-excess-audit.md` §4. At $B=0$ it supplies untwisted objects on this open, with the specified transported character. Their second Ext dimensions do not increase after shrinking: the flat Dolbeault superconnections converge to the starting one; on the orthogonal complement of the central harmonic space the central elliptic estimate for the endomorphism differential and its adjoint persists under small perturbations. Hence projection of a nearby harmonic space to the central one is injective. This is a pointwise assertion, not a claim of an algebraic moduli family over a Kuranishi chart.

For clarity, the sufficient $17$-bound continues to give semiregularity here. With $q(z,\bar z)=1$, write $D=(z,\bar z)^\perp\subset\widetilde V_{\mathbf C}$. The cap operators of $HH^2$ are the entire Hodge $(-1,1)$ piece of the extended orthogonal Lie algebra: containment follows from [Taelman, §§2.3–2.4, Proposition 2.8 and Theorem 3.1](https://arxiv.org/html/1906.08081v5#S2.SS3), and equality follows by dimension $1+21+1=23$ and faithfulness (contract with a holomorphic volume form). They have the form $N_xz=x$, $N_xd=-q(x,d)\bar z$ for $d\in D$, $N_x\bar z=0$. On the symmetric-square character their kernel is $[N_x,A]=0$, equivalently $(A-b_{\rm act})x=0$, of dimension $8-2=6$. Thus the cap rank is 17. The cap map factors as evaluation followed by semiregularity by [Perry, Lemma 4.4](https://arxiv.org/html/2004.03163v3#S4.Thmtheorem4); ordinary HKR gives $\operatorname{ch}$ by [Căldăraru, Theorem 4.5](https://arxiv.org/html/math/0308080#S4.Thmtheorem5), and the homology correction is multiplication by $\sqrt{\mathrm{td}}$ by [Calaque–Rossi–Van den Bergh, Theorem 1.4, (1.8)](https://arxiv.org/pdf/0904.4890#page=7). Hence $\operatorname{ext}^2\le17$ forces injectivity, the $j=1$ test of the analytic input ([Perry, Remark 2.5](https://arxiv.org/html/2604.00511v2#S2.Thmtheorem5)). The same argument works after an autoequivalence: the Ext dimension is unchanged, and the character and orthogonal Lie action are conjugated. This use of the analytic input is distinct from applying [Perry, Theorem 1.1](https://arxiv.org/html/2604.00511v2#S1.Thmtheorem1) directly to an unpolarized analytic family, which the latter statement does not justify.

## 2. A CM line first, then an algebraic companion

Choose a positive line in the open from §1 obtained by taking the $\zeta_7$ component of a $K$-line $T_0\subset K^3$. These lines are dense by density of $K$ at the chosen complex embedding. $T_0$ is exactly the rational transcendental space: it contains the period and its conjugate, and any nonzero rational vector in $T_0$ has nonzero conjugate component pairing with that period. Its $E$-signatures are $(2,0),(0,2),(0,2)$. Thus at this point the algebraic part $W'\cap T_0^\perp$ has $E$-rank six and signatures $(1,5),(0,6),(1,5)$.

This algebraic form represents $a=26/f'(t)$ over $E$. The signs of $a$ are $(+,-,+)$. Adjoin $\langle-a\rangle$: the resulting form is isotropic at the real places by these signs, and at all finite places by the local anisotropic dimension bound four, including dyadic completions. Apply Hasse–Minkowski; the original form is anisotropic over $E$ by its definite middle place, so the last coordinate cannot vanish. See [Schulze-Pillot, Theorems 5.31 and 6.1](https://arxiv.org/html/2008.12847v2#Ch5.Thmtheorem31). Fix $v$ with $h(v,v)=a$ and set $H=Ev$.

By interpolation $\operatorname{Tr}(P(t)/f'(t))$ is the coefficient of $t^2$ after reduction modulo $f$. In $H$ the pair $v,(t^2-3/2)v$ is null with pairing $26$ and perpendicular to $(t+1)v$ of square $26$. Consequently
$$
 P=R\perp H\simeq U^2,\qquad W''=P^\perp\subset\widetilde V
$$
has $E$-rank seven and signatures $(2,5),(0,7),(0,7)$. Both blocks are $A$-invariant. It is useful to take the null vector
$$
 w_*= (t+1)v+2r,\qquad q(w_*,Aw_*)=78-65=13.
$$
Indeed the coefficient of $t^2$ in $(t+2)(t+1)^2\bmod f$ is $3$. This choice gives **nonzero transformed rank**, whereas the also null vector $v$ gives zero.

For $x\in H^2$ let $B_x$ send $(k,y,l)$ to $(k,y+kx,l+q(x,y)+kx^2/2)$. Work in the **full** integral lattice
$$
 \Lambda=B_{-\delta/2}(\mathbf Z\alpha\oplus H^2(X,\mathbf Z)\oplus\mathbf Z\beta).
$$
It equals the plus-shifted lattice since $B_\delta$ is integral, but the two shifted $\alpha$ axes differ. Here $\widehat\alpha=\alpha-\delta/2-\beta/4$, $\widehat\delta=\delta+\beta$, and $\widehat\beta=\beta$; see [Beckmann, Definition 5.2](https://arxiv.org/html/2103.13382#S5.Thmthm2) and [Taelman, §9.4](https://arxiv.org/html/1906.08081v5#S9.SS4). By the [Hilbert lattice decomposition (1)](https://arxiv.org/html/1307.2291#S1), the full discriminant group is $\mathbf Z/2$ with nonzero square $-1/2$ modulo $2\mathbf Z$. Let $w=\lambda w_*$ generate $\Lambda\cap\mathbf Qw_*$ primitively. Its divisibility in $\Lambda$ is one: otherwise $w/\operatorname{div}(w)$ gives a nonzero isotropic discriminant class. **This alone says nothing sufficient about divisibility in the algebraic lattice.**

Let $[z_0]$ be the CM period. In $L$ the equations for preserving $H$ amount to at most one linear equation, $q(v,z)=0$, since $q(ev,z)=e_{\rm act}q(v,z)$ there. $R$ imposes none. Hence $L_0=L\cap P^\perp$ has complex dimension at least two and contains $z_0$. Take $0\ne e\in L_0$ with $q(e,\bar z_0)=0$; then $q(e,\bar e)<0$. The real vector $d=e+\bar e$ is perpendicular to $w$. For large integers $N$, take $u_N\in\Lambda$ with
$$
 q(u_N,w)=-1,\qquad u_N=Nd+O(1).
$$
Indeed the solutions form one translate of a full lattice of $w^\perp_{\mathbf R}$. Now put
$$
 z_N=z_0-\frac{q(u_N,z_0)}{q(u_N,e)}e.
$$
The denominator is $Nq(\bar e,e)+O(1)$ and the numerator bounded. These are actual positive period lines in the original open for large $N$, with $P$ and $u_N$ both algebraic. The full lattice has stayed constant along the Hilbert-square family. At this new centre $w$ has divisibility one in $\Lambda_{\rm alg}$; if desired $u_N+(u_N^2/2)w$ is an integral null companion. We do not require that the new centre still be CM.

## 3. Actual equivalence and the rational graph adjustment

At this Hilbert square $X_*$ we have $\Lambda_{\rm alg}=B_{-\delta/2}(\mathbf Z\alpha\oplus\mathrm{NS}(X_*)\oplus\mathbf Z\beta)$ since $\delta$ is algebraic. It contains the shifted hyperbolic plane and the integral plane on $F,F+O$. By [Gritsenko–Hulek–Sankaran, Proposition 3.3(i)](https://arxiv.org/html/0810.1614#S3.SS3), $w$ goes to $\beta$ by a word in the Eichler transvections on the two axes of the shifted first plane with parameters in the shifted $\mathrm{NS}$. Both vectors are primitive of norm zero and their divided classes are zero in the algebraic discriminant group.

These transvections extend to the full lattice by the same formulas and fix the transcendental space pointwise. They give a determinant-one Hodge isometry $Q$ preserving positive orientation (scale each transvection parameter continuously to zero). Consequently [Taelman, Theorem 10.2](https://arxiv.org/html/1906.08081v5#S10.Thmtheorem2) applies to an **autoequivalence of this very $X_*$**, not just derived monodromy. More concretely, in minus-shifted coordinates the transvections at $\beta$ are the $B_x$, $x\in\mathrm{NS}(X_*)$, i.e. tensor by line bundles. Conjugate by the derived McKay lift of the K3 spherical reflection in $\alpha+\beta$: on the extended space it is $-B_{-\delta/2}\iota(s_{\alpha+\beta})B_{\delta/2}$ and interchanges $\widehat\alpha,\beta$, giving the other transvections ([Taelman, Theorem 9.4](https://arxiv.org/html/1906.08081v5#S9.Thmtheorem4), [Beckmann, §7](https://arxiv.org/html/2103.13382#S7)). In plus-shifted coordinates conjugate this interchange also by tensor with $\mathcal O(\delta)$. The overall sign on a conjugating functor's symmetric-square action cancels. Thus one may take an actual word $\Phi$ with symmetric-square action $\operatorname{Sym}^2 Q$ on the trace-free part.

Let $F_*=\Phi(I_*)$ for the transported object. Its operator is $A_F=QAQ^{-1}$, still taken for $-v(F_*)$. Writing $m=\operatorname{rk} F_*$, one has
$$
 A_F\beta=m\alpha+c_1(F_*)+s\beta,\qquad -m=q(w,Aw)=13\lambda^2\ne0.
$$
The first formula follows immediately from $\Psi(1),\Psi(x)$; adding a scalar changes only $s$. Now $QW''\subset\beta^\perp$ projects isometrically and injectively to an ordinary $21$-space $W\subset H^2(X_*,\mathbf Q)$ by nondegeneracy. For $x+l\beta\in QW''$, its pairing with $A_F\beta\in QP$ vanishes, giving $l=q(D,x)$ with $D=c_1(F_*)/m$. Therefore
$$
 B_{-D}QW''=W,\qquad A_0=B_{-D}A_F B_D.
$$
This last operation is multiplication of the character by $e^{-D}$ ([Taelman, Proposition 3.2](https://arxiv.org/html/1906.08081v5#S3.Thmtheorem2)), **not** tensoring by a fictitious rational line bundle. $D$ is algebraic at $X_*$ only. The period is in $W$ and $A_0$ acts there by $b$. The ordinary orthogonal complement $M=W^\perp\cap H^2$ is rationally $U$: the extended perpendicular is $U^2$, and the ordinary one is obtained by cancelling the standard $\alpha,\beta$ plane.

## 4. Ordinary chart and algebraic degree four

Let $W_{\rm act}$ be the real $(2,5)$ eigenspace. In the **unpolarized** local period chart for $X_*$ take the open through the starting period in
$$
 \{[z]\in\mathbf P(W_{\rm act,\mathbf C}):q(z,z)=0,\ q(z,\bar z)>0\}.
$$
This five-dimensional domain is an ordinary $H^2$ locus. There is no requirement that the deformed fourfolds be Hilbert schemes. Every complementary extended vector in $M\oplus\langle\alpha,\beta\rangle$ is of extended divisor type. The period and conjugate are eigenvectors, so the full adjusted character $w^c=e^{-D}\operatorname{ch}(F_*)$ stays Hodge by the symmetric-square identification. Neither $D$ nor the original $\delta$ must separately stay Hodge. No ample-class or wall assertion is used. The positive rational class in $M$ already implies projectivity of the fourfolds on this locus by the corrected criterion cited in §1. For smooth Kähler metrics in the surrounding local chart, project a central Kähler class off the varying real period plane and lift smoothly to real closed representatives $a_s$ specializing to the original Kähler form. Solve $\bar\partial_s\eta_s=a_s^{0,2}$ by the minimal solution (constant $h^{0,2}=1$); $a_s-d(\eta_s+\bar\eta_s)$ stays positive after shrinking.

The single-fibre input of §1 now gives algebraicity of the adjusted character on sufficiently close projective fibres $Y$. In this nonzero-rank construction even its scalar-curvature model suffices directly: the resulting graded Dolbeault superconnection on $\mathcal V$ has scalar square, so its commutator differential on $\operatorname{End}(\mathcal V)$ has square zero. By [Bondal–Rosly, Theorem 3.7 and §4.8](https://arxiv.org/html/2211.11112#S3) and GAGA this gives an algebraic character, equal to the alternating smooth character $ (w^c)^\vee w^c$. Since $w^c_1=0$, its degree four is $2m w^c_2$. In particular
$$
 J=-[w^c\sqrt{\mathrm{td}_Y}]_4=-w^c_2-m c_2(Y)/24
$$
is algebraic with rational coefficients.

For $q(B_Jx,y)=\int_Y Jxy$ one has $B_J|_W=A_0|_W+\gamma I$ for some $\gamma\in\mathbf Q$. Indeed $H^4=\operatorname{Sym}^2 H^2$, and for a product $uv$ the polarized Fujiki identity gives $B_{uv}=uq(v,-)+vq(u,-)+q(u,v)I$ ([Beckmann, §2](https://arxiv.org/html/2103.13382#S2)). The first two terms are precisely the ordinary-to-ordinary block from $\Psi(uv)$, and no other cohomological degree contributes to that block. The freedom of scalar representative is harmless as well.

## 5. Return to a Picard-one degree-two K3 and a cycle

A nonzero rational vector in $W$ has nonzero active component, since $W$ is a vector space over $E$. Its perpendicular cuts a proper locus in this nondegenerate period quadric. Avoiding countably many such loci gives $T(Y)=W$ and $\mathrm{NS}(Y)_{\mathbf Q}=M$. In the K3 lattice $\Gamma$ choose $h=e_1+f_1$ in an integral hyperbolic summand. Since
$$
 H^2(Y,\mathbf Q)\simeq\Gamma_{\mathbf Q}\perp\langle-2\rangle,\qquad
 \langle h\rangle\perp\langle-2\rangle\simeq U\simeq M,
$$
Witt cancellation identifies $h^\perp_{\mathbf Q}$ isometrically with $W$. Pull back the period under such an isometry. Surjectivity of the marked K3 period map and projectivity give a K3 $S_1$ with $\mathrm{NS}(S_1)=\mathbf Zh$; change sign to make the generator ample. Thus $h^2=2$. This produces an actual K3; it does not assume an integral placement of the transformed $W$ in a chosen K3 lattice.

The isometry $T(S_1)\to W$ extends, using the displayed split planes, to a **full rational Hodge isometry** $H^2(S_1^{[2]})\to H^2(Y)$. By [Markman, Theorem 1.1](https://arxiv.org/html/2204.00516#S1.Thmthm1) it is represented on $H^2$ by an algebraic correspondence $C$ of codimension four. In the degree-reversing case first cup with $c_2(S_1^{[2]})$ and divide by the nonzero rational multiplier as in that theorem. Both varieties are projective. This use of a rational isometry is solely for a correspondence, not to transport the object.

Let $I_{\rm inc}\in\mathrm{CH}^2(S_1\times S_1^{[2]})$ be the universal incidence cycle. It gives the isometric K3 summand. Indeed on the double cover $\rho:\operatorname{Bl}_{\Delta} S_1^2\to S_1^{[2]}$ with blowdown $p$, the pullback of $I_{\rm inc,*}x$ is $p^*(x_1+x_2)$ by transfer. Hence its fourth power integrates to $3(x^2)^2$, with the pairing sign fixed by positivity on the period; the exceptional class is orthogonal by contraction under $p$ ([Taelman, §8](https://arxiv.org/html/1906.08081v5#S8)). Set $L_C=C\circ I_{\rm inc}$ and choose a cycle representing $J$. Then
$$
 Z={}^tL_C\circ(\Delta_Y)_*J\circ L_C\in\mathrm{CH}^2(S_1\times S_1)_{\mathbf Q}
$$
satisfies $(Z_*x,y)=\int_Y J(L_{C,*}x)(L_{C,*}y)$ on $T(S_1)$. Thus it realizes $b+\gamma$ there. For $o\in S_1$ use $\pi_T=\Delta_{S_1}-o\times S_1-S_1\times o-h\times h/2$. Then $\pi_T\circ Z\circ\pi_T-\gamma\pi_T$ realizes exactly $b$, and compositions give the full cubic field.

In fact $\operatorname{End}_{\rm HS} T(S_1)=E$: evaluation on the period embeds the endomorphism algebra into $\mathbf C$ (a map killing the period would have rational image of type $(1,1)$). A strictly larger field would have degree 21. Its adjoint involution must be trivial by odd degree, so period and conjugate share a real character; the character spaces of a rank-one module over a degree-21 field have complex dimension one, a contradiction.

The same return works for a specified Picard-one K3 if its $E$-quadratic transcendental space is isometric to the constructed $W$ with matching active embedding: adjust that isometry by $E$-orthogonal transformations to move its period into the available open. At the active place these transformations are dense by factoring into reflections and approximating their nonisotropic vectors over $E$. Mere equality of the rational trace forms is not asserted to identify arbitrary prescribed $E$-forms.

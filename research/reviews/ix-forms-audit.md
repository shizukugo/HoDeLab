# IX.107a · A line-valued orthogonal six-bundle with one excess, and the forms audit

Work over $\mathbf C$. Cohomological quadratic spaces and correspondences are rational unless otherwise specified. The analytic input is the gauge and normalized-curvature argument of `ix-higher-trace`, §1, with the Sobolev and projection details of `ix-higher-trace-audit`, §§1–2.

**Result.** On a Nikulin K3 pair there is an actual simple rank-six bundle $E$ with a nondegenerate symmetric form valued in a line $J$, with
$$
 (h^0,h^1,h^2)(\mathfrak{so}(E,J))=(0,0,28),\qquad e_2=15,\qquad 42-e_2=27.
$$
Thus it passes the form test **exactly by the square equation**, whereas $\operatorname{ext}^2(E,E)\ge166$. Its normalized middle tensor is twice a multiplier-two map on an ordinary space of signature $(3,12)$. The construction first gives a simple rigid **locally free rank-four** kernel $G$ with that multiplier-two map itself. The key is a line on the blown-up graph with one exceptional coefficient different from the others. A double mutation is locally free; the proof below checks the evaluation on the exceptional locus. Then $E=\bigwedge^2G$ uses the exceptional isomorphism $\mathfrak{sl}_4=\mathfrak{so}_6$. There is also an alternating rank-two example with $e_2=14$.

This realizes the form criterion on a large ordinary space, not the rank-21 bridge. The orthogonal reduction improves the obstruction test for the six-bundle, **not** the range already obtainable from the underlying rank-four kernel. In particular this is not a construction of the symplectic numerical target in §6 of `ix-one-excess-audit`.

## 1. Independent checks of `ix-one-excess-audit`, §§3–6

### §3: the extension really exists, with the stated excess

In the plane quartic at $z=1$, the simultaneous $x,y$ critical equations imply either $x=y=0$ or $xy=9/4$, $x^3=y^3=-27/8$. Neither kills $f_z=x^3+y^3+4$; at $z=0$ the two points have nonzero $f_z$. Thus the cyclic quartic is smooth. The conics in the hyperplane section are smooth, exchanged by $g$ and fixed as divisors by $g^2$; for either one, $A^2=-2, HA=2$.

In the notation there, $K=I_{\Delta\cup\Gamma_g}$ has $\mathcal E nd(K)=\mathcal O$ by double duality and $\mathcal E xt^1(K,K)=N_{Z/S^2}$ by the regular sequence $(s'-s,(t'-t)(t'-it))$. The map from the component normal bundle to the restricted union normal bundle has elementary factors $1,t$ along the fixed curve. Hence the latter embeds in $T_S(H)$, with no sections by $T_S\simeq\Omega^1_S$ and the twisted conormal and Euler sequences. The union is reduced; local-to-global gives $\operatorname{Ext}^1(K,K)=0$.

For $L=\mathcal O(-A)\boxtimes\mathcal O(-H)$ the restriction $H^0(\mathcal O(A,H))\to H^0(\mathcal O_Z(A,H))$ is injective already after restricting further to the diagonal. Its source has dimension four; its target is an extension on sections of the five-dimensional space for $A+H$ by that for $A$. Indeed $\mathcal O_A(A+H)=\mathcal O_{\mathbf P^1}$, and the kernel on the other graph loses the fixed hyperplane. Both sheaves here have vanishing higher cohomology, using $\chi(\mathcal O(A))=1$, $h^0(A)=1$, $h^0(-A)=0$. Thus $\operatorname{Ext}^*(L,K)$ is two-dimensional in degree one only and the reverse is concentrated in degree three. A nonzero class $\xi$ gives a torsion-free extension $0\to K\to E_0\to L\to0$. The two covariant long exact sequences with domain $L,K$ give respectively $(\operatorname{hom},\operatorname{ext}^1)= (0,1),(1,0)$ into $E_0$: the first degree-one group is the quotient by $\mathbf C\xi$. The identity maps onto $\operatorname{Hom}(K,E_0)$, so $(\operatorname{end},\operatorname{ext}^1)(E_0)=(1,1)$. Local splitting at the line quotient does **not** make this a bundle.

For the tensor calculation, graph GRR with the subtraction of $H$ on the second graph gives $M(a,x,b)=(a-b,-aH-(1+g_*)x,a+Hx+b)$. The fixed curve for both powers has Euler number $-4$; the two traces $-6$ on $H^2$ give the dimensions $14,1,7$ for the anti-$g^2$, fixed-$g$ and minus-$g$ spaces. On the first $M^\dagger M=2$, on the third it is zero; on $U+\mathbf QH$ the kernel of $M$ is $\mathbf Q(-2,H,-2)$ and $M^2-2I$ is $(-2,1,-2)^t(1,2,1)$. Thus $M^\dagger M=2\operatorname{pr}_R$, $\dim R=16$, $\chi(K,K)=32$. Additivity gives $\chi(E_0,E_0)=32+4-4=32$, so $\operatorname{ext}^2(E_0,E_0)=32$.

With $v=(1,-A,0)$, $u=(1,-H,3)$, $v_R=(1,-H/2,0)$, one gets $M^\dagger u=-2v_R$, $v_R^2=1$, $(v-v_R)^2=-3$. Setting $s=(v_R,x)$, $\lambda=(v,x)$, the error operator for $M+uv^*$ is
$$
 -2x_{R^\perp}-2\lambda v_R-2(s+\lambda)v.
$$
Its vanishing gives $s=-2\lambda$, $x_{R^\perp}=\lambda(v-v_R)$ and hence $\lambda=-5\lambda$. The eigenspace is precisely $R\cap v_R^\perp=W\perp\mathbf Q(0,H,-2)$ of signature $(3,12)$; the rank of the restricted Serre form is $46-15=31$. This is a genuine one-excess **sheaf**. With $F^2=2$ pulled up from the plane blow-down of the degree-two del Pezzo, the source half-adjustment and the target operations in the note check out: the image $(2,-2H,2)$ goes to $(2,2F,0)$, then $(0,2F,-2)$, then $(0,2F,0)$. The reflection here is $(a,x,b)\mapsto(-b,x,-a)$, [Huybrechts–Stellari, Example 1(v)](https://arxiv.org/pdf/math/0411541#page=4). Only the integral tensor and spherical twist are operations on the object.

### §4: the rank-21 implication is conditional and valid

The following checks use $V$ of signature $(4,20)$ and the **geometric** eigenspace. The complement $U\perp\langle d\rangle$ forces $R$ nondegenerate of signature $(2,19)$, and $M$ is injective there. If $R$ lacks the period it is all Mukai $(1,1)$, as is $MR$, since $M^\dagger M$ is Hodge and the period is a single line. Both orthogonal ternaries then split over the reals into the positive period plane and a negative $(1,1)$ line, with no cross terms for $M$. Thus the residual squared-adjoint trace is nonnegative, contradicting $\chi\le28<42$. Consequently the period multiplier is two, and $n=\chi-2+2\operatorname{ext}^1=26=46-21+1$. The rational isometry $V(2)\simeq V$ follows by the two-square identity on paired negative coordinates and scaling a null axis in each $U$; cancellation gives $C_Y\simeq C_X(2)$.

At the first unadjusted step, imposing ordinary degree at both ends costs at most four equations. The resulting space contains the period plane, so is nondegenerate (its remaining directions are negative) and has dimension at least 17. Its two ordinary perpendiculars contain rational positive classes, making the small graph projective pointwise. The untwisted objects supplied by the analytic argument there have $\operatorname{ext}^2\le26$: the central elliptic estimate on the harmonic perpendicular, applied to nearby harmonic vectors, makes the central projection injective for sufficiently small operator-norm differences of the two differentials and adjoints. One needs only the nearby objects on this graph, not a global family.

For each primitive integral isotropic $w_i\in C_i$ the solutions $(u_i,w_i)=-1$ in the full unimodular lattice are a nonempty translate of the full lattice in $w_i^\perp$. Approximation of large multiples of independent negative vectors on the first graph (the second transported by $M$) has bounded error. Dividing the two functionals by the large multiple gives independent limits, so projecting the initial positive plane into the common kernels gives nearby positive planes. At such a point both $u_i,w_i$ are algebraic; $u_i+(u_i^2/2)w_i$ is integral isotropic. The split integral $U$ on each side can be made the degree-zero/point plane by the period theorem and signed derived Torelli; the complementary lattice is the K3 lattice and has a positive rational algebraic direction. Negating the output $H^2$ corrects orientation if necessary. The image of $R$ lies in the point perpendicular and projects isometrically to ordinary cohomology with zero kernel, since a point in that subspace would be radical. Its last coordinate functional is represented there by a rational algebraic class, by nondegeneracy and vanishing on the period plane. The negative of this class gives exactly the requisite divisor adjustment. See [Huybrechts, Chapters 6–8 and 14](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf) and [Huybrechts–Stellari, Theorem 0.1, $B=B'=0$](https://arxiv.org/pdf/math/0411541#page=1).

The unpolarized transfer works also for positive index three; I spell it out for the actual example in §5 below. The source form for Picard number one is indeed $2U\perp(-I_{16})\perp\langle-d\rangle$ (here $2U$ means two copies). A multiplier-two similarity has adjoint $2\psi^{-1}$, not $\psi^{-1}$. The premise is an **actual** complex; the rank-21 vector alone does not give the implication.

### §5: curvature, adjoint rank and Euler signs

Choose a Chern connection on $J$ so its central curvature is of type $(1,1)$. Fix the smooth pairing, and induce that line connection by a connection on $E$ with prescribed central holomorphic part, using local form frames and affine patching. For the nearby $(0,1)$ operators $A,A_J$ and all skew-adjoint perturbations, the curvature $K=(i/2\pi)(A^2-\tfrac12 A_J^2 I)$ is skew-adjoint and satisfies Bianchi. The covariant differential on endomorphisms preserves the skew part even when $A_J^2\ne0$. Thus the coexact implicit-function argument, and the normalized elliptic limit if $K\ne0$, take place inside the Dolbeault complex of $\mathfrak g$. The two equations from the $(1,3)$ and $(0,4)$ projections of the **closed total adjusted second Chern character form** are
$$
 \operatorname{tr}(aA'_0)=0,\qquad \operatorname{tr}(a^2)=0,
 \qquad A'_0=\operatorname{At}(E)-\tfrac12\operatorname{At}(J)I
$$
with matching normalization. No individual component needs to be closed before the limit. In fact only Hodge type of $w_2$ is needed here. Once $K=0$, $E^{\otimes2}\otimes J^{-1}$ with this induced operator is integrable; the character difference of its two square summands is $\sum_k2^k w_k$. This is algebraic at projective points by [GAGA](https://numdam.org/articles/10.5802/aif.59/), even without integrability of $A_J$.

The trace pairing is perfect on skew adjoints by the orthogonal adjoint eigensplitting. The middle linear map is dual to contraction of $A'_0$ by ordinary Kodaira–Spencer classes; composing gives contraction with $\operatorname{tr}((A'_0)^2)/2$. Pure point terms contract to zero. On 40 ordinary tangent inputs, in period coordinates $(x,y)$ with the period coefficient phased to $\sqrt c$, its kernel is $\Phi x=\sqrt c\,y$, $\Phi^\dagger y=\sqrt c\,x$, of dimension $e_2-2$. Thus the restricted pairing rank is $42-e_2$. A symmetric perfect space of dimension at most one more than this rank has zero quadratic cone in the linear kernel: a radical of dimension $d$ would already cost $2d$ dimensions, and a nondegenerate line has no nonzero isotropic vector. This proves the stated test; at equality it really uses the nonlinear equation. The other normalized linear traces vanish since skew adjoints have zero trace and $(A'_0)^2$ is self-adjoint in the total even grading.

Writing $S=\operatorname{tr}(\Phi^\dagger\Phi)$, the two RR identities for the centered character are
$$
 \chi(\operatorname{End}E)=S+2tu+2rz,\qquad
 \chi((\mathrm{Sym}^2E-\bigwedge^2E)\otimes J^{-1})
 =4r-8(2r+t+u)+16(r+t+u+z).
$$
The sum of the square bundles is $\operatorname{End}E$; the difference is the displayed Adams character. Half the sum plus half the difference is the alternating-form **adjoint** Euler characteristic, half the sum minus half the difference the symmetric-form one. In particular the signs and the factor $8z$ in (4) are correct. Serre duality gives $h^2=\chi-2h^0+2h^1$ on either adjoint bundle.

### §6: numerical targets

The rotation $J_0$ fixing the positive algebraic $h$ and the extra Mukai $U$ is signed. The map from its Fourier–Mukai kernel to ordinary $H^2$ agrees with the stated isometry there (the cup-versus-Mukai sign affects the plane only). The difference from $A-1$ vanishes on the rational transcendental plane and has image in $\mathrm{NS}_{\mathbf Q}$. Integrality of the tensor follows from unimodularity and primitivity, since as an abelian group $\mathrm{NS}$ splits off. Divisor vectors, $1,p$ are integral virtual Mukai vectors as stated. This proves algebraic $K_0$ realization, not a form or an Ext calculation.

For the rank-one class the two traces are $42+18$ and $-32$, the plane squared adjoint is $-16I$, and $e=21$. If a rank-one torsion-free sheaf realized it, its double dual would be trivial and the effective surface part of its quotient would have bidegrees $(1,1)$. A component carrying periods must dominate both, hence be birational in both directions and have multiplier one, a contradiction. For the alternating six-dimensional target, $tu=63,rz=-60$, the residual determinant at 2 is $1+4\cdot63\cdot60=15121$, $\chi(\operatorname{End})=50$, $\chi(\mathfrak{sp})=22+3+12+64-80=21$. Vanishing of $H^1(\mathfrak{sp})$ would suffice. The example below has a different character and form.

## 2. The graph and a line with one extra exceptional coefficient

Let $X$ be a projective K3 surface with a symplectic involution $\iota$, e.g. the Fermat quartic with two coordinates negated. This preserves the residue, and the two fixed projective lines cut out eight points in all. Use the usual diagram
$$
 X\xleftarrow{p}\Sigma\xrightarrow{q}Y,
$$
where $p$ blows up the eight fixed points $x_i$, and $q$ is the quotient by the lifted involution onto the smooth K3 resolving $X/\iota$. Write $E_i$ for the exceptional curves, $R=\sum E_i$, $N_i=q(E_i)$, $\delta=\tfrac12\sum N_i\in\operatorname{Pic}Y$. Then $q^*N_i=2E_i$, $q^*\delta=R$, $K_\Sigma=R$, $N_i^2=-2$, $\delta^2=-4$, and $q$ is finite flat of degree two. The anti-lattice of $\iota$ is $E_8(-2)$. These facts and the action on the lattices are in [van Geemen–Sarti, §§1.2–1.8](https://sarti.pages.math.cnrs.fr/home/Nikulininvolutionsjune06.pdf#page=2). Choose an anti-invariant divisor $D$ of square $-4$; it is algebraic since the periods are invariant. No nonzero multiple of $D$ is effective, by intersection with an invariant ample class. In particular $\mathcal O_X(\pm D)$ are acyclic by RR.

Let $Z=X\times Y$, $a,b$ its projections, and $i=(p,q):\Sigma\hookrightarrow Z$. It is a closed immersion: off the exceptional curves this is a graph, and in a blow-up chart the map reads $(t,s)\mapsto((t,ts),(t^2,s))$, using the local action $-1$ on both surface coordinates. The charts separate exceptional points. Put
$$
 B_0=q_*p^*:H^2(X)\to H^2(Y),\quad
 C=\delta+N_1,\quad
 W=\mathcal O_\Sigma(p^*D+R+E_1),\qquad W^!=K_\Sigma\otimes W^{-1}=\mathcal O_\Sigma(-p^*D-E_1).
$$
Then $C^2=-8$, $B_0^\dagger C=0$, $B_0^\dagger B_0=1+\iota^*$. Indeed $q^*q_*$ is the sum of the two deck operators, and the exceptional classes push to zero by $p$. Thus $B_0 D=0$ and $\operatorname{tr}(B_0^\dagger B_0)=28$.

Here are the pushforwards needed below:
$$
 p_*W=\mathcal O_X(D),\quad R^1p_*W=k_{x_1},\qquad
 Rp_* W^!=I_{x_1}(-D),\qquad H^*(W)=\mathbf C[-1]. \tag{1}
$$
For the blow-up of a smooth point $Rp_*\mathcal O=\mathcal O$: locally the blow-up is the incidence equation of bidegree one in the $\mathbf P^1$ variable, so push its two-term resolution using the acyclicity of $\mathcal O_{\mathbf P^1}(-1)$. Adding each $E_i$ once has quotient $\mathcal O_{E_i}(-1)$, while the second copy of $E_1$ has quotient $\mathcal O_{E_1}(-2)$. Subtracting $E_1$ instead gives the ideal of $x_1$ with no higher image. Also $p^*I_{x_1}\to\mathcal O_\Sigma(-E_1)$ is surjective ([Stacks, Lemma 31.33.4](https://stacks.math.columbia.edu/tag/02OS)). This proves (1), including that the edge map $H^1(W)\to H^0(R^1p_*W)$ is an isomorphism.

The sheaf $i_*W$ is simple rigid. For rigidity its local first self-Ext is the normal bundle, by the local Koszul complex, and $H^1(\mathcal O_\Sigma)=0$. On $X$ minus the eight points the normal bundle identifies with $T_X$ via the étale map to $Y$. Its sections extend as vector fields over $X$ and vanish; a section vanishing on this dense open is zero. Finally
$$
 \chi(i_*W,i_*W)=[\Sigma]^2=2\cdot 2\cdot1+28=32, \tag{2}
$$
since $[\Sigma]=2p_X+p_Y+B_0$ with $p_X,p_Y$ now denoting point classes, and the middle tensor uses the intersection pairing. Thus its second self-Ext has dimension 30.

## 3. Double mutation gives a vector bundle, not just a kernel class

Set $B=q_*W$, a rank-two bundle on $Y$, and use the evaluation sequence
$$
 0\longrightarrow F\longrightarrow b^*B\longrightarrow i_*W\longrightarrow0. \tag{3}
$$
Evaluation is onto since $q$ is finite. In particular $F$ has rank two but is not being assumed locally free. For a projection to the other surface write $T_X,T_Y$ for the relative twists in the structure sheaf of the named factor, e.g. $T_Y H=\operatorname{Cone}(a^*Ra_*H\to H)$. They are equivalences: take the exterior product of the identity kernel with the spherical twist kernel, whose inverse is the exterior product with its inverse, by convolution; see [Huybrechts–Stellari, Example 1(v)](https://arxiv.org/pdf/math/0411541#page=3). Thus $F=T_X(i_*W)[-1]$. Write $(-)^\vee$ for **derived** dual and set
$$
 G=\big(T_Y(F^\vee)\big)^\vee. \tag{4}
$$
This preserves the self-Ext dimensions of (2). We now show $G$ is a bundle.

By (1) the push of (3) has $Ra_*F=A[-1]$ with
$$
 0\to\mathcal O_X(D)\to A\to\mathcal O_X\longrightarrow k_{x_1}\to0. \tag{5}
$$
Indeed $H^1(B)\otimes\mathcal O_X\to R^1p_*W$ is the edge evaluation of (1), hence onto; the other cohomology of $B$ vanishes. Dually $R\mathcal Hom(i_*W,\mathcal O_Z)=i_*W^![-2]$ by the regular immersion and adjunction. Pushing the dual of (3) gives $Ra_*F^\vee=A'[-1]$ with
$$
 0\to H^1(B^*)\otimes\mathcal O_X\to A'\to I_{x_1}(-D)\to0,\qquad h^1(B^*)=1. \tag{6}
$$
Here $H^0(B^*)=H^2(B^*)=0$ by Serre duality. Relative duality gives $Ra_*F^\vee\simeq(Ra_*F)^\vee[-2]$; equivalently test against perfect complexes on $X$ and apply adjunction and Serre duality on $X$ and $Z$. Hence $A^\vee=A'$ in degree zero, so $A$ is locally free and $A'=A^*$. Indeed a finite module over a regular local ring with positive projective dimension has nonzero top Ext into the ring, by a minimal free resolution. Both bundles have rank two.

The potentially dangerous map in (4) is the map on first cohomology sheaves
$$
 a^*A^*\longrightarrow \mathcal H^1(F^\vee)=i_*W^!.
$$
It is the pullback of the last surjection of (6), followed on $\Sigma$ by $p^*I_{x_1}(-D)\to W^!$; this follows by naturality of evaluation for the map $F^\vee\to i_*W^![-1]$. **Both** maps are onto, including above $x_1$. Thus $T_Y(F^\vee)$ is concentrated in degree zero. Dualizing its triangle gives
$$
 0\longrightarrow a^*A\longrightarrow G\longrightarrow F\longrightarrow0. \tag{7}
$$
In particular $G$ is a sheaf as well, and since its derived dual is a sheaf the same local Ext argument makes it locally free. We have constructed a rank-four bundle with
$$
 (\operatorname{end},\operatorname{ext}^1,\operatorname{ext}^2)(G)=(1,0,30).
$$
The extra $E_1$ in $W$ matters: it gives the one-dimensional global $H^1$, the point ideal in (6), and a surjective evaluation in the dual twist. No nonintegral line bundle on $Y$ was used.

## 4. Characters, form and actual adjoint cohomology

Denote the centered character of $G$ by $w_G=e^{-j/4}\operatorname{ch}(G)$ where $j=c_1(G)$. From (5), $v(A)=(2,D,-1)$. From $\chi(B)=-1$ and GRR for $q$, $v(B)=(2,C,-3)$: its first class is $q_*(p^*D+R/2+E_1)=C$. By (3),(7), $j=D+C$ and
$$
 \operatorname{ch}_2(G)=-5p_X-6p_Y-B_0,\qquad
 \operatorname{ch}_3(G)=-(p_X C+D p_Y).
$$
For the second equality the third character of $i_*W$ is $i_*(p^*D+R/2+E_1)$, since $c_1(Z)=0$. Its integral fourth character is $\chi(W)-\int [\Sigma](2p_X+2p_Y)=-7$. Thus $\int\operatorname{ch}_4(G)=7$. Multiplication by the centering exponential gives
$$
 \begin{aligned}
 (w_G)_2&=-\tfrac92p_X-5p_Y+\Phi, & \Phi&=-B_0-\tfrac14 C D^*,\qquad D^*(x)=(D,x),\\
 (w_G)_3&=0, & (w_G)_4&=\tfrac{45}{8}p_Xp_Y,\\
 v_G^0&=4-\tfrac12 p_X-p_Y+\tfrac18p_Xp_Y+\Phi.
 \end{aligned} \tag{8}
$$
For instance $(w_G)_3=\operatorname{ch}_3-j\operatorname{ch}_2/4+j^3/48$ vanishes by $B_0D=B_0^\dagger C=0$. In the fourth component the four terms are $7-12/4+64/32-192/512=45/8$.

The correction in (8) lies precisely between the two missing blocks. Since $D^2C^2/16=2$,
$$
 \Phi^\dagger\Phi=2\operatorname{pr}_{P},\qquad P=H^2(X,\mathbf Q)^\iota\perp\mathbf Q D,
 \qquad \operatorname{sig}P=(3,12). \tag{9}
$$
In particular this **adds an ordinary negative direction** to the invariant space; it is not an extra unspecified Mukai direction. It does not add a negative direction to the rank-16 Mukai similarity space of the graph.

Now take $E=\bigwedge^2G$, $J=\det G$. Exterior multiplication gives the everywhere nondegenerate symmetric pairing $E\otimes E\to J$. The normalized exterior-square formula $w_E=\tfrac12(w_G^2-\sum_k2^k(w_G)_k)$ gives
$$
 (w_E)_2=-9p_X-10p_Y+2\Phi,\quad (w_E)_4=15p_Xp_Y,\qquad
 v_E^0=6-3p_X-4p_Y+2p_Xp_Y+2\Phi. \tag{10}
$$
Indeed $(w_G)_2^2=(45+30)p_Xp_Y$ and $(w_E)_4=-4(w_G)_4+(w_G)_2^2/2$. The period multiplier of $E$ itself is **eight**, and $e_2=15$.

Infinitesimal exterior square identifies $\operatorname{End}_0G\simeq\mathfrak{so}(E,J)$. The map lands there because trace zero acts trivially on $\det G$; on each fibre its kernel is an ideal in the simple Lie algebra $\mathfrak{sl}_4$ and the map is nonzero. Both sides have rank 15. Removing the scalar $\mathcal O_Z$ from $\operatorname{End}G$ therefore proves
$$
 h^0(\mathfrak g)=0,\quad h^1(\mathfrak g)=0,\quad h^2(\mathfrak g)=30-2=28.
$$
This is an actual $H^1$ computation by equivalences and the normal bundle, not a rigidity assumption on a $K$-class. RR checks $\chi(\mathfrak g)=60+12+12-(12+28+16)=28$. We have $28=43-e_2$; the degree-two skew-adjoint linear kernel is a nondegenerate line.

**Strictness on this six-bundle.** In fact $E$ is simple. First $A^*$ is simple by (6): its unique section up to scale is preserved, its quotient $I_{x_1}(-D)$ is simple, the extension cannot split by local freeness, and $\operatorname{Hom}(I_{x_1}(-D),\mathcal O)=0$. For $B$, the map $q^* B\to W$ has line kernel $\mathcal O_\Sigma(-p^*D+E_1)$ by the determinant formula. Its Hom to $W$ vanishes since $H^0(2p^*D+R)=0$. Adjunction thus gives $\operatorname{End}(B)=\mathbf C$.

On $U_0=Z\setminus i(\Sigma)$ the bundle $G$ is an extension of $Q=b^*B$ by $P_1=a^*A$. It is nonsplit, since a splitting would extend as an isomorphism of bundles across codimension two, contrary to simplicity of $G$. The three successive factors of $E|_{U_0}$ are $\det P_1,P_1\otimes Q,\det Q$. They have only scalar endomorphisms and no cross Homs in either direction: extend Homs by Hartogs and use Künneth, $H^0(B)=H^0(B^*)=0$, $H^0(\pm D)=0$. The adjacent extension classes are both nonzero: the off-diagonal block $f:Q\to P_1$ in local splittings acts by $p\otimes q\mapsto p\wedge f(q)$ and $q_1\wedge q_2\mapsto f(q_1)\otimes q_2-f(q_2)\otimes q_1$, respectively. These are bundle isomorphisms from $\mathcal Hom(Q,P_1)$ to the respective adjacent Hom bundles, so take the nonsplit class to nonsplit classes. Every endomorphism preserves the filtration by the Hom vanishings, acts by the same scalar on the three quotients by compatibility with the adjacent extensions, and has no strictly triangular remainder. This proves simplicity.

Equation (10) gives $\chi(E,E)=120+2(12+12)=168$, hence $\operatorname{ext}^2(E,E)\ge166$. The residual plane has squared-adjoint eigenvalues $0,48$ (its determinant is zero and squared-adjoint trace 48), so the unrestricted test would require at most $47-15=32$. It fails by a large margin. This strictness is about the object test: $G$ itself also supplies the correspondence via the ordinary criterion.

## 5. Actual transport and range

Take the full unpolarized local period graph $([z],[\Phi z])$ for $[z]\in\mathcal D(P)$ near the initial period. Local Torelli gives the deformed surfaces, and (9) makes the transported (10) Hodge there. The families can be equipped with smoothly varying Kähler metrics: project a central Kähler class orthogonally off the varying real period plane, take closed representatives smoothly specializing to the original form, and remove their $(0,2)$ parts and conjugates by $d(\beta+\bar\beta)$ using the minimum-norm solution of $\bar\partial\beta=\alpha^{0,2}$. It exists by type, varies smoothly by elliptic theory since $h^{0,2}=1$, and positivity persists. See [Huybrechts, Proposition 6.2.8, §§7.3–4, Remark 8.1.3 and §8.5](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf).

The form criterion of §1 gives algebraicity on nearby projective pairs. More explicitly the smooth skew endomorphism bundle $\mathfrak g_t$ acquires an integrable operator because the curvature on $E$ is scalar, and at every such point
$$
 \Phi_t=\tfrac18\,\pi_{2,2}\operatorname{ch}_2(\mathfrak g_t).
$$
Here $\pi_{2,2}$ is the ordinary $H^2\otimes H^2$ Künneth projection, algebraic using the point and diagonal projectors; $\operatorname{ch}_2(\mathfrak g)=4(w_E)_2$ by exterior square. This gives a rational $\mathrm{CH}^2$ correspondence of multiplier two on the moving space, without keeping $D,C$ or $J$ individually algebraic.

Consequently **every specified multiplier-two Hodge similarity** $\psi:T(S)\to T(S')$ of projective K3 transcendental spaces is algebraic if $T(S)$ embeds isometrically in $P$. Given an embedding $k$, postcompose it by a rational isometry of $P$ putting its oriented period plane inside the open graph. Real transitivity and approximation of the nonisotropic vectors in a reflection decomposition give this density. The new transcendental spaces are exactly $kT(S)$ and $\Phi kT(S)$: they have no rational $(1,1)$ vector, and their rational perpendiculars are of type $(1,1)$. Those perpendiculars have positive index one, so both K3s are projective. The Hodge isometries $k$ and $\Phi k\psi^{-1}$ extend across the algebraic complements by Witt cancellation in the rational K3 form. Apply [Buskin, Theorem 1.1](https://arxiv.org/pdf/1510.02852#page=2) and compose with the second inverse. Divisor blocks may be removed by the inverse intersection matrices.

Directly, $P^\perp\simeq\langle-1\rangle^7$ in ordinary cohomology: $E_8(-2)_{\mathbf Q}\simeq-I_8$ by the finite-index $D_8$ model and the two-square identity, and $D/2$ has square $-1$. Thus the direct embedding condition is $\langle-1\rangle^7\hookrightarrow\mathrm{NS}(S)_{\mathbf Q}$ by cancellation. For instance take a positive rational line $\ell$ in $P$ and a very general period in $P\cap\ell^\perp$. It gives transcendental rank 14 and Picard number eight, and the same is true of the image period. This uses all twelve negative directions. The form test on this particular bundle cannot take a $(2,19)$ source. The broader changes of Mukai placement in `research/proofs/ix-semireg-seed.md` are separate from this direct ordinary-space argument.

## 6. An alternating companion on the same graph

Here one can work without mutations. Let $J_2=b^*\mathcal O_Y(\delta)$. Both $\pm\delta$ are acyclic: $-\delta$ is not effective, and an effective $\delta$ would contain every $N_i$ since $\delta N_i=-1$, leaving $-\delta$ effective. Use $\delta^2=-4$ and RR. Now $J_2|_\Sigma=K_\Sigma=\det N_{\Sigma/Z}$. The codimension-two Serre construction ([Arrondo, Theorem 1 and (3)](https://arxiv.org/html/math/0610015v1)) gives the locally free nonzero extension
$$
 0\to\mathcal O_Z\to V\to K_2=I_\Sigma J_2\to0.
$$
Its determinant supplies the alternating form. The ideal is simple rigid by the regular sequence, $H^1(\mathcal O_Z)=0$ and the normal-bundle calculation above. We have $H^i(K_2)=H^{i-1}(K_\Sigma)$, one-dimensional for $i=1,3$ only, and the reverse Exts to $\mathcal O_Z$ are dual in complementary degrees. Multiplication $H^1(K_2)\otimes H^2(\mathcal O_Z)\to H^3(K_2)$ is nonzero: restriction of the $X$ class gives the nonzero $H^2(\mathcal O_\Sigma)$, and multiplication by the exceptional section induces an isomorphism $H^2(\mathcal O_\Sigma)\to H^2(K_\Sigma)$ by the $\mathcal O_{E_i}(-1)$ quotients. By Serre duality the connecting map $H^1(K_2)\to H^2(\mathcal O_Z)$ of the nonzero extension is injective. Thus $h^0(V)=1$, $h^1(V)=0$. Applying $\operatorname{Hom}(K_2,-)$ gives $\operatorname{Hom}(K_2,V)=\operatorname{Ext}^1(K_2,V)=0$ since the identity maps onto the extension line. Applying $\operatorname{Hom}(-,V)$ now gives $\operatorname{end}(V)=1$, $\operatorname{ext}^1(V,V)=0$.

Its centered second character is $-2p_X-2p_Y-B_0$. For centered rank two the fourth component is the square of the second divided by 12, here $3p_Xp_Y$. Hence $v_V^0=2+p_Xp_Y-B_0$, $e_2=14$, and $\chi(\mathfrak{sp}(V,J_2))=14+2+4+8=28$. The adjoint is $\operatorname{End}_0V$, so $(h^0,h^1,h^2)=(0,0,28)$, passing the bound 29. This alternating bundle transfers the invariant-space map; it is the six-dimensional **orthogonal** construction that reaches the extra ordinary negative direction.

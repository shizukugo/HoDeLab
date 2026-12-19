# IX.88b · D2: independent audit, a signed word, and an untwisted integral return

Independent geometric and arithmetic audit of [IX.88](../proofs/ix-nine-orbit.md).
**Result.** The construction works. The finite singular fibres in the cited example require correction. The order-three block must be retained as a six-dimensional algebraic summand. A single lifted spherical twist between two honest line tensors suffices. The local fourfold class is integral, and the return to a particular rank-seven Picard lattice gives **integral HC for the K3 square**, not just a rational multiple of the cubic operator. The polarization has degree two and the polarized group is exactly the deck group. Below I give the precise integral and rational ranges, including separate minimum-discriminant models; the latter are not obtained by dividing the integral cycle.

Work over $\mathbf C$. Write $\zeta=\exp(2\pi i/9)$, $\theta=\zeta+\zeta^{-1}$, $E=\mathbf Q(\theta)$, $b=2+\theta$, $f(T)=T^3-3T+1$, $p(X)=f(X-2)=X^3-6X^2+9X-1$. Use the embedding just displayed as active. Forms are full squares, with positive period sign, and transfer means trace, without a scalar. The K3 called $S_0$ below is the elliptic input, **not** the degree-two output $S$.

## 1. Surface and characters

Use [Artebani–Comparin–Valdés, Example 3.5, Proposition 2.2 and Table 1, D2](https://arxiv.org/html/1904.02045v1#S3.Thmtheorem5):
\[
 y^2=x^3+x+t^9+c,\qquad 4+27c^2\ne0,\qquad g(x,y,t)=(x,y,\zeta t).
\]
There are **eighteen** nodal fibres at the simple roots of $4+27(t^9+c)^2$, not nine at $t^9+c=0$. At infinity put $s=1/t$, $X=s^4x$, $Y=s^6y$. The equation becomes $Y^2=X^3+s^8X+s^3+cs^{12}$. This is minimal; the fundamental bundle is $\mathcal O(2)$, and the fibre is $I_0^*$. Thus the smooth minimal surface is K3; alternatively $e=18+6=24$, $\chi(\mathcal O)=2$, and the canonical bundle formula gives trivial canonical (the section excludes multiple fibres). See [Schütt–Shioda, §§4, 6, especially Theorem 6.8](https://arxiv.org/pdf/0907.0298). The period form $dt\wedge dx/y$ has eigenvalue $\zeta$.

Here is the resolution and fixed-point check. The $s$-chart of the first blowup, with $a=X/s,d=Y/s$, has
\[
 d^2=s(a^3+1+s^6a+cs^9),\qquad (s,a,d)\mapsto(\zeta^8s,\zeta^6a,\zeta^4d).
\]
On the double central component $R$ the three simple zeros of $a^3+1$ are permuted cyclically. Each gives an ordinary double point $d^2=s z$ whose blowup contributes an outer curve $D_1,D_2,D_3$. At $a=d=0$ the tangent weights are $(6,4)$. The $X$-chart $v=s/X$, $r_0=Y/X$ has $r_0^2=X(1+v^3)+X^7v^8+cX^{10}v^{12}$. At $v=r_0=0$ the tangent weights are $(3,7)$; $v=0$ is the identity outer component $D$, transverse to $R$. At $O\cap D$, for the zero section $O$, the weights are $(8,2)$ by the base and $X/Y$. These are all the isolated fixed points; $F_0$ is fixed pointwise. In particular $g|_R$ has order three, not nine, and none of the three attaching curves is fixed pointwise. The cube fixes $F_0,R$ pointwise and one further point on each outer component: at the three nodes just resolved, $g^3$ acts on $(s,z,d)$ by $(\rho^2,1,\rho)$ for $\rho=\zeta^3$, so the exceptional conic has exactly two fixed points, one on $R$.

Write $F$ for a fibre. By topological Lefschetz the traces of $g,g^3$ on $H^2(S_0)$ are $1,4$. Thus the characteristic polynomial is $(X-1)^4\Phi_3^3\Phi_9^2$. Use the integral lattices
\[
 I_0=\langle F,O,D,R\rangle,\qquad L_3=H^2(S_0,\mathbf Z)^{g^3},\quad K=I_0^\perp\cap L_3,\quad V=L_3^\perp\cap H^2(S_0,\mathbf Z).
\]
The Gram of $I_0$ in this order is the chain with diagonal $0,-2,-2,-2$ and first off-diagonal 1. Thus $I_0=U\perp A_2(-1)$ via $F,O+F;D-F,R$ and is the whole fixed lattice by determinant $-3$. Here $U$ denotes the integral hyperbolic plane. By D2 in Table 1, $L_3\simeq U\perp A_2(-1)^{\oplus4}$, so $|\det V|=81$. The six-space $K_\mathbf Q$ is the $\Phi_3$ part. It contains no root: all of $L_3$ is algebraic, and a root in $K$ would have an effective sign by K3 Riemann–Roch, impossible since $1+g^*+g^{2*}$ kills it.

## 2. The ideal is actually rigid

Set $X=S_0^{[2]}$, let $N$ be the closed orbit surface of $x\mapsto\{x,gx\}$, $Q_C=C^{[2]}$ for $C=O,D,R$, and $U_0=N\cup\bigcup Q_C$ reduced. Use $I=I_{U_0}$. I record the local argument because neither the fixed elliptic curve nor the nonfaithful action on $R$ can be ignored.

Off the fixed locus the ordered graph is embedded in the unordered square locally and injects globally, since $g^2x=x$ implies $gx=x$. At a fixed point choose linearized coordinates with tangent eigenvalues $\lambda,\mu$, straightening a specified invariant attaching curve as the first axis if needed (average a local equation and a transverse parameter). In the Hilbert chart of first difference direction let $x,y$ be the centres, $l$ the slope, $a$ the squared half difference in the first coordinate. Put $u=(1-\lambda)/(1+\lambda)$, $v=(1-\mu)/(1+\mu)$. At each isolated point $uv\ne0$ and the graph closure has equations $a=u^2x^2$, $uxl=vy$. With the other chart this is the blowup, recording the exceptional direction. At $F_0$ put the transverse direction first; the image is $l=0$, $a=u^2x^2$, so there is no blowup along that fibre. Consequently $N$ is the blowup of $S_0$ at the three isolated points. The plane at a fixed point on its curve has equations $y=l=0$. Its union with $N$ has equations
\[
 y-(u/v)xl=l(a-u^2x^2)=0
\]
at an isolated point, and $l=y(a-u^2x^2)=0$ at $O\cap F_0$. Away from fixed points the two sheets have the same local normal crossing model $(c,df)$: in the ordered cover identify the second coordinate via $g^{-1}$, then use the diagonal and the product of the curve with itself. The common curve on $N$ is the strict transform of $C$; on the plane it is the smooth conic of pairs $\{z,\lambda z\}$ in a coordinate on $\mathbf P^1$, since $1+\lambda\ne0$ also for order three. The three planes are pairwise disjoint: two underlying curves have at most a reduced transverse point in common, not a length-two subscheme. The attaching conics are disjoint, and $U_0$ is lci.

On $N$ a normal section of the union gives meromorphic normal displacements with at worst simple poles along the three conics, the polar direction tangent to the opposite sheet: on $c=d=0$ divide the displacement at $df$ by $f$. On the ordinary graph identify its normal with $T_{S_0}$ by $dg^{-1}v_2-v_1$. The polar vectors from a plane are tangent to $C$. Contraction with the K3 two-form consequently gives logarithmic poles on $O+D+R$. At the generic point of $F_0$ a displacement of $a$ moves the half difference $ux$ by at most a simple pole, and a displacement of $l$ is harmless. Extension across isolated points in a locally free sheaf gives a form in
\[
 H^0\bigl(\Omega^1_{S_0}(\log(O+D+R))(F_0)\bigr).
\]
If the form vanishes, the section is zero on $N$ and vanishes on each common conic in the restriction to the plane. Using $N_{U_0/X}|_Q\subset N_{Q/X}(\text{conic})$ from the local equations, the remaining section is in $H^0(N_{Q/X})=H^0(\Omega_Q^1)=0$ because $Q$ is Lagrangian. Thus this association is injective.

The only horizontal residue, on $O$, vanishes by the one-pole residue theorem on a general fibre. The other two are constants since their curves miss $F_0$. By naturality of the twisted residue sequence, their linear combination of $c_1(D),c_1(R)$ must die under $H^1\Omega^1\to H^1\Omega^1(F_0)$. In the invariant part its kernel is spanned by $c_1(F)$: in $\Omega^1(F_0)|_{F_0}$ the conormal generator $dt/t$ is invariant, the differential quotient has nontrivial character $\zeta^{-1}$, and the boundary of $dt/t$ is $c_1(F_0)$ up to a common normalization. Exactness of taking invariants and independence in $I_0$ give both constants zero. Finally a section of $\Omega^1(F_0)$ comes from the base. Indeed the cotangent extension on a general smooth fibre is nonsplit by the nonconstant $j=1728\cdot4/(4+27(t^9+c)^2)$, so the section kills the vertical tangent and its coefficient descends by connected proper fibres. Pullback to $O$ places the base form in $H^0(\mathbf P^1,\Omega^1([0]))=0$.

This proves embedded rigidity. The two-generator Koszul resolution gives $\mathcal E xt^1(I,I)=(I/I^2)\otimes\det N_{U_0/X}\simeq N_{U_0/X}$ and normality gives $\mathcal E nd(I)=\mathcal O_X$. Local to global and $H^1(\mathcal O_X)=0$ now give $\operatorname{ext}^1(I,I)=0$ and simplicity. No framed deformation of a second section is needed.

## 3. Classes and spectrum before placing

Use $2\delta$ effective, $L=H^2(X,\mathbf Z)=H^2(S_0,\mathbf Z)\perp\mathbf Z\delta$, $\delta^2=-2$, and $q$ the Beauville form. For a fourth class $J$ define $q(B_Jx,y)=\int Jxy$; write $x^*=q(x,-)$ and $q_X$ for the class giving the identity. Polarized Fujiki and [Taelman, §§7.2–7.3](https://arxiv.org/html/1906.08081v5#S7.SS2) give
\[
 B_{xy}=xy^*+yx^*+q(x,y)1,\qquad \int J^2=\tfrac12(\operatorname{tr}B_J^2-(\operatorname{tr}B_J)^2/25),\qquad c_2(X)=30q_X.
\]
On $N$ an incidence divisor pulls back by $1+g^*$ and $\delta$ restricts to $F_0+\sum e_i$ by the simple factors of the diagonal ideal in the ordered blowup. On a plane these restrictions are $(x,C)H$ and $H$ (the diagonal is a conic). With $d_0=O+D+R$, $B=B_{[U_0]}$ is therefore
\[
 B(y+j\delta)=(2+g^*+g^{*-1})y+2jF+(3j/2-(F,y))\delta+
 \sum_{C=O,D,R}(C-\delta/2)(C-\delta/2,y+j\delta).
\]
It equals $1$ on $K$, $2+g^*+g^{*-1}$ on $V$ (each cubic root four times), and on $(F,O,D,R,\delta)$ has columns
\[
 B_5=\begin{pmatrix}4&0&0&0&2\\1&2&1&0&1\\0&1&2&1&1\\0&0&1&2&1\\-1/2&-1/2&0&1/2&0\end{pmatrix}.
\]
Its total traces are $40,108$ for the first two powers, so $[U_0]^2=22$, $c_2(X)[U_0]=48$. For the dualizing class, order the isolated points as $O\cap D,D\cap R,$ the remaining point on $R$. On $N$ one adds the strict transforms to $K_N$ and gets $\pi^*d_0-e_1-e_2$; on each plane one gets $-H$. Thus the pushforward is $q_Xd_0$: on the K3 part $2d_0-d_0=d_0$, on $\delta$ the value is $1+2-3=0$. Normalization gives $\chi(\mathcal O_{U_0})=2+3-3=2$. By lci RR the codimension-two and -three characters are $[U_0],-q_Xd_0/2$, and the top Mukai component integrates to $2-48/24=0$. Consequently
\[
 \chi(I,I)=3-4+22=21,\qquad \operatorname{ext}^2(I,I)=19
\]
by rigidity and Serre duality.

Adjoin null axes $\alpha,\beta$ with $(\alpha,\beta)=-1$. In [Taelman, Proposition 3.5](https://arxiv.org/html/1906.08081v5#S3.Thmtheorem5) use $\Psi(1)=\alpha^2/2$, $\Psi(x)=\alpha x$, $\Psi(xy)=xy+q(x,y)\alpha\beta$, $\Psi(q_Xx)=\beta x$, $\Psi([\mathrm{pt}])=\beta^2$. The last normalization follows by applying the multiplication derivation four times to $\alpha^2/2$. Write $T_{xy}=xy^*+yx^*$ on the extended space. For $v=\operatorname{ch}\sqrt{\mathrm{td}}$, take $A=T_{\Psi(-v(I))}+17/10$. Indeed the scalar subtraction for any fourth class is $\operatorname{tr}B_J/25$ on all axes, and $\sqrt{\mathrm{td}}=1+5q_X/4+25[\mathrm{pt}]/32$. The result, in $(k,y,l)$ coordinates, is
\[
 A(k,y,l)=(5k/4+l,\ By+kd_0/2,\ 25k/16-(d_0,y)/2+5l/4).
\]
On the seven-block $\alpha,I_0,\delta,\beta$ direct multiplication gives
\[
 r=\alpha-O+D-R-3\beta/4,\qquad r^2=-17/2,\quad Ar=r/2,\qquad p(A)=-rr^*/4.
\]
The last identity is on the seven-block only; $p(1)=3$ on $K$. Thus $\ker p(A)$ has $E$-dimension six: four from $V$ and two from the seven-block. The remaining summands are $\mathbf Qr$ and $K_\mathbf Q$. The sum is orthogonal and semisimple by self-adjointness and separability. As an independent rank check, in the extended $(-1,1)$ Lie piece of [Taelman §§2–3](https://arxiv.org/html/1906.08081v5#S2.SS3) at a normalized period $z_0$ one has $N_xz_0=x$, $N_xu=-q(x,u)\bar z_0$ on $\langle z_0,\bar z_0\rangle^\perp$, $N_x\bar z_0=0$. The Todd-corrected cap operators fill this piece by the faithful volume contraction and dimension 23, as in IX.75 §4. The commutator vanishes exactly for $Ax=b_{\rm act}x$, so rank $23-(6-2)=19$. The deformation proof below does not require the cap argument.

## 4. Placement with one lift and two line tensors

Set $H=-2F+\delta/2$, $w=(1,H,-1/4)$, $z=Aw$, $t_2=A^2w$. In $(\alpha,F,O,D,R,\delta,\beta)$,
\[
 z=(1,-7,-1,1,1,1,9/4),\quad t_2=(7/2,-26,-13/2,7/2,9/2,9/2,63/8).
\]
The Gram of $(r,w,z,t_2)$ is
\[
 \begin{pmatrix}-17/2&3&3/2&3/4\\3&0&-1&3/2\\3/2&-1&3/2&63/4\\3/4&3/2&63/4&631/8\end{pmatrix},\qquad \det=1436.
\]
In particular $p(A)w=-3r/4$ and $P_4=\langle r,w,z,t_2\rangle=\mathbf Q[A]w$. The projection $w_E=w+6r/17$ has first three moments $(18,-8,30)/17$. Its $E$-square is $(80-44\theta+18\theta^2)/(17 f'(\theta))$, by $\operatorname{Tr}(Q(\theta)/f'(\theta))=[T^2](Q\bmod f)$. Its signs are $+,-,+$ since the numerator is positive at each place. Thus $P_4$ has signature $(2,2)$. Its perpendicular in the cubic kernel, denoted $W_0$, has $E$-dimension five and signatures $(2,3),(0,5),(0,5)$ since it contains the period plane and $K$ is negative.

Write $B_a(k,y,l)=(k,y+ka,l+(a,y)+ka^2/2)$ for the extended exponential and $J_0(k,y,l)=(l,-y,k)=-s_{\alpha+\beta}(k,y,l)$. With the effective half $\delta$, [Beckmann, Definition 5.2 and Proposition 7.2](https://arxiv.org/html/2103.13382v4#S7.SS2) gives $P_-=B_{-\delta/2}J_0B_{\delta/2}$ for the **lift of the twist in $\mathcal O_{S_0}$**, not a spherical twist in $\mathcal O_X$. The upper lift $P_+=B_\delta P_- B_{-\delta}$ also follows from [Taelman, Theorem 9.4](https://arxiv.org/html/1906.08081v5#S9.SS2), where the half used is $c_1(\mathcal E)=-\delta$. All these signed exchanges have determinant $+1$ in dimension 25, so [Taelman, Theorem 4.9](https://arxiv.org/html/1906.08081v5#S4.Thmtheorem9) gives the symmetric-square action without a shift. Put $v_0=-5F-O+D+R+\delta/2=z_{\rm ord}-H$. The actual word is
\[
 \boxed{Q=B_{-5F-O+D+R+\delta}\,P_-\,B_{2F-\delta}
       =B_{-5F-O+D+R}\,P_+\,B_{2F}=B_{v_0}J_0B_{-H}.}
\]
The last expression is only a matrix factorization. In particular the $\alpha$-entry of $z$ is **one**, not zero, so the difference $z_{\rm ord}-H$ matters. We get $Qw=\beta$, $Qz=\alpha-3\beta/4$. For $G=Q(I)$ (using the functor word), $A_0=QAQ^{-1}$ represents $-v(G)$ with unchanged scalar. The first two slots of $A_0\beta$ give $\operatorname{rk}G=1$ and $c_1(G)=0$. This is an actual perfect complex of virtual rank one, not asserted to be an ideal or bundle.

The space $W=QW_0$ is ordinary by orthogonality to $Qw,Qz$. Let $C=\operatorname{pr}_L A_0|_{L_\mathbf Q}$. Multiplication of the three factors gives
\[
 C=B+v_0v_0^*-HH^*,\quad C|_W=b,\quad C|_K=1,\quad
 B_{c_2(G)}=C+2I.
\]
For the first identity, $Q^{-1}x=-(v_0,x)w-(0,x,(H,x))$ on ordinary inputs; the outgoing first coordinate after $QA$ vanishes by $A_0\beta$. For the last, the ordinary block minus the $\beta,\beta$ entry $-3/4$ is the contraction of $c_2(G)-c_2(X)/24$, and $30/24=5/4$. In the five-block the matrix of $C$ is
\[
 \begin{pmatrix}9&6&10&5&5\\2&4&3&1&2\\-1&-1&0&0&0\\-1&-2&-1&1&0\\-1&-1/2&-1&0&0\end{pmatrix}.
\]
The ordinary projections of $-Qr$ and $-Q(t_2-r/2)$ are respectively
\[
 u=-13F-4O+4D+2R+\delta,\qquad t=-20F-6O+3D+5R+3\delta.
\]
Here $t$ is now a divisor, not the base coordinate. The ordinary complement of $W$ is $M_\mathbf Q=\langle u,t\rangle_\mathbf Q\perp K_\mathbf Q$, with
\[
 G_{u,t}=\begin{pmatrix}14&50\\50&76\end{pmatrix},\quad
 C|_{u,t}=\begin{pmatrix}2&2\\3&6\end{pmatrix},\quad \det G_{u,t}=-1436=-4\cdot359.
\]
In particular $X^2-8X+6$ and the scalar 1 cannot add to the active multiplicity five. The traces of $B_{c_2(G)}$ and its square are $90,416$, giving $c_2(G)^2=46$ and $c_2(G)c_2(X)=108$.

An integral refinement on **all** $L$ is
\[
 C\xi\equiv (F,\xi)\delta/2\equiv (u,\xi)\delta/2\pmod L.
\]
Indeed on the K3 factor twice the possibly fractional $\delta$ coefficient is given modulo two by $-d_0+(v_0)_S-H_S=-3F-2O$, and $C\delta$ is integral. Thus $C$ preserves $W\cap L$ integrally, though not necessarily $L$.

## 5. Actual local deformation

Use the unpolarized local period chart of $X$ along the positive quadric of the active real factor of $W$, of complex dimension three, through the original period. The orthogonal $M_\mathbf Q$ stays algebraic and $u^2=14>0$, giving projectivity at every such period by [Huybrechts, local Torelli](https://arxiv.org/pdf/alg-geom/9705025) and [corrected Theorem 2](https://arxiv.org/pdf/math/0106014). The tangent of the ambient period domain is the complex perpendicular to the two period lines in $L_\mathbf C$, of dimension 21. The parallel class $J=c_2(G)$ stays Hodge since $B_J$ fixes the period line up to scalar. At the centre the contraction of $\operatorname{ch}_2(G)=-J$ has rank $21-(5-2)=18$: for a period derivative $x$ and varying $(1,1)$ vector $y$, differentiating the pairing with $z_0 y$ gives $q((B_J-\mu)x,y)$ when $B_Jz_0=\mu z_0$. These products span $H^{3,1}$ by the symmetric square description. This computes the derivative rather than assuming the Hodge locus reduced.

For clarity, the two-trace argument of IX.75t §1 uses **zero** adjustment here. With the Chern–Weil normalized Atiyah class $a$ the map $k\mapsto(\operatorname{tr}k,\operatorname{tr}(ka))$ on $\operatorname{Ext}^2(G,G)$ is injective: scalar classes give dimension one in the first slot, while $\kappa\lrcorner a$ give zero there and $\kappa\lrcorner\operatorname{ch}_2(G)$ in the second by cyclicity. This exhausts dimension 19. Here is why this gives an integral class, beyond an endomorphism complex. Resolve $G$ by a bounded holomorphic bundle complex and take its Dolbeault superconnection $D_0$; put $\partial_E=[D_0,-]$. In a differentiable trivialization vary the Dolbeault symbols smoothly, keeping the same graded smooth bundle. Correct by a degree-one coexact form so that $\partial_E^*K_s=0$, $K_s=(i/2\pi)D_s^2$. The implicit function theorem on central coexact Sobolev spaces $H^k\to H^{k-2}$, $k>7$, applies since the derivative is $(i/2\pi)\partial_E^*\partial_E$ there. Adding the zero $\partial_E\partial_E^*$ term on the correction gives ellipticity and bootstrapping. The fibres admit smoothly varying Kähler metrics locally by Kähler stability.

If nonzero curvatures persisted at Hodge points approaching zero, divide by their $H^{k-1}$ norms. Bianchi, convergence of the operators and the gauge condition force a subsequence to converge in $H^{k-1}$ to a nonzero central harmonic $k_0$ by the elliptic estimate off the finite harmonic space. Extend the superconnections by smooth grading-preserving $(1,0)$ connections; write $H_s$ for curvature in holomorphic degree one in the same normalization. The supertrace of the curvature and half its square represent $c_1$ and $\operatorname{ch}_2$ even before integrability by Chern–Weil transgression. Their $(0,2),(1,3)$ components are $\operatorname{str}K_s,\operatorname{str}(K_s H_s)$ with zero harmonic projections by the two Hodge conditions and Kähler identities. Divide and pass to the limit: the two traces on $k_0$ vanish since $H_0$ represents $a$, a contradiction. Thus $D_s^2=0$ itself. By [Bondal–Rosly, Theorem 3.7](https://arxiv.org/html/2211.11112#S3.SS4), projective GAGA and finite locally free resolutions we get an actual algebraic perfect complex on every sufficiently near indicated $Y$. A homotopy equivalence with its bundle-resolution model reduces modulo positive Dolbeault form degrees to a homotopy equivalence of smooth bundle complexes. Hence their integral topological $K$-classes agree. In particular $J_Y=c_2(G_Y)\in\mathrm{CH}^2(Y)$ is integral and realizes the transported class. There is no assertion of effectivity.

At very general such periods $\mathrm{NS}(Y)=M=L\cap M_\mathbf Q$: a nonzero rational vector of $W$ has nonzero active projection, and the period quadric spans the active factor, so one discards only countably many proper hyperplanes. In what follows take such a point, or any one here with this same Picard lattice.

## 6. Integral lattice and a null of algebraic divisibility one

In fact $M=L^\vee\cap M_\mathbf Q=\mathbf Zu+\mathbf Zt\perp K$. Indeed for $au+bt+k$ in the dual, pairing against $O,D,R$ forces $a+5b,10a+7b,7b$ integral, hence $43b,7b$ integral and then $a,b$ integral. The remaining $k$ lies in the K3 lattice by unimodularity and is in $K$ by definition. In particular this calculation excludes even a half-glue with the nontrivial discriminant of $L$.

The inclusion $I_0\perp K\subset L_3$ has index three. Its glue injects into the order-three group of $I_0$ by primitivity, and is nontrivial since the projection of an outer $D_i$ is $(F-D-2R)/3$. This pairs with an order-three nondegenerate subgroup in $A_K=K^\vee/K$ by the anti-isometry of the glue. Its orthogonal is $A_{L_3}$, so $A_K=(\mathbf Z/3)^5$. Thus for $T=W\cap L$,
\[
 |\det M|=1436\cdot243=348948,\qquad |\det T|=2|\det M|=697896.
\]
For the last equality the pairing map $L\to M^\vee$ is onto: its dual kernel modulo $M$ is exactly $(L^\vee\cap M_\mathbf Q)/M=0$. Hence $[L:M\perp T]=|\det M|$. One can now specify $T$ without a saturation operation. With
\[
 x=2F-2O-D-R+2\delta,\quad Cx=F-4O+2R,\quad C^2x=-5F-12O+3D+9R+\delta,
\]
these vectors are perpendicular to $M$ and have Gram
\[
 G_x=\begin{pmatrix}-22&-20&-48\\-20&-48&-130\\-48&-130&-368\end{pmatrix},\quad \det=-8616.
\]
As $81\cdot8616=697896$, we have the **integral** orthogonal decomposition
\[
 T=V\perp\mathbf Z[b]x.
\]
On $V$ the action is $2+g^*+g^{*-1}$. Also $\mathcal O_E=\mathbf Z[b]$: the discriminant of $f$ is $81$, and $f(2+X)$ is Eisenstein at 3.

Take
\[
 y=5D_1-3D_2-2D_3\in K,\qquad e=t+y.
\]
Then $y^2=-76$, $e^2=0$, and $e$ has divisibility one in $M$. Indeed $(e,u)=50,(e,t)=76$ leave only two to exclude, and $K$ is unimodular at two while $y$ cannot be twice a vector of an even lattice by its square. Choose $k$ with $(k,e)=1$ and replace it by $k-k^2 e/2$ to split off $U_e$ in $M$. For any $a u+c t+v\perp e$ write $v=(c+50a/76)y+v'$ with $v'\perp y$. Its square is
\[
 -359a^2/19+(v')^2.
\]
A root therefore has $a=0$, and subtracting $ce$ would give a root in $K$, impossible. Thus the negative definite $N_e=e^\perp_M/\mathbf Ze$ is rootless.

### Explicit Gram for the quotient

For completeness, write $D_4=\{d\in\mathbf Z^4:\sum d_i\in2\mathbf Z\}$ with positive Euclidean squares. In the **negated** perpendicular of $\langle F,F+O\rangle$ in $L_3$ there is a model
\[
 \{(a,d)\in (D_4^\vee)^2:a\equiv d\pmod{D_4}\},\qquad a^2+3d^2.
\]
The first $D_4$ has simple roots $(D_1,R,D_2,D_3)=(\varepsilon_1-\varepsilon_2,\varepsilon_2-\varepsilon_3,\varepsilon_3-\varepsilon_4,\varepsilon_3+\varepsilon_4)$, denoted $\alpha_i$. To prove the model, this root lattice is primitive since its three nonzero discriminant classes all have square 1 modulo 2. Its rank-four perpendicular $B'$ glues along the full order-four group (the ambient determinant is odd), so $\det B'=4\cdot81$, with 3-part elementary of length four. Thus $B'=B_0(3)$ for an even positive rank-four lattice $B_0$ of determinant four. The 2-discriminant of $B_0$ has the same three nonzero norms 1 by the opposite glue and the odd factor 3. Adjoining any such class gives an integral odd unimodular lattice of rank four, isometric to $\mathbf Z^4$: Minkowski's convex body theorem on balls of radius just below $\sqrt2$ gives a vector of square one successively in dimensions four through one. The even sublattice is exactly $D_4$. Permutations of the three arms act as all permutations on its nonzero discriminant classes (the three outer fundamental weights), so one can take diagonal glue. This proves the claimed model without a definite-genus uniqueness assumption.

Now $K$ in these positive coordinates has $a\perp\varepsilon_1+\varepsilon_2,\varepsilon_2-\varepsilon_3$ since $D-F$ is the negative highest root. Its $a$ coordinates have basis $p_1=(1,-1,-1,1)/2$, $p_2=(0,0,0,-1)$, with $d\equiv a\pmod{D_4}$. Our $y$ has coordinates $((5,-5,-5,1),0)$; $k=(p_2,p_2)$ has $(k,e)=1$ in original signs, and $k+2e$ is a null partner. Modulo $e$ use representatives $m u+(a,d)$; for $a=i p_1+j p_2$ orthogonality is $8i-j=50m$. A basis in the resulting $(m,a,d)$ coordinates is
\[
 (1,(3,-3,-3,5),0),\qquad(1,(7,-7,-7,-5)/2,p_1),\qquad(0,0,\alpha_i)\ (1\le i\le4).
\]
Indeed the first two have $(m,i)=(1,6),(1,7)$. Hence $N_e=-P$ for the positive Gram
\[
 \boxed{P=\begin{pmatrix}
 38&5&0&0&0&0\\5&32&3&0&-3&0\\0&3&6&-3&0&0\\0&0&-3&6&-3&-3\\0&-3&0&-3&6&0\\0&0&0&-3&0&6
 \end{pmatrix}.}
\]

## 7. Untwisted K3 and minimal finite symmetries

Adjoin $v^2=2$ perpendicular to $L$ and glue by $(\delta+v)/2$ to form the even unimodular Mukai lattice $\widetilde L$ of signature $(4,20)$, with $v$ algebraic. Then $v^\perp=L$ integrally. The full algebraic lattice is $M\perp\mathbf Zv$: a further algebraic half-glue would project into $L^\vee\cap M_\mathbf Q=M$. Split off $U_e$ with $e=(0,0,1)$ and its partner $(-1,0,0)$. Its perpendicular in $\widetilde L$ is the K3 lattice $\Gamma$, with $v=(0,h,0)$. Both axes were algebraic so the period is **unshifted** in $\Gamma$, and
\[
 \boxed{\mathrm{NS}(S)=\mathbf Zh\perp(-P),\qquad h^2=2,\qquad T(S)_{\mathbf Z}=T.}
\]
Here $S$ exists by the marked K3 period theorem. The positive vector $h$ has no perpendicular root, so after the sign and chamber choice it is ample (reflections in algebraic roots leave the period and $T$ fixed). See [Huybrechts, Chapters 6–8 and 14](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). The Picard discriminant group is $(\mathbf Z/2)^3\oplus(\mathbf Z/3)^5\oplus\mathbf Z/359$ by $M=U_e\perp(-P)$ and the elementary divisors $2,718$ of its initial binary. The lattice has $\operatorname{div}_{\mathrm{NS}}h=2$, so **every** divisor of $|h|$ is integral by ampleness. Riemann–Roch and Kodaira vanishing give a net with no fixed part. Resolving any base points, its image cannot be a curve since a general line on a nondegenerate plane curve would give a reducible member. A base point would lower its generically finite degree to at most one, contradicting nonrationality. Thus this is a finite double plane with smooth sextic branch (a smooth double cover has smooth branch, and the canonical formula gives degree six).

The Hodge endomorphism field of $T_\mathbf Q$ is exactly $E$. Indeed the transcendental structure is simple by polarization and absence of rational $(1,1)$ vectors; evaluation at the period embeds its endomorphisms in $\mathbf C$, with adjunction acting by conjugation. A strictly larger field would have degree 15, hence trivial adjoint, forcing both period lines into a single one-dimensional character space. Therefore a Hodge isometry on $T$ is $\pm1$. Any finite-order symplectic automorphism acts identically there. If nonidentity its linearized fixed points are isolated with weights $\lambda,\lambda^{-1}$; holomorphic Lefschetz gives $2=\sum 1/|1-\lambda|^2$, so there are at most eight. Topological Lefschetz gives at least $2+15-7=10$, impossible. In particular **every finite subgroup** embeds in $\{\pm1\}$, and $\operatorname{Aut}(S,h)$, finite as a polarized K3 group, is exactly the deck group. Thus the branch sextic has trivial projective stabilizer: each stabilizer lifts by choosing a square root of its scalar on the equation.

This is not a claim that the whole unpolarized group is finite. In fact $P(z)\equiv2(z_1+z_2)^2\pmod3$, so a root $a h+z$ forces $3\mid a$. Take $f_0=3h+y'$ with $y'=(2,1,1,0)$ in the $D_4(3)$ part, of positive norm 18 there. This null has no perpendicular root, since subtracting $(a/3)f_0$ would give a root perpendicular to $h$. By root reflections put it in the nef cone (reflect in negative-pairing irreducible curves, decreasing its positive integral ample degree). The integral translations
\[
 x\longmapsto x+(f_0,x)d-(d,x)f_0-\tfrac12d^2(f_0,x)f_0,\qquad d\in f_0^\perp\cap\mathrm{NS}(S),
\]
using the moved null, preserve the period and ample cone: signs of roots are detected by their nonzero pairing with that nef ray. They give a $\mathbf Z^5$ subgroup by strong Torelli (the translation parameters add modulo the null line).

## 8. Integral correspondence, despite the moduli obstruction

Take $\mathcal M=M_h(0,h,0)$. Its sheaves are pure, generically rank one on their integral supports, so proper nonzero subsheaves have nonzero zero-dimensional quotient. There is no strictly semistable object; smooth genus-two supports with degree-one line bundles give examples. The primitive positive-square Mukai theorem gives a projective $\mathrm{K3}^{[2]}$-type space with an integral Hodge isometry $\Theta:v^\perp\to H^2(\mathcal M,\mathbf Z)$. For the rank-zero hypothesis see [Yoshioka, Theorem 8.1 and §8.1.2](https://arxiv.org/pdf/math/0009001), and for the precise normalized isometry and obstruction see [Mattei–Meinsma, Theorems 3.1, 3.8, Definition 3.6 and Theorems 1.2, 4.5](https://arxiv.org/html/2404.16652v2#S3). The obstruction on $\mathcal M$ has exact order two because $\operatorname{div}_{\mathrm N(S)}v=2$. There is **no twist on $S$**.

An overall sign on $\Theta$ makes the identification from $H^2(Y,\mathbf Z)$ orientation preserving, hence parallel transport: compare with one transport and apply [Markman, Lemma 9.2](https://arxiv.org/pdf/1101.4606#page=32) since the Beauville discriminant group has order two. By [Markman, Theorems 2.2 and 3.2(1)–(2)](https://arxiv.org/pdf/1101.4606#page=9) the corresponding inseparable marked points have an effective **integral** cycle $\Xi$ on $Y\times\mathcal M$ inducing this identification in degree two and total parallel transport. It is algebraic by projectivity. Thus $Z=\Xi_*J_Y\in\mathrm{CH}^2(\mathcal M)$ satisfies
\[
 \int_{\mathcal M} Z\,\Theta(x)\Theta(y)=((b+2)x,y),\qquad x,y\in T(S),
\]
since the transport preserves products, and the overall sign cancels. A bare birational graph is not needed. Write a cycle representative $Z=\sum n_i Z_i$ and put $K_Z=\sum n_i[\mathcal O_{Z_i}]$; it has Chern character beginning at $Z$ in codimension two. Do not presume $Z$ is an effective subscheme.

Let $\mathcal U$ be universal over $S$ times the stable moduli gerbe of $\mathcal M$. On $S_1\times S_2$ times this same gerbe, the two legs $\mathcal U_1^\vee\otimes^{\mathbf L}\mathcal U_2$ have opposite weights, and their product descends to an ordinary perfect complex $D$ on $S_1\times S_2\times\mathcal M$. This also follows étale locally since the base-line factors on two universal families cancel canonically, including the scalar cocycles. The dual is derived. Use the ordinary projection $p_{12}$ and set
\[
 R_0=(p_{12})_!\bigl([D]p_{\mathcal M}^*K_Z\bigr)\in K_0(S\times S),\qquad
 \boxed{Z_b=-c_2(R_0)-2\Delta_S\in\mathrm{CH}^2(S\times S).}
\]
For an ordinary GRR check choose an inverse-weight bundle $A$ of positive rank $m$ on the moduli gerbe, e.g. the dual of the pushforward of a sufficiently positive surface twist of the universal sheaf. Let $u'=\operatorname{ch}((\mathcal U\otimes A)_{\mathrm{desc}})/m$ and $d_A=\operatorname{ch}((A^\vee\otimes A)_{\mathrm{desc}})/m^2$. Then $d_A$ has constant one, $u'_0=0$, and $u'_1=h+d$ with $d$ from the base. The exact identity is
\[
 \operatorname{ch}(R_0)=(p_{12})_*\bigl((u'_{1\mathcal M})^\vee u'_{2\mathcal M}\operatorname{ch}(K_Z)\operatorname{td}(\mathcal M)/d_A\bigr).
\]
For the $T\otimes T$ part of $\operatorname{ch}_2$ the total codimension upstairs is six; each universal leg costs at least two and $K_Z$ costs two. Hence only the two codimension-two universal terms and $Z$ occur. Both dual and product signs here are positive. The normalized quasi-universal formula in the cited Definition 3.6 and Theorem 3.8 identifies $(p_{\mathcal M})_*(u'_2 x)$ with $\Theta(x)$ for $x\in T$, up to the same harmless convention sign. No Todd term affects this component. It follows that $\operatorname{ch}_2(R_0)$ acts by $b+2$ on $T$. The first Chern square has zero such pairing since both its divisor summands are algebraic. Thus $Z_b$ acts by **$b$ with multiplier one**. As a further sign check $d=\pm\Theta(e)$ by the point-vector formula; $(Ce,e)=556-76=480$, so $\operatorname{rk}R_0=-\int Z d^2=-480$.

Now $\operatorname{End}_{\rm HS,\mathbf Z}T=\mathcal O_E$: the action just constructed supplies $\mathbf Z[b]$, and every integral endomorphism is an algebraic integer. Any integral degree-four Hodge class on $S^2$ differs from an integral polynomial in the cycle by the two point classes and a middle tensor annihilating $T$. The latter is rationally in $\mathrm{NS}\otimes\mathrm{NS}$ by Hodge orthogonality, hence integrally there by primitivity (extend a basis as abelian groups). Künneth and unimodularity identify the middle tensor with a lattice endomorphism. This proves integral HC in degree four; the other degrees on the square follow from divisors, points and Künneth. No division in Chow or algebraic inverse to a similarity was used.

## 9. Exact integral period range

The conclusion on the integral type propagates beyond the local open. Fix the embedded integral $E$-module $T=V\perp\mathbf Z[b]x$ with its specified action in $\Gamma$ and the degree-two vector $h$ above. On either component of the active period domain remove the perpendiculars of all integral roots in $h^\perp$. These are locally finite: $h^\perp$ has positive index two and roots perpendicular to positive planes in a compact set are bounded by the associated positive majorants. No such hyperplane contains the domain by rootlessness of $N_e$ and the nonzero active projection of every nonzero rational $T$ vector. The complement is connected in each component (a path can avoid the locally finite complex hypersurfaces). Each point admits a marked $h$-ample K3 by the period and chamber theorems, with local families by local Torelli; equal marked periods in this polarized locus give the same marked surface by strong Torelli.

In a simply connected small chart use a relative projective embedding by a high power of $h$ and take products of relative Hilbert spaces of surfaces in the fibre square with signed integral coefficients. Equivalently pull back the projective Hilbert schemes of the ambient projective space and impose containment in the family. For each set of Hilbert polynomials these spaces are proper over the chart. On a connected component the induced fibre cohomology class is flat by the universal flat family, so the equation that the action on the **fixed marked** $T$ equals $b$ is constant there. The locus of solutions is therefore a countable union of closed analytic images by proper mapping. The initial chart contains all periods outside countably many proper hyperplanes in a nonempty open by §§5–8. Baire forces a matching image to be the entire connected chart. Repeating along overlapping charts gives the whole component. Complex conjugation gives the other one (reverse the marking sign on $H^2$ for the ample class; the two input/output signs cancel). This is the signed integral version of the spread in IX.73 §1, not extension by an unmarked rational change of basis.

In particular the integral square conclusion holds for **any** projective K3 with this integral transcendental $E$-lattice and matching active embedding. Indeed the length of $A_T$ is five, the complementary signature is $(1,6)$ and $7=5+2$, so the primitive embedding into $\Gamma$ is unique up to an ambient integral isometry by [Nikulin, Theorem 1.14.4](https://iopscience.iop.org/0025-5726/14/1/A06/pdf/IZV_14_1_A06.pdf), also stated in [Hassett–Tschinkel, Proposition 2.4](https://arxiv.org/html/2303.03294v2#S2). The chamber change uses reflections fixing $T$. At Picard jumps of the marked domain the propagated cycle still acts on the full marked $T$; one must recheck the full endomorphism order to infer integral HC there. In particular if the actual transcendental part has $E$-rank three, its full field is still $E$ by the odd-degree argument, giving the same integral HC conclusion. Such sections exist: approximate a negative real normal subspace by two $E$-vectors and take a general period of its perpendicular in the ample open. The compact factors are automatically negative, and the same hyperplane argument gives precisely the selected $E$-rank. Rank four works by one normal and has integral HC when the full field is $E$.

## 10. Precise rational type and subforms

There is a simple independent rational description:
\[
 \boxed{W\simeq\langle\theta-1,-1\rangle\otimes\langle1,3\rangle\ \perp\ \langle4\theta-22/3\rangle.}
\]
The three moments of $x$ in §6 give $h(x,x)=4\theta-22/3$ directly by trace against $1,b,b^2$. For the other summand put $K_9=\mathbf Q(\zeta)=E(\sqrt{-3})$. By trace duality the isometric cyclic action on $V$ gives a $K_9/E$ Hermitian binary $H$ with $q=\operatorname{Tr}_{K_9/\mathbf Q} H$, i.e. $q(ax,y)=\operatorname{Tr}(aH(x,y))$; the involution is inversion on $g^*$. Thus the $E$-form is $\langle c,d\rangle\otimes\langle1,3\rangle$ with $c,d$ twice the diagonal Hermitian entries. Its determinant is square. At all odd finite places away from 3 it is unimodular by the $V$ determinant and the trace dual of $\mathcal O_E$, giving sign $+1$. At two $K_9/E$ is unramified quadratic (orders of 2 modulo 9 and modulo inversion are 6 and 3). The Hermitian determinant in a local lattice basis is a unit: $V_2$ is a free module over $\mathbf Z_2[\zeta]$ and is trace perfect, with unit different. Changing the basis changes the determinant by a norm, so $v_2(cd)$ is even. Its Hasse sign is $(cd,-3)(3,3)=(3,3)$ since $-3$ defines that unramified extension. The reference binary $\langle\theta-1,-1\rangle$ gives the same signs by the same computation ($\theta-1$ is a unit), and the signatures match since $\theta-1$ is positive only at the active place. The unique place at 3 follows by reciprocity, proving the formula by quadratic-form classification. For these facts see [Schulze-Pillot, Chapters 5–7](https://arxiv.org/html/2008.12847v2#Ch7).

Let a specified projective K3 carry a self-adjoint Hodge $E$-action with trace form $T'$ of $E$-rank $n\le5$ and matching active place. For this *fixed* placement the required type is precisely $T'\hookrightarrow W$ isometrically over $E$. Rank five requires equality. Write $d=\det W/\det T'$ modulo squares. Rank four requires at every finite place $s(W)=s(T')(\det T',d)$, with $s$ the diagonal Hasse sign. Rank three requires the same only wherever $-d$ is square. Indeed the binary remainder has sign $(a,-d)$, unrestricted when $-d$ is nonsquare. Rank at most two is automatic by the finite anisotropic bound four and Witt splitting; at all ranks real signatures fit. Local embedding suffices by Hasse–Minkowski applied successively to $W\perp(-T')$. These are conditions for the displayed target, not necessary for algebraicity by other methods.

Move the embedded period into §5's analytic open by an $E$-rational isometry of $W$ (approximate a real product of reflections by $E$-vectors). This moves the embedding with it; it does not presume algebraicity of a non-Hodge isometry. The resulting Hodge embedding in $H^2(Y)$ extends from the K3 incidence summand to a full rational Hodge isometry $H^2(S'^{[2]})\to H^2(Y)$ by Witt extension, since the ambient quadratic spaces agree and the orthogonal complements are algebraic. Apply [Markman, Theorem 1.1](https://arxiv.org/pdf/2204.00516#page=2), in the reversing case precomposing with $c_2$ and dividing by the specified nonzero rational multiplier. Compose the resulting degree-two action with incidence to obtain $L'$. Then ${}^tL'\circ(\Delta_Y)_*J_Y\circ L'-2\Delta_{S'}$ acts by $b$ on the transcendental space. This gives rational HC on the square in these ranks by IX.76 §4: if the full field has nonidentity adjoint, rational norm-one elements span it by Cayley inversion and extend by identity on divisors to isometries algebraic by [Buskin](https://arxiv.org/abs/1510.02852). If adjoint is identity and the field is larger, its relative rank is at most two. Rank one is impossible by the two period lines; in rank two a diagonal form $\langle a,d\rangle$ admits the nonscalar skew operator $(x,y)\mapsto(-dy,ax)$ preserving both isotropic lines at the active place, a Hodge endomorphism contradicting fullness. No integral assertion follows from this rational marking move alone.

## 11. Separate sharp discriminant variants

For clarity, a minimum discriminant question differs both from the polarized group and from the integral-cycle statement. Here are smaller examples of the *same rational* rank-five type, with their exact integral Hodge orders. Put
\[
 P_1=\begin{pmatrix}4&-1&0&1&1&-2\\-1&4&-1&0&-2&-2\\0&-1&4&2&0&1\\1&0&2&6&1&1\\1&-2&0&1&4&0\\-2&-2&1&1&0&10\end{pmatrix}.
\]
The leading minors of $P,P_1$ respectively are
\[
 (38,1191,6804,30105,116316,348948),\qquad (4,15,56,257,668,4308).
\]
Their rational spaces agree. Both are positive with determinant class $3\cdot359$. At 3 and 359 the Hasse signs are $-1,-1$ in both cases: use $\prod_{i=1}^5(D_i,-D_{i+1})$ for leading minors $D_i$, giving factors $(-,+,-,+,-)$ at 3 and $(+,+,+,-,+)$ at 359 for $P$; for $P_1$ the first five-space is unimodular at both and $668$ is nonsquare at both. Other odd primes are unimodular, and reciprocity supplies 2. The lattice $P_1$ is rootless: the diagonal of its adjugate is $(1610,2348,1578,1154,1754,668)$, so a vector of norm two has $|x_i|^2\le 2\operatorname{adj}(P_1)_{ii}/4308$, leaving only the second coordinate possibly nonzero, where the norm is at least four.

First take $N_1=\langle 2\rangle\perp(-P_1)$, determinant $8616$. It can be paired with an integral $\mathcal O_E$ transcendental lattice. Indeed $A_V\cong(\mathbf Z/3)^4$ has form $\langle 2/3\rangle^{\oplus4}$ by the opposite to $L_3$. The operator $b$ acts there by 1: at 3 the integral $C$ preserves $L$, and in the $M$–$T$ discriminant glue the 3-primary part is entirely from $K$, where $C=1$. Thus the isotropic span of $(1,1,1,0),(1,-1,0,1)$ gives an $\mathcal O_E$-stable unimodular overlattice of $V$. With the unchanged $G_x$ summand let this index-nine extension of $T$ be $T_1$. Its discriminant form is opposite that of $N_1$. At 2 nothing changed on $T$ and the three nonzero values on the two-primary parts of $P,P_1$ are $1/2,1/2,1\bmod2$ in each case (take halves of the mod-two radicals). At the two odd discriminant primes, extend also the original Picard lattice along the corresponding isotropic subgroup via the unimodular glue. Its new finite form is opposite that of $T_1$ by taking perpendicular quotient. It is rationally $N_1$, with valuation-one determinant there. This determines the local discriminant form: split off the unimodular summand, whose determinant character follows from the Hasse sign, leaving the same unit square class on the last prime-times-unit line. Thus glue $T_1,N_1$ to the K3 lattice. A very general active period gives exactly $N_1$ by the period theorem and $h$ can be taken ample. Its integral Hodge order is maximal. This is minimum absolute Picard discriminant for the indicated rational type **with the maximal order acting integrally**: square classes require $2\cdot3\cdot359$ times an integer square, and the 2-primary discriminant must have order a power of eight by self-adjointness and inertness of 2.

Finally put $y_1=(0,1,0,0,1,1)$ in $P_1$, so $P_1y_1=(-2,0,0,2,2,8)^t$ and $P_1(y_1)=10$. Adjoin $(h+y_1)/2$ to $N_1$, giving an even lattice $N_2$ with $h^\perp=-P_1$, divisibility one for $h$, and **cyclic** discriminant of order $2154=2\cdot3\cdot359$. Extend $T_1$ by the matching order-two subgroup in its discriminant and glue the resulting opposite forms. Again the degree-two vector is ample after chamber choice. This realizes the smallest absolute Picard discriminant without the integral-order requirement, since $2154$ is squarefree. The exact integral Hodge order is $\mathbf Z+2\mathcal O_E$: the 2-part of $A_{T_1}$ is the one-dimensional $\mathbf F_8$ module, and the stabilizer of its chosen order-two subgroup consists precisely of elements reducing to $\mathbf F_2$. The other primes impose nothing. Both variants have the same minimal polarized group by §7 and rational square HC by §10. These changed integral lattices should not be conflated with the actual multiplier-one return of §8.

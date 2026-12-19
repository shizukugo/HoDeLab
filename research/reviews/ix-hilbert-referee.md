# IX.75a · Referee report: the order-seven Hilbert square and the Picard-one return

Independent end-to-end referee of [IX.75](../proofs/ix-hilbert-cubic.md). The indicated scalar correction is incorporated in the proof. §7 also gives a single explicit marked period.
**Verdict.** The construction gives actual complex projective K3 surfaces of Picard number one with primitive ample square two, transcendental rank 21, endomorphism field $E=\mathbf Q(\zeta_7+\zeta_7^{-1})$, and rational HC on the square. I find one necessary scalar correction to the version of the cubic argument reviewed. It does not change the object, block matrices, place signatures, dimension counts or placement. The proof below uses the geometric two-parameter family for the first move and the degree-four-only trace argument for the second, so neither a conjectural algebraicity assertion about period transport nor a numerical-to-object implication is needed.

**Correction.** With $2\delta$ effective, $T_{xy}=xy^*+yx^*$ and $\Psi(1)=\alpha^2/2$, the displayed operator $A$ is
\[
 A=T_{\Psi(-v(I))}+\frac{17}{10}\,1,\qquad
 \gamma=\frac{\operatorname{tr}B_J}{25}-\frac{17}{10}.
\]
It is **not** obtained by adding $40/25$. The tensor representative has trace zero, whereas $A$ has trace $40+2(5/4)=85/2$ on a 25-space. The old subtraction in the cycle formula gives $b-1/10$, not $b$. Equivalently use $\gamma=(\operatorname{tr}(B_J|_W)-35)/21$ to make this last step independent of conventions for scalar representatives.

All cohomology below is rational unless complexified; the pairing is denoted by $q$, and $x^*=q(x,-)$. Write $\theta=\zeta_7+\zeta_7^{-1}$, $f(t)=t^3+t^2-2t-1$, $b=\theta+2$, $p(t)=f(t-2)=t^3-5t^2+6t-1$. This cubic has no rational root. Order its real roots decreasingly, the first corresponding to $\zeta_7=\exp(2\pi i/7)$.

## 1. An open of actual geometric objects

Use [Artebani–Sarti–Taki, Example 6.1 and Table 3](https://arxiv.org/html/0903.3481#S6) with parameters $a,b_0$:
\[
 y^2=x^3+(at^7+b_0)x+t^7-1,\qquad g(t)=\zeta_7 t,\qquad g(x,y)=(x,y).
\]
Take $a\ne0$, smooth fibre $F_0$ at zero, 21 nodal fibres away from zero and infinity, and a branch of the section $P$ given by $x_P=-1/a$, $y_P^2=x_P^3+b_0x_P-1\ne0$. For instance $(a,b_0)=(1,0)$ satisfies the exclusions: $4u^3+27(u-1)^2$ has no common root with its derivative (a multiple root would have to be $3$) and is nonzero at $u=0$. The elliptic function $j$ is nonconstant. Write $F$ for the fibre class and $O$ for the zero section.

At infinity $s=1/t$, $X'=s^4x$, $Y'=s^6y$ have weights $6,3,1$ modulo seven, and the equation is
\[
 Y'^2=X'^3+(as+b_0s^8)X'+s^5-s^{12}.
\]
The ordinary double point resolves by blowing up, also in family. In the $X'$ chart $v=Y'/X'$, $w=s/X'$, the strict equation is $v^2=X'+aw+b_0w^8X'^7+w^5X'^3-w^{12}X'^{10}$. The exceptional component $K$ and the other component $D_0$ meet tangentially at the origin with surface parameters $(X',v)$ of weights $(3,5)$. The section $P$ meets $K$ away from that contact, at the origin of the $s$ chart in parameters $(s,Y'/s)$ of weights $(6,2)$. At $O$ the weights are also $(6,2)$ from $s,X'/Y'$. Each component has nontrivial action and only two fixed points; these account for three isolated points altogether. The remaining fixed locus is $F_0$; the holomorphic two-form has weight one. We have $D_0=F-K$. The divisor $D=D_0+O+P$ is SNC, with its only crossing at $O\cap D_0$. In the order $F,O,K,P$ the diagonal is $0,-2,-2,-2$ and the nonzero off-diagonal pairings are $FO=FP=KP=1$. Splitting off $F,F+O$ leaves $K,P-O-2F$ with determinant seven. Thus these classes are independent. Lefschetz gives trace $3-2=1$ on $H^2$, so they span the invariants: if the multiplicity of the six-dimensional nontrivial rational constituent is $j$, the trace is $22-7j$. The perpendicular $V$ is $\mathbf Q(\zeta_7)^3$ with signature $(2,16)$.

There is a nonempty open in the ball of positive lines of $L=V_{\zeta_7}$ realized by this family. Indeed $q(L,L)=0$, $q(z,\bar z)$ on $L$ has Hermitian signature $(1,2)$, and in a small marked parameter neighbourhood the data $g^*,F,O,K,P$ are flat. Equal periods in a sufficiently small neighbourhood imply a marked isomorphism by [local Torelli, Huybrechts, Prop. 6.2.8](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=106). This preserves the pencil $|F|$ and the unique effective representative of $O$; the unique III fibre forces base change $t\mapsto ct+d$. A generic-fibre isomorphism fixing zero between short Weierstrass equations has the form $(x,y)\mapsto(u^2x,u^3y)$ for $u\in\mathbf C(t)^*$: the extra translations and linear terms vanish by comparing the $y,xy,x^2$ coefficients. The ratio $((ct+d)^7-1)/(t^7-1)$ is a sixth power. Its simple zero and pole sets must cancel, so the ratio is constant, $d=0$, $c^7=1$, $u^6=1$. The linear coefficient then allows only finitely many parameter pairs. Thus the two-dimensional period map has finite fibres locally, so its maximal differential rank is two by the constant rank theorem. Restrict to a local inverse on an open of the ball. Both initial period choices below can be made there. This proves the first move with the literal geometric ideal throughout, independent of any theorem about returning an untwisted object.

## 2. Rigidity: controlling the poles, not just the Euler form

On $X=S_0^{[2]}$ let $N$ be the closure of the orbit-pair image and $U$ its reduced union with the three planes $Q_i=D_i^{[2]}$, $D_i=D_0,O,P$. The graph away from the fixed locus is embedded in the unordered configuration: the other order requires $g^2x=x$. Near a fixed point use eigenparameters $z_1,z_2$ of eigenvalues $\lambda,\mu$, straightening a chosen invariant curve to $z_2=0$ by averaging its defining function in the normal character. In the first difference chart write $x,y$ for the centres, $l$ for the ratio of second to first differences, and $s$ for the square of the first half difference. These are coordinates on the quotient of the diagonal blowup by exchange; see [Taelman §7.1](https://arxiv.org/html/1906.08081v5#S7.SS1). Put $u=(1-\lambda)/(1+\lambda)$, $v=(1-\mu)/(1+\mu)$. At isolated points $uv\ne0$ and the proper graph has
\[
 s=u^2x^2,\quad y=(u/v)xl.
\]
The two difference charts glue as the blowup of the point. At $F_0$ use first parameter transverse, $u\ne0,v=0$, and the proper image is $l=0,s=u^2x^2$ (do not keep a spurious component from $xl=0$). Thus $N$ is the blowup of $S_0$ at exactly the three isolated points.

The plane in these adapted coordinates is $y=l=0$. Its union with $N$ has equations $y-(u/v)xl=l(s-u^2x^2)=0$ at an isolated point and $l=y(s-u^2x^2)=0$ at the fixed fibre. Off the fixed set, identify the second factor with the first by $g^{-1}$: the two sheets are the diagonal and $D_i\times D_i$, again giving a union $(c,df)$ in regular coordinates. The intersection is the strict transform of $D_i$ and on $Q_i$ the smooth orbit conic, since on a rational eigenparameter the symmetric coordinates are nonzero multiples of $1,z,z^2$. No two planes meet: a transverse single intersection cannot support a common length-two subscheme. Thus $U$ is lci with disjoint double curves.

On the sheet $c=d=0$, the map from its normal to the restricted union normal has local diagonal $1,f$. Consequently a section of $N_{U/X}$ gives on $N$ a meromorphic normal field with at most simple poles in the other sheet's tangent direction. On the ordered graph identify the normal by $(v_1,v_2)\mapsto dg^{-1}v_2-v_1$. At generic points of $D_i$ its polar coefficient is tangent to $D_i$. Contracting with a symplectic form yields a logarithmic form: for a transverse parameter $x$ only $dx/x$ can be singular. Along generic $F_0$ keep the centres fixed: varying $s$ changes the half difference by $ds/(2ux)$; varying $l$ introduces no worse pole. Hence we get a section of $\Omega^1_{S_0}(\log D)(F_0)$ by codimension-two extension for locally free sheaves. If it vanishes, the original section vanishes on the integral sheet $N$. On each plane it then vanishes along the conic $C$, and the same normal comparison $N_{U/X}|_{Q_i}\subset N_{Q_i/X}(C)$ makes it a regular normal field. The plane is Lagrangian, so this last space is $H^0(\Omega^1_{\mathbf P^2})=0$. Reducedness concludes the injection.

Here is a check that the logarithmic space really vanishes.

* In the meromorphic trivialization of $\mathcal O(F_0)$ the section residues on $O,P$ are $A+B/t$ and its negative by restriction to a generic elliptic fibre. On $D_0$ the residue is constant $C$. The constant part and $1/t$ part of a triple in the kernel of the residue connecting map are separately in the kernel by $g$-equivariance.
* For constants the connecting class is the image of $A(c_1(O)-c_1(P))+C c_1(D_0)$ in $H^1(\Omega^1(F_0))$ by the ordinary $d\log$ formula. The invariant part of the kernel of this last twist on $H^1(\Omega^1)$ is generated by $c_1(F_0)$: the restriction $\Omega^1(F_0)|_{F_0}$ has invariant conormal line $dt/t$ and quotient of character $\zeta_7^{-1}$, and the boundary of $dt/t$ is $\pm c_1(F_0)$. Invariants are exact. Independence in §1 forces $A=C=0$.
* Dualize the twisted residue sequence by Serre duality, using a fixed trivialization of $K_{S_0}$. The transpose is the restriction of $H^1(T_{S_0}(-F_0))$ to $\bigoplus_i H^1(N_{D_i/S_0}(-F_0))$: locally dualizing $dx/x$ gives projection to the normal modulo $x$, also at a crossing with a second independent logarithmic parameter. Vary $a$ with $b_0$ fixed and the fibre $F_0$ identified pointwise by the equation. Local first-order trivializations respecting this frame differ by vector fields vanishing along $F_0$. For a moving section $A'$ their normal restrictions are differences of the local normal displacements of $A'$, all lifting the velocity at $p=A'\cap F_0$. Thus the restricted class, up to sign, is the boundary of that velocity from $0\to N_{A'}(-p)\to N_{A'}\to N_{A'}|_p\to0$. The velocity is zero for $O$ and nonzero for $P$ since $dx_P/da=1/a^2$ and the fibre is transverse. As $N_P=\mathcal O(-2)$, the boundary is nonzero. Its dual annihilates exactly the constants inside $H^0(\mathcal O_P(p))$, by duality of the inclusion $N_P(-p)\to N_P$. Thus the test on $(B/t,-B/t,0)$ forces $B=0$. This uses the **framed** deformation; an ordinary Kodaira–Spencer class would not suffice.
* A section of $\Omega^1(F_0)$ on a general smooth fibre takes values in the conormal line. Indeed the restricted cotangent extension of two trivial lines is nonsplit because $j$ varies in characteristic zero. On the smooth locus the fibrewise conormal coefficient descends by connected proper fibres. Its pullback by $O$ is a global base differential with at most a simple pole at zero, hence vanishes. The original section vanishes on a dense open.

For $I=I_U$, the two-generator Koszul resolution gives $\mathcal Ext^1(I,I)=(I/I^2)\otimes\det N_{U/X}\simeq N_{U/X}$ and $\mathcal End(I)=\mathcal O_X$ by extension across codimension two. Since $H^1(\mathcal O_X)=0$, $I$ is simple, perfect and has $\operatorname{Ext}^1=0$.

## 3. Independent ordinary and extended calculations

Put $H=H^2(S_0)\perp\langle\delta\rangle$, $\delta^2=-2$. For $L_4\in H^4(X)$ define $q(B_{L_4}x,y)=\int_X L_4xy$ and $B_{q_X}=1$. By [Taelman §§7.2–7.3](https://arxiv.org/html/1906.08081v5#S7.SS2), $H^4=\mathrm{Sym}^2 H$, the quartic integral is the sum over three pairings and $c_2=30q_X$. In particular
\[
 B_{xy}=xy^*+yx^*+q(x,y)1,\quad
 \int L_4^2=\tfrac12\big(\operatorname{tr} B_{L_4}^2-(\operatorname{tr}B_{L_4})^2/25\big),\quad
 \int q_X L_4=\operatorname{tr}B_{L_4}/25.
\]
The last two follow by substituting symmetric products and polarizing; $\operatorname{tr}B_{xy}=25q(x,y)$, whereas $\operatorname{tr}B_{q_X}=23$.

On $N$, the ordinary and exceptional pullbacks are respectively $(1+g^*)x$ from the base and $F_0+\sum e_i$ where $e_i$ are the blowup curves: the graph ideal of differences has one simple divisorial factor at $F_0$ and order one at each isolated point. On $Q_i$ the restrictions are $(x,D_i)H_{\rm pl}$ and $H_{\rm pl}$ since the nonreduced locus is a conic there. Thus $B=B_{[U]}$ is $2+g^*+(g^*)^{-1}$ on $V$, and on the other five dimensions is
\[
 \begin{pmatrix}4I&2F\\-F^*&3/2\end{pmatrix}
 +\sum_i(D_i-\delta/2)(D_i-\delta/2)^*.
\]
Here $c=F+O-K$, $d=P$ are orthogonal of square $-2$ with eigenvalues $3,2$. A check avoiding a five-by-five determinant is
\[
 B\delta=3F+O-K+P,\quad B^2\delta=11F+5O-3K+4P-2\delta,\quad B^3\delta=5B^2\delta-6B\delta+\delta.
\]
Irreducibility makes $\delta$ cyclic in their three-dimensional perpendicular within that block. Overall the three roots have multiplicity seven each; $\operatorname{tr}B=40$, $\operatorname{tr}B^2=104$, $\int[U]^2=20$, $\int_U c_2=48$.

The normalization sequence gives $\chi(\mathcal O_U)=2+3-3=2$. Sheetwise adjunction adds the attaching curves to the canonical divisors. The strict transforms on $N$ subtract the $O$ exceptional twice (from $D_0$ and $O$), the contact and $P$ exceptionals once each. Thus $K_U|_N=\pi^*D-e_O$ and $K_U|_{Q_i}=-H_{\rm pl}$. Its pushforward evaluates on $x\in H^2(S_0)$ as $(2D-D,x)$ and on $\delta$ as $2+1-3=0$, so is $q_X(c+d)$. Lci Riemann–Roch gives $\operatorname{ch}_3(\mathcal O_U)=-q_X(c+d)/2$; equivalently apply ordinary smooth-immersion RR to the four sheets and subtract the three intersection curves. The top Mukai component of $\mathcal O_U$ integrates to $2-48/24=0$. As $\int q_X^2=23/25$,
\[
 v(I)=1+\tfrac54 q_X-[U]+\tfrac12 q_X(c+d)+\tfrac{25}{32}[\mathrm{pt}],\qquad
 \chi(I,I)=3-4+20=19.
\]
Serre duality and §2 give $\operatorname{ext}^2(I,I)=17$.

Add null axes $\alpha,\beta$ of pairing $-1$ to $H$ and denote the space by $\widetilde H$. In [Taelman Prop. 3.5](https://arxiv.org/html/1906.08081v5#S3.Thmtheorem5) multiplication by $x$ acts by the derivation $\alpha\mapsto x$, $y\mapsto q(x,y)\beta$, $\beta\mapsto0$. Starting from $\alpha^2/2$, this gives $\Psi(x)=\alpha x$, $\Psi(xy)=xy+q(x,y)\alpha\beta$, $\Psi(q_X x)=\beta x$, $\Psi([\mathrm{pt}])=\beta^2$; the fourth derivative is $3q(x,x)^2\beta^2$, not half as much. Identifying symmetric tensors with self-adjoint operators by $T$ gives
\[
 T_{\Psi(L_4)}=B_{L_4}^{\rm ext}-(\operatorname{tr}B_{L_4}/25)1_{\widetilde H},
\]
where the extension is zero on both axes. This also verifies the scalar correction directly: the ordinary block of $T_{\Psi(-v(I))}$ is $B-\tfrac54 I-(40-23\cdot5/4)I/25=B-17I/10$. With this scalar restored the representative $A$ agrees with $B$ on $H\cap(c,d)^\perp$; on $\alpha,c,d,\beta$ it is
\[
 A_4=\begin{pmatrix}5/4&0&0&1\\1/2&3&0&0\\1/2&0&2&0\\25/16&1&1&5/4\end{pmatrix}.
\]
Eliminating $c,d$ in $x-A_4$ gives $(x-5/2)(x(x-3)(x-2)-1)=(x-5/2)p(x)$. The remaining line $R=\mathbf Qr$, $r=\alpha-c+d+5\beta/4$, has $r^2=-13/2$. Thus $\widetilde H=R\perp W'$, $W'=\ker p(A)$ of $E$-rank eight, $b$ acting by $A$. Trace duality $\operatorname{Tr}(e h(x,y))=q(ex,y)$ defines a symmetric $E$-form since $A$ is self-adjoint.

The $V$ signatures are $(2,4),(0,6),(0,6)$ since the positive period pair exhausts its positive index. The norms of the spectral projections of $\delta$ in the other ordinary cubic and $\beta$ in the four-block to a root $x$ are, respectively,
\[
 \frac{-2(x-1)(x-4)}{p'(x)},\qquad
 -\frac{(x-2)(x-3)}{(x-5/2)p'(x)}.
\]
The first follows from $q(\delta,B\delta)=0$, $q(\delta,B^2\delta)=4$ and the quadratic interpolation projector. The second is the residue of $q(\beta,(t-A_4)^{-1}\beta)$ by the complementary minor. The roots lie in $(3,4),(1,2),(0,1)$, hence these add a positive direction at the first and third place respectively. The signatures of $W'$ are $(3,5),(0,8),(1,7)$. Using only the original ordinary cubic space instead gives $(3,18)$ over $\mathbf Q$ and would fail.

## 4. Removing the right line and obtaining integral algebraic divisibility

In the open of §1 choose $[z_0]$ the active component of a $\mathbf Q(\zeta_7)$-line $P_0\subset V$. Such lines are dense since that field is dense in the chosen complex embedding. The active pair is positive and all other components are negative, so the form is nondegenerate; a nonzero rational vector of $P_0$ pairs nontrivially with $z_0$ by its nonzero conjugate component. This is a rank-six transcendental **intermediate** point. Its $E$-orthogonal complement in $W'$ is algebraic there and has signatures $(1,5),(0,6),(1,5)$.

This six-space represents $a_0=26/f'(\theta)$: append $\langle-a_0\rangle$, which gives an indefinite form at all real places by the signs $(+,-,+)$, and a seven-dimensional form isotropic at all finite places including those over two. By [Schulze-Pillot, Thms. 5.31 and 6.1](https://arxiv.org/html/2008.12847v2#Ch5.Thmtheorem31) it is isotropic globally. The original space is anisotropic by the definite middle embedding, so one can divide by the appended coordinate. Choose $v$ of this norm and set $\mathcal P=R\perp Ev$, $W''=\mathcal P^\perp$.

Lagrange interpolation gives $\operatorname{Tr}(Q(\theta)/f'(\theta))=[t^2](Q\bmod f)$. Hence $v,(\theta^2-3/2)v$ are null with pairing 26, perpendicular to $(\theta+1)v$ of square 26, using $\theta^4=3\theta^2-\theta-1$. The vector $2r$ has square $-26$. Therefore $\mathcal P\simeq U_{\mathbf Q}^2$ and $W''$ has signatures $(2,5),(0,7),(0,7)$. Both spaces are $A$-stable. Crucially
\[
 w_*=(\theta+1)v+2r,\quad q(w_*,w_*)=0,\quad q(w_*,Aw_*)=26\cdot3-65=13
\]
by the $t^2$ coefficient of $(t+2)(t+1)^2\bmod f$. Choosing $v$ alone would lose nonzero rank.

Use $B_x(k,y,l)=(k,y+kx,l+q(x,y)+kq(x,x)/2)$ on the extended space (distinguished from the operator of a fourth class by its argument). Work in $\Lambda=B_{-\delta/2}(\mathbf Z\alpha\oplus H^2(X,\mathbf Z)\oplus\mathbf Z\beta)$, [Beckmann, Def. 5.2](https://arxiv.org/html/2103.13382#S5.Thmthm2). The opposite shift gives the same lattice, not the same $\alpha$ axis. The lattice has order-two discriminant group with nonzero square $-1/2$ modulo $2\mathbf Z$. A primitive generator $w=\lambda w_*$ of the lattice on this rational line has full divisibility one: otherwise $w/\operatorname{div}(w)$ defines a nonzero isotropic discriminant element.

Full divisibility does not imply algebraic divisibility at $z_0$. Put $L_0=L\cap\mathcal P^\perp$; on $L$, $R$ imposes no equation and $Ev$ at most one because $q(ev,z)=e_{\rm act}q(v,z)$. Thus $\dim_{\mathbf C}L_0\ge2$ and $z_0\in L_0$. Choose $e\in L_0$ Hermitian-orthogonal to $z_0$ with $q(e,\bar e)<0$. Integral solutions to $q(w,u)=-1$ form a translate of a full lattice in $w^\perp$, so take $u_N=N(e+\bar e)+O(1)$ among them. Then
\[
 z_N=z_0-\frac{q(u_N,z_0)}{q(u_N,e)}e\longrightarrow z_0
\]
since the denominator is $Nq(\bar e,e)+O(1)$. The lines stay isotropic, are positive for large $N$, and lie in the actual open of §1. There take $X_*$ with the geometric ideal. Now $\mathcal P$ and $u_N$ are algebraic, so $w$ has divisibility one in $\Lambda_{\rm alg}$.

## 5. An actual equivalence and an ordinary compression

The algebraic lattice is the shift of $U\perp\mathrm{NS}(X_*)$ since $\delta$ is algebraic. It contains two integral hyperbolic planes, the shifted axes and $F,F+O$. Both $w,\beta$ are primitive null vectors with trivial divided discriminant classes there. By [Gritsenko–Hulek–Sankaran, Prop. 3.3(i)](https://arxiv.org/pdf/0810.1614#page=8), there is a word in Eichler transvections taking $w$ to $\beta$. The same formulas extend to the full lattice, fixing the transcendental space. The resulting $Q$ is Hodge, determinant one, and positive-orientation preserving by scaling each parameter continuously to zero. [Taelman, Thm. 10.2](https://arxiv.org/html/1906.08081v5#S10.Thmtheorem2) applies to this actual Hilbert square, not merely its deformation type.

There is an independent sign-safe implementation. In the effective convention $\widehat\alpha=B_{-\delta/2}\alpha$, [Beckmann, Prop. 7.2](https://arxiv.org/html/2103.13382#S7.Thmthm2) gives an actual lift acting by $-s_{\widehat\alpha+\beta}$, which interchanges $\widehat\alpha,\beta$ and negates their perpendicular. Transvections at $\beta$ are the $B_x$ for integral divisor parameters, realized by tensoring with line bundles, and conjugation by that lift gives the opposite transvections. Changing the shift convention conjugates by an integral line tensor. In particular one need not mix signs for $\delta$ in the descriptions of the McKay lift, or insert a shift after the K3 spherical twist to get the reflection: the twist alone is the reflection ([Huybrechts–Stellari, Example 1(v)](https://arxiv.org/pdf/math/0411541#page=4)). Any overall sign on the conjugating functor cancels. By [Taelman, Prop. 3.2 and Remark 4.12](https://arxiv.org/html/1906.08081v5#S4.Thmtheorem12) the action of the word on the trace-free symmetric square is $\mathrm{Sym}^2 Q$ since $\det Q=1$.

Write $\mathscr F$ for the transformed ideal, $m=\operatorname{rk}\mathscr F$, $A_F=QAQ^{-1}$. It still has second Ext dimension 17. Since the tensor represents **minus** the Mukai vector,
\[
 A_F\beta=m\alpha+c_1(\mathscr F)+s\beta,\qquad -m=q(w,Aw)=13\lambda^2\ne0.
\]
The negative rank of a complex causes no problem. As a consistency check, for $u=B_{-\delta/2}(k,\eta+t\delta,l)$ with $\eta$ integral on the K3 and $y=\eta+(t-k/2)\delta$, the block formulas give $q(u,Au)=q(y,By)+k(c+d,y)-(k+l+t)^2\in\mathbf Z$ since $q(\delta,B\delta)=0$ and $B\delta$ is integral.

The nondegenerate space $QW''\subset\beta^\perp$ projects injectively and isometrically to an ordinary rational $21$-space $W$: the kernel could only lie in its radical. Pairing $x+l\beta\in QW''$ with $A_F\beta\in Q\mathcal P$ gives $l=q(D_F,x)$ for $D_F=c_1(\mathscr F)/m$. Hence $B_{-D_F}QW''=W$ and $A_0=B_{-D_F}A_F B_{D_F}$ acts by $b$ there. The ordinary perpendicular $M$ is a rational hyperbolic plane by cancelling the standard null axes from the transformed $\mathcal P$. The period is still in the active component of $W$: the transvections fix it and $D_F$ is a divisor at the centre.

The last conjugation is multiplication of the character by $e^{-D_F}$, not an equivalence attached to a fractional divisor. Set
\[
 \omega=\operatorname{ch}_2(\mathscr F)-c_1(\mathscr F)^2/(2m),\qquad J=-\omega-mc_2/24.
\]
Only $J$ contributes to the ordinary-to-ordinary block of the adjusted negative Mukai tensor. Thus $B_J|_W=b+\gamma$ with $\gamma$ as corrected above. In particular $B_\omega|_W=-b-\gamma-5m/4$. It preserves the ordinary two-dimensional rational perpendicular, which cannot contribute a root of the same irreducible cubic. The ordinary period eigenvalue $\mu$ of $B_\omega$ therefore has eigenspace dimension exactly seven.

## 6. Independent two-trace proof of local algebraicity

This is the point at which an unjustified variational Hodge principle would invalidate the conclusion. The following direct argument checks the degree-four-only alternative. It needs neither the higher powers of an obstruction nor Hochschild adjunction.

**Rank without differentiating a Hodge locus.** Normalize the symplectic period $z$ by $q(z,\bar z)=1$. For $\xi\in H^1(T_{X_*})$ put $x=\iota_\xi z$; this is an isomorphism onto $H^{1,1}$. Contraction by a vector-valued $(0,1)$ class is a degree-zero derivation on Dolbeault cohomology. For $y\in H^{1,1}$, contract $z^2 y\bar z=0$ (type $(5,3)$). Since $\iota_\xi\bar z=0$, $\int zxy\bar z=q(x,y)$ and $\int z^2\bar z^2=2$, this gives $\iota_\xi y=-q(x,y)\bar z$. Contracting $\omega z y=0$ gives
\[
 \int(\iota_\xi\omega)zy=-q((B_\omega-\mu)x,y).
\]
Products $zy$ span $H^{3,1}$ by the ring description. The kernel is the seven-space with $z,\bar z$ removed, so the contraction rank is $21-5=16$.

**Two traces on an actual complex.** Choose a bounded algebraic bundle model $V^\bullet,d$ for $\mathscr F$ ([Stacks, 0F8F](https://stacks.math.columbia.edu/tag/0F8F)); take $A_c=\bar\partial_V+d$, $\mathcal D=[A_c,-]$ with total grading. Its endomorphism complex computes Ext by the fine Dolbeault resolution. Let $\lambda_c=i/(2\pi)$, $\nabla^{1,0}$ the $(1,0)$ parts of Chern connections on the graded bundles, and $b_c$ a closed central $(1,1)$ representative of $-D_F$. Put $a=\lambda_c[A_c,\nabla^{1,0}]+b_c I$. This tensor is $\mathcal D$-closed since $A_c^2=0$. Its supertrace class is zero and $[\operatorname{str}(a^2)/2]=\omega$ by ordinary Chern–Weil on each graded bundle: $[d,\nabla^{1,0}]$ raises internal degree, so every word containing it here has trace zero. There is no need to choose a convention for an abstract Atiyah class.

The map $k\mapsto([\operatorname{str}k],[\operatorname{str}(ka)])$ on second Ext has rank at least $1+16$. Indeed scalar $H^2(\mathcal O)I$ gives $(m\,\mathrm{id},0)$, and $k=\iota_\xi a$ gives $(0,\iota_\xi\omega)$ by the derivation rule and graded cyclicity. The contraction commutes with $\mathcal D$ for a $\bar\partial$-closed representative of $\xi$ and sends boundaries to boundaries. Hence this map is injective.

**Analytic implication.** In a differentiable trivialization of a smooth local Kähler deformation use type projections to identify bundles of forms, and keep the graded smooth bundle and $b_c$ fixed. Extend $A_c$ to $A_t^0$ over $\bar\partial_t$ by projecting ordinary connections and retaining $d$. Use the fixed central adjoint and solve for a coexact total degree-one $u_t$:
\[
 A_t=A_t^0+u_t,\qquad K_t=\lambda_c A_t^2+b_c^{0,2}(t) I,\qquad \mathcal D^*K_t=0.
\]
The symbol complex of $\mathcal D$ is a finite sum of shifted Dolbeault symbols, so it is elliptic. In coexact Sobolev spaces $H^s\to H^{s-2}$ for integral $s>4+3$ the map is smooth by multiplication estimates; its central derivative is $\lambda_c\mathcal D^*\mathcal D$ with inverse the Green operator divided by $\lambda_c$. The implicit-function solution tends to zero in $H^s$. Adding $\lambda_c\mathcal D\mathcal D^*u_t=0$ gives a second-order elliptic equation with smooth leading coefficients close to the central ones and nonlinear terms of order at most one, so it bootstraps to smoothness. The elliptic facts here are [Nicolaescu, Thms. 10.3.11 and 10.4.29](https://ncatlab.org/nlab/files/NicolaescuGeometryOfManifolds.pdf) and [Popovici, §§2.1, 2.5, Thms. C–D](https://www.math.univ-toulouse.fr/~popovici/hodge-def.pdf#page=123).

Closedness gives $[A_t,K_t]=0$ without integrability. If $K_t\ne0$ along Hodge points of $\omega$ tending to the centre, divide by $\epsilon_t=\|K_t\|_{H^{s-1}}$. The quotients have $\mathcal D^*$ zero and $\mathcal D$ tending to zero in $H^{s-2}$ because $[A_t,-]-\mathcal D=o(1)$ as operators $H^{s-1}\to H^{s-2}$. For harmonic projector $P$ and Green operator $G$,
\[
 (1-P)u=\mathcal D G\mathcal D^*u+\mathcal D^*G\mathcal D u.
\]
The resulting estimate gives a subsequence converging strongly in $H^{s-1}$ to a harmonic $k$ of norm one.

Complete to $\mathbb A_t=A_t+\nabla_t^{1,0}$ and split $C_t=\lambda_c\mathbb A_t^2+b_c I=K_t+H_t+R_t$ by holomorphic degree zero, one, two. The supertraces of $C_t$ and $C_t^2/2$ are closed ordinary forms representing zero and $\omega$ even before integrability: compare to ordinary graded connections by an affine path, using $[\mathbb A,C]=0$ and $\frac d{ds}\operatorname{str}(C^j/j!)=\lambda_c d\operatorname{str}(\dot{\mathbb A} C^{j-1}/(j-1)!)$. Internal degrees other than zero disappear in the trace. The $(0,2)$ and $(1,3)$ components in question are $\operatorname{str}K_t$ and $\operatorname{str}(K_t H_t)$. Apply harmonic projection to the **whole closed forms** first; it preserves types by the Kähler identities, so both indicated projections vanish. The separate components need not be closed. Divide by $\epsilon_t$ and pass to the limit: $H_t\to a$ in $H^{s-1}$, and harmonic projections vary continuously by constant Betti numbers and smooth Kähler metrics. The limits $\operatorname{str}k,\operatorname{str}(ka)$ are now Dolbeault closed with zero harmonic projections. This contradicts injectivity. Thus $K_t=0$ at all sufficiently near Hodge points of $\omega$.

**Returning a cycle.** Although the square of $A_t$ need only be scalar, $[A_t,-]$ on $\operatorname{End}V^\bullet$ is integrable. This is a bounded graded module locally free over smooth Dolbeault forms, exactly the input of [Bondal–Rosly, Thm. 3.7 and §4.8](https://arxiv.org/pdf/2211.11112#page=9). On a projective fibre the resulting bounded coherent analytic object algebraizes: use [Serre GAGA](https://numdam.org/articles/10.5802/aif.59/) on cohomology sheaves, compare Ext via finite bundle resolutions, and lift the connecting maps in successive truncations. The Dolbeault model of its algebraic bundle resolution and the given integrable model are isomorphic in the homotopy category. Reducing inverse maps and homotopies modulo positive form degree gives a homotopy equivalence of smooth complexes, hence identical alternating topological classes. The algebraic character obtained is $\operatorname{ch}(V)^\vee\operatorname{ch}(V)$; its degree-four part is $2m\omega$. Division by $2m\ne0$ gives algebraicity of $\omega$, hence of $J$. No algebraicity of the individual deformed terms of $V$ was assumed.

**Cross-check of the longer approach.** Under corrected HKR the homology correction multiplies by $\sqrt{\mathrm{td}}$ ([Căldăraru Thm. 4.5](https://arxiv.org/pdf/math/0308080#page=16), [Calaque–Rossi–Van den Bergh Thm. 1.4](https://arxiv.org/pdf/0904.4890#page=7)). [Taelman Lemma 2.4, Prop. 2.8, Thm. 3.1](https://arxiv.org/html/1906.08081v5#S2.SS3) give the faithful $23$-dimensional space of cap operators inside the extended Lie algebra, of shifted type $(-1,1)$. This exhausts the operators $N_x:z\mapsto x$, $u\mapsto-q(x,u)\bar z$ on $(z,\bar z)^\perp$, $\bar z\mapsto0$. The commutator with $A$ vanishes precisely for $x$ in the eight-dimensional active eigenspace perpendicular to $z,\bar z$, giving cap rank $23-6=17$. Scalars in $A$ are irrelevant here. The factorization by evaluation and trace is [Buchweitz–Flenner, Prop. 6.2.1 and Cor. 6.3.2](https://arxiv.org/pdf/math/0606730#page=29), also [Perry, Lemma 4.4](https://arxiv.org/html/2004.03163v3#S4.Thmtheorem4). The same rank applies after conjugation. For an unadjusted first move one can set $b_c=0$ for $I$ above; its ordinary cubic has the same active multiplicity seven, so the same two traces are injective. The resulting integrable models have second Ext dimension at most 17 locally by the same estimate on their endomorphism differentials and adjoints (projection to the central harmonic space is injective). The geometric route of §1 avoids needing this return. In particular [Perry's algebraic-family Theorem 1.1](https://arxiv.org/html/2604.00511v2#S1.Thmtheorem1) need not be extrapolated to an unpolarized analytic family.

## 7. The five-dimensional chart and actual Picard-one points

Use the unpolarized local Torelli chart of the actual $X_*$, [Huybrechts §§1.12, 1.15](https://arxiv.org/pdf/alg-geom/9705025#page=10). In the active $(2,5)$ real space of $W$ take the open of lines with $q(z,z)=0$, $q(z,\bar z)>0$ near the centre. This is five-dimensional. Every resulting fourfold $Y$ is projective because $M$ contains a positive rational class ([corrected projectivity criterion, Thm. 2](https://arxiv.org/pdf/math/0106014)). Smooth Kähler metrics can be obtained in the ambient chart by projecting a central Kähler class off the varying period plane, taking smooth closed real representatives specializing to the central form, and subtracting $d(\eta_t+\bar\eta_t)$ with $\bar\partial_t\eta_t$ the $(0,2)$ part. This is solvable by type and $\eta_t$ varies smoothly by the minimum-norm solution with $h^{0,2}=1$; positivity is open. The ring, pairing, and tangent Chern classes are flat. The real class $\omega$ is Hodge on this chart because $B_\omega$ preserves the period line, its conjugate and the perpendicular, equivalently the regraded Hodge condition on $\mathrm{Sym}^2 H^2$. Thus §6 supplies $J$ after shrinking. Neither $D_F$ nor $\delta$ has to stay Hodge.

Every nonzero rational vector in $W$ has nonzero active component (write it in an $E$-basis), and a nonzero functional cannot vanish on an open of the nondegenerate quadric, which spans the active space. Avoiding countably many proper hyperplanes gives $T(Y)=W$. Write $\Gamma$ for the K3 lattice, $h_0=e+f$ in an integral hyperbolic summand. Since $H^2(Y)\simeq\Gamma_{\mathbf Q}\perp\langle-2\rangle$ and $M\simeq U_{\mathbf Q}\simeq\langle2,-2\rangle$, Witt cancellation gives a rational isometry $h_0^\perp\simeq W$. Pull the period back. By [Huybrechts, Prop. 1.3.5, Thm. 7.4.1 and Remark 8.1.3](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=133) this is the period of a marked K3 $S$. Its integral Néron–Severi lattice is $\mathbf Zh_0$ by primitivity and the avoidance just proved. Positivity gives projectivity, and one sign of the generator is ample. No integral embedding of the deformed $W$ as a primitive Hilbert summand is required.

**Optional individual marked period instead of countable avoidance.** Diagonalize the $E$-form on $W$ and normalize its active orthogonal basis $u_1,\ldots,u_7$ to signs $+,+,-,\ldots,-$. Pairings of rational vectors with these basis elements lie in a real field $K_0$ of degree at most $3\cdot2^7=384$, by adjoining at most seven square roots to the active copy of $E$. Put $t=2^{-1-1/2048}$ and $s=\sum_{j=1}^5t^{2j}<1$. Then
\[
 z=u_1+i\sqrt{1-s}\,u_2+\sum_{j=1}^5 t^j u_{j+2}
\]
is null and has $q(z,\bar z)=2(1-s)>0$. Since $1/(2t)$ has Eisenstein polynomial $X^{2048}-2$, $[K_0(t):K_0]\ge2048/384>5$. Orthogonality of a rational vector to $z$ forces first its $u_2$ coefficient and then all six remaining coefficients to vanish by polynomial independence. This specifies a Picard-one period, not an equation over a number field. It can be brought into the open by the approximation in §8.

## 8. Isometric return, action and precise scope

Extend the chosen isometry by $\langle h_0\rangle\perp\langle-2\rangle\simeq M$ to a **full rational Hodge isometry** $H^2(S^{[2]})\to H^2(Y)$. Both are projective of $\mathrm{K3}^{[2]}$ type. [Markman, Thm. 1.1](https://arxiv.org/pdf/2204.00516#page=2) supplies an algebraic correspondence inducing that map in degree two: in the reversing case first cup with $c_2(S^{[2]})$, divide by the stated nonzero rational multiplier, and take the degree-preserving codimension-four part. No ring lift or unproved algebraicity of a Hodge similarity is used.

Compose with the universal incidence from $S$ to $S^{[2]}$ to get $L_C\in\mathrm{CH}^2(S\times Y)_{\mathbf Q}$. The incidence is the isometric summand: on the ordered double cover its pullback is the sum from the two factors by transfer, giving fourth power $3(x^2)^2$ downstairs and zero pairing with $\delta$ by exceptional pushdown; positivity fixes the sign. Choose a cycle for $J$ and a point $o\in S$, and put
\[
 Z={}^tL_C\circ(\Delta_Y)_*J\circ L_C,\qquad
 \pi=\Delta_S-o\times S-S\times o-\tfrac12 h_0\times h_0,\qquad
 Z_b=\pi\circ Z\circ\pi-\gamma\pi .
\]
These are codimension two on $S^2$; the middle correspondence on $Y^2$ has codimension six. For $x,y\in T(S)$ the pairing of $Z_*x$ with $y$ is $\int_Y J(L_{C,*}x)(L_{C,*}y)$, so the corrected $Z_b$ acts exactly by $b$. A second scalar check is $\gamma=\int_Y Jc_2(Y)/30-17/10$.

Every rational Hodge endomorphism of $T(S)$ is determined by its scalar on the period, since a map killing the period has rational image of type $(1,1)$, hence zero. This embeds the finite-dimensional algebra in $\mathbf C$, so it is a field. It contains $E$ and its degree divides 21, hence is three or 21. Adjoint induces conjugation by the period pairing and is trivial in odd degree. Degree 21 would give a rank-one field module with both period lines in the same one-dimensional character space, impossible. Consequently $\operatorname{End}_{\rm HS}T=E$. Compositions of $Z_b$ give the field. Via cup duality this accounts for all Hodge classes in $T\otimes T$; mixed divisor–transcendental Hodge classes vanish and the remaining degree-four pieces are from points and divisors. Other degrees follow from Lefschetz $(1,1)$ and hard Lefschetz.

For any specified Picard-one K3 whose $E$-form is the same $W$ with matching active embedding, carry its period into the proven open by an $E$-isometry. The full active real orthogonal group is transitive on the oriented positive planes, and products of reflections can be approximated by replacing each nonisotropic vector by one over $E$ ([Witt generation, extension and cancellation, Thm. 1.32, Thm. 1.41 and Cor. 1.42](https://arxiv.org/html/2008.12847v2#Ch1.Thmtheorem32)). Use the fourfold with the **moved** period; the resulting map from the given surface is Hodge, not merely an abstract change of marking.

More generally the embedding hypothesis in the cubic argument suffices: if a Picard-one surface with generator of square $d>0$ has its self-adjoint $E$-form embedded in $W'$ with the same active place, the complementary line has signs $(+,-,+)$. Its coefficient can replace $26/f'(\theta)$ by precisely the same local-global argument. Cancellation over $E$ identifies the new $W''$ with the prescribed space, and ordinary cancellation gives $\mathcal P\simeq U_{\mathbf Q}\perp\langle d,-2\rangle$. Rational nulls are Zariski dense on its smooth projective quadric by projection from a rational point. Some null has $q(w_*,Aw_*)\ne0$, since otherwise that quadratic would be proportional to $q$ there, making the self-adjoint restriction scalar, contrary to the distinct eigenvalues. All steps then work with $M\simeq\langle d,-2\rangle$.

**Limits.** The degree-two existence assertion needs no residual embedding hypothesis, since the required form was constructed and its rational K3 return proved. For other specified forms the embedding condition is a genuine condition, not a consequence of equal rational transfers. On periods with more divisors one must project off the full Néron–Severi lattice; they are not Picard-one examples. No claim follows here for arbitrary cubic fields, arbitrary Hodge similarities, a common relative Chow representative, or a model over a number field.

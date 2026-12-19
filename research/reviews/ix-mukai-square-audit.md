# IX.75c · Hilbert-square orbit ideal: operator, deformation locus and transport

Full independent derivation of [IX.75](../proofs/ix-hilbert-cubic.md) with an ample-slice alternative. The intermediate rank-six choice in this proof need not be a cyclotomic line in the original ball. The full active eigenspace is used after the first movement.
All forms and cycles are rational unless a lattice is indicated. Write $q$ for the Beauville–Bogomolov pairing, $L=H^2(X)$, $\widetilde L=\mathbf Q\alpha\oplus L\oplus\mathbf Q\beta$, where the two axes are perpendicular to $L$, $\alpha^2=\beta^2=0$ as norms, $(\alpha,\beta)=-1$, and $x^*=q(x,-)$. Write $\mathbb U$ for a hyperbolic plane. The half-exceptional divisor $\delta$ here is **positive** (twice it is effective).

**Result.** The proposed $A_4$ is correct, but the degree-eight normalization in the working data is not: $\Psi([\mathrm{pt}])=\beta^2$. The equation $\alpha\beta=Q_L/2$ holds only modulo the extended inverse form. With the conventions below the exact traceless matrix of $-v(I)$ is $A-17I_{25}/10$. Its Hochschild cap rank is 17, ordinary obstruction rank 16. I give a rigidity proof by residues, including the simple pole along the fixed fibre. The unmodified ideal has a five-dimensional ordinary Hodge germ but **no** projective point in it with transcendental rank 21. A change of object is necessary for that argument. Sections 6–8 give a transport using two nearby rank-six periods, one actual autoequivalence, and an intermediate ample slice that does not require lifting a birational modification. It produces a rational correspondence on a Picard-one square-two K3, not an integral one or one for every cubic marking.

## 1. Ring and degree conventions

For $X$ of $\mathrm{K3}^{[2]}$ type the dimensions in degrees $0,2,4,6,8$ are $1,23,276,23,1$; odd cohomology vanishes. Cup identifies $\operatorname{Sym}^2 L$ with $H^4$. Use the polarization of $\int x^4=3q(x,x)^2$:
$$
 \int xyuv=(x,y)(u,v)+(x,u)(y,v)+(x,v)(y,u).
$$
Put $Q_L=\sum q^{ij}e_i e_j$ (inverse Gram matrix), and $q_X=Q_L/25$ as a cup class. Then
$$
 \int q_Xxy=(x,y),\quad \int q_X^2=23/25,\quad
 xyz=q_X\big((x,y)z+(y,z)x+(z,x)y\big).
$$
This uses the contraction $23+2=25$, not $23$. If $q(B_Zx,y)=\int Zxy$, then
$$
 B_{xy}=xy^*+yx^*+(x,y)I_L,\quad B_{q_X}=I_L,\quad \tau_Z:=\operatorname{tr}(B_Z)/25=\int Zq_X,
$$
$$
 \int ZZ'=\tfrac12\big(\operatorname{tr}(B_Z B_{Z'})-\operatorname{tr}(B_Z)\operatorname{tr}(B_{Z'})/25\big). \tag{1}
$$
The last identity follows on products and then by linearity. The Todd class is $1+\tfrac52 q_X+3[\mathrm{pt}]$, so
$$
 c_2=30q_X,\quad \int c_2^2=828,\quad \int c_4=324,\qquad
 \sqrt{\mathrm{td}_X}=1+\tfrac54 q_X+\tfrac{25}{32}[\mathrm{pt}].
$$
Indeed $\mathrm{td}_4=(3c_2^2-c_4)/720$ in codimension four and $2\int(\sqrt{\mathrm{td}})_4=3-25(23/25)/16=25/16$. The coefficient $5/2$ is also obtained by comparing RR with $\chi(S^{[2]},M_2)=\binom{\chi(S,M)+1}{2}$ on induced line bundles. See [Taelman §§7.1–7.3, (7)–(9), Prop. 7.1](https://arxiv.org/html/1906.08081v5#S7); the formulas persist by parallel transport.

Give $\alpha,L,\beta$ degrees $-2,0,2$, shift total cohomology by four, and use ordinary commutative products in $\operatorname{Sym}^2$. With Tate twists making even cohomology weight zero, the two axes are type $(0,0)$. The LLV raising operator is
$$
 E_x\alpha=x,\quad E_xy=(x,y)\beta,\quad E_x\beta=0.
$$
On the square it is a derivation. Starting at $\Psi(1)=\alpha^2/2$ and iterating it, (1) and the triple product give
$$
 \Psi(x)=\alpha x,\quad \Psi(xy)=xy+(x,y)\alpha\beta,\quad
 \Psi(q_Xx)=\beta x,\quad \boxed{\Psi([\mathrm{pt}])=\beta^2}.
$$
In particular $E_x^4(\alpha^2/2)=3(x,x)^2\beta^2$, and $E_y(\beta x)=(x,y)\beta^2$. These formulas intertwine multiplication in every degree, with image the kernel of $uv\mapsto(u,v)$ by contraction and dimension. They match [Taelman §3.1, Thm. 3.1, Prop. 3.5, Lemmas 3.6–3.7](https://arxiv.org/html/1906.08081v5#S3): **his** $c_X$ in (2) is 1 here, not 3. Write $Q_{\widetilde L}=Q_L-2\alpha\beta$ for the trace direction. Then
$$
 \Psi(q_X)=\frac{Q_L+23\alpha\beta}{25}=\alpha\beta+Q_{\widetilde L}/25.
$$
It is this tensor, not $\alpha\beta$ itself, that is traceless. In the quotient by $Q_{\widetilde L}$, $\alpha\beta\equiv Q_L/2$.

Use $\mathcal D(\mu)$ given by applying $uv\mapsto uv^*+vu^*$ to $\Psi(\mu)$ (twice the averaged identification). For $\mu=r+D+Z+q_X M+t[\mathrm{pt}]$ its exact matrix in $(\alpha,L,\beta)$ is
$$
 \mathcal D(\mu)=
 \begin{pmatrix}
 -\tau_Z&D^*&-r\\
 -M&B_Z-\tau_Z I_L&-D\\
 -2t&M^*&-\tau_Z
 \end{pmatrix}. \tag{2}
$$
Thus a pure degree-four class contributes $\operatorname{diag}(0,B_Z,0)-\tau_Z I_{25}$, a **single scalar** on all slots. One checks from (1)–(2) that $\int\mu^\vee\nu=\frac12\operatorname{tr}(\mathcal D(\mu)\mathcal D(\nu))$, where $\vee$ negates degrees two and six. Also $\mathcal D(e^B\mu)=T_B\mathcal D(\mu)T_B^{-1}$ with
$$
 T_B(r\alpha+x+s\beta)=r\alpha+x+rB+(s+(B,x)+r(B,B)/2)\beta.
$$
This follows by exponentiating $E_B$, including for rational $B$; it does not posit tensoring by a fractional line bundle.

## 2. Geometry, ordinary block and Chern character

Use $S:y^2=x^3+(at^7+b)x+t^7-1$ with generic parameters, $g:t\mapsto\zeta t$, $\zeta=e^{2\pi i/7}$. The holomorphic form $dt\wedge dx/y$ has eigenvalue $\zeta$. The fixed elliptic fibre is $F_0$; write $C_0+K$ for the type III fibre at infinity, $C_0=F-K$. See [Artebani–Sarti–Taki, Ex. 6.1, Table 3 and Thm. 6.3](https://arxiv.org/html/0903.3481#S6). The section $P$ of constant $x=-1/a$ meets $K$: in the minimal Weierstrass chart $s=1/t$, $X_1=s^4x,Y_1=s^6y$ the equation is $Y_1^2=X_1^3+(as+bs^8)X_1+s^5-s^{12}$. In the resolution chart $X_1=s\xi,Y_1=s\eta$ the section hits the smooth point $(\xi,\eta)=(0,0)$ on the exceptional $\eta^2=a\xi$. The zero section $O$ meets $C_0$. The components are invariant with nontrivial action (at both sections the base weight is $-1$ and complementary weight 2); hence their tangency and the two section intersections give precisely three isolated fixed points. The invariant lattice has rank four, and $F,O,K,P$ span it over $\mathbf Q$: the first four rows and columns of the stated Gram matrix follow from these incidences and adjunction, with determinant $-7$.

The resolved orbit graph $N$ in $X=S^{[2]}$ is the blowup $\pi:\widehat S\to S$ at these three points. Off the fixed locus injectivity follows from $g^2x\ne x$. At an isolated fixed point take eigen-coordinates with weights $\lambda_i\ne 1,-1$. In Hilbert coordinates consisting of the two means, slope $v$ of the difference and squared first difference $w$, the graph has means $(a_1 u,a_2 vu)$, $w=u^2$, where $a_i=(1+\lambda_i)/(2(\lambda_i-1))\ne0$. This embeds the blowup chart; interchange the two coordinates for the other chart. At the fixed fibre take the first coordinate transverse, the second invariant: the second mean is free and $v=0$. These descriptions also show that the pullbacks are $\pi^*(1+g^*)x$ for $x\in H^2(S)$, and $\pi^*F+\sum e_j$ for $\delta$, since $w=0$ is the full exceptional divisor. For each $D_i=C_0,O,P$, the plane $\Pi_i=D_i^{[2]}$ has restrictions $x\mapsto(x,D_i)H$, $\delta\mapsto H$ (the diagonal conic has class $2H$). It meets $N$ along a smooth conic $Q_i$: the map on $D_i\simeq\mathbf P^1$ has coordinates $[u^2:(1+\lambda)uv:\lambda v^2]$. The planes are disjoint since any pair of curves meets in length at most one. At a fixed point on $D_i$ take equivariant coordinates straightening $D_i$ to the first axis, possible by averaging a local defining function. The plane is given by zero second mean and $v=0$; the graph formulas give a reduced smooth intersection of dimension one with distinct normal directions. The same holds in the ordered chart off the fixed points. Thus locally the union has equations $(z_1,z_2 z_3)$ in smooth coordinates along a double curve (straighten the two cleanly meeting sheets); in particular it is lci.

Put $V=(H^2(S)^g)^\perp$. On $V$, $B_U=2+g^*+(g^*)^{-1}$, by the graph pullback. On the invariant part plus $\delta$, $N$ contributes the four blocks $4I,2F,-F^*,3/2$. Each plane adds $(D_i-\delta/2)(D_i-\delta/2)^*$. Thus in $(F,O,K,P,\delta)$,
$$
 B_U=\begin{pmatrix}4&1&2&0&3\\1&2&0&0&1\\0&-1&2&0&-1\\1&0&1&2&1\\-1&-1/2&-3/2&0&0\end{pmatrix}.
$$
The orthogonal vectors $c=C_0+O$, $d=P$ have squares $-2,-2$, $(c,d)=1-1=0$, and eigenvalues $3,2$. For $p(T)=T^3-5T^2+6T-1$ the remaining ternary is cyclic on $\delta$: $B\delta=(3,1,-1,1,0)$, $B^2\delta=(11,5,-3,4,-2)$, $p(B)\delta=0$ with $B=B_U$. The Gram moments $(\delta,B^j\delta)$ for $0\le j\le4$ are $-2,0,4,18,66$ (Hankel determinant 56). On $V$ the six nontrivial seventh-root characters each have multiplicity three, so the three roots of $p$ occur six times each there. Thus $\chi_B(T)=p(T)^7(T-3)(T-2)$ and the minimal polynomial is its squarefree part. The first two power sums of the cubic are $5,13$, giving $\operatorname{tr} B=40$, $\operatorname{tr}B^2=104$, $[U]^2=20$, $\int_U c_2=48$ by (1).

There is no need to assign individual corrections at the isolated points to compute $\operatorname{ch}_3$. In $K_0(X)$,
$$
 [\mathcal O_U]=[\mathcal O_N]+\sum_i([\mathcal O_{\Pi_i}]-[\mathcal O_{Q_i}]).
$$
GRR gives $\operatorname{ch}_3(\mathcal O_Z)=-i_*K_Z/2$ for a smooth surface $Z$ here, and the leading character of each conic is its curve class. Hence $-2\operatorname{ch}_3(\mathcal O_U)$ is the sum of the $e_j$ pushed from $N$ plus one line on each plane ($-3+2\cdot2=1$). Against $x\in H^2(S)$ this is $(c+d,x)$, and against $\delta$ it is $-3+3=0$. Therefore
$$
 \chi(\mathcal O_U)=2+3-3=2,\qquad
 \operatorname{ch}_3(I)=q_X(c+d)/2,\qquad
 \int\operatorname{ch}_4(\mathcal O_U)=2-48/12=-2.
$$
In particular $\operatorname{ch}_4(I)=2[\mathrm{pt}]$ but the top **Mukai** term of $\mathcal O_U$ is zero. In the coordinates of (2),
$$
 -v(I)=(-1,0,[U]-5q_X/4,-(c+d)/2,-25/32).
$$
Here $\operatorname{tr}B_Z=45/4$, $\tau_Z=9/20$. Set $A=\mathcal D(-v(I))+17I_{25}/10$. Equivalently, $u=\alpha+5\beta/4$ gives $\mathcal D(v(\mathcal O_X))=uu^*+I_{25}/10$ and $[U]$ contributes scalar $-8/5$. On $W=\langle c,d\rangle^\perp\subset L$ we get $A=B_U$ and in $(\alpha,c,d,\beta)$
$$
 A_4=\begin{pmatrix}5/4&0&0&1\\1/2&3&0&0\\1/2&0&2&0\\25/16&1&1&5/4\end{pmatrix}. \tag{3}
$$

## 3. Spectrum and trace form

Write $E=\mathbf Q[b]$, $p(b)=0$, $b=2+\zeta+\zeta^{-1}$ at the distinguished place. The polynomial has no rational root and its roots, in descending order $b_1,b_2,b_3$, lie in $(3,4),(1,2),(0,1/4)$. The first place is the period place. For any of the cubic summands with self-adjoint generator $D$, the $E$-form whose trace is $q$ is explicitly
$$
 Q_E(x,y)=\frac{(D^2x,y)+(b-5)(Dx,y)+(b^2-5b+6)(x,y)}{p'(b)}. \tag{4}
$$
At each embedding the numerator divided by $p'$ is the orthogonal spectral projector paired against $y$; this proves $E$-bilinearity and the trace assertion. On $V$ the signatures are $(2,4),(0,6),(0,6)$ by the symplectic character and the existence of an invariant ample class. The extra line $E\delta$ has coefficient
$$
 m=Q_E(\delta,\delta)=-2(b-1)(b-4)/p'(b),
$$
with signs $+,-,-$. Thus $W=V\perp E\delta$ has $(3,4),(0,7),(0,7)$.

The characteristic polynomial of (3) is
$$
 (T-2)(T-3)\left((T-5/4)^2-25/16-\frac1{2(T-3)}-\frac1{2(T-2)}\right)=(T-5/2)p(T).
$$
For any root $s$ the eigenvector and norm are
$$
 w_s=\left(1,\frac1{2(s-3)},\frac1{2(s-2)},s-5/4\right),\qquad
 n_s=5/2-2s-\frac1{2(s-3)^2}-\frac1{2(s-2)^2}.
$$
In particular $r_0=w_{5/2}=(1,-1,1,5/4)$ has norm $-13/2$; write $R=\mathbf Q r_0$. At a cubic root, $n_s=-(s-5/2)p'(s)/((s-2)(s-3))$ by differentiation. The signs are $-,-,+$; the extra positive direction is at the **smallest** root. The orthogonal projection $\eta=\beta-2r_0/13$ generates the cubic part of (3); its projections are $-w_s/n_s$ and
$$
 Q_E(\eta,\eta)=n_b^{-1}=-\frac{(b-2)(b-3)}{(b-5/2)p'(b)}.
$$
Thus $W'=R^\perp=W\perp E\eta$ has signatures $(3,5),(0,8),(1,7)$. The characteristic and minimal polynomials of $A$ are $p(T)^8(T-5/2)$ and $p(T)(T-5/2)$; $p(A)=r_0 r_0^*/4$. For $\mathcal D(-v(I))$ replace $T$ by $T+17/10$; for $\mathcal D(v(I))$ negate that operator. As checks, $\operatorname{tr}A=85/2$, $\operatorname{tr}A^2=441/4$ and $\frac12\operatorname{tr}(A-17I_{25}/10)^2=19=3-2\chi(\mathcal O_U)+[U]^2$.

An extra determinant check: on $V$, $g^*-(g^*)^{-1}$ is skew-adjoint over $E$, with square $-b(4-b)$. Splitting off orthogonal pairs $x,(g^*-(g^*)^{-1})x$ gives determinant class $b(4-b)$. Including $m,n_b^{-1}$ gives $\det_E W'\equiv (b-1)/(5-2b)$ modulo squares, using $b(b-2)(b-3)=1$.

Put $a_0=26/p'(b)=26/f'(b-2)$, $f(t)=t^3+t^2-2t-1$. Its signs are $+,-,+$. Interpolation gives $\operatorname{Tr}(x/p'(b))=[b^2]x$ in the reduced power basis. Hence $\operatorname{Tr}_{E/\mathbf Q}\langle a_0\rangle$ has Gram matrix
$$
 26\begin{pmatrix}0&0&1\\0&1&5\\1&5&19\end{pmatrix}
$$
in $1,b,b^2$. Use $1,b^2-19/2,b-5$ to obtain $\mathbb U\perp\langle26\rangle$ rationally. A line $H\simeq_E\langle a_0\rangle$ in $W'$ therefore gives $R\perp H\simeq\mathbb U^2$, since $\langle-13/2,26\rangle$ splits. Its complement $J_*=(R\perp H)^\perp$ has $(2,5),(0,7),(0,7)$ and rational form $\mathbb U^2\perp E_8(-1)^2\perp\langle-2\rangle$ by cancellation in $\widetilde L$. This is the rational square-two primitive K3 form.

**Failure at the unenhanced centre.** When $V$ is the transcendental space, the algebraic part of $W'$ is $E\delta\perp E\eta$. It does *not* represent $a_0$. At the split 13-place $b\equiv-1$ (a simple root), multiply the equation by $p'(b)$. The two coefficients reduce to $6,9$; $-6\cdot9\equiv11$ is nonsquare. A value of this unimodular anisotropic binary form has even valuation, not $v(26)=1$. This rules out that coefficient there, not all isometric rational trace spaces or enhanced centres.

## 4. Rigidity needed for the deformation calculation

For the lci ideal, $\mathcal Hom(I,I)=\mathcal O_X$ by extension across codimension two, and $\mathcal Ext^1(I,I)=N_{U/X}$: the two-generator Koszul resolution gives an isomorphism $\mathcal Ext^1(I,\mathcal O_X)\to\mathcal Ext^1(I,\mathcal O_U)$ and $\mathcal Hom(I,\mathcal O_X)\to\mathcal Hom(I,\mathcal O_U)$ is zero. Since $H^1(\mathcal O_X)=0$, it suffices to rule out global normal sections.

In the double-sheet model $(z_1,z_2z_3)$ the normal comparison from a sheet into the union on that sheet has diagonal $(1,z_3)$ on $z_2=0$. Thus a section produces a meromorphic normal on $N$ with simple poles along the conics, polar direction the projection of the other sheet's tangent. On the ordered graph use $\nu=dg^{-1}\dot y-\dot x\in T_x S$ for the normal. Along generic $D_i$ the polar direction is $T_{D_i}$ because the other sheet is $D_i\times D_i$. Contracting with the symplectic form converts this to a **logarithmic** differential. Along generic $F_0$ take coordinates $(u,v)$ with $g(u,v)=(\zeta u,v)$. The two normal equations in the Hilbert chart are difference slope zero and squared $u$-difference minus a constant times squared $u$-mean zero. Their differentials on the graph are nonzero constant multiples of $\nu_v/u$ and $u\nu_u$, respectively. Hence a simple pole at $F_0$ is allowed, not necessarily logarithmic there. Extending over the omitted finite set by local freeness (the divisor $C_0+O+P$ is SNC) gives
$$
 \iota_\nu\sigma\in H^0\big(S,\Omega^1_S(\log(C_0+O+P))(F_0)\big). \tag{5}
$$

Here is a vanishing proof that treats the allowable fibre pole. For $B=F_0$ or $C_0+K$ let $\partial_B$ be the boundary from $H^0(\Omega^1_S(B)|_B)$ to $H^1(\Omega^1_S)$. For each component $D$ of $B$, local $d f_D/f_D$ gives a global section of the quotient with boundary $\pm c_1(D)$ in a consistent sign convention.

* At $F_0$ the only possible weights of sections of this quotient are $1,\zeta^{-1}$ by the conormal sequence (the twist has weight $\zeta^{-1}$); its invariants are generated by $dt/t$.
* At $C_0+K$ every section restricts on each rational component to the conormal $\mathcal O(2)$, since the twist restricts trivially and $H^0(\Omega^1_{\mathbf P^1})=0$. In equivariant coordinates at the tangency take $C_0:y=0$, $K:y=x^2$. Indeed the weights are $(5,3)$ modulo 7 since $2\mathrm{wt}(x)=\mathrm{wt}(y)$ and their sum is 1; one absorbs an invariant unit into $x$ by a square root. In the common frame $1/s$, $s=1/t$, the conormals $a(x)dy$ and $b(x)(dy-2x\,dx)$ must agree on the length-two intersection modulo $x^2$. Thus $a(0)=b(0)=0$, $a'(0)=b'(0)$. The first-order term $x\,dy/s$ has weight $\zeta^2$, so an invariant section vanishes twice on each component. It follows that invariants have dimension at most two, and the two logarithmic classes of $C_0,K$ above span them. In both cases $\partial_B$ is injective on invariants by independence of the divisor classes.

For a log divisor $D$ and twist $B$, constant residues $a_i$ of a global form force $\sum a_i[D_i]$ to lie in $\operatorname{im}\partial_B$: map the ordinary residue sequence to its twist by $B$. If the combination is invariant, average the preimage. In (5), residues on $C_0$ are constants, those on $O,P$ linear combinations of $1,1/t$. Consequently the invariant part vanishes: $[C_0],[O],[P],[F]$ are independent, and once residues vanish there is no invariant smooth twisted term by the first boundary calculation and $H^0(\Omega^1_S)=0$. Other than weight $\zeta^{-1}$ all remaining weights vanish by the same quotient at $F_0$. In weight $\zeta^{-1}$ there is no $C_0$ residue; multiply by $t$ to obtain an invariant section of $\Omega^1_S(\log(O+P))(C_0+K)$ with constant residues. Now $[O],[P],[C_0],[K]$ are independent, so the second boundary calculation kills this section too. This proves (5) is zero.

The section is therefore zero on $N$. On each plane it vanishes on its conic, and $N_{U/X}|_{\Pi_i}(-Q_i)$ injects into $N_{\Pi_i/X}=\Omega^1_{\Pi_i}$ by the same normal comparison and the Lagrangian property. There are no sections there either. Hence $\operatorname{ext}^1(I,I)=0$, and simplicity, Serre duality and the Euler computation give dimensions $(1,0,17,0,1)$.

## 5. Which deformations are controlled

For any perfect object $F$ there is the composite
$$
 HH^2(X)\xrightarrow{\mathrm{ev}_F}\operatorname{Ext}^2(F,F)\xrightarrow{\sigma_F^2}HH_{-2}(X).
$$
It is cap action on the Hochschild character: [Perry §§3.2, 4.3, Lemma 4.4](https://arxiv.org/html/2004.03163v3#S4.SS3), [Remark 2.1 and Def. 2.4](https://arxiv.org/html/2604.00511v2#S2). Ordinary homology HKR sends the character to $\operatorname{ch}(F)$ [Căldăraru Thm. 4.5](https://arxiv.org/pdf/math/0308080v2#page=15); to identify cap action with contraction one **multiplies** homology by $\sqrt{\mathrm{td}}$ [Calaque–Rossi–Van den Bergh Thm. 1.4, (1.8)](https://arxiv.org/pdf/0904.4890#page=7). Thus one acts on $v(F)$. The cohomology change of basis is invertible; it does not mix the usual $H^1(T_X)$ directions here.

Choose a period $z$ with $(z,\bar z)=1$, set $D=\langle z,\bar z\rangle^\perp\subset\widetilde L_{\mathbf C}$. The 23 inputs act via the square of the infinitesimal transformations
$$
 T_x z=x,\quad T_x u=-(x,u)\bar z\quad(u\in D),\quad T_x\bar z=0,\qquad x\in D
$$
(i.e. the **derivation** on the square, not $T_x^2$). Indeed by [Taelman §§2.2–2.4, Prop. 2.8](https://arxiv.org/html/1906.08081v5#S2.SS4) they lie in the LLV algebra, and the Hodge lowering space of $\mathfrak{so}(\widetilde L)$ consists exactly of these transformations. Ordinary Kodaira–Spencer inputs give $x=\xi\lrcorner z\in H^{1,1}(X)$, covering this summand. Cup by $\bar z$ gives $x=\beta$. Contraction by the inverse bivector normalized by $\iota_{\check z}z=2$ gives $x=\alpha$: $T_\alpha(\alpha z)=\alpha^2=\Psi(2)$, and this contraction has degree $-2$. Under (2) the action is commutator. Since $Az=b_1z$, $[T_x,A]=0$ iff $(A-b_1)x=0$, by evaluation on $z$ and self-adjointness on $D$.

The cap kernel has dimension $8-2=6$, rank $23-6=17$. Consequently $\sigma_I^2$ is injective and evaluation surjective. The dimension of the ordinary kernel is $7-2=5$: on an ordinary vector write its $L$-part as $w+u c+v d$; the $c,d$ equations force $u=v=0$. Thus the ordinary rank is 16. This is the object obstruction calculation, not just Hodge counting: see [Perry Lemmas 4.6, 4.8](https://arxiv.org/html/2004.03163v3#S4.SS5) on first-order deformations. Independently, for the classical semiregularity map, ordinary obstruction followed by its codimension-two component is contraction against $\operatorname{ch}_2(I)=-[U]$, of rank 16 by $B_U$ and the period derivative. Those obstructions have trace zero since $c_1(I)=0$; the scalar $H^2(\mathcal O_X)$ direction has nonzero trace since the rank is one. This also proves classical injectivity.

For a real quadratic space $M$ put $\mathcal D_M=\{[z]:(z,z)=0,(z,\bar z)>0\}\subset\mathbf P(M_{\mathbf C})$. The full (Tate-adjusted) character is Hodge iff the real self-adjoint operator preserves the period line. Nearby its eigenvalue must remain $b_1$. The extended period condition is $\mathcal D_{W'_1}$, of dimension six; this is **not** an assertion of a six-dimensional family of fourfolds. In ordinary deformations the germ is precisely $\mathcal D_{W_1}$, dimension five with signature $(3,4)$, by [Beauville local Torelli, Thm. 5](https://math.univ-cotedazur.fr/u/beauvill/pubs/jdg.pdf#page=18) (also [Thm. 3.5 here](https://arxiv.org/pdf/1403.0554#page=5)). For the original sheaf this is an actual local analytic deformation locus: on this smooth germ the character is horizontal of the required types, and [Buchweitz–Flenner Thm. 5.1, Prop. 5.9 and the proof of Thm. 5.1](https://arxiv.org/pdf/math/9912245#page=36) produce a flat analytic sheaf after shrinking. This analytic observation is not used to move a twisted derived object.

No Kähler class on the original square belongs to $W_1$: it would be perpendicular to the effective divisor $P$ on the square, contradicting $\int \kappa^3P=3q(\kappa,\kappa)q(\kappa,P)>0$. At **any** projective period in this germ an ample rational $h$ has nonzero projection $h_W$ because $W^\perp\subset L$ is negative definite. The full $E h_W$ is algebraic, and its active projection is positive since the two other places are negative definite. Fixing $h$ cuts the germ to dimension four and the transcendental rank to at most 18. In the Hilbert-square slice $\delta$ stays algebraic and removes precisely $E\delta$, leaving $\mathcal D_{V_1}$ of signature $(2,4)$. Neither a twistor argument at the original square nor direct continuation of its ordinary operator reaches rank 21.

## 6. Algebraic local transport and placement

We use [Perry Thm. 1.1](https://arxiv.org/html/2604.00511v2#S1.Thmtheorem1) for a smooth proper algebraic family, a semiregular perfect central complex with negative Ext zero, and an algebraic rational $B$ **at the centre** such that the entire $e^B\operatorname{ch}(F)$ extends as a flat Hodge section. The conclusion gives algebraicity on all fibres of that base and an étale-local twisted deformation. For $B=0$ take $n=1$ in [§6.2](https://arxiv.org/html/2604.00511v2#S6.SS2) for an untwisted object. Multiplying by $\sqrt{\mathrm{td}}$ is harmless because this class and its inverse are flat and algebraic. At untwisted steps the relative object has the parallel translated character locally. Gluability and $\operatorname{ext}^2\le17$ persist near the chosen point by semicontinuity, and cap rank 17 persists wherever the period remains in the indicated dimension-eight eigenspace, by the calculation above. Thus these objects remain semiregular, including after a genuine equivalence or integral twist. For equivalences this also follows from [Perry Remark 2.3](https://arxiv.org/html/2604.00511v2#S2.Thmtheorem3).

Here and below a polarized period slice has an algebraic base as follows. Use the smooth Hilbert chart of a sufficiently high complete polarized embedding of the K3 or fourfold, with universal family (for K3s take its relative Hilbert square as needed). Its period map is locally submersive onto the polarized period domain by the normal and Euler sequences and local Torelli, [Gritsenko–Hulek–Sankaran Lemma 1.3 and proof of Thm. 1.5](https://arxiv.org/pdf/0802.2078#page=6). Include the prescribed perpendicular divisor classes and adjusted character as a tuple in the direct sum of the Tate-twisted polarizable variations, clearing denominators. Use [Cattani–Deligne–Kaplan Thm. 1.1](https://arxiv.org/html/alg-geom/9402009v1) for the finite space of **pairs** (fibre, integral Hodge tuple) with a bound including the tuple. In a local marking the chosen sheet is exactly the class-preserving germ, a smooth quadric open with the chart's smooth frame directions in the applications below. Take a smooth irreducible algebraic neighbourhood on that sheet, so the tuple is globally flat; a local analytic neighbourhood lifts to the indicated étale cover. This avoids applying an algebraic-family theorem directly to an analytic period ball.

First take $B=0$ for $I$ in the K3 family fixing $F,O,K,P$ and the character on the relative square. An invariant ample class exists by averaging. The period germ is $\mathcal D_{V_1}$, since $\delta$ and the fixed classes already remain algebraic and the active eigenvalue is fixed. We obtain an open there with actual untwisted objects, not just algebraic classes. The automorphism itself need not persist.

Choose a positive real two-plane in this open spanned by the active images of two vectors of $V$ over $E$, possible by density. Write $P_0\subset V$ for their $E$-span. Its ordinary transcendental space is exactly $P_0$ of rational rank six: a rational vector in $P_0$ perpendicular to the active plane has zero active projection, hence is zero. The algebraic part of $W'$ is now $P_0^{\perp_{W'}}$ of $E$-rank six, with signatures $(1,5),(0,6),(1,5)$. It represents $a_0$ over $E$: the signs work over the real places; at each finite completion a nondegenerate six-form is isotropic, hence contains a hyperbolic plane. Apply the local-global theorem for representing a line ([Schulze-Pillot Thms. 5.31, 6.2](https://arxiv.org/html/2008.12847v2#Ch6.Thmtheorem2)). Choose such a line $H$, giving $J_*$ as in §3.

The correct integral lattice is
$$
 \Lambda=T_{\delta/2}(\mathbf Z\alpha\oplus H^2(X,\mathbf Z)\oplus\mathbf Z\beta)
$$
by [Taelman §9.4](https://arxiv.org/html/1906.08081v5#S9.SS4). His §7.1 sign line pulls back to the **negative** exceptional divisor, so his chosen $\delta$ can be the negative of ours; the two lattices coincide because $T_\delta$ is integral on the untwisted even lattice. Choose a primitive lattice generator $w$ on any rational isotropic line of $R\perp H\simeq\mathbb U^2$. Its divisibility in the full lattice is one: the discriminant form is $\langle-1/2\rangle$ on $\mathbf Z/2$, with no nonzero isotropic class. Divisibility one in the **algebraic** lattice needs a further argument.

Put $V_0=V\cap H^\perp$ (equivalently $E$-orthogonal); its $E$-rank is at least five, and it contains $P_0$. Choose $0\ne y\in (V_0)_1\cap(P_0)_1^\perp$ negative. It is perpendicular to $w$. In $\Lambda$ choose $u$ with $(u,w)=-1$ approximating $Ny$ with bounded error for large $N$: translate the full lattice in $w^\perp$ by any integral solution. In $(V_0)_1$, the equation $(u,-)=0$ after division by $N$ tends to $(y,-)=0$, so its kernel contains positive planes arbitrarily close to $(P_0)_1$. This kernel is the active space of an $E$-subspace: project $u$ orthogonally onto $V_0$ rationally and remove its $E$-line. Choose a nearby $E$-rational positive plane there, still in the same open. At this second rank-six centre $R,H,w,u$ are algebraic, the object is untwisted and semiregular, and we still have a Hilbert square with $\mathbf Z F+\mathbf Z(O+F)\simeq\mathbb U$ in Néron–Severi.

The algebraic part of $\Lambda$ thus contains two integral hyperbolic planes, and $w,\beta$ are primitive of divisibility one in it. [Gritsenko–Hulek–Sankaran Prop. 3.3(i), (10)](https://arxiv.org/pdf/0810.1614) gives a product $P$ of Eichler transvections carrying $w$ to $\beta$. It acts trivially on the discriminant, hence extends by the identity on the perpendicular to an integral Hodge isometry of $\Lambda$; the transvections preserve positive orientation and have determinant one. [Taelman Thm. 10.2](https://arxiv.org/html/1906.08081v5#S10.Thmtheorem2) now gives an **actual** autoequivalence. The even-square sign in [Thm. 4.9](https://arxiv.org/html/1906.08081v5#S4.SS2) is $\det(P)$ for a self-map, hence $+1$ here; in general it is not the same as positive orientation. On (2) this action is conjugation by $P$.

Now $P J_*\subset\beta^\perp$ is nondegenerate, so projects isometrically and injectively to an ordinary $J\subset L$, as a graph $x+\ell(x)\beta$. Choose $B\in J$ representing $-\ell$ by $q$. It is rational algebraic at this centre since $P$ preserves the period and $\ell$ kills it. Then $T_B P J_*=J$. If $F$ is the image object, put
$$
 A'=T_BP A P^{-1}T_B^{-1}=\mathcal D(-e^B v(F))+17I_{25}/10.
$$
It preserves $J$ acting by $b$, and preserves its **extended** perpendicular. Thus all of $e^B v(F)$ is Hodge for periods in $\mathcal D_{J_1}$. The ordinary perpendicular $K_0=J^\perp\subset L$ is rational hyperbolic, not automatically ample. The remaining cubic line cannot supply an extra active eigenvector in ordinary $H^2$: that would put all three conjugate directions in the rational two-plane $K_0$.

## 7. Obtaining an ample perpendicular without a birational lift

At the placement centre $A_0=J\cap\mathrm{NS}_{\mathbf Q}$ is negative definite of $E$-rank five. For an ample class $h$ put $h_J=\operatorname{pr}_J h$, $k=\operatorname{pr}_{K_0} h$. Then $k$ is positive, in the same component as $h$, and $[h,k]$ stays inside the positive cone of the current divisor space. In a compact neighbourhood of one such segment only finitely many integral divisor classes $r$ with $-10\le(r,r)<0$ can have perpendiculars meeting it: the negative forms perpendicular to the positive vectors there are uniformly definite. Allow small variations of the initial ample direction and its projected segment in that neighbourhood. Choose
$$
 h=B+b_0,\qquad b_0\in\mathrm{NS}(X,\mathbf Z),\qquad h_J\ne0,
$$
so for every listed $r$ with $r_J\ne0$ we have $r_J\notin E h_J$. This is possible by avoiding the real spans of finitely many proper $E$-lines $E r_J$ in $A_0$ and approximating a large multiple of the resulting direction by the affine lattice $B+\mathrm{NS}(X,\mathbf Z)$. The segment condition is homogeneous; for $r\in K_0$ one has $(r,k)=(r,h)$.

First transport $F(-b_0)$ with **zero** adjustment, fixing $K_0,E h_J$ as divisor classes, polarized by an integral multiple of $h$. Its ordinary character stays Hodge because $e^h v(F(-b_0))=e^B v(F)$ and $h$ stays Hodge. The period germ is the four-dimensional quadric open of $(J\ominus E h_J)_1$, signature $(2,4)$. Apply §6 for an untwisted object $F_1$ on a very general nearby fibre. The divisor space there is precisely $K_0\perp E h_J$: every nonzero rational vector of the remaining $E$-space has nonzero active projection and cuts a proper period hyperplane. In particular all its integral divisors were integral divisors at the centre.

Now $k$ is ample. Otherwise some extremal Mori ray pairs nonpositively with $k$ (minimize on the compact slice of the closed cone by the ample $h$). Its square must be negative since $h,k$ are in the same positive component. By [Bayer–Hassett–Tschinkel Prop. 2](https://arxiv.org/pdf/1307.2291#page=3) the ray contains an effective integral curve class $R_c$ of square at least $-5/2$. Then $r=2R_c$ under $q$ is an integral divisor class since the degree-two lattice has discriminant group of exponent two. It has square in $[-10,0)$ and its wall meets $[h,k]$. But $r_J\in E h_J$ contradicts the choice if nonzero, and $r_J=0$ gives equal strictly positive pairings. This uses only a necessary bound for walls, not a sufficiency claim about a root list.

Finally polarize by a multiple of $k$, keep $K_0$ algebraic and use $F_1$ with adjustment $h$, algebraic at this new centre. The adjusted class is the parallel translate of $e^B v(F)$. The period germ is now all of $\mathcal D_{J_1}$, signature $(2,5)$, dimension five. The algebraic-family argument gives algebraicity of the adjusted character there. The final complex can be twisted; neither $h$ nor $B$ is required to stay a divisor at the final period. No extension of the autoequivalence to an arbitrary deformation, no unpolarized application of Perry, and no algebraicity assertion based just on a numerical character has been used.

## 8. Exact extraction and scope

Take a very general period in this last open on a projective fourfold $Y$. The rational transcendental space is $J$, by the same active-projection argument. Write $Z$ for the degree-four part of the flat translate of $-e^B v(F)$, now algebraic. Equation (2) gives the exact correction
$$
 Z^*=Z+(17/10-\tau_Z)q_Y,\qquad B_{Z^*}|_J=A'|_J=b.
$$
Here $q_Y=c_2(Y)/30$; no inverse Lefschetz correspondence is being assumed.

Mark $J$ rationally as the orthogonal complement of a primitive vector $h_*$ of square two in the K3 lattice (take $h_*=e+f$ in one $\mathbb U$). By [K3 period surjectivity and the projectivity criterion, Huybrechts Ch. 7 Thm. 4.1 and Ch. 1 §3](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf) the transferred period gives a projective K3 $S_*$ with Picard group generated by $\pm h_*$; choose the ample sign. The Hodge isometry on $T_{S_*}$ extends to $H^2(S_*^{[2]})\to H^2(Y)$ since the perpendiculars are both rational hyperbolic planes. [Markman Thm. 1.1](https://arxiv.org/html/2204.00516v2#S1.Thmthm1) gives an algebraic correspondence inducing this isometry on $H^2$ (in its reversing case first cup with $c_2$ on the source and rescale as in the theorem). Compose with the universal incidence $S_*\to S_*^{[2]}$ to get $\Gamma\in\mathrm{CH}^2(S_*\times Y)_{\mathbf Q}$. Incidence on $H^2$ is the natural embedding without a factor two: pulled back along the ordered blowup quotient it is the sum of the two pullbacks.

The required surface correspondence is the primitive sandwich of
$$
 {}^t\Gamma\circ\Delta_{Y,*} Z^*\circ\Gamma\in\mathrm{CH}^2(S_*\times S_*)_{\mathbf Q},\qquad
 \pi_{\rm prim}=\Delta_{S_*}-o\times S_*-S_*\times o-h_*\times h_*/2
$$
for a point $o$. Indeed its pairing on primitive $x,y$ is $\int_Y Z^*\Gamma_* x\,\Gamma_*y=(b\Gamma_*x,\Gamma_*y)$, with no remaining degree-normalization factor. The action has irreducible minimal polynomial $p$, hence is nonscalar. In fact the Hodge endomorphism field is $E$: evaluation on the period is injective since an endomorphism killing it has rational image of type $(1,1)$, so the algebra is a field of degree dividing 21. A larger field containing $E$ would have degree 21 and trivial adjoint involution by odd degree; then the period and its conjugate would have the same character in a multiplicity-one decomposition, impossible.

This gives an open of one rational $E$-quadratic type and in particular Picard-one square-two examples. It does not supply integral cycles or identify all rational $E$-forms of the same trace, nor does it make the special orbit graphs persist as graphs. The critical geometric inputs are the actual rigid ideal, the signed **integral** derived move at an enhanced Hilbert centre, and semiregular deformation of the entire adjusted character on polarized algebraic families.

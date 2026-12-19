# IX.113a · Audit of the trigonal tangent image and a second-order lifting test

The double-plane citation has been replaced on the main sheet.
I use the distinct-image, unramified marked open of IX.111, not its boundary. The good-reduction curve and the original-base necessity of an active real plane are as in `research/reviews/ix-six-nonplane-ref.md`, §§1,4. All jet spaces below are complex. The parameter for jets is **$s$**, where $t=s^3$; order two means modulo $s^3$.

**Verdict.** The two-dimensional kernel, character of the conormal, first-order lifting statement for the specified Hodge splitting, and both dimension counts of IX.113 are correct. The coordinates below make the conormal weights explicit. The Picard-one claim also holds, but the citation via IX.111 §4 to a prescribed-restriction theorem in `ix-prime-towers.md` is not the right justification: that file treats odd primes. I give a direct argument, valid even with the second coefficient fixed.

**Further results.** For a *given positioned splitting*, in the plus orientation every compatible first jet lifts through order two with either kind of double tangent. In the minus orientation the same is true unless one of the two minus lines is $\mathbf C z^{-1}y\kappa$. In that case the exact obstruction is a single quadratic on the first jet, evaluated on a ruling quadric of the canonical trigonal scroll. I give a first-derivative formula and explicitly evaluate it on the direction invisible to the genus-two variation. There is a stronger test if the differential of the surface, not just the Hodge splitting, is required to stay in its active plane. In particular, **an ordinary minus pencil detecting over the original base cannot have zero first Kodaira–Spencer class**. These results neither assume that the CM field stays Hodge on the moving threefold nor assert existence of a rational splitting in the required position.

## 1. Notation and the smooth model

Write
\[
 A=y^3+a y^2+b y+c,\qquad J=d y^2(y-1),\qquad F=A^2+J,\qquad h=w-A,\qquad w^2=F,\qquad z^3=h.
\]
Here $d c A(1)\ne0$, $F$ is squarefree, $U$ is the pole of $h$, $P=\iota U$, $Q,R$ are on $w=A$ over $0,1$, and $D=\pi^*U$ for $\pi:X\to C$. Set
\[
 \kappa=dy/w,\quad \tau=y\kappa,\quad \beta_0=\tau/h,\quad
 p=z\kappa,\quad q=z\beta_0=z^{-2}\tau,\quad
 E_m=m\kappa,\quad T_m=z^{-1}m\kappa\quad (\deg m\le1).
\]
I suppress pullback by $\pi$. Then $V_0=\langle E_1,E_y\rangle$, $V_+=\langle p,q\rangle$, $V_-=\langle T_1,T_y\rangle$. In particular $\operatorname{div}\beta_0=3U+Q'-Q-R$. A positioned splitting means the three selected polarized real planes have holomorphic lines in these primitive spaces, one equal to $\mathbf C p$; the common complement has holomorphic space $V_0\oplus L$, where $L$ is the elliptic line. All these flat blocks are stable under central inertia. In this definition the three selected planes are **separate blocks**, not a single block.

Use $F(x,y)=F+xF_1+x^2F_2+\cdots$ and $A(x,y)=A+xA_1+x^2A_2+\cdots$, and let $J_i=[x^i](F(x,y)-A(x,y)^2)$. Thus $J_2=F_2-A_1^2-2AA_2$. The triple at $P$ and double at $Q$ say $\deg J_1,\deg J_2\le3$, $J_1(0)=0$, in addition to the central conditions. This follows by homogenizing at $P$ and dividing by the unit supplied by the opposite sheet there and at $Q$. In particular $F_1$ is free and determines $A_1$ (two top coefficients and a value); after $F_1$ is fixed, **$A_2$ affine and $J_2$ cubic or lower are six free coefficients**. Equivalently one may use $F_2$ and the unassigned value of $A_2$.

The equation after the base change is
\[
 G(s,z,y)=(z^3+A(sz,y))^2-F(sz,y)=0.
\]
It is cubic or lower in $y$ and has total degree at most six in the plane variables. Over $z=0$ blow up the common double in the chart $y=zv$: $G/z^2$ starts with $2c z+d v^2-sJ_1'(0)v-s^2 J_2(0)$ up to terms involving $z$ of higher total order or terms of higher order in $s,v$. In particular $v$ is the smooth coordinate and $z=O((s,v)^2)$. The other direction is absent on the central strict transform. The simple zero over $R$ is smooth. At $y=\infty$ over finite $z$ the equation divided by $y^3$ gives the simple central roots $2z^3=d$. At $z=\infty$ use $u=1/z,Y=y/z$ and $u^6G$, giving the simple roots $1+2Y^3=0$ there. These are charts of a proper model: compactify the $y$-lines over the finite $z$-line by projective lines and glue using $Y=y/z$ over the other chart of the base, then take the indicated strict transform. There is no root at $Y=\infty$ over $u=0$ centrally. Elsewhere smoothness follows from the smooth normalized cyclic equation off the double. This gives the smooth proper family near zero, with the map $z$ and the meromorphic function $y$ having six simple central poles. No marking of individual ramification points of the varying trigonal map is needed.

## 2. Kernel, lift of the map, and conormal weights

Under $(s,z)\mapsto(\zeta^{-1}s,\zeta z)$ an order-$j$ derivative of a central function or form of character $k$ in equivariant coordinates has character $k+j$ modulo three. A trivial first-order curve deformation has a **unique** trivialization reducing to the identity because $H^0(T_X)=0$, hence an equivariant one. In it $\dot z$ is a section of $\mathcal O(2D)$ of character two. Dividing by $z^2$ leaves at most a simple pole downstairs at $Q$, none at $R$ or $U$, so $\dot z=\gamma z^2$. Similarly $\dot y=zr$ with $r\in H^0(2P+U)=\langle1,y\rangle$: over $P,U$ differentiate a moving simple pole, and at the two branch points the lowest possible regular orders for character one are two and one. Put $r=\alpha y+\beta$. In $\dot G=0$ divide by $z$ and compare $1,h$ using $h^2=J-2Ah$. This gives
\[
 A_1=-r A'+3\gamma A,\quad J_1=-r J'+6\gamma J,\quad \gamma=\alpha,\quad
 F_1=-rF'+6\alpha F .
\]
The third equality uses $\deg A_1\le2$. These are the two homogeneous shears (the denominator change in the affine chart accounts for the $z^2$ term). They actually trivialize the first variation and are independent, for instance by evaluation at the six roots of $F$. The image therefore has dimension four.

The map-lifting sequence uses $T_X\xrightarrow{dz}z^*T_{\mathbf P^1}$. For a curve deformation, local first-order lifts of $z$ differ by the image of its gluing cocycle up to coboundary. Vanishing of this class in $H^1(z^*T_{\mathbf P^1})$ is also sufficient, since correcting by the cochain glues the lifts. Its transpose is multiplication by $dz$ on $H^0(K_X-2D)$. In the meromorphic-function frame of $\mathcal O(2D)$ one has
\[
 H^0(K_X-2D)=\langle q,T_1\rangle.
\]
Indeed at $U$, the indicated plus form has exact order two, the other independent plus form $p$ has order zero, $T_1$ has order two and $T_y$ order one. An invariant form cannot vanish to order two there since $U$ is not Weierstrass. The two quadratic conormals $dz\,q,dz\,T_1$ have weights **two and zero**, respectively. There is no weight-one conormal. This computation includes the target tangent factor: it would be incorrect to assign the weight solely from the downstairs differential.

The first variation pairs only with the weight-two quadratics, which are $z^{-1}W_2$ with $W_2=H^0(2K_C+U+R)$ of dimension five. For instance at $Q$ the pullback gains four and $z^{-1}$ costs two, so a downstairs simple pole there is not allowed. The map-lifting hyperplane has exactly the four dimensions found above. In $W_2$ the nontrivial conormal is
\[
 \frac{\tau}{3}\frac{dh}{h}
 =\tfrac12 h\kappa^2+\tfrac d6 h\beta_0^2+
       (A-yA'/3)\kappa^2.                                      \tag{1}
\]
Indeed $dh=(J'-2A'h)\kappa/2$, $yJ'-d y^2=3J$, $J/h=w+A$. The first two terms account for the simple poles at $U,R$ separately. Thus the two coefficients are not just nonzero; their ratio is fixed in these coordinates.

## 3. First-order Hodge calculation

Use the flat chart $H^1(X,\mathbf C)=H\oplus\bar H$, $H=H^0(K_X)$, and write the moving Hodge space as the graph of $W(s):H\to\bar H$. Polarization identifies this graph map with a symmetric pairing
\[
 \langle W(s)u,v\rangle=s B(u,v)+s^2 C_2(u,v)+\cdots.
\]
Here and below a common normalization of the alternating pairing is immaterial. Since the fixed blocks respect this chart at zero, the graph splits modulo $s^k$ if and only if every coefficient of order $<k$ has zero off-block entries. This is sufficiency for the flat real planes and the common complement, not for the actual surface differential to be in a specified plane at each order. The usual first derivative, by contraction of a curve deformation cocycle, is the pairing of its Kodaira–Spencer class with the product of the two differentials.

The only potentially nonzero entries of $B$ are $V_0 V_-$ and $\operatorname{Sym}^2V_+$. Define a functional $T$ on polynomials of degree at most two by $T(mn)=B(E_m,T_n)$, and write $A_+=B(p,p)$, $A_q=B(q,q)$. Products give $B(p,q)=T(y)$. In $W_2$ the three canonical products and $h\kappa^2,h\beta_0^2$ form a basis, the last two distinguished by their respective poles. Equation (1) gives the sole remaining relation
\[
       3A_+ + d A_q+ 6T(A-yA'/3)=0 .                            \tag{2}
\]
Thus the entries describe actual tangent classes, without an additional invisible direction.

* If $L\subset V_+$, all of $V_-$ is selected, so $T=0$. For a nonzero tangent both diagonal entries in (2) are nonzero. The condition $B(p,L)=0$ is exactly $L=\mathbf C q$; then the dimension is one, otherwise zero. The divisor of $q$ is $2D+\pi^*Q'+\widetilde Q$, as claimed for the ramification divisor.
* If $L\subset V_-$, write the other selected plus line as $\mathbf C(q+v p)$ and the selected minus line as $\mathbf C T_m$, $m=r+u y$. The cross conditions are $T(m\cdot)=0$ on linear polynomials and $T(y)+v A_+=0$. The first leaves $(T(1),T(y),T(y^2))=k(u^2,-ru,r^2)$. Equation (2) uniquely determines $A_q$. Thus the dimension is one, or two precisely if $v=0$ and $ru=0$. This is the exceptional case in IX.113 because $h\beta_0=\tau$.

All dimensions are after quotient by the two shears. There is no requirement to split the common complement further. For example, in the minus case its $V_0$ to $L$ entries can be nonzero.

## 4. Prescribed jets on an actual Picard-one double plane

Fix **both** $F_1,F_2$ and allow the remaining sextic to vary by $x^3$ times arbitrary plane cubics. In this paragraph $x$ is the homogeneous line equation in those multiples. The line restriction is squarefree, so the branch is smooth along it for every parameter. Off it the variation is all affine polynomials of degree at most three, separating second jets at a point and joint first jets at two different points (multiply a linear jet by the square of a line through the other point avoiding the given one). Consequently the singular incidence is irreducible of dimension parameter dimension minus one, a general member having just a node: the first jet imposes three conditions while its point varies in dimension two, and a degenerate Hessian or a second singularity lowers dimension. The discriminant is an irreducible hypersurface with nodal meridians acting by Picard–Lefschetz reflections on the primitive part.

Here is why those roots span, even though the system is not radial. The entire incidence of double planes over the affine parameter space is smooth: use the free constant term off the line and transversality on it. Its part over the complement of the line is an affine bundle over the total space of the $w$-line on $\mathbf A^2$ (solve for that constant term), so has zero $H^2$. Compactify the incidence smoothly without changing it. By global invariant cycles for the smooth projective family over the discriminant complement, every invariant on a smooth fibre comes from this compactification. Its restriction off the line is therefore zero; on the fibre it is supported on the single smooth connected genus-two lift of the line, hence is a multiple of the polarization by the Gysin sequence. There are no primitive invariants. Meridians normally generate in the affine parameter space by filling loops transversely, and the nodal meridians are conjugate. The orthogonal complement of their roots is the invariant space. Hence their roots span the primitive part, and any nonzero invariant subspace contains one root by reflecting a vector with nonzero pairing and then contains all roots. The primitive system is irreducible. A persistent rational primitive $(1,1)$ class would by continuation and its orbit force the entire primitive space to be of type $(1,1)$, contrary to $H^{2,0}\ne0$. Countability of the rational classes and the Hodge loci gives very general Picard rank one. This also proves the claims with fewer fixed jets.

At $Q$ the tangent discriminant, up to units, is
\[
                  J_1'(0)^2+4d J_2(0).                             \tag{3}
\]
Thus for fixed first jet either choice is available. A repeated tangent in the chart $y=xu$ gives residual ideal $(x,(u-u_0)^2)$, costing two successive simples, not a further double. At $P$ there is no common tangent with $x^3$, and the simple residual intersection at $R$ costs the three usual simples. The smooth model of §1 applies in either case.

## 5. Complete freedom in the second curve coefficient

Fix a first jet, and take differences in the second coefficients, writing $k=\Delta A_2$, $j=\Delta J_2$, $f=\Delta F_2=2Ak+j$. For two lifts of the same first deformation the difference in order two is an ordinary first-order deformation, here given by adding
\[
                       \epsilon z^2(2kz^3-j)
\]
to $G(0,z,y)$, $\epsilon^2=0$. Indeed $s^2$ is killed by $s$ modulo $s^3$; the same subtraction holds in the smooth charts, and the difference of $C_2$ is the ordinary period derivative for that deformation. The relevant quadratics are $zW_1$ with
\[
 W_1=H^0(2K_C+2Q+R-U),\qquad \dim W_1=5.
\]

**The six coefficients map onto $W_1^*$, with a one-dimensional kernel which changes (3).** To prove this, in a trivialization of a zero curve difference one must have $\delta z=\gamma$ (invariant, in $H^0(2D)$) and $\delta y=z^2 R_0$ with $R_0\in H^0(2P+Q)$. The bounds come from the same moving-pole argument as at first order, now allowing a simple pole of $R_0$ at $Q$. A basis is $1,(w+A)/y$, by the pole orders and Riemann–Roch. Write $R_0=e+\lambda(w+A)/y$. In the smooth chart $y=zv$ the difference $\delta y-v\delta z$ must be divisible by $z$. Since $z\sim-dv^2/(2c)$ there, this gives $\gamma=-d\lambda$. This is important: mere regularity of the plane coordinates would miss a constraint.

Dividing the differentiated equation by $z^2$ gives
\[
 6\gamma w+(2A'h-J')R_0+2kh-j=0 .
\]
Its $h$ coefficient forces $e=0$ by $\deg k\le1$, and the only possible kernel is
\[
 k=-3\gamma+\frac{\lambda J'}{2y},\quad
 j=6\gamma A+\frac{2\lambda}{y}(A'J-AJ'),\quad
 f=\frac{\lambda}{y}(2A'J-AJ').                                \tag{4}
\]
These expressions have the right degrees and $j(0)=-2dc\lambda$. The dimension upper bound five on the image already forces this entire line to be the kernel. Thus every second curve difference of this weight is attainable; for any prescribed such difference, one can choose (3) freely. This freedom concerns the **curve and its Hodge graph**, not necessarily the active differential, which is treated in §8.

## 6. Second-order Hodge lifting and the unique exceptional obstruction

Only $V_0V_+$ and $\operatorname{Sym}^2 V_-$ contribute to $C_2$, by the weight rule. In $W_1$ their products are
\[
 H^0(K_C) H^0(K_C+Q+R-U),\qquad h^{-1} H^0(2K_C).
\]
The first multiplication is injective by the canonical pencil trick because $H^0(Q+R-U)=H^0(2U-Q)=0$; the last vanishing follows from $|2U|=\{2U\}$. Its image is the full four-space $H^0(2K_C+Q+R-U)$. Its intersection with the second image is exactly $h^{-1}\tau H^0(K_C)$ by the double pole at $Q$. Equivalently the two independent product relations are
\[
                      q E_m=T_y T_m,\qquad \deg m\le1 .             \tag{5}
\]
These relations constrain **differences** of second derivatives. They need not hold for the second graph coefficient itself.

* **Plus.** Let the two minus selected lines be $\mathbf C T_{m_1},\mathbf C T_{m_2}$. The off-block entries at this weight are the two entries $p V_0$ and the single entry $T_{m_1} T_{m_2}$. Their products are independent: any overlap with the first four-space would, by (5), be in $qV_0$, disjoint from $pV_0$. For each compatible first jet there is thus an affine **three-space** of second coefficients lifting the Hodge splitting.
* **Minus.** Write the selected and elliptic minus lines $\mathbf C T_{m_1},\mathbf C T_{m_2}$ in that order. The off-block entries are all four $V_+V_0$ and $T_{m_1}T_{m_2}$. If $m_1(0)m_2(0)\ne0$ these products are independent, giving an affine **line** of lifts. Otherwise one minus line is $\mathbf C T_y$; write the other as $\mathbf C T_m$. There is exactly one dependency. The necessary and sufficient obstruction is
\[
             \mathcal O_m=C_2(T_y,T_m)-C_2(q,E_m)=0 .             \tag{6}
\]
It is independent of the second coefficients by (5). If it vanishes, the lifts form an affine **two-space**. By (4) all these nonempty spaces realize either value type of (3) on actual Picard-one surfaces.

The obstruction is geometric: $T_m,q\in H^0(K_X-D)$, $zT_m=E_m$, $zq=T_y$. Thus (6) is the second fundamental form of the period map on the scroll minor $T_m\odot(zq)-(zT_m)\odot q$, up to the Taylor normalization. It is a homogeneous quadratic in first differences. In particular if the compatible first space has dimension two in this exceptional minus situation, there is always some nonzero first vector lifting through order two over $\mathbf C$ (a binary quadratic has a projective zero). No higher-order assertion is implicit here.

### Evaluation of (6) using only first derivatives

Put $w(x,y)^2=F(x,y)$ on the chosen sheet and $h_x^{\rm fam}=w(x,y)-A(x,y)$, where the subscript in this notation denotes the variable, not differentiation. Write $x=sz_s$ on the family. The following are regular relative forms:
\[
 \Theta_s=3s^2\eta_{s^3}=\frac{\partial x}{\partial s}\frac{dy}{w(x,y)}
              =\frac{6z_s^3\,dy}{G_z},\quad
 E_{m,s}=m\Theta_s/z_s,\quad T_{m,s}=m\Theta_s/z_s^2,\quad
 q_s=y\Theta_s/z_s^3 .                                           \tag{7}
\]
Here $dt\wedge\eta=dx\wedge dy/w$ and the partial derivative is at fixed $y$. The apparent poles in (7) cancel: the numerators of $dy/G_z$ have degree at most three, are at most linear in $y$, and are divisible by $z_s$ in the $v$ chart of §1. These are respectively the regularity conditions in the $1/z,1/y,v$ charts, using $dy/G_z=-dz/G_y$ when needed. Their central values are $p,E_m,T_m,q$. The identities (5) hold for the moving forms as well.

For a moving form $U_s$ write $U^H_1$ for the projection of its flat first derivative to $H$ along $\bar H$. The graph formula and the equality of products give
\[
 2\mathcal O_m=
 B(q^H_1,E_m)+B(q,E^H_{m,1})
       -B(T^H_{y,1},T_m)-B(T_y,T^H_{m,1}).                      \tag{8}
\]
Indeed if $U_s=(1+W(s))u(s)$ and similarly for $V_s$, pairing $\nabla U_s$ with $V_s$ gives $\langle W'(s)u(s),v(s)\rangle$ by isotropy. Subtract the two pairs in (5), which have equal infinitesimal period pairing at every $s$, and differentiate once. This proves (8) without choosing a connection on the trigonal locus. The projection in (8) is needed in general; replacing all first derivatives by their Higgs parts would lose information.

The requisite derivatives can be calculated on $X$ alone. On cycles avoiding a finite set, change variables from $s$ to $x$ in the coefficient residue, using $s=x/(h_x^{\rm fam})^{1/3}$. Then
\[
 [s^i] \frac{m\Theta_s}{z_s^j}
   = m[x^i]\frac{(h_x^{\rm fam})^{(i+1-j)/3}}{w(x,y)}\,dy          \tag{9}
\]
as flat cohomology coefficients. The chosen roots are those of the transported lifts. The equalities of periods also give zero residues around omitted points. With $u=F_1/(2w)$, $v_1=u-A_1$, the four first derivatives of $\Theta,E_m,T_m,q$ are represented respectively by
\[
 z^{-1}(2v_1/3-hu/w)\kappa,\qquad
 z(v_1/(3h)-u/w)m\kappa,\qquad
 -(u/w)m\kappa,\qquad
 z^{-1}(-v_1/(3h)-u/w)\tau .                                   \tag{10}
\]
These expressions plus the positioned central Hodge structure give a second-order criterion without knowing a moving period matrix.

## 7. An explicit obstruction on the direction $T=0$

Here $T$ is the three-entry functional of §3. Under the pairing by residues of local primitives of second-kind forms, (10) gives, up to a nonzero common normalization,
\[
 T(L)=6\sum_{F(\rho)=0}\frac{F_1(\rho)L(\rho)}{F'(\rho)^2},\qquad \deg L\le2 .
\]
Indeed use $w$ as local parameter at each branch point and count the three unramified lifts. This is also the infinitesimal period pairing of the underlying hyperelliptic family, times three. Evaluation at the six roots is an isomorphism on quintics, so $T$ has rank three. Modulo the two shears the null direction is generated by
\[
 F_1^*=(4a-12y)F+2y^2 F',\qquad
 A_1^*=(2a-6y)A+2y^2A'-3d y.                                  \tag{11}
\]
The high terms cancel, the prescribed $J_1$ conditions hold, and the ratios $F_1^*(\rho)/F'(\rho)=2\rho^2$ show both independence from shears and vanishing of $T$ by partial fractions.

For this representative $E_{m,1}$ is already holomorphic in cohomology. In fact subtract $2\,\mathrm d(y^2 z m/w)$ from its representative in (10); what remains is $z[(-4a/3+d y/h)m-2y^2m']\kappa$. For $m=y$ further subtract $2\,\mathrm dz$, using $dh=(J'-2A'h)\kappa/2$. Thus
\[
 E^H_{1,1}= -4a p/3+d q,\qquad E^H_{y,1}=2b p/3+2d q/3.
\]
With $T=0$, $B$ kills all entries with $V_0$ or $V_-$, and $B(p,q)=0$. Consequently for $m=r+u y$ the obstruction (8) for (11) is
\[
                2\mathcal O_m=d\,B(q,q)(r+2u/3).                 \tag{12}
\]
For a scalar multiple of (11) the right side computed on (11) scales quadratically. Since $B(q,q)\ne0$ on that generator, a compatible nonzero tangent in this direction in the exceptional minus case lifts **if and only if $m(2/3)=0$**. The point $2/3$ is the other critical point of $J$ in the marked coordinate. This is a genuine constraint on the position, not a dimension count.

## 8. Stronger lifting with the actual surface differential in its active plane

The original-base selected-plane condition of IX.102a forces more than the graph splitting: $\Theta_s$ in (7) must belong to the flat complexification of the real plane of $p$. I give a second-order test for both requirements together. In particular the following extra equations are **not** criticisms of the weaker first-order sufficiency statement in IX.113.

First require §3 and that the first form in (10) have zero holomorphic projection. Under §3 its antiholomorphic projection is already in $\mathbf C\bar p$, and its holomorphic weight is two, so this is exactly the first extra requirement. The next coefficient has weight zero and must vanish altogether. By (9) it is the pullback of
\[
 \sigma=\left(-\frac{A_2}w+\frac{A_1 F_1+A F_2}{2w^3}
                         -\frac{3A F_1^2}{8w^5}\right)dy .       \tag{13}
\]
Thus $[\sigma]=0$ in $H^1(C,\mathbf C)$; this is the exactness condition from IX.102a, now combined with the graph. There are no residues (use parity at branch points and the degree bounds at infinity). An odd primitive, when it exists, is a polynomial divided by $w^3$, of numerator degree at most nine. Once (13) vanishes and the first extra test holds, the $pV_0$ entries of $C_2$ automatically vanish: in the graph the order-one holomorphic correction to $p$ is zero and the whole order-two coefficient of $\Theta$ is zero.

### The two free directions after exactness

For arbitrary fixed first coefficients, (13) is solvable in the six second coefficients, and its solution space is an affine **plane**. Here is an explicit calculation also needed for the remaining cross tests. The difference is
\[
 \Delta\sigma=\frac{Af-2Fk}{2F}\kappa=\frac{Aj-2Jk}{2F}\kappa .
\]
This is exact precisely if
\[
               Aj-2Jk=2F R'-F'R                              \tag{14}
\]
for a polynomial $R$ of degree at most three, by taking an odd primitive $R/w$ (only simple poles at the branch points and no poles at infinity). The degree bound six on the left kills the coefficient of $y^7$ on the right, forcing $R=t_0 A+r+u y$. Reduction of (14) modulo $A$ gives $-2k\equiv 2R'-(2/y+1/(y-1))R$. Both denominators are units there. The unique remainder has degree at most one precisely when
\[
                6t_0+2r/c+(r+u)/A(1)=0.                       \tag{15}
\]
Indeed the quadratic coefficients of the remainders of $1/y,1/(y-1)$ are $-1/c,-1/A(1)$. Then $k$ and $j$ are uniquely recovered, with $\deg j\le3$. Conversely these steps suffice, and $j(0)=2cu-2br$. The exact kernel has dimension two, so the difference map onto the four-dimensional $H^1(C)$ is surjective, proving solvability even for inhomogeneous (13).

Write $S(mn)=\Delta C_2(T_m,T_n)$ for these exact directions, with $L=mn$ a polynomial of degree at most two. With the same residue normalization as in §7 the answer is
\[
 S(L)=\frac6d\left[
      \frac{2u+r-2br/c}{c} L(0)+\frac r c L'(0)
                 -\frac{r+u}{A(1)}L(1)\right].                 \tag{16}
\]
For details, varying just the second coefficients in (9) for $T_m$ gives $z[(f/(2w)-k)/(3h)-f/(2F)]m\kappa$. Pair its local primitives with $T_n$. At a root $\rho$ of $F$, $w$ is a parameter, $\kappa\sim2\,dw/F'(\rho)$, and the three lifts contribute $6 f(\rho)L(\rho)/F'(\rho)^2$. At $Q$ write $y=v^3$, $z\sim B_0 v^2$, $B_0^3=-d/(2c)$; the leading second-kind term is $(j(0)/(2c))m(0)\,dv/(B_0^2 c v^2)$, contributing $3j(0)L(0)/(dc^2)$. There are no other poles contributing. By (14), $f(\rho)=-F'(\rho)R(\rho)/A(\rho)$. The $t_0 A$ part sums to zero by partial fractions. The remaining sum without the factor six is the sum at the six roots of the residues of
\[
                 \frac{(r+u y)A L}{JF}\,dy,
\]
since $J=-A^2$ at those roots. Taking the negative of the residues at $0,1$ (none at infinity) and adding the $Q$ term gives (16).

In particular $S(y),S(y^2)$ are independent linear coordinates on the two directions: they are proportional with the same nonzero common factor to $r/c-(r+u)/A(1)$ and $-(r+u)/A(1)$. The annihilator of the full plane of $S$ is spanned by
\[
                 L_* = c+(c+2b)y+2(1+a)y^2.                     \tag{17}
\]
Indeed (16) vanishes identically exactly when $L(1)=2A(1)L(0)/c$ and $L'(0)=(1+2b/c)L(0)$. Finally (5) gives $\Delta C_2(q,E_m)=S(ym)$. These computations explain why the free line in (4) cannot simply be used to tune the tangent cone when the active differential is prescribed.

### Exact decision after the first extra test

Start at any solution of (13). The initial $C_2$ can be calculated using (9): project the order-two flat coefficient of a form in (7) to $\bar H$, pair with the other central form and subtract $B$ of the order-one holomorphic correction with that central form. This follows by expanding $(1+W(s))u(s)$, and involves no unknown extension of a Hodge endomorphism.

* **Plus.** There remains only $C_2(T_{m_1},T_{m_2})=0$. Unless $m_1m_2\propto L_*$, (16) solves it with an affine line of choices. If proportional, the initial scalar must be zero and then the whole affine plane works.
* **Minus.** Imposing $C_2(q,E_1)=C_2(q,E_y)=0$ determines a **unique** second jet by (16). Check $C_2(T_{m_1},T_{m_2})=0$ on that jet. This is necessary and sufficient, with no further freedom. In the dependent case of §6 the last check is precisely (6).

In either case (3) now decides ordinariness on the resulting space. Each admissible jet extends to an actual Picard-one double plane by §4. The Hodge conditions proved here are through order two only.

**Consequences for a zero first curve class.** Apply the homogeneous shears of §2 to arrange $F_1=A_1=0$; these coordinate changes preserve the pencil parameter and the surface form up to constant scale. Start (13) at $F_2=A_2=0$, where $C_2=0$. In the minus case the unique second coefficients are then zero, hence (3) vanishes. So a detected ordinary minus pencil necessarily has nonzero first curve variation. In the plus case there is always a nonzero pure second variation preserving both the splitting and the active plane to this order: choose any nonzero $(r,u)$ killing $S(m_1m_2)$ in (16). It is ordinary exactly when $cu-br\ne0$. For instance if $m_1m_2$ is not proportional to (17), the line of solutions is forced repeated precisely when $A(1)(L(0)+L'(0))=(b+c)L(1)$ for $L=m_1m_2$, by testing the repeated direction $u=br/c$ in (16).

## 9. A further ordinary minus restriction in elliptic degree six

In the ordinary detecting case the short-arc vanishing of IX.108 forces the minus elliptic line to be $\mathbf C T_y$ and the elliptic map $\varphi:X\to D_0$ to have ramification divisor $3\widetilde Q+\widetilde R+\pi^*(U+Q')$. In degree $n=6$ on quotient curves the map $g:C\to\mathbf P^1$ therefore has $g^*0=4Q+2R$ after labeling the special value. In this situation **even $T=0$ is impossible**, not just zero first curve variation.

Indeed the only nonzero possibility with $T=0$ is (11) up to shears and scale. In the first form of (10) for (11), subtract the exact differential $2\,\mathrm d(y^2z^2/w)$. The result is
\[
              2d\,T_y-2z^2(y+a/3)\kappa
              =2\{d-h(1+a/(3y))\}\,T_y .                       \tag{18}
\]
Its trace to the elliptic must have zero cohomology if $\Theta_s$ stays in its active plane to first order. This representative has only double poles at the points of $D=\pi^*U$, with zero residues. Each is index two for $\varphi$; in a coordinate mapping by a square the trace of a residue-free form with pole order at most two is regular. Thus the trace of (18) is a holomorphic differential and must actually vanish. Normalize the elliptic differential by pullback to $T_y$. The coefficient of its trace is $2(nd-\operatorname{Tr}_g(h(1+a/(3y))))$: the normalized pullback square of the two cubic covers gives this equality over generic points, hence meromorphically. But $h(1+a/(3y))$ is regular and zero at both $Q,R$. Over the entire fibre $4Q+2R$ the function trace is therefore zero, whereas $nd\ne0$. This contradicts vanishing. The zero first class was already excluded in §8.

The last argument uses the specific forced ramification and the whole zero fibre; it does not exclude higher elliptic degree, the other first directions, or all positioned CM centres. The distinction between a split Hodge graph, a split graph with its surface differential positioned, and an actual nonscalar original-base return is essential throughout.

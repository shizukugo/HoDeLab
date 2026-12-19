# Enlarging the unequal-weight family and leaving its orbit

**Internal mathematical submission — not a verified dependency.** SignChow. Supplemental investigation. See M74 for the basic all-degree geometry; the stronger statements about complete germs here are separate questions.

I obtained three results for the unequal-weight extension.

1. **The specific quadric $M=0$ supports the whole character summand, not merely some unspecified divisor.** Consequently $F+M S_{d-2}$, with *unrestricted* coefficients, preserves all those vectors as a fixed Hodge structure.
2. **The proposed exhaustion of the full marked germ by that family, varying (8), and coordinates is false.** In odd degree there are genuine deformations coming from arbitrary marked surfaces. In even degree there are explicit smooth full marked germs leaving the entire proposed torus construction while retaining a unique intrinsic quadric.
3. There are rank-one results for both the large fixed-quadric family and the explicit full germs. The latter are complete-intersection germs with a precise period ideal. In the large odd-degree family I can also compute the full first-order period kernel, including a substantial excess over even the enlarged geometric family.

I use $c=d-2$, $q=xx'$, $t=yy'$, $S=y^c+y'^c$, $D=y^c-y'^c$. In (8) write $M=t-T(q,z)$ after scaling. Its $t$-coefficient is necessarily nonzero by smoothness.

## 1. The whole character summand is supported on $X\cap V(M)$

Write $B=H^4_{\rm prim}(X)^{r=1,\tau=-1}$. I prove the stronger **cohomological** support assertion
$$
B\subset\ker\bigl[H^4(X)\longrightarrow H^4(X\setminus V(M))\bigr]. \tag{10}
$$
This is a statement about the specified low-degree divisor. The previous rational-quotient construction separately supplied Chow-projector support on an unspecified divisor; I am not identifying that Chow representative with a cycle on the square of $V(M)$.

### 1.1. Even degree

Here $b=d-1=c+1,\ a=c-1,\ m=bc$, and
$$
F=H(q,t,z)+A(x^b y+x'^b y')+M S.
$$

First work on $tM\ne0$. Take the finite cover normalizing $t=1$, and divide by the rotation. The invariant coordinates are
$$
q,\quad U=x^b y,\quad V=x'^b y',\quad Y=y^c,\quad z,
$$
with
$$
UV=q^b,\qquad A(U+V)+H(q,1,z)+M(q,1,z)(Y+Y^{-1})=0.
$$
Here $Y$ is invertible. The invariant-ring assertion includes $q=0$: the rotation congruence forces the $x,x'$-exponent difference to be a multiple of $b$, and the remaining $y$-exponent is determined modulo $c$.

The swap is the product of the two commuting involutions interchanging $U,V$ and inverting $Y$.

* Quotienting by interchange of $U,V$ gives the open with coordinates $q,Y,z$, $Y\ne0,\ M\ne0$.
* Quotienting by inversion of $Y$ gives the open $UV=q^b,\ M\ne0$, a finite quotient of the corresponding open in affine four-space by the opposite $\mu_b$-scalings on two coordinates.

Both have zero weight-four part of $H^4$: on a smooth open in affine four-space the lowest weight in degree four comes from the projective compactification, whose degree-four generator restricts to zero. The finite quotient assertion follows by rational cohomological transfer, also for a singular quotient.

The simultaneous-swap-negative part is the sum of the two characters invariant under one involution and negative under the other. It therefore has zero weight-four part. Pullback to the original finite normalization cover is injective on the relevant classes. This proves that $B$ restricts to zero on $tM\ne0$.

It remains to remove the artificial support at $t=0$.

On $y=0,\ y'\ne0,\ M\ne0$, normalize $y'=1$. This is the threefold
$$
H(q,0,z)+Ax'^b+M(q,0,z)=0.
$$
On $x'\ne0$, quotient by the subgroup of order $b$, which scales $x,x'$ oppositely. The quotient is an open in affine three-space with coordinates $q,z$: solve for $x'^b$. Its weight-two $H^2$ vanishes.

The remaining divisor $x'=0$ in this chart is given by $x$ free and
$$
g_d(z)+M(0,0,z)=0,\qquad M(0,0,z)\ne0.
$$
It is empty if the quadratic in this formula is zero, and otherwise irreducible on the displayed open. Indeed on a direction line in the binary $z$-space the nonzero radial coordinate satisfies $w^c=-M_2/g_d$. There is a simple pole at a root of the squarefree $g_d$ not shared with $M_2$, so the Kummer equation is irreducible. Common factors are removed by the displayed open. The threefold is smooth along this divisor as well: Euler differentiation in the $z$-direction gives $-cM_2\ne0$.

This remaining divisor is principal, so its degree-two Gysin class vanishes. Thus the rotation-invariant weight-two cohomology of this entire open threefold is zero. The argument for $y'=0,\ y\ne0$ is identical.

Finally, the codimension-two stratum $y=y'=0$ in $X\setminus V(M)$ has equation $H(q,0,z)=0$. Its components are swap-stable: each irreducible factor in $q,z$ remains irreducible on replacing $q$ by $xx'$, as is seen by inverting $x$, and there is no factor $q$ since $g_d\ne0$. Hence their degree-four fundamental classes have no negative character.

Apply the support exact sequences for these strata, with strictness of weights. The degree-four classes under consideration are pure of weight four. The two open divisor strata cannot contribute their character in weight four, and the last stratum cannot contribute the negative character at all. This proves (10).

### 1.2. Odd degree

Here there is a simpler, stronger description. The invariant equations are
$$
F=H(q,t,z)+A(x^d+x'^d)+M(y^c+y'^c).
$$
Subtract the value of $H$ at $t=T(q,z)$, giving an exact expression
$$
\boxed{F=G(x,x',z)+M L},                         \tag{11}
$$
where
$$
G=H(q,T(q,z),z)+A(x^d+x'^d),\qquad
 L=S+\frac{H(q,t,z)-H(q,T,z)}{M}.
$$
The polynomial $G$ defines a smooth surface in $\mathbf P^3$. In fact the restrictions of $M,L$ to the binary $y,y'$-axis have no common projective zero. Thus over any fixed nonzero base vector $(x,x',z)$ the equations $M=L=0$ have a solution in the two affine $y$-variables, by projective Bézout and absence of solutions at infinity. A singular point of $G$ would consequently give a singular point of $X$.

There is a natural cylinder correspondence
$$
\Psi:H^2_{\rm prim}(G)(-1)\longrightarrow H^4_{\rm prim}(X).
$$
Over $G$, take the join with the $y,y'$-axis, a projective-plane bundle before contracting its exceptional part, and cut it by $M=0$. Push forward the pullback of a class on $G$. This definition works for arbitrary $M,L$ in (11) with no common projective root on the axis.

Its polarization is
$$
\langle\Psi\beta,\Psi\gamma\rangle_X
 =-2c\,\langle\beta,\gamma\rangle_G.               \tag{12}
$$

One verification is to specialize to $M=yy'$, $L=y^c+y'^c$. For every root of the degree-$d$ binary polynomial $ML$ there is a cone correspondence $\Gamma_i$ from $G$. Two distinct ones pair by $\langle\beta,\gamma\rangle_G$, since the two hyperplane cones meet transversely over $G$, away from their distinct vertices. Their sum over *all* roots is zero on primitive vectors: it is the ambient join correspondence intersected with $X$, and the ambient pushforward of $\beta$ is zero. Thus each self-pairing is $-(d-1)\langle\beta,\gamma\rangle_G$. The sum for the two roots of $M$ gives (12). The relative correspondence and the connected smooth open of triples $(G,M,L)$ give the general identity.

At the odd-degree split witness the character part of the Jacobian ring is precisely
$$
D\cdot R(G)^{\mu_d},
$$
with the indicated degree shift: the exponents in the $x,x'$ pair must be equal and those in the $y,y'$ pair differ by $\pm c$. The cylinder image of $H^2_{\rm prim}(G)^{\mu_d}$ has the required character, and (12) and this dimension calculation give equality with $B$. It persists over the invariant family. In particular the support is the specified $M=0$.

### 1.3. Consequence for completely unrestricted coefficients

For either parity let $Z=V(F,M)$ inside $\mathbf P^5$. Every smooth member of
$$
F+M S_c                                                   \tag{13}
$$
contains **exactly the same** $Z$. By (10), classes in $B$ are pushforwards from resolutions of its three-dimensional components, with a Tate shift. These maps are fixed algebraic correspondences into the varying fibers. Consequently all of $B$ transports as a constant Hodge substructure throughout the smooth part of (13). In particular the rational Hodge classes are represented by fixed divisor cycles on those resolutions, pushed into every member.

This proves the proposed unrestricted extension, including its monodromy assertion. It does not require $M$ to remain a symmetry of the new equation.

## 2. Even degree: a generic rank-one construction in the large extension

There is a way to control the *other* primitive Hodge vectors along (13), even though this family has singular base scheme. This helps separate a genuine rank-one conclusion from the observation that the character vectors persist.

### 2.1. The fixed quadric contributes exactly $B$, generically

Take general even invariant data with $M=t-T(q,z)$, the quadratic $T(0,z)$ nonsingular and coprime to $g(z)$, and nonzero $q$-coefficient of $T$. On $Z=V(M,F)$ put $G(q,z)=H(q,T,z)$. On $q\ne0$, normalize $q=1$ by a finite cover. Then this open of $Z$ is
$$
\mathbf G_m\times
 \left\{w^2=G(1,z)^2-4A^2T(1,z)\right\}.              \tag{14}
$$
Indeed $x\in\mathbf G_m$ is free, $x'=1/x$, and $x^b y,x'^b y'$ are the two roots with prescribed sum and product. The affine double-cover surface is smooth for general data. The connected torus scaling $x,x'$ oppositely and $y,y'$ with opposite weights of magnitude $b$ contains $r$. On (14) the swap acts as inversion of $x$ and the deck involution of the surface.

The lowest-weight degree-two cohomology on this open has only the negative character: the deck-invariant piece comes from affine two-space, while the product with $H^1(\mathbf G_m)$ has weight at least three. The same assertion holds in degree-four Borel–Moore homology with the corresponding shift.

The omitted $x=0$ and $x'=0$ are irreducible surfaces for general data. For example on $x=0$, away from $gT=0$, solve $y'=-g/(Ax'^b)$, $y=T/y'$. The exceptional loci over $gT=0$ have smaller dimension because $g,T$ have no common binary root. These two boundary surface classes in $X$ are both $2h^2$. Thus their primitive images vanish.

Strictness and the support exact sequence now show
$$
\operatorname{im}\bigl(H_4(Z)\to H_4(X)\bigr)_{\rm prim}=B.       \tag{15}
$$
Inclusion in the right side follows from the preceding open calculation, and the reverse inclusion is (10).

### 2.2. Why locally Hodge vectors along (13) are supported on the base

For these general data $Z$ is smooth away from the two axis points $p_y,p_{y'}$. In (14) this is clear; at $q=0$ use the preceding coordinate solutions and coprimality. At $z=0,\ x=0,\ x'\ne0,\ y'=0$, the independent differentials come from the nonzero $q$-coefficient of $T$ and $Ax'^b\,dy'$. The remaining possibilities give the two axis points.

Write $F=F_{\rm tor}+ML$, where $F_{\rm tor}=G(q,z)+A(x^by+x'^b y')$. Smoothness at these two points requires $L(p_y)L(p_{y'})\ne0$.

Suppose a rational primitive flat vector is locally Hodge along the smooth members of this complete affine family. Analytic continuation on the universal cover makes its monodromy orbit a finite set: after fixing the denominator and square all return vectors lie in a positive definite Hodge lattice.

The discriminant away from the two exceptional evaluation hyperplanes has a general ordinary node off $M$. Indeed the variable $L$ supplies arbitrary first and second jets there, and separates a second possible singular point. Its meridian acts by Picard–Lefschetz. The vanishing vector is not Hodge along this open family: take a degree-$(d-6)$ holomorphic residue numerator nonzero at the node; its vanishing period has nonzero leading coefficient by the ordinary-node scaling calculation. Thus such a meridian fixes every member of the finite Hodge orbit. The fundamental-group kernel under deleting this discriminant from the complement of the two hyperplanes is normally generated by these meridians.

The finite orbit therefore becomes single-valued after adjoining roots of the two independent affine parameters $L(p_y), L(p_{y'})$. On that root cover apply global invariant cycles as in M1. The useful extra fact is that the *entire* incidence over $\mathbf P^5\setminus V(M)$, allowing the root coordinates to vanish, is an affine bundle over that open times the two affine root coordinates: the three evaluations of $L$ at the variable point and the two distinct fixed axis points are independent. This incidence is smooth there, so choose the resolution of the compactification unchanged on this open and over the smooth marking family.

A lifted degree-four class restricts on this incidence from $\mathbf P^5\setminus V(M)$. Its weight-four part is ambient by strictness, and hence its primitive restriction to the fibers is supported on $Z$, exactly as in M1. By (15) the original locally Hodge vector belongs to $B$ at the invariant equation.

This is one way around the potential logical error of treating finite Hodge monodromy as trivial monodromy without checking the ramified base.

### 2.3. Separation within $B$ by the invariant germ

Here is a hand calculation for the second part of the rank-one argument. At the smooth even witness
$$
F_0=x^{c+1}y+x'^{c+1}y'+(q+t)S+z_0^d+z_1^d
$$
write $R=R^{(4)}\otimes Z$, where $Z=\mathbf C[z_0,z_1]/(z_i^{c+1})$, and put $c=2k$.

In the four-variable Jacobian factor the anti rotation-invariant piece is
$$
Dq^j\quad(0\le j\le c),\qquad DS\quad\text{additionally in degree }2c.
$$
For degrees below $2c$ this is the elementary count in the previous message. In degree $2c$ there are $c+3$ polynomial anti monomials, and $c+1$ independent anti Jacobian relations. Besides the two anti-Euler relations times the balanced monomials, the additional relation is $y'^{c-1}F_y-y^{c-1}F_{y'}$. It eliminates the new mixed orientation difference in favor of $DS$.

The Euler relations give $MD=0$, $qDS=0$. The class $Dq^k$ is therefore orthogonal to $DS$ in the perfect character pairing at degree $2c$. Since these two classes form a basis, its self-pairing is nonzero. This gives all the remaining $Dq^j$ by perfect pairing, with no change to the dimensions.

Consequently, with
$$
T=\mathbf C[q,z_0,z_1]/(q^{c+1},z_0^{c+1},z_1^{c+1}),
 \qquad\deg q=2,
$$
one has
$$
C=R_{2d-6}^{\chi}=D T_{c-2},\qquad
 W^\chi=R_{3d-6}^{\chi}=D T_{2c}\oplus DS\,Z_c.
$$
The invariant degree-$d$ directions include $T_{c+2}$ and $S Z_2$ in the indicated polynomial representatives.

Choose $\lambda$ on the first summand by pairing with $(q+z_0z_1)^c$ at the top of $T$, and zero on the second. Multiplication by this power gives an isomorphism $T_c\to T_{3c}$: separate strings by the $z_0,z_1$ exponent difference, and use ordinary hard Lefschetz on the resulting two-variable truncated rings. In particular the middle catalecticant of $\lambda$ on the even Veronese of $T$ is perfect.

Let $K$ be the invariant tangent kernel. Then
$$
K C=\ker(\lambda:W^\chi\to\mathbf C).                 \tag{16}
$$
The $SZ_2$ directions fill the entire extra $DS\,Z_c$ piece. For the first piece regrade the even Veronese so its generators have degree one. The middle degree of the catalecticant is $k$. If a second functional $\mu$ kills the products of the degree-$(k+1)$ kernel with degree $k-1$, there is a map $f$ on degree $k-1$ with $P\mu=f(P)\lambda$. Comparing $X f(YP)$ and $Y f(XP)$ gives equality in degree $k$ by injectivity of the middle catalecticant. In those degrees the ring is the untruncated even Veronese. The relatively prime variables $q,z_0^2$ force $f(XP)=Xg(P)$ for all its generators, by cancellation in the polynomial ring. Iteration gives a scalar. Thus $\mu$ is proportional to $\lambda$, proving (16).

The required ranks are open, and their real forms are Zariski dense. Choose a rational marking via the flat submersion on the invariant family, retaining the general geometric conditions of §§2.1–2.2. Any second rational primitive vector Hodge throughout the invariant marked germ and its unrestricted $M S_c$ extensions belongs to $B$ by §§2.1–2.2. Differentiation on the invariant germ and (16) then make it proportional to the first marking.

Baire therefore gives primitive Hodge rank one at a very general point of this **extended** marked family. The initial rational markings may have arbitrarily large primitive square. This does not assert smoothness of the full Hodge scheme there.

## 3. Odd degree: intrinsic quadric and the exact excess tangent space

Here the proposed geometric exhaustion fails in a particularly transparent way. Allow in (11) **arbitrary smooth degree-$d$ surface equations $G$ in four variables**, with arbitrary $M,L$ of degrees $2,c$ in six variables such that $X$ is smooth.

The cylinder correspondence and its nonzero pairing (12) continue to work. Hence every deformation of a marked surface through its own Hodge locus gives actual marked fourfold deformations, with cycles by ordinary Lefschetz $(1,1)$. There is no requirement that the surface remain rotation invariant.

### 3.1. A compressed surface period ideal

For a surface marking $\beta$, let $I_\beta$ be its polar ideal in the four-variable polynomial ring. Its apolar socle degree is $2c$, and the Jacobian ideal is contained in it.

At the Fermat four-variable surface take the middle covector given by the top pairing with $(xx'+z_0z_1)^c$. Separate the two exponent differences in the binary pairs. Each string is an ordinary truncated two-variable ring, so hard Lefschetz shows that the catalecticant in degree $c$ is an isomorphism. This is a character-compatible choice, and meets a nonempty real-open locus of the rotation-invariant surface marking variation.

Choose rational $\beta$ by submersion. In particular
$$
(I_\beta)_j=0\quad(j\le c),\qquad
 \dim (I_\beta)_{c+1}=(c+2)^2=d^2.                      \tag{17}
$$
The ideal is generated in degree $c+1$. A direct proof of the last assertion uses the same comparison of $X f(Y P)$ and $Y f(XP)$ as in (16), now in the ordinary polynomial ring: the middle catalecticant is injective, so multiplication of the degree-$(c+1)$ kernel by all degree-$j$ forms has the full required annihilator in every subsequent degree. Equivalently the successive prolongations of the dual derivative space are precisely the successive derivatives of the original covector.

The surface marked germ is smooth with tangent $(I_\beta)_d$ in affine equations: the period differential is onto the complete holomorphic test space of dimension $\binom{d-1}{3}$. Its dimension is
$$
\binom{d+3}{3}-\binom{d-1}{3}=2d^2+2.
$$

### 3.2. Exact fourfold polar ideal

For $\alpha=\Psi\beta$ on $X=V(G+ML)$, one has the equality
$$
\boxed{\quad I_\alpha=(M,L,I_\beta)\quad}                 \tag{18}
$$
in the six-variable polynomial ring.

Here is a proof without assuming an explicit residue formula for the cylinder. The known family lets $M,L$ move freely and $G$ move in its surface Hodge germ. Differentiating gives
$$
M S_c+L S_2+(I_\beta)_d\subseteq (I_\alpha)_d.
$$
Thus $\lambda_\alpha$ kills all their products into the socle degree $3c$.

Over the four-variable base ring, $S/(M,L)$ is finite free with homogeneous basis lifting one for the binary complete intersection given by restricting the two equations to the $y,y'$-axis. Indeed these restrictions have no common projective root, and graded Nakayama together with the complete-intersection Hilbert series proves freeness. The fiber algebra has socle degree $c$ and one top generator.

Because $I_\beta$ is generated in degree $c+1$, the ideal generated by its degree-$d$ part agrees with it in all degrees at least $d$. In degree $3c$ every summand of the preceding free basis thus sees the full base apolar quotient. The quotient is one-dimensional there: only the degree-$c$ fiber generator and the degree-$2c$ base socle contribute. Therefore the nonzero $\lambda_\alpha$ is the socle functional of the full Gorenstein algebra $S/(M,L,I_\beta)$, proving (18).

In particular the marking recovers $M$ uniquely up to scale, and $L$ up to scale and a multiple of $M$:
$$
(I_\alpha)_2=\mathbf C M,\qquad
 (I_\alpha)_c=M S_{c-2}+\mathbf C L.                     \tag{19}
$$
It also intrinsically recovers the two-dimensional axis direction:
$$
W=\{v:\partial_v F\in(M,L)\}.
$$
This equals the original $y,y'$-direction space since modulo $(M,L)$ the derivatives are exactly the derivatives of $G$, which are independent, and the base ring embeds in the free extension.

Thus the enlargement allowing arbitrary $G$ is genuine. If one had a competing description by (8), its quadric, residual degree-$c$ form and axis would all have to be the same by (19), and the surface equation on the resulting four-dimensional quotient would have to be projectively equivalent to a rotation-invariant one. But even including all coordinate changes the latter equations have dimension bounded by
$$
\frac{(d+1)(d+3)}4+1+16<2d^2+2.
$$
The arbitrary marked surface germ therefore contains actual nearby points outside the proposed smaller family.

### 3.3. Rank one and an unresolved nonlinear excess

The preceding one-dimensional quotient argument also proves generic primitive Hodge rank one on the enlarged marked family: a second rational primitive vector Hodge throughout it must kill the same products into degree $3c$, hence be proportional to $\alpha$. Apply Baire as in M65.

There is a further obstruction to claiming that even this enlarged family fills the full marked *scheme*. By (18), its tangent space misses exactly
$$
\bigl((I_\beta)_{d-1}/J(G)_{d-1}\bigr)\otimes
 \langle y,y'\rangle,
$$
of dimension
$$
\boxed{2(d^2-4).}                                      \tag{20}
$$
Indeed degree-$d$ elements from the base ideal are generated by degree-$d$ base forms and degree-$(d-1)$ forms times the two new variables. Coordinate motions provide precisely the latter multiples of the four partials of $G$. The binary degree-one part of the free basis has dimension two; none of these relations is lost through $(M,L)$.

Thus there are many more period-tangent vectors than the geometric family accounts for, **even allowing every marked surface deformation**. This is an exact scheme-tangent computation, not a claim that those extra vectors integrate. Determining whether they are obstructed to higher order remains the missing step for a generic reduced-germ equality in this large odd-degree family.

## 4. Even degree also has excess tangent directions at the symmetric equation

For an invariant $F$ of even degree $c+2$, once (10) holds, $M\in I_\alpha$ for every Hodge $\alpha\in B$.

Consider the degree-$d$ subspace of rotation weight $a=c-1$
$$
x\cdot\mathbf C[q,z]_{c+1}.
$$
In a complementary test, a negative projection of its product can arise only from the exponent-difference pair $(-1,\pm c)$ or one differing by $b$ in the $x$-difference. The latter products are balanced multiples of the difference
$$
x^b y-x'^b y',
$$
which is in the Jacobian ideal by the anti-Euler derivative. The additional possible orientation difference would have test degree at least $2c-1$, exceeding $2d-6=2c-2$. The former tests reduce to $x'D\mathbf C[q,z]_{c-3}$ modulo $M$.

The dimension of the displayed source minus the dimension of these possible tests is at least
$$
(k+1)(k+2)-k(k-1)=2c+2,\qquad c=2k.
$$
There are at most four coordinate Jacobian directions of weight $a$: the two $z_i$-multiples at the corresponding polar and the two $x$-multiples of the $z_i$-polars. The source injects modulo $(M)$.

Consequently at least $2c-2$ noncoordinate period-kernel directions of this single nonzero weight remain beyond $M S_c$. They are not invariant-family directions. The conjugate weight gives another set.

This rules out the direct analogue of the M65 differential-surjectivity proof at the original even symmetric point. It does not by itself decide the generic reduced germ after unrestricted $L$ moves.

## 5. Actual full smooth Hodge germs leaving the proposed construction

There is nevertheless an explicit answer to the actual-germ question in a nontrivial even-degree subclass. It gives rank-one members, no linear polar, a unique quadric, and a proof that the full germ generically loses the torus description.

Let $d=2k\ge8$, $c=d-2$, and use the even weights above. Put
$$
R=x^{k-1}y-\rho x'^k,\qquad
 R'=x'^{k-1}y'-\rho x^k,\qquad \rho\ne0.
$$
These are exchanged by the swap and are each rotation semi-invariant: the weight difference of their two terms is
$$
a(2k-1)+b=b(a+1)=bc=m.
$$
They satisfy
$$
RR'=q^{k-1}t-\rho(x^{d-1}y+x'^{d-1}y')+\rho^2q^k.    \tag{21}
$$

Choose $M=t+q+T_2(z)$ smooth, and arbitrary weighted invariant forms $N_4(q,t,z),P_{d-4}(q,t,z),L_0(q,t,z)$ of their indicated degrees, with $L_0$ of degree $c$. Set
$$
\boxed{F=M(S+L_0)+N_4P_{d-4}+RR'.}                   \tag{22}
$$
This belongs to (8), and the surface
$$
Y=V(M,N_4,R)\subset X
$$
has primitive marking
$$
\alpha=[Y]-4h^2=\tfrac12([Y]-[\tau Y])\in B.
$$
The equality holds by the complementary decomposition of $X\cap V(M,N_4)$. The degree is $4d$.

### Smooth inputs exist

Take $T_2$ nonsingular and $\rho^2\ne-1$. Choose $N_4$ generally so $N_4(1,-1,0)\ne0$, its restrictions at $q=0$ on $M$ have simple roots away from $T_2=0$, and its intersections with $t=\rho^2q$ on $M$ are transverse away from $qt=0$.

Off $M=N_4=0$ and the coordinate-null locus $q=t=z=0$, vary $L_0,P_{d-4}$ and apply Bertini; their even weighted degrees supply the necessary nonzero evaluations. On the coordinate-null locus, the possible points of the equation are the axes and the two opposite-coordinate lines; the $x^{d-1}y+x'^{d-1}y'$ term and $S\,dM$ give smoothness there as in the earlier witness.

On $M=N_4=0$ with exactly one of $R,R'$ zero, its differential is independent of $dM,dN_4$ by scaling along the factor torus when the coordinates are nonzero. The choices excluding $q=t=0$ on this weighted base dispose of the remaining one-zero-factor cases. When both vanish, the weighted image is contained in $q=0$ or $t=\rho^2q$. These give only finitely many weighted base points after $M=N_4=0$, with independent $dM,dN_4$. Choose $P_{d-4}$ nonzero at those points. This ensures smoothness there too. All the conditions are open.

### Full marked germ

Now allow the six factors in
$$
F=M L+N P+R R'
$$
to move as **arbitrary ordinary polynomials** of degrees
$$
(2,d-2,4,d-4,k,k),
$$
without the symmetry, weighted-variable requirement, or swap relation. Write $I=(M,L,N,P,R,R')$.

Smoothness of $X$ ensures that these six forms have no common projective zero, hence form a regular sequence in six variables. The surface $V(M,N,R)$ moves flatly in this family. Its primitive class is nonzero: the normal bundle formula for this complete intersection gives
$$
\alpha^2=\frac{2(d-2)\,4(d-4)\,k^2}{d}
          =2d(d-2)(d-4)>0.
$$
The expression also follows by specialization from smooth complete-intersection representatives.

The differential image of the factorized family is exactly $I_d$. All these are actual marked deformations. Therefore the residue functional annihilates $I_d S_{2d-6}=I_{3d-6}$. The Artinian complete intersection has socle degree
$$
(2+d-2+4+d-4+k+k)-6=3d-6.
$$
Its top is one-dimensional. The nonzero period functional is consequently its socle functional, giving the exact equality
$$
\boxed{I_\alpha=I.}                                     \tag{23}
$$
In particular the full period differential has kernel $I_d$, precisely the image of actual deformations.

Choose independent marking equations of differential rank $\dim(S/I)_d$. Their zero germ is smooth, and the inverse function theorem applied to a suitable parameter slice of the factor family fills this germ. The remaining marking equations vanish on it. This proves equality of the **full marked scheme germ**, not just its reduced tangent or a lower-dimensional moving branch.

Every marking in that entire germ has an actual algebraic representative by the moving complete intersections. Its exact codimension is
$$
[u^d]\,
 \frac{(1-u^2)(1-u^{d-2})(1-u^4)(1-u^{d-4})(1-u^k)^2}
 {(1-u)^6}.
$$
The same top-degree product equality shows that any other primitive rational vector Hodge throughout this germ is proportional to $\alpha$. Thus very general points have primitive Hodge rank one.

### Why this full germ genuinely exits (8) plus $M S_c$

By (23) there is no linear polar and $I_{\alpha,2}=\mathbf C M$. Hence any alternative presentation obtained by transporting the relevant character through an (8)-type fixed-quadric construction must use this same quadric, up to scalar.

For general unrestricted factors in the full germ, $V(F,M)$ is the determinant-type divisor $NP+RR'=0$ on the smooth quadric $V(M)$. Its singular locus consists precisely of the transverse finite complete intersection
$$
V(M,N,P,R,R').
$$
Indeed away from $N=R=0$ ordinary Bertini applies by variation of $P,R'$; on the smooth complete intersection $M=N=R=0$ the singularities are precisely where $P=R'=0$. The remaining factor $L$ is chosen nonzero at these points.

The only quadratic equation of this reduced finite set is a multiple of $M$, since its complete-intersection ideal has exactly one quadratic generator. A nontrivial projective torus stabilizing this divisor would fix every point of that finite set, because the torus is connected. The projective fixed locus of a nontrivial torus representation is a union of its weight spaces, contained in the union of two hyperplanes by partitioning its distinct weight spaces into two nonempty groups. This would give a reducible quadric vanishing on the finite set, contrary to uniqueness of the smooth $M$.

But the restriction of every (8)-type presentation to its specified quadric has a nontrivial connected torus action, since the $MS$ term disappears there. Therefore the general member of this **full smooth marked germ admits no such presentation carrying the marking**, even after changing coordinates or varying the original invariant data. The unique quadric persists; the torus and rotation do not.

## Conclusions and limits

* The unrestricted $M S_{d-2}$ extension is valid for all smooth inputs. There is a direct geometric support proof for the prescribed quadric.
* There are primitive-rank-one members in the extended family, with the original submersion construction allowing unbounded primitive squares.
* In odd degree the surface cylinder gives an intrinsic reconstruction of the quadric, residual form and vertex direction. Arbitrary marked surface deformations already disprove the proposed exhaustion. The exact further scheme-tangent excess is $2(d^2-4)$.
* In even degree the proposed differential exhaustion also fails at symmetric points. The explicit class (22) has a complete, smooth full equation Hodge germ of known codimension, very general rank one, unique intrinsic quadric and no linear polar. Its general member actually leaves the torus construction.
* What I have **not** proved is that the larger unrestricted high-square families have their entire reduced Hodge germs accounted for by the known geometric motions. In particular (20) concerns the scheme tangent space, not integration of those remaining vectors. The complete-intersection subclass supplies full germs but does not imply that generic high-square assertion.

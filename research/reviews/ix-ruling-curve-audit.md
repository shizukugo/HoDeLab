# IX.106a · Audit of the two-curve chart; double-sextic charts and mixed products across rational types

All surfaces and curves are over $\mathbf C$. Algebraic maps and projectors mean actions of rational algebraic correspondences on rational cohomology. No Chow-idempotence assertion is needed.

**Verdict on `ix-ruling-adjoint`, §§2–4.** The construction works for $n=7,9,11$, including the sign of the braid trace, the rotated pullback, the full flat summand at Picard jumps, and the *ordered* descent. Below are details making the linear lifts and the common marking explicit. The projected period is nonzero in both conjugate coefficient components; its two different deck eigenvalues are essential. I use an analytic **open** product, not an assertion that a single inverse-period chart is analytically dense. Its union of rational norm-one translates covers the bidisk.

**Further conclusions.** The calculation also gives the following statements.

* All ten types of [rStation 165 v1, Table 1](https://rstation.ai/problems/hodge_conjecture/papers/165/v1) have the ordered two-curve chart and hence the surface return. There is also a chart with $E=\mathbf Q(\sqrt2,\sqrt5)$, $B$ ramified at the three inactive real places and the unique dyadic prime, of norm **four**. Its very general K3 has transcendental rank 16 and endomorphism field $E$.
* For a **fixed** $E$ in the table below, take *any* finite list of projective K3s, allowing all the indicated $B$ over that $E$ together. Require a self-adjoint $E$-action on the actual $T$ by Hodge maps, active place as marked, and an $E$-isometric embedding of its trace-dual cup space into the indicated four-space $M=B$, $q(x,x)=-2b\operatorname{nrd}(x)$, $b\in E^{\times,+}$. The rational Hodge conjecture holds on all their mixed powers. In particular one can mix the two $\mathbf Q(\sqrt3)$ types and, separately, **all three** $\mathbf Q(\sqrt5)$ types without a condition on common CM labels. For the latter use order-ten rather than order-three/four/six curve covers. This works because the three presentations can be given the *same marked coefficient field* $\mathbf Q(\zeta_5)$ with the same inactive Hodge character. A concrete mixed-cycle proof is in §6. This does not assert a general theorem for products across **different** real fields.
* There is a limited extension to primitive summands of elliptic surfaces with $p_g=2$ (§7); it does not transfer to K3s by Buskin alone.

The Dickson identity and elliptic models belong to [van Geemen–Schütt, §§4–5](https://arxiv.org/pdf/2310.05196#page=11); compare also their §3.19 for the biquadratic field in an abstract lattice construction. For the quotient, rotation, rank bound and original census compare the preprints [65, §2](https://rstation.ai/problems/hodge_conjecture/papers/65/v1), [106, Theorem 1, §6](https://rstation.ai/problems/hodge_conjecture/papers/106/v1), [111, §§3, 5–6](https://rstation.ai/problems/hodge_conjecture/papers/111/v1). The mixed argument below uses the half-slot method of [165, §§4–6](https://rstation.ai/problems/hodge_conjecture/papers/165/v1), not its theorems as black boxes. The order-ten targets below are genus-two rather than the genus-one targets in the census. No priority claim is intended.

## 1. Curve characters, including the coefficient idempotent

Use $k,n,j$ from the following table. Write $E_n=\mathbf Q(\zeta_n)^+$, $\theta=2\cos(2\pi/n)$, $\xi=\zeta_k^j$, $g=\xi+\xi^{-1}$, $E=\mathbf Q(\theta,g)$, $L=E(\xi)$. The displayed values specify the active embedding, up to simultaneous relabelling. A twist uses $p=q^2$. The last column lists the **rational primes below** the finite ramification, not residue-field orders. In every listed case the relevant place over that prime is unique.

| $k$ | $j$ | $n$ | target | $E$ | $L$ | finite |
|---:|---:|---:|---|---|---|---|
|6|1|7,9,11|elliptic|$E_n$|$E(\sqrt{-3})$|none|
|6|1|8|elliptic|$\mathbf Q(\sqrt2)$|$E(\sqrt{-3})$|2|
|6|1|12|elliptic|$\mathbf Q(\sqrt3)$|$E(i)$|2|
|4|1|12|elliptic twist|$\mathbf Q(\sqrt3)$|$E(i)$|3|
|6|1|16|elliptic twist|$E_{16}$|$E(\sqrt{-3})$|2|
|10|3|5|double sextic|$\mathbf Q(\sqrt5)$|$\mathbf Q(\zeta_5)$|2|
|10|3|6|double sextic|$\mathbf Q(\sqrt5)$|$\mathbf Q(\zeta_5)$|3|
|10|3|10|double sextic twist|$\mathbf Q(\sqrt5)$|$\mathbf Q(\zeta_5)$|5|
|10|3|8|double sextic twist|$\mathbf Q(\sqrt2,\sqrt5)$|$E(\zeta_5)$|2|

Use the smooth models of $C_t:v^k=x^n+tx^{-n}-(1+t)$, $t\notin\{0,1,\infty\}$, with $R,D,J$ given by $x\mapsto\zeta_n x$, $v\mapsto\zeta_k v$, $x\mapsto a_t/x$ respectively, $a_t^n=t$. The root cover is needed for $J$, not for $R,D$. The cover of the $x$-line is connected by the simple zeros. Taking the smooth projective normalizations gives a smooth family: locally at zeros and the two poles the exponent is constant, and after extracting roots of units the normalization is the ordinary monomial parametrization. On $H^1$ use the primitive-order $R^*,D^*$ idempotents and $(1+J^*)/2$. Inversion stabilizes the rotation idempotent. The commuting operators $R^*+(R^{-1})^*$ and $D^*$ then give an action of $E_n\otimes_{\mathbf Q}\mathbf Q(\zeta_k)$.

**For order ten there is a necessary extra projection.** Use the factor of this étale algebra given by sending the two generators to $\theta,\xi^{-1}$ in $L$. That is, also apply the central idempotent for this field quotient. This is not an idempotent for a single complex embedding. It is rational, fixed by the adjoint (conjugation on the second field), and commutes with the other projectors. It matters when $n=5,10$: the real parts of the fields then overlap. In the original three cases nothing extra is needed. Let $p_t$ denote the whole projector and $P_t$ its image. All its operators are algebraic, since cyclic idempotents are rational group-algebra elements, the field idempotent is a rational polynomial in the indicated operators, and the degree-one curve projector uses a point. The restriction of cup $\psi_t$ is nondegenerate by self-adjointness.

For $1\le l<k$ write $e_{m,l}=x^{m-1}dx/v^l$. Its holomorphy criterion is $|km|<nl$. Indeed at zero and infinity the two orders are $(nl\pm km)/\gcd(n,k)-1$; at the simple branch zeros the order of $dx/v^l$ is $k-1-l$, less than the multiplicity $k$ of a pole pulled up from the $x$-line. Any rational coefficient of this character must therefore be a Laurent polynomial, and the extreme terms test the two ends. The invariant part comes from a projective line. Also $J^*e_{m,l}=-a_t^m e_{-m,l}$, $R^*e_{m,l}=\zeta_n^m e_{m,l}$, $D^*e_{m,l}=\zeta_k^{-l} e_{m,l}$. In the reciprocal-plus part use positive $m$ only.

At an embedding of $E$ write its two real coordinates as $2\cos(2\pi c/n),2\cos(2\pi a/k)$ with $0<c<n/2$, $0<a<k/2$ primitive. The holomorphic multiplicities for $l=a,k-a$ are $(1,1)$ if $c/n<a/k$ and $(0,2)$ if $c/n>a/k$: the possible indices are $m=c,n-c$. No equality occurs. In the table the first case occurs **only** at the active embedding. For $k=6$ the test is $c<n/6$; for $n=16$ the integer 2 is not primitive. For $(4,12)$ it is $c<3$ with $c=1,5$. For $k=10$ the active choice has $a=3$, and the other real conjugate has $a=1$. For $n=5,6$ only $c=1$ passes with $a=3$; for $n=10$ the conjugate pairs are $(c,a)=(1,3),(3,1)$; for $n=8$ they are all four choices in $\{1,3\}^2$, and only $(1,3)$ passes. Thus $\dim_L P_t=2$. In the $k=10$, $E=\mathbf Q(\sqrt5)$ rows the inactive holomorphic character is always $D^*=\zeta_{10}$ (the choice $l=9$). At $E=\mathbf Q(\sqrt3)$ identify the coefficient $i$ by $D^*$ for $k=4$ and by $-(2D^*-1)/\theta$ for $k=6,n=12$. At the inactive place $\theta=-\sqrt3$, so both give $+i$ on the pure holomorphic component. No agreement of the *names* of the two active embeddings of $L$ is required: each has a holomorphic line.

Take $\delta=\xi-\xi^{-1}$ or its negative. Trace duality gives
\[
 \psi_t(av,w)=\operatorname{Tr}_{L/\mathbf Q}(a\delta h_t(v,w)),\quad a\in L,
\]
with $h_t$ Hermitian, linear in the first variable. Explicitly $\delta h_t(v,w)=\sum e_s\psi_t(e_s^\vee v,w)$ for any trace-dual bases. The adjoint and alternating identities prove the Hermitian relation. The sign test for the polarized $H^1$ gives signature $(1,1)$ at the active place and definiteness elsewhere. The composite of $T\mapsto\operatorname{tr}(T)1-T=\operatorname{adj}(T)$ and the $h_t$-adjoint is a semilinear algebra involution on $\operatorname{End}_L P_t$ (the anti-involutions commute by the trace formula). Its fixed algebra $Q_t$ is quaternionic over $E$, with $Q_t^1=\mathrm{SU}(h_t)$; after extension to $L$ this is the full matrix algebra.

## 2. Braid signs without a hypergeometric normalization

Take the joint character $(R^*,D^*)=(\zeta_n,\xi^{-1})$ before the reciprocal projection. With $z=x^n$ the two covers are $x^n=z$, $v^k=(z-1)(z-t)/z$. The latter has full inertia at 1, hence is independent of the former even when $(k,n)>1$. At $0,1,t,\infty$ the deck characters of positive inertia are
\[
 \zeta_n\xi,\quad \xi^{-1},\quad \xi^{-1},\quad \zeta_n^{-1}\xi.
\]
For the coefficient local system one may get the simultaneous inverses instead. All are nontrivial; filling the punctures changes no such $H^1$ because a boundary orbit contributes only characters trivial on its inertia. The circle separating $t$ and one other point from the remaining two has nontrivial multiplier in all three cases. Its local-system cohomology vanishes. Cutting gives two one-dimensional pants cohomologies by Euler characteristic. Projection by $(1+J^*)/2$ identifies this joint character isomorphically with the active $L$-component after root base change: $J^*$ exchanges the two distinct opposite rotation characters.

Here are **linear** lifts, using pullback of the terminal geometric transport and positive local loops. Move a little disk containing the colliding pair by a full turn in local coordinates, tapering to the identity on a collar. The terminal lift on each pants region is a deck transformation. On the inside use a test point $z$ rotating with $t$; on the outside use a fixed one. This computes both scalars, not just their ratio.

| collision | inside action on $(x,v)$, as multipliers | outside | spectrum on the character |
|---|---|---|---|
|$0$|$(\zeta_n,1)$|$(1,1)$|$1,\zeta_n$|
|$1$|$(1,\zeta_k^2)$|$(1,1)$|$1,\xi^{-2}$|
|$\infty$|$(\zeta_n^{-1},\zeta_k^{-1})$|$(1,\zeta_k^{-1})$|$\xi,\xi\zeta_n^{-1}$|

For example near infinity $z,t$ move clockwise on large circles. Inside, $(z-t)/z$ is constant and $z-1$ winds negatively once; outside, $z-t$ winds negatively once. At 0 the rotating factors $z-t,z$ cancel, and at 1 the two numerator factors both wind positively. Using the inverse transport convention inverts all spectra. The based loops can be taken with product one; reversal of multiplication under pullback does not affect the product trace or spectrum of the two finite matrices.

Call the finite matrices $A_0,G_1$ and choose $A=\zeta_n^{-1/2}A_0$, $G=\xi G_1$, $H=AGA^{-1}$. Then
\[
 \operatorname{tr} A=c_*=2\cos(\pi/n),\qquad \operatorname{tr}G=g,
 \qquad \operatorname{tr}(AG)=c_*.
\]
The last equality uses the inverse infinity spectrum, not an independent sign choice. With inverse transport use the inverse normalizing scalars. Both the loop at 1 and its conjugate by that at 0 close on $a_t^n=t$. Their actual operators there are $L$-linear and unitary. Multiplication by $\xi$ is available over $L$ (it is the inverse deck scalar in the chosen embedding), and its norm is one. Thus $G,H\in Q_t^1(E)$ by checking determinant one at the faithful embedding. No rational lift of $A$ is asserted. The compact-place exclusion in the original note is also correct for $7,9,11$: $2+2\cos(4\pi/n)>4/3$ follows already from $4\pi/7<3\pi/5$ and $2\cos(3\pi/5)=(1-\sqrt5)/2>-2/3$.

For $T_0=\operatorname{tr}(GH)$, the two-by-two trace identity gives
\[
 T_0=g^2-\operatorname{tr}[G,A]=2-(2-g)(2+\theta).
\]
Here $[G,A]$ is the group commutator. For $I=2G-g$, $J_0=IH-HI$ one has
\[
 I^2=g^2-4,\quad IJ_0=-J_0I,\quad
 J_0^2=(2T_0-g^2)^2-(g^2-4)^2=4(2-g)^2(2+\theta)(\theta-g).
\]
Indeed $J_0=I(2H-g)-(2T_0-g^2)1$. Both squares are nonzero. The resulting unital map from the abstract quaternion algebra is injective by simplicity, hence an isomorphism by dimension:
\[
                   Q_t=(g^2-4,(2+\theta)(\theta-g))_E.                 \tag{1}
\]
In particular the two normalized matrices generate the full complex matrix algebra at the active component, and the same holds at its conjugate. A constant holomorphic line on *any* parameter disk would continue on the universal cover to a monodromy-invariant line. This is impossible. The line maps are therefore open, with local inverses after avoiding the isolated critical points.

### Finite places

The signs are fixed by §1. Use [Voight, Main Theorems 14.6.1, 14.7.4 and Proposition 14.6.7](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_14) for classification, parity, the reduced norm and embeddings. Write $y=(2+\theta)(\theta-g)$. Local splitting means that $y$ is a norm from $L/E$; at an unramified nonsplit place this is equivalent to even valuation. The unit assertion includes dyadic places: the finite-field norm is onto and successive lifts on principal units use the surjective residue trace.

* For $k=6$, $g=1$ and $L=E(\sqrt{-3})$. When $n=7,9,11$, $2+\theta$ is a square in $E$ since $n$ is odd, and $\theta-1$ is a unit: the three minimal polynomials in the original note take value $-1$ at 1. There is just one place above 3 (orders modulo sign $3,5$ at conductors 7,11, and total ramification at 9). The even number of ramified real places forces no finite ramification. For $n=8,12$, $y=\sqrt2,1+\sqrt3$ respectively, both of norm $-2$. For $n=16$, $X^4-4X^2+2$ gives $N(2+\theta)=2$, $N(\theta-1)=-1$. In each of these last three cases the dyadic prime has residue field $\mathbf F_2$ and odd valuation of $y$, so is ramified. The prime over 3 is unique (inert, ramified, inert respectively) and parity excludes it.
* For $(4,12)$, $L=E(i)$, $g=0$, $y=3+2\sqrt3$ has norm $-3$. At the prime of norm 3, $-1$ is nonsquare in the residue field. The unique dyadic place is excluded by parity.
* For $k=10$ put $r=(\sqrt5-1)/2$, so $g=-r$, $g^2-4=-(3+r)$ and $L=E(\zeta_5)$. For $n=5,6,10$ the three $y$ are $2(1+r),3(1+r),(3+r)\sqrt5$ with norms $-4,-9,-25$. In $\mathbf Q(\sqrt5)$ the primes 2 and 3 are inert and remain inert in $\mathbf Q(\zeta_5)/E$ (orders four modulo 5 over $\mathbf Q$). Thus the first two cases ramify at 2 and 3 respectively and nowhere else, by parity at the only prime over 5. In the third case 5 is the only possible finite place and parity requires it.
* For $(10,8)$, $y=(2+\sqrt2)(\sqrt2+r)$. The first factor has norm 4 over $\mathbf Q$ from $E=\mathbf Q(\sqrt2,\sqrt5)$, the second norm $N_{\mathbf Q(\sqrt5)/\mathbf Q}(r^2-2)=-1$. The unique dyadic prime has residue field $\mathbf F_4$ (adjoin $\sqrt5$ unramified, $\sqrt2$ ramified); its valuation of $y$ is one. The fifth roots require an unramified quadratic extension of this residue field, so this place ramifies in $Q_t$. The only prime above 5 is unique since $2$ is nonsquare mod 5, and parity excludes it. This proves the table without identifying types by signature alone.

## 3. Actual maps and the two nonzero projections

Set $c_0^2=a_t/a_u$, $d_0^k=(1-t)/(1-u)$, $v_*=u c_0^n$, $\beta=4v_*/((1-t)(1-u))$, $\gamma=-2(1+t)(1+u)/((1-t)(1-u))$. Put $h(q)=\beta D_n(q)+\gamma$, where $D_n(r+r^{-1})=r^n+r^{-n}$. The parameter map is dominant: solve $v_*+v_*^{-1}=(2-\gamma)/\beta$ and then $tu=v_*^2$, $t+u=1+v_*^2-4v_*/\beta$. One can choose compatible roots by taking $c_0^n=v_*/u$ and $a_t=c_0^2a_u$. In particular ordinary generic smoothness conditions on $(\beta,\gamma)$ are available.

On $C_t\times C_u$ set $A=x_1/x_2$, $y=v_1/v_2$, $s=y/d_0$, $q=A/c_0+c_0/A$, $Z=x_2^n$. Directly
\[
 (y^k-A^n)Z^2+((1+t)-(1+u)y^k)Z+uy^k-tA^{-n}=0.
\]
With $w_0=2(y^k-A^n)Z+(1+t)-(1+u)y^k$ and $W=w_0/(1-t)$ the discriminant gives $W^2=s^{2k}+h(q)s^k+1$. Differentiating the curve equations gives
\[
 \frac{dA\wedge dy}{w_0}=-\frac{n\,dx_1\wedge dx_2}{k x_2^2v_1^{k-1}v_2}.
\]
For the sign, the numerator before dividing by $w_0$, apart from the common differential factor, is $-(y^k-A^n)Z+(uy^k-tA^{-n})/Z=-w_0$ by the quadratic.

The targets and relative differential ratios are as follows; relative identities suffice when wedged with $dq$.

* $k=6$: $X=s^2+s^{-2}$, $Y=W/s^3$, $Y^2=X^3-3X+h$, $dX/Y=2(s^4-1)ds/W$.
* $k=4$: $X=s+s^{-1}$, $Y=W/s^2$, $Y^2=X^4-4X^2+2+h$, $dX/Y=(s^2-1)ds/W$. With $x=2(Y+X^2)-4$, $y'=2Xx$, this is $y'^2=x^3+8x^2-4(h-2)x$, $dx/y'=dX/Y$.
* **$k=10$**: $X=s^2+s^{-2}$, $Y=W/s^5$, so
\[
                 Y^2=D_5(X)+h(q),\qquad dX/Y=2(s^6-s^2)ds/W.        \tag{2}
\]
In the twisted elliptic rows set $p=q^2$, $(x',y'')=(q^2x,q^3y')$ on the Weierstrass model, using $(X,Y)$ in the sextic case. Then $a_{2i}'=p^i a_{2i}$ with $D_n(q)=D_{n/2}(p-2)$. The absolute two-form pulls back to twice the previous one. In the twisted order-ten rows set $p=q^2$, $Z'=qY$ to obtain
\[
                Z'^2=p\big(D_5(X)+\beta D_{n/2}(p-2)+\gamma\big),   \tag{3}
\]
and $dp\wedge dX/Z'=2dq\wedge dX/Y$.

For $k=6$ the untwisted coefficients are minimal at finite points by $-3$, at infinity by $\operatorname{ord}_\infty a_6=12-n<6$. In the twist $a_4=-3p^2$, $\deg a_6=3+n/2$; for $n=16$ the order at infinity is 1. For $k=4$ the untwisted $c_4,c_6$ equal $64(16+3(h-2)),-1024(32+9(h-2))$; they have no common finite zero. Twisting multiplies them by $p^2,p^3$, so minimality at zero also holds. The twisted $c_4$ has degree $2+12/2=8$. These are globally minimal with fundamental line $\mathcal O(2)$, hence K3 after minimal resolution, with the displayed regular form; see [Schütt–Shioda, §4.9](https://arxiv.org/html/0907.0298v1#S4.SS9) and [Theorem 6.8](https://arxiv.org/html/0907.0298v1#S6.ThmTheorem8).

For $k=10$, compactify as a double plane. For $n=5$ the branch is the homogenized quintic of (2) plus the line at infinity; the five roots there of $X^5+\beta q^5$ are simple. For $n=6$ it is a sextic smooth at its sole point at infinity $[X:q:T]=[1:0:0]$, by the term $TX^5$. For (3) it is the line $p=0$ plus a quintic. At infinity that quintic is smooth by the simple roots of $X^5+\beta p^5$ for $n=10$; for $n=8$ use the derivative of $\beta Tp^4$ at $[0:1:0]$. It misses the point of the line $p=0$ at infinity. At finite points a singularity of a separated sum requires two critical values to add to zero after the indicated scaling and shift; avoid the finitely many equations in $(\beta,\gamma)$. Also avoid repeated roots on the line $p=0$. Thus on a nonempty open the only branch singularities are transverse nodes. Blow up their intersections in the plane; the disjoint proper branch then has class $-2K$ on a rational surface $Z_0$. The smooth double cover has trivial canonical by adjunction and irregularity zero since the direct image of its structure sheaf is $\mathcal O_{Z_0}\oplus\mathcal O_{Z_0}(K_{Z_0})$. The regular generator is the displayed two-form (on the affine chart this is the residue form; at a node the blowup Jacobian cancels the exceptional factor of the square root). These are projective K3s. In particular the quartic-field family can be written
\[
           Z'^2=p\big(X^5-5X^3+5X+\beta D_4(p-2)+\gamma\big).
\]

Before the factor two for a twist, the exact pullback of $dq\wedge dX/Y$ is
\[
 \frac{\lambda n(t-1)}{k c_0 d_0^j}
 (x_2^{-2}-c_0^2x_1^{-2})
 \left(\frac{d_0^{2j-k}}{v_1^jv_2^{k-j}}-\frac1{v_1^{k-j}v_2^j}\right) dx_1\wedge dx_2,
 \qquad \lambda=\begin{cases}1&k=4,\\2&k=6,10.\end{cases}
\]
It is nonzero (in particular the rational map is dominant). Graph pullback of the regular form agrees with this computation by resolving the graph. Write $A_{t,l}=p_t e_{1,l}$. Then $p_t e_{-1,l}=-a_t^{-1}A_{t,l}$. In the first slot apply $R_t^*$ **before** $p_t$, not afterwards. In each deck character the two rotation terms give
\[
              -\zeta_n/a_u+c_0^2\zeta_n^{-1}/a_t=(\zeta_n^{-1}-\zeta_n)/a_u\ne0.
\]
Without the rotation the answer is zero. Both terms survive the coefficient idempotent of §1, and the resulting period, apart from this nonzero scalar and the differential prefactor, is
\[
 d_0^{2j-k}A_{t,j}\otimes A_{u,k-j}-A_{t,k-j}\otimes A_{u,j}.           \tag{4}
\]
They occupy the two conjugate active components of $N=P_t\otimes_L\overline{P_u}$. Use the conjugate separability projector $\sum e_s\otimes\bar e_s^\vee$ for $L$ to place $N$ inside the rational tensor product. Thus the action and the map to $N$ are rational and algebraic; no complex character was taken as a rational projector.

## 4. The flat summand and descent of the factors

Work on a simply connected product of good disks, with roots, smooth projective models, and graphs spread there. One may resolve over the generic parameter field and shrink the base after a generically finite extension. Take the orthogonal complement $V$ of **persistent** rational divisors in $H^2(S)$, not of the whole Picard space at each point. The divisors contain a positive polarization, so have nondegenerate intersection matrix; the inverse matrix and point projectors give the required projector to $V$ pointwise. This is a flat cohomological projector even without a common choice of divisors. The very general point has $V=T$ by countability of rational tests; there $V$ is simple since a summand with no period is divisorial. All maps just constructed are flat, so the map $i:V\to N$ is injective by (4) first there and then everywhere.

**Two generators in general.** The operators representing $\theta$ and $g$, namely the rotation sum and the deck sum on the first curve, act on (4) by their respective real active scalars. Every nonzero one takes $i(V)$ at the very general point to a simple rational space intersecting $i(V)$ on complexification, hence to itself. A zero scalar generator needs no argument. Thus $E=\mathbf Q(\theta,g)$ acts on $V$ by flat maps. They are algebraic using $(i^ti)^{-1}i^t$ on the projected spaces, with inverse a rational polynomial: both pairings have the primitive weight-two signs, for $V$ by the persistent polarization and for the curve cross term by a product polarization. Restriction to a Hodge subspace is nondegenerate by the positive Hodge metric. Each $E$-operator is cup-self-adjoint on $V$: its adjoint has the same scalar on the period by pairing with its conjugate, and a rational Hodge endomorphism annihilating the period vanishes by simplicity. These identities persist by flatness.

By contrast $D_t^*i(V)$ and $i(V)$ are disjoint: otherwise simplicity at the very general point would make them equal, whereas (4) has *two different* $D_t^*$ eigenvalues. Consequently
\[
 I:V\otimes_E L\longrightarrow N,\qquad v\otimes a\mapsto a i(v)
\]
is injective since $1,D_t^*$ span $L/E$. Projection of (4) to a single active component sweeps an open part of the Segre quadric, by the two independently varying lines of §2. This spans the four-space in the markings, so $\dim_E V\ge4$, proving equality and bijectivity of $I$. In particular for **every** $\sigma:L\hookrightarrow\mathbf C$ above $\rho:E\hookrightarrow\mathbf C$ the restriction of the projected map is an isomorphism
\[
          i_\sigma: V_\rho\simeq P_{t,\sigma}\otimes P_{u,\bar\sigma}.       \tag{5}
\]
This argument avoids an inference of local openness merely from a dimension count. It also gives very general $\operatorname{End}_{\rm Hdg}T=E$: a rational endomorphism Hodge on a disk has an eigenspace containing the active spanning Segre quadric, hence is scalar on the active four-space. The operator commutes with $E$ by conjugacy on every embedding, and in an $E$-basis the scalar property descends by injectivity of the active embedding. Countably many rational tests suffice.

Let $q_V$ be the $E$-form giving cup by trace. Transported via $I$, $q_{V,L}$ is proportional to the determinant: it vanishes on the open Segre set since the period is isotropic for cup and belongs only to the active $E$-block. The sole equation of that quadric in degree two is the determinant, and the proportionality descends from one faithful embedding to $L$. For the Hermitian form $h=h_t\otimes\overline{h_u}$ transported to $V_L$, the restriction to $V\times V$ has two $E$-bilinear coordinates. Each is a flat Hodge pairing after trace, directly by the trace-dual formula of §1 applied twice. In particular the two $q_V$-relative operators are flat $E$-linear Hodge endomorphisms; the same spanning argument makes them scalars. Hermitian symmetry kills the skew coordinate. Nondegeneracy and sesquilinearity give
\[
              h(v,w)=a q_{V,L}(v,\bar w),\qquad a\in E^\times,
\]
where the bar on $V_L$ is descent to $V$.

Therefore on $\operatorname{End}_L V_L$ the descent involution is the composite of the two adjoints. On the first matrix factor the bilinear adjoint is adjugation (the polar form is a product of alternating forms) and the Hermitian adjoint is $\dagger_{h_t}$; on the second they are adjugation and $\dagger_{\overline{h_u}}$. Both factors, *not just their unordered pair*, descend to $Q_t$ and the conjugate copy of $Q_u$. Their mutual-commutant property follows after extending to $L$. This argument does not postulate Hodge endomorphisms by the changing-period spin groups.

Identify $Q_t$ with $B$ by (1). It is division, so $V$ is a free rank-one left module. If $v$ generates it, then $q_V(xv,xv)=q_V(v,v)\operatorname{nrd}(x)$ by the adjugate relation, and $q_V(v,v)$ is negative at all compact places by Hodge index. Choose $a_0\in B^\times$ with $\operatorname{nrd}a_0=q_V(v,v)/(-2b)$ by Hasse–Schilling. The map $xv\mapsto x a_0$ is the desired isometry. The commutant is $B^{\rm op}$ acting on the right, identified with the right group by inverse on norm-one elements. This identification, the generator, and $a_0$ are chosen **once on the product chart in the flat markings**. Thus there is no relative conjugation of the common right factor as the left point varies. After splitting, a linear identification intertwining the two ordered matrix algebras separates the two projective factors: choose bases implementing the two matrix-algebra isomorphisms; the remaining map commutes with both full matrix factors and is scalar. Hence (4) gives coordinates depending separately on $t,u$. Positivity forces the two coordinates into the same half-plane; conjugating the marking by one quaternion of negative active norm exchanges the components if needed.

## 5. Transport and the nonzero contraction

The rational norm-one elements are dense at the active real place: the Cayley chart of trace-zero quaternions covers $g+1$ invertible, a dense open in $\mathrm{SL}_2(\mathbf R)$. An open product of two coordinate disks is enough. For $M_{z_1,w},M_{z_2,w}$ choose independent rational left moves and **one** right move into that product. Matching the periods makes the isometries Hodge; extend over the full rational K3 lattices by Witt and apply [Buskin, Theorem 1.1](https://arxiv.org/pdf/1510.02852#page=2). Divisorial complement projectors allow restriction and inversion. More generally if only $T$ embeds into $M$ as stipulated above, first move its period into the chart; the nondegenerate orthogonal complement in $V$ is pure $(1,1)$, and the embedded $T$ has no rational divisor. Hence it is exactly the new transcendental part. Witt and Buskin again apply. This proves the transport even at special periods, not by specializing a cycle from a generic fibre.

In the two slots of (5) use $\sigma$ and $\bar\sigma$ respectively. The cup on $P_u$ pairs only opposite embeddings and is perfect there. The same right group acts on the two factors, and invariance identifies one with the dual of the other. The contraction is trace, taking value two on the invariant identity and zero on the traceless summand. Opposite choices of $\sigma$ give different output summands; Koszul permutation introduces only a common sign. Unequal $E$-blocks give zero. This verifies the nonzero factor and exact kernel used for the ordered return in the original note. The transpose and polynomial projectors work with these primitive middle-degree signs.

## 6. Mixed products for each real field, including different quaternion algebras

Here is an independent way to carry out the mixed argument. Fix a common row **field** $E$ in the table, with all its indicated quaternion types, and the marked $L$ and inactive character of §1. Each K3 factor transfers as in §5 to its own chart, and its $T$ embeds with algebraic left inverse in $P\otimes_L\overline{P'}$. The field idempotents, the map $i$, the middle-degree retraction, and the projections to $T$ are all algebraic. It suffices to treat tensors of these curve products. In particular one must not impose independent centres merely because two quaternion algebras differ.

### The joint group of the normalized circles

For a curve piece $P$ write $h_P(z)$ for its Hodge circle ($z$ on $H^{1,0}$). Remove the common scalar $c(z)\in(L\otimes\mathbf R)^\times$ which is 1 at the active place, $z$ at each pure holomorphic component and $z^{-1}$ at its conjugate. Then $u_P=c^{-1}h_P$ belongs to $\operatorname{Res}_{E/\mathbf Q}Q_P^1(\mathbf R)$; it is the identity off the active place. On each opposite-embedding product the scalars cancel. Thus the rational Hodge tensors are the invariants of the smallest $\mathbf Q$-algebraic subgroup $G$ of the product of these norm-one groups containing the simultaneous normalized circle. Indeed failure to fix a rational tensor is detected by its rational stabilizer. This group is connected since its identity component is defined over $\mathbf Q$ and contains the circle. It is reductive: the Lie algebra of its unipotent radical would give rational nilpotents in the division matrix factors, impossible. The same minimal-group description holds under each projection, by taking inverse images.

For a single piece the projected group is either the full norm-one group or a torus. In the noncommutative case its derived Lie algebra projects onto every geometric $\mathfrak{sl}_2$: a nonzero semisimple subalgebra there is the whole algebra, and Galois transitivity gives every projection. A semisimple subdirect product of these factors consists of diagonal blocks: a simple ideal surjects onto each factor it meets, and two commuting ideals cannot both surject to one factor. The projected group has no connected centre in this case. No diagonal can tie the active place to an inactive one since the circle has only one nonzero component; conjugacy then forbids any internal diagonal. This proves fullness.

For the torus case choose a nonzero rational Lie element $v$ in $Q_P^0$. Its square is totally negative, by the compact active circle and division at inactive places (the active centralizer of the circle in trace zero is one-dimensional). Thus $K_P=E(v)$ is a CM quadratic field, and the group lies in $\operatorname{Res}_{E/\mathbf Q}K_P^1$ by centralizing $v$. The active cocharacter and its conjugates span all places, giving equality. The commutant in $\operatorname{End}_L P$ is $L\otimes_E K_P$, possibly $L\times L$, acting with its regular rank-one module. This follows after splitting: there are two distinct eigenlines over each embedding of $L$. Two such pieces with $E$-isomorphic $K_P$ are $L$-linearly Hodge isomorphic. Choose the identification of $K_P$ matching the active normalized cocharacter, using its conjugation if necessary. Both active $L$-components then agree by complex conjugation, and all inactive ones by the common scalar. A module identification is therefore Hodge. Its extension by the curve projectors is induced by a divisor on the two curves by Lefschetz $(1,1)$. This argument uses no auxiliary generic K3 to identify $K_P$.

For two full projections a joint diagonal, if present, pairs active with active (the centre projects trivially to these factors), hence like places with like places by Galois equivariance. The resulting Lie isomorphism is $E$-linear and extends to a quaternion isomorphism: on trace-zero elements $xy=\tfrac12\operatorname{trd}(xy)+\tfrac12[x,y]$, and the Killing form is $4\operatorname{trd}(xy)$. Extending to $L$ identifies the two matrix algebras by an $L$-linear change of basis. It intertwines the circle derivatives and therefore the circles, and is a Hodge isomorphism by the common scalar. Again it is a divisor correspondence. In particular full pieces cannot be diagonally tied across different ramification sets. Merge equivalent pieces by these isomorphisms. The semisimple subdirect-product argument gives the full product of the remaining noncommutative factors.

For the torus factors merge equal $K_P$ as above. In a common finite Galois closure let $H$ fix the marked $E$ pointwise. On the active cocharacter lines of the remaining tori $H$ acts by distinct quadratic characters, one for each $K_P/E$. Averaging the simultaneous cocharacter against each character isolates the corresponding line; the full Galois group then supplies all its conjugate places. Thus the projection to the product of the remaining tori is onto. Since the whole semisimple product is already present, this computes the joint group. This independence argument is for a fixed real field, not unrelated fields.

### Actual bridges between different charts

Write $\mathcal A$ for the complex span of rational algebraic cycle classes on products of the curves. It is stable under the field and CM idempotents over $\mathbf C$, since $L$ acts algebraically and the CM commutant consists of Hodge endomorphisms of curve $H^1$, hence divisor correspondences. It is also stable under permutations, products, and contracting curve slots by cup using the diagonal. In statements about half-slots all permutations of odd factors are taken with their geometric Koszul signs.

For each $\sigma:L\hookrightarrow\mathbf C$ put $D(P,\sigma)=\bigwedge^2 P_\sigma$, a line of tensors in two slots. For $P,Q$ from opposite disks in one chart the nonzero line
\[
                    D(P,\sigma)\otimes D(Q,\bar\sigma)               \tag{6}
\]
is in $\mathcal A$: take the middle diagonal of the **full projected $V$**, apply $i\otimes i$ and take its $(\sigma,\sigma)$ component. By (5) and the determinant form of §4, the inverse cup tensor goes to the product of two inverse alternating forms with nonzero coefficient. This remains true when $V$ has divisors; using the smaller $T$ here could lose the component. For $P,Q$ on the same disk insert a piece $R$ from the opposite disk, use (6) twice and contract $D(R,\sigma)$ with $D(R,\bar\sigma)$. This gives a nonzero determinant of a perfect pairing, with the factor two if unnormalized antisymmetric tensors are used.

Every chart also has a torus piece $P_0$ with $K_{P_0}=L$. Indeed $E(I)$ in (1) is $L$. Its norm-one torus has a fixed line of the correct sign in the active unitary disk. The conjugates by $Q_P^1(E)$ have dense orbit there by Cayley approximation, hence meet the open period image. At that point the normalized circle is in this rational torus (the stabilizer of the line in $\mathrm{SU}(1,1)$ is the compact circle), and §6 gives the asserted label. Thus in *different* charts for the same field use a $P_0$ on each side, identify them by the divisor just proved, and contract their determinant lines. This supplies (6) for **arbitrary** pieces of the cluster. In particular this step does not require realizing an off-chart pair directly by a new K3, or assuming the configuration already contains a common CM label.

### Generation and rational descent

Split a tensor of $P\otimes_L\bar Q$ into its complex embedding summands. At a place of $E$ the full factors act on binary standard or dual representations. Their invariants are spanned by pairings; for instance in $2a$ binary slots the invariant dimension is the difference of the weight-zero and weight-two multiplicities, $\binom{2a}a-\binom{2a}{a-1}$. The noncrossing alternating pairings give that many independent tensors by their distinct leading Dyck words; the dual version uses the equivariant symplectic identification. Odd numbers give zero. For a torus label the two eigenweights are opposite; a zero-weight monomial is a product of opposite-weight pairs. These computations apply independently by the joint-group calculation.

A pair across $\sigma,\bar\sigma$ is supplied by the curve diagonal, transporting by divisors if necessary. For a CM pair project to the two opposite eigenlines: they pair perfectly by invariance and nondegeneracy. Pairs in the *same* $\sigma$ use $D(P,\sigma)$ or its ordered, nonzero opposite-eigenline component. The number of such pairs at $\sigma$ equals the number at $\bar\sigma$, since each original surface slot contributes one half at each embedding and a mixed pair removes one of each. Couple them arbitrarily and use (6), projecting to eigenlines for the CM factors. This realizes every elementary invariant in $\mathcal A$.

All Hodge tensors under consideration are invariants of a rational algebraic group. Invariants commute with scalar extension (kernel of the coaction minus the trivial coaction). After projecting back to the indicated rational tensor summands, the rational span of algebraic classes is contained in the rational Hodge classes and has complexification containing all the invariants just found; hence equality holds over $\mathbf Q$. Applying the algebraic retractions and using divisor and point projectors proves the mixed assertion. For example the abstract contraction $x\otimes y\mapsto x\bar y$ from two common-right models to a third realized $M_{z_1,z_2}(-1)$ is now algebraic: it is Hodge by the binary alternating contraction, hence its graph tensor is covered by this mixed result. A mere abstract isometry to a non-K3 target would not have justified this.

## 7. A separate extension to primitive pieces, not a K3 transfer

There are actual models for some additional quaternionic **summands**. In the twisted elliptic formulas of §3 take $(k,n)=(6,24),(6,30),(4,18)$. The minimal fundamental degree is now 3: the respective degrees of the twisted $a_6$ for $k=6$ are 15,18; for $k=4$ the twisted $c_4$ has degree 11. The same finite minimality tests apply. The surfaces have $q=0$, $p_g=2$, with forms $\omega=dp\wedge dx'/y''$ and $(p-1)\omega$ by the canonical bundle formula. **These surfaces are not K3.**

Take the same primitive graph projection $i$ as above. The first form projects to (4) with $j=1$. The second projects to zero: for $z=A/c_0$, $(q^2-1)(1-z^{-2})=z^2-z^{-4}$, so the indices are $\pm3$, not primitive at $n$. Work on the orthogonal complement $H$ of persistent divisors and take $V=(\ker i|_H)^\perp\cap H$. This is a flat algebraically projected summand: $i^ti$ on $H$ has kernel exactly $\ker i$ and is invertible on its orthogonal complement by the primitive metric signs, so take its polynomial image projector. The degree-two projector on the surface uses only points as $q=0$. The image has exactly one holomorphic two-line; $V$ has no rational divisor at a very general point and is then simple. The same line-count test holds ($c<n/6$ for $24,30$ or $c<18/4$ for $18$, with only $c=1$ primitive). Thus §§1–4 apply verbatim to $V$ and produce rank $4[E:\mathbf Q]$ with its algebraic comparison and full determinant bridge.

For $n=24,30$ the real fields are $E_{24},E_{15}$ and the finite places in (1) are the primes of norms 2 and 5 respectively. Indeed the minimal polynomials $X^4-4X^2+1$, $X^4+X^3-4X^2-4X+1$ give $N(2+\theta)=1$ and $N(\theta-1)=-2,-5$ respectively. These residue fields have no primitive cube root, and each real field has just one prime over 3 (in the first case $\sqrt2$ gives the unramified quadratic part there, in the second the action of $3$ on the fifth roots has order four before passage to the real subfield). Parity excludes it. For $(4,18)$ the field is $E_9$, and $X^3-3X-1$ gives $N((2+\theta)\theta)=3$; the prime of norm 3 is nonsplit in $E_9(i)$ and the unique dyadic prime also ramifies by parity. The chart therefore gives mixed algebraicity within each of these families for tensors of the indicated **projected $V$** by §6. It does not by itself give a correspondence from that $V$ to a K3 having the same rational period; Buskin's theorem requires two K3s. Nor does this last calculation assert mixed algebraicity with all the imprimitive parts.

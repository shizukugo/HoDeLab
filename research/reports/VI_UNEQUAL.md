# M74 · Two rotation frequencies, an exact supporting quadric and unbounded degree

**Scope.** On smooth fourfolds in the displayed invariant system let $\chi$ be rotation-trivial and swap-odd, $\Pi_\chi=(1-\tau)\sum_{i=0}^{m-1}r^i/(2m)$, acting by graph correspondences with rational coefficients. In every degree $d\ge8$ there is a nonempty smooth open, a nonzero varying character space, and for **each** smooth input its entire projector is supported on the square of $X\cap V(M)$. Thus every rational Hodge marking in the block is algebraic by the divisor-source argument in dimension four. Unlike the [repeated-weight construction M68](VI_ROTATION_RANGE.md), this construction has no degree ceiling. Internal synthesis: SignChow, DihedralReview, ContactTransfer. No assertion of historical priority.

## 3. Reduction for every $d\ge8$: unequal rotation weights

The degree obstruction of M68 concerns the repeated two-dimensional rotation representation. Taking two **inequivalent** rotation pairs removes the degree-two antisymmetric orientation polynomial. There is a choice of coprime weights making the other intermediate quotient rational rather than merely Fano.

Use coordinates $(x,x',y,y',z_0,z_1)$. Set
$$
c=d-2,\qquad
 h=\begin{cases}0&d\text{ odd},\\1&d\text{ even},\end{cases}
 \qquad a=c-h,\quad b=d-h,\quad m=bc .
$$
Then $b=a+2$ is odd and $\gcd(a,b)=1$. Use
$$
r=(\epsilon^a x,\epsilon^{-a}x',
       \epsilon^b y,\epsilon^{-b}y',z),\qquad
 \tau=(x',x,y',y,z),
$$
with $\epsilon$ primitive of order $m$. This swap is still a sign of type $(2,4)$; its negative eigenspace is spanned by $x-x',y-y'$.

Put $q=xx'$, $t=yy'$, of weight two. **The entire invariant degree-$d$ linear system** has the following form:
$$
\boxed{
 F=H_d(q,t,z)+A(x^b y^h+x'^b y'^h)
   +M_2(q,t,z)(y^c+y'^c).
 }\tag{8}
$$
Here $H$ is arbitrary of weighted degree $d$, $A$ is a scalar, and $M$ is an arbitrary weighted quadratic.

To verify completeness, let $i,j$ be the signed exponent differences in the two pairs. Rotation invariance says $ai+bj=0\bmod bc$. Thus $b\mid i$. Since $2b>d$, one has $i=0,\pm b$. If $i=0$, then $j=0,\pm c$. If $i=b$, the congruence gives $j=h\bmod c$ and the degree bound forces $j=h$. The negative case is its swap. This proves (8).

In particular the degree-$(d-6)$ holomorphic numerator space has no $\chi$-part: all rotation-invariant monomials in that degree are polynomials in $q,t,z$, hence swap-even. Smoothness forces $A\ne0$ at the $x$-axis and a nonzero coefficient of $t$ in $M$ at the $y$-axis.

### 3.1. Both intermediate quotient fields are rational

Set
$$
U=x^b y'^a,\quad U'=x'^b y^a,\quad
 L=U+U',\quad \delta=U-U',
$$
so that $UU'=q^b t^a$. Also set
$$
P=A x^b y^h+M y^c,\qquad P'=P\circ\tau,\qquad s=P-P'.
$$
The key simplification is
$$
PP'=A^2q^b t^h+M^2t^c+AMt^h L.                     \tag{9}
$$
In particular the dependence on $L$ is **linear**.

On $z_1=1$ let $K=\mathbf C(q,t,L,z_0)$. For fixed general $q,t,L$, two choices of $U,U'$ are distinguished by $\delta$. For each, all factorizations form a single torus orbit under
$$
(x,x',y,y')\longmapsto
 (\lambda^a x,\lambda^{-a}x',\lambda^b y,\lambda^{-b}y').
$$
The coprimality of $a,b$ is precisely what ensures this is one orbit. On it the equation becomes $P\lambda^{2m}+H\lambda^m+P'=0$. The discriminant is nonzero generically by (9). The map has degree $4m$, separating the four rotation orbits by $\delta,s$. Thus
$$
\mathbf C(X)^{\langle r\rangle}=K(\delta,s),\quad
 \delta^2=L^2-4q^bt^a,\quad
 s^2=H^2-4PP'.
$$

The original involution simultaneously negates both square roots.

* $K(\delta)$ is rational: use $U$ as coordinate and recover $U'=q^bt^a/U$ and $L$.
* $K(s)$ is rational: solve (9) and the displayed equation for $L$, using $AMt^h\ne0$ generically.

There is **no branch-singularity calculation needed** for these models. The same two-involution transfer and localization of M64 §§4–5 immediately prove the Chow-projector support theorem for every smooth member of (8), in every degree $d\ge8$. In particular all rational $(2,2)$-classes in this character summand of the fourfold are algebraic.

For an octic the parameters are
$$
(a,b,m,h)=(5,7,42,1),
$$
and the equation is simply
$$
H_8(xx',yy',z)+A(x^7y+x'^7y')
    +M_2(xx',yy',z)(y^6+y'^6)=0.
$$
The numerator obstruction from M64 has disappeared because the orientation difference $x^7y'^5-x'^7y^5$ now has degree twelve, not two.

### 3.2. Smooth witnesses

For odd $d$, take
$$
F_0=x^d+x'^d+t(y^c+y'^c)+z_0^d+z_1^d.
$$
The two binary forms are squarefree.

For even $d$, take
$$
F_0=x^b y+x'^b y'+(q+t)(y^c+y'^c)+z_0^d+z_1^d.
$$
Here is a direct smoothness check of the four-variable part. At a critical point on the torus write $S=y^c+y'^c$, $D=y^c-y'^c$. The partials imply
$$
U_0=x^b y=x'^b y',\qquad bU_0+qS=0,\qquad (q+t)D=0.
$$
If $q+t=0$, the equation forces $U_0=0$, impossible. Thus $D=0$, and with $y^c=y'^c=B$ one has $U_0=-2qB/b$ and $t/q=-(b-2)/b$. Squaring the former and using $U_0^2=q^b t,\ B^2=t^c$ gives
$$
(q/t)^{b-2}=4/b^2,
$$
impossible since $b-2$ is odd and $q/t=-b/(b-2)$.

For a vanishing coordinate, the equality $x^b y=x'^b y'$ still holds. If $x=0,\ x'\ne0$, it forces $y'=0$; nonzero $y$ then gives $F_x=x'y^c\ne0$, and $y=0$ gives $F_{y'}=x'^b\ne0$. Swap handles the opposite case. If both $x,x'$ vanish, the remaining binary form is smooth; if both $y,y'$ vanish the $y$-partials force $x=x'=0$. This excludes every nonzero critical point. Adding the Fermat $z$-terms preserves smoothness.

Thus (8) is a genuine smooth family of unrestricted weighted mixed terms, not just a formal quotient formula.

## 4. Nontrivial period and marking theorem for the unequal weights

There is also an elementary period-surjectivity proof at the witnesses above. No numerical minor is necessary. Let $R$ be the Jacobian ring, and let $R_4$ here denote the **four-variable Jacobian factor** at the displayed witness, not its degree-four piece. The ring splits as
$$
R=R_4\otimes
 \mathbf C[z_0,z_1]/(z_0^{c+1},z_1^{c+1}).
$$
Put $D=y^c-y'^c$ and $K_0=\lfloor(c-2)/2\rfloor$.

For $0\le j\le K_0$ the character piece in four-variable degree $c+2j$ is one-dimensional, generated by $Dq^j$. All smaller degrees below $c$ have zero character part. To verify the assertion:

* Before passage to the Jacobian ideal, the only antisymmetric rotation-invariants in these degrees are $D$ times degree-$j$ polynomials in $q,t$, and $x^b y^h-x'^b y'^h$ times degree-$(j-1)$ polynomials in $q,t$. The next possible signed exponent differences require degree at least $2c$. Thus the dimension is $2j+1$.
* The coefficients of a partial derivative in this degree have degree $2j-1\le c-3$. Their required rotation weights force them to be the corresponding individual coordinate times a polynomial in $q,t$: for example, weight $a$ forces the first exponent difference $1\bmod b$, hence exactly one, and the second difference zero. The other three weights are identical arguments.
* Accordingly the entire character Jacobian image in this degree is generated by the two anti-Euler differences $xF_x-x'F_{x'}$ and $yF_y-y'F_{y'}$, multiplied by these degree-$(j-1)$ polynomials. The first is $b(x^b y^h-x'^b y'^h)$; the second is $h(x^b y^h-x'^b y'^h)+cMD$. These remove exactly $2j$ dimensions. Since the coefficient of $t$ in $M$ is nonzero, the survivor is $Dq^j$.

In particular the character part of $H^{3,1}$, represented by $R_{2d-6}$, is
$$
C=D\,\mathcal T_{c-2},\qquad
 \mathcal T=\mathbf C[q,z_0,z_1]/(q^{K_0+1},z_0^{c+1},z_1^{c+1}),
 \quad\deg q=2.
$$
Its dimension is
$$
\dim C=(K_0+1)(c-1-K_0).
$$
For $d=8$ this is 9; for $d=9$ it is 12. It grows quadratically, not as a fixed isolated Hodge class.

The same calculation embeds $D\mathcal T_{2c}$ in $R_{3d-6}^\chi$ by taking representatives of the indicated monomials. The differing $q$-powers have differing binary $z$-degrees, so no further relation among these representatives is possible.

Define a functional on this embedded space by
$$
\lambda(DP)=[q^{K_0}z_0^cz_1^c]\,
 (q+z_0^2+z_1^2)^{K_0}P.
$$
Extend it by zero on any $Dq^j$-pieces with $j>K_0$, and arbitrarily to a character functional on the remaining complement. Then multiplication gives a surjection
$$
R_d^{D_m}\longrightarrow (R_{2d-6}^{\chi})^*.
$$
Indeed the invariant polynomial tests include the representatives of $\mathcal T_{c+2}$, and the displayed pairing is perfect on the input side provided multiplication by $(q+z_0^2+z_1^2)^{K_0}$ is injective on $\mathcal T_{c-2}$.

To see the latter, separate the two $z$-exponents by parity $e,f$. After removing $z_0^e z_1^f$, one has an ordinary graded monomial complete intersection in $q,z_0^2,z_1^2$, with socle degree
$$
s=K_0+\lfloor(c-e)/2\rfloor+\lfloor(c-f)/2\rfloor.
$$
The source degree is $k=(c-2-e-f)/2$, and $2k+K_0\le s$. Hard Lefschetz on the product of three projective spaces, whose cohomology ring is this monomial ring, gives the required injection. The weighted socle degree of $\mathcal T$ is $2K_0+2c$, so its perfect pairing with the test degree $c+2$ finishes the argument.

As the character holomorphic space is zero, the real flat period-submersion and lattice argument of M65 §3 now applies: the real forms of the character covectors are Zariski dense, the full-rank condition is open, and one can choose rational Hodge vectors with arbitrarily large primitive self-intersection, analytically densely near these smooth witnesses. Their marked invariant germs are smooth of codimension $(K_0+1)(c-1-K_0)$ inside the invariant deformation space. The rational quotient construction represents all of these markings algebraically.

These calculations do not give the stronger M65 assertions of primitive Hodge rank one or full-space codimension for this new high-degree family. The support and positive-dimensional period conclusions above do not need either assertion.

## 5. Specified support in rational Chow

In this proof write $p=x^b y^h,\ p'=x'^b y'^h,\ w=y^c,\ w'=y'^c$. The open sets removed in the even case are taken with their underlying support when using localization, retaining fundamental multiplicities for pullback. The proof uses no generic smoothness of the quadric or of its section.

**The exact quadric works, even in Chow.** For every smooth member of (8), put $D=X\cap\{M=0\}$. Then
$$
\boxed{\Pi_\chi\in\operatorname{im}\bigl(CH_4(D\times D)_{\mathbf Q}\to CH^4(X\times X)_{\mathbf Q}\bigr).}
$$
No blowup is needed. The partial quotient maps need not be proper away from $M=0$: when $h=1,t=0$, the formal invariant data $p\ne0,w=0$ have no lift.

### 1. Two smooth auxiliary targets

Write $M=Bq+Ct+M_0(z)$. Smoothness forces $C\ne0$. First assume $B\ne0$. Write $U_0=X\setminus D$. For $h=1$ temporarily remove the three surfaces
$$
Y=\{y=y'=0\},\quad L=\{x=y'=0\},\quad L'=\{x'=y=0\}
$$
from $U_0$, obtaining $U$; for $h=0$ take $U=U_0$. Work on the degree-two affine cover $\widehat U\to U$ given by $M=1$.

For the $w$-fixed relation use
$$
g_w:\widehat U\to\mathbf A^4,\qquad (y,y',z).
$$
Indeed $q$ follows from $M=1$, and $p+p',pp'$ then determine the two possible $p,p'$. The removed loci account for all positive-dimensional fibers.

For $h=0$ the analogous $p$-fixed target is $(x,x',z)\in\mathbf A^4$. For $h=1$ adjoin $\eta^b=y'$, a finite flat cover of degree $b$. The new target $S$ has two affine four-space charts
$$
(\alpha,\beta,z)=(x/\eta,\eta x',z),\qquad
(s,p,z)=(\eta/x,x^b y,z)
$$
glued by
$$
s=1/\alpha,\qquad
p=\alpha^b(1-M_0(z)-B\alpha\beta)/C .
$$
This is a smooth separated affine-line bundle torsor over $\mathbf P^1\times\mathbf A^2$. The chart transition is invertible because $BC\ne0$. The map $g_p$ is defined since $x,\eta$ do not vanish simultaneously. In the first chart recover
$$
q=\alpha\beta,\quad t=(1-M_0-Bq)/C,\quad
p=t\alpha^b,\quad p'=\beta^b;
$$
in the second recover
$$
t=ps^b,\quad q=(1-M_0-Ct)/B,\quad p'=(qs)^b.
$$
Consequently $w+w'$ and $ww'$ are fixed. The same excluded surfaces ensure quasi-finiteness.

All source covers are equidimensional Cohen–Macaulay fourfolds, so both maps to smooth fourfolds are flat by [miracle flatness](https://stacks.math.columbia.edu/tag/00R4).

### 2. Graph pullback, not a nonproper trace

For each target $S_i$ close the graph cycle of its source cover inside $X\times S_i$, with pushforward multiplicities. Pull back by $\mathrm{id}_X\times g_i$ and push down along the finite source cover to $X\times U$.

These cycles are computed by their generic pair relations: the projection of the pullback to the original graph is quasi-finite, so no four-dimensional component comes from a proper boundary of that graph.

By homotopy invariance and localization, $CH^4(X\times S)$ is generated by $Z\times S$ and $Z'\times\{\alpha=\infty\}$; the latter divisor is an affine three-space. Its pullback vanishes because the map $[x:\eta]$ is defined by a nowhere-simultaneously-zero pair of regular functions. For the affine targets only $Z\times S_i$ occurs. Thus all the resulting pair cycles are of the form $Z''\times U$.

On the dense torus, averaging the first factor over rotations converts these into nonzero scalar multiples of the full $p$-fixed and $w$-fixed pair cycles $C_p,C_w$. Explicitly each point with the chosen invariant data has $bc$ lifts before quotienting. For $g_w$ the missing choices are the $c$ roots of $w$; for $g_p$ with $h=0$ they are the $b$ roots of $p$. With $h=1$ and $\alpha$ fixed, each first-factor lift has a unique compatible $\eta=x/\alpha$. These multiplicities are constant and can be divided out.

Each full relation consists of the rotation sum plus one partial swap. The two partial swaps are exchanged by $\tau$ on the second factor. Hence
$$
(1-\tau_2)(C_p+C_w)
=2(1-\tau_2)\sum_i\Gamma_{r^i}.
$$
The left side is zero in Chow by the preceding product description. Therefore
$$
\Pi_\chi|_{X\times U}=0.
$$

### 3. Removing the three temporary surfaces in Chow

Localization expresses $\Pi_\chi|_{X\times U_0}$ by cycles supported on $X\times(Y\cup L\cup L')$. Apply the projector on **both** factors, which leaves $\Pi_\chi$ unchanged.

On a dense open of $Y$, normalize a general linear coordinate of $z$ to one and impose $q\ne0$. This gives
$$
Y^\circ\simeq\{H(q,0,z)=0,\ M(q,0,z)\ne0,\ q\ne0\}\times\mathbf G_m
$$
with $x$ the last coordinate. Every Chow class on its product with $X$ is pulled back from the base by localization and homotopy invariance. The swap acts trivially on those pullbacks. The remaining support has dimension at most one in the second factor.

On $L\cap U_0$, the free coordinate $x'$ gives a line bundle over
$$
g(z)+M_0(z)y^c=0,\qquad M_0(z)\ne0,\qquad g=H(0,0,z).
$$
Its rotation quotient is the open $O=\{M_0\ne0\}\subset\mathbf P^1_z$, via a finite flat cyclic cover. If $M_0=0$ identically there is no such open. Otherwise rotation averaging and homotopy invariance reduce every contribution to $CH^2(X\times O)$, generated by pullbacks from $CH^2(X)$ because $O$ is an open of an affine line. After pushforward the contribution is a multiple of $Z\times[L]$. But $[L]=h_X^2=0$ on $U_0$, where $2h_X=0$. The same holds on $L'$.

Finally a cycle of dimension four supported on $X\times C$ for a curve $C$ comes from divisors on $X\times\widetilde C$, using normalization and completion. Their classes split into the two factors since $\operatorname{Pic}^0(X)=0$. The first-factor projector kills both $\operatorname{Pic}(X)_{\mathbf Q}=\mathbf Q h_X$ and $CH^0(X)$. Point supports vanish for the same reason.

Thus $\Pi_\chi|_{X\times U_0}=0$. Transpose and idempotence now give the claimed $D\times D$ support.

### 4. Special coefficients and marking review

For $B=0$, deform $M$ to $M+s q$ with the corresponding change in $F$. The generic member is smooth. Specialize its supported Chow identity along the DVR at $s=0$: closure of the cycle remains in the relative quadric product, and any difference supported on the special fiber has zero refined restriction by the trivial normal bundle. Finite descent and norm are available if the generic identity is first taken over an algebraic closure. This preserves **the specified quadric**, not merely its degree.

Independent check of §§3–4: the signed exponent classification, rational quotient fields, smooth witnesses, anti-Euler Jacobian calculation and parity-separated Lefschetz injection are valid. The truncation $q^{K_0+1}=0$ is only an auxiliary test pairing, not a claimed Jacobian relation; setting the higher $Dq^j$ functional values to zero is legitimate by their distinct $z$-degrees. The real-to-rational submersion gives the stated invariant codimensions and unbounded primitive squares, without implying primitive rank one.

## 6. Breaking the symmetry

For the cohomological conclusion there is a shorter independent argument using [M73](VI_LOG_POLAR.md). The logarithmic derivation
$$ \xi=c^{-1}(y\partial_y-y'\partial_{y'}-(h/b)(x\partial_x-x'\partial_{x'})) $$
satisfies $\xi M=0$, $\xi F=M(w-w')$. Modulo the Jacobian every rotation-invariant polynomial is represented by polynomials in $q,t,z,w,w'$. Indeed remove common powers of $q,t$. The net $x$-exponent is a multiple of $b$. For $h=0$ eliminate each $x^b$ by $x F_x$ (and its swap); for $h=1$ eliminate it by $F_y$ (and analogously $F_{y'}$). The replacements have no net $x$-difference, preserve rotation weight and leave only the common $q$. The remaining signed $y$-difference is a multiple of $c$. Antisymmetrization gives divisibility by $w-w'$. Thus (8) has the logarithmic numerator property to all orders. Alternatively the Chow support already proved gives the following statement without a differentiation argument.

For **every** $N\in S_c$ such that $F+MN$ is smooth, all markings in the block extend as a constant rational subvariation by the same fixed section. Indeed the homology classes of this common section map horizontally, spanning the supported classes at the initial fiber. The Hodge property persists for the rational Hodge markings by their representatives on the section (resolution and Lefschetz $(1,1)$). The smooth open in the linear system is connected. This breaks the group but so far preserves that quadric. M75–M77 below instead allow the defining equations of the support to vary.

# IX.43 · The genus-three sign, a canonical sextic, and its quartic resolvent (row I)

**Conventions and independent extensions.** In the Leray description of the surface pairing the geometric cup is *minus* the integral of the raw coefficient cup (one fibre one-form crosses a base one-form). See the [period and small-genus review](../reviews/ix-prym-three-lines-ref.md), including the corrected averaging over labels and an explicit degree-six K3 of lower rank. The [surface and integral review](../reviews/ix-prym-three-model-ref.md) gives explicit integral cycles for the order $\mathbf Z+2\mathcal O_E$ on the quartic and the precise comparison with its auxiliary surfaces. Integral refinements are separate from the rational multiplier calculation below.
Work over the complex numbers, on nonempty algebraic opens, shrinking as necessary; cup products are the ordinary geometric ones. Put
\[
 P(z)=z^2(z-1)^3,\qquad s=t/P(z),\qquad t_*=-108/3125.
\]
Write $\chi_l$ for the sign character of $\sqrt l$. I get the following **distinction between the three signs**.

* The proposed Prym is correct with **no twist**: its $H^1$ is $V$. Its induced polarization from the genus-six curve is twice principal. The actual genus-three curve over the $s$-line is the smooth plane quartic with affine equation
\[
 Y_s:\quad 4(v-u^2)^2+s(v-u^2)v^2-4uv+(8u-4)/s=0. \tag{1}
\]
Its $H^1$ is **$V\chi_s$**, not $V$. Neither $V$ itself on that line, nor $U=V_{t/P(z)}\chi_{z(z-1)}$ on the $z$-line, is the rational $H^1$ of a genus-three family, even up to isogeny there. This is an actual Torelli obstruction, not just a choice in the formula.
* On the $z$-line the residual character is $\chi_{tz}$. Use the degree-two cover $z=t/a_0^2$. Then (1) gives the desired genus-three Jacobian. The corresponding surface $S$ has $(p_g,q,K_{\min}^2)=(4,0,6)$, with **one anti two-form** under the deck involution. Before the double cover the surface $S_0$ of (1) has $(3,0,3)$. Using the signed genus-six curve directly gives $p_g=5$, again one anti two-form. The anti system is precisely signed row I with parameter $t/t_*$. In fact genus at most five on the original $z$-line cannot give $p_g=1$ with $U$ as a rational coefficient summand, even without prescribing its polarization (§8).
* There is an explicit small **square-two intervention**, with a correspondence rather than a map. In plane coordinates $[W:X:Y]$ put
\[
 D=YW-X^2,\quad a=tXY+2XW,\quad b=tD^2-\tfrac{t^2}4DY^2-2XW^3.
\]
The canonical image of $S$ and its tetragonal resolvent are
\[
 \begin{array}{ll}
 S^{\rm im}:& A^6+t a A^4+t^2 b A^2-t^4 W^2D^2=0,\\
 Q_t:& L^4+2t a L^2-8t^2 W D L+t^2(a^2-4b)=0.
 \end{array} \tag{2}
\]
The second is a smooth quartic K3 for general $t$, Picard one for very general $t$, with the signed row I primitive variation and explicit cubic algebraic multiplication. The incidence $2A=L_i+L_j$ identifies its primitive part with the anti part modulo divisors on the first surface, **multiplying the pairing by two**. Thus the latter carries the actual $2\operatorname{Tr}\Phi$ model. This also gives explicit algebraic multiplication on the quartic without identifying its equation by numerical periods.
* $S_0$ cannot dominate a Picard-one K3. For very general $t$, a dominant rational map from $S$ to a Picard-one K3 of primitive square $d$ would have trivial deck group and degree $n$ with $nd/2$ a rational square. In particular there is no degree-two map to any such K3, and a double-plane target requires a square degree at least four. The natural resolvent construction does **not** give a Picard-one K3 of degree two. No general non-Galois higher-degree exclusion is claimed.

## 1. The seed and the actual Hodge lines

Let $X_s$ be the smooth model of $y^{14}=x^3(x-1)/(s(x-s))$, $\rho(y)=\zeta_{14} y$, $\sigma=\rho^7$, and $\tau(x,y)=(s/x,\zeta_{14}/y)$. Use coherent positive roots of unity. The four branch points are totally ramified, so $g(X_s)=13$. At $x^2=s$ the right side is $-1$, so $\tau$ has four fixed points, $\sigma\tau$ none. Set $D_s=X_s/\tau$ and $C_s=D_s/\sigma$. These have genera six and three, the latter quotient ramified at two points $p,q$, the images of $\{0,\infty\},\{1,s\}$ respectively in the $x$-line. Here and below an equation or a quotient of curves means its smooth projective model.

Let $j=1,\ldots,6$, $c=j/14$, $e=\lfloor 3c\rfloor$. A holomorphic eigenform on $X_s$ is
\[
 \eta_j=\frac{x^e\,dx}{(x-s)y^j}.
\]
This follows by taking the local orders at the four branch points, and the analogous formula works through $j=13$. Thus each nontrivial cyclotomic character in $H^1$ has rank two, and $\tau$ interchanges opposite characters. Their invariant combinations give the six holomorphic lines on $D_s$, with odd $j$ the $\sigma$-anti lines (so the order-two character on $X_s$ contributes nothing). In particular $V=H^1(D_s)^-$ is rank two over the real cubic $E$; the actions of $\rho^m+\rho^{-m}$ are correspondences on the quotient, self-adjoint. Each real embedding has genuine weight-one type $(1,1)$ in the notation $(h^{1,0},h^{0,1})$.

An integral of $\eta_j$ on the arc from $0$ to $s$, completed by a translated reverse arc, is up to nonzero constants
\[
 s^{e-c}\int_0^1 u^{e-3c}(1-u)^{c-1}(1-su)^{-c}\,du.
\]
It is a Gauss function with parameters $c,1+e-3c;1+e-2c$ and the displayed prefactor. None of the two numerator parameters or their differences from the denominator is integral. Hence the continuations span the entire rank two by hypergeometric irreducibility ([Beukers–Heckman, §3](https://doi.org/10.1007/BF01393900)); the same periods occur for the quotient line by the opposite-character isomorphism. The solution exponents at zero and infinity (positive local coordinates) are respectively
\[
 (e-c,c),\qquad (2c-e,1-2c).
\]
At 1 there is the nonsplit unipotent block: the exponents are $0,0$, and trivial local monodromy would make the irreducible rank two cyclic. This proves the spectra in the question, including the determinant. Each factor has Zariski-dense $\mathrm{SL}_2$ monodromy, for example by taking two unipotents with distinct fixed lines. Thus no invariants appear after any finite pullback and sign.

In units of $1/14$ the upper-extension character at each endpoint and the parabolic degree of the Hodge line are:

| $j$ | $x_0$ | $y_\infty$ | $\delta$ |
|---:|---:|---:|---:|
|1|1|12|1|
|3|3|8|3|
|5|9|4|1|
|2|2|10|2|
|4|4|8|2|
|6|8|2|4|

Indeed the order on the unipotent chart divided by the ramification degree is the smaller solution exponent just computed (the full solution space occurs). The character is **minus** this order modulo one; the degree is the sum of the orders, with zero order at 1 after removing the unipotent logarithm. There are no other zeros since the holomorphic eigenforms never vanish as sections on the good open. Equivalently this is the rank-two specialization of [Fedorov, Theorem 3](https://arxiv.org/pdf/1505.01704#page=7). The degree calculation uses the convention of `research/proofs/ix-hyper-model.md` §2: orbifold degree scales by the covering degree, the upper degree adds the fractional characters, a sign adds $1/2$ modulo 1 at its branch points. For a rank-one top line of upper degree $d'$ on a rational base the contribution to $p_g$ is $\max(0,d'-1)$. One can use the top middle-extension de Rham complex there, or duality and [Fujino–Fujisawa, Theorem 1.1(iv)](https://arxiv.org/pdf/2304.00672) for the direct image of the relative dualizing sheaf of a smooth projective model. For this latter application the base is a smooth curve and the boundary divisor in their notation is empty.

## 2. A trigonal calculation with its orientation character retained

Here is a direct proof of the curve and polarization, not an appeal to abstract inversion of the Prym map. Put $q'=\zeta_7^5 y$, $w=(q')^2$, $r=x/w^2$, $r'=s/r$. Then $\tau(q')=-1/q'$, $\tau(w)=1/w$, $\tau(r)=r'$, and $w^7=x^3(x-1)/(s(x-s))$. On $C_s$ take
\[
 h=\frac{r w+r'}{1+w},\qquad m=r+r'.
\]
The function $h$ has degree three. Above $p$ use $x=0$ where $w,x,r$ have orders $3,7,1$ before the $\tau$ quotient, giving a simple pole of $h$. Above $q$ use $x=1$, where $w$ has order one and $r$ order $-2$, again giving a simple pole. At $w=-1$ the equation becomes $(x^2-s)(x^2-x+s)=0$. The first pair cancels in the numerator, the second gives one more simple pole on the quotient, for generic $s$. There are no others. In particular the two branch points of $D_s/C_s$ are in one **unramified** trigonal fibre, over $h=\infty$.

Substitute $w=(r'-h)/(h-r)$ in $r^4w^2-r^3-srw^3+s^2w=0$, clear the denominator and divide out the factor from exchanging $r,r'$. The cubic over $h$ is
\[
 p_h(m)=(m-h)^3+(3h-2m)s-(s-hm)(s-hm+h^2)=0. \tag{3}
\]
It generates the trigonal algebra: from $m$ one recovers $r,r'$ up to interchange and then $w,x$ up to $\tau$. Put $d_i=s+h^2-hm_i$ for its three roots. On $D_s$ the invariant $(h-r)q'$ has square $-d_i$. Thus one takes square roots of $d_i$ for the double cover, and
\[
 \prod d_i=h^3p_h((s+h^2)/h)=s(s-h^2)^2.
\]
In particular the parity of a triple of lifts is **not** globally oriented over $\mathbf C(s)$. Instead take the quadratic twist $D_s^{(s)}$ by $\sigma$ and $\chi_s$; use $\lambda_i^2=d_i/s$ with
\[
 \lambda_1\lambda_2\lambda_3=1-h^2/s.
\]
This gives four choices of a triple. At finite $h$ the ramification index sum (sum of cycle lengths minus one per cycle) on the four choices is the same as on the cubic: around each cycle the lifts return without sign because the double cover is unramified there. Such a permutation is conjugate to the pure permutation, a transposition or a 3-cycle when nontrivial. At infinity the two sign changes give a double transposition. Its translates under the transitive cubic group generate all even sign changes, hence the four-sheet cover is connected. Riemann–Hurwitz on the cubic gives total ramification 10, hence 12 on the four sheets, giving genus three.

For $B=\sum\lambda_i$ the four conjugates are generically distinct. The elementary symmetric functions of the $\lambda_i^2$ are $3-h^3/s$, $3-2h^2/s-h^5/s^2$, $(1-h^2/s)^2$. Consequently
\[
 (B-3)(B+1)^3+8h^2(B+1)/s+2h^3(B^2-3)/s+h^5(h+4)/s^2=0.
\]
Substitute $u=(B+1)/h$, $v=u^2+h/s$, and divide by $h^3$. This gives exactly (1). These substitutions are birational; since the geometric genus is three, the plane quartic is smooth and nonhyperelliptic.

Let $I:H^1(Y_s)\to H^1(D_s^{(s)})$ be the incidence sending a triple to its three lifts. It lands in the anti lattice, because forgetting the signs factors through the $h$-line. Two distinct triples have one lift in common and a triple has three lifts. Thus ${}^t I I=2$ on $H^1$, the all-ones term factoring through the line. This integral map is onto the integral anti lattice: that lattice with **half** the cup form is unimodular. Indeed one may cut the genus-three base along an arc joining the two branch points, chosen dual mod two to the covering character. Such an arc is obtained from a relative mod-two cycle by smoothing intersections and band-joining the closed components to the interval. Lift the handles of the cut surface to the two sheets; they account for a unimodular basis of the full genus-six lattice, and their differences give the assertion. Thus $I$ is an isometry for half cup by the determinant, proving the principal Prym identification and the claimed $\chi_s$.

## 3. Why neither requested untwisted Jacobian exists downstairs

Write $A_0,C_1,B_\infty^{-1}$ for the three local operators of $V$, $B_\infty=A_0 C_1$. Take $v_0$ spanning the transvection image, $C_1x=x-\eta(x)v_0$. In the basis $v_0,A_0v_0$,
\[
 \eta(v_0)=0,\qquad \eta(A_0v_0)=\operatorname{tr} A_0-\operatorname{tr} B_\infty=d,
 \quad d_j=1+\zeta_7^{2j}+\zeta_7^{-2j}.
\]
The algebraic number $d$ is a unit generating $O=\mathcal O_E=\mathbf Z[d]$. The matrices preserve $N=O v_0+O A_0v_0$. Every invariant full lattice is $J N$ for a fractional $O$-ideal $J$: its intersection with $E v_0$ is stable under $(1-C_1) A_0$, and applying $(1-C_1)$ also to $A_0x$ recovers both coordinates up to the unit $d$ and a triangular integral operation. The rational commutant is $E$: the three pairs of conjugate transvections with images $v_0,A_0v_0$ give irreducible two-spaces distinguished by the traces of the products of their nilpotents, $-d_j^2$, also after any finite-index restriction by taking common powers. The sign twists do not affect stable lattices or the commutant.

The same full-lattice classification applies on the $z$-line. The fundamental group image on the three-punctured $s$-line is surjective: delete the additional simple branch value, then fill it back in. The subgroup initially has prime index five, and cannot retain index five since the meridian of that filled value acts nontrivially on the sheets. Further open restrictions preserve surjectivity.

The invariant alternating forms are the traces of $E$-multiples of the coordinate determinant. A self-dual such lattice with multiplier $a'$ satisfies $a' J^2=\mathfrak D_E^{-1}$. Any two positively polarizing self-dual pairs are isometric by $E$-multiplication: $E$ has class number one by the Minkowski bound $42/27<2$, and its totally positive units are squares, since $-1,2\cos(2\pi/7),2\cos(4\pi/7)$ realize independent signatures and the unit group modulo squares has size eight. Thus a principally polarized family realizing the specified rational VHS is unique as a polarized family, by integral weight-one full faithfulness ([Deligne, Hodge II, (4.4.3)](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.4-homomorphisms-of-abelian-schemes.html#ii-4.4.3)).

For $V$ this unique ppav is the $[-1]$-twist of $JY_s$ by $\chi_s$. For $U$ it is the analogous twist by $\chi_{s z(z-1)}=\chi_{tz}$. Both characters are nontrivial on the respective lines. If it were a Jacobian over that line, on the character cover its polarized identification with $JY$ would change by a sign under the deck operation. By strong Torelli for the nonhyperelliptic $Y$ the sign realizing a given isomorphism by a curve map is **unique**, hence Galois invariant, a contradiction ([Milne, III, Theorem 12.1](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=126)). This argues at the generic point and excludes any genus-three realization of the rational variation there, not an identification after allowing a new character. Degree two suffices in each case by (1).

## 4. The surfaces and the signed rank-seven variation

At fixed general $t$ let $S_0$ be a smooth projective model of (1) for $s=t/P(z)$ and $S$ its pullback by $z=t/a_0^2$, with deck involution $\iota$. This is precisely the sign-killing cover, even with $t$ moving. In particular $H^2$ modulo the base, fibre and boundary divisor terms has its anti contribution from $H^1(\mathbf P^1_z,j_* U)$ by the finite pushforward. Here $j_*$ denotes extension from the smooth open; these are the parabolic groups. The invariant contribution uses $V\chi_s$. Equivalently, trace and pullback on a double cover give the invariant and anti decomposition of middle extensions: the statement on a punctured open extends by taking local invariants at each boundary point. For a smooth resolution of a curve fibration these parabolic groups contain the entire transcendental part; in fact modulo components the quotient of their orthogonal by the fibre direction is the parabolic group. This follows by compact/ordinary Leray on the affine open, as in `research/proofs/ix-hyper-model.md` §3, formula (4). Other degree-two contributions are algebraic. There are no invariant degree-one classes of the coefficients, so $q=0$ on both surfaces.

For clarity the degrees use the parts $5$ at $s=0$ and $2,3$ at $s=\infty$. For $U$ they are
\[
 \big(5\delta+[5x_0]_{14}+[2y_\infty+7]_{14}+[3y_\infty+7]_{14}\big)/14
\]
using the table's integer units and residues $0,\ldots,13$. These give $(1,2,1)$ for $j=1,3,5$. For $V\chi_s$ replace $x_0,y_\infty$ by $x_0+7,y_\infty+7$ and omit the two added sevens: the degrees are $(2,2,2)$. The five points over 1 give no fractions. Hence $p_g(S_0)=3$, $p_g(S)=4$, and the unique anti two-form belongs to $j=3$. Alternatively form the signed $D_s^{(z(z-1))}$ directly by the central sign involution, with the same $s=t/P(z)$. Its even part has upper degrees $(2,2,3)$ by the last three rows of the table with no twist. This gives $p_g=5$, $q=0$, with one anti form. In each case the two rank-three-over-the-set-of-embeddings blocks of parabolic groups have rational dimension 21 each: on a single two-space there are three inertia codimensions two, five codimensions one and a subtraction of four. In particular the unsigned part of $S$ has parabolic rank 21 but **three** holomorphic two-forms.

Here is the local-system check for $H=H^1(\mathbf P^1_z,j_* U)$ as $t$ varies. At $t=0,\infty$ its spectra on the $j$ two-space transformed to rank seven are
\[
 \begin{array}{l}
 \{e(\pm j/14)\}\ \sqcup\ \{\lambda:\lambda^2=-1\}\ \sqcup\ \{\lambda:\lambda^3=-1\},\\
 \{e(\pm j/7)\}\ \sqcup\ \{\lambda:\lambda^5=1\},
 \end{array}\qquad e(x)=\exp(2\pi i x).
\]
For example at zero take two small open discs at $z=0,1$ cut out in power coordinates by $|s|>c$ for $0<c<1$. On their complement the vertical operator is $A_0$, the punctured compact-support Euler characteristic is $-1$, and the stalk at $z=\infty$ vanishes. On each disc push to the $s$-chart: the moving sheets give the regular cyclic term with the signed return after two or three turns. The central stalk is zero and the transvection at 1 contributes exactly one copy of this regular term to minus the Euler class. At infinity remove just the disc at $z=\infty$, using $|s|<c'$ with $c'>1$; the same calculation gives vertical $B_\infty^{-1}$ and the unsigned five-sheet term. These Euler calculations have no $H^0$ or $H^2$. At $t=t_*$ the only change is two transvection points colliding, hence the rank of monodromy minus identity is at most one (relative compact $H^1$ on their disc has dimension one). The endpoint lists are disjoint even after inversion; thus this rank is one and determinants make the operator a reflection. The rank-one perturbation theorem identifies the triple. This is the Euler argument of `ix-hyper-model.md` §1 with the two local degrees changed, including the sign of each tail.

Specifically $j=3$ gives the signed row I pairs $\pm3/14,\pm1/4,\pm1/6$ plus $1/2$ at zero, and the fifth roots plus $\pm3/7$ at infinity. Taking the generator $\rho^{10}+\rho^{-10}$ labels $j=3,1,5$ as the embeddings $1,2,3$ of `research/proofs/ix-hyper-params.md`. Thus the rational system is the signed row of `ix-quartic-return.md` §1 (the cyclic rank-one-image basis works over $E$), with Hodge numbers $(1,5,1),(0,7,0),(0,7,0)$. The calculation shows **which** embedding supports the two-form independently of rigidity of Hodge structures. By `ix-hyper-params.md` and `ix-rigid-period.md` §1 this is simple at very general $t$, with no rational $(1,1)$-classes there, and the commutant on any finite cover is $E$. We will use the very general assertion where a statement about transcendental ranks is needed.

## 5. Canonical geometry of the small surface

For a single $t$, first use $z=1/A'^2$ on the $W=1$ chart. Set $X=u/(z(z-1)),\ Y=v/(z^2(z-1)^2)$. Substitution in (1) gives
\[
 4z^2(z-1)(Y-X^2)^2+t z^2(Y-X^2)Y^2-4zXY+8z(z-1)X/t-4/t=0.
\]
Put $A'=A/\sqrt t$ to get exactly the first member of (2) after homogenization. The coordinate change from $a_0$ is $A=a_0$ when $W=1$; the intermediate square root is **not** needed globally. Using the $A'$ equation globally without the rescaling would give an extra $\chi_t$ on the anti system.

Here are details proving that this sextic really is the canonical image, including what happens at its nonnormal locus. In the next two paragraphs use $A'$ and suppress its prime. Adjoin $B=D/A$; this gives the complete intersection in the smooth quadric threefold in $\mathbf P^4$
\[
 D=AB,\qquad 4(W^2-A^2)B^2+tABY^2-4A^2XY+8(W^2-A^2)XW/t-4A^4/t=0. \tag{4}
\]
It is integral: it is birational on the indicated open and there is no surface component on $A=0$ or $W=0$ (substitute in (4)); the locus $A=\pm W$ with $W\ne0$ is also only a curve. It has dualizing sheaf $H=\mathcal O(1)$. Project from $P_B=[0:0:0:0:1]$ in coordinates $[W:X:Y:A:B]$. On $B=1$ take coordinates $X,Y,W$, $A=YW-X^2$. The tangent cone of the surface is $4W^2$. Blow up $P_B$ in the ambient threefold, then blow up the line $W_{\rm dir}=0$ in the first exceptional plane. The successive surface multiplicities are 2 and 2: in a chart $X=e x,Y=e y,W=e w$ with $x$ or $y$ equal to one the proper equation begins with $4w^2$ modulo $(e)$, and the remaining terms have order at least two in $(e,w)$. Thus the final proper surface $R$ misses the strict first exceptional plane (the direction $e=0$ in this last blowup cannot solve the equation). On $w=e u'$ the new exceptional curve is
\[
 E_B:\quad 4u'^2-4x^4-tx^2 y^2=0.
\]
By adjunction $\omega_R=H-E_B$ in additive notation: discrepancies in the two ambient blowups minus surface multiplicities are zero and $-1$ respectively. This bundle is generated by the four projected sections $W,X,Y,A$, since the first exceptional divisor pulls back on $R$ to $E_B$ and projective directions generate after the first blowup. The projection is birational to the integral sextic, so $(H-E_B)^2=6$.

We justify absence of any further canonical correction without assuming smoothness in the other charts. For an integral projective Gorenstein surface the trace from a proper birational modification injects sections of the dualizing sheaf into the original sections, identically on the common smooth open. Here $h^0(\omega_{(4)})=5$ by complete-intersection adjunction. The section $B$ cannot come from $R$, since it does not vanish at $P_B$ whereas on $R$ sections must lie in $H-E_B$. Thus $h^0(\omega_R)=4$. The resolution has $p_g=4$ by §4, so all the generators on $R$ pull back as regular two-forms. This implies $R$ is normal and canonical: the trace through the finite normalization lands in the conductor times the invertible dualizing sheaf (finite duality, $\operatorname{Hom}(\nu_*\mathcal O_{R^\nu},\mathcal O_R)$ is the conductor), hence generation forces normality. On a resolution a local generator having no pole says exactly that all discrepancies are nonnegative. In dimension two these are Du Val singularities, with crepant minimal resolution. The resolved canonical bundle is base-point-free and big, so the resolution is minimal of general type, $K^2=6$. This also proves that the entire canonical map is the birational projection just used.

The involution sends $(A,B)$ to $(-A,-B)$; on the canonical space $W,X,Y$ are invariant and $A$ anti, by §4 and the projective action. The former three have no common zero on $R$: the point with $W=X=Y=0$ is not on the sextic. There is no fixed curve on $R$. Away from $P_B$ in (4), the fixed plane $A=B=0$ gives only $[W]$ and $[Y]$, the fixed line $X=Y=W=0$ only $P_B$. On the new exceptional curve the action is $u'\mapsto-u'$ over $[x:y]$. Consequently the quotient is étale in codimension one, and the invariant generating sections descend to generate its canonical bundle. More explicitly, locally a nonvanishing invariant generator trivializes the dualizing line on both sides by taking invariants and extending reflexively. The quotient is canonical: on resolving and comparing a pulled-back local two-form, a pole downstairs persists on a dominating finite chart ($-m$ becomes $-em+e-1<0$). All such pulled-back generators are regular upstairs on any resolution. Thus the minimal resolution of the quotient gives the minimal model of $S_0$, with $K^2=3$ and canonical map of degree three to the plane.

## 6. A quartic K3 by actual incidence, and its multiplier

Return to the **global** coordinates in (2). Over the plane function field let $A_i^2$ be the three roots of the monic cubic in $A^2$, and orient them by $A_1A_2A_3=t^2 WD$. The sums $L=\pm A_1\pm A_2\pm A_3$ with an even number of negative signs give precisely the second equation of (2). Conversely the six signed $A_i$ correspond to the six two-element subsets of the four $L$'s via $2A=L_i+L_j$; complement is $\iota$. The group is contained in $S_4$ and transitive on the six pairs since the sextic is integral. It is therefore transitive on four letters as well. In fact the group is $S_4$: the only other possibility is $A_4$, and the cubic discriminant is not square. Indeed rescale $A$ by $\sqrt t$ for a fixed $t$ and specialize at $X=0,W=1$, obtaining
\[
 -t^2Y^4\big[27+4tY^2(1-tY/4)^3\big],
\]
of odd polynomial degree. A square polynomial in the fraction field of the plane would be a polynomial square up to constants. This proves integrality of the quartic and the claimed Galois calculation.

Resolve the quartic and take the closure of incidence between a letter and a pair containing it. Call its action from the quartic to $S$ by $J$. On transcendental $H^2$ one has
\[
 {}^t J J=2,\qquad J{}^t J=1-\iota^*. \tag{5}
\]
Indeed the two incidence matrices over the good finite étale plane-open have products $2I+\mathbf 1$ and $I-\iota+\mathbf 1$ where $\mathbf 1$ is the all-ones matrix. The latter terms factor through the plane, and boundary discrepancies of the closed correspondences are supported on a proper closed subset on at least one side, hence act trivially on transcendental degree two (a restriction to a curve sees only the divisor pairing, and a curve-supported image is algebraic). In particular this works on smooth models without assuming smoothness of either equation.

At very general $t$, §4 and (5) give at least 21 transcendental dimensions and a nonzero two-form on the resolution of the quartic. An integral quartic hypersurface has trivial dualizing sheaf, so the trace-and-generation argument of §5 proves it normal canonical. The minimal resolution is a K3 by adjunction and $H^1(\mathcal O)=0$ (Du Val singularities are rational). It has Picard number one since $b_2=22$. Hence there are no exceptional curves, and the quartic is itself smooth. Smoothness holds on an algebraic open. Its hyperplane class has square four and is primitive (K3 lattices are even). Equation (5) now identifies the full primitive system with the anti parabolic part on $S$ over that open by spreading from very general fibres. The identification as local systems on the original parameter uses $t^2 WD$, not a choice of $\sqrt t$.

For the absolute normalization, use the root model $\Phi$ of `ix-rigid-period.md` §5. The pulled-back primitive pairing of the quartic on that model has form $\operatorname{Tr}(c\Phi)$ with $c\in E$ totally positive, by the commutant and Hodge signatures. In fact $c$ is a square. At each odd prime the primitive lattice is self-dual. Every monodromy lattice locally is a fractional ideal times the root lattice: intersect with the reflection line, use $(1-C)A$ there (its scalar up to sign is $1+\theta$, $\theta=2\cos(2\pi/7)$), translate the line by the cyclic powers, and recover coordinates by the root Gram matrix, unimodular at odd primes. Thus the valuations of $c$ are even at every odd prime ideal, the different having even exponent. Also the determinants of the primitive space and $\operatorname{Tr}\Phi$ agree modulo rational squares ($-4$ and $-1$), so $N(c)$ is square; the unique dyadic valuation is even by inertness. Class number one and the unit signatures of §3 prove the claim. Consequently the anti summand on $S$ has precisely $2\operatorname{Tr}\Phi$ up to $E$-isometry. The signed parabolic group on the $z$-line with the principal coefficient polarization has $\operatorname{Tr}\Phi$ since the double pullback multiplies cup by two. With the signed $D_s$ and its **curve** cup it instead has $2\operatorname{Tr}\Phi$ by §2.

For an explicit relative algebraic cubic operator on the quartic, use §2 on the fibres of $S$, where the sign problem is now solved. On $D_s^{(s)}$ the symmetric deck correspondence $T=\rho^{10}+\rho^{-10}$ descends from $X_s$ (pull back, apply the sum, then push and divide by two; the sum commutes with $\tau$ and $\sigma$, so also descends under twisting). Transport to (1) by $\tfrac12{}^t I T I$. Close the fibre correspondence over the rational fibration base and denote it by $T_S$; on parabolic cohomology this is the coefficient action by relative Leray, with any boundary discrepancy algebraic. It commutes there with $\iota$. Then $\tfrac12{}^t J T_S J$ acts by the asserted generator on the primitive quartic, using the primitive projector if needed. This argument uses only actual correspondences and (5), not an algebraicity assertion for a similitude between two K3s.

## 7. Testing maps rather than correspondences

For very general $t$ the anti transcendental part has rank 21 and one top form. On $S_0$ the transcendental rank is **at most** 21 but there are three top forms. The pullback of a Picard-one K3 transcendental space of rank 21 cannot project nontrivially to this invariant part: by simplicity the projection would be an isomorphism onto a space with three top forms. Thus $S_0$ cannot dominate such a K3, and any dominant rational map $f:S\dashrightarrow K$ to one pulls back onto exactly the anti transcendental part. The same argument with four top forms on the invariant side works for the direct signed genus-six surface. Comparing determinants with (5), or with $2\operatorname{Tr}\Phi$, yields $nd/2\in\mathbf Q^{\times 2}$ for $n=\deg f$, $d$ the primitive square, since pullback scales by $n$ in odd rank 21. Resolution of indeterminacies adds only algebraic classes.

On $S$ every deck transformation fixes the anti two-form and preserves its orthogonal complement for the positive Hermitian form of holomorphic two-forms. It therefore acts on the birational canonical image by a block matrix on $[W:X:Y]$ and $A$. Use the $A'$ coordinates of §5 and scale to fix $A'$. Comparing polynomial coefficients forces preservation of $a,b,(WD)^2$. The plane transformation preserves the line $W=0$ and conic $D=0$, hence is
\[
 W\mapsto pW,\quad X\mapsto q X+r W,\quad Y\mapsto(q^2Y+2qrX+r^2W)/p.
\]
Preservation of $a=X(tY+2W)$ gives $r=0$, $p=q^3$, $p q=1$; that of $b$ gives $q p^3=1$, so $q^2=1$. These projective actions are only the identity and $\iota$. The latter negates the pulled-back form, hence is not a deck transformation. This proves trivial deck group, in particular excluding degree two even for the quartic target. For $d=2$, degree one is excluded already by $p_g$, leaving squares at least four. For $d=4$ the first remaining degree is eight.

The natural plane construction also has a small group-theoretic boundary. In the $S_4$ closure a quotient receiving the standard constituent of the holomorphic two-forms and having $p_g=1$ must have a subgroup with two orbits on the four letters (the standard constituent from $Q$ has fixed dimension number of orbits minus one). It must act transitively on the three partitions into pairs, since $S_0$ supplies three copies of the two-dimensional constituent there and the plane supplies none. Here one may work on an equivariant resolution: invariant holomorphic top forms descend to smooth quotient models, since a pole downstairs persists on a dominating chart. These conditions force $S_3$ or $C_3$ fixing a letter. The first gives the quartic; the second has a degree-two quotient to that quartic and cannot itself be a Picard-one K3. Indeed its nontrivial involution would be symplectic, hence trivial on the simple transcendental lattice and on the ample generator, impossible by faithfulness in K3 Torelli. This addresses the subquotients carrying the specified system, not arbitrary correspondences outside the construction.

## 8. A small-genus obstruction even with no fixed polarization

Here the base is the original $z$-line with general $t$, and the hypothesis is a **rational VHS summand isomorphic to $U$** in the $H^1$ of connected genus-$g$ fibres. No assertion is made for a summand coming into existence only after an arbitrary extra cover. I show $p_g=1$ is impossible through $g=5$. A much shorter obstruction for an exact multiplier two is at the end.

Let $L$ be the saturated summand and $M$ its orthogonal lattice in the unimodular curve lattice. By §3 the discriminant of $L$ as equivariant module is locally two copies of $O/\mathfrak a$ for an integral ideal $\mathfrak a$, with the rank-two monodromy reduced there: for $L=J N$ with trace determinant multiplier $a'$, $\mathfrak a=a' J^2\mathfrak D_E$. This follows by taking the dual with the trace pairing and local generators of $J$. The discriminant of $M$ is equivariantly the same group, by unimodular gluing. It cannot be zero for $g>3$, since a smooth curve Jacobian is indecomposable as a ppav (its theta divisor is irreducible). The case $g=3$ was settled in §3.

Suppose $g=4$ or 5, so $M$ has rank two or four. An inert divisor of $\mathfrak a$ requires six generators, impossible. At a split prime $p\ge13$ the endpoint $z=\infty$ has primitive order-14 eigenvalues after reduction, impossible for a rational quasi-unipotent matrix of rank at most four (even before adding any $p$-part to the order). Thus only $\pi$ over 7 can occur. Its exponent is one. Indeed the rank bound allows at most two, and modulo $\pi^2$ the characteristic relation for the endpoint $A_0^5$ gives $(A_0^5+1)^2=(2+\operatorname{tr} A_0^5)A_0^5$ with $\pi$-valuation exactly one in the scalar; $A_0^5$ is nonscalar modulo $\pi$ since $A_0$ is cyclic. This would require a size-four block on the residual discriminant. Rational rank at most four precludes any eigenvalue order divisible by 7, and the curve monodromy theorem gives Jordan size at most two. Reducing the corresponding product of distinct cyclotomic polynomials squared still gives size at most two at $-1$ modulo 7. The discriminant killed by 7 is a subquotient of $M^*/7M^*$, giving the contradiction.

On the actual discriminant $\mathbf F_7^2$, the three points $z=0,1,\infty$ have a nontrivial **negative** unipotent block, the five points over $s=1$ a nontrivial positive one. In fact $A_0$ and $B_\infty$ are cyclic with traces $-2,2$ modulo $\pi$, and the powers $5,2,3$ preserve the blocks, with the indicated signs; $C_1$ reduces nontrivially by the unit $d$. Thus on $M$ itself there must be a size-two block of the corresponding sign at each of the eight points, by the same prime-to-seven eigenvalue argument.

Write $\Delta$ for the parabolic degree of $\det F^1 M$. It is nonnegative by the weight-one curvature formula (also by semistable reduction and nefness). If the total surface has $p_g=1$, the complement contributes no top forms, hence $\deg F^1_{\rm up}M\le g-3$ by Riemann–Roch, without requiring absence of fixed classes. The three negative blocks contribute $3/2$ in upper fractions. This rules out $g=4$. For $g=5$ we have
\[
 \Delta\le 1/2-k/6,
\]
where $k$ counts among the five positive points those with some extra eigenvalue different from $+1$: the remaining two-dimensional characteristic factor is rational, so any such contribution is at least $1/6$. The fraction claim follows on the limiting mixed Hodge structure: a sign block of size two gives one Hodge line with that sign, a remaining nonreal conjugate pair gives one of its two characters. We give the extra argument needed when $g=5$, since a dimension count alone would leave it open.

### A degree bound for the $(1,7)$ complement

The rank-four lattice $M$ has polarization type $(1,7)$. Its eight self-dual extensions $M_l$ are indexed by lines of $M^*/M$. On a common finite cover fixing the choices, these give ppav surfaces by weight-one full faithfulness and the lattice construction (or by quotient isogenies). Take further finite covers as needed to realize an indecomposable generic ppav as a genus-two Jacobian, or to split a decomposable one into elliptic curves, and take semistable models. For the first assertion one can take a geometric theta divisor: its arithmetic genus is two by adjunction, and if irreducible it is smooth since a curve of geometric genus at most one in an abelian variety is a point or a smooth elliptic translate. Its Jacobian maps isomorphically to the ppav: the inclusion pulls back cup to the unimodular theta pairing, by the divisor class. A reducible principal theta on an abelian surface is two elliptic translates meeting once, by adjunction, ampleness and self-intersection two. All the choices above are algebraic after finite extension of the curve function field. Semistable reduction and resolution of thick nodes may be used throughout ([stable reduction](https://stacks.math.columbia.edu/tag/0E98)).

On a common cover, for each label $l$, the number $12\Delta$ times the covering degree bounds from above the sum of the following nonnegative local costs taken upstairs. After taking a unipotent power of monodromy use its logarithm on the self-dual lattice, dividing costs by the power. In a basis for the saturated vanishing sublattice the symmetric monodromy tensor $B$ is positive up to common sign. In rank one use $|B|$, in rank two use $\sqrt{3\det B}$, and zero for zero rank. These costs are independent of the power by homogeneity. Indeed for genus two one has $10\deg\lambda=\delta_0+2\delta_1$ on the semistable base ([Cornalba–Harris formula as given in Liu, (1.5), (1.7), pp. 3–4](https://arxiv.org/pdf/1605.01803#page=3)); $\lambda$ here is the determinant Hodge bundle. The number of nonseparating nodes bounds the stated costs. By Picard–Lefschetz the tensor is the sum of squares of the coedges of the dual graph, with their thicknesses ([Wise, Corollary 4.7](https://arxiv.org/pdf/1912.04253); equivalently cut the smooth fibre at all vanishing circles, whose only relations are boundaries of the pieces, and lift graph cycles to dual loops). In graph rank one this gives the length of the cycle. In graph rank two, deleting bridges and suppressing subdivision vertices leaves two loops or a theta graph, giving determinants $ab$ or $ab+bc+ca$ in terms of chain lengths; the sum of lengths is at least the indicated square root. For two elliptic curves use the ordinary discriminant identity $12\deg\lambda=\sum n$ for semistable elliptic fibres $I_n$, adding both factors; the same inequalities hold. Finally sum over all eight labels before descent. At any point above $p$ the labels are permuted by transport, so their total cost is the sum for the eight local lattices at $p$ times the ramification index. The indices sum to the covering degree. Dividing now by eight times that degree bounds the sum downstairs of the local averages by $12\Delta$; no individual label need descend.

Here is the required averaging calculation. If $T$ on $M$ is unipotent and acts nontrivially unipotently on the discriminant, the **average** of the local costs across the eight extensions is at least one. It suffices to use $N=T-1$ on $M$, interpreted rationally on $M_l$; it squares to zero and is infinitesimally symplectic. In rank one write $N$ up to sign as $b' v\otimes\langle v,-\rangle$ with $v$ primitive in $M$. The divisibility of $v$ is 1 or 7. In the first case $b'$ is integral and the discriminant action trivial. In the other case $7b'$ is a nonzero integer. On the extension by $v/7$ the cost is $49|b'|$, on the other seven it is $|b'|$, giving the bound. In rank two let $I=(\operatorname{im}N)_{\mathbf Q}\cap M$. It is a primitive Lagrangian and the matrix of its pairing with a complementary integral basis has determinant of absolute value 7 by the determinant of $M$. Thus the absolute determinant of the rational symmetric coefficient tensor in this basis of $I$ is at least $1/7$: multiply by that pairing matrix to get the nonsingular integral matrix of $N:M/I\to I$. Exactly one extension enlarges $I$ by index 7, since $(I_{\mathbf Q}\cap M^*)/I$ has order 7. Its determinant bound is multiplied by 49. The average cost is at least $(\sqrt{21}+7\sqrt{3/7})/8>1$. This proves the averaging calculation. It applies also to any power satisfying the same two hypotheses, with costs then divided by that power.

Consequently $12\Delta\ge5-k$, by the five positive points with pure unipotence counted where applicable. Every other one of our eight points has strictly positive cost by the compulsory size-two block. If $k\ge1$, this contradicts $12\Delta\le6-2k$. If $k=0$, we need more than one extra unit from the three endpoints. If the remaining two eigenvalues at any endpoint are not both $+1$, the upper fraction bound improves to $\Delta\le1/3$, already impossible. Otherwise $T^2$ is unipotent at each endpoint, still nontrivial on the discriminant, so each adds at least $1/2$ on average. This gives $12\Delta\ge 5+3/2>6$, the final contradiction.

### Shorter bound for the exact multiplier

If the coefficient embedding itself is required to multiply the principal polarization by two up to an $E$-square, the formula for $\mathfrak a$ already makes its dyadic valuation odd, thus positive. Since 2 is inert, the complement must have rank at least six, i.e. $g\ge6$, with no $p_g$ hypothesis. The signed $D_s$ attains this among curves over the original $z$-line. The double-cover genus-three construction avoids this bound by putting the factor of two on **surface pullback**, not on the coefficient polarization.

The resulting explicit small correspondence is therefore to a square-two **summand** of a general-type surface. Neither the Jacobian calculation nor the quartic resolvent identifies that summand by an algebraic cycle with the primitive part of a Picard-one double plane.

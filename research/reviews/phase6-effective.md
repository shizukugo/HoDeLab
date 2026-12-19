# M72 · Independent review and sharper geometric estimators

The basic [effective contact argument](../reports/VI_EFFECTIVE_CONTACT.md) was checked by DihedralReview. The estimates below are refinements: the second review by ContactTransfer explicitly repairs the lower-dimensional-image argument and distinguishes finite flat multiplicity from geometric orbit size. Adopt that repair throughout. The final halving is an additional proposed improvement, not required by the main proof. No lower bound on the degree of every rational representative follows.

## DihedralReview · geometry of the jump

**M72 passes review.** The coincident-root determinant, weighted elimination, trace extension and specialization are valid. I obtain substantially smaller sufficient twists by removing the determinant boundary geometrically, and a separate lower bound from the rank of the supported Hodge structure.

| $d$ | $m$ | Revised sufficient twist before component selection | After component selection |
|---:|---:|---:|---:|
| 6 | 4 | 1,519 | 1,488 |
| 6 | 5 | 1,351 | 1,320 |
| 6 | 6 | 163 | 132 |
| 7 | 5, 7 | 44,065,651 | 44,047,248 |

These are proposed cohomological bounds, not effective Chow decompositions. The last column additionally uses the marking-rank arguments of M65/M69, including the weight-zero kernel-product certificate for order six.

## 1. Audit of the present proof

On the cone $f=L^2C$, $K\ne0$ forces exact degree $N$, since otherwise the last determinant row vanishes. Writing $g=\gcd(f,f')$, if $\deg g>k$, the syzygy $(f'/g,-f/g)$ fits the first two column ranges. Conversely $\deg g=k$ forces the stated simple double contacts and simple residual roots. The first columns then span exactly the multiples of $L$ through degree $3k+2$. The normal derivative of the anchored equation is multiplication by $\mu$ on the remaining columns modulo $L$, invertible because $R(x)\ne0$. Translation to the unanchored parameter does not change the determinant’s invertibility.

The two witnesses work, including the allowed weighted homogenization of the septic interpolation. In §4 the weighted polynomial path hits the general smooth image transversely. The independent shifted-square substitutions in the slopes indeed give $2^k$ transverse lifts. Homogenizing with the extra target coordinate, followed by perturbation, bounds isolated transverse solutions even in the presence of excess components. The leading-coefficient argument gives actual finiteness, not just generic finiteness. The arithmetic in the published table agrees with
$$
(2k+B_*)D_*+4d+7.
$$

The trace extension uses the correct graph closure in the projective $X$ factor. The specialization argument uses proper base change for the **divisor family**, not for its open complement.

## 2. The geometric simplification: no Jacobian boundary

For $\alpha\in B_m$, the trace $\beta=\pi_{W,*}\alpha$ is anti-invariant for $s\mapsto-s$, because this deck transformation is induced by $\tau$.

Consequently the contact family need not be smooth affine or étale over the marked point. Take the unanchored incidence with its **projective binary contact form** $[L]$, allow coincident roots and contacts at infinity, and impose only $f\ne0$ and nonsingular residual quadratic $C$. Resolve the selected unanchored incidence, and pull back the projective conic family. This is a smooth conic bundle over a smooth base. Its deck involution acts trivially on ordinary cohomology: the unit and the relative anticanonical class give the rational fiber basis by Leray–Hirsch.

On the evaluation open lying over $W_V$, the pullback of $\beta$ extends to this entire conic bundle by precisely M72’s graph closure. Thus it is invariant, but it is also anti-invariant. It vanishes. A proper generically finite evaluation onto $W_V$ suffices for the degree formula and injectivity; étaleness is unnecessary.

The intrinsic bad conics are those with square residual quadratic, equivalently **the whole binary polynomial $f$ is a square**. Singularities of the unanchored parameter, collisions of contacts, and ramification of evaluation do not by themselves require deleting divisors.

For sextics use all projective line directions through $q$, not merely one slope chart. The contact incidence through a marked affine point with $R(x)\ne0$ is projective in the direction and binary-contact parameters. After removing the completely split lines its conic evaluation is proper as required. Resolution of the unanchored base is also proper and does not change the generic degree.

## 3. Sextic split-line bound

For fixed $t$, write $R=H^2-4J$. On an affine line $\ell$ meeting $J\ne0$, complete splitting means
$$
(H+G)(H-G)=4J|_\ell
$$
for binary cubics after homogenization. For fixed $\ell,t,J$, there are finitely many factorizations up to one scalar. The restriction of $H$ ranges over all binary cubics, so this has codimension at least three. The space of unanchored lines and $t$ has dimension five; for general coefficients the split family has dimension at most two and its sweep dimension at most three.

Here is a direct weighted degree calculation. Use a general test parabola $q_i=q_i(t)$ of degree two. Put $h$ for the hyperplane on the direction $\mathbf P^2$, $l$ for the base $\mathbf P^1$ class, and
$$
E_r=\operatorname{Sym}^r(\mathcal O(h)\oplus\mathcal O(2l)).
$$
The binary sextic on the line is a section of $E_6$: its coefficient of order $j$ in the line variable has direction degree $j$ and base degree at most $2(6-j)$. On the lines-projectivization of $E_3$, the square condition is the zero of the globally generated rank-six quotient
$$
\pi^*E_6/\mathcal O(-2).
$$
The pushforward of its top Chern class is
$$
2^3(H+10l)(3H+6l)(5H+2l),\qquad H=h.
$$
Indeed the projective-bundle formula cancels the even roots of $E_6$ against twice the roots of $E_3$. The integral is **1,488**.

Only isolated solutions meeting the admissible open are counted. The dimension argument above ensures isolation there along a general parabola; global generation and perturbation bound their number without counting excess components on $J=0$. A reduced hypersurface of weighted degree $e$ meets a general such parabola in exactly $e$ transverse points. This bounds the divisorial sweep. Lower-dimensional bad images can be covered by the same proper-image argument, or included by the component-wise procedure of §6 below.

Adding M72’s $z_1Q_0DRJ$ gives twist **1,519**.

## 4. A much smaller cubic-fibration detector for orders six and five

For $m=6$, choose **one fixed partition** of the six root lines of $J$ into two triples, so $J=AB$ with $A,B$ cubics. On $W$ set
$$
v=(H+s)/(2A).
$$
Off $J=0$, this gives the cubic-surface family
$$
vH-v^2A-B=0
$$
in the three affine $Q$-coordinates over the smooth affine surface with coordinates $(t,v)$, $v\ne0$.

The trace $\beta$ lifts by graph closure to a resolution of the projective cubic family, unchanged over the regular open in question. On the open with no line of the cubic surface through the marked point, the fiber is smooth at that point: otherwise the quadratic and cubic Taylor forms have a common direction in $\mathbf P^2$.

Apply the **relative secant identity** of M15 with degree three, parameter projective space $\mathbf P^3$, and base this smooth affine surface. On the affine marked chart the second hyperplane class vanishes. The remaining term after applying the identity to the lift is pulled from $H^4$ of the affine surface, which is zero by [Andreotti–Frankel](https://doi.org/10.2307/1970034). This is a proof of support on the cubic line resultant; it does not require the entire family of cubic surfaces to be smooth.

The resultant of the Taylor forms of degrees $1,2,3$ has coefficient multidegrees $6,3,2$, hence weight at most $30$ in $(Q,z)$ and degree at most $22$ in $v$. Eliminate $v$ against its quadratic equation at the marked point. The resulting polynomial has weight at most
$$
2\cdot30+22\cdot6=192.
$$
It is not identically zero: fixing the value of $H$ at a general marked point fixes the two distinct $v$-values, while the remaining cubic Taylor coefficients vary freely, so both no-line conditions hold generically.

There is a compulsory factor $(AB)^5$. At a general root plane of $B$, the small solution for $v$ has order one. Eliminate a direction coordinate using the first Taylor form. At $v=0$ the cubic splits into planes and the remaining quadratic and cubic forms vanish identically in the tangent plane to that component. Both residual binary forms are divisible by $v$; their resultant therefore vanishes to order at least $3+2=5$. Interchanging $A,B$ and using $1/v$ gives the other factor. Division leaves weight at most **132**, hence twist **163** with the standard boundary.

For $m=5$, after a finite cover of the $t$-line, split $J$ into the product of its five root lines, and choose a pair and the complementary triple. The quadratic factor is homogenized by the infinity coordinate of the cubic surface. There are ten partitions. The same proof works on the smooth normalization of the root-selection curve, using the corresponding punctured line bundle for $v$. This base is affine of dimension two. Ramification is harmless since the proper degree formula replaces étale trace.

The eliminated polynomial is invariant under $A\mapsto\gamma A,\ B\mapsto\gamma^{-1}B$: the two resultant inputs transform as $\gamma^{-1}F(\gamma v)$ and $\gamma^{-11}Z(\gamma v)$, and the three resultant scaling exponents cancel. Thus the local weight-132 expressions after division glue independently of normalization of the two factors. They extend across root collisions by regular local factorization on the normalized cover and Gauss’s lemma, since the binary form multiplying $z$ is never identically zero at a projective $z$. Taking the product over ten partitions gives weight at most **1,320**, hence twist **1,351**.

## 5. Septic compactification and the two geometric boundary types

Use projective anchored coefficients
$$
[s:a_0:a_1:a_2:\beta_0:\beta_1:\beta_2]\in\mathbf P^6,
$$
and the curves
$$
Q=q+a\lambda+\beta^2\lambda^2,\qquad z_0=t+s\lambda
$$
with componentwise squares. Homogenize the restricted $R$ to degree fourteen. Keep the binary contact sextic projective.

When $(s,\beta)\ne0$, the unanchored curves have regular affine-reparameterization charts. Normalize $s=1,t=0$ when $s\ne0$, or $\beta_j=1$ and the $j$-th linear coefficient zero when $\beta_j\ne0$. These glue over $[s:\beta]\in\mathbf P^3$, with six remaining affine coefficients. The marked curve parameter is an associated affine-line bundle. Taking this incidence, its contact form, resolution and conic family implements §2 above. Thus only two boundaries are needed:

* full-square sections;
* $s=\beta=0$, a vertical line with additional contact at infinity.

For full-square sections with $s\ne0$, $H$ restricts to every binary septic, using the pure $z$-form. The factorization argument imposes seven conditions. If $s=0$ and $a,\beta^2$ are independent, $H$ varies over all polynomials through degree six, giving six conditions. If $a,\beta^2$ are dependent with $\beta\ne0$, write $Q=q+b(\lambda^2+c\lambda)$. A square root of the restricted $R$ is an eigenvector of $\lambda\mapsto-c-\lambda$. An invariant root gives a square already on the underlying vertical line. An anti-invariant root forces the involution to exchange the two factors $H\pm G$, fixing their relative scalar up to finitely many choices. This imposes four conditions on the four-dimensional space of cubic restrictions. These counts bound the relevant swept image dimension by three.

On a test parabola use $E_r=\operatorname{Sym}^r(\mathcal O(h)\oplus\mathcal O(l))$ over $\mathbf P^6\times\mathbf P^1$. The same square-bundle calculation gives
$$
\int 2^7\prod_{\substack{1\le j\le13\\ j\text{ odd}}}
(jh+(14-j)l)=352{,}377{,}984.
$$
Divide by eight for the three independent slope-square substitutions. This remains valid with a zero slope by flatness of squaring in a chart with $s$ or some $a_i$ nonzero. When $s=a=0$ the square is already a vertical-line square, since its constant term is nonzero. The resulting full-square bound is **44,047,248**.

For the vertical boundary write $f_7$ for the homogeneous degree-seven restriction to the line, with infinity coordinate $w$. The original binary form is $w^7 f_7$. Its sextic contact square divides it only in these two cases:
$$
f_7=L_3^2 C_1,\quad\text{or}\quad
 w\mid f_7,\quad f_7/w=L_2^2 C_2 .
$$
Indeed at least three of the six contacts must lie at infinity.

The expected dimension holds also here. At a finite root of multiplicity $n$, preserving the multiplicity forces first variations of the cubic $H$ to vanish to order at least $\lfloor n/2\rfloor$. For $H\ne0$ this follows by differentiating the root conditions. At $H=0$ the root is fixed among the roots of the nonzero $J$; on the corresponding multiplicity stratum either $H$ already vanishes to the required order, or differentiating $H^2-4J$ gives the stronger assertion. At infinity use $f_7=wH_3^2-4J_7$, giving the same count after the leading condition $J_7(\mathrm{direction})=0$. This leading condition cuts the direction space properly by smoothness of the original equation at the coordinate axis. Thus the two cases have respectively three conditions, or the leading condition plus two more.

For reproducibility of the last intersection numbers, take the roots of $E_r$ to be $x_j=jh+2(r-j)l$, $0\le j\le r$. On $\mathbf P_{\rm lines}(E_k)$ the factorization quotient is
$$
(E_r/\{\mathcal O(-2)\otimes E_{r-2k}\})\otimes\mathcal O(e l).
$$
Pushing its top Chern class down gives
$$
\sum_{i=0}^k
 \frac{\prod_{j\notin[2i,\,2i+r-2k]}(x_j+e l)}
 {(-1)^i i!(k-i)!(h-2l)^k}.
$$
For $(r,k,e)=(7,3,0)$ this is $840h^3+9296h^2l$. For $(6,2,2)$ it is $180h^2+1296hl$; multiply this by the additional $7h$. Hence the vertical contribution is at most $9296+9072=18{,}368$.

The combined twist is therefore
$$
44{,}047{,}248+18{,}368+35
=\boxed{44{,}065{,}651}.
$$

## 6. Rank-one component selection and a genuine lower bound

There is a useful additional implication of M65/M69 which does not require irreducibility of the entire character variation.

Fix a finite degree cutoff for candidate supporting divisors. Stratify the relative parameter spaces of their integral components, resolve in families, and discard the finitely many nondominating image closures. Through every remaining tuple the image
$$
E=\operatorname{im}\bigl(H^2(\widetilde D)(-1)\to H^4(X)\bigr)
$$
then varies locally as a rational Hodge subvariation by a local section of the stratum. Components of smaller dimension contribute only Tate classes.

Choose a rank-one marking $a$ with the invariant period surjection, subject to these finite open restrictions. If a divisor component detects $a$, Hodge projection onto its primitive Gysin image is nonzero, so rank one gives $a\in E$. Differentiating in the invariant directions gives $B_m^{1,3}\subset E$, and conjugation gives $B_m^{3,1}\subset E$. The orthogonal complement of $E\cap B_m$ in $B_m$ is now entirely of type $(2,2)$, hence zero by rank one. Thus **a single detecting component supports the entire $B_m$**. This condition persists on the local parameter section and specializes to all smooth members by M72 §6.

For sextic order six this uses only the weight-zero rank $46$ and $KV$ rank $1750$ in M65, not the false full-rank-400 assertion for that order. In particular the rank-one argument on the invariant germ still works.

Consequently the uniform twist need only be the largest of the individual bounds, not their sum. This also handles lower-dimensional residual closed supports: they cannot supply an essential non-Tate contribution.

Finally, any divisor supporting $B_m$ must satisfy
$$
\dim B_m^{3,1}\le
 h^0\!\left(S,\omega_S\right),
 \qquad S=D_{\rm red}\cap H_{\rm general}.
$$
Indeed its resolved components must supply that many holomorphic two-forms. Restriction of those forms to the resolved general hyperplane cut is injective: integrate $\omega\bar\omega$ against the pullback of the hyperplane form, positive on the dense regular locus. Trace of canonical forms embeds the resulting geometric genera into the dualizing sections of the reduced complete-intersection surface $S$.

For reduced twist $e$, $S\subset\mathbf P^4$ is a complete intersection of degrees $d,e$, so this upper bound is
$$
\binom{d+e-1}{4}-\binom{d-1}{4}-\binom{e-1}{4},
$$
with negative or insufficient upper indices interpreted as zero. In degree six the first two values are $10,30$; the character dimensions are $43,28,23$. In degree seven the first two values are $20,55$, while the character dimensions are $92,56$. Therefore:

* sextic order four requires $e\ge3$;
* sextic orders five and six require $e\ge2$;
* both septic orders require $e\ge3$.

For the selected generic rank-one markings, the component argument promotes these to exclusions for **any detecting divisor**, not merely supports already known to contain the entire variation. The annihilator condition alone does not give such a conclusion.

No repository edits or script executions. I evaluated the displayed finite intersection numbers by direct arithmetic.

## ContactTransfer · review of the refinement, required qualifications and one-sheet variant

**Verdict: the integrated M72 improvement is mathematically sound, with two proof details worth making explicit.** The conic argument, vertical compactification, intersection numbers, cubic pencils, and rank-one component selection survive independent review. I also obtain a further factor-two improvement for the cubic-pencil bounds.

| $d$ | $m$ | Sufficient twist after component selection |
|---:|---:|---:|
| 6 | 4 | 1,488 |
| 6 | 5 | **660** |
| 6 | 6 | **66** |
| 7 | 5, 7 | 44,047,248 |

The last two sextic improvements use the original $X$, rather than eliminating both sheets of $W$.

## 1. Conic jump and anti-invariant restriction

The determinant boundary really is unnecessary.

Let $\beta=\pi_{W,*}\alpha$, with $\alpha\in B_m$. The swap induces the deck transformation $\iota:s\mapsto-s$, so
$$
\iota^*\beta=-\beta.
$$
Over a resolution of the unanchored contact space, let $D_L$ be the relative degree-$k$ contact divisor on the projective parameter-line bundle. The normalized double cover is defined using the line bundle
$$
\mathcal O((k+1)\infty-D_L)
$$
and the residual quadratic section of its square. This formulation avoids any global choice of a monic contact polynomial.

A nonsquare residual binary quadratic has two distinct roots. The resulting projective conic bundle is smooth even when contact roots coincide, lie at infinity, or coincide with residual roots. The rational relative hyperplane class, or relative anticanonical class, supplies the fiber generator. Leray–Hirsch makes the deck action trivial on the **entire ordinary cohomology** of this bundle.

The graph closure in $X\times\mathcal C$ extends the particular pulled-back trace. Its restriction to the deck-stable evaluation open is consequently invariant and anti-invariant, hence zero. Proper generically finite evaluation gives injectivity by the degree formula, including over a noncompact smooth target. Neither affineness of the contact base nor étaleness of evaluation is needed.

The conic jump is exactly the full-square condition. A reducible conic can have a nontrivial anti-invariant component class, so deleting this condition is meaningful.

## 2. Septic compactification, normalization and stabilizers

The signed quadratic coefficients are legitimate. Under $\lambda\mapsto\rho+\eta\lambda$,
$$
\beta\mapsto\eta\beta,\qquad
a\mapsto\eta(a+2\rho\beta^2),\qquad
s\mapsto\eta s.
$$
On $s\ne0$ normalize $s=1,t=0$; on $\beta_j\ne0$ normalize $\beta_j=1,a_j=0$. These give regular unique gauges, including vertical double parametrizations. Retaining the signed $\beta_j$ is important here. The marked incidence is the associated parameter-line family, and resolving its unanchored base preserves properness over the admissible marked open.

For the full-square intersection count, division by eight is justified **on any chart with $s\ne0$ or $a_i\ne0$**. Fix that coordinate to one. The remaining substitutions $\beta_j\mapsto\beta_j^2$ are finite flat of degree eight, including the ramified zero-slope cases. The square equations descend in these charts, so their isolated intersection lengths acquire the full factor eight. This is not an assertion of eight distinct geometric points.

At $s=a=0$, the polynomial is even in the affine parameter and its constant term is nonzero. Any polynomial square root must therefore be even, so the underlying vertical line already has square restriction. This lies in the separately counted vertical boundary. No incorrect division at that stabilizer is needed.

The vertical boundary classification is correct. In the $s=\beta=0$ case the binary form is $w^7 f_7$. Six double contacts require either
$$
f_7=L_3^2C_1,\qquad\text{or}\qquad
w\mid f_7,\quad f_7/w=L_2^2C_2.
$$

There is a simpler rigorous replacement for the multiplicity-stratum derivative argument. For the first condition write
$$
wH_3^2-4J_7=L_3^2C_1.
$$
For fixed $[C_1]\ne[w]$, on the smooth conic $y^2=wC_1$,
$$
(wH_3+L_3y)(wH_3-L_3y)=4wJ_7.
$$
The right side is nonzero. There are finitely many divisor splittings, and the deck involution exchanges the factors, fixing their relative scalar up to finitely many choices. Thus $H_3$ has dimension at most one as $[C_1]$ varies. For $C_1=w$ ordinary factorization gives the same bound. This is codimension at least three in the four cubic coefficients.

Similarly the second condition gives at most two dimensions of $H_3$ by factoring on $y^2=C_2$; a square $C_2$ uses ordinary factorization. Together with $J_7(\mathrm{direction})=0$ this gives the required dimension bound.

The independent intersection calculations are:
$$
\begin{aligned}
8[H^2l](H+10l)(3H+6l)(5H+2l)&=1,488,\\
2^7[H^6l]\prod_{j\text{ odd}}(jH+(14-j)l)&=352,377,984,\\
352,377,984/8&=44,047,248.
\end{aligned}
$$
The two vertical classes give $9,296$ and $7\cdot1,296=9,072$, respectively. Hence the stated preliminary septic twist $44,065,651$ is correct.

## 3. Lower-dimensional images and component selection

One sentence needs strengthening: **properness alone does not imply containment of every lower-dimensional bad image in the divisorial image.** The rank-one selection argument repairs this without any additional degree estimate.

At the selected rank-one member let $E$ be the sum of the resolved Gysin images of the divisorial components of the bad locus. These are bounded-degree components, hence give local subvariations after the finite stratification exclusions. The remaining supports contribute only Tate classes. Therefore
$$
B_m^{3,1}\oplus B_m^{1,3}\subset E_{\mathbf C}.
$$
If $E\cap B_m\ne B_m$, its orthogonal complement in $B_m$ is entirely Tate and, by primitive rank one, is the line generated by the marking. But that complement is itself a local subvariation. The marking would stay Hodge along the entire invariant equation neighborhood, contradicting the invariant period surjection. Thus $B_m\subset E$.

Some single component must now pair nontrivially with the marking. Its Gysin image contains the ambient square, so Hodge projection and rank one put the marking itself in that image. Applying the invariant Higgs derivative and conjugation gives the whole character summand as claimed.

This justifies selection of the largest individual degree bound even in the presence of lower-dimensional exceptional images. The closed-support argument then specializes to every smooth member.

For order six, M65’s actual recorded blocks give weight-zero rank $46=2\cdot23$ and product rank $1750$. These suffice for the invariant rank-one argument. They do **not** prove actual full codimension 398 or 400.

## 4. Cubic pencils: the reported bounds hold, and can be halved

The relative M15 secant identity works over the smooth affine surface in the report. The projection from the no-line open is smooth by the two remaining Taylor equations on $\mathbf P^2$ at any hypothetical singular marked point. The graph resolution and proper base change are valid. The marked hyperplane class vanishes on the affine chart; the surviving base term belongs to $H^4$ of a smooth affine surface and vanishes.

The compulsory fifth power in the resultant is correct. At a generic root plane, after eliminating the linear Taylor equation, the two binary forms of degrees two and three both vanish modulo the root-plane parameter. Their resultant has vanishing order at least $3+2=5$. Likewise at infinity after reciprocal reparametrization.

However, eliminating both $v$-roots is not necessary. On the original quotient open the rational intermediate trace vanishes, giving the **global equality**
$$
\pi_W^*\beta=2m\alpha.
$$
It may subsequently be restricted to any open, not necessarily a swap-stable one.

Write the positive-frequency binary form as $P=a(u)b(u)$, with degrees $3,3$ for $m=6$, or $3,2$ for $m=5$ over the partition curve. Put
$$
A=a(u)a(v),\quad B=b(u)b(v),\quad D_*=a(u)b(v).
$$
The chosen cubic parameter pulled back to $X$ is
$$
\eta=\frac{H+s}{2A}=-\frac{b(v)}{a(u)}.
$$
Thus use the three Taylor forms in the $Q$-direction
$$
T_j=D_*H_j+b(v)^2A_j+a(u)^2B_j,\qquad j=1,2,3.
$$
Their effective homogeneous degrees are $12-2j$. Their resultant has degree
$$
6\cdot10+3\cdot8+2\cdot6=96.
$$
It is divisible by $D_*^5$: at a generic root of $a(u)$, the three forms reduce to the Taylor forms of the split cubic $A$ at a point on one of its planes; similarly for $b(v)$ and $B$. The same binary resultant calculation applies. Division removes degree $30$, leaving **66**.

For $m=5$, on the normalized partition curve the two coefficient line bundles have product $\mathcal O_{\mathbf P^1_z}(1)$ pulled back. The displayed $T_j$ and $D_*$ are invariant under the reciprocal factor rescaling, so the quotient glues. Regularity through collisions follows by Gauss’s lemma over each normalization DVR, since both binary factors are primitive there. Norm along the degree-ten partition cover gives degree **660**. Equivalently use the norm over $z\ne0$ and extend the resulting section over its codimension-two complement on smooth $X$.

Generic nonvanishing follows from free variation of the cubic Taylor coefficients of $H$ with its marked value fixed, exactly as in the original resultant proof. Ramification of the partition curve is harmless.

The resulting preliminary twists are $97$ and $691$, respectively, after adding the standard boundary of degree 31; component selection reduces these to $66$ and $660$.

## 5. Lower bounds

The geometric-genus argument is valid. Restriction of holomorphic two-forms from a resolved divisor component to its general hyperplane surface is injective by positivity of the hyperplane pairing. Proper birational trace injects the resulting canonical sections into the dualizing sections of the reduced complete-intersection surface. The Koszul calculation gives
$$
\binom{d+e-1}{4}-\binom{d-1}{4}-\binom{e-1}{4}.
$$
This yields precisely the proposed lower bounds $3,2,2$ for sextic orders $4,5,6$, and $3,3$ for the septic orders. Promotion from entire-summand supports to arbitrary detecting divisors requires the selected rank-one and subvariation hypotheses; it does not follow from the annihilator condition alone.

**Conclusion:** retain the integrated theorem, explicitly supply the lower-dimensional-support argument, and distinguish finite-flat intersection multiplicities from geometric orbit cardinalities. The improved cubic bounds above require no additional period-rank assumption.

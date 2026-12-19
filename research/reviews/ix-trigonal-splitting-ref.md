# IX.123a · Audit and strengthening: every rational complementary direction

I find the asserted lift valid, including algebraicity on the geometric generic fibre. In fact the open-set qualification on directions is unnecessary: **every nonzero rational sum-zero six-tuple works**, with the given ordering. For each direction the attainable ordered branch configurations are Zariski dense in $M_{0,6}$. One can work over number fields. These are algebraic one-parameter families, not necessarily pencils over a rational base. There is no inference of a K3 model, a prescribed active differential or real multiplication.

One can even require the two factors to have **full product generic Hodge group and full connected geometric monodromy $\mathrm{Sp}_8\times\mathrm{Sp}_6$**, so the geometric generic endomorphism algebra is exactly $\mathbf Q\times\mathbf Q$. The rational Hodge conjecture for all powers of very general smooth fibres and their Jacobians then follows by symplectic invariant theory; the same holds at all but finitely many closed points of each bounded degree. Sections 7–10 below give the extra argument. These conclusions concern a choice of lifts, not all lifts.

## 1. Family, normalization and Hodge equations

A global semistable model makes the charts particularly transparent. Set $y=sr$; in $\operatorname{Tot}\mathcal O_{\mathbf P^1}(3)$ the monic-up-to-constant equation is
\[
                   2y^3-b y-s d=0.
\]
It is finite flat over the $u$-line completed to $\mathbf P^1$, hence proper and projective, with $s=0$ the zero section and $2y^2=b$. These are smooth, meet transversally at precisely the six simple zeros, and the $s$ derivative $-d_i$ is a unit there ($d_i=d(u_i)$). Thus $q=(2y^2-b)/d$, $v_1=y$ give $qv_1=s$ and $q=1/r$ off the centre near each node. At infinity use $u^{-1},y/u^3$ and the three limiting roots $0,\pm1/\sqrt 2$. This proves no extra end twists or components, and connectedness of nearby fibres follows by smoothing the connected dual graph. The discriminant is proportional to $4b^3-54s^2d^2$, with three simple zeros near each $u_i$ by scaling by $s^{2/3}$ and none lost at infinity. The genus is $2+5=7$, also by Riemann–Hurwitz. The residues are regular at the simple branch points by changing implicit derivative, and $\eta$ has order four at each point at infinity, so the seven displayed forms are regular and independent by the degree-three function field. In particular this is a nonhyperelliptic trigonal locus (canonical ratios include $u,r$). If $D$ is the trigonal pencil, $K=4D$ and $2D$ is an odd theta characteristic with exactly three sections: $f_*\mathcal O_C=\mathcal O\oplus\mathcal O(-3)\oplus\mathcal O(-6)$ by the monic equation.

Use the half-turn with the *other parameters fixed* in the ambient marked family. It fixes the five-dimensional loop span, negates the genus-two quotient by the hyperelliptic involution, and is trivial on the dual crossing quotient. Its square has logarithm the six simultaneous twists with squares of the nilpotent zero. Exchanged lift differences are genuinely negated, not just modulo the loops: over compact paths avoiding the six roots the large sheets have uniform convergent expansions, and transport exchanges the two lifts. They surject to the genus-two homology by twice the identity and span the whole minus space by dimension. The two generalized sign spaces are symplectic orthogonal. Positive small-side loop orientations give the single relation $\sum\gamma_i=0$; crossing vectors are precisely sum-zero tuples by paths between the necks. Hence the pairing between $\sum m_i\gamma_i$ and the crossing with counts $n_i$ is the dot product up to one common sign. Projection to plus and rational isotropization change no counts. The full-turn nilpotent sends a crossing to its loop vector up to this sign.

With $M=R^\perp\cap H$, the $M$-loop and $M$-crossing space is nondegenerate of dimension eight. The rational mixed shifts of the crossings extend to symmetric shifts on all of $H$, preserving the symplectic basis and the nilpotent. The four normalized forms annihilate its symplectic complement exactly under the twelve equations: the $R$-loop and one handle Lagrangian are already killed, the eight remaining handle periods and four shifted $R$-crossings are the rest. Their span and its conjugate are disjoint by positivity and fill the annihilator. Conversely a Hodge splitting gives these very forms by Lagrangian normalization. The assertion is about a flat projector on the **solution locus**, not a Hodge projector at arbitrary ambient points.

## 2. Handle periods and the finite checks

In the basis with $srQ\eta$ the normalization matrix at zero is block diagonal up to ordering, with the interpolation isomorphism $P\mapsto(P(u_i)/b'(u_i))\in H_\mathbf C$ and the invertible Lagrangian period matrix on $v^2=b$. Half-turn parity gives (4) of IX.123. On compact handle lifts,
\[
 r_\pm=\pm v/(\sqrt2s)+d/(2b)+O(s),\quad
 \Delta\eta=(3\sqrt2/2)s\,d\,du/v^5+O(s^3),\quad
 \Delta(r\eta)=-(\sqrt2s)^{-1}du/v+O(s).
\]
Thus after division by $s$ the class to kill is $P d\,du/v^5$ modulo holomorphic forms, the unknown $Q$ contributing $-Q\,du/(3v)$ after a common rescaling. There are no residues (even powers times $dz$ at $z^2=u-u_i$), and the worst degree at infinity is $4+9+2-15=0$ in pole order. Subtracting the holomorphic part with the same Lagrangian periods identifies the quotient with the two other periods. Equivalently, pairing against $du/v,u\,du/v$ identifies it with two coordinates by the perfect symplectic pairing modulo the holomorphic Lagrangian. At a root let $V_i=b'(u_i)$, $\sigma_i=\sum_{j\ne i}(u_i-u_j)^{-1}=b''(u_i)/(2V_i)$. The principal coefficients for $F=P d$ are $2 V_i^{-5/2}(F_i,F'_i-5\sigma_i F_i/2)$ at $z^{-4},z^{-2}$, while $Q\,du/v$ uses $2V_i^{-1/2}(Q_i,Q'_i-\sigma_i Q_i/2)$ at $1,z^2$. Using the primitive with multipliers $-1/3,-1$ gives (5) up to a common constant. The identification of the period equations with this pairing at $s=0$ is by invertible maps depending on the roots; this does not affect the differential in $d$.

I independently get modulo $101$ at the printed six roots and $R,c$ the determinant $23$, coefficients $(30,92,58,38,93,6,39,86,88,28)$, and values $(87,43,58,53,76,26)$. Using the closed formula below rather than differentiating the linear solve gives the same four derivative rows
\[
 (89,37,77,44,33,45),\ (87,30,4,98,47,1),\ (24,23,55,28,91,13),\ (83,68,15,99,6,57)
\]
and determinant $25$ in the stated order. In particular the derivative includes varying the evaluation point. The rank-one right side (6) vanishes on $M$, and fixing its values on the vector $R$ for the two rows gives a transverse algebraic slice. Invertibility in $d$ on the unrestricted ten equations implies precisely the required eight-by-eight invertibility on this slice. At $s=0$ the solution for varying roots is (6), so the derivative used for the last four equations is along the solved handle locus, not at fixed coefficients.

## 3. Logarithms and graph map

At $s=0$ the forms on the components are $\sum m_i d\log(u-u_i)$ and $-\frac12\sum m_i d\log(u-u_i)$ pulled to the double cover. The coefficient of $srQ\eta$ vanishes at zero, so there is no independent holomorphic tail correction. At the node one has exactly
\[
 \eta=\frac{dq/q}{b'+q d'},\qquad s^2r=qv_1^2
\]
by differentiating with $s$ fixed. The loop sets the constant Laurent term to $m_i$ for all parameters. On $qv_1=s$ each off-diagonal monomial $q^a v_1^b$ in the multiplier of $dq/q$ has primitive $q^a v_1^b/(a-b)$; on a smaller bidisk these sum normally, also at the moving annular endpoints with one coordinate fixed. The diagonal terms sum to $m_i$, hence only $m_i\log s$ occurs. This proves the holomorphic extension after subtraction, jointly in the nearby parameters. The off-node parts use compact paths and holomorphic endpoints.

Entering from the small component adds the constant of its primitive minus the large constant, plus $m_i\log s$. The coordinate derivatives are $-d_i/V_i$ in $q$ and $2/V_i$ in $v_1^2$, so modulo $2\pi i\mathbf Q$ the contribution is
\[
 m_i\log s + m_i\log(-d_i/V_i)+\tfrac12 m_i\log(2/V_i)
              +\tfrac32\sum_{j\ne i}m_j\log(u_i-u_j).
\]
Endpoint base constants cancel by $\sum R_i=0$. The graph logarithm and common $\log 2$ term cancel by $R\cdot m=0$. Reversing pair differences adds only rational multiples of $2\pi i$; the same is true at the limit of rational path corrections, by the logarithmic primitives on both components, and the prescribed edge periods. Thus twice the unscaled integral exponentiates at zero to (7) up to a locally constant root of unity. For integral $m,R$, torsion of this value is **equivalent** to rationality of (3): $e^{2I}$ torsion implies $2NI\in 2\pi i\mathbf Z$ for some $N$. Working on a basis of the integral kernel gives a well-defined four-torus map. An open full-rank locus has constructible dominant image containing an open; use Zariski density, not Euclidean density, of torsion. Choosing torsion in that image and retaining a good preimage is sufficient. The same argument on *every* nonempty open gives Zariski density of the admissible central parameters. The implicit function theorem then solves the twelve equations at once by the two invertible diagonal blocks after elimination, giving the actual smooth one-dimensional Hodge germ for $s\ne0$.

## 4. Algebraization and specialization

The Hom argument works. More explicitly, use the algebraic slice on the smooth-fibre locus, and the relative Hom spaces of the Jacobian obtained as locally closed graph and group-law loci in relative Hilbert schemes. There are countably many finite-type pieces with discrete fibres (rigidity), and on each small connected analytic chart the universal homology action is constant in the marking. A common denominator times the rational orthogonal projector gives an integral lattice map, hence a complex torus homomorphism on the Hodge germ and an algebraic homomorphism by projectivity. Its local images cover the germ. Every such image is inside the one-dimensional smooth Hodge locus for this exact action. A discrete-fibre holomorphic map into that locus has source dimension at most one; countably many isolated points cannot cover it. A positive-dimensional branch therefore gives a nonconstant map, hence an open arc after normalization. At its chosen point all other local branches on that Hom space carry the same action by continuity, so an algebraic component there really has dimension one. Its algebraic image closure contains the whole connected solution graph approaching zero by the identity theorem. This avoids inferring algebraicity of an arbitrary disk in a higher-dimensional algebraic locus.

Normalize an image curve and the dominating Hom curve, taking the latter's finite function-field extension. Choose the lift of the specified analytic arc: on the normalized base, after deleting the finite exceptional and branch sets, there is a finite covering, and one can continue the selected sheet along the parametrized solution to the punctured end. The action stays the marked one by flatness (the projector commutes with full-turn monodromy); after finite ramification continuation closes. Thus it is the correct projector also at the chosen end. The polynomial identities, Rosati self-adjointness and generic ranks hold by the universal homomorphism on the dense arc. More strongly the parameter slice, Hom spaces, and all their geometric irreducible components can be taken over $\overline{\mathbf Q}$: the slice uses rational $R,c$ and fixed rational roots, and irreducible components over an algebraically closed field remain so on extending to $\mathbf C$. The good preimage of torsion can also be taken algebraic (the four-variable map has invertible differential there). By finite presentation the curves, family, endomorphism and marked end descend to some number field. This makes no claim of definition over $\mathbf Q$.

The twist ranks on the two invariant subspaces are four and one, and any additional local ramification just multiplies the logarithm. The limiting abelian quotient is the genus-two Jacobian on the threefold factor up to isogeny, by the normalization sequence or $\operatorname{Gr}^W_1$. The marked semistable model has six thickness-one nodes before any extra ramification; after ramification the stable central curve is unchanged, whereas a regular semistable resolution can subdivide the edges. Infinite unipotent monodromy precludes isotriviality on either factor. A finite extension to choose a curve point suffices for the Abel–Poincaré divisor realization; its closure in a smooth projective fibred surface squared has dimension two and codimension two, supported over the base diagonal. This last assertion concerns the generic relative Jacobian, not the transcendental cohomology of the surface.

## 5. An inverse for the handle calculation valid at every distinct sextuple

Here is a simplification that also permits a uniform direction argument. Throughout, $R\ne0$, $\sum R_i=0$; the notation $R=0$ below is used only to calculate the kernel. Set
\[
 W_i=R_i(c_0u_i-c_1),\quad f_i=2d_i/V_i^2,\qquad
 \alpha=-\tfrac1{12}\sum_i\sigma_i W_i,\quad
 \beta=\tfrac1{12}\sum_i(u_i\sigma_i-5)W_i.
\]
Then $A$ of (5) is **always invertible** and its solution for the rank-one right side (6) has
\[
                         f_i=W_i+\alpha u_i+\beta.                    \tag{A}
\]
Indeed write the left side as $A(P,Q)$ for $\deg P\le4$, $\deg Q\le1$, and put
\[
 L(F)=\sum_i(3F_i' d_i+3F_i d_i'-8\sigma_i F_i d_i)/V_i^3
                    \quad(\deg F\le5),\qquad
 \ell(F)=\sum_i R_i F_i/V_i.
\]
Then $A(P,1)=L(P)$ and $A(P,u)=L(uP)-\sum_i P_i f_i/V_i$. Comparing the two for $\deg P\le3$ shows $\sum_i P_i(f_i-W_i)/V_i=0$. By interpolation the annihilator consists exactly of $\alpha u_i+\beta$. Comparing the top degree as well gives $L(F)=c_0\ell(F)+\alpha[u^5]F$. The sums of residues of $d\,du/b^2$ and $u d\,du/b^2$ vanish with no term at infinity. Substitution gives
\[
 L(b')=2\sum_i\sigma_i f_i,\qquad L(ub'-6b)=\sum_i(2u_i\sigma_i-9)f_i.
\]
On the right-hand side of the prescribed functional these are $6\alpha$ and $\sum W_i+\alpha\sum u_i$. Now $\sum\sigma_i=0$, $\sum u_i\sigma_i=15$, $\sum u_i^2\sigma_i=5\sum u_i$, by pairing terms. This gives exactly the displayed $\alpha,\beta$. For the homogeneous system put $R=0$: then all $d_i=0$, so $d=bG$ with $\deg G\le3$, and $0=L(F)=3\sum_i F_i G_i/V_i^2$ for every $F$ through degree five. Hence $G=0$. The operator is square, proving both assertions. In particular on the nonvanishing locus
\[
 H_i=(f_i^2/4)^{R_i}\prod_{j\ne i}(u_i-u_j)^{R_i+3R_j}.             \tag{B}
\]

## 6. Dominance for every rational direction

Take $c=(0,-1)$ instead of $(1,7)$, so $W_i=R_i$. Work up to a permutation and common scaling of $R$ for the rank test: scaling multiplies the logarithmic derivative by that scalar and preserves the annihilator. Clear denominators before using characters. We first treat orders of the entries for which, writing $S_j=R_1+\cdots+R_j$,
\[
 |R_1|=\max_i|R_i|>0,\quad |R_2|<|R_1|,\quad R_5\ne R_6,
 \quad 3S_2+4R_3\ne0,\quad 3S_3+5R_4\ne0.                            \tag{C}
\]
Fix $u_1=0,u_6=1$ and make the birational substitution
\[
 (u_2,u_3,u_4,u_5)=(\lambda_2\lambda_3\lambda_4t,\lambda_3\lambda_4t,\lambda_4t,t).
\]
Use the corner $\lambda_2=\lambda_3=\lambda_4=0$ with $t\ne0,1$. This is only to prove nonvanishing of a rational differential, not the centre used for smoothing. By (A), $u_2\alpha\to (R_1-R_2)/12$ and
\[
 12\beta\to B(t)=R_2+2R_3+3R_4+4(R_5+R_6)+(tR_5-R_6)/(t-1).
\]
Thus $12f_1\to L_1=12R_1+B(t)$, $12f_2\to L_2=L_1-11(R_1-R_2)$, and $12u_2 f_i/u_i\to R_1-R_2$ for $i\ge3$. These are regular limits, by factoring the larger coordinate out of each difference. $L_1$ is nonconstant with simple pole at $1$ and has a simple zero away from $0,1,\infty$: its values at $0,\infty$ are $8R_1-3R_2-2R_3-R_4+R_j$ with $j=6,5$, both nonzero by maximality. $L_2$ does not vanish there. In particular all $f_i$ are nonzero at general nearby parameters.

In (B) replace $f_i$ by $u_2 f_i$; this adds only a multiple of $R$ to each logarithmic derivative and changes no $M$-character. The $\lambda_\ell\partial_{\lambda_\ell}$ derivative vectors of $\log H$ at the corner are
\[
       e_{\ell,i}=\mathbf1_{i\le\ell}\big((\ell-2)R_i+3 S_\ell\big),\qquad \ell=2,3,4.
\]
Indeed every internal difference on the first $\ell$ roots contributes exponent one there and the normalized $f_i$ contributes one on exactly those roots. With $\mathbf1,R$ these vectors have rank five: the last two positions separate $\mathbf1,R$; the pivots on positions $2,3,4$ are $3S_2,3S_2+4R_3,3S_3+5R_4$. A nonzero annihilator $m$ of these five vectors has $m_1=-m_2\ne0$ by the same pivots. The limiting $t$ differential of $\sum m_i\log H_i$ has a nonzero residue $2m_1R_1$ at the zero of $L_1$: the other factors can have zeros or poles only at $0,1,\infty$ or the distinct zero of $L_2$. Consequently the fourth derivative is independent at general $t$. This proves full rank at some actual distinct roots.

For completeness the following elementary enumeration shows that (C) misses at most six projective permutation classes. Scale $R_1=1$, others in $[-1,1]$. If all entries are extreme, there are three of each sign. Otherwise choose $R_2$ interior. For the remaining four entries of sum $a=-S_2\ne0$, one wants an ordering $(b,c,d,e)$ with $d\ne e$, $4b\ne3a$, $2c\ne3(d+e)$. Any quartet with at least three distinct entries works: if all distinct choose $b$ avoiding $3a/4$, then at most one of the distinct last three choices of $c$ fails. For $(x,x,y,z)$ with three distinct values, choose $b=x$ if possible; otherwise choose $b=y$ or $z$ and $c=x$. Failure of both would force $x=-3z=-3y$. When the five entries after $R_1$ have at least four distinct values, any interior removal leaves at least three. When they have exactly three, an interior repeated entry exists: in the $(3,1,1)$ pattern a tripled extreme contradicts the sum $-1$ and distinctness; in the $(2,2,1)$ pattern two doubled extremes force the singleton to be $-1$. Remove that repeated interior entry.

For two values among the five, write them as $x^4,y$ or $x^3,y^2$ (superscripts mean multiplicities). Outside the all-extreme case $x$ is interior by the sum $-1$. Remove $x$. For $x^3,y$ the only usable choice is $b=c=x$ and failure means $5x=-3y$ or $x=-3y$. For $x^2,y^2$, take $b=x,c=y$; failure means $x=-3y$ or $y=-3x$. Solving with the respective sums, and adding the constant-five and all-extreme cases, gives the complete short list below. At $u=(-3,-2,-1,1,2,3)$ and $c=(0,-1)$ the table gives $f$ and the determinant of the matrix with rows $\mathbf1,R,\partial_{u_3}\log H,\ldots,\partial_{u_6}\log H$, modulo $101$:

| $R$ | $f$ | determinant |
|---|---|---:|
| $(5,-1,-1,-1,-1,-1)$ | $(29,35,47,71,83,95)$ | 40 |
| $(1,1,1,-1,-1,-1)$ | $(41,95,48,53,6,60)$ | 38 |
| $(11,-3,-3,-3,-3,1)$ | $(30,36,56,96,15,39)$ | 77 |
| $(7,-3,-3,-3,-3,5)$ | $(74,68,72,80,84,96)$ | 9 |
| $(7,-3,-3,-3,1,1)$ | $(75,47,29,94,80,62)$ | 93 |
| $(3,1,1,1,-3,-3)$ | $(84,23,65,48,86,27)$ | 67 |

To reproduce the table differentiate (A) using $\delta\sigma_i=-\sum_{j\ne i}(\delta u_i-\delta u_j)/(u_i-u_j)^2$, $\delta W_i=0$, and use $2R_i\delta f_i/f_i+\sum_{j\ne i}(R_i+3R_j)(\delta u_i-\delta u_j)/(u_i-u_j)$ from (B). All displayed denominators are nonzero. This finishes dominance for every direction. Undo any permutation on the ordered labels. The same slice, torsion and algebraization proof as IX.123 now applies, with the indicated pair of roots fixed at rational values. The root slice dominates $M_{0,6}$ since affine transformations can position the two fixed marks, so the torsion-preimage density in §3 gives Zariski dense ordered stable configurations for each direction, hence also dense limiting genus-two moduli. Since an algebraic curve in $\overline M_7$ not contained in the boundary meets it in only finitely many points, this produces infinitely many distinct moduli curves for each such direction.

## 7. No unwanted graph relations: an independence lemma

Keep $c=(0,-1)$ and take $R$ integral. Write $\mathcal S$ for the lattice of symmetric integral six-by-six matrices $Z$ with $Z\mathbf1=0$ and $\operatorname{tr}Z=0$. Put $z_i=Z_{ii}$ and
\[
 g_Z=\prod_i f_i^{2z_i}\prod_{i<j}(u_i-u_j)^{z_i+z_j+6Z_{ij}}.         \tag{D}
\]
This is multiplicative in $Z$. If $m_1,\ldots,m_4$ is an integral basis of $M\cap\mathbf Z^6$, put $Z_j=m_j R^t+R m_j^t$. The four $y_j=g_{Z_j}$ are the **squares** of the four mixed characters of (B). For any $Z\in\mathcal S$ supported on $M$ (equivalently $ZR=0$), the limiting regular crossing form $T_0$ on $M$, normalized by $2\pi i$ and after any rational symmetric crossing shift, satisfies
\[
                     \exp(4\pi i\, T_0[Z])=\zeta\,g_Z,                 \tag{E}
\]
where $\zeta$ is a root of unity and brackets contract the bilinear form with a tensor. Indeed §3 applies to a general crossing $n$, after subtracting $(m\cdot n)\log s$. Doubling the regular integral gives diagonal logarithms $2\log d_i-3\log V_i=\log V_i+2\log f_i-2\log 2$ and off-diagonal logarithms $3\log(u_i-u_j)$ up to a scalar matrix and rational multiples of $2\pi i$. Trace zero removes the scalar. By bilinearity this gives (E), including for integral $Z$ expressed as a rational combination of products in a chosen basis. With the opposite crossing orientation invert (E), which changes nothing below.

**Lemma.** On the four-root slice used in §6, the map $Z\mapsto d\log g_Z$ is injective over the constant field in characteristic zero or in every sufficiently large prime characteristic (depending on $R$). Here extend the displayed logarithmic derivative linearly in the entries, subject to the equations of $\mathcal S$. This is linear independence over constants, not over the function field.

Indeed $f_i$ is invariant under simultaneous affine changes of the roots by (A), and the total exponent of the differences in (D) is $2\operatorname{tr} Z=0$. Thus a zero differential on the slice is zero on the full six-root space. We can take residues at every pair collision $u_a=u_b$. Keep the characteristic large enough to preserve distinct values of the entries of $R$, and larger than $11$. The formula
\[
 12 f_i=12R_i+\sum_{j<k}
       \frac{(u_j-u_i)R_j-(u_k-u_i)R_k}{u_j-u_k}                     \tag{F}
\]
shows the following orders at a generic pair collision.

* If $R_a\ne R_b$, each $f_i$ with $i\notin\{a,b\}$ has a simple pole, and $f_a,f_b$ have nonzero finite values provided the four remaining weights are not all equal. In fact two different remaining weights create a pole of that restricted value at their own further collision, proving it is not identically zero.
* If $R_a=R_b$, every $f_i$ has a nonzero finite value generically. For $i=a,b$ use the same argument, or, if the other four weights equal $y$ and $R_a=R_b=x=-2y$, the value of $12 f_i$ is $13x+14y=-12y$. For an outside $i$, regard the equal pair as one mark of multiplicity two. Two different weights on the remaining marks excluding $i$ again create a pole at their further collision (the cross terms are counted with their multiplicities). If all weights except $R_i$ equal $x$, then $R_i=-5x$ and $12f_i=-45x$.

Consequently $d\log g_Z=0$ implies
\[
 Z_{ab}=-(z_a+z_b)/6\ \ (R_a=R_b),\qquad
 Z_{ab}=-(z_a+z_b)/2\ \ (R_a\ne R_b)                                 \tag{G}
\]
except that we omit the second equation if the other four weights are equal. The second formula uses $\sum z_i=0$. In any row $i$ without omissions, for the block $C$ of equal weights containing $i$, of size $h$, the row sum reads
\[
                    (h-5)z_i+\sum_{j\in C}z_j=0.
\]
If the block has no omissions, summing gives $(2h-5)\sum_{j\in C}z_j=0$, so all those $z_i$ vanish for $h<5$. This proves the assertion unless the multiplicities are $4,1,1$ or $5,1$. In the former case the block of four has zero diagonal, and the two singleton rows give $z_a=Z_{ab}=z_b$, hence zero by trace. In the latter case translate the exceptional mark to $u_6=0$ and write the other weights $x$. Then $f_i=x(9/4-u_i\sum_{j=1}^5 u_j^{-1}/2)$ for $i\le5$ and $f_6=-15x/4$. Each of the first five has its own simple zero divisor away from all collisions and the other zeros: solve $u_i\sum_{j\ne i,j\le5}u_j^{-1}=7/2$. Hence each $z_i=0$ there by taking residues, then $z_6=0$ by trace. Once the diagonal is zero, the pair differences alone in (D) force every off-diagonal entry to vanish. This proves the lemma.

## 8. Teichmüller selection and an absolutely simple tail

The following step avoids using Baire category on the countable set of torsion parameters. Take a sufficiently large prime $p\equiv1\bmod 5$, not dividing $R\cdot R$, preserving §7 and the nonempty full-rank open of §6 after reduction. Shrink the latter over $\mathbf Z_{(p)}$ so that the $f_i$ and differences are units and
\[
                         y:X\longrightarrow\mathbf G_m^4
\]
is étale, using the four squared mixed characters. We may work on any prescribed nonempty rational open of the root slice, taking $p$ large enough depending on it. There is a unique Frobenius lift $\Phi$ on $X\bmod p^2$ satisfying $\Phi^* y_j=y_j^p$: this is the infinitesimal lifting property of the étale morphism for the absolute Frobenius on the special fibre. For each unit $g$ put
\[
 D(g)=\frac{\Phi^*g/g^p-1}{p}\pmod p .
\]
It is additive on products and therefore only depends on the exponents modulo $p$ for a monomial. If $d\log g=\sum a_j\,d\log y_j$, with regular coefficients locally by étaleness, then
\[
                   dD(g)=\sum(\bar a_j^p-\bar a_j)\,d\log y_j.         \tag{H}
\]
This follows by logarithmically differentiating $\Phi^*g=g^p(1+pD(g))$ modulo $p^2$ and dividing by $p$; the relative differential module is free locally. Thus if $D(g_Z)$ were identically zero, all $\bar a_j$ would lie in $\mathbf F_p$, and §7 would force $\bar Z$ into the span of the four mixed $Z_j$.

For every nonzero reduction of a tensor $Z\in\mathcal S$ with $ZR=0$ this is impossible: $(mR^t+Rm^t)R=(R\cdot R)m$ for $m\in M$. There are only finitely many reductions to consider, so on a nonempty open $X^*$ of the special fibre **all** these $D(g_Z)$ are nonzero at once. In fact the same argument works for the larger complementary space $ZR\in\mathbf Q R$ by excluding any additional bad lattice primes.

Choose $\bar x\in X^*(\overline{\mathbf F}_p)$ at which the genus-two Jacobian is geometrically simple. Here are details of existence. The ordered root slice dominates genus-two moduli, and thence the moduli of principally polarized abelian surfaces by Torelli and dimension. The image of this open therefore contains a nonempty open. There is an absolutely simple ordinary abelian surface over $\overline{\mathbf F}_p$: use the Jacobian of $v^2=u^5-1$. For $p\equiv1\bmod5$ the Cartier–Manin matrix is diagonal invertible (the coefficients of $(u^5-1)^{(p-1)/2}$ at $p-1,2p-2$ are nonzero, those at $p-2,2p-1$ vanish). The order-five automorphism embeds $\mathbf Q(\zeta_5)$ in its endomorphism algebra, since the quotient has genus zero and the norm operator vanishes. A nonsimple ordinary surface is isogenous to two ordinary elliptic curves. For nonisogenous curves the endomorphism algebra is a product of imaginary quadratic fields, impossible. For isogenous curves it is $M_2(K)$ with $K$ imaginary quadratic. The cyclotomic field has only a real quadratic subfield, so adjoining the central $K$ would embed a degree-four field over $K$ in $M_2(K)$, also impossible. Now use [Chai's density of ordinary Hecke orbits, Chai–Oort Theorem 1.8](https://www2.math.upenn.edu/~chai/papers_pdf/HO-Goe84.pdf#page=4): the isogeny class of this principally polarized ordinary point is Zariski dense in the principally polarized surface moduli. This gives the desired $\bar x$.

Take a finite residue field $k$ of definition, and lift $\bar x$ uniquely to $x\in X(W(k))$ with $y_j(x)$ the Teichmüller lifts of their residues, by Hensel's lemma. The point is algebraic over $\mathbf Q$ since the fibre of an étale finite-type map over these algebraic roots of unity is zero-dimensional. The genus-two Jacobian there is absolutely simple by good reduction and injectivity of specialization of endomorphisms, including after finite extension. Moreover $\Phi(x)$ modulo $p^2$ is Witt Frobenius applied to $x$, by the uniqueness of the lift with these coordinates and this reduction. If $g_Z(x)$ is torsion, it is a Teichmüller unit (the unramified field contains no nontrivial $p$-power roots of unity for odd $p$), so $D(g_Z)(\bar x)=0$. Dividing any nonzero integral $Z$ supported on $M$ by its maximal common power of $p$ preserves the torsion hypothesis but now contradicts the definition of $X^*$. By (E), after embedding the algebraic data into $\mathbf C$ we have achieved
\[
 \boxed{\quad T_0[Z]\notin\mathbf Q\quad
       (0\ne Z\in\operatorname{Sym}^2 M_{\mathbf Q},\
                          \operatorname{tr} Z=0).\quad}               \tag{I}
\]
Here $M$ is viewed in $\mathbf Q^6$ as before, so trace is contraction with the dot product. The mixed graph coordinates are torsion as required. This procedure is available on a Zariski dense set: rational opens suffice since all selected points are algebraic and the properties are invariant under algebraic conjugation (or exclude the finite union of conjugates of any prescribed proper algebraic closed subset). The argument is about existence of a choice; general torsion preimages need not satisfy (I).

## 9. The threefold is simple, and the fourfold has full generic Hodge group

Write $A,B$ for the fourfold and threefold. If the geometric generic $B$ were nonsimple, after finite extension it would split up to isogeny. Toric ranks and dimensions of the abelian quotients add under isogeny. The abelian quotient of $B$ is isogenous to the simple genus-two Jacobian. Hence exactly one simple factor carries this whole quotient, and the remaining positive-dimensional factor must be a totally toric elliptic curve $E$ (the total toric rank is one). Spread the polarized projector onto $E$ over the corresponding cover of the punctured end. In homology its image contains the $R$-loop line, since this is the image of the logarithm on $B$, nonzero on $E$ and zero on the complementary good factor. The projector commutes with the full-turn logarithm even after ramification. Consequently it maps every minus cycle, which is in the kernel of the logarithm, to a rational multiple of the $R$-loop line, the kernel on $E$.

Normalize the elliptic holomorphic form to loop periods $2\pi i R_i$; these are possible by the real Lagrangian test and vanishing on the $M$ loops. Its minus periods are therefore *constant rational multiples* of $2\pi i$. Using the invertible normalization matrix at zero with these fixed Lagrangian values gives coefficients holomorphic at zero in the $srQ$ basis. The limiting periods on the minus cycles are the periods of a holomorphic genus-two differential, since the $P$ term cancels on exchanged lifts, and only the $srQ$ term remains. All are purely imaginary; the bilinear relations force this form to vanish. Thus the constant minus periods are all zero, and our elliptic form must equal the normalized $\omega_R$. This is impossible by (6) at the divided first odd coefficient: on $R$ the prescribed pair is $c(R\cdot R)\ne0$. This argument does not require the putative subfactor to be half-turn invariant. It proves geometric simplicity of $B$. Its division algebra of endomorphisms acts unitally on the rational line $\operatorname{im}N_B$, hence equals $\mathbf Q$ (spread a basis after a common finite extension). The same holds at very general points by the countable Hom spaces; a dominating component with extra action would give extra geometric generic endomorphisms.

For $A$, use cohomological period coordinates $V=U\oplus W$ with both copies identified rationally with $M$ via the dot product, so the holomorphic space is the graph of
\[
     \ell(s)I+T(s):U_{\mathbf C}\to W_{\mathbf C},\qquad
     \ell(s)=\pm\log(s)/(2\pi i),\qquad T(0)=T_0.
\]
Here $T$ is holomorphic at zero, is self-adjoint, and its bilinear version is used in (I); any finite ramification multiplies the log coefficient. Write $N(S)$ for the infinitesimal translation from $U$ to $W$ by a self-adjoint $S$, zero on $W$, and also for its derivation on tensor powers.

Consider a rational Hodge tensor $t$ of a very general fibre. By polarization and Tate twist it suffices to take $t$ of type $(a,a)$ in $V^{\otimes 2a}$. In a marking it stays Hodge on the universal cover by the countably many analytic tests. The subspace of such everywhere-Hodge tensors is monodromy stable and the polarization on it is definite. Thus unipotent local monodromy fixes $t$, giving $N(I)t=0$. Decompose $t=\sum t_j$ by number $j$ of $U$ slots. Then $t_j=0$ for $j>a$: $N(I)$ lowers $j$ by one and is injective there. Indeed, making the two copies orthogonal isometric for a positive metric, the commutator $[N(I)^*,N(I)]$ acts by $2j-2a$, impossible on a nonzero kernel vector when positive.

Untwist the logarithm, which fixes $t$, and pass to $s=0$ in the $F^a$ condition. This says $\exp(-N(T_0))t$ has only components with $j\ge a$ (in the split filtration with $F^1=U$). Triangularity and $j\le a$ therefore imply
\[
                  t=\exp(N(T_0))t_a,\qquad t_{a-1}=N(T_0)t_a.
\]
For $a>0$ the left component is rational, and the rational linear map $S\mapsto N(S)t_a$ kills $I$ since $N(I)t_a=0$. Each of its rational coordinate functionals is thus a trace-free tensor supported on $M$. By (I) they are all zero. Hence $t=t_a$ and it is fixed by *every* symplectic translation $\exp(N(S))$.

The Hodge group, characterized in the symplectic group by its Hodge tensor invariants, therefore contains the full translation group. Its real Weil operator sends $W$ to a transverse Lagrangian by positivity. Conjugation gives the opposite translation group. Their Lie algebras and brackets generate the whole symplectic Lie algebra (products of symmetric matrices span all matrices in dual bases). Thus the generic Hodge group of $A$ is $\mathrm{Sp}_8$, not merely a group with scalar commutant.

## 10. Product group, rational Hodge classes and arithmetic fibres

The generic Hodge group of $B$ acts absolutely irreducibly since it is reductive and its commutant is $\mathbf Q$. It contains the rank-one local unipotent by the same everywhere-Hodge tensor argument as in §9. Under $\mathfrak{sp}(V_B)\simeq\operatorname{Sym}^2 V_B$ its logarithm is proportional to $v^2$ for some $v\ne0$. The complex orbit of $v$ under the connected Hodge group is irreducible and spans $V_{B,\mathbf C}$. Brackets of squares for two orbit vectors with nonzero symplectic pairing give their symmetric product up to a nonzero scalar. Such pairs form a dense open of the orbit squared, so all symmetric products belong to the Lie algebra. This proves $\mathrm{Sp}_6$. The joint Hodge group projects onto both factors and preserves the splitting; nonisomorphic simple Lie algebras force the full product. In particular the geometric generic endomorphism algebra is precisely $\mathbf Q\times\mathbf Q$ (specialize any extra endomorphism on a finite cover to very general fibres).

On the smooth connected algebraic base carrying the action, connected algebraic monodromy is semisimple normal in the generic Mumford–Tate group by [Deligne–André, as stated in Moonen, Theorem 4.1.3(i)](https://www.math.ru.nl/~bmoonen/Papers/FMMTC.pdf#page=32). Both projections are nontrivial by the two local unipotent ranks, hence connected geometric monodromy is also $\mathrm{Sp}_8\times\mathrm{Sp}_6$. By the symplectic first fundamental theorem, invariants on all tensor powers are spanned by pair contractions within the factors. On powers of the Jacobian or the curve (and their products), these are algebraic divisor classes from the polarizations and the two projectors, plus point classes on curve factors. Künneth and the exterior algebra description for the Jacobian therefore give the rational Hodge conjecture in **all** powers of very general fibres.

There is an arithmetic refinement. Use a model over a number field with geometrically connected smooth base curve and the projector defined. Fix a prime $\ell$. Comparison identifies the geometric $\ell$-adic algebraic monodromy with the same product after extension of scalars. The geometric compact image has full product Lie algebra: its Lie algebra is an ideal by Zariski density, with both projections nonzero by infinitude of the projected compact groups. Thus it is perfect. The arithmetic algebraic group is the product of the two symplectic similitude groups with equal multiplier, by the projector, the geometric product and the infinite cyclotomic character. By [Cadoret–Tamagawa, Moonen Theorem 4.2.2](https://www.math.ru.nl/~bmoonen/Papers/FMMTC.pdf#page=34), for every fixed degree bound all but finitely many closed points of that bounded degree have open specialized image in the arithmetic image, hence the same connected algebraic group. The connected $\ell$-adic group of an abelian variety lies in its Mumford–Tate group after scalar extension by [the abelian comparison inclusion (3.3) in Moonen](https://www.math.ru.nl/~bmoonen/Papers/FMMTC.pdf#page=27). Conversely the specialized projector and polarization still impose the same upper bound. Therefore these fibres have the same full Hodge group and all-powers conclusion. There are infinitely many points for some bounded degree by a finite map of the completed base curve to the projective line. None of this transfers the conclusion to arbitrary classes on the square of the total fibred surface.

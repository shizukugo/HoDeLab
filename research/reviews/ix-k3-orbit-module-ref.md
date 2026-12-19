# IX.137a · Picard-one orbit and integral thickness: audit of IX.137–138

**Verdict.** [IX.137](../proofs/ix-k3-orbit-module.md) is correct as a rederivation, with substantial prior overlap: [IX.99](../proofs/ix-chow-tree.md) and [IX.99a §§1–6](ix-chow-tree-ref.md) already give the generic operator test, two-star argument, free module, filtered ranks and a primitive cubic test. [IX.138](../proofs/ix-chow-thickness.md) passes separately, **including its exceptional basis (7)**. Its integral normal forms are unconditional algebra; applying them to this K3 requires the stated polynomial-kernel hypothesis. Neither proof settles the Chow cubic.

Further conclusions proved below:

* In IX.137 one may quotient by the span of **all points nongeneric over the field of definition**, not just by constants. On a generic genus-two pencil fibre there is even a tensor injection for the entire ring of correspondences over the ground field.
* Kimura finite-dimensionality would force the nilpotence exponent to be **at most seven**. A single integral packet of radius eleven tests this necessary condition.
* In IX.138 the contracted ideals recur with period four up to a principal multiplier. There is an exact index formula for the image of multiplication by each power of the cubic obstruction in its saturation.
* For every thickness $n\ge2$, the rational corrected cubic action inside the polynomial algebra does **not** lift the indicated order integrally. The precise primes that must be inverted are $2,7,13$. At thickness two we compute the largest suborder whose corrected lift is integral.

## 1. Input and generic detection

Write $o$ for the Beauville–Voisin point, $h^2=2o$, $x_v=[v]-o$, and use the actual signed cycles of [IX.80b (5)](../proofs/ix-integral-return.md) and [IX.80a (6)](ix-isotropic-return-audit.md). In the integral exterior quotient, [IX.94b §5](ix-color-words-ref.md) gives symmetry, commutation and
\[
 D=Y^2-156Y+104X-2704=0.
\]
Indeed the rational formulas there are $Y=52r-104$ and $X=26(-r^2+7r-9)$ for the same normalized character class $r$. Thus $t=Y/52=r-2$ and $X=26(1+3t-t^2)$. These identities are not consequences of having the same cohomology classes as those inputs. Distinguish the two polynomial scales:
\[
 \phi(T)=T^3-5T^2+6T-1,\qquad P(Y)=52^3\phi(Y/52)=Y^3-260Y^2+16224Y-140608.
\]
The first is irreducible by the rational root test and is the minimal polynomial of $b$ on $T(S)_{\mathbf Q}$. Exterior products act trivially there, so the rational kernel in $t$ is contained in $(\phi)$, not known to contain $\phi$.

Fix a countable algebraically closed $K\subset\mathbf C$ defining the data, including the realizations and $o$, but not the root. In $V=\mathrm{CH}_0(S_{\mathbf C})^0_{\mathbf Q}$ put
\[
 B_K=\langle [s]-o:\operatorname{trdeg}_K K(s)\le1\rangle_{\mathbf Q}.
\]
This allows arbitrary finite sums from different $K$-curves, with no bound on the transcendence degree of the *joint* field of their points. Compare [Gorchinskiy–Guletskiĭ, Definition 2, Lemma 5 and Theorem 7](https://arxiv.org/html/1009.1434v2#S3). The subgroup is stable under $\operatorname{Aut}(\mathbf C/K)$ and all $K$-correspondences: a cycle evaluated at $s$ is defined over $K(s)$ and its closed points have finite residue extensions. The subgroup need not be pointwise fixed.

For any $K$-correspondence $G$ of degree zero as a correspondence, and any $K$-generic $v$, one has
\[
 G_*x_v\in B_K\quad\Longleftrightarrow\quad G\in\mathcal I_{\mathbf Q}\text{ over }\mathbf C. \tag{A}
\]
Forwards, choose a proper closed $W\subset S$ over $K$ containing the supports of the finitely many nongeneric points in a representative, $o$, and a representative of $G_*o$. On $U=S\setminus W$ the restriction of $G$ at the generic point of the first factor is zero in $\mathrm{CH}_0(U_{\mathbf C})_{\mathbf Q}$ via the embedding $K(S)\hookrightarrow\mathbf C$ given by $v$. Descent here works also for the open $U$: the equivalence descends to a finitely generated extension of $K(S)$, spreads after shrinking a smooth model over that field, and restriction at a closed point followed by finite transfer gives vanishing over $K(S)$ with rational coefficients. The direct limit over opens in the first factor and localization now give support on
\[
 (W'\times S)\cup(S\times W)
\]
for a proper $W'$. For support over a point one has a point product. For a surface component dominating a curve, lift by strict transform to its normalization $C$ times $S$, interchanging factors when necessary. The lift is a divisor and maps birationally to the component. Its class is exterior: after removing the two fibre restrictions the Picard correspondence $C\to\operatorname{Pic}^0 S$ is zero, and the see-saw principle applies. This proves (A); the reverse implication holds already on all degree-zero classes.

For the original constant-only argument the constant subtracted from $G_*[v]$ must include $G_*o$. It is a rational zero-cycle, not necessarily a point. For integral $G$, membership in $\mathcal I_{\mathbf Q}$ implies membership in $\mathcal I$ by IX.94b §5: subtract the integral point terms detected on the fibres at $o$, divide the residual coefficient of the primitive tensor $h\boxtimes h$ in integral cohomology, and use torsion-freeness of $\mathrm{CH}^2(S^2)$ (the [codimension-two torsion injection](https://www.iag.uni-hannover.de/fileadmin/iag/homepages/schreieder/publications/Bloch-map.pdf#page=2) has zero target by even torsion-free K3 cohomology). Thus (A) detects every nonzero integral coefficient, including those invisible on cohomology.

## 2. Two stars, presentation and ranks

The point-normalized smoothed class in IX.94b §5 sends $o$ to $k o$ in either direction, and sends a generic point to the actual reduced star sum. The corrections are exterior. Hence $\sum_{w\in S_a(v)}x_w=u_a x_v$ exactly in the integral group, with $u_{\bar a}=u_a$, not merely modulo constants. Both projections are finite dominant; every vertex is $K$-generic and each directed edge is generic on the irreducible correspondence. The geometric rooted permutations on finite balls of IX.94a–b are available over $K(v)$: the geometric splitting action is a subgroup of the arithmetic one and field automorphisms extend to $\mathbf C$ by a transcendence basis. Re-rooting at a vertex does **not** require fixing the earlier root.

Suppose $G(x_w-x_{w'})\in B_K$ for two distinct members of the same full star at $v$. Conjugate over $K(v)$ to make all the $Gx_w$ congruent in this star. This works in the quotient; the argument negating a fixed constant would not by itself work for $B_K$. Sum, then conjugate over $K(w)$ through the full reverse star and sum again. In $V/B_K$ the two equalities are
\[
 kGx_w=G u_a x_v,\qquad k^2 Gx_w=G u_a u_{\bar a}x_w.
\]
By (A), $G(k^2-u_a^2)=0$ in the exterior quotient. If the polynomial kernel is zero this multiplier is a nonzero polynomial. Otherwise it is a unit over $\mathbf Q$ provided no root of the generator maps to $\pm k$ under $u_a$; coprimality suffices even with multiplicities. Only finitely many integers are excluded, independently of the smoothing, and torsion-freeness descends injectivity to $A$. In fact if the kernel is $(\phi^n)$ there are **no** such extra exclusions: the values on the three roots are irrational for every color. A further coprime factor of the generator would give a nonzero homologically trivial idempotent by Chinese remainders, as in IX.99a §6. For the smaller quotient by constants, IX.99a §2 gives a separate no-exclusion argument for very general columns; one must not simply treat $B_K$ as fixed pointwise in that argument.

Now apply the elimination of [IX.136 §6](../proofs/ix-order-orbits.md), without importing its assumption of a field action. Delete one **child** per oriented star at every vertex, including deleted vertices; never delete the incoming parent as that choice. Each substitution uses only retained siblings at equal depth and vertices strictly nearer the root. In a finite relation among retained vertices swap a deepest nonroot term with its deleted sibling using the original rooted ball action. All other supported terms are fixed. Subtraction and the preceding test kill its coefficient; (A) kills any root coefficient. Thus the stars give the complete integral presentation even in $V/B_K$. In particular the actual centered orbit span meets $B_K$ only at zero. Integer span suffices since every letter operates by a sum of neighbors.

With $F_s$ the additive word filtration on $A$, the span in the ball of radius $l$ is $\bigoplus_{j\le l}\bigoplus_{v\in\mathcal B_j}(F_{l-j}A)x_v$: moving up one level costs at most one letter, and conversely expansion of a product of $s$ stars stays within distance $s$. The counts are $c_0=1$, $c_1=6k-6$, $c_j=6k(6k-1)^{j-2}(6k-7)$ for $j\ge2$ because a nonroot parent has $6k-1$ children and loses six. Rationally $F_1$ spans $1,t,t^2$, so $\dim F_s=\min(2s+1,m)$ after tensoring with $\mathbf Q$. This proves IX.137 (3) and its radius-two alternatives
\[
 D_2=c_2+3c_1+\min(5,m).
\]
The minimum is attained exactly when $m=3$, equivalently $\phi(t)=0$. The progression is only for all-word nonscalarity.

Set $e=XY-104X-26Y+4056$. The expression (9) of IX.137 multiplied by $52$ is, **before** evaluation,
\[
 3D_Y^2-2D_YD_X-416D_Y+520D_X-16224.
\]
After evaluation this is $3D-2e=-2e=52^2\phi(t)$ since $104e=-P(Y)$. The order of the formal star operators must not be commuted until evaluation. Equivalently use the primitive packet $D_XD_Y-104D_X-26D_Y+4056$ of IX.99a §6. Its value at one generic root belongs to $B_K$ iff the cubic holds, and then it vanishes integrally. In that case $Y^2=156Y-104X+2704$, $XY=104X+26Y-4056$ and $X^2=104X+13Y-2704$; the last identity follows from $104^2(X^2-104X-13Y+2704)=(Y-52)P(Y)$. The cohomology values of $1,X,Y$ are independent, so the resulting order is exactly $H_*$ of [IX.80d](ix-integral-defect.md), not the assertion that every integral Hodge class on the square has been attained.

## 3. A genus-two test for all the coefficients simultaneously

Write $R_K$ for the image of $\mathrm{CH}^2(S_K^2)_{\mathbf Q}$ in the complex rational exterior quotient, not necessarily commutative. Use the double plane of [IX.80a §1](ix-isotropic-return-audit.md). Choose a general $K$-point off its smooth branch sextic as centre of a pencil of lines. For a transcendental pencil parameter $\tau$ over $K$, let $F_0=K(\tau)$, $F=\overline{F_0}\subset\mathbf C$, $i:C\hookrightarrow S_{F_0}$ the smooth genus-two member, and $J=\operatorname{Jac}C$. Then
\[
 R_K\otimes_{\mathbf Q}\big(J(\mathbf C)/J(F)\big)\ \longrightarrow\ V/B_K,
 \qquad G\otimes z\longmapsto G_*i_*z \tag{B}
\]
is **injective**. The quotient on the left is uniquely divisible since $F$ is algebraically closed and multiplication by an integer is a finite surjective isogeny. Classes over $F$ map into $B_K$ since $\operatorname{trdeg}_K F=1$. Compare [Guletskiĭ–Zhang, Theorems A–C](https://arxiv.org/html/2607.06853v1#S1) on the ordinary Gysin kernel. Here the coefficients can include a hypothetical nonzero homologically trivial correspondence, and both the target quotient and the simultaneous assertion matter.

First $J$ is $F_0$-simple and $\operatorname{End}^0_{F_0}J=\mathbf Q$. Projection of the sextic from the chosen centre is connected and simply branched: in characteristic zero a general tangent has one simple tangency by plane duality, and the centre can avoid the finitely many exceptional tangent lines. The six branch points on the generic line have group $S_6$, since inertia transpositions generate a transitive group (the projective line has no nontrivial connected étale cover). The fifteen nonzero points of $J[2]$ are the differences of pairs of distinct Weierstrass points. They are distinct by uniqueness of the genus-two degree-two pencil, and unordered since they are killed by two. Thus there is no proper nonzero invariant subspace. The commutant is $\mathbf F_2$: the stabilizer of a pair fixes only that nonzero vector. An $F_0$-endomorphism zero on $J[2]$ factors over $F_0$ through $[2]$, and the endomorphism group is free of finite rank by the complex homology lattice. This proves the assertions without assuming absolute simplicity.

Take $\mathbf Q$-independent $G_1,\ldots,G_s\in R_K$. The kernel $H\subset J(\mathbf C)^s$ of $\sum G_j i_* z_j$ modulo $B_K$ is an additive subgroup stable under $\operatorname{Aut}(\mathbf C/F_0)$. If a tuple in $H$ is not over $F$, its irreducible locus $W$ over $F$ is positive-dimensional. All $F$-generic points of $W$ belong to $H$ by conjugacy. The closed irreducible images of successive sums of $W-W$ stabilize by dimension, giving a nonzero abelian subvariety $L\subset J_F^s$. A generic tuple maps to a generic point of $L$, hence all $F$-generic points of $L$ lie in $H$. Every point of $L(\mathbf C)$ is a difference of two such points: choose one generic also over the given point. Therefore $H$ contains $L(\mathbf C)$, and by summing its finitely many Galois conjugates it contains the complex points of a nonzero abelian subvariety defined over $F_0$.

Some projection of this subvariety to $J$ is onto. Dualize and use polarizations over $F_0$ to obtain, up to isogeny, a nonzero map from $J$ back into it. After clearing denominators the composite into $J^s$ has integer coordinates $[n_j]$, not all zero. Consequently $G=\sum n_jG_j\ne0$ kills $i_*J(\mathbf C)$ modulo $B_K$. But a point of $C$ generic over $F$ is generic on $S$ over $K$, since away from the base points it determines $\tau$. Subtracting a point of $C(F)$ contradicts (A). This proves (B).

In particular either $e=0$, or the kernel of $e_*i_*$ **modulo $B_K$** is exactly $J(F)$ and its actual kernel is at most countable. In the latter case the image of the homologically trivial obstruction in $V/B_K$ has rational dimension the cardinality of the continuum. Thus exhibiting even one $z\notin J(F)$ with $e_*i_*z\in B_K$ would settle the cubic affirmatively. This is not a claim that such a point has been found.

One can use countably many such fibres simultaneously by taking $\tau_j=\gamma_j(\tau)$ for $\gamma_j\in\mathrm{PGL}_2(K)$ chosen so the pulled-back branch sets of the sextic projection are pairwise disjoint. Each choice avoids finitely many closed conditions. The two splitting fields for any pair are linearly disjoint over $F_0$: their intersection is everywhere unramified over the projective line. Hence the two $S_6$ actions on two-torsion are independent and $\operatorname{Hom}_{F_0}(J_j,J_k)=0$ for $j\ne k$ by the same divisibility-by-two argument. In the preceding proof a map back from one projected factor can then have nonzero components only in copies of that factor. This gives (B) with the direct sum of the corresponding Jacobian quotients.

## 4. IX.138: independent integral calculation

Use $x=X-26$, $u=Y-104$ (not $x_v$), and
\[
 A_0=\mathbf Z[x,u]/(u^2+52u+104(x-52)),\quad e=xu+1352,\quad I_n=A_0\cap e^n\mathbf Q[u],\quad A(n)=A_0/I_n.
\]
These shifts give exactly $D$ and $e$ of §2. The relation is monic in $u$ over $\mathbf Z[x]$. Substitution of $x=52-(u^2+52u)/104$ gives distinct degrees for $a_{2j}=x^j$, $a_{2j+1}=x^j u$, proving both the injection and the stated basis. If $e$ has exact nilpotence exponent $n$, the monic rational kernel generator divides $P^n$, hence equals $P^n$ by irreducibility and minimality of $n$. Saturation then gives exactly $I_n$. No integrality of an arbitrary rational minimal polynomial follows from this argument.

With $v=u/2$ the quadratic overring has $v^2=-26v-26(x-52)$, and $A_0$ consists of the elements having even $v$-coefficient. Direct expansion gives
\[
 B=-e^2/104=x^3-52x^2-17576+(x^2-52x)v.
\]
In $B^a=L+Mv$ the top weights for weights $(2,1)$ are $x^{3a}$ and, for $a>0$, $a x^{3a-1}v$. Indeed the latter requires exactly one choice of $x^2v$ and otherwise $x^3$; reducing $v^2$ cannot increase weight. Modulo two, $v^2=0$ gives $(L,M)\equiv(x^{3a},a x^{3a-1})$ with $M=0$ for $a=0$.

* For $n=2a+1$, $g=eB^a=C+Du$ with $C=1352L-52x(x-52)M$ and $D=xL-26xM+676M$ (here $D$ is a coefficient). In $(u+52(a+1))g/104$ the constant is $-(x-52)D+(a+1)C/2$; the $u$-coefficient is $(C/52+aD)/2$, integral by the two matching residues $a x^{3a+1}$. The leading entries of these two relations are $a_{3n}$ and $-a_{3n+1}$.
* For $n=2a$ and $a$ even the pair $B^a,uB^a$ has integral leading entries $a_{3n},a_{3n+1}$.
* For $n=2a$ and $a$ odd, $uB^a$ and $(x+v)B^a$ have leading entries $a_{3n+1},a_{3n+2}$. The latter has even $v$-coefficient $xM+L-26M$. The remaining lower relation $2B^a=2L+Mu$ has top pair **$(a,2)$** in the coordinates $(a_{3n-1},a_{3n})$.

Multiplication by $x$ raises every index by two. Thus integral subtraction suffices down through the displayed leading positions. Rationally $e^n$ has degree $3n$, leaving a unique relation up to scale at degree $3n$ in the exceptional case. The pair $(a,2)$ makes it primitive. This proves generation of the *contracted* ideals, not just after tensoring with $\mathbf Q$. With $d=3n$, the replacement column in IX.138 (7) is $((a-1)/2,1)$, whose determinant with $(a,2)$ is $1$. Retaining the first $d$ instead gives index two, and replacing just the last by $a_d$ gives index $a$, so the correction is essential already at $n=6$.

The integral affine changes preserve word length and reducing $u^2$ never increases it. Thus $F_s$ is the image of $a_0,\ldots,a_{2s}$. In the exceptional case the last proper segment ends at $a_{d-2}$, a subset of the corrected basis, and the next includes both top entries. In the ordinary cases use the first $d$ as basis. Hence the inclusions are primitive and fullness begins at $\lfloor d/2\rfloor$. This proves the centered-ball assertion by the direct sum of §2, as well as the separate ordered-packet index test at the root. Primitivity is relative to the stated integral orbit groups, not to the divisible ambient Chow group.

## 5. Further lattice consequences

Put $I_0=A_0$, and $\epsilon_j=2$ when $j\equiv2\pmod4$, $1$ otherwise. Since $I_4=B^2 A_0$ by the even calculation, division first in $A_0$ and then in $\mathbf Q[u]$ gives
\[
 I_{j+4}=B^2 I_j\qquad(j\ge0).
\]
For $1\le r<n$ the content of $e^r$ in the free abelian group $A(n)$ is exactly $104^{\lfloor r/2\rfloor}/\epsilon_r$. Indeed its primitive factor is, up to sign, $eB^{(r-1)/2}$ for odd $r$ or $\epsilon_r B^{r/2}$ for even $r$. These have primitive coefficients by §4 and involve only indices through $3r\le3n-3$, untouched by the basis correction. The same content holds in the integral orbit for the value on a retained basis vertex.

The saturation of $e^r A(n)$ in $A(n)$ is $I_r/I_n$, and the exact defect is
\[
 \boxed{\ [I_r/I_n:e^r A(n)]=\frac{\epsilon_n}{\epsilon_r\epsilon_{n-r}}\,104^{\lfloor3r(n-r)/2\rfloor}.\ } \tag{C}
\]
Indeed the saturation follows by rationalization, and multiplication by $e^r$ identifies $A(n-r)$ with the image since $(I_n:e^r)=I_{n-r}$. Consider the columns $a_0,\ldots,a_{3r-1}$ followed by $e^r a_j$ for $0\le j<3(n-r)$. In the first $3n$ monomials this is triangular: multiplication by $e$ raises the top index by three with coefficient $1$ on even indices and $-104$ on odd indices, by the quadratic relation. Among all $j+3i$ with $0\le i<r$ and these $j$, exactly $\lfloor3r(n-r)/2\rfloor$ are odd. Hence the column lattice has index $\epsilon_n$ times the stated power of $104$ in $A(n)$. Its projection to $A(r)$ has index $\epsilon_r$, and its intersection with the kernel of projection is precisely the image of the first $3(n-r)$ monomials under $e^r$, of index $\epsilon_{n-r}$ in $e^r A(n)$. This proves (C). For instance the principal cubic ideal already has index $208$ in its saturation for $n=2$; the primitive ball inclusions do not imply primitivity of operator images.

## 6. The integral obstruction to correcting the field action

Write $O=A(1)=H_*$ and denote the images of $x,u$ there by $\bar x=26(3b-b^2)$ and $\bar u=52(b-2)$. Rationally the projection $A(n)_{\mathbf Q}\to O_{\mathbf Q}=\mathbf Q(b)$ has a unique algebra section: lift the simple root of $P$ across a nilpotent ideal by Newton iteration. **For $n\ge2$ this section on $O$ is integral exactly after inverting all three primes $2,7,13$**, in the sense that each is individually necessary and together they suffice.

Necessity is detected at $n=2$. Identify $I_1/I_2$ with a lattice $J_0$ in $\mathbf Q(b)$ by dividing representatives by $e$ in $\mathbf Q[u]$ and then reducing modulo $e$. The two generators for $n=1$ give
\[
 J_0=O+UO=\mathbf Z+\mathbf Z U+\mathbf Z(\bar x/2),\qquad U=(\bar u+52)/104=(b-1)/2.
\]
Indeed $\bar u=104U-52$, $\bar uU=52-\bar x$, $\bar xU=\bar x/2-13$. The rational section sends $\bar x,\bar u$ to $x+ec,u+ed$ respectively, with $c,d\in\mathbf Q(b)$ interpreted via the square-zero ideal. Expanding the quadratic relation and $e=0$ to first order forces
\[
 104c+(2\bar u+52)d=0,\qquad 1+\bar u c+\bar x d=0.
\]
Solving and reducing modulo $\phi$ gives
\[
 c=-\frac{2b-3}{52\phi'(b)}=\frac{5-3b}{364},\qquad
 d=\frac1{26\phi'(b)}=\frac{3-7b+2b^2}{182}.
\]
The coordinates of $r c+s d$ in the displayed basis of $J_0$ are
\[
 \left(\frac{r+2s}{182},\ -\frac{3r+2s}{182},\ -\frac{s}{1183}\right).
\]
Therefore the **largest suborder** of $O$ whose rational section lands in $A(2)$ is exactly
\[
 \mathbf Z+182\mathbf Z\bar x+1183\mathbf Z\bar u . \tag{D}
\]
In particular the obstruction persists locally at each claimed prime, and any integral section at higher thickness would reduce to one here. Conversely after inverting $2,7,13$ the quadratic relation solves integrally for $x$, the algebra becomes the quotient by $P^n$ in the single variable $Y$, and $P'$ is a unit modulo $P$ since $\operatorname{disc}(P)=52^6\cdot49$. Newton lifting then works over this localization.

Thus **under nilpotence**, an integral polynomial lift of the specified Hodge order inducing its given action exists iff the original cubic holds. An abstract unital embedding of this order into $A(n)$ would likewise yield a section: its reduction induces a field automorphism preserving the order by finite order, so precompose with its inverse. This does not exclude integral correspondences *outside* the polynomial algebra. The same obstruction applies whenever the rational kernel generator is divisible by $P^2$ in the $Y$ coordinate, by projection to $A(2)$.

## 7. A finite-dimensionality bound, not a proof of the cubic

For clarity, the rational exterior quotient identifies with the endomorphisms of $M=t_2(S)$ here. Sandwich with
\[
 \pi=\Delta-o\times S-S\times o-\tfrac12 h\boxtimes h.
\]
This is a self-transpose projector, the sandwich kills exterior products since one leg has codimension zero or one, and the difference from the unsandwiched correspondence is exterior. Compare [Kahn–Murre–Pedrini, Theorems 14.4.3, 14.6.2 and Examples 14.6.3](https://webusers.imj-prg.fr/~bruno.kahn/preprints/kmp.pdf) and [Kimura's nilpotence theorem](https://doi.org/10.1007/s00208-004-0577-3). Thus $e$ has a homologically trivial representative, and if $h(S)$ is Kimura finite-dimensional, nilpotence applies as claimed in IX.138.

In fact then $\bigwedge^{22}M=0$: it is a finite-dimensional summand of a tensor power with zero Betti realization, so its identity is nilpotent. For the endomorphism $Y$ on $M$, compose the unnormalized alternator in 22 slots with $1\otimes Y^{\otimes21}$ and trace over the last 21 slots. A cycle of length $j+1$ through the first slot yields $(-1)^jY^j$; summing the remaining permutations and counting choices gives
\[
 0=21!\sum_{j=0}^{21}(-1)^jY^j\operatorname{tr}(\textstyle\bigwedge^{21-j}Y).
\]
These categorical traces are rational numbers computed by Betti realization, all in even degree. The characteristic polynomial there is $P^7$, since $\dim_{\mathbf Q}T=21$ and the cubic field acts. Hence $P(Y)^7=0$, or **$e^7=0$** in the exterior quotient, integrally by saturation. The only exceptional indices of IX.138 allowed under this sufficient hypothesis are $n=2,6$.

The integral element $eB^3=e^7/(-104)^3$ has highest index $21$ and thus a word representative of length eleven by §4. Evaluate at a generic root with star substitutions. By (A) its value belongs to $B_K$ exactly when $e^7=0$. Nonvanishing modulo this subgroup would therefore refute Kimura finite-dimensionality for this K3; vanishing would give only the stated nilpotence bound, **not** finite-dimensionality or $e=0$. None of these alternatives has been decided by the orbit or lattice calculations.

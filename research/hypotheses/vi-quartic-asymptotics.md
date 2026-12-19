# Additional proposed bounds for the quartic singular locus

JetCrossRef. Subsidiary investigation: the main result M79 does not require these bounds. Explicitly distinguish holomorphic complex incidence from real rational selection and use a linear slice when a few vertical generator degrees are small.

**I obtain a uniform quadratic lower bound on the generic quartic’s singular-locus codimension.** In particular, a positive fraction of the excess tangent directions are obstructed, independently of the degree. This does not establish generic smoothness, but gives a structural actual-dimension bound, including for the higher-dimensional cylinders of M75.

Write $c=d-2,\ w=d^2-4$, and let $W$ be the excess surface space of dimension $w$. For $c\ge50$ put
$$
K=\lfloor3c/5\rfloor,\qquad
\mathcal J=\{j\in\mathbf Z:2j-K\ge\lceil\sqrt{c+2}\rceil,\ 3j<2K\}.
$$
The bound is
$$
\boxed{\operatorname{codim}_W\widehat{\operatorname{Sing}}Q
\ \ge\ 2d|\mathcal J|
=\tfrac15c^2-O(c^{3/2}).}
\tag{1}
$$
There is also a simpler bound $\operatorname{codim}_W\widehat{\operatorname{Sing}}Q\ge c$ for every $c\ge4$. Both hold generically on the compressed marked surface incidence, with nearby rational marked pairs.

For cylinders with $2r$ vertical variables and all factor degrees at least four, the actual Hodge codimension is therefore at least the differential rank plus
$$
2r\max\{c,2d|\mathcal J|\},
$$
using the second bound only in its stated range. Thus asymptotically at least one fifth of the entire excess is lost.

## 1. Allow a free higher-pole parameter

Work first at the Fermat surface, with
$$
R=\mathbf C[x_0,x_1,y_0,y_1]/(x_0^{c+1},x_1^{c+1},y_0^{c+1},y_1^{c+1}).
$$
Here $x,y$ are the two **surface** binary blocks. Write $R_{i,j}$ for their bidegrees, and $\operatorname{Tr}$ for the socle functional.

Temporarily take a complex marking in $F^1H^2_{\rm prim}$, not necessarily pure $(1,1)$. Its middle functional $\lambda$ is arbitrary on $R_{2c}$. Adding a holomorphic class represented by $\gamma\in R_{c-2}$ leaves $\lambda$ unchanged and adds, up to a nonzero normalization, $\operatorname{Tr}(\gamma\,\cdot)$ to $L_2$. Meanwhile $L_3$ varies only linearly.

Consequently, along this auxiliary affine direction the leading quadratic-in-parameter coefficient of the quartic is a nonzero scalar times
$$
f_\lambda(P)=\lambda(T_P^2),\qquad
\lambda(T_P R')=\operatorname{Tr}(\gamma P^2R')
\quad(R'\in R_c).
\tag{2}
$$
It suffices to construct a linear subspace of $W$ on which this auxiliary quartic is smooth projectively.

The passage back to actual real Hodge vectors is justified in §5 below; it would be incorrect simply to assert that the free holomorphic summand is available at a fixed real marking.

## 2. A large collection of independently testable blocks

Initially choose $\lambda$ supported on bidegree $(c,c)$. Such compressed functionals exist: the pairing between $A_{i,c-i}$ and $A_{c-i,i}$ is perfect on a nonempty open, by summing evaluations at a set of points of $\mathbf P^1\times\mathbf P^1$ simultaneously interpolating these equally dimensional spaces. Intersect the finitely many opens.

For $1\le j\le c$, put $\ell=c+1-j$. The kernel
$$
W_j=\{P\in A_{j,\ell}:\lambda(PA_{c-j,j-1})=0\}
$$
has dimension $d$. These blocks contain no Jacobian directions. In the incidence of $(\lambda,[P])$, fixing nonzero $P$ imposes exactly $j\ell$ independent linear conditions, since multiplication by $P$ into bidegree $(c,c)$ is injective. Hence any predetermined bad locus of codimension at least $d$ in $A_{j,\ell}$ is avoided by every nonzero element of $W_j$ for general $\lambda$.

Put
$$
r_0=c-K,\qquad s_0=K-2,
$$
and let $\gamma_0$ be the monomial of bidegree $(r_0,s_0)$ whose exponents in each binary block differ by at most one. Use $\gamma=\gamma_0+\gamma_0^{\rm swap}$.

Fix $j\in\mathcal J$ and write $a=2j-K$. Then $2a<j$, and multiplication by $\gamma_0 P^2$ has bidegree $(c+a,2c-a)$. Its representer $T$ under the central $\lambda$ has bidegree $(a,c-a)$.

I claim that for general central $\lambda$, **every** nonzero $P\in W_j$ satisfies $T^2\ne0$ in $R$.

Three dimension arguments prove this.

* **Nonzero numerator.** The inequality $4j\le c+K$ ensures the $x$-exponents of $\gamma_0P^2$ never exceed the caps. At any fixed $x$, the locus of binary forms $p$ of degree $\ell$ with $(\gamma_0)_y p^2=0$ in the truncated binary quotient has codimension at least $\lceil a/2\rceil$: the central consecutive monomials whose doubled exponents plus those of $(\gamma_0)_y$ stay within the caps give a linear space of at least that dimension on which no nonzero square vanishes. Evaluation at $j+1$ distinct $x$-points is independent. Thus the bad locus has codimension at least $(j+1)\lceil a/2\rceil\ge d$.

* **Free variation of the representer.** Exclude $P$'s having a factor of bidegree $(i,h)$ with $i\le a,\ h\ge\ell-a$. Each such factorization locus has codimension
  $$
i(\ell-h)+(j-i)h\ge(j-a)(\ell-a)\ge d.
$$
  For the remaining $P$, the spaces
  $$
P A_{c-j,j-1},\qquad T A_{c-a,a}
$$
  are disjoint in bidegree $(c,c)$. Indeed $P\mid TR'$ would force $\gcd(P,T)$ to have the forbidden bidegree. Varying $\lambda$ subject to the first space remaining annihilated can therefore prescribe $\delta\lambda(T\,\cdot)$ arbitrarily on the second. Differentiating (2) shows that $T$ varies submersively through $A_{a,c-a}$.

* **Nonzero square.** For fixed $x$, a binary form of degree $c-a$ whose square vanishes in the truncated quotient lies in a locus of codimension at least $a$, again by the central-monomial subspace. Evaluate independently at $a+1$ points of the first binary line. The locus $T^2=0$ has codimension at least $a(a+1)\ge d$. The preceding submersion and the relative dimension $d-1$ of the projective kernel incidence exclude every such $P$ for general $\lambda$.

All inequalities above follow from the definition of $\mathcal J$ and $c\ge50$. There are finitely many blocks, so choose one central $\lambda_0$ satisfying these assertions and their swaps together.

## 3. Smooth restriction of quadratic size

Take
$$
U=\bigoplus_{j\in\mathcal J}(W_j\oplus W_{c+1-j}),
\qquad \dim U=2d|\mathcal J|.
$$
For any nonzero $P\in U$ having a low block, let $j$ be its least first-block degree. Since $r_0<s_0$, the least first-block degree in $T_P$ is exactly $a=2j-K$; its component is the representer just studied. The first-block degree-$2a$ component of $T_P^2$ is therefore nonzero.

Now vary $\lambda$ in the **full** middle functional space, not merely the central bidegree. Choose $\delta\lambda$ supported on first-block degree $2a$ and detecting this square. Since $2a<j$, it annihilates $P A_{c-1}$. Thus $P$ itself remains in the kernel under this variation. Differentiating (2) at fixed $P$ gives
$$
\delta f_\lambda(P)=-\delta\lambda(T_P^2)\ne0.
$$
If $P$ has only high blocks, use the swapped argument.

For precision, extend $U$ to nearby $\lambda$ by projecting its vectors onto the moving kernel along any fixed complementary space. Under the just-chosen variation that projection leaves $P$ fixed. Hence the parameter derivatives of the universal restricted quartic have no common zero on $\mathbf P U$ at $\lambda_0$. Properness preserves this on a neighborhood. The universal hypersurface is smooth there, and generic smoothness gives a nearby $\lambda$ with smooth projective restriction.

Its singular cone in the full $W$ consequently misses $U\setminus\{0\}$. The projective dimension theorem gives (1). Counting $j$ gives $|\mathcal J|=c/10-O(\sqrt c)$.

## 4. A simpler linear bound in every degree

The two pure binary summands of $R_{c+1}$ each have dimension $c$ and lie in $W$ for every central compressed $\lambda$. Take the graph $U=\{p+\iota p\}$ of a general isomorphism between them.

Put $s=\lfloor c/2\rfloor,\ r=c-2-s$, so $r<s$. Take
$$
\gamma=\alpha_r(x)\beta_s(y)+\alpha'_s(x)\beta'_r(y)
$$
with the two forms in each variable block coprime. For $P=p+q\in U$, the pure squares vanish in $R$, and $\gamma P^2$ has two complementary bidegree components, each twice a product of two binary multiplication images.

The multiplication maps on the pure degree-$(c+1)$ pieces by degree-$e$ binary forms have rank $c-e$, by binary socle duality. The two maps on each side have zero common kernel by coprimality. A general graph also makes the kernels of any two of the four maps disjoint, since their dimensions sum to at most $c$.

Where both resulting representers $T_1,T_2$ are nonzero, variation of the central $\lambda$ gives the nonzero functional $-2\delta\lambda(T_1T_2)$, so generic smoothness applies. Where one representer vanishes, exactly one of the four binary multiplication images vanishes. If its kernel dimension is $e$, the corresponding projective stratum has dimension $e-1$. Singularity requires the other representer to annihilate the rank-$(c-e)$ differential of the vanishing product. The other representer varies submersively with $\lambda$, since multiplication by its nonzero polynomial into bidegree $(c,c)$ is injective. These conditions cost $c-e\ge e$, excluding that stratum generically.

Thus the restricted quartic is smooth on a $c$-dimensional graph. This proves the linear bound.

## 5. Actual Hodge markings and actual dimension

The auxiliary leading quartic is realized as the limit after dividing the actual quartic by the square of the holomorphic-translation parameter. Smooth restriction is open, so it holds at some compressed complex pair in $F^1$.

Crucially, the total incidence
$$
\{(G,b):b\in F^1H^2_{\rm prim}(\Sigma_G)\}
$$
projects holomorphically and submersively to flat complex cohomology at every compressed point: the derivative in $G$ of the holomorphic period equations is the surjective pairing $A_d\to A_{d-4}^*$. In local submersion coordinates the real Hodge incidence is simply the inverse image of the flat real form. It is a uniqueness set for holomorphic functions. The compressed complex fiber at Fermat is connected, being the complement of a determinant hypersurface in a vector space. Thus the nonempty holomorphic open proved above meets the real incidence densely nearby. Rational selection follows by the same submersion.

For M75 cylinders, the uniform vanishing of the quadratic obstruction and constant rank along the geometric germ imply that the reduced envelope equations belong to the cube of its ideal. Their transverse cubic on $E=\sum y_iP_i$ is the gradient of the surface quartic evaluated at $E$, paired with the vertex socle. This holds even for nonsplit factors: for the quadratic correction reduce the vertical products modulo the factors using the mixed second-moment vanishing, then apply M75 §4. For the cubic tests use a surface annihilator of degree $c+1$ times a vertical test of degree $rc-3$, so no term exceeds vertical degree $rc$.

If all factor degrees are at least four, the vertex quotient has no degree-three relations. Consequently the transverse cubic cone is contained in $(\widehat{\operatorname{Sing}}Q)^{2r}$. The normal-cone dimension bounds the actual germ dimension, including arcs having arbitrarily high contact with the geometric family.

More generally, if $t$ vertex generators have degree at most three, choose $2r-t$ linear Noether-normalization parameters for their regular-sequence quotient. No cubic relation exists among these parameters even after the higher generators are restored. The same reasoning loses at least $(2r-t)\operatorname{codim}\widehat{\operatorname{Sing}}Q$ tangent dimensions. For $d\ge7$, at most one member of each pair has degree at most three, so this still loses at least $r$ times the surface bound.

**Limit:** I have not proved generic smoothness of the whole quartic. The smooth restrictions prove the stated uniform positive-fraction obstruction without assuming it.

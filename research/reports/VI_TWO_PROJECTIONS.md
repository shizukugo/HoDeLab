# M92 · Joint recovery without any extra degree-five period equation

Investigation by FiveFano; [M88](VI_PENCIL_RIGIDITY.md) and [M81](VI_MULTIPLE_CYLINDERS.md). The independent arithmetic certificate is [here](../experiments/vi-splitting.mjs). Orthogonality of different blocks is a geometric assertion using the blowup. The ranks only supply open conditions, not rational Hodge vectors by reduction. The argument in §§4–5 is logically separate from §§1–3.

**M88 checks out. There are two stronger conclusions.**

* Distinct splitting surfaces of one transverse projection give mutually orthogonal primitive Hodge substructures, not merely orthogonal partitions.
* **Two splitting surfaces of a single fixed projection can jointly produce a rational algebraic marking with $I_5=J(F)_5$ on a smooth sextic.** I give an explicit family and a reproducible modular certificate below.

Conversely, on the Fermat sextic even allowing *every* transverse line leaves a 30-dimensional rational Hodge summand invisible. That invisible summand itself contains markings with $I_5=J(F)_5$.

## 1. Geometry and actual orthogonality

The pencil argument in `VI_PENCIL_RIGIDITY.md` is valid, including its use of arithmetic genus for singular integral components. In particular the smoothness of the base surface is a consequence, not an input. Restriction to a general pencil avoids all the proper exceptional subsets needed for its intersection calculation. The lifting and uniqueness arguments also work without normality of the initial surface.

Write $\pi:Y\to X$ for the blowup. For a component over $D$ with divisor $V\subset Y$, use the lifted graph correspondence $\widetilde T_D$ for $V\to D$. Its pushforward is the cylinder $T_D$. For primitive $b\in H^2(D)$, its pairing with every $E_i^2$ is zero: restriction of the graph to $E_i$ is either empty or the section over $D$, and the resulting integral is $-\int_D bh$. Thus
$$
\widetilde T_D b=\pi^*T_D b.
$$

For distinct $D,D'$, the correspondence ${}^t\widetilde\Gamma_{D'}\circ\widetilde\Gamma_D$ pushes forward to a cycle of dimension two supported on the diagonal copy of $D\cap D'$, which has dimension one. It is zero. This avoids the excess intersection at the original base points.

Consequently the primitive swept space for a fixed line is the orthogonal direct sum
$$
\bigoplus_D H^2_{\rm prim}(D)(-1)^{\oplus(m_D-1)}
$$
with the stated Gram forms on the multiplicity spaces. For a marking $a$, the normalized surface coefficients of its orthogonal projection to a given block are
$$
b_{D,i}=-\frac{1}{dk_{D,i}}\,T_{D,i}^t a,
 \qquad \sum_i k_{D,i} b_{D,i}=0
$$
with primitive transpose understood. These formulas apply to the entire Hodge structure.

There is also a useful necessary condition on two splittings. Put $P=G'-G$. **Every irreducible factor of $P$ has multiplicity at least two.** Over the generic point of a factor, the two products agree. Their factors have a common refinement indexed by the two partitions: each grid entry has positive degree, by the overlap formula and unique factorization over the geometric generic base field. Choose two grid entries in different rows and columns. Their plane curves intersect off infinity by Bézout. At that point both products have zero gradient in all ambient variables. Hence $\nabla P=0$ generically on the base factor, proving the assertion in characteristic zero.

## 2. An explicit fixed-line example with exactly two splittings

Use coordinates $y,z,u,v,t,w$, with projection line $u=v=t=w=0$. Set
$$
\begin{aligned}
 P&=y^3-7yz^2+6z^3-zw^2,\\
 Q&=162y^3-441y^2z+343z^3-63yw^2,\\
 A_a&=w^2-3ay^2+(3a^2+7)yz-7az^2\qquad(a=1,2,-3).
\end{aligned}
$$
There is the polynomial identity
$$
\boxed{A_1A_2A_{-3}=PQ+w^6.}
$$
For example, $zA_a=(y-az)^3-P$, which also explains the sextactic conic construction behind this identity.

Take $G(u,v,t,w)$ general of degree six and
$$
F=G+A_1A_2A_{-3}=(G+w^6)+PQ.
$$
The infinity roots, in $y/z$, are
$$
1,\ 2,\ -3,\quad 7/3,\ 7/6,\ -7/9.
$$
They are distinct. Smoothness of $X$ holds on a nonempty open by Bertini off the projection line and the simple roots on it. Both base sextics are smooth on a nonempty open.

The two surfaces have partitions $(2,2,2)$ and $(3,3)$. These are already the finest geometric partitions: the opposite partition forces the first degrees to be multiples of two and the second degrees to be multiples of three. A third splitting would have every positive component degree divisible by both two and three, impossible for a proper component. Thus there are exactly two splitting surfaces.

This construction is not a disguised single binary cylinder. Its joint primitive swept space has multiplicity three.

## 3. Joint interpolation reaches $I_5=J(F)_5$

Take the three cylinders associated to $A_1,A_2,P$, over the respective surfaces $G,G,G+w^6$. Their sum supports rational markings satisfying
$$
\boxed{I_j=0\ (j<5),\qquad I_5=J(F)_5.}
$$

Here is a finite certificate and the passage to rational markings.

For each pair of factors
$$
(A_1,A_2A_{-3}),\quad (A_2,A_1A_{-3}),\quad (P,Q),
$$
let $\rho_i$ denote the relative top-coefficient projection for the CI in $y,z$, normalized by $\rho_i(z^4)=1$. Its value on $y^a z^b$ is a scalar $r_i(a,b)w^{a+b-4}$ for $a+b\ge4$ and zero otherwise. M75 identifies the middle functionals of the three cylinder blocks with arbitrary functionals $\lambda_i\rho_i$, where $\lambda_i$ ranges over the dual degree-eight Jacobian piece of its surface. The scalar normalization is harmless.

It suffices that the following two ranks be attained:

1. The simultaneous surface period differential, with rows indexed by the three copies of base degree two and columns by base degree six, has rank $30$.
2. The middle apolar pairing of the sum, with rows degree five and columns degree seven in six variables, has rank $246=252-6$.

I computed these ranks by exact elimination modulo $101$. The following reproduces the certificate without floating-point periods.

* For the test point take
  $$
G_\theta=u^6+v^6+t^6+\theta w^6+uw^5+u^5w,
  \qquad \theta=1,2.
$$
  The degree-eight Jacobian quotients each have basis the 85 monomials with all exponents at most four. This follows by row reduction of the four partials times all degree-three monomials.
* On those basis monomials prescribe, for $i=0,1,2$,
  $$
\lambda_i(u^a v^b t^c w^e)
   =(1+a+5b+25c+125e+625i)^9\bmod101,
$$
  using respectively $\theta=1,1,2$. Extend to all degree-eight monomials by annihilating the Jacobian.
* Compute $r_i(a,b)$, $a+b\le12$, as the unique functional on ternary degree twelve that annihilates the two indicated CI generators times their complementary degrees, vanishes on $y^az^bw^{12-a-b}$ for $a+b<4$, and has value one at $z^4w^8$.
* For a six-variable degree-twelve exponent vector $(a,b,j,k,l,h)$, set
  $$
\Lambda(a,b,j,k,l,h)=
  \begin{cases}
  \displaystyle\sum_i r_i(a,b)\lambda_i
       (u^jv^kt^lw^{h+a+b-4}),&a+b\ge4,\\
  0,&a+b<4 .
  \end{cases}
$$
  Use $\Lambda(\alpha+\beta)$ for the second matrix; use $\lambda_i(\alpha+\beta)$ for the first.

The resulting ranks were **30 and 246**. As additional reproduction details, lexicographically increasing exponent tuples in the displayed variable orders, left-to-right columns, first available pivot row, ordinary swaps and unscaled forward elimination give signed pivot products $42$ and $37$ modulo $101$, respectively.

Nonzero characteristic-101 minors prove the required characteristic-zero open conditions. Smoothness can be imposed simultaneously by intersecting nonempty opens in the irreducible parameter space. The identification of a surface class with its top functional is an isomorphism, so the two rank conditions are nonempty opens on the same space of three complex Hodge vectors; no agreement of arbitrary normalizing scalars is needed to intersect them.

At a smooth complex parameter take real vectors in both opens, using Zariski density of the real forms. The first rank shows that the simultaneous incidence of the three marked surface Hodge equations projects submersively onto their three real flat cohomology spaces: the common variation of $G$ supplies all 30 complex equations. Rational triples are therefore attained arbitrarily nearby while retaining the second open condition. Their transfers are rational algebraic classes by the relative cylinders and Lefschetz $(1,1)$.

Finally, a lower-degree annihilator would give, by multiplication, nonzero classes in the Jacobian quotient at degree five, contrary to injectivity of the second matrix on that quotient and its perfect socle pairing. This proves the claimed low ideal.

In particular, the rank-one obstruction in M88 is essential. The absence of any first-period equation below the Jacobian does not exclude interpolation even for one fixed transverse line.

## 4. Allowing every transverse line on the Fermat sextic

There is a complementary exact result for
$$
X:\quad \sum_{i=1}^6 X_i^6=0.
$$
**The span of all its transverse-projection cylinders equals the span from the fifteen coordinate projection lines.** In the degree-twelve Jacobian description it consists precisely of monomials $X^\alpha$, $0\le\alpha_i\le4$, having some pair $\alpha_i+\alpha_j=4$.

Here are the details excluding additional projections.

Let $W\subset\mathbf C^6$ be the two-plane of line directions. For any binary grouping $F=G+LM$, its center $Z=V(L,M)$ is contained in
$$
Y_W=V\left(\sum v_i X_i^5,\ \sum w_i X_i^5\right),
 \quad W=\langle v,w\rangle .
$$
The center degree is $k(6-k)\in\{5,8,9\}$.

If $W$ has no vector supported on at most two coordinates, $Y_W$ is irreducible of degree 25. Indeed it is the inverse image of the linear three-plane under coordinate fifth powers. The coordinate forms on that linear space are all nonzero and pairwise nonproportional, precisely by the stated condition. On the complement of its coordinate hyperplanes the covering is connected: small loops around the distinct hyperplanes give all independent fifth-root monodromies modulo diagonal scaling. Its closure is irreducible and all components dominate under the finite map. This excludes $Z$.

If $W$ contains a coordinate vector, the remaining equation on that coordinate hyperplane is a diagonal fifth-degree form. When it has at least three terms it is irreducible, so every possible center degree is a multiple of five, forcing $k=1$.

If $W$ contains a vector supported on exactly two coordinates, its polar splits into five hyperplanes. On each the remaining polar is diagonal of degree five, with the same number of nonzero terms. At least three terms give the same degree-five conclusion. The outstanding cases are support of $W$ of size at most three, or two disjoint two-coordinate directions.

For disjoint pairs, $Y_W$ is a reduced grid of 25 linear three-planes. Put the first direction proportional to $(a,1)$, with invariant coordinate $R=X_i-aX_j$. On the critical sheet $X_i=tX_j,\ t^5=-1/a$, the critical value is
$$
-R^6/[a(t-a)^5].
$$
Transversality excludes $t=a$. Any one value occurs at most twice: the possible $t$'s lie on a circle centered at zero, and fixing the value also fixes their distance to $a$. The same applies to the other pair. For the prescribed base polynomial, at most four sheets can be in $Z$, too few.

Any degree-one component contributes only a coordinate cylinder. Indeed on its linear hyperplane $L=0$, the restriction of the Fermat form has a null direction from $W\cap\ker L$. The fifth powers of at most six distinct nonproportional linear forms are independent, by degree-five interpolation. Thus the restriction can have a null direction only when two coordinates become proportional and their sixth powers cancel. The hyperplane is $X_i=tX_j,\ t^6=-1$; its cylinder is the usual cone over the Fermat surface in the other four coordinates.

It remains to treat support of size three. In general $G$ minus the sum of the sixth powers of the unsupported coordinates depends only on the supported quotient coordinates. Indeed at fixed supported quotient point the vertical critical values form a finite set, while the center projects surjectively over all the unsupported coordinates. A polynomial taking values in that fixed finite set is constant in those coordinates. Thus in the three-coordinate case the product polynomial has form
$$
X^6+Y^6+Z^6-(aX+bY+cZ)^6 .
$$
If one coefficient vanishes, the remaining binary difference has at most two multiple roots, each double, by the analogous two-circle critical-value argument. It has a simple root, and Eisenstein in the third variable proves irreducibility.

For three nonzero coefficients all singularities are ordinary nodes. Normalize the linear form to one; the critical equations are $X_i^5=a_i$. The diagonal Hessian restricted to the tangent hyperplane is nonsingular since its normal vector is $X$ and $\sum X_i^6=1$. Consequently a grouping of degree two or three requires at least eight distinct singular points.

The needed elementary fifth-root count is as follows. An affine plane
$$
A\xi+B\eta+C\zeta=1,\qquad ABC\ne0
$$
contains at most nine members of $\mu_5^3$; if it contains at least eight, it contains nine and its normalized coefficients are fifth roots times signs $+,+,-$, up to permutation.

I checked this finite lemma by exact cyclotomic arithmetic. A short reproducible enumeration: rotate one contained point to $(1,1,1)$. There must be two further points independent from it, since a line contains at most five grid points. For each unordered pair of the other 124 points form $n=(p-1)\times(q-1)$, $D=\sum n_i$. Retain only $D\ne0$ and all $n_i\ne0$. Count grid points satisfying $n\cdot u=D$. Represent elements by five integer coefficients with cyclic convolution, testing zero by equality of all five coefficients. The histogram of retained pairs is
$$
\begin{array}{c|rrrrr}
\text{count}&3&4&6&7&9\\
\text{pairs}&1416&1224&480&900&576.
\end{array}
$$
For all 576 last cases the three $n_i$ equal signed cyclic shifts of $D$, with signs $+,+,-$.

In the ternary polynomial this forces $a_i^6=1,1,-1$ in some order. After rescaling its equation becomes
$$
r_1^6+r_2^6-r_3^6-(r_1+r_2+r_3)^6 .
$$
It contains the two linear factors $r_1+r_3,\ r_2+r_3$. The remaining quartic is irreducible, since these two lines and the quartic already account for all nine nodes by Bézout. Their sum relation shows that again only coordinate cylinders are contributed. This finishes the exclusion.

For a coordinate pair M75 and the multifactor calculation give the full tensor of the surface degree-eight Jacobian piece and the binary degree-four piece. This proves the asserted monomial description.

## 5. The invisible 30-dimensional summand is genuinely difficult for this mechanism

The only degree-twelve monomials without a complementary pair are the permutations of
$$
(3,3,3,3,0,0),\qquad (4,4,1,1,1,1).
$$
There are 30. The full primitive middle dimension is 1751, hence the swept dimension is **1721**.

Both spans are rational Hodge structures: diagonal sixth-root characters have Galois orbits consisting only of a character and its complex conjugate, and the two hidden types interchange under the complement $\alpha_i\mapsto4-\alpha_i$. All these middle character spaces are of type $(2,2)$. The hidden span is orthogonal to the swept span by the Jacobian socle pairing.

Moreover **the invisible summand contains rational markings with $I_5=J(F)_5$**. In
$$
R=\mathbf C[X_1,\ldots,X_6]/(X_i^5)
$$
take the complex witness
$$
P=e_4(X_1^3,\ldots,X_6^3)
       +(X_1\cdots X_6)e_2(X_1^3,\ldots,X_6^3).
$$
Multiplication by $P$ is injective on $R_5$. To see this, split input monomials by residues $\epsilon_i\in\{0,1,2\}$ of their exponents modulo three. Write $a,b$ for the counts of ones and twos. Then $a+2b=5$ or $2$. The first summand of $P$ preserves the residue pattern; the second shifts every residue by one cyclically.

For $a+2b=5$, the first summand is nonzero on the unique monomial of each pattern. For $a+2b=2$ with $a=2$, its matrix is the six-variable subset-incidence matrix $J-1$ from one raised exponent to five, hence invertible. The remaining case has a single two at index $i$; its possible kernel vectors are
$$
X_i^2\sum_{j\ne i} c_j X_j^3,\qquad \sum c_j=0.
$$
There are only two possible collisions between initial patterns under the cyclic shift: $(a,b)=(1,2)\to(3,1)$ and $(0,1)\to(5,0)$. The former source is already forced zero by its own first-summand output. For the latter, the shifted output has every raised four-subset containing $i$, whereas the first-summand output of the target pattern also has subsets omitting $i$. Thus no cancellation is possible. The remaining shifted equations are $\sum_{j\in S}c_j=0$ for every three-subset of the other five indices, forcing all $c_j=0$.

Injectivity is open, so rational vectors in the invisible rational summand attain it. They pair trivially with **every** swept cylinder from **every transverse projection**, not merely the coordinate projections.

For comparison, the visible summand also contains such vectors: $(\sum X_i^2)^6$ has only complementary-pair monomials, and its multiplication is injective on $R_5$ by ordinary monomial-CI Lefschetz after splitting by parity. Thus low apolar rank alone distinguishes neither visibility nor invisibility.

No repository edits were made. The finite certificates above are the arithmetic computations performed for these results.

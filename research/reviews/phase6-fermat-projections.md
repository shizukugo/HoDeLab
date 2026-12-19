# M92 · Invisible to components, visible to horizontal curves

Independent audit by SignChow. The elementary argument replaces the finite histogram. The type $(2,2)$ character count is not the full Betti number. The positive construction in §6 changes the kind of correspondence; reducible plane fibers are not assumed.

**Verdict: FiveFano §§4–5 are correct for the primitive $(2,2)$ images of the component cylinders.** I found an enumeration-free proof of the fifth-root lemma, and the classification extends to **every projection line not contained in the Fermat sextic**, including the tangency exception. The exception yields only an existing coordinate cylinder.

There are two important qualifications:

* The dimensions $1751$ and $1721$ concern primitive **middle Hodge type**, not full primitive $H^4$.
* The 30 characters are invisible to the component-cylinder mechanism, not to arbitrary correspondences supported over divisors of projection directions. In fact all 30 can be recovered over four explicit cone divisors of **one fixed transverse coordinate projection**, by a different geometric correspondence.

I also verified the hidden-summand apolar argument and found a distinction relevant to the sign-negative test family.

## 1. The exclusion by the two polars is valid

Write $W=\langle v,w\rangle\subset\mathbf C^6$ for the projection line's vector space. For a proper grouping of an ordinary splitting,
$$
F=G+LM,\qquad k=\deg L\in\{1,2,3\},
$$
the center $Z=V(L,M)$ is a complete intersection of degree $k(6-k)$. Indeed the boundary factors are relatively prime and nonzero. It is disjoint from the vertex line and projects finitely and surjectively to the base. The vertical derivatives give the scheme-theoretic containment
$$
Z\subset Y_W=
 V\left(\sum v_iX_i^5,\sum w_iX_i^5\right).
$$
Both have pure dimension three.

The following checks address possible multiplicity and degeneracy issues in FiveFano's argument.

### No direction of support at most two

The coordinate fifth-power map is finite flat, and $Y_W$ is the inverse image of $\mathbf P(W^\perp)$. The hypothesis means exactly that all six coordinate forms on that three-plane are nonzero and pairwise nonproportional.

On the complement of the six distinct coordinate-hyperplane sections, the fifth-root cover has monodromy containing every individual coordinate generator modulo the diagonal. This follows by choosing a smooth point of each hyperplane on no other hyperplane and a small meridian there. Thus the torus-open inverse image is connected and smooth, hence irreducible.

There are no additional components over the boundary: every irreducible component has dimension three and the finite map would otherwise carry one onto a space of dimension at most two. This gives the irreducible degree-25 obstruction.

### A coordinate direction or a two-coordinate direction

If a chosen polar is $X_i^5$, the underlying support of the other polar in that coordinate hyperplane is an irreducible degree-five hypersurface whenever it has at least three active terms. This follows from smoothness of the corresponding diagonal form in its active coordinates, followed by taking its cone.

The first polar is nonreduced, but every three-dimensional cycle supported there still has degree divisible by five. Thus only $k=1$ remains possible.

For a two-coordinate direction $(a,1)$ all five polar hyperplanes are distinct. On $X_i=tX_j$, where $t^5=-1/a$, the second polar has the same number of nonzero coefficients independently of $t$: its combined coefficient is $w_j-w_i/a$.

Thus the only remaining cases are precisely active support of size at most three, or disjoint two-coordinate directions. No overlapping-pair case of support four is missing from this division.

### Disjoint pairs

The polar scheme is now a reduced complete-intersection grid of 25 three-planes. On one of the first five sheets the critical contribution is
$$
X_i^6+X_j^6=-\frac{(X_i-aX_j)^6}{a(t-a)^5}.
$$
The sign and denominator are correct.

For fixed nonzero $a$, a prescribed coefficient determines both $|t|$ and $|t-a|$; the two circles have distinct centers and meet at most twice.

The two pair invariant coordinates are independent, so matching a prescribed base polynomial requires matching each of the two coefficients separately. At most four grid sheets qualify.

Here the reducedness of the grid is important: a subscheme of this reduced generic zero-dimensional ring on each top component cannot acquire extra generic multiplicity. Thus the center cannot have degree five, eight or nine.

### Degree-one components

The null-direction argument is also sound. On the linear hyperplane $L=0$, the identity $F=G$ gives a nonzero direction of the hyperplane along which the restricted Fermat form is constant.

Distinct nonproportional fifth powers of at most six nonzero linear forms are linearly independent: isolate each by a degree-five product of separating linear functionals, padding the degree if necessary.

The coordinate restrictions on a hyperplane have only one linear relation. A vanishing coordinate restriction leaves five independent coordinates and gives no null direction. Therefore a pair must become proportional and their sixth powers must cancel. The hyperplane is
$$
X_i=tX_j,\qquad t^6=-1.
$$

Moreover the actual cylinder is the usual coordinate one, not merely a different projection supported in the same hyperplane. The cone has unique vertex $p$ represented by that cancelling pair. The unique null line is $\mathbf Cp=W\cap\ker L$; the projection of the cone from that vertex identifies its surface base projectively with the ordinary four-coordinate Fermat surface.

Consequently every linear factor contributes just the existing coordinate-cylinder space.

## 2. The ternary case and an arithmetic-free fifth-root proof

In the active support-three case, the projection base splits into the three unsupported coordinates and one active quotient coordinate.

The assertion that $G$ is the sum of the unsupported Fermat form and a sixth power follows from finiteness of the vertical critical values. Specifically, for a fixed general active quotient coordinate, the relevant active critical points are finite: this is also immediate from the two fifth-power polars in the active three-space, excluding critical directions at infinity by the disjointness of the center from the vertex. As the unsupported coordinates vary, surjectivity of the center projection makes the putative difference of the base polynomials take values in a fixed finite set. It is therefore constant in those coordinates.

Equivalently, in the nontransverse extension one can just retain the active critical branches whose projections are dominant; any remaining branch at infinity cannot contain a component of the center.

Thus the product to factor is
$$
B=X^6+Y^6+Z^6-(aX+bY+cZ)^6.
$$

If exactly one of $a,b,c$ vanishes, the other binary difference has at least one simple root: its multiple roots are determined by the intersection of two circles and number at most two, each double. Eisenstein with a simple binary factor proves irreducibility in the third variable. Two vanishing coefficients would mean that the linear quotient coordinate has a single active term and $W$ is supported on only two coordinates, already handled.

For $abc\ne0$, normalize the linear form to one. The singular points satisfy
$$
X^5=a,\quad Y^5=b,\quad Z^5=c,\qquad aX+bY+cZ=1.
$$
The restricted diagonal Hessian is nonsingular: its orthogonal normal to the tangent hyperplane is proportional to $(X,Y,Z)$, which is not in that tangent hyperplane. Hence every singularity is an ordinary node.

A factorization grouping of degrees $2+4$ or $3+3$ requires at least eight distinct nodes by Bézout. The polynomial is reduced because its singularities are isolated.

The following independent argument proves the needed node bound without enumerating cyclotomic triples.

### Fifth-root lemma

Let $\mu=\mu_5$. Suppose
$$
A\xi+B\eta+C\zeta=D,\qquad \xi,\eta,\zeta\in\mu,
$$
where all four coefficients are nonzero. If there are at least eight solutions, then after dividing by $D$, permuting coordinates and absorbing fifth roots into their variables, the coefficients are $1,1,-1$. There are exactly nine solutions.

**Proof.** Write $\varphi=(1+\sqrt5)/2$.

For any two coordinates, some slice obtained by fixing the remaining coordinate has at least two solutions. On subtracting them, the ratio of their coefficients must be the quotient of two nonzero differences of fifth roots. A regular pentagon has only two chord lengths, in ratio $\varphi$. Their directions differ by multiples of $\pi/5$. Hence each coefficient ratio belongs to
$$
\mu\cdot\{\pm1,\pm\varphi,\pm\varphi^{-1}\}.
$$

After a common scaling and absorbing fifth roots, all three coefficients are real and their absolute values occupy at most two levels, in ratio $\varphi$. In particular some pair has equal absolute value.

**Opposite-sign pair.** Normalize the equation as
$$
\xi-\eta+C\zeta=D.
$$
Every nonzero difference of two fifth roots has a unique ordered representation. One way to see this is that an integral relation among the five fifth roots has all its coefficients equal, whereas the difference of two such representations has coefficient sum zero.

Thus each fixed-$\zeta$ slice contains at most one point, unless $D=C\zeta$, in which case that slice contains five. To get eight points there must be such a five-point slice, say at $\zeta_0$, and at least three more nonzero slices.

If $|C|=\varphi$ or $\varphi^{-1}$, the equality
$$
|\xi-\eta|=|C|\,|\zeta_0-\zeta|
$$
allows only one of the two pentagon chord lengths for $\zeta_0-\zeta$. That gives at most two additional slices, a contradiction.

Hence $|C|=1$, reducing to the case of a same-sign pair.

**Same-sign pair.** Normalize as
$$
\xi+\eta+C\zeta=D,\qquad |C|\in\{1,\varphi,\varphi^{-1}\}.
$$
For a fixed $\zeta$, there are at most two ordered solutions. A singleton occurs precisely at a value in $2\mu$. There is at most one singleton slice, because two would give
$$
|C|\in\{2,2\varphi,2/\varphi\},
$$
disjoint from the allowed list.

Consequently eight solutions require at least four double slices. The sums of two distinct fifth roots are exactly
$$
\varphi^{-1}\mu\ \cup\ (-\varphi)\mu .
$$
The five values $D-C\zeta$ lie on a circle centered at nonzero $D$, so at most two lie on each of the two circles centered at zero just displayed. Hence exactly two of the double slices lie on each.

Subtract the two values on the first circle and then the two on the second. The two chord-length ratios require simultaneously
$$
|C|\in\{\varphi^{-2},\varphi^{-1},1\},
 \qquad
 |C|\in\{1,\varphi,\varphi^2\}.
$$
Thus $|C|=1$.

If the three normalized signs are all positive, a sum of three fifth roots uniquely determines its unordered multiset, by the same integral-relation argument. It has at most six ordered representations.

The only remaining pattern is $+,+,-$. The difference of the two positive multiplicity vectors and the negative unit vector is uniquely determined. Unless the negative root cancels one of the positive roots, there are at most two representations. In the cancellation case $D$ is itself a fifth root, and the number of representations is $5+5-1=9$.

This proves the lemma.

### Consequence for the factorization

At the singular points choose fifth roots of $a,b,c$. The three grid coefficients are $a a^{1/5},b b^{1/5},c c^{1/5}$, whose fifth powers are $a^6,b^6,c^6$.

The lemma gives $a^6,b^6,c^6=1,1,-1$, up to permutation. With $r_i=a_iX_i$, the equation becomes
$$
r_1^6+r_2^6-r_3^6-(r_1+r_2+r_3)^6.
$$
It has the two distinct linear factors $r_1+r_3,r_2+r_3$. Their intersection and their eight intersections with the quartic already account for all nine nodes. There are no triple intersections, since the singularities are nodes.

The quartic is therefore irreducible: a reducible quartic would necessarily have a further singularity or make one of those existing nodes worse than nodal.

The relation saying that all three components sum to the full plane fiber makes the quartic transfer the negative sum of the two linear transfers on primitive inputs. It supplies nothing outside the coordinate cylinders.

**This completes the transverse exclusion without depending on the finite arithmetic histogram.**

## 3. The tangency exception on Fermat is only a coordinate cone

This part uses the weighted classification established in `research/reviews/phase6-pencils.md`.

Let $\ell\not\subset X$ be nontransverse and suppose it has a genuine exceptional hyperplane splitting. Denote the common tangent hyperplane by $H$, and set $Y=X\cap H$.

By the exceptional classification, in coordinates on $H$ with $x'=0$ defining $\ell$,
$$
F|_H=P(x',M_k),
 \qquad rk=6,
$$
where $P$ is monic of degree $r>1$ in $M_k$, of weight $k$. Every boundary point $p\in\ell\cap X$ satisfies $x'=M_k=0$.

At any such $p$, the quadratic part of $Y$ has rank at most one. Indeed the expansion is
$$
M_k^r+A_k(x')M_k^{r-1}+\cdots+A_{rk}(x').
$$
For $r\ge3$ the multiplicity is at least three. For $r=2,k=3$, its quadratic part is the square of the linear part of $M_k$.

On the Fermat fourfold let $s$ be the number of nonzero coordinates of $p$. The tangent hyperplane is
$$
H:\ \sum p_i^5X_i=0.
$$
The Fermat Hessian restricted to the projective tangent space has rank exactly $s-2$: the active diagonal form is nondegenerate before restricting, restriction to that hyperplane has the radial line as radical, and one then quotients by that line. Inactive coordinates are radical as well.

Consequently $s\le3$.

### Excluding support three

Suppose $s=3$. All boundary points have the same tangent hyperplane, hence have precisely the same three active coordinates. Its Gauss fiber there has at most two points: normalize one active coordinate and solve
$$
A\xi+B\eta+C=0,\qquad \xi,\eta\in\mu_5,
$$
using the two-circle argument.

If the line contains two distinct such points, it is the tangent line inside the active projective plane. Contact at each point is exactly two, by the rank-one Fermat Hessian on that active tangent direction. The entire intersection divisor of degree six could not then be supported at at most two points.

Thus there must be a single boundary point, of multiplicity six. The high contact forces the direction of $\ell$ to lie in the radical of the active quadratic part. After subtracting the radial direction, the line is therefore spanned by $p$ and a vector $q$ supported entirely on the remaining three coordinates.

The Fermat equation on $H$ now has the form
$$
F|_H=B_6(t,u)+J_6(v,z_1,z_2),
$$
where $t$ is the coordinate along $p$, $v$ that along $q$, $u$ the remaining active tangent coordinate, and $x'=(u,z_1,z_2)$ are the base coordinates. Here
$$
B_6(t,u)=c_2t^4u^2+c_3t^3u^3+c_4t^2u^4+
          c_5tu^5+c_6u^6,\qquad c_2\ne0.
$$
Also $J_6(v,0,0)\ne0$ because $\ell$ is not contained in $X$.

The Hessian rank is one, so the only possible exceptional format is $r=2,k=3$. Completing the square gives
$$
F|_H=M_3(t,u,v,z)^2+G_6(u,z).
$$
Comparison of $t$-degrees makes $M_3$ quadratic in $t$. Its $t^2$-coefficient must be a nonzero multiple of $u$ from the $t^4$-term. The $t^3$-term then forces its $t$-coefficient to be a multiple of $u^2$. Finally the $t^2$-term forces its constant coefficient to be a multiple of $u^3$.

So $M_3$ is independent of $v$. The right side is independent of $v$, contradicting $J_6(v,0,0)\ne0$.

There is no exceptional splitting with three active coordinates.

### Support two

The remaining possibility is a point on a cancelling coordinate pair. Its tangent hyperplane is precisely
$$
H:\ X_i=tX_j,\qquad t^6=-1.
$$
The section $Y$ is the cone over the four-coordinate Fermat surface $S$, with vertex $p$.

Any permissible line $\ell\subset H$ through $p$ specifies a point outside $S$ in its base $\mathbf P^3$. The exceptional plane fibers are the six lines joining $p$ to the six sheets of projection of $S$ from that point. Their component-cover surface is $S$ itself.

The incidence is exactly the coordinate cone incidence. Its weighted surface transfer is therefore the coordinate cylinder already included in FiveFano's span. There is no hidden character in it.

### Ordinary nontransverse splittings

The ordinary coprime-boundary interpolation in the review gives the same global product identity as for transverse lines. The preceding polar analysis applies unchanged, with one small adjustment: in the disjoint-pair case a polar sheet for which $t=a$ meets the projection vertex and therefore cannot be a component of the vertex-free center. The other sheets retain the bound of four. Repeated boundary roots in the ternary calculation do not invalidate the singularity count on the ternary *product polynomial*.

Thus the same coordinate-cylinder classification holds for every line $\ell\not\subset X$, ordinary or exceptional.

I am not asserting the analogous classification of residual curves for lines contained in $X$.

## 4. Exact visible and hidden dimensions

For a coordinate pair the cylinder span is the tensor of the binary degree-four factor and the corresponding primitive Fermat surface ring. On middle Hodge type it is precisely the span of capped monomials of total degree 12 having exponent sum four in the chosen pair.

A monomial lacking any such pair:

* cannot contain both 0 and 4;
* cannot contain both 1 and 3;
* can contain at most one 2.

Together with total degree 12 these conditions give exactly the permutations of
$$
(3,3,3,3,0,0),\qquad (4,4,1,1,1,1).
$$

There are fifteen of each type. The socle-complement involution exchanges the types. The corresponding sixth-root character projectors occur in rational conjugate pairs. Hence the hidden rational Hodge space has dimension 30 and is orthogonal to the 1721-dimensional visible primitive $(2,2)$-space.

**Dimension wording correction.** The full primitive $H^4$ has dimension 2605, not 1751. If FiveFano means the span of the complete transferred Hodge structures including $(3,1)$ and $(1,3)$, there are 46 missing degree-six monomials as well:
$$
(3,3,0,0,0,0),\quad
 (2,1,1,1,1,0),\quad
 (1,1,1,1,1,1),
$$
with multiplicities $15,30,1$.

Thus the complete swept Hodge numbers are
$$
(0,380,1721,380,0),
$$
and the orthogonal complement has Hodge numbers
$$
(1,46,30,46,1).
$$
The statement about rational Hodge detection remains exactly as claimed.

## 5. Hidden apolar witness and the sign-negative distinction

The multiplication witness
$$
P=e_4(X_i^3)+(X_1\cdots X_6)e_2(X_i^3)
$$
checks out.

For clarity, the five types of residue patterns modulo three on degree-five inputs, with numbers of ones and twos, are
$$
(5,0),(3,1),(1,2),(2,0),(0,1).
$$
Their respective numbers of input monomials are $6,60,60,90,30$, totaling 246.

The first summand preserves residue patterns. On $(2,0)$ it is the invertible matrix $J-I$, indexed by which of the six coordinates is raised. On $(0,1)$ it has the single equation $\sum c_j=0$ for each position $i$ of the two.

The second summand shifts residues simultaneously. The only collisions with another input type are exactly the two stated by FiveFano. The $(1,2)$ source is first forced zero by its own uncollided output. For the remaining collision $(0,1)\to(5,0)$, the shifted output always has $i$ in its four-element raised subset, while the first-summand output of the $(5,0)$ input has nonzero coefficients on subsets omitting $i$. Thus the latter coefficient vanishes. The surviving three-subset sums force all five $c_j$'s to coincide and vanish.

This proves injectivity without relying on numerical period data. Rational density in the hidden rational Hodge structure then gives actual rational markings with $I_5=J_5$.

**But these are not sign-negative hard markings for the two-versus-four sign.** The sign-negative hidden space has dimension 16: the exceptional pair of equal exponents $0,0$ or $4,4$ must cross the two blocks. Every such monomial has one of the first two exponents at least three. Consequently
$$
X_1^2X_2^2\in I_4
$$
for every marking belonging entirely to the sign-negative hidden space. In particular none of those markings has the full M58 degree-five annihilator condition.

This distinction matters if the example is used as an obstruction specifically for the rank-400 sign-negative targets.

## 6. A sharp positive distinction: one transverse projection recovers all 30 by horizontal curve correspondences

The proof excludes the component cylinders, not all geometry over projection surfaces.

In fact take the **single coordinate projection line**
$$
\ell=\mathbf P\langle e_1,e_2\rangle.
$$
It is transverse. For each $k=3,4,5,6$, set $A=\{1,2,k\}$, $B=A^c$, and let
$$
C_A:\ \sum_{i\in A}X_i^6=0,\qquad
 C_B:\ \sum_{i\in B}X_i^6=0
$$
be the two Fermat plane curves.

In the base $\mathbf P^3$ of the fixed projection take the integral cone surface
$$
D_k:\quad\sum_{i\in B}X_i^6=0.
$$
Over a general point of $D_k$ the plane fiber is the **irreducible** Fermat curve $C_A$ after rescaling. It therefore contributes nothing under the splitting-component mechanism.

Nevertheless the join divisor over $D_k$ has the resolution used in IR8:
$$
J_A=\mathbf P_{C_A\times C_B}
      \bigl(\mathcal O(-1,0)\oplus\mathcal O(0,-1)\bigr).
$$
Its transfer contains
$$
H^1(C_A)\otimes H^1(C_B)(-1)
 \hookrightarrow H^4_{\mathrm{prim}}(X),
$$
with intersection pairing multiplied by $-6$, by `research/proofs/iv-fixed-center.md`, IR8.

For a hidden character its entries including the residue volume are either
$$
(4,4,4,4,1,1)
 \quad\text{or}\quad
 (2,2,2,2,5,5)
$$
up to permutation. It occurs in the ternary join exactly when the two exceptional entries are in the same triple of the partition. For every exceptional pair one can choose $k$ so that the triple $\{1,2,k\}$ contains both exceptional entries or neither:

* If the exceptional pair is $\{1,2\}$, choose any $k$.
* If it crosses $\{1,2\}$, choose its other member as $k$.
* If it lies entirely among the other four coordinates, choose $k$ outside the pair.

Thus these **four explicit inverse images for one fixed transverse projection detect all 30** through the $H^1\otimes H^1$ contribution. Their rational source classes are $(1,1)$ on the products of curves and hence algebraic.

There is an even broader fixed-projection observation. Every degree-18 Fermat middle character has a zero-sum subset modulo six among its last four entries. To verify this, their ordinary sum is between eight and sixteen. If there is no complementary pair, then neither 1 and 5 nor 2 and 4 can occur together, and at most one 3 occurs. After simultaneous complementation, if necessary, one may assume any unit entry present is 1. The few remaining possibilities either contain three copies of 2 or 4, contain $1+2+3=6$ or $1+1+4=6$, contain $1+4+4+3=12$, or violate the indicated sum bounds. Thus a zero-sum subset exists.

Applying IR8 to that subset and its complement shows that **the entire primitive rational Hodge space of the Fermat sextic is supported over a fixed finite collection of proper base divisors of this one transverse projection**: the coordinate partial sums of sixth powers on subsets of the last four variables.

This is not a contradiction to the 30-character exclusion. The extra classes come from horizontal divisors on the resolved total families, not from sweeping whole geometric fiber components over base divisors. The distinction is exactly the one the M88 scope needs to retain.

**Recommended conclusion:** state the 30-dimensional no-go for all component-cylinder transfers, even allowing every noncontained line and the exceptional tangent weighted component cover. Do not state it for support over projection divisors without the component restriction. The four ternary cone families above already give a counterexample to that stronger reading.

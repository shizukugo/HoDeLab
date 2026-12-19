# IX.110 · A uniform finite rank test from one ordinary double point

## 1. The matrix

Assume exactly the hypotheses of [IX.108 §1](ix-short-arc.md) on the non-plane cubic pencil, including the Picard-one degree-two K3, three distinct marks and ordinary double at $Q$. Write $f_0(x,xu)=x^2G(x,u)$, $G(0,u)=a(u-b)(u-c)$, $\Omega=\phi(x,y)dx\wedge dy$. Compute just
\[
     I_j=\int_b^c [x^{j-1}]\ \phi(x,xu)G(x,u)^{j+1}\,du,\qquad 0\le j\le889 .       \tag{1}
\]
Set $I_0=0$ (negative coefficient). These are elementary integrals of polynomials; they are the coefficients of the short arc $I$ by [IX.109](ix-arc-recognition.md). Form an **$888\times82$** matrix. Rows are coefficients of $t^0,\ldots,t^{887}$; columns are the following truncated series, with ordinary differentiation:
\[
 \begin{array}{c|c|c}
  \text{columns}&\text{range}&\text{number}\\\hline
  t^a I''&0\le a\le21&22\\
  t^a I' &0\le a\le20&21\\
  t^a I  &0\le a\le19&20\\
  t^a    &0\le a\le18&19.
 \end{array}                                                          \tag{2}
\]
**Theorem.** The original-base generic Jacobian gives a nonscalar return if and only if the matrix has rank less than 82. In the positive case the endomorphism field on $T$ is totally real cubic, and all its elements act by algebraic correspondences. No field or integral order is an input. In particular for an algebraic equation this is a finite exact algebraic test, not a numerical search for a differential equation. One nonzero maximal minor, even computed by good reduction, excludes that pencil. Conversely a modular rank drop alone proves nothing in characteristic zero. The hypotheses on the K3 and the pencil must still be checked; they are **not** outputs of a matrix of local coefficients.

## 2. Bounds on the multivalued functions

Every branch of $I$ is a relative period of $\eta=\Omega/dt$. On a bounded sector at any finite missing point, in coordinate $u$ vanishing there, every such branch is $O(|u|^{-1+\epsilon})$ for some $\epsilon>0$. At infinity in $u=1/t$ the corresponding bound is $O(|u|^{1+\epsilon})$. These hold also for differences and for arbitrary absolute periods. Differentiating $j$ times with respect to $t$ decreases the finite exponent by $j$ and increases the infinity exponent by $j$, by Cauchy on slightly smaller sectors. A finite number of continuations on one revolution can be covered by such bounds.

Here are details including the endpoints. Take semistable reduction of the pointed family after $u=s^e$ and resolve on a regular semistable model mapping to the original smooth resolved surface. One can use the semistable reduction of the given surface locally: resolve the fibre with the sections to normal crossings, take a divisible root and resolve the resulting cyclic node charts (at the semistable stage the chart $xy=s^a$ has its regular chain resolution). The pulled-back top form is holomorphic; after dividing by $ds$ it is a section of the relative dualizing sheaf, locally bounded times $dx/x$ on the annuli $xy=s$. A flat relative arc can be represented on a sector by paths on the compact pieces and finitely many crossings and windings of these annuli. This follows by trivializing the cut surfaces with marked sections and fixed boundary radii, using radial paths with bounded angular changes on the chosen sector. Every additional fixed absolute homology class has the same description. The integrals are $O(1+|\log|s||)$ before dividing by $du/ds=e s^{e-1}$. Sections on a regular reduced semistable fibre meet the smooth locus, since both coordinates of a node cannot vanish along a section of $xy=s$. Thus any fixed $0<\epsilon<1/e$ works for the finite estimate. At infinity one multiplies also by $-u^2$. This proves the bounds without a simple-pole assumption on a derivative of a finite-monodromy eigencomponent.

For clarity we record the **local parabolic property** of the arc cocycle. Its restriction to a small punctured disk is a coboundary over $\mathbf Q$. As in IX.109 §2 the cohomology class is the edge of the section difference. Add a rational linear combination of components of the missing fibre to that divisor so it has degree zero on every component. This is possible by the vertical intersection matrix: its kernel is spanned by the multiplicity vector and the compatibility condition is degree zero on the whole fibre. Its class on a sufficiently small tube of the fibre is zero. Indeed the tube cohomology is that of the central fibre by proper base change/topological retraction, and degree two on the reduced curve is detected by the degrees on its components. It is unchanged on the punctured tube, proving the assertion. In particular at any missing point one can change the relative arc by a rational absolute cycle so it becomes locally monodromy fixed. A single-valued branch combination with the strict exponent $>-1$ at a finite point is holomorphic there, by removability of the negative Laurent terms.

Write $V$ for the absolute rank-twelve homology, and $\delta_x=\operatorname{rank}(M_x-1)$ for its local defects, including infinity. There are no global invariants by irregularity zero and the global invariant cycle theorem. The parabolic dimension is $20+7-c_{\rm tot}\le24$, since at least the three components in excess occur at the triple line. Hence
\[
                       \sum_x\delta_x\le48                              \tag{3}
\]
by the Euler characteristic formula on the sphere. For **every** linear combination
\[
           F=P_2 I''+P_1 I'+P_0 I+Q_0                              \tag{4}
\]
with polynomial degrees bounded as in (2), the span of its continuations has dimension $M\le13$. Indeed all differences come from applying the same operator to absolute periods. More precisely this span is a quotient of a subrepresentation of the relative arc space: assign a relative class $\gamma$ its period operated on by the $P_i$, plus the multiple of $Q_0$ given by its boundary coefficient. This assignment respects continuation. The relative extension by the boundary line is locally split by the parabolic property, so the local rank of $M_x-1$ on this span is **at most $\delta_x$**, with no additional cost per puncture. Its local eigenvalues are roots of unity by semistable reduction.

## 3. A necessary equation of bounded degree

If the pencil detects, take independent period functions $p_1,p_2$ spanning the differences of $I$. Their monodromy is determinant one by the symplectic form on the active rank-two plane. Let $d_x$ be the defect on this plane. The parabolic dimension is eight by IX.108, hence $\sum_x d_x=12$. Use the determinants of the two period columns in derivative rows $01,02,12$, denoted $W_{01},W_{02},W_{12}$, and let $W_{012}$ be the determinant of the two period columns and the column of $I$ in rows $0,1,2$. All four are single-valued by the determinant and difference assertions. Expansion gives
\[
               W_{01}I''-W_{02}I'+W_{12}I-W_{012}=0,
\]
with $W_{01}\not\equiv0$ by independence.

At a finite singularity choose first a basis adapted to the fixed subspace on the two periods. Also replace $I$ locally by a monodromy-invariant lift by the preceding parabolic property, without changing $W_{012}$ (the relevant absolute periods are in the span of the two columns). Fixed columns are holomorphic, with derivatives holomorphic. Each of these determinants has pole order at most $2d_x$. In fact with one varying column the worst exponent is strictly greater than $-3$, so at worst a double pole. With two the two worst rows give strictly greater than $-5$, so at worst a fourth-order pole. There are no other poles at finite points. At infinity the exponents are strictly greater than $3,4,5,6$ for the respective four determinants. Thus multiplication by
\[
                         \prod_{x\ne\infty}(t-x)^{2d_x}
\]
of degree at most 24 gives polynomials of degrees at most $21,20,19,18$, respectively (these bounds allow slack). This proves the necessary rank drop. Nothing here requires locating the missing points or actually forming that product.

## 4. Why 888 terms of the relation suffice

Suppose a nonzero vector of coefficients is in the kernel of (2). Thus $F$ in (4) is holomorphic at the marked point zero and vanishes there to order $L\ge888$ unless identically zero. Suppose it is not identically zero. Take the Wronskian $W$ of a basis of its continuation span, using rows $0,\ldots,M-1$. It is not identically zero, by the ordinary analytic Wronskian criterion (triangularize the constant span by distinct initial exponents at an ordinary point). Some positive integer power $W^N$ is single-valued: its determinant character has finite image since the base is a punctured sphere and each local determinant is a root of unity. Our sector bounds imply that this power is meromorphic on the whole sphere. We count orders divided by $N$; the sum is zero.

At a finite point take the locally split **full** relative system. In its image under the map of §2, images of invariant relative classes are holomorphic even after applying the polynomial differential operator, since the original single-valued period had growth strictly better than a simple pole. They span a subspace of codimension at most $\delta_x$ in that image. Intersect with the span of the continuations of $F$. Hence a basis there has at most $\delta_x$ columns that need a growth estimate. This argument uses the image of the fixed subspace before applying derivatives. A single-valued function that is only invariant in a differential quotient could have a pole.

Each uncontrolled column in any row has growth exponent strictly greater than $-3-(M-1)=-(M+2)$ at a finite point. Thus the order contribution is at least $-(M+2)\delta_x$, strictly better when $\delta_x>0$. At zero include the actual column $F$ in the holomorphic subspace (enlarging that subspace if needed), obtaining the additional gain $L-(M-1)$. At infinity the rows of (4) and its continuations have growth at most $O(|t|^{18-i})$ for derivative row $i$: the three products use respectively $21-3,20-2,19-1$, and the polynomial term has degree 18. Therefore the pole contribution there is at most $18M-M(M-1)/2$. Summing, and using that the marked triple line has nontrivial inertia, gives
\[
      L<(M+2)48 +18M-M(M-1)/2 +M-1\ \le\ 888
\]
by $1\le M\le13$. This contradiction proves $F\equiv0$. Its polynomial part alone cannot give a nontrivial relation. Thus $I$ has homogeneous order at most three, by differentiating an inhomogeneous equation after division by its nonzero right side, or already at most two for zero right side. [IX.109](ix-arc-recognition.md) proves detection and rules out the lower orders. This proves sufficiency.

## 5. Deployment and limitations

The test uses only the pencil equation with its ordered choice of the two tangents (reversing them changes the sign of all three period blocks). At the ordinary double centre of the double plane, $f_0$ singular implies the point is off the branch since the $w$ term has nonzero coefficient. In plane affine coordinates one may therefore use the power series for the specified square root of $F_6$, and take $\phi=1/w$ up to a constant. Equation (1) requires only additions, multiplications, division by nonzero local constants and integration of polynomials between algebraic endpoints. To compute one column block from the coefficients use $I_j$, $(j+1)I_{j+1}$ and $(j+1)(j+2)I_{j+2}$ with shifts by the column exponent; negative row indices give zero. More efficiently, eliminate the 19 polynomial columns by using the remaining rows $19,\ldots,887$ on the 63 other columns. Full rank of **any** 63-row minor from that tail is a negative certificate. A rank drop requires every row through the stated bound, unless a separate exact relation is supplied.

This is a finite substitute for finding the appropriate global period basis and its semisimple factors on the indicated stratum. It is not an algorithm here for verifying Picard number one on arbitrary input or solving all the resulting determinantal equations. In particular rank drops on K3 surfaces with additional divisor classes do not constitute positive examples. The earlier topological theorem, not this ordinary-centre test, covers colliding base marks and repeated tangent cones.

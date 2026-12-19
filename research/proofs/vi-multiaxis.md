# M55 · Several cyclic axes and a focal obstruction to covering by lines

The one-axis argument [M48](../reports/VI_SEXTIC_EXTENSION.md) uses isolated singularities of an auxiliary hypersurface. With several axes that hypothesis is no longer automatic. A bound on the degree of the Gauss map of a covering line replaces it. There is a second difference: the original section can lie entirely in the union of lines even when that union is proper. We extract support on a general graph first.

## 1. Statement

Put \(N=2n+2\), \(n\ge2\), \(d\ge N\), \(m=d-N+1\). Let \(X=V(F)\subset\mathbf P^{N-1}\) be smooth of degree \(d\), with a nonzero primitive rational middle Hodge marking \(\alpha\). Suppose that for some \(1\le a<d\), \(b=d-a\), there is a weighted homogeneous polynomial
\[
 A(x,z)=F(x)+\sum_{j=1}^k A_j(x,z),
 \qquad \deg_x A_j=d-jb,\qquad \deg_z A_j=j,
\]
in \(m\) auxiliary variables of weight \(b\), with \(A_1=\sum_{i=1}^m g_i z_i\) and every \(g_i\ne0\). Suppose the marking stays Hodge on the nearby smooth graphs
\[
 X_{\ell}=V(A(x,\ell_1(x)^b,\ldots,\ell_m(x)^b)),
 \qquad \ell\in S_1^m.
\]

**Theorem.** If \(b>m\), the marking is supported on a divisor in the complete system \(|\mathcal O_X(E)|\), where
\[
 E=d!\left(d\sum_{j=1}^d\frac1j-d-1\right).
\]
It restricts nontrivially there and gives a nonzero rational normal-function singularity in that complete system. For \(n=2\) the marking is a rational algebraic class. No assumption on isolated singularities of the auxiliary hypersurface, or on an algebraic representative of the marking, is made.

In particular [M46](../reports/VI_NONLINEAR_FLOW.md) supplies the hypotheses at smooth general points of its marked branch whenever
\[
 \dim I_a\ge d-N+1,\qquad a\le N-2,
\]
in addition to its own tangent and depth hypotheses. Choose \(m\) independent first equations, set the other auxiliary coordinates to zero and substitute \(z_i=\ell_i^b\). The support and detection conclusions specialize to the original marked fiber as described below. The inequality \(a\le N-2\) is precisely \(b>m\); it does not require \(2a<d\).

## 2. A focal bound in the presence of singularities

Let \(Y=V(P)\subset\mathbf P^d\) be any integral hypersurface of degree \(d\). Suppose an irreducible reduced component of its variety of lines covers \(Y\). Let \(L\) be a general line in this component. It is not contained in the singular locus. Define
\[
 c=\deg\gcd\big((\partial_iP)|_L\big)_i,\qquad e=d-1-c.
\]
Thus \(e\) is the degree of the Gauss linear system on \(L\) after removing its common base divisor.

**Claim.** The line meets \(\operatorname{Sing}Y\), and \(e\le\dim\operatorname{Sing}Y\).

Indeed the differential of the defining polynomial gives the exact sequence on \(L\)
\[
 0\longrightarrow N_{L/Y}\longrightarrow
 \mathcal O_L(1)^{d-1}\longrightarrow \mathcal O_L(d-c)
 \longrightarrow0.
\]
Here the target is the image of the normal derivative in \(\mathcal O_L(d)\), obtained by removing its common zero divisor. In particular the kernel is a vector bundle of rank \(d-2\) and degree \(c-1\), and its inclusion into the ambient normal bundle is a subbundle even at the common zeros.

Work on the smooth locus of the reduced covering component. Generic smoothness of its universal-line evaluation at a general point over \(Y_{\rm reg}\) gives \(d-2\) characteristic sections of \(N_{L/Y}\) independent at a general point of \(L\): quotient the evaluation differential by the line tangent. Their determinant is a nonzero section of a line bundle of degree \(c-1\). Hence \(c\ge1\).

Choose a point \(p\) of the gradient base divisor on the general line. After passing to a generically finite cover of the covering component it can be marked and varied: take a dominating component of the reduced incidence of singular points on the lines, whose general fibers are finite. In characteristic zero the cover is generically étale. Let \(T\subset\operatorname{Sing}Y\) be the closure of the locus traced by the marked point, of dimension \(t\). The characteristic sections at \(p\) have rank at most \(t\): their ambient normal values are the derivatives of this marked point modulo the tangent of the line, and the point is general in \(T\). The subbundle assertion above permits this rank calculation also in \(N_{L/Y}\).

A determinant of \(d-2\) sections with rank at most \(t\) at a point vanishes there to order at least \(d-2-t\), by elementary row reduction over the local ring of the line. Consequently
\[
 c-1\ge d-2-t,\qquad e\le t\le\dim\operatorname{Sing}Y.
\]
No smoothness or expected dimension of the Fano scheme was used.

## 3. Cyclic branching excludes coverage

Apply the claim to
\[
 P(x,w)=A(x,w_1^b,\ldots,w_m^b),\qquad
 Y=V(P)\subset\mathbf P^{N+m-1}=\mathbf P^d.
\]
The polynomial is irreducible: a nontrivial homogeneous factorization would specialize at \(w=0\) to a nontrivial homogeneous factorization of the nonzero irreducible \(F\). The linear section \(w=0\) is \(X\), and \(Y\) is smooth along it by the partial derivatives of \(F\). As the singular locus misses this codimension-\(m\) linear subspace, the projective dimension theorem gives
\[
 \dim\operatorname{Sing}Y\le m-1.
\]

Suppose a component of lines covers. Its general Gauss degree is at most \(m-1\) by §2. The same upper bound holds at every specialization of its lines not contained in the singular locus: having a common gradient divisor of at least a specified degree is closed, by the proper incidence with binary divisors on the universal line.

Choose a general \(x\in X\) where all \(g_i(x)\ne0\) and through which no line of \(X\) passes. The latter condition holds because a covering component on the smooth \(X\) would give a generically generated line normal bundle of degree \(N-2-d<0\), by the same evaluation argument. Each \(g_i\) is nonzero on a dense open of \(X\) by its degree.

Properness of the covering incidence provides a line of the component through \((x,0)\). In a local parameter write this line as
\[
 (x+\tau u,\tau v),\qquad v\ne0.
\]
For an index with \(v_i\ne0\), its gradient coordinate is
\[
 (\partial_{w_i}P)(x+\tau u,\tau v)
 =b\,\tau^{b-1}v_i^{b-1}(g_i(x)+O(\tau)).
\]
The common gradient divisor does not contain \((x,0)\), which is smooth. After removing that divisor this nonzero coordinate still vanishes to order \(b-1\). Thus the Gauss degree on the specialized line is at least \(b-1\). This contradicts \(b>m\).

We have proved that the closed union of the lines on \(Y\) is proper. We have **not** proved that it misses any point of the original \(X\).

## 4. The marking is invariant on the linear-graph open

Let \(V\subset S_1^m\) be the open of smooth graph sections. It is a nonempty connected Zariski open. Analytic continuation keeps the marking Hodge on its universal cover; we need invariance, not just a finite orbit.

Fix one coordinate \(i\) and fix general values of the other linear forms. In the remaining variables \((x,w_i)\) the equation defines a degree-\(d\) hypersurface \(Y_i\subset\mathbf P^N\). Its section at \(w_i=0\) is smooth, and the coefficient of \(w_i^b\) is nonzero of degree \(a\): both assertions are open in the other linear forms and hold when they are zero. There are no positive terms of smaller order in \(w_i\).

The polynomial of \(Y_i\) is irreducible by specialization to the smooth section, and its singular locus is finite because it misses that ample hyperplane. The block graphs are the hyperplanes with nonzero \(w_i\)-coefficient. Smooth graphs avoid the singularities automatically. By the isolated-singularity hyperplane monodromy theorem used in [V5.1](v-support.md) ([Di Gennaro–Franco §3](https://arxiv.org/html/0803.1627v2#S3)), the complement of the invariant subspace on middle cohomology is irreducible if nonzero. The invariant subspace is a constant Hodge structure by global invariant cycles on a resolution and its hyperplane incidence.

The top Hodge subspace is not contained entirely in the fixed part. Write \(f\) for the equation at \(w_i=0\), \(g\) for its indicated coefficient. In the Jacobian algebra of \(f\), \(g\ne0\) because \(a<d-1\). There exist \(l\in S_1\) and \(R\in S_{d-N}\) for which \(g l^b R\ne0\) in that algebra: powers span \(S_b\), multiplication spans the required homogeneous degree, and the Jacobian perfect pairing of socle \(N(d-2)\) forbids annihilation of every multiplier to degree \(2d-N\). Along \(w_i=\tau l\) the first changing coefficient is \(\tau^b g l^b\). The order-\(b\) variation of the top residue with numerator \(R\), modulo the top Hodge filtration, is its Griffiths derivative for this first change and is nonzero. This also handles the stationary first derivative when \(b>1\).

The monodromy orbit of any transported locally Hodge marking spans a space of middle Hodge type. It cannot project onto the irreducible moving complement, which has a nonzero top contribution. Thus each such marking is fixed by this block's monodromy. Passing to the graph chart in the smooth hyperplane open preserves the assertion, since deleting a proper closed subset induces a surjection on fundamental groups.

For the simultaneous family use the meridian argument of [M47 §2](vi-flow-resultant.md). At a general smooth point of any divisorial component of \(S_1^m\setminus V\), some coordinate block is transverse, and projection of the component to the other blocks is submersive there. Thus we can take the other blocks general as above and a small meridian in that block. Every transport of the marking to its base point is still locally Hodge, so the meridian fixes it. These meridians with arbitrary paths generate the fundamental group, by filling a loop in affine space and perturbing the filling disk transversely to the smooth divisorial strata while avoiding the complex codimension-at-least-two strata. This proves invariance on \(V\). It does not require the powers of linear forms to parametrize the original weighted graph open.

## 5. Lift from the resolution and the secant diagonal

Take a smooth projective resolution \(\pi:M\to Y\) isomorphic over the regular locus. The incidence
\[
 \{(p,W):p\in M,\ W\in\operatorname{Gr}(N,d+1),\
                 \pi(p)\in\mathbf P(W)\}
\]
is a Grassmann bundle over \(M\). The graph open \(V\) is an open in the Grassmannian chart of graphs of linear maps. Its smooth sections avoid \(\operatorname{Sing}Y\), since a singular point would give a vanishing restricted differential. Thus the incidence over \(V\) is the original smooth family. By global invariant cycles the marking lifts to cohomology of the displayed smooth projective incidence. The Grassmann bundle formula shows that it lifts already to some \(\gamma\in H^{2n}(M,\mathbf Q)\): the additional generators are the Chern classes of the universal quotient, pulled back from the Grassmannian and restricting trivially in positive degree at a fixed parameter.

The intrinsic line-direction resultant of [M48 §4](../reports/VI_SEXTIC_EXTENSION.md) gives a section \(R_Y\) of \(\mathcal O_Y(E)\), vanishing precisely where a line on \(Y\) passes through the point. That construction uses degree \(d\) in \(\mathbf P^d\), not isolated singularities: take the resultant of the \(d\) Taylor blocks in a direction complement, and divide by the determinant of the point and the complement columns to power \(d!\). The weight is \(\sum_{j=1}^d(d-j)d!/j-d!\), as stated. By §3 it is nonzero.

A general smooth graph meets \(Y\setminus V(R_Y)\). Indeed over the open \(x\ne0\) the full graph incidence maps to \(Y\) as an affine bundle, solving the \(m\) independent evaluations \(\ell_i(x)=w_i\). It is irreducible there, and the smooth-parameter incidence is a nonempty open. Its image is therefore dense. The property of meeting the complement is open in \(V\) by smoothness of the family.

Fix such a graph \(X_\ell\), put \(U=X_\ell\setminus V(R_Y)\), and use the direct secant calculation of M48 on \(M\times U\). The coincidence ideal is the graph ideal of \(U\hookrightarrow M\), since \(\pi\) is an isomorphism there. Blow up this graph, with exceptional divisor \(D\); let \(h_1,h_2\) be the two hyperplane classes pulled back from projective space. The secant line extends to the blowup with Plücker class \(h_1+h_2-D\), and the dual tautological bundle has roots \(h_2,h_1-D\). Divide the degree-\(d\) equation on that line by both point factors. This is valid also on the exceptional divisor by closure in the constant-rank multiplication subbundle, as in [M15](vi-orbit.md). Its residual rank-\((d-1)\) section is nowhere zero: otherwise a contained line would pass through the second point. The resulting top Chern relation is
\[
 0=\prod_{i=1}^{d-1}
 \big(i h_1+(d-i)h_2-(i+1)D\big).
\]
The graph has codimension \(\dim M=d-1\). Pushing down kills all intermediate positive exceptional powers, and the highest exceptional term contributes \(-d![\Gamma]\). Hence
\[
 d![\Gamma]=\prod_{i=1}^{d-1}
 \big(i h_1+(d-i)h_2\big)
 \quad\text{on }M\times U.
\]
Multiply by the pullback of \(\gamma\) and push to \(U\). The left side gives \(d!\alpha_\ell|_U\). The right side is a scalar multiple of
\[
 h_2^n\int_M\gamma h_1^{d-1-n}.
\]
Here \(d-1-n=n+m\). The section \(X_\ell\) is the proper smooth intersection of the \(m\) graph hyperplanes on \(M\), with no exceptional points, so the integral equals \(\int_{X_\ell}\alpha_\ell h^n=0\). This proves support on the resultant divisor.

## 6. Specialization, detection and scope

Take smooth graph parameters tending to zero through the dense open just obtained. The nonzero restricted resultants give points in the projective bundle of \(H^0(X_\ell,\mathcal O(E))\), locally free by the hypersurface sequence. Take a projective limit there, not merely a limit of the ambient equations, which could restrict to zero. Every compact cycle in the complement of the limiting divisor still avoids the nearby divisors in a local differentiable trivialization. Pairing with the transported marking gives zero. Thus the original class is supported on that limiting divisor. The same proof specializes from a general marked branch open to its input fiber under the M46 application.

The nonzero primitive square implies nonzero restriction to the divisor by support duality. The complete-system restriction–singularity comparison of [NF1](iv-normal.md) applies: \(E\ge2\), and the general vanishing cycle is nonzero as in [V5.11](v-singularity.md), since \(H^{2n-1}(X)=0\) and a smooth divisor of this twist has a nonzero top form by adjunction. In dimension four [F6](../foundations/scope.md), Hodge splitting and the divisor theorem on resolutions of the threefold components give rational algebraicity. No corresponding higher-dimensional algebraicity assertion follows from divisorial support alone.

**Nonvacuity and limitation.** The M46 input conditions are genuinely realized, for example, by the primitive class of an \(n\)-plane on a smooth hypersurface for \(N\le d\le N+n\). The plane and its complementary equations give the paired ideal of [PS3](iv-period-square.md), so the actual tangent equals the period tangent on the general germ, \(a=1\), \(\dim I_1=n+1\ge m\), and the truncation through degree two is the coordinate ring of the plane, of depth \(n+1\). This example realizes the hypotheses in the linear regime, not a proof of existence for unspecified nonlinear period data.

The geometric hypothesis itself also admits nonlinear families: take \(d=N+2\) and split the separate binary summands of a Fermat equation as \(F=\sum_{i=1}^{n+1}A_i B_i\) with all factors of degree \(b=d/2=n+2\). Replace the first two summands by \((A_1+z_1)(B_1+z_2)+(A_2+z_3)B_2\). The paired complete-intersection family transports the primitive class by PS3, \(m=3<b\), and the quadratic term is nonzero. This verifies the geometric input independently of M46's depth hypothesis; the balanced paired ideal itself is Artinian already at its first generating degree.

More generally, whenever \(m>k\), every point of the original \(X\) lies on a line of \(Y\). At a given \(x\) the \(k\) homogeneous equations \(A_j(x,v_1^b,\ldots,v_m^b)=0\) in \(\mathbf P^{m-1}\) have a common zero. The line \([sx:tv]\) lies in \(Y\). This explains why properness of the line union on \(Y\) must not be confused with properness of its intersection with the original section, and why the moving-graph specialization is essential. The theorem supplies no unconditional existence of the M46 period data or of a suitable nonlinear extension for an arbitrary marking.

# IX.124 · Actual cubic real multiplication on trigonal genus-four Jacobian factors at a prescribed four-edge boundary

## 1. Theorem

For **every totally real cubic field** $E$, including nonnormal fields, there are algebraic families of smooth nonhyperelliptic genus-four curves with a vanishing even theta characteristic and an isogeny splitting
\[
                         J(C)\sim A_3\times D_1
\]
on the geometric generic fibre such that

* $D_1$ is elliptic and $A_3$ is simple with $\operatorname{End}^0 A_3=E$, acting self-adjointly;
* both factors move, and the image in curve moduli has dimension at least two;
* the family approaches a semistable curve with a rational component joined to an elliptic component by four nodes. The four points on the rational component can be prescribed arbitrarily, distinct and ordered; the elliptic component is their double cover, attached at the ramification points. At this end $A_3$ is totally toric and $D_1$ has good reduction after base change;
* after a generically finite cover there are relative algebraic divisor correspondences inducing the projector and every field element. On a one-parameter restriction with varying elliptic factor and the indicated nonconstant toric degeneration one gets algebraic codimension-two correspondences on the square of the total fibred surface by closure.

The prescribed configuration is a point of approach of the family; *exactness* of the generic endomorphism field uses the variation of the configuration as well as smoothing. This is an actual relative Jacobian input, not an assertion about a degree-two K3 surface carrying a genus-four pencil. In particular the theorem neither removes the genus-four obstruction of Phase VIII nor identifies a transcendental K3 summand in the parabolic cohomology of an arbitrary base restriction.

## 2. Four-edge coordinates

Use the local construction and period derivation of [IX.123 §§2–4](ix-trigonal-splitting.md) with four, not six, roots. We give the dimensions and rank checks, which differ substantially from the six-root case. Put
\[
            b=\prod_{i=1}^4 (u-u_i),\qquad \deg d\le6,
            \qquad 2s^2r^3-b r-d=0.                                   \tag{1}
\]
Choose affine coordinates making the roots finite. Require $d_i=d(u_i)\ne0$. For small nonzero $s$ the twelve simple discriminant roots and no ramification at infinity give genus four. The same charts $q=1/r$, $v_1=s/q$, $b+qd=2v_1^2$ give the stated connected stable limit; at infinity use $1/u,r/u^2$ on a fixed smooth fibre, and $sr/u^2$ on the large piece. With $\eta=du/(b-6s^2r^2)$ the four holomorphic forms are
\[
                            \eta,\quad u\eta,\quad u^2\eta,\quad r\eta.
\]
The canonical map is birational since its ratios contain $u,r$. It lies on a quadric cone. More directly $\eta$ cuts twice the fibre over infinity, as seen from its order two at all three ends and the canonical degree six. Thus the trigonal pencil is a theta characteristic, with exactly two sections by Clifford, hence effective and even.

Let $H$ be the sum-zero hyperplane in $\mathbf Q^4$, with its positive dot product. The generalized plus space for a half-turn, of dimension six, has loops and isotropic dual crossings identified with $H$ as in IX.123. The minus space has dimension two and is the handle space. On $H$ use the rational orthonormal basis
\[
        (1,1,-1,-1)/2,\quad (1,-1,1,-1)/2,\quad(1,-1,-1,1)/2.          \tag{2}
\]
Prescribe $E$ acting by rational symmetric matrices in this basis, identically on loops and crossings, with the following transversality:
\[
              E\cap\{\text{symmetric matrices with constant diagonal}\}
                              =\mathbf Q I.                          \tag{3}
\]
By [Bender](https://msp.org/pjm/1968/25-3/pjm-v25-n3-p03-s.pdf) as stated in [Hanselka](https://arxiv.org/pdf/1610.06634#page=2), an irreducible totally real cubic has a rational symmetric representation of size three. Conjugate by rational rotations. The condition that the diagonal projection of $E$ have rank three is open and is attained after a real rotation to eigenbasis, so is attained over the rationals by density via the Cayley transform. This proves (3) without identifying normal and nonnormal fields.

## 3. Exact lifting of the handle and graph equations

Use the three forms normalized by loop values $2\pi i m_i$ for $m$ running over (2), with one zero period on a fixed rational Lagrangian in the handle space. First require the remaining handle periods to vanish. Divide by $s$ as in IX.123 §3. Their derivative at the boundary in the coefficients of $d$ is the three-row map (5) there with $k=0,1,2$, $j=0$ (interpreting it as a map to the quotient by holomorphic periods). Crucially we may prescribe **all four values** $d_i$ and solve the three equations in the remaining coefficients. For a change $\delta d=b G$ with $\deg G\le2$, the pairing, up to a nonzero constant, is
\[
                        \sum_i \frac{P(u_i)G(u_i)}{b'(u_i)^2},
                            \qquad \deg P\le2 .                     \tag{4}
\]
This is invertible even for complex roots: the scaled evaluation vectors $(P(u_i)/b'(u_i))$ fill $H_{\mathbf C}$ by interpolation, and the restriction of the dot product to that hyperplane is nondegenerate. The exact derivation uses the primitive of $P G\,du/v^3$ against $du/v$ on $v^2=b$, or directly (5) of IX.123. The coefficient-direction map in (4) is an isomorphism, not just an expected dimension. Thus the analytic implicit function theorem solves the handle equations with $s,u_i,d_i$ free, and at $s=0$ the solution is linear in the $d_i$.

When they hold, the plus space is a Hodge substructure: all three normalized forms annihilate the entire minus space. Write $\tau$ for the symmetric normalized crossing matrix on the plus part in (2), dividing integrals by $2\pi i$. Its logarithmic term is $(\log s)/(2\pi i)$ times the identity, with a possible common orientation sign. A symmetric change of rational dual crossings subtracts an arbitrary rational symmetric matrix $B_0$. The field on this changed loop-crossing decomposition is Hodge precisely when
\[
                         \tau-B_0\in E\otimes_{\mathbf Q}\mathbf C.   \tag{5}
\]
Indeed the holomorphic period graph must be invariant under the identical action on both sides. The centralizer of multiplication by the field on its rank-one module is the field itself. Transposition self-adjointness is preserved by the symplectic change. Unlike diagonalizing over $\mathbf R$ alone, (5) imposes **three rational linear equations** on the matrix modulo the rational shift.

By IX.123 §4 the normalized regular part at zero on $H$ has entries, modulo locally constant rational terms and a common scalar matrix, from the symmetric form
\[
 \frac1{2\pi i}\left[
      \sum_i m_i n_i\log\frac{d_i}{b'(u_i)^{3/2}}
          +\frac32\sum_{i\ne j} m_i n_j\log(u_i-u_j)\right].          \tag{6}
\]
The chart proof there uses only the two branches and their logarithmic primitives and applies verbatim to four nodes. Taking common branches for unordered pairs changes only rational constants. The regular part is analytic through zero by the same annular argument. Variation in the four $\log d_i$ gives the restrictions to $H$ of diagonal four-by-four forms. In (2) these have constant diagonal and independent three off-diagonal entries, by the four-by-four sign matrix. Fix $d_4=1$. By (3) the other three logarithms therefore map **isomorphically** onto the quotient of the symmetric matrices by $E_{\mathbf C}$.

For the given roots one may solve the three linear equations for the logarithms in (6), exponentiate and keep the resulting $d_i$. Equivalently, take integral multiples of a rational basis of the annihilator of $E$ and exponentiate (6) after clearing all denominators in the coefficients. This gives a full-rank monomial map of three tori, surjective over $\mathbf C$, and we can prescribe torsion values. This latter description makes clear that the possible choices of paths and markings introduce only rational shifts. Lift the rational quotient value to a symmetric rational matrix $B_0$. The same invertible derivative and the analytic implicit function theorem now solve (5) exactly for the three nonzero values together with the handle solution. The roots may move locally. In particular the family is not merely a deformation of endomorphisms to first order. No condition on a distinguished K3 two-form was imposed.

## 4. Exact field and algebraicity

Fix three roots and move the fourth, writing $z$ for the latter parameter. The elliptic limiting period is nonconstant because the branch cross ratio varies. The plus period in (5), after the shift, has the form
\[
          \tau_*(s,z)=\frac{\log s}{2\pi i}I+T(s,z),\qquad T(s,z)\in E_{\mathbf C}
\]
with $T$ holomorphic at zero (reverse an overall convention if necessary). In (2) the derivative of the **differences of diagonal entries** of $T(0,z)$ is independent of all choices of the varying $d_i$. Indeed the first sum of (6) has constant diagonal; the difference of the first two diagonal entries in the second sum gives a nonzero common multiple of
\[
          \log\frac{(u_1-u_2)(u_3-u_4)}{(u_1-u_3)(u_2-u_4)}.
\]
Thus $T(0,z)$ is nonconstant modulo scalars. In the three real embeddings no two of its diagonal eigenvalue functions can agree identically after a general rational rotation in (3): more directly, for the argument below it suffices to choose a value at which no two coincide. We verify this without a generic rotation assumption. The two independent diagonal differences before inverting the fixed diagonal projection in (3) are nonzero multiples of $\log x$ and $\log(1-x)$ up to constants and permutations of the cross ratio $x$. Their derivatives are linearly independent over the constants, since $1/x$ and $1/(1-x)$ are. Hence the derivatives of $T(0,z)$ span $E_{\mathbf C}$ modulo scalars. No pair of eigenvalues can be identically equal.

A rational endomorphism Hodge throughout a marked open then belongs to $E$. Indeed in the shifted symplectic coordinates write its constant rational matrix in blocks $A,B,C,D$ on the period graph $(I,\tau_*)$ with column convention. The equation is
\[
                   C+D\tau_*=\tau_* A+\tau_* B\tau_*.
\]
Continue to the degeneration in a sector. The squared logarithm forces $B=0$, then the linear logarithm forces $D=A$. The constant equation says $C=[T,A]$. Differentiation in $z$ at the limit therefore makes $A$ commute with the full field by the preceding span calculation. Hence $A\in E$, $C=0$. The countable rational Hodge tests show that very generally the endomorphism algebra is exactly this field; it follows also that the threefold is simple. The elliptic factor is nonconstant and has no nonzero homomorphism to that simple threefold. The image dimension is at least two: the derivative of the elliptic period in $z$ is generically nonzero at $s=0$, whereas the plus period has an independent logarithmic derivative in $s$ and bounded $z$ derivative. The elliptic period is holomorphic there by the handle chart and normalization (or good reduction). Thus the joint period derivative has rank two nearby.

We explain algebraization for this dimension. In the algebraic slice with three roots and $d_4$ fixed, the coordinates are $s,z$ and six free coefficients of $d$. At a noncentral solution near zero the germ preserving the given rational projector and a primitive field generator extended by zero on the other factor is exactly the graph over $s,z$ just obtained. The two sets of three equations are independent by the two invertible derivatives after division by $s$, which is harmless there. Clear denominators of both homology maps and take the simultaneous relative Hom spaces as in IX.123 §6. On a marked neighborhood each local analytic branch carrying those actions has dimension at most two, since it maps with discrete fibres into this graph. Countably many lower-dimensional images cannot cover a smooth complex surface (use countably many relatively compact analytic charts and the rank theorem on smooth strata). Some algebraic component thus has dimension two and its image contains an open in the graph. Its image closure contains the whole connected analytic solution germ by continuation, including approach to the prescribed boundary. It yields the asserted algebraic family after normalization and restriction to an open, with simultaneous actions over a generically finite cover. Any extra geometric generic endomorphism spreads after a finite extension and would give an extra rational Hodge action on a marked open, already excluded. All arguments are over $\mathbf C$; no claim of an effective global field of definition is needed.

One may take algebraic curve sections through the limiting point of the image closure, transverse to $s=0$ on the local solution branch and with the elliptic period varying. For example take $z=z_0+c s$ with general $c$ on the chart; even at a critical value of the elliptic period, not every such line can make that period constant by its nonconstant restriction on $s=0$. The analytic solution lies in the algebraic closure just described and at general nearby points is an open germ there. Take the component containing the germ, and a finite base change for the actions. The projector has a nontrivial image and kernel on the generic Jacobian of this one-parameter family, and the cubic acts faithfully by specialization of the marked matrices. The assertion of exact field above was for the two-parameter family; it need not be assumed for a particular section.

## 5. What the correspondence gives

After base change and choosing a point on the generic curve, the Abel map and the normalized Poincaré line bundle realize the rational homomorphisms as divisors on the product of the curve with itself. This construction spreads over a nonempty open; a closure on a smooth projective fibred surface squared has codimension two. Its generic restriction acts as the actual nontrivial field element on the selected threefold and as zero on the elliptic factor. The existence of this relative correspondence is independent of the geometric question whether a particular surface two-form, or an embedding of a fixed K3 transcendental structure, lies in the selected parabolic summand. No conclusion about that embedding is drawn here.

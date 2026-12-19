# VII.3 — independent referee report

**Verdict: pass, with clarifications.** I found no counterexample to the three stated geometric and Chow assertions over $\mathbf C$, or to the scaled pairing **on the detected primitive space**. Neither the unprojected projector identity on all of degree four nor semistability of the curve family follows. The construction presupposes an algebraic correspondence; it supplies no first detecting correspondence. Below are the checks and suggested precise wording.

## 1. The class and the parameter space

Write $H=c_1(L)=l+h$ on the smooth sixfold $W=T\times X$. The rational algebraic Chern character is an isomorphism here; a cleared virtual preimage of a pure degree-three class is a difference of equal-rank bundles. Dualizing $\mathcal O^r\twoheadrightarrow B^\vee\otimes L^a$ and twisting by $L^a$ gives the claimed subbundle, not just a generically injective map. Its quotient added to $A$ has rank $r$. For $x=(a+k)H$ one has, through Chow degree three,

$$\operatorname{ch}(E(k))=r+rx+rx^2/2+rx^3/6+N\Psi.$$

Thus $c_1=rx$, $c_2=\binom r2x^2$ and $c_3=\binom r3x^3+2N\Psi$. The sign and factor two are correct. In fact, given a denominator $D>0$ and $D\Psi=\sum n_i[Z_i]$, one can start with $\sum n_i[\mathcal O_{Z_i}]$ in algebraic $K_0(W)$: smooth projective $W$ gives finite bundle resolutions, and the character starts with $D\Psi$ in degree three. Higher components are immaterial. This gives **$m=2D$** with no extra denominator, still in rational Chow. See [Stacks, Proposition 42.57.1 and proof](https://stacks.math.columbia.edu/tag/0FEW), applied with ambient space $W$ itself. This optional simplification does not bound the bundle, twist or degree.

**Uniformity of jets.** Each third-order neighborhood is defined by $\mathfrak m^4$, of length $\binom93=84$; the total length is at most 420. The universal ideal is flat over each Hilbert scheme (both ambient structure sheaf and universal quotient are flat). Relative Serre vanishing **with base change**, or uniform regularity in this bounded family, gives the required fiberwise restrictions. No compactness of the distinct-point configuration space is needed.

An elementary replacement avoids even that citation. Choose $k$ so $E(k-19)$ is globally generated. At a selected point among $s\le5$, multiply by the fourth powers of $s-1$ hyperplanes each vanishing at one other point and not here; pad by nonvanishing linear forms to degree 16. The product is a unit in the selected jet and zero in the others. Cubics supply every third-order jet at one point, by homogenizing polynomials in local affine linear coordinates from the very ample embedding. Hence $L^{19}$ separates the prescribed jets. Multiplying by generators of $E(k-19)$ and adding gives every vector-valued jet, independently for every column. This proof works with a single $k$ for the entire configuration space.

## 2. Determinantal and singularity calculations

At fixed $w$ the rank-$\le r-4$ condition costs $4\cdot2=8>6$ (empty for $r=3$). On a rank-$r-3$ pivot chart write the matrix as $\left(\begin{smallmatrix}P&u\\ Q&v\end{smallmatrix}\right)$. The maximal minors generate the three entries of $F=v-QP^{-1}u$. Even on truncated local rings $P$ is invertible, so fixing the first three blocks and varying $v$ permits arbitrary $F$-jets. For $r=3$ simply take $F=v$. The following are **total codimensions at a marked point**, including $F=0$:

| Condition | Cost |
|---|---:|
| Rank drop one | 3 |
| $\operatorname{rank}d_WF\le2$ | $3+4=7$ |
| $\operatorname{rank}d_XF\le1$ | $3+6=9$ |
| $\operatorname{rank}d_XF=2$ | $3+2=5$ |
| Rank two and zero residual plane Hessian | $5+3=8$ |
| Rank two and rank-one Hessian, cubic zero on kernel | $5+1+1=7$ |

At vertical rank two, use two equations and two remaining parameters as coordinates on $X_t$. Restrict the third equation to the plane cut by the first two; the restricted linear term vanishes. With lower jets and the first two equations fixed, arbitrary quadratic and then cubic forms on this plane lift to jets of the third equation. A nonzero singular symmetric two-by-two Hessian has one null line; the cubic along that line imposes exactly one further scalar condition when required to vanish. Splitting the nondegenerate variable gives a node for Hessian rank two and $u^2+v^3=0$ for the surviving rank-one case. Eliminating a mixed quadratic or higher term cannot change the cubic on the null line in coordinates diagonalizing the quadratic part. In particular neither the identically zero residual equation nor a doubled component escapes the count.

These counts give Zariski statements: on pivot and derivative charts the finite jets of the implicit substitution are algebraic with inverted nonzero minors. Over ordered distinct-point configurations the evaluation maps are surjections of vector bundles, so the fiberwise costs add. Take complements of closures of images of deficient-dimension incidences and use generic fiber dimension for the remaining strata. Only finitely many strata are needed. Thus no intersection of one open per $t$ is being presumed. For $s$ singular points in one fiber with $b$ marked cusps the relative bound is $2+4s-5s-b=2-s-b$. The cases $(3,0)$ and $(2,1)$ suffice; $(1,0)$ bounds the entire critical locus by one, and $(2,0),(1,1)$ allow only finitely many such configurations. Restrict the displayed counting assertions to $1\le s\le5$ to match the stated jet supply. Larger tuples are excluded by their subtuples.

## 3. Nonemptiness, regularity and all fibers

The degree of $c_3(E(k)|_{X_t})$ against $h$ is

$$2N\deg(h\Psi_t)+\binom r3(a+k)^3\int_X h^4.$$

The first degree is constant: push $h\Psi$ to $CH^0(T)_{\mathbf Q}$ and use restriction to the fiber, or use connectedness and cohomology. The expression is positive uniformly for $k\gg0$. Full column rank on an entire $X_t$ would give a locally free rank-two quotient by a trivial subbundle, contradicting the degree. This also handles $\Psi=0$.

In the kernel-line incidence on $W\times\mathbf P^{r-3}$, the kernel vector must have nonzero last coordinate on the pivot chart and is uniquely solved there as $(-P^{-1}u,1)$. The remaining equations are exactly $F=0$, giving a scheme isomorphism, compatible with restriction to fibers. The zero section calculation is regular: the total ambient dimension is $r+3$ and the smooth zero locus has dimension three. Pushing $c_r(E(k)\boxtimes\mathcal O(1))$ along the projective factor retains precisely the coefficient of $\xi^{r-3}$, namely $c_3(E(k))$.

At every complex closed point the fiber germ is smooth of dimension one, nodal or cuspidal, hence reduced and pure of dimension one. Closed points suffice to detect the failures here. Miracle flatness applies at them (regular base dimension two, Cohen–Macaulay total space dimension three, fiber dimension one); flatness is open, so holds everywhere. Projectivity is inherited. The critical image has dimension at most one, so the general fiber is smooth. If “all fibers” means all **geometric** fibers, the same conclusions hold: excluded finite-jet incidences are empty schemes of finite type over $\mathbf C$ and remain empty after extension; splitting works formally in characteristic zero, and the uniform vanishing and adjunction below persist after base change. Alternatively geometric integrality is open for this proper flat family and holds at every closed point.

## 4. Connectedness and the possible separating cuts

On $X_t\times\mathbf P^{r-3}$ of dimension $r+1$ the incidence has dimension one, so its $r$ equations form a regular sequence in the smooth ambient space even at a singular point of the curve. For $j=1,\ldots,r$, duality reduces vanishing below degree four on $X_t$ to higher-cohomology vanishing for $\omega_X\otimes\bigwedge^jE_t\otimes L_t^{jk}$. Uniform Serre vanishing with base change applies to these finitely many fixed bundles in a flat projective family. On $\mathbf P^{r-3}$ the negative twist has at most top cohomology, including $\mathbf P^0$. Thus in the Koszul spectral sequence the negative columns $-j$ are supported only at $q=r+1$, total degree $r+1-j\ge1$. Nothing enters or leaves $(0,0)$, and $H^0(\mathcal O_{Y_t})=\mathbf C$. This argument alone would also exclude an empty zero locus.

Write the adjunction factor unambiguously as $\det(E_t(k))=\det(E_t)\otimes L_t^{rk}$. The projective-space factor is $\mathcal O(r-(r-2))=\mathcal O(2)$. The first factor $\omega_X\otimes\det(E_t(k))$ is the restriction of the very ample bundle $p_X^*\omega_X\otimes\det E\otimes L^{rk}$ on $W$ for $k\gg0$. External product and restriction prove very ampleness of the dualizing bundle also on a singular fiber, without a surjectivity claim for restriction of sections.

The irreducibility argument is valid. A cusp cannot connect two components. In the nodal case choose a nontrivial partition of the components; its cut contains one or two distinct nodes. For maximum clarity use the **full normalization**. At $xy=0$ a generator of the dualizing bundle pulls back to $(dx/x,-dy/y)$; the coefficient in the fiber at the node is exactly a chosen branch residue. Summing the residue theorem over the normalized components on one side cancels all internal pairs, including self-nodes. It imposes one nonzero linear relation on evaluations at the cut. A very ample line bundle surjects on the values at one or two distinct reduced points, a contradiction. This uses the two-node bound critically; very ampleness alone would not rule out a cut of size three. See [Landesman, §3.4.2](https://people.math.harvard.edu/~landesman/assets/curves-notes.pdf#page=4) for the local calculation and [Franciosi–Tenni, introduction](https://arxiv.org/html/1107.5535v2#S1) for numerical 3-connectedness. Proper surjectivity and connected fibers force the total space connected, since a clopen partition would give a closed partition of $T$. Smoothness then makes it integral.

## 5. Projection to $X$, actions and potential overstatements

For a fixed $x$ and $s$ distinct $t_i$, rank loss at $(t_i,x)$ costs $3s$. Varying the tuple gives $4+2s-3s=4-s$. Five distinct points are excluded, which excludes every positive-dimensional fiber; two distinct points occur over a subset with closure of dimension at most two. Proper quasi-finite gives finite; the reduced integral image is a three-dimensional divisor in the smooth fourfold. If the finite generic degree were greater than one, separability in characteristic zero would give distinct sheets over a dense open, contradicting the pair bound. The finite birational map from normal $Y$ is the normalization. The count as written concerns **distinct points**, not scheme length, immersivity, or normality of the divisor.

For $C=(l+h)^3$, $v\in H^4(X)$ and $u\in H^2(T)$, the exact corrections are

$$ {}^tC_*v=3(v,h^2)_X l,\qquad C_*u=3(u,l)_T h^2.$$

Thus the transpose on $P$ and the forward map after primitive projection are correct. Given VII.2 and its projector $p$, the safe identity is $p[Y]_*{}^t[Y]_*p=-m^2\operatorname{pr}_B$; the pairing on $B$ scales by $m^2$. **Do not omit the projections on all of $H^4$.** For example take $\Psi=0$, $X=\mathbf P^4$, $T=\mathbf P^2$ with hyperplane polarizations. The constructed $d$ is positive, and $[Y]_*{}^t[Y]_*h^2=9d^2 h^2$ although $B=0$. Finite spanning is ordinary finite-dimensional linear algebra; when $b_2=1$ the removed ambient $h^2$ itself comes from a surface correspondence $l_{\mathbf P^2}\times h^2$. No effective search or equality with the full divisor-supported subspace follows.

The ideal sequence gives $T$-flatness and the actual fiber ideals. A proper nonzero subsheaf has rank one and nonzero lower-dimensional quotient, so the reduced Hilbert polynomial strictly decreases. This is Gieseker stability of the **sheaves**. The family class satisfies $-\operatorname{ch}_3(\mathcal I_Y)=[Y]$ on $T\times X$; the primitive information is in its mixed component, not in the class of one fiber. A cuspidal curve is not a semistable curve.

## 6. Comparison and attribution

* The earlier [P3](../proofs/finite-flexibility.md) at $p=3$ already supplies the fixed-sixfold virtual-to-bundle conversion, threefold degeneracy locus and kernel-line Koszul argument. Its construction via a kernel instead of the present quotient is equivalent in purpose. No infinitesimal lifting or cyclic comparison is used here. What needs separate proof is uniform control over every member of an infinite family of slices, the dualizing cut argument and the other projection.
* [Kleiman, §§5.2–5.8, pp. 296–297](https://www.numdam.org/article/PMIHES_1969__36__281_0.pdf#page=17), checked against the scan, already obtains an effective representative of $(p-1)!Z+nL$ modulo rational equivalence, smooth in the present range, with proper/smooth intersection conditions for **finitely many** prescribed subschemes. Here $p=3$, $\dim W=6$. The factor two and static smoothing are not priority claims.
* [Friedlander–Voevodsky, *Bivariant cycle cohomology*, Theorem 7.1](https://dornsife.usc.edu/ericmfriedlander/wp-content/uploads/sites/233/2023/06/18.pdf#page=37) compares equidimensional relative cycles with cycles on the product. In degree zero this already allows replacing a Chow class by a **combination** of relative equidimensional cycles: boundaries over the affine line give rational equivalences by closure over the projective line. It does not prescribe a single effective smooth support with these two projections.
* [Voisin, Definitions 1.1, 1.11, 1.12 and the flattening discussion](https://arxiv.org/html/2010.05275v2#S1) distinguishes smooth-base correspondence cylinders, flat cylinders and semistable cylinders. Here the first two descriptions apply, not necessarily the third. [Tian, Definition 1.3](https://arxiv.org/html/2211.15911v1#S1.SS2) explicitly separates the equidimensional version. [Kool–Shende–Thomas, Proposition 2.1](https://arxiv.org/html/1010.3211v3#S2) is a useful comparison for singularities in sufficiently ample linear systems on a surface, not a theorem about these determinantal fibers in a fourfold.

I did not find the entire simultaneous assertion in those sources. That is not a priority certification. The argument as stated needs no new external theorem beyond the standard inputs above.

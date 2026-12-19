# Phase IX · Reproducing the finite calculations

For IX.151 §6 a ball of radius r works once n r exceeds the supremum norm of the lift plus √2/2 and n exceeds its derivative bound.

## 292 · Elliptic pencils

Enumerate determinant-one matrices modulo four squaring to identity; their reductions must all be identity. For the ordinary hexagon and the two triangles with matching, span the edge vectors modulo two in six coordinates (rank five before quotient), then quotient by the all-ones line (rank four).

## 289–291 · Exact integral and permutation tests

* [IX.149 §§2–5](../proofs/ix-torelli-neck.md). With $G$ lower triangular, diagonal one, check $D=G^{-1}G^t$, $\det(1+D)=2$ and on the moving plane $(1+D)^{-1}(1-D)D=1-D^2$. The trace lattice $\pi O$ uses $(1,0,1),(1,0,-1),(0,1,0)$; four times its dual has lengths squared $2,2,4$. Over $\mathbf F_3$ conjugate traceless matrices by $I+E_{12}$, square the difference and restrict scalars from the inert degree-three field. The rank is three, not zero as on the direct sum of graded pieces.
* [IX.150 §§4–6](../proofs/ix-bitangent-return.md). Take $M=\mathbf F_2^3\oplus\mathbf F_2^3$ with the evaluation pairing between the triples. Test $Q(a,b)=a\cdot b+(1,1,1)\cdot a+(1,0,0)\cdot b$ and add the functional of $v=((1,0,1),0)$. Both Arf invariants are one and the transvections of $U_0$ preserve the unordered pair. The cubic permutation defects $1,1,0,2$ give genus zero. Two even fibres among four-letter covers of defect twelve give six- and three-letter totals $20,8$, hence genera $5,2$. Anti parabolic ranks over $E$: $3+2+2-4=3$, $3+3+2+4+4-8=8$ and total $11$. The five-column repair, widths and cone tests have additional exact arithmetic in [IX.140h](../reviews/ix-prym-equality-ref.md) and [IX.146e](../reviews/ix-seven-widths-ref.md).

## 286–288 · Reproduction parameters

* [IX.146a §§2–5](../reviews/ix-sixfold-lattice-ref.md). The ordered covering degree is 96, ramification indices $2,2,2,2,6$, hence $2g-2=80$, canonical pairing 64 and square 16. In the two minus lattices set $\eta=2/\pi^2$, $\kappa=2/\pi$. Compute the determinants $\pi^2\eta-1$ and $\pi^2(1-\kappa+\eta)-(\pi-1)^2$, both one. Inverse rank over $E$: $5+2\cdot2-5=4$, $\dim A=6$. The area count alone is not a congruence-image computation.
* [IX.147 §§3–7](../proofs/ix-nodal-cyclic.md). Use $G=\sum X_i^e$, $H=\sum X_i^{e-2}X_jX_k$ cyclically, keeping $X_i^{e-2}X_j^2$ for the six off-diagonal pivots and the terms of $H$ for the diagonal three; the last determinant is $e(e-3)^2$. For sextics the triple of quintics on a plane gives $28-9=19$, and the binary pair gives 4 and 5 in degrees 3 and 4. The two primitive characters together give $19+2\cdot4+5=32$; the full incidence costs $84-8-18-1=57$. For the [grid calculation §5](../reviews/ix-nodal-residue-ref.md), $C_0=1/6$, $C_{l+1}=C_l(l+1/5)/(l+1/6)$; compare the Hankel determinants in (O).
* [IX.148](../proofs/ix-polynomial-pencil.md) is a symbolic argument. With $e=d-1$, $q=d/r$, $n=e-1-q$, the nonplanar bound sums as $2n^2+2n(q+1)=2en$. The polynomial, flag and resultant checks are $m=qa-2$, $a=2+(d-2)s$, $k=rm+2r+1=1+da$, $2e+e^2s-e(a+s)=0$. For the explicit pencil the normal matrix has rows $(p,q',0),(0,p,q')$ and kernel $((q')^2,-p q',p^2)$.

## 283–285 · Local normalization and quantitative checks

[IX.142b §2](../reviews/ix-web-cone-ref.md): expand $(x-4)^3+48(x-1)^2$; $x=16$ is not a root. With $l=3x/(x-4)$, the finite discriminant factor in [IX.144](../proofs/ix-half-join.md) has leading coefficient $-27/l^2$ and discriminant $16(l-3)^3/l^3$. The two triple-degree rows sum to $(3,15,0,0,0)$. The ordered section has degree eight in one variable and the inert-prime orbit has 28 lines. In [IX.142c](../reviews/ix-web-smoothing-ref.md), multiply the displayed $36Q$ by $(1,3,7,7)$ and compare to $5(384,48,6,1)$. The sixfold transform has ranks $5+2\cdot2-5=4$ and $9-4=5$ in the two directions. At two the off-diagonal quotient of trace-zero matrices modulo scalars has four elements; a rotation has no nonzero fixed vector there. In a genus-$g$ dipole with cyclic edge order on both vertices, the successor in the face permutation makes steps of two on $2g+1$ labels. These are small checks, not proofs of the geometric or cohomological assertions.

## 280–282 · Exact checks in the new arguments

For the radical at two use the generator tables in [139d](../reviews/ix-dyadic-radical-ref.md), not just formal Lie invariants. Detect actual Bocksteins with the indicated $-I$ loop, distinguishing middle from total torsion. For [143](../proofs/ix-theta-torsor.md) the lift with zero displacement is essential. The mixed-product series in [140c](../reviews/ix-minors-isogeny-audit.md) computes the image **in** the reduced exterior lattice.

For [144](../proofs/ix-half-join.md) the two rows $(H,B_0,B_1,B_2,B_3)$ of intersections, multiplied by three, should be $(2,9,-2,1,0)$ and $(1,6,2,-1,0)$. Formula (1) gives respective tangent determinant degrees $1/3,2/3$. Subtract the two ages on each of the four normal lines: all invariant degrees should be $-1$. The discriminant of (7) is $16(l-3)^3/l^3$. The field polynomial takes residues $1,1,2$ at $0,1,-1$ modulo three, giving the index $28$ used against the degree-eight section. None of these computations alone proves existence of the smoothed map or the cycle.

## 278–279 · Checks specified by the new reports

For [139a](../reviews/ix-abelian-horizontal-ref.md) and [139b](../reviews/ix-abelian-vertical-ref.md) work on six binary variables, reducing squares to the same variable. Compare a fixed degree-four leading part with **all** lower corrections of degree at most three, using only the report's chosen subgroup. A loop congruent to $-I$ modulo four detects the Bockstein on the odd exterior powers. For [140b](../reviews/ix-truncated-minors-ref.md) a length $e=pd+s$ contributes $((1+x)^p-x^p)^d(1+x)^s$ to the proposed mixed-product series. Keep the actual exterior divided powers separate; ordinary products have zero $p$-th powers. The independent [vertical calculation](../reviews/ix-vertical-cm-ref.md) instead uses the distinct upper and lower shears on both copies of the residue algebra.

## 275–277 · Residue calculations

[IX.139](../proofs/ix-abelian-fourfolds.md) uses determinant two for the complement map $a\mapsto\operatorname{Tr}(a)-a$ and the perfect trace pairing modulo two. In [IX.140 §3](../proofs/ix-hilbert-abelian.md) the least-weight minor term has weight $\sum(i_l-l)^2$; factorial units are needed only inside one truncated factor. [IX.141 §3](../proofs/ix-small-residue.md) retains both extreme signed sums when the residue degree is even. The proof works by the exact digit bound, not sampled primes.

## 274 · Thickness computation

Use $x=X-26$, $u=Y-104$, $v=u/2$ with $v^2=-26v-26(x-52)$. Reduce the powers of $-e^2/104$ in this quadratic overring as in [IX.138](../proofs/ix-chow-thickness.md). Test especially $n=2,6$ to distinguish the index-two ordered span from the corrected basis.

## 271–273 · Diagram and orbit formulas

For [IX.135](../proofs/ix-modular-range.md) use $d=2(N-2)+4g(B)$. [IX.136 §3](../proofs/ix-order-orbits.md) gives six completely split primes for any order, with a simultaneous determinant-one basis change. In [IX.137](../proofs/ix-k3-orbit-module.md) the kept counts are $1,6k-6,6k(6k-7),\ldots$. Formula (9) tests rational equivalence, not a numerical equality of Hodge matrices.

## 269–270 · Further proof tests

[IX.129a §2](../reviews/ix-cubic-integral-ref.md) gives a unit-triangular integral matching calculation; §§3–6 handle arbitrary cubic orders and five factors. [IX.134 §§4–6](../proofs/ix-modular-cuts.md) uses two different integral dual systems. The first is defined by parabolic cup product, the second by the surface intersection form. No finite random pairing test replaces either argument.

## 266–268 · Integral tests

[IX.129 §1](../proofs/ix-cubic-integral.md) computes the index of the half-row and half-column overlattice by the connected complete bipartite incidence matrix. [IX.131 §§1–3](../proofs/ix-cubic-fourth.md) uses only determinants over a rank-three algebra and the three matchings, retaining the genus-one relation. [IX.133](../proofs/ix-isotropic-testing.md) is an integral dual-basis argument with $N-2$ test indices, not a numerical saturation bound.

## 263–265 · Short arc and graph periods

The corrected regular short arc uses $[x^{j-1}]$, not $[x^j]$; [IX.110a §4](../reviews/ix-arc-finite-ref.md) gives the smaller test through coefficient 616. [IX.123 §5](../proofs/ix-trigonal-splitting.md) specifies the full finite-field elimination and four dual-number derivatives modulo 101, with determinants 23 and 25. [IX.124](../proofs/ix-trigonal-cubic.md) uses the order-four sign matrix and interpolation, no approximate period solve. IX.126–127 use symbolic Lie and Hodge arguments, not sampled monodromy.

**261–262.** In [IX.119](../proofs/ix-edge-line.md) substitute $m=p(p+3)$ and reduce the remaining cubic in $m$ modulo 13. In [IX.118a](../reviews/ix-five-slopes-ref.md) the two rows use $L$ and $uL$ with weights $1/b'(u_i)^2$. For [IX.121](../proofs/ix-quartic-jets.md) the branch derivatives modulo three are $1$ and $s^7(s^2+1)$; the three residual parameter orders are $3,5,6$ against a trivial variation of order at least seven.

**259–260.** [IX.116](../proofs/ix-quartic-monodromy.md) uses the octic with multiplicities $(5,3,2,2)$, genus six and square 22. [IX.117](../proofs/ix-three-coefficients.md) tests the leading Hessian by $6g g''-5(g')^2$. For [IX.118](../proofs/ix-five-slopes.md) choose the real normalized quintic, form the two conics (6), set $d=2L'b-3Lb'$, and reduce the odd terms at orders three and five by polynomial comparison as in §6. These are exact necessary tests and do not verify a pencil by truncation.

**256–258.** In [IX.112](../proofs/ix-local-tate.md) a rational curve centre has normal degree $3d-2$ in the fourfold and adds indices $d,\gcd(d,2)$; the quadric contributes $1$ free direction and one order-two direction. In [IX.114](../proofs/ix-cubic-reconstruction.md) use the row-five contact equation as well as the invariant primitive. For [IX.115](../proofs/ix-quartic-inverse.md) square $(1,61,24,72,0,95)$ modulo $(101,q^6)$ and multiply by 91; the result is $(91,93,84,85,27,1)$. The residual root is 25, off the branch. The characteristic-zero choice uses the simple lifted fourth-coefficient root, not the integer 7.

**250–255.** Run the exact [octad computation](ix-octad-check.mjs) with [IX.103a](../reviews/ix-octad-audit.md). For [IX.110](../proofs/ix-arc-finite.md) use $I_0=0$, then $[x^{j-1}]\phi G^{j+1}$ integrated between the two roots, through $j=889$. Check $I_1=\phi(0,0)a^2(c-b)^5/30$. Remove polynomial columns using rows 19 through 887. The worst bound is $15\cdot48+18\cdot13-78+12=888$. In [IX.111](../proofs/ix-prym-centres.md) reduce the displayed sextic modulo three to check squarefreeness; the two transverse functionals are value and first derivative at the non-Weierstrass pole.

**247–249.** For [IX.97](../proofs/ix-ramification-test.md) compare the bad common-curve codimensions for $N=3,k=1,2,3$ (respectively $5,7,7$); the fixed two-point determinant tests at $q=2$ share one column. Check $11\cdot675-232\cdot32=1$. For [IX.98](../proofs/ix-ramification-parity.md), $F_0=1$ and $F_j(b)=b^j+jF_{j-1}(b)$; use $q=2,3$ and vary the rank. For [IX.99](../proofs/ix-chow-tree.md), $D$ is the sum over six letters, not three: the deleted stars leave $D-6$ at level one and $D(D-7)$ at level two. The three possible extra dimensions are $3,4,5$.

**244–246 · Exact tests.** In [IX.94](../proofs/ix-saturated-tree.md), squared singular-value outliers for even blocks starting light are controlled by $d(d-1)/(4e)$ at length four and $d^3/(e-1)^2$ from length six. With $d\asymp N,e\asymp N^{5/3}$ these tend to infinity and zero respectively. The three embeddings use the **same** convex weight for all colors. In [IX.95](../proofs/ix-vertex-trees.md), $M\asymp N^{n-1}$ gives two branch heights of order $N^{2n-1}$ and expansion at least order $N^n$. For [IX.92b](../reviews/ix-cover-torus-ref.md) compare the CM elliptic examples $4\ell,28\ell$ at 3 and 7 with the separated torus test; those count first exceptional slots, not counterexamples.

## 241–243 · Verification targets

* In [IX.89](../proofs/ix-free-trees.md) the field traces are 5 and 13 before scaling. Compute $49\cdot26^2(3\cdot13-25)=463736$. Projection degrees come from the two instances of (2); the control of all lengths uses a fixed-degree divisor avoiding finitely many points, not interpolation of arbitrarily long jets.
* In [IX.90](../proofs/ix-return-powers.md) the middle fixed rank is 45 and the moving rank is the topological Euler number minus 47. In the integral diagram test choose basis images and their sum. In [IX.88d §6](../reviews/ix-integral-powers-ref.md) compare the two local Smith computations by total index differences $1,3,24,100,690$ at **each** bad prime. [IX.91 §6](../reviews/ix-mckay-symbol.md) supplies independent Chern and Euler formulas, including the contributions on the ramification divisor.

## 238–240 · Arithmetic and single-marking certificates

Run `node research/experiments/ix-split-quartic.mjs` from the project root. The [certificate](../proofs/ix-split-quartic.md) uses the six roots modulo 1000003, first blocks 46, 80, 105, 113 and 8, both quartic tests 220 and coupling tests 160, 38, 12. The [second calculation](../reviews/ix-contact-planes-ref.md) uses 65521. Keep the full common normalization when eliminating normal variables.

For [IX.88 §§3–6](../proofs/ix-nine-orbit.md) build the seven-block in order $\alpha,F,O,D,R,\delta,\beta$ with the displayed pairing and self-adjoint completion. Test $p(A)=-rr^*/4$, the three moments $0,-1,3/2$, and Gram entries $14,50,76$. The vector $5D_1-3D_2-2D_3$ has square $-76$. Integral descent is a geometric argument, not an inference from this Gram computation.

## 234–237 · finite checks

For the two-equivalence lift compare [§§3–6](../proofs/ix-higher-cubic-lift.md) with [the independent determinant calculation](../reviews/ix-higher-gluing-ref.md). The [ten-plane audit](../reviews/ix-more-seven-ref.md) includes the local form tables. The [integral defect calculation](../reviews/ix-integral-defect.md) uses columns $(0,2),(-13,-6)$ in the basis $(2D,26b)$, $D=b^2-9b$.

For [IX.85 §7](../proofs/ix-cyclic-contact.md) take coefficients at $6q+1-j$ of $(1+t+\cdots+t^4)^5$, $q=0,\ldots,4$; subtract one at $q=2$ per surface with $6/m_i\mid j$. The five differences before and after subtraction are $344,172,0,-172,-344$. See [the rank calculation](../reviews/ix-contact-ranks.md) for exact elimination procedures and [the integral example](../reviews/ix-contact-integral-ref.md) for the independent rank-92 computation.

## 230–233 · exact reproduction

[IX.78c §§2–6](../proofs/ix-real-sextic.md) gives the interpolation grid, middle multiplications, signatures, tuple tangent and saturation tests. For the rank-one word, [IX.79 §§1–3](../proofs/ix-section-placement.md) gives the equation and all slopes and moments; [IX.79a §6](../reviews/ix-section-placement-ref.md) gives the independent point character sum over 43 and the saturation calculation. Use the integral pairing minors 4 and 57, not just the Gram determinant. [IX.80b](../proofs/ix-integral-return.md) uses $Ce=l+4e$, $(Ce)^2=234$, $((C+2)e)^2=338$, and the rank $-338\bmod 676$. In the non-scalar basis of the order the two cycle columns are $(0,2)$ and $(-13,-6)$, hence cyclic cokernel of order 26 before accounting for any other cycles.

## 226–228 · arithmetic and power reproduction

[IX.77a §§2–6](../reviews/ix-hilbert-types-ref.md) gives the local Gram matrices, resultant computations, dyadic class checks, ray patching and finite sign census. The three rotated discriminants are $1-4t_j^2$, not independent field identifications once the active place has been specified. At square two the small-support alternatives are three single graphs and three pairs. In [IX.76a §5](../reviews/ix-hilbert-subforms-ref.md) a slot of length $d$ occupied by $T$ costs $d$ on either side of the middle; at rank seven the first possible unmatched determinant costs $1+\cdots+7=28$ on a single factor. The lower-bound argument and Tate padding give a proof, not an enumeration cutoff.

## 224–225 · exact Hilbert checks

[IX.75 §§2–3,5](../proofs/ix-hilbert-cubic.md) display both rational matrices. Form the determinant of $xI-B_5$ and $xI-A_4$ to obtain $(x-2)(x-3)p(x)$ and $(x-5/2)p(x)$. $7\sum b_i^2+9+4=104$ and $7\sum b_i+5=40$. Hence $[U]^2=(104-40^2/25)/2=20$, $\chi(I,I)=19$, $\operatorname{ext}^2=17$ by rigidity. The **extended** trace is $8\cdot5+5/2=85/2$. Compute traces of $Q(\theta)/f'(\theta)$ as the coefficient of $T^2$ in $Q\bmod f$; the unit-free companion calculation uses $q(w_*,Aw_*)=78-65=13$. This is a rational construction, not a floating-point period recognition test.

## 221–223 · reproducible arithmetic and Ext computations

* [Ordered ruling §1](../reviews/ix-ruling-audit.md): polynomials, codifferents, residue degrees and rational strict area bounds for each of nine fields are displayed. On the first three rows $2(1/2-1/3-1/n)-1/3<0$ for $n=7,9,11$.
* [Quartic §3](../reviews/ix-one-excess-audit.md): $\operatorname{ext}^1(L,I_Z)=2$ by restriction rank four into six sections; the nonsplit extension has $\chi=32+4-2-2=32$, $j=1$, $n=32$. The residual two-eigenspace loses the positive projection $v_R$ of square one, giving $e=15$ and $n-(46-e)=1$. Exact cohomology, not point counting.

## Checkpoints 218–220 · arithmetic and geometric checks

For the [quotient kernels §3](../reviews/ix-graph-lift-audit.md), use $n=24/(q+1)$ and $r=(24+(q-1)n)/q=2n$, with the negative complement specified there. For the [Hilbert-square incidence §4](../reviews/ix-richelot-bridge-ref.md), the five disjoint corrections each add two, and the central point adds one half: $(6/5)(37+10+1/2)=57$. The [rank-sixteen and rank-fourteen cuts](../reviews/ix-compact-bridge-ref.md) use characteristic-zero sector dimensions and the stated hyperplane tests, not an unreported point count.

## Checkpoints 216–217 · exact reproducibility

* [Graph](../proofs/ix-semireg-seed.md) §§1–5: compute $M$ from (3) before any centering; its squared adjoint is twice a rank-16 projection. Hence $\chi=32$, $\operatorname{ext}^2=30$. For a hypothetical full seed the residual determinant is at least $121-81=40$, hence cap rank $24$, not 30.
* [Variable tilted line](../reviews/ix-dirac-positive-audit.md) §§4–9: use a four-square expression for $2n-1$ and its Walsh transform to construct the two-sided lines, then formulas (6), (9)–(11). Compare $n=1$ and $n=5$; at five the norm $x^2+2y^2$ has even valuation. The Picard-eight sign test and the rank-14 quaternary test refer to the envelope of all these kernels, not to a fixed rank-four choice.

## Checkpoints 207–215 · exact certificates

* [IX.61–62 check, §§3–5](../reviews/ix-dirac-square-ref.md): use the stated Gram signs and zero contrast for the smaller $N=4$ array. Verify the two Yoneda products in their common Ext space before solving the strict inequalities. The [balance proof](../proofs/ix-dirac-balance.md) is analytic, not inferred from enumerated widths.
* For [IX.64](../reviews/ix-mirror-mass-ref.md), §§2–6, use reduced divisors and the same component on numerator and denominator. The displayed principal-level degrees have ratio $8194/1153$. For [IX.65](../reviews/ix-mirror-bound-ref.md), §§4–6, keep the inert dyadic and split-prime factors separate. The extremal product is $12594219/10254091$. The [packet check](../reviews/ix-mirror-packet-ref.md), §§1–3, has the finite embedding intervals and an explicit order-fourteen rotation at 29.
* For [IX.66](../reviews/ix-mirror-fifteen-ref.md), §2, insert the displayed generalized Bernoulli numbers in the two local densities: $(1010+279)/199>6$. For [IX.67](../reviews/ix-mirror-eighteen-arith.md), §§1–4, test the four roots, the two factors $54/13$ and the local primitive degree condition separately. The one-family $162/13$ in §6 is **not** the mixed ratio. Arithmetic checks alone are not the geometric proof.

## Checkpoints 197–206 · finite certificates and their boundaries

* For indices two and three use the **given** polynomial and determinant representative in [IX.49 §§2–3](../proofs/ix-det-order.md); the Hankel entries, local unit signs, and dyadic bases are tabulated again in [the mixed audit §3](../reviews/ix-det-cross-check.md). For 316 use the two distinct dyadic completions separately in [IX.55 §1](../proofs/ix-det-bidisk-check.md). These are trace-lattice computations, not certificates for deformation of a cycle.
* For [IX.50](../proofs/ix-kummer-seed.md) compute the sixteen-by-sixteen character pairing with the degree-two radical on each side. For [IX.58](../proofs/ix-kummer-joined.md) use only the eight odd characters, pairing them with the eight exceptional differences. The centered character requires subtracting the *two* first deviations if nonzero. The [chamber flow](../reviews/ix-joined-geo-ref.md) is checked vertex by vertex; its ray is not the matched ray.
* For [IX.54](../proofs/ix-hilbert-projection.md) the half-discriminant of the length-nine family is $(80,24)$ in the stated hyperbolic basis; subtract its outer product divided by sixteen. The [root obstruction](../reviews/ix-calibration-check.md) uses divisibility **in the exact sublattice**. It cannot be obtained by merely diagonalizing that matrix.
* [IX.56](../proofs/ix-seven-quotient.md) and its [elliptic audit](../reviews/ix-seven-k3-ref.md) give the inertia permutations, cusp corrections, lattice, and two integral cycle multiples. [IX.57 digit audit §4](../reviews/ix-sl-digit-check.md) gives small-field arithmetic at $q=8,512$ and a binary calculation for $b=3$. For the two [closure bounds](../reviews/ix-sl-pencil-check.md) follow the explicit congruence loop of §7 and its geometric exclusions, not just the numerical table.

## Checkpoints 186–196 · exact certificates

* [Signed models](../proofs/ix-hyper-model.md) and [audit](../reviews/ix-hyper-model-ref.md): retain the signed generators in the integral parabolic lattice computation. The genus bound uses the mod-two field and the full monodromy action, not merely the order of an element.
* [Rigid census](../proofs/ix-rigid-census.md): use the finite shapes and branch cases in the order given. The [complex-pair computation](../proofs/ix-complex-pairs.md) is separate from the [other triples](../proofs/ix-orth-other.md), the [linear auxiliary lists](../proofs/ix-linear-high.md) and [four and five points](../proofs/ix-orth-four.md). In the tests reusing the earlier matrix helpers, include the common arithmetic definitions before running the displayed block.
* [Frobenius input](../proofs/ix-frobenius-planes.md): the three indicated cyclotomic convolution rows give the trace matrix $31I-10J$; discriminant $31^2$ does not say that one period generates the maximal order. For [IX.47](../reviews/ix-weight-four-source-ref.md) the independent counts and rank deficits are separate from the [geometric proof](../reviews/ix-weight-four-geom-ref.md) of the 35 simple nodal members.
* The [vertical criterion](../reviews/ix-moving-val-ref.md) can be tested on one SNC resolution of a single family, not an arbitrary resolution of each power. On quartic II the two test charts alone bound the sum by $2/3-3/4=-1/12$. This is a sufficient negative bound, not the asserted exact sum.

From the project root, Node.js 18 or newer; no package installation. The profile and fourfold scripts use no network.

```sh
node research/experiments/ix-profiles.mjs
node research/experiments/ix-four-counts.js
node research/experiments/ix-conics.mjs
```

## Profiles and a local monodromy check

[Source](ix-profiles.mjs). Generate partitions of eight in nonincreasing order. Since $2k^2\le64$, retaining equality with the squared sum gives exactly $[2;1^8],[3;3,2,2,1],[4;4,4],[5;7,1]$ among 22 partitions. Test the reciprocal-pair trace polynomial at integer traces $-2,\ldots,2$ for each $c=-2,\ldots,2$ by synthetic division. The order of two modulo eleven is ten. The argument ruling out a cubic factor, geometric occurrence, connectedness and the actual multiplicity-four fibre are in [IX.1](../proofs/ix-entry.md), [IX.2](../proofs/ix-genus-five.md) and the [cluster manuscript](../proofs/ix-clusters.md), not in the integer loop.

## Independent finite permutation cross-check

[Source](ix-conics.mjs). The default reads `trans8.grp` through `trans12.grp` from [TransGrp, pinned revision](https://github.com/hulpke/transgrp/tree/165fc21ff497b24b7a5975582b331e6692ba04f1/data). Alternatively use unmodified files in one directory:

```sh
node research/experiments/ix-conics.mjs PATH_TO_DATA_DIRECTORY
```

The SHA-256 digests are hard-coded in the source. It checks 50, 34, 45, 8 and 301 transitive group records respectively, tests deck permutations and accumulates mod-two relations. The small-image screen leaves only 9T3, 9T5, 9T8 and 11T2; these are **not** surviving geometric witnesses. The [conic proof](../proofs/ix-conics.md) treats them without assuming this catalogue is complete.

## Equivariant and unrestricted support calculations

From the repository root, `node research/experiments/ix-equivariant.mjs` uses exactly the recurrence, lexicographic basis and unscaled pivots of [IX.18 §3](../proofs/ix-equivariant-trial.md). It asserts the three rank/pivot-product pairs $(54,68),(90,473),(100,534)$ modulo 1009. Nonvanishing certifies the corresponding rank conditions, not a small equivariant Ext space.

`node research/experiments/ix-monomial.mjs` enumerates every subgroup by CRT, row reduction and simultaneous coordinate permutations. It checks 3,512 orbits, 2,269 realizable, one realizable remainder with 144 weights, and its exact two-triple form. Independently run the single JavaScript block of [the dual census](../reviews/ix-mono-census-ref.md) with Node; this enumerates annihilators by adjoining vectors, including the reduced prime-order test. See [IX.23](../proofs/ix-monomial.md) for the geometric steps that finite arithmetic cannot supply.

## Rigid and linear pencil certificates

[Rank-seven systems](../proofs/ix-hyper-params.md): the two JavaScript blocks enumerate the hypergeometric rows and test the residual shapes, under finite local orders. [Independent scope review](../reviews/ix-hyper-ref.md). The Python block in the [lattice proof](../proofs/ix-rigid-period.md) checks the residual group computation, not the geometric existence theorem by point sampling. The two Python blocks in the [symmetry audit](../reviews/ix-linear-sym-ref.md) check finite restrictions on plane transformations. The equisingular-stratum existence procedure in [IX.29](../proofs/ix-k3-linear-trial.md) is **not** an executed search of all sextic lines.

## Exact geometric calculations · 176–185

* [Quartic endpoints](../proofs/ix-quartic-age.md): use the trace basis and the two formulae for the Gram coefficients in §2. For the short row-II test compute $|N(d/2)|=7$, $N(4-t^2)=7$ with $d=-16-24t+30t^2$. The [independent proof](../reviews/ix-quartic-age-ref.md) uses determinant $343>64$; no floating lattice search.
* [Explicit quartic](../proofs/ix-quartic-pencil.md), §§4–5.1: exact recursion (9) at orders $3,5,6,11,21$, followed by the first indicial recurrence. Two branches at order six, one discarded at eleven. The [period audit](../reviews/ix-quartic-period-ref.md) gives the independent discriminant and Hessian checks. The conic calculation uses multiplication by $T^2$.
* [Ordinary dihedral examples](../proofs/ix-dihedral-construction.md), §5: run its JS block with Node. The [arithmetic supplement](../reviews/ix-dihedral-ref.md) gives the second conductor and a separate reduction proof. [Second elliptic row](../proofs/ix-o28-mtwo.md), §6: distinguish the recorded finite-field counts from the spectral test; see [the scope of the audit](../reviews/ix-o28-mtwo-ref.md).
* [Macbeath](../proofs/ix-o28-higher.md), §§1, 5, 9: passport polynomial, local pairing, four-loop cocycles. [Integral calculation](../reviews/ix-o28-form-ref.md), §§5–11: reduction of the pairings, residual images, stabilizers and orbit genera. Work with $c$ before passing to the cubic coefficient parameter. These are mathematical calculations, not evidence from approximate recognition.

## Sextic residue calculations

[Source](ix-four-counts.js). The ten block types are printed with dimensions and rank calculations. Capped monomials have exponents 0 through 4; add the volume character before taking group invariants. The ranks modulo 1009 at the chosen Dwork parameter certify nonzero minors in characteristic zero, not universal upper bounds. The quotient geometry, uniform bounds and rational sharpness where asserted are in [IX.8](../proofs/ix-four.md). The final lines check the indicated monomial pair tests and growth values, not the deformation or comparison theorems. The [ordered-quadrics improvement](../reviews/ix-four-ref.md) proves the stronger branch estimate geometrically.

For [IX.17](../proofs/ix-ternary.md) the small ternary count can be reproduced without any data file. List sorted triples $0\le a\le b\le c\le4$ of sum six and common residue modulo three: $033,114,222$. Add the two extreme K3 lines. This is a dimension bound on the transcendental substructure, not an assertion of equality for every plane sextic.

All three programs are independent arithmetic checks. They neither construct the missing cycle on the rank-21 K3 square nor constitute formal proof verification.

# M69 · Second-order separation at actual codimension 754

## 1. The result

Let $X\subset\mathbf P^5_\mathbf C$ be a smooth septic in three binary blocks, and let $r,\tau$ be as in [M68](VI_ROTATION_RANGE.md). The polynomial is invariant, $m=5$ or $7$, and $B_m$ is the rational, rotation-invariant, swap-negative summand of primitive fourth cohomology. All its rational Hodge classes are algebraic by M68. The assertion here is that this geometric construction reaches actual **full** Hodge germs extremely near maximal codimension, including a case in which first derivatives alone do not isolate the persisting Hodge line.

There exist members with an indivisible integral primitive Hodge class $a\in B_m$ (integral cohomology modulo torsion), of arbitrarily large square, such that

| rotation order | full marked codimension | dimension transverse to projective changes | primitive rational Hodge rank at the selected point |
|---:|---:|---:|---:|
| 5 | 754 | 2 | 1 |
| 7 | 742 | 14 | 1 |

The marked Hodge equations define a smooth germ. Every nearby deformation of the marked pair in this germ is obtained by varying the invariant equation and applying projective changes of coordinates. Hence the mark has algebraic representatives throughout and a relative rational cycle on a dense open of its marking branch, with specialization. The annihilator has no elements below degree seven modulo the polar ideal. For each **previously fixed** bound one can exclude all nonambient integral surfaces on the chosen member up to that degree, and all curves of bounded degree through its moduli point carrying an open of primitive rational Hodge members, with respect to a fixed projective compactification and polarization. No all-formats application of the Calabi–Yau M56 is claimed for these general-type fourfolds.

The geometric existence input is M68, not the differential. Conversely, the trace identity by itself does not give the asserted actual moduli dimensions, the primitive rank or the absence of a lower polar.

## 2. Period spaces and the two witnesses

In the Jacobian ring $R=S/J(F)$ write $V=R_7$, $U=R_8$, $W=R_{15}$. Subscript $j$ denotes rotation weight modulo $m$, superscript $\pm$ on weight zero denotes the swap. Put $A=V_0^+$ and $C=U_0^-$. In degree four the successive primitive Hodge pieces are represented by $R_1,R_8,R_{15},R_{22},R_{29}$ by residues. Since the rotation and swap preserve the volume numerator, $B_m^{4,0}=0$: the only weight-zero linear forms are in $z$, and they are swap-even. Thus the character variation has three types. Its Hodge equations against $F^3$ have exactly $\dim C$ local tests on the invariant family.

The witnesses used to prove openness, **not** the final rank-one fibers, are
$$ F_5=\sum_{i=0}^1(u_i^6v_i+u_iv_i^6+z_i^7),\qquad F_7=\sum_{i=0}^1(u_i^7+v_i^7+z_i^7). $$
Both are smooth in characteristic zero and modulo $101$: in the binary loop the nonzero-coordinate equation has determinant 35, with no solution on either axis. The polar degree is six, the socle degree 30. Use the monomials having all exponents from 0 through 5 as basis in each degree. In a loop $x^6y+xy^6$ the identities with partials $F_x,F_y$ are
$$
 x^a=x^{a-6}F_y-6x^{a-5}y^5,\qquad
 -35x^a y^b=x^{a-6}y^bF_y-6x^{a-5}y^{b-1}F_x\quad(b\ge1), \tag{1}
$$
for $a\ge6$, and similarly on exchanging the variables. These reduce every monomial. In a Fermat factor use $z^6=F_z/7$. The regular-sequence Hilbert series $(1+\cdots+t^5)^6$ proves independence over both fields, and the unit identities give the same free bases over $\mathbf Z_{(101)}$.

**Purity at the witnesses.** The actual residues of the selected capped monomials, not just their associated-graded classes, have pure Hodge type at these two points. The finite diagonal symmetry preserves the equation. For the Fermat coordinates each capped exponent plus one is distinguished modulo seven. In a loop use $(x,y)\mapsto(\xi x,\xi^{-6}y)$ with $\xi$ of order 35; the corresponding character exponent is $(i+1)-6(j+1)$ on exponents $(i,j)$. If two capped pairs agree in this character, their differences satisfy $\Delta i-6\Delta j=0,35$ or $-35$, since both differences have absolute value at most five. The zero case gives equal pairs; the other cases exchange $(5,0)$ and $(0,5)$ and preserve total degree. Thus across the whole diagonal group each character occurring among the five graded bases occurs in only **one degree**, even if repeated in that degree. The common scalar kernel of the projective action acts trivially on all these residue characters. As the action is Hodge and the five pieces exhaust primitive cohomology, residues of a given character are pure of the asserted type. At nearby non-diagonal equations we will use actual Hodge projection, not this monomial rule.

## 3. First derivatives and actual integration

Use $\lambda\in(W_0^-)^*$ extended by zero on the other characters; at a Hodge vector this is pairing against the pole-three residues. The period derivative for full equation directions modulo coordinates is, up to the factor $-2$,
$$ V\longrightarrow U^*,\qquad v\longmapsto [u\mapsto\lambda(vu)]. \tag{2}$$
The pole-one tests have zero first derivatives at type $(2,2)$. Write $K=\ker(A\to C^*)$. On the two witnesses we obtain the following exact open tests:

| $m$ | $\dim A$ | $\dim C$ | $\dim K$ | ranks of (2) by rotation weight | joint rank of $V\to\operatorname{Hom}(C,W)$ |
|---:|---:|---:|---:|---|---:|
| 5 | 94 | 92 | 2 | 150,150,152,152,150 | 756 |
| 7 | 70 | 56 | 14 | 90,106,108,112,112,108,106 | 756 |

Here $\dim V=756,\dim U=1161,\dim W=4332$. The lower bounds from the certificates below are exact for (2): $K$ is always in the full kernel, of dimension at least $\dim A-\dim C$; equality of total ranks also forces $A\to C^*$ onto. The joint rank concerns all $u\in C$, not just products paired with $\lambda$.

At a real character Hodge vector satisfying the tests, the invariant equations are submersive in the base, so the invariant marked locus is smooth with tangent modulo invariant coordinate directions equal to $K$. Those coordinates are obtained by averaging. The family of coordinate changes integrates all 36 affine Jacobian directions, since the six partials have no linear syzygy and Euler supplies the scalar. Thus in the full affine equation space of dimension $\binom{12}5=792$ the orbit and invariant germ have differential image of dimension $36+\dim K$. This is precisely the dimension of the smooth envelope defined by the independent full Hodge equations of (2). The inverse function theorem applied on a transverse slice shows equality of actual germs; the remaining equations vanish on the smooth envelope, hence equality also of schemes. Projectivization subtracts one and a transverse slice to the projective orbit subtracts 35 more. This proves the displayed actual dimensions, independently of whether the remaining Hodge space at the witness is large.

**No polar below the deformation degree.** Put $I_j/J_j=\{v\in R_j:\lambda(vR_{15-j})=0\}$. The kernel in degree seven is $K$, entirely swap-even. For a swap-eigenvector in $I_6/J_6$, two independent opposite-sign linear forms kill it in $R$. Modulo these forms the polar system admits a four-variable regular subsequence of four linear combinations of sextics by basepoint-freeness. Its socle degree is 20, below $30-6=24$. Perfect pairing then kills this eigenvector as in [M65 §3](VI_DIHEDRAL_MARKS.md). The same equality of ideals follows in lower degrees by multiplication into degree six.

## 4. The second-order calculation that isolates the line

Suppose $b$ is a primitive flat vector Hodge along the **whole** invariant marking germ of $a$. It need not have the symmetry of $a$. At the center $\lambda_b$ kills $KU$ by (2) with all pole-two test numerators. For $m=7$ the span is already a hyperplane in $W$. For $m=5$ even the naive dimension bound $2\dim U=2322$ is far below 4331. There is no justification for rank one by the first-order span there.

Use a basis $G_1,G_2$ of $K$ lifted to actual invariant perturbations and also their sum. For each $G$, work with a curve of equations
$$ F(t)=F+tG+t^2 H+O(t^3),\qquad H\in S_7^{D_5}. $$
Use a fixed numerator $u$ from the capped basis of $U$ throughout a test, writing $\operatorname{Res}$ for the residue with the standard volume numerator. By Gauss–Manin differentiation against a **flat** vector (or contour integration over a fixed tube for small $t$), the second coefficient of this pole-two test is
$$ -2\operatorname{Res}(uH/F^3)+3\operatorname{Res}(uG^2/F^4). \tag{3}$$
There is no derivative of a variable choice of an annihilating equation. To obtain $H$ impose vanishing of (3) against $a$ on a basis of $C$. One may use the representatives of one monomial per swapped pair, since testing their differences just doubles the equations. By surjectivity of $A\to C^*$ this is solvable; choose a right inverse on a fixed nonsingular minor. These are all the character equations locally: their chosen numerators still span the necessary quotient after shrinking, and the character has no pole-one test. On the smooth marked locus the prescribed second jet is realized by an actual arc: in local submersion coordinates keep the tangent and quadratic coefficients in the free coordinates and set the constraint coordinates to zero. A change of correction by an invariant tangent only changes the new tests by $KU$ after Hodge projection.

At $F_5$ decompose a degree-22 numerator $f$ as a capped remainder and $\sum_i b_i F_i$. Put $\partial_J f=[\sum_i\partial_i b_i]\in R_{15}$. In (3) the capped pole-four part has type $(1,3)$ and pairs trivially with any $(2,2)$ vector by purity. The identity for the higher pole is
$$ 3\operatorname{Res}\big((\sum b_i F_i)/F^4\big)=\operatorname{Res}\big((\sum\partial_i b_i)/F^3\big), $$
by differentiation of $b_i/F^3$. The pole-three part modulo $J$ is exactly what pairs with $(2,2)$; lower poles are orthogonal. Thus (3) imposes one linear function on every candidate $b$ given by the vector
$$ T_G(u)=\partial_J(uG^2)-2uH\in W. \tag{4}$$
For a loop with $a\ge6,b>0$, (1) gives divergence $(b-6(a-5))x^{a-6}y^{b-1}/(-35)$ reduced mod $J$. For $b=0$ the first term in (1) has zero divergence and one continues with the second. In a Fermat variable of exponent $a\ge6$ the divergence is $(a-6)z^{a-7}/7$, taken as zero when $a=6$. For a product of disjoint binary factors apply the ordinary reduction in the other factors and a single divergence in one. This follows by the telescoping expression for the difference of the product and its product of normal forms. In these rules a nonzero divergence is possible only when the ordinary normal form of that factor is zero, so at most one such contribution survives. This last simplification is specific to these witnesses.

The resulting spans have the following ranks:

| $m$ | $KU$ by weight | rank after the additional (4) |
|---:|---|---:|
| 5 | 456,460,470,470,460 | $875+866+862+862+866=4331$ |
| 7 | 647,630,614,598,598,614,630 | 4331 already at first order |

For clarity, the first rank 2316 at order five is exact at the indicated complex witness. The six Koszul relations $\ell\mapsto G_1\otimes\ell G_2-G_2\otimes\ell G_1$ in $K\otimes U$ are independent unless a nonzero linear form kills both generators. In that exception $KU\subset(0:\ell)_{15}$ has dimension bounded by $\dim(R/(\ell))_{15}$ by socle duality, in turn at most $[t^{15}](1+\cdots+t^5)^5$ by five general restricted partials. This is less than 2316. Thus 2316 is the upper bound and the modular minor realizes it. The enlarged span always lies in the kernel of $\lambda_a$ by construction, giving the matching upper bound of 4331.

## 5. Reproducible evidence and its logical use

[Source](../experiments/vi-septic.mjs) · [output](../experiments/vi-septic-output.txt). From the project root use `node research/experiments/vi-septic.mjs` (Node v22.23.2). No dependencies, random inputs or period approximations. The residue rules are (1), (3) and (4). The prime is 101. Basis order is increasing lexicographic on capped exponents in $u_0,u_1,v_0,v_1,z_0,z_1$. For the weight-zero basis of $W$ use xorshift32 from 1, shifts $13,-17,5$ (unsigned right shift), reduce each unsigned output modulo 101, and subtract its swapped value. First form (2) in weight blocks. On $A$, carry the identity columns in row reduction to obtain a basis of the kernel and a right inverse to the test map. For each of the three perturbations start the additional row with the divergence evaluation against the functional, then eliminate it with that same right inverse. The carried columns give **$-2H$**, not $H$. The script verifies annihilation by the marking on each weight-zero row, the product and jet ranks, and joint injectivity. All integers in the elimination are exact in the stated runtime: rows receive fewer than $10^3$ contributions of size $\le101^2$ during elimination; polynomial coefficient sums reduce each summand and use a bounded number of monomials in degrees at most 22. Five-bit exponents cannot carry, and only six slots are used.

As in M65 the quotient bases and maximal-rank kernels lift over the localized integers. The entries of a chosen rational right inverse and the resulting corrected tests specialize to those in the calculation. More precisely, record the independent rows for the pivot minor and repeat elimination over the local ring on those pivots, keeping the free leading-coordinate choices. Vanishing entries that were skipped mod 101 need not vanish in characteristic zero: they are eliminated there as well against the chosen pivots. The resulting corrections agree modulo 101, or differ by a tangent, which does not affect the enlarged span modulo $KU$. Equivalently any selected reduced kernel basis lifts by local freeness, and the class of the second test modulo the first is a quadratic map in the direction, tested on a basis and its sum. Only nonzero minors and independent upper bounds are used. The modular functional is **not** claimed to be a rational cohomology class.

## 6. Real openness, rational selection, and the global branch

At the fixed diagonal witness the rank conditions, including the additional corrected tests, are Zariski open in the **complex middle Hodge vector** on the character block; this follows from its perfect pairing with $W_0^-$, purity and the rational matrix operations of §§3–5. The real form is Zariski dense, so real Hodge vectors satisfying them exist. Nearby, work on the genuine real $(2,2)$ bundle: choose continuous local frames of the pure Hodge pieces, an analytic kernel chart and right inverse, and use the actual $(2,2)$ projections of (3). These vary continuously, so the rank lower bounds persist. It is not asserted that the capped pole-four parts stay pure as the equation moves. The argument only needs an analytic open of real pairs.

The incidence of these real Hodge vectors projects submersively onto the flat real character space since the derivative of the equations in the base is the surjection $A\to C^*$. More explicitly a real variation of the marking yields complex right-hand sides resolved by the underlying real map of the complex-linear base differential. Thus one can choose actual rational markings, of arbitrarily large square when made primitive integral by the compact-positive-ball argument of [M65 §3](VI_DIHEDRAL_MARKS.md). For the selected marking any rational primitive vector Hodge along the invariant germ has middle functional annihilating the full span of §4 and is therefore proportional to the marking. Baire removes all other rational vectors at a point of this germ, keeping the open conditions and the square.

For avoidance of bounded surfaces it suffices to see there is no nonzero primitive flat vector Hodge on a nonempty open of the **whole** invariant parameter space. Such a vector would continue on its universal cover by the identity theorem. Transport to a good real pair. Its functional must annihilate the corrected span, hence it is a multiple of the good vector; the latter has nonzero derivative in some invariant direction. This contradiction suffices even without first-order spanning by $A U$. Alternatively $AU=W$ follows in the cases where $KU=\ker\lambda$. Now the finite stratification of bounded Chow incidence and local sections at dominant strata in M65 §4 excludes bounded surfaces before rational selection. For bounded moduli curves use the same pointed resolution argument of M58 §§4–5 and M65 §5. Smooth septics have finite projective stabilizers and open geometric quotient; the numerical stability proof of M58 §3 simplifies since the largest normalized weight is one and $6+w_6>0$. The level-three fixed space contains the marking by primitive rank one, hence contains $B_m^{3,1}$ by the Higgs map along $A$ and conjugation. The joint map of §3 is injective, giving the same local constancy contradiction. These deletions are finite for each pair of preassigned bounds.

Finally [M68](VI_ROTATION_RANGE.md) proves algebraicity at every point of the invariant marked locus. The actual germ in §3 is filled by coordinate changes, so local algebraicity holds in the entire marked germ. The projective Hilbert incidence and trace argument of [M2](../proofs/vi-evaluation.md), on the [finite marking cover](../proofs/vi-opposite.md), gives the asserted relative conclusion by dominance of one of the countably many closed images covering an analytic open. This does not follow from algebraicity at one special fiber. Outside the stated families no source for arbitrary high-codimension markings has been proved.

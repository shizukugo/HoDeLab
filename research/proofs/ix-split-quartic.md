# IX.87 · A single integral sextic marking of rank 365 and actual minimum codimension 369

Independent computation over a different prime and further examples: [IX.87a](../reviews/ix-contact-planes-ref.md), §§5–9.
## 1. Result

Use six variables $x_1,\ldots,x_4,l,w$, and take
\[
 F=G(x,l)+w^6-l^6,\qquad G=\prod_{i=1}^6 L_i+\prod_{j=1}^6 M_j
\]
with general homogeneous linear forms $L_i,M_j$ in $x,l$. Fix a primitive sixth root $\zeta$. There are 216 labelled planes $\Pi_{ijk}=(L_i=M_j=w-\zeta^k l=0)$, $0\le k\le5$. In the **full** space of sextic equations take the marked Hodge germ of a single primitive projection of a general integral linear combination of planes. Multiply by six to ensure integral primitivity in the sense of perpendicularity to $h^2$, and if desired divide by the content of the resulting integral vector. General means a nonempty Zariski open in label coefficients, meeting the integral lattice. An explicit array working for general linear forms is given in §6. The ambient equation space is affine of dimension 462. All codimensions are unchanged by projectivizing or taking a local marked moduli slice.

**Theorem.** The infinitesimal period rank is **365**. The support of the tangent cone is the 93-dimensional tangent of the smooth germ of sums of three products of six unrestricted linear forms (the *split germ*). That germ is the unique largest reduced branch, of codimension **369**. Any other reduced branch has codimension at least **374**. No assertion is made here that such a branch exists. In particular rank 365 is not the actual minimum codimension, and the 369 assertion is not merely about joint equations. The class stays algebraic on the largest branch by the explicit planes. By [IX.86](ix-split-products.md) all very general degree-four Hodge classes of the original cyclic split family are integral combinations of the planes. In contrast, knowing that this one marking is seen by VIII.6 does not compute its Hodge germ.

The difference between the two numbers comes from a four-dimensional residual kernel and a quartic critical-point calculation. A first attempt at the quartic omitted an eight-dimensional block. We retain the uncorrected expression **only as an auxiliary polynomial** and show the reason both calculations enter the proof.

## 2. Split coordinates and the potential

The split locus is parametrized by three ordered products of six linear forms, varying all the factors in all six variables. Each product has $36-5=31$ parameters after removing the obvious rescalings. Tangents are complementary products of five factors times arbitrary linear forms. At the specified centre, the binary third product has cofactor span all binary quintics by interpolation. The corresponding tangent removes all terms of binary degree at least five, where binary degree means total degree in $l,w$. At degrees zero and one the leading external cofactor spaces of the first two products remove 38 and $2\cdot12$ dimensions respectively. Indeed, reducing modulo $(l,w)$, their twelve quintic cofactors are independent, and multiplying by linear forms in $x$ gives dimension 38 (the ten rescaling relations are the only ones); see §6. These relations lift as the identical rescalings of the original products, so there is no new leading space at higher degrees. This accounts for all $31+38+24=93$ tangent dimensions, proving immersion after rescaling, hence a smooth local image by the rank theorem. A complement to its tangent can be chosen in the following pure layers, using complements to the just described leading terms:

| binary degree | 0 | 1 | 2 | 3 | 4 |
|---:|---:|---:|---:|---:|---:|
| dimension | 46 | 88 | 105 | 80 | 50 |

The condition on the last six factors that they belong to a common two-dimensional subspace cuts out a smooth 77-dimensional subgerm. In that list choose the pencil in $\operatorname{Gr}(2,6)$ and a binary sextic in it, giving $8+7=15$ parameters. Locally the ordered roots give equivalent parameters after rescalings, since the factors are distinct. Write $c$ for the 77 variables here and $a$ for the other 16 in the split germ. At the centre we can take the latter tangents among the 24 forms $w^j l^{5-j}x_i$, modulo the eight directions from moving the pencil. No assumption is made that the pencil stays cyclic when $c$ varies.

Let $p$ be the period of the holomorphic four-form against the transported primitive class, given by the residue of $\Omega/F$. Its gradient in equation coordinates cuts out the Hodge germ: the derivatives are precisely the pole-two periods on sextic numerators, generating $F^3$ by the smooth hypersurface residue theorem. The radial derivative includes $p$ itself. Use the expansion at a split point in equation increments $v$:
\[
          p(F+v)=\lambda(v^2)-\mu(v^3)+\nu(v^4)+O(v^5),              \tag{2}
\]
where the functionals are respectively poles three, four and five, with the same residue convention. All split tangents are in the kernel of the Hessian, since every plane moves algebraically there. With constant numerator $T$, meaning fixed in the parameter direction, the two rules used below are
\[
  D_D\lambda(T)=-3\mu(DT),\qquad 3\mu(F_i T)=\lambda(\partial_i T),
\]
and analogously with coefficients four in the next order. These follow by transporting tubes and by exact differentials (Griffiths reduction). Compare [PS1–PS3](iv-period-square.md).

## 3. The common normalization and upper binary degrees

The pole-three functional of one plane annihilates each of its three factors and their complementary products, by the complete-intersection residue calculation. For explicit normalization order these six polynomials in factor/cofactor pairs, calling the tuple $H_0$. For each choice of $a\ne i,b\ne j$, normalize the intersection of $L_i,M_j,L_a,M_b$ in the five base coordinates by $l=1$, writing $y=(x,1)$ there. It exists in this chart with invertible four-by-four matrix of the $x$ coefficients for general forms. Let $D$ be the determinant with rows in exactly that order restricted to the $x$ variables. Write $L_{ia}$ and $M_{jb}$ for the products omitting the indicated two indices. The functional is proportional to the sum at these 25 points of
\[
             \frac{\zeta^k T(y,\zeta^k)}{6D L_{ia}(y) M_{jb}(y)}.          \tag{3}
\]
Here and below the overall nonzero constant is **common to the planes and independent of the parameters**. Indeed the five equations obtained by omitting the last cofactor from $H_0$ have the 25 simple projective solutions just used. The affine residue sum on them, divided by the remaining cofactor $6\zeta^{-k}$, is the socle functional up to one overall sign. To see the annihilation directly, the only generator not vanishing there is that last cofactor; for its multiples use Euler–Jacobi for the five equations in the chart, or the global residue theorem on $\mathbf P^5$ (the numerator after division has degree seven, below $1+5+1+5+1-5=8$). The complete intersection of all six has socle degree twelve. On $\det\operatorname{Jac}H_0$ the value is $\pm125$ by Euler in the last row, giving five per point with the same sign. The actual period of this Jacobian is likewise common and nonzero by [Villaflor Loyola, Thm. 1](https://arxiv.org/html/1812.03964v4#Thmthm1): it evaluates the primitive square of a plane times a fixed nonzero constant. Thus one can differentiate (3) without an unknown varying multiplier. The calculation works when the first two groups move in $x,l$ near the centre. Summing (3) over the planes gives the two signed label differences in the certificate, from exchanging $i,a$ or $j,b$.

At a concurrent point with arbitrary binary third product and arbitrary nearby first two groups, $\lambda$ kills binary degree above four. Indeed each plane kills its binary linear factor and complementary quintic, which together contain every binary quintic. The corresponding bounds for $\mu,\nu$ are ten and sixteen. For the first, the partial derivatives of the square-free binary sextic form a regular pair of quintics, hence generate every binary form of degree at least nine. Express a high term with one such derivative and replace it by the corresponding full derivative minus $G_l$ or $G_w$. Full-derivative reduction lowers binary degree by six. For the other term, a first-group or second-group cofactor times any linear form is tangent to the split family, and the remaining numerator has binary degree at least five when the original degree is at least eleven. Differentiating the identically vanishing period along that factor variation gives zero. The same reasoning with $\mu$ gives the bound sixteen for $\nu$. This proof is valid along $c$, not just for the original $F$.

At the cyclic centre use (3) with $w$ exponent $j$. On binary degrees nine and ten the value of $\mu$ is given by **the same evaluations** with the extra factor $(j-5)/18$; for $\nu$ on degree sixteen use $(j-5)(j-11)/432$. Here evaluate the actual numerator on the affine chart, regardless of its degree. For $j\ge5$ the first rule follows immediately from $F_w=6w^5$ and $w^6=1$ at the nodes (zero at $j=5$). For $j<5$ use $6l^5=G_l-F_l$. In binary degree ten the $G_l$ term vanishes by the tangent derivative argument, using an external linear factor of the numerator. In degree nine this term contributes a further $-1/18$ times the evaluations: take an external factor $x_i$, replace $G(x,l)$ by $G(x,l+t x_i)$, and differentiate the remaining degree-four binary moment. In homogeneous coordinates the intersection vector of the four linear forms changes from $(x,1)$ to $(x,1-t x_i)$ under this determinant-one shear. Renormalizing to $l=1$ multiplies the degree-four binary moment by $(1-t x_i)^{-1}$: the determinant in (3) changes by the factor $1-t x_i$ and the eight external factors of the numerator cancel the degree-eight scaling of the denominator. Apply $D\lambda=-3\mu$ and the factor $1/6$. Combining with the $F_l$ derivative gives $(j-5)/18$ in both degrees. For degree sixteen use one more reduction: if $j<5$ the corresponding tangent derivative is zero since the remaining binary degree is eleven; otherwise use $F_w$. This gives the stated factor including the zeros at five and eleven.

## 4. The residual quartic and the eight extra directions

Use the pure layers of §2, denoting the bilinear form $\lambda$ on pairs of layers by $H_{ij}$. It is zero for $i+j>4$. The following full ranks are proved in §6:
\[
  \operatorname{rk}H_{04}=46,\qquad \operatorname{rk}H_{31}=80,\qquad
  \operatorname{rk}H_{22}=105.
\]
Let $K=\ker H_{04}$ in layer four (dimension four), $J=\ker H_{31}$ in layer one (dimension eight), and $V_2$ the second layer. On $V_2\oplus J$ the form
\[
             H_* = \begin{pmatrix} H_{22}&H_{2J}\\ H_{J2}&H_{JJ}\end{pmatrix}
\]
is nonsingular of rank 113. Thus the full Hessian has rank $2(46+80)+113=365$, and the extra kernel is exactly $K$. This follows by splitting the perfect pairings from layer four to zero and from layer three to the complementary part of one; neither elimination changes $H_*$ since the high partner of each pair vanishes against all later layers. These ranks persist along a neighbourhood in $c$: the upper bounds hold by the binary filtration and the common marking, and the maximal minors are open conditions. Use holomorphic frames, choosing coordinates $x,l,w$ adapted to the pencil as it moves. We use $k\in K$ for a **vector**, not a root index, in the rest of the proof.

Take full local coordinates
\[
          F_{\rm sp}(c,a)+k+v,
\]
with $v$ in the remaining 365 directions of the pure complement, varying the frames with $c$ only. By the implicit function theorem solve the $v$ gradient of $p$ uniquely, say $v=v(c,a,k)$. It is zero at $k=0$ and has order at least two in $(a,k)$, because $k$ and all split tangents are radical at $a=0$. Write $f$ for the reduced potential; its critical locus is equivalent to the original one because the coordinate transformation is nonsingular. At $k=0$ both $f$ and its first derivatives vanish. Let $T_a$ be the linear tangent representing $a$, of binary degree five. At fixed $c$ use the Taylor expansion in $k,v$ at the split point with parameter $a$. Terms of degree below four in the reduced potential vanish. In detail, $\mu(k^3)=0$, $D_a\lambda(k^2)=0$, $D_a\mu(k^3)=0$ and $D_a^2\lambda(k^2)=0$ at $a=0$ by the upper binary bounds. In the last equality the two contributions use binary degree $8+10$ for $\nu$ and at least $8+4$ for $\mu$: choose the split chart by moving the last factors linearly off the pencil, so that its second variation has at least four binary factors. The remaining mixed terms linear in $v$ in degree four, counting $v$ with weight two, are
\[
       -3\mu(k^2 v)+2D_a\lambda(k v),\qquad D_a\lambda(kv)=-3\mu(k T_a v).
\]
They vanish on layers three and four. Hence in the inverse Hessian only the layer-two and $J$ coordinates matter: in the linear solve the high-layer rows force the layer-zero and complementary layer-one unknowns to be zero. The $D_a$ term also vanishes on layer two. Put
\[
 r_2=\mu(k^2,-)|_{V_2},\quad r_J=\mu(k^2,-)|_J,\quad
 B(k,a)=D_a\lambda(k,-)|_J,
\]
\[
 S=H_{JJ}-H_{J2}H_{22}^{-1}H_{2J},\qquad
 U(k)=r_J-H_{J2}H_{22}^{-1}r_2 .
\]
The quartic term of $4f$ is therefore
\[
 \boxed{\quad f_4(a,k)=G_0(k)-(3U(k)-2B(k,a))^t S^{-1}(3U(k)-2B(k,a)),\qquad
   G_0(k)=4\nu(k^4)-9r_2^t H_{22}^{-1} r_2 .\quad}                  \tag{4}
\]
This is completion of the square with quadratic term $\lambda(v^2)$, not half that expression. In particular $G_0$ alone is **not** the Schur quartic of the slice. The eight-dimensional form $S$ cannot be discarded based on the graded top ranks.

## 5. Branches

Two open properties are certified in §6:

* $G_0$ has no nonzero critical point over $\mathbf C$.
* For **every** $k\ne0$, $B(k,-)$ surjects onto $J^*$.

The corrected slice quartic $f_4(0,k)$ is also smooth projectively; that separate test alone would give the minimum codimension by finiteness on a normal slice, but is not needed for the next conclusion.

In the critical locus of $f_4$ a nonzero $k$ would, by differentiation in $a$, force $3U-2B=0$; differentiation in $k$ then gives $dG_0=0$, impossible. Thus the tangent cone of the critical germ is supported in $k=0$ and $v=0$. Indeed the initial cubic gradients in $a,k$ are those of (4), with coefficients evaluated at the centre, and $v$ has order at least two. The whole split tangent occurs since the split germ is contained. Its dimension 93 proves the exact minimum codimension 369 and shows the split germ is a component.

For the stronger statement, let points outside the split germ tend to the centre. Then $k\ne0$. Along a subsequence normalize $k$ and $(a,k)$ separately to unit length. The estimates are uniform in $c$; dividing the gradients by $\|(a,k)\|^3$ and using (4) gives $k=o(\|a\|)$, by the same argument even if $c$ is the largest variable. The remainder of $4f$ after (4) has order at least five in $(a,k)$ and order at least two in $k$ (all Taylor monomials satisfy both inequalities). Its $a$-gradient is $O(\|k\|^2(\|a\|+\|k\|)^2)$. Divide that gradient equation by $\|k\|^2\|a\|$. With hats denoting limiting unit directions, the result is
\[
        B(\widehat k,-)^t S^{-1} B(\widehat k,\widehat a)=0,
        \quad\text{hence}\quad B(\widehat k,\widehat a)=0.
\]
Consequently the $a$-component of every tangent direction of any other reduced branch belongs to
\[
        \{a:\exists [k]\in\mathbf P(K),\ B(k,a)=0\}.
\]
This includes $a=0$; for nonzero limiting projected direction the separate normalization gives the same projective component. Tangent directions can be taken from points off the split locus, by density in the strict transform of any such branch. The incidence is a rank-eight bundle over $\mathbf P^3$ and has dimension eleven. Adding the 77 free directions gives at most 88, proving the claimed lower bound $462-88=374$. This argument concerns dimensions of the **reduced** branches. The support of the tangent cone need not determine the tangent space of the period scheme.

## 6. Exact certificate

Run [the dependency-free finite-field calculation](../experiments/ix-split-quartic.mjs) with Node. It uses $p=1000003$, $\zeta=2^{(p-1)/6}$ of order six (checked by its quadratic equation), and the recurrence $s\gets48271s\bmod2147483647$, drawing $s\bmod N$ after each update. Starting at 247, take the four external coefficients of the six $L_i$ and then the six $M_j$, then their $l$ coefficients in that order, all draws modulo 97 plus one. Starting independently at 9983 take the coefficients on the $5^3$ retained planes in lexicographic order, draws modulo 101 minus 50; omitted labels have coefficient zero. The verification uses the integer lifts of the coefficients as formal parameters, not a smoothness assertion about any particular finite-field sextic. All bounds on matrix ranks are witnessed on the rational expression domain of (3), with every denominator a unit. Thus the nonvanishings lift in characteristic zero and meet the smooth open by irreducibility. They hold for general linear forms with this fixed marking and also on a nonempty open in the joint data.

Here are the rank tests and their interpretation:

* The external evaluation matrices of the cofactors and of their linear multiples give 12 and 38. The leading-space decompositions follow as in §2. For convenience the code uses **full** monomials for layers zero and one. For layer zero the extra 38 leading directions pair to zero against layer four since they lift to split tangents. For layer one the 24 leading cofactor directions in the kernel of the layer-three rows lift to split tangents with corrections in higher layers. Thus the matrix called Big uses $105+32$ rows and has rank 113. Its 24-dimensional radical is precisely the projection of those lifted tangents onto layers one and two, with layers three and four irrelevant. The right sides used with this singular matrix vanish on that radical: the $\mu(k^2,-)$ pairing vanishes on a split tangent by differentiation of $\lambda(k^2)$ (for concurrent motions use the moving radical, and for the other motions use binary degree); the $B$ term vanishes on the cofactor lift by differentiating annihilation of a moving split tangent paired with $k$. Therefore any consistent solve gives the same contraction. The code checks consistency. Equivalently discard dependent rows and columns by a nonsingular principal minor. The top ranks are 46, 80, 105.
* For either quartic the four partial derivatives times all degree-six monomials span all 220 degree-nine monomials in four inputs. This is sufficient for the asserted projective smoothness: a common zero would annihilate all ninth powers. The code uses no fitted numerical coefficients. The common nonzero factor in (3), including $1/6$, is suppressed throughout.
* In the mixed bilinear calculation all 24 tangents $w^j l^{5-j}x_i$ are used; the eight pencil directions vanish by differentiation along the concurrent family. The output has rank eight as a map $K\otimes\mathbf C^{24}\to J^*$. A row-space basis supplies the eight coordinates. Multiply the columns of this $8\times24$ matrix of linear forms in $k$ by **all quadratic monomials** in $k$. The resulting matrix has rank $160=8\binom63$. Thus every cubic monomial times every coordinate vector is in the image module; evaluating at any nonzero $k$ proves surjectivity simultaneously for all $k$. This avoids an unjustified passage from one numerical full-rank direction to all directions.

Integer arithmetic in the script is exact: reductions occur before triple products, unreduced dot products or row accumulations use fewer than 1000 terms of absolute value at most $p^2$ (the final quartic uses at most $9\cdot137$ such units plus reduced evaluations), below $2^{53}$. Rank certificates are used only for lower bounds or open nonvanishing; the geometric relations supply the matching upper bounds. No finite sample of period points is assumed dense.

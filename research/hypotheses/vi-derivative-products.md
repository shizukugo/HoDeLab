# Derivative-product avoidance on the two invariant systems

**Internal mathematical submission — not a verified dependency.** OppositeJac. The general sign calculation audits an earlier independent argument. The order-four product calculation is a candidate pending separate checking of its incidences and exact certificates.

**Verdict.** ContactTransfer’s product-avoidance argument is correct for the selected M58 markings, including arbitrary coordinate-change contributions to an embedded derivative. I obtain the same avoidance for **$m=4$** by a different incidence calculation. For **$m=5$** it is impossible, even for invariant linear factors, and the failure integrates to actual positive-moduli marked families with a common divisor.

## 1. Audit of ContactTransfer

I independently enumerated the 226 even and 200 odd standard sextics at Fermat. The multiplication-rank distribution through 122 is exactly

$$
\begin{array}{c|rrrrrrrrrrr}
r&52&62&66&72&74&80&82&100&104&116&120\\ \hline
\#&2&8&12&8&12&12&4&6&1&24&24.
\end{array}
$$

The next rank is 124. The leading-term argument is valid in the monomial quotient: for every multiplier for which the leading product survives, that product is still the leading term after reduction. Distinct such multipliers give independent images. The projective dimension bound on the low-rank locus follows.

I also recover $132,114$ for the degree-five parity dimensions, 70 for the even quartics, and precisely the four and two killed monomials in the linear and quadratic estimates. The twelve-dimensional auxiliary space in the pure-$y$ case has leading products of ranks $139,148,158,168$; the uniform lower bound 139 is correct. The three projective parameter bounds $122,81,110$ and the separate bound 134 for a pure-$y$ linear factor suffice as stated. In the latter case the rank-$\le134$ improvement uses a projective 11-space inside $\mathbf P^{131}$, giving dimension at most 119 before adding the three choices of linear direction.

The incidence must indeed discard products vanishing in the Jacobian quotient **before** projecting to the covector bundle. With that understood, the strict dimension inequalities give a proper closed exceptional set after closure. The real-form density, submersion to the real flat space, rational selection and Baire argument all apply to this additional open condition. No claim that the particular binary witness of M58 enjoys the extra condition is needed.

The geometric implication is also correct. The relevant assertion is for an embedded derivative **of the selected marked germ**, not an arbitrary deformation of the hypersurface. For such a derivative with nonzero Kodaira–Spencer class, a reducible or nonreduced divisor factors into positive-degree sections by $\operatorname{Pic}X=\mathbf Zh$, and both lift to polynomials. Their product differs from the original representative by a multiple of $F$, which lies in $J_6$. This contradicts quotient product avoidance. An independent second derivative cannot share the resulting irreducible divisor.

The Stein conclusion follows at a general point of any dominating generically finite parameter change, where the two rank conditions survive. The fixed-cut obstruction is then as in SurfaceSliceAudit. Finally, $R_6^+R_6=R_{12}$ follows by splitting each monomial with one even sextic factor, so the extra bounded-surface exclusion is valid. The degree $216$ is the degree of the scheme-theoretic complete intersection of two independent derivatives on $X$; each reduced surface component has degree at most this number. None of these arguments excludes the full-support $IH^3$ contribution.

## 2. Why the dihedral answer differs between 4 and 5

For $m=5$, the rotation-zero part of $S_5$ has 52 monomials, 20 swap-fixed. Hence
$$
\dim S_5^{D_5}=36.
$$
For each nonzero $z$-linear form $\ell$, the image of $\ell S_5^{D_5}$ in $A$ has dimension at least 29: $\dim J_6^{D_5}=8$, and $F$ itself belongs to this latter space but is not divisible by $\ell$. Since $\dim A=54$, every 26-space $K\subset A$ meets this image nontrivially.

There is an actual stronger failure. In the affine slice
$$
F+\ell S_5^{D_5}
$$
the character Hodge locus is cut out by 28 holomorphic equations in 36 variables. Every germ component has dimension at least eight. Its intersection with the coordinate orbit has local dimension at most seven, by the tangent bound just proved. Thus there is a positive-moduli marked family of embedded rank at least two with a common divisor $\ell$. This does not force a nontrivial Stein cover; it disproves the proposed universal derivative-base argument there.

For $m=4$, the following proves the opposite conclusion. The calculation uses only small determinantal blocks except for two univariate pencils. I give the reproducible certificates because several tempting estimates obtained by just dividing the M58 counts by four would not be justified.

## 3. The $m=4$ rank estimate

Change coordinates to
$$
u=a+i b,\qquad v=a-i b,\qquad x=(a_0,a_1,b_0,b_1).
$$
Then the group is generated by the independent signs of $a,b$ and the interchange $\sigma(a,b)=(b,a)$. The character $\chi$ of M65 is negative on both signs and on $\sigma$. In particular the ordinary Fermat equation in $(a,b,z)$ is an admissible smooth witness. Its Jacobian ring is the monomial quotient by fifth powers. Put
$$
A=R_6^G,\quad C=R_6^\chi,\quad
\rho(P)=\operatorname{rank}(P:C\to R_{12}^\chi).
$$
The dimensions are $69,43,200$. We will use
$$
\dim\{[P]\in\mathbf P A:\rho(P)\le j\}<j
\quad(1\le j\le24). \tag{2}
$$

Here is a finite certificate for (2). Group monomials by their four-component weight
$$
(a_0+b_0,\ a_1+b_1,\ z_0,\ z_1)
$$
where entries denote exponents. These are torus weights, unrelated to the rotation grading of M65. In each weight take the orbit sums $m+\sigma m$ for $A$, orbit differences $n-\sigma n$ for $C$, using the lexicographically greater representative in each orbit and omitting fixed differences. For a nonzero $P$ in a single $A$-weight space, the following are lower bounds on $\rho(P)$. Permuting the first two or last two weight entries gives the omitted cases.

$$
\begin{array}{c|rrrrrrrrr}
w&1122&1131&1140&2022&2031&2040&2211&2220&3111\\
\rho\ge&39&31&23&34&27&20&29&29&31\\
w&3120&3300&4011&4020&4200&5100&6000&0033&0042\\
\rho\ge&31&17&24&24&17&21&17&22&22
\end{array}
$$

To reproduce each entry, write the symbol $P=\sum t_i(m_i+\sigma m_i)$. For each separate source weight of $C$, form the matrix whose column for $n$ is the coefficient vector of
$$
\sum_i t_i\big[(m_i n-\sigma(m_i n))-
                    (m_i\sigma n-\sigma(m_i\sigma n))\big]
$$
after truncation. For that block take the largest $d$ for which the coefficient rows of its $d$-minors span *all* degree-$d$ monomials in the $t_i$, reducing modulo 1009. Sum these $d$'s over the source weights. Each source weight has at most four columns. Full span proves the lower bound at every nonzero symbol, not just the sampled ones, and lifts by unit minors.

For the rank-$>24$ subspace take:

* $x$-degree two: the nine symbols with $z$-exponents $(1,3),(2,2),(3,1)$;
* $x$-degree four: all symbols except the orbit $a_j^4+b_j^4$ times each $z$-quadratic monomial (27 retained);
* $x$-degree six: in weight 5100 retain exponent $312000$; in 4200 retain $311100,400200$; include the index-interchanged choices, and in 3300 retain $201300,221100,310200$.

Exponents here and below are ordered $a_0,a_1,b_0,b_1,z_0,z_1$. The same minor calculation gives ranks at least 25 for the specified 5100 and 4200 subspaces, and 28 for the retained 4002-type lines. For the three retained 3300 symbols, with coefficients $U,V,W$, the independent-block bound starts at 17. In the 1302,3102 source blocks the two-minor spans are respectively
$$
\langle UW+V^2,VW,W^2\rangle,\quad
\langle U^2,UV,UW+V^2\rangle.
$$
They cannot vanish simultaneously at a projective point. This gains one for each of the three $z$-quadratic weights. The same two spans in reversed order occur in 2400 and 4200, gaining one more. The linear entry spans in 0402 and 4002 together span all the linear forms, gaining three, and the analogous 1500,5100 pair gains one. Thus the bound is 25.

This constructs a 45-space of rank at least 25. Adding the six omitted $x$-degree-four symbols gives a 51-space of rank at least 24, and adding the three $z$-only symbols gives a 54-space of rank at least 22. Every nonzero element of the full 69-space has rank at least 17. These statements hold for sums of different weights as well: degenerate by a one-parameter subgroup to a leading weight and use rank semicontinuity. The projective dimension theorem gives (2), which persists generically.

## 4. Quadratic and cubic products in $m=4$

For $e=2,3$ it is convenient to work with the *unreduced polynomial factors*, including zero products in the Jacobian quotient when making closed incidence estimates. Write
$$
\mathcal I_{e,j}=\{([P],[Q]):\ [PQ]\in A,\ \rho([PQ])\le j\},
$$
where brackets inside the conditions denote reduction in $R$. I obtain
$$
\dim\mathcal I_{2,j}<j\quad (j\ge25),
\qquad
\dim\mathcal I_{3,\infty}\le24. \tag{3}
$$
It suffices to prove these closed bounds at the Fermat witness.

### Quadratics

For fixed $P$, write $d_j(P)$ for the **affine cone dimension** of the allowed $Q$'s. To verify the first bound of (3), the following lists suffice. In each quadratic weight space of dimension $n$, a list $d_1,\ldots,d_n$ means that there are nested subspaces of dimensions $1,\ldots,n$ on which every nonzero $P$ has $d_j(P)\le d_i$, respectively. Set
$$
(b,c)=(6,7)\ (25\le j\le28),\quad
(3,4)\ (29\le j\le30),\quad (0,0)\ (j\ge31).
$$

$$
\begin{array}{c|l}
2000,0200&5,13,\max(19,26-b)\\
1100&0,13,13,\max(19,25-b)\\
1001,1010,0101,0110&4,12\\
0002,0020&29-c\\
0011&25-c
\end{array}
$$

Indeed for each integer $d\ge1$, take the sum of the indicated subspaces with bounds $<d$. The torus-leading-weight argument and upper semicontinuity of fiber dimension ensure the bound $<d$ on this sum. If its dimension is $n_d$, then the projective locus with $d_j(P)\ge d$ has dimension at most $20-n_d$. The displayed lists give $20-n_d+d-1<j$ whenever the stratum is nonempty.

Here are the computations behind the lists. Denote $s=(a_0,b_0)$, $t=(a_1,b_1)$. For a non-semi-invariant quadratic of weight 2000 or 1100, the least common multiple of all its group translates has degree at least four. This uses the absence of invariant lines in $x$, and the possible orbit lengths of lines. Hence its multiples that are invariant **as polynomials** in degree four have dimension at most one, and in degree six at most three after removing the orbit product. The latter bound uses the multiplicities of characters among $x$-quadratics, all at most three.

Split the quartic multiplier by $x$-degree. For weight 2000 the contributions in degrees $0,1,2,3$ are bounded by $0,0,3,2$: a quadratic divides at most a one-dimensional space of the pure fifth-power polars, since two independent polars have no common factor. In degree four split again by $s$-degree. The untruncated pieces of $s$-degree at most two contribute at most one (the orbit product already uses four $s$-variables). The $s$-degree-three piece contributes at most four: two invariant target dimensions and at most two kernel dimensions. The $s$-degree-four piece contributes at most three: one target dimension and two kernel dimensions by binary Gorenstein duality $R_4\to R_6$ dual to $R_2\to R_4$. Total at most 13. For weight 1100 the respective bounds are $0,0,3,0$, and the final contribution is at most $3+3+3$: the untruncated terms and the two extremes of bidegrees $(1,5),(5,1)$, each with two invariant dimensions and kernel at most one.

In each of these weight spaces the semi-invariant lines are finite. For a nontrivial character one has at most 17 quartic dimensions of that character, and at most two killed quartics. For the invariant $s_0^2+s_1^2$ there are 25 invariant quartics and a two-dimensional binary kernel, one dimension already invariant, giving 26. For the invariant bilinear $s_0t_0+s_1t_1$ there is no kernel, giving 25. For the rank-cutoff improvements subtract the indicated $b$ dimensions of high-rank multipliers: for the first invariant use $z^2$ times the two quadratics $s_0t_0+s_1t_1,\ t_0^2+t_1^2$; for the second use $z^2$ times the two pure invariant quadratics. Their products have weights of types 3102 or 2202, already bounded below by 31 or 29. For the bound 30 retain only one of the 3102-type choices.

For a mixed symbol $z_i L(s)$, the five contributions by $x$-degree are at most $1,4,0,6,1$: use divisibility of invariant quadratics and quartics by $L$, and the one-dimensional polar bound. For the pure $z$-symbols the dimensions before the cutoff are directly $29,25,29$; subtract the seven independent high-rank $x$-quartic symbols of types 13,31,22, or just the first four for the bound 30.

The first entries $5,0,4$ of the nontrivial lists are ordinary matrix ranks at the following symbols. In increasing lexicographic monomial order use coefficients $(5,7,13)$ in weight 2000, $(5,7,13,29)$ in 1100, and $(5,7)$ in 1001. Multiply the 126 quartic monomials and project to $R_6/A$, obtaining kernel dimensions $5,0,4$ modulo 1009. The projection simply retains odd-parity monomials and takes orbit differences on even-even monomials, omitting fixed orbits and truncated terms. The intermediate subspaces can be chosen through those lines and avoiding the finite semi-invariant points.

### Cubics

I give more detail here because the dimension 110 of the unrestricted parameter count is misleading.

First consider two cubics $A,H$ in the four $x$-variables alone with $AH$ invariant modulo fifth powers. Their projective-pair locus has dimension at most 16, and for fixed nonzero $A$ the affine $H$-space has dimension at most nine.

For the latter, degenerate $A$ to a single $(s,t)$-weight. In weight 12, the pure-$t$ cubic multiplier has at most four dimensions; all other products are untruncated and contribute at most three by the orbit-product observation (there is no semi-invariant odd $x$-degree polynomial). In weight 30 the multiplier bounds by increasing $s$-degree are $0,1,4,4$, using the two-dimensional target at $s$-degree five and at most two kernel dimensions there.

For the dimension bound, in weight 12 choose the three coefficient rows
$$
(1,4,2,5,7,9),\quad(2,7,11,3,6,1),\quad(3,1,4,1,5,9),
$$
and in weight 30 the two rows $(1,2,3,4),(2,3,5,9)$, always in increasing lexicographic order. The projected multiplication matrices, for multiplier weights $12,21,30,03$, have uniform rank bounds respectively
$$
(6,6,4,4),\qquad(6,5,2,4).
$$
The coefficient ranks of the corresponding maximal-size test minors, modulo 1009, are $(28,28,15,15)$ and $(7,6,3,5)$, the full spaces of homogeneous polynomials of the respective degrees in three or two row coordinates. These are particularly small certificates: one can evaluate the minors on the affine simplex of nonnegative integer coordinates with sum at most their degree, the first homogeneous coordinate being one. Interchanging indices gives a six-space with kernel zero, a ten-space with kernel at most three after adding the two binary slices, and the full twelve-space of weights 12 and 21 has kernel at most seven. The preceding fiber dimension argument in $\mathbf P^{19}$ now gives the claimed dimension at most 16.

Return to all six variables. Either cubic projection has affine fiber dimension at most 14. This follows by degenerating the first cubic to a single weight: for a pure $x$-cubic the preceding nine plus at most $2+3$ from lower $x$-degrees suffice; for a pure $z$-cubic the direct monomial count is at most 14. For a symbol $L(x)z_i z_j$ the bound is $3+3+1$, and for $Q(x)z_i$ it is $1+6+4$, by the same untruncated invariant products and polar bounds.

Consequently if the full incidence had dimension at least 25 it would still have dimension at least 17 after setting the pure $z$-cubic part of **each factor** to zero. Both intersections are forced by the projection dimension bound, each costing at most four. Write the remaining factors as
$$
A+B+C,\qquad H+J+D,
$$
where $A,H$ are pure $x$-cubics, $B,J$ have $x$-degree two, $C,D$ have $x$-degree one. Their coefficients in $z$ have complementary degrees. The conditions are
$$
CD\text{ invariant},\quad BD+CJ=0,\quad
AD+CH+BJ\text{ invariant},\quad
AJ+BH\in J_5(x)\otimes S_1(z),\quad
AH\text{ invariant modulo }J_6(x).
$$
The first three are untruncated polynomial identities. The following bounds are affine, with two subtracted at the end for the independent projectivizations.

* If $C=D=0$ and $B,J\ne0$, first suppose their generic values in $z$ are coprime. If they are semi-invariant, $B,J$ have at most twelve parameters. At one $z$ the kernel of $(A,H)\mapsto AJ+BH$ has dimension four, and at most two independent pure quintic polars lie in the ideal of $B,J$: their intersection is a curve in $\mathbf P^3$, and the fifth-power map is finite. Thus $A,H$ contribute at most six. If the quadratics are not semi-invariant, their projective pair is determined by the first quadratic and has dimension at most five. Indeed an irreducible quadratic has orbit two and belongs to an eigenspace of an index-two subgroup of dimension at most six; for a product of lines either both orbits have size two or they are in one orbit of size four, giving an even smaller bound. If the rays vary, evaluation at two general $z$'s therefore costs at most fourteen affine parameters and the two polar values determine $A,H$ with at most four parameters: the two coprime ratios differ, so the joint kernel is zero. For constant rays the parameters are at most nine plus six.
* If $B,J$ share a linear factor generically, its orbit must have size two and the invariant product is the square of its orbit product, so the quadratics are proportional. More generally in the proportional case the quadratic is semi-invariant. If their ratio varies, they are scalar linear forms times one fixed quadratic and both $A,H$ must multiply it into the polar space, giving at most one dimension each. If $J=\kappa B$, $H+\kappa A$ has at most one dimension and $B,\kappa$ at most seven. The remaining quadratic condition on $A$ has dimension at most eight: its leading homogeneous condition is $A^2$ invariant modulo $J_6(x)$, avoided by the twelve-space of weights 12 and 21, since the leading square is untruncated and no pure odd cubic is semi-invariant.
* If just one of $B,J$ is zero, the corresponding pure cubic must divide a quintic polar, giving at most four affine choices, the other quadratic at most two and the other pure cubic at most nine. If both are zero use the pure cubic bound.
* If exactly one of $C,D$ is zero, say $C=0$, then $B=0$. From $AD$ invariant one has $D=L(x)g(z)$, and $A,L,g$ cost at most seven parameters by the degree-two or degree-four line-orbit possibilities. The allowed linear forms for a given $A$ span at most one dimension, since the ratio of two independent ones could not be invariant. The remaining $J$ costs at most two. Here $A$ has a linear factor $L'$ and is either a product of three orbit lines or a complementary line times a semi-invariant quadratic. The uniform pure cubic bound of nine would give 16 after projectivizing, as required.
* If $C,D\ne0$, factor their invariant quadratic over $\mathbf C(z)$. It has rank two and necessarily
  $$
C=c(z)U_p,\quad D=g(z)V_p,\qquad
  U_p=p_0u_0+p_1u_1,\quad V_p=p_0v_0+p_1v_1,
$$
  where the relatively prime $p_i$ have degree $r=0,1,2$ and $c,g$ have degree $2-r$. This costs seven affine parameters including the scalar choices. Then $B=U_p L,\ J=V_p L'$ with $gL+cL'=0$ and $L,L'$ linear in $x$ of $z$-degree $1-r$. If $c,g$ are independent and $r=0$, the auxiliary linear forms cost at most four and for fixed such data the differences of solutions for $A,H$ give $V_p\Delta A,U_p\Delta H$ invariant separately, at most six dimensions. For $r=1$ with independent $c,g$, the auxiliary forms vanish and evaluation at their distinct roots gives the same bound.
* If $g=\kappa c$ and $r\ge1$, then $L=0$: for $r=1$ evaluate at the root of $c$, where invariance would require $L^2$ invariant, impossible for a nonzero $x$-linear form. For two independent values of $p$, the first invariant quartic condition allows nine dimensions of invariant quartics in $(U_p,V_p)$ (of the eleven, two survive on the complementary binary plane). Its homogeneous kernel is parameterized by a quadratic $T$; the second value forces $(V_{p'}U_p-U_{p'}V_p)T$ invariant, leaving at most one dimension, since the factor is a nonzero multiple of the determinant character. Total at most $7+10$.
* Finally $r=0,\ g=\kappa c$ costs five parameters. Unless $c$ is a square, its two roots force $L=0$. The invariant quartic condition then gives nine dimensions plus the quadratic parameter $T$ above; the highest part of the $AH$ condition forces $U_pV_pT^2$ invariant modulo fifth powers. This last cone has dimension at most four: degenerate $U_pV_p$ to $a_0^2+b_0^2$. For $T$ of $t$-degree two, or of bidegree $(1,1)$, its square must be invariant without truncation, so the allowed $T$'s are a finite union of lines in the respective spaces of dimensions three and four. In pure $s$-degree two the condition is nontrivial, so dimension at most two. Taking complementary weight slices gives the bound four on the full cone. Thus the total is at most $5+9+4=18$. If $c$ is a square and $L\ne0$, then $L$ is its linear root factor times a linear $R(x)$. The initial parameters including $R$ cost eight. The quintic condition gives $R(U_pH-\kappa V_p A)$ in the polar space, at most one dimension. Together with the invariant quartic (nine dimensions), these data determine $A,H$. Again at most 18.

In all cases the projective bound is 16, contradicting the required 17. This proves the cubic assertion in (3).

## 5. Linear factors in $m=4$

For a linear form $\ell$, put $T_\ell=A\cap\ell R_5$. Restrict invariant sextics and Jacobian sextics to its hyperplane. Averaging a Jacobian lift over the line stabilizer $H$, one has
$$
\dim T_\ell\le
\dim\ker(S_6^G|_{\ell=0})
+\dim\big(\operatorname{im}(S_6^G|_{\ell=0})\cap
\operatorname{im}(J_6^H|_{\ell=0})\big)-8.
$$
This is just linear algebra, prior to dividing out the eight invariant Jacobian directions.

For mixed $\ell=z+L(x)$ of orbit eight the first term is zero. The Jacobian restriction has dimension at most 30. On the further linear space $z=L(x)=0$ the invariants are even in the surviving $z$-coordinate $w$, but the odd parts of the Jacobian restrictions have rank at least six uniformly for general $F$. At Fermat take three independent $w x_i^5$ and three independent $w^5 x_j$ after restriction; the two hyperplane choices range over a projective parameter space. Hence $\dim T_\ell\le16$, giving projective product dimension at most 20.

For a mixed orbit of four the stabilizer is a reflection. Its Jacobian centralizer has dimension 20 and at least four directions vanish on the hyperplane. The orbit-product kernel has dimension at most six, giving $\dim T_\ell\le14$. The same count applies to pure $x$-lines of orbit four using the central involution. For pure $x$-lines of orbit two stabilized by reflections, the centralizer has dimension twelve and at least two directions vanish on the hyperplane. The orbit quadratic has nontrivial character, hence at most 17 complementary quartics. This gives $\dim T_\ell\le19$; these lines vary in a one-dimensional family.

The two remaining types are the fixed $z$-pencil and the rotation-eigenline pencils. Here a direct uniform rank certificate is simpler. For the former require the matrix
$$
(b,c)\longmapsto \lambda((z_0+t z_1)bc),\qquad
b\in S_5^G,\ c\in S_6^\chi,
$$
to have rank 38 everywhere on the parameter line. For the latter require rank 66 for
$$
(b,c)\longmapsto\lambda((u_0+t u_1)bc),\qquad
b\in S_5^{r=-i},\ c\in S_6^{r=1}.
$$
The respective column spaces have dimensions 40 and 68 before removing the two Jacobian quintics. Averaging the original factorization over the full group or over the rotation shows these tests suffice. The $v$-pencil follows by interchange.

Here is my exact certificate. Work modulo 1009 with $i=469$. List monomials in increasing lexicographic exponent order, with the greater representative under $\sigma$. Use the M65 xorshift32 rule with seed 1. For the 77 invariant sextic orbit sums use one successive residue per orbit, counting fixed monomials just once. In degree twelve take the 722 odd-odd nonfixed representatives and impose vanishing of $\lambda$ on every degree-seven monomial times a partial of this sextic, using $\lambda(\sigma m)=-\lambda(m)$ and zero outside the character. The row rank is 522. Assign subsequent random residues to **free columns in increasing order**, solving for the pivot columns by back substitution.

For the first pencil use invariant orbit sums as columns and test against the single odd-odd representatives as rows (the orbit-difference test differs by scalar 2). Take the first 38 columns and respectively the first 38 rows and last 38 rows in reverse order. The determinant polynomials have constant and leading coefficients $(897,34)$, $(117,119)$; their Euclidean gcd is constant (last nonzero unnormalized remainder 776).

For the second pencil use the 68 representatives with odd total $x$-degree, columns
$$
m+i(-1)^{\deg_a m}\sigma m.
$$
Rows are first the 47 odd-odd differences and then the 77 even-even sums, counting fixed monomials once. Use columns $0,\ldots,65$, and respective zero-based rows $0,\ldots,42;47,\ldots,69$ and $123,\ldots,83;46,\ldots,22$ (both latter ranges descending). The determinant endpoint coefficients are $(752,485)$, $(263,313)$, with last nonzero remainder 23. These computations can be reproduced by determinant evaluation at $0,\ldots,d$ and interpolation for $d=38,66$. Nonzero leading coefficients check infinity.

The degree-twelve rank 522 is the generic maximum by M65’s dimension 200 and the dense smooth locus. Consequently the pivot basis lifts locally, the functional can be continued by those same free coordinates, and the nonvanishing resultants of the two pairs of maximal minors give nonempty characteristic-zero opens. This does not require lifting a rational Hodge vector from the finite field.

## 6. Conclusion

For $m=4$, (2), (3) and the nonexceptional linear bounds imply that in every rank stratum of the remaining nonzero products the projective dimension is strictly smaller than $\rho$. Incidence with $\lambda$ therefore excludes them on a dense open; intersect with the two pencil opens and the M65 simultaneous-minor open. All are conditions on the same irreducible covector bundle. M65’s real-form, submersion, rational selection and Baire argument then supplies actual rational rank-one markings with all its stated exclusions **and** no decomposable nonzero element in $K$.

Thus the full nonzero-Kodaira–Spencer derivative irreducibility statement, including coordinate contributions and the resulting universal rank-two Stein obstruction, extends to these **algebraically represented** $m=4$ markings. The $m=5$ construction supplies a contrasting actual family where even the common-linear-divisor obstruction cannot be removed by generic selection.

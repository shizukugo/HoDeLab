# Referee report: the oriented genus-three construction, its Hodge lines and the small-genus obstruction

All assertions below concern complex algebraic families on nonempty smooth opens, with smooth projective models for the total surfaces. In the original construction take $t\ne 0,\infty,t_*$ general, $t_*=-108/3125$, $P=z^2(z-1)^3$, $s=t/P$. Write $\chi_f$ for the quadratic character of $\sqrt f$. I use the upper extension with residues in $(-1,0]$.

**Verdict.** The two signs in the incidence and the residual sign on the $z$-line, the six Hodge-line calculations, the signed row I identification, the isogeny obstruction in genus three, and the conclusion of §8 are correct. One step in §8 needs rephrasing: an individual self-dual extension need not descend, and its sum of costs over the original base cannot simply be read off upstairs with a fixed label. **Average over all eight labels upstairs before dividing by the degree.** The corrected inequality below proves the desired result. There is also a strengthening: for a curve family of genus at most five **defined on the original line**, even a copy of $U$ acquired only after finite base extension is impossible when the original surface has $p_g=1$.

There is a small positive alternative with a strict limitation. The degree-seven oriented pullback $s=\lambda/[z^3(z-1)^4]$ gives a smooth $(2,3)$ K3 with explicit algebraic cubic action on its transcendental part. The latter has rank **18**, not 21, at very general $\lambda$; indeed there is no ample square-two class there. I give equations and proofs at the end, together with a short exhaustion showing why the other small signed pullbacks of this seed do not repair the rank deficit. None of this proves the desired algebraic correspondence on a Picard-one double plane.

## 1. Seed, periods and actual top lines

Take the smooth model of $y^{14}=x^3(x-1)/(s(x-s))$, with the involutions of the submitted report. The branch valuations are $3,1,-1,-3$ at $0,1,s,\infty$, so the genus is 13. The substitution $x\mapsto s/x$ inverts the right-hand side. At $x^2=s$ it equals $-1$; $y^2=\zeta_{14}$ works and $y^2=-\zeta_{14}$ does not. Thus $\tau$ has four fixed points and $\sigma\tau$ none. The genus-six quotient $D=X/\tau$ has exactly two fixed points for $\sigma$, from the two pairs of totally ramified points, and $C=D/\sigma$ has genus three.

For $1\le j\le13$, $c=j/14$, $e=\lfloor3c\rfloor$, the orders of $\eta_j=x^e dx/((x-s)y^j)$ are
\[
 13-[3j]_{14},\quad 13-j,\quad j-1,\quad [3j]_{14}-1.
\]
Here $[\ ]_{14}$ denotes least nonnegative residue. These nonzero forms exhaust the holomorphic space by their different deck characters. For $1\le j\le6$ the projection $\eta_j\mapsto\eta_j+\tau^*\eta_j$ is an isomorphism onto the invariant line of the opposite pair, with inverse the $j$-projection. Both are flat maps of Hodge systems; there is no local loss from adding the two forms. Dimension accounts for the disappearance of $j=7$. The odd three pairs give $V=H^1(D)^-$, and the even three give $H^1(C)$. The real cyclotomic sums act by self-adjoint quotient correspondences and give $E=\mathbf Q(\zeta_7)^+$ on either block.

Substituting $x=su$ gives a period proportional to
\[
 s^{e-c}\,{}_2F_1(c,1+e-3c;1+e-2c;s).
\]
The two numerator parameters and their differences from the denominator are nonintegral, so continuation spans the two-dimensional solution space ([Beukers–Heckman, §3](https://doi.org/10.1007/BF01393900)). At zero and infinity the exponents including the prefactor are $(e-c,c)$ and $(2c-e,1-2c)$; at 1 the repeated zero has a genuine logarithm. Otherwise the irreducible rank two would factor through a cyclic group. Each factor has dense $\mathrm{SL}_2$ monodromy: conjugate the unipotent to one with a different invariant line, and take the two one-parameter closures. In particular no finite pullback and finite sign introduces invariants or coinvariants.

To compute the **line**, not just the flat eigenvalues, take the extending unipotent chart and the full vector of periods of the section. At the finite-order endpoints the two exponents are distinct modulo integers for $1\le j\le6$, with nonzero initial coefficients in a Frobenius basis. Since the period map onto solutions is full, the order of this vector is the smaller exponent times the chart degree. At 1 the analytic solution has nonzero constant term; cancelling the logarithm in the second period leaves order zero. There are no other zeros of the section as a vector of the Hodge line. If its order is $m$ in $s_{\rm loc}=q^r$, the normalized frame $q^{-m}\eta$ transforms by the fraction $[-m]_r/r$ under pullback by the positive deck generator. This explains the **minus** sign. The parabolic degree is the sum of the chart orders divided by their indices. My computation, all entries in units $1/14$, is

| $j$ | order at 0 | order at $\infty$ | upper character $x$ at 0 | upper character $y$ at $\infty$ | $\delta$ |
|---:|---:|---:|---:|---:|---:|
|1|−1|2|1|12|1|
|3|−3|6|3|8|3|
|5|5|−4|9|4|1|
|2|−2|4|2|10|2|
|4|−4|6|4|8|2|
|6|6|−2|8|2|4|

For clarity, in a chart with upper character $a/r$ the upper frame is $q^{-a}$ times the unipotent eigenframe. Thus one **adds** the fractions to the parabolic degree; a sign adds $1/2$ modulo 1 at its branch points. This agrees with IX.38 §2. For a curve fibration on a smooth projective surface, $f_*\omega_{S/B}=F^1_{\rm up}$: apply [Fujino–Fujisawa, Theorem 1.1(iv) and §2.14](https://arxiv.org/pdf/2304.00672#page=2) with empty boundary in the total space, $d=1,i=0$, and dualize the lower quotient by the weight-one pairing. Their lower residues are $[0,1)$, dual to exactly the upper interval used here. The extension and the Hodge filtration respect direct summands. Consequently a positive-degree line of upper degree $d$ contributes $h^0(K_B\otimes L)=d+g(B)-1$; for any degree on $\mathbf P^1$ this is $\max(0,d-1)$. This also follows for the parabolic summand alone by the top middle-extension complex in IX.38 §2.

## 2. The orientation character and the integral incidence

Write $q'=\zeta_7^5y$, $w=(q')^2$, $r=x/w^2$, $r'=s/r$. Coherent roots give $\tau(q')=-1/q'$, not $+1/q'$. On $C$ use $h=(rw+r')/(1+w)$ and $m=r+r'$. On the $w$-curve the orders at $x=0$ of $(x,w,r)$ are $(7,3,1)$, and at $x=1$ the orders of $(w,r)$ are $(1,-2)$. These give simple poles of $h$ at both branch images. At $w=-1$ the equation for $x$ is $(x^2-s)(x^2-x+s)=0$. For generic $s$ all roots are simple; the first pair cancels in the numerator, the second pair gives one more simple pole modulo $\tau$. This accounts for all poles by the involution, proving the unramified degree-three fibre at infinity with both branch images in it.

Here is an algebra check of the elimination. With $a=r,b=r'$, $K=h-a,T=b-h$, one has $w=T/K$. Multiplying $r^4w^2-r^3-srw^3+s^2w$ by $K^3$ gives
\[
 a^2(a-b)\big((m-h)^3+s(3h-2m)-(s-hm)(s+h^2-hm)\big).
\]
Recovering $a,b$ from $m$ and then $w,x$ recovers the point modulo $\tau$. Moreover $(h-r)q'$ is $\tau$-invariant, with square $-d$, $d=(h-r)(h-r')=s+h^2-hm$. For the three roots the norm is
\[
 \prod_i d_i=h^3p_h((s+h^2)/h)=s(s-h^2)^2.
\]
The parity torsor therefore has square class **$s$**, even over $\mathbf C(s)(h)$, since $-1$ is a constant square. Permutations of the three roots do not introduce the sign of the cubic discriminant: the product of the lifts is symmetric. On the central $\chi_s$-twist of $D$ take $\lambda_i=(h-r_i)q_i'/(i\sqrt{s})$, i.e. $\lambda_i^2=d_i/s$, and orient by $\lambda_1\lambda_2\lambda_3=1-h^2/s$.

Over a finite value of $h$, each cycle of the cubic inertia lifts with zero total sign on that cycle because the double cover is unramified there. The signed permutation is conjugate to an ordinary permutation; if the conjugator is odd multiply by the central change of all three signs. On the four oriented triples a transposition or 3-cycle has the same ramification contribution as on the cubic. At infinity the two sign changes give a double transposition. Its conjugates under the transitive cubic group generate the full even-change group, transitive on the four triples. Riemann–Hurwitz gives $10+2=12$ total ramification and genus three.

For $B=\sum\lambda_i$ the four conjugates are distinct: equality of two would force two $d_i$ equal. Expanding the three elementary symmetric functions of the squares gives $3-h^3/s$, $3-2h^2/s-h^5/s^2$, $(1-h^2/s)^2$. The four sums have equation
\[
 (B-3)(B+1)^3+8h^2(B+1)/s+2h^3(B^2-3)/s+h^5(h+4)/s^2=0.
\]
Setting $u=(B+1)/h$, $v=u^2+h/s$, dividing by $h^3$ and using $h=s(v-u^2)$ gives precisely
\[
 Y_s:\quad 4(v-u^2)^2+s(v-u^2)v^2-4uv+(8u-4)/s=0.
\]
This is birational. The irreducible component carrying the function field must already have degree at least four by its genus, so the plane quartic is integral and smooth, in particular nonhyperelliptic.

The triple-to-lifts correspondence $I$ lands in the anti part since its push to the cubic factors through $\mathbf P^1_h$. The intersection matrix of triples with themselves is $2\mathrm{Id}+\mathbf 1$ (three common lifts on the diagonal, one off it), so ${}^t I I=2$ on $H^1$. There is no rational-only ambiguity here. Cut $C$ along a simple arc from the two branch points representing the Poincaré dual relative mod-two class of the covering character: smooth a representative and band-join its circle components to the arc. Off the cut one has two copies of a three-handle surface. Their lifted handles give twelve classes with unimodular intersection matrix, hence a basis of the full genus-six homology. Differences of the matching handles span the saturated anti lattice and have twice a unimodular alternating matrix. By Poincaré duality and determinants $I$ is onto this lattice with half cup. Thus the Prym of $D/C$ has $H^1=V$ and restricted polarization twice principal; the Jacobian just constructed is the Prym of the **twisted** double cover and has $H^1(Y_s)=V\chi_s$.

## 3. Integral rigidity and the downstairs obstruction

Let $A,C_1,B^{-1}$ be the three local operators of $V$, $B=AC_1$. In the $E$-basis $v,Av$ from the transvection line they are determined by
\[
 A=\begin{pmatrix}0&-1\\1&\alpha\end{pmatrix},\qquad
 C_1=\begin{pmatrix}1&-d\\0&1\end{pmatrix},\qquad
 B=\begin{pmatrix}0&-1\\1&\alpha-d\end{pmatrix}.
\]
Here $\alpha=\operatorname{tr}A$, and $d=\operatorname{tr}A-\operatorname{tr}B$ has values $1+\zeta_7^{2j}+\zeta_7^{-2j}$ for odd $j=1,3,5$: use $\zeta_{14}^j=-\zeta_7^{4j}$ and sum the three opposite pairs modulo 7. Its polynomial is $d^3-2d^2-d+1=0$; $d$ is a unit and $O=\mathcal O_E=\mathbf Z[d]$.

For any full invariant lattice $L$, $J=\{b\in E:bv\in L\}$ is stable by $d$ via $(1-C_1)A$, hence is a fractional ideal. Applying $1-C_1$ to $(x,y)$ and to $A(x,y)$ gives $dy$ and $d(x+\alpha y)$ on the $v$-line, so $L=Jv+JAv$. Scalar signs do not change this test. The two transvections $C_1,AC_1A^{-1}$ have different fixed lines and the product of their nilpotents has trace $-d^2$. The three conjugates of $d^2$ are distinct. Common powers lying in any finite-index subgroup leave the same irreducibility and inequivalence tests intact. The rational flat commutant is $E$ on every such subgroup and the rational representation stays irreducible (the three irreducible complex factors are Galois-transitive).

On the $z$-line the claimed surjectivity to the punctured $s$-line is valid. The extra simple branch value $t/t_*$ has a transposition on the sheets, since $P'=z(z-1)^2(5z-2)$. Before refilling it the subgroup has index five; if the image still had index five afterwards, the normal closure of this meridian would be in the subgroup and thus in its core, contradicting that action. Further shrinking opens does not decrease the image.

There is a useful stronger test for small covers. The **projective** image is generated by the images of $A,B$, both of order 7 ($A^7=-1$, $B^7=1$). A subgroup of index $m<7$ must be the whole projective image, by the coset action in $S_m$. A connected base change of degree below seven, branched or not, therefore retains the whole projective image on either of the original lines. The same lattice calculation still applies, as the missing scalars are just signs.

All invariant alternating pairings are $\operatorname{Tr}_{E/\mathbf Q}(a\det)$, by the commutant. Self-duality on $J^2$ (two coordinates) means $(a)J^2\mathfrak D_E=O$ as an ideal identity. The Minkowski bound is $42/27<2$; the signatures of $-1,2\cos(2\pi/7),2\cos(4\pi/7)$ generate all eight signs, so every totally positive unit is a square. After identifying the two fractional ideals by a generator, the ratio of positive polarizations is just such a unit, positive at each embedding by the Hodge metric. This proves uniqueness up to integral polarized Hodge isometry, without imposing a polarization on the initial rational isomorphism. [Deligne, Hodge II (4.4.3)](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.4-homomorphisms-of-abelian-schemes.html#ii-4.4.3), dualized for $H^1$, gives the polarized abelian-scheme identification.

The unique ppav is the $[-1]$-twist of $JY$ by $\chi_s$ for $V$, and by $\chi_{s z(z-1)}=\chi_{tz}$ for $U$. These characters are nontrivial. Over the algebraic closure of the function field a polarized Jacobian isomorphism comes from a curve isomorphism times a sign ([Milne, III, Theorem 12.1](https://www.jmilne.org/math/CourseNotes/AV.pdf#page=126)). The sign is unique: $-1$ cannot be induced by a curve automorphism, since it is projectively trivial on the canonical embedding. Conjugating the isomorphism by an element changing the square root changes this sign, whereas conjugating a curve map still gives a curve map. This is the contradiction. In particular on **any cover of degree below seven**, existence of a genus-three Jacobian realizing the pulled-back rational VHS is equivalent to killing the indicated character. The degree-two choice for $U$ is uniquely the cover $z=t/a_0^2$ up to base isomorphism.

## 4. Surface signs and the row I identification

The upper degrees of the three blocks over $\mathbf P^1_z$ are as follows; the triples of residues are at $z=0,1,\infty$, in units $1/14$.

| block | $j$ | residues | parabolic numerator | upper degree |
|---|---:|---:|---:|---:|
| $U$ |1|3,1,5|5|1|
| |3|9,3,1|15|2|
| |5|1,5,3|5|1|
| $V\chi_s$ |1|10,1,12|5|2|
| |3|2,3,8|15|2|
| |5|8,5,10|5|2|
| $H^1(C_s)$ |2|6,2,10|10|2|
| |4|2,10,6|10|2|
| |6|4,6,12|20|3|

For $U$ the formula is $([2y+7],[3y+7],[5x])$; for $V\chi_s$ it is $([2(y+7)],[3(y+7)],[5(x+7)])$. Over $s=1$ all five fractions are zero. Every endpoint contributes codimension two, and each of the five simple transvections contributes one. Thus each parabolic rank over $E$ is $6+5-4=7$. The compact/ordinary Leray comparison for a resolved pencil identifies these groups modulo algebraic fibre, multisection and component terms; there is no invariant coefficient contribution to irregularity. For the double cover the finite pushforward on the smooth open is the sum of the two signs, extending by stalk invariants. Since $\chi_{t/z}=\chi_{tz}$ and $\chi_s\chi_{tz}=\chi_{z(z-1)}$, the anti coefficient on the **moving** base is exactly $U$. Dropping the $t$ from the cover introduces an unwanted $\chi_t$. One gets $p_g=3$ downstairs for $Y$, $4$ after the cover, and $5$ for the direct signed genus-six construction. Each has $q=0$; in the latter two cases the one anti form is at $j=3$.

For the $t$-monodromy put $R_{m,\epsilon}=\{\lambda:\lambda^m=\epsilon\}$. At zero the two removed power discs over $z=0,1$ give $R_{2,-1},R_{3,-1}$: holding $s$ fixed, a whole circuit of the sheets returns with the sign at that centre. The remainder is an annulus punctured at infinity, giving $[A]$ in minus Euler. At infinity in $t$, remove only the disc at $z=\infty$; the rest gives $[B^{-1}]$ and the tail $R_{5,1}$. All centre stalks vanish. On each moving tail the smooth cells off 1 give two regular terms in minus Euler and the transvection stalk subtracts one. These counts are valid because there is no global $H^0$ or $H^2$. At $t_*$ the two meridians on the collision disc are the same transvection in a common local marking. The compact Euler characteristic for the two-space with the two invariant stalks is zero, $H_c^0=0$, $\dim H_c^2=1$ by coinvariants, so $\dim H_c^1=1$. Off the disc the family extends across the collision. Hence the rank of monodromy minus identity is at most one. Disjoint endpoint spectra force equality, and determinants give a reflection.

At $j=3$ this gives the zero pairs $\pm3/14,\pm1/4,\pm1/6$ and $1/2$, and at infinity the fifth roots and $\pm3/7$. The eigenvalues of $\rho^{10}+\rho^{-10}$ label $j=3,1,5$ by $1,2,3$ respectively. These are the signed triple of IX.32b §1 at $t/t_*$, not the unshifted row. The cyclic rank-one-image construction works over $E$, so the identification is rational. The active embedding was determined by periods of the actual forms, not inferred from a choice of real model. IX.26a and IX.26b §1 now apply to give the very general simplicity and commutant claimed in §4.

Another sharp bound: any nontrivial base change of $U$ **without changing the coefficient character** costs at least four holomorphic two-forms in that summand. For degree two the first and third upper degrees double to 2; the middle becomes $4-[\text{ramified at }0]$ since only the fraction $9/14$ crosses an integer upon doubling. The minimum on a rational base is four, attained by the sign-killing cover. For degree $m\ge3$ just the parabolic degrees force upper degrees at least $(2,4,2)$; positive base genus only increases the answer. Even allowing a new quadratic twist on a degree $m\ge2$ base change cannot restore a single form, since the middle parabolic degree is $15m/14>2$.

## 5. Refereeing §8: discriminant and eight compulsory degenerations

Suppose a connected genus-$g$ curve family over the original open has a rational VHS summand $U$. Saturate it to $L$ in the unimodular integral $H^1$ and put $M=L^\perp$. The discriminants are equivariantly anti-isometric by primitive gluing. In the notation above set $\mathfrak a=(a)J^2\mathfrak D_E$. Then $L^*/L=((\mathfrak a^{-1}J)/J)^{\oplus2}$, locally two copies of $O/\mathfrak a$ with the given matrices reduced there. If $g>3$ the discriminant cannot be trivial: an integral orthogonal Hodge splitting would split each smooth Jacobian as a product of ppav's, contradicting irreducibility of its theta divisor.

For $g=4,5$, $\operatorname{rank}M\le4$. An inert divisor requires six generators; at a split divisor $p\equiv\pm1\pmod7$, $p\ge13$, the residual action of $A^5$ at $z=\infty$ has primitive order-14 roots, impossible for a quasi-unipotent rational matrix of rank at most four. Indeed all its rational cyclotomic factors have $\varphi(n)\le4$, hence $n\in\{1,2,3,4,5,6,8,10,12\}$. Reduction cannot create order 14. Here the residual quotient is a quotient of $M^*/pM^*$.

At $\pi\mid7$, the generator bound gives $2\min(v_\pi\mathfrak a,3)\le4$. For exponent two let $T=A^5$. The scalar $2+\operatorname{tr}T$ is a conjugate of $2-\zeta_7-\zeta_7^{-1}$, hence has valuation one. Since $A$ is companion, $T+1\ne0\bmod\pi$. Therefore
\[
 (T+1)^2=(2+\operatorname{tr}T)T,\qquad (T+1)^3\ne0,\quad (T+1)^4=0\pmod{\pi^2}.
\]
The discriminant killed by 7 would have a size-four block. But the rational orders listed above are prime to 7; their distinct cyclotomic factors remain coprime and separable modulo 7. The curve monodromy theorem bounds the exponent of each factor in the minimal polynomial by two, a bound inherited by the residual quotient. Thus $\mathfrak a=(\pi)$.

In the companion matrices $A,B$ have traces $-2,2$ modulo $\pi$, and $d$ is a unit. The operators at $0,1,\infty$ are conjugates of $-B^{-2},-B^{-3},A^5$, all nontrivial negative unipotent blocks modulo $\pi$; the five points over 1 have nontrivial positive blocks. By the coprime reduction argument each block forces a **characteristic-zero size-two block of that very sign on $M$**. It is not enough just to know that the mod-seven representation has an eigenvector.

Let $\Delta$ be the parabolic degree of $\det F^1M$. It is nonnegative by semistable reduction and nefness (or the Hodge curvature formula). If $p_g=1$, the complement has no top forms. Riemann–Roch gives $\deg F^1_{\rm up}M\le g-3$, even with fixed classes. In the limiting mixed Hodge structure each size-two sign block supplies one line of that sign in $F^1$: its upper weight-two graded piece has type $(1,1)$, the lower one $(0,0)$. Any remaining nonreal pair contributes one of its two characters on the weight-one part. Thus the three negative blocks cost $3/2$ in upper fractions. This already excludes $g=4$. For $g=5$ each residual pair has rational reciprocal polynomial of degree two; if not both $+1$ it costs at least $1/6$. Let $k$ count this event at the five positive points. Then $\Delta\le 1/2-k/6$. Extra punctures cannot weaken the bound.

## 6. The genus-five degree inequality, with descent corrected

Now $M$ has polarization type $(1,7)$. Its eight self-dual extensions $M_\ell$ correspond to the lines of $M^*/M=\mathbf F_7^2$. Take a common finite cover $b:B'\to\mathbf P^1$ on which these lattices are fixed and all needed semistable models exist. Each gives a ppav surface by integral weight-one theory. After further finite extension it is either the product of elliptics or a genus-two Jacobian: an irreducible geometric theta divisor has arithmetic genus two by adjunction and must be smooth, since geometric genus at most one would make it a point or smooth elliptic translate. Its inclusion identifies the Jacobian by the unimodular pairing cut out by the theta class. A reducible principal theta consists of two elliptic translates meeting once, by ampleness and square two. All choices can be made over a finite extension of the function field. Use [stable reduction](https://stacks.math.columbia.edu/tag/0E98) and resolve thick nodes, or count each node with its thickness.

For a local monodromy $T_p$ and an extension $M_\ell$ define $c_p(\ell)$ by choosing a power $r$ fixing the lattice and making the monodromy unipotent. Write $N=\log T_p^r$ as a symmetric tensor $B_N$ via the fixed alternating pairing, in a basis of the saturated image in $M_\ell$. Up to a common sign it is positive on that image. Take cost $0, |B_N|, \sqrt{3\det B_N}$ in ranks $0,1,2$, respectively, and divide by $r$. Homogeneity removes the choice of power.

On a semistable genus-two base, $10\deg\lambda=\delta_0+2\delta_1$ ([Cornalba–Harris relation as recorded by Liu, (1.5),(1.7)](https://arxiv.org/pdf/1605.01803#page=3)). The nonseparating-node count bounds the costs. Indeed cut the fibre at all vanishing circles: their only relations are boundaries of the cut pieces, and graph cycles lift to transversal loops. This identifies their saturated span with integral graph cohomology. Picard–Lefschetz gives the sum of squares of the graph coedges with their thicknesses (compare [Wise, Corollary 4.7](https://arxiv.org/pdf/1912.04253)). Rank one gives the cycle length; rank two after contracting bridges and suppressing subdivisions gives two loops or a theta graph. The determinants are $ab$ or $ab+bc+ca$ and the sum of the lengths is at least the corresponding $\sqrt{3\det}$. For products use $12\deg\lambda=\sum n$ on the semistable elliptic factors; the same rank-two estimate holds. Hence upstairs, for each fixed extension, the total cost is at most $12\deg(b)\Delta$.

**Necessary correction to the descent sentence.** For $q\mid p$ and label $\ell$ upstairs, the actual cost is $e_{q/p}c_p(\ell(q))$, where transport to a reference fibre at $p$ may permute the labels differently for different $q$. Thus do not deduce a separate downstairs bound for a fixed, non-descending label. At each $q$ transport permutes the entire set of eight; sum over all labels first, then use $\sum_{q\mid p}e_{q/p}=\deg b$. This proves exactly what is needed:
\[
 12\Delta\ \ge\ \sum_p \frac18\sum_\ell c_p(\ell). \tag{*}
\]

For unipotent $T$ on $M$ acting nontrivially unipotently on the discriminant the average is at least one. Here $N=T-1$, $N^2=0$, interpreted rationally on every extension.

* In rank one write $N=b'v\otimes\langle v,-\rangle$ for $v$ primitive in $M$. Its divisibility is 1 or 7. Divisibility one forces $b'\in\mathbf Z$, giving trivial discriminant action. Otherwise $7b'$ is a nonzero integer. One extension inserts $v/7$, multiplying the coefficient by 49. The average is $(49+7)|b'|/8\ge1$.
* In rank two let $I=M\cap\operatorname{im}N_{\mathbf Q}$. Its pairing with an integral complement has determinant of absolute value 7 by the determinant of $M$. Multiplying the rational symmetric tensor by this pairing gives the nonsingular integral matrix $M/I\to I$, so the tensor has determinant at least $1/7$. Exactly one extension enlarges $I$ by index 7, since $(I_{\mathbf Q}\cap M^*)/I$ has order 7. Its determinant increases by 49. The average cost is at least $(\sqrt{21}+7\sqrt{3/7})/8=\sqrt{21}/4>1$.

Thus $(*)$ gives $12\Delta>5-k$ since all three endpoints have positive cost. For $k\ge1$ this contradicts $12\Delta\le6-2k$. For $k=0$ any endpoint whose extra pair is not both $+1$ improves $12\Delta\le4$, already impossible. Otherwise each endpoint has $T^2$ unipotent and nontrivial on the discriminant, giving another $1/2$ each on average. Then $12\Delta\ge5+3/2>6$. This closes the genus-five case without any hypothesis on the multiplier. If the multiplier is required to be twice principal modulo an $E$-square, the dyadic exponent of $\mathfrak a$ is odd and positive. Inertness of 2 forces $\operatorname{rank}M\ge6$, independently of $p_g$.

## 7. Strengthening: isogeny after finite extension of the original coefficient family

Keep the **curve family and its $p_g=1$ model downstairs**. Suppose only that after finite base change its $H^1$ contains the pulled-back $U$ as a rational VHS. Pass to a normal finite cover on a smaller smooth open. The restricted $U$ is still rationally irreducible with commutant $E$ by §3 above. For $g\le5$ the ambient rank is less than twice six, so this subspace is unique (distinct irreducible copies would intersect trivially). It therefore descends. Under the upstairs identification, the two descent actions differ by a homomorphism to $E^\times$: the discrepancy centralizes the normal subgroup, and the original action commutes with $E$. It factors through the finite quotient, hence takes values in $\{\pm1\}$. Thus the descended VHS is $U\varepsilon$ for a sign on the original open.

If $\varepsilon$ is negative at $2r$ points of the complete $z$-sphere, the upper degrees become exactly
\[
 (1+r,\ 2+r-[0\text{ is marked}],\ 1+r).
\]
Indeed among **all** fractions of $U$ just $9/14$ at zero crosses an integer upon adding $1/2$. The contribution is $1+3r-[0\text{ is marked}]$, at least three for any nontrivial sign. Hence $p_g=1$ forces the original untwisted descended $U$, excluded above through genus five. This includes an isogeny factor over the algebraic closure of the function field, since it and its maps spread after finite extension. It does not assume that the entire curve family exists only upstairs, nor assert that its upstairs geometric genus equals that downstairs.

## 8. A small-base search with a short exhaustion

Here the search is over **finite maps to the seed $s$-line with arbitrary quadratic signs on the source**. Require the whole parabolic $H^1$ of that signed rank-six seed to have exactly one top form and enough dimension for a rank-21 simple part. The argument counts the whole summand, not other pieces of an unspecified fibration. Positive source genus is impossible since all three parabolic degrees are positive. On a rational source of degree $n$, use signed partitions $A',B'$ over zero and infinity (minus means negative character), and let $r$ count negative signs away from those fibres. If $m$ is the number of endpoint parts whose inertia is not trivial, then
\[
 d_j=\frac{n\delta_j+\sum_{a\in A'}[|a|x_j+7[a<0]]_{14}+\sum_{b\in B'}[|b|y_j+7[b<0]]_{14}+7r}{14},\qquad
 R_E\le 2m+n+2r-4.
\]
Here $\delta_j$ uses the **integer** column of §1. The rank bound overcounts a mark over 1, so is safe. Positive integer $d_j$ must sum to 4. For the odd block $3n\le28$ and $n\le9$. Summing the residue columns over $j$ gives the following endpoint costs:

| part |1|2|3|4|5|6|7|8|9|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| zero, $+$ |13|12|25|24|9|22|21|20|33|
| zero, $-$ |20|33|18|17|30|29|0|13|12|
| infinity, $+$ |24|20|30|12|22|18|0|24|20|
| infinity, $-$ |17|13|9|33|29|25|21|17|13|

Every nontrivial part costs at least 9, and the zero costs are precisely trivial inertia. Thus
\[
 56-5n\ge9m+21r\ge9\lceil(11-n)/2\rceil+12r.
\]
This excludes $n=6,8$ and forces $r=0$ otherwise. Degrees 1 and 2 cannot have five parts; at 3 a budget 41 cannot pay for four parts (minimum 36, no way to add 5), at 4 a budget 36 would need four costs 9, and at 9 both fibres require nontrivial parts while the budget is 11. At 5 the costs must be $9,9,13$; at 7 they must be $9,12$ with a zero-cost fibre. The complete candidates, all with $d=(1,2,1)$, are

| $n$ | $A'$ | $B'$ | generic function $s$ | sign |
|---:|---|---|---|---|
|5|5|$-2,-3$|$t/[z^2(z-1)^3]$|$\chi_{z(z-1)}$|
|7|2,5|7|$\lambda z^2(z-1)^5$|trivial|
|7|$-7$|$-3,4$|$\lambda/[z^3(z-1)^4]$|$\chi_s$|

The coordinates follow by moving the three support points to $0,1,\infty$. Ramification over 1 would lower the rank below seven. The even block has no candidates: now $n\le7$, each nonzero part still costs at least 9 by the even rows of §1, and the same inequality with $56-8n$ on the left fails for $n\ge2$; $n=1$ again lacks five parts.

In the first degree-seven row the variable-parameter spectra are $[A]\sqcup(R_7-[B])$ and $R_2\sqcup R_5$, where $R_m$ denotes the ordinary $m$th roots. In the last row put $W_0=-A$, $W_\infty=-B^{-1}$ for the actual operators of $H^1(Y_s)$. The spectra are
\[
 R_3\sqcup R_4,\qquad [W_\infty]\sqcup(R_7-[W_0^{-1}]). \tag{**}
\]
These follow by the same Euler decomposition as §4, now **retaining** the full central stalk where the seventh power is trivial. For example in $(**)$ at $\lambda=0$ that stalk cancels the central $W_0$; at infinity it subtracts $W_0^{-1}$ from the seven-sheet tail. Each family has one simple moving critical value and rank at most one for its collision perturbation.

In both degree-seven rows there is a common eigenvalue 1, multiplicity one at one end and two at the other. It forces a fixed $E$-line: for the two endpoint matrices in the rank-one-difference convention, take a left 1-eigenvector of the first. If it annihilates the image of the difference it is a common fixed covector; otherwise any right 1-eigenvector of the second is common. The polarization converts a fixed covector to a fixed vector. Multiplicity one bounds the fixed space, and the fixed-part theorem makes it a Hodge substructure, necessarily $(1,1)$ on each one-dimensional real factor. Removing one common 1 leaves disjoint lists and an irreducible rank six at each embedding by the rank-one perturbation argument. Consequently neither degree-seven option has a simple rank-21 part. The original degree-five option is the sole survivor of this signed seed test.

## 9. Positive lower-rank alternative: an explicit degree-six K3

The oriented last row above is genuinely geometric, not just a count. In $Y_s$ substitute
\[
 z=H/W,\qquad u=z(z-1)X,\qquad v=z^2(z-1)^3Y
\]
where $X,Y$ on the right are affine on $W=1$. Set $B=(z-1)Y-X^2$ on that chart. Dividing by $z^3(z-1)^4$ gives the following homogeneous complete intersection in $\mathbf P^4_{W,H,X,Y,B}$:
\[
 \boxed{\quad WB=(H-W)Y-X^2,\qquad
 4H B^2+\lambda B Y^2-4WXY+\frac8\lambda H(H-W)X-\frac4\lambda W^3=0.\quad} \tag{K}
\]
The transformations are birational on the stated open. Here is a direct smoothness proof for general $\lambda\ne0$.

* At $W=0,H=1$ the section has $Y=X^2$ and $(8B+\lambda X^4)^2=\lambda^2X^8-128X/\lambda$, with square-free right side. At $W=H=0$ there are just the two coordinate points of $Y,B$ and the two gradients are independent at each.
* On $W=1$, eliminate $B$. At $z=0$ the fibre equation is $-\lambda Y^3-(\lambda XY+2)^2/\lambda$ and at $z=1$ it is $4X^4-(\lambda XY+2)^2/\lambda$. The $X$-derivative in the former and $Y$-derivative in the latter never vanish on the respective affine curves.
* Elsewhere $s=\lambda/[z^3(z-1)^4]$ is a local coordinate except at $z=3/7$, where for general $\lambda$ the fibre itself is smooth. The affine total space of $Y_s$ is smooth for $s\ne0$: write $D=v-u^2$ and multiply the equation by $s$, getting $Dv^2s^2+4(D^2-uv)s+8u-4$. When $uvD\ne0$, complete the square in $s$. The discriminant divided by 16 is $D^4-2uvD(D+v)+v^3$. Setting $v=u^2x$ and dividing by $u^6$ yields
\[
 u^2(x-1)^4-2ux(x-1)(2x-1)+x^3.
\]
Its discriminant in $u$ is $4x^2(x-1)^2(-x^3+6x^2-5x+1)$; the cubic has discriminant 49, so the branch curve is smooth where $x\ne0,1$. On $vD=0$ vanishing of the $s$-derivative is incompatible with the equation, and on $u=0$, $v\ne0$ it would give $sv=-2$ with nonzero $v$-derivative.

Thus $(K)$ is smooth; adjunction and the Koszul sequence give a K3 of hyperplane square six. The pencil $[H:W]$ on a resolution has the parabolic group $(**)$, modulo algebraic terms. Its fixed rank-three rational piece is of type $(1,1)$ as above. On the remaining rational rank 18 the active real six-space is irreducible and contains the period line. Its monodromy translates span that six-space; a nonzero rational vector has nonzero active projection by the $E$-structure. Countable hyperplane avoidance therefore gives exactly transcendental rank 18 and Picard rank four for very general $\lambda$. The cubic action is algebraic there: transport $\rho^{10}+\rho^{-10}$ by $\tfrac12{}^t I(\rho^{10}+\rho^{-10})I$ with the quotient correspondence understood, close over the pencil and transfer through the birational resolution. Boundary discrepancies act only on divisor terms. This gives the specified $E$-action on $T$, without asserting an identification with a rank-21 target.

In fact there is **no ample class of square two** on this very general K3. Write $N=\operatorname{NS}$ and $T=N^\perp$. Monodromy preserves the very general algebraic subspace (the classes orthogonal to every period), and its action on $N$ is finite since it fixes the ample hyperplane. Its order at infinity is prime to 7 on $N$ by rank four. On $T$ formula $(**)$ with one 1 removed has simple eigenvalues of orders 7 and 14 at each embedding. Taking an even power prime to 7 that kills the $N$-action gives an integral K3-lattice isometry fixing $N$ and satisfying $\Phi_7=0$ on $T$. Unimodular gluing then makes the discriminant of $T$, and hence of $N$, killed by 7: the isometry is trivial on the discriminant and $\Phi_7(1)=7$. Thus $|\det N|=7^a$ with $a\le3$ since the hyperplane has nonzero square modulo 7. The determinant of an even rank-four lattice of odd determinant is $1\bmod4$ (split two even unimodular binary blocks over $\mathbf Z_2$). Since $\det N=-7^a$, $a$ is 1 or 3. If 3, the residual form has rank one, representing only $6r^2$ modulo 7, never 2. If 1, a vector of square two has negative definite orthogonal of rank three and determinant of absolute value at most 14. Minkowski applied to the positive opposite with ball of radius just below 2 gives a vector of norm less than four, since $32\pi/3>8\sqrt{14}$. Evenness makes it a root. One sign of that root is effective by K3 Riemann–Roch, precluding ampleness.

The extra K3 is therefore a lower-rank return on a rational base, not a hidden solution of the Picard-one square-two problem.

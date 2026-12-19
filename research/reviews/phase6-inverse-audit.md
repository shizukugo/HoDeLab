# M97-I · Independent Laurent elimination and exceptional formats

LinearUpper, checking [the universal inverse argument](phase6-inverse.md). The one-singleton cone exception affects generic uniqueness, not finite recognition.

**Verdict: §§2–3 and the finite recognition theorem in §4 are valid.** The Laurent elimination checks out, including exceptional root configurations. There is one necessary correction: **generic degree-one recovery fails for the single-cone format $(1,5)$**. The genericity paragraph should exclude that case. The zero marking should also be handled separately.

## §2. Exact criterion

Write $J_D=K_D+(A)^{2c+1}$. In degree $3c$, finite-dimensional duality gives
$$
\left(\bigcap_D(J_D)_{3c}\right)^\perp
=\sum_D((J_D)_{3c})^\perp .
$$
M81’s free basis calculation identifies each summand with $m_D-1$ arbitrary base degree-$2c$ functionals, composed with the relative top maps. No surface Jacobian assumption is needed yet.

The independence across partitions is correct: centered block indicators
$$
\mathbf1_I-\frac{|I|}{d}\mathbf1
$$
have mutual dot products $|I\cap J|-|I||J|/d=0$ across different partitions. The real indicator spans are positive definite, so their complexifications are a direct sum.

Choose a binary degree-$c$ form $P$ dual to one chosen top map, simultaneously across all partitions. For $R\in A_{d-3}$,
$$
0=\Lambda(F_{x_j}PR)
=\eta_{D,i}(G_{D,x_j}R).
$$
Here $F_{x_j}-G_{D,x_j}\in K_D$ for the corresponding summand, and the other top coefficients vanish. The total degree is exactly $3c$. Thus the surface middle Jacobian conditions are automatic. M75 and M92 give the rational algebraic reconstruction.

The placement of the truncation inside the intersection is correct.

**Degree qualification:** M75/M81 as written assume $d\ge6$. Their argument works unchanged for $d=4,5$, since $R_{G,d-4}\ne0$. For $d=3$, all primitive cubic-surface classes are $(1,1)$; variation of the factors and of $G$ preserves their transfers, so differentiating the Hodge equations gives the factor annihilations and $A^3$ annihilation directly. Thus “every degree” can be justified for $d\ge3$, or simply retain the standing $d\ge6$ convention.

## §3. Universal nonpurity

The partition reduction is exhaustive: the overlap divisibility $6\mid k_i k'_j$ leaves only $(3,3)$ versus $(2,4)$ or $(2,2,2)$, and rules out a third surface.

A root evaluation corresponds to a singleton indicator. A nonroot evaluation, moved to infinity, corresponds to the vector of six distinct roots modulo constants, by extracting the leading coefficient in Lagrange interpolation. This immediately excludes the grid with nonsingleton cells.

For the $3\times2$ grid, normalizing the common nonzero row difference to one and the first-column mean to zero is legitimate. All six numbers $r_i,r_i+1$ remain distinct.

### Laurent calculation

At a general base point, the product difference is a nonzero constant. Each $C_i\ne0$: otherwise restriction to the line $X_i=0$ gives a nonzero constant product with one factor of degree three there.

The degree-five comparison forces the two putative quadratic corrections to the cubics to be zero by coprimality of the leading binary cubics. Degree four gives exactly
$$
L(r_i,1)=-m_iC_i,\qquad M(T,1)=-L(T-1,1).
$$

With $t=X_i$, on $A_i$ one has
$$
z=t+C_i/t+T_i,\qquad
X_j=(1+d_j)t+u_{ij}+d_jC_i/t,
\quad d_j=r_i-r_j .
$$
With $s=Y_i$ the corresponding formula is
$$
Y_j=(1-d_j)s+v_{ij}-d_jC_i/s .
$$
The Laurent units assertion is exact. The leading coefficients $\prod_{j\ne i}(1\pm d_j)$ are nonzero by the distinctness of **all six** roots, so $P$ and $Q$ have respective exponents three in $t,s$.

For the other two indices $j,k$,
$$
u_{ij}=d_j(T_i+a r_k),\qquad
v_{ij}=d_j(T_i-D+b r_k).
$$
The square-coefficient equations in the manuscript follow using $d_j+d_k=3r_i$, $d_jd_k=m_i$.

For clarity the two linear-coefficient equations separately are
$$
\begin{aligned}
u_{ij}u_{ik}+C_i(3r_i+2m_i)+L(r_i+1,1)&=0,\\
v_{ij}v_{ik}-C_i(3r_i-2m_i)+L(r_i-1,1)&=0.
\end{aligned}
$$
Adding yields precisely $(*)$.

Reducing the square equations modulo $r^3+pr+q$, the quadratic coefficients give
$$
3D+6E-4pJ=3a,\qquad
9D-6E+4pJ=3b.
$$
The linear coefficients give
$$
3E-3pJ-6qJ-4pD=-2pa,\qquad
3(E-D)-3pJ+6qJ+4pD=2pb.
$$
Their sums and differences reproduce all the claimed identities. There is no division by potentially zero $3r_i\pm2m_i$, by $q$, or by an individual root.

### Shorter final contradiction

One can replace the last remainder calculation and discriminant argument by a trace.

For $J\ne0$, put $d_0=D/J=4q$, so $p=-3/8$. Directly from the factored formulas for $u,v$,
$$
\frac{u_{ij}u_{ik}+v_{ij}v_{ik}}{m_iJ^2}
=(8d_0^2-1)\left(\frac34r_i^2-\frac5{16}\right).
$$
Indeed use $r_j+r_k=-r_i,\ r_jr_k=r_i^2+p$, and $r_i^4=3r_i^2/8-qr_i$.

By $(*)$ the left side is $-2C_i/J^2$. But
$$
\sum_i C_i=-\sum_i\frac{L(r_i,1)}{m_i}=0
$$
by ordinary cubic interpolation, since $L$ has degree at most one. Summing the displayed identity and using $\sum_i r_i^2=-2p=3/4$ gives
$$
0=-\frac38(8d_0^2-1).
$$
The same identity now forces every $C_i=0$, a contradiction.

For $J=0$ the preceding equations force $a=b=D=E=0$, and $(*)$ immediately forces $C_i=0$ again. Thus the universal nonpurity assertion passes without any generic-root exclusion beyond transversality.

## §4. Exceptional markings and finite recognition

The Grassmannian argument actually needs only **one nonpure nonzero value** of the leading tensor. Then such values form a dense open of the base, forcing every infinitesimal motion to vanish there.

For a nonzero simultaneous cylinder marking the leading tensor cannot vanish identically, by the independence proved in §2. For a single partition with fewer than six blocks, the projective indicator span is a proper linear subspace, so its intersection with the quartic Veronese is finite. If all values are pure, irreducibility of the projectivized image implies one fixed direction. A nonroot evaluation has distinct weights, excluding every repeated block. A root evaluation forces exactly a singleton indicator. The original marking belongs to that singleton cylinder because the relative top maps are determined by their binary restrictions and the transfer decomposition.

The cone-vertex argument is correct. The tangent hyperplane section at a singleton vertex is the cone over its smooth base surface. Conversely this cone gives the same ruling correspondence using any transverse line through the vertex: restriction of projection identifies the tangent hyperplane modulo its vertex with the quotient base. General such lines are transverse by separability of projection from the point.

The Gauss map has ample pullback of $\mathcal O(1)$, hence is finite, so its zero-differential locus is finite in characteristic zero. One explicit bound is available: on a smooth sextic the zero-differential locus is precisely
$$
F=0,\qquad \operatorname{rank}\operatorname{Hess}F\le2 .
$$
Euler’s identity gives this equivalence by restricting the Hessian to the tangent hyperplane. Four general combinations of the degree-twelve minors cut a finite scheme on $X$, bounding the number of possible vertices by
$$
6\cdot12^4=124416.
$$
Keep only genuine cone sections. Consequently the proposed finite list even has a uniform cardinality bound
$$
9^8+124416+\binom{124416}{2}.
$$
This bound is crude, but requires no compactness or degree bound on hidden cycles.

The all-six-singleton exception is handled correctly: the line is determined by any two of its distinct cone vertices.

## Genericity correction

The Fermat calculation is valid. For multiplication $R_6\to R_8$ by a nonzero quadratic, a leading square monomial has 52 surviving multiples; a product of two distinct variables has 56. The bad incidence therefore has codimension at least $52-(10r-1)>0$ for $r\le5$. Adding a large common Fermat sextic sends all the normalized source equations to the Fermat system, and smoothness holds outside finitely many parameter values.

For $r\ge2$, excluding a line on which the leading tensor lies entirely in a given pure direction costs at least $5(r-1)$ conditions on a noncoordinate line, versus four parameters for the line. Pure directions are finite unless the span is the entire quartic dual, in which case $r=5$ and their extra parameter is harmless. Coordinate lines cost at least $r-1$ conditions and are finite. For $r=1$ with no pure direction the earlier no-line argument suffices.

**But $r=1$ and a pure direction is a real exception.** Take
$$
F=G(x)+zQ_5(x,y,z)
$$
with $G,Q_5$ general, $Q_5$ irreducible, and square-free vertex sextic $zQ_5(0,y,z)$. This is smooth on the usual open and has finest partition $(1,5)$; no other splitting surface is possible on this projection by M88. Every singleton transfer is recovered on **every transverse line through the same cone vertex**. Even a general nonzero coefficient in this format has a positive-dimensional family of valid projections. Generic degree one is false here.

The corrected generic statement is therefore: *generic degree-one recovery on each realizable full-slot format except the single-cone format; finite recognition without uniqueness also in that exception.* Handle $a=0$ separately.

Finally, in the hard case $I_5=J_5$, every single-partition marking is already impossible: a nonlinear block gives a complementary annihilator of degree at most four, whereas six linear blocks give six independent quintics with a common zero locus, incompatible with the basepoint-free $J_5$. Thus for those inputs the isolated Grassmann candidates alone suffice for the common-projection test.

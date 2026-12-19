# M85 · Independent audit of multiple-sheet recognition

DihedralReview’s check of the [proof](../reports/VI_SHEET_RECOVERY.md). The sources named below concern the disjoint-variable case. The dimension exclusion is an additional argument, not an attribution of the mixed case to that paper.

**Verdict: §§1–4 pass.** The single-marking truncation, recovery by contractions, nongeneric isolation argument and rational examples are valid for $d\ge6$. I found a uniform normalization argument that also handles nonsplit grouped factors, and a direct dimension comparison showing the examples can be chosen outside the published join setting altogether.

### 1. Normalizing the relative traces

Write $T=S/K$, $H=\prod L_i$, $D_i=H/L_i$, $k_i=\deg L_i$. Choose vertex coordinates so
$$
p_i(t)=L_i(0,t,1),\qquad q_i(t)=D_i(0,t,1),\qquad b_i=\operatorname{lc}(p_i)\ne0.
$$
The $p_i$ are pairwise coprime. On binary forms $Q$ of degree $c=d-2$, define
$$
\rho_i(Q)=b_i^{-1}[t^{k_i-1}]
\big(Q(t,1)q_i(t)^{-1}\bmod p_i(t)\big).
$$
This kills the vertex ideal $(L_i,D_i)$ in degree $c$, hence extends uniquely to the degree-$-c$ relative top functional on $S/(L_i,D_i)$, and thus on $T$. It works even when an individual $p_i$ has repeated roots.

Indeed write $Q(t,1)=\sum q_i r_i$ by CRT, with $\deg r_i<k_i$. The coefficient of $t^{d-1}$ gives precisely $\sum\rho_i=0$. Conversely every vector of top coefficients satisfying that one relation occurs. Since $T$ is generated over $A$ in degrees $\le c$, this is the unique relation on the full relative maps.

For each nonzero $b$, M75's exact Gorenstein ideal implies
$$
\lambda_{T_i b}=\sigma_i\lambda_b\rho_i,\qquad \sigma_i\ne0.
$$
The sum relation on cylinders and uniqueness of the trace relation force **all $\sigma_i$ equal**, pointwise throughout the family. No independent rescaling of the rational weights is needed.

For linear factors this normalization gives exactly LinearLower's interpolation formula: restrict to $u=t_a v-a_a(x)$; the complementary polynomial has leading coefficient $\prod_{h\ne a}(t_a-t_h)$, and its derivative at the $b$-th root gives the stated denominator. Grouping follows either by CRT or by additivity of the Cartier incidence cycles.

Even the absolute scalar can be compared with the separated join formula. The vertical Jacobian $E_i=\det\partial_y(L_i,D_i)$ satisfies $\rho_i(E_i)=k_i(d-k_i)$, by Euler's identity. Thus M75 §4 gives a scalar independent of $G$ for fixed factors. Replacing $L_i(x,y)$ by $L_i(tx,y)$ and $G$ by $t^dG$ preserves this scalar: both the fourfold top-bidegree period and the surface period transform by $t^{-2d}$. Restore $G$ using its independence, then let $t\to0$ at a simple-root vertex. This reduces the scalar to the ordinary separated join normalization. Absolute constancy is unnecessary for the truncation proof.

### 2. Relative nondegeneracy and truncation

For the grouped-linear witness over $\operatorname{Frac}(A)$, the centre is exactly the reduced cross-group pair intersections: locally at $p_{ab}$ its ideal is $(l_a,l_b)$, because every other factor is a unit. Consequently the weighted trace is diagonal on a product of fields, with nonzero coefficients proportional to $w_i-w_j$. Perfectness **over the fraction field** suffices; one must not claim perfectness of this single trace over $A$.

For $f\in I_j$, a homogeneous free basis element $e$ gives
$$
\rho_w(fe)\in(I_b)_{j+\deg e-c}.
$$
This vanishes for $j\le c$, proving $f\in K$ by torsion-freeness. For $j=c+1$, only top basis values survive, in $U$. The CRT calculation identifies these values with $\sum z_i\rho_i$, $z_i\in U$. Subtracting a pure $U$-element and a common coefficient normalizes $z_1=z_2=0$.

The concurrence divisibilities and $\epsilon$-specialization are correct. For $m\ge4$, using the two triples with first indices $1,2$ forces all $z_j$, $j\ge3$, equal; $123,124$ then force zero. For $m=3$, there are already at least two distinct cross-group triples. The required product-avoidance condition follows from the stated Lefschetz isomorphism; distinct triples give independent concurrence linear forms as functions of the shifts, since their supports differ. A sufficiently small generic perturbation preserves the Lefschetz determinants and smoothness.

For simultaneous markings, the joint top pairing splits over $A$: a maximal minor nonzero modulo $(x)$ is homogeneous of degree zero, hence an invertible constant. Base change therefore preserves injectivity. The claimed full common annihilator follows.

### 3. Hilbert–Burch contractions

The tensor resolution is minimal and exact by $A$-freeness of $S/K$. The compressed base resolution has middle shifts $d-1,d,d+1$. In the all-linear case the relevant degree-$d+1$ second syzygies come entirely from the base.

A concise justification of both contraction assertions is dual exactness: a constant covector killing the coefficient span of the third differential lies in the kernel of its transpose, hence in the image of the transposed second differential, impossible since that image is contained in the irrelevant ideal times a free module. Repeat one differential earlier. This recovers precisely $Z_U$ and $U$; the quotient matrix is the Hilbert–Burch presentation of $K$.

For mixed degrees, a mixed **first** syzygy may already occur in degree $d+1$ when $\min(d-k_i)=2$, but it is a new generator, not a relation among degree-$d$ columns. Mixed second syzygies start at $d+2$. Thus the proposed contraction still works. Uniqueness of the lifted base summand follows from $\operatorname{Hom}_S(I_bS,S)=S$ and the strictly negative degree of any difference.

### 4. Nongeneric recognition and rational supply

The isolated-three-space proof checks out. In particular:

* The nonzero initial normal term determines whether any pure base operator annihilates the whole period by free-basis reduction.
* In the proportional cubic case the first nonzero graph terms force $Q\mid q_{\rm lead}^2L$ or $Q\mid q_{\rm lead}^3$, impossible for rank-four $Q$.
* In the hyperplane case, if a vertex factor vanishes at the selected direction, the individual quotient's relative top functional is precisely evaluation at that direction, so the full period factors through that quotient. Otherwise the two cancellations in the complementary products leave exactly $-\sum\gamma_i a_i$ against the pure top normal functional. The resulting shear indeed gives a linear annihilator.

The finite Fano-scheme procedure uses isolated points of the **reduced** parameter scheme; infinitesimal nonreducedness is harmless.

The rational passage also works. Fix rational $\epsilon\ne0$ in the nonvanishing open first. The determinant conditions are algebraic in the complex surface Hodge vector at the Fermat witness, so a real vector exists. The compressed incidence projects openly to unrestricted presentation parameters and submersively to flat real vectors. Exclude bounded Chow incidences on the unrestricted space **before** choosing the nearby rational vector; then restrict to its marked germ. The degree-$s$ quotient calculation leaves exactly $m-1$ persistent primitive directions there. The assertion that the first annihilator starts at $d-1$ is specifically the all-linear case.

### 5. Published comparison and stronger separation

Duque Franco–Villaflor Loyola, [*Periods of join algebraic cycles*](https://doi.org/10.2422/2036-2145.202409_029), [Theorems 1.2 and 3.1](https://arxiv.org/html/2312.17222v4#S3), establish the cycle-polynomial product and tensor decomposition for **disjoint-variable** equations $F=g+h$. Their period formula specializes here to twice the join period equalling $-2\pi i$ times the product of the surface and binary periods. It agrees with the separated limit above.

A single such join necessarily has a binary annihilator in degree at most $\lfloor c/2\rfloor+1$, by symmetry of the binary Gorenstein Hilbert function of socle $c$. Thus the no-low examples cannot be single joins in **any** coordinate splitting.

More strongly, the examples can avoid decomposable equations entirely. The unrestricted presentation differential has rank
$$
\dim A_d+\dim K_d
=\dim A_d+1+\sum_i\big(\dim S_{k_i}-1\big)
\ge \dim A_d+5d+1.
$$
All disjoint-variable $4+2$ decompositions together have dimension at most $\dim A_d+(d+1)+16$, allowing the full space of complementary subspaces. The former exceeds the latter for $d\ge6$. Exclude that proper closed locus alongside the bounded Chow exceptions before the rational incidence step.

This makes the distinction from the published tensor-product theorem geometric as well as algebraic.

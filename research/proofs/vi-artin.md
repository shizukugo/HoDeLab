# M41 · Nonreduced ambient point schemes: the exterior-gradient argument

**Problem.** In [M40](../reports/VI_SMOOTH_RECONSTRUCTION.md), if the point scheme has multiplicities, a vanishing gradient at its points need not give membership in the square of the ideal. For example $x^3$ has derivative in $(x^2)$ but is not in $(x^2)^2$. Here is a replacement. We use the **second-jet** version of the hypotheses, not just the two displayed tests (3) there.

**Statement.** Retain M40's notation, $K\ge d$, degree bounds (2), and $\mu(I_d I_d I_K)=0$. Suppose $L$ has simple normal crossings in projective space: distinct smooth factors and independent differentials of the factors through each point. Suppose $Z=V(r_1,\ldots,r_{2n},L)$ is a projective zero-dimensional complete intersection **disjoint from** $\operatorname{Sing}V(L)$, now possibly nonreduced. Then M40's conclusion holds with the same degree pairing, cycle construction and rational coefficients. No transverse-point or smooth-curve interpolation assumption is made.

## 1. Trace and weights with nilpotents

Choose an affine chart containing $Z$, let $B=H^0(Z,\mathcal O_Z)$ and let $E_j$ be the dehomogenized image of $S_j$ in $B$. Put $q=K+a+\Delta$ as in M40. The functional $\nu$ with kernel $E_q$ is a perfect trace in the sense that $(v,w)\mapsto\nu(vw)$ is nondegenerate. Indeed $\operatorname{gr}_E B$ is the artinian complete intersection obtained by quotienting the homogeneous coordinate ring by the chart linear form, with top degree $q+1$. For a nonzero element of least filtration degree $j$, multiply its initial class by a complementary class pairing nontrivially into the socle, then lift. Thus $E_j^\perp=E_{q-j}$ with respect to $\nu$. This trace is not the trace of the multiplication operator, which can kill nilpotents.

Exactly as in M40, $\lambda(U)=\nu(w U)$ and $(n+1)\mu(LU)=\nu(v U)$ for unique $w,v\in B$ in the corresponding test degrees. The cube argument with a polar avoiding the support works unchanged. Equation (1) of M40 now gives
$$ v\nabla F=w\nabla L,\qquad w\nabla F\in E_{a+\Delta-1}^N. \tag{1} $$
On each local Artin factor some component of each gradient is a unit. Therefore $w\nabla F=\psi\nabla L$ for a unique $\psi\in B$ (wedge the first equality with $\nabla F$, then use a unit entry of $\nabla L$). This argument does not divide by a possible zero divisor $w$.

## 2. The gradient-minor test

Let $L=\prod_k P_k$, $p_k=\deg P_k$, $R_k=L/P_k$. The scheme $Z$ is the disjoint union of the complete intersections $Z_k=V(r,P_k)$. On $Z_k$ the factor $R_k$ is invertible. The perfect trace there may be taken to be $\nu(R_k\,\cdot)$: $R_k$ kills the other factors of $B$, and multiplication by a unit preserves perfectness on this factor. This trace kills evaluations through degree $q_k=q-a+p_k$, as required by the same filtration.

For any integer $j$ and $\theta\in B$ the following lifting rule holds:
$$ \theta\nabla L\in E_{a-1+j}^N,\quad q_k-j>N(a-1)
 \quad\Longrightarrow\quad \theta|_{Z_k}\in E_j(Z_k). \tag{2} $$
In fact $\nu(\theta\,\partial_i L\,U)=0$ for every $U\in S_{q-a+1-j}$. To test the conclusion by trace duality, it suffices to prove
$$ R_k S_{q_k-j}\subset (\partial_i L)_i. $$
Form the matrix with one row for each factor and columns consisting of the gradient columns $(\partial_i P_k)_k$ followed by the diagonal matrix of the $P_k$. It has full row rank at every projective point by the crossing hypothesis: the nonzero diagonal entries account for the nonvanishing factors and the remaining gradients are independent. Every maximal minor is homogeneous of degree at most $a$. The row $(R_k)_k$ times this matrix has entries $\partial_i L$ and $L$, and $L$ is in its Jacobian ideal by Euler. The adjugate identity thus puts each $R_k$ times every maximal minor into that ideal. The minor ideal contains a base-point-free space of degree $a$, hence $N$ degree-$a$ forms without a common projective zero by successive general choices. Their artinian socle is $N(a-1)$. This proves the inclusion at the specified degree. No claim that a nonreduced set of points can be interpolated using only its distinct support has been made.

Apply (2) first to $\psi$, $j=\Delta$. The degree is $K+p_k>N(a-1)$ since $d\ge4a$. Thus $\Delta=0$ or $\psi=0$. The latter would force $w=0$, impossible. Write $\psi|_{Z_k}=c_k$ constant. Then $w$ is a unit on every component with $c_k\ne0$ and zero identically on the others. Delete the inactive factors from $L$, decreasing $a$ if necessary: $P_A=\prod_{c_k\ne0}P_k$ belongs to $I$ because $\lambda$ factors through exactly the active schemes. The cube test is on $I$, and all degree bounds still hold. Reapply §1 and (2) to the reduced list of factors, with its own $q$ and trace. No active factor disappears: the new trace is the old one multiplied by the removed product, invertible on the remaining schemes, and the new $w$ is a unit there. Henceforth all factors are active. In particular $\nabla F$ is proportional to $\nabla L$ in $B$ and Euler gives $F\in(r,L)$ by saturation.

## 3. A pointwise matrix whose determinant is constant on each Artin factor group

For $1\le i,j\le2n$, define $t_{ij}\in B$ by
$$ (n+1)\mu(r_i r_j U)=\nu(t_{ij} U),\qquad \deg U=s+d-u_i-u_j. $$
The left side kills $(r,L)$ by the cube test and monomial splitting. The degree is at least $q+1$ since $u_i+u_j\le2d-4a$. Use (1) of M40 on $r_i r_j U'$ with $\deg U'=s+1-u_i-u_j$; every derivative term has a factor in $I$. Thus
$$ t_{ij}\nabla F\in E_{a-1+\delta_{ij}}^N,\qquad \delta_{ij}=u_i+u_j-d, $$
by the perfect trace. Put $M_{ij}=t_{ij}/w$ in $B$. On $Z_k$, $t_{ij}\nabla F=c_k M_{ij}\nabla L$. The lifting rule (2) applied to the globally defined $\theta=\psi M_{ij}$ gives $M_{ij}|_{Z_k}\in E_{\delta_{ij}}(Z_k)$. Indeed
$$ q_k-\delta_{ij}\ge (n-1)d-N+p_k+4a>N(a-1). $$
Consequently $\det M$ on each $Z_k$ is a **constant**, including its nilpotent structure: every potentially nonzero product in the determinant has total degree $2\sum u_i-2nd=0$, and negative-degree entries vanish. We still have to exclude the zero constant.

For ambient indices $l,h$, choose a homogeneous expression
$$ F_l L_h-F_h L_l=\sum_j r_j T_{lhj}+L A_{lh},\quad L_h=\partial_h L. \tag{3} $$
This is possible by the proportionality in $B$. Apply the pole identity to the difference with numerators $L_h r_i U$ and $L_l r_i U$, differentiating respectively in $l,h$. Terms with $r_i$ after differentiation are killed by $\lambda$; the $L A_{lh}$ contribution to $\mu$ is zero by M40 (3). All $U$ of degree $s+2-a-u_i\ge q+1$ are allowed. The perfect trace and cancellation of the unit $w$ give in $B$
$$ \sum_j M_{ij} T_{lhj}=L_h\partial_l r_i-L_l\partial_h r_i. \tag{4} $$
At each local Artin factor use a unit $L_h$ and fix this $h$. Modulo the free line generated by $dL$, the rows $dr_i$ are thus $M$ times a matrix of rows. Taking their exterior product with $dL$ shows that if $\det M=0$ on all of $Z_k$, then the form $dr_1\wedge\cdots\wedge dr_{2n}\wedge dP_k$ vanishes there, since $dL=R_k dP_k$ with $R_k$ a unit. This would put every maximal gradient minor in the saturated homogeneous ideal $(r,P_k)$. Take a linear form avoiding the support and adjoin it to the sequence. Its full Jacobian determinant, a linear combination of those minors, would vanish even in this artinian complete intersection. But it generates the nonzero socle in characteristic zero, by [PS2](iv-period-square.md). Hence each constant determinant is nonzero. This avoids inferring ordinary tangent transversality at a multiple point.

## 4. Squaring and reconstruction

Multiply (4) by $x_l$ and sum over $l$. Euler makes the right hand side zero in $B$. Invert $M$ to obtain $\sum_l x_l T_{lhj}\in(r,L)$ by saturation. Contracting (3) now gives
$$ dF L_h-aL F_h\in (r)^2+(L)\qquad\text{for every }h. $$
The ideal $(r)^2+(L)$ is saturated. In $S/(L)$ the sequence $r$ is regular; the conormal module of $(r)$ is free over $S/(r,L)$ by the Koszul relations. The quotient by $(r)^2$ is an extension of that positive-depth ring by this free module, so still has positive depth at the homogeneous maximal ideal. At each point of its support some $L_h$ is a unit. It follows that $F\in(r)^2+(L)$, the step ordinary differentiation could not supply.

The weighted splitting argument in M40 §4 applies with no reducedness assumptions on $Z$. It constructs $F=\sum f_i g_i+L B_0$ with $(f,g)=(r)$. On $Z_k$, the gradient is $B_k\nabla P_k$ with $B_k=R_k B_0$. Thus $w B_k=c_k R_k$ in the local function algebra. As in M40 §5, $\lambda$ restricted to $Z_k$ kills $(r,P_k,B_k)_s$ by the trace in degree $q=K+a$. Its nonzero functional is proportional to the corresponding primitive complete-intersection period. Summing and descending coefficients over $\mathbf Q$ proves the statement.

**Two scopes.** In the SNC proof the lower bounds $u_i\ge2a$ in (2) are unnecessary: all estimates before pairing used only $u_i\le d-2a$ and $d\ge4a$. Indeed $d\ge4a$ can also be inferred once $\Delta=0$, but retain it in the preliminary estimates. Alternatively retain both bounds and replace SNC by the weaker component conditions of M40 (normal factors with the stated generic codimension-one crossings). Here is an independent simplification due to ArtinPoints. In §1, $w\nabla F\wedge\nabla L=0$ in the function algebra, so its homogeneous lift is divisible by $L$ because the degree is below every $u_i$. Apply M40 §3 on the components, which makes $\Delta=0$ and gives the constants $c_k$. In §3 apply that same argument to $t_{ij}\nabla F$ **only when $\delta_{ij}\le0$**: it is proportional to $\nabla L$ on the active scheme, and its lifted minors have degree $\le2a-2$. Thus $M_{ij}$ is zero for negative $\delta_{ij}$, and constant on each block when $\delta_{ij}=0$. Each determinant term has total weight zero, hence this suffices even without any description of the positive-degree entries. No full-rank global minor matrix is needed in this version. The two weakenings have different hypotheses and are not asserted simultaneously.

**Failure boundary.** The proof never inverts the derivative matrix of all defining point equations. It does invert a partial of $L$ locally. A multiple factor of $L$, a point of $Z$ at a crossing, or arbitrary tangencies between factors cannot simply be admitted by calling the first scheme a complete intersection. See [M43](vi-paired-open.md) for a nonempty higher-jet test with genuinely multiple points.
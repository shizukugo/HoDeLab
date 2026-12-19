# Grouped quadrics, individual markings and higher period obstructions

**Verdict.** The grouped rank and smooth-germ formulas hold, including the two exceptional fibre-dimension counts. The binary interpolation and Wronskian tests hold with the qualifications below. In fact the obstruction extends across the missing middle degrees: **a nonconstant single rational marking has a smooth period germ of its infinitesimal codimension if and only if it has just two distinct weights**. With at least three weights even the reduced codimension is strictly larger than the period rank. This statement concerns the sheet span, not all special Hodge classes.

For the nonzero rational exact-order-six markings in that span I get the following stronger bounds at every smooth affine sextic fibre. Codimensions are in the full smooth equation space; the last column is the codimension of the germ as a set, i.e. the least local component codimension.

| Marking(s) | Infinitesimal period rank | Reduced codimension |
|---|---:|---:|
| one, multiplicities $2,2,2$ | 54 | $78$–$81$ |
| one, multiplicities $2,2,1,1$ | 54 | $81$–$86$ |
| one, six distinct values | 54 | $81$–$96$ |
| the two-dimensional rational order-six space jointly | 59 | $87$–$96$ |

The lower bounds in this table use the special conic quotient in [the pencil proof, §6](../proofs/x-quadric-pencil.md), not just the abstract dimensions of its graded pieces. The upper bounds are actual smooth algebraic incidences. I do **not** identify the entire single-marking reduced germ with one of those incidences. In particular a period tangent space is not asserted to be the Zariski tangent space of the reduction.

## 1. Normalization of the sheet periods

Use the notation and smoothness hypotheses of [the pencil proof, §§2, 5–7](../proofs/x-quadric-pencil.md). Write the full equation as
\[
 F=f(z,u)+LM+WJ,\qquad f=\prod_i(z-b_i u),\qquad D_i=\prod_{k\ne i}(b_i-b_k).
\]
At the cyclic point $f=z^d-Tu^d$, $T\ne0$. Take spatial $L,M,J$ of degrees $2,d-2,d-1$, respectively, with $J$ chosen with the sign of the **full** equation. Use lifts of $L,M$ independent of the normal coordinate $W$ if identifying $J|_W$ literally with the signed normal derivative; other lifts have the same ideal modulo $W,L,M$. The $b_i$ can move independently in a neighbourhood. We also use first-order independent linear perturbations of the individual factors, staying in the smooth fourfold open.

Let $A=\mathbf C[\text{spatial}]/(W,L,M,J)$, $V=A/uA$, $U=A/u^{d-1}A$, $v_s=\dim V_s$. By the no-common-zero check of [§5](../proofs/x-quadric-pencil.md), $A$ is a one-dimensional graded complete intersection and $u$ is regular. Lifts of a homogeneous basis of $V$ freely generate $A$ over $\mathbf C[u]$: reduce modulo $u$ successively, and for independence cancel the lowest power of $u$. The socles of $V,U$ have degrees $2d-4,3d-6$; normalize their traces by $\operatorname{tr}_V(E)=\operatorname{tr}_U(u^{d-2}E)$.

Write $\Lambda_i$ for the degree-$3d-6$ triple-pole period on the $i$th sheet. The primitive projection is implicit, as the residues are primitive. The double-pole periods of degrees $2d-6$ are Hodge equations for rational flat markings, and their first and second derivatives on fixed polynomial inputs are the triple and quadruple periods with factors $-2,6$, respectively, by differentiation of tubes. See [the period review, §§2, 5](x-quadric-period-ref.md). The central surfaces and their relative deformations give the indicated flat markings even through cones, by proper restriction of the relative fundamental cycles as in [the geometry review, §3](x-quadric-geometry-ref.md).

For the sheet cut by $W,L,l_i=z-b_i u$, the triple period kills these generators and the complementary factors $J,M,f_i=f/l_i$. Indeed vary either member of each factor pair while keeping the displayed type of complete intersection. Differentiation gives the claim against arbitrary complementary forms: products of the free variation of degree $d-e$ with the double-pole test of degree $2d-6$ span degree $3d-6-e$ for a generator of degree $e$. This argument also works for perturbed linear sections. On the sheet $f_i=D_i u^{d-1}$. Thus
\[
 \Lambda_i(z^j R)=\frac{C}{D_i}b_i^j\operatorname{tr}_U(u^jR). \tag{1}
\]
Indeed initially the factor in front of $b_i^j$ could depend on $i$; summing gives zero on primitive residues since the total class is $2h^2$. For every $0\le j\le d-2$ the trace with $u^j$ is nonzero on a suitable input. The Vandermonde kernel is exactly $(1/D_i)_i$, by Lagrange interpolation. The common scalar $C$ is holomorphic locally and nonzero by independence of the sheets and residue duality; no constancy in the parameters is needed. This argument for the common scalar uses the common binary pencil of sections, not arbitrary independently tilted sections.

## 2. Blocks and grouped germs

For weights $a_i$ modulo constants set $c_j=\sum_i a_i b_i^j/D_i$ for $0\le j\le d-2$. A variation $p=\sum_k z^k p_{d-k}$ is in the period kernel if and only if for each relevant $h\ge0$
\[
 \sum_{k+h\le d-2} c_{k+h}u^k p_{d-k}=0\pmod {u^{d-1-h}}\quad\text{in } A.
\]
This is the perfect $U$ pairing against the spatial part of a $z^h$ test after multiplying the displayed sum by $u^h$. Expand in the free basis. For a basis element of degree $s$, the surviving rows have $0\le h\le s-2$ and columns $0\le k\le d-s$. Hence the rank is
\[
 \sum_{s=2}^d v_s\operatorname{rank} C_s,\qquad C_s=(c_{h+k})_{0\le h\le s-2,\ 0\le k\le d-s}, \tag{2}
\]
with vertical stacking for simultaneous markings. The components in these blocks are freely hit by ambient variations. Degrees $s<2$ contribute nothing.

For a partition with group sizes $m_\nu$, mark every group sum. The evaluation vectors $(P(b_i))_i$ for $\deg P\le d-s$ are precisely the vectors orthogonal to $(b_i^h/D_i)_i$ for $0\le h\le s-2$, by interpolation and dimensions. The group conditions imply these total conditions, and on disjoint groups they have ranks $\min(m_\nu,s-1)$. Thus the stacked rank is
\[
 d-s+1-\sum_\nu(m_\nu-s+1)_+.
\]
Put $h(n)=\binom{n+4}{4}-\binom{n+2}{4}$ for $n\ge0$ (binomials with insufficient top index vanish), $h(n)=0$ for $n<0$. For $1\le m\le d$,
\[
 C(m)=\sum_{s=2}^m(m-s+1)v_s
 =h(m)-1-4m-h(m-d+2)-h(m-d+1).
\]
This follows by multiplying the Hilbert series of $V$ of degrees $(2,d-2,d-1)$ in three variables by $(1-t)^{-2}$ and removing the $s=0,1$ terms. The two subtractions together are $1,6,19$ for $m=d-2,d-1,d$, respectively. The exact grouped codimension is
\[
 R_d-\sum_\nu C(m_\nu),\qquad R_d=C(d)=h(d)-20-4d. \tag{3}
\]
The trivial one-group germ is the whole space.

Here is a check of the geometric equality for every other partition. Vary the hyperplane, the projective integral quadric threefold therein, the projective degree-$m_\nu$ sections of that quadric, and a nonzero product scale in local frames. Require the equation to restrict to that product. The restriction has constant rank $h(d)$ by the hypersurface sequence, and the parameter count is $5+14+1+\sum_\nu(h(m_\nu)-1)$. This gives a smooth incidence. The section divisors may be reducible at the base point; they are relative Cartier divisors on the quadric, and the base products have multiplicity one on their integral components. Their cycle classes are flat and give the group sums. Requiring every grouped divisor to be smooth or integral here would be incorrect.

For a small group $m\le d-3$, its complete intersection $(W,L,\prod_{i\in G}l_i)$ in projective space is infinitesimally fixed at fixed fourfold. The three cofactors have degrees $d-1,d-2,d-m$ and no common projective zero on this intersection by smoothness of the fourfold. They are a regular sequence in the three-dimensional Cohen–Macaulay homogeneous complete-intersection ring. Its homogeneous pieces compute the needed global sections by the Koszul resolution, and no first Koszul syzygy has total degree $d$ (the minimum is at least $d+1$). This argument uses the conormal map and works for the reducible intersection as well.

If all groups are small they fix $W$ and the quadric infinitesimally. Indeed the union of any two central sheets spans the hyperplane, and a quadric on the hyperplane vanishing on the union of more than two sheets is a multiple of $L$: in its quotient by $L$ the distinct $l_i$ are nonassociate prime elements, since the central sections are integral. The same linear conditions apply to variations when the surfaces are fixed. For largest size $d-2$, the remaining sheets fix $W$ and leave at most one projective tangent dimension for the quadric (their product). For largest size $d-1$ the singleton fixes its span $\mathbf P^3$; there is at most one dimension for the containing hyperplane and five for the quadric extension of its fixed projective equation. Once the hyperplane and quadric are fixed, there is no further vertical tangent: differentiating the product identity modulo each $l_i$ forces the variation of its group factor to be divisible by every $l_i$ in that group, hence proportional to that factor. The scale is then fixed too. These fibre bounds compensate exactly the corrections $0,1,6$ above.

Let $c$ denote (3) and $N_{\mathrm{eq}}$ the ambient dimension. The incidence projection consequently has differential rank at least $N_{\mathrm{eq}}-c$, and at most that number by (2). Restrict it to a local slice of this rank. Its smooth image is contained in the common zero germ of $c$ period equations with independent differentials; the two dimensions coincide. The inverse function theorem gives equality, and the remaining equations vanish on the resulting smooth germ. This proves equality even of analytic period schemes, not just a dimension count. It extends [the all-sheet calculation](x-quadric-period-ref.md) with the positive-dimensional projection fibres included.

## 3. A single weight vector and binary apolarity

Let $B=\mathbf C[z,u]$, $n=d-2$, and $\lambda(H)=\sum_i a_i H(b_i,1)/D_i$ on $B_n$. For nonconstant weights this is nonzero. Let $I$ be its graded apolar ideal, so $H\in I_m$ means $\lambda(H B_{n-m})=0$, with all degrees $>n$ included. Its first nonzero degree $r$ is exactly the least degree bound on a pair $P,Q$ with $P(b_i)=a_i Q(b_i)$, not both zero. Indeed for $Q\in I_m$ the evaluation vector $(a_i Q(b_i))$ lies in the degree-$m$ interpolation space by the same orthogonality as in §2. Common zeros are essential. In the degrees in question $Q$ cannot be zero. Homogenize both forms to the same degree.

For completeness, $B/I$ has perfect pairings by construction and one-dimensional socle in degree $n$. The two-variable Koszul complex on $z,u$ over $B/I$ has zeroth and second homology of dimensions one (constants and socle), so the first homology has dimension two by Euler characteristic. It equals $I/(z,u)I$ by the exact sequence with $B$. Thus $I=(Q,R)$, a regular sequence since it is Artinian, of degrees $r,d-r$ by the socle degree formula, with $r\le d/2$. Its Hilbert function gives
\[
 \operatorname{rank} C_s=\min(s-1,d-s+1,r).
\]
In fact the **full** triple-period annihilator in all six variables is $(W,L,M,J)+I$. Inclusion follows from (1) by multiplying by any complementary monomial; binary degree above $n$ dies. The quotient is the complete intersection given by these six generators (the spatial part is free over $\mathbf C[u]$), with socle degree $3d-6$, and the functional is nonzero. Perfect pairing proves equality. At $d=6$, $(v_2,\ldots,v_6)=(5,7,8,7,5)$, giving ranks $32,54,62$.

The proportional-pair case means that the weights are constant except on exactly $r$ indices, for a **minimal** pair with $P$ proportional to $Q$. In the converse direction this gives a proportional minimal pair if that many exceptions equal the minimal degree. For $2r<d$ the first generator is unique up to scale; at $2r=d$ a minimal pair need not be unique, so the existence of one proportional pair does not mean every minimal pair is proportional. For $r=1$ the nonproportional case is a fractional linear transformation of all the distinct roots, without exceptions. Four consecutive cyclic roots have cross ratio $(1+\zeta)^2/(1+\zeta+\zeta^2)=(2+2\cos(2\pi/d))/(1+2\cos(2\pi/d))$ in a suitable ordering. If rational this forces $2\cos(2\pi/d)$ rational, hence an integer by integrality, impossible for $d\ge7$. This last exclusion uses the cyclic root configuration, not arbitrary nearby roots.

## 4. Second derivatives, including the balanced case

For any test whose first derivative vanishes identically as a covector at the point, a smooth germ of the period rank would force its Hessian to vanish on the period tangent space. More precisely, eliminate the independent linear equations analytically; the initial quadratic parts of the remaining such equations cut the tangent cone inside the kernel. A nonzero restriction raises the reduced codimension by at least one.

**Wronskian check.** If $2r\le d-2$, take a tangent $Q B_{d-r}$ and a test $Q C_{2d-6-r}$ with spatial factors and nonzero $\operatorname{tr}_U(u^{2r}BC)$. This is possible by regularity of $u$ before truncation and polynomial multiplication. Differentiate their triple period along the independent motion of root $j$, keeping the binary forms fixed. The common scalar contributes no term at a zero. Subtract $\sum P(b_i)Q(b_i)/D_i$, identically zero by its degree. The derivative of the remaining sum is
\[
 \frac{Q(b_j)(a_j Q'(b_j)-P'(b_j))}{D_j}
 =\frac{(P Q'-Q P')(b_j)}{D_j}.
\]
This also holds at common zeros. A nonzero Wronskian has degree at most $2r-2$, so some such mixed Hessian is nonzero unless the pair is proportional. Moving the roots while also moving the test instead would require accounting for derivative terms. The trace argument with $u^{2r}$ stops at the stated bound.

**Stronger dichotomy.** For all $r$, let $\Lambda^{(4)}$ denote the quadruple-pole period on the weighted class, of degree $4d-6$. Choose a spatial monomial $E$ of degree $2d-4$ with $\operatorname{tr}_V(E)\ne0$, and define on $B_{2d-2}$
\[
 \tau(H)=\frac{\Lambda^{(4)}(HE)}{C\operatorname{tr}_V(E)}.
\]
For $H\in B_{d-1}$ one has the two identities
\[
 3\tau(f_z H)=\lambda(H_z),\qquad 3\tau(f_u H)=\lambda(H_u). \tag{4}
\]
The second is **not** obtained by treating $u$ as absent from $LM+WJ$. Here is a direct proof of both. Factor $E=h E'$ with $h$ spatial linear. Deform the factors to $z-b_i u-s t_i h$; the variation of the equation is $-h\sum t_i f_i$. On sheet $k$ the annihilating complementary product becomes
\[
 D_k\left(u^{d-1}+s u^{d-2} h\sum_{j\ne k}\frac{t_k-t_j}{b_k-b_j}\right)\pmod {s^2}.
\]
In the triple period of $H E'$ substitute $z=b_k u+s t_k h$, then use this complementary-product relation to remove the constant term $H(b_k,1)u^{d-1}$. Only the central period on the first-order remainder is needed. Thus $3\tau((\sum t_i f_i)H)$ equals
\[
 \sum_k\frac{a_k}{D_k}\left[t_k H_z(b_k,1)-H(b_k,1)\sum_{j\ne k}\frac{t_k-t_j}{b_k-b_j}\right].
\]
Take $t_i=1$ and $t_i=-b_i$, using Euler for the latter. This computation works without normalization for every spatial $E$ by linearity, with right side multiplied by $C\operatorname{tr}_V(E)$; in particular it gives zero for $E$ divisible by $u$. It does not extrapolate (1) to tilted sections.

Suppose all the tangent Hessians with zero-linear-part tests vanish. Then
\[
 \tau((I^3)_{2d-2})=0. \tag{5}
\]
Indeed each product of three generators with binary multipliers in that degree, times $E$, can be divided into inputs of degrees $d,d,2d-6$, one ideal generator in each. Their degrees are at most $d-1$, and the remaining binary powers and the spatial monomial can fill the three capacities. Use two tangents and one test. This proves the necessary condition by linearity.

If $2r<d$, (5) gives $\tau(Q^2\cdot)=0$ since the residual degree exceeds the socle degree $d-2$ of $B/I$; also $\tau(QR\cdot)=\beta\lambda$ in degree $d-2$. Write $f_j=A_j Q+B_j R$ for $j=z,u$, possible since $d-1>d-2$. Apply (4) to $QH$ for $H\in B_{d-1-r}$. Perfect pairing gives
\[
 Q_j=3\beta B_j
\]
as actual degree-$(r-1)$ forms, not merely classes; $\beta\ne0$. Euler now gives $Q\mid f$. The $r$ roots of $Q$ are distinct roots of $f$, so its interpolation numerator vanishes at all of them and is proportional to $Q$.

More is forced, ruling out unequal exceptional weights. Reduce $f_j$ modulo $Q$: $(f/Q)Q_j\equiv(3\beta)^{-1}R Q_j$ at each zero of $Q$, where at least one partial is nonzero. Squarefreeness gives $f/Q\equiv(3\beta)^{-1}R\pmod Q$, so $I=(Q,f/Q)$.

If $2r=d$, set $G=(Q,R)^t$. Equation (5) gives a symmetric constant matrix $D$ with $\tau(G_iG_k\cdot)=D_{ik}\lambda$. Put $f_j=G^t v_j$ for vectors of forms of degree $r-1$. Now (4) gives $G_j=3D v_j$ exactly, since $I_{r-1}=0$. The matrix is invertible: a constant left kernel would kill both derivatives of a nonzero constant linear combination of $Q,R$. Euler yields
\[
 f=\frac{r}{3d}G^tD^{-1}G.
\]
This nondegenerate binary quadratic in $Q,R$ factors into two independent combinations over $\mathbf C$. Thus again $I=(U_1,U_2)$ for a factorization $f=U_1 U_2$ into products of disjoint sets of linear sections.

In either case the same binary ideal kills the functional for the indicator of the roots of $U_1$: one generator vanishes on that subset, the other on its complement, and total weights give zero. In degree $d-2$ the quotient is one-dimensional, so our weights are a scalar multiple of this indicator modulo constants by the Vandermonde kernel. Conversely two distinct weights ask exactly for a two-group germ, already smooth by §2. This proves the dichotomy, even at balanced binary rank. It also gives a direct way to falsify attempts to infer smoothness for an arbitrary weighted sum from the rank of one or more group sums.

## 5. The order-six points and a cubic calculation

Normalize the cyclic binary sextic to $f=z^6-u^6$ by a linear change and a common equation scale. In cyclic order the nonzero rational order-six vectors are
\[
 (a,b,b-a,-a,-b,a-b),
\]
by the recurrence of $\Phi_6$. Equivalently the weights at the sixth roots $b_i$ are $A b_i+B/b_i$ with $AB\ne0$ by rational conjugacy. Normalize the functional so $c_0=1,c_4=\gamma=A/B\ne0$, all other $c_j=0$ for $0\le j\le4$. Its binary ideal is
\[
 K=zu,\qquad S=z^4-\gamma u^4,\qquad I=(K,S).
\]
Distinct labels have equal weights exactly when $b_i b_j=1/\gamma$. Thus $\gamma^3=-1$ gives three pairs, $\gamma^3=1$ gives two pairs and two singletons, and otherwise all values are distinct. Since $R_6=96,C(2)=5$, (3) gives the three upper bounds. The simultaneous two-dimensional order-six marking has the two moment rows $c_0,c_4$ separately; (2) gives $2(5+7+8+7)+5=59$ and its binary kernel ideal is $(zu,z^5,u^5)$. Its cyclic spatial rank, like the single one, is $32$.

Here are details proving the stronger lower bounds in the table. They use only necessary equations through order two. Write $I_0=(W,L,M,J)$ and quotient by it using the free spatial basis of §1. The tangent sextics modulo $I_0$ split by binary degree $n$ into binary forms in $I_n$ times lifts of $V_{6-n}$. Call these the $n$-blocks; $2\le n\le6$. For a single marking the restricted obstruction equations include all derivatives of the cubic $p\mapsto\Lambda^{(4)}(p^3)$ on the tangent space: every tangent sextic is also a test with zero first derivative.

We record why the cubic can be computed in these blocks. An input in $(I_0)_6$ paired with two tangent inputs gives zero. If a second input contains a spatial generator, vary the cofactor of the first, preserving the sheets, and differentiate the second generator's annihilation; its possible variation is killed by the remaining tangent. For two binary-ideal inputs, expand the product. By deck character only $z$-exponents $0,4$ modulo six matter. For exponents $\ge5$ the $z$-Jacobian reduction $\Lambda^{(4)}(z^k R)=(k-5)\Lambda(z^{k-6}R)/18$ for spatial $R$ (zero for $k=5$) kills the spatial generator. At exponent $0$ the product contains $u^5$, at exponent $4$ it contains at least one $u$, by $K,S$. For a spatial generator $G$ of degree $e$ one has
\[
 \Lambda^{(4)}(G\cdot u^5\cdot R)=\Lambda^{(4)}(G\cdot z^4u\cdot R)=0
\]
for spatial $R$ of the required degree: allocate $6-e$ spatial factors to the cofactor variation of $G$, and differentiate the identically vanishing triple period on the remaining degree-twelve test, since $u^5$ and $z^4u$ vanish on each sheet in its period quotient throughout that deformation. These arguments also work for the joint kernel with a test annihilated by just the $c_0$ row and divisible by $z$, or just the $c_4$ row and divisible by $u$: for the former the low exponent $0$ is absent, for the latter $z^4u$ is present at exponent $4$. The derivative argument with a second spatial generator uses annihilation for the row being tested.

Products of total binary degree above ten give zero: apply (4) before division by the trace to any degree-ten binary submonomial, absorbing excess $u$ into the spatial factor. In detail, at exponents $0,4,6,10$ with excess $u$ this kills the term, and higher possible exponents die by the $z$-reduction. At total degree ten the only coefficients needed for terms containing $K$ are
\[
 18\tau(z^4u^6)=-\gamma,\qquad 18\tau(z^6u^4)=1,
\]
by (4). For the single cubic a product of three blocks of total degree ten necessarily includes a $2$- or $3$-block, hence $K$. For the joint tests below the same two coefficients suffice by the $z$ or $u$ test factor and the individual character.

Give each block weight $n$, retaining highest weight in each equation. This bounds the dimension of the original homogeneous obstruction cone from above by the dimension for the weight-ten cubic (differentiate first, subtracting the fixed input weight). We also use highest positive weights on affine polynomial systems in fixed fibres below. The justification is the filtered coordinate ring: its associated graded has the same dimension and is a quotient by an ideal containing the selected highest parts. Equivalently one can compare polynomial growth of weighted degree filtrations. Lower-order products of lifted $V$-elements need not be products in $V$; it is specifically the weight-ten part that uses $\operatorname{tr}_V$.

Write blocks $2,3,4$ respectively as
\[
 K a,\qquad K(z b+u c),\qquad K(z^2D+zu E+u^2 F_2)+S G,
\]
where now $a\in V_4$, $b,c\in V_3$, $D,E,F_2,G\in V_2$. These letters are block variables, not the original weights. Put $X=D-\gamma F_2$, $Y=\gamma^2D+F_2$. Up to nonzero rescalings of the high-block variables and an overall factor the cubic is the trace on $V$ of
\[
 t a^2+a(b y+c w)+2a(X E+Y G)
       +2Xbc+E(b^2-\gamma c^2)+G(\gamma^2 b^2+c^2). \tag{6}
\]
Here $y,w\in V_1$ and $t\in\mathbf C$ are independent coordinates from blocks $5,6$: the two coefficient tests on a binary quintic from $K^2 z,K^2u$ are independent, and $K^2$ tests one nonzero linear functional on sextics. Formula (6) follows by selecting powers $6,4$ with weights $1,-\gamma$ in the four triples $(2,2,6),(2,3,5),(2,4,4),(3,3,4)$. All omitted coordinates are free.

If $\gamma^3\ne-1$, the four degree-two variables $X,Y,E,G$ are independent and both $(E,G)\mapsto(E+\gamma^2G,-\gamma E+G)$ and the form $XE+YG$ are nonsingular. There are $8+14+20+7=49$ effective coordinates. If $\gamma^3=-1$, $Y=\gamma^2 X$ and only $E+\gamma^2 G$ is used besides $X$. Diagonalizing $b,c$ by $b\pm\rho c$, $\rho^2=-\gamma$, and changing their dual linear coordinates gives, after renaming,
\[
 t a^2+a(b y+c w)+a(\alpha X^2+\beta Z^2)+X b^2+Z c^2,\qquad \alpha\beta\ne0. \tag{7}
\]
This has $39$ effective coordinates. We bound the critical loci of (6) and (7) by $22$ and $15$ respectively.

## 6. Spatial estimates for the critical loci

Identify the conic with $\mathbf P^1$ and write $P_j$ for its binary forms of ordinary degree $j$. The spatial ring $V$ is the even part, with degrees halved, of
\[
 \mathbf C[p,q]/(H,N),\qquad H=p^4 q^4,\quad \deg N=10,\quad N(1,0)N(0,1)\ne0.
\]
This follows from $(Q_0,A_0^4,N_0)$ and the two simple zeros of $A_0$ on the conic. In particular $V_1=P_2,V_2=P_4,V_3=P_6,V_4=P_8/\langle H\rangle$. Products into $V_5,V_6$ are taken modulo both $H$ and $N$. All dimension bounds below are affine.

**Contractions by $a$.** For $a\ne0$ let $g\le5$ be the least apolar degree of the functional $l_a(P)=\operatorname{tr}_V(aP)$ on $P_8$. This identifies $V_4$ with the hyperplane of functionals killing $H$. Put $r_0=\min(g,3)$ and $k=5-g$. Multiplication by $a$ on $V_1$ has rank $r_0$, on $V_2$ has kernel of dimension $k$, and the condition $ab=0$ in $V_7$ leaves $7-r_0$ dimensions for $b$. For $g\le4$ the middle kernel is $Q_g P_{4-g}$ for a minimal apolar generator $Q_g$; for $g\le3$, $ab=0$ forces $b\in Q_g P_{6-g}$. These statements follow from the binary proof in §3 with socle degree eight.

The gradient in $t$ requires $a^2=0$ in $V_8$. The dimensions of the $a$ strata for $g=1,2,3,4,5$ are at most $1,3,5,6,7$. For $g\le4$, choosing projective $Q_g$ costs $g$ parameters; functionals killing $Q_g P_{8-g}$ and $H$ have dimension $g-1$ unless $Q_g\mid H$, when there are only finitely many choices and the dimension is $g$. For the improvement from seven to six at $g=4$, the middle $5\times5$ catalecticant determinant on this eight-space is a nonzero homogeneous quintic: nonvanishing also follows from the preceding dimension bound. Its hypersurface is irreducible as a set, since the above incidence over the open of quartics not dividing $H$ is irreducible, and the finite exceptional fibres of dimension four cannot account for a component. It cannot contain the nondegenerate quadric $\operatorname{tr}_V(a^2)=0$ as a component, or the quintic would be a power of that quadric. This proves the asserted bound.

We will use one further cut for $g=2,3$. In all the gradient systems below $b^2$ and $c^2$ must be in $aV_2\subset V_6$. For $g=2$ or $3$ this leaves at most **three** dimensions for each of $b,c$. Indeed with $b=Q_g h$, require
\[
 \operatorname{tr}_V(Q_g^3 h^2 P_{4-g})=0.
\]
For $g=3$ at least one nontrivial quadric cuts the four-dimensional $P_3$, since $Q_3^3$ is not divisible by $H$ (that would require both exponents at least two in $Q_3$). Here and below the full binary complete intersection $(H,N)$ has socle degree sixteen and perfect pairing, whose top trace restricts to the one in use. For $g=2$ the quadrics on $P_4$ span at least two dimensions: the kernel in $P_2$ consists of $D$ with $H\mid Q_2^3 D$, of dimension at most one. They have no common linear factor. Otherwise a hyperplane $U'\subset P_4$ satisfies $\operatorname{tr}_V(Q_2^3(U')^2P_2)=0$ by polarization. If $U'$ has no base point then $U'P_2=P_6$: a nonzero annihilating binary functional would have a rank-one catalecticant and hence be point evaluation by §3. Consequently $(U')^2P_2=P_{10}$, impossible. If $U'$ has a base point, $U'=lP_3$ and one needs $H\mid Q_2^3 l^2$, also impossible by the exponents. Two or more independent quadrics with no common linear factor have common zero locus of codimension at least two here. This proves the cut.

**Small squares.** For nonzero $b\in V_3$ with $b^2=0$ in $V_6$ put $\ell=8-\deg\gcd(H,b)$. The dimension at fixed $\ell$ is at most $\ell-1$ for $2\le\ell\le4$ and at most three otherwise. Multiplication by $b$ from $V_2$ to $V_5$ has rank $\ell$ for $\ell\le4$, and at least four otherwise. To see the dimension assertion solve $b^2=N D\bmod H$ with $D\in P_2$. Work on the two length-four jets at $p=0,q=0$, trivializing degrees by a linear form nonzero there. The map $P_6$ to these jets is injective. If $D=0$ then $p^2q^2\mid b$, and fixing its gcd with $H$ gives the first bound. If $D$ is a unit at both points there are only finitely many square roots on the jets. If $D\ne0$ vanishes at a point it must have order two there; it has just one scalar parameter and taking a square root leaves at most one extra jet coefficient. In the latter two cases $\ell=8,7$ respectively. For the multiplication rank, modulo $H$ alone the kernel is divisibility by $H/\gcd(H,b)$, and quotienting further by $\langle N\rangle$ in degree ten costs at most one rank, none when $b$ vanishes at a point.

## 7. Dimension counts for one sextic vector

Use perfect pairing in $V$ to interpret the gradients as equalities in the complementary graded pieces. The variables $t,y,w$ require $a^2=ab=ac=0$. The degree-two gradients give equations $a$ times the degree-two variables plus quadratics in $b,c$, with invertible coefficient matrix on those variables before multiplying by $a$. In particular $b^2,c^2\in aV_2$. With $a,b,c$ and the degree-two variables fixed, $y,w$ each have at most $3-r_0$ free coordinates if $a\ne0$, and $t$ is determined by the $a$-gradient.

**Three pairs, (7).** For $g=5$ this gives dimension at most $7+8=15$. For $g=2,3$, fix $a,b,c$ and take highest ordinary parts in $X,Z,y,w,t$. Then $X,Z$ lie in the $k$-dimensional middle kernel and $\alpha X^2+\beta Z^2=0$ modulo $H$. After factoring the quadratic, either a linear combination vanishes, or the two combinations multiply to a nonzero scalar times $H$, allowing at most two parameters by unique factorization. Hence $(X,Z)$ have dimension at most $\max(k,2)$. Keep $t$ free in this estimate. The resulting bounds are $3+6+3+2+1=15$ and $5+6+2+0+1=14$, using the extra cut of §6. For $g=4$ give $t$ weight two and the other residual variables weight one. Now $X,Z$ are multiples of $Q_4$, and the top $a$-gradient is $\alpha X^2+\beta Z^2+2ta=0$. Unless $Q_4^2$ is proportional to $a$ modulo $H$ this leaves only one parameter, so $6+8+1=15$. If it is proportional and nonzero, $a$ is specified by a projective quartic and a scale, giving at most $5+8+2=15$. If $Q_4^2=0$, $Q_4$ is fixed projectively and the possible $a$'s have dimension at most four, also sufficient.

For $g=1$ fix $a$, give $b,c,X,Z$ weight one, $y,w$ weight two, $t$ weight three. The top equations include $b^2=c^2=0$, $2Xb+ay=2Zc+aw=0$, and the $a$-gradient determines $t$. The triple $(b,X,y)$ has dimension at most seven. If $b=0$ this is $5+2$; otherwise use §6: for $\ell\le4$ it is bounded by $(\ell-1)+(5-\ell+1)+2$, and for larger $\ell$ by $3+(5-4+1)+2$. Here allowing $ay$ loses at most one rank. The other triple obeys the same estimate, giving $1+14=15$. If $a=0$, $b^2=c^2=0$ and $Xb=Zc=0$ exactly. Each nonzero-$b$ pair $(b,X)$ has dimension at most four by §6. If both are nonzero, add seven free high coordinates to get $15$. For one or both zero, take the highest parts with weights two on $b,c,X,Z$ and one on the high variables. The $a$-gradient now requires $\alpha X^2+\beta Z^2=0$. With both zero this leaves at most five dimensions; with one nonzero $b$, a fixed $X$ allows at most a one-dimensional family of $Z$ (its square is prescribed modulo $H$). This completes the bound $15$.

**Other multiplicities, (6).** For $g=3,4,5$ direct fibre counting gives at most $5+6+8=19$, $6+8+4=18$, $7+8=15$. For $g=2$ fix $a,b,c$ and give $t$ weight two and the remaining variables weight one. In the middle kernel of dimension three the four degree-two variables satisfy $XE+YG+ta=0$. This fixes $t$ and cuts at least one further dimension: products of the middle kernel span $Q_2^2 P_4$ modulo $H$, of dimension at least four. Hence the bound is $3+6+11+2=22$.

For $a=0$ or $g=1$, fix $a$ and give $b,c,X,Y,E,G$ weight two, the high variables weight one. The top equations include
\[
 b^2=c^2=bc=0,\quad Xc+(E+\gamma^2G)b=Xb+(-\gamma E+G)c=0,\quad XE+YG=0.
\]
If $b=c=0$ the last equation gives at most twelve dimensions: for a nonzero pair $(X,Y)$ with gcd degree $j$, its parameter space has dimension at most $10-j$, and $XP_4+YP_4$ has dimension $9-j$ before quotienting by $H$, by the single binary syzygy. The zero pair is harmless. Otherwise let $b$ have maximal length $\ell$ after interchanging the roles if needed, and denote its multiplication rank by $m$. In $(X,E,G)$ the two linear equations have rank at least $2m$, by triangularity in the independent combinations $E+\gamma^2G,-\gamma E+G$ and $X$. For $G\ne0$ the last equation leaves at most one dimension for $Y$, hence at most $16-2m$ dimensions for all four variables. For $G=0$ and $X,E$ both nonzero their product must be a multiple of $H$, giving at most $2+5$ parameters; if one vanishes the other has at most $5-m$ free coordinates, plus five for $Y$. These bounds give at most $8,10,12$ for the four variables according as $\ell\ge4,\ell=3,\ell=2$. Add at most $6,4,2$ for $b,c$ respectively. Including seven high coordinates and at most one for $a$ gives $22$ as claimed.

These two critical-locus bounds yield the reduced lower bounds $54+39-15=78$ and $54+49-22=81$. No assertion that the initial cones are themselves reduced is required.

## 8. Joint order-six lower bound

For clarity, the joint obstruction can be treated using two rows rather than a generic scalar combination. The central joint tangent modulo $I_0$ has blocks $2,3,4$ as in §5 with $G=0$, followed by arbitrary blocks $5,6$. For the $c_0$ row use tests divisible by $z$; for $c_4$ use tests divisible by $u$. These annihilate the first derivatives separately. At weight ten, for a test of binary degree $m$ and spatial degree $6-m$, the first row sees the coefficients of $p^2$ of binary degree $10-m$ with $z$-exponents $6-m,\ldots,5$ and the second sees $5-m,\ldots,4$, by (4). They vanish in $V_{2+m}$ by perfect pairing. In particular the following selected equations suffice.

Write the internal four coefficients of block five, in descending $z$-exponents $4,3,2,1$, as $y_1,\ldots,y_4\in V_1$, and the three coefficients of block six of exponents $4,3,2$ as $t_1,t_2,t_3$. Denote the coefficient lists $(b,c),(D,E,F_2),(y_i)$ by $B_1,B_2,B_3$. With ordinary convolution of lists the equations are
\[
 a^2=0,\quad aB_1=0,\quad 2aB_2+B_1^2=0,\quad aB_3+B_1B_2=0,
\]
\[
 2a(t_1,t_2,t_3)+\operatorname{middle}_3(2B_1B_3+B_2^2)=0.
\]
Here $\operatorname{middle}_3$ drops the two ends of a length-five list. Thus there are $8+14+15+12+3=52$ effective coordinates. For $g\ge2$ the bounds of §6 and the linear systems successively in $B_2,B_3,(t_i)$ give at most $3+6+9+4=22$ for $g=2$, $5+6+6=17$ for $g=3$, and at most $6+8+3=17$ or $7+8=15$ otherwise.

For $g=1$ fix $a$ and give $B_1,B_2$ weight two, $B_3$ weight one, $(t_i)$ weight four. Then $b^2=c^2=0$, and $DE,EF_2,E^2+2DF_2$ lie in the line of $a$ modulo $H$, with the $t_i$ determined. That line is the degree-eight socle jet at one of the two points: the degree-one apolar generator $l$ divides $H$, and $a l=0$ modulo $H$ by the perfect binary pairing on the full $(H,N)$ ring (pair against $P_7$). Hence these three products vanish modulo $H/l$, of multiplicities $3,4$ in some order. If $E=0$, the condition on $D F_2$ gives at most five dimensions: either one factor is zero or the two fixed-point vanishing orders consume at least seven out of ten coefficients. If $E\ne0$, at a point of multiplicity $j=3,4$ an order $e<j/2$ would force both $D,F_2$ to have orders at least $j-e$, so $E^2+2DF_2$ could not vanish to order $j$. Thus $E$ is a multiple of $p^2 q^2$, and $D,F_2$ each have at most two parameters. This gives the bound $1+6+5+12=24$.

For $a=0$ use the same weights on $B_1,B_2,B_3$ and leave all three $t_i$ free. The three middle products now vanish modulo $H$ itself. For $E\ne0$ the preceding order argument leaves only three parameters for $D,E,F_2$; for $E=0$ with both other entries nonzero, their product is a scalar multiple of $H$, giving two. On either remaining coordinate axis, $B_1 B_2=0$ requires the surviving entry to kill both $b,c$. If one is nonzero, multiplication by it has rank at least two by §6, leaving at most three parameters; if both are zero five suffice. Thus at most $6+3+15=24$ dimensions occur. The joint reduced codimension is at least $59+52-24=87$. The all-sheet germ of codimension $96$ supplies the opposite bound.

All these statements are local on the full equation open. The affine equation space has dimension $462$ at degree six; projectivization or removal of coordinate directions does not turn an infinitesimal rank into a reduced codimension. The arguments use actual smooth projective fourfolds and their marked residues, not a K3 period model, and impose no claim at a singular fourfold parameter.

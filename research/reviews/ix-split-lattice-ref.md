# IX.86b · Split products: integral lattices, simultaneous periods and intermediate covers

Read with [IX.86](../proofs/ix-split-products.md) and [IX.86a](ix-split-propagation-ref.md).
All parameter spaces below are **ordered affine spaces of forms**, with independent coefficients, over $\mathbf C$. The period proof of middle-degree Hodge exhaustion does not use the large-monodromy assertion. Only the all-powers application in §6 uses it. In particular, specializing to a Fermat equation in §§1–4 is not an assumption that all Hodge classes of that equation are known.

## 1. The two families and one smooth specialization

Let $d\ge4$ and let $a=(a_1,\ldots,a_u), b=(b_1,\ldots,b_v), c=(c_1,\ldots,c_s)$ be positive partitions of $d$. Write $P=\prod_i p_i$, $Q=\prod_j q_j$, $R=\prod_k r_k$ for the corresponding products. Consider

* $F=P+Q+R$ in six variables, with all factors free; or
* $F=P(x)+Q(x)+w^d-A(x)^m$ with five base variables $x$, $m\mid d$, $n=d/m$, $\deg A=n$. Here $s=m$, $c=(n,\ldots,n)$, $r_k=w^n-\zeta_m^k A$, with $k$ running modulo $m$.

Let $B$ be the full smooth-equation open, $X=(F=0)\subset\mathbf P^5$, $h=c_1(\mathcal O_X(1))$, $H=h^2$, $Z_{ijk}=(p_i,q_j,r_k)$ and $e_{ijk}=a_i b_j c_k$. Write $U=u-1$, $V=v-1$, $S=s-1$, $l=UVS$. Then on every smooth fibre the lattice
$$
\Lambda=\mathbf ZH+\sum_{ijk}\mathbf Z[Z_{ijk}]
$$
is saturated, of rank $1+l$, with just the relations
$$
\sum_i Z_{ijk}=b_jc_kH,\qquad \sum_j Z_{ijk}=a_ic_kH,\qquad \sum_k Z_{ijk}=a_ib_jH.                 \tag{1}
$$
It is precisely the integral fixed part, even for any finite-index subgroup of the ordered monodromy. On a **very general** fibre it is the entire integral degree-four Hodge lattice. The nonmiddle cohomology is rationally algebraic; integral algebraicity in degree six needs a curve-index argument, not supplied by degree four alone.

**Scope of the cycle notation.** If all lengths are at least two, then for each label the six forms
$$
(p_i,P/p_i,q_j,Q/q_j,r_k,R/r_k)                                    \tag{2}
$$
have no common projective zero, by smoothness. Here the quotient sign always means the product of the other factors. These positive-degree forms are a regular sequence. In particular each triple is a proper complete intersection, with its scheme multiplicities, and is flat in the family by the relative complete-intersection criterion. The sums in (1) are the products of the two remaining divisor classes: take the Cartier divisor of the product on the complete intersection of those two equations in projective space. This also proves (1) in Chow.

If a length is one, all labels are ambient by (1), and the smooth open still contains the smooth specialization below. On every fibre one can use the product of the other two divisor **classes**, equivalently the Gysin restriction of the universal label. The actual loci are the indicated CIs on the proper-intersection open, in particular very generally. They need not be proper on every smooth member: if $P$ is a single factor and $q_1=r_1=L$ in the ordinary case, general $P$ still gives a smooth $X$, but $(P,q_1,r_1)$ is then a divisor. Likewise $m=1$ permits the branch to be arbitrary and $p_1=q_1$. This is a reason to distinguish a fibrewise scheme from a relative cycle class. On the smooth **total** family the relations follow by the same products, since the evaluations of distinct coefficient slots at a point are independent (see §7).

**Grouping.** Use the signed Fermat point
$$
x_0^d-x_1^d+x_2^d-x_3^d+w^d-z^d=0.                               \tag{3}
$$
Group the $d$ roots of each binary difference into blocks of the prescribed sizes. In the cyclic case set $A=z^n$; the blocks in the last pair are the fibres of $\mu_d\to\mu_m$, $\xi\mapsto\xi^n$. This works for $m=1$ as well: there is one block of size $d$, not $d$ surviving independent labels. The point (3) is smooth, every grouped CI is proper there and its cycle is the sum of the corresponding planes, each once. This uses the disjoint coordinate pairs and the distinct linear factors; the grouped surfaces need not themselves be smooth. The smooth open is connected. More generally multiplying the factors in each block, and in the cyclic case taking the $n$-th power of a linear form for $A$, maps the full linear split smooth family into the required parameter space without changing its equation.

For the **single coordinate matching** in (3), [Degtyarev–Shimada, Corollary 1.6](https://arxiv.org/html/1405.4683v3#S1.Thmtheorem6) gives primitivity and rank $1+(d-1)^3$ of the plane span in integral homology. This is not their conjecture about the union of all matchings. $H$ belongs to the span by summing one index. Put $L_t=\mathbf Z^t/\mathbf Z\mathbf1$. Modulo $H$ the plane span is $L_d^{\otimes3}$: the index sums give a surjection from this free group of the correct rank, hence an isomorphism. The map $L_u\to L_d$ sending a basis class to the sum over its block is split injective over $\mathbf Z$: restrict a coefficient vector to one chosen representative per block. The same holds for both other maps, hence for their tensor product. Thus
$$
\Lambda/\mathbf ZH\simeq L_u\otimes L_v\otimes L_s                                      \tag{4}
$$
is a direct summand of the full plane span modulo $H$. This proves saturation, and the basis $H,Z_{ijk}$ with $i<u,j<v,k<s$ proves that (1) is complete. Integral transport proves the assertion on the whole smooth open, with the singleton convention above. Alternatively $H$ alone is primitive by integral weak Lefschetz in homology. In particular no primitivity of the whole Hodge group of the Fermat fibre is being invoked.

## 2. Gram matrix, primitive index and all elementary divisors

Write
$$
K_a=d\operatorname{diag}(a)-aa^t,\qquad Z^0_{ijk}=Z_{ijk}-\frac{e_{ijk}}dH.
$$
The following formulas include the cyclic partitions:
$$
 H^2=d,\qquad H Z_{ijk}=e_{ijk},\qquad
 Z^0_{ijk}Z^0_{i'j'k'}=\frac1d(K_a)_{ii'}(K_b)_{jj'}(K_c)_{kk'}.    \tag{5}
$$
Thus the ordinary label pairing is obtained by adding $e_{ijk}e_{i'j'k'}/d$. For planes at (3), with respectively $0,1,2,3$ matching indices, the pairings before primitive projection are $0,1,2-d,d^2-3d+3$. Indeed meeting in a point is transverse in the fourfold. On a common line the excess line bundle has degree $(3-d)-1$, from $c(N_{\mathbf P^2/X})=(1+h)^3/(1+dh)$ and the line normal inside the other plane. The same formula gives the self-intersection. Equivalently the primitive pairing is the product of the three entries of $dI-\mathbf1\mathbf1^t$, divided by $d$. Summing over the blocks gives (5). In particular the primitive square of one label of degrees $a_i,b_j,c_k$ is $e_{ijk}(d-a_i)(d-b_j)(d-c_k)/d$.

Let $M$ be the **projected** lattice of the $Z^0$, a rationally valued lattice, not in general the integral primitive lattice. Set $g_a=\gcd_i a_i$ and similarly for $b,c$, and $g=\gcd(d,g_a g_b g_c)$. Then
$$
\begin{aligned}
D_M&=d^{-l}(d^{u-2}\textstyle\prod a_i)^{VS}
(d^{v-2}\textstyle\prod b_j)^{US}(d^{s-2}\textstyle\prod c_k)^{UV},\\
\operatorname{disc}\Lambda&=d D_M,\qquad
\operatorname{disc}\Lambda_0=(d/g)^2 D_M,\quad \Lambda_0=\Lambda\cap H^\perp.             \tag{6}
\end{aligned}
$$
In fact the matrix of $M$ is $d^{-1}K'_a\otimes K'_b\otimes K'_c$ deleting the last row and column of each matrix. The determinant lemma gives $\det K'_a=d^{u-2}\prod a_i$, also $1$ for the empty matrix. Orthogonalizing against $H$ gives the first discriminant. Under (4), $\Lambda_0$ is the kernel of the map on label coefficients $x\mapsto\sum x_{ijk}e_{ijk}/d\pmod{\mathbf Z}$. Its image has order $d/g$, which gives the second discriminant. In particular $[\Lambda:\mathbf ZH\perp\Lambda_0]=d/g$. If $l>0$ the primitive integral generator in the direction of one $Z^0$ is $d Z^0/\gcd(d,e)$: omit other indices to include the given label in a basis. By unimodularity the orthogonal complement of $\Lambda$ in $H^4(X,\mathbf Z)$ has the discriminant group of $\Lambda$ with the opposite discriminant pairing.

A useful smaller lattice is $E_a\otimes E_b\otimes E_c\subset\Lambda_0$, where $E_a=\ker(a^t:\mathbf Z^u\to\mathbf Z)$ maps into $L_u$. The image is the kernel of $a^t\bmod d$, of index $t_a=d/g_a$. Its tensor index in $\Lambda_0$ is $t_a^{VS}t_b^{US}t_c^{UV}/(d/g)$. Indeed take a basis in each $L$ making the degree row vanish except at the first coordinate (apply Bézout to the row omitting its last entry). In these coordinates $E_a$ multiplies the first basis vector by $t_a$ and leaves the rest, and the condition for $\Lambda_0$ just multiplies the first triple by $d/g$. This also describes the whole glue quotient. Ordinary unweighted differences need not be primitive classes when the degrees differ.

**Smith rule for arbitrary partitions.** The following local version gives the group, not just its order. For a prime $p$ put $\delta=v_p(d)$, $\alpha=\min_i v_p(a_i)$, and write $\beta,\gamma$ for the other minima. Form a list of $U$ exponents for $a$ as follows.

* If $\alpha=\delta$, drop one entry of minimal valuation and use $\delta+v_p(a_i)$ for all remaining entries.
* If $\alpha<\delta$, drop two entries of minimal valuation, append one distinguished entry $2\alpha$, and use $\delta+v_p(a_i)$ for the remaining ordinary entries.

Do this in all three groups. For each triple **other than a triple of three distinguished entries**, take the sum of its exponents minus $\delta$. Include it in both lists for $\Lambda$ and $\Lambda_0$. If there is no triple of three distinguished entries, append $\delta$ to the list for $\Lambda$ only. If there is such a triple put $\epsilon=\alpha+\beta+\gamma$; append
$$
\begin{array}{c|c}
\Lambda & \min(\delta,\epsilon),\quad 2\epsilon-\min(\delta,\epsilon)\\
\Lambda_0 & 2\epsilon-\delta+2\max(\delta-\epsilon,0).
\end{array}                                                        \tag{7}
$$
An exponent $h$ denotes a $\mathbf Z/p^h$ in the primary discriminant group; $h=0$ contributes nothing.

Here is a proof over $\mathbf Z_p$. Write $a=p^\alpha a'$, $d=p^\alpha D$. If $D$ is a unit, use representatives $a'^t x=0$ of $L_u$; the diagonal form with entries $a'_i$ splits the line $\mathbf1$ of unit norm $D$. On the complement the form $K_a$ is $p^{2\alpha}D$ times that diagonal form restricted to the complement. This proves the first list with degree zero on its representatives. If $D$ is a nonunit, at least two $a'_i$ are units since they sum with the others to $D$. Choose the first such index. Its basis vector has $K_a/p^{2\alpha}$-norm $a'_1(D-a'_1)$, a unit. The orthogonal complement has unique representatives with $x_1=0$ and $\sum_{i>1}a'_ix_i=0$: subtract $x_1\mathbf1$. Now $\sum_{i>1}a'_i=D-a'_1$ is a unit, so the previous diagonal argument applies on the remaining coordinates. This gives the second list and exact degree zero except on the distinguished line. Tensor the orthogonal blocks and use (5); Smith exponents add on tensor products. For the all-distinguished block the only remaining issue is its coupling to $H$. Choosing the three original entries $a_*,b_*,c_*$ and $e=a_*b_*c_*$, the determinant of that two-by-two block is $e(d-a_*)(d-b_*)(d-c_*)$, of valuation $2\epsilon$. Its lower right entry is
$$
 e\{d^2-d(a_*+b_*+c_*)+a_*b_*+a_*c_*+b_*c_*\}.
$$
Thus its first exponent is $\min(\delta,\epsilon)$ by the entries $d,e$. The primitive projection on that line has valuation $2\epsilon-\delta$ for its norm and its coefficient must be divisible by $p^{\max(\delta-\epsilon,0)}$. This proves (7), without diagonalizing symmetric unit blocks at $2$.

For three full linear groups this simplifies to
$$
 A_\Lambda\simeq(\mathbf Z/d)^{3(d-2)^2}\oplus(\mathbf Z/d^2)^{(d-2)^3},\qquad
 A_{\Lambda_0}\simeq A_\Lambda\oplus\mathbf Z/d,                       \tag{8}
$$
where $A_L=L^\vee/L$ denotes the discriminant group, not a claim of orthogonal splitting of discriminant forms. For a sextic the two discriminants are $6^{176}$ and $6^{177}$, with primitive rank $125$.

## 3. The simultaneous period ideal and the actual germ

Use $D=d-2$, $T=\mathbf C[x_0,\ldots,x_5]$, $T_i=0$ for $i<0$. For a middle class $\alpha$ of type $(2,2)$ write
$$
 \lambda_\alpha(M)=\int_\alpha\operatorname{Res}\frac{M\Omega}{F^3},\qquad M\in T_{3D}.
$$
This ignores the ambient part. By the [hypersurface residue theorem](https://translations.thosgood.net/hodge-theory/hodge-theory-iii/9.2-hodge-theory-of-smooth-hypersurfaces-following-Griffiths.html), it factors through the Jacobian quotient, and the period map on primitive $(2,2)$-classes is injective. In the normalization of [Villaflor Loyola, Theorem 1.2](https://arxiv.org/html/1812.03964v5#S1.Thmthm2), the exact value for a label is $(2\pi i)^2(d-1)^6 c_M/2$, with
$$
 M\det\operatorname{Jac}(p_i,P/p_i,q_j,Q/q_j,r_k,R/r_k)
 \equiv c_M\det\operatorname{Hess}(F)\pmod{(\partial F)}.           \tag{9}
$$
The formula for nonreduced CIs also follows by continuity from proper smooth CIs, varying the six forms of (2). The annihilator $I(\lambda)_t=\{v\in T_t:\lambda(v T_{3D-t})=0\}$ for a single nonambient label is the ideal of the six entries of (2). Indeed the defining factors annihilate by the middle residue restriction, and the complementary ones by replacing one factor by its cofactor, which negates the primitive class by the residual divisor identity. The quotient is Gorenstein of socle degree $3D$; the period is nonzero by (5). See also [Kloosterman, Theorem 1.1 and §4](https://arxiv.org/html/2104.14845v2), and the individual-CI argument in [PS3](../proofs/iv-period-square.md). Consequently the full period rank of a single label in the degree-$d$ equation space is the coefficient of $t^d$ in $\prod_{f\ \text{in (2)}}(1+\cdots+t^{\deg f-1})$.

For the **whole labelled lattice** the intersection of the period ideals in every degree is exactly
$$
 J=J_P+J_Q+J_R,\qquad J_P=(P/p_i:i=1,\ldots,u),                     \tag{10}
$$
and analogously for the other groups. In the singleton case take the unit ideal, as all periods are zero. Otherwise put
$$
 B_a(t)=\frac{1-\sum_i t^{d-a_i}+(u-1)t^d}{(1-t)^2}.
$$
Then $T/J$ is Artinian level of socle degree $3D$ and type $l$, with Hilbert series $B_aB_bB_c$. Here is a proof valid even at special smooth equations. Distinct factors in each group are pairwise coprime: a common divisor of two, together with two chosen factors of each other group, has a projective zero by height, making $X$ singular. The same argument excludes a zero factor. The resolution of $T/J_P$ is
$$
 0\to T(-d)^{u-1}\to\bigoplus_i T(a_i-d)\xrightarrow{(P/p_i)}T\to T/J_P\to0,
$$
with columns $p_i e_i-p_u e_u$. Indeed reduction of a syzygy modulo $p_i$ forces its $i$-th entry to be divisible by $p_i$. The quotient is Cohen–Macaulay of codimension two. Take the tensor of the three resolutions first in disjoint copies of the variables. The quotient is Cohen–Macaulay of dimension twelve; the twelve linear differences identifying the three copies are a system of parameters, since a common projective zero of (10) is a singular point. They form a regular sequence, so the specialized tensor resolution is exact, still minimal. Its last term is $T(-3d)^l$, proving the socle and series assertions (the top Koszul homology is the socle shifted by six).

Every label annihilates $J$. Their periods span the dual of its entire top piece by (4), (5) and residue injectivity. Every nonzero graded ideal of an Artinian graded algebra meets the socle. This proves (10). At the binary specialization the same two-variable resolution gives $B_a$ for the individual binary quotient, zero above degree $D$ and of dimension $U$ there. These facts include the zero quotient for $u=1$.

Differentiate the pole-two periods: the first derivative in direction $v$ is $-2\lambda(vM)$ for $M\in T_{2d-6}$. Lower poles give zero by type. Hence the joint period tangent is $J_d$. It is exactly the differential image of varying all factors **independently**. The simultaneous Hodge germ in the full equation space is therefore smooth, of codimension $[t^d]B_aB_bB_c$, and equals the local product-family image. Indeed restrict the parameter source to a linear slice mapping injectively onto this tangent, use the analytic rank theorem on the slice, and bound the Hodge germ above by independent period equations cutting out a smooth germ of the same dimension. This proves equality as germs, not just equality of tangent spaces.

For the cyclic presentation, the full-equation calculation uses the independent product deformation of the third group. In the **cyclic equation space** the additional observation is
$$
 J_R=(w^n,A)^{m-1},\qquad J\cap\mathbf C[x]=J_x=(P/p_i,Q/q_j,A^{m-1}).        \tag{11}
$$
Expand $(w^d-A^m)/(w^n-\zeta_m^k A)$ and invert the Fourier matrix; the second equality follows by setting $w=0$. The branch-family differential is exactly $(J_x)_d$, so the same argument proves equality of the simultaneous Hodge germ in that space with the cyclic product-family image. The codimension there is
$$
 [t^d]B_a(t)B_b(t)\frac{1-t^{d-n}}{1-t}.                              \tag{12}
$$
Indeed the two codimension-two resolutions and the principal ideal of $A^{m-1}$ meet properly in five variables by (11) and smoothness; use the same diagonal argument. The formula gives zero for $m=1$. Neither smooth-germ assertion says that an arbitrary single linear combination of all labels has this same germ.

## 4. A direct period proof of exhaustion, including partially split cyclic families

A very general rational Hodge class is Hodge by continuation on the universal cover: apply [Cattani–Deligne–Kaplan](https://arxiv.org/abs/alg-geom/9402009) to integral classes after clearing denominators, excluding the countably many proper images of Hodge-locus components. The dominant components give locally flat Hodge sections at very general points; the filtration equations continue by the identity theorem. Transport such a class to (3), subtract its ambient part, and call its pole-three functional $\lambda$.

**Ordinary.** Its first derivative tests give $\lambda(J_d T_{2d-6})=0$. As $J$ is generated in degrees at most $d$, this is $\lambda(J_{3D})=0$. Section 3 identifies this annihilator space with the span of the label periods. This argument actually works at any smooth point of the ordered family.

**Cyclic.** The first derivatives along $P,Q$ test, for each $1\le j<d$, the functional on base forms
$$
 \lambda_j(M)=\lambda(w^{j-1}M),\qquad \deg M=3d-5-j.
$$
They force it to factor through the two binary quotients by $J_P,J_Q$: a derivative $(P/p_i)B_{a_i}$ can be multiplied by $w^{j-1}T_{2d-5-j}(x)$, and products span the entire required degree since $2d-5-j\ge0$. The same holds for $Q$. Consequently a monomial with nonzero period has degrees at most $D$ in each of the first two pairs.

In the Jacobian ring of (3) each individual exponent is at most $D$. Conjugation on its middle monomial lines replaces each exponent $e$ by $D-e$. In fact the diagonal $d$-th roots act with characters given by the exponents plus one, including the volume character; all these characters are distinct and taking the inverse gives exactly the stated replacement. The nonzero middle residue projections span the respective lines. The transported class is real, so a nonzero period implies a nonzero period on the complementary monomial. Thus both binary degrees must be **exactly $D$**, and the $z$-degree is exactly $E=d-j-1$. At this stage each $j$ contributes at most $UV$ dimensions. Conjugation is important: for a different $z$-degree the following reduction coefficient would be different.

**The missing tests when $n\nmid j$.** Fix a surviving monomial $w^{j-1}z^E M_0$ with $M_0$ in the first two pairs of bidegree $(D,D)$. Put $b=\lceil j/n\rceil$, so $1\le b\le m$ and $nb-j-1\ge0$ if $n\nmid j$. Vary $A=z^n+tB$ with $B$ an arbitrary degree-$n$ base form. Use the pole-two numerator $w^{j-1}T$, $\deg T=2d-5-j$. The coefficient of $t^b$ in the period vanishes. It is linear in the product $TB^b$; by polarization such products span the whole degree. Take a linear combination with
$$
             TB^b=z^{nb-j-1}M_0.
$$
In this equality the left denotes the chosen linear combination. This has the correct degree $2d-5-j+nb$. In the expansion of $F_t^{-2}$ the term using $k$ copies of $(z^n+tB)^m-z^d$ has scalar
$$
 (k+1)[u^b]\big((1+u)^m-1\big)^k
$$
and numerator $w^{j-1}z^{kd-nb}TB^b=w^{j-1}z^{(k-1)d+E}M_0$, at pole $k+2$. This calculation includes **all** powers of $z$ in $B,T$ before differentiating. As $F_z=-dz^{d-1}$, reduction at one step replaces $z^{E+hd}$ at pole $h+3$ by $-(E+1+(h-1)d)z^{E+(h-1)d}/(d(h+2))$ at pole $h+2$. Thus the multiple of the target period after $k-1$ reductions is $(-1)^{k-1}(1-j/d)_{k-1}/(3)_{k-1}$, in rising-factorial notation. The sum of the scalar multipliers is
$$
 [u^b]\sum_{k\ge1}\frac{2(-1)^{k-1}(1-j/d)_{k-1}}{k!}\big((1+u)^m-1\big)^k
 =\frac{2d}{j}\binom{j/n}{b}\ne0.                                    \tag{13}
$$
The identity is the binomial series of $(1+((1+u)^m-1))^{j/d}-1$. This is a Gauss–Manin Taylor coefficient on a fixed local tube, not the iterated leading infinitesimal symbol. It kills the target period. One can choose the smaller of $j,d-j$ by conjugation, so derivatives through order $\lceil m/2\rceil$ suffice. When $m=1$ already the first-order coefficient is $2$; when $n=1$ there is no missing character.

Only $j=n,2n,\ldots,(m-1)n$ remain. The dimension is bounded above by $UV(m-1)$ and this is attained by the independent labels. Thus the transported rational primitive class lies in their rational span (complex span suffices by scalar extension). Saturation proves the very-general integral statement in §1.

**Finite orbits and fixed part.** This can be proved without any assertion about the number of vanishing orbits. Pass to a finite étale cover of the smooth parameter space and apply [Deligne, Théorie de Hodge II, §4.1](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf) to the fixed part. It is a constant Hodge structure. At (3) no nonzero $(4,0)$ or $(3,1)$ vector can belong to such a part. Indeed its numerator $f$ in the Fermat Jacobian quotient has degree at most $2D-2$, and its infinitesimal Hodge variation is multiplication by the parameter tangent, up to a nonzero scalar. In the ordinary case $fJ_d=0$ implies that $f$ pairs trivially with the entire complementary degree $6D-\deg f$: this degree exceeds the top $3D$ of $T/J$, and the ideal is generated in degrees at most $d$. Gorenstein duality gives $f=0$. In the cyclic case expand $f=\sum w^i f_i(x)$. In the five-variable capped quotient each $f_i$ kills $(J_x)_d$ and hence pairs trivially with degree $5D-\deg f_i$, which exceeds the top $2D+d-n-1$ from (12). Again each $f_i=0$. Unit ideals cause no exception. Conjugation leaves only type $(2,2)$; the persistent-class argument above applies to every rational vector in that part. Every finite-index subgroup corresponds to such a cover, and all labels are flat on the ordered base. This proves the asserted equality even for vectors of finite orbit.

**Dimension range of this argument.** The same middle-degree proof works in dimension $2k$ with $k+1$ product groups in $2k+2$ variables, or $k$ base product groups and $w^d-A^m$, whenever $(k-1)(d-2)\ge2$. The plane theorem of Degtyarev–Shimada is already in these dimensions. Each binary quotient still has top $D$ of dimension one less than its group length. Use the middle pole $k+1$, test pole $k$, base test degree $kD-2-(j-1)\ge0$, and replace the $2$ in (13) by $k$: the expansion coefficient $\binom{k+i-1}i$ times $1/(k+1)_{i-1}$ equals $k/i!$. Thus the very-general integral middle rank is one plus the product of the decremented lengths. No higher-dimensional monodromy density is required for this consequence.

## 5. Exact integral descent to all intermediate fourfolds

For the cyclic family let $r\mid d$, $q=d/r$, $g_r=\gcd(r,m)$, and put
$$
 Y_r=(y^r=A^m-P-Q)\subset\mathbf P(1,1,1,1,1,q),\qquad
 f_r:X\longrightarrow Y_r,\quad y=w^q.
$$
This is a smooth projective fourfold on the same open: it misses the weighted vertex, and the branch $D_0=(A^m-P-Q=0)\subset\mathbf P^4$ is smooth. The hyperplane class on $Y_r$ means pullback from $\mathbf P^4$. The degree-$q$ map is the quotient by $G=\mu_q$, acting freely away from the ramification copy of $D_0$.

In fact, for **any smooth branch of degree $d$**, without product hypotheses,
$$
 f_r^*:H^4(Y_r,\mathbf Z)\xrightarrow{\sim}H^4(X,\mathbf Z)^G,\qquad
 (f_r^*a,f_r^*b)_X=q(a,b)_{Y_r}.                                   \tag{14}
$$
For injectivity, $D_0\subset Y_r$ is ample (class $qh$), so $H_3(D_0,\mathbf Z)\to H_3(Y_r,\mathbf Z)$ is onto by weak Lefschetz. It factors through $H_3(X,\mathbf Z)=0$. Thus $H^4(Y_r,\mathbf Z)$ is free by universal coefficients, and $f_{r*}f_r^*=q$ proves injectivity and the form statement.

For surjectivity use the Borel space $X_G$. Every invariant lifts to $H^4(X_G,\mathbf Z)$: in the Serre spectral sequence all differentials out of $(0,4)$ have zero target, since $H^1(X)=H^3(X)=0$, $H^2(X)=\mathbf Zh$ with trivial action, and a finite cyclic group has zero odd cohomology with trivial integral coefficients. On $D_0\times BG$ the lift differs from a class of $D_0$ by a combination of $h\tau,\tau^2$, where $\tau$ generates $H^2(BG,\mathbf Z)$. Here $H^*(D_0,\mathbf Z)$ is free and $H^2(D_0)=\mathbf Zh$ by Lefschetz and duality. Subtract these two classes globally, taking $h$ from the projection to $\mathbf P^4$; the ordinary fibre restriction is unchanged. The map of pairs
$$
 (X_G,D_0\times BG)\to(Y_r,D_0)
$$
induces an isomorphism on relative integral cohomology: replace the ramification locus by an invariant tubular neighbourhood, excise a smaller one, then the action is free and the Borel-to-orbit map is a homotopy equivalence on the remaining pair. The long exact sequences now give descent. Explicitly the boundary of the class on $D_0$ vanishes downstairs by the relative isomorphism, so extend it to $Y_r$; the remaining difference upstairs lifts from relative cohomology and hence descends as well. This proves (14), including primes dividing $q$.

At very general parameters the integral Hodge lattice of $Y_r$ therefore has rank $1+UV(g_r-1)$ and is generated by $h^2$ and
$$
 C_{ijk}=(p_i=q_j=0,\ y^{r/g_r}=\zeta_{g_r}^k A^{m/g_r}).              \tag{15}
$$
Indeed their pullbacks sum the original labels over $k\bmod g_r$. The $G$-orbits on the $m$ indices are these congruence classes. A coefficient vector invariant modulo the diagonal in $L_m$ is invariant before quotienting: its permutation difference has coordinate sum zero, so cannot be a nonzero constant vector. Apply this in any integral basis of $L_u\otimes L_v$ in (4), then restore $H$. This proves exact generation without averaging denominators. Equations (1) hold with third length $g_r$, third weighted degree $d/g_r$ in the first two sums. The same span is saturated and the fixed part on every smooth fibre. The pairing has $H^2=r$, $HC_{ijk}=a_i b_j r/g_r$, and primitive matrix
$$
 \frac1r K_a\otimes K_b\otimes K^{(r)}_{(r/g_r,\ldots,r/g_r)},         \tag{16}
$$
where the first two $K$'s still use $d$, and the superscript replaces $d$ by $r$ in the third. This follows by grouping the last index in (5) and dividing by $q$. In particular the intermediate degree, not the branch degree, enters the hyperplane square. For $g_r=1$ all labels are ambient; $r=1$ recovers $\mathbf P^4$.

## 6. A mixed all-powers consequence for one branch

Here use the separate connected-monodromy calculation: the moving characters of $X$ have the product of their $SL$ factors, with opposite indices contragredient and the sign factor orthogonal. For one very general branch from this family, **rational HC holds for every mixed power**
$$
                         \prod_{p\mid d,\ p\ \mathrm{odd\ prime}}Y_p^{k_p}
                                                                        \tag{17}
$$
with arbitrary nonnegative exponents. The branch is the **same** in every factor, not independently varied. For example a sextic gives all powers of its cyclic triple-cover fourfold, including when that cover has a large fixed lattice. More generally the argument gives all tensor powers and mixtures of the exact-order $p^{a_p}>2$ deck summands of $X$, choosing at most one power of each prime (including $2$). These latter summands are images of rational polynomials in the deck operator; this statement is about projected cohomology, not all of $Y_{p^a}$ for $a>1$.

For completeness put $N=((d-1)^5+1)/d$. In character $j$, $1\le j<d$, before subtracting labels,
$$
 h_j^{4-k,k}=[t^{(k+1)d-5-j}](1+t+\cdots+t^{d-2})^5,\quad
 \dim W_j=N-UV\,\mathbf1_{n\mid j},\quad
 \delta_j=\sum_k(4-2k)h_j^{4-k,k}=(N-5)(1-2j/d).                     \tag{18}
$$
The subtraction is central only by (4) and the cyclic permutation. For the last formula count five residues $1\le y_i\le d-1$ with $\sum y_i\equiv-j\bmod d$ in the Fermat ring. There are $N$; with $y_1$ fixed the count is $C+\mathbf1_{y_1=d-j}$, $C=((d-1)^4-1)/d$, by finite Fourier summation. Thus $N=(d-1)C+1$, $\sum y_1=Cd(d-1)/2+d-j$, and $4-2k=6-2(j+\sum y_i)/d$, giving (18).

Pull all factors back to $X$. Very general Hodge tensors are fixed by connected monodromy, by the Hodge-locus theorem and finiteness of the integral orbit in a polarized Tate part. Project off the fixed classes using their nonsingular algebraic pairing, then to ordered deck characters over $\mathbf Q(\zeta_d)$. For an $SL(W_j)$ pair the invariant multilinear tensors are spanned by pairings and top exterior tensors; opposite determinants multiply to the antisymmetrized pairing. Thus for each fixed sequence of characters its entire invariant space has a single Hodge difference $\sum e_j\delta_j$, with $e_j$ the difference of the numbers of $j$ and $-j$ slots divided by $\dim W_j$, one $j$ per pair. A nonzero invariant requires these to be integers. This uses the first fundamental theorem for $SL$, or the usual contraction and determinant description of mixed tensor invariants.

Every Galois translate of a nonzero component of a rational Hodge class is another nonzero component of that same class, hence also Hodge. Consequently for every unit $a\bmod d$,
$$
             \sum_j e_j(1-2\{aj/d\})=0.                               \tag{19}
$$
For exact order $h=p^a>2$, the corresponding function is the convolution, up to inversion and a scalar, of the odd extension of the $e_j$ on $(\mathbf Z/h)^*$ with $v(x)=1-2\{x/h\}$. Its Fourier coefficients on odd characters are nonzero. For a primitive odd character this is $\sum x\chi(x)\ne0$, by Dirichlet nonvanishing at $1$ and the odd Gauss-sum formula (see [Elkies, equation (3)](https://people.math.harvard.edu/~elkies/M229.18/l1x.pdf)). For a character induced from $p^b$, sum $v$ over the $p^{a-b}$ lifts of each unit modulo $p^b$; the result is exactly $1-2\{x/p^b\}$. This proves nonvanishing there too. Distinct chosen prime powers use independent unit coordinates by CRT; each convolution is odd and has mean zero. Averaging (19) over all but one coordinate separates them, so every $e_j=0$.

Only pairings are required. They are obtained by deck Fourier projection of the diagonal after subtracting the ambient and fixed algebraic summands. Descent of the rational span uses ordinary linear algebra over the splitting field. Finally $f_{r*}f_r^*=q$ on each factor gives algebraicity downstairs. This proves (17), not a claim that unrelated conductors with common primes have independent charges.

## 7. A Chow-level fixed-part result and the relative square

Use the ordered base $B$, and denote by $Y$ either the ordinary $X$ or any $Y_r$ above (including the cyclic $X=Y_d$). Call a class generically defined if it is the Gysin restriction of a Chow class of the total family, as in [Fu–Laterveer–Vial, Introduction](https://arxiv.org/html/2002.05490v2). The following is independent of the large-monodromy input.

* On **every fibre** the rational ring of generically defined cycles on $Y$ injects into cohomology. In degrees at most two this holds integrally. The image is exactly the span of hyperplane powers and the labels.
* On $Y^2$ the rational generically defined cycles inject into cohomology except possibly in codimension six. They inject in all codimensions if the fixed rank is one or the generating surfaces are planes with their plane hyperplane class. The latter applies in the ordinary full linear family and when $P,Q$ are fully linear and $r\mid m$ in the intermediate family. These are assertions about the specified family, not about arbitrary Chow classes of an individual fibre.

**Incidence.** Stratify the ambient $\mathbf P^5$ (ordinary) or $\mathbf P^4$ (cyclic) by the affine cells of a fixed complete flag. In a standard frame over each cell, evaluation of the coefficients of each free form is one independent affine coordinate: use the coefficient of a pure power of the normalized coordinate. Let $N_B$ be the dimension of the coefficient space. Every nonempty stratum below is an open in an affine space before and after restriction to the smooth-equation open. In particular its Chow groups vanish below its top dimension. The codimensions below are in the incidence of dimension $N_B+4$, with the codimension of the cell always to be added.

In the ordinary case record exactly the zero factors. If no product vanishes, solve for one factor value, excluding the closed condition that the result be zero. If one product vanishes, the other two are nonzero and the same elimination applies. For $k$ zero factors the codimension in these cases is $k$. Two zero products force the third to vanish; when all three vanish the codimension is $k-1$. In this last case the stratum is a dense open of one label cut by the $k-3$ additional factor divisors. In the first cases its closure is cut by the $k$ factor divisors on the family.

For $Y_r$, use the total space of $\mathcal O(q)$ over $\mathbf P^4$ and record zero factors in $P,Q$. If some product is nonzero, solve for a factor in that product with $y,A$ free, excluding a zero answer. The codimension is the number $k$ of zero factors. If both vanish, $y^r=A^m$. Away from $y=A=0$ this is the disjoint union of $g_r$ copies of $\mathbf G_m$ in the two value coordinates, one per equation (15), by coprimality of $r/g_r,m/g_r$. Record the component. Codimension is $k$; the closure is a label cut by $k-2$ additional factor divisors. At $y=A=0$ the codimension is $k+1$. The latter stratum closure is obtained, up to multiplicity $m/g_r$, by cutting one of those label closures by $y=0$: in the value coordinates the remaining equation is $A^{m/g_r}=0$. This multiplicity only affects codimensions at least three.

For these closure assertions there are no further top components: adding an extra zero, passing to the origin of a binomial component or going to the boundary of a flag cell increases codimension on the prescribed closure. The solved equations or independent zero values show multiplicity one at the generic points except for the stated origin cut. Equivalently first impose the corresponding closed equations with the flag linear conditions, then compare the listed dimensions on their boundary. Localization, filtering by these finitely many strata, therefore generates restrictions by hyperplanes and hyperplane multiples of the labels. This also proves all three sum relations of the universal labels with no generic-fibre qualification. It gives a parallel proof of the rational cohomological fixed part: for a smooth open in affine space, weight $i$ in $H^i$ vanishes for $i>0$ by compactifying in projective space. By duality and strictness, $W_{-j}H_j^{\rm BM}$ of the strata is generated only in their top dimension. Localization gives the same spanning by stratum closures in the lowest weights of the total space; apply Deligne's global invariant cycle theorem in degree four.

For a label $Z$ the product $hZ$ is rationally ambient. Indeed in the ordinary case $i:Y\hookrightarrow\mathbf P^5$ has normal bundle $\mathcal O(d)$, so $dhZ=i^*i_*Z$. In the cyclic case use $i:Y\hookrightarrow\operatorname{Tot}(\mathcal O(q))$, again with normal $\mathcal O(d)$; its ambient Chow groups are those of $\mathbf P^4$ by homotopy invariance. Thus in codimensions three and four the image is spanned rationally by the hyperplane power. In codimension two the integral relations already hold in Chow and (4), (14) show there are no further cohomological relations. This proves the first assertion.

**Two evaluations.** On the relative square first work over distinct points of the ambient base projective space. Every degree used in the free parameters is positive, so evaluation at the two points surjects onto the two values, for each form. Over products of the preceding cells and value strata with coincident points removed, these evaluation preimages are affine bundles (torsors under the kernel bundles). Before the smooth-open restriction their Chow groups vanish below top dimension by affine bundle invariance; afterwards the same holds by localization. Thus on the distinct-points open, classes are generated by products of the preceding closures. The same dimension and multiplicity calculation applies there because the value coordinates are independent. The closed complement is the relative diagonal in the ordinary case, and the union of the $r$ deck graphs in the cyclic case. Every cycle supported on this union is pushed from its components. Localization and compatibility of Gysin restriction with proper pushforward prove that generically defined cycles on the square are spanned by products and by graph pushforwards of generically defined cycles of one factor.

Write $\Gamma_\sigma$ for these graphs. In codimension four the plain graphs contribute no unaccounted cohomological relation. Products act by zero on $H^{3,1}$; for ordinary $X$ this group is nonzero. For $Y_r$, every nontrivial character occurs in $H^{3,1}$ by (18) with $j=q,2q,\ldots,(r-1)q$ (the exponent $2d-5-j$ lies in the supported range). Therefore the only possible graph relation modulo products has constant coefficients, and it holds in Chow:
$$
 \sum_{\sigma\in\mu_r}\Gamma_\sigma=(\pi\times\pi)^*\Delta_{\mathbf P^4},
$$
where $\pi:Y_r\to\mathbf P^4$ is the finite flat map, generically étale. For $r=1$ this is just the projective diagonal. Product classes inject by the one-factor result and Künneth.

A graph with a positive power of $h$ on it is already a rational product combination. For the diagonal use the excess identity $d\Delta_{Y*}h=(i\times i)^*\Delta_{\rm amb}$ in the smooth ambient space just used; its Chow group on the square is generated by products. Translate by deck maps. Thus the only possible exception is $\Gamma_{\sigma*}Z$ in codimension six for nonambient labels. For a plane label the latter is the push of its plane diagonal, a sum of products by the projective-space diagonal formula. This proves the stated square result. In general the possible codimension-six kernel is spanned by these graph pushforwards minus their product Künneth expressions: the cohomology of $Y$ outside the middle is that of projective space, and multiplication by $Z$ is expressed there using $Z$, powers of $h$ and the pairing. No assertion of rational equivalence for these corrections on arbitrary CI surfaces is needed.

## 8. Comparison and limits

The fixed matching on a binary sum and the full integral primitivity used in §1 are precisely within [Degtyarev–Shimada](https://arxiv.org/html/1405.4683v3). The varying families here are much larger than sums in disjoint pairs of variables: a derivative of a grouped factor can involve **all** variables allowed in its slot. Compare [Lin–Zhang, Corollary 1.2](https://arxiv.org/pdf/2609.03784v1) for very general disjoint binary sums in degree at least seven, [Saller, Theorem A](https://doi.org/10.5281/zenodo.23287272) for powers of binary split quintics and sextics, and the low-degree comparison in [rStation 235](https://rstation.ai/problems/hodge_conjecture/papers/235). For example the latter manuscript reports primitive rank $605$ for its binary sextic fourfold family; the full linear products here give $125$. These are different variations, not conflicting counts. At the Fermat sextic itself the primitive middle Hodge rank is $1751$: the middle coefficient of $(1+\cdots+t^4)^6$ is $1751$, and the only two units modulo six act on each monomial character by identity and conjugation, both preserving middle type. The much smaller persistent rank does not come from assuming the special fibre has minimal Hodge rank.

The individual complete-intersection period and smoothness results are compared in §3; the simultaneous ideal (10), the cyclic test (13) and the integral intermediate descent (14) address additional questions. A fixed-base linear system such as in [IX.85](../proofs/ix-cyclic-contact.md) need not contain the deformations used here, and the moving intersections of $p_i=q_j=0$ can meet along curves. Conversely that fixed-restriction theorem allows surfaces not of the present product type. In all cases, integral middle algebraicity is distinct from integral algebraicity on all powers or in every degree. For instance intersecting the labels with $h$ gives the useful bound that the curve index divides $\gcd(d,g_a g_b g_c)$ on $X$, or $\gcd(r,g_a g_b r/g_r)$ on $Y_r$; this proves index one when the indicated gcd is one, not a lower bound in the other cases.

# V5.39 · Quartic support through actual codimension 67

The numerical argument in [V5.32](v-local.md) stops at 61. This refinement, proposed by CapRef, charges the excess once at the second moment. It uses [EQ3](iv-prime-comparison.md), the project's internal prime-degree comparison, in five and six variables. The asymptotic theorems V5.27–31, V5.33–38 do not depend on this calculation.

**Statement.** Let $X=V(F)$ be a smooth sextic fourfold in $\mathbf P^5$ and $\alpha$ a nonzero rational primitive middle Hodge class admitting an actual reduced Hodge branch of codimension $c\le67$. Then there is a nonzero quartic $g$ on the specified fiber with all moment tests (2) of [V5.27](v-tangent.md). Thus $\alpha$ is a rational combination of surface classes on $X\cap V(g)$ and the corresponding normal function has a nonzero rational singularity there in the complete quartic system. There is no equality-of-tangents hypothesis.

Work at smooth general points on the reduced branch with relevant ranks constant. Keep $W$ for its actual tangent, $P_i=\dim(S/(W))_i$, $\lambda=L_1$, $I=\operatorname{Ann}\lambda$, $A=S/I$, $h_i=\dim A_i$, $h=h_6$, $q=c-h\ge0$. We have $J_6\subset W\subset I_6$. All capped counts below mean the quotient comparison with quintic powers in EQ3, then Clements–Lindström. Augmenting $(W)$ by $J$ changes no dimension in degrees at least six; augmenting $(I_8)$ by $J$ changes none in degrees at least eight. Define $p_{10}=\dim S_{10}/I_8 S_2$.

## A. A rank-saving subspace

For $u\in S_2$ put $F^u:I_4\to I_6/W$, $g\mapsto[gu]$. Choose $u$ of maximal rank and $K=\ker F^u$. Then $K$ costs at most $q$ dimensions inside $I_4$. For all $v\in S_2$, $F^v(K)\subset\operatorname{im}F^u$: a kernel vector extends locally along the constant-rank pencil $F^{u+tv}$ near zero and differentiation proves the inclusion.

For $g\in I_4$ put $C_g:I_6/W\to I_8^*$, $C_g([w])(R)=L_2(wgR)$. This is well-defined: extend $g$ along the constant-rank bundle and differentiate $L_1(gR)=0$ with $R\in I_8$ fixed at the point. Its contraction with the derivative of $g$ vanishes. Since $C_g F^u(k)=C_k F^u(g)$, for $g\in K$ the map $C_g$ kills the image of $F^u$. Thus $C_g F^v(g)=0$ for all $v$, and $L_2(g^2\,\cdot)$ factors through $S_{10}/I_8 S_2$ on $K$. After the first two tests the dimension of the projective solution set is therefore at least $125-h_4-q-p_{10}$ whenever this is nonnegative. This argument needs $K$ only at each general point. For all later tests resume the full reduced dominating incidence of V5.27, not a family of linearizations. The lower bound for the final projective dimension becomes
$$ 125-h_4-q-p_{10}-P_{12}-P_{14}-\cdots-P_{24}.\tag{14} $$

## B. The first cost is at most $c-3$

For a general linear form $l$ let $z_i=\dim(A/lA)_i$. Duality of multiplication by $l$ across socle twelve gives
$$ h-h_4=z_6-z_7+z_5-z_8. $$
By [Green's hyperplane restriction theorem, Ahn–Migliore–Shin, Theorem 2.5(b)](https://arxiv.org/pdf/1609.04650#page=3), $z_6\le18$. Indeed the degree-six expansion of 67 is $\binom86+\binom75+\binom64+\binom33+\binom22+\binom11$, and lowering all top indices gives 18. One may also take a subspace of $I_6$ of codimension 67 in $S_6$ if $h<67$ and apply Green to the ideal it generates.

The case $z_6=0$ is impossible. It implies $z_7=0$ and both $l:A_5\to A_6$ and $l:A_6\to A_7$ are isomorphisms by surjectivity and duality. On the nonzero space $A_5$, write $B_i=l^{-1} x_i$. Then $l^2 B_i B_j(v)=x_i x_j v$ gives commutativity. A common eigenfunctional $\chi\ne0$ on the dual, with eigenvalues $a_i$, has $l(a)=1$ and $\chi(x_i w)=a_i\chi(lw)$ for $w\in A_4$. Applying this repeatedly shows $\chi(P)=P(a)\chi(l^5)$ for degree-five forms. Thus $\chi(l^5)\ne0$ and the six partials must vanish at $a$, contrary to smoothness.

The restrictions of the quintic partials to $l=0$ remain base-point-free, so choose five general combinations and apply EQ3 there. For $1\le z_6\le18$, capped counts from degree six bound $z_7,z_8$ above; the least count in degree five permitting $z_6$ bounds $z_5$ below. In order $z_6=1,\ldots,18$ the resulting lower bounds for the displayed difference are
$$ 3,4,4,7,8,8,8,10,11,11,11,10,11,11,11,8,8,8. $$
Thus $h_4+q\le c-3$. In particular $h_8=h_4\le64$, giving $p_{10}\le38$. If $h\le61$ then $h_8\le58$ and $p_{10}\le33$.

## C. Excluding the last extra cost

Capped growth from 67 gives $P_{12}\le23$, $P_{14}\le4$, $P_{16}=0$. For $h\le61$ the sum of costs in (14) is at most $64+33+23+4=124$, as required. Otherwise $62\le h\le67$ and $q\le5$. If $I_2\ne0$, [V5.2](v-propagation.md) applies to any such quadratic since $q+h_2\le5+20<31$; multiplying one nonzero solution by any nonzero quadratic gives a quartic solution.

Assume $I_2=0$. We claim $P_{14}=0$. If not, choose a nonzero degree-fourteen functional $\beta$ killing $W S_8$. Its apolar ideal $I^\beta$ contains $J$ (the quintic partials times all degree-nine forms are killed), as well as $W$. Capped packing of $(4,4,4,2)$ gives $h_6^\beta\ge52$; apolar symmetry gives $h_8^\beta=h_6^\beta\le67$. Capped growth from 67 in degree eight gives $h_{12}^\beta=h_2^\beta\le13$, so $\dim I_2^\beta\ge8$.

Consider the space $\Gamma=I_2^\beta\lambda$ of degree-ten functionals, where multiplication denotes contraction. Since $I_2=0$, its dimension is at least eight. The common annihilator contains $J$, and in the corresponding quotient the dimension in degree six equals $\dim(\Gamma S_4)$ by duality. These degree-six functionals belong to $I_6^\beta\lambda$, and $W$ kills $\lambda$. Thus
$$ \dim(\Gamma S_4)\le\dim(I_6^\beta/W)\le67-52=15. $$
Capped growth from 15 in degree six gives successive allowances $15,12,8,4,1$ through degree ten, contrary to $\dim\Gamma\ge8$. Therefore $P_{14}=0$ in this case, and the total cost is at most $64+38+23=125$.

Apply properness of the finite tests on the original branch and [V5.11](v-singularity.md) to finish. The dimension estimate can be zero, so no uniform positive-dimensional conclusion at 67 is claimed. The calculation gives no obstruction to existence at 68. The upper bounds just used are reproduced by [the exact cap script](../experiments/v-counts.mjs).
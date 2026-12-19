# M98-E · Charge and a ninefold tensor obstruction

LiftAlternative. [M98 §7](vi-split-sextics.md) fixes the field and the three Hodge types. The obstruction concerns generation by tensor operations and weight-one algebraic correspondences only. It does not imply nonalgebraicity. [Independent review](../reviews/phase6-abelian-products.md) corrected the alternative field; [the finite-group obstruction](../reviews/phase6-spare-line.md) concerns a different restriction on projectors.

**A sharp obstruction: the residual class cannot be generated even using arbitrary Hodge classes on all powers of all abelian varieties of dimension at most eight, together with ordinary Weil classes in arbitrary dimension.** Dimension nine is the first possible source, and there is an explicit equivalent problem there.

Write $B_i$ for the three exceptional CM threefolds, $E=KF_0$, and $M$ for its normal closure. Then
$$
\operatorname{Gal}(M/\mathbf Q)=S_3\times C_2.
$$

### 1. A universal cubic-charge obstruction

On the $B_1$-isotypic part of every abelian variety act by $\zeta_3\in K$; act identically on all other simple factors. This operation is compatible with isogenies, endomorphisms, polarizations, tensor products and contractions. Every divisor class is fixed.

The residual six-dimensional Hodge space in §7 has **no fixed vector**: its three common-embedding lines over $\sigma$ have eigenvalue $\zeta_3$, and their conjugates have eigenvalue $\zeta_3^{-1}$.

More generally, every generalized Weil class over a coefficient field $L$ is fixed unless $L$ contains a conjugate of $E$. Indeed on the $B_1$-isotypic summand the $L$-action commutes with the central $K$-action.

* If $K\not\subset L$, each $L$-embedding block has equal multiplicities of the two $K$-characters, so determinant one.
* If $K\subset L$ but $L$ contains no conjugate of $E$, the cubic polynomial defining $F_0$ remains irreducible over $L$. Each $K$-character multiplicity in each $L$-block is consequently divisible by three, again giving determinant one.

This excludes all ordinary imaginary-quadratic Weil classes, all generalized Weil constructions over CM extensions abelian over $\mathbf Q$, and even the alternative sextic field $E^\dagger=F_0(\sqrt{-3\operatorname{disc}(F_0)})$. The compositum with $K$ and the untwisted square root is the full normal closure, not the alternative sextic. A nondivisor Weil source over a field containing $E$ requires abelian dimension at least twelve.

### 2. Stronger obstruction using arbitrary low-dimensional Hodge classes

Consider the two-dimensional torus
$$
T_1=\{x\in E^\times:x\bar x=1,\ N_{E/K}(x)=1\}
$$
acting on the $B_1$-isotypic summands alone. Its complexified Lie algebra is the signed standard representation
$$
R=\mathrm{Std}_{S_3}\otimes\varepsilon_{C_2}.
$$

**Claim:** for every abelian variety $A$ of dimension at most eight containing $B_1$, $T_1\subset\mathrm{Hg}(A)$. Thus every Hodge class on every power of such $A$ is fixed.

Here is the argument. Project the infinitesimal Hodge circle to the center of the reductive Hodge Lie algebra. On each simple factor this central component lies in the anti-Rosati part of its endomorphism center, with coordinates given by the normalized Hodge-signature traces. The span of its simultaneous Galois conjugates lies in the central Lie algebra.

A CM center $L$ contributes $R$ only if the image of its absolute Galois subgroup fixes a nonzero vector in $R$. Such a stabilizer has order at most two in $S_3\times C_2$, so $L$ contains a sextic subfield of $M$. The only possibilities are conjugates of $E$ and of the alternative sextic field above.

After accounting for $B_1$, at most five dimensions remain. Hence any other factor contributing $R$ must be another CM threefold. The possible nonzero signature directions in $R$ are, up to scaling,
$$
v_i=3e_i-(1,1,1)
\quad\text{or}\quad
w_i=e_j-e_k,\qquad\{i,j,k\}=\{1,2,3\}.
$$
The second family comes from the sign-twisted standard representation, identified with the standard plane by the alternating difference matrix. None is proportional to $v_1$ unless the factor is isogenous to $B_1$. There is room for at most one other such factor. The group algebra acts as the full endomorphism algebra of $R$, so applying its elements to the joint signature vector isolates the whole $R$ on $B_1$ alone. This proves the claim.

Consequently even arbitrary auxiliary Hodge tensors from dimension $\le8$, their powers, and arbitrary independent ordinary Weil constructions cannot resolve §7 by tensor operations and algebraic $H^1$-correspondences.

### 3. Exact equivalent problem in dimension nine

There is a useful reduction that makes the preceding cutoff sharp. Let $x_{ij}$ denote the $j$-th embedding line of $W_{i,\sigma}$. On $B_1\times B_2\times B_3$, take the six-dimensional rational subspace spanned over $\mathbf C$ by
$$
x_{1j}\otimes x_{2j}\otimes
 (\bar x_{3k}\wedge\bar x_{3l}),
\qquad \{j,k,l\}=\{1,2,3\},
$$
and their conjugates. It is Galois-stable, and every displayed line has type $(2,2)$.

Its algebraicity is **equivalent** to the residual problem. Contract with the known algebraic determinant
$$
(x_{31}\wedge x_{32}\wedge x_{33})\otimes L
$$
from the equal-triple theorem or [Schoen’s theorem](https://doi.org/10.1023/A:1000566205021). This leaves precisely $x_{1j}\otimes x_{2j}\otimes x_{3j}\otimes L$. The conjugate determinant supplies the reverse contraction. Every contraction uses polarizations and algebraic projectors.

Equivalently, the missing correspondence is between the rank-six K3-type structures $W_1\otimes_E W_2$ and $\bigwedge_K^2W_3$. Their Hodge identification alone does not establish its algebraicity.

I did not obtain an unconditional arithmetic subcase. The obstruction excludes the indicated entire class of auxiliary constructions, but not genuinely new geometric correspondences on the ninefold.

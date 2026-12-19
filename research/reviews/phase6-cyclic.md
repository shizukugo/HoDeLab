# M98 · Independent review of the block classification

SurfaceDefect, auditing [the initial cyclic calculation](../reports/VI_CYCLIC_TRIPLES.md). Its obstruction II is an obstruction to the **divisor/Schoen argument**, not a remaining open case after [the alternating transfer](../proofs/vi-alternating-triples.md).

**The classification in §§1–4 is correct.** In particular, the common-source and common-target cases are different for a non-Galois cubic extension of $K$. The complementary CM types really occur. I also obtain actual examples of both subcases of obstruction II, and a sharper reduction of each obstruction to a single nonzero projected cycle.

## 1. Audit of the positive results

The quotient argument is valid in both directions. Over $X^\circ=\{\prod f_i\ne0\}$ the graph is the finite étale cover obtained by choosing the three sixth roots in the respective projected directions. Its degree is $6^3$. There are no additional boundary components above $X^\circ$, since this finite graph is already closed there.

On the product of punctured curves the fourth cohomology receives only the $H^1$-fourfold Künneth summand of the compact product, and restriction on that summand is injective. Thus the algebraic Künneth projector applied to graph pull-push recovers $216$ times an invariant tensor. In the opposite direction the blowup argument needs only the divisor theorem on smooth centers.

The character table, reduction to $(*)$, and cancellation of positive elliptic lines are correct. Indeed, one can omit the separate argument for a negative elliptic line: the reciprocal-rank identity in §3 automatically excludes any nonzero remaining tensor with $r_i=1$. This proves the Fermat-factor assertion directly.

The two principal citations check out:

- [Schoen’s 1998 addendum, theorem on p. 329](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D00460E4E67FC245D3C2943B5758216E/S0010437X98000682a.pdf/addendum_to_hodge_classes_on_selfproducts_of_a_variety_with_an_automorphism.pdf) establishes algebraicity of the Weil cohomology for **every** $K=\mathbf Q(\zeta_3)$ fourfold of signature $(2,2)$. Its abstract's genericity qualification concerns the entire Hodge conjecture, not this theorem about the Weil subspace.
- [Zarhin, Theorem 1.1 and Example 1.3(1)](https://arxiv.org/pdf/math/0103203#page=2) explicitly cover $p=3,n=6$, including $x^6-x-1$. There is no coprimality restriction in that article's theorem.

## 2. Rank and representation arguments

The endomorphism division algebra acts faithfully on the unique antiholomorphic line at $\sigma$, proving commutativity. The positive involution makes the resulting field CM. After scalar extension, its primitive idempotents give the irreducible multiplicity-free blocks of the joint Mumford–Tate representation.

For a rational Hodge tensor, the derived Lie algebra acts trivially and the central part of the Hodge grading acts by normalized block traces. This proves (1). Its average over the joint normal closure over $K$ is exactly
$$
\frac1{r_1}+\frac1{r_2}+\frac1{r_3}=1.
$$

The full $\mathfrak{sl}_m$ assertion is justified by the distinguished line grading: the image of the positive graded piece applied to that line, together with the line itself, is invariant. Irreducibility and the dual argument force both off-diagonal Hom spaces, whose brackets generate $\mathfrak{sl}_m$.

For the intertwiner descent, one can explicitly use base change for the kernel of the derived intertwining equations over $K$, or over the common field $F$ in II. Matching central traces make the descended maps Hodge maps. This verifies the common-$\mathfrak{sl}_3$ determinant argument and the exclusions when some $F_i=K$.

## 3. Source versus target stabilizers

Here is a short proof of the crucial coset assertion. Let $H_i$ stabilize $\tau_i$ in the joint Galois group over $K$. Suppose $H_i\ne H_j$. If $H_j$ were transitive on the three-point set of $i$, the two specified cosets would intersect. Its orbit of $\tau_i$ cannot have size one either, since the subgroups have the same index. Hence the orbit has size two. Its image fixes the third point, and equality of indices identifies $H_j$ with the stabilizer of that point. The quotient action is $S_3$.

Consequently, unless all sources agree, we can work in one three-point $S_3$-set. Two prescriptions $g(a)=b,\ g(c)=d$ are disjoint exactly when either their sources coincide and targets differ, or their targets coincide and sources differ. Three pairwise disjoint prescriptions therefore have a common source or a common target.

**Common target.** Identify the fields through the distinguished embeddings $\alpha_i$. The resulting Hodge structures coincide. Their admissible tuples are the permutations of the three embeddings. The endomorphism translates of the Schoen determinant span all of them: after splitting the endomorphism field, the corresponding idempotents select each permutation term.

**Common source.** Identify the fields through $\tau_i$. The distinguished embeddings are now three distinct embeddings of one field $P$. For a non-Galois $P/K$, the actual Hodge types do not become isomorphic by this identification. A matrix entry of any rational Hodge map must match signs under every Galois translate. Over $S_3$ this requires equality of both source and target prescriptions. Opposite $K$-embeddings cannot match either, since their antiholomorphic frequencies are $1/3$ and $2/3$.

Thus these are pairwise nonisomorphic even as rational Hodge structures. The admissible tuples are precisely the three diagonal embedding tuples and their conjugates. The residual space is exactly a $P$-line, of rational dimension six.

The example $P=K[\theta]$, $\theta^3-4\theta+1=0$, is valid: the cubic is irreducible with positive nonsquare discriminant $229$, and its totally real normal closure is disjoint from $K$. The period-image realization in §5 is also valid. In particular the distinction is not an artifact of labeling embeddings.

## 4. Sharpening configuration II

The index-two argument is correct. In the all-CM case the two index-four cosets partition the complementary index-two coset. After translation inside the latter's subgroup, they are complementary cosets of the **same** index-two subgroup. Applying the same reasoning to the inverse cosets proves equality of target stabilizers as well. The induced isomorphism of the two octic fields differs, if necessary, by the nontrivial automorphism over their common biquadratic subfield.

There is a useful simpler description. Write $F=KL$ with $L$ the other imaginary quadratic field. The crossed $F$-line $U$ is induced from $L$, so its underlying abelian surface is isogenous to $E_L^2$. Write $B$ for the abelian fourfold underlying $W$. The required new algebraicity is equivalent to obtaining one nonzero projected codimension-two class on
$$
\boxed{B\times E_K\times E_L}
$$
in the mixed summand
$$
\bigwedge_F^2 H^1(B)\otimes H^1(E_K)\otimes H^1(E_L).
$$

Indeed choose the $F$-embeddings so $V_{++}$ is entirely holomorphic and $V_{+-}$ balanced, and write $k,l$ for the holomorphic elliptic lines. The mixed Hodge space consists of the four conjugate lines generated by
$$
(\det V_{++})\bar k\bar l,\qquad
(\det V_{+-})\bar k l
$$
and their conjugates. The $F$-action generates the entire rational space from any nonzero rational vector. In the original tensor with two distinct $W$ slots this gives dimension four over $\mathbf Q$ in the non-CM case. In the all-CM case the two orderings of the two octic embeddings above each $F$-embedding give dimension eight; the octic endomorphism translates of the alternating subspace recover both orderings.

There is also a precise limitation on ordinary Weil-class methods. For any simple abelian isogeny type $S$ of odd dimension, its endomorphism division algebra has dimension dividing $2\dim S$, hence not divisible by four. Its center contains at most one imaginary quadratic field. If an imaginary quadratic field acts on $S^m$ for odd $m$, that field must be contained in the center: otherwise the center's quadratic extension would embed in a matrix algebra of odd dimension over the center.

It follows that every ordinary imaginary-quadratic Weil determinant has even total slot parity separately among the odd-dimensional simple types belonging to each imaginary quadratic field. Divisor tensors and contractions preserve these parities. The residual II tensor has odd parity in **both** $E_K$ and $E_L$. Consequently even allowing arbitrary auxiliary abelian varieties and all ordinary imaginary-quadratic Weil classes does not generate it by these tensor operations.

## 5. Both versions of II occur on actual sextics

One can go beyond §5's existence result for I.

The $K$-Hermitian discriminant of the triple-cover lattice is $-1$ modulo norms. Indeed its integral lattice is free over the Eisenstein integers, and the unimodular alternating polarization, expressed using the inverse different $1/\sqrt{-3}$, gives an integral unimodular Hermitian form. Signature $(3,1)$ fixes its determinant sign.

Take
$$
F=K(\sqrt2),\qquad L=\mathbf Q(\sqrt{-6}),\qquad \eta=1+\sqrt2.
$$

For a non-CM $W$, take the trace to $K$ of the $F$-Hermitian form $\operatorname{diag}(1,\eta)$ on $F^2$. Its signature is $(3,1)$, with the required pure and balanced blocks, and its determinant is
$$
8^2N_{\mathbf Q(\sqrt2)/\mathbf Q}(\eta)=-64,
$$
in the required norm class. Vary the negative line in the balanced block. A $K$-linear endomorphism preserving all these Hodge structures must preserve the two blocks and be scalar on the varying block, hence scalar on its Galois conjugate as well. Thus the common endomorphism algebra is $F$, and avoiding countably many proper analytic loci gives $\operatorname{End}_{K,\mathrm{HS}}W=F$.

For an all-CM $W$, take
$$
T=K(\theta),\qquad \theta^4-4\theta^2+2=0.
$$
This is octic CM, containing $F$ via $\theta^2-2=\sqrt2$. Use the Hermitian trace form with coefficient $\theta(1+\theta)$, negative at exactly one real embedding. Its determinant in the power basis is
$$
2^{11}N(\theta(1+\theta))=-2^{12},
$$
again the required norm class. The unique distinguished embedding and transitivity give $\operatorname{End}_{K,\mathrm{HS}}W=T$.

For the complementary $U$, use the $F$-line with trace coefficient $-\eta$, and adjoin two positive $K$-elliptic lines of coefficients $1,2$. The total determinant is $-16$, and the distinguished $F$-embedding is complementary to the balanced block of $W$.

In each case Schoen's Hermitian classification and the open ball period image from §5 realize $W,W,U\oplus E_K^2$ up to $K$-isogeny by actual triple-cover Jacobians. Neither $W$ contains an elliptic rational substructure, since its $K$-span would contradict $K$-simplicity. Hence these tensors have no divisor-product component.

## 6. A further exact simplification for I

For the three complementary CM threefolds $B_i$, label their eigenlines $x_{ia}$ over $\sigma$, with the negative sign at $a=i$, and let $e$ be the positive elliptic line. The known row tensors are
$$
R_i=x_{i1}x_{i2}x_{i3}\bar e
$$
by Schoen. The unknown column tensors are
$$
C_a=x_{1a}x_{2a}x_{3a}\bar e.
$$

A single nonzero rational algebraic class in the column space suffices. In fact this is equivalent to algebraicity of all Hodge classes on all powers of $B_1\times B_2\times B_3\times E$. For a Hodge eigenmonomial let $n_{ia},n_E$ be signed multiplicities, subtracting conjugate slots. Its Hodge condition under all permutations is
$$
n_E+\sum_{ia}n_{ia}-2\sum_i n_{i,g^{-1}i}=0.
$$
Equality of all permutation sums forces every alternating two-by-two difference to vanish, whence $n_{ia}=u_i+v_a$ integrally. Then $n_E=-\sum_i u_i-\sum_a v_a$. Thus row tensors, column tensors, their conjugates and polarization pairings generate every such monomial by tensor product and contraction. These operations are algebraic on abelian varieties. The $P$-action generates all column lines from one nonzero rational column class.

This also makes the obstruction transparent: ordinary imaginary-quadratic determinant constructions on the $B_i$ have signed multiplicities constant along each row, whereas a column tensor does not.

**Conclusion:** both residual configurations are genuine, with the non-Galois source/target distinction exactly as stated. The positive conclusions stand. Neither residual algebraicity follows merely from the ordinary Weil fourfold theorem.

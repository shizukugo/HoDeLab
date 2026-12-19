# M107–109 · Second signed quotient, row-column transfer and quadratic towers

DihedralReview on the sign reduction of the Fermat quotient, without using the direct elliptic twist. The second half records the proposed extension across real fields and the Gaussian edge. The invariant-theory inputs in the varying-field discussion must be read together with [M104](../proofs/vi-products.md).

**The proposed $m=4,6$ construction works. It also solves the exceptional non-Galois cubic configuration of M98, and removes the common-field restriction from M104 for $K=\mathbf Q(\zeta_6)$.** The latter includes the explicit varying-field counterexample to the old generator system.

## 1. Quotient and half-twist audit

For $C:y^m=f_{2m}(x)$ squarefree, the paired primitive holomorphic eigenspaces have bases
$$
dx/y,\qquad x^jdx/y^{m-1}\quad(0\le j\le2m-4).
$$
Their products $x^j(dx)^2/f_{2m}$ give the full cotangent space of the $2m$-pointed line. The period image is therefore open in the $(2m-3)$-ball. The spare-line argument realizes every polarized $K$-structure of signature $(a,1)$ with $a\le2m-4$, after adjusting the spare positive line’s rational scale. The full-rank case requires matching Hermitian discriminant.

On $C^2\times D_m$, put $p=s_1/(s_3y_1)$, $q=s_2/(s_3y_2)$. After the paired deck scalings and reciprocal rotation the field is
$$
\mathbf C(x,x',w,S),\qquad
w=pq,\quad S=f(x)p^m-f(x')q^m,\quad
S^2=1-4w^mf(x)f(x').
$$
The Fermat line of character $(m-1,m-1,2)$ is antiholomorphic, conjugate to the holomorphic $(1,1,m-2)$ line. Its swap sign is $-1$, canceling the minus sign from interchange of the two $H^1(C)$ factors. Thus the ordinary alternating summand has $\tau=-1$. The sign change of $s_1$ gives $\delta=-1$. These involutions commute modulo reciprocal rotation.

The biquadratic reduction is valid: $\tau$ negates $x-x'$ and $S$, and the radicand is nonsquare even after ordering the two base points. The rational intermediate field costs nothing. In the other field, $Z=1/w,\ R=SZ^{m/2}$ give
$$
R^2=Z^m-4J(Q),\qquad
\delta\tau:(Z,R)\mapsto(-Z,(-1)^{m/2+1}R).
$$
The two proposed fixed fields are exactly
$$
\begin{array}{ll}
m=6:&R^2=U^3-4J,\quad U=Z^2,\\
m=4:&V^2=U^3-4JU,\quad U=Z^2,\ V=ZR.
\end{array}
$$
Both models have degree twelve in $\mathbf P(1,1,1,4,6)$. They are integral, normal and $\mathbf Q$-Gorenstein. For $m=4$ the cone singular locus is $U=V=J=0$, of codimension two; for $m=6$ it is $U=R=dJ=0$. The nonfree weighted locus on the hypersurface is finite. Adjunction gives $K=-H$.

No canonical-singularity hypothesis is needed: on a smooth resolution $\pi$,
$$
K_{\widetilde T}\cdot(\pi^*H)^2=-H^3<0.
$$
Exceptional divisors contribute zero by projection. Hence the canonical class is not pseudoeffective and [BDPP, Corollary 0.3](https://arxiv.org/pdf/math/0405285#page=2) applies.

Taking a product with a smooth curve at the end gives a uniruled fourfold. The graph transfer modulo divisor-supported degree-four classes works exactly as in M106. Every abelian $H^1$ is an algebraic direct summand of a curve’s $H^1$, by taking a smooth complete-intersection curve in the abelian variety and using weight-one isogeny theory.

Consequently
$$
P(V)=\bigwedge_K^2V\otimes_K L^-(1)
$$
is an **algebraically realized weight-one structure**, of signature $(\binom a2,a)$. Indeed, choose the final curve to contain the $H^1$ realizing $P(V)$. The identity tensor becomes degree-four type $(2,2)$ using $P^\vee\simeq P(1)$. The same argument gives the inverse via the polarized dual pairing. All coefficient-field summands and embedding projections use algebraic separability/endormorphism projectors.

## 2. The M98 non-Galois cubic exception is resolved

Let $F_0$ be the non-Galois totally real cubic, $L_0$ its real $S_3$-normal closure, $M=KL_0$, and $G=\operatorname{Gal}(L_0/\mathbf Q)$. Take the $M$-line $W$ of CM type with the identity embedding the unique negative place over $\sigma$. Its $K$-signature is $(5,1)$, within the $m=6$ spare range.

Let $E_i$ be the three conjugate sextic subfields $K\alpha_i(F_0)\subset M$. Then
$$
\boxed{W_i\simeq \bigwedge_{E_i}^{2}W\otimes_K L^-(1)}
$$
with the evident equal-$K$ interpretation of the twist. More literally one can use $E_i\otimes_K L^-$ for the last factor. This is a summand of the new half twist and the identification is algebraic.

Indeed the embedding line $x_{ij}$ of $W_i$ corresponds to the pair
$$
\{g\in G:g(i)=j\}.
$$
Its wedge with the negative elliptic line, twisted by $(1)$, is negative exactly when this pair contains the identity, namely $i=j$.

Now fix a column $j$. Its three pairs partition $G$. Thus the residual tensor
$$
x_{1j}x_{2j}x_{3j}L^-
$$
expands, after applying the three algebraic inclusions, into the six distinct $W_g$ slots together with four negative elliptic slots and twist $(3)$.

But **a fixed row** also partitions $G$. Its tensor
$$
x_{i1}x_{i2}x_{i3}L^-
$$
is algebraic by the equal-triple determinant theorem (or immediately from the new half twist for rank three). Expand this row tensor, then permute and regroup its six $W$-slots into the desired column, and apply the algebraic retractions. Individual embedding orders can be separated after scalar extension by $M$-endomorphisms; rational descent gives the full six-dimensional residual space.

This solves the actual column problem, not merely a related determinant. The charge barrier is respected: the new mixed half-twist correspondence uses an auxiliary abelian variety of dimension six together with a threefold and an elliptic curve, not a generator from a variety of dimension at most eight.

## 3. General CM auxiliary lemma

The preceding construction has a useful general form. Let $L_0/\mathbf Q$ be totally real Galois of degree $r\le8$, and $W$ the one-negative $KL_0$-line.

For any index-two field inclusion $R\subset L_0$, the one-negative $KR$-line is the algebraically realized summand
$$
\bigwedge_{KR}^2 W\otimes_K L^-(1).
$$
All choices of negative embedding are obtained by choosing the corresponding embedded subfield and labeling. This operation can be iterated along quadratic towers while the signatures remain in range.

For $r=3,4$, the full determinant tensor
$$
\det_K W\otimes_K(L^-)^{\otimes(r-2)}
$$
is algebraic: for $r=3$ use one half twist and a weight-one pairing, and for $r=4$ use two half twists and a weight-one pairing. For $r=6,8$, choose an involution of the Galois group and regroup the determinant into pairs corresponding to the fixed subfield. This reduces to $r/2=3,4$.

Hence for these $r$, HC holds on **all powers of $W$ together with $E_K$**. To see this directly, the $W_g$ Hodge-sign functions on $G$ are $1-2\mathbf1_{\{g\}}$. The signed multiplicities $n_g$ of any Hodge monomial satisfy
$$
n_0+\sum_g n_g-2n_h=0\quad(h\in G),
$$
where $n_0$ is the signed elliptic multiplicity. Thus all $n_g$ equal one integer $t$, and $n_0=(2-r)t$. Ordinary pairings and the determinant generate exactly this lattice. Ordered components follow by endomorphism projections.

Every abelian factor obtained by the quadratic-subfield construction can therefore be included in arbitrary powers and products with these auxiliaries. This alone gives HC for all products of the three exceptional M98 threefolds.

## 4. M104 extends to arbitrary varying biquadratic fields

For $K=\mathbf Q(\zeta_6)$, one can now remove both the realization condition and the common-field condition in M104.

The non-CM derived-factor argument is unchanged. In fact each $F$-determinant line of a non-CM fourfold is an algebraic summand of its half twist and reduces to the crossed quadratic elliptic structure, without a separate cyclic realization requirement. It remains to address the CM fourfolds.

Each simple CM fourfold here is a one-negative $KR$-line for a real quartic $R$ containing a quadratic subfield. Its real normal closure has group $C_4,V_4$, or $D_4$. Use the common compositum of these normal closures. Each oriented embedding line defines a sign function $1-2\mathbf1_A$, where $A$ is the corresponding embedding event on the Galois group.

The following reductions are integral, not just rational decompositions of characters.

**First reduce $C_4,D_4$ to elementary quadratic characters.** Group all terms with a given normal closure. The faithful irreducible constituents of distinct normal closures cannot coincide: their kernels determine the closure. For $D_4$ the unique nonlinear constituent is faithful; for $C_4$ the order-four characters are faithful. Thus a zero total Hodge-sign sum forces these components to vanish separately for each closure.

The remaining group sum factors through $V_4$ or $C_2$, respectively. It is integer-valued with constant parity. On that quotient it can be written
$$
n-2\sum_x b_x\mathbf1_{\{x\}}
=(n-\sum_x b_x)\mathbf1+\sum_x b_x(1-2\mathbf1_{\{x\}})
$$
with integers $b_x$. This replacement is algebraic by the auxiliary lemma for the degree-eight or degree-four normal closure: both the original factors and the quotient factors are quadratic-subfield summands.

**Then reduce all elementary biquadratic relations.** Write the real quadratic characters additively as points of a binary vector space. A real biquadratic field corresponds to a line $\{a,b,a+b\}$. Every embedding weight has the form
$$
\tfrac12(1-\epsilon_a\chi_a-\epsilon_b\chi_b-\epsilon_{a+b}\chi_{a+b}).
$$
Modulo the integral elliptic-character lattice, its class depends only on the line, not the embedding or sign.

The remaining relations modulo two are exactly even-incidence collections of binary projective lines. These are generated by four-line configurations inside three-dimensional binary subspaces:

Choose a hyperplane $H$. A line outside it corresponds to an edge $\{x,y\}$ of the complementary affine coset, with third point $x+y\in H$. Even incidence outside $H$ gives an even-degree graph, hence a sum of triangles in the complete graph. Each triangle contributes the three corresponding lines together with the internal line
$$
\{x+y,y+z,z+x\}\subset H.
$$
Subtract these configurations and induct inside $H$.

Every such configuration lives over a real multiquadratic field of degree at most eight. It is algebraic by the auxiliary lemma, as are individual even multiples and changes of embedding, after supplying the necessary integral elliptic factors.

Tensor product, conjugation and polarization contraction implement addition and cancellation of the resulting relations. Thus the entire invariant tensor lattice is algebraically generated. This includes precisely the four-line obstruction in M104 §5: it is one of these three-dimensional configurations.

## 5. Gaussian refinement

For $K=\mathbf Q(i)$ the non-Galois cubic construction also works, despite the rank-six auxiliary filling the entire $m=4$ ball.

The primitive lattice of $C:y^4=f_8$ splits orthogonally away from 2 by the idempotent $(1-T^2)/2$. Its $\mathbf Z[i]$-Hermitian form therefore has determinant supported only at 2, of negative sign. Its rational discriminant class is $-1$, since $2$ is a Gaussian norm.

For the real $S_3$ closure $L_0$, let $D$ be its positive discriminant square class, equivalently that of its quadratic subfield. The element $\sqrt D$ has three negative embeddings and norm $-D^3$. Multiplying by elements from the three cubic subfields changes signs on chosen pairs of embeddings while changing the norm only by a square. The transposition-coset pairs form a connected Cayley graph, so any even sign adjustment is possible. Leave exactly one negative embedding. The trace Hermitian form then has determinant class
$$
\operatorname{disc}(L_0)\,N_{L_0/\mathbf Q}(\alpha)
\equiv-D^4\equiv-1.
$$
Thus the full-ball discriminant matches and the rank-six auxiliary is available.

The degree-eight auxiliary used for arbitrary varying M104 fields is not supplied by the Gaussian ball; that extrapolation is not part of this argument.

**Bottom line:** the new quotient is valid, supplies actual algebraic half-twist correspondences, closes the M98 cubic exception, and yields the full varying-field M104 product theorem over the Eisenstein field.

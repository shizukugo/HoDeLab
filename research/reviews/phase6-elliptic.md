# M107–109 · Elliptic quotient, Fermat transfer and non-Galois configuration

LiftAlternative, independent review of [the elliptic construction](../proofs/vi-elliptic-symmetric.md) and an independent solution of the remaining M98 tensor. The assertions about all products in the final section are separate from that proof.

**The proposed quotient works. More importantly, combining its $k=2$ and maximal-$k$ cases resolves the complementary non-Galois cubic triple in M98.** The needed auxiliary variety is a single CM sixfold with endomorphisms by the normal closure. No broad CM conjecture is needed.

## 1. Quotient audit

Put $m=4,6$, $K=\mathbf Q(\zeta_m)$, $R=2m-2$, and $C:t^m=f_{2m}(x)$ with simple branch points. Its primitive character pair has signature $(R-1,1)$: the opposite holomorphic eigenspaces have bases $dx/t$ and $x^jdx/t^{m-1}$, $0\le j\le2m-4$. Their products give the full cotangent space of the branch configuration, hence an open ball period image.

On the elliptic curve use
$$
(x_E,y_E)\mapsto(\xi^{-2}x_E,\xi^{-3}y_E).
$$
The differential has character $1$. With $t=\prod t_i$, the invariant coordinates $X=t^2x_E,\ Y=t^3y_E$ give
$$
Y^2=X^3+X^aJ(Q),\qquad
a=0\ (m=6),\quad a=1\ (m=4).
$$
Here $Q$ is the binary degree-$k$ polynomial of the unordered roots and $J$ is the product of the $2m$ evaluation hyperplanes. The permutation sign on odd Künneth slots makes the invariant tensor the **ordinary exterior power**, as proposed.

The weighted model has $K=\mathcal O(1-k)$. Its singularity check is particularly simple. Locally the evaluation hyperplanes are SNC by Vandermonde, so after absorbing a unit the equation is
$$
y^2=x^3+x^a z_1\cdots z_l.
$$
It is normal, and the canonical residue generator may be written
$$
x^{1-a}y\,d\log x\wedge d\log y
 \wedge d\log z_2\wedge\cdots\wedge d\log z_l
$$
times the remaining smooth differentials. Logarithmic wedges have at most a simple pole on a resolution; every exceptional divisor over the singular locus has positive order on $y$. Thus these charts are canonical. At $Q=0$ the covering chart is smooth with a finite quotient free in codimension one. The projective model is therefore klt log Fano for $k\ge2$.

For $k=2$, the quotient threefold times **any** smooth projective curve is an uniruled fourfold, so the M106 transfer proves algebraicity of every Hodge tensor
$$
\bigwedge_K^2 V\otimes_K L\otimes_K U
$$
for arbitrary effective weight-one $U$, where $L$ is the negative elliptic line. No third cyclic-curve construction is needed.

The period ball and spare-line argument permits any $V$ of signature $(r-1,1)$ with $r<R$, without discriminant restriction.

## 2. The maximal exterior power gives an algebraic determinant

There is a separate construction at $k=R$, **omitting the elliptic factor**. Divide $C^R$ by
$$
\ker(\mu_m^R\xrightarrow{\prod}\mu_m)\rtimes S_R.
$$
Its finite quotient is
$$
Z:\quad w^m=\prod_{i=1}^{R+2}L_i(Q)
\quad\subset\mathbf P(1^{R+1},2).
$$
Here $w=\prod t_i$. The $R+2$ general-position hyperplanes have a unique relation $\sum c_iL_i=0$, all $c_i\ne0$. The degree-$m$ Fermat $R$-fold maps finitely to $Z$ by
$$
c_iL_i(Q)=u_i^m,\qquad
w=(\textstyle\prod c_i)^{-1/m}\prod u_i.
$$

HC holds on every product of these Fermat varieties and copies of the chosen elliptic curve. Indeed the usual Fermat product map is resolved by blowing up the product of the two lower-dimensional coordinate Fermat sections. Induction reduces to Fermat curves, whose character pairs for $m=4,6$ are CM elliptic lines over $K$; divisor classes generate their Hodge tensors.

**High-degree transfer is exact**, not a boundary-support argument: for the finite quotient $\pi:C^R\to Z$, rational cohomology of $Z$ identifies with the invariants by proper base change and exactness of finite-group invariants, compatibly with mixed Hodge structures. Descend the invariant tensor to $\eta$ on $Z\times E^{R-2}$; pull back along the Fermat map $\tau$. On a resolution of the dominating fiber product with projections $p,q$, recover it by
$$
\pi^*\eta=(\deg p)^{-1}p_*q^*\tau^*\eta.
$$

Consequently
$$
\boxed{\det_K V\otimes_K L^{\otimes(r-2)}
\text{ is algebraic for every }2\le r<R.}
$$
For the smaller ranks, adjoin $R-r$ positive elliptic lines, apply the maximal construction, then contract the spare opposite elliptic pairs. The same holds at rank $R$ whenever the polarization matches the ball.

## 3. Resolving the complementary cubic triple

Take $m=6$. Let $M$ be the normal closure of the exceptional sextic CM field over $K$, so $\operatorname{Gal}(M/K)=S_3$. Choose the CM $M$-line $V$ whose unique antiholomorphic place over $\sigma$ is the identity embedding. It has signature $(5,1)$, safely inside the rank-ten ball.

For each of the three cubic subfields $F_i/K$ inside $M$, put
$$
W_i'=\left(\bigwedge_{F_i}^2V\otimes_K L\right)(1).
$$
These are precisely the three complementary CM threefold types: of the three $F_i$-embedding blocks, the one containing the identity has signature $(1,1)$, and the other two are $(2,0)$. Exterior square, negative line and Tate twist give the required single negative position. As $i$ varies these positions are distinct under identification with the original abstract cubic extension.

The $k=2$ theorem makes these identifications algebraic. Indeed use $U=(W_i')^\vee(-1)$; the identity tensor of $W_i'$ lies in the equal-$F_i$-embedding alternating summand. Its retraction is algebraic by polarized adjoint and inversion on the weight-one image.

Now label the six embeddings of $M$ by $g\in S_3$. For a common tensor label $j$ in M98 §7, the three exterior pairs are
$$
\{g:g(1)=j\},\quad
\{g:g(2)=j\},\quad
\{g:g(3)=j\}.
$$
They partition $S_3$. Hence their tensor is obtained from $\det_K V$ by exterior comultiplication and the three equal-subfield projectors. The three half twists and the remaining negative elliptic slot require exactly $L^{\otimes4}$, the algebraic determinant correction of §2.

This supplies a nonzero rational vector of the exceptional space, and its $E$-multiples give all six rational dimensions. **Together with M98, this proves rational HC for all smooth separated binary sextic fourfolds.**

The earlier finite-symmetry obstruction is not contradicted: the new method passes through a genuinely different, larger CM simple factor and uses its index-two determinant correspondences.

## 4. Products and further CM types

There are three additional consequences.

* For a $K$-simple $V$ of the permitted signature, HC holds on all powers of $V$'s abelian variety together with the CM elliptic curve. In the non-CM case the independent special-linear blocks leave pairings and block determinants; the conjugate Hodge gradings force the signed determinant counts to agree on every embedding, so the only remaining generator is precisely §2. The CM case is the same calculation with one-dimensional blocks.
* A one-negative CM line for a field $P/K$ transfers algebraically to the one-negative line for **every index-two subfield**, by the same half twist. Iterate down quadratic towers. Thus all products of the resulting CM types have HC whenever their common mother field fits the ball. This includes the full cubic configuration and all the rank-four CM factors inside a common real degree-eight Galois closure.
* In particular the variable-field parity example of M104 §5 is resolved: all four biquadratic fields lie inside the same real degree-eight extension. More generally the odd-parity dependencies of real biquadratic fields are generated by the four-line configurations
  $$
[a,b]+[a+b,c]+[a,b+c]+[b,c]
$$
  over $\mathbf F_2$, each inside a degree-eight extension. To see generation, quotient the free binary-line space by these relations; the function $f(a,b)=[a,b]$, zero for dependent pairs, is then a symmetric normalized 2-cocycle. Its elementary-abelian extension gives a left inverse to the point-boundary map $[a,b]\mapsto e_a+e_b+e_{a+b}$, proving exactness. Each configuration admits elliptic corrections and is algebraic by the common-mother construction. Even multiplicities reduce to distinct embedding pairs using the index-two determinant maps. For real $D_4$ and cyclic-quartic closures, cancel the faithful character components separately for each closure. The remaining sign functions factor through the real biquadratic or quadratic quotient, respectively; they are integer-valued of constant parity and hence integer combinations of $1$ and $1-2\delta_j$ there. This reduces them to the preceding case using auxiliary slots from the same closure.

Thus the Eisenstein version also removes M104’s varying-field obstruction, not just its realization premise. The capacity issue for larger normal closures and nonquadratic towers remains separate.

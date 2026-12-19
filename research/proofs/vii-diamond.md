# Diamond 2603.29157v3, the two involutions, and the missing K3 wedge

All varieties are over \(\mathbf C\); cohomology is rational Betti, Chow groups and correspondences are rational, and character calculations are made after adjoining sixth roots of unity and descended in conjugate pairs. A support of *twist* \(b\) means the zero divisor of a nonzero section of \(O_X(b)\), i.e. degree \(6b\) on a sextic fourfold. I use the push-pull convention for correspondences; \({}^tP\) denotes transpose. I distinguish ordinary HC, geometric coniveau, an isometric surface parametrization, and an identity **in Chow**.

## Conclusions

* [Benjamin E. Diamond, current full PDF v3](https://arxiv.org/pdf/2603.29157v3) (the PDF bears 12 November 2026; some HTML/search results still display v2) proves the exchange-invariant support assertion for **Waring rank three**, the Fermat orbit. His rational differential identity is an equivalence in the localized, congruence formulation, not a degree bound or an existence theorem for general plane sextics. His Fermat argument gives a common support of twist at most 150; see §1.
* For **every smooth pair** \(X_{f,g}: f(U)+g(V)=0\), the previously known non-K3 part (rank 2164 primitive) has a stronger result: one smooth projective connected surface \(B\), \(P\in CH^3(B\times X)\), \(n>0\), with \(P{}^tP=-n\pi\) in \(CH^4(X^2)\), for the actual group/primitive projector \(\pi\). This also works separately for the entire primitive block-sign fixed part (1282), or on equal blocks the non-K3 exchange-fixed part (1072). The proof, §§2–4, does **not** assume finite-dimensionality of a general K3 or of a general sextic surface. In particular the complement of the K3 block has no homologically trivial codimension-two cycles in its image. The full remaining degree-zero Chow group and its exchange action are described in §4.
* §5 gives a separate, effective construction I did not find in the project records: affine line and conic graph covers of the two weighted companions, elimination, translation on the elliptic curve, and a sextic norm. It gives a uniform explicit (very large) **support twist** for all 2164 directions, for all smooth split pairs, not just very general ones. It bounds the divisor, **not** the poles in Diamond's vector field or the complexity of a detecting surface. It supplies an independent geometric check on precisely which part is not the problem.
* For **every** smooth ternary \(f\), every rational Hodge class in the whole exchange-fixed middle group is algebraic, including the missing rank-210 block. For *support*, the exact remaining question is \(\bigwedge^2 T(S_f)\subset N^1H^4(S_f^2)\) for the double plane \(S_f\). On that wedge the ordinary Hodge classes are skew-adjoint and soluble by Cayley–Buskin; this does not solve support.
* §6 proves full exchange-invariant support **and the Chow surface identity** if \(T(S_f)\) has a Hodge action of \(\mathbf Q(\sqrt{-3})\), with no further rank assumption. This includes a concrete seven-moduli family and a countable analytically dense collection of nine-dimensional period balls in the 19-moduli double-plane locus, including Picard number two and Waring rank at least ten. The Eisenstein wedge subargument overlaps M107 and [rStation 164, §§9–10](https://rstation.ai/problems/hodge_conjecture/papers/164); I give the proof, not a priority claim. It needs neither an unspecified Kuga–Satake inclusion upgraded by fiat to Clifford multiplication, nor the full higher-exterior-power problem of M115.
* None of these assertions deals with a very general nonsplit member of the project \(3+3\) parity system, or certifies a rank-416 IR marking. See §7.

## 1. What Diamond proves

Put \(U=X, V=iY\). Diamond's \(f(X)-f(Y)\) becomes \(f(U)+f(V)\), and \(\iota(X,Y)=(iY,-iX)\) becomes \(\sigma(U,V)=(V,U)\). On using \(L=U+V,M=U-V\) it becomes the sign of \(M\), but the equation in \(L,M\) is **not** ordinarily split. The block sign \(\tau(U,V)=(U,-V)\) of the displayed split equation is another involution. Both have determinant \(-1\). Conjugacy in the ambient linear group is not equivariant identification of the two actions on this fixed equation.

[Diamond §§2–3, in particular Theorems 2.3, 2.7, 2.13, the identity in §2.12, Question 3.1 and Theorem 3.16](https://arxiv.org/pdf/2603.29157v3): Griffiths poles give the filtered primitive classes, plus the ambient middle line separately. For the sextic question it suffices to treat every **ordinary** degree-12 polynomial \(A\) with \(\sigma^*A=-A\). For each one one asks for six homogeneous rational functions \(v_i\) of degree 7, regular at the generic point of \(F=0\), with

\[
 A-2v(F)+F\operatorname{div}v\ \in F^3\mathbf C[Z]_{(F)},\qquad v=\sum v_i\partial_i.
\]

A common denominator prime to \(F\) may be used. The negative polynomial sign is compelled by the determinant on the volume form. The pole-three space surjects onto filtration \(F^2\) of the primitive space; average to take the correct sign. The conjugate filtration supplies the rest, and finite bases allow a product of denominators/supports. This is not merely a test for a basis of the middle Jacobian quotient \(R_{12}\): the higher filtration matters too. The ambient class can be supported by a hyperplane and disappears off any positive-twist divisor. Equality as rational functions is sufficient, but the proof of necessity only gives the congruence (compare Remark 3.14).

Here is an independent way of checking the exactness step, which avoids any ambiguity about global primitives on projective space. Shrink to an affine principal open of \(\mathbf P^n\) meeting \(X\), inside a coordinate chart, deleting the given support if necessary. Its section of \(X\) is smooth affine. Modulo regular forms and exact differentials a top form of pole \(q+1\) along \(X\) reduces to a simple log pole by primitives of pole at most \(q\): in a trivialization, the leading term of \(d(F^{-h}\beta)\) is \(-h F^{-h-1}dF\wedge\beta\). This map onto top principal parts is surjective by smoothness, and the lifts exist by affineness. The residue of the simple pole then represents the restricted residue class. If that class is zero, affine algebraic de Rham comparison gives a regular primitive on the affine section of \(X\); lift it by the affine log residue sequence and subtract its differential with the appropriate sign. What remains is regular. Conversely both a regular form and a differential give zero residue class. With \(\Omega=\iota_{\rm Euler}(dZ_0\wedge\cdots\wedge dZ_n)\), the primitives are represented on the chart by \(-\iota_v\Omega/F^q\), \(\deg v_i=dq-n\), by dehomogenizing and rehomogenizing. Their differential is \((qv(F)-F\operatorname{div}v)\Omega/F^{q+1}\). This proves the varying-open version needed here. No controlled common pole order follows from it.

**Fermat verification.** In the rank-three case smoothness forces the three linear forms independent, so after absorbing coefficients and using the same frame twice one has \(F=\sum_{i=1}^6 Z_i^6\). For a capped monomial \(Z^a\), \(a_i\le4,\ |a|=6q\), \(q=1,2\), the six integers \(b_i=a_i+1\in[1,5]\) total 12 or 18. Diamond's finite subset lemma (Lemma 3.4) gives \(I\) with \(\sum_I b_i=6\). One quick check: without a six-sum there is at most one 3 and one cannot use both members of either pair \((1,5),(2,4)\). For the remaining alphabet \(\{1,2,3\}\) six entries with total at least 12 force a six-sum (three 2's, or use the 1's); for \(\{1,4,3\}\), at least two 1's together with a 4 or six 1's would suffice, and the other counts cannot give 12 or 18. For \(\{5,2,3\}\) there are at most two 2's, hence at least three 5's and total over 18; \(\{5,4,3\}\) already totals over 18. With \(\nu_I=\sum_I Z_i\partial_i\),

\[
 v=\frac{Z^a\nu_I}{q\nu_I F},\qquad \nu_I^2F=6\nu_I F,\qquad \operatorname{div}v=0,
\]

so the strict numerator identity holds. For uncapped inputs divide \(A/q=dF(v')+r\) by the Fermat partials, solve the capped remainder \(qr\), and add \(Fv''\) for the pole-\((q-1)\) problem on \(\operatorname{div}v'\). Indeed \(q(Fv'')(F)-F\operatorname{div}(Fv'')=F((q-1)v''(F)-F\operatorname{div}v'')\). The terminal scalar functional vanishes except on monomials \(a=6b\), and there is
\[
 \frac{1}{q!}\prod_i\prod_{0\le j<b_i}\frac{6j+1}{6}.
\]
It therefore cancels on swapped differences even if intermediate division choices do not commute with the swap. This proves the strict identity in this case.

**Small explicit common support.** No singleton can be chosen, nor can its complement be a singleton (the complement totals 6 or 12). On \(X\), complementary partial sums are negatives. Take the 15 unordered pairs and one triple from each of the ten complementary triple partitions, and multiply the corresponding \(\sum_I Z_i^6\). These 25 factors have total twist 150 and support the entire fixed group including the ambient line. This bounds the zero set on \(X\), not a prescribed square-free denominator in the ambient differential identity. The partial-sum locus is also where a relative-scaling fiber \(a t^6+b=0\) becomes the whole torus; it should not be treated as the branch locus of a map finite there. For general \(f(U)+g(V)\) the whole-block Euler field still works on the weight-six shifted slice, not on arbitrary monomials. In particular it does not address the K3 wedge.

The minimum-rank ternaries form a projective orbit of dimension 8 in \(\mathbf P^{27}\), with finite stabilizer; in the parity system the saturated **pair with exchange** is an orbit of dimension 17 (centralizer \((GL_3\times GL_3)/\mathbf G_m\), up to finite components). This is not variation of plane-curve moduli. The full equal-block locus after that saturation has dimension \(27+17-8=36\): in split coordinates an off-diagonal infinitesimal change contributes the mixed bidegrees \((5,1),(1,5)\), independently because the partials of smooth \(f\) are linearly independent. The general plane sextic has 19 moduli.

[Voisin, Definition 0.3, Remark 0.5 and Lemma 1.4](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms220116.pdf#page=3) require more for the small-source parametrization than merely finding a divisor or a surjection: the transpose into the required dimension must preserve the pairing up to a nonzero scalar. [§3, Theorem 3.3, equation (16) and Lemma 3.5](https://www.ms.u-tokyo.ac.jp/journal/pdf/jms220116.pdf#page=22) concern the family argument and the antisymmetrized products. A statement for the general member of the large invariant system cannot be inferred from a single split fiber. Conversely §§3–4 below obtain a surface and a Chow identity without that family argument.

## 2. Exact split motive, including the phase and the graded swap

Let \(f,g\) define smooth plane sextics \(C_f,C_g\) (genus 10), \(Y_f:u^6=f(x)\subset\mathbf P^3\), \(Y_g:v^6=g(y)\), \(S_f:w^2=f(x)\) the smooth double plane, and similarly for \(g\). Set \(\xi\) primitive of order six, \(\alpha^2=\xi\) so \(\alpha^6=-1\), \(\delta u=\xi u\), \(r(U,V)=(U,\xi V)\), \(\tau=r^3\). A subscript \(k\) denotes eigenvalue \(\xi^k\) of pullback. Write \(P_k\) for the primitive part in degree four on \(X\).

The degree-six rational map
\[
 Y_f\times Y_g\dashrightarrow X,\qquad ([x:u],[y:v])\longmapsto[vx:\alpha uy]
\]
has base ideal \((u,v)\) locally. Blow up \(C_f\times C_g\), obtaining \(p:W\to Y_f\times Y_g\) and \(m:W\to X\). In fact
\[
 W/\langle(\delta,\delta)\rangle=\operatorname{Bl}_{C_f\sqcup C_g}X=:X'.
\]
On the chart \(x_i=y_j=1,v=u\lambda\) the quotient keeps \(x,y,\lambda\) with \(g(y)=\lambda^6 f(x)\), mapping to \([\lambda x:\alpha y]\). This is the blow-up chart along the endpoint, and the other chart is reciprocal. For the finite map \(q:W\to X'\), \(q_*q^*=6\), \(q^*q_*=\sum_{j=0}^5(\delta^j,\delta^j)^*\) **in Chow**, by the fiber product and generic degrees. The two deck transformations induce \(r,r^{-1}\). The blow-up additions on both sides are killed by nontrivial rotation characters: on the centers the induced actions are trivial and projective-bundle hyperplane classes are preserved. Hence, for \(k\ne0\), the maps \(p_*m^*,m_*p^*/6\) are inverse isomorphisms of Chow summands
\[
 h(X)_k\simeq h(Y_f)_k\otimes h(Y_g)_{-k}.
\]
For \(k=3\) the degree-three covers \(Y\to S\), \(w=u^3\), with inverse on the pullback image given by pushforward divided by three, identify the right hand side with \(N_f\otimes N_g\), \(N_f=(S_f,(1-j_f^*)/2)\), \(j_f\) the covering involution. Its realization is \(V_f=H^2(S_f)_{h^\perp}\), \(h\) the degree-two polarization (the quotient is \(\mathbf P^2\)).

For \(k=0\), \(h(X)_0\) retracts from \(h(W)^{\mu_6\times\mu_6}\), the sum of \(h(\mathbf P^2)^{\otimes2}\) and \(h(C_f\times C_g)(-1)\). In primitive degree four the join is exactly \(H^1(C_f)\otimes H^1(C_g)(-1)\): on \(W\) use the exceptional inclusion times pullback from its base. The pairing there is minus the product pairing by the exceptional normal bundle. It is invariant under the diagonal. It is orthogonal to the endpoint blow-up additions and the ambient square: restriction to the endpoint sections of the exceptional bundle, or integration of the ambient square along its lines, gives only combinations of the two factor divisor classes on \(C_f\times C_g\). They pair to zero with \(H^1\otimes H^1\). Thus the join survives injectively; dimension below gives equality. It is supported on \(f(U)=g(V)=0\) inside \(X\).

For a check, the nontrivial \(H^2(Y)_k\) have \((2,0),(1,1),(0,2)\) dimensions \((6,15,0),(3,18,0),(1,19,1)\) for \(k=1,2,3\), and the conjugates for \(5,4\). Indeed the residues have the factor \(u^{k-1}\) and ternary Jacobian degree \(3-k+6j\) for \(j=0,1,2\), with Hilbert series \((1+\cdots+t^4)^3\). Each nontrivial \(P_k\) has rank 441, leaving \(2605-5\cdot441=400\). The ambient middle line is extra.

For \(f=g\), the exchange lifts to \((\delta^{-1},1)\circ\mathrm{flip}\), whose square is diagonal. Hence the action on the \((k,-k)\) block is \(\xi^{-k}\) times the graded flip, to the opposite block. It is **minus** the flip on \(V_f^{\otimes2}\) and the geometric flip on the join (thus minus the ungraded flip of the two odd cohomologies). The first minus also holds on the Chow tensor \(N_f^{\otimes2}\), not only on Betti realization. The fixed primitive table is

|exchange-fixed source|rank|\(h^{3,1},h^{2,2},h^{1,3}\)|
|---|---:|---:|
|\(\bigwedge^2H^1(C_f)(-1)\)|190|45,100,45|
|paired \(\pm1\)|441|90,261,90|
|paired \(\pm2\)|441|54,333,54|
|subtotal|1072|189,694,189|
|\(\bigwedge^2 V_f\)|210|19,172,19|
|total|1282|208,866,208|

The sign \(\tau\) instead fixes \(P_0\oplus P_2\oplus P_4\), dimensions \(400+882=1282\), with the same total Hodge numbers. The entire non-3 part has rank \(400+882+882=2164\). In particular solving the split sign is not solving the split exchange.

**Ordinary HC and the precise remaining support question.** The first three rows are supported by §§3 or 5. A Hodge class in a surface-generated piece lifts rationally by semisimplicity of polarizable Hodge structures and is algebraic by Lefschetz \((1,1)\). In the last row contraction with the cup form identifies rational \((2,2)\) tensors with skew-adjoint Hodge endomorphisms \(A\) of \(V_f\). Extend by zero on the polarization. For a nonzero rational \(t\) off a finite set,
\[
 G=(1+tA)(1-tA)^{-1}
\]
is a rational Hodge isometry of the full K3 \(H^2\). By [Buskin](https://arxiv.org/abs/1510.02852) or [Huybrechts, Corollary 0.4](https://arxiv.org/html/1705.04063v4) it is algebraic. Then \(A=t^{-1}(G-1)(G+1)^{-1}\) is algebraic by Cayley–Hamilton, using algebraic degree-two and primitive projectors. Push through the indicated split correspondences. No limit of cycles is required. This settles **ordinary invariant HC for every smooth \(f\)**, not the generalized assertion. The symmetric part of \(V_f^{\otimes2}\), including the \((4,0)\) line, lies in the exchange-negative block. For unequal blocks the full ordinary degree-four question is exactly HC on \(S_f\times S_g\) in degree four; all other Künneth terms are Tate or elementary divisor terms.

Write \(T=T(S_f)=NS(S_f)_{\mathbf Q}^\perp\). The terms of \(\bigwedge^2V_f\) with a divisor factor are supported, by the algebraic NS projector (inverse intersection matrix). Thus **full exchange support iff \(\bigwedge^2T\subset N^1H^4(S_f^2)\)**. The reverse implication back to the K3 square is important: equal-dimensional algebraic correspondences preserve \(N^1\). In degree four one can use strictness of weights/resolutions for the Gysin description by degree two on smooth threefolds mapping into the support, with smaller surface classes included. Composing such a source with a degree-zero correspondence still gives a cycle of dimension three on the source times target and hence support of dimension at most three. This also explains why a list of algebraic endomorphisms cannot by itself solve the remaining support problem.

## 3. Elliptic companions and a Chow finiteness improvement

Here is the geometric input to the surface construction. For \(e=1,2\) take respectively
\[
 E_1:u^6=a^3+b^2\subset\mathbf P(1,2,3),\qquad
 E_2:u^3=a^3+b^3\subset\mathbf P^2,
\]
with \(\rho u=\xi^e u\), fixed origin at \(u=0\). These are smooth elliptic curves, with \(H^1\) characters \(\pm e\) (local multiplier at the origin). Use \(z\) for the sixth-root coordinate on \(Y_f\). The diagonal \(G=\langle(\delta,\rho)\rangle\) quotient of \(M=Y_f\times E_e\) is birational to
\[
 W_{f,1}: f(x)=r^3+s^2\subset\mathbf P(1,1,1,2,3),\qquad
 W_{f,2}: f(x)=r^3+s^3\subset\mathbf P(1,1,1,2,2).
\]
The formulas are \((r,s)=((z/u)^2a,(z/u)^3b)\) or \((z^2a/u,z^2b/u)\). Over \(x\ne0,f(x)\ne0\) the map is precisely the degree-six étale quotient. The cones are smooth away from their vertices by the smoothness of \(C_f\). The canonical weights are \(-2,-1\); the first is smooth and the second has three isolated \(\tfrac12(1,1,1)\) points. They are klt Fano. A smooth projective resolution \(T_e\) of the **actual finite quotient** \(Q=M/G\) is rationally connected by [Zhang, Theorem 1 and Proposition 1](https://arxiv.org/html/math/0408301v3), and birational invariance for smooth models.

For the graph closure \(\Gamma:M\dashrightarrow T_e\) one has
\[
 {}^t\Gamma\Gamma=\sum_{g\in G}\Gamma_g\quad\text{in }CH^3(M^2).
\]
Indeed the composition is supported on \(M\times_Q M\), finite over \(M\). Its dimension-three components are the graphs, with multiplicity one on the generic étale locus, and no cycle of this dimension can come from the complement. This argument uses \(T_e\to Q\), not an arbitrary birational Fano model in place of a morphism to the finite quotient. Thus \(h(M)^G\) retracts from \(h(T_e)\). Rational connectedness gives vanishing of degree-zero zero-cycles over algebraically closed extensions, hence the representability assumption of [Gorchinskiy–Guletskii, Theorem 8](https://arxiv.org/html/0806.0173v3#Thmtheorem8). Their threefold decomposition gives finite-dimensionality in Kimura's sense and generation of \(H^3(T_e)\) by \(H^1\) of curves with twist \((-1)\): the Picard part of an abelian variety is split from a curve by ample curve restriction and a complementary isogeny.

In realization this gives codimension-two correspondences from curves onto
\[
 U_{f,e}=(H^2(Y_f)\otimes H^1(E_e))^G
  =H^2(Y_f)_e H^1(E_e)_{-e}\oplus H^2(Y_f)_{-e}H^1(E_e)_e
\]
(rank 42). Do this on both sides with the same elliptic curve. Exterior product, restriction to the elliptic diagonal and integration over it give codimension **three** on the product of the two source curves times \(Y_f\times Y_g\); the elliptic pairing is perfect between opposite characters. Thus the images span exactly the two matching tensor blocks \(P_e\oplus P_{-e}\) after projection and transfer. The join already has a surface source. This is the input of the project's `v-invariant` VI3, not yet the isometric assertion.

**An extra retraction that avoids assuming finite-dimensionality of \(Y_f\).** Put \(D=h(Y_f)_{\{e,-e\}}\), \(L=h^1(E_e)\), using the fixed origin. Insert the coevaluation \(L\otimes L^\vee\) after \(D\), project \(D\otimes L\) onto its diagonal invariants, then take the categorical partial trace over \(L\). The resulting endomorphism of \(D\) is
\[
 \frac16\sum_{j=0}^5(\delta^{j})^*|_D\,[-(\xi^{ej}+\xi^{-ej})]=-1_D.
\]
The trace is exact in Chow: it is a scalar in \(\operatorname{End}(\mathbf 1)=\mathbf Q\), computed by realization, with the odd sign of \(H^1\). The last equality is a group-ring identity. Therefore \(D\) retracts from \(h(T_e)\otimes L^\vee\), up to this harmless sign. In particular it is finite-dimensional. Together with §2 this proves finite-dimensionality for the entire non-3 primitive summand of \(X\):
\[
 \pi_{\rm prim}=\Delta_X-\tfrac16\sum_{i=0}^4 h^{4-i}\times h^i,\qquad
 e_3=\tfrac16\sum_{j=0}^5(-1)^j(r^j)^*,\qquad
 \pi_{\rm out}=\pi_{\rm prim}(1-e_3),
\]
where here \(h=c_1(O_X(1))\). All these are self-transpose Chow idempotents; the exchange normalizes the rotation by inversion and commutes with \(e_3\). The same conclusions hold for the sign-fixed and exchange-fixed subprojectors of \(\pi_{\rm out}\).

## 4. One surface, scalar intersection identity, Chow consequences

**Normalization lemma.** Let \(\pi={}^t\pi=\pi^2\in CH^4(X^2)\) realize only a subspace \(H\) of the primitive middle cohomology of a smooth projective fourfold. Suppose \(H\) is spanned by codimension-three correspondences from \(H^2\) of smooth projective surfaces. Then there is a single smooth projective connected surface \(B\), \(P\in CH^3(B\times X)\), with \(\pi P=P\) and
\[
 P{}^tP=-n\pi,\quad n\in\mathbf Z_{>0},
\]
first in Betti realization, and **in Chow** if the summand \((X,\pi)\) is finite-dimensional.

Proof. Project onto \(\pi\) and on the source restrict to the primitive surfaces for very ample classes \(a_i\), using the degree-two primitive pairing on the relevant cohomology (subtract \(a_i\times a_i/a_i^2\) from the diagonal). Missing ample directions map to algebraic classes; supply these instead from the primitive difference of the two rulings of \(\mathbf P^1\times\mathbf P^1\) by product cycles. The transposes \(Q_i\) on \(H\) are then jointly injective with primitive images. Combine them into a single primitive injection by taking a smooth complete-intersection surface in the product of the \(s\) sources, cutting \(2s-2\) times by the sum of their very ample classes, and summing the restricted pullbacks. Bertini and connectedness apply (for \(s=1\) do nothing). Mixed pairings vanish by primitiveness, and a same-factor pairing acquires the positive factor
\[
 \lambda_i=\frac{(2s-2)!}{(2!)^{s-1}}\prod_{l\ne i}\int a_l^2.
\]
The resulting classes are primitive for the restricted sum by the same computation. Hodge–Riemann shows the scaled direct sum remains injective. Denote the resulting correspondence out of \(H\) by \(Q\), taking \(Q\pi=Q\).

The endomorphism \(A=-{}^tQ Q\) on \(H\) is rational, algebraic, selfadjoint for the cup form and positive definite for its Hodge metric: the primitive surface form has the opposite sign to the fourfold form after the twist (primitive \((1,1)\) is negative, primitive \((2,2)\) positive). Hence it is semisimple with positive real eigenvalues. There are rational polynomials \(p_j\) with \(\sum_j p_j(A)^2=A^{-1}\). Indeed \(R=\mathbf Q[A]\) is finite étale and \(R_{\mathbf R}\) is a product of real fields, with all coordinates of \(A^{-1}\) positive. The linear map \(\operatorname{Sym}^2 R\to R\) given by multiplication has in this fiber a positive definite Gram matrix over \(\mathbf R\), diagonal in the primitive idempotent basis. Its rational affine fiber has dense rational points by solving linear equations. A positive definite rational Gram matrix is a sum of rational squares by rational diagonalization and the four-square theorem on positive rationals.

Use the copies \(Qp_j(A)\) into **identical** copies of that one surface, and again combine by complete intersection. The second scaling factor \(n=\lambda_i\) is now independent of the copy. Taking the transpose gives the desired \(P\); the two successive combinations avoid a dependence of the Gram matrix on the chosen number of squares. All other cohomological degrees are killed by \(\pi\). In the Chow endomorphism ring with unit \(\pi\), \(D=\pi+P{}^tP/n\) is homologically zero and self-transpose. For a finite-dimensional summand it is nilpotent by [Kimura's nilpotence theorem, Proposition 7.5](https://www.ams.org/tran/2009-361-03/S0002-9947-08-04582-0/S0002-9947-08-04582-0.pdf#page=5). Replace \(P\) by \((\pi-D)^{-1/2}P\), using the finite binomial expansion in \(D\). This proves the equality in Chow, with the same scalar. No inverse Lefschetz operator on a general fourfold is being assumed.

For §3 the lemma applies directly. It gives the pairing in Voisin's Definition 0.3(b) on the stated summands and in fact a representative of the projector supported on a divisor times itself (the image of the dimension-three cycle on \(B\times X\)). It kills \(CH_0\) on the summand after every field extension, since \({}^tP\) lands in \(CH^3(B)=0\). It also kills \(CH^2_{\rm hom}(X)\) over \(\mathbf C\): \({}^tP\) lands in \(\operatorname{Pic}^0(B)\), where the Abel–Jacobi map is injective, while \(H^3(X)=0\). Thus for these summands the cycle map in codimension two is an isomorphism onto the rational Hodge classes. An ambient middle line can be included if desired (same positive pairing sign and a Tate summand).

**Exact degree-zero consequence.** The other ambient projectors do not contribute to \(CH_0(X)^0\). Hence §2 gives
\[
 CH_0(X)^0\simeq\frac{(1-j_f^*)(1-j_g^*)}{4}\,CH_0(S_f\times S_g).
\]
Over \(\mathbf C\) the right hand side is the span of products of degree-zero zero-cycles: all points are products, and \(j_f\) acts by \(-1\) on the degree-zero part by the quotient to \(\mathbf P^2\). Thus \(CH_0(X)^{0,\tau}=0\). For \(f=g\), the exchange-fixed degree-zero group corresponds **exactly** to the span of \(a\times b-b\times a\) for degree-zero \(a,b\), not just an injection of that span. The sign is the phase in §2. Its vanishing is precisely the corresponding K3 antisymmetry assertion of Voisin. It follows, in particular, on the locus in §6.

## 5. An explicit support bound from two affine graph covers

Here is an alternative not needing a non-effective choice of curves on the compactified Fano models. The estimate is deliberately crude. Set
\[
 \begin{array}{ll}
 D_1=40\,6^7\,3^2\,5\,7,&d_1=12D_1,\\
 D_2=72\,6^{13}\,4^2\,7^2,&d_2=18D_2,\\
 a_e=2d_e+2,&b_1=2d_1+1,\quad b_2=3(d_2+1).
 \end{array}
\]
For **every** smooth split pair the whole primitive \(k\ne3\) part, plus the ambient middle line, is supported by a divisor of twist at most
\[
 \boxed{\quad 6+12\sum_{e=1,2} a_e(b_e+1).\quad} \tag{1}
\]
For the full sign-fixed group one may keep just \(e=2\) in the sum. The bound is for existence of an equation on \(X\), without a rationality-of-coefficients assertion on the arbitrary complex input. The key is that a finite part of the evaluation can be cut out using only leading coefficients, and that the source map extends over an affine-line factor **before** making it finite.

### 5.1. Dominant three-dimensional evaluations

Use the smooth open \(W^\circ\) of the weighted model in §3 given by \(x\ne0\). Over \(\mathbf P^2\) it lies in the total space of \(O(2)\oplus O(m)\), with \(m=3,2\) respectively. For \(e=1\) use a line \(B\) in the base and sections \(R,S\) on it of degrees 2,3. For \(e=2\) use a smooth conic \(B\) and sections of degrees 4,4 on its parametrizing \(\mathbf P^1\). Write \(B\) also for its equation, and lift the sections to plane forms. Choose
\[
 f=R^3+S^p+B G,\qquad p=2,3\quad\text{respectively},\quad\deg G=6-e.
\]
Along the graph the normal sequence in \(W^\circ\) is the kernel of the following maps on \(\mathbf P^1\):
\[
 \begin{array}{ll}
 O(2)\oplus O(3)\oplus O(1)\longrightarrow O(6), &(3R^2,2S,-G),\\
 O(4)^{\oplus3}\longrightarrow O(12), &(3R^2,3S^2,-G).
 \end{array}
\]
The splitting in the ambient bundle follows by subtracting the lifted sections; the last direction is the plane normal to \(B\). In coordinates \([l:t]\) on the parametrizing line, take restrictions
\[
 (R,S,G)=(l^2,t^3,l^3t^2),\qquad (l^4,t^4,l^4t^4),
\]
respectively. These lift by restriction of plane forms. The maps are onto bundles and become isomorphisms on sections after twisting by \(-1\): in the first case the covered \(l\)-exponents are \(4,5;0,1,2;3\), in the second \(8,9,10,11;0,1,2,3;4,5,6,7\). The kernels have rank two, degree zero and no sections after this twist, hence are \(O^2\). The restriction of \(f\) to the chosen \(B\) has simple roots; varying by \(B^2\) times general forms preserves the data and gives smoothness away from \(B\) by Bertini.

For clarity about parameters, take triples of binary forms \(b_i\) of degree \(e\) giving the parametrized line or conic, and binary forms \(R,S\) of degrees \((2,3)\) or \((4,4)\). This gives 13 or 19 affine coefficients; impose the 7 or 13 coefficients of
\[
 f(b_0,b_1,b_2)=R^3+S^p.
\]
At the exhibited graph their differentials have full rank: infinitesimal variations of the base parametrization give all plane normal sections by the Euler sequence and \(H^1(T_{\mathbf P^1})=0\); variations of the two graph coordinates are free, and \(H^1(O^2)=0\) in the normal sequence. The four redundant directions are coordinate changes on the source (three) and common weighted scaling (one). Impose four transverse affine linear conditions to these directions. The remaining 9 or 15 parameters cut out a smooth local surface, with tangent space the two normal sections. Evaluation with a moving point of \(\mathbf P^1\) has invertible differential, since these sections span the normal bundle there. This also proves dominance **for general \(f\)**: the coefficient equations remain submersive in the parameters when \(f\) varies, and the full-rank evaluation condition is open. Choose an affine point of the source and \(x_0\ne0\) on its image. On an irreducible component invert a nonzero 7- or 13-row square Jacobian minor \(J\) in the sliced parameters and a rank minor \(L\) of the coefficient matrix of the \(b_i\) (size 2 or 3). This gives a smooth affine surface \(A\). The morphism
\[
 A\times\mathbf A^1\longrightarrow W^\circ
\]
is everywhere defined, because the \(b_i\) have no common projective zero, and is dominant generically finite. In particular every class of \(H^3(W^\circ)\) pulls back to zero, by affine vanishing on the smooth complex surface \(A\) and contractibility of the line. Removing the point at infinity in the parameter line is intentional.

### 5.2. Making a finite cover over an explicitly bounded open

On the chart \(x_0=1\) use target variables \(x_1,x_2,r,s\). The graph is a component in affine space with the sliced parameters, line parameter \(t\), four target variables and an inverse variable \(h\) (total \(N=15,21\)). Its additional equations are
\[
 x_i b_0=b_i\ (i=1,2),\qquad r b_0^2=R,\quad s b_0^m=S,\quad hJ L b_0=1,
\]
where the binary forms are evaluated at \((1,t)\). The coefficient equations have degree at most six; \(\deg J\le 5\cdot7,5\cdot13\), \(\deg L\le2,3\), \(\deg b_0\le2,3\) in the affine variables. Thus the five additional degrees are at most \((3,3,5,7,40)\) or \((4,4,7,7,72)\). The component has degree at most \(D_e\) by affine Bézout. Its image is dense in the affine threefold; this threefold is finite over \(y=(x_1,x_2,r)\) since the equation is monic in \(s\).

For each of the \(N-3\) remaining coordinates \(w\) project the graph to \((y,w)\). Its closure is an irreducible hypersurface of degree at most \(D_e\): a generic complementary linear slice of the image lifts to isolated points of a linear slice of the graph, which bounds the degree (the dimensions here agree). Its equation has positive degree in \(w\) since \(y\) is dominant. Multiply the leading coefficients in \(w\), obtaining a nonzero \(G_e(y)\) of degree at most \(d_e\). Off this hypersurface all coordinates are integral over the localized polynomial ring. Thus the graph is finite there over the three-space and hence finite **surjective** onto the corresponding open of the affine threefold by dominance and closedness. Pullback by this finite map is injective on ordinary rational cohomology by proper degree and Poincaré duality (or compactly supported duality). The graph map is a restriction of the preceding evaluation, so every class in \(H^3(W^\circ)\) restricts to zero here. It would not have sufficed just to note that the *finite* source is affine of dimension three.

### 5.3. Pulling back, contracting, and descending the equation

The divisor-to-equation step here uses **integral** $\operatorname{Pic}(X)=\mathbf Z[\mathcal O_X(1)]$: weak Lefschetz gives integral $H^2$, while $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$ by the hypersurface sequence. The exponential sequence and GAGA then identify the groups. See the [source and pairing audit](../reviews/vii-shioda.md).

For \(M=Y_f\times E_e\) transfer a class in \(H^3(M)^G\) to \(H^3(W^\circ)\) by the graph closure in \(M\times W^\circ\), proper over \(W^\circ\). On \(f(x)\ne0\) this is the usual finite étale transfer: the displayed formulas of §3 there have the finite inverse correspondence obtained by the six choices of \(z\), with \(u\ne0\), so no added graph pieces over that open. Pulling back gives six times the class. Consequently a support divisor on \(M\) is given by the product of \(x_0zu\) and the homogenization
\[
 (x_0^2u^{w_e})^{d_e}G_e\left(x_1/x_0,x_2/x_0,\frac{z^2a}{x_0^2u^{w_e}}\right),\qquad w_1=2,\quad w_2=1.
\]
This section is nonzero by dominance; its product with \(x_0zu\) has type \(O_Y(a_e)\boxtimes L_e\), \(\deg L_e=b_e\), since \(O_{E_e}(1)\) has degree 1,3 respectively.

Contract the two elliptic factors as in §3, **translating one factor first**. Translation acts trivially on cohomology. Choose it to avoid coincidences of the finitely many fibers \(Y\times\{p\}\) contained in the two support divisors. Their inverse images on \(Y_f\times Y_g\times E_e\) then meet properly: a common divisor could only be over such a fixed elliptic point, since at a general elliptic point the two equations involve independent variables. Cup product with supports and proper projection show the contraction is supported on the image of the intersection. Its pushed divisor has class \(a_e b_e(H_f+H_g)\) **in the Chow group**, by multiplying the two external divisor classes and integrating over \(E_e\); \(H_f,H_g\) are the two hyperplane classes on the product of sextic surfaces. For any component whose image has smaller dimension, a general fiber is the whole elliptic curve, so both original equations vanish identically on that curve. Such images are covered by adding the restrictions at general fixed elliptic points of the two original equations. This gives a genuine section of bidegree \((A_e,A_e)\), \(A_e=a_e(b_e+1)\), vanishing on the entire image. It lifts to a bihomogeneous polynomial \(K\) in the two sets of four projective coordinates by the hypersurface sequences and Künneth.

On \(X\) outside \(f(U)=0\) take the norm
\[
 \prod_{z^6=f(U)} K((U,z),(V/\alpha,z)).
\]
It is a homogeneous polynomial of degree \(12A_e\), by the symmetric product or monic resultant. It is not identically zero on \(X\): this open has the finite cover by the corresponding dense open of \(Y_f\times Y_g\) from §2. On the complement of its zero set every lift avoids the support. The cohomological transfer therefore gives support on the target, with \(f(U)\) added for the excluded locus and for the join and ambient class. This proves (1) on the open of pairs admitting the evaluations.

Finally approach any smooth pair by such pairs. Sections of the fixed twist on the smooth hypersurfaces form a vector bundle (the hypersurface sequence); projectivize and pass to a convergent subsequence, so the limit is a nonzero section on the limiting fiber. The character subspaces form local systems. A compact singular cycle disjoint from the limiting divisor stays disjoint from nearby divisors after smooth local trivialization. Its pairing with any parallel class in the indicated subspace must vanish by the nearby assertion. The universal coefficient theorem on the complement proves the limiting support claim. This step does not require that the special parameter scheme of free conics stay smooth, or that pole orders specialize well.

## 6. Full support and Chow surface identity on the Eisenstein locus

Assume a unital Hodge action \(K=\mathbf Q(\theta),\theta^2=-3\) on \(T(S_f)\). I spell out the transfer since restricting only to surfaces already presented by an elliptic equation would miss most of the assertion. This second-exterior argument is related to [rStation 164](https://rstation.ai/problems/hodge_conjecture/papers/164) and `vi-elliptic-symmetric`, and does not require a solution of the higher exterior powers.

### 6.1. Transfer to a twelve-point elliptic model

For a square-free binary form \(g\) of degree 12 the Weierstrass elliptic surface \(J_g:y^2=x^3+g(t)\) over \(\mathbf P^1\), fundamental line bundle \(O(2)\), is a smooth K3. At simple zeros the cuspidal fibers have smooth total space; the usual relative cubic with section has canonical bundle pulled back from \(K_{\mathbf P^1}+O(2)\) and \(R^1\pi_*O=O(-2)\). The section and fiber span a hyperbolic plane \(U\). The order-three automorphism multiplying \(x\) by \(\zeta_3\) fixes the section and the genus-five double cover \(x=0\), of total Euler characteristic \(-6\). The topological Lefschetz formula gives trace \(-8\) on \(H^2\), hence fixed rank two. Thus \(V=U^\perp\) is a rank-ten \(K\)-space with period ball of dimension nine. The marked family contains an open of this ball: the 12 unordered distinct cusp values modulo \(PGL_2\) have dimension nine; by local Torelli a locally constant marked period keeps the surface and the fiber class fixed, hence its pencil and cusp values up to coordinate change. This gives full image dimension and hence an open. No global surjectivity statement for this particular Weierstrass family is needed.

Put \(\dim_K T=m\le10\). The adjoint of \(\theta\) is \(-\theta\): endomorphisms of \(T\) are detected on \(H^{2,0}\), since \(T\) is simple by polarization and absence of rational \((1,1)\) classes, and adjunction on the period eigenvalue is conjugation. With \(q\) the cup pairing,
\[
 H(x,y)=\tfrac12\left(q(x,y)+q(\theta x,y)/\theta\right)
\]
is Hermitian, linear in the first variable, trace \(q\), signature \((1,m-1)\). Likewise on \(V\). For \(m<10\) add \(10-m\) negative Hermitian lines and adjust the last negative rational coefficient to match the determinant modulo \(N_{K/\mathbf Q}(K^*)\) (the norm subgroup). The classification by dimension, determinant and signature over an imaginary quadratic field, e.g. [Schoen, §7](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/D00460E4E67FC245D3C2943B5758216E/S0010437X98000682a.pdf), gives the embedding. For \(m=10\) there is no coefficient to adjust. Each diagonal Hermitian entry \(c\) gives trace matrix \(\operatorname{diag}(2c,6c)\), so \(\det q_T\) is a square. The rank-two NS form then has determinant minus a square by the K3 lattice, and is rationally hyperbolic. Witt cancellation from the full K3 lattice gives \(q_T\simeq q_V\). Equality of trace forms implies Hermitian equivalence here: the difference has hyperbolic trace, a trace-isotropic vector is Hermitian isotropic, split off a Hermitian hyperbolic plane and repeat by rational Witt cancellation, then use Hermitian cancellation.

Choose the action, or its conjugate, to match the period embedding. The rational unitary group is dense in the identity component of the real one: rational elements of the skew-adjoint Lie algebra are dense and the Cayley transform covers a neighborhood of the identity; take products. The real group is transitive on the positive lines. Move the embedded period into the marked open. Its orthogonal complement to the embedded \(T\) in \(V\) is of type \((1,1)\), and \(T\) itself has no rational divisor. Thus the transcendental part of that \(J_g\) is exactly the embedded \(T\). Extend to a full rational Hodge isometry by Witt extension on the K3 lattices (the complements are algebraic). [Buskin](https://arxiv.org/abs/1510.02852) supplies algebraic transport in both directions. [Huybrechts, Theorem 0.2](https://arxiv.org/html/1705.04063v4) also gives an isomorphism of rational Chow motives for the isogenous surfaces; this latter input is used for finite-dimensionality, not for identifying a chosen period map.

### 6.2. The second exterior construction and degrees

Take \(C:u^6=g(t)\) and \(E:Y^2=X^3+1\). The map \(C\times E\dashrightarrow J_g\) given by \((x,y)=(u^2X,u^3Y)\) has degree six; resolve by point blow-ups. Pair \(u\mapsto\xi u\) with \(\rho(X,Y)=(\xi^{-2}X,\xi^{-3}Y)\), so \(dX/Y\) has multiplier \(\xi\). This sign is important if one chooses an inverse field marking. Set \(V_\pm=H^1(C)_{\pm1}, L_\pm=H^1(E)_{\pm1}\). The pullback of \(T(J_g)\) injects into
\[
 D=(V_+\otimes L_-)\oplus(V_-\otimes L_+)
\]
with algebraic return by pushforward divided by six and the transcendental projector. Indeed the other contributions of the resolution and the non-cross terms are Tate. Each \(V_\pm\) has rank ten, with holomorphic dimensions 9 and 1 respectively (\(t^jdt/u^5\), \(0\le j\le8\), and \(dt/u\)); \(L_\pm\) are lines. The same domination proves finite-dimensionality of \(J_g\) by curves, point blow-ups and the degree retraction; hence also of \(S_f\) by the preceding theorem.

In \(\bigwedge^2 D\) the opposite-character part has rank 100, Hodge numbers \((9,82,9)\). The two elliptic factors pair as Tate lines, realized in \(H^2(E^2)\) by the diagonal and automorphism graphs with the character projectors. Thus this part comes from \(H^2(C^2)(-1)\) by divisor insertion, permutation and alternation. For equal signs one needs \(\bigwedge^2 V_\pm\otimes L_\mp^{\otimes2}\), ranks 45 each, together \((9,72,9)\). On \(C^2\times E\) take the group \(\mu_6^2\rtimes\mathfrak S_2\) of order 72. The two deck exponents act on \(E\) by \(\rho\) to the sum of the exponents; exchange interchanges the two curves only. In the part \(H^1\) on each factor, its invariants are exactly
\[
 \bigwedge^2 V_+\otimes L_-\ \oplus\ \bigwedge^2 V_-\otimes L_+.
\]
The geometric exchange of two odd factors gives the minus sign. Over \(\operatorname{Sym}^2\mathbf P^1=\mathbf P^2\), use \(x'=X(u_1u_2)^2,y'=Y(u_1u_2)^3\). The quotient is birational to
\[
 y'^2=x'^3+J,\qquad J=g(t_1)g(t_2),
\]
where \(J\) is a degree-12 product of the distinct evaluation lines of the roots on the binary-quadratic plane. Its generic degree before quotienting is \(36\cdot2\); the lines have no triple concurrence. The ordinary Weierstrass compactification with fundamental \(O(2)\) has canonical bundle pulled back from \(O_{\mathbf P^2}(-1)\) by adjunction. It is smooth at infinity and off finitely many affine points of type \(y^2=x^3+uv\) at line intersections. A general complete-intersection covering curve avoids these points, so on a smooth resolution the canonical degree on this moving class is negative. Pseudo-effective divisors have nonnegative intersection with this class (also by pullback of the ample cuts); hence the resolution is uniruled by [BDPP](https://arxiv.org/pdf/math/0405285#page=2).

On a smooth uniruled threefold, \(H^3\) is supplied by \(H^1\) of curves with twist \((-1)\): resolve a generically finite ruling from a surface times \(\mathbf P^1\); blow-ups add \(H^1\) of curves, and for the surface use hard Lefschetz for \(H^3\) and a curve splitting of its Picard part. Pushforward after pullback has the generic degree. Apply the finite-quotient graph argument of §3 to a resolution over the actual order-72 quotient. Tensor with a further copy of \(E\), select matching characters, place the factors in the two \(C\times E\) pairs and alternate. This supplies both equal signs from surfaces (products of a curve and \(E\)) by codimension-three correspondences to the fourfold. All character selections are paired with their conjugates for rational descent. The normalized returns, the K3 isometry and the split transfer now give surface sources for \(\bigwedge^2 T(S_f)\) on \(X\). The remaining NS terms have surface sources by divisor insertion into a product with a K3. The rank-190 exterior computation is an ambient one; at a Picard jump take the algebraic transcendental projector, not an assertion of constant rank 190 for \(\bigwedge^2 T\).

It follows that **all 1282 primitive invariant directions** are surface-generated. The K3 motive is finite-dimensional on this locus, so §4 applies to \(\pi_{\rm prim}(1+\sigma^*)/2\) itself. In particular the support and the exact Chow equality both hold. There is no claim of a uniform numerical support twist for this last transfer through Buskin. Ordinary HC for the full \(X_{f,f}\) also follows here: on \(T\) the Hodge endomorphisms commute because their action on \(H^{2,0}\) is faithful. For selfadjoint \(A\), \(\theta A\) is skew, so algebraic by §2; \(\theta\) and its inverse are likewise algebraic. Add the NS terms. This argument does not require a prescribed full Clifford correspondence.

### 6.3. Concrete and dense plane-sextic consequences

* Take \(f=g_6(x,y)+z^3g_3(x,y)+az^6\). Smoothness is equivalent to \(a\ne0\) and square-freeness of \(g_6\) and \(g_3^2-4ag_6\): check \(z=0\), the isolated coordinate point and the critical value in \(z^3\) on the remaining chart. Multiplication of \(z\) by \(\zeta_3\) is nonsymplectic on the double plane. On simple \(T\) the minimal polynomial is consequently the cyclotomic quadratic. This is a projective 11-space of equations before quotient by its four-dimensional projective centralizer, hence seven moduli (automorphisms finite). The fixed locus on the K3 for this lift consists of a genus-two curve and two points, Euler characteristic zero; the trace calculation gives fixed rank six, hence Picard number at least six.
* In the rational K3 lattice put the degree-two polarization in the fixed hyperbolic plane as \(e+f\) for isotropic generators of pairing one (use Witt extension). The above period ball is thus in the polarized type-IV domain. Rational isometries of the polarization perpendicular are dense in the real identity component by the same local Cayley argument, and the latter is transitive on each component. The countable union of the translated balls is analytically dense. Every marked smooth double-plane period patch is open in the 19-dimensional domain by local Torelli: the degree-two complete linear system recovers the map and branch curve, and the plane-curve moduli have dimension 19. Consequently the translated balls cut out nine-dimensional patches densely there. Very general points on each such patch have exactly the rational hyperbolic plane of divisor classes (any further rational orthogonality cuts a proper hyperplane of the ball). Thus they have Picard number two and are not accounted for by the preceding automorphism family. In the plane equation space the patches have dimension \(9+8=17\), and after saturation in the exchange system dimension \(17+17-8=26\). These are dimensions of local period loci, not one Zariski-open family.
* They can meet the open condition of invertible middle catalecticant: choose ten points whose evaluations on cubics form a basis, and sum their sixth powers to see the determinant is not identically zero. A sum of at most nine sixth powers has middle matrix rank at most nine. Thus the extension genuinely reaches Waring rank at least ten. Analytic density of these supported fibers does **not** give the generic assertion without control of supports for the remaining wedge.

## 7. Relation to project results and source cautions

1. `iv-involution`/`iv-coniveau` concern the **whole** parity system, affine dimension 236, projective dimension 235. The sextic Jacobian tangent pieces have dimensions \(218,208\) and the negative polynomial piece in degree 12 has dimension 866. The determinant changes the residue sign. The dense rank-one IR examples near Fermat have actual full smooth Hodge rank 416 and unbounded primitive integral squares. IR4 excludes prescribed bounded families of pure surface witnesses in its setting. IR5–6 are conditional detection/support statements on their submersive strata (including the twist \(e\) to \(e+1\) propagation, \(h^{2,0}\ge208\) and small-twist exclusion), not a proof that these split supports propagate to all parity equations. In particular, a divisor supporting a subspace and a bounded pure cycle detecting each integral marking have very different costs.
2. Equal split equations already contain the six disjoint planes \(V=\beta U,\ \beta^6=-1\). The normal sequence gives self-intersection 21, and the primitive Gram matrix is \(21I-J/6\), nonsingular. Exchange pairs reciprocal slopes, so there are at least three independent fixed primitive rational classes. This alone rules out the rank-one setting. In the sign split setting `v-invariant` VI7 bounds the differential rank by 292 **for the unique rational invariant primitive line when there is just one**, because that line lies in \(P_0\). This is not a bound for arbitrary invariant vectors: at Fermat the open rank-416 test of IR1 meets the rational middle-type space by the Galois-stable Fermat conjugate pairs. VI3 already has the essential elliptic surjections used in §3. The distinct \(2+4\) split is not a corollary. M64–65 concern a determinant-positive swap of binary blocks with another binary block, and a rotation-trivial swap-negative piece: neither involution nor character should be substituted for the present one.
3. `v-rigidity` V5.37 is a substitution result with actual smooth period germ of rank \(c\) and the stipulated low-degree apolar/Jacobian conditions (for the sextic, \(I_5=J_5, I_4=0\)); it is not an operation producing those hypotheses. For \(D_j=\binom{j+5}5\) its substitution codimension is \(D_{dk}-6D_k-(D_d-c-36)\), hence \(D_{6k}-6D_k-10\) when \(c=416\), with limiting fraction \(1-1/1296\). For a basepoint-free degree-\(k\) substitution with smooth pullback, \(a:X'\to X\) is finite of degree \(k^5\). The **already proved** projector transfers to \(a^*\pi a_*/k^5\) and \(a^*P\) gives scalar \(-nk^5\) for this new projector; a support twist multiplies by \(k\). This addresses only the pulled-back summand. There is no implication from V5.37 that a rank-416 marking deforms to the equal-block locus, nor that the rest of \(H^4(X')\) is covered.
4. External overlaps matter. The live [split/K3 notes, §§3A.4–6](https://raw.githubusercontent.com/hodge-computer/sextics/main/docs/03a-split-and-k3.md) and [known loci](https://raw.githubusercontent.com/hodge-computer/sextics/main/docs/04-known-locus-and-frontier.md) already discuss the 1072+210 splitting, the companions, and a Clifford criterion, including a claimed order-three exit. [Duygun's December record](https://zenodo.org/records/24852253) describes explicit polynomial support equations for particular smaller blocks on even split families (56 and 144 independent \((3,1)\) residues on its open with twists 192 and 1728). Formula (1) is instead very large, covers both matching characters in every Hodge degree for every smooth split pair, and does not purport to match those low degrees. [Saller](https://doi.org/10.5281/zenodo.23325022) addresses a real-multiplication ordinary HC example, not the general exterior support assertion.
5. For the order-three claim do not silently upgrade the inclusion in [van Geemen–Izadi §§5.1–5.3](https://arxiv.org/pdf/math/0008170#page=12), as cited by [Bolognesi–Laterveer, Theorem 4.4](https://arxiv.org/pdf/2310.11981v2#page=14), to the action \(v\mapsto(a\mapsto vae)\) on *all* \(C^+\). An algebraic inclusion into the half-twist times the auxiliary elliptic factor in a part of the tensor square does not itself identify that specified operator. In particular an arbitrary injection need not have an injective commutator on the exterior square. There is also a rank check worth making in any use of the degeneration there: blowing up a smooth cubic Fano variety of lines along a smooth connected fixed surface raises \(b_2=23\) to 24, while \(b_2(S^{[2]})=23\). A local-system identification of those full degree-two groups would need further modification or restriction. I do not use or claim a disproof of their theorem. The distinction between a mere injection and the specified operator is also explicit in [the quadratic-locus preprint, §1.1](https://raw.githubusercontent.com/openai/math/main/preprints/Algebraic-Kuga-Satake-correspondences-and-Hodge-conjectures-on-a-K3-quadratic-locus-September-30-2026/paper.pdf#page=2). The second exterior construction above bypasses both issues; M115's higher operators are not a prerequisite for this wedge.

**Boundary.** For the very general smooth ternary sextic the double plane has Picard number one, \(\dim T=21\), and the entire 210-dimensional exchange wedge remains a support question. The finite-dimensional retraction in §3 deliberately stops at character 3, the affine graph covers have only elliptic characters \(\pm1,\pm2\), and a rational Eisenstein action is impossible on odd-dimensional \(T\). Neither ordinary invariant HC nor density nor the rank-three residue identity removes this obstruction.


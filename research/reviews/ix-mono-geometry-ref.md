# IX · Monomial sextics: geometry audit

**Verdict.** The geometric argument works, conditional on the finite arithmetic classification of the surviving weights. It proves algebraicity of the persistent rational classes on **every smooth member** of each support family, and hence ordinary rational HC on the very general member. Two simplifications are available:

1. Replace all the generally noncommuting reflection averages by commuting **diagonal** projectors.
2. In the exceptional family, the requisite surface summands are visibly of type \((1,1)\) by adjunction on ordinary cyclic sextic surfaces. No K3 correspondence theorem is needed.

Throughout, cohomology and cycles have rational coefficients unless an eigenspace is explicitly complexified.

## 1. Transfer from uniruled quotients

**Lemma.** Let \(X\) be a smooth projective fourfold and \(G\) a finite group of automorphisms. If \(X/G\) is uniruled, every rational Hodge class in \(H^4(X)^G\) is algebraic.

Write \(\pi:X\to Y=X/G\). Pullback identifies \(H^4(Y)\) with \(H^4(X)^G\): higher direct images of the constant sheaf vanish by proper base change, and the invariant summand of \(\pi_*\mathbf Q\) is constant since \(G\) acts transitively on each fiber.

Let \(T\to Y\) be a smooth projective resolution and resolve the graph of \(X\dashrightarrow T\), obtaining
\[
X\xleftarrow{p}Z\xrightarrow{q}T,
\]
with \(p\) birational and \(q\) generically finite of degree \(d\). For \(\alpha=\pi^*\mu\), with \(\alpha\) rational Hodge, let \(\beta\) be the pullback of \(\mu\) to \(T\). Then
\[
p^*\alpha=q^*\beta,\qquad
\beta=\frac1d q_*p^*\alpha,\qquad
\alpha=p_*q^*\beta.
\]
In particular \(\beta\) is rational Hodge. This argument avoids any claim about pulling back algebraic cycles along a nonflat map to a singular quotient.

As uniruledness is birationally invariant, \(T\) is uniruled. The needed HC is the classical [Conte–Murre theorem](https://doi.org/10.1007/BF01351457). Here is a direct proof of the precise input. Resolve a dominant generically finite rational map \(\mathbf P^1\times B\dashrightarrow T\), with \(B\) a smooth projective threefold, by smooth blowups. The product's degree-four classes come from
\[
H^4(B)\oplus H^2(B)(-1).
\]
Hard Lefschetz identifies the first summand with an ample multiple of \(H^2(B)\). Blowups add \(H^2\) of smooth centers with a Tate shift and Tate summands. Thus all rational Hodge classes upstairs are algebraic by Lefschetz \((1,1)\); the degree formula proves the same downstairs. Applying \(p_*q^*\) proves the lemma.

In particular, for every rational Hodge class \(\alpha\), the average
\[
e_G\alpha=\frac1{|G|}\sum_{g\in G}g^*\alpha
\]
is algebraic whenever the quotient is uniruled. There is no persistence assumption here.

## 2. Exactly the required small-age test

Let \(\xi=e^{2\pi i/6}\), and let \(g_b\) act diagonally with entries \(\xi^{b_i}\), where \(0\le b_i\le5\), \(b\perp A\). Assume
\[
1\le\sum_i b_i\le5,\qquad
m=\#\{i:b_i=0\}\ge2.
\]

The fixed \(\mathbf P^{m-1}\) meets \(X\). At every such point, the differential of the invariant defining polynomial vanishes on all nontrivial tangent characters. Smoothness therefore removes a trivial character when passing from the ambient tangent space to \(T_xX\). The ambient tangent eigenvalues are the nonzero-weight entries together with \(m-1\) trivial entries. Consequently
\[
\operatorname{age}(g_b|T_xX)=\frac{\sum b_i}{6}\in(0,1).
\]

Since \(K_X=0\), [Kollár–Larsen, Definition 1 and Theorem 2](https://arxiv.org/pdf/math/0701466#page=1) gives uniruledness of \(X/\langle g_b\rangle\), including the pseudoreflection case. The lemma applies.

This list even suffices for all diagonal uniruled quotients by subgroups of \(H\). Indeed, failure of global Reid–Tai supplies a nonidentity stabilizer element of age below one. Rescale its diagonal representative by the inverse eigenvalue of the fixed point. The resulting representative still preserves \(F\), since this scalar is a sixth root. Its zero-weight space must have dimension at least two: with just one zero coordinate, a fixed point on \(X\) would have an identically zero differential by invariance. The preceding tangent calculation now gives precisely the listed test.

## 3. Equal columns: commuting projectors suffice

Suppose \(i,j\) are equal columns of \(A\). Every nonpure support monomial has actual equal exponents at \(i,j\), since its exponents lie between zero and five. In normalized coordinates all six maps
\[
s_c:(x_i,x_j)\longmapsto(c x_j,c^{-1}x_i),
\qquad c\in\mu_6,
\]
are symmetries.

Each \(s_c\) is a reflection; on its fixed hyperplane section the tangent action has age \(1/2\), so the previous quotient argument applies. Alternatively, in adapted coordinates the polynomial is even in the negative eigencoordinate. Its sixth-power coefficient must be nonzero, since otherwise the negative eigenpoint would be singular. Thus the quotient is a smooth Fano fourfold. In particular the isolated eigenpoint exclusion needed in some formulations follows automatically from smoothness.

Put
\[
d_{ij}:(x_i,x_j)\longmapsto(\xi x_i,\xi^{-1}x_j),
\qquad
E_{ij}=\frac16\sum_{k=0}^5(d_{ij}^*)^k.
\]
The key observation is that **\((1-E_{ij})\alpha\) is algebraic for every rational Hodge class \(\alpha\)**. Modulo algebraic classes each \(s_c^*\) acts as \(-1\), since \((1+s_c^*)\alpha\) is algebraic. Therefore their products act as \(+1\), including \(d_{ij}^*\), proving the claim.

On primitive cohomology one can also check the exact identity
\[
1-E_{ij}=\frac16\sum_{c\in\mu_6}(1+s_c^*).
\]
At Fermat the residue line of weight \(w\) maps under \(s_c^*\) to \(-c^{w_i-w_j}\) times the swapped residue line; averaging gives the displayed identity. It then holds throughout the smooth normalized family by parallel transport. The identity is **not** asserted on the ambient line.

For each listed \(b\) let \(E_b\) denote the cyclic average of \(g_b^*\). All \(E_b,E_{ij}\) are commuting rational algebraic projectors. Form
\[
Q=\prod_b(1-E_b)\prod_{\{i,j\}\ \mathrm{equal}}E_{ij}.
\]
By telescoping the product, or passing to rational Hodge classes modulo algebraic classes,
\[
\boxed{\quad \alpha-Q\alpha\text{ is algebraic for every rational Hodge class }\alpha.\quad}
\]
This handles sums of invariant sectors without assuming that an arbitrary decomposition of a Hodge vector is itself a decomposition into Hodge vectors.

At Fermat the projector \(Q\) retains exactly the weights satisfying the two arithmetic noncoverage conditions
\[
w\cdot b\not\equiv0\pmod6\quad\text{for all listed }b,
\qquad
w_i=w_j\quad\text{for every equal pair}.
\]
Its intersection with the pure-block projector is precisely the remainder that the arithmetic certificate must determine.

## 4. The exceptional support forces a genuine split

Write the exceptional group as \(A=B\oplus B\), with
\[
B=\{u\in(\mathbf Z/6)^3:\ \sum u_i=0\bmod6,\quad
u_1\equiv u_2\equiv u_3\bmod3\}.
\]
Use coordinates \(x=(x_1,x_2,x_3)\), \(y=(y_1,y_2,y_3)\).

Each allowed sextic support row has both block sums divisible by six. Since entries are nonnegative and total degree is six, every monomial belongs entirely to one block. Thus
\[
X:\quad f(x)+g(y)=0,
\]
where each ternary form is a linear combination of monomials of shapes \(600,330,411,222\) and their permutations. In particular each is invariant under
\[
\rho=\operatorname{diag}(1,\omega,\omega^{-1}),\qquad \omega=\xi^2.
\]
Smoothness of \(X\) implies smoothness of both plane curves, by setting the opposite block to zero and inspecting the gradients.

Write \(r[x:y]=[\xi x:y]\) and let \(\rho_x,\rho_y\) act separately on the two blocks. Put
\[
e^-_r=\frac16\sum_{j=0}^5(-1)^j(r^*)^j,\qquad
M_\rho=1-\frac13(1+\rho^*+(\rho^*)^2).
\]
The desired rational sector is
\[
R_X=e^-_r M_{\rho_x}M_{\rho_y}H^4(X).
\]

At Fermat, the first condition means that the first triple sums to \(3\bmod6\), hence so does the other triple. For such a triple, nontriviality under \(\rho\) excludes sums \(3,15\), which give only \(111,555\). At sum nine the possibilities are permutations of
\[
135,\quad144,\quad225,\quad234,\quad333.
\]
Nontriviality under \(\rho\) means the second and third entries differ modulo three. Since the sum is zero modulo three this is equivalent to the three entries being pairwise distinct modulo three. Exactly \(135,234\) survive. Therefore \(R_X\) consists of the specified \(12^2=144\) lines at Fermat.

In fact the exceptional group's pure blocks consist precisely of these 144 lines, independently of the noncoverage enumeration. A ternary coset of \(B\) is specified by \((s,e)=(\sum u_i\bmod6,u_2-u_3\bmod3)\). For \(s=0\), the two sums \(6,12\) occur for each \(e\), using \(222,444\) for \(e=0\) and \(123,345\) for \(e=\pm1\). For \(s=1\) use permutations of \(115,355\), giving sums \(7,13\), and for \(s=2\) use \(224,455\), giving sums \(8,14\); each multiset realizes every \(e\). Negation treats \(s=4,5\). For \(s=3,e=0\) use \(111,555\). Since the two triple choices in a coset are independent, a pure six-variable coset must have \(s=3,e\ne0\) on both sides.

## 5. Compact supports and the exact algebraic transfer

Set
\[
Y_f=\{u^6=f(x)\}\subset\mathbf P^3,\qquad
Y_g=\{v^6=-g(y)\}\subset\mathbf P^3.
\]
These are smooth projective sextic surfaces. Denote their branch curves by \(C_f,C_g\), the deck generators by \(\delta_f,\delta_g\), and the complements \(u\ne0,v\ne0\) by \(Y_f^\circ,Y_g^\circ\).

Put \(U=\{f(x)\ne0\}\subset X\), so \(g(y)\ne0\) there as well. On this open the map
\[
q:Y_f^\circ\times Y_g^\circ\longrightarrow U,\qquad
([x:u],[y:v])\longmapsto[vx:uy]
\]
is a finite étale torsor for the simultaneous deck group of order six. Indeed, writing \(u=v=1\), a point \([a:b]\in U\) has exactly the six simultaneous lifts \((\lambda a,\lambda b)\) with \(\lambda^6f(a)=1\). The two individual deck generators act through \(r^{-1},r\) respectively.

**Boundary on \(X\).** The complement \(D=X\setminus U\) is the join \(f(x)=g(y)=0\), including its two endpoint curves. The action of \(r\) on \(D\) belongs to the connected \(\mathbf C^*\)-action scaling the first block. It therefore acts trivially on every \(H^j(D)\), including when \(D\) is singular. Applying the \(-1\)-projector to the compact-support exact sequence gives isomorphisms
\[
H_c^j(U)_{r=-1}\xrightarrow{\sim}H^j(X)_{r=-1}.
\]
There is no hidden boundary term in either adjacent degree.

**Boundary on the surfaces.** Each deck generator fixes its branch curve pointwise. The analogous exact sequences give
\[
H_c^j(Y_f^\circ)_{\delta_f=-1}
 \simeq H^j(Y_f)_{\delta_f=-1}
\]
and likewise for \(g\). Applying compact-support Künneth, these identify the \((-1,-1)\)-part on the open product with the corresponding part on the projective product. One need not claim that both deck generators act trivially on the product boundary.

By finite transfer, \(q^*\) identifies compactly supported cohomology of \(U\) with the simultaneous-deck invariants. On the \(-1\)-sector the identified component is exactly \((-1,-1)\): the individual actions correspond to inverse and direct block scaling, and \((-1)(-1)=1\). Weak Lefschetz and duality give \(H^1(Y_i)=H^3(Y_i)=0\), while \(H^0,H^4\) are deck-invariant. Consequently
\[
H^4(X)_{r=-1}
 \simeq H^2(Y_f)_{\delta_f=-1}
       \otimes H^2(Y_g)_{\delta_g=-1}. \tag{1}
\]

**Algebraic realization, including the return map.** The map above is the ordinary [Shioda–Katsura product construction](https://doi.org/10.2748/tmj/1178229881). Its base ideal is locally \((u,v)\), so resolve it as
\[
Y_f\times Y_g\xleftarrow{b}
W=\operatorname{Bl}_{C_f\times C_g}(Y_f\times Y_g)
\xrightarrow{m} X .
\]
On the chart \(v=\lambda u\) the map is \([\lambda x:y]\); the reciprocal chart is analogous. The exceptional divisor maps into \(D\). Both inverse images of the indicated open sets coincide with \(Y_f^\circ\times Y_g^\circ\). The morphism \(m\) has degree six.

The compact-support identifications just proved agree with
\[
T=b_*m^*,\qquad S=\frac16m_*b^*.
\]
Indeed, proper pullback on the compactified pairs commutes with extension from compact supports to absolute cohomology. Hence \(m^*\alpha=b^*T\alpha\) on the selected sector, and \(m_*m^*=6\) gives \(ST=1\). Alternatively the blowup formula adds only
\[
H^2(C_f\times C_g)(-1),
\]
on which both deck actions are trivial because they fix the center and preserve the projective bundle class. This gives the same equality directly. In particular, the blowup proof alone suffices for the needed one-sided retraction.

All arrows are algebraic, commute with the rotations, and have no Tate shift in (1).

## 6. Why the 144-dimensional sector is algebraic

On either cyclic sextic surface define
\[
V_i=H^2(Y_i)_{\delta_i=-1},\qquad E_i=M_{\rho_i}V_i.
\]
Equation (1) restricts to
\[
T:R_X\xrightarrow{\sim}E_f\otimes E_g.
\]

**Direct adjunction calculation.** For \(Y_f\subset\mathbf P^3\), the canonical forms are represented by residues with quadratic numerators. The volume form contributes one deck exponent, so the deck \(-1\)-eigenspace in \(H^{2,0}\) has the unique numerator \(u^2\). The rotation fixes \(u\) and has determinant one on the other coordinates, hence fixes this entire line. It also fixes its conjugate. Therefore the rational summand \(E_f\) has type \((1,1)\) exclusively, and similarly for \(E_g\).

By Lefschetz \((1,1)\) both summands are spanned rationally by divisors. Their tensor product is spanned by exterior products of divisors, and applying
\[
\frac16m_*b^*
\]
exhibits every rational class of \(R_X\) as algebraic on \(X\).

One may equivalently descend by the order-three deck subgroup to the double plane \(w^2=f\) via \(w=u^3\). The rotation is symplectic there. But neither that descent nor any theorem on products of K3 surfaces is necessary.

For completeness, \(V_i\) has dimension 21, and \(E_i\) has dimension 12, by the same Fermat ternary weights with sums \(3,9,15\). The dimensions persist across the connected smooth invariant family. The invariant complement \(V_i^{\rho_i}\) has dimension nine and Hodge numbers \((1,7,1)\).

There is a stronger fiberwise statement: any rational Hodge class in the \(-1\)-sector with at least one moving rotation factor is algebraic. Indeed \(E_f\otimes V_g\) is a direct sum of Tate shifts of \(V_g\), and rational Hodge vectors therefore come from divisor products by Lefschetz \((1,1)\); likewise with the factors reversed. Together these account for \(441-81=360\) dimensions of the sector as a sub-Hodge structure. The remaining \(9\times9\) invariant tensor is not needed here.

## 7. Scope of the result

Let \(P\) be the rational projector onto the pure \(H\)-character blocks. It is defined over \(\mathbf Q\), since at degree six the Galois action on characters is just inversion and purity is stable under inversion. It is flat throughout the family, as are the diagonal projectors used in \(Q\).

Conditional on the arithmetic classification, either \(QP=0\), or its image is contained in the exceptional \(R_X\) just treated. This is verified at Fermat and propagates as an identity of flat projectors. Hence every rational class in \(\operatorname{im}P\) is algebraic on every smooth member:
\[
\alpha=(1-Q)\alpha+Q\alpha.
\]
The first term is algebraic by the quotient arguments, the second by the exceptional transfer.

The independent pure coefficients cause no problem. Where they are nonzero choose sixth roots and rescale coordinates; the diagonal projectors are unchanged, and the phase reflections are conjugated to the normalized ones. Even if one allows vanishing pure coefficients in the smooth parameter space, both coefficients of an equal-column pair must be nonzero: otherwise the corresponding coordinate vertex is singular, as the support forbids every \(x_i^5x_k\) term. Thus the reflection argument still works after normalizing just the requisite pairs. In the exceptional support all six pure coefficients are forced nonzero for the same reason.

Using the persistent-character theorem and [Cattani–Deligne–Kaplan, Corollary 1.3](https://arxiv.org/pdf/alg-geom/9402009#page=2), outside a countable union of proper algebraic subsets all primitive rational Hodge classes belong to \(\operatorname{im}P\). The other even-degree Hodge classes are generated by hyperplane powers by weak Lefschetz and duality.

**Do not upgrade this to HC for every special smooth member.** The quotient results are unconditional on their invariant sectors at every smooth member, and the exceptional sector is unconditionally algebraic there as well. Special fibers can have additional Hodge classes in other sectors.

## 8. Comparison with Silaev

[Silaev, *Hodge classes on monomial deformations of Fermat fourfolds: the Dwork pencil and beyond*](https://zenodo.org/records/25101923), §§8–10, already gives the pure-character description for general monomial families and the reflection quotient method for the Dwork and selected other deformations. In particular Proposition 10.1 is directly relevant to the persistence input. Its coefficient argument does not need extra pure-power differentiations: a positive exponent vector landing in an admissible residue class automatically differs coordinatewise from its representative in \(1,\ldots,5\) by nonnegative multiples of six, and the necessary successive reductions are nonzero.

What the present geometry adds is the systematic use of the full small-age diagonal test, the commuting-projector reduction, and the exceptional split-sector transfer. Together with a verified exhaustive arithmetic classification these establish the entire ordinary sextic support-family statement, not explicit complete-intersection generators of the kind constructed in that preprint.

**Final assessment:** no geometric counterexample or additional conjectural transfer input is required. The outstanding logical dependency is the finite arithmetic classification, taken as input to this audit.

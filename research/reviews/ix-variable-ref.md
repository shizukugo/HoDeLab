# IX · Varying spin: independent audit, the section criterion, and a sharp choice of base

**Verdict.** The 24-fold family exists. The numbers **120** and **104** in the proposed scalar obstruction are safe. One must distinguish the constant *Hodge algebra* of flat endomorphisms from its degree-zero elements, and the tensor square from the exterior square. The vector and the adjoint occur in the fixed **symmetric** square, not in the degree-two cohomology of a single fibre. For a nonconstant map from a smooth complete curve to the smooth compact bidisc quotient constructed below, the scalar alternative actually requires
\[
  g(B)\ge 56,\qquad \operatorname{rank}_{\mathbf Z} A^\vee(\mathbf C(B))\ge 3;
\]
the genus is at least **60** if the base maps birationally to its image. The rank here means dimension after tensoring with \(\mathbf Q\). These are necessary conditions, not examples of scalar returns.

There is a more useful choice of base (§§6–7): take successive very general ample pencil sections down to a curve **inside the total dual family** over the bidisc surface. For that genuinely varying family the whole Hodge Hom from \(T\) to \(H^1(B,V)\) is exactly one \(E\)-line, every map is \(E\)-linear, and every nonzero algebraic map would give all \(E\). The tautological section supplies the line at the Hodge level. There is also an exact algebraic descent statement. None of this asserts that a nonzero mixed cycle exists.

## 1. Construction and monodromy

Write \(q=\operatorname{Tr}_{E/\mathbf Q}\Phi\), where \(\Phi\) is determined by \(q(ax,y)=\operatorname{Tr}(a\Phi(x,y))\). Label the real places \(0,1,2\) with \(0\) active. The signatures are \((2,5),(0,7),(0,7)\). Write \(T_i\) for the seven-dimensional blocks after splitting and \(\mathfrak g=\operatorname{Res}_{E/\mathbf Q}\mathfrak{so}(\Phi)\) for the Hodge Lie algebra by [Zarhin](https://doi.org/10.1515/crll.1983.341.193). Use \(v^2=\Phi(v,v)\). Put \(R=C_E^+(T,\Phi)\), with reversion \(\tau\). This is a central simple algebra of degree eight, of exponent dividing two by reversion. At infinity it is \(M_4(\mathbf H),M_8(\mathbf R),M_8(\mathbf R)\): a final negative unit identifies the even Clifford algebra with the full one in signatures \((2,4)\) and \((0,6)\), respectively. By exponent = index for number fields it has index two. Thus a minimal left ideal \(U\subset R\) has \(E\)-dimension 16, and \(D=\operatorname{End}_R U\) is quaternion division with the stated ramification (the opposite class is the same). Over a splitting field,
\[
 U_i=P_i\otimes W_i,\quad R_i=\operatorname{End}P_i,\quad D_i=\operatorname{End}W_i,\qquad \dim P_i=8,\quad\dim W_i=2.
\]
At the active real place the factors are individually quaternionic; the displayed tensor splitting there is complex, not the product of an eight- and a two-dimensional real representation.

Here are details ensuring polarizability rather than just a decomposition of dimensions. For the period plane with oriented positive orthonormal frame \(e_1,e_2\) set \(J=e_1e_2\). Choose \(b\in R\), \(\tau b=-b\), close to \(-J\) at place 0 and restrict
\[
 \psi_E(u,v)=\operatorname{Trd}_{R/E}(\tau(u) v b)
\]
to \(U\). This alternating form has left adjunction \(\tau\). At \(b=-J\) the expression \(\psi_E(u,Ju)\) is positive definite even on the ambient real algebra: \(\operatorname{Ad}(J^{-1})\tau\) takes orthonormal even Clifford monomials to their inverses, and nonidentity even monomials are traceless by conjugation with a bivector meeting their support in one index. Positivity persists after approximation and implies nondegeneracy over \(E\). After splitting, \(\tau\) fixes degrees 0 and 4 of dimensions \(1+35=36\), so is adjunction for a symmetric spin pairing. The multiplicity pairing on \(W_i\) is therefore alternating. The induced adjunction on \(D\) is quaternion conjugation. In particular \(G=\operatorname{Res}_{E/\mathbf Q}\operatorname{SL}_1(D)\) preserves \(\psi=\operatorname{Tr}\psi_E\).

At place 0 take left complex structure \(J\), so the entire circle is on \(P_0\); \(W_0\) is a unitary rank-two local system of type \((0,0)\). At places 1 and 2 the real spin pairing is definite by compact irreducibility. Vary the compatible complex structure on each real multiplicity plane on its positive disc, with the sign chosen for the same positivity of \(\psi(u,J_Uu)\) everywhere. Thus \(P_i\) has type \((0,0)\) and \(W_i\) has types \((1,0),(0,1)\) there. Equivalently take the tautological holomorphic Hodge line on each disc. The trace form, up to the common polarization sign convention, polarizes the weight-one structures. This defines a holomorphic weight-one VHS: no arithmetic variation of the K3 period is needed.

Use the norm-one group of an order in \(D\), preserving a full lattice on \(U\) (take an order-stable lattice and clear denominators on the polarization). Pass to a torsion-free finite-index subgroup \(\Gamma\) with no central sign, acting on the bidisc, **retaining the lift** to the norm-one group. Since \(D\) is division and split at precisely two real places, \(X=\Gamma\backslash(\mathfrak H\times\mathfrak H)\) is a smooth projective compact surface with dense projections of the lattice to the individual disc groups; see [Džambić, §2.1](https://arxiv.org/pdf/1305.5174#page=3). The integral polarized system gives an abelian scheme \(A_X\to X\) of relative dimension 24, with \(R^1=V\) (use the dual for the homological convention), by [Deligne, Hodge II, 4.4.3](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.4-homomorphisms-of-abelian-schemes.html#ii-4.4.3). A relative polarization gives a relatively ample bundle by pulling back Poincaré along its graph. Pull back to any smooth connected complete curve \(B\to X\) with nonconstant image, e.g. a smooth ample section. Denote the pullback by \(p:A\to B\).

In fact the connected algebraic monodromy over **every** such curve is \(G\). At least one disc coordinate of the equivariant holomorphic developing map on the universal cover is nonconstant. Its projected monodromy is Zariski dense in \(\mathrm{SL}_2\). Otherwise after finite étale cover it fixes a complex line, since a proper connected algebraic subgroup is solvable. A nonreal fixed point gives a fixed point in the disc, so the norm squared in coordinates centered there is a global subharmonic function on the compact curve, impossible. A boundary fixed point gives upper-half-plane transitions \(z\mapsto az+b\) with \(a>0\). Then \(d^c\log\operatorname{Im}z\) descends, so the pulled-back hyperbolic area is exact, also impossible. The three complex Lie projections are now onto by rationality and Galois transitivity. A subdirect Lie subalgebra of three simple factors is a sum of diagonal blocks: its solvable radical projects to zero and each simple ideal maps either isomorphically or trivially to each factor. A link between two factors forces all three linked by Galois (a transitive action on three letters admits no nontrivial partition). This would identify the compact and split real Lie forms, impossible. Thus the full product occurs. In particular both disc coordinates are nonconstant, and the family is nonisotrivial. This proof avoids assuming a general curve has full monodromy. For a curve cut by ample sections one can instead use the Lefschetz surjection on fundamental groups.

## 2. Exactly what is fixed; algebraic operations available

The standard planes of the three monodromy factors are irreducible and mutually distinct. Thus \(V^{\rm mon}=0\), and the polarization identifies
\[
 (V\otimes V)^{\rm mon}(1)=\operatorname{End}_{\rm mon}V=R.
\]
This is an equality of weight-zero Hodge algebras for the right side given the conjugation circle. Its action is constant as a Hodge algebra, **not** an algebra of elementwise Hodge endomorphisms. As \(\mathfrak g\)-representations, suppressing weight-zero twists on \(T\),
\[
 R_i=\mathbf1\oplus\wedge^2T_i\oplus\wedge^4T_i\oplus\wedge^6T_i
     =\mathbf1\oplus\mathrm{Ad}_i\oplus\mathbf{35}_i\oplus T_i.
\]
Use antisymmetrized Clifford products. The active adjoint has circle weight \(+2\) of dimension 5 and its conjugate, so it is genuinely non-Tate. Because the weight-one pairing is alternating, self-adjoint operators correspond to \(\wedge^2 V(1)\), skew ones to \(\operatorname{Sym}^2V(1)\). Reversion has signs \(+,-,+,-\) in the listed Clifford degrees. Consequently the vector and the adjoint are in the **symmetric** square: use the mixed component of a relative twofold product, not the single-fibre wedge. The wedge still has a non-Tate degree-four Clifford part. The rational Hodge elements of \(R\) are exactly its centre \(E\), by Zarhin and the displayed decomposition. In particular the relative rational endomorphisms are \(E\); this does not say that every special fibre has exactly that algebra.

Put \(H=H^1(B,V)\). In \(H^2(A)\) the relative \([2]^*\)-eigenvalues are \(1,2,4\) on the Leray pieces, so \(H\) is exactly the eigenspace 2, with an algebraic projector polynomial in \([2]^*\). This also follows directly by distinct eigenvalues and the smooth projective Leray degeneration. In all smooth projective bases below we use this same identification. Choose a symmetric ample class \(\ell\) extending a positive multiple of the relative polarization (add a base class). Then \(H\) is primitive by \([-1]\)-oddness and the pairing
\[
 Q_H(u,v)=\int_A uv\ell^{23}
\]
polarizes it with the same cup-sign convention as the primitive K3 form. By the Leray product it is, up to normalization/sign, base cup with the fibre alternating form. In particular the three output embedding projections are orthogonal, and the \(R\)-action has adjunction \(\tau\). For \(a\in E\) its action is algebraic by the relative abelian-scheme equivalence, clearing denominators on \(H^1\).

The joint action \(R\otimes H\to H\) is Hodge. One justification avoiding any assertion of algebraicity of the individual operators is to realize \(R(-1)\) in \(H^2(A\times_B A)\) as the simultaneous eigenpiece of relative degrees \((1,1)\), which is precisely \(H^0(B,V\otimes V)\). Cup there with the first pullback of a class of \(H\) and 23 copies of the first polarization, then push to the second factor. This realizes the action after the above symplectic identification, by the Leray product. This argument is valid with any smooth projective base in place of \(B\).

For an actual algebraic map \(u:T\to H\), e.g. the projected component of a codimension-two cycle on \(S\times A\), the Gram operator \(u^\sharp a u\) on \(T\) is algebraic: use the transpose with the displayed cup pairing and the primitive K3 projector \(\Delta-o\times S-S\times o-h\times h/2\). No inverse Lefschetz correspondence on the total abelian scheme is needed. The maps lie in \(E\) as Hodge maps; one nonscalar gives all of \(E\) by compositions and cubic degree.

## 3. Scalar compression and the 120 bound

Write \(e_i\) for output embedding projections and \(p_j\) for input projections, only after extending scalars. If \(u\ne0\) and \(u^\sharp a u\) is scalar for every \(a\in E\), write that scalar functional as \(\operatorname{Tr}_{E/\mathbf Q}(\kappa a)\). Then
\[
 u^\sharp e_i u=\sigma_i(\kappa)\operatorname{id}_T,
 \qquad \sigma_i(\kappa)>0.
\]
Indeed positivity of the Weil metrics gives nonnegativity, the functional is nonzero at 1, and no embedding kills a nonzero field element. Thus every \(u_{ij}=e_iup_j\) is nonzero, indeed a scaled isometry on its input with the compatible metrics. No algebraic projection on \(T_j\) was used. This part holds even for a merely Hodge \(u\).

To justify the size bound use the connected simultaneous Hodge group of \(T(1)\oplus H(1)\), with \(R\) included if desired. Its Lie algebra is reductive by polarizability and projects onto \(\mathfrak g\); split off the commuting ideal \(\mathfrak k\) which is the kernel. The complementary ideal is canonically isomorphic to \(\mathfrak g\) (take the simple ideals mapping nontrivially). The conjugation action on \(R\) factors through \(\mathfrak g\) because \(R\) is built from \(T(1)\) and its \(E\)-form. Over a splitting field the Hodge algebra action gives
\[
 H_i=P_i\otimes M_i,\qquad M_i=\operatorname{Hom}_{R_i}(P_i,H_i)\simeq H^1(B,W_i).
\]
On \(P_i\) use the spin action, trivial on the other ideals and on \(\mathfrak k\). On \(M_i\) the induced action is well defined: the commutator on \(R_i\) is precisely the spin commutator, so subtracting the spin action leaves the multiplicity action. In particular the \(P_i\) are **not** being treated as trivial representations at the inactive embeddings just because their Hodge types there are constant. Since \(W_i\) and its dual have no fixed vectors, Euler characteristic gives \(\dim M_i=4(g-1)\).

Contraction of \(u_{ij}\) is an intertwiner \(P_i^*\otimes T_j\to M_i\), with \(\mathfrak k\) acting trivially on its image. For \(j\ne i\) this is the irreducible external tensor of dimension 56; the two choices are distinct. For \(j=i\),
\[
 P_i^*\otimes T_i=P_i\oplus Q_i,\qquad \dim Q_i=48.
\]
Indeed Clifford multiplication by \(x\omega\) for an \(E\)-volume \(\omega\) maps onto the spin, and the sum of highest weights \((3/2,1/2,1/2)\) gives an irreducible of dimension 48 by the \(B_3\) dimension formula. At the active place the latter has extreme Hodge-circle weights \(\pm3\), using weights \(2,0,-2\) on the vector. Its presence in the contraction would put weights \(\pm4\) in \(P_0\otimes Q_0\subset H_0\), impossible in effective weight two. The kernel ideal contributes no shift on this image. By Galois covariance of the split representation and rational Hodge maps the diagonal 48 is excluded at **all** embeddings. Equivalently, the whole diagonal contraction factors through the unique spin quotient. Thus the scalar case requires
\[
 4(g-1)\ge 8+56+56=120
\]
for **each** \(i\), with no double counting. The lower estimate alone would not require excluding 48, but the exact diagonal statement below does.

## 4. Exact diagonal = sections; multiplicities and Hodge numbers

Set \(\delta=\omega^2=-\det_E\Phi\ne0\) in the chosen orthogonal basis, and \(C(x)=L_{x\omega}\). This is a rational Hodge map \(T(1)\to R\), by conjugation. There are natural \(E\)-linear isomorphisms
\[
 A^\vee(\mathbf C(B))\otimes\mathbf Q
 \ \simeq\ \operatorname{Hdg}(H(1))
 \ \xrightarrow[\sim]{s\mapsto [x\mapsto C(x)s]}\ \operatorname{Hom}_{\rm HS,E}(T,H).\tag{1}
\]
For the first, sections give normalized line bundles by Poincaré (rational points extend over the smooth complete curve by properness). Their first Chern classes are in the eigenpiece 2 since multiplication acts linearly on the rigidified degree-zero Picard group. Conversely by Lefschetz \((1,1)\), after clearing denominators a Hodge class in this eigenpiece is a divisor class. Its restrictions to all abelian fibres have zero Chern class, so normalizing it along the zero section gives a section of the dual. Its class is unchanged since pullback to the zero section vanishes on eigenvalue 2. The kernel up to torsion is zero: \(H^1(A)=p^*H^1(B)\) by \(V^{\rm mon}=0\), so \(\operatorname{Pic}^0(A)=p^*\operatorname{Pic}^0(B)\) by the zero section and equality of dimensions. This also rules out a constant trace contribution.

For the second, \(C(x)^2=\delta\Phi(x,x)\), giving injectivity. Every diagonal intertwiner factors as in §3 through the unique spin quotient. On \(P_i^*\) that quotient can be written \((\lambda,x)\mapsto\lambda C_i(x)\); the remaining map \(P_i^*\to M_i\) is exactly an invariant tensor \(s_i\in P_i\otimes M_i\). Alternatively the rational inverse is
\[
 s=(7\delta)^{-1}\sum_{a=1}^7 C(b^a)\,u(b_a),
\]
where \(b_a,b^a\) are dual \(E\)-bases for \(\Phi\). This is Hodge by contraction and returns \(s\) by the Clifford relation, and the split factorization proves surjectivity. Importantly (1) is **not** an identification of sections with algebraic maps: \(C(x)\) is a Hodge tensor involving \(T\).

Let \(r=\dim_E(A^\vee(\mathbf C(B))\otimes\mathbf Q)\), and let \(m_{ij}\) be the dimension after splitting of the \((i,j)\)-piece of \(\operatorname{Hom}_{\rm HS}(T,H)\) for output and input \(E\)-actions. Then \(m_{ii}=r\), and \(m_{ij}\) for \(i\ne j\) counts independent copies of the 56 in the multiplicity space with trivial kernel action. By complete reducibility and Schur's lemma,
\[
 4(g-1)\ge 8r+56\sum_{j\ne i}m_{ij}.
\]
The off-diagonal multiplicities are constant on Galois orbits (one orbit for nonnormal \(E\), two directed cycles for cyclic \(E\)). In the scalar case \(r\ge1\) and all off-diagonal \(m_{ij}\ge1\).

For \(i=1,2\) write \(L_i=F^1W_i\), \(d_i=\deg_B L_i\). Curvature of the disc metric and the nonconstant coordinate give \(d_i>0\); the derivative gives the nonzero map \(L_i^2\to K_B\), so \(d_i\le g-1\). The multiplicity space has
\[
 h^{20}=h^{02}=g-1+d_i,\qquad h^{11}=2(g-1-d_i).
\]
For a direct proof use \(0\to p^*K_B\otimes\Omega^1_{A/B}\to\Omega_A^2\to\Omega^2_{A/B}\to0\): on global sections the first term has eigenvalue 2 and the last has eigenvalue 4. Hence \(H^{20}=H^0(B,K_B\otimes F^1V)\) in the eigenpiece, and in block \(i\) divide by the trivial spin multiplicity eight and use Riemann–Roch and \(d_i>0\). The other numbers follow from the real block and Euler characteristic. At 0 the unitary \(M_0\) instead has weight one, types \((1,0),(0,1)\) of dimension \(2(g-1)\) each.

At inactive \(i\) let \(k\) be the other inactive index. On the forced summands of \(M_i\) the circle acts via \(\mathfrak g\) alone. The diagonal spin contributes eight to type \((1,1)\), the \(k\)-vector 56, the active vector \(8\cdot5=40\), with \(8\) in each extreme type for that last vector. Thus
\[
 2(g-1-d_i)\ \ge\ 8r+56m_{ik}+40m_{i0}.
\]
In particular \(104\) is correct, giving \(g\ge53+\max d_i\ge54\) before geometric refinements.

More generally if an output-\(E\)-space of maps has dimension \(s\) and **every** map in it has scalar Grams for every \(a\in E\), then \(r,m_{ij}\ge s\). Indeed the scalar identities are quadratic polynomial identities on the rational space, hence hold on its real extension. For a nonzero real vector on output block \(i\) the Gram at that block is positive scalar by the metric, so restriction to each input \(j\) is nonzero. This proves injectivity on the entire block, giving the multiplicities after complexification. Hence \(g-1-d_i\ge4r+48s\ge52s\). If the space consists of all algebraic maps, it is output-\(E\)-stable. This stronger estimate does not follow for several individually tested maps unless their linear combinations have also been covered.

## 5. Geometry sharpens the scalar threshold to 56, or 60 for a birational base

Work on the smooth quotient \(X\) with the norm-one lift as in §1. Use the same notation \(L_i\) for its disc lines. Then \(\Omega_X^1=L_1^2\oplus L_2^2\), \(L_i^2=0\) numerically **as a self-intersection**, and \(\lambda=c_1(L_1)c_1(L_2)=\chi(\mathcal O_X)\ge1\). Indeed curvature is supported in one disc direction, the product volume is positive, and the Chern numbers are \(c_2=4\lambda\), \(K_X^2=8\lambda\); use Noether. Let \(C\) be the normalization of the image curve \(D'\subset X\), \(m=\deg(B\to C)\), and \(l_i=d_i/m\) the positive integer degrees on \(C\). The span of the two disc classes is hyperbolic. Orthogonally projecting \(D'\) to it and using Hodge index gives \((D')^2\le 2l_1l_2/\lambda\). Thus even for singular image,
\[
 g(C)-1\le l_1l_2/\lambda+l_1+l_2.
\]
If \(m=1\) and \(k=\max d_i\), then \(52+k\le g(B)-1\le k^2/\lambda+2k\). Consequently \(k\ge\lceil(\sqrt{\lambda^2+208\lambda}-\lambda)/2\rceil\ge7\), so \(g(B)\ge60\).

If \(m\ge3\) then \(g(B)\ge56\) already. For \(m=2\) only \(d_1=d_2=2\) needs examination. Here \(l_1=l_2=1\), so \(g(C)\le4\), and in fact \(g(C)\ge3\). Otherwise \(g(C)=2\) by the derivative inequality and both derivatives \(L_i^2\to K_C\) are isomorphisms. Both developing maps would then identify the universal cover with the disc: pull back the hyperbolic metric, which is complete on the compact curve, and use the covering property of complete local isometries. This would make the two projections conjugate, contradicting §1.

On \(C\) the inactive \(h^{11}(M_i)\le4\), so **no** rational Hodge map from \(T\) exists: a diagonal needs 8 at each inactive place and any off-diagonal has a Galois conjugate with inactive output and needs at least 40 there. Pullback from \(C\) and degree-normalized trace split \(H^1(B,V)\) into old and complementary pieces, compatibly with \(R\), Hodge structures and the embedding labels (valid also for branched covers, by the finite map of total spaces). The scalar-case images and their \(R\)-spans therefore lie in the complement. Its inactive \(h^{11}\) is \(2(g(B)-g(C)-1)\), which must be at least 104. Thus \(g(B)\ge 53+g(C)\ge56\). This uses no additional Gram hypothesis. The surface-level bounds refer to a map to the **smooth lifted quotient**; if it exists only after base change, apply them to that cover, not automatically to the original genus.

## 6. A genuinely varying family with exactly one Hodge line over \(E\)

The choice of curve matters. On the bidisc surface itself one has
\[
 H^1(X,V)=0.\tag{2}
\]
Here is a direct proof. It suffices to check the active embedding since the rational cohomology is an \(E\)-space. Its coefficient system is a sum of unitary \(W_0\)'s. By the Kähler identities for a flat unitary bundle, degree one is computed by holomorphic one-forms with those coefficients and conjugates with the conjugate bundle. Split a holomorphic form into its disc directions. On the bidisc one such component is \(f(z_1,z_2)dz_1\) in a flat unitary frame. Its squared norm descends; its Laplacian in the second disc direction is nonnegative, a positive multiple of \(\|\partial_2 f\|^2\). This partial Laplacian integrates to zero: it is divergence of the projection of the gradient to the parallel second-disc tangent bundle. Thus \(f\) depends only on \(z_1\). Its hyperbolic norm is then constant by density of the first projected lattice and unitarity. In unit-disc coordinates this means \(\sum_a |f_a(z)|^2=c/(1-|z|^2)^2\). Comparing the coefficients of \(z^n\bar z^m\) at zero would give infinitely many pairwise orthogonal nonzero Taylor coefficient vectors in a finite-dimensional space if \(c>0\). Thus the form is zero. The other direction and conjugate bundle are identical arguments. This proves (2).

Let \(Y=A_X^\vee\), \(p_Y:Y\to X\), \(\mathcal A_Y=A_X\times_XY\), and use \(V\) also for its pullbacks. Leray, (2), and the \([2]\) action on \(Y\) give
\[
 H^1(Y,p_Y^*V)\simeq H^0(X,R^1p_{Y*}\mathbf Q\otimes V)
 =\operatorname{End}_{\rm mon}V(-1)=R(-1).\tag{3}
\]
Indeed \(H^1(A_x^\vee)=H^1(A_x)^*(-1)\) by Poincaré, and the possible transgression out of relative degree one is zero by the eigenvalues. Equivalently, take simultaneous eigenvalues \((2,2)\) in \(H^2(\mathcal A_Y)\) for the two abelian factors. Restriction to the mixed Künneth tensor in a fibre over \(X\) realizes (3) as a Hodge isomorphism. The relative Poincaré class gives the identity, up to the chosen duality sign. In particular
\[
 \operatorname{Hom}_{\rm HS}(T,H^1(Y,V))=\{x\longmapsto C(\beta x):\beta\in E\},
 \quad \operatorname{Hdg}(H^1(Y,V)(1))=E.
\]
The first equality follows from the unique vector in each \(R_i\) and the absence of cross terms. The output \(E\) action is left multiplication, so these maps are \(E\)-linear.

Cut \(Y\) down to a smooth surface \(Z\) by smooth very ample sections. Its fundamental group is that of \(Y\), by Lefschetz, hence \(H^1(Y,V)\to H^1(Z,V)\) is an isomorphism: degree-one local-system cohomology depends only on \(\pi_1\) and its module. This is a Hodge isomorphism via the total abelian schemes. Take a Lefschetz pencil of sufficiently ample curves on \(Z\), and take \(B=B_t\) a very general smooth member. The map \(\pi_1(B)\to\pi_1(Y)\) is onto, hence restriction on \(H^1(\ ,V)\) is injective; the map to \(X\) is nonconstant, since \(\pi_1(Y)\to\pi_1(X)\) is onto. I claim the very general fibre has **no additional Hodge maps from \(T\)** and no additional rational degree-\((1,1)\) classes in this piece.

Here is the full monodromy argument. Over the smooth parameter open \(U\subset\mathbf P^1\), use the polarized variation \(H_t=H^1(B_t,V)\) as the eigenpiece of \(H^2(A_{B_t})\). For fixed source \(T\) or \(\mathbf Q(-1)\) a rational map at a very general point that is Hodge stays Hodge on the entire universal cover under flat transport. Indeed each of countably many rational flat maps has analytic Hodge locus (preservation of the holomorphic filtrations); a proper one is discrete on this second-countable Riemann surface. Its projected set of points is countable. The monodromy orbit of such an everywhere-Hodge map is finite: clear denominators in the integral local system and use the fixed polarization norm, positive definite on the real type-\((0,0)\) maps at the base point. The local monodromies are unipotent, not just quasi-unipotent. Around a nodal member the geometric monodromy on the curve is a Dehn twist in a vanishing annulus with trivial coefficients there (the coefficient system extends over the nodal chart on \(Z\)). Off this chart the family with boundary is trivial over a disc, also for the coefficient transport. For the Mayer–Vietoris cover by the outside and the annulus the returning map is the identity on their cohomologies and on those of the boundary collars; hence it is unipotent on the glued cohomology. Equivalently the induced degeneration of the total abelian schemes has smooth total space with local equation \(xy=t\) times smooth variables, so the nearby-cycle stalk monodromies are trivial on cohomology. Each unipotent operator fixes every vector with finite orbit. Since the meridians generate \(\pi_1(U)\), the maps are invariant.

Apply [Deligne, Hodge II, 4.1.1(ii)](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.1-the-fixed-set-theorem.html#ii-4.1.1) to the **ordinary** cohomology of \(A_{B_t}\) with smooth compactification of the family \(\mathcal A_{\widetilde Z}=A_X\times_X\widetilde Z\), where \(\widetilde Z\) is the blowup of the base points. Taking the relative \([2]^*\) eigenvalue 2 commutes with restriction. The invariant subspace of \(H_t\) is therefore exactly the image of \(H^1(\widetilde Z,V)=H^1(Z,V)=H^1(Y,V)\). The first equality uses invariance of \(\pi_1\) under point blowups. Since restriction is injective, factoring a Hodge map through this image gives a Hodge map into the source of restriction. This proves the claim.

Thus for these curves
\[
 \boxed{\dim_E\operatorname{Hom}_{\rm HS}(T,H^1(B,V))=1,\quad
 \operatorname{Hom}_{\rm HS}=\operatorname{Hom}_{\rm HS,E},\quad r=1.}
\]
The tautological section \(B\hookrightarrow Y=A_X^\vee\) restricts the Poincaré class of (3) and generates the sections over \(E\) up to isogeny. A nonzero algebraic \(u\) would give \(u^\sharp a u=(u^\sharp u)a\) with \(u^\sharp u\ne0\), an isomorphism onto all \(E\). This avoids the scalar alternative **regardless of genus**. In contrast, doing the same final pencil construction directly on the surface \(X\), without passing to \(Y\), gives **zero** Hodge Hom and zero section rank for a very general member by (2). A general curve in the bidisc surface alone is therefore a poor choice of witness.

## 7. Algebraic descent for successively very general sections

One can make the last result precise also for algebraic maps, without assuming a variational Hodge conjecture. Choose the successive cuts \(Y_d\supset Y_{d-1}\) starting at \(Y_{26}=Y\) as successively very general smooth members of Lefschetz pencils of sufficiently ample divisors, ending at \(Y_1=B\). For each cut \(W\subset Y'\), the injection on \(H^1(\ ,V)\) is an isomorphism for \(\dim W\ge2\), and for the final curve induces an isomorphism on the indicated Hodge Hom by §6. Then restriction identifies the **algebraic** subspaces of those Hom spaces as well.

Indeed, for each pencil exclude also the countable set of parameter values that are images of nondominant smooth connected strata of the relative Hilbert schemes of codimension-two cycles in \(S\times\mathcal A_{W_t}\) (use integral components and rational linearity). At a remaining parameter every proposed algebraic map comes from dominating strata. On each such stratum, the projected cohomology class of the universal cycle is flat, by compatibility of cycle classes with restriction to flat fibres. The input primitive and output multiplication projectors are global. At the chosen parameter the projected map is in the image of the ambient restriction, hence is invariant. Its transport over the stratum is consequently the single-valued ambient restriction. Choose a closed point of the generic fibre of the stratum, spread over a finite étale cover of a smaller open and take the degree-normalized trace. This retains the projected map, not an average of different conjugates. Close the cycle in \(S\times\mathcal A_{\widetilde{Y'}}\) over the resolved pencil. Its projected class agrees on the entire smooth open by flatness, using refined restrictions at special parameters if necessary.

The morphism \(\mathcal A_{\widetilde{Y'}}\to\mathcal A_{Y'}\) is the blowup in the smooth inverse image of the pencil base locus, of codimension two. The exceptional summands in degree two are only \(H^0(\text{centre})(-1)\), so every map from \(T\) to them is zero. Pushforward of the cycle along the blowdown and pullback therefore preserve the projected map; the pushforward gives the desired algebraic map on \(Y'\). In the opposite direction restriction is algebraic by refined pullback. Iterate. No algebraic inverse to a general hyperplane restriction has been assumed.

Equivalently, for this tower the existence of a nonzero algebraic projection on \(B\) is the existence of a nonzero algebraic mixed map
\[
 T\longrightarrow H^1(A_x^\vee)\otimes H^1(A_x)
\]
for very general \(x\in X\). In one direction restrict the global map of (3) to a fibre; it is nonzero on every fibre as a global flat tensor. In the other direction exclude the countable union of proper closed images (or closures of images) of nondominating Hilbert strata over \(X\). For a dominating stratum the projected mixed class at a point has finite monodromy orbit: a generically finite multisection over an open gives a finite-index subgroup fixing its class there, and connectedness of the stratum transports this to the point in question. The Zariski closure of the monodromy is connected by §1, so a finite orbit is fixed. Apply the same trace-and-closure argument, now to \(S\times(A_X^\vee\times_X A_X)\). The eigenprojection on both abelian factors selects precisely (3). In particular a mixed class known **only on a special fibre** would not suffice for this implication.

## 8. Scope and a further countability obstruction

If the marked \(E\)-quadratic space, the arithmetic data, and the map \(B\to X\) are fixed while the active K3 period varies, at most countably many periods with exact Hodge field \(E\) can admit even a nonzero Hodge map into \(H^1(B,V)\). The rational local systems are then fixed. For an off-diagonal component, some Galois conjugate has active input and inactive output. Its injective linear map on \(T_0\) recovers the period as the inverse image of the fixed type-\((2,0)\) space in that output. For a diagonal map (1) gives a nonzero rational section class \(s\). The associated map \(P_0^*\to M_0\) is injective by spin irreducibility and the joint Hodge group. This map identifies the dual spin circle with the restriction of the fixed unitary-coefficient cohomology circle on \(M_0\) (Tate twists do not affect the circle). Hence it recovers the active spin circle, and its conjugation action on \(C(T_0)\) recovers the period. There are countably many rational maps or rational vectors to start with. In §6 the base curve was instead chosen inside a total space depending on the K3 period.

Finally, none of the above uses the Hodge conjecture, a withdrawn proof, or an algebraic projection of \(T\) to its real embeddings. In particular the fixed vector/adjoint tensor is not supplied as an algebraic projector. A section supplies an algebraic **divisor**, not the codimension-two correspondence involving \(S\) asked for here. Nor can one invert a Gysin push from a fibre just because the desired class is monodromy invariant; compare the explicit algebraicity hypothesis in [Tankeev's abelian-scheme criterion](https://geodesic.mathdoc.fr/item/IM2_2003_67_3_a7/). The missing datum in the sharpened construction is exactly the nonzero mixed algebraic input of §7.

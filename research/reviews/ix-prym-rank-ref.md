# Referee report on §§7–9 of `ix-pencil-square.md`

**Verdict: correct, subject to the stated hypotheses.** I found no counterexample to the kernel theorem, the exclusion of irregular finite members, the degree-seven obstruction, or the residue-matrix test. There is one minor faulty intermediate geometric explanation in §8, repaired below. The kernel admits a more precise description than stated, and the residue test admits both a uniform finite sampling bound and additional linear constraints.

I assume the unital, correspondence-compatible Prym surjection of §4. All endomorphisms of generic abelian varieties below are over \(K=\mathbf C(r)\), not over \(\overline K\).

## 1. The kernel in §7

Write \(\chi_c\) for the sign character branched at \(c,\infty\) for finite \(c\), and put \(\chi_\infty=1\). Let \(Y_c\) be a smooth projective model of the double plane of \(a+cb\), with \(Y_\infty\) the corresponding model of \(b\). In the square case use the two components at infinity, whose irregularities vanish.

### Geometry and the Leray identification

The genus and branch counts are correct. A smooth plane sextic has genus ten. At a basepoint on a component of multiplicity \(m\) in \(b\), the restriction of \(b\) to a finite smooth level curve has order \(m\), by transversality. Thus for positive odd-part degree \(d\) the connected cover has \(6d\) ramification points and Prym dimension \(9+3d\). For \(d=0\) it is split and the anti-Jacobian has dimension ten.

On the smooth double plane \(S_t\), the base ideal of the level pencil is analytically \((u^2,z^m)\). Blowing up the unique residual monomial basepoint implements the subtraction algorithm, ending with one blowup when the exponents coincide. Every center is deck-stable. The exceptional classes are consequently invariant, even when the involution is nontrivial on an exceptional curve itself. Since the invariant part of the original \(H^2\) equals the pullback of \(H^2(\mathbf P^2)\), the entire resolved anti-\(H^2\) is \(T\) under the Picard-one hypothesis.

For the resolved fibration \(f\), the generic anti-\(R^1\) is \(V\otimes\chi_t\). Its Stein factor is the original base in the connected case and the rational double cover branched at \(t,\infty\) in the split case. Thus \(H^2(\mathbf P^1,R^0 f_*\mathbf Q)^-=0\). The edge map to \(H^0(R^2 f_*\mathbf Q)\) vanishes on \(T\), because restriction to each fiber is measured by intersections with its irreducible components. There are no differentials into or out of \(E_2^{1,1}\). Local invariant cycles identify \(R^1 f_*\mathbf Q\) with the middle extension up to a punctual kernel, which contributes nothing to \(H^1\).

Consequently
\[
T\simeq H^1(\mathbf P^1,j_*(V\otimes\chi_t)).
\]

The compatibility required for the kernel argument is valid: on the good affine base the correspondence acts on the relevant Leray term by its generic \(H^1\) action. The parabolic group injects into ordinary cohomology of that open by the low-degree Leray sequence for \(j\). Further shrinking at smooth points does not change the parabolic group. No assumption of geometric simplicity or irreducibility of \(V\) is needed.

### Euler characteristic and characters

For a summand \(W\) of rank \(n\), the new monodromy \(-I\) at a very general \(t\) annihilates global invariants and coinvariants after twisting. The Euler characteristic formula is exactly
\[
h^1_{\rm par}(W\otimes\chi_t)
=\sum_{c\text{ finite bad}}\operatorname{rk}(M_c-I)
-\dim\ker(M_\infty+I).
\]

If \(W\) has no constant vectors, the map
\[
v\longmapsto ((M_c-I)v)_c
\]
is injective because finite puncture loops generate the fundamental group. Thus vanishing implies that the rank sum is \(n\) and \(M_\infty=-I\). The expansion of the product of the finite monodromies minus the identity shows that their image spaces span \(W\), hence form a direct sum. Comparing components in reverse order in that expansion proves that each monodromy is \(-I\) on its own image and \(+I\) on every other image. This argument is correct even without assuming that the local monodromies were semisimple beforehand.

The only possible invisible characters are therefore the constant character and the \(\chi_c\). Conversely, each of these indeed has zero parabolic cohomology after twisting by \(\chi_t\).

### Stronger exact kernel statement

Under precisely the §7 base and Picard-one hypotheses, put \(A_c=\operatorname{Pic}^0(Y_c)\). Up to \(K\)-isogeny one has
\[
P\ \sim_K\ P_*\times
\prod_{c\in\mathbf P^1} A_c^{\chi_c},
\qquad
\operatorname{End}^0_K(P_*)=E,
\]
omitting zero-dimensional factors. Here the superscript denotes quadratic twisting by the negation automorphism. In particular,
\[
\ker\bigl[\operatorname{End}^0_K(P)\longrightarrow E\bigr]
\simeq \prod_{q(Y_c)>0}\operatorname{End}^0_{\mathbf C}(A_c),
\]
and
\[
\dim P_*=\dim P-\sum_c q(Y_c).
\]

Indeed, the resolved level fibration on \(Y_c\) has the indicated twist of the generic curve. Global invariant cycles give its entire fixed \(H^1\) from \(H^1(Y_c)\); restriction is also injective by Leray, since its Stein base has genus zero. The ordinary, deck-positive curve variation has no constants, by the rational resolved pencil on \(\mathbf P^2\). Thus the full constant subspace in the twisted anti-variation has dimension \(2q(Y_c)\).

Restriction of line bundles realizes this fixed space by an actual \(K\)-abelian subvariety up to isogeny. Untwisting realizes \(A_c^{\chi_c}\) inside \(P\). Distinct listed characters have no intertwiners, and the isogeny complement has none of these character summands. Poincaré reducibility and the preceding Euler argument prove injectivity on the complementary algebra. Surjectivity onto \(E\) then follows from the assumed §4 map. Twisting by the central involution \(-1\) does not change the endomorphism algebra of each constant factor.

This proves the asserted isomorphism in §7 and also gives its converse: **the Prym map is injective exactly when all the indicated irregularities vanish.**

The irregularity hypothesis cannot simply be dropped. For example, take \(b\) to be six distinct concurrent lines and \(a\) a very general smooth sextic avoiding their common point and transverse to the lines. There are 36 transverse basepoints and very general Picard number one. The double plane of \(b\) is birational to a ruled surface over the genus-two double cover of the line of directions branched at the six lines. Its irregularity is two. This supplies a genuine kernel factor; moving that member to a finite parameter replaces the constant character by the corresponding sign character.

## 2. Finite singular members in §8

### The specialization argument

The field alternatives and finite-monodromy argument are valid. A nontrivial Hodge field in rank 21 is totally real, of degree three or seven: the degree divides 21, and multiplicity one over a totally real field cannot accommodate the positive real two-plane. The Rosati involution is trivial on \(E\). The real embedding spaces other than the distinguished one are negative definite. An \(E\)-linear quasi-unipotent local monodromy has a unipotent power which is trivial on any such definite embedding, and hence is the identity over \(E\).

For finite parameters the total space is smooth: away from the base this follows from the parameter derivative \(b\), and at the base from transversality of \(a\) to the reduced support of \(b\). Every finite member is reduced, since a repeated component would meet the base support at a singular point of the member. The central double plane \(Y\) is normal with isolated hypersurface singularities.

The Milnor sequence gives injectivity of specialization in degree two and \(H^1(Y)=0\). Local invariant cycles identify the image in degree two with the fixed space. Finite local monodromy makes that space nondegenerate. Specialization preserves cup products and the top-degree identification (also seen using the square of the polarization). Therefore \(H^2(Y)\to H^2(Y')\) is injective: a vector killed on the resolution pairs to zero against all of \(H^2(Y)\).

For the exceptional union \(L\), the resolution exact sequence in fact gives
\[
H^1(Y')\simeq H^1(L),
\]
so the stated inequality \(b_1(L)\le 2q(Y')\) is valid.

### Irregularity and the Albanese pencil

The argument forcing \(p_g(Y')=0\) when \(q(Y')>0\) is correct. Since \(Y\) is normal Gorenstein with trivial dualizing sheaf, a nonzero regular two-form on its resolution would extend the canonical generator from the smooth locus, up to a scalar. That would imply canonical and hence rational singularities. But \(H^1(\mathcal O_Y)=0\) from the elementary direct-image calculation for a double sextic.

The Albanese image must then be a curve; the genus of its Stein factor \(C\) is \(q\), since every holomorphic one-form comes from the Albanese. The descended quotient curve is rational, being dominated by the plane. The involution on \(C\) is nontrivial. The induced pencil \(h:\mathbf P^2\dashrightarrow\mathbf P^1\) has connected geometric generic fiber: the compositum of \(\mathbf C(\mathbf P^2)\) and \(\mathbf C(C)\) over \(\mathbf C(\mathbf P^1)\) is \(\mathbf C(Y')\), and the relative algebraic closure of the base in the plane function field is trivial by the connectedness of \(Y'\to C\) and the nontrivial involution on \(C\).

Each proper basepoint of \(h\) forces a component over it dominating \(C\). More explicitly, the graph of a pencil generated by coprime forms has an entire \(\mathbf P^1\) over each proper basepoint, and the morphism from the resolved surface to that graph is proper and surjective. A component mapping nontrivially to \(C\) has normalization genus at least \(q\). Components over distinct proper basepoints would contribute at least \(2q\) each to \(b_1(L)\). Thus there is exactly one proper basepoint \(p\).

### Branch classification and the minor repair

The branch sextic is the sum of the odd parts of the \(2q+2\) selected fibers of \(h\). The supports of distinct fibers intersect only at \(p\). At most one selected fiber can be entirely even: two square members would factor the pencil through a degree-two rational map, contradicting connectedness.

For odd pencil degree the partitions of six are necessarily six ones or \(3+1+1+1\). In the latter case the cubic must split into lines through \(p\).

**Repair the parenthetical justification in the draft.** Having full intersection multiplicity at one point with a line does not in general force that line to be tangent to *every* branch. A nodal cubic and one of its tangents already illustrate the problem. The correct argument is shorter: a nonlinear irreducible component of degree \(d'\le3\) has multiplicity at \(p\) at most \(d'-1\le2\), and hence at most two distinct tangent directions there. One of the three selected lines is not tangent. Its intersection multiplicity at \(p\) is then strictly less than \(d'\), contrary to Bézout. This proves the required splitting.

For even pencil degree there must be exactly one entirely even fiber and three degree-two odd parts. If one is a pair of lines, a smooth conic among the others would have two distinct tangents at \(p\), which is impossible. Otherwise there are three smooth conics of pairwise contact four at their only common intersection.

Thus the two resulting configurations in the draft are exhaustive for this argument. This is a conditional classification using the specialization bound, not a classification of arbitrary irregular double sextics.

### The local eigenvalue and Milnor-number tests

The local smoothing at a singular point is analytically a quadratic suspension: \(b\) is a unit there and one may divide by \(b\) and change the cover coordinate by a local square root. The Milnor sequence identifies the generalized eigenspaces for eigenvalues different from **one** with those of the local vanishing cohomology. Thom–Sebastiani changes the sign of the plane-curve monodromy eigenvalue. The Wang sequence and Alexander duality give dimension \(r_x-1\) for the ordinary \(+1\) eigenspace of the Milnor fiber of a reduced plane germ with \(r_x\) analytic branches. Hence
\[
\dim\ker(M_c+I)=\sum_x(r_x-1).
\]
The two exceptional configurations give five and two respectively. Neither is divisible by three or seven. The \(-1\) eigenspace lies in \(T\), since the polarization is fixed, and is an \(E\)-space. This proves \(q(Y_c)=0\) for every finite bad member under nontrivial RM.

For clarity, the phrase “non-unit eigenvalues” should read “eigenvalues different from \(1\)”; all monodromy eigenvalues here are roots of unity.

With \(q=0\), the negative definite exceptional intersection matrix gives surjectivity \(H^2(Y')\to H^2(L)\), hence \(H^3(Y)=H^3(Y')=0\). The Milnor sequence then yields
\[
\operatorname{rk}(M_c-I)=\mu_c,
\qquad e\mid\mu_c.
\]
Both numerical tests are valid.

## 3. Direction at infinity and degree seven

For 36 transverse basepoints one may select a smooth member as \(b\); reparametrizing the level pencil replaces its generic Prym by a simultaneous quadratic twist, preserving its \(K\)-endomorphism algebra. All finite irregularities vanish by the preceding argument and the smooth member at infinity has irregularity zero. Thus the Prym is \(K\)-simple of dimension 27 with endomorphism algebra \(E\). Degree seven is impossible.

The square case gives the full ten-dimensional Jacobian and excludes both degrees. This includes a sextuple line meeting \(a\) transversely. The degree-two odd part gives a rational double plane and a Prym of dimension 15, excluding seven.

### Check of the degree-four odd-part argument

Write \(b=\ell^2H_4\), with \(H_4\) reduced. The reduced support \(B\) has degree \(k=4\) or \(5\) according as \(\ell\) is or is not a component of \(H_4\). Let \(s\) count its singular points off \(\ell\).

The punctured-pencil Euler calculation is
\[
\sum_{c\ {\rm finite}}\mu_c=21+6k-\chi(B).
\]
The smooth punctured sextic has Euler characteristic \(-18-6k\), and the basepoints are smooth on every finite fiber. This justifies the formula without any assumption about the singularities at infinity.

If \(e=7\), the monodromy at infinity acts on a three-dimensional \(E\)-space. At a real embedding the trace is \(\epsilon+\lambda+\lambda^{-1}\), with \(\epsilon=\pm1\) and \(\lambda\) a root of unity. The real cyclotomic term lies in the prime-degree septic field, hence is rational: degree seven would require \(\varphi(n)=14\), which has no solutions. Being an algebraic integer it is an integer. Thus the rational trace on \(T\) is divisible by seven.

For the family \(w^2=b+za\), the smooth part of the central double plane contributes \(4-\chi(B)-s\) to the nearby Lefschetz number. Indeed the entire central plane has Euler characteristic \(6-\chi(B)\), and the singular locus is the single preimage of \(\ell\) together with \(s\) points. At its singular points away from the base the total space is smooth and A’Campo’s local trace theorem gives zero, including at nonisolated critical points. At each of the six basepoints on \(\ell\) the equation is
\[
w^2=x^m+zy,\qquad m=2\ \text{or}\ 3.
\]
For fixed nonzero \(z\), the positive scaling with weights \((m,2,2m)\) on \((w,x,y)\) contracts the local nearby fiber to the origin. Each contributes one. The resulting trace on \(T\) is precisely \(7-\chi(B)-s\) after subtracting \(H^0,H^4\) and the polarization.

The two congruences imply \(s\equiv k\pmod7\). A residual cubic cannot have four singular points. For \(k=5\) the residual quartic must have five singular points off \(\ell\). The genus formula forces at least three components. A smooth conic and two lines must give five distinct nodes, all off \(\ell\); the line \(\ell\) meets their union in three or four distinct points. Four lines must give six nodes, exactly one on \(\ell\), with three distinct intersection points on \(\ell\). Accordingly
\[
\mu(B)=\mu(H_4)+8-\#(\ell\cap H_4)\in\{9,10,11\}.
\]
But \(\chi(B)=3k-k^2+\mu(B)\) and the first congruence require \(\mu(B)\equiv5\pmod7\). This contradiction is sound.

### Further consequence in the cubic case

The exact kernel calculation also handles the remaining irregularity at infinity for \(d=4\). A reduced plane quartic which is not four concurrent lines has a double plane of irregularity zero. For a smooth quartic this follows directly from the double-cover formula; for a singular quartic with a double or triple point, projection from that point gives a rational-curve fibration over a rational base. Four concurrent lines give a ruled surface over an elliptic curve and irregularity one.

The Prym has dimension 21. If \(q(Y_\infty)=1\), the surviving factor has dimension 20, impossible for either real field degree three or seven. Thus the full Prym algebra equals \(E\) here as well.

**Combined scope:** under §7 transversality, very general Picard number one and nontrivial RM, necessarily \(d=2,4,\) or \(6\), the field is cubic, and the entire \(K\)-Prym is simple with endomorphism algebra that field. Its dimension is respectively \(15,21,\) or \(27\). None of these necessary conditions constructs such a pencil.

## 4. The residue-matrix obstruction in §9

### Constant action

For 36 transverse basepoints choose \(b\) smooth. On its K3 double plane the level pencil has local base ideal \((a,w^2)\). There are two successive simple basepoint blowups at each of the 36 points. The adjunction calculation
\[
K_W+F=\pi^*(K_{Y_\infty}+6h)
\]
is valid because each base multiplicity is one. Its anti-global sections identify with \(S_6\); adjunction and \(q(W)=0\) identify the anti-canonical sections on the finite smooth fiber with \(S_6/\langle F_r\rangle\).

A generic Prym correspondence can be sandwiched between the two anti-projectors. For each component dominant over both curves its resolved closure has proper generically finite projections to \(W\) over the same base. Pullback and dualizing trace of top forms, with the common twist \(f^*\mathcal O(1)\), preserve global regular sections. Restriction to the generic fiber gives exactly the generic canonical-form action. Components not dominant over both curves act trivially there. Uniqueness follows because a global section vanishing generically on the base vanishes identically. This proves the constant algebra action on \(S_6\), including compatibility with multiplication and the identity.

Preservation of the line \(\langle F_r\rangle\) generically implies preservation of every line of the pencil, by polynomial identity. Its action on the two-dimensional pencil span is scalar. The three real embeddings of the cubic field have holomorphic multiplicities \(9,9,9\) on the Prym, since its first cohomology has dimension 54 and the field is totally real. Adding the one-dimensional kernel of restriction yields the claimed ranks \(10,9,9\).

### The infinitesimal pairing

The branch divisor on each finite smooth level curve consists of the 36 fixed marks \(D\), with \(N_{C/\mathbf P^2}\simeq\mathcal O_C(D)\). The pointed Kodaira–Spencer class is the normal connecting image of the section \(b\) after twisting by \(-D\). This is a nonzero constant section of \(N(-D)\). The Euler sequence and surjectivity of
\[
H^0(\mathcal O_C(8))^3\longrightarrow H^0(\mathcal O_C(9))
\]
give \(H^0(T_{\mathbf P^2}|_C(-6))=0\), so the connecting image is nonzero.

The anti-canonical forms identify with \(H^0(K_C\otimes\mathcal O_C(3))\). Their product, after descent, lies in \(H^0(K_C^2(D))\), and the pointed Kodaira–Spencer functional is the infinitesimal Prym pairing. Equivalently this follows from the ramified Prym codifferential, with the branch points included in the deformation.

Under adjunction the sections \(A(X_i\,dX_j-X_j\,dX_i)\), for \(A\in S_7\), map to \(\pm A\partial_kF_r\). The functional therefore kills \((J_r)_{12}\). It is nonzero on \(S_{12}\), since restriction to the curve is surjective. The three quintic partial derivatives are a regular sequence for a smooth sextic; their quotient has socle degree 12 and perfect middle pairing. Consequently
\[
B_r(P,Q)=L_r(PQ),\qquad
\operatorname{rad}B_r=(J_r)_6,\qquad
\operatorname{rk} B_r=19.
\]

The Rosati involution is the identity on this totally real field. Its flat, selfadjoint action commutes with the infinitesimal variation, giving \(A^\mathsf{t}B_r=B_rA\). At the smooth direction \(r=\infty\) the original branch-mark construction is not literal, since \(b|_{b=0}=0\); the same matrix identity holds there by continuation of the algebraic residue line through the smooth sextic locus.

The dimension-less-than-three rejection test is therefore valid over \(\mathbf C\). Finding a larger solution space is not a construction of a rational field action or a Hodge correspondence.

### Uniform finite bound

There is an exact bound for checking all the linear matrix identities, not merely a one-sided finite rejection test. **Any 73 distinct smooth parameters suffice.**

Every member is reduced under the 36-transverse-basepoint hypothesis. Hence its three partial derivatives have no common factor, even at a singular member. The first Koszul map
\[
S_2^3\otimes\mathcal O(-2)\longrightarrow
S_7^3\otimes\mathcal O(-1)
\]
is consequently fiberwise injective on the parameter \(\mathbf P^1\): a degree-two vector with zero cross product against the gradient would be a rational multiple of the primitive degree-five gradient and must be zero. Its cokernel is a rank-90 bundle \(Q\) with \(\det Q=\mathcal O(-72)\). Jacobian multiplication induces \(Q\to S_{12}\otimes\mathcal O\). Its 90th exterior power supplies, up to a fixed determinant scalar, a polynomial representative
\[
L\in S_{12}^*\otimes H^0(\mathbf P^1,\mathcal O(72))
\]
nonzero at every smooth member and spanning the desired functional there. Thus every entry of \(A^\mathsf{t}B_r-B_rA\) is homogeneous of degree at most 72 in the parameter. Vanishing at 73 distinct smooth parameters forces the identity everywhere. This proves completeness of finite sampling for these linear equations, not sufficiency for RM.

### Additional linear obstruction from the K3 residues

One can also require the strictly more specific invariant subspaces
\[
A(\mathfrak{sl}_3 F_r)\subseteq\mathfrak{sl}_3 F_r
\]
for all smooth \(r\), where \(D F_r\) denotes infinitesimal linear coordinate change. These are linear constraints in \(A\), with a direct proof using the assumed Prym correspondence.

On the smooth double plane \(u^2=F_t\) put
\[
\eta_P=P\Omega/u^3,\qquad P\in S_6,
\]
where \(\Omega\) is the standard projective homogeneous volume form. These meromorphic forms define anti-cohomology classes: deleting the ramification curve does not alter anti-\(H^2\), by localization and the pointwise deck action there.

On \(Y_\infty\), writing \(w^2=b\), trivializing the twist of the global sections by the denominator \(b\) represents them by \(P\Omega/w^3\). After the common change \(u=\sqrt{t-r}\,w\), this becomes \((t-r)^{-3/2}P\Omega/w^3\). The scalar is common to the two projections of each level correspondence. Thus its trace action on these forms intertwines the constant \(S_6\) action with the §4 action on the K3 anti-cohomology. This can first be checked on the common open over which the projections are finite étale; deleting the remaining divisors loses no part of \(T\) at very general Picard number one.

Differentiating the holomorphic form of \(u^2=F_t+zP\) at \(z=0\) yields \(-\eta_P/2\). The resulting map \(S_6\to F^1H^2(S_t)^-\) induces the infinitesimal period isomorphism
\[
S_6/(\mathfrak{gl}_3 F_t)\ \simeq\ H^{1,1}(S_t)^- .
\]
For instance this follows from the logarithmic tangent sequence of the branch curve, the identity \((\pi_*T_{S_t})^+=T_{\mathbf P^2}(-\log C_t)\), and contraction with the holomorphic two-form. Infinitesimal coordinate changes give
\[
[\eta_{D F_t}]=2\operatorname{tr}(D)\,[\Omega/u].
\]
Indeed the change by \(\exp(zD)\) multiplies the transported holomorphic form by \(\exp(-z\operatorname{tr}D)\). Hence the exact kernel of the full \(S_6\to F^1\) map is \(\mathfrak{sl}_3F_t\), of dimension eight.

It follows that the three projectors must have ranks \(4,2,2\) on this kernel, respectively, and ranks \(5,2,2\) on \((J_t)_6\), with the first index the embedding acting on the holomorphic two-form. Their induced ranks on \(H^{1,1}(S_t)^-\) are \(5,7,7\). This also identifies the distinguished embedding in the constant-action argument.

These inclusions extend from very general to every smooth parameter. With a fixed basis of \(\mathfrak{sl}_3\), the inclusion is tested by the nine-column minors obtained by adjoining \(A(D_jF_r)\) to the eight generators of \(\mathfrak{sl}_3F_r\). They are linear in \(A\) and of parameter degree at most nine. Ten distinct smooth values suffice for these additional inclusions.

## 5. Sources checked and limits

I checked the actual statements of the following references used for the less elementary local and infinitesimal steps:

- [Kerr–Laza, §5, equations (5.1)–(5.2)](https://arxiv.org/html/1901.01896v2#S5), for the Milnor sequence and local invariant cycles.
- [Maxim, §2, Proposition 2.3, Theorem 2.8 and Corollary 2.17](https://people.math.wisc.edu/~lmaxim/vanishing.pdf), for isolated Milnor cohomology, A’Campo’s trace theorem without an isolated-critical-point requirement, and monodromy-compatible Thom–Sebastiani.
- [Gusein-Zade–Siersma, Theorem 1](https://arxiv.org/html/math/0503450v1#S2), for localization of the monodromy zeta function of a family of sections; its linear coefficient gives the Lefschetz-number calculation.
- [Frediani–Naranjo–Spelta, §1.1](https://arxiv.org/pdf/2007.02068), for the ramified Prym codifferential as multiplication into \(H^0(K_C^2(D))\).

No argument above proves the existence of a Picard-one cubic RM pencil, nor algebraicity outside the assumed Prym transfer. The kernel and residue conclusions rely essentially on the specified base geometry and Picard-one condition; they do not automatically extend to arbitrary pencils with nontransverse or infinitely near base configurations.

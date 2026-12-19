# Referee report: linear double pencils, §§1–4 and 6


## Verdict

The principal results survive scrutiny. In particular, the **original relative product is birational to the indicated conic**, the fixed-class argument works, and the Prym endomorphism algebra over \(\mathbf C(r)\) really does admit the claimed field quotient. The higher-parameter argument is valid under its geometric integrality and rational connectedness hypotheses.

Two qualifications are necessary:

1. The cylinder gives the prescribed **transcendental component**, not necessarily the full prescribed cohomology class without a boundary correction. There is an explicit counterexample to the stronger reading (§3 below).
2. In the disconnected case, “modulo the two pullback factors” must mean **componentwise** pullbacks after splitting the components, followed by descent. Ordinary global pullbacks are insufficient.

There are also useful simplifications and strengthenings:

- An elementary split-blowup description gives the cylinder isomorphism already on rational Chow groups.
- The kernel of the Prym algebra map for Picard-one smooth sextic pencils can be computed directly by localization in the original parameter. This gives an independent proof of the zero-kernel assertion without the transversality hypothesis of §7, and describes the irregular factors when they exist.
- The higher-parameter Fano criterion can be proved on the full bidouble cover, after choosing the correct scalar normalization.
- The pluricanonical obstruction for degree at least two holds for the **generic self-product** too, despite the failure of SNC at a simultaneous node.

All varieties and cohomology below are over \(\mathbf C\), with rational coefficients unless indicated.

## 1. Invariant cycles, support, and the relative diagonal

### 1.1 The Hodge lift is legitimate

For \(f:Z\to U\) smooth projective, \(U\) smooth connected, and \(W\) a smooth projective compactification of \(Z\), the global invariant cycle theorem gives
\[
\operatorname{im}\bigl(H^4(W)\to H^4(Z_t)\bigr)
=H^4(Z_t)^{\pi_1(U,t)}.
\]

One can also see the precise compactification statement by combining the degeneration of the Leray spectral sequence for \(f\) with strictness of the restriction \(H^4(Z)\to H^4(Z_t)\). The target is pure of weight four, and
\[
W_4H^4(Z)=\operatorname{im}\bigl(H^4(W)\to H^4(Z)\bigr).
\]
Thus no assumption concerning the Hodge conjecture for \(W\) is implicit in obtaining the lift.

The restriction map between the two projective varieties is a morphism of polarizable pure Hodge structures. Splitting its kernel supplies a rational Hodge preimage of a rational \((2,2)\) class. The same preimage restricts to the parallel continuation on every smooth fiber. Equivariant compactification and averaging are legitimate in characteristic zero.

See [Deligne, Théorie de Hodge II, §4.1](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf), and the explicit formulations and proofs in [Arapura, Theorems 2.1–2.2](https://www.math.wustl.edu/~matkerr/VSSArapura.pdf#page=3) and [Chang, Corollaries 2, 4 and Theorem 3](https://www.math.columbia.edu/~kyc2130/Hodge_theory_for_smooth_varieties_II.pdf#page=4).

### 1.2 The support lemma is correct

A short proof avoids any ambiguity about singular supports. Given a class on smooth projective \(W\) vanishing outside a proper closed set, resolve the pair, isomorphically over the complement, obtaining
\[
\pi:\widetilde W\to W,\qquad D=\bigcup D_i
\]
with SNC boundary. The weight spectral sequence gives
\[
\ker\bigl(H^4(\widetilde W)\to H^4(\widetilde W-D)\bigr)
=
\operatorname{im}\left(\bigoplus_i H^2(D_i)(-1)
\xrightarrow{\sum i_*} H^4(\widetilde W)\right).
\]
Indeed, the displayed Gysin maps are the incoming \(d_1\) at the weight-four edge; higher differentials vanish by purity. Split the map on pure Hodge structures and apply Lefschetz \((1,1)\) on the \(D_i\). Push down using \(\pi_*\pi^*=1\).

This proves the claimed support lemma, including the case where the original support has components of higher codimension.

### 1.3 The rationally connected fiber argument is sound

For \(p:W\to B\) as in §1, let \(M\subset B\times W\) denote a rational degree-one multisection (a rational linear combination suffices). With correspondences acting from the first factor to the second,
\[
\Delta_W-M\circ\Gamma_p
\]
restricts to zero in \(\mathrm{CH}_0(W_{\mathbf C(W)})_{\mathbf Q}\). The geometric equality of the two points/cycles on the fiber descends by finite descent and trace. Localization then gives support on \(D\times W\) for a proper \(D\subset W\).

Transposing is essential: the surviving factor is
\[
{}^t\Gamma_p\circ{}^tM,
\]
which acts through \(p^*\), and the error acts with support in the target \(D\). This gives exactly the claimed formula for Hodge classes. The reverse HC implication follows by applying the multisection to \(p^*\alpha\).

The argument does not require all special fibers to be rationally connected.

### 1.4 A shorter character version

For future use, there is an economical alternative to the graph-transfer argument in §6.

Suppose a finite group \(G\) acts over \(B\), and \(e_\chi\) is a self-transpose rational character projector. If the geometric generic fiber has
\[
e_\chi\,\mathrm{CH}_0=0,
\]
then \(e_\chi\) itself is supported, modulo rational equivalence, on \(D\times W\). Transposing and applying the support lemma proves algebraicity of all degree-four Hodge classes in its image.

In particular write \(\sigma,\tau\) for the two decks and \(h=\sigma\tau\). If the diagonal quotient of the geometric generic fiber has rationally trivial degree-zero \(\mathrm{CH}_0\), then, for the generic point \(\xi\), its image and that of \(\sigma\xi\) are rationally equivalent on the quotient. Pull back by the transpose of the quotient graph, evaluated at these points in the finite étale open. This gives
\[
[\xi]+[h\xi]-[\sigma\xi]-[\tau\xi]=0.
\]
This is \(4e_{--}[\xi]=0\). Trace and localization finish the proof. The base need not itself satisfy HC for this character statement.

## 2. Original product and a split-blowup proof of the cylinder

### 2.1 The actual conic

Put \(r=-a/b,\ s=-c/d\). The equations are
\[
u^2=b(t-r),\qquad v^2=d(t-s).
\]
Eliminating \(t\), rather than either square root, gives
\[
du^2-bv^2=(ad-bc)w^2.
\]
Conversely on \(w\ne0\) recover \(t=r+u^2/(bw^2)\). The determinant, up to the harmless scalar convention, is \(bd(ad-bc)\), nonzero in \(\mathbf C(X\times Y)\) by independence of \(x,y\) and nonconstancy of \(r,s\).

Thus the full relative product has a geometrically rational generic fiber over \(X\times Y\); there is no need to find a rational point of this conic. The quotient model has a genuinely different singularity along the coinciding roots.

On the open specified in §3,
\[
t=[brw^2+u^2:bw^2]
\]
defines a morphism to \(\mathbf P^1\): \(w=u=0\) is impossible there. The reduced divisor at infinity is the étale double cover of the base given by \(\lambda^2=d/b\); the scheme fiber at infinity has multiplicity two. At finite parameters the chart is a product of smooth open surfaces, since \(r,s\) are submersions.

### 2.2 Split the conic by a base double cover, not by a parameter change

Write \(B^\circ\) for the open base and let
\[
B'=\{(x,y,\lambda):\lambda^2=d(y)/b(x)\}\longrightarrow B^\circ.
\]
This finite étale cover may be disconnected. Its restriction to \(D=\{r=s\}\) is precisely \(\widetilde D\).

On \(Q'=Q^\circ\times_{B^\circ}B'\), set
\[
X_1=u-v/\lambda,\qquad Y_1=u+v/\lambda,\qquad H=b(s-r).
\]
The equation becomes \(X_1Y_1=Hw^2\). There is an explicit isomorphism
\[
Q'\simeq
\operatorname{Bl}_{\{p=0,H=0\}}\bigl(B'\times\mathbf P^1_{[p:q]}\bigr).
\]
The rational map from the latter product to the conic is
\[
[p:q]\longmapsto[p^2:Hq^2:pq].
\]
Its base ideal at \(p=0\) is \((p,H)\). The two blowup charts are exactly \(X_1Y_1=H\) in \(w=1\), and \(X_1=Hw^2\) in \(Y_1=1\); the remaining chart is unchanged.

The exceptional component \(E\) is \(X_1=0\), i.e. \(v=\lambda u\), and the other component \(F\) is \(Y_1=0\). Each is a \(\mathbf P^1\)-bundle over \(\widetilde D\), meeting the other in a section.

### 2.3 The inverse holds already on Chow groups

Let \(E_*(\gamma)\) abbreviate the pushforward of the pullback of \(\gamma\) to \(E\), and similarly for \(F\). The codimension-two blowup formula and projective bundle formula give
\[
\mathrm{CH}^k(Q')_{\mathbf Q}
=
\mathrm{CH}^k(B')_{\mathbf Q}
\oplus
\xi\,\mathrm{CH}^{k-1}(B')_{\mathbf Q}
\oplus
E_*\mathrm{CH}^{k-1}(\widetilde D)_{\mathbf Q},
\]
with \(\xi\) the relative conic hyperplane class. Indeed \(\xi=2L-E\), where \(L\) is the pulled-back hyperplane class of the original \(\mathbf P^1\); rationally one may replace \(L\) by \(\xi\) in the additive decomposition. The same holds in ordinary rational cohomology with the appropriate twists.

The first two summands are deck-trivial. Either individual deck exchanges \(E,F\), with the simultaneous deck preserving both. Thus the anti-anti part is generated by
\[
E_*(\gamma)-F_*(\gamma).
\]
The normal line of \(E\) has degree \(-1\) on its ruling, and \(F\) meets that ruling once transversely. Consequently restriction to \(E\) and integration along it sends the difference to \(-2\gamma\).

The covering involution of \(B'/B^\circ\) exchanges \(E,F\) and acts by \(\iota\) on \(\widetilde D\). Taking its invariants, which is legitimate by finite étale trace, gives the stronger identities
\[
\boxed{
\mathrm{CH}^{k-1}(\widetilde D)_{\mathbf Q}^{-}
\xrightarrow[\sim]{\,j_*\rho^*\,}
\mathrm{CH}^k(Q^\circ)_{\mathbf Q}^{--},
\qquad
(j_*\rho^*)^{-1}=-\tfrac12\rho_*j^*.
}
\]
Likewise
\[
H^{m-2}(\widetilde D,\mathbf Q)^-(-1)
\simeq H^m(Q^\circ,\mathbf Q)^{--}.
\]

This proves both the coefficient and the sign in §3 without doing excess intersection on a self-crossing normalization map. The blowup formula is the usual one of Fulton, *Intersection Theory*, Proposition 6.7; see also [the displayed formulas, Propositions 3.1–3.2 here](https://warwick.ac.uk/fac/sci/maths/people/staff/vangarrel/prelogchowcubicthreefolds2.pdf#page=5).

For a projective Hodge lift \(\alpha\), compactify \(\widetilde D\) smoothly, start with \(\overline{\widetilde D}\times\mathbf P^1\), and resolve the rational map to the chosen compactification of \(Q^\circ\), leaving \(\widetilde D\times\mathbf P^1\) unchanged. Then \(-\frac12\bar\rho_*\bar j^*\alpha\) is a Hodge divisor class on the smooth projective \(\overline{\widetilde D}\). Lefschetz \((1,1)\) and anti-averaging supply the required open divisor.

There is also a useful affine version. If \(\Omega=Q^\circ-\{w=0\}\), localization and the same inverse give
\[
\mathrm{CH}^2(\Omega)_{\mathbf Q}^{--}
\simeq
\frac{\mathrm{CH}^1(\widetilde D)_{\mathbf Q}^{-}}
{\operatorname{im}(\mathrm{CH}^1(B')_{\mathbf Q}^{-}
\longrightarrow\mathrm{CH}^1(\widetilde D)_{\mathbf Q}^{-})}.
\]
Indeed the infinity section meets each chosen line once. This records explicitly the contribution discarded at infinity.

## 3. Restriction to the surfaces: a necessary qualification

The stated argument for the \(T\otimes T\) projection is correct. For a smooth projective surface \(S\) and dense smooth open \(S^\circ\), the kernel of \(H^2(S)\to H^2(S^\circ)\) is spanned by the removed divisor classes. This follows by the degree-two version of the support argument. Künneth therefore proves injectivity on
\[
T(S)\otimes T(R)\longrightarrow H^2(S^\circ)\otimes H^2(R^\circ).
\]
The common charts must be product charts on the individual fibers, as the report correctly stipulates.

**Finding — Do not identify an arbitrary cylinder closure with the full cohomological lift.** At line 67 the continuation assertion is true for the projected transcendental component. It is false for the whole cohomological class if no further boundary correction is included.

Here is an explicit example even with smooth general K3 double planes. Take
\[
F_t=L H_5+tG_3^2
\]
for general homogeneous forms of degrees \(1,5,3\). The pencil has smooth general member by Bertini and the simple basepoint calculation. Work where \(H_5,G_3\ne0\), trivialize the square-root coordinate by \(G_3\), and remove critical points of
\[
r=-LH_5/G_3^2.
\]
Then \(b=1\), \(\widetilde D=D_+\sqcup D_-\), and the divisor
\[
\Delta=(\operatorname{div}_D r,-\operatorname{div}_D r)
\]
is anti and principal on the open normalization; it represents \(\delta=0\). Its support on each sheet is \(L^\circ\times L^\circ\).

On the compact double plane the two lifts of \(L\) are smooth rational curves \(E_\pm\) given by the square-root coordinate \(\pm\sqrt t\,G_3\). They have self-intersection \(-2\) and meet in three points. The prescribed cylinder closure gives the nonzero cohomology class
\[
([E_+]-[E_-])\boxtimes([E_+]-[E_-]),
\qquad
([E_+]-[E_-])^2=-10.
\]
Its transcendental component is zero, as required.

**Repair.** Say explicitly that arbitrary choices of the anti-divisor and closure agree on the \(T\otimes T\) part. To realize the complete invariant cohomology section, subtract the closure from the original compact Hodge lift; their difference vanishes on the common open and hence is algebraic by §1. Add that boundary correction before restricting. The corrected relative cycle gives the full section on the good locus. In particular this issue does not invalidate HC or the Prym-action theorem.

## 4. The generic Prym algebra

### 4.1 Correct interpretation over \(K=\mathbf C(r)\)

Let \(\widehat C_i\) be the smooth complete generic square-root covers, retaining their entire finite collection of geometric components. Their connected Picard varieties, and the images of the anti-projectors up to isogeny, are defined over \(K\). No geometric connectedness assumption is needed.

After a finite Galois extension \(L/K\), split the components and choose points on each. For every pair of geometric connected components \(A,B\) the normalized divisor-correspondence theorem gives
\[
\frac{\operatorname{Pic}(A\times B)_{\mathbf Q}}
{p_A^*\operatorname{Pic}(A)_{\mathbf Q}
+p_B^*\operatorname{Pic}(B)_{\mathbf Q}}
\simeq\operatorname{Hom}^0_L(J_A,J_B).
\]
The normalization is obtained by subtracting the two restrictions at the selected points and applying the universal property of the Jacobian. See [Milne, *Abelian Varieties*, III, Proposition 6.1 and Corollary 6.3](https://www.jmilne.org/math/CourseNotes/AVc.pdf#page=110).

Apply this componentwise, then the two anti-projectors, and then Galois averaging. Finite trace divided by \([L:K]\) descends the representing rational cycles. The result is
\[
\operatorname{Hom}^0_K(P_1,P_2),
\]
not a Hom space over \(\bar K\).

**Finding — Specify componentwise pullbacks in lines 71–75.** If both covers are split, \(\widehat C_i=C_i^+\sqcup C_i^-\), a divisor pulled from one curve with coefficients on the four components having signs \(\epsilon_1\epsilon_2\) survives both anti-projectors and has zero Jacobian Hom. It is not an ordinary global pullback from either \(\widehat C_i\): such pullbacks are killed by the other anti-projector. Thus the literal quotient by the two global pullback groups is too large. The componentwise interpretation fixes this. It also handles the divisors introduced by completing the open curves.

The generic quotient by simultaneous sign has the asserted function field, by \(\lambda=\sqrt d/\sqrt b\); this can be checked on the finite étale charts, where pullback and pushforward divided by two are mutually inverse on invariant rational cycles. Possible singularities of a completed quotient do not enter the construction.

### 4.2 Well-defined action and composition

A generic representative can be averaged so that it is anti under each involution as an actual rational cycle. It is therefore invariant under simultaneous sign. The simultaneous twist by \(\sqrt{t-r}\) descends this cycle to the two actual generic curve fibers on the surfaces.

Resolve the level maps of the two surfaces to \(\mathbf P^1_r\). Spread the divisor to the fiber product over an appropriate good \(r\)-open, close it in the projective surface product, and use pushforward on \(H^2\).

Changing representatives by componentwise pullbacks changes the closure by a cycle with proper projection in one surface coordinate. Vertical errors project into products of curves. Both have zero \(T\)-to-\(T\) action. Rational equivalences spread after shrinking and create only such vertical errors.

For composition, work in the triple product of surfaces over the common good \(r\)-open. The two equal-level equations \(r_1=r_2\) and \(r_2=r_3\) are transverse regular equations there. The refined product of the two relative divisors, followed by proper projection, restricts on the generic curve fiber to composition of divisor correspondences. The omitted fibers supply only the already described errors. This proves multiplicativity; it is important to compose in the smooth relative product before taking the generic curve restriction, rather than treating a codimension-two ambient class as a codimension-one generic class by ordinary pullback.

The identity is the anti-projector, represented by the half-difference of diagonal and deck graph. When \(p_g(X)=0\) the invariant surface cohomology has no transcendental weight-two summand, so that projector acts identically on \(T(S_t)\).

### 4.3 The field factor

For \(p_g(S_t)=1,\ p_g(X)=0\), the centralization argument supplies the invariant Hodge classes on the generic transcendental subsystem. The conic construction above supplies the inverse image of each of these classes in the generic Prym algebra. Thus the resulting map is a unital surjection
\[
\operatorname{End}^0_K(P)\twoheadrightarrow
E=\operatorname{End}_{\mathrm{Hdg}}(T(S_t))
\]
at a very general parameter. The claim uses only the self-product part of §5.

By Poincaré reducibility over \(K\), the source is a product of simple matrix algebras over division algebras. A unital field quotient selects one whole simple factor, which must be a matrix algebra of size one and equal to that field. In particular there is a multiplicity-one \(K\)-simple constituent having \(K\)-endomorphism algebra \(E\).

For the divisibility assertion one need not invoke Rosati. Spread the constituent and the action of the number field over a good complex open of the \(r\)-line, and evaluate at a complex fiber. Its rational first homology is a vector space over \(E\). If \(E\) is totally real, the complex structure preserves each real eigenspace of \(E\otimes\mathbf R\). Each has even real dimension; since the dimensions at all embeddings are equal, \([E:\mathbf Q]\) divides the abelian dimension.

This argument does not identify \(K\)-endomorphisms with geometric endomorphisms.

## 5. Stronger kernel theorem by localization in \(t\)

This is an independent simplification of the Prym argument and may be useful in the Picard-one investigation.

**Claim.** Let \(A+tB\) be any nonconstant plane sextic pencil with smooth general sextic and very general double plane of Picard rank one. For \(a\in\mathbf P^1\) let \(Y_a\) be a smooth projective model of the double plane of \(A+aB\), using \(B\) at infinity and the disjoint models if split. Put \(q_a=h^{1,0}(Y_a)\).

With the notation of §4, one has, up to the standard choice of opposite algebra,
\[
\boxed{
\operatorname{End}^0_K(P)
\simeq E\times
\prod_{a:q_a>0}\operatorname{End}^0_{\mathbf C}(\operatorname{Pic}^0Y_a).
}
\]
On the level of isogeny classes,
\[
P\sim_K P_{\mathrm{ess}}\times
\prod_{a:q_a>0}(\operatorname{Pic}^0Y_a)^{\chi_a},
\]
where \(\chi_a\) is the quadratic character of \(\sqrt{a-r}\) for finite \(a\), \(\chi_\infty=1\), \(P_{\mathrm{ess}}\) is \(K\)-simple, and \(\operatorname{End}^0_K(P_{\mathrm{ess}})=E\). In particular,
\[
\dim P_{\mathrm{ess}}=\dim P-\sum_a q_a.
\]

The zero-kernel consequence needs only the first half of the following proof.

### 5.1 Every kernel class comes from the exceptional parameter fibers

Take a Prym endomorphism in the kernel and represent it by an open anti-divisor \(\Delta\) as above. Write
\[
\alpha=j_*\rho^*[\Delta]\in H^4(Q^\circ)^{--}.
\]
Choose an affine smooth parameter open \(U\subset\mathbf A^1_t\). Close the cylinder in the ordinary relative product \(Z_U\) of the smooth K3 double planes.

At a very general \(t\), \(H^2(S_t)^-=T(S_t)\), since the invariant part is the pullback of \(H^2(\mathbf P^2)\) and \(\rho=1\). Also \(H^1(S_t)=H^3(S_t)=0\). Thus the entire degree-four anti-anti class on the fiber is zero, not merely a projection of it.

As \(U\) is a punctured sphere, it has cohomological dimension one for local systems. The Leray spectral sequence of \(Z_U\to U\) has \(R^3=0\), so
\[
H^4(Z_U)\longrightarrow H^4(Z_t)
\]
is injective. Hence \(\alpha\) vanishes on \(Q^\circ_U\).

The complement consists of disjoint smooth divisors \(T_a\): at finite \(a\) these are the products of the smooth double-plane charts of \(Y_a\), and at infinity the reduced divisor is \(B'\), the simultaneous-sign quotient of the two charts of \(Y_\infty\). Localization gives a lift of \(\alpha\) in
\[
\bigoplus_{a\notin U} H^2(T_a)(-1).
\]
Strictness supplies a lift of weight four. The bottom weights of the \(H^2(T_a)\) come from the projective models \(Y_a\times Y_a\), using finite étale pullback and averaging at infinity. Splitting on pure structures supplies rational Hodge divisor lifts. Apply both anti-projectors.

### 5.2 What the inverse does to those supports

For a general complex level \(r_0\), pull back from \(\widetilde D_{r_0}\) to the product of the two open completed level covers. At a finite \(a\ne r_0\), the chosen line meets \(t=a\) in the two sections
\[
(u,v)=\bigl(\sqrt{a-r_0}\sqrt b,\sqrt{a-r_0}\sqrt d\bigr)
\quad\text{and its simultaneous negative}.
\]
Consequently \(\rho_*j^* i_{a*}\) on an anti-anti class is twice the restriction of that class from \(Y_a\times Y_a\) to the two level curves, after choosing the indicated twist. At infinity the reduced divisor meets the line once and gives the analogous restriction with coefficient one.

All single-factor degree-two classes have zero mixed \(H^1\otimes H^1\) restriction. Removing points from a smooth complete curve is injective on \(H^1\); thus this calculation detects the whole mixed Jacobian correspondence, not just a quotient of its mixed cohomology. Vanishing of the resulting Hom on general complex levels implies vanishing over \(K\), by spreading the homomorphism of abelian varieties and faithfulness of its action on first homology.

It follows at once that if **every \(q_a=0\)**, the Prym map is injective. No basepoint-resolution calculation or supposition about local monodromy ranks was needed.

More generally its kernel is exactly the sum of the mixed correspondence spaces supplied by the \(Y_a\times Y_a\). The reverse inclusion follows by taking a divisor on \(T_a\), pushing it to \(Q^\circ\), and applying the cylinder inverse: its pushed class vanishes over all other smooth parameters. The scalar \(-1\) at finite \(a\) and \(-1/2\) at infinity does not affect the resulting vector spaces.

### 5.3 Identification of the irregular factors

Write \(V=H^1(\widehat C_r)^-\) on the good \(r\)-open. Resolving \(r\) on \(Y_a\), the anti variation is \(V\otimes\chi_a\). Global invariant cycles identify the restriction of \(H^1(Y_a)\) with the \(\chi_a\)-isotypic subspace \(U_a\) of \(V\). All of \(H^1(Y_a)\) is anti since the downstairs model is rational.

For completeness the restriction is injective here. The Stein curve of \(Y_a\to\mathbf P^1_r\) has degree at most two over \(\mathbf P^1\), since the general downstairs level is geometrically integral. If its degree is two, its quadratic extension is given by some \(h(r)\), and the double-plane function \(A+aB\) (or \(B\) at infinity) has that same square class in \(\mathbf C(\mathbf P^2)\). At any branch parameter \(c\ne a\) of \(h\), the fiber of the original plane pencil at \(c\) must be entirely even as a divisor: it has no common component with the member at \(a\). At most one pencil member can be entirely even, since a span of two squares has reducible general member. Therefore this quadratic Stein curve is branched at at most two points, and has genus zero. Split models give rational components.

The kernel of restriction of \(H^1\) to a general fiber comes from the Stein curve. Equivalently a holomorphic one-form restricting to zero descends over the smooth connected-fiber open; a pole downstairs cannot pull back to a regular form, even at a multiple fiber, since the local order for a pole of order \(m\ge1\) and multiplicity \(e\) is \(e-1-em<0\). Thus it descends regularly to the genus-zero Stein curve and is zero.

The spaces \(U_a\) are pairwise orthogonal for different characters, and each is nondegenerate for the curve polarization. The mixed divisor classes on \(Y_a\times Y_a\) give precisely \(\operatorname{End}_{\mathrm{Hdg}}(U_a)\), extended by zero on the orthogonal complement: Lefschetz \((1,1)\) gives all such classes. By weight-one Hodge theory this is the endomorphism algebra of the corresponding complex Picard variety up to the usual convention.

Algebraically the inclusion of each factor comes from restriction of line bundles
\[
\operatorname{Pic}^0(Y_a)\longrightarrow \operatorname{Pic}^0(\text{generic level on }Y_a),
\]
then untwisting by \(\chi_a\). Its kernel is finite by the injectivity just proved. The distinct characters have no intertwiners, and every \(K\)-endomorphism preserves these full isotypic spaces and their common orthogonal complement (apply the same observation to its adjoint). This gives the displayed algebra and isogeny decompositions by semisimplicity and the already proved field quotient.

**Consequence for the target problem.** For totally real \(E\) of degree \(e\), the unconditional numerical obstruction in this smooth-general-sextic rank-one situation is
\[
e\mid\left(\dim P-\sum_{a\in\mathbf P^1}q_a\right).
\]
The irregularities are those of the resolved double planes, including the member at infinity. Omitting a nonzero irregularity would give a potentially incorrect dimension test. This recovers the simpler full-Prym divisibility condition when they all vanish.

## 6. Extensions

### 6.1 Moving models and quadratic parameter covers

The moving-coordinate claim is correct when birational equivalences are actually given over the indicated function field and spread to a suitable open. On transcendental cohomology a simultaneous scalar twist cancels between the two anti factors. Birational changes of smooth surface models do not alter \(T\). One should not assert canonical identification of all exceptional cohomology for arbitrary resolutions of twisted models.

A nonconstant dominant base change preserves the pointwise very-general conclusion by pulling back the countable union of exceptional proper loci. For arbitrary maps into higher-dimensional parameter spaces one must require that the image not be contained in a jumping locus; the one-variable statement in the report is fine.

There is a useful exact description of the two-branch-point case. Inside an algebraic closure of \(\mathbf C(X\times Y)\),
\[
\overline{\mathbf C(X)}\cap\overline{\mathbf C(Y)}=\mathbf C.
\]
Otherwise a common transcendental element algebraic over each factor would contradict the transcendence degree of the product. Thus no nonconstant odd parameter root of \(F(t,x)\) can cancel one of \(G(t,y)\). If both factors have genuinely moving reduced branch and \(FG\) has exactly two geometric odd roots, each has exactly one nonconstant root. Being a Galois-stable singleton, that root belongs to \(\mathbf C(X)\), respectively \(\mathbf C(Y)\). Removing squares gives
\[
F=b(x)(t-r(x))h_1(t),\qquad
G=d(y)(t-s(y))h_2(t).
\]
Equality of the fixed odd supports says \(h_1/h_2\) is a square in \(\mathbf C(t)\), including the parity at infinity. Hence this case is **exactly** the linear situation up to a simultaneous scalar twist.

The distinction between the whole product and the quotient matters: multiply both linear equations by \((t-c)(t-d)\) with distinct fixed \(c,d\). The quotient square class is unchanged. The geometric full bidouble parameter curve is branched at \(r,s,c,d,\infty\), with inertia of order two at each, and has genus two by Riemann–Hurwitz, not genus zero.

### 6.2 Higher-dimensional parameters

For the diagonal quotient argument it is sufficient that the geometric generic parameter double cover have a smooth rationally connected model. A hypothesis at general complex pairs \(x,y\) gives this after spreading a smooth projective model and using openness of rational connectedness. Geometric integrality must be retained. The argument of §1.4 transfers the anti-anti conclusion without requiring that the total quotient be smooth.

For \(A=\mathbf P^m\), two nonempty smooth transverse evaluation divisors of positive degrees \(d_1,d_2\) with even sum have reduced union of degree \(d_1+d_2\). The normal double cover has only transverse \(A_1\) singularities at the crossings; its anticanonical class is the pullback of
\[
\mathcal O_{\mathbf P^m}\bigl(m+1-(d_1+d_2)/2\bigr).
\]
Thus the bound \(d_1+d_2\le2m\) is valid. The applicability to a resolution follows from [Hacon–McKernan, Theorem 1.2 and Corollary 1.8](https://arxiv.org/pdf/math/0504330#page=2): the resolution of a klt Fano variety is rationally chain connected by their theorem, hence rationally connected in the smooth projective case.

### 6.3 Stronger full-product Fano proof

There is a direct variant avoiding the diagonal quotient altogether. Choose a general hyperplane \(L=0\) in parameter space transverse to the two geometric generic evaluation divisors \(D_1,D_2\) and their intersection. Use the normalized affine equations
\[
u^2=F/L^{d_1},\qquad v^2=G/L^{d_2}.
\]
For a self-system this normalization differs from another scalar normalization only by a common twist.

The full bidouble parameter cover is geometrically integral: the orders at the separate evaluation divisors prove independence of the two square classes. Its reduced branch support is
\[
D_1+D_2+\epsilon(L=0),\qquad
\epsilon=
\begin{cases}
0&d_1,d_2\text{ both even},\\
1&\text{otherwise}.
\end{cases}
\]
Étale locally at an SNC crossing it is the quotient of the smooth cover adjoining independent square roots of the branch coordinates by a subgroup of the sign group. It consequently has quotient singularities, hence is klt. The tame ramification formula gives
\[
-K=\pi^*\mathcal O_{\mathbf P^m}\left(m+1-\frac{d_1+d_2+\epsilon}{2}\right)
\]
as a rational divisor class. This is ample whenever \(d_1+d_2\le2m\).

In particular \(d\le m\) for the self-system follows on the **full normalized relative product**, including odd \(d\). The additional hyperplane for odd degree must not be dropped in computing this full-cover canonical divisor; it disappears only on the diagonal quotient in the equal-parity case. For independently normalized mixed systems one must retain any unmatched scalar branch, rather than silently changing the monodromy problem.

### 6.4 One-parameter degree at least two: the generic self-product obstruction

The generic independent-pair SNC calculation is correct. For the self-pair, SNC generally fails at the diagonal node of a singular branch fiber. The obstruction nevertheless persists.

For general \(F\) of bidegree \((d,6)\) on \(\mathbf P^1\times\mathbf P^2\), \(d\ge1\), the total branch is smooth, and its singular fibers have one ordinary node at distinct critical parameters. This follows by the elementary incidence count: value and two plane first derivatives impose three independent conditions at a varying \((t,x)\); adding the parameter derivative or degeneracy of the plane Hessian imposes a fourth. Two distinct singular points at one parameter impose six independent plane jet conditions against five variables. The bidegree separates the required jets.

Near a simultaneous node in the self-product, the analytic Morse lemma gives the quotient equation, up to units,
\[
z^2=(w-Q_1(x))(w-Q_2(y)),
\]
where \(w\) is a parameter coordinate and \(Q_i\) are nondegenerate binary quadratic forms. Completing the square gives
\[
UV=q(x,y)^2
\]
with \(q\) a nondegenerate quadratic form of rank four. This is the quotient of the ordinary five-dimensional node \(RS=q(x,y)\) by \((R,S)\mapsto(-R,-S)\), with \(U=R^2,V=S^2\). The quotient is étale in codimension one. The node is terminal, the quotient klt, and being Gorenstein it is canonical. Elsewhere the quotient has at worst the usual transverse \(A_1\) singularities.

Consequently the canonical bundle calculation for the normal projective quotient remains valid:
\[
K=\pi^*\mathcal O(d-2,0,0).
\]
For \(d\ge2\) there is a nonzero regular top form on a resolution, so the total quotient is not rationally connected. Nor can the full relative product be rationally connected, since it dominates that quotient. This is an obstruction to this method, **not** to HC.

### 6.5 Beyond double covers

For a genuine linear system \(\mathbf P(V)=\mathbf P^m\) of quartics in \(\mathbf P^3\), \(m\ge2\), two independent evaluation conditions cut out \(\mathbf P^{m-2}\) over a general ordered pair. That incidence over the independent-pair open is irreducible of dimension \(m+4\). The bad parameter locus has dimension at most \(m-1\), and every nonzero quartic has dimension two, so its whole bad two-point incidence has dimension at most \(m+3\). Thus the dominating component is the closure of the smooth relative product. The base is rational and the generic projective-space fiber is rationally connected, as required.

For nonlinear evaluation complete intersections one must separately check dominance, geometric integrality, and the Fano criterion on a suitable model. The report states these qualifications correctly. A positive-dimensional smooth Fano complete intersection satisfies the rational connectedness requirement; a zero-dimensional one needs geometric integrality, not merely positive degree.

### 6.6 Actual RM examples

I checked the equations and numerical claims against [van Geemen–Schütt, Theorem 1.1, §§5.3–5.9](https://arxiv.org/pdf/2310.05196#page=15). The \(n=7,9,11\) equations have exactly the displayed constant-term pencil direction, and the theorem gives respectively \((\rho,[E:\mathbf Q])=(4,3),(10,3),(2,5)\). The \(n=5\) double-plane deformation replaces \(x_2^5\) by \(D_{5,a}(x_2)\) with \(a\) a binary quadratic form, so varying the binary sextic \(p\) in the direction \(x_1^6\) is indeed a genuine linear pencil. The numerical assertions concern very general choices of the other coefficients and then very general pencil parameter; they are not statements about every slice.

As additional consistency checks the smooth complete level curves for the constant-term elliptic directions have genera \(9,7,10\), respectively: use the degree-three map to the Dickson variable, whose finite discriminant has degree \(21,18,22\), and whose ramification contribution at infinity is \(1,0,2\), respectively. The \(n=9\) genus-seven Jacobian need not be simple; the Dickson factorization through degree three produces the lower-degree contribution. There is no conflict with a cubic **factor**.

The Kummer example is also correct. On the affine chart the branch separates as the two Legendre cubics, and the surface is birational to the diagonal-sign quotient of the product of the two elliptic curves. A degree-two isogeny in one factor descends to a dominant rational map of degree two of the Kummer surfaces; after resolving it, projection formula gives multiplier two on \(T\). No isometry assertion is needed.

## Final assessment

The conic transfer, very-general self-square deduction, and \(K\)-Prym field-factor claim are valid after the explicit boundary and componentwise qualifications above. The higher-degree parameter criterion is valid, and its one-parameter limitation can be made precise even for the generic self-pair.

The split-blowup identity and the localization computation of the irregular kernel are the most useful algebraic simplifications. Neither establishes the existence of a degree-two Picard-one cubic RM pencil or extends a cycle from a pencil to an abstract RM locus; those remain separate requirements.

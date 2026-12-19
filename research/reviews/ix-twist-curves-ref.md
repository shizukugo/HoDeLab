# Referee report — quadratic K3 convolution, branch velocities and rigid pencils

**Submission:** `research/proofs/ix-twist-curves.md`, §§1–7.  
**Overall correctness:** correct.  
**Confidence:** 0.98.

The two positive cylinders, the branch-velocity equivalence, the normalization of the rigid moduli curves, the genus bound and the stated low-degree exclusions all pass. Neither positive cylinder has both Picard number one and the required cubic multiplication.

There are two useful simplifications:

1. The necessity of nonzero branch velocity has a short proof using a relative divisor correspondence between curves and division by \(s-t\). It requires no calculation with canonical extensions.
2. **The degree-three exclusion in row II has an independent proof by projecting the variety of products of cubics from the tangent space of the projective orbit of the branch sextic.** It avoids the limiting K3 at \(1\), the hyperflex and square-root jet conditions, *all* the degeneration calculations in §§5–6, and even the velocity criterion. In fact it gives a finiteness theorem for the possible constant normalizations on the generic K3.

I give the independent proofs as well as the checks of the submitted arguments below. All coefficients are rational; varieties are over \(\mathbf C\).

## 1. The two actual cylinders and their inverses

### 1.1. Dickson pencil

The K3 input is the correct family. In [van Geemen–Schütt, Theorem 1.1(7), §§4.6–4.8 and 5.3–5.4](https://arxiv.org/pdf/2310.05196#page=15), the substitution in their equation (5.2) is exactly
\[
 y^2=u^3+(b_1D(z)+b_0)u+c_1D(z)+x.
\]
The generic Picard number is four and the very general Hodge endomorphism field of its rank-18 transcendental lattice is \(\mathbf Q(\zeta_7+\zeta_7^{-1})\). Their dihedral construction also gives cycles inducing this action. The latter cycles are not needed to verify the cylinder. Fixing very general \(a,b_0,b_1,c_1\) and then taking very general \(x\) is legitimate: for each proper exceptional closed subset of the full parameter space, the locus of fixed coefficients for which the whole \(x\)-line lies in it is proper.

For the curve \(P_s\) the equation at infinity really is
\[
 U^3+(b_1rD^*+b_0r^8)U+c_1r^5D^*+sr^{12}=0.
\]
Its quadratic tangent cone is \(b_1rU\). One branch has \(U=O(r^4)\); the other has \(r=-U^2/b_1+\cdots\). A single relative blowup separates them, with projection indices one and two. The discriminant as a polynomial in \(D\) is
\[
 -4(b_0+b_1D)^3-27(s+c_1D)^2.
\]
Generically its three distinct roots each have seven simple preimages. Thus the degree-three projection to the \(z\)-line has total ramification 22 and the genus is nine. The coprime-degree argument for irreducibility is valid: in the compositum of the degree-three and degree-seven function fields over their common rational field the degree is divisible by both and at most 21.

The finite singular members are exactly as listed. Indeed
\[
 G_u=3u^2+b_0+b_1D(z),\qquad
 G_z=(b_1u+c_1)D'(z).
\]
The four ordinary critical parameters involving a critical value of \(D\) give three independent nonseparating nodes each. At \(s_0\) the residual quadratic in \(u\) has discriminant of degree seven in \(z\), hence normalization of genus three. It meets the rational component at seven transverse finite points. The dual graph contributes six independent vanishing cycles there. The remaining critical behavior at infinity has already been separated uniformly.

Consequently the ranks of \(M_i-1\) on \(L=R^1P_*\mathbf Q\) are \(3,3,3,3,6\), with all finite monodromies unipotent. A compact smooth model of the total curve family is rational, as is seen by solving for \(s\). Global invariant cycles give no constant constituent of \(L\); semisimplicity and finite unipotent monodromies exclude a quadratic Kummer constituent.

For the reverse quadratic transform the moving puncture has scalar \(-1\), so there are no invariant or coinvariant correction terms in the Euler calculation. It gives
\[
 \operatorname{rk} C'(L)
 =3+3+3+3+6-\dim\ker(M_\infty+1)
 \le18.
\]
The compactified curve pencil after \(v^2=t-s\) is birational to \(X_t\) by \(y=v\). Pullback from \(T(X_t)\) is injective on a common smooth resolution, its image is anti-invariant, and classes lost under restriction to the smooth pencil open are divisor-supported. The compact-to-open splitting in §1 of `ix-convolution-geometry.md` therefore injects this entire rank-18 system into \(C'(L)\). Thus
\[
 C'(L)\simeq T,\qquad C(T)\simeq L(-1).
\]
In particular the assertion about the absence of a \(-1\) eigenvalue at infinity follows, rather than being an assumption of the calculation.

There is a minor logical detail worth making explicit when invoking the second inversion. The first inversion is justified on \(L\) by the exclusions just proved. Its image \(T=C'(L)\) cannot have any exceptional summand: otherwise removing the summands killed by \(C\) would give a smaller system \(T'\) with \(C(T')=L(-1)\), contradicting
\[
 \operatorname{rk}C'C(T')\le\operatorname{rk}T'
\]
since its left side would still have rank 18. This follows equally from the simple-object inversion theorem, with the punctual exception observed in the convolution submission and in [Dettweiler–Sabbah, Propositions 1.2.7–1.2.9](https://arxiv.org/pdf/1209.4185).

### 1.2. The particular incidence is an isomorphism, not merely a possible source of one

Write
\[
 f=q_T\beta_*,\qquad g={}^t\beta_*j_T,
\]
where \(j_T,q_T\) are the parabolic inclusion and orthogonal retraction, and suppress common Tate twists in the following calculation.

Over the dense open on which both correspondences are displayed by their equations, composing the inverse diagonal with the relative transpose of the cylinder gives the difference of the two maps \(y=v\) and \(y=-v\). Let \(I\) be the pullback to the resolved reverse pencil under \(y=v\). The elliptic involution is \(-1\) on \(T\), since its quotient is rational. Therefore, on the parabolic blocks,
\[
 C'(g)\Gamma_t=2I.
\]
The compact diagonal used here is the actual difference \(D_+-D_-\), not a normalized projector. The omitted-fibre terms disappear on parabolic restriction, and on the reverse surface no divisor-supported term can alter a transcendental image. Since \(I\) is a birational identification on transcendental cohomology, this proves the asserted isomorphism by inversion.

One obtains the normalization of the inverse as well. Use the compact cup pairings throughout; in these conventions \(C'(f)\) and \(C'(g)\) are adjoint, the compact diagonal satisfies \(\Gamma_t^\dagger\Gamma_t=-4\), and \(I^\dagger I=1\). Hence
\[
 \Gamma_t^\dagger C'(f)C'(g)\Gamma_t=4\,1_T.
\]
As \(\Gamma_t\) identifies \(T(-1)\) with the double parabolic block, it follows that \(C'(fg)=-1\), and then that
\[
 \boxed{fg=-1_{C(T)},\qquad gf=-1_{L(-1)}.}
\]
Thus the inverse of the **projected** cylinder is its negative projected transpose. This is compatible with the compact sign in `ix-convolution-geometry.md` and the sign clarification in `ix-convolution-ref.md`. No algebraicity of a transcendental projector of a higher-dimensional variety is being used.

### 1.3. Ordinary linear sextic pencils

For a general pencil, the curve
\[
 P_s=\{F+sG=0,\ h_0^2=G\}
\]
is a double cover of a smooth plane sextic branched at 36 distinct points. Its genus is 37, and its anti-\(H^1\) has rank \(74-20=54\).

The displayed conic model in the submission is smooth. In particular at a common zero of \(F,G\), its derivative in the plane variables is
\[
 v_0^2\,dF+(sv_0^2+w^2)\,dG,
\]
which cannot vanish for a projective pair \((v_0:w)\) by transversality. Away from these base points smoothness follows from the smooth discriminant components. The lines over \(F+sG=0\) have the claimed normal degree and mutual intersection, giving \(-1+\iota^*\) on curve \(H^1\). Components supported over finitely many base points in this calculation have zero \(H^1\)-block.

Here is an independent inverse-convolution check. Let \(L^-\) denote the rank-54 system. There are 75 ordinary singular sextics in a general pencil: equivalently the plane blown up in the 36 base points has Euler characteristic 39, whereas the genus-ten smooth fibres contribute \(2(2-20)=-36\). Each node has two lifts in the double-cover curves and contributes moving rank one to \(L^-\). At infinity, putting \(r=1/s\) gives
\[
 G=-rF,\qquad (h_0/\sqrt r)^2=-F,
\]
with smooth limiting double cover after this base change. Thus \(M_\infty=-1\) on \(L^-\). The total curve pencil is birational to the double plane branched over \(G\), so has no fixed \(H^1\). This gives
\[
 \operatorname{rk}C'(L^-)=75-54=21.
\]
The reverse surface has a generically degree-two map to \(X_t\) by \(y=vh_0\). Its pullback on primitive cohomology spans \(C'(L^-)\), by the same argument as before. The inverse composition is again \(2I\), but now \(I^\dagger I=2\). Consequently the projected cylinder and projected transpose compose to \(-2\) on the indicated blocks, and the inverse is \(-\tfrac12\) times the transpose. This independently confirms both the rank and the actual cylinder claimed in §1.

Alternatively, directly on the K3 side the affine infinity monodromy is \(-1\) on the rank-21 primitive system, while the 75 finite monodromies are reflections. The parabolic rank is \(75-21=54\). The other possible base and boundary terms do not contribute to this primitive anti-parabolic calculation.

The generic double-plane period theorem gives Picard number one here, but this is an ordinary sextic pencil, not a construction of a cubic-RM pencil.

## 2. The branch-velocity equivalence

### 2.1. The precise input from the coniveau calculation

For the two successful choices of fixed branch, write \(H\) for the rank-21 diagonal primitive system, \(W=C(H)\), and \(\mathcal P\) for the entire primitive anti-parabolic direct image on the lattice-orbit cover. The required statements of `ix-coniveau-ref.md` are correct and have the necessary scope.

In particular:

- The ranks of \(W\) are 24 in row I with fixed point \(0\), and 18 in row II with fixed point \(\infty\). Their level-one Hodge vectors are respectively \((0,12,12,0)\) and \((0,9,9,0)\).
- Row I with fixed point \(\infty\) instead has \(h^{3,0}=1\), with the deletion array printed in the submission. A projected map from curves is impossible very generally for that choice.
- The convolution has one transvection at \(1\) on each of the three complex constituents in the favorable row-II case. In particular the rational logarithm has rank three. This is the quadratic Jordan rule applied to the original reflection; see [Dettweiler–Reiter, Proposition 1.2.1](https://web.math.princeton.edu/~nmk/dettweilerg2.pdf).
- The connected convolved monodromy groups are \(\mathrm{Sp}_8^3\) and \(\mathrm{Sp}_6^3\). In particular rational irreducibility persists under finite covers.

For the sheetwise assertion, the stronger input really is needed: on the orbit cover the largest rational Hodge substructure of level one in \(\mathcal P_s\) is exactly \(jW_s\) very generally. The exponent calculation of the coniveau review checks this. In the original coordinates the three fixed highest-line exponents after the successful twists are
\[
 (1/4,0,1/10),\qquad (1/21,0,2/7).
\]
They follow from the limiting grades in [Fedorov, Theorem 3](https://arxiv.org/pdf/1505.01704#page=7). For a finite irreducible multiplicity representation and its dual, the degree bound in that review forces the representation at the reflection puncture to be trivial if both contributions are level one. This leaves a character. On the lattice orbit its order divides seven in either row, using \(B^{35}=-1\) in row I. The nontrivial characters are excluded by the displayed exponents. The argument uses the multiplicity-space VHS decompositions, not Galois conjugation of arbitrary Hodge filtrations.

The present criterion is therefore not a theorem about an arbitrary rank-21 local system or arbitrary finite cover.

### 2.2. Why the geometric trace computes the projected map

Take a spread, with the direct sum of the branches if it is initially defined over a finite parameter cover. Put \(\mathbb L=R^1P_*\mathbf Q\) and consider
\[
 u={}^t\beta_*j:W(1)\longrightarrow\mathbb L.
\]
The map \(q\beta_*\) is nonzero exactly when \(u\) is nonzero, and then \(u\) is injective by simplicity. Its image is split by the polarization on \(\mathbb L\).

On the whole primitive anti-parabolic system, the transpose of the cylinder is zero on the orthogonal complement of \(jW\): its adjoint has image of level one there and maximality applies. Every primitive coefficient constituent of the finite pushdown is nonexceptional, as is seen by restriction to a normal subgroup killing the finite permutation action.

For a fixed \(t\), composing \(\Gamma_t\) with the closed-up relative transpose over \(v^2=t-s\) is exactly the difference of the two traces in the question on the common smooth open. This follows by the two equations \(x=t,\ w=\pm v\), with their intersection multiplicities. For arbitrary cycles it is the corresponding refined intersection and proper push-pull. One can work on a common resolution throughout. Any ambiguity supported over omitted points of the reverse surface can contribute only divisor classes in degree two, never holomorphic two-forms.

The compact inverse diagonal intertwines the *entire* flat coefficient splitting, including the algebraic sheet-average projector. The projection of the holomorphic form on the single sheet \(c\) to the diagonal system is
\[
 \frac1N\alpha_c^{-1}\Omega_{t,c}\ne0.
\]
If \(u\ne0\), its split injection remains injective after \(C'\). Since \(C'(W(1))=H\), the trace is nonzero in the resulting \((2,0)\)-line. If \(u=0\), the same factorization shows that it is zero. This proves
\[
 q\beta_*\ne0\quad\Longleftrightarrow\quad
 \eta_{t,c}\ne0
\]
generically, independently of the sheet. No averaging of the unknown original curve maps has occurred.

On an auxiliary cover where the maximal level-one assertion is unavailable, the same proof works with the diagonal input of transported forms. One cannot simply assert the individual-sheet version there without an additional argument.

### 2.3. A shorter independent proof that velocity is necessary

The submitted canonical-extension argument is valid. In its application, [Fujino–Fujisawa, Theorem 1.1(iv), §2.14 and Theorem 2.15](https://arxiv.org/pdf/2304.00672) identify the relative dualizing direct image with the upper extension in the requisite convention. The source is smooth projective and the smooth open is obtained by removing finitely many points of the base. The sign frame at \(s=t\) is \(1/v\) times a regular frame, and \(ds/v=-2dv\).

Here is a proof dispensing with those extensions.

Assume \(u\ne0\) and put \(\mathbb D=u(W(1))\). Let \(p\) be its orthogonal Hodge projector inside the curve system \(\mathbb L\). This projector is an algebraic **relative divisor correspondence** on the curves after shrinking the \(s\)-open: its \(H^1\)-block is algebraic fibrewise by Lefschetz \((1,1)\) on products of curves, and the countable Hilbert-scheme argument with prescribed block, followed by averaging, spreads it. This is not a conjectural projector.

Pull this divisor correspondence to the \(v\)-base, close it on \(R_t\times R_t\), and, if needed, average for the deck involution. Denote its action by \(P\). On \(H^{2,0}(R_t)^-\) this action is the parabolic action \(C'(p)\), because the compact restriction kernel in degree two is algebraic. Its image there has dimension exactly one:
\[
 \dim F^2 C'(\mathbb D)_t=\dim H^{2,0}_t=1.
\]
It fixes \(\eta=\eta_{t,c}\).

An important elementary property of this relative correspondence is
\[
 P(h(s)\eta)=h(s)P(\eta)
\]
whenever both forms are holomorphic, for any rational function \(h\) of the base. Indeed on the dense open this is the projection formula for traces of differentials, since both projections have the same base coordinate. Components not dominating the receiving surface contribute zero to holomorphic two-forms. Equality on the dense open gives equality globally.

Now suppose the branch value \(\lambda|_{P_t}\) were zero. In a local chart pulled back from the smooth family over \(s\), write \(\eta=dv\wedge\lambda(v)\). Anti-invariance implies that the relative coefficient is even in \(v\). Its zero therefore has order at least two. Consequently
\[
 \frac{\eta}{s-t}=-\frac{\eta}{v^2}
\]
is again a global holomorphic anti-invariant two-form. There are no other poles, including at infinity. It is fixed by \(P\), and is linearly independent of \(\eta\) if \(\eta\ne0\), since \(s\) is nonconstant on each dominating component. This contradicts the one-dimensional image just computed.

It follows that
\[
 \boxed{q\beta_*\ne0\quad\Longleftrightarrow\quad
 \eta_{t,c}\ne0\quad\Longleftrightarrow\quad
 \lambda_{t,c}|_{P_t}\ne0.}
\]
This proof uses only the established inversion, the algebraicity of Hodge maps between curve \(H^1\)'s, and the relative nature of the correspondence. It also explains why the one-dimensional highest Hodge piece, not merely level one, matters.

### 2.4. Ramified branches

For \(w=r^e\) the trace of \(r^{j-1}dr\) equals zero unless \(e\mid j\), and otherwise equals \(w^{j/e-1}dw\). This follows by writing
\[
 r^{j-1}dr=\frac1e r^{j-e}dw
\]
and summing over the \(e\) roots. The constant coefficient is therefore exactly the \(j=e\) term. The difference of the evaluations at \(w=v\) and \(w=-v\) doubles this term. In particular a map constant modulo \(r^{2e}\) gives zero.

When \(s=t-r^{2e}\), the additional derivative from the variation in the \(s\)-direction has order at least \(2e-1\), so it does not produce a \(j=e\) term. Local source coordinates here can be taken from the smooth \(s\)-family; a reparametrization tangential to the central image does not change the contraction with the two-form. These observations validate the branch calculation also in the presence of finite parameter ramification.

The test is for a **global algebraic spread**. It does not turn a formal tangent vector into a correspondence.

## 3. The moduli-image and reparametrization obstruction

### 3.1. No extra effective symmetries

The projection of the integral hypergeometric monodromy to the active real orthogonal factor is discrete. Indeed bounding that projection bounds the other two automatically by definiteness; this bounds matrices on the full rational representation with respect to a preserved lattice, leaving only finitely many.

After passing to a normal torsion-free subgroup, the finite local monodromies permit continuation of the period map across the finite base cover's compactification. The image in the quotient is a closed analytic curve. Its inverse image in the domain is locally a union of analytic curves. The component containing the continued period germ is stable under monodromy: continuation from the connected covering surface stays in that component. Its projective span is the full active projective space by irreducibility.

The full projective stabilizer \(P\) is closed. Its action on the normalization \(D_0\) of the component is faithful: a projective map fixing the curve pointwise would put an irreducible spanning curve in one of its eigenspaces. Its Lie algebra is invariant under the active Zariski-dense monodromy and hence an ideal of \(\mathfrak{so}(2,5)\). The full ideal is impossible by transitivity of the connected domain group on the five-dimensional domain. Thus \(P\) is discrete, with finite stabilizers on \(D_0\).

The map from the parameter sphere to \(D_0/P\) is nonconstant and extends across the three finite-monodromy points; hence it is finite and onto a compact genus-zero coarse quotient. One does not need \(D_0\) to be the universal cover of this quotient. Its connectedness suffices to obtain the surjection from the orbifold fundamental group onto \(P\) by lifting paths away from the cone orbits.

The projective inertia orders are indeed
\[
 (84,2,35),\qquad (21,2,28).
\]
At a source point of order \(m\), the action of the actual inertia generator on the normalized curve germ is faithful, so its image cone order \(n\) is a multiple of \(m\). The coarse local degree is \(kn/m\), \(k\ge1\). Riemann–Hurwitz with the resulting effective orbifold ramification gives
\[
 d\left(-2+\sum(1-1/n)\right)
 \le1-\frac1{m_0}-\frac1{m_1}-\frac1{m_\infty}.
\]
The target has at least three cones and cannot have signature \((2,2,n)\), since the omitted signatures would give a virtually cyclic group. As one order is at least 28, the target expression is at least \(11/84\). Consequently \(d\le3\) in both rows.

If the two large endpoint images coincided, their local degrees would sum to at least
\[
 \frac{420}{84}+\frac{420}{35}=17,\qquad
 \frac{84}{21}+\frac{84}{28}=7,
\]
respectively. This is impossible. With distinct images, the two large target cone orders and at least one other order \(\ge2\) already make the target expression at least the source expression. Positivity forces \(d=1\). The factorization through the monodromy quotient then gives \(P=\Gamma_{\rm proj}\) by generic orbit counting.

For two very general K3 periods on the orbit cover, a polarized integral identification centralizes \(E\): it conjugates the endomorphism fields, and evaluation on the faithful active embedding forces that conjugation to be trivial. In the fixed rational coordinates it is one of countably many rational isometries. Unless its active projective action preserves the lifted period component, its intersections with that component occur only in a discrete set. Excluding these countably many exceptional loci, the identification is projectively a monodromy action. Injectivity of the active field embedding makes the rational \(E\)-linear action that same monodromy action up to sign. The degree-one assertion forces equality of the original parameters. At a common very general parameter, the only rational Hodge isometries are the two signs in \(E\), and both preserve each transported lattice.

Thus distinct orbit sheets do not identify generically. Polarized Torelli gives exactly the asserted normalization of the coarse moduli image. This conclusion concerns the smooth complete curve of its function field, not smoothness of the image or injectivity at special periods.

### 3.2. The uniform genus estimate

The finite input in §6 of `ix-rigid-period.md` is sufficient. For every lattice in question the equivariantly associated maximal singular ten-space \(S\) has
\[
 T_0=S\cap W_0,\qquad \dim_{\mathbf F_2}T_0=8,
\]
and a stabilizer is trivial on \(T_0^\perp/T_0\). The latter follows since \(S/T_0\) is the graph of an isometry with the pointwise fixed anisotropic binary plane. Uniform counting on a lattice orbit pushes to uniform counting on its image orbit of \(S\). Equality of stabilizers is not required.

For clarity, the probability estimate for a semisimple element whose largest \(k\)-eigenspace has dimension at most four is
\[
 \frac{4158}{32319}+\frac{255}{3640}<\frac15.
\]
The first term uses the maximal possible union of nonzero eigenvectors in dimensions four and two, divided by the lower bound on the number of nonzero vectors of prescribed norm. For the second, conditional on an independent image and prescribed pairing with \(x\), the stabilizer of \(x\) is transitive on the possible images by Witt extension. In the affine pairing hyperplane there are at least \(8(8^3-7\cdot8)\) vectors of the requisite norm before removing at most eight dependent vectors. This is obtained by splitting \(x^\perp\) into its line radical and a nondegenerate four-space. Completing the square in the latter is valid also in characteristic two. The estimate therefore applies to every orbit, not just the minimizing orbit.

The reflection cannot stabilize \(S\). Its residual binary moving rank is three, while an involution stabilizing a maximal singular subspace of a split binary quadratic space has even moving rank. The flag proof in the submission is valid: a fixed singular vector \(e\) with \(e\in\operatorname{im}(g-1)\) has a preimage perpendicular to \(e\) by preservation of the quadratic form, and the rank drops by two on \(e^\perp/\langle e\rangle\); otherwise it does not drop. Iteration gives the parity assertion.

At the endpoint containing \(\Phi_4\), the pure residual two-part has one nontrivial size-two block. The same parity obstruction rules out odd lengths. The fraction of length two is bounded by applying the probability estimate to \(A^{12}\) in I or \(B^4\) in II, so the mean reciprocal length is at most \(3/10\).

At the other endpoint of II the orders are 3 and 21: \(A^7\) has no eigenvalue one on the residual six-space, which rules out fixed \(S\) for \(A\) or \(A^7\) by the required trivial subquotient. Applying the estimate to \(A^3\) bounds the mean reciprocal length by \(11/105\). In I the possible lengths are 5, 7 and 35, and applying it separately to the fifth and seventh powers gives \(3/35\).

Consequently
\[
 2g(\bar B)-2
 \ge N\left(1-\frac12-\frac3{10}-\frac{11}{105}\right)
 =\frac{2N}{21}.
\]
Together with the preceding normalization argument this proves
\[
 \boxed{g(\text{normalized moduli image})\ge1+N/21.}
\]
In particular no nonconstant rational family has this same moduli image, regardless of the direction in which one proposes to reparametrize the original hypergeometric curve. The calculation applies to the full lattice-orbit cover for each allowed transported lattice.

### 3.3. Smooth isotrivial supports of class \(mh\), \(m\ge6\)

The argument using roots of the canonical bundle is sound. For a smooth \(F\in|mh|\), \(m\ge4\),
\[
 (h|_F)^m=K_F,\qquad h^0(F,h|_F)=3,\qquad
 H^0(F,3h|_F)=S_3\oplus\mathbf C y.
\]
The restriction statements follow from the divisor exact sequences, Serre duality and Kodaira vanishing. Thus after a finite base change the complete plane projection is fixed for an isotrivial \(F\).

If the projection has degree two, the plane image has degree \(m\), and the restriction of the sextic is fixed up to scalar. For \(m>6\) it is fixed on the plane, and for \(m=6\) its possibilities form a pencil.

For the birational case write \(F=P_m+yQ_{m-3}=0\) on \(y^2=B\). A second choice of double-plane coordinate has the form \(y+R_3\) after scaling; the coefficient of \(y\) cannot have been zero since restriction on the complete system \(3h\) is injective. The equation
\[
 B'-B-R_3^2-2yR_3
\]
is a section of \(6h\) vanishing on \(F\). For \(m>6\) it is zero and \(R_3=0\). For \(m=6\) it is a scalar multiple \(\lambda(P_6+yQ_3)\), yielding
\[
 R_3=-\frac{\lambda}{2}Q_3,\qquad
 B'=B+\lambda P_6+\frac{\lambda^2}{4}Q_3^2.
\]
This is a rational one-parameter family, not necessarily a linear pencil. Either possibility contradicts nonconstancy or the moduli-image theorem above. The smoothness and isotriviality hypotheses here are essential.

## 4. The open tests and realization in row II

The first open test can be written
\[
 U_B=\{L B:L\in\mathfrak{gl}_3\},\qquad
 U_B\cap\{PQ:P,Q\in S_3\}=\{0\}.
 \tag{A}
\]
For smooth \(B\) the action map to \(U_B\) is injective by finiteness of the projective stabilizer and Euler's identity.

I checked the incidence dimension calculation. The product variety in \(\mathbf P(S_6)\) has dimension 18, since its parameterization by two projective cubic spaces is generically finite. If \(b,d,c\) denote the stratum dimension, operator nullity, and codimension imposed on products, the exceptional incidence has dimension at most \(18+b+d-c\).

- For distinct eigenvalues, two or more missing monomials fix the eigenvalue ratio, so \(b\le6\). A missing-exponent line cannot be parallel to an edge. Its primitive direction therefore moves at least two units of degree at each step, giving \(d\le4\). For \(d\ge3\), a nonvertex missing coefficient is an irreducible bilinear form in the two cubic coefficient vectors, and a second independent coefficient cuts it properly. Thus \(c\ge2\). With one or no missing monomial the estimates in the submission suffice directly.
- For a diagonalizable repeated eigenvalue the missing slice has \(d=7-i\) and \(b\le4\). The same two coefficient conditions suffice for \(i=1,2\). The case \(i=0\) is a linear factor times a polar quintic, as is the rank-one nilpotent case. A general sextic has no polar quintic factoring as degrees two and three: the product locus in \(\mathbf P(S_5)\) has codimension six, differentiation in a given direction is surjective, and the polar direction adds only two parameters.
- The \(2+1\) Jordan case with distinct eigenvalues has nullity at most one on its resonant slice. For a principal nilpotent the degree-six kernel is the four-dimensional space displayed in the submission, \(b=5\), and \(c\ge1\) as products span \(S_6\). A nonzero single eigenvalue gives an invertible operator.

All incidence dimensions are at most 26 in \(\mathbf P^{27}\). The no-hyperflex count and the off-branch fourth-order jet count are also correct. In the latter count, once the value of the local square root is nonzero its jets through degree three determine a cubic and the five quartic coefficients are independent conditions on the sextic. Agreement with a cubic square to that order is an invariant formulation of the test.

The density argument for transporting the lattice is valid. Evaluation of a real isometry at any one of the periods is a submersion onto its domain component. The required double-plane loci are open dense there by the polarized period theorem. The intersection of the two inverse images for the ordinary period and the limiting period is open dense. Rational points are dense in the real identity component by the rational Cayley chart and translations; the same reasoning applies within rational translates of that component. This is a choice of transported lattice followed by its orbit cover, not descent of a single K3 over the punctured rational base.

The limiting-period argument is also correct. A nonzero Hodge map from \(W(1)\) into the \(H^1\) of the ramification curve at very general \(s\) would persist over a finite cover. The everywhere-Hodge maps have an invariant lattice and a positive definite trace pairing, so their conjugation action is finite. The nonzero map is injective by finite-cover irreducibility. At a smooth limiting double plane the ramification curve has good reduction after the finite base change, whereas the rank-three logarithm of \(W(1)\) at \(1\) remains nonzero under every positive ramification index. This is a contradiction.

The following independent proof shows that only (A) is needed for the degree-three theorem itself.

## 5. Independent shorter proof of the degree-three exclusion

### 5.1. Reduction to constant normalizations

Let the normalization of an irreducible horizontal support have connected Stein fibration over \(B'\), and let \(F\) be its general connected fibre. Its base \(H^1(B')\) has zero primitive Gysin image: on the Picard-one K3 the corresponding fibre class is a multiple of \(h\). Thus a successful row-II support requires a fixed factor isogenous to the simple ninefold \(A_s\) in \(\operatorname{Jac}(F)\), and relative irregularity at least nine.

For \(F\) the normalization of a member in \(|3h|\), adjunction gives \(g(F)\le10\), so \(g=9\) or 10. A nonisotrivial fibration is impossible by Xiao's bound
\[
 q_f\le(5g+1)/6<9;
\]
see [Barja–González-Alonso–Naranjo, Introduction, equation (3)](https://arxiv.org/pdf/1401.7502#page=1) and [Favale–Naranjo–Pirola, Introduction](https://arxiv.org/pdf/1703.07173#page=1). In particular each such \(F\), for fixed \(s\), becomes a constant curve \(C_s\) after finite base change in the K3 direction. Its Jacobian contains \(A_s\).

I will prove that on a nonrational degree-two K3 moduli curve satisfying (A) generically there are only **finitely many** possible such constant curves. This contradicts the moving \(A_s\), without studying any special point of the family of maps.

### 5.2. Rigidity of the plane models

The classification of the members of \(|3h|\) in the submission is exhaustive, since
\[
 H^0(X,3h)=S_3\oplus\mathbf C y.
\]
They are either plane models \(B-Q^2=0\) for a cubic \(Q\), or inverse images of plane cubics.

For a birational plane sextic of genus ten the plane bundle is a cube root of the canonical bundle and its complete net has three sections; there are only finitely many such choices on a fixed curve.

In genus nine the integral plane sextic has a single node or ordinary cusp. If \(L\) is the pullback of a line, adjunction identifies the sections of \(K_C-L\) with the five-dimensional space of quadrics through the singular point. Riemann–Roch gives \(h^0(L)=3\). Multiplication
\[
 H^0(L)\otimes H^0(K_C-L)\longrightarrow H^0(K_C)
\]
is onto because linear forms times those quadrics span all cubics through the singular point. The Petri tangent criterion, equivalently cup product and Serre duality, makes this an isolated point of \(W^2_6(C)\). A finite-type Brill–Noether scheme has only finitely many such isolated points. Thus in both birational cases the plane model is constant up to projectivity after finite extension.

A singular integral cubic has rational normalization and gives a cover of genus at most eight. A smooth elliptic cubic giving genus nine is incompatible with the simplicity of the dimension-nine Jacobian required here. In genus ten the double cover must have 18 simple branch points. For a fixed constant \(C\) the possible involutions are finite; the elliptic quotient with its branch divisor is consequently fixed after finite extension. Its plane bundle is a sixth root of the branch divisor bundle and hence also has only finitely many possibilities. This proves the corresponding constancy of its plane model with marked branch divisor.

### 5.3. A finite projection from the projective-orbit tangent space

Work over the algebraic closure \(K\) of the function field of the connected K3 base. Choose a frame for the double plane, write its generic equation \(y^2=B\), and choose a nonzero derivation \(\partial\) of the one-variable function field, extended to \(K\). Its constant field is \(\mathbf C\). Write \(\dot B=\partial B\), and for matrices use the convention
\[
 (L_A B)(p)=dB_p(Ap).
\]
Nonconstancy of the polarized moduli map implies
\[
 \dot B\notin U_B.
\]
Indeed, if \(\dot B=L_A B\), a local solution of the matrix equation \(M'=-AM\) makes \(B(Mp)\) constant. This would be a locally constant double-plane moduli map.

Condition (A) means that the following projection is everywhere defined:
\[
 \Psi_B:\mathbf P(S_3)\times\mathbf P(S_3)
 \longrightarrow \mathbf P(S_6/U_B),\qquad
 ([Q],[R])\longmapsto[QR\bmod U_B].
 \tag{B}
\]
Both sides have dimension 18. The pullback of the hyperplane bundle is \(\mathcal O(1,1)\), which is ample, so \(\Psi_B\) is finite. Equivalently any positive-dimensional projective fibre would meet the center of projection, excluded by (A).

In particular there are only finitely many possible first factors \([Q]\) above \([\dot B]\). This is an effective bound if desired: the degree of the finite morphism is
\[
 (H_1+H_2)^{18}=\binom{18}{9}=48620.
\]

Every constant normalization in the preceding classification gives one of those factors:

**Birational plane model.** After absorbing a scalar into the matrix by a sixth root, constancy of the model means
\[
 B-Q^2=R(Mp),\qquad R\in S_6(\mathbf C),\quad M\in\mathrm{GL}_3(K).
\]
Put \(A=M^{-1}\dot M\). Differentiation gives
\[
 \dot B-L_A B=2Q(\dot Q-L_A Q).
 \tag{C}
\]
The left side is nonzero, so \(Q\ne0\), and \([Q]\) is a first factor in (B) above \([\dot B]\).

**Elliptic quotient.** Suppose the cubic is \(D=0\) in the current plane. In the fixed elliptic plane coordinates the restriction of the moving sextic to the fixed cubic is constant up to a scalar. Absorb that scalar by rescaling the matrix as before and differentiate. This gives
\[
 \dot B-L_A B\in D S_3.
 \tag{D}
\]
Again this is nonzero and \([D]\) is one of the finitely many first factors. Each fixed projective cubic \([D]\) determines at most one normalization of its inverse image on the generic K3.

### 5.4. Two different scalar choices for the same projective cubic force a rational pencil

The remaining issue in the birational case is that (B) has determined a cubic only projectively. Suppose two constant models occur with the same projective factor \([Q]\):
\[
 B-u_i Q^2=R_i(M_i p),\qquad
 R_i\in S_6(\mathbf C),\quad u_i\in K^\times,\qquad i=1,2.
\]
Set \(A_i=M_i^{-1}\dot M_i\). Equation (C), with the scalar included, shows that both \(\dot B-L_{A_i}B\) belong to \(QS_3\). Hence
\[
 L_{A_1-A_2}B\in U_B\cap Q S_3=0.
\]
The infinitesimal action on \(B\) is injective, so \(A_1=A_2\). It follows immediately that
\[
 \partial(M_2M_1^{-1})=0,\qquad M_2M_1^{-1}=M_0\in\mathrm{GL}_3(\mathbf C).
\]

If \(u_1=u_2\), the two equations have the same plane curve and the same normalization. Otherwise, in the coordinates changed by \(M_1^{-1}\), the two sextics
\[
 R_1(p),\qquad R_2(M_0p)
\]
are constant, and their difference is \((u_2-u_1)(Q(M_1^{-1}p))^2\). It follows that \(B(M_1^{-1}p)\) belongs to the linear span of these two constant sextics. If their span is one-dimensional the moduli are constant. Otherwise this is a fixed rational pencil. Its moduli image must be the original K3 moduli curve, since the generic moduli point lies on it and is nonconstant.

Both alternatives contradict §3. Therefore each projective factor \([Q]\) gives at most one constant birational normalization.

This proves the following independent result.

**Finiteness theorem.** Let a nonconstant family of smooth degree-two double-plane K3 surfaces have nonrational normalized moduli image, and suppose (A) holds for its geometric generic branch sextic. Among the constant smooth curves of genera nine or ten which occur, after arbitrary finite extensions, as normalizations of integral \(|3h|\)-members on the geometric generic K3, there are only finitely many birational plane models. There are likewise only finitely many of the smooth elliptic double-cover models with 18 distinct branch points. The bound \(2\binom{18}{9}\) suffices for their union.

There is no descent issue in counting the abstract constant curves: two curves over the algebraically closed field \(\mathbf C\) that become isomorphic over \(K\) are already isomorphic over \(\mathbf C\), by their finite-type isomorphism scheme.

### 5.5. Application to row II

For any fixed curve \(C\), the factor \(A_s\) cannot occur in \(\operatorname{Jac}(C)\) for very general \(s\). Otherwise a nonzero rational Hodge map \(W_s(1)\to H^1(C)\) persists on the universal cover by the countable-locus argument, and after a finite cover is flat by the invariant positive trace metric on everywhere-Hodge maps. This contradicts the nontrivial connected monodromy of \(W(1)\). Equivalently, a fixed Jacobian has only finitely many simple factors up to isogeny.

The finiteness theorem now contradicts the required occurrence of \(A_s\) for the isotrivial normalization of any successful degree-three support. This argument works in the geometric generic K3 function field separately for every fixed complex \(s\); it does not require a uniform choice of finite covers in \(s\) or a simultaneous regularization of the maps at \(x=s\).

Thus the following strengthening of the submitted row-II result is justified:
\[
 \boxed{\text{For every orbit realization satisfying (A) generically,
 a successful horizontal support has }m\ge4.}
\]
Such realizations are dense among the rational markings at the real place by the single-period open-locus argument. Neither a good reduction assumption at \(1\) nor the other two jet tests is required for this conclusion. No assertion about all minimum-index lattices follows.

## 6. Audit of the submitted degeneration proof

Although §5 of this report makes those calculations unnecessary for the exclusion, I checked the original approach independently.

### 6.1. Reduction to the product incidence

For an isotrivial fibration a finite cover of its Stein base trivializes the smooth curve family. Resolving the resulting generically finite map from a product, pullback followed by pushforward multiplies by the degree. The \(H^1\) added by passing to the base direction has primitive Gysin zero, and blowing up surfaces leaves \(H^1\) unchanged. Consequently the product incidence with parameter \(C_s\) still has a successful block if the original support did. The required data can indeed be spread by the graph/Hilbert argument. This justifies use of the velocity criterion on that incidence.

After the finite choices of plane models described above, equations (5) and (6) of the submission follow. Scaling a meromorphic matrix to a regular nonzero limit causes no difficulty. In (5) any polar leading coefficient of \(P\) would have to vanish on the integral plane sextic, impossible for a nonzero cubic. Thus the scaled \(P,c_r\) are regular. Regularity in (6) follows from the nonzero fixed section \(S\) on the cubic.

### 6.2. Rank-two limits

The restriction of \(B_0\) to a line is nonsquare on a Picard-one double plane: otherwise the inverse image of the line splits, giving a component of intersection degree one with \(h\), impossible in \(\mathbf Z h\). Thus in (5) a rank-two limit has \(c_0\ne0\).

At the center, if \(P_0\) vanishes, its square minus a binary sextic has multiplicity at least three or double tangent of contact at least four. This is worse than the only permitted singularities. Otherwise a repeated root of the binary sextic produces singularities at the three zeros of the restricted cubic counted with multiplicity. Three distinct zeros give too many singularities. A multiple zero produces the same excluded high multiplicity or double contact: in local coordinates the germ has form \(p(u,v)^2-u^j\) times units with \(j\ge2\), and \(p(0,v)\) vanishing to order at least two. If its quadratic term survives it is a multiple of \(u^2\), and its restriction to that tangent has order at least four.

The binary sextic is therefore squarefree. Projection from the center together with the cubic square root gives a nonconstant map to the genus-two double cover of the line. This is impossible for a genus-nine or genus-ten Jacobian containing a simple ninefold, since its remaining isogeny factor has dimension at most one.

The same conclusion holds in (6): the binary form cannot vanish identically on the smooth cubic, a center on that cubic gives a multiple zero of the section, and a repeated binary root gives multiple zeros as well. The resulting genus-two quotient is again impossible.

### 6.3. Rank-one limit in the elliptic case

The Smith-coordinate change is legitimate over the completed local DVR. The source cubic and its section may vary by the regular changes of coordinates, but retain smooth and simple limits. At an off-branch center the initial term of the transformed sextic is a nonzero multiple of \(x^6\). At a branch center choose the \(z\)-direction transverse, keeping the Smith exponents; the requisite change in the source employs \(r^{b-a}\).

The no-hyperflex condition bounds the first nonzero order by \(3a\) in the \(y\)-direction. The initial form is divisible by \(x^3\). If it involves \(z\), the transverse linear term bounds its order by \(b\), so its \(z\)-degree is at most one. An additional cubic factor after \(x^3\) cannot be a smooth plane cubic: a homogeneous cubic of \(z\)-degree at most one is singular at \((0:0:1)\). A binary factor cannot be a smooth plane cubic either. Thus restriction of the initial form to the limiting source cubic is nonzero and has a multiple zero, contradicting the fixed simple branch divisor.

### 6.4. Rank-one limit in the birational case

Here are the checks of the more delicate valuation steps in (7), using \(\nu\) for Gauss valuation.

First \(c\le6a\): otherwise specializing \(z=0\) and replacing \(y\) by \(r^{-a}y\) gives a limit square on a line. Regularity of the resulting square root follows from \(2\nu(P)=\nu(P^2)\) over the DVR. Also \(c=0\) cannot give a rank-one limit: the reduction would express the integral sextic as a difference of two squares, one possibly zero.

The two excluded shapes in the submission suffice. For the missing-monomial pattern at \((0:0:1)\), the quadratic tangent cone is zero or a multiple of \(x^2\), and the missing \(y^3z^3\) excludes ordinary cusp contact. For \(x^3Q_3-P_3^2\) every zero of \(P_3\) on \(x=0\) is singular; either there are multiple singular points, or a repeated root gives the same excessive contact or multiplicity. If \(P_3\) vanishes identically on the line, integrality already fails.

**Off-branch center.** The coefficient of \(x^3\) in \(P\) is a unit. Recursive comparison in ordinary degree gives
\[
 \nu(P_{ij})\ge\min(ia+jb,c).
\]
If \(c<6a\), each term in \(P^2|_{x=0}\) has order greater than \(c\), as does \(F|_{x=0}\); this would force \(R_0|_{x=0}=0\). Thus \(c=6a\). If \(4b<6a\), the weight of every homogeneous quartic term is below \(c\), forcing the entire fourth Taylor term of the local square root to vanish. Otherwise \(b\ge3a/2\). For ordinary degree above three, both factors in any contributing product have positive degree. The stated lower bound forces all coefficients of weight greater than \(c\) in \(R_0\) to vanish. This eliminates \(z^6,z^5\), the \(xy,y^2\) terms of its \(z^4\)-coefficient, and \(y^3z^3\), as required.

**Branch center, initial cases.** Transversality and absence of hyperflex give \(\nu(F)\le3a\). If \(\nu(F)\ge c\), reduction after division by \(r^c\) has the forbidden form \(x^3Q_3-P_3^2\). If \(\nu(F)=2l<c\), its initial form is a square and has \(y,z\)-degree at most three, so the initial cubic of \(P/r^l\) is divisible by \(x^2\). When \(b\ge c\), differentiation in \(z\) gives \(\nu(P_z)\ge c-l\). The order-\(c\) coefficient in \(F_z\) is zero or a multiple of \(x^5\). It follows that \(R_{0,z}\) is divisible by \(x^2\), implying the excluded monomial pattern.

**Remaining branch-center case \(b<c\).** The first coefficient of \(F_z\) is a nonzero multiple of \(r^b x^5\). Comparison with \(2PP_z\) forces the initial cubic of \(P/r^l\) to be a multiple of \(x^3\), with \(D=b-2l>0\). Put \(c'=c-2l\). In \(F/r^{2l}\) the linear \(z\)-term starts with \(r^D\) times a nonzero multiple of \(x^5\), and all \(z^j\)-terms for \(j\ge2\) have valuation greater than \(jD\). For \(P/r^l=\sum p_i z^i\), the recursive square comparison is therefore
\[
 \nu(p_i)\ge\min(iD,c'),
\]
with leading terms proportional to \(x^{3-i}\) when \(iD<c'\). These are the first coefficients of the indicated binomial expansion. Since the fourth binomial coefficient is nonzero, the \(z^4\) comparison forces \(c'\le4D\).

For strict inequality, every contributing square term of \(z\)-degree at least four is of order greater than \(c'\), so \(R_0\) has multiplicity at least three at the center. In the equality case the \(z^4\) coefficient is a multiple of \(x^2\), and \(z^5,z^6\) vanish. Restricting to \(x=0\), \(\nu(F)\ge6a\ge c\), whence \(\nu(p_i(0,y))\ge2D\) for all \(i\). The inequalities for \(p_2,p_3\) are strict by their initial \(x\)-factor or their order \(3D\). Thus the coefficient of \(y^3z^3\) from the square vanishes at order \(c'\). Its coefficient in \(F\) has order at least \(3a+3b>c\), using \(c=4b-6l<4a\) when \(a=b\). This gives the last required missing monomial.

These cases exhaust the rank-one degenerations.

### 6.5. The differential and the velocity contradiction

Once \(M_0\) is invertible, \(c_0\ne0\) in each case. In (5) the possibility \(P_0=0\) is excluded by the limiting Jacobian argument of §4. After absorbing \(c_r\) by a local sixth root, the infinitesimal kernel at fixed \(B_0\) in (5) would require
\[
 L B_0=2P_0\dot P.
\]
Condition (A) forces \(L=0\), then \(\dot P=0\). In (6), the corresponding \(LB_0\) is divisible by the smooth cubic and is likewise zero. Since the original target coordinates satisfy \(B_r=B_0+O(r^{2e})\), the first nonzero coefficient of a normalized map below order \(2e\) would lie in this zero kernel. Thus the maps are constant modulo \(r^{2e}\).

The same conclusion holds along each relevant generic branch divisor of a spread. The calculation of §2.4 of this report then gives zero velocity, contradicting success. This proves the submitted degree-three assertion by its original method as well.

## 7. Exact theorem scope and remaining obstruction

The established conclusions are:

1. The Dickson example has an actual genus-nine cylinder giving the entire rank-18 quadratic transform of a rank-18 K3 transcendental system with cubic RM. Its K3 Picard number is four.
2. A general linear sextic pencil has an actual rank-54 anti-curve cylinder for its rank-21 primitive K3 system. This does not impose cubic RM.
3. For the two favorable rigid systems on their lattice-orbit covers, a spread curve correspondence has nonzero projected block if and only if its reverse trace has nonzero branch velocity, on every sheet in the stated direct-sum sense.
4. For either rigid row, the normalized coarse moduli image is the compactified lattice-orbit curve and has genus at least \(1+N/21\). Thus no rational reparametrization gives the same moduli image. Smooth isotrivial horizontal fibres of class \(mh\) with \(m\ge6\) are excluded.
5. In row II the degree-three construction is excluded on a dense choice of rational realizations. In fact the first open test (A) alone suffices, by the independent finite-projection proof above. The cases \(m=1,2\) are already excluded by the relative irregularity bound. In row I the same bound already requires \(m\ge4\).

None of these statements rules out higher-degree singular isotrivial supports, appropriate nonisotrivial supports having a fixed abelian factor, other nonrigid families, or degree-three constructions on markings not covered by the stated hypothesis. In particular no unconditional nonscalar algebraic correspondence on the desired Picard-one rank-21 transcendental system follows.

The remaining positive input is still a nonzero primitive anti-parabolic curve block for one of the favorable rigid systems, or an independent algebraic realization of a nonscalar element of its cubic endomorphism field. The velocity criterion is an exact detector of such a block, not a proof of its existence.

**Recommendation:** accept the mathematical results with their stated limitations. The finite-projection argument in §5 of this report can replace the much longer degree-three degeneration proof, while the curve-projector argument in §2.3 supplies a shorter independent justification of the branch criterion.

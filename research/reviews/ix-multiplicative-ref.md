# Referee report — IX.32a: the multiplicative inverse

**Submission:** `research/proofs/ix-multiplicative.md`, with comparison to `ix-convolution-geometry.md` and the application in `ix-quartic-return.md`.

**Verdict: correct. Confidence: 0.98.**

I found no counterexample or missing hypothesis invalidating the multiplicative inverse. In particular, the use of compact supports in just one direction works, the compact normalization is exactly \(-r\), and the final boundary really has finite monodromy for the specified simultaneous model.

There are several useful simplifications and a strengthening:

1. The compact normal bundle can be computed directly, without the residual-divisor calculation.
2. The crucial Gysin compatibility admits a proof by a single comparison of spectral sequences, **without choosing any derived splitting**.
3. The first compactification has an elementary Hodge-theoretic splitting proof particular to K3 fibrations.
4. Even the requirement of no leakage from the parabolic summand can be removed if the desired conclusion is the final primitive sandwich rather than the stronger equality on the entire fourfold.
5. The degree-five application passes the cohomological rank and uniruledness checks. I give an independent way of resolving the potentially dangerous two-form character convention.

None of these arguments establishes a correspondence between the degree-four and degree-two realizations.

## 1. The first compactification

### 1.1. Simultaneous normalization and resolution

The construction in §1 is valid. For clarity, I would consistently take the graph closure with the \(w\)-coordinate retained, normalize, and then resolve. This makes every use of the proper morphism to the \(w\)-line literal.

Over \(x\in U\) the graph is particularly simple. Since \(x\) is nonzero and finite, the equation determines
\[
s=\frac{x}{F(w)}
\]
as a morphism to \(\mathbf P^1_s\), including at the zeros and poles of \(F\). Thus this part of the graph is isomorphic to \(X\times\mathbf P^1_w\), with \(X\) understood over \(U\). Its projection to \(X\times\mathbf P^1_s\) is finite, being a base change of \(F\) composed with inversion and multiplication by a unit. It is already smooth and normal. In particular it is the indicated normalization there.

This proves something important: a critical point of \(F\) mapping to a smooth K3 value does **not** require modification of the total space. The map to the \(x\)-line ramifies, but the K3 pullback as a family over the \(w\)-line remains smooth.

The resolution reference provides exactly the needed properties. [Bierstone–Milman–Temkin, Theorem 6.1(2)–(3)](https://arxiv.org/pdf/0905.3580#page=12) states both that the centres avoid the inverse image of the original smooth locus and that the resolution is functorial for regular morphisms. The smooth and étale special cases suffice here. Normalization likewise commutes with smooth base change; see [Stacks, Lemma 37.19.3](https://stacks.math.columbia.edu/tag/07TD).

There is no need to assert that an arbitrary resolution commutes with taking individual fibres. One resolves the total family, uses generic smoothness to remove exceptional parameter values, and uses functoriality only in the explicitly constructed smooth local charts. This distinction is essential.

### 1.2. The canonical compact image

Write \(Y=Y_s\), \(Y^o=Y_s^o\), and \(B=B_s\). The ordinary and compact-support Leray identifications in degree three are correct:
\[
H^3(Y^o)=H^1(B,V),\qquad
H_c^3(Y^o)=H_c^1(B,V).
\]
There are no adjacent K3 odd-degree terms. The degree-one compact-to-ordinary comparison for the constant polarization summand is zero because \(B\) is an open subset of a rational curve.

The decomposition theorem argument also works as submitted. In the unshifted convention the relevant full-support term is \(j_*V[-2]\), and the remaining contributions to degree three are punctual. The exact sequence comparing \(j_!\) and \(j_*\), followed by the ordinary Leray edge sequence for \(j\), gives
\[
H_c^1(B,V)\twoheadrightarrow
H^1(\mathbf P^1,j_*V)\hookrightarrow H^1(B,V).
\]
The projective decomposition and semisimplicity used here are proved in [de Cataldo–Migliorini, Theorem 2.1.1](https://arxiv.org/pdf/math/0306030#page=7). The nonuniqueness of the derived splitting is not a problem; the two actual maps \(\mu,\rho\) specify the cohomological summands.

There is an even shorter proof in this particular setting.

Restriction gives an injection
\[
H^1(Y)\hookrightarrow H^1(Y^o)=H^1(B).
\]
The injection follows from purity in degree one, or from the surjection on fundamental groups for a dense open immersion into a smooth variety. The left side is pure of weight one, whereas the right side is pure of weight two since the completed base is a sphere. Therefore \(H^1(Y)=0\).

Consequently the whole of \(H^3(Y)\) is primitive, and its Poincaré pairing is a polarization up to the conventional sign. Set \(K=\ker\rho\). This is a Hodge substructure, so the pairing on \(K\) is nondegenerate. Compact-support/ordinary duality gives
\[
\operatorname{im}\mu=K^\perp.
\]
It follows immediately that
\[
H^3(Y)=\operatorname{im}\mu\oplus K,
\qquad
\rho:\operatorname{im}\mu\xrightarrow{\sim}
\operatorname{im}(\rho\mu)=C_s.
\]

This proves the canonical splitting without a decomposition theorem. The latter is still a convenient way to identify the Hodge structure with the usual intermediate-extension Hodge structure.

The Hodge functoriality of \(C_s(a)\) is legitimate. The coefficient system is a polarizable geometric variation, and \(a\) is a morphism of that variation, not just a Hodge map at one isolated fibre. [Saito, Theorems 1.3 and 1.4](https://arxiv.org/html/1605.00435v5) give the extension with strict support and the stability theorem for projective direct images, citing respectively *Mixed Hodge Modules*, Theorem 3.21, and *Modules de Hodge polarisables*, Theorem 5.3.1.

In particular, no algebraicity of \(a\) is being smuggled into the construction of the Hodge endomorphism of \(H^3(Y_s)\).

### 1.3. Independence of the chosen compactification

The general hypothesis can be read as applying to any smooth projective compactification of the specified open family. To remove any ambiguity, insert the graph argument from IX.25.

For two such compactifications the closed graph of their birational identification restricts to the identity graph over the common open on either side. Its action commutes with restriction; its transpose gives the corresponding assertion for compact extension by duality. It therefore transports the canonical compact image isomorphically and identifies its restriction with the same parabolic class.

Conjugating a correspondence by these graph correspondences preserves the specified action and the no-leakage condition on the compact image. Uniruledness itself is birationally invariant.

## 2. Uniruled threefolds supply actual algebraic maps

The assertion in §1 that every rational Hodge endomorphism of \(H^3(Y)\) is algebraic for a smooth projective uniruled threefold is correct. It does not require a generalized Hodge conjecture.

Here is a direct argument that also simplifies the proposed use of surface Lefschetz inverses.

Resolve a generically finite dominant rational map
\[
D\times\mathbf P^1\dashrightarrow Y
\]
with \(D\) a smooth projective surface. Let \(M\) be the resulting smooth threefold and \(g:M\to Y\) the morphism of degree \(n>0\). Then
\[
g_*g^*=n\,\mathrm{id}.
\]

The projective bundle and smooth blowup formulas express \(H^3(M)\) by algebraic correspondences from
\[
H^3(D),\qquad H^1(D)(-1),\qquad
H^1(C_i)(-1)
\]
for the curve centres \(C_i\). Point centres add nothing in degree three. An explicit correspondence-level blowup decomposition, stronger than needed here, is provided by [Vial, Proposition 5.1 and Theorem 5.3](https://arxiv.org/pdf/1203.2650#page=13).

Take a smooth ample curve \(C\subset D\).

* The Gysin map \(H^1(C)(-1)\to H^3(D)\) is surjective by dual weak Lefschetz.
* The restriction \(H^1(D)\to H^1(C)\) is injective. Choose a left inverse in polarizable rational Hodge structures. That inverse is algebraic, since its Künneth class is a rational \((1,1)\)-class on \(C\times D\).

It follows by composition and \(g_*\) that there is a surjection induced by algebraic correspondences
\[
\beta:P=\bigoplus_iH^1(C_i)(-1)\twoheadrightarrow H^3(Y).
\]
Its transpose is injective by Poincaré duality, with the corresponding Tate conventions.

For a rational Hodge endomorphism \(b\) of \(H^3(Y)\), choose Hodge splittings of the surjection \(\beta\) and injection \({}^t\beta\). They supply a Hodge endomorphism \(c\) of \(P\) satisfying
\[
\beta c\,{}^t\beta=b.
\]
After removing the common Tate twist, the matrix entries of \(c\) are Hodge maps between curve \(H^1\)'s. Lefschetz \((1,1)\) on products of curves makes each entry algebraic.

Thus \(b\) is algebraic.

Applying this to
\[
b=C_s(a)\oplus 0
\quad\text{on}\quad
H^3(Y_s)=\operatorname{im}\mu\oplus K
\]
gives precisely the no-leakage correspondence required in the submission. This is stronger than obtaining an endomorphism only after projecting away the boundary.

### Spreading

The Hilbert-scheme and trace argument is correct. Rational coefficients permit a countable collection of parameter spaces for finite linear combinations of cycles. On each smooth connected stratum the cycle class is flat in the pulled-back cohomology local system, as are the specified compact image and its prescribed map. The equality is consequently either everywhere or nowhere on that stratum.

An uncountable collection of successful base points cannot be covered by countably many nondominating strata of a curve. A successful dominating stratum has a closed point over the generic point of the base, hence a finite multisection after shrinking. Trace divided by degree preserves the desired action because each branch satisfies the same equation.

In particular, the finite cover used for spreading is removed before the second moving pullback. No commutation of a convolution operation with an arbitrary finite base change is being assumed.

## 3. Compact diagonal and self-intersection

### 3.1. The local normalization at the endpoints

Let \(a\) be a zero of \(F\) of order \(m\). Choose the same local uniformizing coordinate in the two copies of the source curve so that
\[
F(w)=u^m,\qquad F(z)=v^m.
\]
Near the desired diagonal we have
\[
u^m=(x/t)v^m.
\]
The normalization is locally described by
\[
u=\lambda v,\qquad \lambda^m=x/t.
\]
As \(x/t\) is a unit, the sheets are smooth and separated étale locally. The diagonal is the sheet \(\lambda=1\) above \(x=t\).

At a pole the analogous equation is
\[
u=\lambda v,\qquad \lambda^m=t/x.
\]
Again the diagonal lies on a smooth separated sheet. These descriptions also apply at the point at infinity of the source curve, using its local parameter.

Away from the zeros and poles, the ambient space near the diagonal is smooth with transverse coordinates \(w,z\), since it is the pullback of the smooth K3 family by the regular function \(tF(w)/F(z)\). This remains true when \(F'(w)=0\).

These charts prove the asserted identification
\[
D_t\simeq X_t\times\mathbf P^1_z.
\]
No exceptional divisor introduced by the specified resolution modifies a neighbourhood of \(D_t\).

A useful precision: *the separated sheets at \(x=t\) need not be globally labelled near the entire \(x\)-line*. The calculation uses only the distinguished sheet along the diagonal, for which the ratio of the two equal local coordinates is one. This is sufficient.

### 3.2. Independent normal-bundle proof

Let
\[
S=F^{-1}(\{0,\infty\})_{\mathrm{red}}\subset\mathbf P^1.
\]
There is a natural map of line bundles on \(D_t\)
\[
N_{D_t/Z_t}\longrightarrow
\operatorname{pr}_z^*T_{\mathbf P^1},
\]
obtained by differentiating the map to the two source coordinates and then projecting to the normal of their diagonal in \(\mathbf P^1_w\times\mathbf P^1_z\).

Away from \(S\) this map is an isomorphism: \(w-z\) is an ordinary local defining equation of \(D_t\), even at an interior critical point.

At an endpoint, in the normalized coordinates above,
\[
u-v=v(\lambda-1).
\]
The defining equation of \(D_t\) is \(\lambda-1\). Thus the map on normal lines has a single simple zero at that endpoint, independently of its ramification index \(m\).

Consequently
\[
\boxed{
N_{D_t/Z_t}\simeq
\operatorname{pr}_z^*
\bigl(T_{\mathbf P^1}(-S)\bigr).
}
\]
Its degree on the projective-line factor is
\[
2-\#S=-r.
\]

This independently verifies the residual-intersection computation in §2, including the endpoint contributions and sign. It may be worth substituting this proof for the longer residual-divisor argument.

For \(k:D_t\hookrightarrow Z_t\) and \(d:D_t\to X_t\), the correspondence acts as \(k_*d^*\). The excess intersection is supported on the diagonal of \(X_t\) and equals
\[
{}^t\Gamma_t\Gamma_t
=\Delta_{X_t*}d_*
\bigl(c_1(N_{D_t/Z_t})\cap[D_t]\bigr)
=-r\Delta_{X_t}.
\]
The Cartier-divisor self-intersection convention is the one in [Stacks, §42.29, Definition 42.29.1](https://stacks.math.columbia.edu/tag/02T7).

This is a Chow-correspondence equality, not just an equality after Betti realization. There is no factor of \(e\) or of a character-group order.

For the degree-five map,
\[
F(w)=w^4(w-1),\qquad
F'(w)=w^3(5w-4),
\]
the endpoint set is \(\{0,1,\infty\}\). Hence \(r=1\), and the compact self-pairing is exactly \(-\Delta_{X_t}\).

## 4. The mixed-support Leray argument

This is the most delicate part of the proof. It is valid.

Write \(T=T_t\), \(P=P_t\), and
\[
k:Z_t^o\longrightarrow P,\qquad
p:P\longrightarrow T,\qquad q^o=pk.
\]
Let \(i:T\hookrightarrow P\) be the section \(w=z\). Its inverse image under \(k\) is \(X_t\times T\).

The relevant cohomology is
\[
\mathbf H^4(T,Rq^o_!\mathbf Q),
\]
not \(H_c^4(Z_t^o)\) and not ordinary \(H^4(Z_t^o)\).

This distinction is necessary. The full diagonal over the noncompact \(T\) is not compactly supported in both directions. It is, however, proper over \(T\), and therefore supplies precisely the relative-support lift asserted in (2).

### 4.1. Vanishing of the unwanted primitive degrees

For fixed \(s\), the map
\[
B_s\longrightarrow U,\qquad w\longmapsto sF(w)
\]
has finite-index image on fundamental groups. To see this even with ramification, remove the finite set of branch values inside \(U\) and their preimages. On the smaller opens the map is finite étale, and filling the punctures back in induces surjections on fundamental groups.

If a finite-index subgroup fixes a nonzero vector of \(H^\vee\), its finite-index normal core fixes that vector and all its monodromy translates. Their span is a finite-monodromy subrepresentation. This contradicts the assumed exclusion, also for the dual.

Since \(B_s\) is connected and noncompact,
\[
H_c^0(B_s,H)=0,\qquad
H_c^2(B_s,H)=H^0(B_s,H^\vee)^\vee(-1)=0.
\]
Thus
\[
Rp_!g^*H\simeq (R^1p_!g^*H)[-1],
\]
and
\[
\mathbf H^2(T,Rp_!g^*H)
=H^1(T,R^1p_!g^*H).
\]

The required local constancy follows after the stated shrinking in \(s\), including for the compact-support systems. Pullback to \(T\) is valid even where \(T\to W\) ramifies: these are locally trivial families of pairs pulled back by a map of parameter spaces. No smoothness of that parameter map is needed.

### 4.2. Independent proof of the coefficient Gysin, with no splitting

One can avoid the derived direct-image splitting in the submission altogether.

Put
\[
K=Rk_*\mathbf Q.
\]
Its only nonzero cohomology sheaves are
\[
\mathcal H^0K=\mathbf Q,\quad
\mathcal H^2K=g^*V,\quad
\mathcal H^4K=\mathbf Q(-2).
\]

Consider the natural morphism
\[
R\Gamma(T,Rp_!i_*i^!K)
\longrightarrow
R\Gamma(T,Rp_!K).
\tag{A}
\]
By proper base change with supports and purity, the source in degree four is
\[
H^2(X_t\times T)(-1)=V_t(-1),
\]
where \(H^1(X_t)=0\) and \(H^2(T)=0\).

Use the two hypercohomology spectral sequences induced by the canonical truncations of \(K\). On the target their second terms are
\[
E_2^{b,j}
=\mathbf H^b(T,Rp_!\mathcal H^jK).
\]
For every displayed coefficient sheaf these vanish unless \(1\le b\le3\): the compact fibre is a punctured curve in the cohomological calculation, \(R^0p_!=0\), \(R^ip_!=0\) for \(i>2\), and ordinary cohomology of the affine curve \(T\) with locally constant coefficients has degrees zero and one only.

Since \(j\) is even, in total degree four the only possibility is
\[
(b,j)=(2,2).
\]
No differential affects it. On the supported side purity gives terms
\[
H^{b-2}(T,i^*\mathcal H^jK)(-1),
\]
and again the sole degree-four term is \((2,2)\).

The map of these terms induced by (A) is exactly
\[
V_t(-1)\longrightarrow
\mathbf H^2(T,Rp_!g^*V),
\]
the section Thom morphism with local coefficients.

This identifies the geometric relative-support lift with coefficient Gysin canonically. Restricting the direct-sum decomposition \(V=\mathbf Qh\oplus H\) to the primitive input and invoking the vanishing in §4.1 gives precisely (3).

This proof also explains why the possible compact degree-two contribution of the constant polarization does not interfere: the coefficient map respects \(V=\mathbf Qh\oplus H\), and that contribution is absent on \(H\).

The derived splitting originally suggested is legitimate as well, provided it is pulled back from \(U\), as stated. It must not be inferred from an arbitrary splitting chosen independently on \(P\) and on its section.

### 4.3. The canonical subspace after compactification in \(w\)

Let \(q:Z_t^W\to T\) be the smooth proper compact family. The ordinary Leray filtration yields the natural exact sequence
\[
0\longrightarrow H^1(T,R^3q_*\mathbf Q)
\longrightarrow H^4(Z_t^W)
\longrightarrow H^0(T,R^4q_*\mathbf Q)
\longrightarrow0.
\tag{B}
\]
The same filtration applies to \(Rq^o_!\).

The relative-support Gysin on \(H_t\) belongs to the base-degree-one piece on the open side. Indeed its fibrewise degree-four component at \(z\) is the compact Gysin from the K3 fibre, whose primitive coefficient lands in \(H_c^2(B_s,H)=0\). Equivalently, this follows from the coefficient calculation above.

Naturality of Leray carries it into the canonical left-hand subspace of (B), with coefficient map
\[
R^1p_!g^*H\longrightarrow R^3q_*\mathbf Q
\]
given by the compact extension \(\mu\).

If \(G_t\) denotes the coefficient Gysin in (3), one has the precise identity
\[
\Gamma_t u|_{Z_t^W}
=\iota\, H^1(T,\mu)\,G_t(u),
\tag{C}
\]
where \(\iota\) is the inclusion in (B).

This is the key point at which the new proof improves on attempting to copy the twice-open argument of IX.25. No injectivity of \(H^1\) after a quotient by boundary residues has been invoked.

### 4.4. Relative correspondence action and equation (4)

The pulled-back cycle \(A\) over \(T\) acts as a degree-zero morphism on \(Rq_*\mathbf Q\) by the usual pullback, relative cycle class and relative proper pushforward. Its map on the left side of (B) is the coefficient action on \(H^1(T,R^3q_*\mathbf Q)\).

The closure \(\widetilde A_t\) has codimension four on \(Z_t\times Z_t\). Both projections of its restriction over \(T\) are proper; its support over the diagonal of the \(z\)-base ensures that no points from omitted fibres occur over this restriction. Proper pushforward therefore commutes with restriction as needed.

The hypothesis gives
\[
A\mu=\mu a
\]
on \(R^1p_!g^*H\), and coefficient Gysin is natural for every flat coefficient morphism. Applying these facts to (C) proves
\[
(\widetilde A_t\Gamma_t u-\Gamma_t a u)|_{Z_t^W}=0.
\]

This proves (4) without assuming that \(a\) is geometrically realized on the original K3 family.

## 5. The final boundary and variation of ramification

Set
\[
E_t=Z_t-Z_t^W,\qquad
K'_t=\ker\bigl(H^4(Z_t)\longrightarrow H^4(Z_t^W)\bigr).
\]
Localization makes \(K'_t\) a quotient of \(H^4_{E_t}(Z_t)\). Since \(Z_t\) is smooth projective of dimension four, the latter is also identified, up to the orientation/Tate convention, with \(H_4(E_t)\). This remains valid for singular and reducible supports.

The support is a disjoint union over the omitted points of the \(z\)-line. One must check triviality after a finite cover for the actual resolved supports, not merely for the reduced points of the base.

### 5.1. Fixed omitted values \(b\in\mathbf G_m-W\)

For general \(t\), the equation
\[
F(z)=t/b
\]
has distinct solutions. A finite étale cover of the parameter open labels all these roots. Near each labelled root the map
\[
(t,z)\longmapsto(t,s=t/F(z))
\]
is étale. The family is therefore locally the pullback of the fixed germ of \(\mathcal Y\to\mathbf P^1_s\) at \(b\), times the parameter.

This is valid even if \(Y_b\) is singular. In fact the full first total space \(\mathcal Y\) is smooth, and the indicated local second pullback is smooth before any additional resolution.

The only monodromy before labelling is permutation of the copies.

### 5.2. Zeros and poles

At a pole of order \(m\), choose \(v\) with \(1/F=v^m\). Then
\[
s=t v^m.
\]
After adjoining an \(m\)-th root of \(t\), replace \(v\) by \(v'=t^{1/m}v\). The equation becomes \(s=(v')^m\).

At a zero of order \(m\), choose \(v\) with \(F=v^m\). Then
\[
1/s=v^m/t.
\]
The substitution \(v'=t^{-1/m}v\) gives \(1/s=(v')^m\).

These are fixed power-base-change models of the same fixed first total space, times the new parameter. The coordinate choices are available étale locally by extracting roots of units; the root of the unit at the marked point may be fixed once and for all independently of \(t\).

Normalization and the specified functorial resolution commute with these charts. In particular the resulting analytic germs, and hence the support homology groups, are constant after extracting finitely many roots of the parameter.

This argument would not be valid for an arbitrary family of resolutions with additional varying blowup centres. The stated functorial construction is exactly what prevents this problem.

### 5.3. No missing moving boundary

The moving branch values lying over smooth \(s\in W\) are retained in \(T\). The compact family there is the smooth base change of \(\mathcal Y_W\to W\). Ramification of \(z\mapsto s\) does not cause new singular fibres of that pullback.

At the finitely many exceptional \(t\) where a moving branch meets an already omitted value \(b\), one shrinks the \(t\)-open. This does not alter the conclusion of a relative correspondence after shrinking.

A single finite étale cover, obtained by taking a common refinement of all root-labelling and parameter-root covers, therefore trivializes the support representations. This proves the asserted **finite monodromy**, rather than merely a statement about finite-order constituents of a possibly nonsplit extension.

### 5.4. End of the proof

Both terms of
\[
\widetilde A_t\Gamma_t-\Gamma_t a
\]
are morphisms of local systems in \(t\), after taking relative closures and shrinking. Equation (4) puts their difference in \(K'\). Since \(K'\) has finite monodromy and \(H\) has no finite-monodromy constituent,
\[
\operatorname{Hom}(H,K')=0.
\]
Shrinking the original parameter open does not invalidate this statement, since its fundamental group surjects onto the earlier fundamental group.

It follows that
\[
\widetilde A_t\Gamma_t|_{H_t}=\Gamma_t a.
\]
The computed compact self-intersection now gives
\[
\boxed{
-\frac1r\,{}^t\Gamma_t\widetilde A_t\Gamma_t|_{H_t}
=a.
}
\]

All three cycles can be composed relatively: their codimensions on the fibre products are respectively \(3,4,3\), and the two intermediate fourfold dimensions subtract eight. The result is a relative codimension-two correspondence on the original K3 square.

## 6. Strengthening: projected action already suffices

The no-leakage condition is sufficient for the submitted proof of equality on \(H^4(Z_t)\). It is not necessary for the resulting primitive sandwich.

Here is a proof that does not require an algebraic projector on the intermediate threefold or fourfold.

Write on \(T\)
\[
B=R^3q_*\mathbf Q=C\oplus K,
\]
where \(C=\operatorname{im}\mu\) and \(K=\ker\rho\). These are orthogonal for the fibre pairing. Suppose merely that the correspondence of §1 satisfies
\[
\operatorname{pr}_C A|_C=C(a).
\tag{D}
\]
The countable spreading argument applies to this weaker equation too.

Let \(j:Z_t^W\hookrightarrow Z_t\). Since \(K'=\ker j^*\) has finite monodromy, the flat family \(\Gamma:H(-1)\to H^4(Z_t)\) has zero pairing against \(K'\). By duality,
\[
\Gamma H\subset (K')^\perp
=\operatorname{im}\bigl(H_c^4(Z_t^W)\xrightarrow{j_!}H^4(Z_t)\bigr).
\tag{E}
\]
The same is true of \(\widetilde A\Gamma H\), since that too is a flat family of maps out of \(H\).

The forget-supports image
\[
\operatorname{im}\bigl(H_c^4(Z_t^W)\to H^4(Z_t^W)\bigr)
\]
identifies canonically with the parabolic \(H^1\) of \(B\) on \(T\). Indeed ordinary Leray has base degrees zero and one, while compact Leray has base degrees one and two. The comparison kills the compact base-degree-two term and induces precisely the compact-to-ordinary comparison on the common degree-one term.

More explicitly, the ordinary sequence is (B) and the compact sequence is
\[
0\longrightarrow H_c^2(T,R^2q_*\mathbf Q)
\longrightarrow H_c^4(Z_t^W)
\longrightarrow H_c^1(T,B)
\longrightarrow0.
\]
Their comparison proves the assertion without choosing splittings.

The pairing on the forget-supports image is computed by a compact lift of one class against the ordinary representative of the other. It is the parabolic pairing with the fibre pairing, up to a uniform Leray sign. In particular the parabolic summands for \(C\) and \(K\) are orthogonal. Classes in the kernel of the compact-to-ordinary comparison pair trivially with every class in its image.

Equation (C) puts the ordinary restriction of \(\Gamma H\) in \(H^1(T,C)\). Under (D) the ordinary restriction of
\[
R(u)=\widetilde A_t\Gamma_t u-\Gamma_t au
\]
lies in \(H^1(T,K)\). Both these restrictions are parabolic by (E). Consequently, for \(u,v\in H_t\),
\[
\langle R(u),\Gamma_t v\rangle_{Z_t}=0.
\]
Therefore
\[
\bigl\langle{}^t\Gamma_t\widetilde A_t\Gamma_tu,v\bigr\rangle
=-r\langle au,v\rangle.
\]
Nondegeneracy on the primitive cohomology gives the claimed primitive sandwich, inserting the usual algebraic primitive projector on the original K3 if desired.

There is in fact no remaining polarization component on \(H\) of this relative sandwich: such a component would be a flat map from \(H\) to a constant line and is excluded by the same monodromy hypothesis.

This strengthening is useful for comparison with IX.25. It does **not** say that (D) alone proves the stronger equality \(\widetilde A\Gamma=\Gamma a\) as classes on the entire fourfold. A nonzero first-boundary component can survive there. The compact pairing is what removes it at the final step.

### A second route to boundary orthogonality

One can even avoid functoriality of resolution for this weaker paired conclusion. Let \(N_t\) be the normalized second pullback before resolving, in the simultaneous construction. Its diagonal \(D_t\) is contained in the smooth locus just calculated. Thus purity with support on \(D_t\) defines a class
\[
\gamma^\nu:H_t(-1)\longrightarrow H^4(N_t)
\]
whose pullback to a resolution unchanged near \(D_t\) is \(\Gamma_t\).

The omitted closed fibres of \(N_t\) have finite-monodromy cohomology by the fixed power-base-change charts above, using normalization functoriality alone. Restriction of \(\gamma^\nu\) to their union is therefore zero. The relative cohomology exact sequence supplies a compact lift on the common smooth open \(Z_t^W\). Pulling back the relative class supplies (E).

For any resolution unchanged on the common open and near the diagonal, the closure of the relative correspondence and its transpose preserve the kernel of restriction, because their support lies over the diagonal of the base. Hence they preserve its orthogonal complement. The same paired proof then applies. The original functorial-resolution proof is nevertheless more direct for the stronger unpaired assertion, and I would retain it.

## 7. Comparison with IX.25

The multiplicative proof correctly avoids importing two features specific to additive character convolution.

| Issue | IX.25 | IX.32a |
|---|---|---|
| Compact test correspondence | Character-weighted sum of deck sections | One ordinary diagonal |
| Compact norm | \(-N^2\) with opposite characters | \(2-\#S=-r\) |
| Open control | Two nontrivial character conditions and a twice-open injection | Relative compact supports in \(w\), ordinary cohomology in \(z\) |
| First boundary | Reverse parabolic convolution kills its listed constituents | No such vanishing assumed |
| Last boundary | Constants and specified Kummer characters | Finite monodromy |
| Exceptional input | Constants and inverse Kummer characters | All finite-monodromy constituents excluded |

The auxiliary trace-versus-diagonal sign issue identified in the additive review never occurs here: the multiplicative normalization is established directly by compact self-intersection.

The theorem also makes no assertion that the full iterated parabolic convolution is isomorphic to the original local system. It constructs a nondegenerately paired copy sufficient for the sandwich. This is exactly the strength needed.

The exclusion of \(r=0\) is real. A rational map with precisely two distinct zeros and poles is a constant times a power of a Möbius coordinate. Its compact diagonal normal bundle has degree zero. Likewise, a constant coefficient summand cannot be handled merely by discarding the final boundary.

## 8. Checks on the degree-five quartic application

### 8.1. Parabolic rank

Here is a numerical check independent of the inversion argument.

For row I after its sign twist, the local systems on the \(w\)-line have the following moving ranks per complex rank-seven constituent:

| Location | Local transformation | Moving rank |
|---|---|---:|
| \(w=0\) | \((-A)^4\) | 4 |
| \(w=1\) | \(-A\) | 7 |
| \(w=\infty\) | \((-B^{-1})^5\) | 2 |
| Five points above \(x=1\) | \(C\) | \(5\cdot1\) |

An artificially omitted regular value contributes zero. The additional simple ramification over a smooth value contributes zero.

There are no global invariants or coinvariants by the finite-index argument. Thus the Euler characteristic formula gives
\[
\dim C_{s,\sigma}=4+7+2+5-2\cdot7=4.
\]
Over \(\mathbf Q\),
\[
\boxed{\dim C_s=12.}
\]

In particular the first parabolic part is not zero. It is of rank four over the cubic field. If the threefold is uniruled, its Hodge numbers on this part are necessarily \(h^{2,1}=h^{1,2}=6\). There is no dimension contradiction with recovering a primitive rank-21 variation by the second \(H^1\) operation.

### 8.2. Independent verification of the dangerous character choice

The sign of the local two-form exponents matters: simply reversing them can change the degree and destroy the argument. The following independent check uses the given matrix model and Higgs slopes instead of choosing a convention in the hypergeometric solution literature.

Use the active real embedding and the untwisted row I polynomials, with \(s=X+X^{-1}\),
\[
f=(X-1)X^3P(s),\quad
g=(X+1)X^3Q(s),
\]
where
\[
P(s)=s(s+1)(s-u),\quad
Q(s)=(s^2-s-1)(s+w),
\]
and \(u=2\cos(4\pi/7)\), \(w=2\cos(6\pi/7)\).

The reflection formula in IX.26 gives, for a component \(v_\lambda\) of its root vector in a simple \(A\)-eigenline,
\[
\Phi(v_\lambda,\overline{v_\lambda})
=-\frac{g(\lambda)}{\lambda f'(\lambda)}
=-\frac{Q(s)}{(s-2)P'(s)}.
\]
At \(s=0\), \(Q(0)>0\) and \(P'(0)>0\). Hence the nonreal eigenpair with exponent \(\pm1/4\) is positive, and exhausts the real positive plane.

The same determinant computation for \(A=BC\) interchanges \(f,g\); on a \(B\)-eigenline the expression is
\[
-\frac{P(s)}{(s+2)Q'(s)}.
\]
At \(s=(1+\sqrt5)/2\), \(P(s)>0\), \(Q'(s)<0\), so the positive pair is the one of exponents \(\pm1/10\). Inversion at infinity preserves this unordered pair.

Thus the possible untwisted upper characters are
\[
\alpha_0\in\{1/4,3/4\},\qquad
\alpha_\infty\in\{1/10,9/10\}.
\]
The reflection at one fixes the period line.

Take a compact cover of degree \(d_0\) killing inertia with the exact original indices \(84,2,70\). Such a cover results from the integral monodromy reduced modulo a sufficiently large prime, preserving the finitely many local orders. The extended VHS on the cover has no logarithmic poles. By the Higgs polystability theorem, in the form recalled in [Viehweg, Corollary 3.2](https://arxiv.org/pdf/0812.3350), the top line \(L\) has positive normalized degree
\[
\delta=\deg L/d_0>0
\]
and the saturated image line \(M\subset E^{1,1}\) of its nonzero Higgs map satisfies \(\deg M\le0\): the Higgs subbundle \(L\oplus M\oplus L^\vee\) has degree \(\deg M\). The resulting slope inequality and Riemann–Hurwitz give
\[
0<\delta\le\frac12-\frac1{84}-\frac1{70}<\frac12.
\]
Integrality of the upper degree \(\delta+\alpha_0+\alpha_\infty\) leaves just the two possibilities
\[
(3/4,1/10,3/20),\qquad
(3/4,9/10,7/20).
\]

The second possibility is excluded by the forced zero of the Higgs map at infinity. Indeed, with \(\alpha_\infty=9/10\), write a marked local period frame on the order-70 chart. Its components with limiting \(H^{1,1}\)-exponents \(\beta\) begin in orders congruent to
\[
70(\alpha_\infty-\beta)\pmod {70}.
\]
This follows directly from
\[
M_\infty\Omega(\zeta u)=\zeta^{70\alpha_\infty}\Omega(u)
\]
in the convention in which positive-loop parallel transport gives the deck pullback. The available \(H^{1,1}\)-exponents are
\[
1/2,\quad 1/14,\quad 13/14,\quad 3/10,\quad7/10.
\]
The least positive fractional difference is \(1/5\). The period derivative therefore vanishes to order at least \(14-1=13\) at each point over infinity. Equivalently, the first nonconstant tangent term of the projective period has order at least 14; the complementary \(H^{0,2}\)-component cannot furnish an earlier tangent term because the period is isotropic.

Including that zero divisor in the map \(L\to M\otimes\Omega^1\) improves the normalized bound to
\[
\delta\le
\frac12-\frac1{84}-\frac1{70}-\frac{13}{70}
<\frac7{20}.
\]
This excludes the second possibility.

It follows independently that the original row I characters are \(3/4,1/10\), with \(\delta=3/20\). Twisting at both endpoints gives
\[
\alpha_0=1/4,\qquad \alpha_\infty=3/5.
\]

This check uses only the explicit reflection model, positivity, the actual finite inertia orders, and the Higgs slope theorem. It agrees with the exponent computation cited in IX.32b.

### 8.3. Upper degree and plurigenus test

The upper-extension convention is the correct one. [Fujino–Fujisawa, §2.14 and Theorem 2.15](https://arxiv.org/pdf/2304.00672) uses upper residues in \((-1,0]\) and identifies \(f_*\omega_{Y/B}\) with the upper extension under the smooth-total-space, proper, generically smooth, Kähler hypotheses. They apply to a smooth projective model of this threefold.

The degree-five pullback has
\[
d=5\cdot\frac3{20}
+\{4\cdot\tfrac14\}
+\tfrac14
+\{5\cdot\tfrac35\}
=1.
\]

The Weyl arguments at the other potentially bad points are sound:

* At zero the order-21 transformation has order-three and order-seven subgroups each moving six rational dimensions, with trivial two-form character. Each subgroup is Weyl. Together they generate the entire cyclic group.
* At infinity the order-seven transformation moves six rational dimensions and has trivial character, hence is Weyl.
* At the five points above the reflection, the moving rank is three with trivial character, hence Weyl.
* The remaining interior branch is over a smooth value for general \(s\).

The distinction between a symplectic monodromy isometry and an actual automorphism of the contracted model is correctly handled. The necessary stabilizer exact sequence and separated ADE charts are given in [Alexeev–Engel, §5, Definition 5.3 and Theorem 5.5](https://arxiv.org/html/2505.22557v4#S5). For the rank-one primitive polarization the small-cone choice presents no extra obstruction.

For pure Weyl inertia, contraction removes the inertia on the polarized ADE chart. At a general smooth point of its reduced central K3 the relative dualizing generator is nonvanishing, giving correction zero. The comparison with another smooth compactification is justified by resolving the graph of the polarized identification, as explained in the previous IX.27 review.

At \(w=1\) it is enough to have \(b_1<1\), which follows from the defining property of the upper generator. No assumption about its fixed-point types is needed.

Therefore for every \(n\ge1\),
\[
P_n(Y_s)
=\max(0,1-n+\lfloor nb_1\rfloor)=0.
\]
[Miyaoka, Introduction, theorem on p. 203](https://www.numdam.org/article/CM_1988__68_2_203_0.pdf) explicitly states the equivalence of Kodaira dimension \(-\infty\) and uniruledness for complex algebraic threefolds.

Subject to the integral K3 realization in IX.32b, this supplies the geometric hypothesis of IX.32a with no residual assumption about the coniveau of a merely level-one Hodge structure.

## 9. Final assessment

The proposed inverse establishes the following conditional statement, with the stronger projected-input variant proved in §6 above:

> Let a polarized K3 variation on an open of \(\mathbf G_m\) have no finite-monodromy primitive constituent. Let \(F\) have positive total interior ramification \(r\). If the prescribed flat Hodge action on the first compact parabolic part is induced by an algebraic correspondence on very general compact threefold fibres, then the corresponding primitive action on the original K3 family is algebraic after shrinking. Uniruledness of those threefolds suffices.

For the degree-five cover in IX.32b the required correspondence is precisely
\[
-{}^t\Gamma_t\circ\widetilde A_t\circ\Gamma_t.
\]
It has no missing factor and no hidden use of an algebraic fourfold projector. A nonscalar generator of the given cubic field consequently produces the entire field action on the very general primitive cohomology of the quartic family.

This argument is genuinely distinct from transferring a Hodge similarity between polarizations. The latter remains an additional algebraicity problem for the degree-two target.

**Overall correctness:** correct.  
**Confidence:** 0.98.

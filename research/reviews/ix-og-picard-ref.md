# Referee report — `research/proofs/ix-og-picard.md`

The line references and the negative verdict concern the original submission. The [archived proof](../proofs/ix-og-picard.md) incorporates the centered-character and other corrections below.
**Verdict: incorrect as written, but the principal negative conclusions survive.** There is a factor-of-two error in the exceptional calculation. The corrected discriminant has **no exceptional square at all**. The reflexive third-character obstruction and the actual stable grid construction pass. Moreover, two independently chosen grid donors give a stable bundle with genuinely symmetric normalized character, although not the required equality.

## 1. Findings

### P1 — Correct the projective-bundle relation and remove the exceptional square

**Location:** `research/proofs/ix-og-picard.md:123–124`, affecting lines 89 and 220–222.  
**Confidence:** 1.00.

For the centered rank-two bundle \(U=U_{AB'}\), the tautological sequence has Chern roots \(-z,z\) after pullback. Consequently
\[
\operatorname{ch}_2(U)=\frac{(-z)^2+z^2}{2}=z^2,
\]
not \(2z^2\). Before centering, the same identity reads \(z^2=c_1(U)^2/4-c_2(U)\).

Write \(S_0=C_A+C_{B'}\) and \(P_0=P_{AB'}\). Applying the supplement's GRR formula with \(g=1\), hence \(s=2\), gives the corrected (6):
\[
\boxed{
 D|=-2z,\qquad z^2=-\frac1{10}S_0-P_0,\qquad
 \left(C_W(1)+\frac12D^2\right)|=\frac45 S_0 .
}
\]
Indeed \(C_W(1)|=S_0+2P_0\). The restriction-detection proof works with this corrected scalar combination.

The character computed from (4) is otherwise right. Since
\[
c_1(G)|=2\nu_++2sz,\qquad r=4s,
\]
normalization gives
\[
\beta(G)|=C_W(B)|+\frac{\ell^2|}{2r}
             +\frac{s}{5}S_0-\frac{s}{2}z^2 .
\]
But
\[
\frac{s}{5}S_0
=\frac{s}{4}\left(C_W(1)+\frac12D^2\right)|,\qquad
\frac{s}{2}z^2=\frac{s}{8}D^2|.
\]
The two exceptional squares cancel exactly. Thus the corrected (3) is
\[
\boxed{
c_1(G)=\ell-\frac r4D,\qquad
\beta(G)=C_W(B)+\frac r{16}C_W(1)+\frac{\ell^2}{2r}.
}
\]

In particular the discriminant operator **annihilates** \(D\), rather than merely preserving its line.

The necessary mixed vector in §5.1 is unchanged, but the required change of the \(D^2\)-coefficient is \(q(A_cD,D)/36\). For a single reduced-divisor quotient the forced normalized determinant is therefore
\[
-\frac13\operatorname{pr}_W A_cD+
\left(\frac{q(A_cD,D)}{36}+
\frac{k(r-k)}{2r}\right)D .
\]
Delete both occurrences of \(-r/32\) from this test.

The compression argument in §5.2 does not use the erroneous square and is unaffected.

### P2 — Specify the cohomological index in the Picard-character formula

**Location:** `research/proofs/ix-og-picard.md:43–49`.  
**Confidence:** 0.98.

The displayed signs in (2) hold for the IT-zero curve transforms actually constructed in §4. If “single-cohomology case” also includes an IT-one curve transform, the resulting positive-rank bundle has character \(r+n\theta\), not \(r-n\theta\). For example, sufficiently negatively twisting the curve line makes all its \(H^0\)'s vanish and realizes precisely this alternative. Its \(\kappa_3\) has the opposite sign. The nonvanishing obstruction is unchanged. State the formula with the cohomological index specified, or replace \(n\) by a signed coefficient.

A smaller precision at line 17: duality exchanges pure quotients with **saturated** subsheaves. For instance \(O_C(-p)\hookrightarrow O_C\) dualizes to a proper injection \(K_C\hookrightarrow K_C(p)\), not a surjection. The semistability assertion uses only saturated tests and remains correct.

## 2. Reflexive equality and the odd-character veto

The codimension-four assertion is valid, including for the twisted source.

* The matrix-algebra criterion for equality of the singular loci of \(G\) and \(\mathcal End G\) works: the determinant extends invertibly, the resulting Azumaya algebra splits analytically locally, and an idempotent summand is rank-one reflexive on a smooth local space.
* [Bando–Siu, Theorem 2(a),(c), pp. 39–40](https://people.math.harvard.edu/~siu/bando_joint_paper/index.html) explicitly permits an initially nonanalytic omitted set of locally finite real-codimension-four Hausdorff measure. The original singular locus has measure zero in that dimension. Smooth extension of the rotated Hermite–Einstein connection at a free point makes its original curvature type extend by continuity, proving equality of the singular loci for the rotations. This supplies the missing converse in the informal trianalyticity argument; compare [Verbitsky, Claim 3.16](https://arxiv.org/html/alg-geom/9712012v2#S3.SS3).
* The parallel multiplication argument is exactly supported by [Markman, Lemma 6.7 and proof](https://arxiv.org/html/1105.3223v4#S6.Thmthm7). The associated representation \((\mathbf C^r)^{\otimes r}\otimes\det^{-1}\) kills the center. Its curvature remains \(L^2\) and invariant. Its third character is \(r^r\kappa_3(G)\), since the normalized first character is zero.
* Real codimension at least eight gives injectivity of restriction in degree six by cohomology with supports. Consequently this is the same rational Hodge class on every rotation. The rotation-envelope argument then proves (1); it does not require all of \(H^6\) to be generated by \(H^2\).

The semistable argument also passes. The codimension-two hull defects are vertical by the scalar class calculation. The remaining third-character defects on a general fibre are negative effective classes. For the dual, the sign of the \(\mathcal Ext^1\) term is **positive**, since the derived dual subtracts that term. Applying the inequality to both sheaves forces equality.

### Strengthening: the fifth test also works for reflexive equality

There is a direct strengthening using [Fu–Wang–Wang–Zheng, Theorem 1.1, arXiv:2610.15803v2](https://arxiv.org/pdf/2610.15803), which states \(b_2\le23\) for smooth compact irreducible hyperkähler sixfolds.

A six-dimensional irreducible trianalytic singular component is impossible at the generic active ray. Normalize and take the finite product cover as in [Soldatenkov–Verbitsky, Theorems 1.2 and 1.12](https://arxiv.org/pdf/1409.1100). On every positive-dimensional factor the pullback of \(V\) is injective: its rational kernel is rotation-invariant, while the Kähler class restricts nontrivially. The trial's torus argument excludes a torus factor, and \(22<24\) excludes a K3 factor. The only remaining possibility in dimension six is a simple sixfold, contradicted by the cited bound.

Thus the singular locus has complex codimension at least six. Restriction is injective in degree ten, so the same representation argument proves
\[
\int_X\kappa_5(G)x_1\cdots x_5=0.
\]
This strengthening uses the recent sixfold preprint; the original third-character conclusion does not depend on it.

For ordinary semistable reflexive equality, remove the vertical codimension-two defects and the stable-hull singular loci, which now have dimension at most four and therefore miss the general fibre. In a saturated Jordan–Hölder filtration each intersection is reflexive. Inductively, when the preceding intersection is locally free, the depth lemma gives depth at least two to the next quotient at points of codimension at least three. It is already locally free in codimension two on this open. Hence the quotient equals its stable hull and the next intersection is locally free. Additivity with the common normalized first class proves the fifth fibre test for \(J\) too.

Accordingly, for the fibre character \(r+u\theta+v\theta^2\) up to line exponential, \(u=0\) is necessary even at this reflexive semistable scope. The third and fifth coefficients printed at line 51 are arithmetically correct.

## 3. The actual grid donors

I find no defect in their construction or stability proof.

The numerical checks are
\[
[Z]\cdot[C^2]=896l^2=4a,\quad N=4a,\quad n=8a,
\quad r=N(2m-1)=32at-20a.
\]
The choice of \(A_0\) through the pushforward divisor is justified by \(\operatorname{Pic}^0(S)=0\), not merely numerical equivalence on \(C\). The Koszul restriction and the two-term ideal resolution give the required lifting and point separation for large \(l\).

The nodal normalization sequence charges each node exactly once. The vertical lines lose \(N\) nodes and one prescribed point, yielding Euler characteristic \(m-1\); the horizontal ones have Euler characteristic \(m\). Hyperelliptic conjugate avoidance is precisely the condition preventing coincident oppositely oriented Abel images.

In the stability proof the useful numerical bound is
\[
\operatorname{ch}_2(B)\theta^3
\le \frac{60d(B)^2}{\operatorname{rk}B}.
\]
The constant follows from \(\theta^5=120\) and Hodge index. Half-integrality then gives the asserted nonpositivity. The determinant-ampleness argument does not assume that the Jacobian has Picard rank one. The successive point-evaluation argument is legitimate: the last stable hull of the degree-zero quotient is a flat line by [Bando–Siu, Corollary 3](https://people.math.harvard.edu/~siu/bando_joint_paper/bando2.jpg), and Fourier–Mukai identifies the resulting nonzero map with evaluation on the embedded Abel curve. High degree ensures surjectivity after every subtraction.

The inverse-transform boundary-node estimate is also valid even if different image components intersect away from the original nodes. A subsheaf supported on selected components maps trivially to every unselected component's pure pushforward. It therefore belongs to the pushforward of the line vanishing at the original boundary nodes. No assertion that the entire grid embeds is required.

Finally, the rank-two jump calculation passes, including the \(d=1\) redundancy: in that case the double dual is pulled back from the plane and has at least four sections, whereas the net determines the evaluation three-space up to basis and scalar automorphism. The incidence fibre has dimension at least three. Thus the stated codimension-three open suffices for degree four, but not by itself for degree six.

## 4. Independent exceptional check and a sharper modification veto

One can check the corrected square on the deepest exceptional fibre, and also prove local freeness there on the support model.

At \(A^{\oplus2}\), use the Cartesian étale stack-and-good-quotient model of [Davison, Theorem 5.11 and §7.2](https://arxiv.org/pdf/2106.07692). Suppress the four trace coordinates. Put \(V_4=\operatorname{Ext}^1(A,A)\), symplectic of dimension four, and \(W_3=\mathfrak{sl}_2\) with its adjoint orthogonal representation. The moment-map equations for \(a:W_3\to V_4\) are
\[
a^t\Omega a=0.
\]
The image is isotropic. The invariant quotient is the square-zero symplectic cone via the Gram tensor \(aa^t\). Its reduced-stratum blow-up is \(T^*\mathrm{LG}(2,V_4)\), by [Lehn–Sorger, §2](https://arxiv.org/pdf/math/0504182).

The stack bundle has fibre \(s\operatorname{End}(\mathbf C^2)\). On the affine étale slice a reductive-equivariant frame exists around the closed orbit, by lifting its fibre representation and shrinking by the good quotient. For each adjoint copy, vector covariants are generated over invariants by the four input vectors and their pairwise cross products, by the [special orthogonal FFT](https://arxiv.org/pdf/1612.03998), pairing with one extra vector. Reductive exactness permits restriction to the moment equations.

Let \(\mathcal L\) be the tautological Lagrangian plane. On the rank-two open those generators factor through
\[
V_4^*\oplus\bigwedge^2 V_4^*
\twoheadrightarrow\mathcal L^*\oplus\det\mathcal L^*,
\]
and identify the latter with the adjoint fibre: two vectors span the plane and their cross product spans its complement. Both torsion-free quotients of the indicated generator bundle have the same generic kernel, hence identical saturated kernels everywhere. This proves local freeness of the pullback modulo torsion. Including the scalar representation, the restriction to the deepest fibre is
\[
G|_{\mathrm{LG}}=
(\mathcal O\oplus\mathcal L^*\oplus\det\mathcal L^*)^{\oplus s}.
\]
With \(H=c_1(\det\mathcal L^*)\), one has \(D|=-2H\) and \(\operatorname{ch}_2(\mathcal L^*)=0\) by the tautological symplectic sequence. Therefore
\[
c_1(G)|=2sH,\qquad \operatorname{ch}_2(G)|=\frac{s}{2}H^2,\qquad
\beta(G)|=0.
\]
The original (3) incorrectly predicts \(sH^2/2\). This is an independent geometric check.

On \(R\) the uniform kernel hypothesis holds on the entire stack, so the preceding argument and the off-diagonal calculation give actual bundles, not merely reflexive sheaves. It makes no analogous claim across the rank-two jump locus on \(Y\).

### Strict exceptional condition

The packing bound in §5.1 is valid. With the corrected starting square it strengthens to
\[
\boxed{q(A_cD,D)<0}
\]
for any successful exceptional alteration to a nonscalar target.

Indeed remove maximal complete layers by a line twist, so \(k_0<r\). Equality in the packing bound then requires either no alteration or exactly \(k_0=r/2\), all later generic ranks zero, and an unnormalized ruling degree zero. The quotient between reflexive lattices is pure; if it is generically killed by \(I_D\), it is killed everywhere. On a general ruling the unique rank-\(r/2\) degree-zero quotient is the diagonal quotient of (4), since it kills the positive summands. Saturation identifies its kernel on the ruling open uniquely.

Its normalized determinant is \(-sz=sD|/2\). The correction in (12) is therefore
\[
\frac{s}{2}D^2-\frac r8D^2=0.
\]
So equality in the packing bound cannot introduce the required mixed term. This proves strictness.

## 5. A sharp symmetric-character construction

There is a genuine alternative to taking an endomorphism bundle of one donor.

Fix \(Z,l,t,b\), and take **two independently general sections** \(D'_1,D'_2\) of the same system in (7). Let \(G_1,G_2\) be the resulting bundles on \(R\). Then
\[
\boxed{J=G_1\otimes G_2^*}
\]
is stable near the support fibration, has nonscalar CM coefficient, and has symmetric normalized character.

Here is the stability argument, which matters because the endomorphism bundle of a single donor would split.

For a fixed general smooth \(C\), the two restrictions \(\Gamma_i\subset C^2\) are smooth integral curves. The restricted system through \(Z_C\) separates distinct nonbase points by the ideal resolution and large residual twist; at the finite base locus its generated conormal directions give smoothness. Connectedness follows from ampleness.

The maps \(\phi_i:\Gamma_i\to\widehat A\) are finite and generically one-to-one. Indeed the difference map on \(C^2\) is, up to translation, the Abel sum of \(x,\iota y\), where \(\iota\) is hyperelliptic conjugation. Its only generic ambiguity is the interchange of these points, and the general divisor is not invariant under the resulting involution.

The addition map
\[
a:\Gamma_1\times\Gamma_2\longrightarrow\widehat A,\qquad
(p,q)\longmapsto\phi_1(p)+\phi_2(q)
\]
is finite and birational onto its image:

* A positive-dimensional fibre would require the two image curves to be opposite translates. The family of image curves has dimension greater than five, since a fixed image curve has only finitely many possible source components under the generically finite difference map. Independent general choices avoid the translate orbit.
* A general four-point divisor \(x+\iota y+z+\iota w\) has distinct hyperelliptic images and \(h^0=1\), by \(K_C=4g^1_2\) and Riemann–Roch. Any further decomposition must permute these four points. Each nonidentity permutation requires at least one additional independent vanishing condition in the two independent divisor systems. Over the four-dimensional tuple space the incidence thus has relative dimension at most one for general sections, versus dimension two for the original product. Finitely many permutations do not affect generic injectivity.

Write \(M_i\) for the source lines on \(\Gamma_i\). By [Mukai's Fourier equivalence](https://doi.org/10.1017/S002776300001922X) and multiplicativity of the Poincaré kernel, the tensor product of the two Picard bundles is the transform of \(a_*(M_1\boxtimes M_2)\). This is a rank-one torsion-free sheaf on an integral projective surface, hence simple. Therefore \(G_1|_A\otimes G_2|_A\) is simple. Its endomorphism bundle is canonically isomorphic as a vector bundle to the endomorphism bundle of \(J|_A\). The latter is polystable by the Hermite–Einstein tensor construction and simple, hence stable. The supplement's uniform slope-gap argument now gives stability of \(J\) near the fibration.

The resulting fibre character is exactly
\[
\operatorname{ch}(J|_A)=(r-n\theta)(r+n\theta)
=r^2-n^2\theta^2.
\]
In particular the discriminant is positive, while both odd tests vanish.

The symmetry also holds globally on \(R\). The sections vary in one connected open parameter space; the stack bundles and the local covariant calculations above work in families, using the same equivariant frame argument with the parameter as a trivial group direction. Thus \(G_1,G_2\) have identical Chern character. It follows that \(c_1(J)=0\) and
\[
\operatorname{ch}(J)=\operatorname{ch}(G_1)\operatorname{ch}(G_1)^\vee,
\qquad \kappa_{2j+1}(J)=0.
\]
Moreover \(\beta(J)=2r\beta(G_1)\), so its CM coefficient is \(2r(b+r/16)\), nonscalar.

**Limitation:** its compression is exactly the same positive multiple of the obstructed high-twist compression. Consequently it cannot be repaired by exceptional modifications. This is a stable, symmetric-character donor, not a zero-defect witness or an RM correspondence.

## Overall assessment

The corrected result is stronger on the exceptional direction than originally claimed. The reflexive third-character veto, stable grid examples, and high-twist compression obstruction stand. The symmetric two-donor construction shows that the odd-character condition is genuinely passable by stable nonscalar bundles; the remaining problem is the degree-four equality, not the production of symmetric Picard-fibre characters.

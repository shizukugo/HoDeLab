# Referee note — exceptional modifications and interpolation on OG10

**Scope:** §§5.1, 5.3, 5.4, 6–9 of `ix-og-trial.md`, conditional on the index and transport implications.

## Verdict

The principal modification formulas, the signs in (16)–(17), the splitting lemma, and the two exhaustive semistability tests are correct, with the qualifications below. I find no nonscalar equality object satisfying the stability tests.

There are, however, several useful strengthenings:

1. The projected class on the ordered exceptional base is automatically ample in the projective setting of the note, under the indicated ruling presentation.
2. The interpolation identities imply uniqueness of a successful presentation for a fixed base scheme, considerably strengthening the fixed-locus obstruction in §8.
3. There are actual **rank-at-most-64 reflexive sheaves with any prescribed integral algebraic discriminant, including the exact nonscalar target, satisfying both complete interpolation identities and both extreme exterior-power tests**. They fail an intermediate exterior-power test. Thus even full interpolation, not merely fullness at \(D=0\), does not suffice.
4. One can strengthen the scalar assertion for trianalytic codimension-two errors on OG10 without any genericity assumption on the metric, using the known \(c_4\) formula as well as \(c_2\).
5. The latter gives additional strict mixed-direction conditions on the effective cycles in (20) and (23).

No Hodge or standard conjecture is used in these arguments.

---

## 1. Divisorial modifications

### 1.1. Exhaustiveness and formulas (11)–(12)

The equivalence in §5.1 is correct for a **fixed twist and minimal generic rank**, with the zero quotient admitted and an arbitrary preliminary line twist of the desired sheaf.

Indeed, generically the two twisted sheaves are simple modules of the same type over the division algebra, hence isomorphic. Clearing poles gives an injection into \(U\). It suffices to extend the map across codimension two, which follows from reflexivity of the target and the usual extension property for morphisms into a reflexive sheaf.

At a point of ambient codimension at least two, the depth lemma applied to
\[
0\longrightarrow V'\longrightarrow U\longrightarrow A\longrightarrow0
\]
gives depth at least one for \(A\) if both preceding terms are reflexive. Thus there are no higher-codimension associated primes. Conversely, purity of a nonzero divisorial quotient gives the depth needed for its kernel to be reflexive. These arguments work on local untwistings and do not require a reduced or normal supporting divisor.

Formula (11) follows by subtracting the two normalized discriminants after tensoring by \(P^*\). The first-class cross term has the stated minus sign. With \(P=U\) and \(A=i_*J_D\), one gets
\[
D_A=rkD,\qquad
\mathrm{ch}_2(U^*\otimes A)
 =r\,i_*\xi-\frac{rk}{2}D^2,
\]
and hence
\[
\beta(V')-\beta(U)=i_*\xi-\frac{k(r-k)}{2r}D^2.
\]

In particular the negative coefficient in (12) is genuine. It is a coefficient in a cohomological expression, not by itself an indication of the sign of the whole correction.

The one-divisor Plücker test is **not** exhaustive for all modifications whose support is set-theoretically \(D\): it tests a single quotient annihilated by the reduced divisor ideal. Arbitrary thickened and successive modifications remain covered by (11), not necessarily by (15).

### 1.2. Genuine inverse corrections and preservation of the \(F\)-block

The construction in §5.3 works. On the locally free locus of the lower-rank twisted sheaf, the failure of a general generated map to be surjective has expected codimension \(r-k+1\). Passing to the image changes nothing in the needed determinant calculation. For a twist by \(nH\) the change of \(\xi\) is \(knH|_D\), giving the claimed leading term
\[
kn\,d(D)d(H)>0.
\]

The inverse quotient has the opposite correction because its output is \(U(-D)\), whose normalized discriminant equals that of \(U\). Its input is the specially constructed reflexive kernel, not the originally prescribed donor. This distinction is essential.

The preservation of the \(F\)-block extends to nonreduced modifications supported on the exceptional divisor. Filter the quotient by powers of the divisor ideal. Every graded piece is a coherent sheaf on the reduced divisor. On \(D^\circ\), its degree-zero and degree-two characters are given by its rank and determinant, allowing divisorial torsion as part of the latter. The degree-two class lifts to \(M\) by the restriction isomorphism in §5.2. GRR therefore places the entire correction in \(D\cdot M\). The boundary omitted from \(D\) has codimension three in the ambient variety and contributes nothing in degree four.

The fibre argument is also correctly scoped. If an alteration is supported over a proper closed subset of the fibration base, its class restricts to zero on a general smooth fibre. Consequently
\[
\int_Y(\beta_{\rm out}-\beta_{\rm in})\lambda^5H^3=0.
\]
For a prescribed nonscalar \(C(a)\) satisfying (4), the right side of (5) is strictly positive. This excludes a projectively flat generic-fibre start. It also excludes correcting \(bH^2\), \(b>0\), while retaining the \(F\)-block. It does **not** prove that arbitrary vertical changes preserve the \(F\)-block: that extra condition should remain explicit.

### 1.3. The exact Plücker condition

For a fixed locally free minimal donor and one reduced-divisor modification of proper rank, the determinant prescription and Plücker test are necessary and sufficient.

The relevant determinant is the double dual of the top exterior power of the quotient on the smooth open. The absence of a divisorial zero is necessary: otherwise the section prescribes a determinant larger than that of the saturated quotient. Conversely, a generically decomposable nonzero section determines the generic quotient, also in the twisted setting by descent from a splitting field. Saturating its kernel gives the required torsion-free quotient; primitivity at the height-one points identifies the double-dual determinant with the proposed line.

The finiteness assertion concerns fixed \(k\), determinant class and donor. The Picard argument is sound: on the ordered base there is no new Picard variety from deleting the diagonal, and the rational-Chern kernel after the degree-two descent is finite. Fibre degree gives the remaining discrete parameter. On the normal projective divisor, restriction to the complement of codimension two identifies the sections with sections of a coherent reflexive extension.

This is an existence test in finite-dimensional algebraic data. It is not a boundedness result for all donors or all divisorial quotients.

### 1.4. Ruling and transverse signs

Let \(\gamma=k(r-k)/(2r)\). The forced determinant reads \(L=\gamma D-L_U\). Since \(D\cdot C=-2\),
\[
L\cdot C=-\frac{k(r-k)}r-L_U\cdot C.
\]
The bottom-\(k\) degree bound for a quotient on \(\mathbf P^1\) proves (16), including its direction.

For the mixed sign write
\[
K_0=\omega-\frac{d(D)}{q(D)}D,\qquad
q(K_0)=1-\frac{d(D)^2}{q(D)}>0.
\]
For a nonscalar \(a\) satisfying (4),
\[
q(A_aD,D)-a_0q(D)
 =\sum_{i=1,2}(a_i-a_0)q(D_i)>0.
\]
Because \(q(D)<0\) and \(d(D)>0\),
\[
q(A_aD,K_0)
 =\left(a_0-\frac{q(A_aD,D)}{q(D)}\right)d(D)>0.
\]

The operator associated with \(DL_U\) is the symmetrized rank-two operator with the factor \(1/2\). Thus
\[
q(L,K_0)
 =\frac{2}{q(D)}
   \bigl(q(A_aD,K_0)-q(B_UD,K_0)\bigr).
\]
The factor \(2\) and the negative denominator are both necessary.

Polarization makes the projection-formula argument particularly transparent:
\[
\int_Y\beta(U) D K_0^7
 =\frac{2c}{9}q(K_0)^3 q(B_UD,K_0).
\]
For a donor descending as a bundle this vanishes. A successful quotient would consequently require \(q(L,K_0)<0\).

On the ordered ruling, put
\[
z=c_1(\mathcal O_{\mathbf P(\mathcal E)}(1))+
  \tfrac12c_1(\mathcal E).
\]
For the convention of lines, adjunction gives \(D|=-2z\), and \(\pi_*z=1,\ \pi_*z^2=0\). For \(L|=\ell z+\pi^*L_b\), the descended Plücker map has slope difference \(L_b K_B^7\): the correction from \(\mathrm{Sym}^{\ell}\mathcal E^*\) cancels the \(+\ell c_1(\mathcal E)/2\) in the expression for \(z\). Therefore the assumed semistability gives a nonnegative difference. The intersection identity with exact sign is
\[
\int_D L(-D)K_0^7
 =-\frac c9 q(D)q(K_0)^3q(L,K_0).
\]
Hence the conditional veto is correct.

[Markman, Theorem 1.2](https://arxiv.org/pdf/1608.05798) states stability of the modular relative extension sheaf for every symmetric product Kähler class. It does not give stability of an arbitrary \(U_B\).

For twisted \(U_B\), the tensor/exterior-power assertion needs a little care because the cited GKP theorem is stated for ordinary sheaves. One can deduce the needed statement from [Markman, Proposition 6.6](https://arxiv.org/pdf/1105.3223) and ordinary tensor semistability. For stable twisted factors the endomorphism sheaves are polystable. The endomorphism sheaf of a Hom between two factors is, reflexively, a tensor product of their endomorphism sheaves. Semistability of this endomorphism sheaf forces semistability of the Hom: an instability filtration would produce a positive-slope Hom from the bottom quotient to the top subsheaf inside its endomorphisms. Filter a semistable twisted sheaf by stable factors to obtain the assertion for its endomorphisms. Tensor powers and the characteristic-zero exterior/symmetric projectors then give the required semistability of the powers, using the same endomorphism criterion.

### 1.5. Strengthening: the ordered-base projected class is ample

In the projective situation of the note, the ampleness hypothesis on \(K_B\) can be removed once the stated ruling presentation and the contraction pullback description are in place.

Write \(f:Y\to M_v\) for the singular contraction. By [Perego–Rapagnetta, Theorem 1.7](https://arxiv.org/pdf/1008.0190), the pullback on \(H^2\) has rank 23. Its image is \(D^\perp\): every pullback has zero \(q\)-pairing with \(D\), as follows by polarizing its vanishing top intersection against \(D\), and dimensions agree. Thus \(K_0=f^*\bar K\). Its restriction to the ordered base is symmetric, of the form
\[
K_B=h\boxplus h
\]
because \(H^1(M')=0\).

Choose an ample class \(\bar A\) downstairs. Its ordered-base restriction is \(a\boxplus a\) with \(a\) ample (the ordered map to the stratum is finite). For sufficiently small \(\delta>0\),
\[
\omega'=\omega-\delta f^*\bar A
\]
is Kähler. On the ordered open ruling,
\[
\omega'|=\pi^*((h-\delta a)\boxplus(h-\delta a))
                +\frac{d(D)}3z.
\]
For any irreducible curve \(C'\subset M'\), choose \(x\notin C'\) and restrict the ruling to \(C'\times\{x\}\), avoiding the diagonal altogether. Its inverse image is a complete ruled surface, up to normalizing the curve. Positivity of \((\omega')^2\), together with the two projective-bundle pushforwards, gives
\[
0<\int_{\pi^{-1}(C'\times\{x\})}(\omega')^2
   =\frac{2d(D)}3(h-\delta a)\cdot C'.
\]
Thus \(h-\delta a\) is nef, and \(h\) is ample.

This does **not** prove that \(K_0\) is Kähler on the tenfold: it is orthogonal to the exceptional ruling. Nor does it establish donor descent or semistability of its base restriction.

---

## 2. Equality, HN slopes and vanishing

### 2.1. The actual scope of the one-number criterion

At a generic active ray, a semistable untwisted torsion-free \(J\) with
\[
\epsilon(\beta(J))=0,\qquad \beta(J)\notin\mathbf Q C(1)
\]
does yield a nonscalar stable reflexive hull, subject to the stated signed inequality. The stable hulls and the effective codimension-two defects have nonnegative individual defects. Equal slopes remove the numerical square terms, and genericity makes their divisor classes vanish. The scalar assertion for the effective defects is sufficient; an alternative proof is supplied in §5 below.

Genericity is substantive. At the original rank-three ray after a Picard jump, take a nonzero new rational divisor \(D'\) orthogonal to that ray, clearing its denominator. Then
\[
J=\mathcal O(D')\oplus\mathcal O(-D')
\]
is semistable there, with
\[
\beta(J)=-(D')^2,\qquad \epsilon(\beta(J))=0.
\]
Its class is not in \(\mathbf Q C(1)\), but both stable factors are lines with zero discriminant. This is a concrete counterexample to dropping genericity from the stated scalar-exclusion test.

The generic active ray is not needed for the HN square inequality, the splitting lemma, or the numerical interpolation arguments themselves.

### 2.2. The splitting lemma is valid

For each HN factor \(F_i\),
\[
2\epsilon(\mathrm{ch}_2 F_i)
 =\operatorname{rk}(F_i)\mu(F_i)^2-2\epsilon(\beta(F_i)).
\]
Summation proves (18). Its equality means every HN factor has zero defect, not that the original sheaf is semistable.

In an extension of \(B\) by \(A\) as in §6, all HN slopes lie in \([\mu(A),\mu(B)]\). The fixed-sum chord bound is sharp only when all slopes are endpoints. The square inequality forces precisely that equality and fixes the multiplicities. A kernel of positive rank in the top piece mapping to \(B\) would have slope at most \(\mu(A)\), forcing the image to have slope strictly greater than \(\mu(B)\). The top piece therefore injects into \(B\) with the same rank and degree. The determinant divisor of this injection vanishes, so it is invertible away from codimension two. The splitting extends by reflexivity of the middle term.

This justifies (19) for the zero-defect semistable reflexive sheaves specified. In particular it is a statement about \(\operatorname{Ext}^1\), not just about cohomology of an underived dual at a singular locus.

### 2.3. Cited vanishing and tensor results

[Verbitsky, Proposition 5.1 and Remark 5.3](https://arxiv.org/pdf/math/0604303) give the correct sign: negative degree implies vanishing below the middle degree. Here the middle degree is 5, not 10. The vector-bundle curvature identity is Theorem 3.6 of the same paper. Applied to a smooth projectively hyperholomorphic Hermite–Einstein bundle, only the central weight-two term survives, giving the indicated normalization of \((i-5)\mu\). No extension of this Laplacian argument across the singular set is automatic.

[Greb–Kebekus–Peternell, Theorem 4.2](https://arxiv.org/pdf/1408.4308) covers arbitrary movable curve classes on normal projective \(\mathbf Q\)-factorial varieties. Reflexive exterior powers are direct summands of the corresponding tensor powers with the required slope. The real algebraic Kähler class in the note gives a movable curve class.

---

## 3. The exhaustive tests and their interpolation consequences

### 3.1. Syzygies

The signs in (20) follow directly from
\[
\mathrm{ch}(J)=(r+1)-\mathrm{ch}(I_ZL).
\]
The contraction kernel in (21) is exactly the global sections of \(\wedge^{[j]}J(D)\), where brackets denote reflexive exterior power. One checks this away from codimension two and extends. Exterior-power semistability gives necessity; a destabilizing determinant gives sufficiency of the vanishing tests. At the slope-equality threshold for stability, only generically decomposable sections need be excluded.

For exhaustiveness, a general \(r+1\)-tuple generating \(J_0^*(mH)\) outside codimension two gives the desired dual injection. The rank-one quotient is torsion-free by the depth lemma. Negative semistability makes the resulting \(r+1\) sections independent.

At semistable equality, \(H^0(J(D))=H^1(J(D))=0\) for every \(d(D)<\ell/r\), proving the full isomorphism (22), including noneffective \(D\). The two asymptotic restriction bounds are valid as stated; for the smooth bound one takes general cuts regular on the relevant sheaves. The impossibility of the coarse \(h^0(D)\le j\) estimate applies for \(r\ge2\). For \(r=1\) the test list is empty, and such a reflexive kernel cannot be a nonscalar solution anyway.

[Coandă, Lemma 1.2](https://arxiv.org/pdf/0909.4435) is stated for a basepoint-free space. Its elementary point-evaluation argument applies to the contraction matrix here by choosing all evaluation points outside the base locus. It is not an equivalence or a necessary numerical condition.

### 3.2. Universal extensions

The sheaf \(\mathcal C=\mathcal Ext^2(\mathcal O_Z,\mathcal O)(-L)\) is the canonical module twisted by \(-L\), even when the reduced pure scheme is not Cohen–Macaulay. It is pure and generically a line on the components. Negative-degree vanishing for \(-L\) identifies the global extension space with \(H^0(\mathcal C)\).

Generation at the generic points gives the local free presentation at codimension two. At points of ambient codimension at least three, purity implies depth at least two for the ideal \(I_Z\); the extension is reflexive. The cited [Arrondo result](https://arxiv.org/pdf/math/0610015) concerns the lci, everywhere-generated case (numbered Theorem 1 in the linked version); the more general reflexive statement follows from the local argument, not from that theorem alone.

In (24), on the complement of codimension three the kernel of the \(j\)-th wedge map is
\[
L^{-1}\otimes\wedge^{j-1}W.
\]
At a good point of \(Z\), the local matrix is the direct sum of \((x,y)\) and an identity. Consequently the image consists exactly of wedges whose distinguished-coordinate coefficients vanish on \(Z\). This identifies the contraction kernel on sections, since the displayed kernel sheaf has vanishing \(H^0,H^1\) after the allowed twist. The omitted codimension-three set does not affect those two cohomology groups of line bundles. Generic-point testing works because the canonical module has no lower-dimensional associated components.

For a general \(r-1\)-tuple in a sufficiently positive twist of a reflexive sheaf, the quotient is rank-one torsion-free. The depth bound excludes embedded and extra higher-codimension components of the degeneracy scheme. Generic transversality then makes it reduced. The splitting lemma gives fullness and recovers exactly the universal extension.

Thus both constructions are exhaustive **up to line twist for reflexive semistable witnesses**. The reduction from arbitrary torsion-free witnesses first takes the stable hulls; the constructions are not literal presentations of every original nonreflexive sheaf.

### 3.3. Stronger interpolation rigidity for a fixed scheme

There is a simple strengthening of §8.

For a successful syzygy with fixed \(Z\), (22) implies
\[
H^0(I_Z L')=0\quad\text{whenever }d(L')<d(L).
\]
Indeed take \(D=L'-L\). The same argument works for equal degrees and distinct line bundles, since a nontrivial degree-zero line bundle has no sections. Consequently \(L\) is the **unique minimum-degree** line bundle with a nonzero section through the scheme. Fullness fixes \(W\), its dimension fixes the rank, and the kernel is unique.

Dually, for a successful universal extension, (25) implies
\[
H^0(\omega_Z(-L'))=0
\quad\text{whenever } d(L')>d(L),
\]
by taking \(D=L-L'\); again equality of degrees with distinct line bundles is excluded. Thus \(L\) is the **unique maximum-degree** line bundle admitting such a section. Fullness then fixes the extension up to the multiplicity-space change of basis.

For the degeneracy scheme of §8, the case \(r>n\) can therefore be excluded without a growth estimate: \(k<nm\), while the original scheme has nonzero sections of \(\omega_Z(-nmH)\). This immediately contradicts (25) for a successful rank-\(r\) replacement. The \(r<n\) negative-twist argument in the note is correct.

The restriction also covers determinants not initially assumed to be multiples of \(H\). At generic semistable equality the \(F\)-block fixes the target, so the equality in \(\operatorname{Sym}^2M\) forces \(L^2\) proportional to \(H^2\), hence \(L\) rationally proportional to \(H\). Use the primitive generator of that line if necessary.

The analogous syzygy repair is excluded as well. For the scheme from a rank-\(n\) syzygy of determinant \(-nmH\), the required equality is
\[
\frac{r+1}{r}k^2=n(n+1)m^2.
\]
For \(r<n\) there are no sections of \(I_Z(kH)\) by negative twisting of the fixed original sequence and Serre duality. For \(r>n\), \(k>nm\) contradicts the minimum-degree condition above. At equal rank fullness recovers the original kernel.

Finally, switching the sign of the construction while keeping the same cycle flips its nonscalar \(F\)-coefficient. If the original coefficient satisfies (4), its negative does not.

### 3.4. The different-donor extension criterion

The small-slope argument of §7.3 is valid. A destabilizer projecting to lower rank contradicts the hypothesis on \(B_0\); one projecting to full rank can lose at most \(mn\ell/r<\rho\) in total degree. Thus there is neither a divisorial loss in the image nor a negative-degree intersection with the donor. The saturated degree-zero intersection is a direct subsum by polystability. In a proper multiplicity pushout the extra codimension-two reflexivity assumption is genuinely useful. After that check, higher codimension is handled by depth.

The formula (26) has the correct coefficient. For \(P_0=T_Y\), the tangent class is indeed \(\tfrac32 C(1)\) by [Beckmann–Song, Proposition 4.2](https://www.math.uni-bonn.de/people/beckmann/Files/Second_Chern_class_HK.pdf).

There is a stronger necessary test at equality. Let \(Q'\) be any ordinary semistable reflexive zero-defect sheaf with \(\mu(Q')<\ell/r\). Applying \(\operatorname{Hom}(-,Q')\) to the extension and using the splitting lemma gives an isomorphism
\[
\operatorname{Hom}(P_0,Q')^{\oplus m}
 \xrightarrow{\ \sim\ }\operatorname{Ext}^1(B_0,Q').
\]
In particular the \(m\) extension classes must form a basis of \(\operatorname{Ext}^1(B_0,P_0)\), not just be independent.

For \(B_0=I_ZL,\ P_0=T_Y,\ m=1\), the necessary conditions include
\[
H^0(\omega_Z(-L))=0,\qquad
h^0(\omega_Z(-L)\otimes T_Y)=1.
\]
Here the first follows from taking \(Q'=\mathcal O\), and the second from \(Q'=T_Y\) and the smooth negative-slope vanishing. These are useful restrictions on proposed positive data.

---

## 4. Exact nonscalar data passing full interpolation but failing stability

The following strengthens the counterexample in §8. It also supplies concrete positive data for the interpolation portion of the search.

**Proposition.** For any integral algebraic codimension-two cycle class \(T_*\) on the seed, there is an ordinary reflexive sheaf \(G\) of rank at most \(64\) with
\[
c_1(G)=0,\qquad \beta(G)=T_*,
\]
such that, for every line bundle \(D\) with \(d(D)<0\),
\[
\begin{split}
&H^0(G(D))=H^1(G(D))=0,\\
&H^0(G^*(D))=H^1(G^*(D))=0,\\
&\operatorname{Ext}^1(G,\mathcal O(D))
=\operatorname{Ext}^1(G^*,\mathcal O(D))=0.
\end{split}
\]
Nevertheless \(G\) is unstable. Its two large-twist presentations satisfy **all** of (22) and (25), as well as the \(j=1\) and \(j=r-1\) injectivity conditions, but fail an intermediate wedge test.

### 4.1. Two auxiliary bundles

First construct bundles \(E_+\) and \(E_-\) of rank ten, first class zero, with
\[
\mathrm{ch}_2(E_\pm)=\pm T_*-b_\pm H^2
\]
for nonnegative integers \(b_\pm\).

Represent the desired K-class as \([A]-[B]\) of rank ten and equal zero first classes, adding a common inverse determinant as necessary. Set \(t=\operatorname{rk}B\). For sufficiently large \(k\) divisible by \(20\), a general injection \(B(-kH)\to A\) is a subbundle injection because the bad locus has codimension eleven. Twist its quotient by \(-tkH/10\). The resulting bundle has the above character with
\[
b_\pm=\frac12(t+t^2/10)k^2.
\]
The construction works independently for both signs.

We use a uniform vanishing observation: for any fixed bundle \(A_0\) and sufficiently large \(u\),
\[
H^i(A_0(-uH+D))=0\qquad (0\le i<5,\ d(D)<0).
\]
Indeed embed \(A_0\) into a sum of sufficiently positive lines with locally free cokernel, and iterate this procedure four more times. After the negative twist all line summands have negative degree. The line vanishing of §6 and the resulting exact sequences prove the assertion uniformly in \(D\). The same applies to each of finitely many fixed symmetric powers of fixed bundles.

### 4.2. Building blocks

For a sufficiently generated bundle \(F\) of rank \(s\) and \(t=4\) or \(5\), take \(s+t\) general sections. On an open \(U\) whose complement has codimension at least \(t+1\), their dual gives
\[
0\to F^*\to\mathcal O^{s+t}\to Q_t\to0.
\]
Write \(K_t(F)\) for the reflexive extension of \(\wedge^2 Q_t\). With \(C=c_1(F)\), direct exterior-power calculation gives
\[
\begin{split}
\operatorname{rk}K_t&=\binom t2,\\
c_1(K_t)&=(t-1)C,\\
\mathrm{ch}_2(K_t)&=-(t-2)\mathrm{ch}_2(F)+\frac12 C^2.
\end{split}
\]

Both \(K_t(F)\) and its dual have the three negative-twist vanishings needed above for the choices of \(F\) made below. To see this, on \(U\) their descriptions are
\[
\wedge^2Q_t,\qquad
\wedge^{t-2}Q_t\otimes(\det F)^{-1}.
\]
Use the standard exterior-power resolutions of a quotient of a trivial bundle. The terms are sums of symmetric powers of \(F^*\), with the indicated extra determinant twist for the dual.

For \(t=4\) both resolutions have length two, and restriction of the locally free terms to \(U\) preserves cohomology through degree three. For \(t=5\) the lengths are two and three, and restriction preserves cohomology through degree four. The uniform vanishing observation applies to \(F=E_\pm(uH)\) for large \(u\), and the line vanishing applies directly to \(F=\mathcal O(dH)\), \(d\ge1\). After twisting by any negative-degree \(D\), both \(H^0\) and \(H^1\) on the relevant open therefore vanish.

Reflexivity gives equality on \(H^0\) and injectivity of restriction on \(H^1\). The Ext vanishing follows separately: any extension of the reflexive block by \(\mathcal O(D)\) splits on \(U\) by the preceding \(H^1\) calculation, and the splitting extends globally by reflexivity of the middle term. Apply the same argument to the dual block.

This last step is important. Vanishing of \(H^1\) of an underived dual on the whole variety would not by itself justify the required Ext vanishing.

### 4.3. Exact cancellation

For sufficiently large \(m\), put
\[
G_0=K_4(E_-(4mH))\ \oplus\ K_5(E_+(3mH))^*.
\]
The two first classes are \(120mH\) and \(-120mH\). The second characters are respectively
\[
2T_*+(2b_-+640m^2)H^2,\qquad
-3T_*+(3b_++315m^2)H^2.
\]
Consequently \(G_0\) has rank sixteen, first class zero and
\[
\mathrm{ch}_2(G_0)=-T_*+N H^2,\qquad
N=2b_-+3b_++955m^2.
\]

For \(d>0\), the rank-twelve block
\[
W_d=K_4(\mathcal O(dH))\oplus K_4(\mathcal O(dH))^*
\]
has first class zero and second character \(-d^2H^2\). Write \(N\) as a sum of at most four nonzero squares, using the four-square theorem, omitting zero summands. Then
\[
G=G_0\oplus\bigoplus_i W_{d_i}
\]
has rank at most \(16+4\cdot12=64\), with the required exact discriminant and vanishings. It is unstable because it contains positive-degree direct summands.

### 4.4. The actual matrices

Take large \(a\) and use general sections of \(G(aH)\) to obtain the two presentations, respectively of
\[
J=G^*(-aH),\qquad B=G(aH).
\]
Their determinant parameter is \(L=raH\), where \(r=\operatorname{rk}G\). The general-section depth and transversality arguments of §7 apply without assuming semistability. Independence and fullness follow here from the established vanishings.

For any \(d(D)<a\,d(H)\), put \(D'=D-aH\). The groups \(H^0(G^*(D'))\) and \(H^1(G^*(D'))\) vanish, so (22) is an isomorphism. Also
\[
\operatorname{Hom}(G(aH),\mathcal O(D))
=\operatorname{Ext}^1(G(aH),\mathcal O(D))=0,
\]
so (25) is an isomorphism. Both top wedge tests hold because the top exterior power below the determinant is a determinant twist of \(G\), and the corresponding negative-degree \(H^0(G(D'))\) vanishes.

However \(N>0\), so there is at least one \(W_d\). Its positive rank-six summand occurs in \(G^*\) as well as \(G\), with determinant \(3dH\). Thus for sufficiently large \(a\) the divisor
\[
D=(6a-3d)H
\]
is effective with \(d(D)<6a\,d(H)\), and the determinant inclusion gives a nonzero kernel at \(j=6\) in both (21) and (24).

Taking \(T_*=C(a')\) nonscalar with signs (4) produces exact nonscalar equality, full interpolation, and both extreme tests, but no semistability. This shows that **the intermediate wedge tests really cannot be replaced by full interpolation and absence of low-degree containing divisors**.

### 4.5. Genuine scalar positive controls

For comparison, the stable bundle \(T_Y\) itself passes every test, with nonzero scalar \(\beta=\tfrac32C(1)\). Its two sufficiently large-twist presentations have actual degeneracy cycles
\[
[Z_-]_2=55m^2H^2-\tfrac32C(1),\qquad
[Z_+]=45m^2H^2+\tfrac32C(1).
\]
These give useful positive controls for both matrix constructions. They do not meet the nonscalar exclusion.

---

## 5. Stronger scalar result for trianalytic errors

The following independent argument is useful both for the equality issue and for mixed-direction tests. It does not require the rational rotation-envelope calculation.

**Claim.** Every effective trianalytic codimension-two cycle on an OG10 manifold has cohomology class in \(\mathbf Q C(1)\), for the metric for which it is trianalytic.

It suffices to work componentwise. Normalize an irreducible component and take its finite covering by a product of a hyperkähler torus and simple hyperkähler factors. The map to the tenfold is a triholomorphic immersion, by [Soldatenkov–Verbitsky, Theorems 1.2 and 1.12](https://arxiv.org/pdf/1409.1100). Write it \(f:Z'\to Y\). The top polynomial of the cover is, by (1),
\[
P(v)=\int_{Z'}f^*v^8=q(v)^3R(v)
\]
for a nonzero quadratic polynomial \(R\), absorbing constants. The rank of \(q\) is 24.

We use the established OG10 identities
\[
c_2(Y)=\tfrac32 C(1),\qquad
c_4(Y)=\tfrac{15}{16}C(1)^2
\]
from [Beckmann–Song, Proposition 4.2](https://www.math.uni-bonn.de/people/beckmann/Files/Second_Chern_class_HK.pdf).

**A factor of complex dimension two is impossible.** Write the cover as \(X\times S\) with \(\dim_\mathbf C X=6\) and \(S\) a K3 or the dimension-two torus factor. There is no \(H^1\otimes H^1\) cross term in degree two (group the whole torus factor in the decomposition). The polynomial on \(S\) is a nonzero quadratic \(R_S\) of rank at most 22, so it cannot be proportional to \(q\). Unique factorization forces the polynomial on \(X\) to be a multiple of \(q^3\).

Decompose
\[
f^*C(1)=A+B+C
\]
by bidegrees \((4,0),(2,2),(0,4)\). Put \(x=c_2(X)\), \(s=c_2(S)\), and let \(N\) be the rank-two normal bundle of the immersion. The tangent and normal sequence gives
\[
c_2(N)=\tfrac32(A+B+C)-x-s.
\]
Its \(c_4\) identity in bidegree \((6,2)\) gives
\[
\tfrac{15}{8}AB=\tfrac32xB.
\]
The \(X\)-components of \(B\) span a space containing the induced Kähler class of \(X\). Indeed contraction on the \(S\)-side by its Kähler class yields a nonzero multiple of that class on \(X\): the restriction maps respect quaternionic rotations, and the three-dimensional rotating part is the span of the three Kähler forms. Hard Lefschetz on the sixfold therefore gives \(x=\tfrac54A\).

The bidegree \((4,4)\) identity now gives
\[
\tfrac{15}{16}(2AC+B^2)=\tfrac{15}{8}AC+\tfrac14As,
\quad\text{hence}\quad B^2=\tfrac4{15}As.
\]
Integrate over \(S\). The left-hand side is four times the symmetric tensor of \(R_S\) raised using \(q^{-1}\) and pulled to \(X\); the right-hand side is proportional to the corresponding tensor of \(q\). The map from these symmetric tensors to \(H^4(X)\) is injective by polarization of the polynomial \(q^3\) on \(X\): its kernel would give
\[
\operatorname{tr}(B')q(v)+4q(B'v,v)=0
\]
for the associated operator \(B'\), and tracing forces \(B'=0\). Thus \(R_S\) is proportional to \(q\), or zero if \(S\) is a torus. Both are impossible.

**A sole torus of dimension eight is impossible.** Its tangent bundle is trivial and the normal bundle has rank two, so \(f^*c_4(Y)=0\). Thus \(f^*C(1)^2=0\), implying \(\Delta_q^2P=0\), where \(\Delta_q\) is the contraction Laplacian for \(q\). But \(\Delta_q^2\) is injective on \(q^3\) times quadratic polynomials. Decompose the quadratic into a trace-free part and a multiple of \(q\); the two resulting harmonic degrees have nonzero coefficients after the two contractions. This contradicts \(P\ne0\).

**The remaining product case is \(4+4\).** If both factors are simple, \(P\) is a square by Fujiki anyway. If there is a four-dimensional torus factor, the remaining simple fourfold contributes a square quadratic power. The other degree-four polynomial can contain at most two factors of \(q\), so this simple factor's quadratic must itself be proportional to \(q\). This is impossible because a simple hyperkähler fourfold has \(b_2\le23\) by [Guan's bound, with proof in §3.1 here](https://perso.imj-prg.fr/wp-content/uploads/sites/34/2022/01/Betti.pdf).

Finally a simple eightfold contributes a fourth power of a quadratic. In all remaining cases \(P\) is a square polynomial. Since \(q\) is irreducible, \(q^3R\) being a square forces \(R\) proportional to \(q\). Formula (1) gives the claim.

In particular this proof does not rely on any proposed sixfold Betti bound or on a theorem about *absolutely* trianalytic varieties being applicable to a merely trianalytic one.

---

## 6. Additional mixed-direction restrictions on prospective cycles

For a nonunit Kähler class \(\eta\), use the defect normalized at \(\eta/\sqrt{q(\eta)}\) and multiply by \(q(\eta)\). Write
\[
\Delta_a(\eta)=q(A_a\eta,\eta)-a_0q(\eta)
 =\sum_{i=1,2}(a_0-a_i)(-q(\eta_i)).
\]
Under the nonscalar signs (4), this is nonnegative, with equality precisely on the active summand.

For a successful syzygy or extension, set respectively
\[
t_-=\frac{r+1}{2r},\qquad t_+=\frac{r-1}{2r}.
\]
The effective cycles would satisfy
\[
[Z_-]_2=t_-L^2-C(a),\qquad
[Z_+]=t_+L^2+C(a).
\]
Wirtinger gives the following inequalities, **strict** by §5 of this review because the cycle has nonscalar \(F\)-block:
\[
\boxed{t_-q(L,\eta)^2>\Delta_a(\eta)}
\]
and
\[
\boxed{t_+q(L,\eta)^2+\Delta_a(\eta)>0.}
\]

For extensions the second inequality means that \(L^\perp\) cannot meet the active Kähler cone. Hence \(d(L)>0\) at the starting ray forces \(q(L,\eta)>0\) at every active Kähler class, not just at that ray. This also applies to the rank-one-quotient test in §7.3 after removing the scalar donor contribution.

For syzygies there is a further useful necessary condition. For any Kähler \(v\in M_\mathbf R\), vary it to \(v+u\) with \(u\in F_i\), \(-q(u)<q(v)\). These classes remain Kähler: their positive-cone component and all rational-curve pairings are unchanged in sign, by the [Huybrechts–Boucksom characterization, Theorem 3.1](https://arxiv.org/pdf/1903.04884). Choose the \(i\) with smallest \(a_i\), and let \(-q(u)\) tend to \(q(v)\). One obtains the closed-boundary inequality
\[
t_-q(L,v)^2\ \ge\
q(A_av,v)-\min(a_1,a_2)\,q(v).
\]
The strict interior inequality need not remain strict on that boundary.

Finally, for an effective codimension-two cycle, \(\int_Zp_0^8\ge0\). This follows from the top \((8,8)\)-part of the eighth power of the real part of the holomorphic symplectic form, a nonnegative multiple of the squared norm of its fourth exterior power on the regular locus. For the syzygy cycle this gives
\[
\boxed{t_-q(L)\ge 8(2a_0+a_1+a_2)>0.}
\]
In particular an isotropic determinant cannot supply a successful nonscalar syzygy of the indicated sign, even if the numerical interpolation data look favorable.

These tests do not on their own produce an equality sheaf.

---

## 7. Conclusion for the search

The exceptional-divisor method remains an exact fixed-donor test. The mixed-sign veto is stronger than a fibre-degree test, and the ordered-base projected polarization is available without an extra ampleness assumption. The outstanding geometric issue there is the actual donor restriction, especially whether it descends and is semistable.

For ordinary sheaves, the full interpolation conditions are genuinely restrictive and imply uniqueness for a fixed base scheme. Nevertheless the rank-at-most-64 construction above meets exact nonscalar equality, full interpolation and both extreme wedge tests while failing an intermediate test. The missing ingredient is therefore not merely an ability to prescribe the cycle, choose the determinant, obtain complete section spaces, or avoid low-degree containing divisors. It is control of the intermediate-rank subsheaves.

I obtain no nonscalar semistable equality object and hence no new algebraic self-correspondence on the original Picard-one K3 from these sections.

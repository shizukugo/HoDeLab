# Phase IX — Referee report on finite-monodromy K3 twists

**Verdict: correct. Confidence: 0.98.**

The principal conclusions of `ix-k3-twist.md` survive independent examination. In particular, the upper-extension sign is correct, the plurigenus formula is exact, the contracted ADE model is essential, both geometric examples work, and the two hypergeometric systems cannot yield uniruled whole-threefold moving twists after degree-two K3 realization.

I obtain three additional results:

1. The exact correction at infinity in the uniruled example is \(1/2\), so both examples have completely explicit plurigenera.
2. An independent dyadic argument strengthens the covering obstruction: the covering degree is divisible by **30 in row I and 6 in row II**. Neither system admits an uniruled whole-threefold realization even without imposing a fresh moving branch.
3. For both geometric examples the very general primitive Hodge endomorphism algebra is exactly \(\mathbf Q\), not merely unverified as to cubic RM.

These results require neither the computational minimum-index certificate in `ix-rigid-period.md` nor an algebraicity conjecture.

## 1. Upper-extension convention

The most direct reference is [Fujino–Fujisawa, §2.14 and Theorem 2.15](https://arxiv.org/pdf/2304.00672). I checked the definitions and theorem: upper residues are in \((-1,0]\), lower residues in \([0,1)\), and for a proper surjective morphism of smooth complex varieties with Kähler total space, smooth off a normal crossing divisor, \(R^qf_*\omega_{X/B}\) is the upper extension of the corresponding Hodge filtration. The report's use of Theorem 1.1(iv) and duality is also valid.

For \(t=u^m\), let \(g\) cover \(u\mapsto\zeta_m u\), and normalize an eigenframe by
\[
g^*\Omega(\zeta_m u)=\zeta_m^a\Omega(u).
\]
Then \(u^{-a}\Omega\) is invariant. It is the upper generator, not just an invariant meromorphic section.

Indeed, use a flat upstairs trivialization with cohomological monodromy eigenvectors \(v_j\) of eigenvalue \(\zeta_m^j\), and expand \(\Omega=\sum f_jv_j\). Equivariance implies
\[
f_j(\zeta_m u)=\zeta_m^{a-j}f_j(u).
\]
In the upper basis \(u^{-j}v_j\), the coefficients of \(u^{-a}\Omega\) are \(u^{j-a}f_j\), all regular, and the \(j=a\) component is nonzero at zero. This verifies primitivity and the sign even when the Hodge filtration varies.

Consequently,
\[
\deg L=\delta+\sum_p\alpha_p,\qquad \alpha_p=a_p/m_p.
\]
The sign-twist rule follows by adding \(1/2\) modulo one to these fractions. On a common cover trivializing the finite characters, the Hodge line is unchanged, hence so is \(\delta\).

A convention worth recording explicitly: if \(M\) denotes positive-loop parallel transport on cohomology, then the lifted marked period satisfies \(P(\zeta_m u)=M^{-1}P(u)\). The geometric deck map's pullback has action \(M\). Confusing these two statements would incorrectly reverse the displayed multipliers.

## 2. Actual plurigenera and uniruledness

The evaluation-divisor argument is correct and does not require semistability.

For a smooth projective model with connected K3 generic fibre,
\[
\omega_{X/B}\simeq f^*L\otimes\mathcal O_X(D)
\]
via the canonical evaluation section, with \(D\) effective and vertical. For
\[
f^*p=\sum_i m_iE_i,\qquad
b_p=\min_i\frac{\operatorname{ord}_{E_i}D}{m_i},
\]
one has \(0\le b_p<1\). Otherwise the local generator of \(L\) would be divisible by the base parameter as a section of \(f_*\omega_{X/B}\).

More precisely, the report's formula holds as a sheaf identity:
\[
f_*\omega_X^{\otimes n}
=
(\omega_B\otimes L)^{\otimes n}
\otimes\mathcal O_B\left(\sum_p\lfloor nb_p\rfloor p\right).
\]
The generic pluricanonical space is one-dimensional, so every rational section is a base rational function times the chosen generator's \(n\)-th power. Regularity requires precisely
\[
m_i\operatorname{ord}_p(h)+n\operatorname{ord}_{E_i}D\ge0
\]
for every \(i\). This also proves model independence by comparing pluricanonical pushforwards on a common smooth resolution.

For \(B=\mathbf P^1\) the exact answer is
\[
P_n(X)=
\max\left(0,\ 1+n(d-2)+\sum_p\lfloor nb_p\rfloor\right).
\]
Thus \(\kappa=-\infty,0,1\) according as \(d-2+\sum b_p\) is negative, zero or positive. In the equality case divisible \(n\) give a nonzero section.

I checked the cited [Miyaoka theorem, p. 203](https://www.numdam.org/article/CM_1988__68_2_203_0.pdf): it states the required equivalence between negative Kodaira dimension and uniruledness for complex algebraic threefolds. The use here is legitimate.

The distinction between \(b_p\) and the full canonical-bundle-formula discriminant is important. The contribution \(\alpha_p\) has already been incorporated in \(L\); adding it a second time would give an incorrect test.

## 3. Weyl contraction and quotient ages

### Contracted model

I checked the precise analytic stack statement in [Alexeev–Engel, §5, especially Definition 5.3 and Theorem 5.5](https://arxiv.org/html/2505.22557v4#S5). For the rank-one polarization used here, the local chart is indeed
\[
[U_x/W_x:\Gamma_x/W_x],
\]
and the inertia on the polarized ADE model is \(\Gamma_x/W_x\), not \(\Gamma_x\).

Let \(M\) denote integral finite monodromy fixing \(h\), and \(\tau\) its chamber-preserving representative. The lifted period extends to the interior of the polarized type-IV domain: use a bounded convex realization, removability, and the supporting-hyperplane argument at a hypothetical boundary value. Passing to \(U_x/W_x\) removes the kernel of the inertia action through the Weyl group. This gives the chart of order \(\operatorname{ord}\tau\) used in the report. Weyl elements act trivially on the limiting two-form, so the multiplier is unaffected.

One worthwhile proof insertion concerns the comparison with the given smooth model. A polarized isomorphism on the punctured disc gives a graph section of the relative Hilbert space of the product of the two projective local models, for a fixed Hilbert polynomial. At smooth K3 graph points its relative tangent space is \(H^0(T_{\mathrm{K3}})=0\). Hence it lies on a proper horizontal curve component; normalizing that component extends the graph meromorphically. One can then resolve the graph. This justifies applying birational invariance to the analytic ADE chart and the original smooth model, rather than implicitly assuming an arbitrary punctured-disc isomorphism is meromorphic.

The moving-rank inequality is correct for every power:
\[
\operatorname{rank}(\tau^j-1)\le\operatorname{rank}(M^j-1).
\]
The closed-chamber uniqueness argument on the root span proves it, while the actions agree on its orthogonal complement.

For a nonidentity finite symplectic K3 automorphism, the holomorphic Lefschetz number is 2, and each isolated fixed point contributes at least \(1/4\). Thus the topological trace on \(H^2\) is at most 6. Since the trace is at least \(22-2\operatorname{rank}(\tau-1)\), the moving rank is at least 8. The rank-three symplectic involutory monodromy is therefore necessarily Weyl whenever an integral realization exists.

### Age formula

At a central smooth point, equivariant local coordinates can be chosen with \(u\) the base coordinate. For a section
\[
h(t)(dt\wedge u^{-a}\Omega)^n
\]
its upstairs coefficient has \(u\)-order
\[
c=n(r-1-a)+r\operatorname{ord}_t h.
\]

In logarithmic coordinates its exponent vector is \((c+n,n,n)\). On a primitive quotient-lattice ray \(v\), the pluricanonical order is the pairing with this vector minus \(n\). This is the ordinary toric monomial valuation and logarithmic-volume-form calculation; compare [Mandel, §§4.1.2 and 4.6](https://math.ou.edu/~tmandel/Toric_Varieties_Notes.pdf).

For the nonzero half-open cube vector \((k/r,x,y)\), the necessary inequality is
\[
(c+n)k/r+n(x+y)\ge n.
\]
Together with the coordinate ray \(c\ge0\), this yields exactly
\[
b_p\le1-\alpha-\frac1r,\qquad
b_p\le1-\alpha-\frac{1-x-y}{k}.
\]

All primitive exceptional rays are covered by these tests: once the coefficients are nonnegative, adding nonnegative integral coordinates only increases the pairing. Testing the primitive representative also handles a nonprimitive cube vector. Smaller stabilizers are accounted for by considering the powers actually fixing the point.

Accordingly the minimum is exact on a smooth effective chart. On an ADE chart the inequalities at the smooth central locus remain necessary, but are only upper bounds without analysis of the contracted singularities. The report correctly observes this qualification.

The low-type implication and the bound \(b_p\ge1/2\) when \(0<\alpha<1/3\) and no low point exists on a smooth chart both check out. For the latter,
\[
1+\lfloor k\alpha\rfloor\le\lceil k/3\rceil\le k/2
\]
for \(k\ge2\), and the generic-point bound is also at least \(1/2\).

### Lefschetz signs

The rotated isolated-point term is
\[
\frac{(-1)^{1+\epsilon}}{4\sin(\pi x)\sin(\pi y)},
\qquad x+y=\{k\alpha\}+\epsilon
\]
for the corresponding multiplier and rotation. For the generator this gives positive contributions at high points and negative contributions at low points.

The fixed-curve term with genus \(q\) uses \(1-q\), as in [Artebani–Sarti–Taki, equations (2)–(4)](https://arxiv.org/pdf/0903.3481):
\[
-\frac{(1-q)\cos(\pi\alpha)}{2\sin^2(\pi\alpha)}.
\]
The report's bound \(N\le4c_0(1+c_0)\) follows. Contributions from exceptional loci must be deducted as actual fixed components, not inferred from the root rank.

## 4. Hypergeometric rows and local tests

I checked [Fedorov, Proposition 2.1 and Theorem 3](https://arxiv.org/pdf/1505.01704), including the convention on the exponent at infinity, and [Martin, Lemmas 3.7–3.8](https://www.journalofsingularities.com/volume23/martin.pdf), which explain the solutions-versus-horizontal-sections duality.

Sorting the full lists gives:

| Row | Top exponent at zero | Selected \(\beta\) | Top exponent at infinity | \(\delta\) |
|---|---:|---:|---:|---:|
| I | \(3/4\) | \(9/10\) | \(1/10\) | \(3/20\) |
| II | \(1/21\) | \(3/14\) | \(11/14\) | \(1/6\) |

The reflection has trivial two-form multiplier: its real negative eigenspace in the active factor has dimension one and cannot contain the two-dimensional real period plane.

The original upper degree is indeed 1. On a cover killing the finite inertia with exact local ramification orders, the compact extended VHS has weight-two Arakelov bound
\[
0<\delta\le \frac12-\frac1{m_0}-\frac1{m_\infty}<\frac12.
\]
The argument applies to the Higgs subsheaf generated by the top line, using polystability; this avoids needing irreducibility of an arbitrary pullback. See [Viehweg, Corollary 3.2 and Lemma 3.3](https://arxiv.org/pdf/0812.3350). The displayed local fractions and integrality now force \(d=1\).

The favourable twists, residual orders, and moving ranks in §4 are correct. In row II at infinity the order-four subgroup has moving rank six and trivial two-form character, hence is Weyl. The remaining order-seven automorphism has invariant rank 10 or 16. The order-seven fixed-point counts in the report agree with the checked classification table.

### Independent check that an order-21 fixed curve is not automatic

One can make this more precise using the elliptic model in [Bell et al., Example 4.5](https://arxiv.org/pdf/2204.05100):
\[
y^2=x^3+t^3(t^7+1),\quad
g(x,y,t)=(\zeta_7^3\zeta_3x,\zeta_7y,\zeta_7^3t).
\]

The minimal resolution is a K3: this is a Weierstrass model with fundamental line \(\mathcal O(2)\), with a \(D_4\) singularity at zero and \(A_2\) at infinity. The residue form \(dt\wedge dx/y\) has multiplier \(\zeta_7^5\zeta_3=\zeta_{21}\).

There is no pointwise fixed curve. Over zero, blowing up the \(D_4\) point gives the chart
\[
Y^2=t(X^3+1+t^7),\qquad X=x/t.
\]
The action on the central exceptional component is \(X\mapsto\zeta_3 X\), cyclically permuting the three remaining singular points. At infinity put \(v=1/t,\ X=v^4x,\ Y=v^6y\). The local equation becomes
\[
(Y+v\sqrt{1+v^7})(Y-v\sqrt{1+v^7})=X^3.
\]
Both exceptional curves of the \(A_2\) resolution carry nontrivial actions. The strict transforms of the special fibres also carry nontrivial actions, and the base action excludes fixed curves elsewhere.

The invariant class \(h=S+2F\), with \(S\) the section and \(F\) a fibre, is primitive big and nef with square two. The automorphism has seven isolated fixed points. Its characteristic polynomial on \(H^2\) is
\[
(X-1)^6\Phi_3^2\Phi_{21}.
\]
Indeed the primitive order-21 multiplier forces one \(\Phi_{21}\), and the dimension and topological trace then determine the other multiplicities.

The two \(A_2\) exceptional classes are fixed individually and perpendicular to \(h\). Multiplying \(g^*\) by their commuting Weyl Coxeter element changes the polynomial to
\[
(X-1)^4\Phi_3^3\Phi_{21},
\]
which is precisely the full \(H^2\) spectrum corresponding to row II at zero. Thus even the local spectrum and degree-two polarization do not force a fixed curve on the chamber-preserving model. This is not a global realization of the hypergeometric system.

## 5. Integral monodromy and a stronger finite-cover obstruction

### Original arguments

The alternating pairing on \(L/(1-g)L^\vee\) is valid. With \(U=(1-g)^{-1}\), the relation \(U+U^*=1\) gives alternation by evenness, and the radical is exactly \((1-g)L^\vee\). Consequently the group order must be a square.

The rational characteristic polynomials of the offending elements are
\[
\begin{aligned}
\mathrm I:\quad -A&:\ \Phi_2^3\Phi_6^3\Phi_4^3\Phi_{14},\\
\mathrm {II}:\quad B&:\ \Phi_2^3\Phi_4^3\Phi_{14}^2.
\end{aligned}
\]
Both give determinant 64 at \(1-g\), incompatible with absolute discriminant 2. Odd powers preserve the parity obstruction. This works at any odd ramification index and is unchanged by a scalar sign twist.

I also checked the double-cover proof in §4.2. The eigencomponent determinant identity, the single valuation-two Gram entry, irreducibility of the six-dimensional reduction under \(O,eCOCe\), and pairwise distinction of its three Frobenius constituents are correct. The integral orthogonal summand \(eL\) must be homothetic to \(eM\), so its determinant valuation cannot fit into total valuation one.

In particular this proof genuinely addresses a degree-two cover with arbitrary additional branch values, not only the cover branched at two preselected punctures.

### Fixed forms on every finite pullback

The following observation makes the field hypothesis explicit.

At each embedding the seven-dimensional system is absolutely irreducible, as follows from the simple spectrum and disjoint rank-one perturbation. The active group is infinite because it preserves an indefinite form and cannot also have an invariant definite Hermitian form by irreducibility. All conjugates are infinite.

Restriction to a finite-index normal subgroup remains irreducible: Clifford theory and primality of seven would otherwise give scalar action or seven permuted characters. In the latter case inversion has a fixed point on an odd-sized transitive orbit, so all characters are self-dual and the subgroup has finite image, a contradiction. Passage to the normal core handles nonnormal finite-index subgroups.

The three constituents remain inequivalent by their signatures and cyclic field conjugation. Hence every finite-index commutant is \(E\), and every invariant rational symmetric pairing is of the form \(\operatorname{Tr}(c\Phi)\). The same argument after completion at 2 gives the local trace-form statement.

Even if “realization” is interpreted as a realization of the underlying rational local system rather than a specified filtration, the weight-two Hodge structure cannot be changed arbitrarily. Apply the [fixed-part theorem, Milne Theorem 2.21](https://jmilne.org/math/articles/1994bP.pdf) to the endomorphism variation. The Hodge circle acts trivially on \(E\otimes\mathbf R=\mathbf R^3\) because its algebra automorphism group is finite. For two such VHS structures, the fixed Hom space splits into three real one-dimensional weight-zero Hodge structures, so is of type \((0,0)\). The underlying identification is therefore Hodge.

### Independent strengthening by odd-order projectors

Let \(K=E_2\) be the unramified cubic extension of \(\mathbf Q_2\), with integer ring \(R\). Normalize \(\Phi(v,v)=-2\). Use \(O=-B\) in I and \(O=A\) in II, and \(M=R[O]v\).

Over an unramified splitting extension, write \(v_i\) for the \(O\)-eigencomponents. The determinant identity
\[
P_{OC}(\lambda_i)=-\lambda_iP'_O(\lambda_i)\Phi(v_i,v)
\]
shows that the reciprocal-pair Gram entries are units except on the \(1\)-eigenline, whose entry has valuation two. In fact the reductions of \(P_O,P_{OC}\) overlap only at 1; \(P_{OC}(1)\) has valuation two. All the odd-order roots of \(O\) remain distinct.

Let \(v_0\) denote the \(1\)-eigencomponent, defined over \(R\) by the averaging projector. Then
\[
P=M+R(v_0/2)
\]
is \(\Phi\)-unimodular. It is stable under \(O,C\): the only extra condition is \(\Phi(v_0/2,v)\in R\), which follows immediately from the valuation-two entry. Thus it is stable under both original monodromies.

For a prospective primitive lattice \(T\) with pairing \(q_c=\operatorname{Tr}(c\Phi)\), determinant parity on \(P\) gives
\[
v_2(c)\equiv1\pmod2.
\]

Suppose a local power retains a pure order-\(p\) subgroup \(D\), for \(p=3\) or \(5\). The orthogonal projector
\[
e_D=1-\frac1p\sum_{i=0}^{p-1}D^i
\]
is integral on both \(P\) and \(T\). Let \(k=\operatorname{rank}_{\mathbf Z_2}(e_DP)\). Then
\[
v_2\det(q_c|e_DP)=k\,v_2(c).
\]

Both projected lattices are modules over the unramified ring \(\mathbf Z_2[\zeta_p]\) of degree \(p-1\), since 2 is primitive modulo 3 and 5. Their relative index exponent is divisible by \(p-1\). Consequently
\[
v_2\det(q_c|e_DT)
\equiv k\,v_2(c)\pmod{2(p-1)}.
\]
But \(e_DT\) is an integral orthogonal summand of a lattice of determinant valuation one. Its determinant valuation must be zero or one.

The actual moving ranks are:

| Row and endpoint | Pure subgroup | Moving rank \(k\) | Forced valuation residue |
|---|---:|---:|---:|
| I, zero | 3 | 6 | \(2\bmod4\) |
| I, infinity | 5 | 12 | \(4\bmod8\) |
| II, zero | 3 | 18 | \(2\bmod4\) |

Every row contradicts the permissible valuations. Therefore those prime factors must divide **every** corresponding ramification index.

The rank-three reflection at 1 must also be killed by even ramification. Indeed its negative eigenspace \(Ev\) has determinant valuation
\[
3(1+v_2(c))\equiv0\pmod2,
\]
whereas an even rank-three 2-elementary negative eigensublattice in the unimodular K3 lattice has odd determinant valuation. This proves the reflection obstruction directly, without a Cayley transform.

Combining with the original odd-ramification obstruction gives:

| Row | Every index over zero divisible by | Over 1 | Over infinity | Necessary degree divisibility |
|---|---:|---:|---:|---:|
| I | 6 | 2 | 5 | 30 |
| II | 3 | 2 | 2 | 6 |

These conditions are unaffected by sign twists or extra branching. They apply to connected covers without a Galois assumption.

For row I, Riemann–Hurwitz further implies
\[
2g(B)-2\ge N\left(-2+\frac56+\frac12+\frac45\right)
=\frac{2N}{15}.
\]
In particular even the base of a realization cannot be rational.

For row II, \(N\ge6\) implies \(N\delta\ge1\). If equality holds, the indices over zero are 3 or 6; the resulting two-form fractions are \(1/7\) or \(2/7\) before a possible sign twist, and cannot become zero by such a twist. Thus \(d>1\) also in this boundary case.

**Conclusion:** any realization of either full pulled-back primitive system, with arbitrary scalar sign twist, has \(d\ge2\). By Riemann–Roch,
\[
h^{3,0}(X)=h^0(B,K_B\otimes L)=d+g(B)-1>0.
\]
No such whole threefold is uniruled.

The much stronger proposed exact index \(600210\) in `ix-rigid-period.md` is not needed for this conclusion. I have not executed its finite enumeration and do not use that numerical output as an input.

## 6. The two geometric examples

### Common construction

The stated equivariance holds in both examples. In the twisted compactification the half-branch line is \(\mathcal O(3,4)\). With \(v=1/u\) and \(w_\infty=v^4w\), the positive generator at infinity acts by \(T^{-1}\) on the plane and \(\zeta^{4-d_0}\) on \(w_\infty\). This gives multiplier \(1/6\) at **both** endpoints in both examples.

Before twisting the half-branch line is \(\mathcal O(3,1)\). Adjunction gives relative dualizing line pulled back from \(\mathcal O(1)\). ADE fibres have crepant simultaneous resolutions after suitable base change, so the period line has upstairs degree one and normalized degree \(1/6\). Before twisting the infinity multiplier is \(2/3\); the twist changes it to \(1/6\) and introduces the fresh \(1/2\) branch. Therefore
\[
d=\frac16+\frac16+\frac16+\frac12=1.
\]
The positive normalized degree independently proves variation.

### Non-uniruled example

The two indicated cyclic sextics are smooth: on the torus the three gradient equations would force an impossible product equality, and the coordinate points are smooth. The generic pair meets transversely, including at the coordinate points where the permitted linear terms give independent gradients.

At either endpoint, the generator's cube is the deck involution. For \(k=1,2,4,5\) the projective action has three distinct eigenvalues, hence there are no fixed curves. At \(k=1,2\) a positive tangent pair cannot have sum \(k/6\). At \(k=3\) the fixed curve has total threefold age one, and \(k=4,5\) give age greater than one. The endpoint quotients are canonical.

The exact corrections are
\[
b_0=b_\infty=\frac23,\qquad b_s=0.
\]
Hence
\[
\boxed{P_n=\max(0,1-n+2\lfloor2n/3\rfloor),\quad\kappa=1.}
\]

There is a direct independent check. On the twisted upstairs double cover \(Y\),
\[
\omega_Y=\pi^*\mathcal O(0,2).
\]
The old branch surface is smooth by transversality, and the six new crossings are ordinary \(A_1\)-surface singularities times a smooth curve. The upstairs pluricanonical sections are \(u^j\eta^n\), \(0\le j\le2n\), in an affine trivialization with \(\eta=du\wedge dx\wedge dy/w\). The character of \(\eta\) is \(\zeta^2\). Counting \(j+2n\equiv0\pmod6\) gives precisely the boxed plurigenera. Canonical singularities ensure that these invariant pluriforms extend on a resolution.

### Uniruled example

The branch at zero is the line and quintic specified in the report. The intersections on the line are five transverse points for general \(q_5\), and at \(P_z\) the quadratic term \(q_2\) gives an ordinary node. The branch is otherwise smooth by Bertini. The central double plane therefore has six ADE points.

At a general point of the ramification line the generator fixes a curve in the smooth central locus, giving \(b_0=0\) regardless of the contracted singularities.

At infinity the generator has no fixed curve: it acts by \(-1\) on \(w_\infty\) above \(z=0\) and interchanges the two points above \(P_z\). Its fixed points lie above the six roots of \(q_6\) and cannot be low isolated points, since their two positive fractions cannot sum to \(1/6\). The square of the generator fixes the entire inverse image of \(z=0\) pointwise, with tangent fractions \(0,1/3\). Consequently the \(k=2\) bound is \(1/2\); all \(k\ge3\) bounds are at least \(2/3\), and the generic bound is \(2/3\). Thus exactly
\[
b_0=0,\qquad b_\infty=\frac12,\qquad b_s=0.
\]
It follows that
\[
\boxed{P_n=\max(0,1-n+\lfloor n/2\rfloor)=0\quad(n\ge1).}
\]

A direct check avoids any delicate extension assertion at the six ADE points. As in the preceding example, every downstairs pluriform pulls back to an upstairs reflexive pluriform \(p(u)\eta^n\) with \(\deg p\le2n\). Near a general point of the fixed line one can use \(u,w,y\) as coordinates. The generator acts with weights \((1,1,0)/6\), and \(\eta\) is a unit times \(du\wedge dw\wedge dy\). On the invariant chart \(t=u^6,\ a=w/u\),
\[
du\wedge dw=\frac16u^{-4}dt\wedge da.
\]
Regularity along the corresponding divisorial valuation requires \(\operatorname{ord}_0p\ge4n\), impossible for a nonzero polynomial of degree at most \(2n\). This independently confirms the vanishing of all plurigenera.

### Generic Picard number and endomorphisms

The discriminant analysis works. On the indicated open plane charts, the monomials recover both affine coordinates and give independent first jets. The permitted second jets give nondegenerate Hessians generically, including in the second family at \(z=0\) where a mixed quadratic term suffices. Generic tangency is unique because the tangent hyperplane to the discriminant recovers the evaluation point.

The exceptional coordinate-point conditions in the first family have codimension two. In the second family \(c=0\) is a distinct discriminant component with a general node at \(P_z\). Thus the nonnodal or multinodal locus has codimension at least two, and the general pencil avoids it away from the specified endpoints by the dimension argument in the report.

The two reflection orbits in the second family are genuinely linked. At \(P_z\), choose \(q_2=y^2\), \(c=0\), and a nonzero cubic coefficient \(b x^3\) in \(q_3\). The local elimination of \(y\) gives an \(A_2\) germ. Perturbing by \(ax^2\) yields critical points at \(x=0\) and
\[
x=-2a/(3b)+O(a^2),
\]
with distinct critical values. The two meridians meet the distinct discriminant components, and the distinguished vanishing cycles have intersection \(\pm1\). This follows also from the \(A_2\) lattice and stabilization calculation in [Ebeling, Example 11 and Theorem 13](https://arxiv.org/html/1905.12435v1).

The radial loop acts as \(-I\) on primitive cohomology. Since the nodal meridians generate normally, their reflecting roots span the primitive space. The connected nonorthogonality graph then proves absolute irreducibility over \(\mathbf C\), not merely rational irreducibility.

This yields the stronger generic statement
\[
\operatorname{Pic}(X)=\mathbf Zh,\qquad
\operatorname{End}_{\rm HS}(T_{\mathbf Q})=\mathbf Q.
\]
For completeness, remove the proper Hodge loci for primitive classes and for endomorphisms, using [Cattani–Deligne–Kaplan, Theorem 1.1 and Corollaries 1.2–1.3](https://arxiv.org/pdf/alg-geom/9402009). At a very general point every surviving rational Hodge endomorphism is Hodge throughout the universal cover. Their algebra \(F\) is stable under monodromy conjugation. Since there are no rational primitive \((1,1)\)-classes, evaluation on \(H^{2,0}\) embeds \(F\) in \(\mathbf C\); hence it is a field of degree dividing 21. Each generating reflection acts on \(F\) by an automorphism of order dividing two, necessarily trivial because the degree is odd. Hence \(F\) centralizes all monodromy, so \(F=\mathbf Q\) by absolute irreducibility.

The argument transfers to very general members of very general pairs by taking \(u=1\) first, as the pair-to-sextic map there is a linear isomorphism. Quadratic twisting does not change the complex fibre Hodge structures.

## 7. Consequence for the principal objective

The report correctly separates upper degree, actual plurigenera, primitive integral realization, and algebraicity of the desired operator.

The obstruction is against **uniruledness of the entire realized K3 threefold**, not against the existence of a coniveau-one descended subsystem after a large cover. The two explicit examples demonstrate that degree alone cannot resolve even the geometric question, and their very general endomorphism algebra shows that neither gives the required cubic RM cycle.

The Weyl-model qualification is indispensable. In particular, one cannot turn a fixed-point table on the limiting smooth resolution into a claim about pluricanonical extension across a contracted threefold without checking the relevant valuations.

**Recommendation:** accept the main results of `ix-k3-twist.md`, add the graph-comparison justification, the explicit second-example plurigenus, and the independent odd-prime projector obstruction above. No nonscalar algebraic correspondence on a Picard-one cubic-RM K3 has been established by these arguments.

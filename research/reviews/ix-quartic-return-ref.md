# IX.32b — Independent referee report: the quartic return

**Verdict: correct, conditional on IX.32a as requested. Confidence: 0.99.**

I found no mathematical blocker in IX.32b. Both integral realizations work on the original parameter line, including the seemingly delicate sign in row I. The degree-five pullback in row I has vanishing plurigenera and is uniruled. Consequently IX.32a produces an actual nonscalar rational algebraic correspondence on a Picard-one K3 of degree four and transcendental rank 21, and indeed a relative realization of the entire cubic field.

The result does **not** establish the analogous degree-two assertion. The comparison at the end of the proof correctly distinguishes similarity from isometry.

There are useful simplifications and independent checks:

- The discriminant sign of \(B\) in I follows immediately from \(B^{35}=-I\), without the alternating-pairing obstruction.
- The two-form characters can be recovered independently of the local hypergeometric Hodge-invariant conventions, using the invariant quadratic form and an equivariant Higgs-degree inequality.
- The pure-Weyl correction argument can be made entirely on an algebraic quotient of the compactified level family, avoiding a comparison of arbitrary analytic models.
- In fact the only possibly nonzero correction in the degree-five construction satisfies \(b_1\leq 1/2\).
- The parabolic substructure on which IX.32a first realizes multiplication has rational dimension **12**, or dimension four over \(E\).

## 1. The arithmetic realization

### 1.1. The odd unimodular lattice

Use the notation of IX.26a/b, with

\[
t^3+t^2-2t-1=0,\qquad O=\mathbf Z[t],\qquad \pi=2-t.
\]

The cubic polynomial has discriminant \(49\), is irreducible modulo 2, and \(N(\pi)=7\). The unique prime above 7 is \((\pi)\); the different is \((\pi)^2\). The determinants of the two signed rank-seven forms in the indicated root bases are

\[
-4(1+t)^2,\qquad
-4(1+3t+t^2)^2=-4t^2(1+t)^4.
\]

The factors other than 4 are units. These formulas also follow directly from the resultant determinant formula in IX.26a. In particular it is the **unscaled** trace form that should be used here.

At an odd rational prime the trace dual of \(N\) is \(\mathfrak D^{-1}N\), since the \(E\)-form is unimodular there. Consequently the trace dual of \(\pi^{-1}N\) is itself. This includes the ramified prime 7.

At 2 the sixth leading minors reduce respectively to

\[
1+t+t^2,\qquad t+t^2
\]

in \(\mathbf F_8\), both nonzero. The six-space \(P\) is unimodular and its orthogonal complement in \(N_2\) is a line of norm \(4d\), \(d\in O_2^\times\). Thus the proposed modification is exactly

\[
M_2=P\perp O_2 f,\qquad \Phi(f,f)=d.
\]

This is unimodular both over \(O_2\) and for the trace over \(\mathbf Z_2\). It is odd: on the last line the residual norm is

\[
z\longmapsto \operatorname{tr}_{\mathbf F_8/\mathbf F_2}(\bar d z^2),
\]

a nonzero \(\mathbf F_2\)-linear functional.

The local prescriptions are intrinsic in terms of \(N,\Phi\), so the patched lattice is invariant under the original generators and the scalar signs. It is an odd unimodular integral lattice of signature \((2,19)\).

### 1.2. The even sublattice and the glue

Let \(L=M^{\mathrm{even}}\). It has index two and absolute determinant four. A characteristic vector \(c\) satisfies

\[
(c,x)\equiv(x,x)\pmod 2,\qquad
(c,c)\equiv 2-19=-17\equiv-1\pmod8.
\]

The second assertion follows equally from the diagonal odd indefinite unimodular classification: all coordinates of a characteristic vector in the diagonal model are odd.

Therefore \(c/2\) belongs to \(L^\vee\), its double does not belong to \(L\), and

\[
A_L\simeq\mathbf Z/4,\qquad
q_L(c/2)=-1/4\bmod 2\mathbf Z.
\]

For \(h^2=4\), the class of \(h/4\) has discriminant value \(1/4\). The graph of the indicated anti-isometry gives an even index-four overlattice of \(L\oplus\mathbf Zh\), of determinant one and signature \((3,19)\). It is the K3 lattice.

Both original summands are primitive in the glued lattice: a class in the glue graph supported on only one of the two discriminant groups must be zero. In particular the orthogonal complement of the primitive \(h\) is exactly \(L\), not a further saturation. This is the usual discriminant-form construction of [Nikulin](https://doi.org/10.1070/IM1980v014n01ABEH001060).

The condition for an isometry of \(L\) to extend fixing \(h\) is precisely trivial action on \(A_L\).

### 1.3. The discriminant signs

The reflection \(C\) acts trivially on \(A_L\). Indeed \(e_0\) is in the leading six-space, which is even for the trace: the reduction of the \(O_2\)-pairing there is alternating. The characteristic class of \(M_2\) can therefore be represented on the orthogonal last line, fixed by \(C\). Its half generates the local discriminant group, which is the entire discriminant group.

The automorphism group of the cyclic discriminant form has order two, consisting of the signs.

In II, \(A\) has order 21 and hence trivial discriminant action. So do \(C\) and \(B=AC\).

In I there is a particularly short independent proof. From the original beta list,

\[
B^{35}=-I.
\]

This holds at all embeddings. Hence \(B\) has negative discriminant sign, since \(-I\) acts by inversion on \(\mathbf Z/4\). Equivalently, \(-B\) has odd order 35 and therefore acts trivially. Since \(C\) acts trivially, the required sign for \(A\) follows as well.

The proof in the document via the alternating pairing also checks out. In its notation \(c'=1-t-t^2\) is a conjugate of \(t\), and

\[
|\det_{\mathbf Q}(1-B)|
=|N(2(2+c'))|=8,
\]

because \(N(2+t)=1\). The proposed quotient would have order \(8/4=2\), impossible for a finite group with a perfect alternating pairing. For \(U=(1-B)^{-1}\), the identity \(U+U^*=1\) gives alternation by evenness, and the left radical is exactly \((1-B)L^\vee\). There is no missing parity hypothesis.

**Conclusion.** The triples

\[
\mathrm I:\ (-A,C,-B^{-1}),\qquad
\mathrm{II}:\ (A,C,B^{-1})
\]

are correct. Their orders at \(0,1,\infty\) are respectively

\[
(84,2,35),\qquad(21,2,28).
\]

In particular one must distinguish the new order 35 at infinity in I from the old order 70.

The quadratic twist is made on the polarized local system before K3 realization. There is no assumption of a quartic automorphism acting by \(-I\) on the primitive lattice.

## 2. Actual families on the original parameter line

I checked the period-stack and level assertions against [Di Lorenzo–Fringuelli–Vistoli, §§1.2–1.12](https://arxiv.org/pdf/2305.07574) and [Madapusi Pera, Proposition 2.11, §§4.1–4.3, Theorem 4.8 and Corollary 4.15](https://arxiv.org/pdf/1301.6326). The relevant assertions here are their characteristic-zero assertions. In particular the former describes the period group as the component-preserving discriminant kernel, and in the proof of Lemma 1.12 identifies the smooth ample stack with the root-wall complement of the period stack. The latter records the actual integral primitive Betti variation, together with its level and determinant data.

The degree-four construction satisfies their hypotheses.

1. The lattice calculation already places the original monodromy in the stabilizer of \(h\). No orbit cover is needed. The group preserves the period component because the developing period map is equivariant and its image is connected.

2. A sufficiently deep normal principal congruence subgroup is torsion-free. Passing temporarily to its inverse image in the parameter fundamental group kills all finite local inertia. The associated finite curve cover is algebraic by Riemann existence.

3. The lifted periods extend into the interior of the type-IV domain. In a bounded convex realization, removability gives an extension into the closure, and a supporting real linear functional at a putative boundary value contradicts the maximum principle.

4. The compactified curve maps algebraically to the arithmetic quotient: compose with a projective compactification and use the graph theorem/GAGA. The image remains in the open arithmetic quotient.

5. The root arrangement is locally finite on the period domain. On compact sets of positive planes the negative form on orthogonal complements uniformly bounds the Euclidean lengths of roots orthogonal to one of those planes. Thus the root-wall preimage on the compact level curve is finite unless a root is identically orthogonal.

6. No nonzero rational flat vector is identically orthogonal. The span of the period line over the universal cover is the full active seven-space by irreducibility. In an \(E\)-basis, every nonzero rational vector has nonzero projection to that active summand.

7. The level construction is equivariant for the finite change-of-marking group. Descending the family over the free parameter cover on the ample locus gives the family on the **original** open curve. Equivalently the original period map is a map to the quotient stack, not just to its coarse space. This is important: the deck action on the tautological lattice retains the indicated monodromy, not merely its projectivization.

8. A polarization section of the relative Picard functor lifts to a line bundle on this base, by the vanishing of \(H^2_{\mathrm{et}}(U,\mathbf G_m)\) for a smooth curve over an algebraically closed field; see [Stacks Project, Theorem 59.68.5](https://stacks.math.columbia.edu/tag/03RM). The resulting polarized family is projective, and thus a family of schemes.

The finite level cover here is a construction device, not a restriction on the ultimate parameter base. This is exactly where the distinction from the degree-two calculation in IX.26b matters.

### Picard number and endomorphism field

The countable rational hyperplane argument proves Picard number one for very general fibres. It does not assert that every fibre remaining after finitely many deletions has Picard number one.

There is a shorter argument for the endomorphism field, also recorded in IX.26b. At any Picard-one point \(T=H\) is simple: a proper Hodge substructure or its polarized complement would supply nonzero rational \((1,1)\)-classes. The algebra of Hodge endomorphisms acts faithfully on the one-dimensional \((2,0)\)-line, hence is a field \(K\) containing \(E\). Its degree divides 21, so it is 3 or 21. The adjoint involution is trivial on an odd-degree field, and every endomorphism is therefore self-adjoint for the positive Hodge metric. All embeddings are real. In particular \((2,0)\) and \((0,2)\) have the same \(K\)-character, impossible if \([K:\mathbf Q]=21\) and the corresponding complex eigenspaces have dimension one. Hence \(K=E\).

This actually establishes the field assertion at every Picard-one fibre of the realized variation.

The finite-constituent exclusion in IX.32a holds: the three complex constituents remain irreducible with infinite image on every finite-index subgroup. A scalar sign twist does not alter the connected monodromy. Additional punctures or finite pullbacks do not introduce an invariant or finite constituent.

### Why these are quartics

The standard K3 linear-system criterion applies. Here is a direct proof in this special case, which also avoids needing a classification of the exceptional hyperelliptic models.

Let \(\operatorname{Pic}(X)=\mathbf Zh\), \(h\) ample, \(h^2=4\). If \(h\) failed to separate a subscheme \(Z\) of length \(\ell=1\) or 2, then \(H^1(I_Z(h))\neq0\). By Serre duality there would be a nonsplit extension

\[
0\longrightarrow\mathcal O_X\longrightarrow V
\longrightarrow I_Z(h)\longrightarrow0.
\]

It is torsion-free and slope-stable. Indeed, a destabilizing rank-one subsheaf \(I_W(kh)\) has \(k\geq1\). Its nonzero composite with \(I_Z(h)\) forces \(k=1\) and \(I_W\subseteq I_Z\). The extension remains nonsplit on pulling back to \(I_W(h)\), because the quotient has finite length and its first Ext into \(\mathcal O_X\) vanishes. This excludes the lift.

Stability implies simplicity, and Serre duality then gives \(\chi(V,V)\leq2\). On the other hand Riemann–Roch gives

\[
\chi(V,V)=8+h^2-4\ell=12-4\ell\geq4,
\]

a contradiction. Thus \(h\) is very ample. Riemann–Roch and Kodaira vanishing give \(h^0(h)=4\), so it embeds \(X\) as a smooth quartic in \(\mathbf P^3\). Very ampleness is open, so the family can also be restricted to an open of embedded quartics, trivializing the rank-four bundle of sections after further shrinking.

## 3. Two-form characters, signs and degrees

### 3.1. Hypergeometric convention

I checked [Fedorov, Proposition 2.1, Remark 2.15 and Theorem 3](https://arxiv.org/pdf/1505.01704) and [Martin, Theorem 3.6 and Lemmas 3.7–3.8](https://www.journalofsingularities.com/volume23/martin.pdf). Fedorov uses the solutions convention, with \(e(\alpha_i)\) at zero and \(e(-\beta_j)\) at infinity. Martin explicitly explains the dual horizontal-sections convention, which reverses the eigenvalues **and** the Hodge grades. Reversing just one would be an error.

For the sorted full lists put

\[
p_0(\alpha_i)=\#\{\alpha\leq\alpha_i\}
-\#\{\beta\leq\alpha_i\},
\]
\[
p_\infty(\beta_j)=\#\{\alpha<\beta_j\}
-\#\{\beta<\beta_j\}.
\]

The two sets are disjoint and simple. The arrays at the active embedding are

| Row | \(p_0\) | \(p_\infty\) |
|---|---|---|
| I | \(1,0,1,1,1,1,2\) | \(1,0,1,1,1,2,1\) |
| II | \(1,2,1,1,1,1,0\) | \(2,1,1,1,1,1,0\) |

Thus the top line selects

| Row | \(\alpha_i\) | \(\beta_j\) | \(\{-\beta_j\}\) |
|---|---:|---:|---:|
| I | \(3/4\) | \(9/10\) | \(1/10\) |
| II | \(1/21\) | \(3/14\) | \(11/14\) |

The reflection fixes the period line: its negative eigenspace is negative definite and cannot contain the positive real period plane.

### 3.2. Upper extension

The most direct reference is [Fujino–Fujisawa, §2.14 and Theorem 2.15](https://arxiv.org/pdf/2304.00672). The upper residue interval is \((-1,0]\). The theorem identifies \(f_*\omega_{Y/B}\) with the upper extension of the relevant Hodge filtration for a proper surjective map of smooth complex varieties, with Kähler total space, smooth outside a normal crossing divisor in the base. The smooth projective threefold model over the curve satisfies these conditions; semistability is unnecessary.

Let \(x=u^m\), with the positive generator \(u\mapsto\zeta_m u\). If \(M\) denotes positive-loop cohomological parallel transport, then in a flat trivialization the marked period transforms by \(M^{-1}\), whereas the geometric deck map on forms acts by pullback with \(M\).

Choose an eigenframe with

\[
g^*\Omega(\zeta_m u)=\zeta_m^a\Omega(u).
\]

Then the upper frame is \(u^{-a}\Omega\), not \(u^{m-a}\Omega\). To verify primitivity even for a varying filtration, write \(\Omega=\sum f_jv_j\) in flat eigenvectors of \(M\) with eigenvalues \(\zeta_m^j\). Equivariance gives

\[
f_j(\zeta_m u)=\zeta_m^{a-j}f_j(u).
\]

In the upper basis \(u^{-j}v_j\), the coefficients of the proposed upper frame are \(u^{j-a}f_j\). These are regular, and some coefficient for \(j=a\) is nonzero at zero.

It follows that

\[
d=\deg f_*\omega_{Y/B}=\delta+\sum_p\alpha_p,
\qquad \alpha_p=a_p/m_p.
\]

A finite character twist leaves \(\delta\) unchanged on a common trivializing cover. Base change of local degree \(j\) replaces \(\alpha\) by \(\{j\alpha\}\); the orbifold degree scales by the full covering degree.

### 3.3. Orbifold degrees

On a compact cover killing precisely the finite local inertia, the variation extends without logarithmic poles. The weight-two Arakelov inequality, or Higgs polystability as in [Viehweg, Corollary 3.2 and Lemma 3.3](https://arxiv.org/pdf/0812.3350), gives

\[
0<\delta\leq
\tfrac12-\frac1{m_0}-\frac1{m_\infty}<\tfrac12.
\]

The compact cover exists by a torsion-free level on the original integral orbit lattice; one does not yet need the K3 integral realization. Positivity follows from nonconstancy.

Integrality of the upper degree before twisting therefore gives \(d=1\) in both rows, and

\[
\delta_{\mathrm I}=3/20,\qquad
\delta_{\mathrm{II}}=1/6.
\]

The row-I twist is at **both** zero and infinity, not the single favorable-endpoint twist with a fresh branch of IX.27. The resulting characters and degrees are exactly

| Row | \(\delta\) | \(\alpha_0\) | \(\alpha_1\) | \(\alpha_\infty\) |
|---|---:|---:|---:|---:|
| I | \(3/20\) | \(1/4\) | \(0\) | \(3/5\) |
| II | \(1/6\) | \(1/21\) | \(0\) | \(11/14\) |

### 3.4. Independent check avoiding the local Hodge-invariant convention

It is possible to recover these signs using only the explicit invariant form, the global Hodge numbers, and Higgs polystability. This is a useful safeguard because the conclusion depends on the sign at infinity.

For an \(A\)-eigenvalue \(\lambda=e(\alpha_i)\), the weight in the root-basis expression of IX.26a is

\[
r_\lambda=\frac{g(\lambda)}{\lambda f'(\lambda)}.
\]

The Hermitian sign of \(\Phi\) on that eigenline is the sign of \(-r_\lambda\). Express differences of roots by \(2i e^{\pi i(a+b)}\sin\pi(a-b)\). Since the sums of the alpha and beta lists are 3 and \(7/2\), the resulting sign is \((-1)^{p_0(\alpha_i)}\). Exchanging \(A,B\) and \(f,g\) gives \((-1)^{p_\infty(\beta_j)}\) on the \(B\)-eigenlines, using \(BC=A\) and the same reflection root.

Consequently the possible positive eigenpairs for the two-form are

\[
\begin{array}{c|cc}
 &0&\infty\\ \hline
\mathrm I&\{\tfrac14,\tfrac34\}&\{\tfrac1{10},\tfrac9{10}\}\\
\mathrm{II}&\{\tfrac1{21},\tfrac{20}{21}\}
 &\{\tfrac3{14},\tfrac{11}{14}\}.
\end{array}
\]

Before twisting, the ordinary Arakelov bound and integrality leave exactly two options in each row: the asserted one, and

\[
\mathrm I:\ (3/4,9/10),\quad\delta=7/20;
\qquad
\mathrm{II}:\ (20/21,11/14),\quad\delta=11/42.
\]

Both alternative orientations are impossible by the following sharpened inequality.

On the compact inertia-killing cover \(C\) of degree \(N\), write \(\lambda=E^{2,0}\) for the Hodge line and \(J\subset E^{1,1}\) for the saturation of the image of the nonzero Higgs map after removing its cotangent factor. Let \(Z\) be its zero divisor. Then

\[
\deg J=\deg\lambda-\deg K_C+\deg Z.
\]

The Higgs subbundle

\[
\lambda\oplus J\oplus E^{0,2}
\]

has degree \(\deg J\), since \(E^{0,2}\simeq\lambda^\vee\). Polystability implies \(\deg J\leq0\). Thus

\[
\delta\leq
\tfrac12-\frac1{m_0}-\frac1{m_\infty}-\frac{\deg Z}{N}.
\]

At a finite-inertia point of order \(m\), let \(\alpha\) be the two-form character and \(\gamma\) the characters of the active \((1,1)\)-space at the limit. In affine period coordinates at the limiting line, the \(\gamma\)-coordinate transforms by \(e(\alpha-\gamma)\). Hence the Higgs map vanishes to order at least

\[
m\min_\gamma\{\alpha-\gamma\}-1
\]

when these differences are nonintegral.

For the alternative I orientation at infinity, the least positive difference is \(9/10-7/10=1/5\). There are at least 13 zeros at each point of local degree 70. This would imply

\[
\delta\leq \frac12-\frac1{84}-\frac1{70}-\frac{13}{70}
=\frac{121}{420}<\frac7{20}.
\]

For the alternative II orientation at zero, the least positive difference is \(20/21-2/3=6/21\), giving at least five zeros at every point of local degree 21. This would imply

\[
\delta\leq\frac12-\frac1{21}-\frac1{28}-\frac5{21}
=\frac5{28}<\frac{11}{42}.
\]

These contradictions independently force the claimed orientations, without invoking a choice between the solutions and horizontal-sections formulas for local Hodge invariants.

## 4. The moving degree-five pullback

For

\[
F(w)=w^4(w-1),
\qquad F'(w)=w^3(5w-4),
\]

the zero partition is \((4,1)\), the pole partition \((5)\), and the only additional critical point is \(4/5\) with critical value \(-256/3125\). Its ramification multiplicity is one.

For general \(s\) the corresponding branch value of \(sF\) lies in the smooth K3 open. The pullback over that point remains smooth. The same goes for all ordinary values that have no genuine degeneration.

The upper degree in I is

\[
\begin{aligned}
d
&=5\frac3{20}
+\left\{4\frac14\right\}
+\frac14
+\left\{5\frac35\right\}\\
&=\frac34+0+\frac14+0=1.
\end{aligned}
\]

The five points over \(x=1\) have two-form character zero. All artificially deleted ordinary points have trivial local inertia.

The remaining issue is whether there are additional positive plurigenus corrections at the points whose character has become zero. The answer is no, but this requires the Weyl calculation, not merely the Hodge-line degree.

## 5. Weyl monodromy and contracted ADE fibres

### 5.1. The effective inertia group

For a limiting period \(P\), let \(R\) be the negative-definite root system perpendicular to \(P\) and \(h\). The stabilizer of the polarized period maps to the automorphisms of the polarized ADE surface with kernel the Weyl group \(W(R)\).

This is the exact sequence and local quotient description in [Alexeev–Engel, §5, Definition 5.3 and Theorem 5.5](https://arxiv.org/html/2505.22557v4#S5). Their small-cone qualification causes no difficulty for the rank-one positive polarization used here. The local chart is

\[
[U_P/W(R):\Gamma_P/W(R)],
\]

not \([U_P:\Gamma_P]\). The geometric distinction is also reflected in [Di Lorenzo–Fringuelli–Vistoli, Remark 1.9 and Lemma 1.12](https://arxiv.org/pdf/2305.07574).

The chamber-preserving representative \(\tau\) of the image lifts to the smooth minimal K3 resolution. For each power,

\[
\operatorname{rank}(\tau^j-1)
\leq \operatorname{rank}(M^j-1).
\]

On the orthogonal complement of the root span the two operators agree. On the root span, move an \(M^j\)-fixed vector by the Weyl group into the closed chosen chamber. Its representative is \(\tau^j\)-fixed, by uniqueness of the representative of a Weyl orbit in that chamber. The \(M^j\)-fixed space is therefore contained in a finite union of translates of the \(\tau^j\)-fixed space, which proves the dimension inequality.

This argument applies to powers separately. It does not assert that the original monodromy itself is induced by an automorphism of the smooth K3.

### 5.2. The symplectic bound

A nonidentity finite symplectic automorphism has only isolated fixed points. The tangent eigenvalues there are \(\lambda,\lambda^{-1}\) with \(\lambda\ne1\), so every holomorphic Lefschetz contribution is

\[
\frac1{(1-\lambda)(1-\lambda^{-1})}
=\frac1{4\sin^2(\pi x)}\geq\frac14.
\]

The holomorphic Lefschetz number for \(\mathcal O_X\) is 2. Thus there are at most eight fixed points, and topological Lefschetz gives trace at most 6 on \(H^2\). If the moving rank is \(k\), finite order gives trace at least \(22-2k\), hence \(k\geq8\).

This direct argument uses no classification of finite symplectic groups; compare the rank calculation in [Whitcher, §2](https://arxiv.org/pdf/0902.0601).

Therefore an integral period stabilizer with trivial two-form character and moving rank at most seven must be pure Weyl.

### 5.3. Every relevant power

The rational characteristic polynomials of the row-I endpoint generators after the character twist are

\[
\chi_{-A}
=\Phi_2^3\Phi_4^3\Phi_6^3\Phi_{14},
\]
\[
\chi_{-B^{-1}}
=\Phi_1^3\Phi_5^3\Phi_7.
\]

The following are the rational moving ranks, unchanged by adjoining the fixed polarization:

| Point or subgroup | Operator | Order | Moving rank | Two-form character |
|---|---|---:|---:|---:|
| \(w=0\) | \((-A)^4\) | 21 | 12 | \(0\) |
| Order-3 subgroup there | \((-A)^{28}\) | 3 | 6 | \(0\) |
| Order-7 subgroup there | \((-A)^{12}\) | 7 | 6 | \(0\) |
| \(w=\infty\) | \((-B^{-1})^5\) | 7 | 6 | \(0\) |
| Each point over \(x=1\) | \(C\) | 2 | 3 | \(0\) |

Both prime-order subgroups of the cyclic order-21 inertia at zero lie in \(W(R)\); together they generate the whole inertia. The generator itself moves twelve dimensions, so applying the rank-seven bound to it directly would indeed have been invalid. The document correctly avoids that mistake.

The infinity and reflection cases are pure Weyl directly. Thus the analysis leaves only \(w=1\) as a possible positive correction.

### 5.4. Why contracted ADE points cannot invalidate the zero correction

The argument in IX.32b, with the local-chart explanation in IX.27 and its independent review, is sound. I recommend the following algebraic formulation to make the comparison especially transparent.

Take the compactified finite Galois level cover of the parameter curve, over which the period map extends. Map its period stack to the polarized ADE stack by [Di Lorenzo–Fringuelli–Vistoli, Lemma 1.12](https://arxiv.org/pdf/2305.07574). Pull back the ADE family. The finite change-of-marking action supplies the equivariance, and the ample class lifts to a line bundle on this smooth curve. The family is projective; the quotient by the finite group is a projective model of the original family. One can resolve it without changing the smooth locus.

At a pure-Weyl place, inertia acts trivially on the entire central ADE surface. At a general smooth point of that surface, take the base coordinate \(u\) and average two fibre coordinates over the inertia. Their restrictions are still local coordinates on the central surface. This gives local coordinates in which the action is

\[
(u,y_1,y_2)\longmapsto(\zeta_m u,y_1,y_2).
\]

The quotient coordinates are \((u^m,y_1,y_2)\). In particular the central fibre downstairs is reduced and the morphism is smooth at its general point.

On the cover the upper generator, whose character here is zero, is a nonvanishing relative two-form at that point. This follows from a local smooth quasi-polarized lift and crepant contraction, or directly from the relative dualizing form on the ADE family. It descends without a zero at the general point of the reduced central fibre.

Consequently the evaluation order on this one component is zero. Any additional components introduced in resolving contracted ADE singularities have nonnegative evaluation orders on the smooth model and cannot change the minimum from zero.

This last observation is decisive: **one does not need to establish a precise quotient-age formula at the contracted singularities**. Nor does one need an equivariant simultaneous resolution of the whole family.

The quotient model and any other smooth projective model are birational over the same curve. One may compute the plurigenera on the former's resolution, or compare the local pluricanonical pushforwards via a common smooth resolution. This removes any concern about passing between an analytic local model and the given algebraic threefold.

### 5.5. A stronger bound at the remaining point

At \(w=1\), \(M=-A\) has character \(1/4\). The previous order-3 and order-7 calculation shows \(M^4\) is Weyl for this limiting period as well. The effective order divides four and is divisible by four by the character, so equals four.

On the effective chart \(x=u^4\), the upper generator is \(u^{-1}\Omega\). At the general point of the central surface the effective action is free, since its faithful order-four automorphism cannot fix a dense open pointwise. The pullback of the corresponding absolute volume form is

\[
dx\wedge u^{-1}\Omega
=4u^2\,du\wedge\Omega.
\]

The resulting component gives evaluation order two and fibre multiplicity four. Hence

\[
0\leq b_1\leq\frac12.
\]

Any extra exceptional valuations can only decrease this upper bound. The document requires only \(b_1<1\), which also follows without this computation. No assertion about the exact fixed locus is necessary.

## 6. Plurigenera and uniruledness

Let \(f:Y\to B\) be a smooth projective threefold model with K3 generic fibre, and put \(L=f_*\omega_{Y/B}\). Generic connectedness and the one-dimensional space of canonical forms imply that this is a line bundle. The evaluation map gives an effective vertical divisor \(D\) with

\[
\omega_{Y/B}=f^*L\otimes\mathcal O_Y(D).
\]

For \(f^*p=\sum_i m_i E_i\) define

\[
b_p=\min_i\frac{\operatorname{ord}_{E_i}D}{m_i}.
\]

The inequality \(0\leq b_p<1\) holds: otherwise the local generator of \(L\) could be divided by a base uniformizer and would remain a regular section, contradicting its being a generator.

For every positive \(n\), division by the \(n\)-th power of a generic relative two-form reduces a pluriform to a rational function of the base times an \(n\)-fold base canonical form. Regularity is exactly the collection of vertical inequalities. Hence

\[
f_*\omega_Y^{\otimes n}
=
(\omega_B\otimes L)^{\otimes n}
\otimes
\mathcal O_B\left(\sum_p\lfloor nb_p\rfloor p\right).
\]

On \(\mathbf P^1\),

\[
P_n(Y)=
\max\left(0,1+n(d-2)+\sum_p\lfloor nb_p\rfloor\right).
\]

There is no missing second contribution of the two-form characters: those are already incorporated in \(d\).

For the stated moving cover, \(d=1\) and only \(b_1\) can be nonzero. Thus

\[
P_n(Y_s)=\max(0,1-n+\lfloor nb_1\rfloor)=0
\qquad(n\geq1).
\]

The inequality \(b_1<1\) alone proves this; the stronger bound above gives

\[
1-n+\lfloor nb_1\rfloor
\leq1-n+\lfloor n/2\rfloor\leq0.
\]

In particular the argument proves vanishing of **all** plurigenera, not merely \(P_1\).

I checked the actual statement on [Miyaoka, *Abundance conjecture for 3-folds: case \(\nu=1\)*, p. 203](https://www.numdam.org/article/CM_1988__68_2_203_0.pdf#page=2). The introduction states the equivalence between Kodaira dimension \(-\infty\) and uniruledness for complex algebraic threefolds, combining the prior nonnegativity and minimal-model results. The applicability here is exact. The main theorem's narrower numerical-dimension-one hypothesis is **not** an extra hypothesis on that introductory characterization.

Thus the degree-five threefold is uniruled for general \(s\). The argument does not assert rationality or rational connectedness.

As a useful contrast, the same degree-five map in row II gives

\[
d=\frac56+\frac4{21}+\frac1{21}+\frac{13}{14}=2.
\]

It has \(P_1=1\) and cannot yield this uniruledness argument. Nothing in IX.32b wrongly claims that it does.

## 7. Application of IX.32a

Treating the multiplicative-return theorem as an input, all its hypotheses are met.

- The family is smooth projective over a nonempty open \(U\subset\mathbf G_m\) of the original line.
- Its primitive system \(H\) has no finite-monodromy constituent.
- The specified multiplication by \(t=2\cos(2\pi/7)\) is a rational flat Hodge endomorphism, before any algebraicity assertion.
- The chosen degree-five function has \(r=1>0\).
- The general smooth projective compactification of its moving pullback is uniruled.

There is no circular assumption that multiplication is already algebraic on the K3. It first acts functorially on the parabolic cohomology of the primitive system. The uniruledness argument of IX.32a realizes the desired map on the canonical compact image, with no leakage out of that image, and the theorem returns the operator to the K3 by the signed compact diagonal.

### Independent dimension check

The parabolic cohomology is nonzero and considerably smaller than the full rank-21 variation. Because there are no global invariants or dual invariants on the pullback, the Euler characteristic formula on the punctured sphere gives

\[
\dim_{\mathbf Q} C_s
=\sum_p\operatorname{rank}(M_p-1)-2\operatorname{rank}(H).
\]

The moving ranks are 12 at zero, 21 at \(w=1\), 6 at infinity, and 3 at each of five preimages of \(x=1\). Therefore

\[
\dim_{\mathbf Q}C_s
=12+21+6+5\cdot3-42=12.
\]

Equivalently \(\dim_E C_s=4\). Its Hodge structure has types \((2,1),(1,2)\), each of dimension six, since it embeds in a threefold's \(H^3\) with \(P_1=0\).

The function has exactly three distinct zeros and poles together, so the multiplicative inverse coefficient is

\[
-\frac1r=-1.
\]

The cycle

\[
-{}^t\Gamma_{x_0}\circ
\widetilde A_{x_0}\circ\Gamma_{x_0}
\]

therefore induces precisely \(t\), not \(-t\), a scalar multiple of \(t\), or an operator only on one complex constituent.

A relative representative on the K3 square can be cut by the relative primitive projector. With \(o=h^2/4\) one may use

\[
\pi_{\rm prim}
=\Delta_X-o\boxtimes X-X\boxtimes o-\tfrac14h\boxtimes h.
\]

Composition and rational linear combination then realize \(1,t,t^2\) and thus every element of \(E\) on the primitive cohomology after the requisite shrinking. The field relations are asserted in the induced cohomological action, not as identities of Chow correspondences modulo rational equivalence.

## 8. Exact strength of the conclusion

For a Picard-one member of the first family,

\[
H^2(X,\mathbf Q)=\mathbf Qh\oplus T,\qquad
\dim_{\mathbf Q}T=21,\qquad
\operatorname{End}_{\mathrm{HS}}(T)=E.
\]

On the degree-four cohomology of \(X\times X\), the two exterior Künneth terms are generated by points and fundamental classes. The algebraic part of \(H^2\otimes H^2\) contains the divisor product, while the mixed \(h\)-transcendental Hodge classes vanish. The remaining Hodge classes identify by the polarization with \(\operatorname{End}_{\mathrm{HS}}T=E\), all now realized by algebraic correspondences. The other cohomological degrees are accounted for by the same elementary classes and duality.

This proves the rational Hodge conjecture for the square of the very general member of the first family. In fact the same argument applies at every Picard-one point in the open where the relative correspondence is defined.

It does not by itself establish the Hodge conjecture for arbitrary self-powers, for arbitrary members of the real multiplication locus, or for the second row.

### Degree two remains separate

After clearing the row-I sign character and passing to the common finite cover, the two primitive rational variations have forms

\[
q_{\rm quartic}=\operatorname{Tr}\Phi,\qquad
q_{\rm double}=2\operatorname{Tr}\Phi.
\]

Their determinant ratio is \(2^{21}\), nonsquare in \(\mathbf Q^\times\). Equivalently the primitive integral complements have absolute determinants four and two. Hence the common rational Hodge identification is a similarity of multiplier two, not an isometry.

[Buskin, Theorem 1.1](https://arxiv.org/pdf/1510.02852) proves algebraicity of rational Hodge **isometries** of projective K3 surfaces. It supplies no mixed cycle from this comparison. A full \(H^2\) Hodge isometry between the Picard-one surfaces would also restrict to an isometry on their transcendental spaces, so enlarging to full cohomology does not circumvent the determinant obstruction.

The final conditional statement is correct. If \(Z:T_4\to T_2\) were a nonzero algebraic correspondence between the two simple transcendental structures, it would be an isomorphism. After cutting by algebraic projectors, \(Z^\dagger Z\) is an invertible algebraic endomorphism. Cayley–Hamilton expresses its inverse as a rational polynomial in itself, giving the algebraic inverse

\[
Z^{-1}=(Z^\dagger Z)^{-1}Z^\dagger.
\]

Conjugation would carry the quartic correspondence algebra to the double plane. No such \(Z\) is constructed here.

---

**Final assessment.** IX.32b is mathematically correct under its stated IX.32a input. The degree-four lattice, original-line realization, upper-extension signs, effective Weyl analysis and uniruledness implication all survive independent verification. The strongest useful editorial additions are the \(B^{35}=-I\) shortcut and the algebraic level-quotient argument at contracted ADE points. The advance is a genuine Picard-one, rank-21 algebraic cubic multiplication example at degree four, not a solution of the degree-two transfer problem.

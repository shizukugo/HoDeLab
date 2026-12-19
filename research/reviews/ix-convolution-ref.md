# Referee report — additive convolution and algebraic lifting

**Submission:** `research/proofs/ix-convolution-geometry.md`, §§1–4 and 6.

**Verdict:** The conditional lifting theorem, including equations (2)–(6), is correct. There is a sign correction to the auxiliary partial-compactification argument in §3. It does not affect the compact correspondence or its normalization. The argument does not require algebraicity of any intermediate Leray or boundary projector.

**Confidence:** 0.97.

## 1. Finding: distinguish the two trace identifications in §3

**Location:** `ix-convolution-geometry.md:82`  
**Priority:** P2. **Confidence:** 0.98.

The two adjunction maps described at the end of the paragraph are indeed dual maps. However, if the intermediate punctual proper direct image is identified with the coefficient fibre by restriction and trace, the outgoing map of the forget-supports factorization is **minus** the ordinary diagonal Gysin map, not the positive Gysin map. Equivalently, the two dual identifications of the intermediate space differ by a minus sign. The rank bound is unaffected.

Here is an explicit calculation fixing the sign without appealing to convolution conventions.

Write
\[
 B=U_x\times\mathbf P^1_s,\qquad
 T=\{x=t\},\qquad T^\circ=T-\{s=t\}.
\]
Let \(F\) be the extension of
\[
 M=L_\chi(x-s)L_{\chi^{-1}}(t-s)
\]
by zero at the two branch divisors, extended lisse at infinity and the other omitted \(s\)-points. The two branch divisors cross normally and have nontrivial individual monodromies, so this is the clean extension across those divisors. For \(r:B\to U\), proper base change gives
\[
 Rr_*F=i_{t*}k(-1)[-2],
\]
with \(k\) the coefficient field. On the special fibre the identification is restriction followed by integration on \(T^\circ\simeq\mathbf A^1\).

To calculate the outgoing map, normalize \(B\) in the two roots \(w^N=x-s,\ v^N=t-s\). This is a smooth surface, including above \(s=\infty\), by the same charts as in §2. The indicated character summand of its finite direct image is \(F\). Above \(T\) are the \(N\) curves
\[
 D_\alpha=\{w=\alpha v\}\simeq\mathbf P^1_v.
\]
The class
\[
 \gamma=\sum_\alpha\chi(\alpha)[D_\alpha]
\]
restricts on the open to the diagonal Gysin class with the submission's trivialization \(\chi(w/v)\).

Its integral on \(D_\beta\) is
\[
 \sum_\alpha\chi(\alpha)(D_\alpha\cdot D_\beta)
 =-(N-1)\chi(\beta)+\sum_{\alpha\ne\beta}\chi(\alpha)
 =-N\chi(\beta).
\]
In contrast, a trace-one class of \(H_c^2(T^\circ,F|_{T^\circ})\) pulls back to classes with integrals \(N\chi(\beta)\), since \(D_\beta\to T\) has degree \(N\). Thus the trace coordinate of \(\gamma\) is \(-1\).

Tensoring this calculation with a coefficient system pulled back from \(U\) gives the same result on its fibre at \(t\). If \(\tau\) denotes restriction followed by compact trace on \(x=t\), and \(g\) denotes ordinary diagonal Gysin using the stated trivialization, the comparison map is
\[
 \boxed{\quad H_c^2(P_t,H_x\otimes M)
       \longrightarrow H^2(P_t,H_x\otimes M)
       =-g\circ\tau\quad}
\]
where the equality describes the arrow, not the target space. The maps \(g\) and \(\tau\) themselves are dual under the inverse-character pairing.

For \(N=2\) the numerical check is particularly simple: the intersection matrix is
\[
 \begin{pmatrix}-1&1\\1&-1\end{pmatrix}.
\]
The difference vector \((1,-1)\) has restriction degrees \((-2,2)\), whereas the trace-one vector has pullback degrees \((2,-2)\).

I recommend explicitly recording this sign or stating only the rank bound and the two separately normalized dual adjunction maps. The compact formula (4) already has the correct sign.

## 2. Compactification and boundary calculations

### 2.1. Compactification is adequate

The specified successive finite normalizations and functorial resolutions suffice. It is important that the second operation uses the same resolved first total space and that the resolution be unchanged on the already smooth locus.

[Bierstone–Milman–Temkin, Theorem 6.1](https://arxiv.org/pdf/0905.3580) supplies both properties needed here: centres disjoint from the inverse image of the original smooth locus, and functoriality for regular morphisms. In particular it supplies equivariance for deck actions and compatibility with the étale charts used to analyze the fixed boundary.

No resolution of a compactification chosen independently at each parameter is required.

### 2.2. The canonical parabolic splitting is cohomological

Let \(m:M\to\mathbf P^1\) be the compact proper morphism at either stage, and \(j:S\hookrightarrow\mathbf P^1\) the corresponding open curve. In a nontrivial moving character all relevant open coefficient systems \(\mathcal L_i\) have no invariants or coinvariants, because the moving puncture acts by a nonidentity scalar. Hence
\[
 H^a(S,\mathcal L_i)=H_c^a(S,\mathcal L_i)=0
 \qquad (a\ne1).
\]

The decomposition theorem gives, in the constructible derived category, full-support summands \(j_*\mathcal L_i[-i]\) in ordinary unshifted notation, together with complexes supported at points. The latter are invisible to restriction and extension from the open. For a full-support summand,
\[
 H_c^1(S,\mathcal L_i)\twoheadrightarrow
 H^1(\mathbf P^1,j_*\mathcal L_i)
 \hookrightarrow H^1(S,\mathcal L_i).
\]
The first arrow follows from the sequence comparing \(j_!\) and \(j_*\); the second follows from the Leray edge sequence for \(j\). Degrees zero and two of the full-support summand vanish by the scalar-monodromy condition and duality.

Consequently, writing \(\mu,\rho\) for compact extension and restriction,
\[
 \operatorname{im}\mu\xrightarrow{\sim}\operatorname{im}\rho,
 \qquad
 H^k(M)_{\mathrm{char}}
 =\operatorname{im}\mu\oplus\ker\rho.
\]
This splitting is canonical even though the decomposition theorem's initial derived splitting need not be canonical. The summands are specified by the two actual cohomological maps.

The inverse-character, complementary-degree orthogonality follows from
\[
 \langle\mu b,c\rangle_M=\langle b,\rho c\rangle_{M^o}.
\]
This proves the orthogonality needed in (6), not merely a dimension count.

Relevant sources are [de Cataldo–Migliorini, Theorem 1.6.1](https://arxiv.org/pdf/0712.0349) and [Saito, Theorems 1.3–1.4](https://arxiv.org/html/1605.00435v5). They justify the constructible and Hodge-theoretic statements, respectively. Neither is being used to assert an algebraic projector.

A different smooth projective compactification of the same open causes no difficulty: the graph correspondence of the birational identification restricts to the identity over the common open in either direction. Proper pushforward and restriction, or their dual compact-support versions, intertwine the two canonical parabolic blocks.

### 2.3. The boundary constituents are as claimed

At a fixed finite point \(b\), the root cover near the fibre is, after choosing a local root of \(b-s\), a disjoint union of copies of a fixed germ. The variation of the copies is precisely the permutation of those roots; the designated deck character produces \(L_\chi(b-s)\).

At the moving branch the ramification divisor has trivial deck action on its support and complex Thom class. Thus it contributes no nontrivial character.

At infinity the identity
\[
 w^{-N}=\frac{z}{1-sz},\qquad z=1/x,
\]
admits removal of the unit by its distinguished root equal to one along \(z=0\). This trivializes the germ in the parameter, compatibly with normalization and functorial resolution. In particular, singular fixed fibres do not introduce unaccounted varying support representations.

The support exact sequence therefore puts the first boundary \(K\) among quotients of sums of constants and \(L_\chi(b-s)\). Each has zero inverse middle convolution: after the inverse twist there are just two nontrivial local monodromies on the sphere, mutually inverse. The parabolic cohomology vanishes, as can also be checked by the acyclicity of a nontrivial rank-one local system on \(\mathbf C^\times\).

The second boundary similarly has only constant and \(L_{\chi^{-1}}(t-b)\) constituents. Therefore
\[
 C'(K)=0,\qquad
 \operatorname{Hom}(H,K')=0
\]
under the stated exclusions. The corresponding assertion holds for the adjoint summand and inverse characters by duality.

Shrinking the smooth parameter open does not introduce an exception: its fundamental group surjects onto that of the old open, and a pulled-back lisse representation has trivial monodromy about the additional puncture.

## 3. Exact compact diagonal and normalization

The local geometry gives the claimed correspondence without any Lefschetz inverse.

For finite \(s\), the transverse coordinates satisfy
\[
 x-t=w^N-v^N=\prod_{\alpha\in\mu_N}(w-\alpha v).
\]
At infinity the ratio equation
\[
 (w/v)^N=1+(x-t)v^{-N}
\]
separates the \(N\) branches. Hence the divisors over \(x=t\) are smooth copies of \(X_t\times\mathbf P^1_v\), unaffected by the resolution. Different branches intersect transversely along \(X_t\times\{0\}\).

For the correspondence \(G_\alpha\) attached to \(D_\alpha\), the off-diagonal composition is the diagonal on \(X_t\). For the self-composition the normal bundle computation is
\[
 c_1(N_{D_\alpha/Z_t})
 =-\sum_{\beta\ne\alpha}[X_t\times\{0\}],
\]
since the total divisor is pulled back from \(x=t\) and its line bundle restricts trivially to \(D_\alpha\). Pushing down the projective-line factor yields
\[
 {}^tG_\beta G_\alpha=(1-N\delta_{\alpha\beta})\Delta_{X_t}.
\]

The composition matrix is therefore \(J-NI\), where \(J\) is the all-ones matrix. With the submission's unnormalized coefficients,
\[
\begin{aligned}
 {}^t\Gamma_{\chi^{-1}}\Gamma_\chi
 &=\left(
 \sum_{\alpha,\beta}\chi^{-1}(\beta)\chi(\alpha)
 -N\sum_\alpha\chi^{-1}(\alpha)\chi(\alpha)
 \right)\Delta_{X_t}\\
 &=-N^2\Delta_{X_t}.
\end{aligned}
\]
For the quadratic case this is exactly \(-4\Delta_{X_t}\). For a general character the inverse character on the transpose is essential: the same-character bilinear composition vanishes when \(\chi^2\ne1\).

Deck pullback in \(w\) replaces the index by \(\delta^{-1}\alpha\), and deck pullback in \(v\) replaces it by \(\delta\alpha\). Thus the indicated eigenspace is indeed \((\chi,\chi^{-1})\).

The map has the Gysin Tate shift
\[
 H^d(X_t)(-1)\longrightarrow H^{d+2}(Z_t).
\]
There is no additional factor of two or four from the subsequent cohomological identifications.

## 4. Intertwining arbitrary flat coefficient endomorphisms

This is the decisive point for arbitrary real multiplication fields. It works without a Schur-lemma argument and without any algebraic realization of the coefficient map.

Put \(S=W-\{t\}\). On \(P_t\), the first projection to \(S\) has only cohomological degree one for every \(R^i f_*\) after the first twist. Its raw degree-one cohomology is lisse across \(t\) before the second twist. The second twist then kills invariants and coinvariants on \(S\). Thus for every \(i\) both raw two-dimensional base cohomologies are concentrated in degree two. Leray gives a canonical identification of the required open cohomology with
\[
 H^2(P_t,V_x\otimes M).
\]
There is no choice of a splitting of the cohomology of the original family in this assertion.

The first parabolic summand injects into the twice-open cohomology. Indeed, the second compactification's parabolic block injects into ordinary cohomology on \(S\), and the inclusion
\[
 C(V)\hookrightarrow D(V)
\]
remains injective on twisted \(H^1(S,-)\): its cokernel before twisting is lisse at \(t\), hence has zero \(H^0\) after twisting. The first boundary contributes no reverse parabolic part by (2).

For additional precision concerning Gysin compatibility, use the Leray sequence **with supports** along \(T=\{x=t\}\cap P_t\). Purity identifies the relevant coefficient term with
\[
 H^0(T,V_t\otimes M|_T)(-1).
\]
The natural map from cohomology with supports to ordinary cohomology induces on this term precisely the coefficient Gysin map into \(H^2(P_t,V_x\otimes M)\). Any higher-base-degree terms have zero target by the concentration just established.

On the finite root cover, the lifted class has coefficient \(\chi(\alpha)u\) on the sheet \(w=\alpha v\). In other words, the coefficient trivialization on \(T\) is \(\chi(w/v)\), exactly as asserted.

This proves naturality for every flat \(a\), whether or not algebraic:
\[
 g_H a=g_H\circ a_t
       =H^2(P_t,a_x\otimes1)\,g_H.
\]
The compact diagonal has no component in \(K'\) because it is a flat family of correspondences and \(\operatorname{Hom}(H,K')=0\). The open injection and its compatibility with direct-sum decompositions now imply
\[
 \Gamma_\chi(H_t(-1))\subset C'C(H)_t,\qquad
 \Gamma_\chi a=C'C(a)\Gamma_\chi.
\]
The inverse-character adjoint statement is identical.

The independent rank argument is valid as well. The raw first and second convolution functors are exact on the relevant lisse systems by concentration in degree one. Factoring the first comparison through its image before applying the second comparison shows that the image of total compact-to-ordinary cohomology is \(C'C(H)_t\). Proper pushforward from the partial compactification in §1 of this report bounds its dimension by \(\operatorname{rank}H\). The compact intersection calculation supplies the reverse bound by injectivity. Consequently
\[
 C'C(H)\simeq H(-1).
\]
The sign correction concerns the identifications of the comparison maps, not this rank argument.

For comparison, [Katz, *Rigid Local Systems*, Corollary 8.3.3](https://web.math.princeton.edu/~nmk/wholebookRLScorr.pdf) explicitly lists the constant and inverse-Kummer exceptions. [Dettweiler–Sabbah, Proposition 1.2.8](https://arxiv.org/pdf/1209.4185) gives inversion for the appropriate nonconstant irreducible holonomic modules; restricting from the perverse or holonomic setting to lisse systems requires precisely the punctual-object caution in the submission.

## 5. Spreading and the algebraic sandwich

The Hilbert-scheme argument works because the desired block equation compares flat maps. Relative cycle classes are flat on the smooth connected parameter strata, so the locus of equality on any such stratum is either empty or the whole stratum. Countably many nondominating strata cannot supply cycles over uncountably many points of the base curve.

A closed point of the generic fibre of a dominating stratum gives a finite multisection, étale after shrinking. Pushforward divided by degree preserves the prescribed block, even when the other blocks vary between branches. This is an averaging argument **before** the next middle convolution, not an assertion of arbitrary base-change compatibility.

Pullback and closure over the \(v\)-line give the claimed codimension-\(d+2\) correspondence. Over the smooth open its action is the coefficient action induced by \(A\): the projections of the relative correspondence are proper there, and the relevant Leray sequence has a single contributing degree. Extra terms supported in the omitted fibres disappear under that restriction.

For \(u\in H_t\) and \(z\in V_t\), write
\[
 R=\widetilde A_t\Gamma_\chi u-\Gamma_\chi a u.
\]
Its projection to the \(C'C(H)\) block vanishes by (1) and intertwining. Its remaining components lie in the boundary and the parabolic complement. Both pair trivially with \(\Gamma_{\chi^{-1}}p^t z\), by compact-support duality and the coefficient pairing, respectively. Therefore
\[
\begin{aligned}
 \langle p\,{}^t\Gamma_{\chi^{-1}}
             \widetilde A_t\Gamma_\chi u,z\rangle
 &=\langle\Gamma_\chi a u,\Gamma_{\chi^{-1}}p^tz\rangle\\
 &=-N^2\langle a u,z\rangle.
\end{aligned}
\]
Nondegeneracy proves (6).

The only actual intermediate cycles required here are the spread correspondence, deck correspondences, closures, and the compact diagonals and their transposes. The canonical cohomological splittings are used to prove equality of blocks, never inserted as algebraic cycles.

For degree-two K3 surfaces the final primitive projection on \(H^2\) is induced by
\[
 \Delta_X-\frac12 h\times h,
\]
since \((h,h)=2\). The normalized quadratic sandwich is therefore exactly \(-1/4\), with no further polarization correction.

## 6. Arbitrary totally real cubic \(E\)

Neither the intersection calculation nor the intertwining uses cyclicity of \(E/\mathbf Q\). The hypotheses needed are the stated flatness and absence of exceptional constituents. In particular the calculation applies equally to a non-Galois totally real cubic.

If \(a\in E-\mathbf Q\), the tower law gives \(\mathbf Q(a)=E\). Over a splitting field \(L\), with embeddings \(\sigma_i\), the spectral idempotents are
\[
 e_i=\prod_{j\ne i}
 \frac{a-\sigma_j(a)}{\sigma_i(a)-\sigma_j(a)}.
\]
Conversely, if a cycle with \(L\)-coefficients induces \(e_i\), coefficient conjugation supplies the conjugate projectors. An explicit rational descent formula for a prescribed \(b\in E\) is
\[
 Z_b=\frac1{|\operatorname{Stab}(\sigma_i)|}
 \sum_{\gamma\in\operatorname{Gal}(L/\mathbf Q)}
 \gamma\bigl(\sigma_i(b)Z_i\bigr).
\]
It induces \(\sum_j\sigma_j(b)e_j\). This calculation makes clear that the individual projectors need not be rational.

For \(E=\mathbf Q(\zeta_7)^+\), a generator \(\theta=\zeta_7+\zeta_7^{-1}\) satisfies
\[
 \theta^3+\theta^2-2\theta-1=0,
\]
by grouping inverse pairs in \(1+\zeta_7+\cdots+\zeta_7^6=0\). The cubic has discriminant \(49\), but neither this discriminant nor its cyclic Galois group is used in the lifting proof.

The flatness hypothesis should not be dropped: a Hodge endomorphism at an isolated fibre is not by itself the requisite flat family of coefficient maps.

## 7. Iteration and the killing obstruction

Iteration is justified when a terminal algebraic block is actually available and every recovered summand satisfies the nonexceptional hypothesis. Between steps one needs the naked algebraic sandwich inducing the required block, not an algebraic projector onto that block.

Finite-order twists can be handled by the corresponding étale cover and finite deck sums. In a fibre indexed by the deck group, inclusion of the character line and its retraction are given, in compatible conventions, by
\[
 u\longmapsto(\chi(g)u)_g,\qquad
 (u_g)_g\longmapsto |G|^{-1}\sum_g\chi(g)^{-1}u_g.
\]
Their composite is the identity. These are actual finite linear combinations of component correspondences.

The killing obstruction is genuine. For a constant or exceptional inverse-Kummer constituent \(D\),
\[
 C(D)=0,\qquad C'C(D)=0,
\]
but
\[
 {}^t\Gamma_{\chi^{-1}}\Gamma_\chi|_D=-N^2\,1_D.
\]
The open restriction of its diagonal class vanishes, so the class lies in \(K'\). Consequently the normalized sandwich of the identity correspondence on the second compactification is the identity also on the killed constituent. Subtracting that sandwich from the identity gives zero, not the desired selector.

The support argument in §6 is correct for the stated class of operations. Correspondences retaining the original point of \(\bar X\) remain supported over its diagonal under proper composition, including refined intersections. On a connected smooth fibre the end support is
\[
 X_t\times_{\bar X}X_t=\Delta_{X_t}.
\]
A degree-preserving cycle with that support is a scalar multiple of its fundamental class. Thus those operations alone cannot give a nonscalar primitive endomorphism.

This is a limitation of that construction, not a nonalgebraicity theorem. The distinction between motivated and algebraic projectors is also explicit in [Dettweiler–Reiter, §3.1 and §3.3](https://web.math.princeton.edu/~nmk/dettweilerg2.pdf).

## 8. Precise remaining input for the Hodge-conjecture application

The submission proves a valid conditional transfer mechanism. It does not independently produce the needed nonscalar algebraic input.

For the proposed K3 application one still needs, on a suitable family where the relevant real multiplication action is flat, either:

- an actual algebraic correspondence satisfying (1) for a nonscalar \(a\in E\);
- an actual algebraic terminal block reached by steps that do not kill the summand being recovered; or
- an independent algebraic operation separating the killed vertical contribution from the surviving parabolic contribution.

A decomposition-theorem splitting, Hodge-module splitting, rank-one terminal variation, or motivated projector alone does not supply any of these inputs.

**Final assessment:** Accept the conditional lifting theorem after clarifying the §3 trace/Gysin sign. The compact scalar, the arbitrary-\(E\) intertwining, and the obstruction to automatic terminal recovery are sound. No unproved Hodge or standard conjecture enters this assessment.

---

*The review environment permits read-only operations, so this is the complete Markdown for `research/proofs/ix-convolution-ref.md` rather than a saved file.*

# IX.30 · Independent lattice and period audit

**Scope.** Statement and §§2, 3, 5 of `research/proofs/ix-cyclotomic-mixed.md`, including the hypotheses needed at the interfaces with §§1 and 4. All isometries below are rational unless explicitly described as integral. Write \(\Lambda=U_{\rm hyp}^{\,3}\perp E_8(-1)^2\) for the K3 lattice, reserving \(U\) for the subspace in the cubic construction.

**Verdict: correct.** I found no blocking defect in the stated ranges or cubic realization. The determinant conditions can be made explicit, and several useful strengthenings follow. Most notably:

* The Gaussian rank-eight donor condition is exactly \(-\det h\in N_{\mathbf Q(i)/\mathbf Q}\mathbf Q(i)^\times\). This is not automatic.
* At Gaussian rank eight and order-eleven rank two the second determinant check is automatic if the full Hodge endomorphism field does not act with rank one.
* A pair of K3s admitting purely nonsymplectic automorphisms of the same **odd prime** order satisfies mixed HC, even if the automorphisms have only isolated fixed points. For orders 17 and 19 this last conclusion uses a separate rank-one isometry argument, not geometric coniveau of the displayed quotient.
* The rank-eight bound is sharp for the Gaussian **fixed-curve automorphism** method.
* Every cubic marking in §5 has Gaussian as well as Eisenstein rank-twelve disc germs. They can even be arranged to intersect at dense rank-twelve CM points.
* For every totally real cubic field there exist degree-two markings passing the Eisenstein rank-eighteen splitting test, and also markings failing it. The test cannot be removed for a prescribed form.

None of these statements gives a nonscalar correspondence at the original rank-21 Picard-one point.

## 1. Trace forms, signatures and rational embeddings

Let \(K\) be one of the indicated cyclotomic fields, \(F=K^+\), and let \(q\) denote the cup form on \(T=T(S)\). The full Hodge endomorphism field is CM since it contains \(K\). Its adjoint involution is complex conjugation; see [Huybrechts, Chapter 3, §3](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf), or [Varesco, §2.1](https://arxiv.org/pdf/2203.09778#page=6).

The trace prescription
\[
 \operatorname{Tr}_{K/\mathbf Q}(a h(x,y))=q(ax,y)
\]
defines a unique Hermitian form, linear in its first variable. Indeed the trace pairing is perfect, and moving scalars across \(q\) gives conjugate linearity in the second variable. Symmetry of \(q\) gives Hermitian symmetry. Nonsingularity follows from that of \(q\).

At a real place of \(F\) the associated real bilinear form is twice the real part of that Hermitian form. The real period plane accounts for both positive squares of \(T\); consequently the Hermitian signatures are
\[
 (1,n-1)\quad\text{at the active place},\qquad
 (0,n)\quad\text{at every other place}.
\]
The same conclusion holds for the marked primitive cyclotomic space \(V\) of a donor, even when \(V\) is not simple: the automorphism is an isometry, its adjoint is its inverse, and an invariant ample class lies in \(V^\perp\). The primitive cyclotomic part is nondegenerate since the complex eigenvalues occurring in it are closed under inversion.

The active label cannot be omitted. There is precisely one labelling of a given cyclotomic action inducing the specified embedding on the holomorphic line. If the active embedding of a donor has initially been chosen differently, replace its generator by a suitable primitive power.

### The local-global test

Diagonalize the source starting with a vector of positive active norm. Such a vector exists by approximation at that archimedean place; its other norms are negative by definiteness. Its perpendicular is totally negative.

At any step with at least two Hermitian target dimensions remaining, \(h(x,x)\) is a nonsingular quadratic form of dimension at least four over \(F\). At a finite place, every such form represents every nonzero scalar \(b\):

* if isotropic, it contains a hyperbolic plane;
* otherwise append \(\langle-b\rangle\), use isotropy in dimension at least five, and note that the last coordinate of an isotropic vector cannot vanish.

This works at dyadic places too. At a split place of \(K/F\) the associated quadratic space is already hyperbolic. The real signs by construction are correct. Hasse–Minkowski supplies a global vector of the requested norm, and it splits off a nondegenerate \(K\)-line.

Hence the embedding exists unconditionally for \(n<N\). In equal rank the final Hermitian lines are isometric exactly when their coefficients differ by a norm. The determinant comparison is therefore necessary and sufficient:
\[
 \frac{\det h_T}{\det h_V}\in N_{K/F} K^\times.
 \tag{1}
\]
There is no additional integral discriminant-form or level condition.

### The actual period and the actual transcendental space

The rational unitary group means \(U(V)(F)\), equivalently the rational points of its restriction of scalars. Its closure at the active place contains an identity neighbourhood by approximating skew-adjoint matrices in Cayley coordinates. It therefore contains the active connected unitary group, which acts transitively on the positive-line ball.

Given an embedding as above, move the image period into the **actual open** of marked donor periods. This operation preserves the \(K\)-linear isometry. At the realized point the image is Hodge: it contains the two extremal Hodge lines, and its orthogonal complement is of type \((1,1)\). The image has no rational \((1,1)\) vectors because the source has none. Thus it is exactly the transcendental space of the realized donor, not merely a subspace of its primitive cyclotomic part.

Witt cancellation identifies the Néron–Severi complements, since both ambient rational quadratic spaces are \(\Lambda_{\mathbf Q}\). That complement isometry is automatically Hodge. The resulting full rational Hodge isometry and its inverse are algebraic by [Buskin, Theorem 1.1](https://arxiv.org/pdf/1510.02852#page=2). No claim about a nonisometric Hodge similarity is needed.

## 2. Explicit Hermitian determinants

Put
\[
 c_j=\zeta_p^j+\zeta_p^{-j}
 \qquad(p\text{ odd}),\qquad c=c_1.
\]
Use the specified active embedding.

For the five donors of §3 the determinant classes in \(F^\times/N_{K/F}K^\times\) are as follows.

| \(m\) | \(N\) | Representative \(u_m\) for \(\det h_V\) |
|---|---:|---|
| 3 | 10 | \(-1\) |
| 4 | 8 | \(-1\) |
| 5 | 5 | \(c\) |
| 7 | 3 | \(c\) |
| 11 | 2 | \(1-c\) |

Thus in the table of IX.30 “with the donor determinant” may be replaced by the explicit test
\[
                   \det h_T/u_m\in N_{K/F}K^\times.
 \tag{2}
\]

### Proof

There is a useful argument independent of the precise integral classification of the invariant lattice.

Let \(M=\Lambda\cap V\) for an actual finite-order isometry \(g\). For an odd prime \(p\) the projector to the primitive cyclotomic part is
\[
 1-\frac1p\sum_{j=0}^{p-1}(g^*)^j;
\]
for order four it is \((1-(g^*)^2)/2\). Away from the prime dividing \(m\), this yields an orthogonal direct-sum decomposition of the unimodular lattice locally. Consequently \(M\) is self-dual there for the rational trace form.

The action of \(\mathbf Z[\zeta_m]=\mathcal O_K\) preserves \(M\). At these unramified primes the different is a unit, so trace self-duality implies Hermitian self-duality. At each inert \(v\) of \(K/F\) away from the ramified prime the determinant in a local integral basis is therefore a unit. Changing to a global \(K\)-basis changes its valuation by an even integer. We have shown
\[
                 v(\det h_V)\equiv0\pmod2
                 \quad(v\text{ finite inert}).
 \tag{3}
\]

Each of these cyclotomic quadratic extensions \(K/F\) has just one ramified finite place. Any unit of \(F\) with the same real signs as the donor determinant consequently represents its class: the quotient is a local norm at the real places, split places and unramified inert places, and then also at the last ramified place by Hilbert reciprocity. The global norm assertion follows from the quadratic norm theorem, or Hasse–Minkowski applied to the norm conic.

The required real signs are \((-1)^{N-1}\) at the active place and \((-1)^N\) elsewhere. For \(p=5,7\), \(c\) is positive at the active embedding and negative at every other one. For \(p=11\), \(1-c\) is negative at the active embedding and positive at the other four. These are units: \(c=\zeta_p^{-1}(1+\zeta_p^2)\), and
\[
 1-c=-\zeta_p^{-1}\frac{1+\zeta_p^3}{1+\zeta_p}.
\]
This proves the table.

In particular **the test in (2) is equivalent simply to (3) for the input** in equal rank, since the signs are already imposed. Its calculation only requires the finitely many nonzero determinant valuations.

This argument applies to the entire primitive cyclotomic space of any automorphism, not to the transcendental space of an arbitrary special fibre unless these spaces coincide. That distinction matters.

### Rational versus Hermitian discriminant

With a fixed integral basis of \(K\) and a \(K\)-basis of the Hermitian space, the determinant of the trace form is
\[
             \det_{\mathbf Q}q
       =|\Delta_K|^n N_{F/\mathbf Q}(\det h)^2.
 \tag{4}
\]
Indeed for each line the determinant of the trace pairing is multiplied by \(N_{K/\mathbf Q}(a)\) for its coefficient \(a\in F^\times\), and composing with conjugation replaces the signed field discriminant by its absolute value. A change of rational basis contributes a square.

Thus the rational square class loses almost all of the Hermitian determinant information. An integral lattice discriminant quoted without the trace and local argument above would not by itself prove (2).

## 3. The Eisenstein endpoint and the Gaussian endpoint

### Eisenstein rank ten

For \(K=\mathbf Q(\sqrt{-3})\), the trace form of a line is \(2a\langle1,3\rangle\). At rank ten formula (4) gives square discriminant. The complementary binary Néron–Severi form has determinant class \(-1\) and is hyperbolic. Hence the trace forms of any two such rank-ten transcendental structures are rationally isometric by cancellation in \(\Lambda_{\mathbf Q}\).

Over an imaginary quadratic field \(K/\mathbf Q\), an isometry of the underlying trace forms implies an isometry of the Hermitian spaces. To see this, represent the first Hermitian coefficient in the second space using the trace-form isometry, split off the corresponding \(K\)-line, cancel the rational binary trace planes and continue. This gives the manuscript's automatic endpoint without any use of integral classification.

The projective K3 rank bound is \(\dim_{\mathbf Q}T\le21\); divisibility by two gives \(n\le10\). The Eisenstein row is exhausted.

### Gaussian rank eight

For \(K=\mathbf Q(i)\), the explicit endpoint is
\[
 -\det h_T\in N_{\mathbf Q(i)/\mathbf Q}\mathbf Q(i)^\times
 \quad\Longleftrightarrow\quad
 v_\ell(\det h_T)\text{ is even for every }\ell\equiv3\pmod4.
 \tag{5}
\]

There is an equivalent test involving only the rational Néron–Severi form:
\[
 \boxed{\quad
 \mathrm{NS}(S)_{\mathbf Q}
       \simeq U_{\rm hyp}\perp4\langle-1\rangle .
 \quad}
 \tag{6}
\]
In the order-four donor the invariant space of the deck involution is the pullback of the degree-two cohomology of the plane blown up at five points. Its form is \(2\langle1,-1,-1,-1,-1,-1\rangle\), rationally the right-hand side of (6). Witt cancellation and the preceding imaginary-quadratic argument prove the equivalence.

For another calculation, use multiplicative Hasse invariants. A Gaussian trace plane \(2a\langle1,1\rangle\) has square determinant and Hasse invariant \((2a,-1)\). The invariant for the rank-sixteen rational transcendental space is \((\det h_T,-1)\). Since the K3 form has invariant \((-1,-1)\) and the cross determinant term is trivial, the invariant of its Néron–Severi complement is
\[
                       (-\det h_T,-1).
\]
In particular if the integral Néron–Severi discriminant has no odd prime divisor congruent to \(3\bmod4\), condition (5) holds. At such primes the lattice is unimodular and its Hasse invariant is \(+1\); at the other odd primes the Hilbert symbol is automatically trivial, and reciprocity handles 2.

The endpoint is **not automatic for arbitrary projective K3s**. Take the Hermitian form
\[
 h=\langle1,-1,-1,-1,-1,-1,-1,-3\rangle_{\mathbf Q(i)}.
\]
Its determinant is \(-3\), failing (5). Its rational trace form of signature \((2,14)\) embeds in the rational K3 lattice: successively represent an orthogonal diagonal basis using the finite-place dimension bound and Hasse–Minkowski, with the prescribed real signs. The last ambient dimension is seven. A very general positive line in the \(i\)-eigenspace avoids every rational hyperplane of this rational sixteen-space. The marked K3 period theorem realizes it, and the complement has a positive rational vector, implying projectivity. The true transcendental structure is exactly the prescribed space. This provides a genuine failure of the donor determinant, not a counterexample to HC.

### Why fixed-curve Gaussian donors cannot have higher rank

Let \(r,l,N,N\) be the multiplicities of \(1,-1,i,-i\) for a purely nonsymplectic order-four automorphism \(g\). Put
\[
 \alpha=\sum_{C\subset\mathrm{Fix}(g)}(1-g(C)).
\]
The fixed-point formulas give \(n_{\rm iso}=4+2\alpha\) and \(r-l=2+4\alpha\); see [Artebani–Sarti, Proposition 1](https://sarti.pages.math.cnrs.fr/home/ArtebaniSartiordine4final.pdf#page=4).

Suppose \(N\ge9\). Then \(r+l\le4\) and
\[
 \chi(\mathrm{Fix}(g^2))=24-4N\le-12.
\]
The fixed locus of the antisymplectic involution \(g^2\) must contain a curve of genus greater than one. It is unique, and its other fixed curves are rational, by Hodge index. If \(g\) fixes that higher-genus curve pointwise, its fixed-curve Euler characteristic is at most \(\chi(\mathrm{Fix}(g^2))\), since the other curves omitted are rational. Thus \(2\alpha\le-12\), contradicting \(n_{\rm iso}\ge0\). If it fixes only rational curves and at least one of them, then \(r-l\ge6\), contradicting \(r+l\le4\).

Therefore \(N\le8\) whenever the fixed-curve hypothesis holds. The displayed donor attains the bound. There really are higher-rank actions with isolated fixed points, for example [Artebani–Sarti, Examples 6.3–6.4](https://sarti.pages.math.cnrs.fr/home/ArtebaniSartiordine4final.pdf#page=21); this is not a bound on all Gaussian K3 structures.

## 4. The donors and their period images

Here are independent checks of the geometries and dimensions.

* **Order three.** The Weierstrass fundamental bundle is \(\mathcal O(2)\); the twelve simple zeros give irreducible type II fibres. The fixed curves are the section and \(x=0\), the latter a double cover of the line branched at twelve points, of genus five. Their Euler characteristic is \(-6\).
* **Order five.** The coefficient space before projectivization has dimension \(7+2=9\), so projective dimension eight. For \(z=0\) use squarefreeness. At a putative singular point with \(z\ne0\), differentiation in \(z\) forces \(\ell=0\); away from the vertex this contradicts the condition on \(f_6\), and at the vertex the nonzero linear differential of \(\ell\) gives smoothness. The fixed locus is the genus-two inverse image of \(z=0\) and the branch point over the vertex, of total Euler characteristic \(-1\).
* **Orders seven and eleven.** In the coordinate \(u=1/t\) the transformed Weierstrass coefficients have orders \((1,5)\) and \((8,1)\), respectively, at infinity for the indicated generic parameters. These give III and II. The opens are nonempty: \(a=1,b=0\) for seven gives the discriminant polynomial \(4s^3+27(s-1)^2\), \(s=t^7\), with simple nonzero roots; \(a=1\) for eleven gives \(4+27(s-1)^2\), \(s=t^{11}\), also with simple nonzero roots. The smooth fibre at zero is fixed pointwise. For the III fibre at infinity the two rational components cannot be exchanged by the order-seven action. Each has fixed-set Euler characteristic two, and their one common point is fixed, giving three. The cuspidal II fibre for order eleven has fixed-set Euler characteristic two by its normalization. These models agree with [Artebani–Sarti–Taki, Examples 6.1 and 7.1](https://arxiv.org/pdf/0903.3481#page=15).
* **Order four.** The quintic system has \(2+4+6=12\) coefficients. A concrete member in the advertised open is \(x^4y+y^5+z^5\); its three partials have no common projective zero, and \(x=0\) meets it transversally. Resolving the five nodal branch crossings by the stated plane blowups gives the smooth K3 double cover. Its deck involution has invariant space of rank six. The primitive order-four part thus has rank sixteen. On the affine chart \(z=1\) the two-form multiplier is \((-1)/i=i\), as required. The ramification over the line is fixed pointwise.

For prime order \(p\), the topological Lefschetz formula gives
\[
       \chi(\mathrm{Fix}(g))=24-pN,
\]
where \(N\) is the multiplicity of a primitive character. The preceding computations independently give \(N=10,5,3,2\), respectively. Thus these ranks are not merely upper bounds inferred from a parameter count.

For the open-image assertion in the named families, the binary degree-twelve divisor modulo projectivities has dimension nine. In the double-plane models the centralizer in \(\mathrm{PGL}_3\) of the displayed projective action is block diagonal of dimension four. The nef square-two class determines its complete plane map, even after the resolution in the order-four case. Countability of the class and automorphism choices on a fixed K3 therefore accounts for all remaining ambiguity. This gives \(8-4=4\) parameters for five and \(11-4=7\) for four.

In the order-seven and order-eleven elliptic models the two distinguished fixed base values cannot be interchanged, since one fibre is smooth and the other is singular. For a fixed marked pencil, section and action, a comparison of short minimal Weierstrass equations permits a base scaling and a constant Weierstrass scaling. The two normalized nonzero coefficients of the last term leave only finitely many such scalings. Thus the dimensions really are two and one. The countability argument for pencils and sections is valid: a fibre class determines its complete pencil, and a section has square \(-2\).

At a maximum-rank point of the analytic period map, the constant-rank theorem and local Torelli now give the claimed open images. One must work in a local marked chart (after labelling the crossings if necessary), not take the dimension of the global unmarked period quotient without accounting for identifications.

There is also a short alternative if only the existence of an open of **some** fixed-curve donors with the given action is needed. Start at any one of the smooth examples just checked. On its universal deformation the finite automorphism acts on the base, and local Torelli identifies its fixed germ with the positive-line germ in the specified eigenspace. Restrict the deformation to this germ. The invariant ample class stays of type \((1,1)\), and remains ample after shrinking. A smooth point of a fixed curve deforms as a fixed point over every nearby base parameter: the differential of the fixed-locus projection is surjective by averaging a lift of each tangent vector. Its relative fixed dimension is one there. This gives the required period open directly. See [Huybrechts, Chapter 6, Remark 2.6 and Proposition 2.8](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf) for the deformation and local period statements.

## 5. Sharper conclusions for mixed products

### The effect of changing polarization

Suppose \(f:T\to T'\) is a nonzero Hodge map. It is an isomorphism, and after labelling it is \(K\)-linear, by faithful action of Hodge endomorphisms on the holomorphic line. Write
\[
 A=\operatorname{End}_{\rm HS}T,\qquad A_0=A^+,\qquad
 r=\dim_A T,\qquad b=f^\dagger f\in A_0^\times.
\]
The element \(b\) is totally positive. The trace definition gives
\[
 h_{T'}(fx,fy)=h_T(bx,y).
\]
In corresponding \(K\)-bases the determinant ratio is
\[
 \frac{\det h_{T'}}{\det h_T}
   =N_{A/K}(b)^r
   =N_{A_0/F}(b)^r.
 \tag{7}
\]
Here \(A=A_0K\), and the last equality follows by base change of the norm.

If \(r\) is even the ratio is a square in \(F\), hence a norm from \(K\). Accordingly the following improvement is unconditional:

> At every equal-rank endpoint with even relative rank over the full Hodge endomorphism field, the donor determinant of the first input implies the donor determinant of any Hodge-isomorphic partner.

For \(m=4,n=8\) and \(m=11,n=2\), \(r\mid n\), so the only exception is \(r=1\), i.e. full CM type. In particular the Gaussian row may be enlarged to the one-sided rank-eight test (5) for every input which is not of full CM type. The order-eleven row admits the analogous one-sided rank-two test.

For \(m=5,7\) at the maximum ranks five and three, respectively, there is a different strengthening. If the full endomorphism field is \(K\), then \(r=n\) is odd. Equality of the two determinant classes, **even if neither is the donor class**, implies that \(b\) is a norm: the quotient by norms has exponent two. Normalize \(f\) by this norm to a rational Hodge isometry and apply Buskin. Since norm-one elements of a CM field span it rationally, all mixed Hodge maps are then algebraic.

For clarity on the latter span, for \(z\) anti-invariant under conjugation use the norm-one elements \((1+tz)/(1-tz)\), \(t\in\mathbf Q\). Every rational functional vanishing on the norm-one span vanishes on \(z\) by differentiation of this rational-function identity at zero. The span is multiplicatively closed, and products of anti-invariant elements span the real field. This also proves the assertion about all mixed maps once one isometric bridge is known.

### The second test is not generally automatic

At maximum rank five or three for \(K=\mathbf Q(\zeta_5)\) or \(\mathbf Q(\zeta_7)\), multiply a donor form by 3, leaving its period fixed. The determinant ratio \(3^n\) has odd valuation at the unique place over 3, which is inert in \(K/F\) (orders four and six of 3 modulo 5 and 7). Both forms are realized by projective K3s: \(\Lambda_{\mathbf Q}\simeq3\Lambda_{\mathbf Q}\) since a hyperbolic plane is similar to every nonzero scaling and four squares are similar to their triple by the quaternion norm identity. Scale the complementary form as well and use the marked period theorem. Choose the original period very generally so the entire primitive cyclotomic space is transcendental. This gives Hodge-isomorphic inputs with different determinant classes.

There are genuine full-CM-type exceptions to automatic propagation even at the two even endpoints.

**Gaussian example.** Let \(L=\mathbf Q(\zeta_{32})\), \(M=L^+\), \(K=\mathbf Q(i)\). On the rank-one \(L\)-space use
\[
 q_\gamma(x,y)=\operatorname{Tr}_{L/\mathbf Q}
                         (\gamma x\bar y),
 \qquad \gamma\in M^\times.
\]
Choose \(\gamma\) a unit positive at just the specified real place and negative at the other seven. To justify existence, \(\eta=1+\zeta_{32}+\zeta_{32}^{-1}\) is a unit with three negative signs among the eight real embeddings (labels \(11,13,15\)). The Galois group of \(M\) is cyclic of order eight, and the sign vectors of the conjugates of \(\eta\) span all of \(\mathbf F_2^8\): in \(\mathbf F_2[X]/((X+1)^8)\) the initial sign polynomial has value one at \(X=1\), hence is invertible.

The determinant of the associated \(K\)-Hermitian form in an integral basis of \(M\) is \(\Delta_M N_{M/\mathbf Q}(\gamma)\), of class \(-1\) modulo Gaussian norms, since \(\Delta_M\) is a power of two. Now choose totally positive \(d\in M^\times\) of valuation one at one prime over 31 and zero at the others. This is possible by weak approximation, and 31 splits completely in \(M\). The determinant ratio for \(\gamma d\) is \(N_{M/\mathbf Q}(d)\), of odd valuation at 31, not a Gaussian norm.

Both rational forms of dimension sixteen embed in the K3 lattice as in §3 above. The period at the chosen complex embedding of \(L\) gives the same rational Hodge structure on both; there are no nonzero rational \((1,1)\) vectors since the projection of a nonzero element of \(L\) to any embedding is nonzero. Thus the second condition is not formally redundant for CM-type partners.

**Order-eleven example.** Let \(K=\mathbf Q(\zeta_{11})\), \(F=K^+\), \(M=F(\sqrt2)\), \(L=K(\sqrt2)\), and \(c=\zeta_{11}+\zeta_{11}^{-1}\). The unit \(b=c-1\) is a norm from \(M/F\): at every odd finite place it is a unit in a split or unramified extension; every real place splits; and there is only one place over 2 in \(F\), so reciprocity and the norm conic finish. Choose \(w\in M^\times\) with norm \(b\), and put \(\gamma=w/\sqrt2\). Multiplying by an element of \(F^\times\) with chosen signs, arrange that \(\gamma\) is positive at one embedding over the active place and negative everywhere else. This is possible because its relative norm is negative at the active place and positive at the other places.

For \(q_\gamma\) as above, the determinant of the corresponding \(K\)-Hermitian form is \(8N_{M/F}(\gamma)\), in the basis \(1,\sqrt2\), so its class is \(1-c\). It is therefore isometric to the donor.

The prime 241 is \(-1\bmod11\) and \(1\bmod8\). It splits completely in \(M\), and all the places of \(F\) above it are inert in \(K/F\). Choose a totally positive \(z\in M^\times\) of valuation one at one of the primes over 241 and zero at all the others. Let \(\tau\) be a nonidentity automorphism of \(M\) over \(\mathbf Q(\sqrt2)\), and set \(d=z/\tau(z)\). Then \(N_{M/\mathbf Q}(d)=1\), whereas \(N_{M/F}(d)\) has odd valuation at two distinct primes above 241. The twist \(\gamma d\) therefore fails the order-eleven donor determinant.

Nevertheless the rational trace forms are isometric: view them as trace forms of rank-ten Hermitian spaces over \(k=\mathbf Q(\sqrt{-11})\subset K\). Their determinant ratio over \(k\) is \(N_{M/\mathbf Q}(d)=1\), and their signatures agree. The rank-ten embedding argument gives a \(k\)-Hermitian isometry. The twisted form thus also embeds in the K3 lattice. Use the same rank-one \(L\)-period for both to realize the Hodge-isomorphic K3s.

These examples disprove automatic determinant propagation, **not** the algebraicity of the corresponding mixed Hodge maps by some other method.

### Purely nonsymplectic automorphisms of prime order

For an odd prime \(p\), \(N\le\lfloor21/(p-1)\rfloor\). The geometric donors for \(3,5,7,11\) attain this upper bound. A surface admitting such an actual automorphism has \(T\subseteq V\). If \(\dim_KT<N_{\max}\), the unrestricted row applies. If \(\dim_KT=N_{\max}\), then \(T=V\), and the local self-duality argument of §2 gives the donor determinant whether or not the action fixes a curve.

In particular **any two K3s with actual purely nonsymplectic automorphisms of the same order \(3,5,7,11\)** are covered by the mixed theorem, even in the isolated-fixed-point cases. This is transfer to a different donor; it does not turn an isolated fixed point into the low-age fixed curve used in §1.

For order 13 there is a rank-one fixed-curve donor, [Artebani–Sarti–Taki, Example 8.1 and Theorem 8.4](https://arxiv.org/pdf/0903.3481#page=20). The same determinant argument works. An explicit unit representative is
\[
                    u_{13}=-c_2c_3c_5.
\]
At the six real embeddings its signs are \(+,-,-,-,-,-\). The period ball is a point. Thus the split-inclusion statement extends to \(p=13,n=1\) with (2).

For \(p=17,19\) the known automorphisms have only isolated fixed points, by the same classification. Do not invoke the uniruledness proof for them. Instead, \(n=1\) necessarily, and any two actual actions have the same determinant class by (3), the common real signs, and the single-ramified-place argument. A \(K\)-linear isometry is automatically Hodge in labelled rank one, since all complex eigenspaces have dimension one. Buskin and the norm-one span therefore prove all mixed Hodge maps algebraic. More generally this works for **any** two labelled rank-one inputs with equal Hermitian determinant class, without assuming actual automorphisms.

There are no larger odd prime orders on projective K3s by the rational rank bound. These deductions give the odd-prime assertion in the opening summary. They do not assert a geometric split inclusion for 17 or 19.

Where transcendental Hodge structures are isomorphic and all their mixed maps have been made algebraic, the mixed powers assertion follows exactly as in the manuscript, by transferring transcendental factors and using [Varesco, Corollary 2.3](https://arxiv.org/pdf/2203.09778#page=6). The CM hypothesis there is a **CM endomorphism field**, not necessarily rank-one CM type.

## 6. The cubic marking and the whole-space action

Let \(V=h^\perp\) in the rational degree-two marked K3 lattice, \(V=E^7\), \(q=\operatorname{Tr}_{E/\mathbf Q}\Phi\), with signatures \((2,5),(0,7),(0,7)\). Use the given embedding with two positive squares.

For any \(d>0\) rational, take \(b_1\) with signs \((+,-,-)\) and \(b_2\) totally negative. The four-space
\[
          U_d=\langle b_1,db_1,b_2,db_2\rangle_E
 \tag{8}
\]
embeds in \(\Phi\). Represent the displayed coefficients successively in dimensions \(7,6,5,4\). All finite completions represent them by the dimension argument of §1; the real signatures fit at every step. Hasse–Minkowski applies over \(E\).

On a pair with basis \(e,f\) and Gram \(\langle b,db\rangle\), define \(Je=f,\ Jf=-de\). Then \(J^\dagger=-J\) and \(J^2=-d\). For the \(+i\sqrt d\) eigenvalue a positive reference vector is
\[
                  e-i f/\sqrt d.
\]
The other eigenvalue gives the conjugate orientation. Choose the eigenspace, or replace \(J\) by \(-J\), so that the positive-line ball lies in the prescribed period component. For \(d=3\) the cyclotomic generator is \((-1+J)/2\) with this labelling.

The active Hermitian signature of (8) is \((1,1)\); the positive lines form a complex disc and are isotropic for \(\Phi\). The other real places are negative definite.

The closure of \(\mathrm{SO}(\Phi)(E)\) at the active place contains the real identity component by the rational Cayley chart and weak approximation. That component acts transitively on oriented positive real two-planes. Restricting to the component-preserving translates and intersecting with any given ample period chart gives a dense union of **realized disc germs**. This is not a claim that each single disc is dense or that all points of an unpolarized period domain have the prescribed class ample.

For a nonzero rational vector \(x\in U_d\), its projection to the active real space is nonzero, by injectivity of the chosen embedding on the coordinates of an \(E\)-basis. If its pairing vanished against every line of an open eigenball, it would annihilate the entire active eigenspace and, being real, also the conjugate eigenspace. This contradicts nondegeneracy. Avoiding the countably many corresponding proper analytic loci proves that the very general transcendental space is exactly \(U_d\), of rational dimension twelve. The Picard rank there is ten.

At every realized period, including special periods with still more divisors, set
\[
 P=\mathrm{NS}(S)_{\mathbf Q}\cap V,\qquad T=P^\perp_V .
\]
The period is an eigenline for \(E\), and for \(J\) on \(U_d\); extend \(J\) by zero on \(U_d^\perp\). Both actions are Hodge, and their adjoints are themselves or their negatives. Thus \(P\) and \(T\) are stable. Moreover \(U_d^\perp\subset P\), so on \(T\) the equation \(J^2=-d\) holds without any zero summand. This proves the actual transcendental structure has the imaginary quadratic action required by the transfer theorem.

For \(d=3\) use the unconditional Eisenstein row. For \(d=1\) use the Gaussian row, since \(\dim_{\mathbf Q(i)}T\le6\). Both produce algebraically split mixed linear inputs with the **fixed elliptic factors** \(D_3,D_4\), independently of any pre-existing algebraic \(E\)-action.

The lift of the prescribed cubic action to all marked coordinates is particularly explicit. Let \(a\in E\), let \(Z_T\) be the correspondence for \(a|_T\) supplied by §4 of IX.30 with transcendental projectors applied, and let \(D_i\) be a rational divisor basis of \(P\). Write \(D_i^\vee\) for the dual basis under cup product. Then
\[
               Z_a=Z_T+\sum_i D_i^\vee\boxtimes aD_i
 \tag{9}
\]
acts by \(a\) on all of \(V=T\perp P\). Here \(aD_i\) denotes the marked rational \((1,1)\) class, hence is a rational divisor class by Lefschetz. The second term kills \(T\), acts by the required matrix on \(P\), and kills \(h\). Formula (9) does not pretend that \(E\) acts unitaly on the additional rational line \(\mathbf Qh\).

The Albanese pairing is also genuine. A nonzero class in the image of \(T\) in \(H^1(C_S)\otimes H^1(D_m)\) has a nonzero pairing with some decomposable tensor of dual degree-one classes by nondegeneracy and spanning. The two classes come from different factors of the irregular surface. This verifies the linear-input notion, not the rank-63 adjoint-cylinder assertion of the original Picard-one problem.

### Simultaneous Gaussian and Eisenstein centres

A small strengthening works for **every** marking. Put
\[
                   L=E(i,\sqrt{-3}),\qquad L^+=E(\sqrt3).
\]
This is a CM extension of degree twelve over \(\mathbf Q\) and degree four over \(E\), since a cubic field is disjoint from the biquadratic field \(\mathbf Q(\zeta_{12})\). Choose \(\gamma\in L^+\) positive at one real embedding over the active place and negative at all the others. The \(E\)-form
\[
        (x,y)\longmapsto \operatorname{Tr}_{L/E}(\gamma x\bar y)
\]
has signatures \((2,2),(0,4),(0,4)\), hence embeds in the given seven-space by the same successive representation argument. Its chosen positive \(L\)-eigenline has no rational orthogonal vector in this four-space. The true transcendental rank is twelve.

Multiplication by \(i\) and by \(\sqrt{-3}\) gives both disc constructions passing through this point. Rational orthogonal translates give a dense set of such centres in the ample chart. Each centre has both fixed elliptic factor realizations. The two imaginary quadratic actions are simultaneously available at the centre, not asserted along either entire disc.

## 7. The rank-eighteen splitting condition is exact and substantive

Write \(B=U_3^\perp\), an \(E\)-ternary space negative definite at all real places, and \(L=E(\sqrt{-3})\). The two prescribed pairs in \(U_3\) become hyperbolic over \(L\).

If \(\Phi_L\) has Witt index three, then \(B_L\) is isotropic. Write an isotropic vector as \(u+\sqrt{-3}v\) with \(u,v\in B\). Separating coefficients gives
\[
                 \Phi(u,v)=0,\qquad \Phi(u)=3\Phi(v).
\]
Definiteness forces \(u,v\) to be nonzero and independent. Taking \(v,u\) as the next pair extends \(J\) as required. Conversely three such pairs visibly become hyperbolic over \(L\). The rank-six \(E\)-space has active Hermitian signature \((1,2)\), giving the two-ball and generic rational transcendental rank eighteen. At special points the argument with \(P,T\) still works, and the Eisenstein row remains unconditional.

For a finite test write \(B=\langle r,s,t\rangle\). Its even Clifford quaternion is \((-rs,-rt)\). It splits precisely when the ternary space is isotropic. At every nonsplit place of \(L/E\) a quaternion algebra becomes split under the quadratic local extension by multiplication of its invariant by two. Thus only the places of \(E\) where \(-3\) is already a square need be checked, and only finitely many of those can obstruct splitting.

### Existence of split degree-two markings for every cubic field

There is a uniform variant of the example in IX-spin. By [Bender, Theorem 1](https://msp.org/pjm/1968/25-3/p03.xhtml), the minimal polynomial of a primitive element of any totally real cubic field \(E\) is the characteristic polynomial of a rational symmetric three-by-three matrix. Its action makes \(\mathbf Q^3\) a rank-one \(E\)-space with self-adjoint field action and positive definite standard form. Hence for some totally positive \(c\in E\),
\[
                 \operatorname{Tr}_{E/\mathbf Q}\langle c\rangle
                    \simeq3\langle1\rangle.
\]

Choose a primitive element \(t\) whose active embedding is the middle of its three real values; this is possible by weak approximation. For its monic minimal polynomial \(f\), let \(a=-1/f'(t)\). Then \(a\) has signs \((+,-,-)\). The interpolation identities for the traces of \(1,t,t^2\) divided by \(f'(t)\) give \(0,0,1\), respectively. It follows that
\[
                 \operatorname{Tr}_{E/\mathbf Q}\langle a\rangle
                    \simeq U_{\rm hyp}\perp\langle-1\rangle.
\]
Indeed the vector 1 is isotropic and \(t\) is orthogonal to it with square \(-1\).

Now use
\[
            \Phi=\langle a,3a,-c,-3c,-c,-3c,-6c\rangle_E.
\]
This has the required real signatures and visibly contains three Eisenstein pairs. Its rational trace is two hyperbolic planes and the negative of
\[
                         7\langle1,3\rangle\perp3\langle6\rangle.
\]
The latter positive form is \(16\langle1\rangle\perp\langle2\rangle\): replace four copies of \(\langle3\rangle\) by four unit squares using the four-square norm identity; pair the other three copies with the three \(\langle6\rangle\)'s using \(\langle3,6\rangle\simeq\langle1,2\rangle\); and use \(\langle2,2\rangle\simeq\langle1,1\rangle\). Thus the trace is exactly the rational degree-two primitive form. A rational marking and an ample open are obtained using the period theorem and rational orthogonal approximation.

### Existence of nonsplit markings with the same rational trace

Start with such a split marking. Choose a good odd rational prime \(p\) splitting completely in the compositum of the normal closure of \(E\) and \(\mathbf Q(\sqrt{-3})\), using Chebotarev. At the three places of \(E\) over \(p\) the initial seven-form is split to Witt index three. Keep its determinant and all its other local invariants, but reverse the Hasse invariant at exactly two of those three places. The local possibilities exist in dimension seven, the product formula is unchanged, and the global classification of quadratic forms gives an \(E\)-form \(\Phi'\) with precisely these invariants.

Its rational trace has unchanged invariants everywhere: at \(p\) it is the orthogonal sum of the three local seven-spaces, two Hasse signs being reversed and all determinants unchanged. Thus \(\operatorname{Tr}\Phi'\simeq\operatorname{Tr}\Phi\). But at these two places the Witt index is now two, and \(-3\) is already a square. The extension to \(E(\sqrt{-3})\) does not repair the obstruction.

These are legitimate degree-two rational markings. Very general active periods avoid rational extra divisor classes and have Hodge endomorphism field exactly \(E\): an extension of degree dividing 21 and containing \(E\) would otherwise have degree 21, necessarily totally real, which is impossible in relative rank one for an active positive two-plane. Thus the distinction between passing and failing the rank-eighteen test is genuine even within the class of markings relevant to the original problem.

## 8. Scope of the conclusion

The algebraic mixed-map argument uses the geometric split object
\[
             W_T=(T\otimes H^1(D_m))^{\langle g,t\rangle}
\]
on **both** sides of a proposed Hodge map. A Hodge isomorphism transports the labelled cyclotomic action, but does not by itself give a geometric splitting on the second side. Formula (7) identifies exactly when the extra determinant comparison follows formally. The examples above explain why a blanket deletion of that comparison would not be justified.

The cubic discs and two-balls lie in proper extra-divisor loci. Their generic transcendental ranks are twelve and eighteen, not twenty-one. The arithmetic of the prescribed full marking and the divisor correction in (9) do give actual algebraic returns on all 21 marked coordinates there. But the imaginary quadratic field cannot act on the original odd-dimensional transcendental space. Neither density nor the existence of two different elliptic-factor realizations supplies a relative cycle over the full cubic domain or a specialization argument to the Picard-one point.

**Overall correctness:** correct.  
**Confidence:** 0.98.

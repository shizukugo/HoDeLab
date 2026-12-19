# M56 · A uniform curve bound in sextic moduli from the top Hodge line

**Scope.** Work over \(\mathbf C\). This bound concerns curves in the **coarse moduli image**, not their parametrizations in equation space. Neither rationality of the bounded curves nor rational connectedness of a singular opposite evaluation is required. The argument uses only the top Hodge line on suitable finite covers; it does not postulate a universal family or a variation of Hodge structure on the coarse space.

## 1. Statement

Let \(M\) be the coarse moduli space of smooth degree-six hypersurfaces in \(\mathbf P^5\), polarized by the hyperplane bundle. Fix a projective GIT compactification \(\overline M\) and a very ample Cartier divisor \(H\) there. For a subvariety of \(M\), degree means degree of its projective closure with respect to \(H\). The smooth-equation space has geometric quotient \(M\); see [Benoist, Theorem 1.1(i) and its proof](https://arxiv.org/pdf/1111.1589#page=2). The projective stabilizers are finite and reduced and the action is proper by [Benoist, Theorems 1.6–1.7 and Lemma 2.2](https://arxiv.org/pdf/1111.1582#page=3).

**Theorem.** There is an integer \(b\ge1\), depending only on this fixed moduli space and polarization, with the following property.

Let \(T\subset\overline M\) be a closed irreducible subvariety of dimension \(l>0\) meeting \(M\). Assume that every automorphism of the geometric generic polarized sextic of \(T\) acts trivially on its space of holomorphic four-forms. Let \(P\) be an irreducible parameter variety carrying on a dense open an actual family of smooth polarized sextics with moduli image dense in \(T\). Write \(Z\) for a smooth projective model of the total space. Then at least one of the following holds:

1. \(H^0(Z,\Omega_Z^{l+4})\ne0\).
2. Through every point of \(T\) there is an integral projective curve \(C\subset T\) with
   \[
   H\cdot C\le \bigl(b\,l(l+1)\bigr)^l. \tag{1}
   \]

In particular the bound can be made independent of \(l\), since \(l\le461-35=426\). The integer \(b\) is obtained from finitely many choices and is not numerically computed here.

When \(l=0\), the same automorphism assumption implies \(H^0(Z,\Omega_Z^4)\ne0\).

The application to the moving resultant [M15](../proofs/vi-orbit.md) is that the first alternative is impossible there, for **all** \(r\ge q\ge2\), without any upper bound on the parameter degree or dimension.

## 2. Two facts about covers and Hodge extensions

We give the details needed to keep finite descent separate from birational resolution.

### 2.1. Finite smooth covers

Suppose \(B\) is smooth projective, \(D=\sum D_i\) a reduced simple normal crossings divisor, and a finite extension of \(\mathbf C(B)\) is given whose normalization is étale above \(B\setminus D\). There is a finite **Galois** cover \(p:S\to B\) with \(S\) smooth projective, dominating that normalization, for which the branch support and its reduced inverse image are SNC. The ramification indices over the \(D_i\) can be required to be divisible by prescribed integers.

Here is the construction. First take the Galois closure of the given function field extension. It is still étale away from \(D\). For each \(i\) choose \(N_i\) divisible by the required integer and by the inertia order above \(D_i\). Apply the cyclic-root construction of [Viehweg, *Quasi-Projective Moduli for Polarized Manifolds*, Lemma 2.5 and Corollary 2.6](https://page.mi.fu-berlin.de/esnault/books/vibuch.pdf#page=62). More explicitly, for each \(i\) take \(\dim B\) general auxiliary divisors \(H_{ia}\) such that \(D_i+H_{ia}\) belongs to the \(N_i\)-th power of a sufficiently ample line bundle, with all the divisors in SNC position. Normalize in the compositum of the cyclic extensions taking these roots. This compositum is Galois since the ground field contains the roots of unity.

Locally at a point of \(D_i\) at least one of the corresponding \(H_{ia}\) misses the point. Thus, up to roots of analytic units, the construction takes the \(N_i\)-th root of a local equation of \(D_i\), and then independent roots of the auxiliary local coordinates. Away from \(D_i\) only the auxiliary roots are needed. This gives smoothness and normal crossings, including the auxiliary branch. Normalize further in the compositum with the original Galois closure. The ramification divisibility kills its inertia over the \(D_i\); the further normalization is étale over the smooth root cover by Abhyankar's lemma and purity, as in the cited Corollary 2.6. The composite field is Galois over \(\mathbf C(B)\). This proves the assertion.

In particular, **no resolution of a finite cover is being declared finite**. All resolutions needed to make the branch support SNC are made on the base before this construction. Auxiliary branch divisors need not be part of the original boundary.

### 2.2. Hodge lines on the covers

Suppose \(S\) is smooth projective and carries a smooth projective family of sextic fourfolds over \(S^o\), with \(S\setminus S^o\) SNC. After a finite smooth cover as above the boundary monodromies on \(R^4\) can be made unipotent. Indeed they are quasi-unipotent; take ramification indices divisible by the orders of their semisimple parts. See the proof of [Viehweg, Theorem 6.4 and Addendum 6.5](https://page.mi.fu-berlin.de/esnault/books/vibuch.pdf#page=175). The monodromies of auxiliary branch components over the original smooth open are trivial. We may shrink the open further by SNC divisors where the family is already smooth.

In the unipotent case let \(L_S\) denote the canonical extension of \(F^4\). It is a line bundle. We use the following three facts.

* **Positivity.** The Hodge metric induces on \(L_S\) a singular Hermitian metric of semipositive curvature current, and \(L_S\) is nef by [Fujino–Fujisawa, *On semipositivity theorems*, Theorem 1.1 and Corollary 1.2](https://arxiv.org/pdf/1701.02039#page=1). Their lowest nonzero filtration piece is here \(F^4\). The curvature on the smooth open is given by their Lemma 2.8.
* **Filtered pullback.** For a morphism \(a:V\to S\) of smooth varieties with SNC boundaries, with the source boundary containing the inverse image of the target boundary and the generic image in \(S^o\), the canonical extension of the pulled-back Hodge line is \(a^*L_S\). Dominance is not required. This is [Fujino–Fujisawa–Saito, *Some remarks on the semipositivity theorems*, Proposition 4.3 and Remark 4.4(ii)](https://ems.press/content/serial-article-files/41220#page=22). In local coordinates the residues of the pulled-back logarithmic connection are sums, with nonnegative integral coefficients, of commuting nilpotent residues, so the underlying extension remains canonical. The filtrations are by subbundles and coincide on the dense open.
* **Identification with the relative dualizing image.** Compactify the family over \(S\) and resolve its total space, unchanged over the smooth open, obtaining \(f:\mathcal X\to S\) projective with \(\mathcal X\) smooth projective. Then
  \[
  f_*\omega_{\mathcal X/S}=L_S. \tag{2}
  \]
  Here \(\omega_{\mathcal X/S}=\omega_{\mathcal X}\otimes f^*\omega_S^{-1}\). Use [Fujino–Fujisawa, *Variations of mixed Hodge structure and semipositivity theorems*, Theorem 7.1(3)](https://ems.press/content/serial-article-files/41240#page=53), with no horizontal divisor, relative dimension four and \(i=0\). The dual of \(\operatorname{Gr}_F^0 R^4\) is identified with \(F^4\) by the perfect fiberwise pairing. Their Theorem 7.3(b) and Remark 7.4 specify that without unipotence the relevant extension is the **upper** extension, with residue eigenvalues in \((-1,0]\); the lower extension uses \([0,1)\). They coincide in the unipotent case.

In particular (2) does not rely on flatness of the compactification or a general base-change assertion for its relative dualizing direct image. The filtered pullback assertion is used only after achieving unipotent monodromies.

## 3. Uniform positivity by a finite stratification

Let \(A\subset\overline M\) be any positive-dimensional irreducible closed subvariety meeting \(M\). Take a projective resolution \(B\to A\). We first obtain an actual family on a finite cover of a dense open. Indeed, take a closed point of the generic fiber of the smooth-equation parameter space over the generic moduli point of \(A\). Its residue field is finite over \(\mathbf C(A)\). After normalization and shrinking, this gives a finite étale cover carrying a morphism to the smooth-equation space, hence an actual smooth family. We may arrange that \(B\to A\) is an isomorphism on the chosen open.

Resolve the boundary of \(B\), leaving the open unchanged, and apply §2.1 to obtain a smooth projective finite cover \(S_0\to B\) dominating that normalization. The family is defined and smooth over the inverse image of the chosen open. By §2.2 obtain a further finite smooth cover \(S\to S_0\) with unipotent monodromies; its inverse boundary is SNC. The composite \(S\to B\) is finite. We need no Galois assertion about this composite. Write \(h:S\to A\) for its composition with the resolution. Thus \(h\) is generically finite and surjective, though not asserted finite over \(A\).

The line \(L_S\) is big as well as nef. To see this, restrict to a dense open where the moduli map has injective differential into the fixed projective embedding. This holds by generic finiteness and characteristic zero. Any infinitesimal equation change induced by a projective coordinate change is killed by the moduli differential. The top Higgs map for a smooth sextic, on the space of embedded infinitesimal deformations modulo coordinates, is multiplication
\[
R_6\longrightarrow\operatorname{Hom}(R_0,R_6),
\]
and is injective. This is the Griffiths–Carlson description of the period differential; see [Voisin, Theorem 0.4 and equations (4)–(5)](https://arxiv.org/html/2004.09310v1#S0.Thmtheo4). Equivalently the map contracts the Kodaira–Spencer class with the nowhere vanishing volume form. The kernel of embedded Kodaira–Spencer consists exactly of coordinate directions by the hypersurface normal and Euler sequences. Thus the curvature of \(L_S\) is positive definite on a dense open, by the curvature formula in §2.2.

The positive current of that section has strictly positive absolutely continuous top-power integral. By [Boucksom, *On the volume of a line bundle*, Theorem 1.2](https://arxiv.org/pdf/math/0201031#page=2), \(L_S\) has positive volume. This establishes bigness on the compactification, not just positivity on a quasi-projective open.

Consequently there is an integer \(b_A\ge1\) and an effective divisor \(E_S\) such that
\[
b_A L_S\sim h^*H+E_S. \tag{3}
\]
Indeed bigness allows subtraction of a fixed divisor after taking a sufficiently high power. Shrink the chosen open in \(A\) further to miss \(h(E_S)\), the exceptional images and all the branch images. The shrinking leaves a nonempty open \(U_A\) because \(h\) is proper and generically finite. On \(U_A\), the resolution is an isomorphism and the cover is finite étale.

Starting with \(\overline M\), repeat this construction on irreducible components of the omitted closed subsets meeting \(M\). Noetherian induction gives finitely many such charts covering the positive-dimensional generic points of interest; zero-dimensional remnants require no positivity argument. Put
\[
b=\max_A b_A.
\]
This construction makes no assumption on the generic automorphism characters of the ambient charts. The automorphism hypothesis will enter only for the given \(T\).

## 4. Restriction and descent of a rational divisor

Choose a chart \(U_A\) containing the generic point of \(T\). There is a smooth projective resolution \(\rho:X\to T\) together with a morphism \(X\to B\) lifting \(T\to A\): resolve the closure of the graph of the rational lift defined on the chart open. Arrange by further resolution that the complement of the inverse image of that open is SNC.

The pullback \(X\times_B S\to X\) is **finite**. Choose a component dominating \(X\) and take its normalization. Its function field is a finite extension of \(K=\mathbf C(T)\), étale over the chosen open. By §2.1 there is a finite Galois cover
\[
p:V\longrightarrow X
\]
with \(V\) smooth projective, dominating the normalized component, with SNC branch support and SNC inverse boundary. In particular there is an actual morphism \(a:V\to S\). The extra auxiliary branch of \(p\) is allowed. We have a commuting diagram of morphisms in the sense that \(h a=\rho p\) as maps to \(\overline M\).

The pulled-back family over the good open of \(V\) has unipotent monodromies: for each new boundary prime, its local monodromy is the relevant product of commuting unipotent local monodromies, raised to their pullback multiplicities. Thus by filtered pullback
\[
L_V=a^*L_S. \tag{4}
\]
This remains valid when the image of \(V\) has smaller dimension than \(S\). The generic image avoids \(E_S\), so its divisor pullback in (3) is effective rather than undefined.

The top Hodge line of the geometric generic sextic descends to a one-dimensional \(K\)-vector space. In fact any two geometric polarized presentations of that sextic are isomorphic, and all their isomorphisms induce the same linear identification of top forms by the automorphism hypothesis. These identifications satisfy the cocycle identity. Ordinary Galois descent of a vector space gives the assertion. It is unnecessary to descend the sextic itself.

Choose a nonzero generator \(\tau\) of this descended line. It defines a rational section of \(L_V\). We claim that
\[
D_V=\operatorname{div}_{L_V}(\tau)
\]
is invariant under \(\operatorname{Gal}(V/X)\), including its boundary components.

Indeed for a deck transformation \(\sigma\), the two generic families on \(V\) and its transform become isomorphic after a finite extension of \(\mathbf C(V)\). Take a smooth projective model \(W\) of that extension mapping to \(V\), with SNC boundary containing both inverse boundaries and the complement of an open where the generic isomorphism spreads out. The two extended Hodge lines on \(W\) are identified by §2.2: both are the corresponding unipotent filtered extensions, and the isomorphism on the open respects the filtered local systems. The generators agree by their definition, so the pullbacks of \(D_V\) and \(\sigma^*D_V\) agree. A proper generically finite surjection detects equality of divisors by looking over the generic point of each prime. Thus \(D_V=\sigma^*D_V\). This comparison uses a resolution only for detecting equality, not as a finite descent morphism.

Since \(p\) is finite Galois, the primes above each prime \(B_0\subset X\) are permuted transitively and have a common ramification index \(e_{B_0}\). Define a rational divisor \(N\) on \(X\) by
\[
\operatorname{coeff}_{B_0}N=
\frac{\operatorname{coeff}_{B'}D_V}{e_{B_0}},
\qquad B'\mid B_0 .
\]
Then \(p^*N=D_V\) as divisors. In particular \(N\) is nef since its pullback is nef and \(p\) is finite surjective. Its fractional coefficients occur only on the SNC branch support of \(p\).

Pull back (3) by \(a\), use (4), and push down by \(p\), dividing by its degree. Pushforward of a principal divisor under a finite surjection is principal by the norm. We obtain
\[
N\sim_{\mathbf Q}\frac{1}{b_A}\rho^*H+E,\qquad E\ge0. \tag{5}
\]
In particular \(N\) is big. This is the uniform lower comparison we require. It does not assert that \(\lceil N\rceil\) is nef or that there is a VHS on the coarse moduli space.

## 5. An adjoint section at a general point

Set
\[
\Delta=\lceil N\rceil-N.
\]
Its coefficients are in \([0,1)\) and its support is SNC, so \((X,\Delta)\) is klt.

Let \(x\) lie outside the support of \(E\) and in the isomorphism locus of \(\rho\). For every irreducible positive-dimensional \(W\subset X\) containing \(x\), put \(k=\dim W\). We have
\[
N^k\cdot W\ \ge\ b_A^{-k}\deg_H\rho(W)
\ \ge\ b^{-k}\deg_H\rho(W). \tag{6}
\]
Indeed let \(J=b_A^{-1}\rho^*H\). Both \(N\) and \(J\) are nef, and \(W\) is not contained in the effective divisor of (5). Factor \(N^k-J^k\) as \((N-J)\sum_{i=0}^{k-1}N^iJ^{k-1-i}\) and intersect with \(W\). All the resulting intersections on the effective restricted divisor are nonnegative.

Suppose every curve through \(\rho(x)\) has degree greater than \(B_l=(b\,l(l+1))^l\). Then every \(\rho(W)\) has degree greater than \(B_l\): cut it properly by \(k-1\) general linear hyperplanes through \(\rho(x)\) and retain an integral curve component through this point. The sum of the degrees with positive multiplicities is \(\deg_H\rho(W)\).

Choose a Kodaira decomposition \(N\sim_{\mathbf Q}A_0+D\) with \(A_0\) ample and \(D\ge0\). For sufficiently small rational \(0<\delta<1/2\), the pair \((X,\Delta+\delta D)\) is klt. This follows on a log resolution of the fixed divisors. Put
\[
N_\delta=(1-\delta)N+\delta A_0,
\]
which is ample. By (6), for every \(W\) as above,
\[
N_\delta^k\cdot W\ge (1-\delta)^k N^k\cdot W
> \left(\frac{l(l+1)}2\right)^k .
\]
Here we used \(k\le l\), \(b\ge1\) and the definition of \(B_l\).

Apply [Fujino, *Effective Base Point Free Theorem for Log Canonical Pairs, II*, Theorem 1.1](https://www.math.kyoto-u.ac.jp/~fujino/effective2-final.pdf#page=1) to the integral line bundle
\[
K_X+\lceil N\rceil
\equiv K_X+(\Delta+\delta D)+N_\delta .
\]
The theorem requires an ample rational divisor, which is why the perturbation was made. With \(c(k)=l(l+1)/2\) for every \(k\), the intersection hypotheses have just been checked and \(\sum_{k=1}^l k/c(k)=1\). We obtain a global section **not vanishing at \(x\)**.

Thus if this adjoint space is zero, there is a curve of degree at most \(B_l\) at every point of a dense open of \(T\). The bounded-degree conclusion extends to every point of \(T\): use the projective Chow spaces of effective one-cycles on the fixed projective \(T\) of degrees \(1,\ldots,B_l\) and their closed support incidence. In Chow coordinates the condition that a point belong to the support is that the Chow form vanish on all complementary linear spaces containing the point; see [Rydh, *Families of cycles*, §§17.1–17.3](https://people.kth.se/~dary/thesis/thesis-paperIV.pdf#page=66). The finite union of the incidence images is closed by properness. At a limiting point retain a reduced irreducible component of the supporting cycle through it.

## 6. Ramification, upper extension and the absolute form

Represent a nonzero section of \(K_X+\lceil N\rceil\) by a rational \(l\)-form \(\eta\) on \(X\). At a prime of \(X\) write \(n\) for the coefficient of \(N\) and \(e\) for the ramification index of a prime above it in \(V\). The coefficient of \(D_V\) there is \(en\in\mathbf Z\). The divisor of \(p^*\eta\otimes\tau\), as a rational section of \(K_V+L_V\), has order at least
\[
-e\lceil n\rceil+(e-1)+en
=e-1-e(\lceil n\rceil-n)\ge0. \tag{7}
\]
Indeed \(e(\lceil n\rceil-n)\) is an integer in \([0,e-1]\). The term \(e-1\) is the characteristic-zero ramification contribution to a top differential. Since \(p\) is finite there are no exceptional divisors over higher codimension to check. This proves extension on all of \(V\).

Formula (7) explains the **ceiling** and the upper extension convention. We are not pulling a non-unipotent upper extension through a ramified morphism as though it were unipotent. Instead the actual unipotent extension upstairs determines the rational coefficients downstairs, and the canonical ramification divisor supplies precisely the missing orders.

Let \(f:\mathcal X_V\to V\) be a smooth projective model of the pulled-back family, as in §2.2 (the total space is smooth, the morphism need only be smooth over the good open). By (2) and projection formula,
\[
H^0(V,\omega_V\otimes L_V)
=H^0(\mathcal X_V,\omega_{\mathcal X_V}).
\]
Thus (7) defines a nonzero regular absolute \((l+4)\)-form \(\theta\) on \(\mathcal X_V\). At the generic point it is the canonical product of the base top differential \(p^*\eta\) with the relative four-form \(\tau\).

## 7. Descent to an arbitrary dominating parameter space

This step matters when the dimension of the parameter space exceeds the dimension of the moduli image. Equality of relative forms modulo all differentials on \(P\) alone would not suffice for the desired conclusion.

Let \(K=\mathbf C(T)\), \(K'=\mathbf C(V)\), and \(F=\mathbf C(P)\). Choose a finite Galois extension \(F'/F\) containing an embedding of \(K'\) over \(K\) and over which the generic polarized sextic of the given family is isomorphic to the corresponding sextic from \(V\). Such an extension exists because the two geometric generic presentations have the same moduli point. Take a smooth projective model \(Z'\) of the total space after this extension of the parameter field. It has a dominant rational map to \(\mathcal X_V\) via that isomorphism. Pulling back \(\theta\) gives a nonzero regular \((l+4)\)-form on \(Z'\): nonzero by dominance and characteristic zero, regular since a rational map from a smooth variety to a proper variety is regular in codimension one and differential forms extend across codimension at least two.

We verify invariance under \(\operatorname{Gal}(F'/F)\) on function fields. Two choices related by a conjugation compare two conjugate presentations of the sextic from \(K'\) by a polarized isomorphism over \(F'\). Both presentations are defined over the algebraic closure of \(K\) in a common algebraic overfield. The scheme of polarized isomorphisms between them is finite: geometrically, once nonempty, it is a torsor under the finite polarized automorphism group. In this hypersurface setting these are projective isomorphisms since the hyperplane system is complete. Thus the comparison isomorphism is itself defined over a finite algebraic extension of \(K\); it cannot depend on additional transcendental parameters of \(F/K\).

Over this algebraic extension of \(K\), the two compared total function fields have transcendence degree exactly \(l+4\) over \(\mathbf C\). Their absolute top differential lines are canonically the determinant of the base differentials tensored with the relative canonical line. The comparisons fix the base differential coming from \(\eta\) and identify the relative four-forms exactly, by the definition of the descended generator \(\tau\). They therefore identify the **absolute** top differentials before further pullback to \(F'\). This proves the required invariance, without a choice of a splitting of the differential sequence on \(P\).

The generic sextic is geometrically integral, so extending the parameter field to \(F'\) gives a Galois extension of the total function field with the same group. Finite separable field extension commutes with Kähler differentials over \(\mathbf C\). Invariance consequently gives a nonzero rational \((l+4)\)-form on \(Z\).

This form is regular. Normalize \(Z\) in the finite extension just used and take a resolution of the normalization. The resulting smooth projective variety is birational to \(Z'\), so the pulled-back form is regular there. At a generic point of a prime of \(Z\) and of a prime in the normalization above it, take transverse analytic parameters with \(z=u^e\), and use the same remaining coordinates after shrinking near a general point of the prime, where the map along the prime is étale. The normalization is smooth at such general points. A pole of order \(m\ge1\) in a coefficient without \(dz\) retains order \(em\); a pole in a coefficient with \(dz\) retains order \(em-e+1\ge1\). The corresponding coordinate slots are independent. Hence no pole can disappear on pullback. There are no divisorial poles on \(Z\), and \(Z\) is smooth.

This proves alternative 1 whenever the adjoint section of §5 exists. The previously established alternative when there is no section proves the theorem.

For \(l=0\) start with the volume form on the fixed geometric sextic, without using §§3–6. The same finite-isomorphism comparison and pole argument descend its pullback to a nonzero regular four-form on \(Z\).

## 8. The relative graph kills every positive holomorphic degree

We now specialize to [M15](../proofs/vi-orbit.md) with \(Y=\mathbf P^5\), smooth sextic members and arbitrary \(r\ge q\ge2\). Use its one-pair condition and its notation for a resolution \(M_1\) of the total smooth-member incidence closure, unchanged on that incidence, and the open \(B_1\subset M_1\) of pairs passing the test. It is nonempty and the projection \(p_1:B_1\to\mathbf P^5\) is smooth of relative dimension \(n=r-1\). Write \(f_1:M_1\to\mathbf P^5\). The smooth-member incidence is irreducible since it is smooth with integral fibers over an irreducible open of parameter space, so \(B_1\) is dense in \(M_1\).

On
\[
W=M_1\times_{\mathbf P^5}B_1
\]
with projections \(a_1,b_1\), M15 proves the relative graph relation
\[
q![\Gamma]=P(h_1,h_2,c_1(\mathcal O_{\mathbf P^5}(1))).
\]
Here \(h_i\) are the parameter hyperplane classes, pulled back from the indicated factor. This relation precedes any choice of Hodge lift or marking in that argument.

Take any \(\beta\in H^{p,0}(M_1)\), \(p>0\). Multiply the graph relation by \(a_1^*\beta\) and push by \(b_1\). The graph gives \(q!\beta|_{B_1}\). By the same projection formula and smooth base change as in M15, every term on the right contains a pullback of a factor
\[
(f_1)_*(\beta h_1^j)
\in H^{p+j-n,\;j-n}(\mathbf P^5).
\]
Every such group vanishes: negative indices give zero and otherwise the two indices differ by \(p>0\), while projective space has only diagonal Hodge types. Hence \(\beta|_{B_1}=0\).

The kernel of restriction to \(B_1\) has geometric coniveau at least one. By [F6](../foundations/scope.md), or [Voisin, Theorem 4.4 and Corollary 4.5](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/JOMP_V01N01P02Paper.pdf#page=25), its complexification cannot meet \(H^{p,0}\) nontrivially. Therefore
\[
H^0(M_1,\Omega_{M_1}^p)=0\qquad(p>0). \tag{8}
\]

No claim about integrality, rational singularities or rational connectedness of a generic opposite evaluation is needed. In particular there is no cotangent-filtration argument on singular fibers.

Apply the theorem to the closure \(T\) of the moduli image of this family. If the geometric generic automorphism group is trivial on the volume line, (8) rules out \(l=0\) and rules out alternative 1 for every \(l>0\). The bound (1) follows even through special moduli points of \(T\).

## 9. The automorphism hypothesis and its boundary

The hypothesis is automatic at a sextic with stabilizer precisely the group generated by the block sign on two of its six variables, provided its equation is invariant. Indeed the determinant is \(+1\), and the action on the residue volume form is determinant divided by the scalar action on the equation.

The condition that all the polarized automorphisms act trivially on the volume line is open on the smooth moduli space. In the smooth-equation parameter space the relative stabilizer is proper and quasi-finite, hence finite, by the separatedness and finiteness results in §1. Its action on the top line is an algebraic character, with values in a finite set of roots of unity since the orders of the geometric stabilizers in this finite family are bounded. The nontrivial-character locus is therefore closed in the stabilizer. Its finite image is closed and invariant, hence has closed image in the geometric GIT quotient. Thus a single good point of an irreducible moduli image suffices for the generic hypothesis.

The theorem does not replace this condition by finite stabilizers alone. A nontrivial action on the volume line obstructs the canonical generic identification used in §§4 and 7. Nor does (1) give bounded lifts of the curves to the original polynomial parameter space. It is a bounded-degree conclusion in the fixed moduli embedding, independent of the degrees, dimensions and ramification of the original parametrization.

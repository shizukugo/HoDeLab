# Referee note: OG10 transport, algebraic input and Chern realizations

**Verdict.** The main implications of §§1–2 and the constructions of §4 pass, conditional on the minimal-rank input of §3. There is a genuine conditional transport criterion for reflexive sheaves, not merely for bundles. The sign in the trial is correct, but one of its references prints the opposite sign, and another states an unnecessarily strong equality criterion which is false as written. Below I give a direct proof avoiding both problems. The positive-square construction does not furnish the missing equality. No Hodge or standard conjecture is required.

## 1. Marking, specialization and algebraic cycle input

The trace-line construction agrees with `research/reviews/viii-og-ref.md` §2 and `research/reviews/viii-twistor-ref.md` §3. In particular, for monic \(f\) the identities
\[
\operatorname{Tr}(1/f'(t))=\operatorname{Tr}(t/f'(t))=0,\qquad
\operatorname{Tr}(t^2/f'(t))=1
\]
give the claimed rational Witt decomposition. The active middle root gives the required signs. Rational orthogonal conjugation can place the positive eigenline in the ample cone. No identification of the integral lattice with an orthogonal sum of the integral transcendental and Néron–Severi lattices is needed.

The CM specialization works. The \(E\)-orthogonal complement of \(F\) is also its rational trace-orthogonal complement. A rational vector in \(F\) with zero active projection vanishes. Thus the rational transcendental space at \(Q\) is exactly \(F\); on the tenfold its complement has rank eighteen. The rational algebraic envelope of the Hodge circle on \(F\) has, after splitting, the three independent rotation factors: its Lie algebra contains the active plane rotation line and therefore all its conjugate lines. The self-adjoint part of its commutant is precisely \(E\).

**Small correction to §1, line 18.** Say that \(K^\times\) acts by *\(E\)-similitudes of \(\Phi|_F\)*, not generally by rational similitudes of the Beauville form. Indeed
\[
q(kx,ky)=\operatorname{Tr}_{E/\mathbf Q}
      (N_{K/E}(k)\Phi(x,y)).
\]
Taking \(k=t\in E\) primitive gives multiplier \(t^2\notin\mathbf Q\). The norm-one subgroup does act by rational isometries, which is all the argument requires.

### The actual nearby resolution

The strengthened choice of \(Y\) as a nearby resolution with the original polarization is justified, not just a birational identification. A nonproportional equal-reduced-polynomial rank-one summand has Mukai vector \((1,D,-1)\), with \(D\perp h\), and stability forces \(D^2+2\ge-2\). On a compact neighborhood of the original polarized period, the negative definite forms on the complements of \(\langle h,\Re\sigma,\Im\sigma\rangle\) are uniformly definite relative to a fixed Euclidean norm. Only finitely many integral \(D\ne0\) with \(D^2\ge-4\) can therefore define walls there. None meets the original Picard-one point. Shrink the neighborhood, retaining ampleness and excluding those walls.

This is compatible with [Perego–Rapagnetta, Definition 2.17, Propositions 2.22–2.23, Corollary 2.24 and §3.2](https://arxiv.org/pdf/1008.0190). Their local product argument gives the relative reduced blow-up with the correct fibres over a smooth curve; their proof of Proposition 3.9 explicitly uses local period curves and the relative semi-universal construction on the constant local systems. Restrict the polarized local family to such a disk, with the auxiliary line bundle trivial for \(c_1(v)=0\). The pullback of the Mukai identification and the exceptional class give compatible markings. Local Torelli identifies the resulting nearby marked resolution with the required branch. The original active ample ray persists by openness in the real \((1,1)\)-bundle. The earlier reviews’ alternative via [Onorati’s birational Torelli corollary](https://arxiv.org/pdf/2002.04129) remains sufficient for cycle algebraicity alone, but would not by itself identify a particular exceptional divisor on a prescribed branch.

### Cycle algebraicity

[Buskin, Theorem 1.1 and its CM corollary](https://arxiv.org/pdf/1510.02852) applies to the projective K3 \(S'\). The norm-one elements, extended by identity on its algebraic part, give rational Hodge isometries. Their rational span on \(F\) is the whole CM field. For an elementary verification write \(K=E[J]\), \(J^2=-d_1d_2\), and choose \(x=eJ\) with \(x^2\notin\mathbf Q\). Such \(e\) exists by varying its real conjugates. Then \(\mathbf Q(x)=K\). The elements \((1+sx)/(1-sx)\) for rational \(s\) have norm one; a rational linear functional annihilating them annihilates all coefficients of their power series at zero, hence annihilates \(K\).

The correspondence on the stable locus inducing the Mukai map on degree two is \(-\mathrm{ch}_2(\mathcal F)/\rho\) in the convention of [Perego–Rapagnetta §3.2, Lemma 3.6, Proposition 3.9 and Theorem 1.7](https://arxiv.org/pdf/1008.0190). Close a rational representing cycle in the product with the resolution. The discrepancy of its degree-two action from the Hodge isometry lands in the span of boundary divisors by cohomology with supports. It vanishes on \(F\), since there is no Hodge map from that transcendental structure to a Tate structure. The usual K3 projector removing degrees zero and four and the inverse divisor Gram term is algebraic. Applying the correspondence in both factors, then the tenfold diagonal, gives the \(F\)-block of \(C(a)\); the remaining \(M\)-block consists of divisor products. This proves actual rational cycle algebraicity at the CM seed, not just integrality of a Hodge class. Positive integer multiplication clears cycle denominators.

### Degree-four constants

[Rapagnetta’s computation](https://arxiv.org/pdf/math/0606409) gives \(b_2=24\) and \(c=945\); [de Cataldo–Rapagnetta–Saccà, Theorem A](https://arxiv.org/pdf/1905.03217) gives \(b_4=300\). Contracting the two tensor slots of \(C(B)\) in the polarized Fujiki identity gives exactly
\[
\int C(B)v^8=\frac c9q(v)^3
  \left(\operatorname{tr}B\,q(v)+8q(Bv,v)\right).
\]
Vanishing identically implies \(8B+\operatorname{tr}(B)\mathrm{id}=0\), whence \(32\operatorname{tr}(B)=0\). The dimensions now prove the isomorphism with \(\operatorname{Sym}^2 V\). The decomposition \(C(E)\oplus\operatorname{Sym}^2M\), and both the normalization and sign of (2), follow. In particular the subtraction defining the residual algebraic block must use \(A_a\) on all of \(V\), as the trial does.

## 2. Signed curvature argument and transport

### A citation trap and a direct repair

[Markman, Lemma 2.4](https://arxiv.org/html/1105.3223v4#S2.Thmthm4) gives exactly
\[
c_2(\mathcal End G)=-2r\kappa_2(G)=2r\beta(G).
\]
However, [his Theorem 6.11, equation (6.3)](https://arxiv.org/html/1105.3223v4#S6.E3) prints the lower bound with \(\kappa_2\), not \(-\kappa_2\). This is incompatible even with the strictly positive ordinary energy of a nonflat stable bundle with \(c_1=0\). Do not use that displayed inequality literally.

There is a separate issue with [Verbitsky, Claim 3.21 and Corollary 3.24](https://arxiv.org/html/alg-geom/9712012v2#S3.SS4). The inequality of absolute values follows from the two norm identities, but equality at the **negative** extreme does not force the non-\((1,1)\) summand to vanish. For instance on a flat hyperkähler torus with two quaternionic blocks, the difference of their \(I\)-Kähler forms, multiplied by a fixed nonzero skew-Hermitian traceless matrix, is primitive of \(I\)-type \((1,1)\) and purely of \(J\)-type \((2,0)+(0,2)\) for orthogonal \(J\). It gives equality of absolute values without invariance. Moreover a line bundle of nonzero degree always has zero discriminant but cannot be hyperholomorphic as an ordinary line bundle. The projective, one-sided equality needed in the trial avoids both issues.

Here is a direct proof at the required reflexive scope.

Let \(A=\mathcal End G\). By [Markman, Proposition 6.6](https://arxiv.org/html/1105.3223v4#S6.Thmthm6), valid for a stable twisted reflexive sheaf on a compact Kähler manifold, \(A\) is an ordinary reflexive polystable sheaf. It has \(c_1=0\). By [Bando–Siu, Theorems 2 and 3, pp. 39–40](https://people.math.harvard.edu/~siu/bando_joint_paper/index.html), on its bundle locus \(U\) it has an admissible Hermite–Einstein connection with curvature \(F_A\in L^2\), of type \((1,1)\) and primitive. One can take the direct sum of the stable summands’ connections.

For completeness the Chern–Weil class here really can be integrated against the *rotated* Kähler power, even for a singular reflexive sheaf. The degree-four form
\[
T=\frac1{8\pi^2}\operatorname{Tr}(F_A\wedge F_A)
\]
is \(L^1\) and closed on \(U\). Its \(L^1\) extension is closed as a current on the whole manifold. Indeed \(R=dT\) is supported on the analytic set \(S=Y\setminus U\) of real codimension at least six. Locally, if a smooth function \(f\) vanishes on \(S\), multiply a test form \(f\varphi\) by a cutoff supported within distance \(2\delta\) of \(S\), equal to one near \(S\), with derivative \(O(\delta^{-1})\). Since \(f=O(\delta)\) there, the resulting bound for \(R(f\varphi)\) tends to zero by the absolute continuity of the \(L^1\) integral. Thus \(fR=0\), and \(dR=0\) implies \(df\wedge R=0\). At a smooth point of \(S\), taking independent normal coordinates shows that this degree-five current must vanish, since there are at least six independent normal covectors. Repeat on the successive lower-dimensional singular sets. This proves closedness. Its class is \(-\mathrm{ch}_2(A)=c_2(A)\) by ordinary Chern–Weil on \(U\) and injectivity of \(H^4(Y)\to H^4(U)\). This argument needs no assumption about the local topological triviality of the reflexive bundle near its singularities.

Use the inner product \(-\operatorname{Tr}\) on skew-Hermitian matrices. The original curvature is orthogonal to the entire triple of Kähler forms, so the rotated \((1,1)\) part remains primitive. With the real non-\((1,1)\) part denoted \(F_A^\perp\), Hodge–Riemann gives
\[
\begin{aligned}
\int c_2(A)\omega^8&=\frac{8!}{8\pi^2}\|F_A\|^2,\\
\int c_2(A)p_0^8&=\frac{8!}{8\pi^2}
  \left(\|F_A\|^2-2\|F_A^\perp\|^2\right).
\end{aligned}
\]
Thus in the trial's conventions
\[
\boxed{\epsilon(\beta(G))=\frac{6}{\pi^2r}\|F_A^\perp\|^2\ge0.}
\]
Equality makes the curvature of type \((1,1)\) for two independent induced structures, hence invariant under the generated quaternionic rotations. This is projective hyperholomorphicity in Markman’s Definition 6.8. No twisted Hermite–Einstein extension theorem beyond the ordinary endomorphism-sheaf argument is necessary.

### Openness and the numerical signs

The determinant bound in §1 proves stability openness for a fixed torsion-free sheaf. Indeed a fixed embedding into \(\mathcal O(mH)^{\oplus l}\) bounds a rank-\(j\) subsheaf by an effective class \(jmH-c_1\); pairing with a finite collection of nearby Kähler classes bounds its coordinates whenever its degree is bounded above. For twisted subsheaves apply this to the ordinary \(\mathcal Hom(G,G')\subset\mathcal End G\), testing only intermediate ranks. One does not infer openness of polystability.

Consequently the inactive variation gives precisely \(s^2(a_0-a_i)\). The original energy is
\[
\int C(a)\omega^8=\frac{8c}{9}(2a_0+a_1+a_2),
\]
strictly positive for nonzero \(\beta\), since zero curvature energy of \(A\) implies zero degree-four class. This verifies (4).

**Qualification to (5), line 60.** Explicitly retain the hypothesis \(a\notin\mathbf Q\) for the strict inequality. For scalar \(a\) the expression is zero for every isotropic \(\lambda\), even for a real stable example: \(T_Y\) is stable by irreducible hyperkähler holonomy and has \(c_2(T_Y)=\frac32C(1)\) by [Beckmann–Song, Proposition 4.2](https://www.math.uni-bonn.de/people/beckmann/Files/Second_Chern_class_HK.pdf). For nonscalar \(a\) the conjugates are distinct and every nonzero rational vector has nonzero inactive projections, so strict positivity is correct. The \(t^3\) coefficient divided by \(\binom83\) gives \(8c/63\), as stated.

### Generic ray, semistable reduction and scalar defect

The generic active ray calculation is correct. Algebraic-linear independence of the coordinates of \(\omega\) in an algebraic basis of \(M_0\) survives rescaling. It implies both \(d(D)\ne0\) for nonzero rational divisor classes and the Lie-envelope assertion: rational linear equations on the Lie algebra annihilating \(p_j\wedge\omega\) annihilate all \(p_j\wedge M_0\); brackets generate \(\mathfrak{so}(V_0)\), and Galois conjugation gives the other two simple factors. The rational representation on \(V\) is irreducible because the three inequivalent standard summands are transitively conjugate.

There is also the trial's shorter proof for a stable equality object: vary the Kähler class on the unit positive sheet. At the local minimum,
\[
q(B\omega,v)=0\qquad(v\perp\omega,\ v\in H^{1,1}_{\mathbf R}).
\]
Since \(B\) preserves \(H^{1,1}\), this and the equality imply \(B\omega=a_0\omega\). Independence of the coordinates and Galois then give \(B=A_a\).

For a semistable torsion-free \(J\), the normalized determinant identity (6) has the correct **negative** variance sign. The hull defects occur with positive sign. Equal slope kills the variance under \(\epsilon\), and genericity kills it as a class. Wirtinger equality applies componentwise to the effective defect, forcing quaternionic tangent spaces and hence trianalyticity.

The scalar-defect argument is valid using only [Soldatenkov–Verbitsky, Theorems 1.2, 1.12 and 1.13](https://arxiv.org/pdf/1409.1100), *not* their results requiring absolute trianalyticity. The induced parallel quaternionic triple respects the decomposition on the finite cover by holonomy. Each factor has nonzero triholomorphic restriction (the map is immersive), so irreducibility forces the rational pullback on \(V\) to be injective. K3 factors are excluded by dimension. A torus factor has \(\dim H^1\le16\); its rational rotation envelope on \(H^1\) would surject onto the previously computed envelope on \(V\subset\bigwedge^2H^1\). A Levi factor would thus contain \(\mathfrak{so}_8^3\) acting faithfully, requiring at least \(24\) complex dimensions by the minimum dimension eight for a nontrivial \(D_4\)-representation. This excludes it.

For the remaining partitions \(8\) and \(4+4\), Fujiki gives a nonzero constant times a square polynomial for the pulled-back top degree; no \(H^1\)-cross terms occur. Comparing with \(q^3\) times a quadratic in (1) and using irreducibility of \(q\) forces that quadratic to be a multiple of \(q\). Thus the defect lies in \(\mathbf Q C(1)\). The argument even avoids needing the stronger fourfold Betti bound employed in the earlier reviews.

The genericity requirement is essential. At the unperturbed old active eigenline on the CM jump, choose a nonzero integral divisor \(D\) in \(T\cap M\). Then \(d(D)=0\), and
\[
J=\mathcal O(D)\oplus\mathcal O(-D)
\]
is polystable of slope zero with \(\epsilon(\beta(J))=0\) and \(\beta(J)=-D^2\notin\mathbf Q C(1)\). Both stable factors are line bundles of zero discriminant. The trial correctly avoids this counterexample by working at a generic active ray.

It follows that the claimed semistable test really does produce a stable reflexive hull of class \(C(a)\), \(a\notin\mathbf Q\). Conversely the endomorphism sheaf of a successful twisted stable reflexive object supplies an ordinary polystable witness, perturbing its *stable* source first if necessary.

### Actual transport and the return to the K3

[Markman, Definition 6.16 and Proposition 6.17(1)](https://arxiv.org/html/1105.3223v4#S6.Thmthm17) has the correct stated scope: a stable possibly twisted reflexive sheaf, a generic parametrized twistor path, preservation of \(\kappa_2\), and vanishing first classes of every endomorphism summand. Those hypotheses are met here. The result is not limited to \(K3^{[n]}\)-type. The latter restriction is for the particular examples subsequently built in his paper.

One can bypass the problematic printed inequality and the need for a global singular Azumaya family altogether. Transport the **ordinary polystable reflexive sheaf** \(A=\mathcal End G\) instead. At the first line its \(c_1=0\) and \(c_2=2r C(a)\) have zero signed defect. The preceding calculation gives invariant admissible curvature. On every rotated complex structure the same smooth connection on the common complement defines a holomorphic bundle and remains Hermite–Einstein. The omitted set has real Hausdorff codimension at least six in the unchanged metric; [Bando–Siu Theorem 2(a),(c)](https://people.math.harvard.edu/~siu/bando_joint_paper/index.html) applies without initially requiring that set to be analytic for the new complex structure. It supplies a reflexive extension and its admissible Hermite–Einstein metric, hence polystability by Theorem 3. The degree-two and degree-four classes are unchanged under differentiable identification, since restriction to the common complement is injective there.

At a Picard-zero joint, each stable summand has no subsheaf of intermediate rank, since any such subsheaf has zero determinant degree. Thus the summands stay stable for the outgoing Kähler class. The **total** class \(c_2=2r C(a)\) has zero signed defect for the next line, and the argument repeats. There is no need to prove that each individual summand's class stays Hodge on all subsequent lines. At the projective destination GAGA and ordinary algebraic Chern classes finish the transport. This argument proves exactly the cohomological transport needed without invoking a flatness claim for naive restrictions, nor requiring algebra structures at intermediate points.

The three-line geometry is sound. Taking \(u=\omega+q'\) rather than an arbitrary nearby active vector ensures the initial Kähler class of the first line is exactly the tested one. No nonzero rational vector is orthogonal to \(Q+\mathbf R\omega\), so countable avoidance works in that affine plane. Closeness ensures positivity of the middle three-space and of the endpoint Kähler choices. At the joints use [Markman’s Torelli survey, Theorem 1.2](https://arxiv.org/pdf/1101.4606) for the absence of walls and uniqueness of the marked lift in the component. Orient the joints consistently. Every three-space stays inside \(V_0\), so the specified \(C(a)\) stays Hodge.

Finally for rational ample \(H\) on \(X\) and \(x,y\in T\), the exact return formula is
\[
\int_X C(a)H^6xy=\frac c{63}
\left[
 \big(\operatorname{tr}(A_a)q(H)^3+
        6q(A_aH,H)q(H)^2\big)q(x,y)
 +2q(H)^3q(A_ax,y)
\right].
\]
The nonscalar coefficient is nonzero. Apply the Donaldson correspondence in both slots with the diagonal decorated by the algebraic transported class and \(H^6\), then the K3 projectors and subtract the scalar diagonal term. This is an algebraic correspondence on \(S\times S\) inducing a nonscalar multiple of \(a\) after removing the scalar part. It needs no inverse hard Lefschetz correspondence on \(X\). This agrees with both earlier reviews.

## 3. Section 4: exact realizations conditional on §3

Assume only the stipulated locally free twisted \(U\) of minimal generic rank \(r=p^5>10\) with automatic stability at all Kähler classes.

For any **integral algebraic cycle** \(T_*\), the signed sum of its component structure sheaves with the appropriate negative sign gives a rank-zero class of first character zero and second character \(-T_*\). Finite resolutions on smooth projective \(Y\) give \([A]-[B']\). Their determinants agree: \(\mathrm{Pic}^0(Y)=0\) and \(H^2(Y,\mathbf Z)\) is torsion-free. Adding the same inverse determinant line to both makes their first classes zero without changing the difference. Padding by trivial summands gives common positive rank \(N\).

The amplified map is a section of an ordinary Hom bundle twisted by \(kH\), globally generated for large \(k\). Fibrewise the bad matrices have codimension \(r+1>10\), so incidence gives an actual everywhere subbundle injection. There is no assertion that it is the tensor of an ordinary injection with \(\mathrm{id}_U\).

Write \(W=[A]+[\mathcal O]-[B'(-kH)]\). Then
\[
\operatorname{rk}W=1,\quad c_1(W)=NkH,\quad
\mathrm{ch}_2(W)=-T_*-\frac{N}{2}k^2H^2.
\]
Multiplicativity of normalized characters, through degree four, yields
\[
\beta(V_{T_*})
 =\beta(U)+r\left(\frac{c_1(W)^2}{2}-\mathrm{ch}_2(W)\right)
 =\beta(U)+rT_*+\frac{rN(N+1)}2 k^2H^2.
\]
This is (9), including its positive sign. The determinant is
\[
\det V_{T_*}\simeq\det U\otimes\mathcal O(rNkH).
\]
Using the same \(N,k\) for \(T_*\) and zero therefore gives the asserted equal determinants and exact difference. When the target coefficient is nonscalar, both resulting coefficients cannot be scalar.

For (10), each endomorphism bundle contributes
\[
D_U+2r^2T'+r^2N(N+1)k^2H^2.
\]
With \(m=2r^2\), one choice \(T'=T_*-D_U\) and \(m-1\) zero choices cancel \(mD_U\) exactly. All first classes vanish, so there are no cross terms in \(c_2\) of the direct sum. The resulting \(b=mr^2N(N+1)k^2\) is strictly positive. Proposition 6.6 establishes polystability for each polarization. At a generic active ray every stable summand has first class zero, hence at least one has nonscalar \(F\)-coefficient. It is indeed a bundle since it is a direct summand of one. None of these facts forces its defect to vanish. In particular
\[
\epsilon(c_2(J))=b\,q(\omega,H)^2>0.
\]

The ordinary-matrix veto in §4 also passes. An everywhere generically injective map of ordinary bundles of rank difference one, of full fibre rank off codimension two, has cokernel of projective dimension at most one. At a point of codimension at least two its depth is therefore at least one; in codimension one the quotient is locally free. It is torsion-free, hence of the form \(I_Z\otimes L\), with \(\beta=[Z]_2\) effective. The amplified increment depends only on this virtual multiplier and is \(r[Z]_2\). Nonnegativity of the old and effective defects forces both to vanish at equality, and the scalar-defect result then makes the increment scalar. For sufficiently large twists the ordinary bad-rank locus has expected codimension at least two by the same generatedness incidence estimate. Thus the large-twist examples cannot remove the nonscalar equality obstruction by disguising the ordinary rank-one multiplier.

## Conclusion

Retain the constructions and the conditional reduction. Clarify the \(E\)-rather-than-rational similitudes, state the nonscalar hypothesis explicitly in (5), and cite the signed curvature proof rather than the literal sign or absolute-equality clauses in the secondary references. The direct Bando–Siu argument supplies the reflexive transport implication at the required scope. The unresolved step remains the existence of an individual semistable zero-defect object with nonscalar class; neither algebraicity at the CM seed nor the difference of the constructed stable Chern classes establishes it.

# IX.33 · Fourier kernels cutting Picard curves on the CM O’Grady tenfold

**Corrected version.** [Referee report](../reviews/ix-og-picard-ref.md), including the discarded factor of two, the sign of the index-one version, and a stable symmetric-character alternative. The exceptional square cancels, strengthening the restriction, not producing a zero-defect object.
## Results and limits

There is a higher-character obstruction to the proposed construction. **On the actual support-fibration model, no generically active semistable reflexive equality sheaf can restrict to a nonflat Picard transform of the proposed type, even after arbitrary vertical modifications.** The obstruction is \(\kappa _3\), not \(\beta=-\kappa _2\). It applies even when the degree-four fibre number is strictly positive with the desired sign.

There are also actual examples, and a separate calculation on the original rank-two resolution:

* I construct singular divisorial kernels with nonzero, prescribed-up-to-scaling CM coefficient. The associated ordinary sheaves have **stable** Picard-bundle restrictions on general smooth Jacobians and are stable for Kähler classes near the support fibration on that model. Their discriminant on a smooth fibre is positive. A smooth ample divisor with a bundle on it would have lost the nonscalar coefficient altogether.
* On the **rank-two CM resolution itself** I compute the full \(\beta\) of a natural coarse-space extension, including cancellation of the exceptional square. The same calculation works on the support resolution. There is no mixed exceptional term; this already rules out the nonscalar target for that extension. I give the correction tests for modifications, including a bound for arbitrary thickenings. For the positive high-twist examples even the compression to the orthogonal of the exceptional class is impossible for an equality target. No modification supported on that divisor can repair them, on either resolution.
* I do **not** infer that a movable isotropic class on the rank-two model is a morphism there, or that \(\kappa _3\) is unchanged by a birational passage. Nor do I have a positive zero-defect example. The distinction between the two models matters for the extent of the obstructions.

Use the marked CM specialization, signed inequality, and generic-active-ray convention of `research/proofs/ix-og-trial.md` §§1–2 and `research/reviews/ix-og-transport-ref.md`. Write \(S\) here for the **CM** double-plane K3 there, \(h^2=2\), \(F=T(S)_{\mathbf Q}\) of rank six, \(Y=\widetilde M_{(2,0,-2)}\), and
\[
 R=\widetilde M_{(0,2h,-2)}.
\]
The negative Euler characteristic is convenient: the fibre is \(\operatorname {Pic}^2 C\). Duality \(G\mapsto G^\dagger=\mathcal Ext^1_S(G,\mathcal O_S)\) gives the model of Euler characteristic \(+2\) in the trial. Pure dimension-one sheaves on a smooth surface have this single derived-dual cohomology, biduality holds, and nonzero pure quotients and saturated subsheaves exchange with reversal of the sign of reduced constant terms. This preserves semistability and S-equivalence, commutes with flat families by the length-one resolutions, and identifies the reduced-stratum blow-ups. Use a generic polarization as there. We can take the nearby CM point sufficiently close that every nonzero effective divisor of \(h\)-degree at most two has class \(h\). Indeed, irreducible components have square at least \(-2\), so the bounded-degree alternatives are locally finite in the polarized period domain, and the old Picard-one point has none. In particular members of \(|h|\) are integral. No such conclusion about *all* divisor classes on the CM K3 is intended.

## 1. A third-character veto on a Lagrangian fibration

Let \(X\) have the marked CM structure in the trial and a holomorphic Lagrangian fibration to \(\mathbf P^5\) with hyperplane pullback \(f\); write \(A\) for a general smooth fibre. Put \(\kappa(G)=\operatorname{ch}(G)e^{-c_1(G)/r}\) with the trial’s twisted convention. For a stable, possibly twisted, reflexive equality object at a generic active class,
\[
 \boxed{\quad \int_X \kappa_3(G)x_1\cdots x_7=0\qquad (x_i\in H^2(X,\mathbf Q)).\quad} \tag{1}
\]
In particular \(\int_A\kappa_3(G|_A)H^2=0\) for an ample \(H\) restricted from \(X\). For a smooth projectively hyperholomorphic bundle the same assertion holds for every odd \(\kappa_i\) with \(10-i\) degree-two arguments.

Here are the details at the reflexive level. The signed-curvature proof in the transport review gives an admissible invariant connection on \(\mathcal End G\). Its multiplication is parallel: use [Markman, Lemma 6.7(1)–(3) and its proof](https://arxiv.org/html/1105.3223v4#S6.Thmthm7), applied to the slope-zero polystable hyperholomorphic algebra. On the bundle locus this is therefore a projective connection. The compact holonomy is conjugate into \(PU(r)\); equivalently use the algebra-frame bundle with structure group \(PGL_r\) and the parallel Hermitian metric. Its associated representation \((\mathbf C^r)^{\otimes r}\otimes\det^{-1}\) is unitary for a suitable invariant metric, has invariant curvature and is admissible (the curvature map on Lie algebras is linear).

The singular sets of \(G\) and \(\mathcal End G\) coincide. Indeed, if the latter is free, the multiplication map from the algebra tensored with its opposite to its matrix endomorphisms is an isomorphism: its determinant is a unit off codimension three and hence everywhere. The algebra is locally a matrix algebra in the analytic topology, and the corresponding matrix idempotent cuts out a rank-one reflexive module in a local untwisting of \(G\), hence a line. The singular set has complex codimension **at least four**. One direct argument is to extend the invariant connection on the algebra for each induced complex structure by [Bando–Siu, Theorem 2(a),(c), pp. 39–40](https://people.math.harvard.edu/~siu/bando_joint_paper/index.html). The closed set omitted initially has real codimension at least six. At a point where a rotated extension is free the metric and connection extend smoothly, so the same connection induces a smooth holomorphic bundle for the original structure by continuity of its curvature type. Reflexive uniqueness then gives freeness originally. Conversely it is free on the original common open. Thus the singular set is analytic for every induced structure; the tangent spaces on the simultaneous regular locus are quaternionic, giving even complex codimension. This argument uses actual admissibility, not just a connection of unspecified regularity on a punctured set.

Now extend the associated tensor representation by the same theorem. Its third character is \(r^r\kappa_3(G)\) off the singular set, hence on \(X\) by injectivity in degree six after omitting codimension at least four. The same topological class is Hodge for every rotation (for Chern classes of coherent analytic sheaves on compact Kähler manifolds see also [Markman, §1.2](https://arxiv.org/html/1105.3223v4#S1.SS2)). Thus the rational polynomial \(x\mapsto\int_X\kappa_3(G)x^7\) is invariant under the rational rotation envelope. By the trial’s Lie-algebra computation, over \(\mathbf C\) this contains the product of the three \(SO_8\)’s on the conjugate spaces. It contains \(-1\) on all of \(H^2\), so the odd polynomial vanishes. Polarize. For bundles, the same proof in all degrees uses the connections directly. No action on a conjectural motive is being assumed.

**Semistable version.** For an ordinary reflexive semistable \(J\) with zero signed defect at a generic active ray, the vanishing of the fibre integral in (1) still holds. In a saturated slope Jordan–Hölder filtration all normalized first classes agree, by genericity. The stable hulls are equality objects, and the sum of the codimension-two defects is scalar by the trianalytic argument of the trial and transport review. It has integral zero against \(f^5H^3\); hence each effective codimension-two component misses a general fibre. On the general fibre the remaining defects in degree six enter the normalized character with a **minus** sign, as effective codimension-three cycles. Additivity with the common first-class normalization and (1) give
\[
 I(J):=\int_X\kappa_3(J) f^5H^2\le0.
\]
Restriction here can equivalently be performed by generic flatness, avoiding all vertical components. The dual is again semistable and has the same \(\beta\), by reflexivity. In codimension three only \(\mathcal Ext^1(J,\mathcal O)\) can contribute to the discrepancy from the derived dual, by depth. Thus \(I(J^*)=-I(J)+\int_X[\mathcal Ext^1(J,\mathcal O)]_3 f^5H^2\ge-I(J)\). Both inequalities force zero. This also excludes a torsion-free equality object locally free on the general fibre: take its semistable reflexive hull and use nonnegativity of the effective codimension-two defect to get equality for the hull.

**Application.** Let \(C\) be a smooth genus-five curve in \(|2h|\) and \(A=\operatorname {Pic}^2 C\). A divisorial kernel cutting a curve \(\Gamma\subset C\times C\) gives, in the single-cohomology case, the transform of a sheaf on \(\Gamma\) via
\[
 \phi(x,y)=u(x)-u(y)\in \widehat A,
\]
where \(u\) is the Abel map, with translations fixed once. For a rank-one kernel on a divisor of class \(D_1\boxplus D_2\), put \(n=(D_1+D_2)\cdot C\). With \(\theta\) the principal class, the resulting positive-rank Picard bundle in cohomological index zero has (in index one replace \(n\) by \(-n\))
\[
 \operatorname{ch}=r-n\theta,\qquad
 \beta=\frac{n^2}{2r}\theta^2,\qquad
 \boxed{\ \kappa_3=-\frac{n^3}{3r^2}\theta^3.\ } \tag{2}
\]
Indeed GRR against the Poincaré class uses only its square on a curve, the transform of an Abel curve contributes \(-\theta\), and the curve class on \(C^2\) is the sum of the indicated numbers of vertical and horizontal copies. The signs of the Abel maps do not affect that square. The argument only uses the fundamental one-cycle with multiplicities; zero-dimensional corrections change the rank. A global line twist is harmless for the normalized characters. Thus (1) contradicts (2) whenever \(n\ne0\). The same veto works for a general Picard transform with a nonzero ample degree-two term up to sign. In particular **no vertical elementary transforms, even along arbitrary thickenings of any vertical loci, can do the job on \(R\)**. This avoids any assumption that a vertical change preserves the transcendental block. The case \(n=0\) in (2) fails the trial’s strict fibre test for a nonscalar target.

More generally, for a bundle whose fibre character up to a line exponential is \(r+u\theta+v\theta^2\), the third and fifth tests give \(u=0\): for \(u\ne0\) the third forces \(v=u^2/(3r)\) and then the fifth is \(-u^5\theta^5/(45r^4)\), not zero. I use this fifth test only in the bundle case. It does not rule out a higher-rank kernel with \(u=0\).

## 2. Getting to support sheaves on the actual rank-two resolution

Write \(w_0=(1,0,-1)\), \(w=(0,h,-1)\), \(v=2w\), and let \(T=T_{\mathcal O_S}\circ(-\otimes\mathcal O(h))\), using the spherical twist with evaluation cone. It is a Mukai isometry sending \(w_0\) to \(w\); in the following calculations we use the transported Mukai coordinates. I spell out the open on \(Y\) since a mere birational equivalence would not justify a degree-four computation.

For stable \(E\) of vector \(2w_0\), one has \(H^0(E)=H^2(E(h))=0\), the first by Gieseker stability and the second by slope semistability. Thus \(h^0(E(h))\ge2\). Two independent sections have generically independent values. Otherwise their saturated rank-one span untwisted in \(E\) is \(I_Z(B)\) with \(hB\le0\). The bounded-degree choice of surface forces \(B=0\), and stability gives \(\operatorname{length} Z\ge3\); two independent members of \(|h|\) intersect in length two, impossible. When \(h^0(E(h))=2\) we therefore have
\[
 0\longrightarrow\mathcal O^2\longrightarrow E(h)\longrightarrow T(E)\longrightarrow0,
\]
with pure dimension-one quotient by depth. For a half-vector ideal \(I_Z\) of length two the same holds with one section, except for the plane of fibres of the double cover \(S\to\mathbf P^2\). Indeed two independent sections would cut out exactly that fibre. The half-vector open identifies with the complement of the sheaves \(\mathcal O_B\), \(B\in|h|\), in the primitive support moduli: a rank-one torsion-free degree-zero sheaf on an integral \(B\) with a nonzero section is \(\mathcal O_B\); otherwise its unique nonsplit extension by \(\mathcal O_S\) is \(I_Z(h)\). The extension class is a nonzero section of its pure dual and is nonzero generically, so the extension is torsion-free. These constructions commute with families on the stated opens.

**The stable jump locus \(h^0(E(h))\ge3\) has dimension at most seven.** Choose three independent sections. The three determinant sections are independent since every bivector of a three-space is decomposable. The evaluation kernel in \(\mathcal O^3\) is a line (by depth), and its three entries are the minors with their common divisor removed. If there is a fixed divisor, their moving system must be \(|h|\), by the degree restriction above. The image is the fixed bundle \(Q=\pi^*T_{\mathbf P^2}(-1)\), where \(\pi:S\to\mathbf P^2\) is the double cover. The quotient of \(E(h)\) by \(Q\) is pure of vector \((0,h,-1)\) by depth and additivity. Call it \(B'\). On the supporting genus-two curve \(B\), \(Q|_B=\mathcal O_B(h)\oplus\mathcal O_B\). Thus \(\dim\operatorname{Ext}^1(B',Q)=4+h^0(B')\) by Mukai RR and duality. The extension is nonsplit. This gives dimension at most \(4+3=7\), or \(2+4=6\) for \(B'=\mathcal O_B\).

With no fixed divisor the minors are a net of plane conics since \(|2h|=\pi^*|\mathcal O_{\mathbf P^2}(2)|\). The image \(Q\) has resolution \(0\to\mathcal O(-2h)\to\mathcal O^3\to Q\to0\) and \(E(h)/Q\) has length two. Write \(X_0\) for the finite base scheme of the net, of length \(d\), and \(B_0=\pi^{-1}X_0\). The dual of \(Q^{**}/Q\) in zero-dimensional duality is \(\mathcal O_{B_0}(2h)\), by dualizing the resolution. Consequently \(1\le d\le3\): two general conics cut length four, and the complete intersection has only two independent conics through it. Choices of \(E(h)\) inside \(Q^{**}\) are controlled by length-two quotients of \(\mathcal O_{B_0}(2h)\), hence by \(\operatorname {Hilb}^2 B_0\), of dimension at most one (punctual length two in a smooth surface is a projective line).

For \(d=3\) the net is determined by the length-three scheme, giving at most \(6+1\) parameters. Length-three schemes impose three independent conic conditions, for example by the degree-two interpolation bound for length three. For \(d=2\) there are at most \(4+\dim\operatorname{Gr}(3,4)=7\) parameters and the additional choice is finite for reduced \(B_0\); the nonreduced alternative costs at least one base parameter. For \(d=1\) there are at most \(2+\dim\operatorname{Gr}(3,5)=8\) parameters but \(E(h)=Q^{**}\) is pulled back from the double dual of the plane cokernel. That plane cokernel has three sections and zero \(H^1\) by its resolution, and its double dual adds length one, so \(h^0(E(h))\ge4\). The choice of the three-space of sections then contributes at least three redundant parameters: the no-fixed-divisor, length-one case is open among those three-spaces, and the net reconstructs the evaluation subspace in the double dual up to basis and the scalar automorphisms of the stable sheaf. This proves the bound.

Over the off-diagonal singular stratum we can discard pairs with a bad half-vector factor: they have codimension two in that stratum, hence the inverse image has codimension three in the resolution. The omitted diagonal has inverse image of dimension seven as in the trial. Thus on both resolutions we have support objects on the moduli stack over the open needed for degree four. On \(Y\) this uses only purity and boundedness of \(T(E)\), not a claim of semistability of every transform. For nonsplit semistables over good pairs the assertion follows from the two half-vector transforms and their exact triangles. The objects in question are bounded by finite type and flat on the indicated stack open by the constant-cohomology evaluation description.

For clarity the smooth support chart is genuine: for a general degree-two line \(L\) on a smooth \(C\), \(h^0(L)=0\) and \(K_CL^{-1}\) is a base-point-free pencil. The base-point exception is contained in \(C^{(3)}-C\), of dimension at most four. The universal extension of \(i_*L\) by \(\mathcal O^2\) has locally free middle term \(E(h)\); its dual is the pencil kernel. Then \(E\subset\mathcal O(h)^2\), and any slope-destabilizing line in the reflexive hull would have class \(0\) or \(h\) by the small-degree restriction. Both are excluded by \(H^0(E)=0\) from the extension. This identifies dense opens, but is not used to identify third characters across a flop.

## 3. Full degree-four formula and exceptional cancellation

Let \(P\) be a perfect kernel on \(S\times S\), \(g\) its Mukai transform from the first factor to the second, \(g^*\) the Mukai adjoint. Write \(U\) for the support objects of §2, including the transforms on \(Y\). Assume that
\[
 \mathbf R\operatorname{Hom}_S(U_i,P(U_j))
\]
is concentrated in degree one for the objects used, including all four ordered pairs at the two-factor polystables. This is a genuine uniform condition in the examples below. The relative degree-one bundle on the stack has trivial central weight on the self-pairs. Take its invariant direct image on the good quotient, pull back to the reduced-stratum blow-up and divide by torsion. Extend reflexively across the omitted set. Denote the resulting ordinary sheaf by \(G\). This prescription matters; it is not an arbitrary extension of the stable-open bundle.

Let \(D\) denote the reduced O’Grady divisor, \(q(D)=-6\), and identify \(D^\perp\) with \(W=w^\perp\) in the Mukai space as detailed below. Write \(C_W\) for the raised-index cup tensor on that summand alone. Put
\[
 s=(w,gw),\qquad r=4s=(v,gv),\quad
 \ell=(g^*-g)v\in W,\qquad B=\operatorname{pr}_W\frac{g+g^*}{2}\bigg|_W .
\]
Regarding \(\ell\) as a divisor in these coordinates, one gets
\[
 \boxed{\quad c_1(G)=\ell-\frac r4D,\qquad
 \beta(G)= C_W(B)+\frac r{16}C_W(1)+\frac{\ell^2}{2r} .\quad} \tag{3}
\]
In particular the absence of a \(D W\) term is exact, not just an assertion modulo the exceptional locus.

### 3.1. The coarse extension on the ordered ruling

Over the ordered pair of distinct half-vector points \(A,B'\), put \(U_{AB'}=\operatorname{Ext}^1(A,B')\), of rank two, \(L\subset U_{AB'}\) the tautological line on \(\mathbf P(U_{AB'})\), and \(Q=U_{AB'}/L\). Here one may use the original half-vector sheaves or their simultaneous transforms, since \(T\) preserves Ext. Set \(G_{ij}=\operatorname{Ext}^1(i,P(j))\) in support coordinates. On this ordered ruling the extension is locally free, with a filtration having terms
\[
 G_{AA}\oplus G_{B'B'},\qquad
 (G_{AB'}\otimes L^*)\oplus(G_{B'A}\otimes Q). \tag{4}
\]
The second displayed term is the kernel of evaluation onto the first.

Here is the local justification including the descent issue. Use the quotient-stack slice at the polystable, for instance [Toda, Theorem 1.1](https://arxiv.org/pdf/1710.01841) for the analytic stack presentation and [Lehn–Sorger, §3](https://arxiv.org/pdf/math/0504182) for the equivariant Kuranishi map and its quadratic term. Concretely, besides the eight weight-zero parameters there are \(u\in U_{AB'}\), \(v'\in U_{AB'}^*\) of opposite weights for the effective torus. The trace-free obstruction space has dimension one. Its invariant equation vanishes along the weight-zero locus of split deformations and has nondegenerate quadratic term \(v'u\) transversely by Serre duality. Every further monomial contains both positive and negative variables; writing the equation \(v'Mu\) with invertible weight-zero matrix \(M\) and absorbing it gives \(v'u=0\) in equivariant local coordinates. Thus the coarse transverse cone is the rank-at-most-one traceless matrix \(u v'\). Its blow-up has exceptional line parameter \(L=\operatorname{im}(uv')=\ker(uv')\) off the vertex, with total transverse space \(\operatorname{Hom}(Q,L)\). This description also gives the ordered ruling globally by the first normal directions and Serre pairing.

An equivariant free frame with the fibre characters exists locally by lifting a weight basis and Nakayama (or in the completed slice). Weight-zero sections are generated by constants, the weight-\(+1\) covariants by the entries of \(u\), and the opposite ones by the entries of \(v'\), over the invariant ring. These are the ordinary invariant direct-image modules: in a GIT slice one can compute completed covariants by the same power series, since in each of these three weights all higher monomials are products of the indicated generators with products of \(u_i v'_j\). The invariant-adic filtration and the induced formal filtration are cofinal. Pullback modulo torsion turns the two covariant modules into the line quotients \(U_{AB'}^*\to L^*\) and \(U_{AB'}\to Q\): over each chart factor the column and row directions of a rank-one matrix, and take the image in the generic line. For gluing, filter sections by order along the split locus. Evaluation gives the diagonal terms. The first normal coefficient of a section vanishing there is intrinsically the two off-diagonal covariants; terms of order at least two are multiples of coarse vertex invariants in the three weights. This yields (4) independently of a splitting of the frame. Changing the two universal families by line twists cancels between the Ext terms and the indicated line factors. This calculation requires no universal sheaf on the whole coarse resolution and no assertion that its stable-open Brauer obstruction is unramified.

### 3.2. Primitive-family calculation and detection by restriction

Let \(M'\) be the half-vector moduli space. For its universal family, normalize the relative Mukai vector \(u=u_0+u_1+u_2+\cdots\) in degrees on the base by a rational line exponential so \((w,u_1)=0\). On the good open one has
\[
 u_0=w,\qquad x\longmapsto (x,u_1)\text{ is an isometry }W\longrightarrow H^2(M'),\qquad
 u_2=-\frac1{20}C_{M'}(1)w. \tag{5}
\]
For an explicit check start with \(S^{[2]}\). On the ordered blow-up of \(S^2\) let \(e\) be the exceptional divisor, \(\eta_i\) the point classes from the two factors. The structure sheaf of the universal pair has class \(\mathcal O_{\Gamma_1}+\mathcal O_{\Gamma_2}(-e)\): restriction to the first graph leaves the ideal of the meeting divisor on the second (equivalently use the residual length-one section in the ordered universal length-two family). The graph Mukai class is \([\Gamma_i](1-\eta_S)\) by GRR. For the ideal family normalization is multiplication by \(e^{e/2}\); the degree-two mixed diagonals give the negative sum on the surface directions, and the remaining term is \(e(1,0,1)/2\). This is the Hilbert-square Mukai isometry, with half the nonreduced divisor pulling back to \(e\). The degree-four component is \((-\eta_1-\eta_2+e^2/8)w_0\); the difference of the mixed diagonals times \(e\) vanishes. The inverse-form cup class pulls back to \(20(\eta_1+\eta_2)-5e^2/2\): expand the two copies of the surface diagonal and use \(\pi_{\mathrm{bl}}^*[\Delta_S]=-e^2\) by excess intersection and \(c_1(TS)=0\). This proves (5) after the isometry \(T\). For the primitive support model use the open identification in §2 and the birational Beauville isometry of the primitive hyperkähler fourfolds; only restriction to that open is required.

The pullback of degree two from the singular contraction is \(D^\perp\) by [Perego–Rapagnetta, Theorem 1.7](https://arxiv.org/pdf/1008.0190) and the projection formula. On the ordered ruling it restricts as \(x_A+x_{B'}\), by symmetry and \(H^1(M')=0\). This identifies \(D^\perp\) isometrically with \(H^2(M')\): for a pulled-back class \(y\) restricting this way,
\[
 -630 q(y)^4=\int D^2 y^8=-\binom84\,3^2 q_{M'}(x)^4.
\]
Indeed the pushforward of \(D^2\) is minus twice the stratum, and the ordered cover has degree two. The polynomial identity and signature give the isometry, not its negative. Use its inverse composed with (5) as our coordinate convention on \(D^\perp\). On the transcendental space a change of Hodge identification commutes with the CM field, so does not change the coefficient read there.

Use the normalized primitive vectors for GRR, with the same formal twists on the ruling lines. Then \(c_1(U_{AB'})=0\) in these coordinates, and \(z=c_1(L^*)=c_1(Q)\) denotes the centered generator (before normalization, \(z=c_1(L^*)+c_1(U_{AB'})/2\)). Write \(C_A,C_{B'}\) for the two inverse-form classes, \(P_{AB'}=(u_{1A},u_{1B'})\). Adjunction, the projective bundle relation and (5) applied to the ordinary cross-Ext give
\[
 D|=-2z,\qquad z^2=\operatorname{ch}_2(U_{AB'})=-\tfrac1{10}(C_A+C_{B'})-P_{AB'},
 \qquad (C_W(1)+\tfrac12D^2)|=\tfrac45(C_A+C_{B'}). \tag{6}
\]
The ordered ruling over the good open **detects every class of degree four**. Indeed the \(z H^2\) part detects \(D W\). In the cross \(H^2\otimes H^2\) part a tensor from \(\operatorname{Sym}^2 W\) can cancel a multiple of \(D^2\) only in the scalar direction, leaving just the last combination of (6); this is nonzero unless its coefficient vanishes. Removing the diagonal of the ordered base does not affect degree four. Removing the two bad planes in the respective factors only kills their classes in the pure degree-four parts, not the cross terms or \(C_{M'}(1)\): the latter pairs nontrivially with \(\sigma\bar\sigma\) by Fujiki while a plane does not. Here we used \(H^4(X)=\operatorname{Sym}^2H^2(X)\) on OG10, as in the trial.

### 3.3. GRR and the result

With the normalized vectors, \(\operatorname{ch}(G_{ij})=(u_i^{\vee_{\rm base}},g u_j)\); the Euler sign is reversed because Ext is in degree one. Thus its rank is \(s\), first term \(-(u_{1i},gw)+(u_{1j},g^*w)\), and second term
\[
 -\tfrac{s}{20}(C_i+C_j)-(u_{1i},g u_{1j}).
\]
Set \(\nu=(g^*-g)w=\ell/2\), and \(\nu_+=\nu_A+\nu_{B'}\). Adding (4) gives first character \(2\nu_++2sz\) and second character
\[
 -\tfrac{s}{5}(C_A+C_{B'})-C_W(B)|+z\nu_++s z^2.
\]
The mixed term cancels on normalization. The centered roots are \(-z,z\), so \(\operatorname{ch}_2(U_{AB'})=z^2\). Writing \(S_0=C_A+C_{B'}\), the remaining terms \(sS_0/5-sz^2/2\) equal \((s/4) C_W(1)|\) by (6): the exceptional squares cancel. Substitution of (6) and injectivity of restriction prove (3). In particular the general ruling splitting is \(\mathcal O^{r/2}\oplus\mathcal O(1)^{r/2}\); the extensions split on that line.

## 4. Actual kernels and stable Picard fibres

A smooth ample divisor in \(S^2\) with a vector bundle on it will not work for the CM coefficient. Weak Lefschetz lifts its determinant class, and GRR gives \(\operatorname{ch}_2(i_*V)=i_*c_1(V)-\operatorname{rk}(V)[D']^2/2\), a divisor-product expression inducing zero on \(F\). The same issue holds for a reflexive determinant that is Cartier and lifted. The following construction uses a Weil divisor on a singular threefold.

Choose a nonscalar \(b\in E\) with \(b_0>b_1,b_2\), and view its self-adjoint tensor \(\mathcal B\) on the original rank-21 space \(h^\perp\subset H^2(S)\), extended by zero on \(h\). This tensor is algebraic **on this CM surface** by the CM isometry argument of the trial and divisor products on the new algebraic part. Scale by a positive integer so that there is a K-class with Chern character \(8+\mathcal B\) and no higher terms, using the rational algebraic Chern-character isomorphism for a smooth projective variety, clearing denominators on the rank-zero part. It is represented by a genuine rank-eight bundle \(V\): write \([A]-[B']\) of ranks \(k+8,k\), take \(P_0=\mathcal O(-m_0 H)^{k+4}\) for \(H=h_1+h_2\), and a general surjection \(P_0\to B'\) and subbundle injection \(P_0\to A\) for large \(m_0\). Failure codimension five exceeds dimension four. Take the direct sum of the kernel and cokernel. No stability of this auxiliary bundle is used.

For \(l\gg0\), take the degeneracy surface \(Z\) of seven general sections of \(V(lH)\). It is smooth of codimension two by generatedness and rank-stratum transversality (the next rank drop has codimension six); it is nonempty by its class. We have
\[
 [Z]=-\mathcal B+28l^2H^2,\qquad
 0\to\mathcal O^7\to V(lH)\to I_Z(8lH)\to0.
\]
Put \(a=224l^2\), and take \(D'\in|I_Z(aH)|\). For a general choice it is smooth off \(Z\), with at worst isolated singularities along \(Z\) by generation of the conormal twist and transversality there. It is integral: the ample divisor is connected, generically smooth, and distinct meeting components would give a positive-dimensional singular set. The sheaf
\[
 P= I_{Z/D'}\otimes\mathcal O(t h_1+(t+a-1)h_2),\qquad t\gg0, \tag{7}
\]
is viewed on \(S^2\). It is Cohen–Macaulay of codimension one, by the exact sequence to \(\mathcal O_Z\); thus it has local projective dimension one on \(S^2\). Its mixed primitive second character is \(+\mathcal B\).

We may and do avoid containment in \(D'\) of any product of irreducible support components occurring for the two families of §2. Indeed these products form a bounded family of surfaces (also allow factors from \(|h|\)); none is contained in a general \(Z\). For the latter assertion, the supports are parametrized by bounded Chow families of curves of bounded degree, and general sections can be required independent at arbitrarily many fixed distinct points on any one product, uniformly as \(l\) increases. More explicitly, for any fixed number of points the evaluations are surjective uniformly by Serre vanishing over the Hilbert scheme of points. Containment requires rank drop at each, of codimension twice their number, and the incidence over products has dimension bounded by the dimension of their parameter space plus this fibre bound. For \(D'\), outside \(Z\) choose that many distinct points again; the displayed resolution of \(I_Z\) and \(a-8l\to\infty\) give surjectivity of evaluations uniformly. Each containment now costs at least their number of linear conditions. Choose it greater than the parameter dimension. Consequently the tensor of \(P\) with every \(U_j\boxtimes U_i^\dagger\) is underived and pure of dimension one: the two-term square resolution is generically injective on every component of the pure Cohen–Macaulay surface module, hence injective, and use depth for the cokernel. This also gives flatness in the base families by the fibrewise injectivity criterion. Uniform Serre vanishing as \(t\) increases gives the single degree-one assertion in §3, since \(U_i^\vee=U_i^\dagger[-1]\). The sheaf \(G\) is therefore actual on both models.

Here is a stability argument on smooth fibres. It is included because a simple Fourier transform need not be slope stable by simplicity alone.

### 4.1. A nodal grid

Fix a smooth \(C\in|2h|\) first. For general degeneracy data, \(Z_C=Z\cap C^2\) consists of reduced points with pairwise distinct first coordinates. This follows by transversality and the incidence of two specified distinct rank drops (codimension four) over the dimension-three locus of pairs with the same first coordinate, using uniform two-point generation. Their first-coordinate divisor \(A_0\) belongs to \(|a h|_C|\), in the sense of the complete linear system of \(\mathcal O_C(a h)\): intersect \(Z\) with \(S\times C\), push to the first surface, and restrict to \(C\) by proper intersection. Its class on \(S\) is \(a h\) by \([Z]\), and \(\operatorname{Pic}^0(S)=0\). In particular \(N=\#A_0=4a\). Choose a reduced \(B_0\in |\mathcal O_C(a h)|\) of size \(N\) avoiding the second coordinates and the hyperelliptic conjugates of the first coordinates. The grid
\[
 \Gamma=(A_0\times C)\ \cup\ (C\times B_0)
\]
is a possible restriction of \(D'\). Indeed the Koszul resolution of \(C^2\subset S^2\) tensored with \(I_Z(aH)\) stays exact by transversality, with vanishing needed for restriction by the resolution of \(I_Z\) and \(a-8l\to\infty\). Thus every section on \(C^2\) through \(Z_C\) lifts. On this grid the restricted ideal in (7) is the line \(\mathcal O_\Gamma(-Z_C)\) before twisting, since the points avoid the nodes. The restriction follows also from \(0\to\mathcal O(-D')\to I_Z\to I_{Z/D'}\to0\).

Over \(A=\operatorname {Pic}^2 C\) the line data have degree two on the varying first-coordinate curve and six on the varying second-coordinate curve, before (7), from \(L\) and \(K_C L^{-1}\). Resolve the nodal line first by the vertical components vanishing at all their nodes, with quotient the horizontal components. The vertical Euler characteristics and the horizontal ones are respectively
\[
 6+4(t+a-1)-1-N-4=m-1,\qquad 2+4t-4=m,\qquad m=4t-2.
\]
For large \(t\) all these lines are IT-zero for the Poincaré transform, by degree on the genus-five curves. Here and below identify \(A\) with its Jacobian by translation. Their maps to \(\widehat A\) are translated signed Abel embeddings, with pairwise distinct images: a translation stabilizing an Abel curve induces an automorphism trivial on differentials, hence the identity, and the two signs on this hyperelliptic curve differ by conjugation and translation. Our avoidance of conjugate coordinates excludes coincident opposite images. Therefore the grid transform has a filtration with \(n=2N=8a\) ordinary Abel Picard factors, of ranks \(m-1,m\) as above, and
\[
 r=nm-N=32at-20a.
\]

### 4.2. Stability of the grid transform

Write \(d(B)=-c_1(B)\theta^4/5!\), so slope in this normalization is \(-d(B)/\operatorname{rk}B\). Degrees \(d\) are in \(\frac15\mathbf Z\), since \(\theta^4/4!\) is integral. The following proof works for \(m>1000 n\), with no optimality intended.

For any nonzero subsheaf of a single Abel factor the inverse determinant is ample. At a general parameter, evaluations at points on the curve span the dual of the section space. Choose as many as the subsheaf rank, independent on it, and take the determinant. This supplies nonzero sections of the inverse determinant twisted by sums of the corresponding degree-zero lines for a dense open set of tuples. An effective line on an abelian variety that is not ample has a positive-dimensional connected kernel of its polarization map; any effective degree-zero twist must restrict trivially to this kernel (restrict to a general translate, using symmetry of the polarization map). Varying just one evaluation point contradicts this, since the translated Abel curve generates the dual by differences. Amplitude gives \(d\ge1\) by the mixed-intersection inequality and integrality of top self-intersection divided by \(5!\), with equality only for numerical class \(\theta\) of the inverse determinant. This in particular proves slope stability of each factor, since its degree is one.

Suppose a proper saturated destabilizing subsheaf \(F'\) exists, taking the top HN piece if unstable, and an equal-slope semistable subsheaf if strictly semistable. The HN slopes of the whole lie between \(-1/(m-1)\) and \(-1/m\) by the filtration. For each semistable HN quotient \(B\) of the remaining quotient, of rank \(s'\), Bogomolov and Hodge index give
\[
 \operatorname{ch}_2(B)\theta^3\le 60 d(B)^2/s'\le 60 n m/(m-1)^2<1/2.
\]
The left side is half-integral, hence nonpositive. Since the full second character is zero, \(\operatorname{ch}_2(F')\theta^3\ge0\).

Intersect \(F'\) with the filtration by individual Abel factors. Let the nonzero induced images in those factors have ranks \(s_j\), degrees \(d_j\). The destabilizing inequality implies
\[
 \sum_j(m d_j-s_j)\le \tfrac12\sum_j d_j,\qquad \sum_j d_j\le n.
\]
All terms on the left are nonnegative, and \(d_j>1\) would cost at least \(m/5\). Thus every \(d_j=1\), \(s_j\ge m-n\). Saturating such an image in its Abel factor cannot remove a divisor, by the same degree-one lower bound. Its saturation \(K\) is stable by that bound, has inverse determinant numerically \(\theta\), and the quotient \(Q'\) has degree zero and rank at most \(n\). When nonzero, \(Q'\) is semistable: a negative-slope last quotient would have slope at most \(-1/(5n)\), impossible for a quotient of the stable Abel factor. Bogomolov gives \(\operatorname{ch}_2(Q')\theta^3\le0\), while \(\operatorname{ch}_2(K)\theta^3\le60/(m-n)<1/2\). They sum to zero and are half-integral, so both vanish.

It follows that \(K\) itself is an Abel Picard bundle obtained by subtracting points on its source curve. In fact the slope-zero Jordan–Hölder hulls of \(Q'\) are flat lines: Bogomolov, Hodge index for their first classes orthogonal to \(\theta\), and the nonnegative effective defects force equality in each, with numerically zero first classes. Apply [Bando–Siu, Corollary 3](https://people.math.harvard.edu/~siu/bando_joint_paper/bando2.jpg) to the stable hulls and use the abelian fundamental group. Projection to the last factor and inclusion in its hull give a nonzero map from the Abel Picard bundle to a degree-zero line. By the Fourier–Mukai equivalence for abelian varieties this is point evaluation: its source before transform is a line on an embedded curve and its target is a skyscraper. Evaluation is onto and its kernel subtracts the point, by the high degree. Repeat on the remaining degree-zero semistable kernel in \(Q'\), which still has zero second-character integral, until rank zero.

The unsaturated induced images differ from these bundles only in codimension at least two. Their codimension-two defects must vanish since \(\operatorname{ch}_2(F')\theta^3\ge0\). In higher codimension use induction: each intersection \(F'_j\) is reflexive as the kernel from a filtration subbundle to a torsion-free sheaf. With \(F'_{j-1}\) locally free, the quotient has depth at least two at points of codimension at least three, by the depth lemma. It is already locally free in codimension two, hence reflexive, hence equal to its saturated Picard bundle. The intersection is now a bundle by extension. This proves the induction.

Apply inverse Fourier–Mukai to the filtered inclusion. It is a sheaf inclusion on the other side: the graded pieces invert to the selected curve lines with points subtracted, and the graded maps are inclusions; use the triangles of the successive extensions. Thus on \(\widehat A\) we have a subsheaf of the pushforward of the grid line. If \(v'\) vertical and \(h'\) horizontal components are selected, the image must vanish on every unselected component since the component images are distinct and the individual restrictions are pure. It is contained in the selected line vanishing at the boundary nodes. The quotient there is zero-dimensional, so the maximal possible Euler characteristic is
\[
 v'(m-1)+h'm-h'(N-v').
\]
The last term charges the nodes of the selected horizontals with unselected verticals; internal nodes have already been charged to the selected verticals. This is strictly less than \((v'+h')(m-1/2)\) for every nonempty proper selection: if \(v'<N\), then \(v'+h'(N-v')\ge v'+h'\), and if \(v'=N\) use \(h'<N\). Selecting all components forces full rank for a destabilizer, since its Euler characteristic would have to be at least the full one. This contradicts the destabilizing inequality and proves stability.

Openness transfers stability to general \(D'\) and general smooth \(C\). More explicitly for fixed \(C\) vary the section restricting to \(C^2\) in the linear system through \(Z_C\); the restricted ideals vary flatly by their two-term presentation with fixed \(I_{Z_C}\), and IT-zero is open simultaneously over the proper Jacobian. Slope stability is open for this polarized family. Intersect the resulting nonempty open with the previous general choices of \(D'\), and then vary \(C\). Uniform Serre vanishing for the global objects can be arranged before this intersection: the proper-product-avoidance locus is finite type and the untwisted families there are flat as above. The grid itself is needed only on the chosen smooth \(C^2\).

Finally on \(R\) the reflexive sheaf is slope-stable at \(f+\delta H_R\) for fixed ample integral \(H_R\) and all sufficiently small \(\delta>0\). The image of divisors on a smooth fibre is one-dimensional numerically, by polarizing \(\int f^5 x^5=5!q(f,x)^5\) and Hodge index on the fibre. It contains a nonzero multiple of \(\theta\), e.g. the determinant of cohomology using \(\mathcal O\oplus\mathcal O(h)\) of total Euler characteristic zero with the degree-two lines, extended as a divisor from the smooth chart. Hence fibre stability gives a strictly negative rational gap for \(q(f,c_1(B)/\operatorname{rk}B-c_1(G)/r)\) for every proper lower-rank subsheaf, uniform by integrality and the rank bound. The corresponding \(H_R\)-slopes are uniformly bounded above by embedding \(G\) in a sum of positive line bundles. This proves the assertion. It also works for any fixed reflexive vertical modification. This is **not** stability at an active ray, or a statement about Kähler chambers of \(Y\).

## 5. What the degree-four formula still forbids on the original model

### 5.1. The mixed term and arbitrary exceptional changes

For any kernel satisfying §3 the operator of (3) preserves the rational line \(\mathbf QD\). No \(A_c\) with \(c\in E\setminus\mathbf Q\) does: its minimal polynomial is irreducible cubic. Consequently the natural extension cannot itself be the desired generic-active semistable equality object. At such equality the trial’s decomposition into stable hulls, scalar trianalytic error and vanishing determinant variance would give precisely a class \(C(c)\).

Every alteration supported on \(D\), with arbitrary thickness, preserves the compression to \(W\) by the exceptional-divisor restriction argument in `research/reviews/ix-og-mod-ref.md` §1.2. More explicitly, if (3) has the right compression and \(A_c\) is prescribed, the needed mixed coefficient in \(D\cdot W\) is
\[
 \frac{2}{q(D)}\operatorname{pr}_W A_cD=-\tfrac13\operatorname{pr}_W A_cD,
\]
and the needed change of the \(D^2\)-coefficient is \(q(A_cD,D)/36\). For a single quotient of rank \(k\) on \(D\) the normalized determinant must be the mixed vector plus
\[
 \left(\frac{q(A_cD,D)}{36}+\frac{k(r-k)}{2r}\right)D.
\]
In particular its mixed pairing with the projected active polarization is strictly negative by the sign calculation of the trial, since (3) has zero mixed term.

There is a bound even for a thickened alteration. After a line twist include the altered reflexive lattice into \(G\) isomorphically off \(D\), by clearing the pole along \(D\). Filter the quotient by powers of the divisor ideal. The graded pieces \(Q_j\), of generic ranks \(k_j\) on \(D\), are quotients of \(G|_D(-jD)\), \(j\ge0\). Put \(k=\sum k_j\), and write \(l_j\) for their degrees on a general ruling normalized by subtracting \(k_j/2\), the original mean contribution. Divisorial torsion contributes nonnegatively on that ruling. By (4),
\[
 l_j\ge 2jk_j-\tfrac12\min(k_j,r-k_j).
\]
GRR and the determinant square show that the change of the \(D^2\)-coefficient is at most
\[
 -\tfrac12\sum l_j-\tfrac12 k+\frac{k^2}{2r}
 \ \le\ \frac{k^2}{2r}-\sum(j+\tfrac12)k_j+\tfrac14\sum\min(k_j,r-k_j)\ \le0.
\]
For the last inequality pack the ranks into the earliest layers first: moving one unit to a prior unfilled layer gains at least \(1-2/4\). For \(k=ur+t'\), \(0\le t'<r\), the resulting expression is \(t'^2/(2r)-t'/2+\min(t',r-t')/4\le0\). This uses the full balanced ruling splitting, not a hypothetical descent to the singular contraction.

### 5.2. A compression obstruction for the actual high-twist family

The kernel (7) lets one compute the remaining operator without unknown higher terms. Put \(u_p=(1,p h,1+p^2)\), and let \((c_i,d_i)\) run through
\[
 (8,-7l),\qquad(-7,-8l),\qquad(-1,-a).
\]
Set \(p_i=t+d_i\), \(q_i=t+a-1+d_i\). Its Mukai class is
\[
 \mathcal B+\sum_i c_i u_{p_i}\boxtimes u_{q_i},
\]
by the ideal resolution; the tensor \(\mathcal B\) is killed by cupping with \(h\) on either side. Thus \(g|_{h^\perp}=b\) in the surface directions, \(\ell\) lies in the remaining hyperbolic plane in \(W\), and the transcendental coefficient of (3) is exactly \(c=b+r/16\). In particular the signs of the trial are satisfied for large \(t\); scalar failure is not the issue.

For the **fixed** marked field action already the rational null vector \(\lambda=(0,0,1)\in W\) gives the necessary condition
\[
 q(A_b\lambda,\lambda)=\frac{n^2}{2r}.
\]
Indeed \(q(g\lambda,\lambda)=0\) by kernel rank zero and \(q(\ell,\lambda)=n\). The left side is fixed and strictly positive; the right side tends to zero. This is a test inside the computed degree-four compression on \(Y\), without assuming that \(\lambda\) is nef there.

There is an obstruction even if the auxiliary action on the algebraic part is allowed to vary. Remove \(r/16\) times the identity from the compressed operator of (3). Its trace on \(W\) equals
\[
 \operatorname{tr}(g)-r/8+q(\ell)/(2r)
 =7\operatorname{Tr}_{E/\mathbf Q} b +r/8+q(\ell)/(2r). \tag{8}
\]
Here \(\operatorname{tr}g\) on the remaining three-dimensional Mukai space is \(\sum c_i(2+(p_i+q_i)^2)=r/4\), and \(r=\sum c_i(4p_i-2)(4q_i+2)\). These identities use \(\sum c_i=0\) and \(q_i-p_i=a-1\). Explicitly
\[
 \ell=-\sum_i c_i\big((4q_i+2)u_{-p_i}+(4p_i-2)u_{q_i}\big)
 =(-n,4a h,-3nt^2+O(t)),\qquad r=4nt-20a.
\]
Thus (8) is \(7\operatorname{Tr}b-nt/4+O(1)\) for fixed \(l,b\). In contrast, compression of **any** target action \(A_b\) of the trial to \(D^\perp\) has trace
\[
 8\operatorname{Tr}b-\frac{q(A_bD,D)}{q(D)}\ \ge\ 8\operatorname{Tr}b-b_0,
\]
since \(q(D)<0\) and \(q((A_b-b_0)D,D)\ge0\) by negativity of the inactive spaces. The bounds are incompatible for all sufficiently large \(t\). Therefore no exceptional modification, even a sequence or thickening, can give the prescribed nonscalar equality on the rank-two CM resolution for these examples.

## Conclusion

The divisor-cutting idea really can produce positive-discriminant stable Picard fibres and a nonscalar CM term in an actual sheaf. The obstruction on a holomorphic support fibration is stronger than the original fibre-flat veto: for this Picard character the **odd normalized third character cannot be transported**. On the original rank-two tenfold the explicit exceptional extension and its compression separately obstruct the natural and high-twist constructions. None of these arguments excludes changes that alter the smooth-fibre character outside the Picard-transform class, nor do they give the nonscalar correspondence on the Picard-one real-multiplication K3.

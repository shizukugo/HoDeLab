# IX.14 · A surface test for transporting an algebraic spin seed to a specified cubic-RM K3

All varieties are over \(\mathbf C\), and all cohomology is rational Betti cohomology unless another theory is named. Write \(\mathrm{Hdg}^{2p}\) for the rational classes of type \((p,p)\), \(A^p\) for the images of rational algebraic cycles in cohomology and \(CH^p_{\mathrm{hom}}\) for the kernel in rational Chow. Hodge classes and algebraic classes will not be identified without a reason.

**Result and limit.** Fix the actual polarized K3 \((S,h)\) with \(h^2=2\), \(\mathrm{NS}(S)_{\mathbf Q}=\mathbf Q h\) and \(\operatorname{End}_{\mathrm{HS}}(h^\perp)=E\) a totally real cubic field. I construct a smooth projective fivefold \(X\) containing a product \(Y_s=S\times D_s\) of surfaces and a second product \(Y_o\) at a spin seed. On \(X\) there is a specific **algebraic, homologically nonzero** difference of two equal-degree surfaces. In fact all of \(\mathrm{Hdg}^6(X)\) is algebraic. There are three tests:

* Supporting the given homology class algebraically on \(Y_s\) is equivalent to the desired spin correspondence **at this \(S\)**. Its exact obstruction is a cokernel on homologically trivial Chow groups.
* Numerical nontriviality of the difference on \(X\) is equivalent to transport by a relative algebraic cycle over the chosen curve. The only possible numerical radical in \(A^3(X)\) is described explicitly.
* The seed in a projected Adams summand has a **unique** rational virtual lift through every infinitesimal order, also for the complex curves used here. Algebraization up to choice of homologous seed is equivalent to boundedness of the minimum number of sections on **one fixed curve in the central fourfold**, for normalized rank-eight realizations. The normalization forces instability, and even on the same virtual class these numbers can be made arbitrarily large.

There is also a square version \(Y_s=S\times S\) testing just the field \(E\), with possible defect exactly two instead of the spin defect. None of the three affirmative tests is proved here. In particular the algebraicity of the surface class on the fivefold does **not** prove its algebraic support on the prescribed fibre.

## 1. Which spin tensor has to move?

Use the spin construction of the question, with the following conventions. Put \(V=h^\perp\), \(q=\operatorname{Tr}_{E/\mathbf Q}\Phi\), where \(\Phi\) has signatures \((2,5),(0,7),(0,7)\) on \(E^7\). The first place is active. At the specified point \(s\), \(V=T(S)\); at other points the notation \(V\) always denotes the **whole marked primitive system**, including any acquired divisor classes. Choose \(d>0\) rational (one may take \(3\)), \(\theta^2=-d\), \(K=\mathbf Q(\theta)\), \(F=EK\), \(R=C_E^+(V,\Phi)\), and a simple left \(R_F\)-module \(U\). Write \(\dim_F U=8m\). Here \(m\) is the index of \(R_F\), one or two: its degree is eight, its class has exponent dividing two by reversion, and index equals exponent over a number field. Let
\[
 J=\operatorname{End}_{R_F}(U),\qquad \dim_F J=m^2.
\]
It is a division algebra, not a matrix algebra on arbitrary repetitions of a spin factor.

For an oriented positive orthonormal plane put the weight-one complex structure equal to left multiplication by \(e_1 e_2\) at the active place and to \(-\theta/\sqrt d\) at the compact places (orientation chosen compatibly with the weight-two circle). The group acting is the image of \(\operatorname{Res}_{E/\mathbf Q}\operatorname{Spin}(V)\) times the norm-one torus of \(F/E\) restricted to \(\mathbf Q\). There is an invariant rational alternating polarization \(\psi\). For clarity, at the active place conjugation by the complex structure \(I\) gives the Cartan involution on the spin Lie algebra. A positive inner product \(b\) making the compact part skew and the noncompact part symmetric is obtained by averaging a Hermitian form for the compact real form \(\mathfrak k+i\mathfrak p\) and the compact scalar torus, then taking the real part on the real module. The operator \(I\) is orthogonal, commutes with \(\mathfrak k\) and anticommutes with \(\mathfrak p\). Thus \(b(I\cdot,\cdot)\) is invariant, alternating and positive in the polarization convention \(\psi(v,Iv)>0\). At the compact places use ordinary compact averaging. The invariant subspace is defined over \(\mathbf Q\), so rational approximation gives the assertion, and conjugacy gives positivity along the domain. After choosing a lattice and scaling, this gives \(U=H^1(B)\) for a polarized abelian variety of dimension \(g=24m\). These data vary holomorphically on the marked domain: the active eigenspace is the kernel of \(P(z)\) on the active block for the isotropic period vector \(z\) (the operator defined just below), up to the choice of Hodge sign, and the compact structures are constant.

With \(x^2=\Phi(x,x)\), take an orthogonal volume element \(\omega\), \(\delta=\omega^2\in E^\times\), and let \(P(x)\) act by \(x\omega\). The adjoint \(\dagger\) for \(\psi\) restricts to reversion on \(R\) (it negates bivectors, which generate the algebra), and \(\theta^\dagger=-\theta\). In particular \(P(x)^\dagger=-P(x)\), since it has grade six. Write \(J^- =\{M\in J:M^\dagger=-M\}\). The map
\[
 f_M(x)=P(x)M,\qquad M\in J^-,
\]
lands in self-adjoint endomorphisms, identified by the alternating form, with Tate twist understood, with \(\Lambda^2 U=H^2(B)\). It is Hodge by the circle action. The prescribed seed tensor is \(f_\theta\). As a class in degree four on \(S\times B\) a map is understood via \(q\) on \(V\), extended by zero on \(h\).

**At the actual point** one has
\[
 \operatorname{End}_{\mathrm{HS}}U=J,\qquad
 \operatorname{Hom}_{\mathrm{HS}}(T(S),H^2(B))=\{f_M:M\in J^-\},\qquad
 \dim_{\mathbf Q}J^-=3m^2. \tag{1}
\]
Indeed [Zarhin's theorem, as stated in van Geemen, Thm. 2.8](https://arxiv.org/pdf/math/0609839) gives the full restricted orthogonal group on \(T(S)\). The joint Hodge circle lies in the spin-times-torus image above, whose kernel on \(V\) has toric identity component. Its joint Hodge Lie algebra therefore contains the whole derived algebra \(\operatorname{Res}_{E/\mathbf Q}\mathfrak{so}_7\). Bivectors generate \(R\) as a rational algebra, including the \(E\)-scalars by multiplying an invertible bivector with its \(E\)-multiples. Over \(\mathbf C\) there are three spin eights, each supported at one place with multiplicity \(2m\). Off-diagonal blocks cannot contain a vector representation (use the independent central spin signs). On a single eight \(P_i\), \(\operatorname{End}P_i\cong\Lambda^{\rm even} V_i\); the vector occurs once, as \(\Lambda^6 V_i\). Thus the derived-equivariant maps to endomorphisms are exactly \(x\mapsto P(x)M\) for \(M\in\operatorname{End}_R U\): inclusion and equality of dimensions hold after splitting. To commute with the circle at a compact place, \(M\) must commute with \(\theta\) there (use invertibility of \(P(x)\) for a nonisotropic vector). Since \(M\) is rational and \(E\)-linear this is the global condition. The same argument applies to endomorphisms of \(U\). Self-adjointness imposes precisely \(M^\dagger=-M\). Multiplication by \(\theta\) exchanges the two adjoint eigenspaces, proving (1).

There is a useful all-or-nothing consequence for **cycles**. If one nonzero \(f_M\) is algebraic then every \(f_N\) is: apply right multiplication by \(M^{-1}N\) in \(\operatorname{End}U\), then take the self-adjoint part. On the two weight-one factors these operations are algebraic. The projectors are given by polynomials in \([2]^*\), the exterior square maps by addition and the diagonal, the pairing by polarization and integration and its inverse by a divisor on the abelian square; Hodge endomorphisms in weight one come from rational homomorphisms of abelian varieties. Equivalently, any needed pairing or copairing on two weight-one factors is given by a divisor, using polarization for duality. In particular, for \(a\in E\), Clifford anticommutation and cyclicity give
\[
 \operatorname{Tr}_{\mathbf Q,U}\bigl(a f_\theta(x) f_\theta(y)\bigr)
 =-16md\,q(a\delta x,y). \tag{2}
\]
Here \(a\) is applied on the **abelian** side. Contracting two algebraic arrows would give the whole field on \(V\), not just a scalar. No algebraicity of \(E\) on \(S\) is an input.

## 2. An algebraic seed and a limit on isogeny transport

One needs only a rank-six centre; hence no splitting condition on the cubic field or on \(R_F\) is required. Here are the details to specify which class is already algebraic. Choose \(a\in E\) of trace zero with signs \(+--\), using rational density in the trace-zero plane. Embed \(W_1=\langle a,da\rangle_E\) in \(V\): successively represent the two entries in dimensions seven and six by Hasse–Minkowski, using the real signatures and isotropy in dimension at least five at finite places. Take the active positive plane of \(W_1\). Equivalent such planes can be taken arbitrarily close to \(s\): the Cayley chart at the identity gives density of rational points of the restricted special orthogonal group near the identity in its real points, hence its closure contains the identity component. Apply local polarized K3 Torelli in the ample chart. At such a point \(o\), \(T(S_o)=W_1\) over \(\mathbf Q\): its complement is Tate and a rational vector in \(W_1\) with zero active component is zero.

The trace of \(\langle a\rangle_E\) is isotropic (use \(1\)) of signature \((1,2)\), hence \(\mathbb H\oplus\langle-b\rangle\), \(b>0\). The trace of \(W_1\) is \(\mathbb H^2\oplus\langle-b,-db\rangle\), which embeds in \(\mathbb H^3\oplus\langle-N\rangle\) for a positive integer \(N\) after rescaling the last line by a rational square. [Floccari, Thms. 5.11, 3.5 and Rem. 3.4](https://arxiv.org/html/2501.02315v2#S5.Thmtheorem11) give the ordinary Kuga–Satake arrow and the Hodge conjecture for powers of the ordinary Kuga–Satake variety here.

To see that this supplies the **specified** spin arrow, let \(x,y\) be the orthogonal basis of \(W_1\). Over a splitting field the three commuting left operators \(j_i=x_i y_i/a_i\) on the even Clifford algebra of the rational trace form square to \(-d\). Every nonempty product has trace zero in the regular module: it is a nonempty even basis monomial acting by a signed, scaled permutation without fixed points. All eight simultaneous sign spaces have dimension four. Galois orbits are the two constant strings and the six strings with one distinguished place; the normal closure of \(E\) is real, and signs can be simultaneously reversed independently. The Hodge complex structure is the active \(j_1/\sqrt d\). Thus the rational weight-one types present are the constant-sign \(K\)-type and the rank-one \(F\)-type in which the active place differs from the other two. Indeed the commutative algebra of the signs is the étale algebra with these two orbits, and the circle acts by its real scalars. On \(U\), the operator \(xy/a\) has eigenvalues \(\pm\theta\) over \(F\), each with multiplicity \(4m\) (conjugate by the product of \(x\) and a nonisotropic perpendicular vector). The negative eigenspace has complex structure \(-\theta/\sqrt d\) everywhere, the positive one has the opposite sign just at the active place. Both types therefore occur in ordinary Kuga–Satake, allowing powers. This makes \(B_o\) an isogeny factor of a power of that abelian variety. Extend the desired map on the image of the ordinary Kuga–Satake arrow to a Hodge map on the abelian cohomology by semisimplicity. It is algebraic by the just-cited result on powers, using the algebraic isogeny factors. Compose with the ordinary arrow; on the remaining Tate summand use products of divisors. This proves algebraicity of \(f_\theta\) on all of \(V_o\); the operations in §1 give all \(f_M\) and all \(E\) there.

**Why staying among the small seeds is insufficient.** For the rank-one centres and the unitary subdomains defined by a nondegenerate \(F\)-space of rank \(t\le3\) with fixed orthogonal complement, the Hodge group on \(V\) lies in the restricted unitary group on that space. Its complex simple Lie factors have dimension at most eight, and adding the spin abelian factors adds at most a torus up to finite kernel. Even for a finite product of such fibres, the joint reductive Lie algebra embeds in the product; each simple ideal embeds in some factor. Thus no tensor construction, direct summand or Tate twist from their K3 and spin cohomologies can have \(T(S)\) or \(U_s\) as a constituent: each requires a simple \(\mathfrak{so}_7\) of dimension 21. In particular no varying fibrewise isogenies among these seed factors reach \(B_s\); \(U_s\) is simple by (1). This does not exclude the cohomology of a **total space** of a varying family. Nor does algebraicity of rational Hodge isometries resolve the square: for a self-isometry in \(E\), self-adjointness forces \(a^2=1\), so [Buskin's theorem](https://arxiv.org/abs/1510.02852) by itself gives only scalars.

## 3. Reducing the actual abelian variety to a regular surface

On \(B_s/\{\pm1\}\) take \(g-3\) general very ample sections of high descended polarization powers, obtaining a smooth threefold \(W\) avoiding the branch points. One may use a symmetric polarization and square its linearization to descend. The first general cut already avoids the finite branch locus and Bertini applies on the free locus. On \(B_s\) the inverse image is a smooth complete intersection of ample divisors. Iterated weak Lefschetz and transfer give
\[
 H^1(W)=0,\qquad H^2(W)=H^2(B_s).
\]
Take a very general smooth \(D_s\in |nA|\) on \(W\), with \(A\) the restriction of an ample class as above and \(n\) large. For the étale double cover \(p:\widetilde D_s\to D_s\) and inclusion \(j:\widetilde D_s\to B_s\),
\[
 H^1(D_s)=H^3(D_s)=0,\quad
 \iota=\tfrac12 p_*j^*:H^2(B_s)\hookrightarrow H^2(D_s),\quad p^*\iota=j^*.
\]
The form on its image is \(\tfrac12\int_{B_s}uv[\widetilde D_s]\), nondegenerate by hard Lefschetz since \([\widetilde D_s]\) is a positive multiple of a polarization power. There is an **algebraic left inverse**: transpose the map using the surface intersection form and the nondegenerate exterior-square pairing induced by \(\psi\) on \(\Lambda^2U\). Both its evaluation and inverse tensor are algebraic by the weight-one operations above. The composite \(\iota^\dagger\iota\) is invertible on \(H^2(B_s)\); its inverse there is a rational polynomial in it. This also works relatively, with unchanged characteristic polynomial.

Let \(N\) be the orthogonal complement of the image. We can and do arrange
\[
 \mathrm{Hdg}^2(N)=0,\qquad \operatorname{Hom}_{\mathrm{HS}}(T(S),N)=0. \tag{3}
\]
For fixed \(W\), Picard–Lefschetz monodromy on this vanishing cohomology is irreducible: the conjugate vanishing cycles span it, and an invariant subspace not orthogonal to them contains one by the reflection formula, hence all (see [Voisin, §4.3, proof of Thm. 4.17](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/hodgeloci.pdf#page=19)). Use the full very ample system on \(W\); for high \(n\) restriction of ambient sections is surjective. For a very general cut, any rational Hodge map from the fixed \(T(S)\) or from a Tate line would remain Hodge under all continuations: exclude the countably many proper analytic loci in simply connected charts of the parameter space. Its monodromy translates would then span \(N\), forcing \(N\) to be Tate or a sum of copies of the simple \(T(S)\). Neither is possible. Adjunction and Riemann–Roch give \(h^{2,0}(N)=n^3 A^3/6+O(n^2)\); the topological Euler number from \(c_2(D_s)\) is \(n^3 A^3+O(n^2)\), so \(h^{1,1}(N)=2n^3 A^3/3+O(n^2)\). The ratio tends to four, not nineteen. Subtracting the fixed \(H^2(W)\) does not affect the leading terms.

We use two versions of the construction:

| fibre \(Y_s\) | elementary space \(W_0\subset\mathrm{Hdg}^4(Y_s)\) | remaining space \(M\) | \(b=\dim M\) |
|---|---|---|---|
| \(S\times D_s\) | two point axes and \(h\otimes\mathrm{NS}(D_s)_{\mathbf Q}\) | maps \(\iota f_N\), \(N\in J^-\) | \(3m^2\) |
| \(S\times S\) | two point axes, \(h\otimes h\), primitive diagonal | trace-zero elements of \(E\) acting on \(T(S)\) | 2 |

The primitive diagonal is the identity on \(h^\perp\) extended by zero elsewhere. In both cases \(\mathrm{Hdg}^4(Y_s)=W_0\perp M\) by Künneth, (1), (3) and Lefschetz \((1,1)\). The form on \(W_0\) is nondegenerate; on \(M\) it is positive definite by Hodge–Riemann since the maps have both ends orthogonal to divisors, hence are product-primitive. The square pairing on endomorphisms is \(7\operatorname{Tr}_{E/\mathbf Q}(uv)\). An algebraic class with any nonzero remaining component gives **all** of \(M\): subtract \(W_0\), use the left inverse and §1 for the spin case, or compose powers of a nonscalar in the degree-three field for the square. The latter test does not require the converse implication from \(E\) to the spin arrow.

## 4. A single curve through both fibres

Take finite level on the polarized K3 and abelian moduli and work with the lifted simultaneous Hodge tensors \(f_\theta\), bases of \(J\) and \(E\), and polarizations. After clearing denominators and twisting to weight zero, the space of pairs consisting of a point and these specified integral Hodge tensors of bounded polarization norm is algebraic finite over the ambient base by [Cattani–Deligne–Kaplan, Thm. 1.1](https://arxiv.org/pdf/alg-geom/9402009). This is a bound on fixed **tensors**, not on cycles. Use a component containing the connected local spin graph through the given point and a nearby centre from §2 (a small connected manifold germ lies in one of the finitely many local components). Pass to a smooth resolution, choosing points over both. The tautological sections are single-valued there. Relative polarizations up to powers suffice; on the abelian side pull back the Poincaré bundle along the polarization and symmetrize. Add the open parameter spaces of smooth cuts as in §3, choosing the cut at \(s\) as there and any smooth admissible cut at \(o\). These are open sets in relative projective bundles for sufficiently high powers, after the usual base changes for linear systems. Bertini with prescribed points in a high embedding and deletion of finitely many boundary points give a smooth irreducible affine curve \(C\) through the two chosen points. The degree-two K3 deck involution is relative: locally the degree-two linear system is the double plane, and its unique nontrivial deck map descends. All constructions restrict to \(C\).

Write \(\mathcal Y\to C\) for either smooth projective product family and compactify it to a smooth projective \(X\to\bar C\), unchanged over \(C\), with simple normal crossings boundary, by projective closure and log resolution. Then \(\dim X=5\); write \(i_t:Y_t\hookrightarrow X\). Every class in the table is single-valued flat over \(C\). In particular \(\mathrm{NS}(D_s)_{\mathbf Q}\) is from the self-adjoint part of \(J\) by (1), (3) and \(\psi\). Every element of \(W_0\) is the restriction of an algebraic class on \(X\). Indeed flat divisor classes lift by global invariant cycles, splitting of polarizable pure Hodge structures and Lefschetz \((1,1)\) on smooth compactifications. Use their products for point axes and the relative diagonal for the square. The same argument on the abelian squares gives the required two-weight-one divisor tensors **relatively**. Together with relative group operations, the cut maps and the relative primitive projector these implement §1 and the left inverse in §3 on the smooth family. Relative cycle compositions can be closed in \(X\); restriction to a smooth fibre is compatible with the operations by refined pullback. Consequently the image of \(A^2(X)\) in the table is either \(W_0\) or \(W_0\oplus M\). This is an assertion about global cycles, not an inference from algebraicity separately on fibres.

One can choose the curve to test spread over the entire smooth parameter chart used here. Include a third point avoiding all proper images of irreducible components of finite products of relative Hilbert schemes of the product family. There are only countably many, and the images are closed by projectivity. A signed rational cycle giving the flat target at this point belongs to such a product component dominating the chart. Its class equals the prescribed section throughout that component by flatness of universal cycles (equivalently restrict to connecting curves and normalize). Over the function field choose a closed point of its generic fibre, trace and divide by the degree, and close up on the smooth family. The Betti restrictions are flat and agree everywhere; flatness of the closed subschemes after closure is not required. Conversely a chart cycle restricts to the curve. This optional choice does not assert that the specified \(s\) itself is very general.

## 5. The fivefold and its nonzero algebraic surface class

Set \(r=i_s^*\). Then
\[
 r:\mathrm{Hdg}^4(X)\twoheadrightarrow\mathrm{Hdg}^4(Y_s),\qquad
 \ker r\subseteq A^2(X). \tag{4}
\]
Surjectivity follows from the global invariant cycle theorem and splitting on pure Hodge structures ([Voisin, Thms. 5.10–5.11](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/hodgeloci.pdf#page=28)). For the kernel, \(H^3(Y_t)=0\) for all \(t\); this is the point of the free inversion quotient. The affine complex curve has the homotopy type of a graph. Leray therefore injects \(H^4(\mathcal Y)\) into \(H^4(Y_s)\). The kernel on \(X\) is supported on the boundary; by the weight spectral sequence for the smooth compactification it is the image of \(\bigoplus H^2(\partial_i X)(-1)\) by Gysin from the smooth boundary components ([Deligne, *Théorie de Hodge II*, §3](https://www.numdam.org/item/PMIHES_1971__40__5_0/)). Indeed this is the incoming first differential to the weight-four term, with higher differentials zero. Split the map to its image and use \((1,1)\). This proves (4), with no Hodge conjecture for a boundary fourfold.

Choose **one fixed nonzero** \(\gamma\in M\), for instance \(\iota f_\theta\), or a fixed nonzero trace-zero element in the square case. Its continuation \(\gamma_o\) is algebraic by §2. Put
\[
 \beta_\gamma=i_{o,*}\gamma_o=i_{s,*}\gamma_s\in A^3(X). \tag{5}
\]
The second equality is in cohomology, by pairing against arbitrary \(H^4(X)\): restrictions are flat. It is not equality of specified Chow cycles. In fact \(i_{s,*}\) is injective on \(\mathrm{Hdg}^4(Y_s)\) by (4) and nondegeneracy of the table pairing. Thus \(\beta_\gamma\ne0\). Its restriction to each fibre is zero (use disjoint fibres or the trivial normal line). For every divisor class \(L\) on \(X\), \(L\beta_\gamma=0\) by the projection formula at \(s\) and orthogonality to both divisor spaces.

**Geometric representative.** Fix a relative product very ample line bundle near \(o\), from a multiple of the first polarization and a relative very ample bundle on the second factor. Write \(\ell\) for its restriction as well. Use this line for **all** twists on jets; an extra divisor at the centre need not extend. Let \(\tau\) be the deck involution on the first factor. It acts by minus one on the entire primitive part, since the quotient is \(\mathbf P^2\), and fixes \(\ell\). Choose a rational algebraic \(K_0\)-class with Chern character concentrated in codimension two representing \(\gamma_o\), and clear denominators by \(k>0\) (rational Riemann–Roch, [Fulton, *Intersection Theory*, §15](https://doi.org/10.1007/978-1-4612-1700-8)). A virtual class of rank eight with character \(8-k\gamma_o\) can be represented by a bundle \(G\) of rank eight. To see this, write it as \([U']-[V']\) of ranks \(r+8,r\). For high \(c\), a general \(\mathcal O(-c\ell)^{r+4}\) surjects onto \(V'\) and a general copy injects as a subbundle of \(U'\): failure has expected codimension five on a fourfold by global generation and the matrix rank loci. Add the kernel of the former to the cokernel of the latter. This argument works over every local Artin thickening below, or over a local base with projective family, by taking high twists and ensuring the two rank conditions on the closed fibre.

For large \(u\), seven general sections of \(G(u\ell)\) have smooth rank-at-most-six surface \(Z\); rank at most five has codimension six and is avoided. This follows by transversality of the universal evaluation to the matrix strata and generic smoothness; the Porteous class is nonzero. Specifically
\[
 [Z]=28u^2\ell^2+k\gamma_o,\qquad
 [Z]-[\tau Z]=2k\gamma_o.
\]
Thus (5), up to a fixed integer, really is the difference of two smooth effective surfaces of the same \(\ell\)-degree in the seed fibre, pushed into \(X\). No assertion is made that either surface deforms.

**Numerical transport theorem.** The following are equivalent:

1. \(\beta_\gamma\) is not numerically zero on \(X\).
2. Some irreducible threefold in \(X\) dominating \(\bar C\) has nonzero intersection number with it.
3. The prescribed mixed class is carried over \(C\) by a relative rational algebraic cycle (equivalently, after finite extension at the generic point and trace).
4. \(A^2(X)=\mathrm{Hdg}^4(X)\).

In fact
\[
 \int_X\beta_\gamma [Z']=\int_{Y_s}\gamma_s\,r[Z'].
\]
Vertical tests vanish by moving the cohomological fibre in (5). A nonzero test therefore gives a nonzero remaining component, and the relative all-or-nothing argument in §4 gives all of \(M\). Conversely pairing with a lift of \(\gamma_s\) gives its positive square. Now apply (4); closure and restriction give the equivalence with 3. In the spin case one passes between the surface and abelian families by \(\iota\) and its algebraic left inverse. The test in the square version asks only for \(E\).

**Unconditional degree-six theorem.** In either version,
\[
 A^3(X)=\mathrm{Hdg}^6(X).
\]
Moreover the radical in \(A^3(X)\) annihilating algebraic codimension-two classes is zero in the affirmative case above and exactly \(\beta(M)\) otherwise. To prove this, take \(L\) ample on \(X\). The form \(Q_L(u,v)=\int_X Luv\) is nondegenerate on \(A^2(X)\): the summand \(L\mathrm{Hdg}^2(X)\) of the Lefschetz decomposition is algebraic and nondegenerate, and the orthogonal primitive \((2,2)\) part is positive definite by Hodge–Riemann. Hence \(L A^2(X)\) pairs perfectly with \(A^2(X)\). If (4) has full algebraic image, hard Lefschetz suffices. Otherwise the codimension of \(A^2(X)\) in \(\mathrm{Hdg}^4(X)\) is exactly \(b\), and the \(b\) independent algebraic surface classes \(\beta(M)\) annihilate \(A^2(X)\). They supply precisely the missing dimension on the degree-six side by hard Lefschetz. This proves both assertions. The other degrees except degree four follow from \((1,1)\) and Lefschetz. In particular numerical and homological equivalence already coincide for codimension two here, **not thereby for codimension three**. The Hodge class \(L^{-1}\beta_\gamma\) is primitive and pairs positively with \(\beta_\gamma\); its algebraicity is equivalent to the numerical test, not a consequence of hard Lefschetz.

## 6. A separate exact test at the given point

Let \(X^\circ=X\setminus Y_s\). There is a natural isomorphism
\[
 \operatorname{coker}\{CH^3_{\mathrm{hom}}(X)\to CH^3_{\mathrm{hom}}(X^\circ)\}
 \simeq \mathrm{Hdg}^4(Y_s)/A^2(Y_s). \tag{6}
\]
For a homologically trivial cycle on the open set, take any Chow extension to \(X\). The supports exact sequence puts its class in the image of \(H^4(Y_s)(-1)\xrightarrow{i_{s,*}}H^6(X)\). There is a Hodge preimage by semisimplicity and it is unique by (4) and duality on the table. Changing the extension changes the preimage by an algebraic class by Chow localization ([Fulton, §1.8](https://doi.org/10.1007/978-1-4612-1700-8)). If that preimage is algebraic, subtract its pushforward to get an extension homologically trivial on \(X\). Conversely any Hodge class on \(Y_s\) has algebraic pushforward by the degree-six theorem, proving surjectivity.

The signed seed cycle of §5 on \(X^\circ\) is homologically trivial there. Under (6) its class maps to \(2k\gamma_s\) modulo algebraic classes. Thus the existence of a homologically trivial Chow extension of **this one cycle**, or equivalently an algebraic representative of (5) supported on \(Y_s\) modulo homological equivalence on \(X\), is exactly the pointwise problem. The obstruction space has dimension zero or \(b\). This is weaker in demand than constructing a horizontal threefold. We have not used or proved the converse from a correspondence on an exceptional individual fibre to generic transport.

## 7. A unique infinitesimal lift, not yet a bundle family

Here is a direct deformation calculation for this construction. In particular it does not apply an arithmetic-field pro-HKR statement to arbitrary complex coefficients. Let \(R_0=\mathcal O^h_{C,o}\) be the henselization, \(t\) a uniformizer, \(R_n=R_0/(t^n)\) and \(Y_n=\mathcal Y_{R_n}\), so \(Y_1=Y_o\). Choose a section of the second surface over \(R_0\) by smoothness and Hensel's lemma, and write \(\sigma\) for the resulting section of \(p_1:Y\to S\) over these bases. On contravariant theories put
\[
 e=\frac{1-\tau^*}{2}\,(1-p_1^*\sigma^*).
\]
These are commuting projectors; unlike a choice of an abstract Künneth projector they act by actual pullbacks on every thickening. They fix the mixed Betti classes. Use rational \(K\)-groups in the next calculation, and \((i)\) for Adams weight \(i\) in \(K\) and the usual Hodge summand in cyclic theories. Pick any
\[
 z\in eK_0(Y_o)_{\mathbf Q}^{(2)},\qquad \operatorname{ch}_{\rm Betti}(z)=\gamma_o.
\]
Such \(z\) exists by §2, Riemann–Roch and the projector. The statement is about a **specified rational virtual class**, not merely the Betti class.

**Claim.** For each \(n\) there is exactly one \(z_n\in eK_0(Y_n)_{\mathbf Q}^{(2)}\) restricting to \(z\). They are compatible.

Here are details of the coefficient and nilpotent issues. For \(k=\mathbf Q,\mathbf C\), write \(HC(-/k)\) for cyclic homology over \(k\), with the same notation for the relative fibre of reduction. We use [Weibel, *The Hodge filtration and cyclic homology*, §§1–4](https://sites.math.rutgers.edu/~weibel/archive/papers-dir/hodge+hc.pdf) for the Hodge decomposition, SBI, and smooth projective comparison. In weight one SBI gives
\[
 H^{1-j}(\mathcal O)\longrightarrow \mathbb H^{1-j}(\mathbb L_{-/k})
 \longrightarrow HC_j^{(1)}(-/k)\longrightarrow H^{2-j}(\mathcal O), \tag{7}
\]
using \(HH_j^{(1)}=\mathbb H^{1-j}(\mathbb L_{-/k})\) and \(HC_j^{(0)}=H^{-j}(\mathcal O)\). The cotangent-complex formula follows also by resolving by polynomial algebras and sheafifying weight-one HKR. In particular one must not just replace the cotangent complex of a singular thickening by ordinary differentials.

On the closed fibre \(eH^a(\mathcal O)=0\) for \(a\le3\), and \(eH^a(\Omega^1)=0\) for \(a\le2\), since the first factor must be primitive of degree two and the second must have positive degree, hence at least two. The same bounds hold for \(\mathcal O_{Y_n}\) and \(\Omega^1_{Y_n/R_n}\) by their flat filtrations. More precisely their projected derived global sections are perfect over \(R_n\) with derived reductions starting in degrees four and three respectively, so can be represented by finite free complexes starting there (cancel unit differentials over the local ring). The base cotangent complex \(\mathbb L_{R_n/k}\) has amplitude \([-1,0]\) since \(R_n\cong\mathbf C[t]/t^n\) and \(\mathbb L_{\mathbf C/\mathbf Q}=\Omega^1_{\mathbf C/\mathbf Q}[0]\). Transitivity and the projection formula imply \(e\mathbb H^a(\mathbb L_{Y_n/k})=0\) for \(a\le2\). Consequently
\[
 eHC_0^{(1)}(Y_n/k)=eHC_{-1}^{(1)}(Y_n/k)=0.
\]
Also \(e\mathbb H^3(\mathbb L_{Y_n/\mathbf Q})\to e\mathbb H^3(\mathbb L_{Y_n/\mathbf C})\) is injective: the term on the left of transitivity contributes \(\Omega^1_{\mathbf C/\mathbf Q}\otimes eH^3(\mathcal O)=0\). In (7) for \(j=-2\) the preceding term is zero after \(e\), and the term \(H^4(\mathcal O)\) is unchanged by the coefficient map. This proves injectivity on \(eHC_{-2}^{(1)}(Y_n)\). The relative exact sequences now give
\[
 eHC_{-1}^{(1)}(Y_n,Y_o;/\mathbf Q)=0,\qquad
 eHC_{-2}^{(1)}(Y_n,Y_o;/\mathbf Q)\hookrightarrow eHC_{-2}^{(1)}(Y_n,Y_o;/\mathbf C). \tag{8}
\]

For a nilpotent thickening Goodwillie–Cathelineau with Zariski descent identifies rational relative \(K_j^{(2)}\) with relative \(HN_j^{(2)}\) and hence \(HC_{j-1}^{(1)}\) over **\(\mathbf Q\)**. This holds for the negative scheme groups too by descent; see [Cortiñas–Haesemeyer–Weibel, Thm. 6.1, Cor. 6.2 and §7](https://arxiv.org/html/math/0703133v1#S6). The identification \(HN_j^{(2)}\simeq HC_{j-1}^{(1)}\) on the relative theory uses nil-invariance of periodic cyclic homology and is natural in the characteristic-zero coefficient field. By (4) there is a Hodge lift of \(\gamma_s\) on \(X\), restricting to \(\gamma_o\). Over \(\mathbf C\), this yields an element of \(HN_0^{(2)}(X/\mathbf C)=F^2 H^4_{\rm dR}(X/\mathbf C)\). Its pullback to \(Y_o\) is exactly the complex negative cyclic Chern character of \(z\) by smooth projective comparison. Its pullback to \(Y_n\) therefore kills the complex negative cyclic obstruction. The relative \(K_{-1}\) obstruction to lifting \(z\) is zero by (8) and compatibility of the Chern character with the boundary. We did not need the Hodge lift on \(X\) to be algebraic.

For precision about taking eigenspaces, the comparison is for Adams operations on groups, not the homotopy fibre of a single Adams operator minus a scalar; see the [coefficient and effectivity review](../reviews/ix-virtual-ref.md), §1, and [Cortiñas–Weibel, Theorem 6.5.1](https://arxiv.org/html/0807.1811v1#S6.SS5). In detail: the projected kernel of reduction on rational \(K_0\) is an image of the relative group, which is a finite direct sum of Adams eigenspaces in this degree by cyclic decomposition and finite cohomological dimension. Its weight-two part is zero by (8). For any projected lift, correct its error under \(\psi^2-4\) by the inverse of this operator on the kernel. This gives exactly one weight-two lift. Uniqueness gives compatibility. This proves the claim.

A common denominator is available. If \(kz\) is represented by an integral virtual class at \(o\), then \(kz_n\) is represented by an integral virtual class for every \(n\). Indeed the integral relative groups for this nilpotent pair are uniquely divisible: on affines use [Gabber rigidity, e.g. Clausen–Mathew–Morrow, Thm. 1.4](https://arxiv.org/pdf/1803.10897) with every finite coefficient order invertible, and nil-invariance of nonpositive affine \(K\)-groups; then descend. The integral obstruction is consequently zero. A rational discrepancy from the prescribed lift lies in the image of the rationalized relative group, which is already divisible and rational, and can be corrected integrally. No choice of compatible actual bundles follows.

## 8. An effectivity test on one fixed curve, and a failed positivity strategy

Fix once and for all a smooth connected complete-intersection curve \(P\subset Y_o\) cut by three divisors of \(|a\ell|\), with \(a>0\) large. Keep \(z,k\) as in §7. Define the integer
\[
 b_n(z,k)=\min_G h^0(P,G_o|_P),\qquad
 [G]=8[\mathcal O]-kz_n\ \text{in }K_0(Y_n)_{\mathbf Q},\quad \operatorname{rk}G=8,
 \tag{9}
\]
where \(G\) is locally free on \(Y_n\) and \(G_o=G|_{Y_o}\). Each minimum is finite by the integral lifting just proved and the rank-eight construction in §5. The sequence is nondecreasing by restriction. The test is:

> Numerical nontriviality in §5 is equivalent to boundedness of (9) for **some** choice of \(z,k\) as above. For fixed \(z\), boundedness for some \(k\) is equivalent to lifting \(z\) itself in rational projected weight two over an étale neighborhood of \(o\).

Here is why one curve suffices, including when a destabilizing subsheaf is singular along that curve. If \(h^0(P,G_o|_P)\le B\), choose \(c\) such that a line bundle of degree \(c\deg(\ell|_P)-2g(P)+1\) has more than \(B\) sections by Riemann–Roch. Then \((G_o|_P)^\vee(c\ell)\) is globally generated. Indeed for every \(x\in P\), Serre duality for the obstruction \(H^1((G_o|_P)^\vee(c\ell-x))\) would otherwise give a nonzero map \(\mathcal O_P(c\ell-x)\otimes\omega_P^{-1}\to G_o|_P\), necessarily injective, contradicting the bound. Hence \(G_o|_P\) injects as a subbundle of a sum of copies of \(\mathcal O_P(c\ell)\).

For any rank-\(p\) torsion-free subsheaf \(A'\subset G_o\), extend the nonzero determinant map \(\det A'\to\Lambda^pG_o\) across codimension two by reflexivity. Take its first nonzero normal jet along \(P\), of order \(j\ge0\); the order is finite by Krull intersection at the generic point and the jet bundles on \(P\) are locally free. Since \(N^*_{P/Y_o}=\mathcal O_P(-a\ell)^{\oplus3}\), some component gives a nonzero map
\[
 (\det A')|_P(ja\ell)\longrightarrow (\Lambda^p G_o)|_P\longrightarrow \mathcal O_P(pc\ell)^{\oplus N'}.
\]
Thus \(\mu_{\ell,\max}(G_o)\le c\ell^4\), since \([P]=a^3\ell^3\). This works for the same preassigned \(P\) for every candidate bundle.

All \(G_o\) have the same Hilbert polynomial by Riemann–Roch. They are therefore bounded under this one-curve bound by [Huybrechts–Lehn, Thm. 3.3.7](https://ncatlab.org/nlab/files/HuybrechtsLehn.pdf) (pure sheaves of fixed polynomial and bounded maximal slope). A common high twist is generated and has vanishing higher cohomology; its generators lift through every \(G\) by flatness and the filtration of \(R_n\), and generate by Nakayama. Hence these points belong to one finite-type relative Quot scheme over \(R_0\), on its locally free locus. If orders are unbounded, a finite affine cover and [Greenberg approximation, Thm. 1.1 in the DVR section of Rond](https://arxiv.org/html/1506.04717v3#Ch2.S1) give an \(R_0\)-point agreeing modulo \(t\) with one of the sufficiently long points. In particular its bundle has the **same central bundle** as that point. The data descend to an étale neighborhood, where taking \(e\) and the rational weight-two projection of \((8[\mathcal O]-[G])/k\) gives a lift of \(z\); use ordinary rational Riemann–Roch on this smooth total space. Conversely a projected weight-two lift of \(z\) over such a neighborhood, after clearing denominators, gives by the same rank-eight construction over \(R_0\) a single bundle whose restrictions satisfy (9) by uniqueness. This proves the fixed-\(z\) statement.

If a lift exists its Betti class is the desired flat section locally, and tracing a generically finite étale neighborhood and taking closure gives a relative rational cycle over the curve. If the numerical test succeeds, take a global lifting cycle and use the weight-two projection and \(e\) on an étale neighborhood; its central class is **some** allowable \(z\). This proves the existential statement. Replacing this quantifier by a claim about any particular Chow representative would require further input.

There are two substantive restrictions on a positivity proof of boundedness:

* Every bundle in (9) is slope **unstable** on the central fourfold for \(\ell\). Its first Chern class is zero, and \(\operatorname{ch}_2(G_o)\ell^2=-k\gamma_o\ell^2=0\), because the first divisor in the product polarization is a multiple of \(h_o\). But \(\operatorname{ch}_2(G_o)\ne0\). A semistable bundle with the two vanishing Chern numbers would have a filtration with unitary flat quotients and hence all its rational Chern classes zero; see [Li–Nie–Zhang, Thm. 1.3](https://arxiv.org/html/1901.04680v2), applied to a Kähler metric. Extra divisors at the seed do not affect the calculation with this particular polarization.
* Even for a **fixed** \(n\) and a **fixed entire virtual class** the section count has no upper bound across its realizations. Starting with \(G\), inject \(\mathcal O(-u\ell)^4\) as a subbundle for arbitrarily large \(u\) and let \(Q\) be the rank-four quotient. Replace \(G\) by \(\mathcal O(-u\ell)^4\oplus Q\), with exactly the same \(K_0\)-class. Riemann–Roch on \(P\) gives \(h^0(P,Q_o|_P)\ge 4u\deg(\ell|_P)+4(1-g(P))\). Thus uniqueness, fixed rank, the whole virtual character and a fixed polynomial do not bound arbitrary presentations. This example says nothing negative about the **minima**.

## 9. What remains

See the [independent tensor and table check](../reviews/ix-table-ref.md), the [support and quotient analysis](../reviews/ix-route-ref.md), and the [quantitative sufficient condition](../reviews/ix-virtual-ref.md) on a single long jet. The last is a test, not a verified growth estimate for these minima.

The construction moves the spin tensor as an actual algebraic class **after one Gysin push**, with no need to assume a bounded Hilbert lift. It even gives all degree-six Hodge classes on the resulting fivefold, plus unique projected formal virtual lifts. The missing step for the specified K3 is exactly the extension in (6) for the signed seed cycle. A horizontal threefold pairing nontrivially with that cycle, or a uniform bound on the minima (9) for some seed representative, would prove the stronger family statement. Neither follows from density of the small loci, fibrewise isogenies, algebraicity of an invariant Hodge locus, formal virtual lifting, or positivity of the inverse-Lefschetz Hodge class. No variational Hodge conjecture, standard conjecture on the fivefold, or algebraization of compatible virtual classes has been used as a theorem.

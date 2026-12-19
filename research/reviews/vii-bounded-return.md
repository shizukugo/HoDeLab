# Referee report — uniform return on the split sextic

**Verdict: the joint bounded-incidence argument works, including at special graph points.** Two simplifications are available. The fourfold witnesses and containing divisor can be constructed from *any* bounded K3 witness with an explicit linear cost loss (§1), so need not be included in the search. And a constructible success test on the **first** plane, followed by local graph approximation (§§3–4), suffices for termination and propagation without effective CDK, or even CDK itself. No Picard or endomorphism restriction on the input pair is needed; one needs a primitive rational **Hodge isometry**, not merely a Hodge map.

Use ordered smooth nonzero **forms** \((f,g)\), not two projective points without choices of scalars. Write \(M,N\) for the primitive K3 lattices, \(H=h_f+h_g\) on the product, and use the Segre embedding by \(3H\). Each factor is embedded by the ten cubics and the weight-three coordinate; the affine charts recover the original coordinates. Write \(q=q_f\times q_g:Y_f\times Y_g\to S_f\times S_g\), \(p:W\to Y_f\times Y_g\) for the centre blowup, and \(m:W\to X\) for \([vx:\epsilon uy]\), fixing \(\epsilon^6=-1\) throughout. All are relative over the ordered form base. In cohomology \(J=m_*p^*q^*\), \(K=J/3\) are morphisms of local systems. On each fibre the correspondence \((qp,m)_*[W]\) is three times the reduced image, by the generic simultaneous cube-root orbit. For flatness one may simply use the relative maps and division by three, without claiming a flat scheme-theoretic image over an arbitrary parameter space.

## 1. Explicit transfer; no second bounded search required

Suppose \(Z_+,Z_-\) are effective surface cycles on the K3 product with

\[
\operatorname{pr}_{M\otimes N}[Z_+-Z_-]=c A,\qquad c\in\mathbf Z_{>0},\qquad D=\deg_{3H}Z_++\deg_{3H}Z_- .
\]

The projection is rational. Requiring the full class to equal \(cA\) also works: extend \(A\) by \(h_f\mapsto h_g\), apply [Buskin, Thm 1.1](https://arxiv.org/html/1510.02852v3#S1.Thmthm1), and subtract \(h_f\otimes h_g/2\) from that full degree-two correspondence tensor. Equivalently apply the two anti-deck projectors and clear denominators.

The map \(q\) is finite flat of degree nine (each local cubic is monic). Form the effective strict transforms \(U_\pm\) of \(q^*Z_\pm\) by \(p\), **dropping components contained in the centre** \(C=C_f\times C_g\). Then

\[
p^*q^*[Z_\pm]-[U_\pm]\ \in\ p^*\mathbf Q[C]+j_*\pi^* H^2(C),
\]

where \(j:E\hookrightarrow W\), \(\pi:E\to C\) refer to the exceptional divisor. Indeed, pushing by \(p\) leaves only dropped centre components, and the remaining kernel is the blowup summand. Both terms are invariant under either deck group since the centre is pointwise fixed. This is the correction needed to avoid treating pullback by a blowup as effective or equating it with strict transform.

Set \(V_\pm=m_*U_\pm/3\). These are **integral effective cycles**: the simultaneous order-three subgroup acts freely off the exceptional divisor, preserves each cycle with multiplicities, and leaves \(m\) unchanged. On components not contracted by \(m\), orbits of three give three identical pushforwards; a stable component has generic degree divisible by three. No component of \(U_\pm\) lies in \(E\). Let \(\tau=r^3\). Either individual cubic-power deck involution upstairs induces \(\tau\) downstairs. Consequently \(1-\tau_*\) kills the correction above and kills every Künneth term of the K3 product having a deck-invariant slot; on the image of \(M\otimes N\) it acts by two. Hence

\[
T_+=V_++\tau_*V_-,\quad T_-=V_-+\tau_*V_+,\qquad
[T_+-T_-]=2c\,K(A).
\]

There is no exceptional or ambient class left. Without using divisibility by three one can instead take \(V_\pm=m_*U_\pm\), obtaining denominator \(6c\) and the correspondingly tripled degree bound.

For the degree put \(L=p^*q^*H\). The displayed sections of the block map generate the base ideal \((u,v)\), hence \(m^*h_X=L-E\). Both \(L\) and \(m^*h_X\) are nef, and \(E\) cuts an effective one-cycle on each strict surface. Thus

\[
3\deg_X V_\pm=(m^*h_X)^2 U_\pm\le L^2 U_\pm\le 9\deg_H Z_\pm=\deg_{3H} Z_\pm;
\]

the first difference is \(E(L+m^*h_X)U_\pm\ge0\), the second inequality uses finite flat pullback and deletion of centre components. The sum of the two cleared fourfold degrees is therefore **at most \(2D/3\)** with denominator \(2c\). If a common clearing multiplier for both pairs is desired, double the K3 pair as well. A bound for \(K(nA)\) follows by multiplying the rational representative by \(n\); do not infer that the least algebraic clearing denominator is \(n\).

There is a containing divisor of twist at most the sum of the two output degrees. Choose \(x\in X\) off all components and a general plane through \(x\) avoiding them (project from \(x\) and choose a general line in \(\mathbf P^4\)). Project to \(\mathbf P^3\) from a line in that plane not through \(x\). On each surface this is finite onto its image, since the pulled-back hyperplane bundle is ample. Each image is a hypersurface of degree at most that of the surface, missing the image of \(x\). Multiply its pulled-back equations, once per component. This gives a nonzero section on \(X\) containing both supports. Thus a bound on the K3 search alone also bounds the detecting twist. A rank-one assumption is unnecessary for this support implication.

## 2. If using the joint incidence, retargeting is exact

Suppose \(A':M_\mathbf Q\to N'_{\mathbf Q}\) and \(A:M_\mathbf Q\to N_{\mathbf Q}\) have equal pulled-back lattices. Then \(A(A')^{-1}:N'\to N\) is an integral Hodge isometry. Extend by \(h_{g'}\mapsto h_g\): the order-two discriminant groups have a unique gluing identification with the polarization discriminant group. The extension preserves an ample class. [Global Torelli, Huybrechts Ch. 7, Thm 5.3](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=136) supplies a polarized isomorphism \(\phi:S_{g'}\to S_g\) with \(\phi_*A'=A\), taking the inverse if using pullback conventions. Picard rank one is not needed here.

The complete polarization system is the double-plane map, so \(\phi\) descends to a plane projectivity with representative \(B\) satisfying \(g(By')=\rho g'(y')\). Its two lifts are \([By':\lambda w']\) with \(\lambda^2=\rho\); choose the actual one. Take \(s^3=\lambda\) and put \(P=B/s\). Then \(s^6=\rho\), \(g(Py')=g'(y')\), and the given lift is exactly \([Py':w']\) in weighted projective coordinates. Thus \([Py':v']\) on the sixth-root surfaces and \(T[x:y']=[x:Py']\) on the fourfolds intertwine the blowups and block maps. In particular

\[
T_*K_{f,g'}(z)=K_{f,g}((1,\phi)_*z).
\]

This realizes **either deck choice**, not just an unoriented line. The three residual choices differ by a cube-root rotation trivial on character three. Degrees in the stated embeddings, effective signs, clearing integers, containing-divisor twist and support containment are preserved.

## 3. Properness, effective tests and termination

At fixed cost allow finitely many degrees, clearing integers and twists. For a joint search require \([Z_+-Z_-]=cA\), \([T_+-T_-]=cK(A)\) as cohomology classes with a common clearing integer (or use two explicit multipliers); these conditions concern **classes**, not rational equivalence of chosen representatives. The relative linear system is the projectivization of the quotient of degree-\(b\) forms by \((f+g)S_{b-6}\), a vector bundle of constant rank. This prevents a nonzero ambient equation from specializing to the zero section on the fourfold. Use projective Chow spaces for all effective signs and the closed support-containment incidence with the divisor.

Here is a justification of the class and closure steps without assuming a universal flat subscheme on Chow. On each irreducible parameter component, split the generic cycles into geometrically integral components after a finite function field extension. Take a proper surjective smooth alteration by closing the graph of the corresponding maps to the finitely many relative Hilbert schemes and resolving. On it the subschemes are flat, and the weighted sums of their fundamental cycles are the prescribed Chow maps by agreement generically and [Hilbert–Chow on a smooth base](https://sites.math.washington.edu/~jarod/moduli-versions/moduli-1-5-26.pdf#page=73). The fibre classes are restrictions of the total classes by flat base change, hence horizontal. This descends by the quotient topology of the proper surjection. For containment, the condition is constructible by support incidence; in the closure of a component where it holds generically the flat subschemes above stay contained set-theoretically because no support component is vertical. Equivalently use [DVR specialization of cycles](https://stacks.math.columbia.edu/tag/0H4H). Multiplicities must be retained. Thus for a specified marking the bounded witness locus is closed under specialization.

**Global existence proof.** For \(nA\) integral as a lattice map, \(2nA\in M\otimes N\) as tensor, since the primitive discriminant has exponent two. Its product-form norm is \(21(2n)^2\). Apply [CDK, Thm 1.1](https://arxiv.org/html/alg-geom/9402009v1#S1) to the primitive tensor variation twisted to weight zero over the smooth ordered-pair base. Isometry and \(n\)-integrality select unions of connected components of the bounded marked space, algebraic finite over **pairs**, not over the first plane alone. Over this space the class equalities select unions of components of the projective incidences. Their images are closed algebraic. Buskin and transfer cover the marked space by their countable union; over \(\mathbf C\) one image covers each irreducible component by Baire and algebraicity. There are finitely many components. This proves uniform existence but does not itself supply a computable stopping test.

**Shorter termination proof.** Let \(k(n)\) count the candidate lattices \(nM\subset P\subset n^{-1}M\) that are even of discriminant two with the required discriminant form. This is finite by enumeration in \(n^{-1}M/nM\). Every witness gives such a lattice \(P=A^{-1}N\): the reverse inclusion uses \(nA^{-1}N\subset M^\vee\) with integral norms, hence in \(M\) by the order-two form. At Picard-one sources every candidate is realized: glue to the square-two class, use [K3 period surjectivity, Ch. 7, Thm 4.1](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=134) with the same rational period, and use the smooth double-plane model of the resulting Picard-one polarized surface. Choose the sign of the polarization ample. These are the only points for which all-candidate realization is needed.

For cost \(r\) take \(k(n)\) bounded witnesses over **one source** with independently varying targets, imposing pairwise distinct pulled-back lattices. Infer each \(A\) from the cycle divided by its multiplier. Isometry, integrality, Künneth and return equalities, and pairwise distinctness are invariant under simultaneous transport, hence select unions of algebraic connected components of this finite-type incidence. The success set \(F_r\) projected to the source is algebraically constructible by Chevalley. By pointwise Buskin and finiteness of the candidate list, \(\bigcup_r F_r\) contains the Picard-one locus, comeagre by local periods. If no \(F_r\) were Zariski dense, their closures would form a countable union of nowhere dense subsets. Thus some \(F_r\) contains a dense Zariski open. One can test Euclidean density, or just nonempty interior **because constructibility has been proved**. Mere semialgebraicity would not justify the latter shortcut.

For effectivity only algebraic samples of the finitely many connected components of the witness incidence are needed. Use effective semialgebraic decomposition, compatible triangulation and integer homology/cup products on the samples, counting component multiplicities and complex orientations, to check the indicated finite matrix tests. For \(K\) one can use the reduced correspondence image computed by elimination or the relative maps divided by three. No transcendental period comparison enters. Chow forms themselves can be handled by finite factorization patterns: for an irreducible hyperplane-tuple polynomial recover support by requiring vanishing on all tuples through a point, require dimension two and require its zero set to be exactly the triples meeting that support. These are elimination/dimension tests; any two-dimensional component then gives the whole irreducible Chow hypersurface and recovers that support. Products encode the multiplicities. The successful component images and density are decidable by elimination. Alternatively enumerate tuples of fixed Hilbert polynomials and take top cycles of the universal flat schemes, retaining generic lengths; projectivity and the same termination proof apply.

## 4. Nearby graph approximation

At an arbitrary smooth pair with the specified \(A\), mark both families in small charts. The polarized period map on smooth **form space** is a submersion everywhere (the character-three residue tangent is \(R_6\), as in VII.8). Use a local right inverse through the actual target \(g\). For \(f_i\in F_r\) tending to \(f\), take \(g_i\to g\) with period line \(A z_{f_i}\). The same flat \(A\) is Hodge there and the lattice condition is unchanged. Some bounded witness over \(f_i\) has precisely its pulled-back lattice; use §2 to put that witness on the actual \((f_i,g_i)\). Now take limits in the proper **retargeted** spaces, passing to fixed discrete data along a subsequence. No convergence of the original targets or coordinate changes is required. The local markings, horizontality and properness give the required classes at \((f,g)\). With §1 it suffices to specialize the K3 witness and then transfer on that single pair, avoiding any assumption that strict transforms commute with specialization.

So local graph approximation replaces global marked uniformity once a single cost works on a dense set of first sources **for every candidate lattice**. A bound on just one local graph, arbitrary dense split pairs, or approximating isometries with unbounded denominators does not suffice. The result is a recursive upper bound, not an estimated growth rate, an effective construction of period charts, or a bound for unrestricted non-isometric Hodge tensors.


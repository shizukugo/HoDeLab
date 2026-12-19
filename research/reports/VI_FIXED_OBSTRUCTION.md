# M62-R · The fixed sign on a three-space is an obstruction, not a free simplification

## 1. Scope correction

Use the notation of [M62](VI_SURFACE_SLICE.md): a generically smooth algebraic family of even hypersurfaces in $Y=\mathbf P^5$, parameter dimension $r\ge2$, chosen finite marking cover and smooth projective parameter model $P$, $Z\subset Y\times P$ its integral incidence, $p:Z\to Y$, $\tau[x:y]=[-x:y]$ of block sizes $(2,4)$, fixed $L=\mathbf P^3$. Write $B_0\subset Y$ for the common base of **all** hypersurfaces of this family. The actual equation differential is used below only in a sufficient test for the Stein factor, not in the perverse bounds.

The implication proved in M62 is valid, but its two stated hypotheses **cannot occur simultaneously with a nonzero anti-invariant marking**. The obstruction holds for arbitrary degree-four monodromy invariants before imposing Hodge type. More precisely:

* If the Stein factor of a projective resolution over $Y$ is trivial and $\dim B_0\le2$, then
$$IH^4(Z)\longrightarrow\mathbb H^4(p^{-1}(L),K_Z|_{p^{-1}(L)})$$
is injective. Here $K_Z=IC_Z[-r-4]$ and the restriction is the ordinary derived restriction. Thus every nonzero anti-invariant lift requires a nonzero local negative character through degree four somewhere over $L$. The no-common-divisor derivative condition in M62 implies **both** geometric assumptions.
* With trivial Stein factor but any common base, a degree-four lift zero on this cut is supported over the union of the **three-dimensional** components of $B_0$. The supported Hodge restriction on a smooth fourfold is algebraic. With nontrivial Stein factor, the only possible extra term is the full-support degree-zero term from the finite cover. For nonisotrivial sextic families with independent embedded directions this last term is geometrically supported by [M63](VI_RATIONAL_QUOTIENT.md), without assuming triviality of the cover.

The first conclusion eliminates the proposed affirmative strategy on the general two-dimensional slice of the rank-400 marked germ. The second statement isolates where a less transverse choice could matter. The conditions are not necessary for algebraicity.

## 2. Weak Lefschetz without moving the cut

Let $A$ be perverse on $Y$. Write $Y\setminus L$ as a union of two affine hyperplane complements with affine intersection. On each of these opens the restriction is perverse, and compact-support cohomology is zero in strictly negative degrees by affine Artin vanishing. The compact-support Mayer–Vietoris sequence gives
$$\mathbb H_c^a(Y\setminus L,A)=0\quad(a<-1).$$
Hence restriction on $Y$ is injective at $a\le-2$. This does not replace the actual restricted complex by a shifted perverse sheaf at a special cut. See [de Cataldo–Migliorini, §§2.3, 2.6](https://arxiv.org/pdf/0712.0349#page=26).

Take a decomposition into summands $A[-k]$ of $C=Rp_*IC_Z$ in perverse normalization. The relevant hypercohomology has degree $-r$, so the degree on $A$ is $-r-k$. Every summand with $k\ge2-r$ is injected by the preceding argument, **including summands with proper supports**. One only needs the possible extreme and smaller degrees.

## 3. Bounding the remaining perverse shifts

Use self-duality to bound positive shifts. For a support $S$ of dimension $s$, a summand in perverse degree $k$ requires a nonzero cohomology stalk of $C$ at a general point of $S$ in ordinary degree $k-s$. We stratify $Z$ compatibly with the smooth-parameter open and the map to a refinement of the target stratification. Use the filtration by compact supports of strata in the fiber (proper base change).

Over the smooth parameter open, $IC_Z$ is $\mathbf Q[r+4]$. The parameter dimension of the fiber is at most $r-1$ outside $B_0$, at most $r$ on it. The top possible degrees of the corresponding pieces are $r-6$ and $r-4$, respectively. Since two distinct smooth hypersurfaces are irreducible and have no common component, $\dim B_0\le3$. These bounds give $k\le r-1$ everywhere, and $k\le r-2$ on any proper support except possibly a three-dimensional base component. The same computation covers any regular points removed from this open, using the smaller of the available fiber bounds.

A singular stratum of dimension $e$ is entirely over the closed parameter boundary, whose dimension is at most $r-1$. If its intersection with the fiber at the general test point has dimension $a$, then $a\le r-1$ and $e\ge s+a$. Strict support of $IC_Z$ on that stratum gives stalk degrees at most $-e-1$. Its compact-support contribution ends in degree at most $2a-e-1\le r-2-s$. This permits no further positive shifts even if the singular strata dominate $Y$. These are dimension bounds on complexes, not estimates using expected singularities.

By Verdier duality the sole remaining negative extreme is $k=1-r$, with full support or support on a three-dimensional common base. The latter restricts to zero away from that base. For full support we are in generic ordinary degree zero of $Rp_*K_Z$. With trivial Stein factor it is the constant line by M62 §2; $H^4(Y)\to H^4(L)$ injects. This proves both assertions. The proper-support vanishing on the complement uses a fixed decomposition and its restriction; it does not require an algebraic splitting. A supported Hodge restriction is handled by [M1](../proofs/vi-evaluation.md). When using M63, remove also the supported image of the finite term; one cannot claim that *only* a common base supplies support in that case.

## 4. Why these are actual obstructions

A nonzero anti-invariant vector on a smooth parameter member, invariant under the chosen covering monodromy, lifts by the invariant-cycle and resolution argument of [M61](VI_FIXED_FIBER.md) to a nonzero negative vector of $IH^4(Z)$. When the derivative is free of common divisors, $B_0$ is contained in its base and the Stein argument applies. Thus the negative restriction to $p^{-1}(L)$ is nonzero for **every** such lift. Since the fixed locus is pointwise fixed, the ordinary sheaf spectral sequence forces a nontrivial negative stalk in degrees zero through four. For the general two-direction choice in M62 §5 this holds even for a class independently known to be algebraic. It is not a consequence of a failure to find cycles.

There is also a useful criterion without the Stein hypothesis. On the chosen parameter model, suppose the **total** incidence is normal. The opposite fibers are connected for general $y$: on the finite normal marking model $T$ they are pullbacks of ample hyperplanes, connected in dimension at least two, and the resolution of $T$ has connected fibers. A projective resolution of normal $Z$ also has connected fibers. Thus the Stein cover is trivial. Without normality the statement 'a connected ample opposite cut gives rank-one degree zero on the resolution' is false: a pair of lines meeting at one point illustrates the inference, and families of equations $t_0^2C-(t_0 A+t_1 U+t_2 V)^2$ for general even-compatible sextic $C$ and cubics $A,U,V$ give that generic opposite cut. For example use cubics in the fixed coordinates and take $C$ general even; the general spatial member is smooth by the unrestricted choice of $C$ and openness. Over the spatial function field the two lines are distinguished after adjoining $\sqrt C$, a genuine quadratic extension by the simple branch divisor of $C$. No conclusion in M62-R relies on connectedness alone.

**Review record.** SurfaceSliceAudit supplied the obstruction while reviewing the original Stein argument. FixedEdgeAudit independently reconstructed the proof for all $r\ge2$. The stronger claim that the corrected three-space test gives a usable construction on the transverse marked germ is rejected, and no downstream positive application on that locus is retained. The distinct fixed-*point* test for a five-dimensional parameter is not excluded by the three-space injection: a point has codimension five, not two. No external or formal certification is claimed.

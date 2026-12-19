# Phase IV · A cost of new surfaces, and arithmetic of the marked Hodge line

Internal deductions, not external certification. There is a quantitative restriction on **actual surfaces** in the reductions of any putative counterexample, even when neither the Hodge vector nor its line is known to descend. A second argument, under an infinitesimal hypothesis, supplies a common potential Tate line, **not** a surface. These two conclusions can hold simultaneously. Neither argument uses singular divisors or parameter spaces of curves.

Let $X\subset\mathbf P^N_{\mathbf C}$ be a smooth connected projective fourfold, $h=c_1(\mathcal O_X(1))$, $V=\int_X h^4$, $b_2=1$, and
$$
 H^4_{\rm prim}(X,\mathbf Q)\cap H^{2,2}=\mathbf Q\alpha,\qquad \alpha\ne0.
$$
Write $L=H^4(X,\mathbf Z)/{\rm tors}$, $h^2=\delta u$ with $u$ indivisible in $L$, $\delta>0$. Write $a$ for an indivisible generator of $L\cap\mathbf Q\alpha$, $m=(a,a)>0$. We use the cup pairing, and the Tate twist $(2)$ in arithmetic comparisons (so a cycle's de Rham class is normalized by the cycle comparison). By hard Lefschetz and $b_2=1$, primitive projection on degree four is
$$
 z_0=z-\frac{(z,h^2)}{V}h^2.
$$
Thus **any** algebraic $z$ with $z_0\ne0$ gives the required first direction: $\alpha=((\alpha,z)/(z_0,z_0))z_0$ by the rank and Hodge–Riemann hypotheses. This observation alone proves no existence.

## IVA1. Two unconditional topological exits

If some $x\in u^\perp\subset L$ satisfies either
$$
 (x,x)\not\equiv0\pmod 2,\qquad\text{or}\qquad
 \int_X P^1(\bar x)\ne0\quad(\bmod 3),
$$
then $c_2(T_X)_0\ne0$, so the target is algebraic. Here take an integral lift, reduce it mod $3$ and use the étale reduced power over $\mathbf C$ (identify twists compatibly). In particular an odd $m$ suffices. No Hodge hypothesis on the test vector $x$ is needed.

Indeed, put $c_i=c_i(T_X)$. For the structure morphism to a point, the virtual normal class is $-[T_X]$. Apply [Benoist, *Steenrod operations and algebraic classes*, Lemmas 2.3–2.4 and Theorem 2.5, (2.17)](https://arxiv.org/pdf/2209.03685#page=9): the morphism is proper between regular Noetherian schemes with ample line bundles, the primes are invertible, and the base-field correction in degree one vanishes. At $3$ the degree-four term of the inverse characteristic class is $-\sum\lambda_i^2=-(c_1^2-2c_2)$ for the Chern roots $\lambda_i$. Since the pushforward of $x$ vanishes by degree,
$$
 \int_X P^1(\bar x)=\int_X(c_1^2-2c_2)\bar x\quad(\bmod 3).
$$
At $2$ use $c(T_X)^{-1}$. In degree six the formula gives $\int Sq^2(y)=\int c_1 y$. With $y=c_1\bar x$, Cartan, $Sq^1 c_1=0$, $Sq^2c_1=c_1^2$ give $\int c_1 Sq^2\bar x=0$. The degree-four input now gives
$$
 \int_X \bar x^2=\int_X(c_1^2+c_2)\bar x\quad(\bmod 2).
$$
The right sides depend only on the free integral classes; torsion has zero integral pairing. Since $c_1^2\in\mathbf Q h^2$, either nonvanishing detects $c_2$ as claimed. These are applications of Wu formulas, not new characteristic-class identities. More generally $V\int c_2^2-(\int c_2 h^2)^2>0$ detects exactly $c_2{}_0\ne0$. All these tests fail on smooth projective complete intersections by the tangent sequence, in particular on sextics with $c_2=15h^2$; compare [the earlier Chern-character obstruction](dense-determinants.md) and [Beauville, proof of Theorem 2.3, preprint numbering](https://arxiv.org/pdf/0909.5319#page=4) for the even primitive lattice. There is no inference from evenness to nonalgebraicity.

## IVA2. Quantitative specialization for degree growing with the prime

Use a fixed spread as in [AR-2–3](../lemmas/arithmetic.md): $S$ normal affine integral of finite type over $\mathbf Z$, $K=\operatorname{Frac}\mathcal O(S)\subset\mathbf C$ of characteristic zero, $\mathcal X\subset\mathbf P^N_S$ smooth projective over $S$ with the indicated complex generic fiber. Fix an affine presentation of $S$ including any inverse coordinates, and put $r=\dim S_{\mathbf Q}$. For $D\ge1$, let $A_D$ be the rational Betti span of the classes of integral surfaces of degree at most $D$ in $X$. Use $A_{D,\bar s,\ell}$ for the corresponding $\mathbf Q_\ell$-span over a geometric special point. There is no bound on the number of summands, coefficients, or residue extensions.

**Bound.** There is a presentation-dependent constant $C$ such that with
$$
 B_D=\exp\big(C D^3\log(2D)\big)
$$
there is a positive integer $b_D$ with $\log b_D\le B_D$ and for each $p\nmid b_D$ a closed exceptional locus $E_{D,p}\subset S_{\mathbf F_p}$ of dimension at most $r-1$ and sum of geometric component degrees at most $B_D$. For $r=0$ take $E_{D,p}=\varnothing$. Off these exceptions, simultaneously for every $\ell\ne p$ and every comparison path,
$$
 A_{D,\bar s,\ell}=t_{\bar s}(A_D\otimes\mathbf Q_\ell). \tag{1}
$$
For $q$ any power of $p$ and $r>0$, $\#E_{D,p}(\mathbf F_q)\le B_D q^{r-1}$. No claim that $S(\mathbf F_q)$ always has order $q^r$ is needed. The estimate concerns supports, not good reduction of the parameter schemes as schemes.

### Consequences for the first direction

Let $\mu(\bar s)$ be the least degree of a geometric integral surface with class outside $\mathbf Q_\ell h^2$ for **at least one** $\ell\ne p$, with value $+\infty$ if none exists. This definition needs no independence-of-$\ell$ conjecture for cycle relations.

* If $\alpha$ is not algebraic then $A_D\subseteq\mathbf Q h^2$ for every $D$, hence $\mu(\bar s)>D$ off the above exceptions. If it is algebraic, one component of a representative has nonambient class, so for some fixed $D_0$ every reduction has a nonambient class from a component of degree $\le D_0$ for **each** $\ell\ne p$, by the all-point inclusion of AR-3. One need not transport a prescribed representative integrally.
* For every sufficiently large $p$, take $D=\lfloor c(\log\log p/\log\log\log p)^{1/3}\rfloor$ with $c>0$ small enough. Then $B_D<\log p$ so **no** prime exception is possible. In particular for a number-field spread, nonalgebraicity forces this growing lower bound at **all** sufficiently large residue characteristics, not merely at almost all primes for each fixed $D$.
* More strongly, fix $0<\epsilon<1$. On $P\le p\le2P$ take $D=\lfloor c_\epsilon(\log P/\log\log P)^{1/3}\rfloor$ for $c_\epsilon$ sufficiently small. Now $B_D\le P^\epsilon$ for large $P$. At most $P^\epsilon/\log P$ primes are excluded; at each remaining prime at most $P^\epsilon q^{r-1}$ base points are excluded when $r>0$. These estimates follow by substitution and $\sum_{p\mid b_D}\log p\le B_D$.
* A **finite sufficient test** when $\log p>B_D$: one witness for $r=0$, or witnesses on more than $B_D q^{r-1}$ distinct base points for $r>0$, imply a characteristic-zero witness of degree $\le D$. Even the degree $e$ alone can certify a witness if $V/\delta\nmid e$ and $p\nmid V$. Indeed an ambient class would be $(e/V)h^2$; for every $\ell\ne p$ this must lie in the free $\mathbf Z_\ell$ lattice by integral smooth proper base change, forcing $e\delta/V\in\mathbf Z_\ell$. Alternatively $V\int[Z]^2\ne e^2$ suffices. No converse to these two numerical certificates is used. In particular, one need not test that the reduction pairs with any chosen transport of $\alpha$.

### Proof of (1), step 1: small systems encoding the top cycles

Use a finite projection and primitive element, in the spirit of geometric resolutions; compare [Jeronimo–Krick–Sabia–Sombra, §3.1, Lemmas 3.1–3.2](https://www.maia.ub.edu/~sombra/publications/chow/Chow.pdf#page=33) over $\mathbf Q$. The following construction and specialization check work also in arbitrary positive characteristic.

For $1\le e\le D$ work over an algebraically closed field. For any integral surface $Z$ of degree $e$ choose linear coordinates $(u_0,u_1,u_2,U,y_4,\ldots,y_N)$ with $u=(u_0,u_1,u_2)$ giving a finite generically separable projection $Z\to\mathbf P^2$. A general center misses $Z$, and the pullback of $\mathcal O(1)$ is ample, so the map is finite. Rank two of the differential at one smooth point is another nonempty open condition on the forms, by separation of tangent vectors. The degree is $e$ by two hyperplane cuts. The graded ring of $Z$ is finite over $k[u]$ (the quotient by the three forms is finite-dimensional), and the fraction-field extension has the same separable degree, by adjoining the common cone variable $u_0$ to the projective function fields. Take $U$ primitive: a general linear form separates the $e$ embeddings since each pair disagrees on some coordinate. Complete to a basis. Denote conjugates by subscripts $a,b$ and form
$$
 E(T)=\prod_a(T-U_a),\quad H_j(T)=\prod_a(T-y_{ja}),\quad
 P_j(T)=\sum_a y_{ja}\prod_{b\ne a}(T-U_b).
$$
The coefficients belong to $k[u]$ by integrality, invariance and normality. The forms have total degree $e$ in $(u,T)$ by scaling; $E,H_j$ are monic and $\deg_T P_j<e$. Set $Q=\partial_T E$, $\Delta=\operatorname{disc}_T E\ne0$ (one for $e=1$). On $\Delta\ne0$ one has $y_j=P_j(u,U)/Q(u,U)$.

Make these coefficients variables on affine charts over $S$, with an invertible coordinate matrix $B$ sending the new coordinates to the original ones. Invert its determinant and one chosen coefficient of $\Delta(u)$ using inverse variables. For fixed homogeneous equations $G_\nu$ of $\mathcal X$ impose, coefficient by coefficient, the zero remainders modulo the monic $E$ of
$$
 Q^e H_j(u,P_j/Q),\qquad
 G_\nu\big(B(Qu_0,Qu_1,Qu_2,QT,P_4,\ldots,P_N)^t\big). \tag{2}
$$
The first expression is expanded as a polynomial. Every $Z$ gives a chart point by the preceding construction. Conversely on any chart take the projective subscheme defined by
$$
 E(u,U)=H_j(u,y_j)=0,\qquad Q(u,U)y_j=P_j(u,U),\qquad G_\nu(B(u,U,y)^t)=0
$$
for all indices. It is finite over $\mathbf P^2$ by monicity, with no point over $u=0$. Off $\Delta=0$ it is exactly the degree-$e$ finite étale graph by (2). The complement has dimension at most one in each fiber. Thus its top cycle is the closure of this graph, generically reduced on every component, of total degree $e$ since the projection pulls back $\mathcal O(1)$ to $\mathcal O(1)$. For a chart point from $Z$ the top cycle is $[Z]$. Other points may encode reducible cycles; every component still has degree $\le e$.

Crucially, these top cycles specialize along **every trait in a chart**. Take the schematic closure of the reduced generic top-dimensional union inside the projective family over the DVR. It is flat by torsion-freeness, and contained in the displayed finite scheme. Over the relative open $\Delta\ne0$ it coincides with the graph since the latter is flat there and its generic fiber is dense scheme-theoretically. In the special fiber every dimension-two component meets that open by finiteness and the inverted coefficient of $\Delta$. Thus the special top cycle has exactly the prescribed components and multiplicities. No global flatness of the chart subscheme, nor a smoothness assertion about the surfaces, is required.

A special point lying on the closure of a characteristic-zero chart component **dominating $S$** therefore gives a class in the right side of (1). Indeed use a DVR from its generic point to the given point ([Stacks, Lemma 28.5.10](https://stacks.math.columbia.edu/tag/054F)), enlarging the residue field as needed. The generic field is finitely generated over $K$ and embeds in $\mathbf C$ over $K$. Specialization of the cycle class of the flat closure is compatible with smooth proper transport, as in AR-3 (equivalently use the degree-two Chern character of its structure sheaf on the smooth family over the trait). The space $A_D\otimes\mathbf Q_\ell$ is path-independent by AR-2–3: the geometric generic degree-bounded span is Galois stable, and $S$ is normal. Passing to algebraically closed overfields does not change the fiber cohomology. This proves the needed inclusion at all such points; AR-3 supplies the opposite inclusion everywhere.

### Step 2: bounding the exceptional primes without Hilbert regularity

Each chart including its base presentation is an affine integer system in $M=O((D+1)^3)$ variables: there are only four form variables $(u,T)$ for the coefficients of homogeneous degree $e$. There are polynomially many charts since $\deg_u\Delta=e(e-1)$. Both the maximal equation degree $d\ge2$ and the maximal $H\ge1$ of the logarithms of coefficient $\ell^1$-norms are bounded by polynomials in $D+1$ with fixed presentation-dependent constants. Indeed the discriminant is a determinant of size $O(e)$; before taking remainders (2) has degree $O((e+1)^2)$ in $(u,T)$ and polynomial parameter degree and logarithmic norm by multiplication. Each monic substitution for $T^e$ lowers the $T$-exponent by at least one along a branch, introduces $O((e+1)^3)$ terms and raises parameter degree by at most one. Thus even counting the whole expansion gives polynomial **logarithmic** norm. Taking individual coefficients does not increase it.

Here is the arithmetic estimate used on each system. Homogenize in $\mathbf P^M_{\mathbf Z}$ and start with that space. At an integral horizontal variety $Y$ in the resulting tree, stop if all equations vanish identically; otherwise cut with any one not identically zero, keeping all irreducible components of the divisor. Stop immediately at every vertical child and charge its prime, whether or not the remaining equations hold. Every solution is covered by the leaves. Each genuine cut lowers absolute dimension by one, so depth is at most $M+1$. This avoids any proper-intersection assumption on the original list of equations.

Use the unnormalized arithmetic intersection height $h_{\rm FS}$ for $\overline{\mathcal O}(1)$ with Fubini–Study metric over $\mathbf Z$. On vertical $Z/\mathbf F_p$ it is $\deg Z\log p$. On an integral horizontal $Y$ of generic dimension $j$, a nonzero restricted section $F$ of degree $n$ gives
$$
 h_{\rm FS}(\operatorname{div}_Y F)
 =n h_{\rm FS}(Y)+\int_{Y(\mathbf C)}\log\|F\|_{\rm FS}\,\omega_{\rm FS}^j
 \le n h_{\rm FS}(Y)+H\deg Y_{\mathbf Q}. \tag{3}
$$
This is the **whole** divisor including vertical components. For the identity see [Bost–Gillet–Soulé, (3.2.2)](https://doi.org/10.1090/S0894-0347-1994-1260106-X) as used explicitly in [Burgos Gil–Philippon–Sombra, Proposition 1.2, (2.5), and proof of Theorem 2.4, (2.8)–(2.11)](https://arxiv.org/pdf/1408.3222#page=6). In the latter take base $\operatorname{Spec}\mathbf Z$, projective ambient space, a prime generic cycle and its closure, the smooth semipositive metrics and last bundle $\overline{\mathcal O}(n)$; one can complete the section by general hyperplanes meeting properly on the generic cycle. Normalization in that proof does not change heights or pushed-forward Cartier intersections. A constant integer section gives just $\deg Y_{\mathbf Q}\log|F|$. The inequality uses the coefficient norm on unit vectors and $\int\omega^j=\deg Y_{\mathbf Q}$.

Heights here are nonnegative: induct on dimension with a coordinate section not identically zero, of sup norm at most one, starting with vertical cycles. Also $h_{\rm FS}(\mathbf P^M_{\mathbf Z})=\frac12\sum_{i=1}^M\sum_{j=1}^i1/j$: cut by a coordinate and integrate $-\log|z_0|$ on the unit sphere in $\mathbf C^{i+1}$, where $|z_0|^2$ has density $i(1-t)^{i-1}$. Give a horizontal node weight $h_{\rm FS}(Y)+\deg Y_{\mathbf Q}$ and a vertical leaf its height. By (3) and ordinary Bézout on the generic fiber the sum of child weights is at most $(d+H)$ times the parent weight, even dropping multiplicities. Thus
$$
 \sum_{\text{vertical leaves}}\log p
 +\sum_{\text{horizontal leaves}}\deg Y_{\mathbf Q}
 \le (M+1)^2(d+H)^{M+1}. \tag{4}
$$
This argument needs no height estimate for the reduced equations of the parameter space. Summing (4) over charts is bounded by $B_D$ after choosing $C$ large enough. In particular the bounds can be taken directly from the displayed systems and (4), not from an unspecified open of generic flatness. Take $b_D$ to be the product of distinct charged primes.

### Step 3: the horizontal exceptions

Discard leaves entirely at infinity. A horizontal leaf is the closure of its generic affine part. For a leaf whose generic affine image is not dense in $S_{\mathbf Q}$, take the projective closure of that image in the base coordinates and then its closure over $\mathbf Z$. The generic dimension is $\le r-1$ and the degree at most that of the leaf: intersect the image with general complementary affine linear spaces, lift the linear cuts and slice remaining positive-dimensional fibers by general affine hyperplanes, using ordinary Bézout. These integral projective closures over $\mathbf Z$ are flat by torsion-freeness; each fiber has the same Hilbert polynomial. Its support is pure of the generic dimension by the principal ideal theorem and dimension formula for finite-type domains over $\mathbf Z$, so the sum of geometric degrees of the reduced components is at most the generic degree. Intersect the special supports with the affine base to get $E_{D,p}$. There are no such leaves meeting the affine chart for $r=0$. For a geometric irreducible affine variety of dimension $j$ and degree $b$ the number of $\mathbf F_q$-points is at most $bq^j$, by slicing a nonconstant coordinate at the $q$ possible values, Bézout and induction, also for components not individually defined over $\mathbf F_q$. This proves the asserted count. All remaining chart points lie on dominating leaves, so step 1 finishes (1).

**What changed relative to the arithmetic ledger.** [AR-3](../lemmas/arithmetic.md) already proves qualitative stabilization at each fixed $D$. [Brünjes–Serpé, Definition 1.2 and Theorem 1.3](https://arxiv.org/html/0901.4853v1#S1) treat a specified $\ell$-adic class and bounded complexity in reductions over the rational primes. Here the witness need not be specified or compatible at all, and (4) allows a growing $D$ and a controlled exceptional locus also over a transcendental base. This is an internal quantitative application of geometric resolutions and arithmetic intersection theory, not a claim of priority or optimal exponent. The bounds need not be practical. The extra directions of [AR-6](../lemmas/arithmetic.md) concern another variety and are consistent with degree escape; the abelian and CM claims AR-P do not supply small surfaces on these fourfolds. A Tate eigenvalue is not an input to (2).

## IVA3. When the marked line has common arithmetic descent

Assume now a smooth projective polarized family of connected fourfolds over a smooth quasi-projective base over $\mathbf Q$, with the given fiber at $t$. Restrict to the relevant connected geometric base. Use the primitive integral variation modulo torsion, twisted to weight zero. Mark **the vector** $a$, not just the unmarked locus, and take an irreducible reduced component $C$ through $(t,a)$ of the locus of integral Hodge vectors of norm $m$. By [Cattani–Deligne–Kaplan, Theorem 1.1 and Corollary 1.2](https://arxiv.org/pdf/alg-geom/9402009#page=2) the bounded-norm pair space is algebraic and finite over the base; for the realization in the algebraic de Rham Hodge bundle see [Voisin, *Hodge loci and absolute Hodge classes*, Theorem 1.3](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/com143.4%20945-958.pdf). Use a smooth connected resolution $T\to C$ and write $\mathbb V$ for the pulled-back primitive variation.

**Additional hypothesis.** At some smooth point of $T$, neither $H^{4,0}$ nor $H^{3,1}$ has a nonzero vector killed by **all** infinitesimal variation maps in the directions of $T$. These indices refer to untwisted cohomology. It is enough to check on the smooth open where the resolution is an isomorphism. This is not an assertion that the scheme tangent of a possibly nonreduced Hodge locus is its actual tangent.

Then:

1. For every field conjugation the de Rham conjugate is an indivisible integral Hodge vector, and each $\ell$-adic conjugate is that same vector **up to sign**. Thus the tensor square has simultaneous rational conjugates. Over any finitely generated field of definition $K\subset\mathbf C$ of the polarized fiber, the de Rham vector has coordinates in at most a quadratic extension and each $\ell$-adic line has a sign character.
2. There is **one finite extension** of $K$ over which all the vectors are fixed. In fact over a number field defining the geometrically connected resolution, family, and tautological de Rham marking as below, the geometric invariant sections already have trivial arithmetic character. We make no sign compatibility assertion for automorphisms moving that number field.

### Fixed part and normalization

By [Deligne, *Théorie de Hodge II*, Theorem 4.1.1(ii), Corollary 4.1.2](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf#page=39) ([statement in translation](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.1-the-fixed-set-theorem.html#ii-4.1.1)), $W=H^0(T,\mathbb V_{\mathbf Q})$ is a constant Hodge substructure, obtained on any fiber by restriction from a smooth projective compactification of the pulled-back total space and intersection with primitive cohomology. Every fixed Hodge summand is killed by infinitesimal variation. The hypothesis and conjugation imply that $W$ is entirely of type $(2,2)$ before twisting. Evaluate at any lift of $(t,a)$: $W=\mathbf Q a$ by Hodge rank one and the tautological flat section. The argument also works on connected finite étale covers. Compare [Voisin, published Theorems 0.6(1), 3.1 and Lemma 1.5](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/com143.4%20945-958.pdf) for the fixed-part and weak-absoluteness criteria and [Urbanik, Definition 1.1 and Corollary 1.4, preprint](https://arxiv.org/html/2011.10703v1#S1.Thmthm4) ([publication](https://doi.org/10.1112/S0010437X2200745X)) for monodromy invariants and the distinction between rational and canonical conjugates.

Conjugate the compactification and restriction map by $\sigma\in\operatorname{Aut}(\mathbf C)$. The primitive intersection of the image still has dimension one by algebraic de Rham base change. It is a rational Hodge structure by restriction, hence of type $(2,2)$. Write $a'$ for an indivisible integral generator. In every étale realization, functoriality of restriction carries the old line to the new one. Integral comparison modulo torsion and the twisted cup form give $a_\ell^\sigma=u_\ell a'_\ell$, $u_\ell\in\mathbf Z_\ell^\times$, and
$$
 m/(a',a')=u_\ell^2.
$$
This positive rational is a unit at **every** prime, hence equals one. The de Rham comparison of the same restriction and pairing therefore gives $a_{\rm dR}^\sigma=\pm a'_{\rm dR}$, and every $u_\ell=\pm1$. These arguments apply pointwise on $T$ since the invariant section is everywhere indivisible. Embeddings can equally be handled by restricting to finitely generated data and extending to automorphisms. For $\sigma$ fixing $K$ the original fiber's Hodge rank forces $a'=\pm a$; the de Rham orbit of the whole vector has size at most two, giving the field bound. The individual comparison argument does **not** fix a common sign.

### A common field, and the sign over the marked base

By the preceding weak absoluteness and Voisin's Lemma 1.5, $C$ in the de Rham bundle is defined over $\overline{\mathbf Q}$. Take a number field $k$ over which it, a geometrically connected smooth resolution $T$, its tautological de Rham section and a smooth projective compactification of the pulled-back family are defined, enlarging $k$ as necessary. One can take the resolution to be an isomorphism on the smooth locus; the fixed-part argument on the dense smooth open is unchanged. Put $d=\dim T$. For each $\ell$ the primitive lisse sheaf $\mathbb V_\ell$ on $T$ is self-dual of weight zero at good reductions. Its geometric global sections $W_\ell$ have dimension one by comparison, and $G_k$ acts by a continuous sign character $\chi_\ell$, since evaluation preserves the nonzero pairing.

Here are details that avoid assuming an independence theorem for the Galois actions on arbitrary Hodge classes. For any **pair** of primes $\ell,\ell'$ spread the smooth base and smooth projective family over an open of $\operatorname{Spec}\mathcal O_k$ inverting both. Shrink so compactly supported cohomology specializes for these two sheaves, by constructibility, generic lissity and base change for $R f_!$ ([SGA 5, VI, §2.2](https://grothendiecksga.com/read/sga5/en/VI-2-2.html)). At any remaining place $v$ of norm $q$, the sums
$$
 q^{-nd}\sum_{z\in T_v(\mathbf F_{q^n})}
 \operatorname{Tr}(\operatorname{Frob}_{q^n,z}\mid\mathbb V_{\ell,\bar z})
$$
are independent of the two primes: smooth projective fiber cohomology has independent characteristic polynomials, and one subtracts the single $h^2$ direction after twisting, since $b_2=1$. Use geometric Frobenius. By the trace formula and the weight bound on $H_c^i$ for a weight-zero sheaf, terms with $i<2d$ tend to zero as $n\to\infty$. The top term is $\chi_\ell(\operatorname{Frob}_v)^n$ by Poincaré duality $H_c^{2d}=W_\ell^\vee(-d)$. See [Deligne, Weil I, Theorem 1.6, (1.12.1), (1.15)](https://jmilne.org/math/Documents/DeligneWeilI.pdf#page=4) and [Weil II, Theorem 3.3.1](https://www.numdam.org/item/PMIHES_1980__52__137_0.pdf). Taking odd $n$ and applying Chebotarev gives one character $\chi$ for all $\ell$. Already a single quadratic extension of $k$ would kill it.

In fact $\chi=1$ over this marked $k$. For all sufficiently large good $v$ there is a point $z_v\in T(k_v)$: apply the same trace estimate to the constant sheaf, with fixed compact Betti numbers off finitely many primes and top term one by geometric connectedness, then smooth lifting. Now use $p=\operatorname{char}\kappa(v)$, **not** the prime used to count. In the fiber at $z_v$ both the de Rham marked line and the evaluated $W_p$ are obtained by restricting from the compactification and intersecting with primitive cohomology. This follows by embedding $\overline{k_v}$ in $\mathbf C$ over $k$ for the geometric comparison and using the fixed-part description. The functorial Galois-equivariant $B_{\rm dR}$ comparison respects these maps, cup products and the twisted hyperplane class ([Beilinson, §§3.5–3.6](https://arxiv.org/html/1102.1294v5#C0.Sx4.SSx6)); the trace normalization also follows from $\int h^4=V$. The $k_v$-rational de Rham section and the Betti-normalized $p$-adic section both have square $m$. The comparison scalar in $B_{\rm dR}$ therefore has square one, so is $\pm1$. Equivariance forces $\chi_p|_{G_{k_v}}=1$. Independence just proved and Chebotarev now force $\chi=1$. This local argument would not work with an arbitrary rescaled generator of unknown norm.

For a field of definition $K$ of the polarized **fiber**, choose a finitely generated extension $L/K$ inside $\mathbf C$ containing $k$, the parameter, a lift to the resolution and the polarized identification with the specified model (and the marking coordinates). It need not be finite. Evaluating the arithmetic sections fixes all $a_\ell$ under $G_L$ at once. Its image in $G_K$ is compact and hence closed, with fixed field $L\cap\overline K$ by Galois correspondence in characteristic zero. This field is finite over $K$ by [Stacks, Tag 037J](https://stacks.math.columbia.edu/tag/037J). Thus one finite extension of $K$ suffices. After spreading that finite extension on a normal base, the vectors are fixed at good closed points for all invertible $\ell$, by smooth proper base change and surjectivity from the generic Galois group to the base fundamental group. **IVA2 still applies to this new spread.** Even an everywhere fixed Frobenius vector would give neither a cycle nor a degree bound.

## IVA4. A numerical range on smooth sextics

For $F$ a smooth sextic in $\mathbf P^5$, let $R=\mathbf C[x_0,\ldots,x_5]/(\partial F)$. The six quintics form a regular sequence; the socle is in degree 24. By the [Griffiths description recalled in Voisin, Theorem 0.4 (3)–(5)](https://arxiv.org/html/2004.09310v1#S0.Thmtheo4), $H^{4,0}=R_0$, $H^{3,1}=R_6$ of dimension $462-36=426$, $H^{2,2}_{\rm prim}=R_{12}$, and the infinitesimal maps are multiplication by equation variations in $R_6$, up to nonzero constants.

There is a Zariski open of smooth equations containing the Fermat point on which every $0\ne b\in R_6$ has
$$
 \operatorname{rank}(b:R_6\longrightarrow R_{12})\ge155. \tag{5}
$$
At Fermat, $R=\mathbf C[x_i]/(x_i^5)$. Choose the leading standard monomial $x^a$ of $b$. Multiplication by degree-six monomials with exponents bounded by $c_i=4-a_i$ gives distinct surviving leading terms. Here $\sum c_i=18$, $0\le c_i\le4$. The coefficient of $z^6$ in $\prod(1+\cdots+z^{c_i})$ is minimized at $(4,4,4,4,2,0)$: replacing $0<A\le B<4$ by $(A-1,B+1)$ subtracts $z^A+\cdots+z^B$ from the two-factor product. The minimum is $(84-16)+(56-4)+35=155$, attained for $b=x_0^4x_1^2$. The locus of rank $\le154$ in the projective bundle of $[b]$ has closed image by properness. This proves (5) on the indicated open, not automatically at every smooth sextic.

Consequently a reduced marked Hodge component of codimension **at most 154** in smooth equation space meeting this open satisfies IVA3. Indeed its projection is finite onto its image and generically separable, so at a general smooth point the image of the tangent space in $R_6$ has codimension at most 154. It is nonzero and cannot lie in the kernel of multiplication by any such $b$. This excludes fixed $(4,0)$ and $(3,1)$ simultaneously. The rank in (5) concerns a **degree-six** multiplier, not the degree-twelve period form of [IVC1](iv-curves.md).

For a check on size, the [checkpoint-20 example](../counterexamples/sextic-line-blind.md) through a general smooth $(2,2,2)$ surface has a marked germ containing the fixed-surface linear family: its codimension is $462-3\cdot126+3\cdot21-1=146$ by Koszul, and the primitive surface class is nonzero. Such general equations meet the open of (5): the irreducible tuple space of sums $\sum_{i=1}^3 Q_i F_i$ of quadric times quartic meets it by factoring each of the three binary Fermat pairs into a quadric and quartic, while smooth complete intersection of the quadrics is a separate nonempty open. This checks nonvacuity but the class there was already algebraic. Rank one does not supply either the indicated component dimension or this openness for an arbitrary target. Even the constant family of that same fourfold has the entire primitive group fixed, including $H^{4,0}$, despite the rank-one Hodge condition.

## Boundary of the attack

The [compatible virtual lift arguments](compatible-virtual.md) start with central algebraic data; an abstract topological $K$-class or a rational fixed cohomological line is not such data. IVA1 supplies a genuine algebraic first value only when its test succeeds. IVA3 isolates extra hypotheses giving arithmetic descent, not a motivated correspondence or an algebraic representative. IVA2 imposes a growing cost on **any** new geometric direction, even one unrelated to the target vector a priori. To close the remaining case by this route one would need, for example, actual nonambient surfaces below that cost away from the controlled exceptions. No Tate conjecture, Hodge conjecture, algebraic auxiliary projector or such low-degree existence assertion has been used or proved here.

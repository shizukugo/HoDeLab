# IX.109 · A single local Abel integral recognizes a cubic return

## 1. Exact test

Use the ordinary-double, distinct-mark hypotheses of [IX.108](ix-short-arc.md) on the proper cubic row, **without assuming any real multiplication or detection**. Use its nonzero short-arc germ
\[
                  I(t)=\int_{s_b(t)}^{s_c(t)}\eta_t,
                    \qquad dt\wedge\eta=p^*\Omega .
\]
Then the following are equivalent:

1. The original-base pencil gives a nonscalar rational algebraic return.
2. The complex span of all the **differences** of analytic continuations of $I$ at a smooth base point has dimension two.
3. The scalar power series $I$ has minimal **homogeneous** linear differential order three over $\mathbf C(t)$.
4. It satisfies a monic second-order inhomogeneous equation over $\mathbf C(t)$ with rational nonzero right side.

In (4) 'rational' means a rational function of the base variable. The minimal homogeneous order is precisely three in the positive case and belongs to $\{5,7,9,11,13\}$ otherwise. The short-arc map on the seven global adjoints of IX.108 §5 has rank **exactly four** in the positive case. Its kernel is then the three complementary sections, not just some unknown space containing them. Thus the scalar test is also the test for the smallest possible odd order here; it does not follow just by testing the vanishing of finitely many coefficients of an unrestricted differential equation.

The data to compute the series are local:
\[
        [t^m]I=\int_b^c[x^{m-1}]\,\phi(x,xu)G(x,u)^{m+1}\,du .             \tag{1}
\]
This is (5) of IX.108 with $D=f_0$, hence $L_D=xG$, with the negative coefficient interpreted as zero. Coefficients are polynomial integrations, not numerical period fits. Below we also give a fixed smooth-fibre interpretation, a kernel reconstruction, and a version for other sections. The geometric return in (1) of the list is by [IX.102–102a](../reviews/ix-six-nonplane-ref.md), not by assuming that a solution of a differential equation is algebraic as a function.

## 2. Why the continuation differences see the whole selected local system

On the smooth affine base $U$ (shrink as needed) write $V$ for rational first homology of the fibres, identified by the intersection form with first cohomology up to Tate convention. Denote its selected rational summand by $V_*$, the multiplicity-one summand carrying the period of the surface in parabolic cohomology. It is irreducible over $\mathbf Q$ by [IX.102a §1](../reviews/ix-six-nonplane-ref.md). Its projector is a rational Jacobian endomorphism over the original base, self-adjoint for the polarization, and the complementary projector is algebraic as well. After complexification, let $W$ be the irreducible selected summand paired with the fibre one-form $\eta$ by integration. In the scalar case it is the whole $V_{*,\mathbf C}$; in the nonscalar case it is the active plane among three inequivalent conjugate planes (the simple sixfold was excluded at the triple line in IX.102). In particular $m=\dim_{\mathbf C}W$ is exactly the cyclic differential rank of $\eta$ on **absolute** curve cohomology by [IX.102 §1](ix-six-nonplane.md). Here $m=2$ iff detection holds and otherwise $m$ is even, at least four. The scalar elliptic alternative was excluded there using the elliptic surface with section and the rank-21 K3 lattice.

Choose the short relative homology arc $\gamma$ at a point of $U$ near zero, with the ordered boundary $s_c-s_b$. Continuation changes it by a closed integral cycle
\[
         a_\delta=\delta\gamma-\gamma\in V,\qquad
         a_{\delta\epsilon}=a_\delta+\delta a_\epsilon .                \tag{2}
\]
Its projection to $V_*$ spans $V_*$ over $\mathbf Q$. Indeed the span of all projected differences is monodromy-stable. We need nonzero projected differences, since irreducibility will then suffice. We prove more: the projected **cohomology class** of (2) in $H^1(U,V_*)$ is nonzero.

Here is the cycle-class argument for that last point. The class of the divisor of sections on the smooth total space over $U$ has fibre degree zero. Its Leray edge in $H^1(U,R^1)$ is (2) under fibre Poincaré duality, up to a common sign. To see this, trivialize differentiably over intervals and transport the relative arcs. Their fibrewise chains bound the section difference and give a primitive for its dual class in each trivialization. On an overlap the difference of primitives is the fibre Poincaré dual of the difference of arcs. Equivalently retract $U$ to a graph, choose an arc at the vertex and sweep it around each edge; the extra boundary on returning is exactly the corresponding $a_\delta$. This computes the obstruction class in the cellular description of that edge. This argument uses a **relative** chain with two labeled sections, not an absolute invariant cycle.

The edge commutes with Jacobian projectors. Concretely, multiply by an integer and realize the relative correspondence on the smooth fibre product over a smaller open by a divisor, using either section and the relative Poincaré bundle. Pullback, intersection with its class and pushforward preserve the Leray filtration and give the stated fibre action on the edge. The resulting divisor on the total surface represents the projected generic point in the Jacobian up to the same integer. If the projected cocycle class vanished, this divisor would have zero rational cohomology class on the open surface: the base is affine so the degree-zero-on-fibres part of degree two is exactly the indicated $H^1$. Extend to the smooth projective resolved surface. The class would be a rational sum of vertical divisor classes, by the supported degree-two sequence (equivalently by duality with homology of the missing fibres). As $\operatorname{Pic}^0(\widetilde S)=0$, clearing denominators would make the projected divisor torsion on the generic fibre. But the selected projection of the section difference is nontorsion even in the scalar case: the argument of [IX.108 §2](ix-short-arc.md) uses only good reduction, $\eta$ in the selected summand and its nonzero integral (2) there, not the size of the field. This is a contradiction. This reasoning also explains why changing the initial path by an absolute cycle cannot erase the projected cocycle.

The map $W\to$ analytic germs given by integration of $\eta$ over flat cycles is injective. Its kernel is monodromy stable by analytic continuation, and it is not the whole space because the nonzero holomorphic form pairs nontrivially with homology and pairs only with $W$. Projecting the rational span just proved onto $W$ shows that the continuation differences of $I$ span exactly this $m$-dimensional space. In particular statement 2 is equivalent to statement 1.

Moreover $I$ is **not** a constant linear combination of these period functions. Otherwise the injectivity implies that the $W$-projection of (2) is a coboundary. This projection of the cohomology class cannot vanish: the selected rank-two planes when present are defined over a number field by the field idempotents and conjugate, and (2) is rational. If it vanished for one plane it would vanish for all, since coboundary is a system of linear equations over the splitting field on finitely many monodromy generators. This contradicts the rational nonvanishing. In the scalar case no conjugation is required. Thus the span of all continuations, as distinct from their differences, has dimension exactly $m+1$.

## 3. Exact order and the local test

Use the relative algebraic de Rham group of the pair consisting of the generic fibre and the two labeled points. Its map to the absolute degree-one group is onto and has a **one-dimensional trivial differential module** as kernel, the cokernel of constants on the curve mapping to the two copies of constants. A representative for the lift of $\eta$ is the regular one-form with endpoint data zero. The connecting generator pairs with every such arc as one, up to sign. These comparisons are the usual relative Gauss–Manin construction; one can use the two-term cone of restriction of the de Rham complexes to the marked sections. In a smooth local trivialization differentiation of integrals is the absolute derivative plus the endpoint evaluations, exactly the cone derivative. Algebraicity over $\mathbf C(t)$ follows also by taking the same cone of absolute forms filtered by base degree, with the connection given by the connecting homomorphism.

Let $L$ be the monic operator of order $m$ killing the absolute cyclic vector $\eta$ (the first dependence of its successive derivatives). Applying it to the relative lift gives an element of the kernel, so
\[
                             L I=r(t)\in\mathbf C(t).
\]
This rational function is nonzero: otherwise at an ordinary point the solution space has dimension at most $m$, contradicting the $m+1$ independent continuations. Thus $(\partial_t-r'/r)L$ kills $I$. Conversely any homogeneous rational-coefficient linear equation of order $e$ for this germ has solution space of dimension $e$ near an ordinary point, containing all continuations along loops avoiding its additional poles. Removing finitely many such poles does not change the available monodromy. Hence $e\ge m+1$. This proves the exact order, and any order-two inhomogeneous equation with rational right side implies homogeneous order at most three by the same differentiation. This proves the equivalences. The extra order from the two endpoints is essential.

## 4. Kernel of the seven-section map

Under detection, the span of the $a_\delta$ themselves projects onto $V_*$. As a submodule of the semisimple local system, it therefore **contains** $V_*$: the latter has multiplicity one and is not a constituent of its complement. If an adjoint section integrates to zero identically on the short arc, its analytic continuations give zero on every $a_\delta$, since the differential is a single-valued algebraic section over $U$. It thus pairs to zero with $V_*$ throughout the open. It must be a section of the complementary holomorphic summand, and belongs there globally since the extended bundles split. Conversely every complementary section vanishes on the arc by IX.108. The three-dimensional complementary space is therefore exactly the joint kernel of all the rows (5) there. This proves rank four. The nonzero selected-projection argument gives the same lower bound method in the scalar case with the actual selected dimension in place of three; it does not assert that rank four alone forces detection.

The difference-span and order argument works more generally for **any** pair of original-base sections with nontorsion selected projection on a pencil with the given multiplicity-one and conjugacy properties and $\operatorname{Pic}^0$ of the resolved surface zero. In that statement the rank $m$ must be computed from that pencil. In particular a multisection over a finite extension cannot replace the two labeled sections without rechecking the irreducibility, commutant and descent. This is why the explicit coalescing pair over the original base matters.

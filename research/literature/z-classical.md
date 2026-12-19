# Classical bounds by degree and coefficient ring

**CITED — conventions.** For a smooth complex projective $n$-fold $X$, write $\mathrm{Hdg}^{2p}(X,R)$ for the classes in singular cohomology with $R=\mathbf Z$ or $\mathbf Q$ whose complexification has type $(p,p)$. The assertion is generation over $R$ by codimension-$p$ cycle classes, not by effective cycles alone. See A. Höring and C. Voisin, [*Anticanonical divisors and curve classes on Fano manifolds*](https://www.cmls.polytechnique.fr/perso/voisin/Articlesweb/fano-hodge.pdf), introduction, pp. 1–2 (14 September 2010 manuscript; **HV**), and P. Deligne, [*The Hodge Conjecture*](https://www.claymath.org/wp-content/uploads/2022/06/hodge.pdf), §1 and Example 2 (**D**).

| Status | Scope | Evidence or deduction |
|---|---|---|
| CITED | All $X$, degree 2, integral | Lefschetz $(1,1)$: integral Hodge classes are divisor classes. C. Voisin, [*Chow Rings, Decomposition of the Diagonal, and the Topology of Families*](https://www.cmls.polytechnique.fr/perso/voisin/Articlesweb/weyllecturesformat.pdf), §§2.2.2 and 6.1.1 (3 September 2013 manuscript; **V**). |
| PROVED | All $X$, degrees $0,2n$, integral | Componentwise, the unit is the class of the component and the top generator is the class of a point by Poincaré duality. |
| PROVED | All $X$, degree $2n-2$ for $n\ge2$, rational | Apply the reduction below with $p=1$. Thus the rational Hodge conjecture holds in every codimension for $n\le3$: the listed degrees exhaust the even degrees. |
| CITED | Uniruled threefolds, degree 4, integral | Voisin (2006), restated by the author in **V**, Theorem 6.5, and **HV**, Theorem 1.2. The same theorem includes threefolds with $K_X\cong\mathcal O_X$ and $H^1(X,\mathcal O_X)=0$. |
| PROVED | Rationally connected threefolds, all degrees $2p$, integral | A rational curve joining two general points passes through a general point, so the variety is uniruled. Apply the preceding theorem and the integral endpoint and divisor rows. In fact every class in $H^4(X,\mathbf Z)$ is a Hodge class: **HV**, p. 2 before Question 1.3, gives pure type $(2,2)$ over $\mathbf Q$, and torsion maps to zero. |
| CITED | Every smooth cubic fourfold $X\subset\mathbf P^5$, degree 4, integral | G. Mongardi and J. C. Ottem, [*Curve classes on irreducible holomorphic symplectic varieties*](https://arxiv.org/html/1805.12019v2#S5), Corollary 0.3 and Theorem 5.1 (v2, 8 August 2019), a new proof of Voisin's result. No very-general restriction. |
| PROVED | Every smooth cubic fourfold, all codimensions, rational | Degrees $0,2,6,8$ are covered above; rationalize the integral degree-4 theorem. |
| UNVERIFIED | Open-status candidate: arbitrary smooth sextic fourfolds in $\mathbf P^5$, degree 4, rational | No all-members theorem verified in this search (18 December 2026). This is not an assertion of priority or of established open status. The reduction below acts by the identity in degree 4 on a fourfold; that fact alone says nothing about algebraicity. |

## What hard Lefschetz transfers

**CITED.** For a hyperplane class $h$, hard Lefschetz gives $h^{n-2p}:H^{2p}(X,\mathbf C)\to H^{2n-2p}(X,\mathbf C)$ bijective when $0\le2p\le n$ (**D**, Example 2; **V**, §2.2.2 and (5.24)).

**PROVED.** The map is rational, so it is bijective over $\mathbf Q$ by invariance of matrix rank under scalar extension. It shifts bidegrees by $(n-2p,n-2p)$. By injectivity and the direct Hodge decomposition, only the $(p,p)$ component of the inverse image of a class of type $(n-p,n-p)$ can be nonzero. Thus if the rational Hodge conjecture holds in codimension $p$ on $X$, it holds in codimension $n-p$ on the same $X$: represent the inverse image by a rational cycle and intersect with $n-2p$ general hyperplanes. Their successive proper intersections represent cup product with the corresponding power of $h$. This uses no algebraic correspondence inducing the inverse.

## Why denominators matter

**PROVED.** Every rational Hodge class has an integral Hodge multiple by clearing denominators in integral cohomology modulo torsion. Conversely, if a given integral Hodge class is a rational combination of cycle classes, clearing the coefficients gives equality up to torsion; multiplying by the order of that difference gives integral equality. Thus rational generation requires some positive multiple of each integral Hodge class to be algebraic, not necessarily the class itself.

**CITED.** For a very general hypersurface threefold of degree $5005$ in $\mathbf P^4$, every curve has degree divisible by $5005$: M. Paulsen, [*On the degree of algebraic cycles on hypersurfaces*](https://arxiv.org/html/2109.06303v2#S1.SS2), Theorem 3 and the immediately following specialization, Corollary 4 (v2, 31 May 2022). For a smooth hypersurface threefold, $H^4(X,\mathbf Z)=\mathbf Z\alpha$ with $\int_X h\alpha=1$ (**HV**, p. 1 before Theorem 1.1).

**PROVED.** Here $h^2=5005\alpha$ by pairing with $h$, so $\alpha$ has type $(2,2)$. Every integral combination of curves has degree divisible by $5005$, and a plane section realizes degree $5005$. Hence the integral cokernel is exactly $\mathbf Z/5005$, although the ambient cohomology is torsion-free and $\alpha=h^2/5005$ is rationally algebraic. This is a failure of integral generation, not a rational counterexample.

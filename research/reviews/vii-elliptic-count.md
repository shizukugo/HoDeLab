# VII.19 — excluding the last elliptic case algebraically

**Passes under the two stated inputs.** Use a **joint marked CDK incidence** for the injection and the residual projector. Its components have algebraic dimension at most four, not merely analytic images of that dimension. This avoids parameterizing the torsors, the surfaces $Y$, or the original cycles, and gives the exceptional-set bound already in the full degree-two K3 moduli space.

## 1. Algebraic charts

Use smooth affine sextic equations, not just their projective classes, so the double-plane family is defined. Take a 19-dimensional affine linear slice transverse to $\mathrm{GL}_3$ and shrink to the Zariski open of transversality and smoothness. Write $B$ for it and $M$ for the integral primitive weight-two variation. Its period map is locally an isomorphism by VII.8. The algebraic map to smooth-sextic moduli is quasi-finite: the fibers in the full equation space are the coordinate orbits, including scaling, and transversality makes the sliced fibers discrete.

Use analogous **algebraic** transverse slices $U$ of the short Weierstrass coefficients $(a,b)$ of degrees $16,24$ for $\chi=4$ over $\mathbf P^1$, with the smooth projective-bundle Weierstrass model, not a singular weighted coarse surface as universal smooth family. At the candidates $T_J\simeq T_Y$ has rank 44; $b_2(J)=46$, so $\rho(J)=2$. A reducible fiber would add a component independent of the section and fiber, hence none occurs and the minimal Weierstrass surface is smooth. The coefficient space has dimension 42; base changes and Weierstrass scaling have four-dimensional orbits. Indeed smoothness forces the discriminant of degree 48 to have only simple and double roots (a node requires a nonzero transverse derivative, a cusp requires $b'\ne0$), so the base stabilizer is finite. The scale stabilizer is finite too. Transverse slices have dimension 38. In both constructions the translates of the sliced open cover a neighborhood of the chosen equation by the inverse function theorem; second countability gives countably many such algebraic slices covering all isomorphism types. The assumed fixed-plane dimension estimate is now a bound of four **on the slices**, without orbit dimensions.

On $U$ use the integral variation $V=\langle O,F\rangle^\perp$ in $H^2(J,\mathbf Z)$ modulo torsion, for section $O$ and fiber $F$. The removed span contains a positive-square algebraic vector, so the cup form on $V$ is negative on real $(1,1)$ and positive on real $(2,0)+(0,2)$ by Hodge index and Hodge–Riemann. It polarizes up to the usual sign. At candidates $V_{\mathbf Q}=T_J$. No varying transcendental lattice at Picard jumps is needed.

## 2. One finite algebraic incidence for each pair of bounds

At a bad Picard-one $S$ the geography argument and the assumed Jacobian transport provide

$$i:M_{s,\mathbf Q}\hookrightarrow V_{u,\mathbf Q},\qquad R\subset V_{u,\mathbf Q},\quad \dim R=2,\quad R_{\mathbf C}=R^{2,0}\oplus R^{0,2}.$$

Here $i$ is a Hodge injection, not necessarily an isometry. The cup form is positive definite on $R_{\mathbf R}$; its orthogonal projector $e$ is a rational Hodge endomorphism. On $B\times U$ take the polarizable integral weight-zero variation

$$\mathcal H=\operatorname{Hom}(M,V)\oplus\operatorname{End}(V).$$

For each common denominator $m>0$ and each integral polarization bound $K$, apply [Cattani–Deligne–Kaplan, Theorem 1.1](https://arxiv.org/html/alg-geom/9402009v1#S1) to the **marked** vectors $(mi,me)$ in this direct sum, clearing polarization denominators if necessary. This space of pairs is algebraic finite over $B\times U$. Injectivity of $i$, and $e$ being a self-adjoint rank-two idempotent with positive-definite image, are flat conditions after division by $m$, hence select unions of connected components. A positive rank-two Hodge summand in $V$ cannot contain a real $(1,1)$ direction, so it has the required types. There is no requirement that either tensor be algebraic as a cycle.

Near any marked point the matrices $i,e$ are constant in flat frames. The projection to $U$ lies in the fixed $\operatorname{im} e$ locus of analytic dimension at most four. For each $u$ the K3 period is determined:

$$F^2 M_s=i^{-1}(F^2 V_u)= i^\dagger(F^2 V_u).$$

The first equality follows by strictness and injectivity. For the second, the adjoint is Hodge and its image here is nonzero because $(i\omega,i\bar\omega)>0$ for a generator $\omega$ of $F^2 M_s$. Thus there is at most one nearby $s$ for fixed $u$ by local Torelli. Equivalently choose a local holomorphic section $v(u)$ of $F^2V$ with $i^\dagger v(u_0)\ne0$; in the marked period coordinates the incidence lies in the graph of $u\mapsto[i^\dagger v(u)]$ over the fixed-plane locus. Every reduced local component therefore has dimension at most four. It suffices even to have this estimate near actual candidate points and retain just irreducible components through such points.

**This is the crucial algebraicity step:** these are germs of the finite-type algebraic marked spaces, so the corresponding irreducible components have algebraic dimension at most four. Their projections to K3 moduli are algebraic morphisms. By constructibility their Zariski closures have dimension at most four. There are only countably many slices, bounds and components. It would not suffice to take Zariski closures of arbitrary analytic period images.

## 3. Very general on the specified fivefold

If the cubic-RM locus was only described by a marked period ball, apply the same CDK theorem on $B$ to a cleared integer multiple of $\theta\in\operatorname{End}(M_{\mathbf Q})$. The marked germ is exactly the five-dimensional active eigenquadric: self-adjointness makes preserving the period line sufficient, the other real eigenspaces are negative definite, and the slice period map is locally an isomorphism. Its algebraic component maps quasi-finitely to moduli with five-dimensional irreducible closure and contains an open subset of that closure in its image. Picard and extra-endomorphism exceptions are likewise proper algebraic exceptions: jointly mark $\theta$ and a nonzero primitive $(1,1)$ vector (Tate-twisted), or $\theta$ and an endomorphism outside $\mathbf Q[\theta]$. The §1 span and rational-conjugacy argument makes each such added condition proper on any active quadric chart. The same bounded marked-space projection argument gives countably many exceptional closures of dimension at most four.

Intersect the closures of §2 with this fivefold. None contains it. Outside their countable union and the preceding exceptions, **every irreducible nonscalar correspondence on $S^2$ has $p_g\ge4$ on a smooth model**. Consequently a signed rational representative of $\theta$ would need at least one such component. This does not assert its existence or exclude $p_g\ge4$.

## Optional sharpening of the assumed kernel estimate

If using the usual quasi-smooth weighted Jacobian calculation $R_{24}\xrightarrow{\cdot q}R_{26}$ for nonzero $q\in R_2$, the bound even improves to **two**. Both spaces have dimension 38 (eliminate $y$ and $x^2$; remaining derivative degrees 23,23). Modulo $q,F_y,F_x$, degree 26 is $A\oplus xA$ after dehomogenizing away from the length-two zero scheme of $q$, where $A$ is its length-two coordinate ring. At each support point the coefficient vectors of $F_s,F_t$ in this free rank-two module are not both zero: otherwise any solution of $F_x=0$, $y=0$ there would give a singularity by Euler. A generic constant combination is therefore nonzero in every residue fiber and spans a free copy of $A$. Its degree-three binary multiples realize that entire copy since cubics restrict onto the length-two scheme. Thus the remaining degree-26 quotient has dimension at most two, also for a double root. This refinement is unnecessary for the dimension-five exclusion.


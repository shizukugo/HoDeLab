# M90, M91 · Critical review of the actual poles, Hodge variation and cycle descent

FiveHodge reviewed the logarithmic argument independently of LinearLower. For M91 the first section below checks the intrinsic proof; [the separate symbolic proof](../proofs/vi-cofactor-prolongation.md) gives an independent genericity argument. The nontrivial square is on the primitive projection, not on the entire fundamental class.

**Both audits pass, with two qualifications:** the determinant theorem needs residual determinant recognition, and the exceptional-direction construction in M90 §5 needs scheme multiplicities on the total graph. I find no obstruction to M90’s generic smoothness or full reduced-germ equality.

## 1. Determinant theorem

The GN resolution applies to the stated arbitrary height-four matrix, not just a general matrix; see [Goryunov–Mond §3.1, (11)](https://wrap.warwick.ac.uk/id/eprint/739/1/WRAP_mond_tjurina_milnor.pdf#page=11). Its minimality makes the $d^2$ cofactors linearly independent. Thus $\det B$ cannot vanish identically: differentiating such an identity would force every coefficient of $B$ to vanish.

The mixed moment argument, negative-degree Hom vanishing and literal identity $\partial_iq=\Theta C_i$ are valid. Nondegeneracy follows directly from independence of the $q_a$. Thus
$$
E=F-\tfrac12q^t\Theta^{-1}q,\qquad \nabla E\subset P_{d-1}.
$$
The one-dimensional prolongation condition suffices; the weaker direct test $E\in\mathbf C\det B$ also suffices.

For the actual cycle at the supplied fiber, choose general constant row combinations. No three-dimensional component of $V(J)$ can have constant matrix rank $d-1$: the kernel/cokernel line bundle identity $c(L)=(1-h)^d(1+m)$ gives simultaneously $h^2m=(d-1)h^3/2$ and $h^2m=(d-2)h^3/3$. Consequently $V(J,\det B)$ has dimension two, and its left-kernel morphism cuts down by a general hyperplane. This establishes expected codimension for the selected row ideal and half factors. Hilbert–Burch gives flatness on the corresponding presentation open. Deformation to separated surface factors gives primitive square
$$
(-1)^re^{2r}\left(-\frac{d(d^2-1)}{12}\right)\ne0.
$$
The differential of presentations fills $(J+P)_d$, hence the constructed class is rationally proportional to the supplied marking.

The prolongation condition is generically automatic for $N\ge6$, but cannot be dropped universally. The cyclic bidiagonal binary-block matrices described in my preceding determinant report provide actual rational counterexamples: their cofactor ideals contain both entire pure binary degree-$(d-1)$ spaces, and infinitely many resulting rational socle lines occur on one fixed smooth split surface and its fixed cylinder. Only finitely many can admit determinantal presentations, by the fixed primitive square above and Hodge–Riemann definiteness. So this is a genuine failure of determinantal recognition, not merely an oversized formal prolongation.

## 2. Logarithmic continuation in M90 §2

The argument is correct. In particular, the apparent pole-zero issue is resolved by taking coefficients **before** integration.

For fixed flat complex $b\in F^1$, the equations for $F^1$-persistence are exactly annihilation of $F^2$, since $(F^2)^\perp=F^1$. Their differential on $v\in A_d$ is the degree-$(d-4)$ pairing with $\lambda_b(v\,\cdot)$; compression makes it surjective. Hence the local branch $B_b$ is smooth with tangent $(I_b)_d$. No purity or reality of $b$ is needed here.

The actual pole-two functional kills the Jacobian because reduction gives a pole-one class in $F^2$. Thus the Gorenstein argument, degree-$(d-1)$ ideal generation, and M79’s Jacobian-direction cancellation all hold on this complex incidence.

For $\mathcal P=G+\sum w^iP_i$, the coefficient of $w^j$ in $R\Omega/\mathcal P$ is a homogeneous rational form of weight zero when $\deg R=d-4+j$. Similarly, the $w^k$ coefficient of $R\log(\mathcal P/G)\Omega$ is an ordinary homogeneous rational form when $\deg R=k-4$.

The first three equations give $P_2=T(P_1,P_1)$ and the stated cubic obstruction. Once it vanishes, $P_3$ is unique because $I_{d-3}=0$. All these coefficients vary holomorphically on the selected open.

For $k\ge4$, temporarily omitting $P_k$, the logarithmic Euler identity is precisely
$$
k C_k(R)=\sum_{i=1}^{k-1}iM_{k-i}(P_iR)=0.
$$
Differentiating along the smooth fixed-flat-$b$ branch gives
$$
0=M_k(vR)+\sum_{i=1}^{k-1}M_{k-i}(\dot P_iR).
$$
There is no missing term: the derivative of $-\log G$ has zero positive $w$-coefficient, the tube gives the usual Gauss–Manin differentiation, and the $P_i$ are already analytic functions on that branch. All terms in the sum vanish by induction.

Therefore $M_k$ kills $(I_b)_d A_{k-4}=(I_b)_{d-4+k}$. The complementary Gorenstein degree is exactly $d-k$. For $4\le k\le d$ compression gives a unique polynomial $P_k$ representing the error, and insertion subtracts it. For $k>d$ the entire moment is zero. Substitution $w=l(x)$ now gives vanishing of every Taylor coefficient of every holomorphic surface period, so convergence follows from ordinary holomorphic dependence of periods.

## 3. Generic smoothness in M90 §3

The projectivized singular incidence is proper and analytic over the compressed incidence. If its image contains an open, a dominating reduced component has a local submersion point and hence supplies the needed holomorphic singular direction over an open. Restriction to a fixed-flat-$b$ branch is legitimate.

The resulting threefold $Y$ is irreducible, reduced and nondegenerate, with isolated singularities, since its smooth ample hyperplane section excludes any positive-dimensional singular locus. A cone vertex must lie outside that section, and its directional derivative would imply $P_1\in J(G)$.

I checked the precise hypotheses of [Di Gennaro–Franco, Theorem 3.1 and Corollary 3.7](https://arxiv.org/html/0803.1627v2#S3). They apply to this isolated-singularity projective threefold. Absolute irreducibility follows from their generating-orbit statement: any nonzero complex invariant subspace of the moving part pairs nontrivially with some tangential vanishing cycle, and the Picard–Lefschetz reflection puts that cycle and then its orbit in the subspace.

Two useful explicit details:

* The invariant part is a constant sub-Hodge structure by global invariant cycles applied to the hyperplane incidence over a resolution $\widetilde Y$. This incidence is a projective bundle over $\widetilde Y$; the additional projective-bundle class comes from the hyperplane parameter space and restricts to zero on a fiber.
* If $b$ has nonzero moving projection, the **differences** $\rho(\gamma)b-b$ span the moving part: they form a nonzero invariant subspace of it. Analytic continuation of the graph-hyperplane equations puts all these differences in $F^1$. Reality of the moving substructure then forces type $(1,1)$.

The latter is impossible. Otherwise all $H^{2,0}$ would come from the constant invariant part. The genuine graph variation $lP_1$ moves $F^2$: if $lP_1p=0$ in $R_G$ for every $l\in A_1,\ p\in A_{d-4}$, then $P_1A_{d-3}=0$, hence all larger complementary products vanish, contradicting Jacobian perfectness. Thus the invariant primitive subspace is proper and contains $b$, contrary to the choice avoiding all proper rational subspaces.

The real-selection step is also correct **on the total incidence**. At a fixed surface the real $(1,1)$-space is not a uniqueness set in its $F^1$-fiber. However compression makes the total incidence projection to flat complex cohomology submersive. Its real preimage is locally the product of a real form with a complex ball, a uniqueness set for analytic functions. Thus the proper analytic discriminant cannot contain a relatively open part of the real incidence. Rational nearby choices and the simultaneous M78 avoidance argument follow.

## 4. Full reduced-germ equality in every degree list

The vertex degeneration works exactly as proposed. With $m=2r$, use $h_2$ disjoint mixed squarefree quadratic monomials. Their $mh_2$ linear multiples are distinct mixed cubic monomials. There are enough further mixed cubics because
$$
\binom{m+2}{3}-mh_2-h_3\ge m.
$$
For $m=2$ this follows directly from the allowed complementary pairs; for $m\ge4$ use $h_2\le m/2,\ h_3\le m-h_2$.

The resulting degree-three ideal piece has the regular-system dimension but vanishes at every coordinate point. Thus cubic-nullity forces $dQ_{P_i}=0$ individually, hence $P_i=0$ by projective smoothness.

The special vertex system need not itself define a valid cylinder. Work instead on the open where the degree-three rank is $mh_2+h_3$; the cubic ideal pieces form a vector subbundle there. Proper projection of the projectivized null incidence carries emptiness to a nonempty open, which intersects the regular-system open. This justifies every degree list.

M79’s uniform normal cubic then excludes any analytic arc leaving the geometric germ, including arcs with arbitrarily high normal contact. Curve selection gives
$$
\boxed{H_{\rm red}=Z,\qquad C=R+2r(d^2-4).}
$$
This is compatible with M78’s simultaneous rational rank-one, smooth-center and bounded-witness avoidance selections. It does not imply that the period scheme itself is reduced.

## 5. Exceptional directions: scheme-theoretic repair

The conclusion of §5 is valid for a chosen singular direction extending holomorphically over an open of the fixed marked branch (or lying in the closure of such a dominating component, by uniqueness and continuity of the recursively solved coefficients).

For the pullback construction, avoid assuming the selected complete intersection is smooth or reduced. Use the total family
$$
\mathscr C=V(M_1,\ldots,M_r,\mathcal P(x,\epsilon l(y))).
$$
Near zero it is a flat complete intersection of relative dimension $n+1$. On the dense open mapping into $Y_{\rm reg}$, use the graph of the map to $\widetilde Y$. Take its closure **with the fundamental-cycle multiplicities of the total family**, cap with the first Chern class of the lifted divisor, and push forward. Components meet the central fiber away from the vertex by flatness and dimension. Proper pushforward commutes with specialization, and on the central fiber off the vertex this is the M75 transfer. Any remaining contribution is supported on the selected vertex, of dimension $r-1<n$, so has zero pushforward in dimension $n$.

This establishes the claimed integrated rational marking without requiring a smooth incidence, and does not integrate arbitrary isolated cubic-null vectors.

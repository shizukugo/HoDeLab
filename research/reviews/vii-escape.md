# One moving hyperbolic plane — escape of the whole projected image

**Verdict: passes.** There is no need for a Hodge isometry between the factors, a nonzero Hodge tensor, a restriction on either endomorphism field, or Zarhin's theorem. The proof is uniform for the two marked periods in a fixed compact subset of the positive-plane domains. A stronger pointwise estimate is available: the absolute Gram determinant of any relevant nonzero whole image grows at least quadratically in \(n\), not just linearly (§3). At Picard jumps the vanishing conclusion is for the projection to the **transcendental tensor**, not necessarily for the whole primitive tensor. Take the bounded projector or determinant **before** performing any potentially nonflat transcendental projection.

## 1. The projector argument

Write \(V=M_{\mathbf Q}\), \(V'=N_{\mathbf Q}\) for the two primitive degree-two K3 spaces, with their cup forms, and

\[
 M=\mathbf Ze\oplus\mathbf Zf\oplus M_0,\qquad
 M_n=\mathbf Z(e/n)\oplus\mathbf Z(nf)\oplus M_0,\qquad \Lambda_n=M_n\otimes N,
\]

where the first plane is hyperbolic with \((e,f)=1\), perpendicular to \(M_0\). Keep the rational Hodge structures fixed; first suppose they are Picard-one primitives, hence \(V=T, V'=T'\). The smooth double-plane realization by gluing with the square-two class and the polarized period theorem is the same as VII.13 and VII.21. No new algebraic roots occur, since there are no nonzero rational primitive \((1,1)\) classes.

Let \(E\subset V\otimes V'\) be one of the **whole** images of VII.9 after rational rotation projection and inverse transfer, with no extreme types. Use \(Q=q\otimes q'\), a polarization on the tensor with the product convention. Write \(P\) for the \(Q\)-orthogonal projector onto \(E\). The restriction of \(Q\) is nondegenerate by polarization, and \(P\) is a rational Hodge map. The Weil operator preserves \(E\) and \(E^\perp\); hence \(P\) is also an orthogonal projector for the positive Hodge metric and has norm at most one. This metric is **fixed in the rational identification**, not the Euclidean metric declaring a new basis of \(M_n\) to be orthonormal.

For a flat list on finitely many connected strata, there is a common positive integer \(B\) such that \(BP\Lambda_n\subset\Lambda_n\). Indeed the product K3 lattice, product pairing and rational image transport together. The orthogonal projector is then transported by integral conjugacy. One may alternatively clear by the Gram determinant of \(E\cap\Lambda_n\), constant on each connected stratum. The tensor lattice here need not equal the pullback of the saturated fourfold sign lattice. No integral-inverse assertion for the correspondence is needed.

Let \(r:V\otimes V'\to (V/\mathbf Qe)\otimes V'\) be the quotient. Then \(r\Lambda_n\subset r(M\otimes N)\), one fixed lattice. For each member \(y\) of a fixed basis of \(N\),

\[
rBP((e/n)\otimes y)\in r(M\otimes N),\qquad
\|rBP((e/n)\otimes y)\|\le B\|r\|\,\|e\otimes y\|/n.
\]

All these vectors are zero once \(n\) is large, uniformly in the whole list, by the fixed positive minimum length. Thus \(P(e\otimes V')\subset e\otimes V'\). If \(z,z'\) are the period vectors, the missing \((0,4)\) implies \(E\perp z\otimes z'\). For rational \(y\ne0\) in \(T'\),

\[
 Q(e\otimes y,z\otimes z')=(e,z)(y,z')\ne0.
\]

Indeed a real vector orthogonal to the period is \((1,1)\); the period perpendicular is negative definite on real primitive vectors, so cannot contain nonzero isotropic \(e\), and \(T'\) has no nonzero rational \((1,1)\) vector. It follows that \(P(e\otimes V')=0\).

To finish, curry \(P\) as the Hodge morphism
\[
 V\longrightarrow \operatorname{Hom}(V',V\otimes V'),\qquad x\mapsto(y\mapsto P(x\otimes y)).
\]

Its kernel contains \(e\) and is a rational Hodge substructure of \(T\), hence all of \(T\) by simplicity. Thus \(P=0\), not merely zero on the rational Hodge vectors. Equivalently, \(Q\)-self-adjointness gives \(E\subset e^\perp\otimes V'\). Interpreting \(E(2)\) as a space of linear maps via cup contraction, the **common** kernel is the kernel of the rational Hodge morphism \(V\to\operatorname{Hom}(E(2),V')\). Individual rational tensors in \(E\) need not be Hodge morphisms. This distinction matters for non-Tate images.

## 2. Picard jumps and the fixed second surface

Allow \(V=T\oplus A\), \(V'=T'\oplus A'\), with \(A,A'\) the primitive algebraic subspaces. Work with \(P\) on the full primitive tensor exactly as above. The same lattice argument forces \(P(e\otimes V')\subset e\otimes V'\), and pairing with the extreme forces
\[
 P(e\otimes V')\subset e\otimes A'.
\]

For \(y\in T'\) the image is Hodge-metric orthogonal to the input. Since \(\|P(e\otimes y)\|^2=\langle P(e\otimes y),e\otimes y\rangle\), this image is zero. Curry now on the second input \(T'\) only. A rational Hodge substructure of \(V\) containing \(e\) necessarily contains \(T\): it cannot be purely algebraic because the algebraic part is negative definite, so it contains the unique top line, and its intersection with \(T\) is nonzero and therefore all of \(T\). Thus \(P\) annihilates \(T\otimes T'\), or equivalently the projected image there vanishes. For first Picard number one the entire surviving image is contained in \(T\otimes A'\); these types really are allowed by the missing-extreme hypothesis. If working directly with a fixed transcendental lattice on the second side and the denominator bound is given there, §1 applies verbatim. Do not infer bounded denominators of new orthoprojectors after a jumping image projection.

For a smooth starting double plane with Picard jump, the arithmetic conclusion applies at all realized indices; there are still infinitely many smooth indices. The square-\(-2\) sphere in \(A_{\mathbf R}\) is compact, and the map \(A\to V/\mathbf Qe\) is injective. The projected \(M_n\) lie in one fixed lattice, so only finitely many potential algebraic roots can occur over all \(n\). A nonzero \(f\) coefficient excludes all sufficiently large \(n\) for that root. A remaining root \(\alpha e+m_0\) would require \(n\) divisible by the denominator of \(\alpha\), which is greater than one since \(M\) originally had no algebraic root. Large primes avoid this finite list. Use the ample-chamber choice and the square-two model as in VII.15.

## 3. Quantitative variant by exterior powers

Set \(D_E=|\det Q|_{E\cap\Lambda_n}|\), meaning the absolute determinant of the Gram matrix in a saturated integral basis. For a rational Hodge substructure \(E\) missing extremes put

\[
 r_- =\dim(E\cap(e\otimes V')),\qquad
 r_+ =\dim c_e(E),\qquad c_e(x\otimes y)=(e,x)y.
\]

If \(E\) projects nontrivially to \(T\otimes T'\), then **\(r_+>r_-\)**. At Picard one on both sides, \(r_-=0\) by the extreme pairing and \(r_+\ge1\) by the common-kernel argument. In general write \(E\cap(e\otimes V')=e\otimes A_0\) with \(A_0\subset A'\). For each rational \(a\in A_0\) the map \(x\mapsto x\otimes a\bmod E\) from \(V(-1)\) is Hodge and kills \(e\), hence kills \(T\). Thus \(T\otimes A_0\subset E\); since \(e\notin T^\perp=A\), \(c_e(E)\) contains \(A_0\). If \(c_e(E)\subset A'\), use the evaluation kernel of \(V\to\operatorname{Hom}(E(2),T')\) after projecting the output to \(T'\). It too would contain \(T\), forcing the \(T\otimes T'\) projection to vanish. Hence there is at least one additional dimension as claimed.

Let \(p_E\) be the exterior product of a lattice basis of \(E\cap\Lambda_n\), of rank \(r\). Among its coordinates in the original tensor basis there is a nonzero one using exactly \(r_-\) rows from the \(e\)-block and \(r_+\) rows from the \(f\)-block. To see this, choose a rational basis adapted to
\[
 E\cap(e\otimes V')\ \subset\ E\cap\ker c_e\ \subset\ E.
\]

The successive leading projections onto the \(e\), \(M_0\), \(f\) blocks are independent within each layer. Choose nonzero minors in those layers; their product gives a block triangular nonzero minor, and a change of basis does not affect nonvanishing. Relative to the integral basis with \(e/n,nf\) those same exterior coefficients are integral. The chosen nonzero coordinate in the fixed basis therefore has absolute value **at least** \(n^{r_+-r_-}\).

The square of the Hodge-metric norm of \(p_E\) is \(D_E\), since the Weil operator on \(E\) has determinant of absolute value one. Comparing with the fixed coordinate norm in exterior powers, for one constant \(c>0\) independent of \(E,n\),

\[
\boxed{D_E\ \ge c\,n^{2(r_+-r_-)}\ \ge c n^2.}
\]

For example take \(c=\min(1,\lambda^{\dim(V\otimes V')})\) for a lower bound \(\lambda>0\) on the least eigenvalue of the Hodge metric in the fixed tensor basis. The bound is uniform on compact sets of marked period pairs, since the Hodge metrics vary continuously and stay positive. This proves the escape directly by constancy of the determinants on the finitely many strata. The exponent two cannot be raised for arbitrary individual Hodge substructures: for the same rational primitive Hodge space in both slots with second lattice \(M\) fixed, the scalar line has determinant \(21\operatorname{lcm}(2,n)^2\). The inverse-form tensor has entries \(n,1/n\) on the hyperbolic pair in the moving versus fixed bases, and the complementary inverse Gram has denominator two. Such growing-determinant lines are not a counterexample to the finite-list statement.

## 4. Consequences and limits

At every sufficiently large realized index, **all** parameter values of the fixed list over that pair have zero image in \(T\otimes T'\). In particular, for bounded divisor components and the horizontal curve tests of VII.9, the entire transferred transcendental tensor is annihilated by the adjoint tests, by the product pairing and the transfer multiplier. For divisors, restriction is zero there and the support image has zero intersection with this nondegenerate tensor subspace. Additivity passes this to arbitrary finite unions of bounded components; the horizontal-family argument uses exactly the same finite Hilbert models as VII.9. This does not require a rational Hodge vector to exist in the tensor. It is a statement over the specified pairs, not over every other parameter value of a stratum at a Picard jump.

The fixed-second-lattice and metric hypotheses are genuine. Moving both lattices identically on an equal pair allows the diagonal with constant determinant. Arbitrary periods escaping marked compacta can compensate for the lattice scaling by transporting the period via the same hyperbolic isometry. The proof does not assert an effective numerical threshold from unencoded complex periods or an estimate for arbitrary images without a uniform integral transport or determinant bound.


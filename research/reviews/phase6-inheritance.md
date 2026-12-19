# M118 · Inherited classes and the transverse codimension estimate

JetCrossRef on descent through linear fourfold sections. This tests the inheritance step separately from selected-system monodromy.

**The inheritance argument works.** One can obtain a locally flat Hodge witness $\beta$ without assuming variational HC, and the induced marking on a general linear section has an even better codimension bound than $c'$.

### 1. Inheritance from the linear fourfold section

Put $U=B_{\mathrm{reg}}$. Since $\operatorname{codim}_B\operatorname{Sing}B\ge5$, the Deligne construction of the intersection complex gives
$$
IH^4(B)\simeq H^4(U).
$$
Indeed every attaching truncation retains degrees through four. Successive general hyperplane weak Lefschetz maps therefore give an injection into $H^4(H)$. Equivalently, use quasi-projective weak Lefschetz directly on $U$.

For fixed $\beta$, spread its algebraic representatives on very general $H$ over the ordered hyperplane parameter space, using relative Hilbert schemes, a generically finite multisection and normalized pushforward. Close the resulting cycle on the full incidence over $U$, an iterated projective bundle. Its Chow decomposition is a sum of pullbacks from $U$ times monomials in the parameter hyperplane classes. Restriction to one fiber kills every positive parameter degree. Thus some $\gamma\in CH^2(U)_{\mathbf Q}$ satisfies
$$
\gamma|_H=\beta|_H.
$$
Injectivity gives $[\gamma]=\beta$ **on $U$ itself**, hence on $X$. Algebraicity on one unspecified special section would not suffice; very general sections suffice.

### 2. Choosing the inherited class horizontally

Let $\Sigma$ be the actual reduced marked branch. At a general smooth point take a constant-rank product chart for its projection onto the low tuple:
$$
\Sigma^\circ\simeq Y\times D\longrightarrow Y,\qquad
\operatorname{codim}Y=c'.
$$

Take the algebraic closure of the local projected image, resolve the universal partial intersection over it, and shrink the closure so the resulting projective family $\widetilde{\mathscr B}$ is smooth and unchanged over the relative regular locus. This suffices even if $Y$ is only an analytic submanifold. Every ambient Hodge witness from another resolution transfers to this one by a common resolution and pull-push. Alternatively $H^4(\widetilde B)\twoheadrightarrow W_4H^4(U)$, with rational Hodge lifts by semisimplicity.

Trivialize $R^4\widetilde p_*\mathbf Q$ on a simply connected $Y$. For each of its countably many rational flat vectors $b$, its Hodge locus is closed analytic. At a very general point of $Y$, **every** rational Hodge vector therefore stays Hodge throughout this chart.

This already suffices: choose the selected-equation support decomposition at such a point,
$$
\alpha=i^*b+[Z].
$$
Here $Z$ is algebraic because the proper support has dimension at most three. The chosen $b$ automatically continues horizontally as a Hodge class on $Y$.

If a simultaneous decomposition is desired, enumerate also the products of relative Hilbert schemes and rational coefficients representing $\alpha-i^*b$. Equality of cycle classes is locally constant on the parameter space, and its proper image is closed analytic. These countably many conditions cover the general branch. Baire and analytic continuation give one fixed flat $b$ and one dominating cycle choice locally. No algebraicity of an orthogonal ambient projection is used.

### 3. Improved actual codimension

Fix a general $\Lambda=\mathbf P^{N-s}$. Restriction of low equations is a surjective linear map $\rho_\Lambda:L\to L_\Lambda$. The Hodge locus of $b|_{B\cap\Lambda}$ contains the image germ of $Y$, so its actual codimension is at most
$$
c_\Lambda=\operatorname{codim}\rho_\Lambda(T_yY)\le c'.
$$

In fact, writing $d_*=\min_{\rm low}d_i$, one has the stronger bound
$$
\boxed{
c_\Lambda\le
\left\lfloor c'
\frac{\binom{N-s+d_*}{N-s}}{\binom{N+d_*}{N}}\right\rfloor .
}
$$
Indeed $c_\Lambda$ is the dimension of the intersection of the conormal $A=(T_yY)^\perp$ with $\bigoplus_i\operatorname{Sym}^{d_i}\Lambda$. For Hermitian orthogonal projectors this is bounded by $\operatorname{tr}(P_AP_\Lambda)$. Average over the unitary Grassmannian; Schur’s lemma gives the dimension ratio on each summand, maximal at $d_*$. Generic intersection dimension is minimal.

A further useful exact vanishing range is
$$
c'<\binom{d_*+s}{s}\quad\Longrightarrow\quad c_\Lambda=0.
$$
Filter $T_yY$ by equation summands and apply [iterated Green restriction, Corollary 1.5](https://arxiv.org/html/math/0510397v1#S1.SS2) to the successive projected subspaces. Their codimensions sum to $c'$; each degree-$d_i$ Macaulay expansion loses all terms under $s$ restrictions in this range.

### 4. Numerical consequence

The selected-equation vertical codimension is exactly $c-c'$. Thus, under the selected-system support hypotheses, it suffices that
$$
c-c'<h^0(B,\mathcal O_B(a))
$$
and that the lower-tuple fourfold theorem covers the improved bound $c_\Lambda$ above. The first condition supplies a proper cut because $I(X)_a=I(B)_a$. Apply the lower theorem on general sections, spread back to $U$, then specialize algebraicity along the original marked branch.

The only real obstruction is when the inherited marking on the lower fourfold lies outside the available lower-dimensional HC theorem. There is no additional variation or splitting obstruction.

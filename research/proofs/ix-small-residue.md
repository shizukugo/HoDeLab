# IX.141 · Small residue characteristics in the Hilbert modular abelian construction

## Statement

In [IX.140](ix-hilbert-abelian.md) replace the hypothesis $p>f+1$ at a discriminant prime by the following **local** condition. Over the residue closure the algebra is a product of $k[t]/t^{e_i}$, and each length satisfies
\[
                              e_i\le p-1.                            \tag{1}
\]
There is no restriction on the residue degrees or the total degree. The all-degree integral Hodge theorem for the smooth total space still holds. More generally invert just the primes where the truncated-polynomial description or (1) fails. For example the maximal order of **any** totally real field of odd squarefree discriminant in degrees $f\ge3$ qualifies: a ramified factor has $e_i=2$ at an odd prime and there is no ramification at two. The conclusion also covers many discriminants with large square factors. We use one *inert* imaginary-quadratic CM point at each retained discriminant prime. There is no requirement that a chosen order be globally monogenic.

## 1. Horizontal and torsion terms

The horizontal minor argument of IX.140 §3 uses $j!$ only within a single factor, where $j\le e_i$. Multiplying the factor products introduces no factorial, so (1) suffices. The arithmetic level of IX.140 §2 imposes no conditions at discriminant primes, and the dual-generator and elementary-shear argument is unchanged. In particular the image there contains $-I$, which kills odd exterior invariants since every retained discriminant prime is odd. This suffices for the torsion argument. Unramified primes have the original independent tori, including at two. The only change still needed is the generation of the vertical coinvariants at the retained small discriminant primes.

## 2. An inert CM point compatible with all residue factors

Fix one such $p$, and write the local factors of $R/pR$ with residue fields $\mathbf F_{p^s}$ and lengths $e$ (one factor at a time). Each factor contains its residue field as a coefficient subfield: lift the roots of $X^{p^s}-X$ uniquely through the nilradical. These roots are closed under addition and multiplication by Frobenius. The two coefficient lines, in the local trace-dual basis, are free over the local factors. Via the elementary shears the modular group image contains the product of the special linear groups of the coefficient fields in this basis. The two-dimensional norm torus for a quadratic extension of $\mathbf F_p$, viewed over $\mathbf F_{p^s}$, is a nonsplit torus for odd $s$ and split for even $s$. Use its **full** group of $\mathbf F_{p^s}$-points, independently at each factor. Their orders are $p^s+1$ and $p^s-1$, respectively.

Here is how to align an actual CM point with these choices. Choose a positive integer $b$ with $-b$ nonsquare modulo $p$. Take the same trace-zero matrix squaring to $-b$ as in IX.140 §4; choose the tori as the determinant-one centralizers of that matrix in the local coefficient-field bases. The desired operator on $V_{\mathbf Q_p}$ is that **same rational matrix in the local integral two-line basis** of IX.140 §2. A change of basis to it may have determinant not a norm from the quadratic extension, so in this case do not require a determinant-one change of marking. Instead choose an element of $\mathrm{GL}_2(E)$ with totally positive determinant approximating that local change by weak approximation of its four entries, prescribing positive determinants at all real places as open conditions. Any such element conjugates the complex structure to another point of the same Hilbert domain: on each real plane it multiplies the area form by a positive scalar. Commutation with $E$, positivity and principal unimodularity of the **unchanged marked lattice** are preserved. The rational imaginary quadratic action need not be integral at other primes. Choose the approximation close enough for the operator to preserve the lattice at $p$ and have exactly the prescribed reduction there. This proves the required marked CM realization without imposing a local determinant norm condition.

Over the unramified quadratic extension at $p$, the two CM eigenvalues are separated by a unit. The two eigenspaces split the lattice there and reduce to the corresponding eigenspaces of the chosen finite-field matrix. The Hodge circle lies in the same imaginary quadratic norm-one torus on every real plane. As in IX.140 §4, after extending the residue field, products of integral algebraic divisors on this fibre span every exterior monomial with **equal global counts of the two CM eigenvalues**. Indeed over the quadratic splitting ring the mixed degree-two tensors are an integral direct summand and rationally are exactly the torus invariants. Completion and unramified extension of the integral Hodge lattice give this whole summand. Higher equal counts are products by pairing one eigenvector of each sign, with no factorial. These are assertions about spans of reductions of actual algebraic classes, not algebraic cycles defined by residue-field coordinates.

## 3. The extremal weight for even residue degree

Work over the residue closure, with a common eigenbasis of the finite tori and the CM operator. For one coefficient field of degree $s$ take the successive Frobenius embeddings $j=0,\ldots,s-1$. In the $j$-th block the two weights $+p^j,-p^j$ each have multiplicity $e$. Choose the positive weight at the first embedding to have CM eigenvalue $\lambda$, where $\lambda^2=-b$. At successive embeddings the corresponding eigenvalue is $(-1)^j\lambda$ since $\lambda^p=-\lambda$. This sign change is crucial.

For a monomial write $n_j$ for the number of plus-weight letters minus minus-weight letters at the $j$-th embedding. Then $|n_j|\le e\le p-1$. If the monomial is invariant, $\sum n_j p^j$ vanishes modulo the torus order and has absolute value at most $p^s-1$.

* For odd $s$ the sum is zero as an integer. Reduction successively modulo $p$ gives $n_j=0$ for all $j$.
* For even $s$ either the same is true, or equality in the bound forces **every** $n_j=p-1$ or every $n_j=-(p-1)$. In these two extreme cases one cannot claim zero weight in each embedding separately. Nevertheless the difference in the CM counts is $\sum_j(-1)^j n_j=0$ since $s$ is even.

Thus the CM counts balance in each residue-field factor, and in particular globally. The finite tori have orders prime to $p$, so the invariant monomials generate their coinvariants, which surject onto the full monodromy coinvariants. The fibre chosen in §2 supplies the required classes. Use finitely many such fibres and conclude by the Gysin and Leray argument of IX.140. This proves the strengthening.

## Scope

For a single factor of length at least $p$ the horizontal product proof can genuinely lose rank: the top product on that factor is the polarization of its determinant norm, which over $k[t]/t^e$ is the $e$-th power of the constant coefficient. Its full polarization has coefficient $e!$. This describes a limitation of the divisor-product argument, not of arbitrary cycles or of integral Hodge classes on the total space.

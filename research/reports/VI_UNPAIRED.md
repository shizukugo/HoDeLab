# Single-square remainder on fourfolds: the role of double covers

Investigation by RationalStein. Input $F=E+q^2$ smooth in six variables, $d=2e\ge6$, with the marked class Hodge under all nearby graph changes of $q$. This input is produced in particular by the nondegenerate one-dimensional balanced block of [M89](VI_INTEGRABLE_POLARS.md) after a constant change of variable. It is not inferred from the pointwise presence of $q$ alone. All arguments in this record concern this input, not arbitrary degree-six or degree-eight fourfolds.

**There is an unconditional solution for $d\le8$, and for $d=10$ unless $E$ is a cone.** More generally, the unrestricted unpaired-square assertion in dimension four is equivalent to the rational Hodge conjecture for smooth double covers of $\mathbf P^4$ branched in degree $d$. The cone is a genuine obstruction, not just a weakness of the invariant-cycle argument.

There are also useful all-degree sufficient criteria, including one for nodal $E$ using a pencil through its nodes.

## 1. The invariant-cycle reduction is exact

Put
$$
W=\{w^2=-E(x)\}\subset\mathbf P(1^6,e),\qquad d=2e.
$$
The graph $w=q(x)$ is $X_q$. Smoothness of one such graph implies that $E$ is reduced and its singular locus is finite: any positive-dimensional singular locus meets $q=0$, where $X_q$ would be singular. All smooth graphs avoid $\operatorname{Sing}W$.

The degree-$e$ embedding of $W$ has coordinates $w$ and the degree-$e$ monomials in $x$; the graphs are the open chart of its hyperplane system. Resolve $W$ projectively, unchanged over its smooth locus. The universal hyperplane incidence over the resolution is a projective bundle. By global invariant cycles and the projective bundle formula, the invariant subspace on $X_q$ is exactly
$$
\operatorname{im}\bigl(H^4(\widetilde W,\mathbf Q)\longrightarrow H^4(X_q,\mathbf Q)\bigr).
$$
Polarized splitting gives a rational Hodge lift $b$ of the marking.

This also works if “transported” means only that all analytic continuations remain Hodge. For $d\ge4$, the moving orthogonal complement is irreducible by [Di Gennaro–Franco, Theorem 3.1 and Corollary 3.7](https://arxiv.org/pdf/0803.1627). It is not entirely of type $(2,2)$: at $q\ne0$, $q$ is nonzero in the smooth Jacobian ring since $e<d-1$, and perfect pairing gives a direction $q\,\delta q$ acting nontrivially from degree $2d-6$ to $3d-6$. This is precisely nonzero variation $H^{3,1}\to H^{2,2}$. Therefore the monodromy span of a persistently Hodge marking has zero projection to the moving complement.

The deck-invariant part of the lift contributes only ambient classes on the graph: on $W_{\rm reg}$ the invariant cohomology is that of $\mathbf P^5$ minus finitely many points. We may work with the anti-invariant lift, allowing an algebraic ambient correction.

## 2. Unconditional low-degree theorem

For isolated-singularity degree-$d$ hypersurfaces in $\mathbf P^5$, [Ein–Mustață, Theorems 1.1–1.2 and Remark 1.3](https://arxiv.org/pdf/math/0105113) give
$$
\operatorname{lct}(\mathbf P^5,E)\ge \min(5/d,1).
$$
For $d\ge6$, equality at $5/d$ occurs exactly for the projective cone over a smooth degree-$d$ hypersurface in $\mathbf P^4$.

Consequently $(\mathbf P^5,\tfrac12 E)$ is klt whenever $d\le8$, and also when $d=10$ and $E$ is not a cone. The double-cover discrepancy formula gives
$$
K_W=\pi^*(K_{\mathbf P^5}+\tfrac12 E)=(e-6)h,
$$
and $W$ is klt. Hence $W$ is log Fano in these cases. Its smooth projective resolutions are rationally connected by [Hacon–McKernan, Corollary 1.13](https://arxiv.org/pdf/math/0504330).

Now apply [Arapura’s fivefold theorem](https://arxiv.org/pdf/math/0502257), or directly its Bloch diagonal lemma. The latter supports $H^4(\widetilde W)$ on a proper subset; strictness and resolution reduce its Hodge classes to divisors on fourfolds and fundamental classes of smaller supports. Lefschetz $(1,1)$ constructs the required cycles. Restricting by refined Gysin to the graph represents the original marking.

Thus **the unpaired square is fully settled for the sextic and octic fourfolds**, independently of an assumed cycle or Hodge-locus regularity.

For any degree there is also a simple rational-connectedness case: if a point of $E$ has multiplicity $d-1$ or $d-2$, projection from it makes $W$ birational to a genus-zero fibration over $\mathbf P^4$. Indeed the generic double-cover equation is quadratic or linear in the eliminated coordinate. The same conclusion follows from rational connectedness of the base and geometric generic fiber.

## 3. Exact boundary: equivalence with smooth double fourfolds

### Necessity

Take any smooth double fourfold
$$
D=\{w^2=-B(x_0,\ldots,x_4)\}\subset\mathbf P(1^5,e)
$$
of branch degree $d$. Set $E(x_0,\ldots,x_5)=B(x_0,\ldots,x_4)$, the cone. For every smooth graph, $q$ is nonzero at the vertex and
$$
f_q:X_q\longrightarrow D,\qquad [x]\longmapsto[x_0:\cdots:x_4:q(x)]
$$
is finite of degree $e$. Such smooth graphs exist, for instance $q=x_5^e$.

Every rational primitive Hodge class $\beta$ of $D$ gives a flat primitive Hodge marking $f_q^*\beta$ throughout the smooth graph family. Moreover
$$
(f_q)_*f_q^*\beta=e\beta .
$$
Algebraicity of this marking is therefore equivalent to algebraicity of $\beta$.

In particular, an unrestricted proof for $d=10$ would prove the rational Hodge conjecture for arbitrary smooth Calabi–Yau double fourfolds branched over decics.

### Sufficiency

Conversely, suppose the rational Hodge conjecture holds for all smooth double fourfolds of branch degree $d$. Use a general pencil of ordinary hyperplanes in $\mathbf P^5$, pulled back to $\widetilde W$. Over a smooth affine parameter open $T$, its members $D_t$ are smooth double covers of $\mathbf P^4$ of precisely this degree.

Crucially,
$$
H^3(D_t,\mathbf Q)=0.
$$
The invariant part is $H^3(\mathbf P^4)=0$; the anti-invariant part vanishes by compact-support affine vanishing on the complement of the ramification divisor, since the latter is fixed pointwise.

The restrictions $b|_{D_t}$ are algebraic by hypothesis. Countability of relative cycle spaces gives a dominating family of signed cycle representatives after a finite extension of the function field of the pencil. Trace and shrink to obtain a relative rational cycle $Z$ over $T$.

On the pencil incidence over $T$, the difference between $b$ and $[Z]$ vanishes fiberwise. The Leray spectral sequence injects degree-four cohomology into $H^0(T,R^4)$: the potential $H^1(T,R^3)$ obstruction is zero, and the affine curve has cohomological dimension one. Thus the difference vanishes on the open incidence.

After compactifying, this difference is a rational Hodge class supported on a proper subset of a smooth fivefold, hence algebraic by the divisor argument above. Push down the pencil incidence, which is birational over $\widetilde W$. This proves algebraicity of $b$, hence of the marking.

This establishes the stated equivalence, not just a one-way obstruction.

## 4. All-degree ramification criterion

Here is a useful independent support principle.

**Lemma.** On a smooth projective fivefold $Y$, a rational Hodge class $b\in H^4(Y)$ restricting to zero on the support of an effective big divisor $R$ is algebraic.

Resolve a sufficiently divisible linear system of $R$. Its moving part defines a generically finite morphism $f:Y'\to Z$, and the original section defines a hyperplane $A$ of $Z$ with $f^{-1}A$ supported over $R$. The lifted class lies in the image of compactly supported cohomology of $Y'\setminus f^{-1}A$.

In the decomposition of $Rf_*\mathbf Q[5]$, every full-support summand is perverse in degree zero, since $f$ is generically finite. Its compactly supported hypercohomology in degree $-1$ over the affine complement $Z\setminus A$ vanishes by Artin vanishing. Thus only proper-support summands contribute. The lifted class is supported on a proper subset, proving the lemma. See [BBD, §§4.1.1 and 6.2.5](https://archive.numdam.org/item/AST_1982__100__1_0.pdf).

Apply this when $E$ has ordinary isolated singular points of multiplicities $m_i$. Blow up their centers in $\mathbf P^5$. The transformed branch is its strict transform plus the odd-multiplicity exceptional divisors. The normalized double cover has only finite-quotient singularities along normal crossings, so its rational intersection cohomology equals ordinary cohomology. An anti-invariant Hodge lift can be taken there, and restricts to zero on the ramification locus, fixed pointwise.

The divisor
$$
dH-\sum_{m_i\ {\rm even}}m_iE_i
$$
is supported on this branch downstairs: it is the strict transform plus the odd exceptional divisors with their original multiplicities. It is big provided
$$
\boxed{\sum_{m_i\ {\rm even}}m_i^5<d^5.}
$$
Indeed degree-$Nd$ polynomials have asymptotic dimension $N^5d^5/5!$, and imposing multiplicity $Nm_i$ at each indicated point costs at most $N^5\sum m_i^5/5!+O(N^4)$. Pull back to a smooth resolution and apply the lemma.

In particular, **a nodal branch with fewer than $e^5$ nodes suffices in every degree.**

## 5. Another all-degree nodal criterion

Suppose $E$ is nodal and there is a nonzero degree-$e$ polynomial $A$ through all its nodes. No numerical node bound is needed.

Blow up the nodes of $W$, obtaining a smooth fivefold $Y$. The strict transforms of $w=0$ and $A=0$, subtracting one exceptional multiplicity, give a pencil. Its central member $R$ is the smooth resolved branch, fixed pointwise by the involution. Thus $b|_R=0$.

Also $H^3(R)=0$: the singular branch has $H^3(E)=0$ by affine-complement weak Lefschetz, and the exceptional fibers of its resolution are smooth three-dimensional quadrics, also with zero $H^3$. The resolution exact sequence gives the assertion.

The pencil is smooth over a neighborhood of that central parameter. The restriction of $b$ therefore vanishes over the whole smooth pencil open, and $R^3=0$ there. The same affine-curve Leray argument as in §3 supports $b$ on a proper subset. Hence the marking is algebraic.

This criterion covers some configurations beyond the strict numerical bound.

## 6. Why excluding literal cones is insufficient in higher degrees

The cone obstruction has noncone analogues. Start with a smooth double fourfold of branch degree $2a$, choose five general forms $A_0,\ldots,A_4$ of degree $k$ in six coordinates, and set
$$
E=B_{2a}(A_0,\ldots,A_4).
$$
For $k>1$ this is not a cone. It has $k^5$ ordinary isolated singularities of multiplicity $2a$ at the transverse base points of the five forms and is smooth elsewhere by generic smoothness. For general $q$ of degree $ak$, the graph is smooth and the map
$$
X_q\longrightarrow D,\qquad x\longmapsto[A_0(x):\cdots:A_4(x):q(x)]
$$
is finite of degree $ak^5$, by its ample hyperplane pullback. Pullback and trace again embed the entire Hodge-algebraicity problem of $D$.

Here the numerical criterion is exactly on the boundary:
$$
k^5(2a)^5=(2ak)^5.
$$

So the unpaired-square construction genuinely encounters the smooth double-fourfold problem. Global invariant cycles and Picard–Lefschetz establish the reduction; they do not alone establish algebraicity of the residual defect beyond the cases above.

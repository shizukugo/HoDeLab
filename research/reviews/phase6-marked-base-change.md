# M121 · Ramification and nontrivial monodromy

CrossProof on the cost after a base change.

**A genuine obstruction: even the minimal double cover killing the marking can destroy bigness.** This occurs already for sextics over a pencil, with smooth original total space.

### Exact nodal criterion

Suppose every singular fiber has only ordinary nodes, of local smoothing orders $q_{ti}$. Then
$$
\sum_{t,i}q_{ti}=6(d-1)^5e.
$$
Indeed the six homogeneous partials are sections of $(d-1)H+\eta$; their common zero scheme has local length $q_{ti}$ by the Morse normal form and Euler identity.

Let $C'\to C$ be the degree-$r$ marking-orbit cover. Local monodromy is a product of commuting nodal reflections, so all ramification indices are $1,2$. Write $b_t$ for the number of double ramification points over $t$, $n_t$ for the number of odd $q_{ti}$, and $A=\sum\lfloor q_{ti}/2\rfloor$. The pulled-back total singularity at ramification index $a$ is $A_{aq_{ti}-1}$. Thus the **exact** point-blowup criterion is
$$
\boxed{64\left(A+\frac1r\sum_t b_t n_t\right)<6d^5e.}
$$
One can replace the weighted sum by the upper bound
$$
\max_{b_t>0} n_t\left(\frac{2g(C')-2}{r}-(2g(C)-2)\right)
$$
using Riemann–Hurwitz. The initial leading coefficient is $6d^5e/5!$, independent of genus.

For $d\ge3$, there is no marking ramification if, for each puncture and each fixed odd $q$, its nodes of order $q$ impose independent conditions in degree $2d-6$. Indeed the difference of a continued marking and its reflection is a Hodge combination of odd-order vanishing classes. Pair against pole-two numerators: the first nonzero order gives $t^{q/2}$ times their weighted evaluations. Independence contradicts this; induct on $q$. In particular this holds for a single node per fiber. Covers unramified over singular fibers preserve bigness by finite pullback.

### Sharp counterexample

Put $d=2c$, choose six general degree-$c$ forms $A_i$ defining a finite map $a:\mathbf P^5\to\mathbf P^5$, and distinct $\lambda_i$. Take the pencil
$$
F_t=\sum_{i=0}^5(t-\lambda_i)A_i^2.
$$
The total space is smooth: the universal equation is submersive in the $A_i$ except at preimages of the six coordinate vertices, where the parameter derivative is nonzero. Generic smoothness gives the assertion. At each $\lambda_i$ the fiber has exactly $c^5$ ordinary nodes, by transverse intersection of $A_j=0$ for $j\ne i$ and generic smoothness elsewhere.

Pull back the difference of the two ruling classes of the smooth quadric $\sum(t-\lambda_i)y_i^2=0$. This is nonzero primitive by finite pullback, and has sign monodromy around each $\lambda_i$. Its minimal marking cover is the genus-two double cover branched at these six points.

The new total space has $6c^5$ nodes. Its point-blowup cost is exactly
$$
64\cdot6c^5=12(2c)^5.
$$
More importantly, the resolved normal is **not big**, not just numerically borderline. Its six sections $(t-\lambda_i)A_i^2$ vanish to order two at every node and generate after blowing up: on the exceptional quadric their leading forms are nonzero multiples of the six coordinate squares. Their only common zeros before blowing up were the nodes. Their sum is zero on the family, so the generated line bundle maps to $\mathbf P^4$, proving nonbigness.

### Complete-locus application

On a smooth projective compactification of a marked-locus parameter space with nodal generic boundary, take general complete-intersection curves avoiding codimension-two boundary strata. The boxed criterion, with contact and inertia counts weighted by boundary intersection numbers, suffices. Such curves sweep the interior. [Global invariant cycles](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.1-the-fixed-set-theorem.html#ii-4.1.1) and polarizable splitting give the Hodge lift; M120 gives an actual algebraic representative, whose refined restriction represents the marking. The counterexample shows that the inertia term cannot be discarded.

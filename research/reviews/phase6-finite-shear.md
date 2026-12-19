# M102-S · Audit and finiteness of exceptional axes

ContactTransfer, [shear classification](phase6-boundary-shear.md). Finiteness uses rationality of the entire pulled-back Hodge subspace, not rationality of an individual holomorphic top form.

**The shear classification passes. There is a genuine strengthening: the exceptional projective first coefficients form a finite set, not merely a set of dimension at most one.**

Fix $F$. For a shear $A(s,u,z)=D(u,z+P_m(s,u))$, put $R=\partial_sP_m$. The finite map $\rho:X\to D_0$ satisfies
$$
\rho^*\operatorname{Res}_{D_0}\frac{\Omega_{\rm wt}}{D}
=\pm\operatorname{Res}_{X}\frac{R\Omega}{F}.
$$
This follows from the Jacobian determinant of $(s,u)\mapsto(u,P_m(s,u))$ and compatibility with the Euler fields.

The weighted Calabi–Yau $D_0$ has $h^{2n,0}=1$. In the $r=1$ case the isolated scalar quotient is harmless: $m\mid2n$, and its local resolution by the zero section of $\mathcal O_{\mathbf P^{2n-1}}(-m)$ has discrepancy $2n/m-1\ge0$. The volume form extends; any other top form is a constant multiple by normality.

Consequently $[R]$ determines the unique holomorphic top line in a **rational Hodge subspace of the fixed $H^{2n}(X)$**. There are only countably many such rational subspaces. The residue identification $S_{m-1}\simeq H^{2n,0}(X)$ therefore gives only countably many $[R]$. But the possible $[R]$ form a constructible set, by projecting the finite polynomial identity $A_v=R A_z$ with $A(x,0)=F$. Hence there are finitely many.

For each $[R]$ there is at most one $[v]$: two independent polars divisible by $R$ contradict the height-$N$ Jacobian regular sequence. Thus $g=F_v/R$ gives finitely many projective first coefficients. Indeed the entire extension is unique up to rescaling $z$, by $(j+1)Ra_{j+1}=\partial_v a_j$.

**Improved criterion:** any positive-dimensional projective family of successful first coefficients contains a noncovered spread. Replace $g-\sum c_j\ge3$ by **$g-\sum c_j\ge2$**, likewise for optimized image ranks.

Other audit points:

- The classification needs only nonconstancy in $z$. If $a_1=0$, shear is automatically impossible since $F_v=Ra_1$; use a general translated graph for the nonzero first variation. In the shear case $a_1\ne0$ is forced.
- The collision argument, polynomial divisibility for $r=1$, and converse covering by lines on the degree-$m$ hypersurfaces in $\mathbf P^{m+1}$ are valid.
- The quotient-point removal preserves middle rational cohomology on both sides. The finite-map pullback, converse persistence, and algebraicity equivalence are valid.
- In particular all $r\ge2$ cases are noncovered, as are all $a_1=0$ cases regardless of $r$. The exceptional congruences require $m\mid 2n$ or $m\mid(2n+1)$; these are necessary, not sufficient.

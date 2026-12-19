# M102-S · Boundary of the noncoverage argument

JetCrossRef, reconstructing [the weighted exit §5](../reports/VI_WEIGHTED_EXIT.md). The shear classification, its Hodge reduction and the bound on exceptional first polars are further claims beyond the audited octic theorem.

**Verdict: §5 is correct, including the octic case.** There is a sharper boundary theorem: the Fermat spread is covered by lines **if and only if the weighted equation becomes independent of one ordinary coordinate after a polynomial shear of the weighted coordinate**. This classifies the leading-degree-one exception and gives an exact reduction of that exception to Hodge classes on weighted Calabi–Yau hypersurfaces.

### 1. Exact boundary classification

Put $N=2n+2,\ m=d-N+1\ge2$, and write
$$
A(x,z)=\sum_{j=0}^k a_j(x)z^j,\quad a_0=F,\quad
\deg a_j=d-jm,\quad r=d-km.
$$
Assume $F$ smooth and $A$ nonconstant in $z$. Set
$$
Y=V\left(A\left(x,\sum_{i=1}^{m}w_i^m\right)\right)\subset\mathbf P^d.
$$

Then $Y$ is covered by lines if and only if, after a linear coordinate change $x=(s,u)$, there are a homogeneous polynomial $P_m(s,u)$ and a weighted polynomial $D$ such that
$$
\boxed{A(s,u,z)=D(u,z+P_m(s,u)).}
$$
Equivalently, there is a nonzero constant direction $v$ and $R\in S_{m-1}$ with
$$
\partial_v A=R\,\partial_z A.
$$
Necessarily $r\le1$ and $P_m(1,0)\ne0$.

**Proof of necessity.** Both $Y$ and $B=V(A)$ are integral by specialization at zero auxiliary coordinates. The singular locus of $B$ is finite because it misses the smooth ample section $z=0$. Away from $x=0$, a singular point of $Y$ maps to a singularity of $B$: the Fermat derivative is nonzero unless $w=0$, where the original section is smooth.

A general line in a covering component must meet $\operatorname{Sing}Y$. Indeed a line avoiding that locus would have generically generated normal bundle of degree $-1$, impossible by generic smoothness of the universal-line evaluation. Mark one singular point after an irreducible generically finite cover of the component.

If its $x$-coordinates vanish, the line projects to a constant $x$. Its Fermat value is constant as well since the weighted equation has finitely many roots over general $x$. This would cover the general affine Fermat fiber with lines, whereas its projective closure is smooth of degree $m$ in $\mathbf P^m$, again with negative line-normal degree. Thus the marked point projects to one fixed singularity of $B$, over a fixed $x_0$.

Take $x_0=[1:0]$ in coordinates $(s,u)$. Every general weighted root over a general $x$ is reached by this same covering incidence: its image dominates $B$, and $B\to\mathbf P^{N-1}$ is generically finite of degree $k$. The lines project isomorphically onto the unique line through $x_0,x$. Each root therefore extends to a degree-$m$ section along that line.

Work over the algebraic closure of the function field of the directions $u$, normalizing one $u$-coordinate to one. On the generic radial line the preceding assertion gives
$$
A(s,u,z)=a_k(s,u)\prod_{i=1}^k(z-z_i(s,u)),
\qquad \deg_s z_i\le m.
$$
This splitting over the algebraic closure of the direction field is justified by the finite polynomial-section equations: splitting after extending that field implies splitting over its algebraic closure.

First $a_k$ is independent of $s$. Otherwise a primitive factor involving $s$ divides $F$ by the displayed identity and Gauss’s lemma, impossible since $F$ is irreducible and $\deg a_k<d$. Consequently $\deg_s F\le km=d-r$. If $r\ge2$, $F$ is singular at $x_0$. This proves the manuscript’s stated noncoverage case.

For $r=0,1$ there is an additional rigidity. No two distinct $z_i,z_j$ can coincide at a finite $s$ on this generic radial line. Indeed differentiate the identity $A(s,u,z_i(s,u))=0$ with respect to $s$ and all direction coordinates. The algebraic coefficient functions admit these derivatives in characteristic zero. At a collision $A_z=0$, so every chart derivative of $A$ vanishes. This gives a singularity of $B$ over the generic direction, contradicting finiteness of $\operatorname{Sing}B$. Therefore each polynomial difference $z_i-z_j$ is constant in $s$.

It follows that all roots have the same $s$-derivative and
$$
A_s=\frac{\partial_s a_{k-1}}{k a_k}A_z .
$$
For $r=0$ the quotient is polynomial. For $r=1$, write $a_k=H(u)$ linear. Comparing the coefficient of $z^{k-2}$ gives
$$
kH\,\partial_s a_{k-2}=(k-1)a_{k-1}\partial_s a_{k-1}.
$$
Primality of $H$, together with $H_s=0$, gives $H\mid\partial_s a_{k-1}$ in either case. Thus $A_s=R A_z$ with polynomial $R$ of degree $m-1$. Integrate $R$ in $s$ to obtain the claimed shear. Smoothness of $F=D(u,P_m)$ forces $P_m(1,0)\ne0$, since otherwise the affine weighted origin and its derivatives vanish there.

**Converse.** Suppose the shear exists. Through a point of $Y$ with $u=u_0\ne0$, put $c=\sum w_i^m+P_m(s,u_0)$. Inside the linear space with coordinates $[S:T:W]$, mapped by $u=Tu_0$, consider
$$
\sum W_i^m+P_m(S,Tu_0)=cT^m.
$$
This is a degree-$m$ hypersurface in $\mathbf P^{m+1}$ contained in $Y$, since $D(Tu_0,cT^m)=0$. Every point of such a hypersurface lies on a line: the Taylor blocks give $m$ homogeneous equations on the direction space $\mathbf P^m$. Hence $Y$ is covered. Earlier leading-degree estimates cannot remove this obstruction.

### 2. Concrete counterexample with a genuine marking

Whenever $m\mid 2n$, put $k=1+2n/m$, so $r=1$. Take
$$
A(s,u,z)=u_1(z+s^m)^k+\sum_{i=1}^{N-1}u_i^d .
$$
Its original section
$$
F=u_1s^{d-1}+\sum u_i^d
$$
is smooth by the partial derivatives. Its first weighted coefficient $ku_1s^{m(k-1)}$ is nonzero. Every graph contains the fixed $n$-plane
$$
u_1=0,\qquad u_{2j}=\xi u_{2j+1}\quad(1\le j\le n),
\qquad \xi^d=-1 .
$$
The primitive projection of its class is nonzero: otherwise its integral self-intersection would be $1/d$. Thus this is a genuine persistently Hodge weighted graph with a covered spread, not merely an abstract singular equation. In fourfold dimension it includes $(d,m)=(7,2),(9,4)$.

### 3. Exact nature of the exceptional Hodge problem

For the shear case, put
$$
D_0=V(D)\subset\mathbf P(1^{N-1},m).
$$
Its degree is $d=N-1+m$, so it is weighted Calabi–Yau. It is quasismooth: a nonzero affine singularity with $u\ne0$ would lift to a singularity of $F$ by solving $P_m(s,u)=y$, possible since its leading $s^m$-coefficient is nonzero. At $u=0,y\ne0$ the variety is absent for $r=0$, while for $r=1$ the linear leading coefficient gives a nonzero derivative. In the latter case the only possible coarse singularity is the cyclic quotient point with local model $\mathbf C^{2n}/\mu_m$.

For any successful graph marking, the weighted hyperplane monodromy argument of M47 §2 makes it invariant on the smooth graph open of $B$. Global invariant cycles lift it to a resolution of $B$. Remove the cone vertex and, if present, the quotient point of $D_0$. Over $D_0^\circ=\{u\ne0\}$, the weighted cone is an ordinary line bundle. Hence the lift restricts to a class pulled back from $H^{2n}(D_0^\circ)$. The original graph projects by the finite degree-$m$ map
$$
\rho:X\longrightarrow D_0,\qquad [s:u]\longmapsto[u:P_m(s,u)].
$$
Removing the omitted point does not change degree-$2n$ cohomology on either side: the quotient link is a rational homology sphere. The resulting restriction isomorphisms respect Hodge structures. Therefore
$$
\alpha=\rho^*\beta
$$
for a rational Hodge class $\beta$ on $D_0$.

Conversely any such $\beta$ gives persistent graph markings by pullback. Algebraicity is equivalent in both directions, by degree-$m$ pushforward and pullback on the smooth open followed by closure. Every quasismooth $D_0$ of the indicated degrees is realized: choose $P_m=s^m+R(u)$ with general $R$, so the section $D(u,R(u))=0$ is smooth by Bertini and avoids the quotient point; the corresponding cyclic graph is smooth.

Thus the uncovered leading-degree-one case is not merely a defect of the focal estimate. The full unrestricted assertion there contains exactly this weighted Calabi–Yau Hodge problem.

### 4. Useful numerical strengthening

For a fixed smooth $F$, the projective set of possible exceptional first coefficients $g=A_z(x,0)$ has dimension **at most one**. The shear requires
$$
\partial_v F=Rg,\qquad \deg R=m-1>0.
$$
For each $v$, there are only finitely many possible degree-$(N-1)$ factors $g$ up to scaling.

The reducible-polar directions $v$ themselves have dimension at most one. Indeed the gradient map of $F$ is finite. On a Hessian-rank-$j$ stratum its projective differential has rank $j-1$, so that stratum has dimension at most $j-1$ by generic separability of the finite restriction. Consequently the incidence
$$
\{(x,v):\operatorname{Hess}F(x)v=0\}
$$
has dimension at most $N-2$. For a reducible polar the singular locus has dimension at least $N-3$, giving the asserted bound.

Therefore **a projective family of successful first coefficients of dimension at least two always contains a noncovered spread**, even for $r=0,1$. In the minimal-generator numerical criterion of §1 it suffices that
$$
g-\sum_j c_j\ge3
$$
or the corresponding image-rank inequality. An individual successful direction also suffices whenever $gS_{m-1}\cap J_{d-1}=0$.

### 5. Audit of the remaining M55 transfer

The repeated-axis substitution causes no independence problem. The other blocks can be fixed generally; the remaining one-axis section has isolated singularities since its zero graph is smooth, and its first block coefficient is nonzero of degree $N-1<d-1$. The IVHS and isolated-singularity monodromy argument applies. Alternatively, since M102 assumes the whole weighted graph family, M47’s single weighted hyperplane argument already gives invariance before pulling back to the Fermat spread.

The Grassmann incidence lift is sound: over the graph open every section misses the singular locus, and the extra Grassmann-bundle Chern generators restrict trivially on a fixed fiber. For the secant calculation the two factors removed have classes $h_2-D$ and $h_1-D$; the residual roots are exactly $ih_1+(d-i)h_2-(i+1)D$. The highest exceptional power pushes to $-d![\Gamma]$, and the ambient term vanishes by primitive pairing since $d-1-n=n+m$. The general graph meets the complement of the proper line union by the affine evaluation incidence. Passing to projective limits of **restricted** resultant sections, not ambient equations, is essential and sufficient. The compact-cycle argument then specializes support, and primitive nonzero square gives nonzero restriction and the complete-system singularity via NF1.

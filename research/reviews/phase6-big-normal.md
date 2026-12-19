# M120 · An isolated noncone obstruction and positivity of a normal bundle

JetCrossRef on the inherited class in general type. The conclusion about bigness refers to the normal line on the smooth strict transform; not to a positive self-intersection alone.

**There is a genuine septic obstruction, even with just one isolated singularity.** There is also a positive all-degree criterion covering many singularities.

### 1. A noncone septic carrying a Calabi–Yau fourfold

Let $T=V(G_7)\subset\mathbf P(1^5,2)$ be any quasismooth weighted septic fourfold, with $G(x,0)=0$ smooth. Choose $x_0$ so its hyperplane section on $G(x,0)=0$ is smooth. Set
$$
B:\quad G(x_0,\ldots,x_4,u^2+x_0v)=0\subset\mathbf P^6.
$$

This is a noncone with **exactly one singular point**, $p=[0:\cdots:0:1]$. Indeed, if $u\ne0$ or $x_0\ne0$, the two last derivatives force $G_z=0$, hence quasismoothness excludes singularities. At $u=x_0=0$, smoothness of the chosen hyperplane section excludes $x\ne0$. At $p$ the multiplicity is four, with tangent cone $x_0^3L(x)$, where $Lz^3$ is the highest-$z$ term of $G$. In particular $p$ cannot be a cone vertex.

On $x_0=1$, substitute $z=u^2+v$. This gives
$$
B\sim_{\mathrm{bir}} T\times\mathbf P^1.
$$
Consequently algebraicity of all rational degree-four Hodge classes on $B_{\rm reg}$ is **equivalent** to rational HC in degree four on a smooth projective model of $T$. Indeed passage between smooth projective models or a dense smooth open introduces only boundary-supported degree-four Hodge classes, algebraic by resolution and $(1,1)$. The product assertion follows by Künneth.

The analogous substitution $z=uv$ gives two isolated singularities and the same obstruction. In particular a universal M48-style coniveau-one conclusion is impossible already in degree seven: these models have $h^{4,0}=1$.

### 2. Positive criterion in arbitrary degree

Suppose an embedded resolution of $B_d$ uses only point blowups, including infinitely near points, with respective strict-transform multiplicities $m_i$. Then
$$
\boxed{\sum_i m_i^6<d^6\quad\Longrightarrow\quad
\operatorname{Hdg}^2(B_{\rm reg})\text{ is algebraic}.}
$$

More generally, it suffices that the strict transform $Y$ have **big normal bundle** in a smooth embedded resolution $M$ obtained by smooth blowups.

To prove this, choose an ample $A$ on $M$, $L=A|_Y$. A failure of HC supplies a nonzero rational Hodge class $x$ orthogonal to algebraic degree-four classes under $\int_Y Lxy$. It is primitive, so $\int_Y Lx^2>0$.

For every irreducible divisor $D\subset Y$, its restriction in $IH^4(D)$ is primitive: the dual of restriction sends Hodge vectors of $IH^2(D)$ to supported, hence algebraic, degree-four classes on $Y$. Polarizable splitting and intersection-cohomology Hodge–Riemann give $\int_D x^2\ge0$. Thus $x^2$ pairs strictly positively with every big divisor.

But $j_*x\in H^6(M)$ is primitive, since degree-four HC holds on $M$ by the blowup formula. Middle Hodge–Riemann in dimension six gives
$$
\int_Y c_1(N_{Y/M})x^2
=\int_M(j_*x)^2\le0,
$$
a contradiction for big normal bundle.

Finally the initial section count is $d^6k^5/5!+O(k^4)$; imposing order $km_i$ at each successive point costs at most $m_i^6k^5/5!+O(k^4)$ by Hilbert–Samuel. This proves the numerical criterion.

For septics it covers **up to 1,838 nodes**, or more generally $\sum_i\lceil k_i/2\rceil\le1838$ for $A_{k_i}$ singularities. The weighted septic obstruction lies exactly at the analogous weighted-volume equality: the single singularity has weighted initial degree 14 with weights $(1,2,2,2,2,4)$, giving $14^6/64=7^6$.

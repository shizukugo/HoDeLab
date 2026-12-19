# Submaximal minors with a one-dimensional first prolongation

DihedralReview’s symbolic proof with no finite-field rank assumptions. Height four by itself is insufficient. Linear specializations require their own argument; the symbolic power formula for a generic determinant is not a specialization theorem.

**Theorem.** For every $d\ge6$ and $N\ge6$, a general $d\times d$ matrix $B$ of linear forms satisfies
$$
\boxed{\{E\in S_d:\partial_\alpha E\in I_{d-1}(B)_{d-1}\ \forall\alpha\}
=\mathbf C\det B.}
$$
There are nevertheless explicit height-four exceptions in every such degree. The proof below uses one uniform six-variable specialization, with no numerical rank assumptions.

## 1. The specialization

Use four variables $x=(x_1,\ldots,x_4)$ and two more $u,v$. Choose general linear forms $l_i(x)$, any four independent, and distinct positive numbers $t_i$. Write
$$
p=\prod_i l_i,\qquad p_I=p/\prod_{i\in I}l_i,\qquad
T=\operatorname{diag}(t_i),\quad R=\mathbf1\mathbf1^t.
$$
Set
$$
B_0=\operatorname{diag}(l_i)+uR+vTRT^{-1},\qquad
g_B(C)=\operatorname{tr}(\operatorname{adj}(B)C)
$$
for constant matrices $C$. Thus the image of $g_B$ is exactly the submaximal-minor space.

Each $g_{B_0}(C)$ has degree at most one separately in $u,v$, by the two rank-one updates. Its constant term is $\sum c_{ii}p_i$. If the diagonal vanishes, its linear terms are
$$
-\sum_{i<j}\left[
(c_{ij}+c_{ji})u+
\left(\frac{t_j}{t_i}c_{ij}+\frac{t_i}{t_j}c_{ji}\right)v
\right]p_{ij}. \tag{1}
$$
The $p_i$, respectively $p_{ij}$, are linearly independent, by restriction to the corresponding single, respectively double, hyperplane intersections. Since the $t_i^2$ are distinct, **the constant and linear terms already determine $C$**.

Choose a graph $\mathcal G$ covering all $d$ vertices: a perfect matching for even $d$, a cycle for odd $d$. At every vertex the number of nonneighbors other than itself is strictly greater than $d/2$.

For each edge $ij$ choose linear forms $M_{ij},M_{ji}$ independent modulo $(l_i,l_j)$. Make all other entries of $M$ zero, including the diagonal. Our witness is
$$
B_\tau=B_0+\tau M(x).
$$

## 2. First-order obstruction to every extra solution

Suppose an extra solution exists over $\mathbf C(\tau)$. Subtract a multiple of the determinant to normalize
$$
E_\tau(x_*,0,0)=0
$$
at a fixed point with $p(x_*)\ne0$. Choose polynomial representatives of the solution and its constant coefficient matrices in
$$
\partial_\alpha E_\tau=g_{B_\tau}(C_{\alpha,\tau}),
$$
clearing denominators and dividing out their common power of $\tau$. By injectivity at $\tau=0$, the specialization $E_0$ is nonzero.

Write $E_\tau=E_0+\tau E_1+\cdots$, $e_j=E_j(x,0,0)$, and let $C_0,C_1$ denote the corresponding matrices of constant $x$-differential one-forms representing $d_xE_\tau$.

We use the following elementary observation. If the gradient of a homogeneous degree-$d$ form vanishes on the pair intersections $l_i=l_j=0$ for more than $d/2$ distinct $j$ at each $i$, then the form is a multiple of $p$. Indeed its restriction to $l_i=0$ is divisible by the squares of those distinct restricted linear factors, hence zero.

The gradient of $e_0$ belongs to the span of $p_i$, so the observation gives $e_0\in\mathbf Cp$. Normalization gives $e_0=0$, and therefore $C_0$ has zero diagonal.

Expanding to first order at $u=v=0$ gives
$$
d e_1=\sum_i(C_1)_{ii}p_i-
\sum_{ij\in\mathcal G}
\big((C_0)_{ij}M_{ji}+(C_0)_{ji}M_{ij}\big)p_{ij}. \tag{2}
$$
This vanishes at every nonedge pair intersection, so the same observation gives $e_1\in\mathbf Cp$. Restrict (2) to an edge intersection $l_i=l_j=0$. Only its own edge term survives on the right, while the left vanishes. Independence of the two chosen forms gives
$$
(C_0)_{ij}=(C_0)_{ji}=0
\quad\text{on every edge.}
$$

Now the coefficients of $u,v$ in $E_0$ are respectively $\sum a_i p_i,\sum b_i p_i$, by applying the constant-term formula to $\partial_u E_0,\partial_v E_0$. Comparing (1) with their $x$-differentials gives on every edge
$$
a_i\,dl_j+a_j\,dl_i=0,\qquad
b_i\,dl_j+b_j\,dl_i=0.
$$
The graph covers all vertices, so all $a_i,b_i=0$. Thus $d_xE_0$ has zero constant and linear terms in $u,v$; by (1), $C_0=0$. Consequently $E_0$ depends only on $u,v$. But every cofactor of $B_0$ vanishes at $x=0$, because there its rank is at most two. Hence both remaining derivatives of $E_0$ vanish as well, a contradiction.

This proves the desired one-dimensionality over $\mathbf C(\tau)$.

## 3. Generality and arbitrary $N$

Use the polynomial family of linear maps
$$
(E,(C_\alpha))\longmapsto
(\partial_\alpha E-g_B(C_\alpha))_\alpha .
$$
The witness has kernel dimension one, and cofactor independence holds there by specialization from $B_0$. Maximal rank is open. The determinant always supplies a kernel vector.

For $N>6$, use the same witness ignoring the extra variables. All derivatives of an admissible $E$ are then independent of those variables. Mixed-partial equality implies each extra-variable derivative is constant, hence zero by homogeneity. Thus the witness works unchanged.

The height-four condition holds on the general matrix open by the codimension-four determinantal locus. In fact the specialization can itself be chosen of height four, as follows.

## 4. A height-four exception

**The unperturbed $B_0$ is already an exception**, with independent cofactors. Write $t=(t_i)$. Then
$$
E^*=(u-v)\sum_i t_i p_i
$$
is independent of $\det B_0$ and satisfies the required gradient condition.

Indeed $g_{B_0}(t\mathbf1^t)=\sum_i t_i p_i$: this added rank-one matrix shares a row factor with one update and a column factor with the other. Also
$$
T B_0(u,v)^t T^{-1}=B_0(v,u).
$$
Antisymmetrizing $g_{B_0}(e_{ij})$ under this involution cancels its constant and $uv$ terms and gives a nonzero multiple of $(u-v)p_{ij}$ by (1). These forms contain every $x$-derivative of $E^*$.

To check height, a kernel vector $\xi$ satisfies
$$
l_i\xi_i+a+t_i b=0,\qquad
a=u\sum\xi_i,\quad b=v\sum t_i^{-1}\xi_i.
$$
If $z\ge2$ of the $l_i$ vanish, then $a=b=0$, and the kernel dimension is $z-h$, where $h$ is the number of nonzero parameters among $u,v$. For $x\ne0$, corank at least two therefore imposes codimension $z+2-h\ge4$. Exactly one zero permits corank at most one.

When no $l_i$ vanishes, corank two requires
$$
\sum_i t_i/l_i=\sum_i t_i^{-1}/l_i=0,\qquad
u=v=-1/\sum_i l_i^{-1}.
$$
The first two equations have codimension two on the coordinate torus in projective $l$-space, by coordinatewise inversion. A general projective three-plane meets that locus in dimension at most one. Passing to the affine cone and determining $u,v$ gives dimension at most two. Finally $x=0$ itself is a two-dimensional locus of corank at least two. Thus $\operatorname{ht}I_{d-1}(B_0)=4$.

So the singleton-line recovery is genuinely generic, not a consequence of height four alone.

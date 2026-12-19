# M53 · Bounded rational chains from the one-pair test

Work over \(\mathbf C\). Let
\[
g:\mathbf P^r\dashrightarrow\Sigma\subset\mathbf P^M
\]
be given by a tuple \(G=(G_0,\ldots,G_M)\) of homogeneous forms of degree \(q\), with \(2\le q\le r\), where \(\Sigma\) is the projective image closure of dimension \(\ell>0\). Suppose a linear combination \(E\) of the \(G_i\) vanishes at a defined point \(t\) and no line through \(t\) contained in \(V(E)\) satisfies the fixed \(r-q\) Plücker hyperplane conditions. This is the geometric one-pair hypothesis of [M15](vi-orbit.md); no smooth opposite evaluation is required.

**Theorem.** Any two points of \(\Sigma\) can be joined in \(\Sigma\) by a chain of integral rational curves, each of degree at most \(\min(q,\ell)\). In particular every point lies on such a curve. The bound in terms of \(\ell\) alone is sharp. This is a statement in the projective space of equations, including its singular-member boundary, not in the moduli space of smooth members.

## 1. Multiplicity strata

Put
\[
Z_k=\{b:\min_i\operatorname{ord}_bG_i\ge k\},\qquad Z=Z_1.
\]
For \(1\le k\le q\),
\[
\dim Z_k\le r-k-1,
\]
with a negative bound meaning emptiness.

Indeed, for \(b\in Z_k\) the binary form \(E(\lambda t+\mu b)\) already vanishes at \(t\) and to order at least \(k\) at \(b\). Identical vanishing requires only the remaining \(q-k\) positive-degree homogeneous equations in \(b\). The Plücker cuts contribute \(r-q\) linear equations in \(b\). If \(\dim Z_k\ge r-k\), projective dimension gives a common zero. Since \(t\notin Z\), this determines a forbidden line. In particular \(Z\) has codimension at least two.

## 2. The degree budget over a basepoint

Write \(\Gamma\subset\mathbf P^r\times\Sigma\) for the graph closure and \(\Gamma_b\) for its fiber over \(b\). Suppose \(b\in Z\) has order \(k\). For any \(F\in\Gamma_b\) and general affine direction \(v\) at \(b\), there is a rational chain in \(\Gamma_b\) from \(F\) to the projective leading value \([G_{b,k}(v)]\), of total degree at most \(k\). Here \(G_{b,k}\) is the tuple of degree-\(k\) initial forms, allowing zero entries.

Choose a smooth pointed algebraic curve \((C,p)\) mapping by \(c\) to the parameter chart, with \(c(p)=b\), generically outside \(Z\), and with \(g(c(u))\) tending to \(F\). Take a curve in the graph closure through \((b,F)\) meeting its dense defined open and normalize. Consider the surface near \(o=(p,0)\) in \(C\times\mathbf A^1\) and the map
\[
\phi(u,s)=c(u)+sv.
\]
For general \(v\), the pulled-back ideal \(I=(G_i\circ\phi)\) has isolated zero at \(o\). Indeed for \(s\ne0\) the incidence \(c(u)+sv\in Z\) in \((u,s,v)\) has dimension at most \(1+1+r-2=r\), so its general fiber over \(v\) has dimension at most zero. Along \(s=0\) use the choice of \(c\). Shrink around \(o\). On \(T=\{u=p\}\) the order of \(I\) is exactly \(k\) by generality of \(v\).

Principalize \(I\) by point blowups over \(o\),
\[
\pi:\widetilde S\to S,\qquad I\mathcal O_{\widetilde S}=\mathcal O_{\widetilde S}(-D).
\]
The precise input is [Stacks Project, Lemma 54.4.1, Tag 0AHH](https://stacks.math.columbia.edu/tag/0AHH): a quasi-coherent ideal supported on finitely many closed points regular of dimension two becomes invertible after successive blowups in closed points above them. These hypotheses hold here, independently of the depth of infinitely near basepoints.

The induced morphism \(f:\widetilde S\to\Sigma\) has \(f^*\mathcal O_\Sigma(1)=\mathcal O_{\widetilde S}(-D)\), using the affine trivialization of the original degree-\(q\) bundle. The exceptional tree maps into \(\Gamma_b\) by closedness of the graph. Write
\[
\pi^*T=\widetilde T+\sum_i n_iE_i,\qquad n_i\ge1.
\]
Since \(D\) is exceptional, \(D\cdot\pi^*T=0\); restriction to the strict transform of the smooth curve \(T\) gives \(D\cdot\widetilde T=k\). Therefore
\[
\sum_i n_i\deg(f^*\mathcal O_\Sigma(1)|_{E_i})=k.
\]
The summands are nonnegative. Each nonconstant image of an exceptional component is rational and has degree at most its pullback degree. The strict transforms of \(s=0\) and \(T\) meet the connected exceptional tree at points mapping respectively to \(F\) and \([G_{b,k}(v)]\). Following the tree between these points and omitting contracted components proves the claim.

Choosing a common general \(v\) for two input arcs shows that **any two points of \(\Gamma_b\)** are joined by curves of individual degree at most \(k\). If \(b\notin Z\), its graph fiber is a singleton.

## 3. A closed-relation lemma on projective space

Let \(R\subset\mathbf P^N\times\mathbf P^N\) be a closed symmetric reflexive relation whose fibers all have positive dimension. Then its \(2^{N-1}\)-fold composition is the full product.

Write \(R_j\) for its \(j\)-fold composition, closed by properness, and \(s_j\) for its general fiber dimension. We prove \(s_{2j}>s_j\) whenever \(s_j<N\).

Suppose instead \(s_{2j}=s_j=s<N\). Choose an irreducible component \(C\subset R_j\) dominating the first factor with dimension \(N+s\). It dominates the second as well: otherwise its second image has dimension \(m<N\), and at a general \((x,y)\in C\) the reverse fiber has dimension \(N+s-m>s\) and lies in \(R_{2j}(x)\), a contradiction.

For a general linear \(\Lambda\subset\mathbf P^N\) of codimension \(s+1\), the closed set \(R_j(\Lambda)\) has dimension at least \(N-1\). Indeed the incidence of triples \((x,y,\Lambda)\) with \((x,y)\in C\) and \(y\in\Lambda\) is an irreducible Grassmann bundle over \(C\), dominates the Grassmannian, and has dimension \(N-1\) plus the Grassmannian dimension. Its map forgetting \(y\) is generically finite: through a general point \(y\) of a general \(s\)-dimensional fiber \(C_x\), a general codimension-\((s+1)\) linear subspace meets that fiber in a finite set.

For general \(x\), choose such a \(\Lambda\) also disjoint from \(R_{2j}(x)\), possible by its dimension \(s\). But \(R_j(x)\), of positive dimension \(s\), must meet \(R_j(\Lambda)\) by projective dimension. Symmetry then gives a point of \(R_{2j}(x)\cap\Lambda\), a contradiction.

The dimensions thus grow strictly under doubling until they reach \(N\). Since \(s_1\ge1\), the asserted bound follows. A closed relation whose general fiber is the whole projective space is the full product.

## 4. Apply the relation to the graph

If \(q\le\ell\), choose any two target points with graph preimages \(b,b'\), and a general defined parameter \(c\). At a basepoint \(b\) of order \(k\), use §2 with direction toward \(c\). The restriction to the line \(bc\), after cancellation, connects its leading value to \(g(c)\) by a rational curve of degree at most \(q-k\), or is constant. At a defined \(b\) use the line directly. Do the same for \(b'\). This gives the desired bound \(q\).

Suppose \(q>\ell\). Then \(r\ge\ell+1\). Choose a general linear space \(L=\mathbf P^{\ell+1}\subset\mathbf P^r\) disjoint from \(Z_{\ell+1}\), possible by §1. Retain the **intersection of the full graph** with \(L\times\Sigma\); replacing it by the graph of the restricted map could lose boundary values.

For every \(F\in\Sigma\) the fiber of \(\Gamma\to\Sigma\), viewed inside \(\mathbf P^r\), has dimension at least \(r-\ell\). Thus its intersection with \(L\) has dimension at least one. On \(L\) impose the closed symmetric reflexive relation
\[
b\sim b'\quad\Longleftrightarrow\quad
\exists F\in\Sigma:\ (b,F),(b',F)\in\Gamma .
\]
Every fiber of this relation has positive dimension by the preceding observation. Section 3 joins any two parameters of \(L\) by a finite sequence of such moves.

Choose preimages in \(L\) for the two desired target points. Consecutive parameters in the sequence share a target value. At each intermediate parameter join the incoming and outgoing target values inside its graph fiber by §2. All basepoint orders on \(L\) are at most \(\ell\). This proves the theorem.

For sharpness in \(\ell\ge2\), take \(r=q=\ell\) and the degree-\(\ell\) Veronese embedding. The linear combination
\[
E=t_0^{\ell-1}t_1+t_0^{\ell-2}t_2^2+\cdots+t_\ell^\ell
\]
has no contained line through \([1:0:\cdots:0]\) by its directional equations. Every integral curve in the image has degree divisible by \(\ell\), attained by images of lines.

## 5. Why this does not bound variation in moduli

A nonconstant **morphism on all of** \(\Sigma\) must be nonconstant on some bounded curve of the theorem. The moduli map on the smooth-member open need not extend across the chain intersections. The following examples satisfy the actual one-pair condition and even have a fixed nonzero primitive Hodge marking.

### Arbitrarily large degree required to vary moduli

Take \(r=q\ge4\), \(\xi^6=-1\), and put
\[
A=x_0^6+x_1^6,\qquad B_0=\sum_{i=2}^5x_i^6,\qquad
B_i=(x_2-\xi x_3)x_4^i x_5^{5-i}\quad(1\le i\le3).
\]
Set
\[
H=-t_0^q+\sum_{i=1}^q t_0^{q-i}t_i^i,
\quad
G=HA+t_0^qB_0+t_0^{q-1}t_1B_1+t_0t_1^{q-1}B_2+t_1^qB_3.
\]
The marked parameter \(e_0\) gives the smooth signed Fermat equation. At \(x=[1:0:1:0:0:0]\) the evaluation is the displayed directional polynomial of §4 with \(\ell\) replaced by \(q\), so M15 applies. Every evaluation is singular at \(e_2\) when it is a hypersurface. Every member contains the plane
\[
x_0=\xi x_1,\quad x_2=\xi x_3,\quad x_4=\xi x_5.
\]
Its class minus \(h^2/6\) is flat, primitive and nonzero: the square of the integral plane class cannot equal \(1/6\).

The equation image is the projective cone with vertex \([A]\) over the degree-\(q\) rational curve with coordinates \([u^q:u^{q-1}v:uv^{q-1}:v^q]\) in the independent \(B_i\). Indeed \(t_q\) varies the coefficient \(H\) freely. Thus \(\ell=2\). Projection from the vertex cannot increase the degree of a curve, so every curve of degree \(<q\) is contained in one ruling line. All smooth members of a ruling are projectively equivalent by rescaling the first two coordinates. Different rulings meet only at the singular vertex.

Nevertheless moduli varies: the \(t_1\) derivative at \(e_0\) is \(A+B_1\), nonzero modulo the degree-six Jacobian ideal of the signed Fermat equation. The low-degree chains cannot connect different moduli through smooth meetings, even allowing arbitrary projective coordinate changes between smooth members. In particular **no bound depending only on \(\ell\)** forces a moduli-varying curve.

### The failure persists without any line in the equation image

For a genuinely nonlinear example take \(r=q=4\), \(s=(t_0,t_1,t_2)\), \(a=t_0^2+t_0t_3+t_4^2\), and
\[
G=a^2 A+aT(s)+R(s).
\]
Here \(T\) is quadratic in \(s\) with coefficients of bidegree \((3,3)\) in the two coordinate blocks, and \(R\) is quartic in \(s\) with coefficients sextic in the last block. Retain the preceding plane and evaluation point \(x\).

Choose the \(t_0^2\) coefficient of \(T\) equal to
\[
T_0=-2x_0^3(x_2-\xi x_3)x_2^2,
\]
and the \(t_0t_1\) coefficient equal to \(x_1^3(x_2-\xi x_3)x_4x_5\). Complete with independent coefficients of the form \(x_1^3(x_2-\xi x_3)\) times distinct quadrics in the last block. Take the \(t_0^4\) coefficient of \(R\) equal to \(B_0\); complete to fifteen independent sextics vanishing on the indicated line in the last block, with evaluations prescribed by
\[
R(s,x)=t_0^4+t_0^3t_1+t_0t_2^3.
\]
This is possible since the sextics vanishing on that line have dimension \(84-7=77\), and \(B_0(x)=1\).

At \(e_0\) the equation \(A+T_0+B_0\) is smooth. Its three unmixed partials force \(x_1=x_4=x_5=0\) at a singular point. Neither \(x_0\) nor \(x_2\) can vanish there. Normalize \(x_2=1\) and set \(w=\xi x_3\). The other three partials require
\[
x_0^3=1-w,\qquad w(5-2w)=0,\qquad 3w^5=1-w,
\]
which are incompatible.

The evaluation at \(x\) is
\[
(t_0t_3+t_4^2)^2+t_0^3t_1+t_0t_2^3.
\]
Its directional equations at \(e_0\) force successively \(v_1=v_3=v_2=v_4=0\). Again M15 applies with the fixed plane marking. The \(t_1\) derivative has the prescribed mixed coefficient and is not in the Jacobian ideal: no linear multiple of a central partial contributes \(x_1^3x_2x_4x_5\). Hence moduli varies.

The projective image is the image of \(\mathbf P(1,1,1,2)\) with coordinates \((s,a)\) by the displayed formula; \(a\) varies freely with \(t_4\). Independent coefficients and disjoint block bidegrees identify the projection to the \(R\)-coordinates with the quartic Veronese of \(\mathbf P^2\), undefined only at \([A]\). The image dimension is three. Every curve of degree at most three therefore projects to a point and lies on the corresponding conic
\[
[u:v]\longmapsto [u^2 A+uvT(s)+v^2R(s)].
\]
These conics are nondegenerate by independence of the three block bidegrees. In particular the image contains **no projective line**. All smooth members of a fixed conic are projectively equivalent by rescaling the first block, and distinct conics meet only at the singular vertex.

Thus bounded rational chain-connectivity is a genuine constraint on the projective equation image. Neither a pencil nor bounded nonconstant variation in smooth moduli follows. For the rank-one situation of [M34](vi-large.md), its independent argument \(\ell\le45\) consequently gives the degree-45 bound in equation space, not by itself a contradiction to existence of the one-pair family.

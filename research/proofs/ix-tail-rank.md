# IX.120 · A local rank obstruction for arbitrary hyperelliptic tails of trigonal systems

## 1. The bound

The following extends the entire-block argument of [IX.118a](../reviews/ix-five-slopes-ref.md). It is a statement about a local variation of curves, not a conjecture on all trigonal families. In particular it uses no arithmetic hypothesis on the endomorphisms.

Let $n\ge5$, $h=\lfloor(n-1)/2\rfloor$, $m=\lfloor n/2\rfloor$. Consider the compact smooth models over a small punctured disk of
\[
          2t r^3-b_t(u) r-d_t(u)=0,
          \quad\deg b_t\le n,\qquad \deg d_t\le\lfloor 3n/2\rfloor ,
\]
where coefficients are holomorphic through zero, $b=b_0$ has degree $n$ and distinct roots $u_i$, and $d=d_0$ does not vanish at any of them. Write $\eta=du/(b_t-6tr^2)$ and let $A$ be a real polarized flat Hodge summand in first cohomology with only eigenvalue one for the original inertia, containing $\eta$ in its holomorphic subbundle. For **even** $n$ impose one additional hypothesis: the integral of $d\,du/v^5$ on $v^2=b$ along a path between the two points at infinity avoiding the finite poles is zero. Under the other hypotheses this differential will be exact, so the choice of path does not matter. For odd $n$ there is no additional hypothesis. Put $g_A=\frac12\operatorname{rank}_{\mathbf R} A$.

* The genus is $n-1+h$. The graph (the $n$ necks subject to one relation) has rank $n-1$. Necessarily
\[
                       d=2L'b-3Lb',\qquad \deg L\le m+1.                \tag{1}
\]
* Over arbitrary complex slopes, $g_A\le n-1-(h-2)$. If the slopes lie on a real affine line in $\mathbf C$, then $g_A\le n-h-1$ for $\deg L<m$, and $g_A\le n-h$ for $\deg L\le m$. In particular $g_A=n-2$ is impossible for arbitrary slopes as soon as $h\ge4$, and for real-line slopes with $\deg d\le n-1+m$ as soon as $h\ge3$.
* At **every** $n\ge5$ the case $g_A=n-2$ is impossible if the graph periods of $\eta$ span a fixed complex line defined over $\mathbf R$ in the graph period space and $\operatorname{pr}_A(u\eta)=c\eta$ for some constant $c$. Here a real line is understood up to complex scaling, not a statement that the periods themselves are real. For this conclusion one only needs the limiting vector to be projectively real, and the indicated projection at the level of limiting graph values.

## 2. Local geometry and the tangent test

The discriminant in $r$ is proportional to $4b_t^3-54t d_t^2$. It has $3n$ simple zeros for small $t\ne0$: near each $u_i$ a cubic zero splits into three by scaling $u-u_i$ by $t^{1/3}$, and the leading coefficient stays nonzero. For even $n$ at infinity use $z=1/u$, $R=z^m r$; the three roots at $z=0$ are distinct for small $t\ne0$, one bounded and two of size $|t|^{-1/2}$. For odd $n$ use $z=1/\sqrt u$, $R=z^n r$; the two nonzero limiting roots are exchanged by $z\mapsto-z$ and the zero root descends unramified. The small sheet there has $r=O(u^m)$ and the other two grow like $u^{n/2}$. Thus the extra ramification count is zero or one respectively. The connectedness and graph calculation follow by putting $t=s^2$: one small sheet and a connected double sheet limiting to $v^2=b$ meet at each of the $n$ distinct roots, in the normalization charts
\[
                  q=1/r,\quad v_1=s/q,\quad b_{s^2}+q d_{s^2}=2v_1^2.
\]
Here $s=qv_1$ and the last equation solves for $u$. The compact parts away from these necks, including the ends, follow from the same root charts at infinity, using $sr$ for the large roots. In particular there is one connected nearby curve. Riemann–Hurwitz gives the asserted genus, all accounted for by the $h$ handles and the $n-1$ graph cycles. Original inertia has eigenvalue minus one on the handle quotient and square with logarithm of rank $n-1$ on the graph part, by the $n$ simultaneous twists. The graph value pairing is the usual dot product on sum-zero tuples, up to a common factor, as in IX.118a §2.

The forms
\[
                P(u)\eta+r Q(u)\eta,\qquad
                \deg P\le n-2,\qquad \deg Q\le h-1
\]
give all holomorphic forms. Indeed the residue is regular on the affine curve by smoothness, and the infinity charts give the bounds: on unramified ends $\eta$ vanishes to order $n-2$, and on the ramified end it vanishes to order $2n-3$ in $1/\sqrt u$. Independence follows from the degree-three function field and the count equals the genus.

Identify graph values with polynomials $P$ of degree $\le n-2$ by the interpolation isomorphism $P\mapsto(a_i P(u_i))$ for $a_i=1/b'(u_i)$, omitting a common factor $2\pi i$. Since $A$ has no minus eigenvalue it is entirely in the unipotent block, and the graph loops projected to $A$ are Lagrangian of dimension $g_A$: the full logarithm there has image equal to kernel and this property passes to flat summands. Thus by the bilinear relations the fixed subspace of possible periods of selected holomorphic forms on those loops corresponds to a fixed polynomial space $\mathcal P$ of dimension $g_A$, containing 1 by the limit of $\eta$.

For $P\in\mathcal P$ normalize the form by its fixed graph values. As in IX.118a §3 it is
\[
                   (P_s+s^2 r Q_s)\eta,\quad P_s=P+O(s^2),\quad Q_s=Q+O(s^2).
\]
Indeed use $n-1$ independent small loops and $h$ large-sheet differences over punctured paths with invertible period matrix for $u^jdu/v$, $0\le j<h$. In the basis with the $r$ terms multiplied by $s$, the limit is block diagonal and invertible, by interpolation and the genus-$h$ period test. The selected periods on exchanged differences are zero, since the difference cycles are negated under one turn. The unique solution for the coefficients has the prescribed parity by $s\mapsto-s$ and exchange of sheets. This proof allows the holomorphic $Q$ term.

The two large sheets give the leading differences $(3\sqrt2/2)s d\,du/v^5$ for $\eta$ and $-du/(\sqrt2 s v)$ for $r\eta$. This follows by substituting $r=\pm v/(\sqrt2s)+d/(2b)+O(s)$; variations of $b_t,d_t$ start in order $s^2$. All punctured periods of the difference for $\eta$ vanish, so $d\,du/v^5$ is exact. Its odd primitive has denominator $v^3$ and polynomial numerator of degree $\le\lfloor3n/2\rfloor$ by regularity at infinity. The multiplier on a monomial of degree $j$ in (1) is $2j-3n$, in degree $j+n-1$ times the leading coefficient of $b$.

For odd $n$ this proves $\deg L\le m+1$, not necessarily $m$. For even $n$ the top coefficient at $j=3n/2$ is resonant: the odd primitive may have nonzero opposite values at the two points over infinity. Under the indicated zero end-difference hypothesis both values vanish, so that term is absent and again $\deg L\le m+1$. In either case the stronger bound $\deg L\le m$ holds if $\deg d\le n-1+m$. The bound $L(u_i)\ne0$ follows from (1).

For all $P\in\mathcal P$ comparison of the first odd term as in IX.118a §4 requires
\[
                  (P'L/v^3+Q/(6v))du\quad\text{exact}.
\]
Its finite poles have order at most two, and it is regular at infinity: $\deg(P'L)\le n+m-2$, which gives the bound even at the unramified ends. The odd primitive is $R/v$ with $\deg R\le m$. Comparison at the roots gives $R(u_i)=-2a_i P'(u_i)L(u_i)$. Thus the following entire matrix annihilates $\mathcal P$:
\[
            \sum_{i=1}^n a_i^2 u_i^j L(u_i) P'(u_i)=0,
                         \qquad 0\le j<h.                              \tag{2}
\]
This uses $m+h-1=n-2$ and the elementary interpolation identity $\sum_i a_i f(u_i)=0$ through degree $n-2$.

## 3. Rank and the final two moments

On the ambient space $P'$ ranges through all polynomials of degree $\le n-3$. A relation between the rows of (2) with coefficient polynomial $Q_0$ of degree at most $h-1$ forces $(a_i^2 Q_0(u_i)L(u_i))_i$ into the two-dimensional annihilator of this evaluation space. The map from $Q_0$ to that vector is injective since all weights are nonzero. Thus (2) has rank at least $h-2$ without positivity. When the roots are collinear, normalize by a complex affine transformation to make them real with $b$ monic (rescale the equation, or just clear the common scalar in the weights). A relation with $\deg(Q_0 L)\le n-3$ is then impossible for nonzero $Q_0$, by pairing with the coefficientwise conjugate of $Q_0 L$ and using $a_i^2>0$. This gives rank at least $h$, $h-1$, $h-2$ according as $\deg L\le m-1$, $m$, $m+1$.

Finally assume the codimension-one graph case with the extra conditions of §1. The orthogonal complementary line for the graph pairing is real. It contains the nonzero vector $((u_i-c)a_i)_i$ and $a$ is projectively real. Thus after translation by $c$ and one common scaling the $u_i$ are real and the complementary vector is proportional to $(u_i a_i)$. Write $[f]=\sum a_i^2 f(u_i)$ after making $b$ monic. The selected space is exactly $[uP]=0$. Hence the first two rows of (2) are multiples $\lambda,\nu$ of the same functional on the whole space. Put $\mu_j=[u^j]$. Evaluation at $u,u^2,u^3$ gives
\[
  [L]=\lambda\mu_2,\quad [uL]=\tfrac12\lambda\mu_3=\nu\mu_2,
             \quad [u^2L]=\tfrac13\lambda\mu_4=\tfrac12\nu\mu_3.
\]
If $\lambda=0$ then $\nu=0$ since $\mu_2>0$. In that case $L$ is orthogonal to **all** polynomials through degree $n-2$ by the two rows together, impossible since $m+1\le n-2$ and one can pair with $\overline L$. Otherwise $4\mu_2\mu_4=3\mu_3^2$, contradicting Cauchy–Schwarz. This last argument works even at the top allowed degree of $d$.

In particular with $n=5$ the proof in IX.118a needs no normality assumption and no search in the arithmetic graph candidates of [IX.119](ix-edge-line.md). The higher-degree formulation is a local test on the specified trigonal degenerations, not a classification of other base profiles. For even $n$ we do **not** deduce the additional end-difference condition from absolute periods alone.

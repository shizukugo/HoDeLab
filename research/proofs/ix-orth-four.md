# IX.44d · The four-point shape 03, 03, 03, 3 is impossible at a definite place

**Result.** Every product-one tuple of this shape in compact $\mathrm{SO}(7)$ has a nonzero common skew centralizer and hence is reducible over $\mathbf R$. The three rotation angles need not be equal to each other, or even rational multiples of $\pi$. In particular the requested absolutely irreducible cubic system does not exist: a single definite embedding suffices for exclusion. There are no Hodge or degree-two lattice candidates to test.

Cyclically order the tuple as $A,B,C,D$ with $D$ the negative reflection. Each of $A,B,C$ fixes a line and has one nonreal conjugate eigenpair of multiplicity three; $D$ fixes a line and negates its perpendicular. The numerical orthogonal rigidity condition is $3\cdot9+15=2\cdot21$, while $3\cdot19+37-2\cdot49=-4$ is the linear rigidity index. Neither count by itself decides existence. The argument below applies a three-factor inequality only to actual product-one triples, not a pairwise eigenvalue bound for four punctures.

## Centralizer inequality

For orthogonal operators $P,Q$ on a Euclidean $n$-space, let $z(P)$ denote the real dimension of the centralizer of $P$ in $\mathfrak{so}(n)$ and $z(P,Q)$ the analogous simultaneous dimension. Then
\[
 2z(P,Q)\ \ge\ z(P)+z(Q)+z(PQ)-\binom n2. \tag{1}
\]
This is the self-dual triple case of the Scott inequality (cf. [L. L. Scott, *Matrices and cohomology*, Ann. Math. 105 (1977), 473–492](https://annals.math.princeton.edu/1977/105-3/p03)). Here is a proof with all hypotheses used. Put $W=\mathfrak{so}(n)$ with its invariant positive trace inner product $-\operatorname{tr}(XY)$. Let $g_i$ act on $W$ by conjugation by $P,Q,(PQ)^{-1}$ respectively, so $g_1g_2g_3=1$. In
\[
 W\longrightarrow\bigoplus_i (1-g_i)W\longrightarrow W,
 \qquad x\longmapsto ((1-g_i)x)_i,\qquad
 (y_i)_i\longmapsto y_1+g_1y_2+g_1g_2y_3,
\]
the composite vanishes. Both arrows have rank $\dim W-z(P,Q)$: the kernel of the first and the orthogonal complement of the image of the second are exactly the common fixed space (test the summands in order). The sum of the ranks cannot exceed the middle dimension, giving (1).

A real $2m$-space with a single nonreal eigenpair of multiplicity $m$ contributes $m^2$ to $z$: the rotation is $cI+\sqrt{1-c^2}J$ with $J$ an orthogonal complex structure, and its skew centralizer is $\mathfrak u(m)$. A scalar $\pm1$ block of dimension $b$ contributes $\binom b2$.

## Merging the last two factors, including degeneracies

Set $H=AB=(CD)^{-1}$. Write $u,v$ for unit vectors on the axes of $C,D$, so $D=2vv^t-I$ and $C|_{u^\perp}=cI+\sqrt{1-c^2}J$ with $-1<c<1$.

If the axes coincide, $H$ fixes their common axis and is $-C^{-1}$ on its perpendicular. Thus $z(H)=9$ and every skew operator commuting with $H$ commutes with both $C,D$. By (1), $2z(A,B)\ge9+9+9-21=6$, so the whole tuple has a nonzero skew centralizer.

Otherwise let $s=(u,v)$, $w=v-su\ne0$, and
\[
 R=\langle u,w,Jw\rangle,\qquad U=R^\perp.
\]
Both summands are $C,D$-stable. On the four-space $U$, $D=-I$ and $H=-C^{-1}$, with a double rotation of cosine $-c$. On the three-space $R$, $H$ has determinant one and trace
\[
 2(v,C^{-1}v)-(1+2c)=2(1-c)s^2-1.
\]
Its plane cosine is consequently $d=(1-c)s^2-1$, with $-1\le d<-c<1$. Thus $R=L\perp T$ for the fixed line $L$ of $H$ and a plane $T$ on which $H$ is a rotation, possibly $-I$ when the axes are perpendicular. This gives shape 021 or 12, with **distinct** plane cosines even in the latter case. The skew centralizer of $H$ is exactly
\[
 \mathfrak u(2)_U\oplus\mathfrak{so}(T),\qquad z(H)=5.
\]
Every element of the first summand commutes with $C,D$: it vanishes on $R$ and on $U$ commutes with $-C^{-1}$.

## Why the merged triple cannot give an irreducible quadruple

Let $\mathfrak a$ be the simultaneous skew centralizer of $A,B$. It lies in the displayed centralizer of $H$. By (1),
\[
 2\dim\mathfrak a\ge9+9+5-21=2.
\]
If the tuple had zero common skew centralizer, restriction to $T$ would inject $\mathfrak a$ into $\mathfrak{so}(T)$, since its kernel commutes with $C,D$ as well. Hence $\dim\mathfrak a=1$. Take $0\ne X\in\mathfrak a$ and set $S=\operatorname{im}X=(\ker X)^\perp$, of dimension $2k$. It contains $T$ since $X|_T$ is a nonzero skew operator on that plane. Both $S$ and its perpendicular are invariant under $A,B$. Moreover $X$ vanishes on the fixed lines of $A$ and $B$, since it preserves each and is skew. Thus on $S$ each of $A,B$ has just its nonreal eigenpair repeated $k$ times.

On $S$, $H$ has the plane $T$ and $k-1$ copies of the rotation pair from $U$, so $z(H|_S)=1+(k-1)^2\ge k$. Applying (1) on $S$ gives
\[
 2z(A|_S,B|_S)\ge 2k^2+k-\binom{2k}{2}=2k.
\]
Extending these skew operators by zero on $S^\perp$ embeds their space into $\mathfrak a$. Consequently $k=1$ and $S=T$.

Now $T^\perp=L\perp U$ is an invariant five-space for $A,B,H$. Each restriction has one fixed line and a double nonreal eigenpair, hence skew centralizer dimension four. By (1) on this five-space,
\[
 2z(A|_{T^\perp},B|_{T^\perp})\ge4+4+4-10=2.
\]
A nonzero such operator, extended by zero on $T$, contradicts injectivity. This proves the asserted nonzero common skew centralizer for every compact tuple.

A nonzero real skew operator in odd dimension has a nonzero proper kernel, invariant under all four factors if it commutes with them. At a definite embedding one can change the sign of the form to make it Euclidean, while absolute irreducibility would persist over $\mathbf C$. The invariant kernel contradicts this. Scalar sign twists preserve the same invariant subspaces, as does restriction of the obstruction to any subgroup.

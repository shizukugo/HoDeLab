# M124 · A ray estimate and geometric coniveau for kernels of powers of a big nef divisor

**Internal proof under independent review.** For comparison see [Fu, Conjecture 3.4 and Theorem 4.11](https://arxiv.org/pdf/1204.2165#page=3), [Cattani, §§2–3](https://arxiv.org/pdf/0707.1352#page=5) and [the elementary fivefold calculation M123](vi-nef-kernel.md). We use ordinary and intersection-cohomology Hodge–Riemann, not an algebraic Lefschetz inverse. This is not the whole big-class problem: the class is a **power of one big nef divisor**, not an arbitrary big cycle.

## 1. Statement

Let $Y$ be smooth projective complex of dimension $m$, $0\le k<m$, $r=m-k$, $D$ a big nef rational divisor class. Write $N^1 H^k$ for the subspace of singular cohomology supported on some proper algebraic subset (divisorial geometric coniveau, not Hodge coniveau). Then

$$\ker(D^r:H^k(Y,\mathbf Q)\longrightarrow H^{2m-k}(Y,\mathbf Q))\subset N^1 H^k(Y,\mathbf Q).\tag{1}$$

The same inclusion holds over $\mathbf C$ with $N^1$ complexified for real big nef divisor classes. Finite-dimensionality permits a single support for the whole kernel. In degree four the rational $(2,2)$ classes in this kernel are algebraic: lift the supported Hodge class to resolutions by top weights and polarizable splitting, then apply $(1,1)$ or degree zero and push forward. No conclusion about arbitrary middle-degree classes on fourfolds is implicit.

## 2. A real-variable Lefschetz estimate

For a Kähler class $L$ give total cohomology the positive Hermitian Lefschetz metric $G_L$, orthogonal across degrees, of Hodge types and primitive strings, linear in the first argument. Write $P(u,v)=\int_Y u v$, extended by zero on noncomplementary degrees. For a primitive $(p,q)$ vector $u$ of degree $a=p+q$, $l=m-a$, use

$$*_{L}(L^ju)=(-1)^{a(a+1)/2} i^{p-q}\frac{j!}{(l-j)!} L^{l-j}u,\qquad G_L(v,w)=P(v,*_L\bar w).$$

Thus a primitive vector in degree $k$ has squared norm $(-1)^{k(k-1)/2}i^{p-q}\int L^r v\bar v/r!$. Scaling $L$ by $t>0$ scales the squared norm on the entire degree $k$ by $t^{m-k}$. The metric is a rational function of $L$ along real affine rays: the primitive projectors are obtained by finite linear solves with hard Lefschetz isomorphisms, and the displayed star is algebraic in those inverses. No algebraic correspondence is claimed for any projector.

Set $L=H+yD$ for $H$ ample and $D$ nef, $y>0$. In this section the letters $L,A$ denote the operators of multiplication by $L,D$ respectively. Put $\Lambda(L^ju)=j(l-j+1)L^{j-1}u$, $h=[\Lambda,L]$ acting by $m-k$ on degree $k$. If $B=[\Lambda,A]$ and $\dagger$ denotes the adjoint for the current $G_L$, then

$$G'_L(v,w)=G_L(v,Bw),\qquad B'=[A,A^\dagger].\tag{2}$$

Here is a verification including signs. The element $w_0=\exp(-L)\exp(\Lambda)\exp(-L)$ sends $L^j u$ to $(-1)^{l-j}j! L^{l-j}u/(l-j)!$ by the two-dimensional representation and its symmetric powers (equivalently take $L=Y\partial_X,\Lambda=X\partial_Y$ on degree-$l$ polynomials). On a fixed total degree $k$ and type difference $p-q$, $*_L$ differs from $w_0$ by the scalar $(-1)^{k(k+1)/2+k-m}i^{p-q}$, independent of $j$. In particular this scalar changes sign upon increasing degree by two. In the adjoint representation, $[L,A]=0$ and $[h,A]=-2A$. Consequently $A,B,C=\tfrac12[\Lambda,B]$ form length-two strings (or are zero): $[L,B]=2A$, $[L,C]=B$, $[\Lambda,C]=0$ by finite-dimensional $\mathfrak{sl}_2$ theory. Conjugation by $w_0^{-1}$ sends $A$ to $C$ and $B$ to $-B$; this also follows by exponentiating on these three vectors. As $A$ is real and self-adjoint for $P$, $A^\dagger=*_L^{-1}A *_L=-C$.

Set $g=-B/2$. Then $[g,L]=A$, $[g,\Lambda]=C$. The lowering operator is determined by the raising operator and the grading. Since $g$ preserves degree and type, conjugating by $\exp(sg)$ gives the same first-order change of $L$ as varying $y$; differentiation of the Lefschetz decomposition is legitimate on the open of graded hard Lefschetz operators. Thus $\Lambda'=C$, $(*_L)'=[g,*_L]$. As $*_L^{-1}g *_L=-g$, we have $*_L^{-1}(*_L)'=-2g=B$, giving (2), including self-adjointness of $B$.

Now take any nonzero flat vector $v$ (constant in this cohomology space) and let $b$ be the least positive integer with $A^b v=0$. For $0\le j<b$ set $v_j=A^jv$, $f_j(y)=G_L(v_j,v_j)>0$. Differentiating twice by (2) and using Cauchy twice gives

$$ (\log f_j)''=\frac{\|Bv_j\|^2}{f_j}-\frac{|G_L(Bv_j,v_j)|^2}{f_j^2}+\frac{\|A^\dagger v_j\|^2-\|A v_j\|^2}{f_j}\ \ge\ \frac{f_j}{f_{j-1}}-\frac{f_{j+1}}{f_j},\tag{3}$$

where the first ratio is omitted for $j=0$ and $f_b=0$. Indeed $G_L(A v_{j-1},v_j)=f_j$. Write $f_j\sim c_j y^{s_j}$ with $c_j>0$ at infinity. Rationality gives $(\log f_j)''=-s_j/y^2+O(y^{-3})$. Summing (3) over the tail from $j\ge1$ gives $f_j/f_{j-1}=O(y^{-2})$, hence $s_j\le s_{j-1}-2$. Let $a$ be the first index with strict inequality, taking $a=b$ if there is none. Summing from $0$ through $a-1$ gives $\sum_{j<a}s_j\le0$ since the sole remaining right-hand term is $-o(y^{-2})$ or zero. The exponents of this prefix are $s_0,s_0-2,\ldots,s_0-2(a-1)$. Consequently

$$\|v\|_{H+yD}^2=O(y^{b-1}).\tag{4}$$

In particular for degree $k$ with $A^r v=0$, $\|v\|_{D+tH}^2=t^r\|v\|_{H+D/t}^2=O(t)$ as $t\downarrow0$. Bigness has not yet been used.

## 3. The moving orthogonal representative

Put $L_t=D+tH$ and $U=N^1 H^k(Y,\mathbf C)$. It is a Hodge substructure after scalar extension, and $L_tH^{k-2}\subset U$ since $D$ is a divisor class. Work in one type $(p,q)$ of the kernel and put $e=(-1)^{k(k-1)/2}i^{p-q}$. For fixed $v$ of this type let $x_t=v-u_t$ be orthogonal to $U^{p,q}$ for $Q_t(a,b)=e\int L_t^r a\bar b$. This is well-defined and smooth for $t>0$: on $L_tH^{k-2}$ the form is nondegenerate by hard Lefschetz and the remaining part of $U$ is primitive with positive form. Thus $x_t$ is primitive. On primitive vectors the $Q_t$ pairing with **any** vector of this type is $r!$ times the positive Lefschetz pairing. Hence

$$0\le F(t)=Q_t(x_t,x_t)=Q_t(v,x_t)\le r!\,\|v\|_{L_t}^2=O(t).\tag{5}$$

For an effective prime $E\subset Y$ the canonical restriction of $x_t$ to $IH^k(E)$ is primitive for $L_t|_E$. Indeed, test its product with $L_t^r$ against $IH^{k-2}(E)$, using the natural map from ordinary to intersection cohomology and its dual. The dual Gysin image lies in $U$ by support, so the pairing is zero. More explicitly the map from ordinary cohomology factors through the pullback to a resolution followed by projection onto the IC summand, and the transpose is supported on $E$. The intersection pairing of two ordinary restrictions with the indicated powers is the ordinary integral on $E$ by compatibility with cap product by the fundamental class. See [Weber, §§1–2](https://arxiv.org/html/math/0302340v2#S1) and [de Cataldo–Migliorini, Theorem 2.2.3](https://arxiv.org/pdf/math/0306030#page=12). Thus

$$e\int_Y [E] L_t^{r-1} x_t\bar x_t\ge0.\tag{6}$$

One can also see the primitive test by pulling $L_t^r x_t$ to a resolution, where its pairing with every degree-$(k-2)$ class vanishes by orthogonality to the proper Gysin image. The induced class in intersection cohomology is then zero. For real polarizations use Hodge–Riemann on the ample cone or approximate the classes and their projections by rational ones for the inequality.

Choose $\epsilon>0$ such that $D-\epsilon H$ is numerically a nonnegative real combination of effective prime divisors. This is possible by bigness, and numerical equivalence of divisors agrees with equality of real cohomology classes here. Because $x'_t\in U$, differentiation gives $F'=r e\int H L_t^{r-1}x_t\bar x_t$. Equation (6) implies

$$ F\ge (\epsilon+t)F'/r,\qquad (F/(\epsilon+t)^r)'\le0.$$

The nonnegative ratio has limit zero by (5); hence it vanishes identically. Positivity on primitive cohomology gives $x_t=0$. This proves (1) for each type, and rational descent follows from the rational definition of $N^1$.

**Boundary.** Nefness keeps the entire ray inside the polarizing cone. Bigness gives a fixed positive comparison at the endpoint. Neither may be deleted by replacing $D$ with a formal algebraic inverse, or by assuming the existence of a moving algebraic representative. The proof does not project an arbitrary algebraic subspace by an algebraic correspondence. Nor does it infer the full conjecture from a case of the generalized conjecture.

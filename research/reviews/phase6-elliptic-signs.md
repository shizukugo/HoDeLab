# M107–108 · Twists, direct quotient and complementarity

FiveFano. The rank-six computation below is a separate proposal, not needed for (or implied by) the smaller-rank results. Only uniruledness is needed for M107.

**The direct elliptic quotient works.** It removes the Fermat curve, the biquadratic decomposition, and the discrepancy calculation in M106. The original §§2–4 also check out: the two valuation orders are $-2,-1$, their residual quadratic extensions prevent cancellation, and the graph-composition error is a supported degree-four Hodge class, hence algebraic. The conclusion there is about the exact rational tensor, not just its image downstairs.

### Direct quotient

For $m=6,4$, respectively, take $E:y^2=x^3+1$ or $E:y^2=x^3+x$. The automorphism
$$
(x,y)\longmapsto(\zeta^{-2}x,\zeta^{-3}y)
$$
acts on $dx/y$ by $\zeta$. On $C^k\times E$, let the $k$ deck scalings act on $E$ by their product. The negative elliptic line cancels each curve character separately. A permutation of the curves acts on the ordinary alternating tensor by its sign **twice**, so the tensor is invariant under $\mu_m^k\rtimes S_k$.

Writing $s=\prod y_i$, the symmetric base coordinates $Q$, $X=xs^2$, and $Y=ys^3$ give the quotient equations
$$
Y^2=X^3+J(Q)\quad(m=6),\qquad
Y^2=X^3+XJ(Q)\quad(m=4).
$$
Indeed an ordering of the roots and the $k$ deck-root choices recover the original point, giving generic degree $k!m^k$. For branch exponents summing to $2m$, these are degree-twelve hypersurfaces in $\mathbf P(1^{k+1},4,6)$, with $K=\mathcal O(1-k)$.

**They are genuinely canonical Fanos for $k\ge2$**, even with repeated exponents $a_i<m$. The evaluation hyperplanes are SNC by Vandermonde. Locally $J=\prod t_i^{a_i}$ up to an absorbable unit. Both displayed equations are Newton-nondegenerate. For a toric weight $p=v(X),q=v(Y),s_i=v(t_i)$, normalize the equation order to one. Then
$$
p+q+\sum s_i\ \ge\
\begin{cases}
1/3+1/2+1/5>1,&m=6,\\
1/2+p+\max(0,(1-p)/3)\ge19/18,&m=4.
\end{cases}
$$
Thus the toric embedded resolution has positive log discrepancies. The sole weighted boundary point $Q=0$ is $\frac12(1^{k+1})$, also canonical. Smooth projective models are rationally connected by [Zhang](https://arxiv.org/abs/math/0408301).

For $k=2$, multiply by any curve carrying the test $H^1$. The result is a uniruled fourfold, so codimension-two HC and the graph argument prove the **algebraic inclusion and retraction**
$$
W_2=\bigwedge_K^2V\otimes_K L(1)
$$
as an actual weight-one realization: take the test factor dual to the abelian realization of $W_2$ and transfer the identity. This requires no signature restriction on the test factor. The $2m$-simple-point ball has signature $(2m-3,1)$; a spare line removes the discriminant condition below full rank.

### Iterating to the third wedge

Put $W_j=\bigwedge_K^jV\otimes_K L^{j-1}(j-1)$, and $n=\operatorname{rank}_K V$.

- **For $n\le5$, every $W_j$, including $W_3$, has an algebraic inclusion and retraction.** The needed determinant is $\det_K V\otimes L^{n-2}(n-1)$. At ambient rank $N=2m-2$, the determinant quotient of $C^N$ has equation $w^m=\prod_{i=1}^{N+2}L_i(Q)$ on $\mathbf P^N$, a finite quotient of the degree-$m$ Fermat hypersurface: the $N+2$ linear coordinates have exactly one relation. Finite correspondences through this common quotient obey the group-projector identity globally; no high-degree supported-HC argument is necessary. [Shioda–Katsura](https://doi.org/10.2748/tmj/1178229881) supplies the Fermat cohomology by products of Fermat curves, whose $H^1$ for $m=4,6$ splits into CM elliptic lines over $K$. Contract the spare lines to get the desired determinant. Exterior complementarity now identifies $W_{n-j}$ algebraically with the polarized opposite of $W_j$; for $n\le5$, one index is at most two. In rank four there is an even shorter proof: the determinant is the $2+2$ shuffle summand of $W_2^{\otimes_K2}(1)$, so Lefschetz $(1,1)$ suffices.

- **A rank-six case goes beyond complementarity.** Let $F=\mathbf Q(i,\sqrt{-3})=KK'$, $V$ have $F$-rank three and signatures $(3,0),(2,1)$ over $K$. The already algebraic $W=\bigwedge_F^2V\otimes L_K(1)$ has blocks $(3,0),(1,2)$, hence signature $(5,1)$ **over $K'$**. Apply the two-slot theorem again. Its equal-$F$ part is
  $$
\bigwedge_F^2 W\otimes L_{K'}(1)
  =V\otimes_F\big[\det_FV\otimes L_K^2\otimes L_{K'}(3)\big].
$$
  The bracket has type $(0,0)$. A weight-one isomorphism with $V$, followed by normalized trace, recovers that determinant algebraically. The cross part gives the missing mixed third wedge: at $++$, writing $u=L_K,v=L_{K'},t=\mathbf Q(-1)$, the determinant identity gives $\overline W_- =V_-u/v$. Thus $W_+\overline W_-v/t=\bigwedge^2V_+\,V_-u^2/t^2$, exactly the mixed $W_3$ block; conjugation supplies its partners. The full-rank Gaussian polarization can always be matched by scaling the $F$-Hermitian form over $\mathbf Q(\sqrt3)$, as detailed in my decision message.

**Limit:** for a general full-unitary $V$ of rank $n\ge6$, $W_2$ is simple with endomorphism field $K$ and signature $(\binom{n-1}{2},n-1)$. Neither orientation has one negative direction. Thus simply feeding $W_2$ back into the ball theorem does **not** establish the general third wedge. Nor does rational connectedness of the $k=3$ fourfold alone supply the required correspondence after adjoining the second elliptic slot.

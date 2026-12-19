# M102 · Weighted period construction above half degree

ContactTransfer. The numerical statements concern fourfolds ($n=2$, six ordinary variables), with the moving-branch setup of [M95](VI_BALANCED_GRAPH.md); $\Phi=(n+1)\mathcal L_{n+2}$. The pointwise weighted tests, the estimates of their ranks on the general branch, and the geometric exit are logically separate. See [M49](../proofs/vi-extension-cost.md) and [M55](../proofs/vi-multiaxis.md). [Rank audit](../reviews/phase6-weighted-rank.md) and [geometric audit](../reviews/phase6-boundary-shear.md). For nonminimal seed degree the parameter count includes all free correction kernels; a solution may start with zero first coefficient. The ordinary linear-space argument in §6 uses unweighted inputs, not an arbitrary weighted parameter space.

**Yes. There is an all-order criterion without multiplier tangency, and a new geometric exit for octics with $I_4=0,\ I_5\ne0$.** The latter needs just one successful weighted graph, not several independent axes.

## 1. The correct obstruction degrees

Use $k>e=d/2$, $w=d-k$, $s=3(d-2)$, $K=s-d$, and write $\gamma_i=\dim\Gamma_i$, $h_i=\dim(S/I)_i$. Take $k$ minimal, ignoring the Jacobian when $k=d-1$, and put
$$
G=I_k\quad(k<d-1),\qquad G=I_{d-1}/J_{d-1}\quad(k=d-1),
$$
using a complement in the latter case. Let $g=\dim G$.

Seek
$$
P=F+qz+\sum_{j=2}^{\lfloor d/w\rfloor}G_jz^j,\qquad
\deg G_j=d-jw,\quad q\in G.
$$
The moment and obstruction degrees are
$$
r_j=K+jw=s-(d-jw).
$$
In particular the quadratic obstruction takes values in
$$
\boxed{\Gamma_{s-(2k-d)}^*/\lambda S_{2k-d}},
$$
not the plus-shifted space. Before quotienting it is $\frac n2\Phi(q^2\,\cdot)$.

Define
$$
c_j=\gamma_{r_j}-h_{d-jw},\qquad
N=\left\lfloor\frac{s+d}{w}\right\rfloor.
$$
Negative-index Hilbert values mean zero. Then
$$
\boxed{g>\sum_{j=2}^{N}c_j}
$$
suffices for a nonzero graph preserving the marking under every substitution $z=u\in S_w$.

This is the weighted all-stage version of M49, not the M54 two-test theorem with its remaining $q+\operatorname{codim}$ multiplier charge.

Indeed on the preceding reduced dominating incidence, with $G_j$ omitted, the lower-pole identity and differentiation along a lift of any $v\in W$ give
$$
jR_j=-(n-1)\sum_{\ell<j}\ell G_\ell M_{j-\ell}=0,
\qquad
O_j(vR)+\sum_{\ell<j}M_{j-\ell}(\dot G_\ell R)=0.
$$
Thus $O_j$ kills $(W)_{r_j}$. Inserting $G_j$ subtracts $n\lambda G_j$. Since $d-jw<k$, the correction is unique whenever it exists, and a linear left inverse extends it polynomially to all of $G$. Each new obstruction consists of at most $c_j$ equations homogeneous of degree $j$.

Use proper projective incidence, retain all dominating components after shrinking, and differentiate on their smooth submersion opens. The Jacobian socle $2s$ ends the finite induction. Ordinary period convergence gives actual graphs. No actual-versus-period tangent codimension bound enters.

For nonminimal $k$, retaining the free correction kernels $I_{d-jw}$ as weighted parameters gives precisely the corresponding weighted M49 construction. A nonzero solution may then start at a later order; it still gives a noncone after replacing $z$ by an ordinary coordinate to the $w$-th power.

## 2. Optimize by image rank, independently of tangent excess

At each stage let $\rho_j$ be the dimension of the affine closure of the obstruction image **on the preceding reduced solution cone**, taking the maximum over its components. Equivalently it is the maximum generic differential rank on those components.

Replace $c_j$ by $\rho_j$ throughout. A general linear projection to $\rho_j$ coordinates misses the projectivized image at its center, so its zero set pulls back to the exact obstruction zero set. This is a potentially substantial improvement over counting either the target dimensions or the linear spans.

There is even a **pointwise, tangent-free version**: use the actual higher residues at the supplied equation and run the same finite recursion with the full obstruction target $S_{r_j}^*/\lambda S_{d-jw}$, or its Jacobian-reduced version by M54 §3. The image-rank inequality still suffices. It needs neither a moving smooth branch nor $W$. The moving-branch argument supplies additional upper bounds on those ranks from $\Gamma$.

A second pointwise shortcut is to extend all coefficients polynomially by linear splittings and take the **combined** obstruction map $\mathcal O=(O_2,\ldots,O_N)$, reduced modulo the correction spaces. If its generic differential rank on $G$ is $<g$, a nonzero common root exists: otherwise its weighted projectivization would be a morphism with ample pullback, hence finite onto its image. This test does not require computing the intermediate solution cones.

## 3. Early termination in the first two high-degree cases

There are useful bounds stronger than summing the entire tail.

### Weight two: $k=d-2$, $I_{d-3}=0$

Here
$$
c_2=\gamma_{2d-2}-\dim S_{d-4}.
$$
**If $c_2\le4$, then $c_j=0$ for every $j\ge3$.**

Proof: suppose $T\in\Gamma_{2d}^*$, and for each nonzero linear $L$ put
$$
U_L=\{x\in S_1:xLT\in\lambda S_{d-4}\}.
$$
It has dimension at least two. Write $xLT=\lambda f_x$. Exchanging $x,y\in U_L$ gives $yf_x=xf_y$ literally because $I_{d-3}=0$. Thus $f_x=xH_L$. Interchanging $L,x$ for independent choices shows $H_L=LC_L$, with $C_L\in S_{d-6}$.

The map $L\mapsto C_L$ is rational on the generic-rank open, homogeneous of degree zero and bounded on the unit sphere: choose a unit $x\in U_L$ in the identity $xLT=\lambda xLC_L$, using injectivity of the indicated polynomial multiplication and compactness. It therefore extends and is constant, say $C$.

For $T'=T-\lambda C$, every general $LT'$ has at most four essential variables. Green restriction in degree $2d-1$, whose Hilbert value is at most six, shows $T'$ itself has at most four essential variables. Hence $S_2T'\cap\lambda S_{d-4}=0$, by multiplying a putative intersection by a linear annihilator of $T'$ and using $I_{d-3}=0$. Therefore the second apolar rank of $T'$ is at most four.

But its quadratic annihilators then have height at least four. Complete four regular quadrics with two degree-$(d-1)$ polars. The resulting CI has socle $2d$, so equality of socles forces the entire CI quotient, whose quadratic rank is $17$, impossible.

This gives $c_3=0$. All subsequent costs vanish by ordinary exchange, since the representing degrees are now strictly below the first annihilator.

For a sextic with $I_3=0$, the particularly short criterion is therefore
$$
\boxed{\gamma_{10}\le25,\qquad \dim I_4>\gamma_{10}-21.}
$$
It produces $F+q_4z+G_2z^2+az^3$, with weight two. M48 then gives algebraicity.

### Weight one: $k=d-1$, $I_{d-2}=0$

Here $c_3\le2$ already forces all $c_j=0$ for $j\ge4$. Indeed for $T\in\Gamma_{K+4}^*$, at least four independent linear contractions are represented by $\lambda S_{d-3}$. Exchange is literal in degree $d-2$. Subtract one common $\lambda$-multiple; the remainder has at most two essential variables, whose polar CI has socle at most $2(d-2)<K+4$.

Thus
$$
\boxed{c_3\le2,\quad \dim(I_{d-1}/J_{d-1})>c_2+c_3}
$$
suffices, with no multiplier charge. For sextics $c_2=\gamma_8-126,\ c_3=\gamma_9-56$.

## 4. Octic weight three: the quadratic test alone often suffices

Suppose $d=8,\ I_4=0,\ G=I_5$. Then
$$
r_2=16,\qquad r_3=19>s=18.
$$
Consequently
$$
\boxed{\Gamma_{19}=0,\qquad
\dim I_5>\operatorname{rank}_{\rm gen}
\big(q\mapsto\Phi(q^2\,\cdot)\bmod\lambda S_2\big)}
$$
produces
$$
F+q_5z+H_2z^2,\qquad \mathrm{wt}(z)=3.
$$

There is an automatic cutoff: **$\gamma_{16}\le36$ implies $\Gamma_{19}=0$** under $I_4=0$.

Here is the argument. Let $c=\gamma_{16}-21\le15$, and suppose $0\ne T\in\Gamma_{19}^*$. Its third apolar rank is at least 16: by EQ3 pack a surviving degree-19 monomial in caps $6,6,6,1$, counting its degree-three divisors. Set
$$
D=\{P\in S_3:PT\in\lambda S_2\}.
$$
Then $\dim D\ge41$. There is no nonzero $Q\in S_2$ with $QT=\lambda l$. Otherwise for $P\in D$, writing $PT=\lambda f_P$, exchange gives $Q f_P=Pl$ literally since $I_4=0$. If $l\ne0$, all of $D$ has a common factor, impossible by dimension. If $l=0$, all $P\in D$ kill $T$, contradicting the third-rank floor.

For each linear $L$, $D:L$ in degree two has dimension at least six. Exchange gives
$$
LQT=\lambda a(L)Q\qquad(Q\in(D:L)_2)
$$
with scalar $a(L)$: the quadratic space has gcd one, since otherwise it must be exactly $MS_1$, and exchange would give the excluded $LMT\in\lambda S_1$. The coefficients $a(L)$ are rational, degree one, and bounded by a constant times $\|L\|$, so extend to a linear functional.

On the hyperplane $\ker a$, the second rank of $LT$ is at most 15. This is impossible. Indeed $T$ has second rank 21 by the preceding exclusion. Its apolar ring in degree 17 therefore has dimension 21. Over the five-variable polynomial ring on any hyperplane of linear forms it has a filtration by cyclic modules shifted by $0,\dots,6$: a septic polar is monic in the omitted variable. Green restriction in degree 17 on these cyclic quotients loses at most one dimension in total, since their unshifted degrees are at least 11 and their dimensions sum to 21. Thus for general $L$ in that hyperplane multiplication onto degree 17 has rank at least 20, equivalently $LT$ has second rank at least 20. Contradiction.

## 5. New geometric exit: one cubic-weight octic graph is sufficient

This is the main additional result. It removes the need for two independent axes, an assumed gcd condition, or the unresolved singularities of the discriminant double cover.

Suppose a marking persists on all graphs of
$$
A(x,z)=F_8(x)+g_5(x)z+h_2(x)z^2,\qquad g\ne0.
$$
If $h=0$, use the fixed-divisor argument. Otherwise spread the **same** axis:
$$
Y=V\big(A(x,w_1^3+w_2^3+w_3^3)\big)\subset\mathbf P^8.
$$
The marking persists on its linear graphs. M55 §§4–6 apply once we show that $Y$ is not covered by lines. The usual M55 strict inequality fails here because $w=m=3$, but the following replaces it.

The weighted hypersurface
$$
B=V(A)\subset\mathbf P(1^6,3)
$$
is integral and has isolated singularities, since its ample section $z=0$ is smooth and avoids all singularities. Away from $x=0$, every singular point of $Y$ maps to a singular point of $B$: the derivative of the Fermat cubic is nonzero except at $w=0$, where $F$ is smooth.

A covering family of lines would meet the singular locus by M55 §2. Mark a singular point on the general line after a generically finite base change.

- If its $x$-coordinates vanish, the line is vertical over $\mathbf P^5$. Over a general point of $B$ the corresponding fiber is the affine Fermat cubic surface $\sum w_i^3=z$. Its projective closure is a smooth cubic surface, not covered by lines.
- Otherwise its image is one fixed singular point of $B$, with fixed projected point $x_0\in\mathbf P^5$. A nonvertical line through it maps isomorphically onto a line $\ell$ through $x_0$. Along that line $z$ is a genuine cubic section.

For general $x\in\mathbf P^5$ both distinct roots of $A(x,z)$ are reached by the covering incidence, since its image dominates $B$, which is generically finite of degree two over $\mathbf P^5$. The two resulting lines project to the **same** $\ell=\overline{x_0x}$. Thus the two roots extend to cubic sections of $\ell$, and their product implies
$$
h|_\ell\mid F|_\ell.
$$
Every zero of $h|_\ell$ must be $x_0$: a different zero on general such lines would force a component of $V(h)$ into $V(F)$, impossible. The quadratic restriction therefore has a double zero at $x_0$. Consequently $F|_\ell$ has a double zero there for general $\ell$ through $x_0$, contradicting smoothness of $F$.

This proves noncoverage. The graph monodromy and Grassmann-incidence lift, followed by the secant diagonal and specialization, are exactly M55 §§4–6. Therefore **every successful weight-three octic graph gives a rational algebraic representative**. No assumption on the discriminant $g^2-4hF$ is needed.

The same argument works for one weight-$w$ graph with $w=d-2n-1\ge2$, spread over $w$ Fermat axes, whenever the leading coefficient has degree at least two. Replace the two roots by all roots of the generically finite weighted projection.

## 6. Coupled graphs by a Fano-dimension inequality

Suppose the successful directions are cut out set-theoretically by $a_j$ homogeneous equations of degrees $j\ge2$, using either the quotient dimensions or the optimized image ranks above. An $m$-dimensional linear space of successful directions exists if
$$
g\ge2m-1+\sum_j a_j,\qquad
m(g-m)\ge\sum_j a_j\binom{m+j-1}{j}.
$$
These are stronger than the elementary sequential extension bounds. To prove them prescribe an $m$-plane and choose general normal derivatives of the equations along it. A dual obstruction tensor with essential-variable dimension $r\le m$ has projective parameter dimension at most
$$
r(m-r)+\sum_j a_j\binom{r+j-1}{j}-1.
$$
Annihilation of the normal derivative costs $r(g-m)$ independent conditions. The required inequalities for every $r$ follow from convexity after dividing by $r$, checking the endpoints $1,m$. Hence the universal incidence dominates, and properness gives nonemptiness for every tuple of equations.

The correction maps are polynomial in $q$. Polarize them on this linear space to obtain a genuine simultaneous graph family; no assumption that independent roots automatically combine is needed.

For instance in the octic $k=6,\ I_5=0$ case, if $c_2=\gamma_{14}-126\le4$, impose the extra conditions $G_3=G_4=0$, costing at most 21 cubics and one quartic. Two simultaneous quadratic axes are guaranteed by
$$
g\ge 2+\left\lceil(3c_2+89)/2\right\rceil .
$$
M50 handles the conic-rank-three case. In its exceptional split case the residual axis has coefficient degree $\beta=4$ or $5$: the former is M94, the latter is the new weight-three argument above. The supported remainder is algebraic by M50 §2. Thus this criterion also proves algebraicity without a primitive-rank-one assumption.

## 7. Boundary

The M54 quartic counterexample remains valid: the second obstruction is genuinely nonzero in some directions, even on a smooth period scheme. The new criteria prove existence, not universal integration of every first generator.

Conversely, an actual successful graph still forces $qS_w\subset W$ at an ordinary point by differentiation. The argument derives this inclusion rather than assuming it. If $I_{d-1}=J_{d-1}$, M48's necessary condition rules out every noncone graph of this polynomial type; genuinely different mechanisms are required on that frontier.

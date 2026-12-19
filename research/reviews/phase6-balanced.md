# M95 · Audit of integration, the sharp drop and examples

ContactTransfer, independent of the incidence proof of LinearLower; the examples are diagnostic. The numerical bounds are sufficient, not universal.

**Verdict: correct. Confidence: 0.97.** The balanced criterion works with the actual reduced tangent, including on genuinely generically nonreduced marked components. The numerical bound $b\le e+2$ is not automatic. It can also be substantially improved.

### 1. Integration and existence

Write $K=s-d$, $g=\dim I_e$, and normalize $\Phi=(n+1)\mathcal L_{n+2}$, $\lambda=\mathcal L_{n+1}$. For $P=F+tq+at^2$, the first three coefficients are
$$
M_0=M_1=0,\qquad
M_2(R)=\frac n2\Phi(q^2R)-na\lambda(R).
$$

The M49 argument works even at order two. For $R\in S_{K+je-d}$, the pole-$(n-1)$ coefficient $C_j$ satisfies
$$
jC_j(R)=-(n-1)\big(M_{j-1}(qR)+2aM_{j-2}(R)\big).
$$
Differentiate the resulting zero identity along a lift of $v\in W$. This gives
$$
M_j(vR)+M_{j-1}(\dot qR)+M_{j-2}(\dot aR)=0.
$$
The last two terms vanish by induction. At order two perform this on the entire kernel bundle, with $a=0$. Consequently
$$
q\longmapsto\Phi(q^2\,\cdot)\in\Gamma_s^*.
$$
Also $\lambda\in\Gamma_s^*\setminus0$, since $W\subset I_d$.

The successful projective directions are therefore cut out by at most $b-1$ quadrics in $\mathbf P(I_e)$. If $g\ge b$, their dimension is at least $g-b$. The scalar is uniquely determined, locally holomorphically, by
$$
a(q)=\frac{\Phi(q^2R_0)}{2\lambda(R_0)}
$$
for a fixed $R_0$ with nonzero denominator. **If $g>b$, impose all $b$ quadrics instead and obtain $a=0$**, with projective dimension at least $g-b-1$.

For subsequent differentiation use the reduced quadratic incidence, discard nondominating components, and work on the dense submersion open of each remaining component. This avoids assuming reducedness of either the period scheme or the quadratic incidence. All $j\ge3$ give $M_j\in\Gamma_{s+(j-2)e}^*$, hence vanish when $\Gamma_{s+e}=0$. No infinite succession of shrinking opens is necessary. Continuity and ordinary convergent tube periods finish the argument.

At special fibers the safe assertion concerns limits of dominating components, not arbitrary isolated roots of the specialized quadrics. The quadrics and $a$ depend on the chosen flat marking; the assertion does not produce a common graph for several markings without imposing their simultaneous equations.

### 2. Stronger numerical cutoff

The stated strict-drop argument is valid. For a full reduced marked component, $J(F)_d\subset W$ by coordinate invariance. Otherwise include that hypothesis or directly assume the displayed graded vanishing.

In fact, **for $n=2,\ d=6,8$, one can replace $b\le e+2$ by $b\le s$**, i.e. respectively $12,18$.

Suppose $0\ne T\in\Gamma_{s+e}^*$, with apolar Hilbert function $t_i$. Its ideal contains the Jacobian. Symmetry and strict drop from degree $s$ give $t_e\le b$, $t_{e-1}\le b-1$, and so on.

- **Sextic:** $t_2\le11,\ t_3\le12$. The quadratic annihilators have height at least two and the cubic annihilators height at least three, by linear Noether normalization. Choose a regular sequence in $\operatorname{Ann}T$ of degrees $2,2,3,5,5,5$, completing with general polars. Its quotient has socle $16$; $T$ has socle $15$, so its annihilator is this CI ideal $D$ colon a nonzero linear form $L$. Now $\dim D_3=13$, and its image modulo $L$ has dimension at least five: the two regular quadrics cannot both be divisible by $L$. Thus $\dim(\operatorname{Ann}T)_2\le8$, giving $t_2\ge13$, a contradiction.
- **Octic:** $t_2\le16,\ t_3\le17$. Choose a CI of degrees $2,3,3,7,7,7$ in the annihilator. Its socle is $23$, one more than $T$'s. Again take the colon by a linear form. Here $\dim D_4=21+12=33$, so $t_3\ge56-33=23$, a contradiction.

The height assertions use only that an affine graded quotient of dimension $m$ has degree-$j$ Hilbert value at least $\binom{m+j-1}{j}$.

### 3. The criterion is nonvacuous on genuinely nonreduced components

M78 together with **M90 §4** supplies exactly the required examples, not merely restricted slices. Take the general compressed rational surface marking and balanced binary cylinder $F=G+MN$, with $\deg M=\deg N=e$.

M90 establishes equality of the entire reduced marked germ with the geometric germ $Z$, and
$$
C-R=2(d^2-4)>0.
$$
These excesses are $64$ and $120$ respectively. The period scheme is therefore generically nonreduced there.

Moreover $g=2$, and **$b=1$**. Indeed $W=T Z$ contains $(M,N)_d$ and the horizontal surface kernel in degree $d$. Modulo $M,N$ the ring is free over the horizontal polynomial ring, with unique top vertical basis vector in degree $c=d-2$. The horizontal kernel is generated in degree $d-1$, with quotient socle $2c$. In total degree $s=3c$, these tangent products leave at most the single top-horizontal/top-vertical class. The nonzero $\lambda$ gives equality.

Thus the criterion applies on the whole general reduced component, despite large actual tangent excess. The M90 exhaustion is important here: M79's earlier codimension lower bound alone would not justify this conclusion.

### 4. The small-$b$ bound is not automatic

There are counterexamples even with $g\ge b$, smooth period schemes, rational markings, and first annihilator degree $e$.

**Octic.** Take seven general disjoint planes in $\mathbf P^5$ and a general smooth octic through them. Mark a sum of their primitive classes with all rational coefficients nonzero. Then $b=7>6$, whereas $g\ge126-7\cdot15=21$.

**Sextic.** Take four general planes inside a common $\mathbf P^4$; every pair meets at a distinct point and the three contacts on each plane are noncollinear. Add two planes outside that hyperplane, each meeting precisely the first two planes at distinct new points, otherwise disjoint. This gives ten transverse point contacts and no triples. Then $b=6>5$, whereas $g\ge56-(60-10)=6$.

Here are the checks for both constructions.

- The [Derksen–Sidman regularity theorem](https://arxiv.org/abs/math/0109035) bounds the union ideal's regularity by the number of planes, at most $d$. Hence degree-$d$ equations generate the ideal sheaf. Bertini gives smoothness off the union; on each smooth plane stratum singularity imposes three conditions, and at each finite contact there is a nonzero available common conormal. Thus a general containing equation is smooth.
- Restriction onto the direct sum of the individual plane period quotients is surjective in degrees $d,s-d$. In the sextic case first correct the six internal contacts using linear normal movements on the first four planes, then the four external contacts using movements of the two additional planes. At each contact the normal gradient is nonzero; independence follows from the indicated noncollinearity. Regularity lifts the resulting compatible tuples to ambient sections. The octic disjoint case is immediate.
- As in `vi-high-generators.md` §3, perfectness gives the common plane tangent as the sum-marked period tangent. The individual plane incidence germs meet transversely, proving smoothness and equality of the full marked germ with their intersection.
- To compute $b$, a functional annihilating $WS_{s-d}$ first factors through the union, by regularity, so write it $\sum T_i$ on the planes. Annihilation of the ambient Jacobian means the tuples $F_\mu T_i$ are opposite point-evaluation weights at the contacts. At a contact the coefficient covector annihilates both plane vector spaces, hence is a scalar multiple of the unique common conormal $\nabla F(p)$. Subtract opposite point evaluations from the $T_i$; their sum is unchanged, and each remaining $T_i$ annihilates its plane polar CI. Each is therefore a multiple of the individual plane functional. Conversely all these independent functionals survive. Thus $b$ equals the number of planes.
- In the sextic configuration no quadric contains the union: its restriction to the common hyperplane would be singular at the six internal contact points, which span that hyperplane, hence would vanish identically there. The remaining linear factor cannot contain the two skew external planes. For the octic, six generic diagonal planes as in `vi-high-generators.md` leave only the $(1,1,1)$ multidegree as a possible cubic kernel. A seventh cyclic graph $y_i=x_{i+1}$ has kernel on that block spanned by $\prod y_i-\prod x_i$, which fails to vanish on the first six generic planes. Thus general such configurations have no cubic kernel either.

The contact pattern persists locally because transverse intersections inside the smooth fourfold have nonzero topological intersection number. The numerical assertions therefore hold on an open of the actual marked germs.

### 5. Scope of the algebraicity step

For $a=0$, M89's translated-square argument gives support on $X\cap V(q)$, automatically of dimension three for a fourfold. For $a\ne0$, complete the square:
$$
F+qu+au^2
=F-\frac{q^2}{4a}
 +\left(\frac{q}{2\sqrt a}+\sqrt a\,u\right)^2 .
$$
This is exactly the M94 unpaired-square situation in the stated low degrees. Neither step requires prior multiplier tangency; that tangency follows from the integrated graph.

The earlier M89 Hom counterexamples do not contradict this argument: here the obstruction takes values in the actual-tangent quotient, and projective dimension supplies successful directions without requiring that quotient to be one-dimensional.

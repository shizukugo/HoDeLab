# V5.22 · Explicit low-degree reconstruction through actual codimension 45

Let $X\subset\mathbf P^5$ be any smooth sextic fourfold and $\alpha$ a nonzero rational primitive Hodge marking. If some irreducible reduced branch has **actual** codimension at most 45, $\alpha$ belongs to the rational span of the ambient square and classes of integral surfaces in $X$ of **total degree at most 24** (count each distinct surface once, independently of its rational coefficient). At a general point one can recover the surfaces by irreducible decomposition of a base given by the period data. At special points the lower-degree equations can be taken by limits. The ambient correction in the statement is separate from the degree bound.

**Proof.** Use the same ranks on a dense smooth open of the branch as in [V5.18](v-excess.md). When $I_1=0$, [V5.21](v-radon.md) proves this, and likewise when $\dim I_1\ge2$. The omitted case is $I_1=\mathbf C l$. Here $h_1=h_{11}=5$ gives $h=h_6\ge35$ by the V5.4 growth table. Thus $q=c-h\le10$, $h_2\le15$. If $I_2\ne l S_1$, the whole quadratic space satisfies the tests by V5.2, with no common factor since it contains $l S_1$ and some quadric not divisible by $l$. Apply V5.21.

Suppose therefore $I_2=lS_1$, so $h_2=15$ and $h\ge37$ by V5.4. The problem is to supplement $l$ by a cubic $g$ not divisible by $l$ while obtaining **simultaneous** vanishing, not just two detecting divisors. Put $G=I_3$, $n=\dim G$, and take the quadratic map $\Phi(g)=L_2(g^2\,\cdot)$ from V5.6. We claim
$$ L_2(l g S_{14})=0\quad(g\in G). $$
Indeed this degree-fourteen functional kills $J$ by pole reduction. At $u\in S_3$ with $gu\in W$ its contraction lies in $\lambda S_1$, by differentiating $L_1(lP)=0$ along $gu$ with $P\in S_{11}$ fixed and $l$ extended. Thus its third rank is at most $q+h_1\le13$, below the packed minimum 19 at socle fourteen. It follows that $\Phi$ is unchanged under translation by $l S_2$: the mixed term vanishes, and the square term is another instance of the mixed term with $g\in l S_2$.

Use the cubic estimate in V5.18(B), valid also for these smaller $h$ since $q\le8$. If $q\le1$ take $m=\lfloor h/19\rfloor$; otherwise take the maximum there. The table uses $e_6$ bounded by cap growth to degree twelve as in V5.8, and $\dim l S_2=21$.

| $h$ | $q\le$ | $e_6\le$ | $n-21\ge$ | $m\le$ |
|---:|---:|---:|---:|---:|
|37|8|4|10|9|
|38|7|4|10|9|
|39–40|6|4|10|7|
|41|4|4|9|5|
|42–44|3|4|8|4|
|45|0|4|7|2|

Thus $m<n-21$ and $q+m<20$. As in V5.7 a dominating reduced component of the root incidence has affine relative dimension at least $n-m>21$, so a general lifted root $g$ there is not divisible by $l$. The smooth submersion argument gives all higher tests. Moreover **every** translate $g+lP$, $P\in S_2$, satisfies the higher tests: locally choose a holomorphic nonzero generator $l$ of the line bundle $I_1$. For fixed $P$, translation by $lP$ gives an isomorphism over the open base of the reduced affine root incidence with itself. The translated submersion locus has the same actual vertical dimension and consists of roots of $\Phi$. Apply the proof of V5.7 on this translated locus, not a claim that the original tangent is invariant under the lift. The argument works with $g$ at one fixed point for every $P$; its nonzero image modulo $l S_2$ avoids the origin. Scaling and closedness now give all tests on $L=\mathbf Cg+l S_2$.

The corresponding linear family is $F+g S_3+l S_5$. Its common base is exactly $V(F,l,g)$ set-theoretically. The linear form and cubic have no common divisor on $X$ by the degree argument of V5.21. Hence the base is a complete intersection of degree 18. V5.20 recovers the surface components and the ambient correction. The special-fiber argument at the end of V5.21 concludes the proof in all cases. In particular the argument does not infer that every new annihilator at a rank jump has a supported cycle.

**Construction without a chosen representative.** At a general point the equations are obtained from the linear period kernels, and in the last case one quadratic map on cubics. A cubic search must preserve the flag $lS_2\subset L\in\operatorname{Gr}(22,S_3)$; an arbitrary pair of coprime cubics gives only a degree-54 bound. At special points a quadratic pair can acquire a common factor. Use [V5.24](v-flag.md) to avoid following lifts or losing the degree bound. Alternatively take one representative of each homology class occurring in the finitely many Chow components of degrees through 24, then test the rational spans of subsets with **total** degree at most 24, including the separate ambient correction. This is an existence statement with exact Betti comparisons, not an effective decision procedure for arbitrary complex periods or a rank-only bound outside this range.
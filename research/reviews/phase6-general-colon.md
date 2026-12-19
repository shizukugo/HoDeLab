# M105 · General colon audit and the ambient correction

FiveHodge on [the general multiplier](../proofs/vi-general-colon.md). The support-modulo-ambient correction is incorporated. The quantitative refinements are discussed separately.

**M105’s general-colon equality passes, without $g\in I_a$. There is one necessary correction: joint support is only modulo ambient.**

The vertical $T_0$ argument, differentiated identity (3), freezing $\eta$, and both numerator-error cancellations are correct. All degrees match, including $K-a$. The strict discriminant has generically one ordinary node, and the support-to-tangency converse uses the full smooth reduced branch correctly.

**Counterexample to exact joint support.** Take a general smooth sextic fourfold containing a plane $P$, with marking $\alpha=[P]-h^2/6$. By [PS3](../proofs/iv-period-square.md), the period ideal is the CI of the three plane linears and their complementary quintics, and the factor deformation fills its period tangent. Thus $H_2=I(P)_2$ and $Z=P$. However the supported image of $H_4(P)$ is just $\mathbf Q[P]$, which does not contain $\alpha$. Each individual divisor assertion is correct. Replacing joint support by support modulo ambient preserves (1) and all algebraicity implications: an equation vanishing on $Z$ still supports the ambient correction. If $\dim Z>n$, exact joint support follows anyway by weak Lefschetz applied to a component of dimension $>n$.

### Two stronger numerical consequences

1. Put $r_a=\dim S_a/H_a$. Let $L$ be a lower bound for the degree-$b$ catalecticant rank of every nonzero Jacobian-annihilated functional of degree $s-2a$. Then
   $$
\boxed{c\ge r_a+L-1.}
$$
   Indeed the rank-drop locus of $S_a/H_a\xrightarrow{\cdot u}S_d/W$ has codimension at least $L$. Otherwise take a dominating reduced component of its nonzero kernel incidence using a local complement to $H_a$. M105’s vertical calculation kills $T_j$ on $V S_{K-a}$, where $V$ is the multiplier-locus tangent of codimension $<L$. Each $T_j$ kills the Jacobian by pole reduction and the preceding identity (the derivative retains at least $2j+1$ copies of $g$). The rank floor closes the induction, forcing $g\in H_a$, contradiction. Maximal-minor height proves the bound. M44’s strict drop gives $L\ge b+n-1$ unconditionally: apolar symmetry starts at $K-a\ge d-2$, and the socle degree forces at least $n$ essential variables.

2. A $k$-dimensional component with $k>n$ has degree at least $d$, by integral weak Lefschetz. Consequently
   $$
r_a\ge \binom{a+k+1}{k+1}.
$$
   Cut by $k$ general hyperplanes; the resulting $\deg Z_j$ distinct points have Hilbert value at least $i+1$ for $i\le a<d$, by projection to a line. Summing the hyperplane inequalities gives the formula. Thus $r_{a_*}<\binom{a_*+n+3}{n+3}$ already forces dimension at most $n+1$, and $r_{a_*}<\binom{a_*+n+2}{n+2}$ forces dimension $n$.

**Specialization.** Take Hilbert limits of the actual generic reduced bases, not just Grassmannian limits of their equations. After shrinking to constant Hilbert polynomial, properness gives a limit of the same dimension and degree inside the limiting equation base. Support modulo ambient specializes by testing compact cycles off that limit: if the ambient power restricts nontrivially, one test fixes its coefficient; otherwise every such test already kills the ambient term. In dimension $n$, the generic component classes and ambient power suffice, with total component degree at most $d a_*^n$, and their rational span specializes.

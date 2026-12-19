# M89 · The multiplication test need not be automatic on an actual smooth marked germ

See [the integration theorem](../reports/VI_INTEGRABLE_POLARS.md). The four-disjoint-planes example is for $r=4$, $d=6$, $n\ge2$; the notation $m=n+1$ below counts pairs of variables. The smooth sum-marked germ contains the common deformation of the planes. The selected initial graph presentation is only used to prove nonvacuity. Cross-check: in total degree 3 injectivity fails for multidegree $(1,1,1,0,\ldots)$ because the box has eight columns and just four evaluations; degree 2 injectivity and complementary surjectivity give the advertised first degree. Every summand gives a distinct functional annihilating $I_{s-3}S_3$. These examples disprove automaticity of the sufficient *test*, not the moment identity or the existence of algebraic representatives.

**No. The bound $s-e$ fails even for rational algebraic markings on smooth, scheme-theoretically unobstructed Hodge germs.** There are counterexamples for every $2\le e\le d-1$ with complex $\lambda$, and rational ones for every $e\ge2$ with sufficiently large $d$. In particular the balanced sextic case already defeats automaticity of M89’s graded Hom test.

### 1. Universal bound and the linear exception

The unconditional bound is
$$
\deg(\text{minimal generator})\le s-e+2.
$$
Indeed, given $\nu\in(S_j/S_1I_{j-1})^*$, write $x_i\nu=v_i\lambda$ with $v_i\in A_{s-j+1}$, $A=S/I$. Then $x_iv_l=x_lv_i$ in $A_{s-j+2}$. For $j>s-e+2$ these are polynomial identities by minimality of $e$, so $v_i=x_iv$, giving $\nu=v\lambda$. Negative pieces are zero.

For $e=1$ the proposed stronger bound actually holds. Put $V=A_1$, so $\dim V<2m$, $m=n+1$. A possible degree-$s$ generator corresponds dually to a nonscalar endomorphism $D$ of $V$ with
$$
(Dx)y=x(Dy)\quad\text{in }A_2.
$$
Every polynomial in $D$ has the same property. If $D$ has distinct eigenvalues, take a nontrivial spectral idempotent; otherwise take a nonzero square-zero polynomial in $D$. In either case one obtains a nonzero such operator of rank $<m$. It defines a degree-$s$ functional $T(xP)=\lambda((Dx)P)$ by exchanging factors, with essential-variable number $\operatorname{rank}D$. It kills $J_F$, impossible: restricting the basepoint-free partials to fewer than $m$ variables gives a regular sequence of socle $<m(d-2)=s$. Degree $s+1$ is likewise impossible, since its first contractions would all be multiples of $\lambda$, forcing $\lambda$ to be evaluation at one projective point.

### 2. Sharp rational counterexample at $e=2$

Already recorded in `research/proofs/iv-conormal.md`, stress test. With $m=n+1$ pairs of variables, use
$$
F=\sum_i x_i y_i(x_i^{d-2}+y_i^{d-2})
$$
and mark the sum of the primitive classes of the two disjoint coordinate planes. Their individual period ideals are complementary linear/power CIs by PS3. Thus
$$
I=(x_i y_j,x_i^{d-1},y_i^{d-1})+
 \left(\prod_i x_i^{d-2}-a\prod_i y_i^{d-2}\right),\qquad a\ne0 .
$$
The final generator has degree $s=s-e+2$. The individual plane Hodge germs meet transversely, and their intersection equals the sum-marked scheme locally: the diagonal restriction onto both individual period quotients is surjective in degrees $d,s-d$. Even the full-cube next-pole vanishing holds in this example.

### 3. New balanced sextic counterexample, and general construction

Write $c=d-2$. Choose $r$ generic diagonal graphs
$$
P_l:\quad y_i=t_{li}x_i\qquad(1\le l\le r)
$$
with entries distinct down each column, so the planes are pairwise disjoint. For $r\le d$, complete each column to $d$ distinct entries and take
$$
F=\sum_{i=1}^m\prod_{l=1}^d(y_i-t_{li}x_i).
$$
This is smooth since each binary summand has simple roots.

Mark any sum of the $r$ primitive plane classes with nonzero rational coefficients. By PS3 each individual apolar quotient is
$$
A_l=S/(y_i-t_{li}x_i,\ x_i^{c+1})_i.
$$
In multidegree $\alpha$, the restriction to their direct sum is the evaluation matrix $E_\alpha$ of the box of monomials $t^\gamma$, $0\le\gamma_i\le\alpha_i$. For generic parameters every such matrix has rank
$$
\min(r,M_\alpha),\qquad M_\alpha=\prod_i(\alpha_i+1).
$$
This follows from independence of distinct monomials and finitely many simultaneous open conditions.

Take $r=4,\ d=6,\ e=3$. In degrees at most two all these matrices are injective, and in degree three all are surjective. In every degree at least three the diagonal restriction onto the individual quotients is surjective, also directly by multiplying three linear separators.

Consequently $I_1=I_2=0,\ I_3\ne0$, and
$$
I_j=(\bigcap_l\operatorname{Ann}\lambda_l)_j
 \quad(j\le s-3).
$$
At $j=s-2$ the complementary degree-two restriction is not onto: for example the block $\alpha=(2,0,\ldots)$ has rank three rather than four. Perfectness produces a nonzero extra class in $I_{s-2}$ modulo the intersection. It is a minimal generator of degree $s-e+1$.

The individual CI Hodge schemes meet transversely since restriction in degree $d$ is onto. Their intersection lies in the sum locus and has its entire period tangent since restriction in degree $s-d$ is onto. Thus the sum-marked period scheme is smooth and this example persists on an open of the actual marked germ.

**M89 consequence:** at this balanced example
$$
\dim\operatorname{Hom}_S(\mathfrak m^3,S/(I_{\le4}))_0
 =\dim(S_s/I_{s-3}S_3)^*\ge4,
$$
by M44’s exchange proof, equally valid at shift zero. All four individual plane functionals survive. The multiplication-by-a-scalar test fails despite $TB=I_d$. This does not disprove M89’s conclusion: those classes already have representatives, and the actual pairing on the cubic kernel vanishes by the individual plane formulas.

### 4. Every first degree $2\le e\le d-1$

Let $M_j=\max_{|\alpha|=j}M_\alpha$, attained by balanced tuples. Take $r=M_{e-1}+1$ and the same evaluation construction. For $d\ge r$, this gives rational algebraic examples by the displayed smooth binary-sum equation.

For arbitrary $d\ge6$ and $2\le e\le d-1$, use instead the Fermat equation and the same **formal** graph functionals with arbitrary generic complex $t_{li}$: extract $\prod x_i^c$ after substituting $y_i=t_{li}x_i$. They kill every Fermat partial, whether or not the graphs lie on the hypersurface.

For $|\gamma|\le e-1\le c$, the complementary box has dimension at least $M_\gamma$, since $c-\gamma_i\ge\gamma_{i+1}$ cyclically. Thus the pairing matrix
$$
E_\gamma^{\,t}\operatorname{diag}(a_l)E_{c\mathbf1-\gamma}
$$
has full row rank for generic nonzero weights, by Cauchy–Binet and simultaneous independence on a common subset of rows. Hence $I_{<e}=0$. Since $M_e>r$, or by the Jacobian when $e=d-1$, there is a degree-$e$ annihilator.

Choose balanced $|\alpha|=e-1$, put $\beta=c\mathbf1-\alpha$. Then $E_\alpha$ misses one dimension, whereas $E_\beta$ and every $E_{\alpha+\varepsilon_i}$ are surjective. Therefore $I_\beta$ has an extra class modulo the common kernel, but $I_{\beta-\varepsilon_i}$ has none for any $i$. This proves a genuine minimal generator of degree $s-e+1$.

When $e-2$ is divisible by $m$, taking instead $r=M_{e-1}$ and the constant tuple $|\alpha|=e-2$ gives the sharper degree $s-e+2$ by the same argument.

**Bottom line:** automatic high-degree generation cannot replace depth. Even the weaker balanced Hom test fails on a smooth rational marked branch. In the strict range one should continue targeting the negative-degree prolongation itself, not the absence of high generators: the latter is substantially stronger and false.

# M45 · An unbounded-degree propagation theorem using the actual tangent gap

**Problem.** Can the low kernel itself move and force cycles without controlling the whole Hodge codimension, requiring a finite point presentation, or assuming equality of the actual tangent with the period tangent? The relevant number here is the **missing rank of low multipliers**, not the total rank of the period differential. The rate below grows with the input. It does not assert that every marking has the required first annihilators.

## Finite theorem

Keep [M42](vi-saturation.md) notation: $n\ge2$, $N=2n+2$, $d\ge N$, $D=d-2$, $s=(n+1)D$, $K=s-d$, $1\le a<d/2$, $b=d-a$, $k=s-a$, $r=s+d-2a=k+b$. Put $D_j=\binom{j+N-1}{N-1}$. At smooth general points of a reduced marked Hodge branch, let $G=I_a\ne0$, $h_a=D_a-\dim G$, and
$$ q_* = \max_{g\in G}\operatorname{codim}_{S_b}\{u:gu\in W\}\le c-h_d, $$
where $W$ is the actual tangent and $c$ the actual codimension. This is a determinantal rank, not a count of linearized equations. Use the generic values. Choose integers $m,l$ satisfying
$$ 2\le m\le\min(D,b),\qquad 1\le l\le N-2,\qquad (N-l)(m-1)+lD\le r. \tag{1} $$
For **any** such pair the strict inequality
$$ (q_*+h_a)D_{r-m}<D_k\binom{m+l}{l} \tag{2} $$
implies all conclusions of M42. In particular every element of the general degree-$a$ kernel satisfies the simultaneous moments. There is no test on the reducedness or dimension of a low auxiliary point scheme. With $n-1$ members cutting properly on the general $X$ this proves algebraicity, and with $n$ it gives a total degree bound $da^n$ on the components needed (ambient power allowed). In dimension four a single nonzero equation suffices and supplies a singularity in its complete system. All these conclusions on the original marked member use specialization, not recomputation of the general ranks at the special point.

## Proof

For any nonzero functional $T$ of degree $R\ge r$ killing $J_R$, write $t_i$ for its apolar Hilbert function. Then
$$ t_m\ge\binom{m+l}{l}. \tag{3} $$
Indeed if the base of its degree-$m$ annihilators has dimension at least $l$, linear Noether normalization on an irreducible component gives that many independent forms. Otherwise $N-l$ general members and $l$ general degree-$(d-1)$ polar combinations form an artinian regular sequence by successive cuts, with socle the left hand side of (1). It can support $T$ only at equality with $R$, in which case its whole quotient is the apolar algebra. Its degree-$m$ rank is $D_m-(N-l)\ge\binom{m+l}{l}$: in addition to the monomials on $l+1$ variables there are at least $N-l$ more by using one omitted variable, since $m\ge2$, $l\ge1$, $N-l\ge2$.

By symmetry and normalized Hilbert monotonicity [V5.28](v-density.md),
$$ t_b=t_{R-b}\ge\frac{D_{R-b}}{D_{R-m}} t_{R-m}=\frac{D_{R-b}}{D_{R-m}}t_m\ge\frac{D_k}{D_{r-m}}\binom{m+l}{l}. \tag{4} $$
The last ratio is nondecreasing in $R$ by the product formula since $b\ge m$. This argument needs no lex-plus-powers theorem or asymptotic conjecture on the given ideal.

Apply (4) first to $T=L_2(g^2\,\cdot)$ if nonzero. It kills $J$ by pole reduction. The derivative [M42 (1)](vi-saturation.md) on actual good directions bounds $t_b$ by $h_a+q_*$. Indeed its restrictions there are represented via $\lambda$ by derivatives of a local kernel section modulo $I_a$; the complement costs at most $q_*$. This contradicts (2), so $T=0$ simultaneously for the entire kernel. At every later stage, the polarization and lifted derivative argument in M42 §4 shows that $L_j(g^j\,\cdot)$ kills the multiples of the good directions and of $J$. If nonzero its degree $R=K+jb\ge r$ again gives (4) whereas $t_b\le q_*$. This proves all moments and M42 §§4–5 apply. Notice that the tests on $W$ have not been replaced by tangent equality.

## Growth and nonvacuity

For fixed $n$ put $\theta=(n+1)/(2n+1)$ and
$$ A_n=\frac{1}{(n+1)^{n+1}(n+1)!}\left(\frac{n+1}{n+2}\right)^{2n+1}. $$
There exists $\eta_n>0$ such that for every sufficiently large $d$ it suffices that
$$ a\le\eta_n d^\theta,\quad G\ne0,\quad q_*\le\eta_n d^{n+1}. \tag{5} $$
Indeed choose $l=n+1$, $m=1+\lfloor(d-2a)/(n+1)\rfloor$. These meet (1) uniformly. The right side of (4) divided by $d^{n+1}$ tends uniformly to $A_n$, while $h_a\le D_a$ and the normalized left side is bounded above by $\eta_n+\eta_n^{2n+1}/(2n+1)!+o(1)$. Choose their constant sum strictly below $A_n$. This is a bound on the first nonzero kernel degree one may use, not on the unknown degree of every algebraic cycle.

To compare with the codimension-only rates [V5.33](v-degree.md), take $t=n-1$ or $n$, $a=\lfloor(\eta_n/2)d^\theta\rfloor$, and $t$ complementary pairs of degrees $a,d-a$ with $n+1-t$ balanced pairs of degrees $\lfloor d/2\rfloor,\lceil d/2\rceil$. Split the separate binary Fermat summands in this way. For the primitive CI class constructed from one factor per pair, PS3 gives $W=I_d$ and an open of smooth full period germs. The $t$ low factors cut properly on $X$: after setting them to zero the other binary summands do not vanish identically on any component. This persists for nearby presentations, which fill the germ by the factor-family envelope. The actual codimension is
$$ \Theta_n(a^t d^{2n+1-t}). $$
Indeed in the CI Hilbert product choose any allowed exponents on the $t$ low strings. There are at most $O_n(d^{2n+1-t})$ completions. For a uniform lower bound with $M=2n+2-t\ge4$ remaining strings, the residual sum $D'=d-O_n(a)$ has mean $D'/M$ strictly inside every remaining interval by a fixed linear margin. Choose the first $M-1$ remaining exponents within $d/(16M^2)$ of that mean; the last is then still allowed. The leading order follows. For $t=n$ the exponent $n+1+n\theta$ exceeds $n+2$ in every $n\ge2$; for $t=n-1$, $n+2+(n-1)\theta$ exceeds $n+3$ for $n\ge3$. Thus the theorem can apply above those earlier sufficient growth ranges. These examples show numerical nonvacuity, not new Hodge cases or a universal asymptotic family theorem. At fixed $n$ their relative codimension still tends to zero, unlike [M39](vi-ci-rank.md).

**Boundary.** If a fixed marking has no useful $I_a$ in the range, (5) cannot start. The theorem controls simultaneous propagation, not creation of the first annihilator or a nontrivial family of equations in every marking.
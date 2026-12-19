# M85 · Recovering multiple sheets when the period ideal begins at degree d−1

LinearLower. See [M80](../proofs/vi-conductor.md) for the conductor and [M81](VI_MULTIPLE_CYLINDERS.md) for its moving transfer and rational projector. The all-linear recognition by syzygies and its existence arguments are separate from the more specialized Fano scheme method in §3. The examples have extra polars in degree $d-1$; they do not meet the harder condition of only Jacobian polars there.

**There is an intrinsic first-period recovery of $K$ by linear syzygies, with genuine single rational markings having no annihilator at all below $d-1$.** There is also a finite, nongeneric recovery procedure for the all-linear case with no low annihilator. Neither requires next-pole information.

Write $c=d-2,\ s=3c,\ U=(I_b)_{d-1}$, and $D_i=\prod_{j\ne i}L_j$. The key truncation is
$$
I_{\le d-1}=(K+I_bS)_{\le d-1}. \tag{1}
$$
For a single marking this is **only a truncation**: equality of the full ideal would usually be impossible because the right-hand algebra has type $m-1$, not one.

## 1. Recovering $K$ from the period alone

First take $m=d$, all factors linear, with compressed surface marking $b$. Suppose (1) holds. Compute from $\lambda$
$$
W=I_{d-1},\quad
 Z=\ker(W\otimes S_1\to S_d),\quad
 D=\ker(Z\otimes S_1\to W\otimes S_2).
$$
Let $Z_U\subset Z$ be the span of contractions of $D$ by $S_1^*$, and $U'\subset W$ the span of contractions of $Z_U$.

**Then $U'=U$, and the maximal minors of the intrinsic matrix**
$$
Z/Z_U\longrightarrow (W/U')\otimes S_1
$$
**generate exactly $K$**. Its size is $d\times(d-1)$.

Indeed $S/K$ is free over $A$, hence its resolution tensors with the resolution of $A/I_b$ to resolve the sum ideal quotient. The latter base resolution has three consecutive linear shifts $d-1,d,d+1$, by the self-dual Koszul argument of M77. The $K$-resolution has shifts $d-1,d$ only; mixed syzygies begin at $2d-2$. Thus $D$ comes entirely from the base. By self-duality the coefficient contractions of the third differential span the whole second generator space: otherwise the transposed second differential would exhibit a constant dependence among minimal syzygies. Likewise the next contractions span the entire base generator space. This proves the asserted recovery, without initially knowing $A$ or the factors.

Recover $A_1$ as the essential-variable space of $U'$, i.e. span of its order-$(d-2)$ derivatives. It is exactly the four-space because $G_i\in U$ and $G$ is smooth. Alternatively use the polar kernel modulo the recovered $K$. Verify the vertex, truncation, and M80 adjugate conditions of M81 on the output. These are sufficient tests on arbitrary supplied $F,\lambda$, not assumptions of a prior product presentation.

### Mixed factor degrees

The same method works for $m\ge3$. Take a minimal free presentation $P\to (I_{\le d-1})$. The degree-$d$ first syzygies again split into the $m-1$ Hilbert–Burch columns and the base linear syzygies. The second syzygies in degree $d+1$ come only from the base since $\min(d-k_i)\ge2$.

For arbitrary generator lifts, recover the base columns $Z_U$ by contraction as before; project their coefficients to the degree-$(d-1)$ minimal generator summands to get the linear matrix $\Lambda$ and its coefficient span $V_U$. Solve for the homogeneous lift $h:V_U\to P_{d-1}$ of that span satisfying $h\Lambda=Z_U$. The lift exists in the split presentation and is unique: a difference in a lower summand $S(-e)$ induces a negative-degree map $I_b S\to S$ of degree $-e$, necessarily zero since $\operatorname{Hom}_S(I_bS,S)=S$. Quotient by the recovered free summand $S h(V_U)$, and take the maximal minors of the remaining $m-1$ columns.

## 2. When the truncation holds

**Simultaneous periods:** for the $m-1$ independent transfers of any common compressed $b$, the common annihilator is exactly $K+I_b S$, in all degrees. Indeed the binary vertex algebra of $K$ is level of socle $c$, type $m-1$, directly from its Hilbert–Burch resolution. Multiplication followed by all top coefficients is jointly nondegenerate over the vertex field: any nonzero ideal meets the socle. The resulting graded map over $A$ is split injective by lifting independent minors modulo $(x)$ (the corresponding minor has degree zero). It remains injective after base change by $A/I_b$. The $m-1$ transfers span those top coefficients composed with $\lambda_b$, by M75 and independence.

**More importantly, (1) holds for a single general rational mixture.** Here is a witness argument valid for every degree list $m\ge3$.

Split the factors temporarily into linear forms
$$
l_a=u-t_a v+a_a(x)
$$
with distinct $t_a$, grouping them according to the prescribed $k_i$. Choose the $a_a$ general and sufficiently small so that $X$ is smooth. Over $\mathbf C(x)$ the center has distinct sheets $p_{ab}$ indexed by pairs of lines in different groups. For an individual linear factor normalize its top functional as
$$
\rho_a(f)=\sum_{b\ne a}
 \frac{f(p_{ab})}{(t_a-t_b)\prod_{h\ne a,b}l_h(p_{ab})}.
$$
This is just univariate interpolation on $l_a=0$, with normalization by the leading coefficient of the complementary product. Pair terms cancel in $\sum_a\rho_a$. Group by summation to obtain $\rho_i$. M75 gives the actual periods as common nonzero scalar multiples of $\lambda_b\rho_i$: proportionality for each individual linear factor follows from its Gorenstein period ideal, and the scalars agree by the unique sum relation. Grouping is legitimate by additivity of the correspondence cycles.

Take distinct rational weights $w_i$ and $\rho_w=\sum w_i\rho_i$. Its relative multiplication pairing is nondegenerate over $\mathbf C(x)$, since the weight at $p_{ab}$ is a nonzero multiple of $w_i-w_j$. For $f\in I_j,\ j\le c$, test against each of the free basis monomials $e$ of degree $\le c$, then complementary base monomials. This gives
$$
\rho_w(fe)\in (I_b)_{j+\deg e-c}=0.
$$
Thus $f\in K$ by nondegeneracy and freeness. In particular **all-linear mixtures have $I_{\le c}=0$**.

For $j=c+1$ the same argument kills every basis degree below $c$, and gives
$$
\rho_w(f\,\cdot)=\sum_i z_i(x)\rho_i,\qquad z_i\in U.
$$
Use the sum relation and subtract a pure element of $U$ from $f$ to normalize $z_1=z_2=0$. Comparing sheet coefficients gives
$$
f(p_{ab})=(z_i-z_j)/(w_i-w_j).
$$
Whenever three lines in distinct groups $i<j<k$ become concurrent, the three evaluations coincide. Writing $\Delta_{abc}(x)$ for the linear concurrence equation,
$$
\Delta_{abc}\mid
 (w_j-w_k)z_i+(w_k-w_i)z_j+(w_i-w_j)z_k. \tag{2}
$$

Choose base and shifts so that all relevant concurrence forms are pairwise nonproportional and
$$
U\cap\Delta\Delta' A_{c-1}=0
$$
for every distinct pair. This is a nonempty open condition: at the Fermat witness of M78, $P=h^{2c}$, multiplication by $h^{2c+2}$ identifies degrees $c-1$ and $3c+1$ by hard Lefschetz. Initially choose $a_a=s_a h$ with no three $(t_a,s_a)$ collinear, then perturb. The same open conditions survive the real and rational marking argument of M78.

Now put $w_i=\epsilon^{i-1}$. Divide (2) by $\epsilon^{i-1}$ and specialize to zero. The resulting conditions are $\Delta_{abc}\mid z_j-z_k$. For $3\le j<k$ use both $i=1,2$, forcing $z_j=z_k$. If $m\ge4$, the triples $123,124$ then force that common value to vanish. For $m=3$, there are $k_1k_2k_3\ge2$ distinct concurrence forms already. Thus the limiting linear system is injective, and so is the system for sufficiently general nonzero rational $\epsilon$. Nondegeneracy over the fraction field now gives $f\in K$ after the pure subtraction. This proves (1).

The equality persists on an open neighborhood in the original grouped-factor parameter space by semicontinuity, so the specialization to linear subfactors does not constrain the final general factors.

## 3. Nongeneric recognition of every all-linear no-low presentation

There is a second procedure not requiring (1). Form the inverse system
$$
f_\lambda(z)=\lambda(z^{3c}),\qquad
 \mathcal N=\{[z]\in\mathbf P(S_1):z^{2c+1}\in I\}.
$$
This is exactly the multiplicity-$\ge c$ locus of $f_\lambda$. Look at the isolated points of the Fano scheme of projective three-spaces in $\mathcal N$.

**Every all-linear M81 presentation with $I_{\le c}=0$ supplies such an isolated point $A_1$.** Here is the proof.

If its three-space moved, the closure of a swept irreducible component would be a hypersurface $H$ containing it, with $H^c\mid f_\lambda$; consequently $h=\deg H\le3$. The first normal term of $f_\lambda$ along the base is nonzero, of bidegree $(2c,c)$, because $S/K$ is free on the pure vertical monomials through degree $c$. Call it $q$. Any base operator killing $q$ kills the whole period, by the same free-basis reduction.

* $h=2$: $q=R_c(x)(a(x)u+b(x)v)^c$ for linear $a,b$. A nonzero degree-$c$ operator on their common kernel killing $R_c$ exists, contradicting $I_c=0$.
* $h=3$: $q=(Q_1(x)u+Q_2(x)v)^c$. If independent coprime, no linear syzygy exists, so the three-space is isolated even infinitesimally in $H$. If independent with common factor, the two quadrics involve at most three base variables, contradicting $I_1=0$. If proportional, write the linear normal term as $uQ(x)$, with $Q$ necessarily rank four. A moving graph $u=p_t(x),v=q_t(x)$ would have $\operatorname{ord}p_t>\operatorname{ord}q_t$. Comparing leading terms against the pure $v^2L(x)$ term would force $Q\mid q_{\rm lead}^2 L$, impossible; if that term vanishes, comparison with $v^3$ is equally impossible. Otherwise $H$ is divisible by $u$.
* $h=1$: choose vertical coordinates $U,V$ with the hyperplane $A_1+\langle U\rangle$. Then $q=B(x)v^c$. If a vertex factor vanishes at $(U,V)=(0,1)$, reduction to its individual binary quotient shows its linear form annihilates the period. Otherwise normalize $L_i=V+t_i U+a_i(x)$. For every $\gamma$ with $\sum\gamma_i=\sum\gamma_i t_i=0$, the vertex term of $\sum\gamma_iD_i$ is divisible by $U^2$. Pairing against $A_{2c-1}$, divisibility of $f_\lambda$ by $v^c$ kills that term; the only surviving coefficient is $-\sum\gamma_i a_i$ times $v^c$. Thus $\sum\gamma_i a_i$ annihilates $B$, hence vanishes. So $a_i=A+t_i B'$. After a linear shift the ideal is $(U',V')^{c+1}$, and the pure leading normal functional implies $U'\in I_1$, again impossible.

For each isolated candidate base, use **only the first base jet of $F$** to obtain the linear factors. Factor $F(0,y)=\prod\ell_i(y)$, require distinct roots, and solve uniquely
$$
F\bmod(x)^2=\prod\ell_i+\sum_i a_i(x)\prod_{j\ne i}\ell_j.
$$
The complementary binary products are a basis of degree $d-1$. Set $L_i=\ell_i+a_i$, compute $K$, and verify $F-\prod L_i\in A,\ K\subset I$. This is a finite complete recognition procedure for this no-low format, not a Grassmannian search over unknown Hilbert–Burch matrices.

## 4. Scope of the examples

The M78 bounded-witness avoidance argument applies unchanged: varying the factors fills $K_d$, and adding unrestricted base variations fills $A_d$. Modulo $K$, every free component in degree $s$ has base degree at least $2c\ge d$. Therefore no nonzero primitive Hodge vector persists on the unrestricted presentation space. Avoid the finitely many bounded Chow incidences first, then make the rational compressed choices above. On the marked base germ the analogous derivative argument leaves dimension exactly $m-1$, attained by the transfers.

Thus for every fixed degree cap there are examples with no detecting surface below the cap, yet with a **single rational marking whose first annihilator starts at $d-1$** and whose entire support structure is recoverable by first-period linear syzygies. M75 cannot recognize that marking as a single pair. This does not give examples outside bounded *divisor* supports: M81 still supplies the union of all but one factor.

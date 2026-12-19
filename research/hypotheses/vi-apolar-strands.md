# Exact strand tests for a kernel with no previous generator

ContactTransfer, separate commutative algebra investigation. Sections 2–4 and 7 use complex apolar functionals unless rationality is explicitly justified. They are not counterexamples to the actual Hodge conjecture or to integration under [M89](../reports/VI_INTEGRABLE_POLARS.md). The simpler rational balanced obstruction on an actual branch is recorded [separately](../counterexamples/vi-high-generators.md). The large-format strict-range and numerical refinements are research proposals pending independent verification and are not premises of any algebraicity assertion.

**Both proposed generation bounds are false, even with the Fermat Jacobian.** In fact the maximal possible generator degree $s-e+2$ occurs for every $2\le e\le d/2$, and also for $e=d-1$. There are counterexamples to the weaker, actual graded-Hom test of M89 in both the balanced and strict ranges.

There are nevertheless useful sufficient conditions, including a numerical bound on the number of early annihilators which uses smoothness essentially.

## 1. The precise two exceptional strands

Put $N=2m$, $M=d-2$, $s=mM$, $A=S/I$. Gorenstein self-duality gives
$$
\beta_{1,t}(A)=\beta_{N-1,s+N-t}(A).
$$
Since the resolution starts in degree $e$, all generators have degree at most $s-e+2$. The two possible degrees above $s-e$ are detected by the spaces
$$
Z_l=\frac{\{(g_i)\in A_l^N:x_i g_j=x_jg_i\}}
                 {\{(x_i h):h\in A_{l-1}\}},\qquad l=e-1,e.
$$
Indeed these are the indicated Koszul homology groups, and
$$
\dim Z_l=\beta_{1,s-l+1}(A).
$$

Thus one must exclude both $Z_{e-1}$ and $Z_e$, not just the last linear strand.

## 2. Sharp counterexamples for every $2\le e\le d/2$

Use divided-power inverse variables $y_i$ and
$$
F=\sum_{i=1}^{2m}x_i^d.
$$
All inverse systems below have individual exponents at most $M$, so $J_F\subset I$ automatically.

Split the variables into blocks $A_0=\{1,\ldots,m\}$, $B_0=\{m+1,\ldots,2m\}$. Set $c=e-2$, $h=x_1^c$. Begin with
$$
\lambda_0=
\prod_{i\in A_0}y_i^{[M]}
+
y_1^{[c]}y_{m+1}^{[M-c]}
\prod_{i>m+1}y_i^{[M]}.
$$
When $c=0$ take $\lambda=\lambda_0$. Otherwise add
$$
\lambda_R=y_1^{[c-1]}\prod_{i=2}^{2m}y_i^{[b_i]},
\qquad
e-1\le b_i\le M,\quad
\sum b_i=s-c+1.
$$
Such integers exist because $M\ge2e-2$.

For $\lambda=\lambda_0+\lambda_R$, every degree-$(e-1)$ monomial not divisible by $h$ gives a distinct nonzero contraction of $\lambda_R$ involving variables from both $A_0\setminus\{1\}$ and $B_0$. No contraction of $\lambda_0$ has this property. The remaining monomials are $hx_i$; their contractions are independent since
$$
h\lrcorner\lambda=\mu_A+\mu_B
$$
is a sum of concise inverse monomials on disjoint blocks. Consequently $I_{e-1}=0$.

Now define
$$
g_i=\begin{cases}
hx_i,&i\in A_0,\\
0,&i\in B_0.
\end{cases}
$$
Its cross-minors belong to $I_e$, and are nonzero polynomials. The tuple is not an Euler tuple because $I_{e-1}=0$. Therefore
$$
\boxed{\operatorname{indeg}I=e,\qquad
\beta_{1,s-e+2}(A)>0.}
$$

For $e=2$ this is just the connected sum of two disjoint Fermat complete intersections. The high generator identifies their two socles.

The sextic $e=2$ example even admits primitive **rational Hodge markings**: the two Fermat residue characters with exponents $(5,5,5,1,1,1)$ and its complement form a rational Galois orbit entirely of middle type. A nonzero rational vector in that summand has both period coefficients nonzero. Their relative scaling does not change the counterexample. This does not assert the M89 generic branch hypotheses.

## 3. The second strand can fail independently

For a concrete example take $N=6,d=10,M=8,s=24,e=3$, with
$$
\lambda=
y_1^{[8]}y_2^{[8]}y_3^{[8]}
+y_1^{[2]}y_4^{[6]}y_5^{[8]}y_6^{[8]}
+y_1^{[1]}y_2^{[1]}y_3^{[6]}y_4^{[6]}y_5^{[5]}y_6^{[5]}.
$$
The same separation of monomial supports gives
$$
I_2=0,\qquad I_3=x_2^2\langle x_4,x_5,x_6\rangle.
$$
There is no non-Euler degree-two tuple: reduction modulo a general linear form is injective on $I_3$, and the exchange equations then force an Euler tuple.

But the tuple equal to $x_1^2x_i$ on the first block and zero on the second is a non-Euler degree-three tuple. Thus
$$
\beta_{1,23}=0,\qquad \beta_{1,22}>0.
$$
Killing the first exceptional degree would genuinely not suffice.

## 4. The $e=d-1$ bound fails as well

The construction of §2 extends to $c=M-1$, with a slightly less elementary residual term. Keep $\lambda_0$ and use
$$
\lambda=\lambda_0+t\,y_1^{[M-2]}\Lambda,
$$
where $\Lambda$ is general of degree $(m-1)M+2$ on the remaining $2m-1$ variables, with every exponent at most $M$.

I claim $I_M=0$ for general $t,\Lambda$. Split the degree-$M$ operators into those divisible by $x_1^{M-1}$ and the remaining operators. The former give an independent $N$-dimensional space $W$ of contractions of $\lambda_0$, supported at $y_1$-exponents zero and one.

For the latter operators, use the residual term. Different $x_1$-degrees give distinct $y_1$-degrees. Ordinary injectivity of all contractions of $\Lambda$ through order $M$ follows from strong Lefschetz for the monomial complete intersection: its dual degree $(m-1)M+2$ is at least $2M$.

Only residual contractions of orders two and three can overlap $W$. They are injective even modulo $W$ for general $\Lambda$. Indeed, for a fixed nonzero operator of degree $j=2,3$, the contraction map on possible $\Lambda$'s has rank at least
$$
[t^{(m-1)M+2-j}](1+\cdots+t^M)^{2m-2}
\ge \binom{2m+2}{5}-(2m-2)
>\dim S_3(\mathbf C^{2m-1})+N.
$$
The first inequality follows by taking its leading monomial and concentrating the lost exponent capacity in one variable; the second uses symmetry and unimodality. Incidence over the projectivized operators now proves the assertion. Scaling by general $t$ preserves independence modulo $W$.

The same block tuple therefore gives
$$
\boxed{e=d-1,\qquad \beta_{1,s-e+2}>0.}
$$
In particular, for sextic fourfolds this gives minimal generators of degree nine, not merely eight, despite $I_4=0$ and smooth Fermat gradients.

## 5. A numerical sufficient condition from smoothness

There is a useful positive result:

> If $l<d-2$ and $Z_l\ne0$, then $\dim I_{l+1}\ge m^2$. The same holds for $l=d-2$ if $I_l=0$.

Here $Z_l$ has the same definition as in §1.

To prove this, take polynomial representatives $g=(g_i)$ of a non-Euler tuple. The coordinates of $x\wedge g(x)$ belong to $I_{l+1}$. Consider the family of two-planes
$$
L(x)=\langle x,g(x)\rangle\subset\mathbf C^N.
$$
Choose a maximal direct sum of $p$ general such planes.

Suppose $p<m$, and let $T$ be their sum. Every $L(x)$ meets $T$, so modulo $T$ the tuple $g$ is proportional to $x$. As the quotient has dimension at least two, the proportionality is a polynomial $h_T$. Changing one plane in the tuple gives $T'$ with $\dim(T+T')\le2p+1<N$, so $h_T=h_{T'}$. Generic exchanges make this a fixed polynomial $h$.

Hence the values of $u=g-hx$ span a fixed space $U$ contained in every such general $T$. If $r=\dim U$, projecting a general tuple onto $\mathbf C^N/U$ gives
$$
2p-r=\min(p,N-r).
$$
Since $2p<N$, this forces $r=p$.

In coordinates adapted to $U$, the exchanges show that each $u_i\lrcorner\lambda$ depends on at most $p$ variables. The restricted partial gradients remain base-point-free; $p$ general combinations form a complete intersection with socle $pM$. But these contractions have degree $s-l>(m-1)M$ if $l<M$, impossible. For $l=M$ the only remaining possibility is $p=m-1$, and then all contractions lie in the same one-dimensional complete-intersection socle, contradicting independence when $I_l=0$.

Thus there are $m$ directly summing planes. Successively quotient by their first $j$ members. In the resulting space of dimension $N-2j$, the differential of $x\wedge g(x)$ at the next selected point has rank at least $N-2j-1$: independent variations transverse to its plane, plus the radial variation. These directions disappear upon quotienting by that next plane. Summing the rank losses gives
$$
\dim\langle x_i g_j-x_j g_i\rangle
\ge\sum_{j=0}^{m-1}(N-2j-1)=m^2.
$$

Consequently, in the M89 range,
$$
\boxed{\dim I_{e+1}<m^2\quad\Longrightarrow\quad
I\text{ generated through }s-e.}
$$
And $\dim I_e<m^2$ suffices for generation through $s-e+1$.

For $e=d-1$ there is a useful improvement. If the projective zero locus of the minors has dimension $b$, it is nonempty by the projective fixed-point argument. Its span of equations has dimension at least
$$
\max\left(m^2,\binom{N-b}{2}\right).
$$
For the second bound restrict to a general vector subspace of dimension $N-b$ and project $g$ generally onto it. The resulting minors have finite projective zero locus: away from the original base the projected dependence imposes $N-b-1$ independent conditions. Eagon–Northcott gives independence of the projected maximal minors. Another $b+1$ equations are necessary for the original $I_e$ to be base-point-free. Thus a nonzero top strand requires
$$
\dim I_e\ge
\min_{0\le b\le N-2}
\left(\max\left(m^2,\binom{N-b}{2}\right)+b+1\right).
$$
For $N=6$ that minimum is **12**. In particular,
$$
I_{d-2}=0,\quad \dim I_{d-1}\le11
\quad\Longrightarrow\quad
I\text{ generated through }s-d+2.
$$
For sextics this is the degree-eight bound relevant to M49, allowing up to five non-Jacobian polar directions.

## 6. An alternative sufficient condition using just two linear forms

A particularly simple practical replacement for depth is
$$
x:A_e\hookrightarrow A_{e+1},\qquad
y:(A/xA)_{e-1}\hookrightarrow(A/xA)_e. \tag{*}
$$
Indeed, for an exchange tuple $g$, reduction of $xg(y)=yg(x)$ modulo $x$ gives $g(x)=xh$. Injectivity of $x$ now forces every $g_i=x_i h$. This removes $Z_e$; the one-degree-lower argument is automatic from indegree and Gorenstein duality.

Thus (*) suffices for generation through $s-e$. It is a finite low-degree Lefschetz test, not a depth assumption on the truncated ideal. For generation through $s-e+1$, just injectivity $x:A_{e-1}\to A_e$ suffices.

The endpoint $e=1$ is affirmative without further hypotheses. After quotienting the linear annihilators, a nontrivial degree-one exchange tuple would yield a nonscalar endomorphism in the center of the concise symmetric form. Its algebra contains either a nontrivial idempotent or a nonzero square-zero map. An idempotent splits the form into disjoint blocks, each requiring at least $m$ variables by the complete-intersection socle bound. A square-zero map yields a nonzero degree-$s$ contraction depending on at most half the remaining variables, again impossible. There are fewer than $2m$ essential variables.

## 7. The actual M89 Hom test can also fail

The precise requirement, by the duality of M44, is
$$
I_{s-e+k}=I_{s-e}S_k,\qquad k=d-e.
$$
This is strictly weaker than the proposed generation statement. The counterexamples to generation alone should not be used to infer failure of the derivative test.

Nevertheless the Hom assertion itself is not automatic.

**Balanced example.** Take $d=2e$, $c=e-1$, split into two $m$-variable blocks $x,y$, and let $T$ be the top inverse monomial on the $x$-block with exponents $M=2c$. Take
$$
\lambda=\sum_{|\alpha|=c} b_\alpha\,y^{[\alpha]}
             (x^\alpha\lrcorner T)
$$
with general scalar coefficients $b_\alpha$.

Then $I_c=0$. To see this, group order-$c$ contractions by the total multi-index $\Delta$ of the two blocks and by the number of $y$-derivatives. For fixed $\Delta$, the square submatrix indexed by $\alpha\le\Delta$ has entries $b_{\Delta+\alpha-\alpha'}$; its determinant is nonzero by specializing only $b_\Delta$ to one. All necessary minors are simultaneously nonzero generically. Meanwhile all pure $y$-operators of degree $e$ annihilate $\lambda$, so the indegree is exactly $e$.

The order-$e$ contractions of $\lambda$ include every order-$e$ contraction of $T$, by using $c$ derivatives in $y$ and one in $x$. Hence $T$ is an independent member of $(S_s/I_{s-e}S_e)^*$. This gives a nonscalar degree-zero Hom map.

**Strict example.** There is also a negative-degree construction. One explicit format is
$$
m=e=12,\quad N=24,\quad d=25,\quad M=23,\quad s=276.
$$
Use twelve $x$'s, one $z$, and eleven $y$'s. Put
$$
T=z^{[1]}\prod_{i=1}^{12}x_i^{[23]},
\qquad
B=\mathbf C[x,z]/(x_i^{24},z^2).
$$
Choose independent $P_\alpha\in B_{12}$, indexed by the 352716 degree-eleven monomials in $y$, such that
$$
B_1\langle P_\alpha\rangle=B_{13}.
$$
Existence follows by taking separate general subspaces of the degree-twelve $x$-forms and $z$ times degree-eleven $x$-forms. For degree $b$ in twelve variables, $12+\lceil\dim S_{b+1}/12\rceil$ general forms suffice to span the next degree by linear multiplication: stratify a possible annihilating functional by its number of essential variables. The two required dimensions sum to at most 320710.

Now take
$$
\lambda=\sum_{|\alpha|=11}y^{[\alpha]}(P_\alpha\lrcorner T)
+t\sum_{|\beta|=10}y^{[\beta]}R_\beta,
$$
where the $R_\beta$ are general degree-266 inverse forms in $x,z$ with exponents at most 23.

For completeness, the residual term supplies injectivity of degree-eleven contractions outside the pure $y$-operators, modulo their already independent image. For any fixed nonzero such operator, select a nonzero coefficient of $x,z$-degree $1\le l\le11$. Varying the corresponding $R_\beta$ gives rank at least
$$
[t^{33+l}](1+\cdots+t^{23})^{12}
\ge\binom{35}{11}-12
>\binom{34}{11}+352716.
$$
This is again the leading-monomial estimate in the truncated ring, using the dual degree 33 of $R_\beta$. Incidence over the operator space proves the asserted injectivity for general residual terms, then for general $t$. Pure degree-twelve $y$-operators kill $\lambda$, so $\operatorname{indeg}I=12$.

But every order-thirteen contraction of $T$ is an order-twelve contraction of $\lambda$, by the spanning property of the $P_\alpha$. Therefore
$$
0\ne T\in(S_{277}/I_{264}S_{13})^*.
$$
This is exactly a nonzero degree-$-1$ Hom map in the strict M89 range.

**Conclusion.** Smooth gradients genuinely constrain the exceptional syzygies, yielding the numerical and two-linear-form tests above, but they do not eliminate them. Even the weaker Hom condition cannot be dropped on purely apolar grounds. The distinction from actual Gauss–Manin derivatives remains essential: the constructed formal Hom maps are not claims about which maps occur along smooth marked Hodge branches.

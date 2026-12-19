# Residual closed four-form, mixed pole and non-determinantal cycles

JetCrossRef. Work over $\mathbf C$ in [the normalized horizontal lift](VI_HORIZONTAL_LIFT.md) with its grade-four residual ideal $P$, balanced degree $e$, $N=2n+2$, $d=2e\ge6$, original nonzero rational primitive Hodge marking and $J=(q_1,\ldots,q_m)$. Distinguish the sufficient closed-representative test from the weaker obstruction that is forced by the next actual pole. The nodal and explicit example extensions are separate arguments.

**I found a non-determinantal family satisfying all the proposed hypotheses, in every even degree $d\ge6$ and every $n\ge2$.** Its residual ideal is not the ideal of submaximal minors of *any* linear $d\times d$ matrix. The construction gives actual rational markings, explicit cycles, and polar rank five rather than four.

There is also a general construction using a closed Koszul four-form. It proves algebraicity for arbitrary residual $P$ when the codimension-four singular components of $E$ are generically nodal. More generally the two-pole hypothesis supplies a specific obstruction equation for this construction, with finite sufficient lifting tests.

I have not proved that the obstruction equation always lifts for arbitrary nonreduced $P$.

## 1. General replacement for the determinant: a closed Koszul four-form

Use $m=N-4=2r$, $d=2e$, and write the recovered splitting as
$$
F=E+\tfrac12q^tCq,\qquad C=C^t\in\operatorname{GL}_m(\mathbf C).
$$
The matrix $C$ is the inverse of the recovered mixed-moment matrix.

Let $K_E^\bullet=(\Omega_S^\bullet,dE\wedge-)$, grading differential forms by total weight, with each $dx_i$ of weight one.

Since $(\partial E,q)$ contains $(\partial F)$, and $(\partial E)\subset P$, the gradient ideal of $E$ has height exactly four. Compare the Koszul complex on the partials of $E$ with the free resolution of $S/P$. The degree-four component of the dual comparison produces a four-form
$$
\chi\in\Omega^4_{2d},\qquad dE\wedge\chi=0.
$$
Its coefficients have degree $2d-4$. Its cohomology class is canonical up to scale: it is the image of the generator of
$$
\operatorname{Ext}^4_S(S/P,S)_{-2d}
\longrightarrow
H^4(K_E)_{2d}.
$$
Indeed $H^4(K_E)$ is the first nonzero Koszul cohomology and identifies, with the grading adjustment, with the canonical module of the gradient quotient. The change-of-rings spectral sequence identifies its submodule annihilated by $P$ with $\operatorname{Ext}^4_S(S/P,S)$.

Tensor the resolution of $S/P$ with the Koszul resolution of $q$. Comparison with the Jacobian resolution of $F$ gives the polynomial
$$
H\,dx_1\cdots dx_N
=\chi\wedge dq_1\wedge\cdots\wedge dq_m                 \tag{1}
$$
times the nonzero scalar $\det C$. The top-Ext comparison is injective because the two quotients are Artinian. Consequently $H$ is nonzero in $R_F$, and
$$
(J_F:H)=P+J.
$$
Thus (1) is the given marking’s middle Jacobian representative up to scale, independently of any determinant presentation.

### The closed-form criterion

It suffices that the canonical class have a representative satisfying
$$
\boxed{d\chi=0.}                                      \tag{2}
$$

Here is why (2) produces cycles, not just a formal identity in a Jacobian quotient.

Vary the $q_a$ freely with $E,C$ fixed. On the smooth parameter open take the primitive residue
$$
b(q)=\operatorname{Res}_{F(q)}
\frac{\iota_{\rm Euler}(\chi\wedge dq_1\wedge\cdots\wedge dq_m)}
     {F(q)^{n+1}}.
$$
For the variation $\dot q_a=U$, differentiating the numerator and denominator gives an exact form, by
$$
dE\wedge\chi=0,\qquad
dF\wedge\chi\wedge dq_{\widehat a}
=(-1)^{a-1}(Cq)_a\,\chi\wedge dq_1\wedge\cdots\wedge dq_m .
$$
The exact primitive uses $U\chi\wedge dq_{\widehat a}/F^{n+1}$, with the corresponding orientation sign. Its weight is zero, so contraction with the Euler field preserves exactness in projective de Rham cohomology. Therefore $b(q)$ is a **single-valued flat section**.

Although this residue may have higher Hodge components, the fixed-part theorem makes its $(n,n)$-component invariant as well. At the supplied point that component is a nonzero multiple of $a$. Thus the rational marking itself is invariant.

Split $C$ into hyperbolic pairs and fix the first members $M_1,\ldots,M_r$. At general factors the support $V(E,M_1,\ldots,M_r)$ has dimension $n+1$. Use the square translates
$$
F+\sum_i t_iM_i^2.
$$
They are part of the preceding factor family. The incidence is smooth along the base because the first derivatives there do not change, and off the base it is an affine bundle over the ambient complement. The argument of [M89 §4](../reports/VI_INTEGRABLE_POLARS.md) therefore gives support of $a$, modulo the ambient class, on $V(E,M_1,\ldots,M_r)$. A rational Hodge preimage on resolutions has codimension at most one, so Lefschetz $(1,1)$ supplies actual divisors and hence $n$-cycles.

For an exceptional initial factor tuple, take a curve in the smooth factor open through it with general point satisfying the dimension condition. The marking is flat throughout. The countable proper Chow-space argument supplies a dominating component representing the flat class after a fixed denominator; specialization gives the cycle on the original smooth fiber.

No matrix factorization of $E$, prior cycle, or smoothness of the marked Hodge germ is required by this criterion.

## 2. What the supplied next pole proves about closedness

The actual mixed identities imply the following necessary lifting condition:
$$
\boxed{
[d\chi]=0\quad\text{in }H^5(K_E^\bullet\otimes S/J)_{2d}.
}                                                       \tag{3}
$$
This uses the actual next pole and is stronger than merely having a degree-four Koszul cycle.

Normalize (1) to match $a$ in its middle graded piece. At the central fiber subtract a residue with numerator $B\in S_{s-d}$ and denominator $F^n$ so that the resulting class $\widetilde b$ equals the actual $a$, including its higher filtration correction. Keep $B$ fixed under factor variations.

The derivative calculation above, without assuming $d\chi=0$, shows that $\nabla_{a,U}\widetilde b$ belongs to $F^n$, with middle numerator
$$
U\left[(-1)^a d\chi\wedge dq_{\widehat a}
+n(Cq)_aB\,dx_1\cdots dx_N\right].
$$
At every nearby tuple its middle functional annihilates $P$ and the moving $q_i$, by the resolution comparison. Differentiate these identities at the given tuple. For $P$ the differentiated denominator vanishes by $\Phi(JP)=0$; for $q_i$ the differentiated numerator cancels it by $\Phi(q_iq_j\,\cdot)=(C^{-1})_{ij}\lambda$. Thus the derivative’s middle functional again kills $P+J$. It is proportional to $\lambda$.

In fact the displayed bracket is zero modulo $J_F$. Otherwise all its degree-$e$ multiples span at most the line $\mathbf C H$. Choosing a monomial multiple giving a nonzero result and exchanging its last variable forces all linear multiples of $H$ to be proportional. That contradicts $I_1=0$. The Jacobian socle pairing eliminates the possibility that all degree-$e$ multiples vanish while the bracket is nonzero.

To interpret the resulting identities, introduce exterior generators $\vartheta_1,\ldots,\vartheta_m$ for $q$, and use the combined Koszul differential
$$
\left(dE+\sum_aq_a\vartheta_a\right)\wedge-.
$$
The class of $d\chi\wedge\vartheta_1\cdots\vartheta_m$ computes the left side of (3). Substitute
$$
\vartheta_a\longmapsto \vartheta_a+\sum_b C_{ab}dq_b.
$$
The differential becomes the combined Koszul differential for $(\partial F,q)$. Since $\partial F$ is regular, project to its top cohomology $R_F$. The surviving one-$\vartheta$ coefficients are the cofactor combinations of the preceding bracket equations; they equal a common scalar times $q_bB$. This is a Koszul boundary, proving (3).

For example, the following two **finite** conditions complete the construction:
$$
\begin{gathered}
H^5(K_E)_{2d}\longrightarrow H^5(K_E\otimes S/J)_{2d}
\quad\text{injective},\\
H^5(K_E)_d=0.
\end{gathered}                                          \tag{4}
$$
Then $d\chi=dE\wedge\phi$, where $\phi\in\Omega^4_d$. Differentiating gives $dE\wedge d\phi=0$. The second test forces $d\phi=0$, since boundaries in that weight would come from four-forms of weight zero. The homogeneous Poincaré lemma writes $\phi=d\tau$, and
$$
\chi'=\chi+dE\wedge\tau
$$
is the required closed representative. One can instead solve directly for $\tau$ in this last equation. This is a linear computation on the recovered polynomials.

A separate automatic case is worth recording. **Every constant polar-kernel vector of $E$ kills every generator of $P$ literally.** Indeed if $\partial_vE=0$, then
$$
\lambda((\partial_vp)R)=\Phi((\partial_vF)pR)=0
$$
for $p\in P_{d-1}$. Hence $\partial_vp=\sum q_a B_{ap}$, $\deg B_{ap}=e-2$. Differentiating each linear relation among the $p$’s shows that $\sum L_pB_{ap}=0$ modulo $P$ by regularity of $q$ there: its degree $e-1$ is below the first Koszul syzygy degree. These are literal equalities, as $P$ starts in degree $d-1$. Therefore $p\mapsto B_{ap}$ defines a negative-degree map $P\to S$, necessarily zero. In particular if $E$ has polar rank four the recovered ideal really is an extension from four variables, and M75 applies. The rank-five examples below are the first possible departure from this case.

## 3. A broad automatic case: generically ordinary transverse nodes

Suppose every codimension-four singular component of $V(E)$ is generically reduced with nondegenerate transverse Hessian. Higher-codimension singularities are allowed. Then the closed-form criterion holds automatically.

Here is a proof via general threefold sections. Take $L=\mathbf P^4$ general and $Y=V(E)|_L$. The threefold $Y$ has only nodes. For its gradient Koszul complex, graded local duality gives
$$
\dim H^4(K_{E|L})_{2d}
=h^1(\mathcal I_{\operatorname{Sing}Y}(2d-5))
=b_4(Y)-1.
$$
The first equality uses $\operatorname{Ext}^4$ in internal degree $-2d$ over five variables, and the second is the nodal defect formula [B1](../proofs/phase3-betti.md).

These defect directions are represented by Weil divisors: on the point resolution the extra fourth homology comes from divisor classes by Lefschetz $(1,1)$, since the resolution has $h^{2,0}=0$. Their local link vectors modulo the ambient class are independent. By [Ravindra–Srinivas, Theorem 1](https://arxiv.org/pdf/math/0511134#page=1), these divisors lift to Weil divisor classes on $V(E)$, which is normal because its singular locus has codimension at least three within it.

For each lift take a graded maximal Cohen–Macaulay syzygy of its divisorial module on the affine cone, and an associated graded matrix factorization $\delta^2=E$. This only uses the length-one free resolution over the polynomial ring of the maximal Cohen–Macaulay module: multiplication by $E$ factors through its presentation matrix, giving the companion matrix.

The four-form
$$
\gamma_\delta=\operatorname{str}((d\delta)^4)
$$
has weight $2d$, is closed, and satisfies $dE\wedge\gamma_\delta=0$. The last assertion follows by expanding the supercommutator of $\delta$ with $(d\delta)^5$, using $\delta\,d\delta+d\delta\,\delta=dE$, and taking the supertrace.

The local check of independence is important. At an ordinary node discard contractible summands; on the remaining fiber the four first derivatives of the differential satisfy the Clifford relations of a nonsingular quadratic form in four variables. The graded complex Clifford algebra has two simple graded modules, interchanged by parity. The supertrace of their alternating fourfold derivative products is nonzero with opposite signs, so the value of $\gamma_\delta$ measures their multiplicity difference. This is also the first Chern link coordinate, up to a common nonzero scalar and orientation at that node: in Morse coordinates the scaling $\delta(tu)/t$ deforms the minimal factorization to its linear part through factorizations of the same quadric on the punctured cone. The elementary linear spinor model is the two-by-two determinant; its cokernels give opposite ruling classes on the quadric link. The initial syzygy replacement changes the divisor class only by a sign and ambient classes.

Consequently the restrictions of these closed four-forms span $H^4(K_{E|L})_{2d}$ by the dimension calculation above.

Choose a linear combination matching the restriction of the canonical $\chi$ there. It vanishes at the nodes coming from codimension-four components outside $V(P)$. The local Clifford multiplicity difference is locally constant up to orientation on the ordinary transverse stratum, so this combination vanishes generically on every such extra component. On the components of $P$, the gradient ideal and $P$ coincide generically by the transverse Hessian assumption.

The combined Koszul class is therefore annihilated by $P$ globally: the first nonzero Koszul cohomology has no submodule supported in higher codimension, as seen by choosing four regular general partials and identifying this cohomology with a submodule of the resulting CI quotient. It is nonzero on the $P$-components, since there the original comparison class is the local generator. Its membership in the one-dimensional weight-$2d$ piece annihilated by $P$ proves that it is a closed representative of the required class up to scalar.

This argument requires neither the determinant format nor the assertion that the *whole* singular locus equals $V(P)$.

## 4. An independent, elementary recognition theorem for sums of two products

There is an easier cycle construction useful even for highly nonreduced residual components.

Suppose the recovered $E$ is
$$
E=\prod_{i=1}^d L_i+\prod_{j=1}^d K_j,
$$
with linear factors, and the recovered $P$ contains
$$
K=\left(\prod_{h\ne i}L_h,\ \prod_{h\ne j}K_h\right)_{i,j}.
$$
No disjoint variable blocks are required. Then every primitive rational Hodge marking annihilating $K+J$ is a rational combination of the explicit complete intersections
$$
\boxed{V(L_i,K_j,M_1,\ldots,M_r)\subset X.}             \tag{5}
$$

Indeed $\partial F\subset K+J$, so this ideal is irrelevant-primary. Each product-omission ideal has height two, and has the Hilbert–Burch resolution with $d$ generators in degree $d-1$ and $d-1$ relations in degree $d$. Tensoring both resolutions and the Koszul resolution of $q$ is exact by the expected heights and Cohen–Macaulayness. The quotient has top degree $s$ with multiplicity $(d-1)^2$.

For one product, put $D_i=\prod_{h\ne i}L_h$. The Hilbert–Burch columns are $L_i e_i-L_d e_d$, $i<d$. Comparison with the quotient by $(L_i,D_i)$ sends the generator $e_i$ to the $D_i$-generator and sends $e_h$, $h\ne i$, to $\prod_{\ell\ne h,i}L_\ell$ times the $L_i$-generator. On the last free module its row is the $i$-th coordinate row for $i<d$, and minus the all-ones row for $i=d$. Tensor the two comparisons. Thus the first $(d-1)^2$ complete-intersection traces form a basis of the top dual of $S/(K+J)$.

By the actual complete-intersection period formula [Villaflor Loyola, Theorem 1.2](https://arxiv.org/pdf/1812.03964#page=2), these are precisely the period lines of (5), with a common normalization after compatible Jacobian orientations. Primitive residue injectivity gives the asserted span; rationality follows by linear algebra in rational Betti cohomology.

This is a finite test and reconstruction distinct from M91.

## 5. Explicit non-determinantal residual ideals

Here is a family showing that the preceding theorem genuinely exceeds determinantal recognition.

Write $X=(u,v)$, $Y=(s,t)$, and introduce $z$, followed by $N-5$ unused variables. Set $c=d-2$. Choose a squarefree binary product
$$
G(Y)=\prod_{j=1}^{d-1}K_j(Y)
$$
and let $Y_j$ be its root directions, normalized by a fixed linear form $\ell(Y_j)=1$.

For $j=1,\ldots,d-1$, put
$$
a_j=\min(j,d-j),
\qquad
v_j=\sum_{h=1}^{a_j}b_{jh}\operatorname{ev}_{X_{jh}}
\in\mathbf C[X]_c^*,
$$
with general points and weights. Denote their binary apolar ideals by $I_j$, and put
$$
\nu=\sum_j v_j\otimes\operatorname{ev}_{Y_j}^{\,c-1},
\qquad I_*=\operatorname{Ann}\nu\subset\mathbf C[X,Y].
$$
The superscript records the degree of evaluation. Define
$$
\boxed{
P=I_*S\ \cap\
\bigcap_{j=1}^{d-1}(I_j,K_j,z)S.
}                                                       \tag{6}
$$
Take
$$
E=f_d(X)+zG(Y)
$$
with $f_d$ any squarefree binary product. Then $\partial E\subset P$. Indeed $P$ contains
$$
K=(u,v)^{d-1}+
\left(G,\ zG/K_1,\ldots,zG/K_{d-1}\right),
$$
which is exactly the two-product omission ideal of §4.

### 5.1. Proof of the compressed Gorenstein resolution

First omit the unused variables. The ring of (6) is a saturated union of disjoint fat points in projective four-space and is Cohen–Macaulay of dimension one. The parameter $\tau=z+\ell(Y)$ is regular.

Modulo $\tau$, the ideal is contained in the annihilator of
$$
\lambda_0=\sum_jv_j\otimes\operatorname{ev}_{Y_j}^{\,c},
$$
a functional of bidegree $(c,c)$. To see this use the separate $X,Y,z$ grading. A term of $z$-degree zero vanishes under the functional by the point ideals $I_j$. For a term $z^k H$ with $k\ge1$, multiply $H$ by $\ell^{k-1}$ and apply $\nu$; this is zero by $I_*$, and equals the desired substituted evaluation up to $(-1)^k$.

The middle catalecticant of $\lambda_0$ is generically perfect. For the complementary spaces of bidegrees $(i,c-i)$ and $(c-i,i)$, put $b=\min(i+1,c-i+1)$. The available numbers of evaluations in the rows satisfy
$$
\sum_j\min(a_j,b)=b(d-b)=(i+1)(c-i+1).
$$
The indicated subset interpolates both spaces for general $X_{jh}$. For either space separately, assign its row points cyclically among $i+1$ distinct $X$-values so each value appears $c-i+1$ times and never twice in one row. Ordinary interpolation in $Y$, then in $X$, proves independence. The two interpolation opens intersect. The coefficient of the product of the selected weights in the catalecticant determinant is the product of the two evaluation determinants. Intersect the finitely many nonvanishing opens.

Hence $\operatorname{Ann}\lambda_0$ has compressed length
$$
D=\frac{d^2(d^2-1)}{12}
=2\binom{c+3}{4}+\binom{c+3}{3}.
$$
On the other hand the fat point at $z\ne0$ has socle degree $2c-1$ and length at most $2\binom{c+3}{4}$, the compressed bound in four variables. The other points have binary apolar lengths $a_j(d-a_j)$, summing to $\binom{c+3}{3}$. Thus the total length is at most $D$.

The preceding ideal containment forces equality throughout. The parameter reduction is exactly $\operatorname{Ann}\lambda_0$. Therefore $P$ is Gorenstein of height four, and the usual self-dual compressed resolution argument gives exactly
$$
0,\ d-1,\ d,\ d+1,\ 2d
$$
with ranks $1,d^2,2d^2-2,d^2,1$. Adjoining the unused variables preserves this resolution.

### 5.2. Proof that $P$ is not determinantal

Suppose otherwise, and restrict the proposed matrix to the five displayed variables. At each point
$$
p_j=[0:Y_j:0]
$$
the local ideal is the CI $(K_j,z,I_j)$. The matrix has corank exactly two there: corank at least three would make every submaximal minor vanish to order at least two, whereas the local ideal contains linear parameters. Thus its determinant $H$ belongs to the square of the local ideal and induces a **nondegenerate quadratic form on its four minimal conormal generators**, by the two-by-two Schur complement. Also $\partial H\subset P$.

I show that these requirements are incompatible for general choices in (6).

**First**, the pure binary part $h=H(X,0,0)$ must vanish. Restriction at each $Y_j,z=0$ and extraction of the $X$-degree $d$ part give
$$
h\in\bigcap_j(I_j^2)_d.
$$
This intersection is generically zero. For a specialization take $I_e=(u^e,v^e)$, realized by the binary central monomial functional, which is a sum of $e$ evaluations. Then $h$ belongs to the span of $u^{2e},u^ev^e,v^{2e}$. The degree-$(e-1)$ generators of $I_{e-1}$ and $I_{e+1}$ must each divide $h$. Choose their roots to include three distinct values of $u^e/v^e$. A quadratic in that ratio cannot vanish at all three.

**Second**, no term $zW_{d-1}(X)$ is possible. Its $X$-derivatives belong to $(I_*)_{c,0}$. This is a one-dimensional kernel, generated generically by a binary form which is not a pure power. Indeed the $v_j$ are a basis by the preceding compression calculation, the evaluations in degree $c-1$ have a single relation with all coefficients nonzero, and independently rescaling the $v_j$ makes the kernel line general. Two proportional derivatives of a nonzero binary form require that form to be a power. Thus $W=0$.

**Third**, no term $z^2W_c(Y)$ is possible. Differentiating in $Y$ would put its coefficients in $(I_*)_{0,c-1}=0$, since the $v_j$ are independent.

**Fourth**, there is no term $zB(X,Y)$ of $X,Y$-bidegree $(1,c)$. Write $L_1',L_{d-1}'$ for the distinct linear annihilators of the two rank-one functionals $v_1,v_{d-1}$. From $\partial_zH\in P$, the evaluations $B(X,Y_j)$ vanish for all other $j$, and the remaining evaluations are multiples of these two linear annihilators. Hence
$$
B=\alpha_1 L_1'G/K_1+\alpha_{d-1}L_{d-1}'G/K_{d-1}.
$$
The condition $\partial_YB\in I_*$ says the two coefficients multiply the two tensors
$$
\sum_j d(G/K_i)(Y_j)\otimes (L_i'\mathbin{\lrcorner}v_j),
\qquad i=1,d-1,
$$
to give zero. These tensors are generically independent. Scale one nonendpoint $v_j$ by a large parameter. In the leading terms both first factors are nonzero and the two second factors are independent since $I_{j,1}=0$. Thus both coefficients vanish.

All four requirements are nonempty open conditions on the same irreducible evaluation parameter space, so they hold simultaneously.

Now work at $p_1$, where the four minimal local generators can be written
$$
L_1'(X),\quad T(X)^{d-1},\quad K_1(Y),\quad z.
$$
The second row of the determinant’s putative conormal quadratic form can pair only with the third generator: its pairing with the first vanishes by the pure binary calculation, its square exceeds degree $d$, and its pairing with $z$ vanishes by the second calculation. The fourth row likewise can pair only with the third generator, by the second, third, and fourth calculations. These rows are dependent, contradicting nondegeneracy.

This excludes **every** linear determinantal presentation of $P$, not just a selected candidate.

### 5.3. Actual rational Hodge markings and the mixed-pole test

Choose the data above over $\mathbf Q$, possible by Zariski density in the evaluation parameters, and take $f_d$ split over $\mathbf Q$. Choose general paired degree-$e$ factors $q$.

The projective singular locus of $E$ is supported on precisely the components used in (6). General $q$'s miss it simultaneously; away from the common zero locus of the $q$'s, arbitrary variation of a partner supplies first jets. Thus smooth $F$ form a nonempty open.

The quotient $S/(P+J)$ is Artinian Gorenstein of socle $s$. Its top trace is a linear combination of the complete-intersection traces of §4. The coefficients can be chosen rationally **and independently of $q$**: before adjoining $q$, compare the last free modules of the resolutions for $K\subset P$. They have the same last shift $2d$, so the comparison is a constant row over $\mathbf Q$. Tensoring with the Koszul resolution of $q$ leaves that row unchanged. The compatible complete-intersection residue normalization in §4 gives the corresponding rational combination of the cycles (5). Its period ideal is exactly $P+J$.

Varying the factors preserves this same combination of moving cycles. Differentiating the middle-period identities gives
$$
\Phi(q_aPS)=0,\qquad
\Phi(q_aq_bR)=(C^{-1})_{ab}\lambda(R),
$$
and hence the full required $\Phi(JI^2)=0$.

Finally the recovered polar map modulo $J$ has rank five: the five nonzero derivatives of $f(X)+zG(Y)$ are independent, and $P_{d-1}\cap J_{d-1}=0$ by regularity and the resolution. Thus the example is not merely a disguised four-variable cylinder. The canonical mixed-moment recovery of $P_{d-1}$ in M91 also rules out substituting a different determinantal residual ideal satisfying the same hypotheses.

**Conclusion.** The determinant format is genuinely too narrow even at the level of the recovered ideal. The two-product construction provides explicit non-determinantal cycles in all required degrees and dimensions. The closed-four-form construction additionally handles the generically ordinary transverse case without a product ansatz. For the completely general nonreduced residual problem, the remaining unresolved step is lifting (3) to a closed representative; the given next-pole identities establish (3), not automatically that stronger assertion.

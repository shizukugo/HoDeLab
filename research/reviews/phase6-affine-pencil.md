# M100–101 · Square-root monodromy, branch uniformity and a shorter proof in strict degree

JetCrossRef. The last paragraph on one-node incidence avoids the need for a spectral calculation for strict-degree supports. The spectral calculation remains necessary here for the balanced case.

**Verdict: correct.** M100 removes multiplier tangency. I found no gap in the affine comparison, middle differential, singular-pencil reduction, or passage to rational Hodge monodromy. There is also a stronger consequence: **if the kernel in (A) has dimension at least two, the fourfold conclusion holds in every even degree, with no condition on the residual double covers.**

### 1. Affine comparison

Let $m=d-1$. A representative $p_0$ of $C\in A_s^*$ satisfies $gp_0\in J_F$ by the perfect pairing between degrees $s+e$ and $s-e$. Thus $gp_0=\sum V_iF_i$, with $\deg V_i=s-e+1$.

The Koszul comparison is correct, including its naturality. To make that completely explicit, fix $K=K(F_1,\ldots,F_N,g)$. Each positive Koszul homology module has finite length, so the hyper-Ext spectral sequence has only the row $\operatorname{Ext}^N$ nonzero. Consequently
$$
H^N\operatorname{Hom}_S(K,S(-N))
=\operatorname{Ext}^N_S(A,S(-N))
$$
canonically. The inclusion of the regular-sequence Koszul complex for $\nabla F_t$ sends its $i$-th basis vector to $e_i+2tg_i e_{N+1}$ in $K$. Under exterior duality the cochain for $(V_1,\ldots,V_N,-p_0)$ restricts to the determinant of this relation and those $N$ columns, namely $\pm(p_0+2t\sum V_i g_i)$, with fixed sign. The induced Ext map is the dual of $R_t\twoheadrightarrow A$. This is exactly the required identification of the functional, not merely equality up to a varying scalar.

**Simplification of the normalization:** Euler gives
$$
F_{t,i}=\frac1{d-1}\sum_j F_{t,ij}x_j.
$$
Compare the regular Koszul complexes of $\nabla F_t$ and the coordinate variables. The image of the residue-field dual generator under $\operatorname{Ext}^N(\mathbf C,S(-N))\to\operatorname{Ext}^N(R_t,S(-N))$ is $\det\operatorname{Hess}(F_t)/(d-1)^N$. Thus the natural trace takes the Hessian to $(d-1)^N$, without a separate residue-normalization assertion. [Villaflor Loyola, Proposition 5](https://arxiv.org/html/1812.03964v4#Thmprop5) supplies precisely the remaining fixed cup constant.

### 2. Differential and singular pencil

The induction in §1 is valid: its differentiated lower identity is $D_{j-1}(g^2R)=0$, and the correction term $D_{j-1}(g\dot gR)$ vanishes by the induction hypothesis and (A).

The middle numerator in §3 is exactly
$$
2\sum V_i g_i-\sum\partial_i(gV_i)
=\frac12p'_t-g\operatorname{div}V .
$$
The correction between the actual holomorphic flat Hodge vector and the chosen residue lift belongs to $F^{n+1}$. Its derivative contributes only a multiple of $g^2$ in the middle graded piece, annihilated by every $D\in E$. Thus (1) follows without differentiating a nonholomorphic Hodge splitting.

For §4, a particularly short proof of total isotropy uses two independent indeterminates. For polynomial kernel vectors $r(t),q(u)$, both
$$
r(t)^TB_tq(u)=r(t)^TB_uq(u)=0.
$$
Subtract and divide by $t-u$; every coefficient pairing under $B_1$, then $B_0$, vanishes. Also $B_tR=B_1R=U^\circ$ follows by backward recursion, even at fixed $t$. Over $\mathbf C(t)$ this proves regularity on $U/R$ exactly as stated. The scalar recurrence for $b_i$ is correct, including its boundary at zero.

At a regular smooth base value, the projection to $U/R$ is injective on the real span of the monodromy translates: a zero image implies zero cup norm, impossible for a nonzero real primitive Hodge class. Intertwining and this injectivity suffice to transfer all commuting-involution identities from the quotient to the rational monodromy span. A branch over a smooth member acts trivially there, and each contributing finite branch is therefore singular. Jordan blocks introduce no additional character. The geometry in §5 applies.

### 3. Stronger simultaneous splitting and all-degree theorem

Write
$$
H=\{g\in S_e:gS_{s-e}\subset(W)_s\}.
$$
At the fixed general fiber, M100 applies to every nonzero $g\in H$. For each $g$, its monodromy gives a decomposition into nonzero rational primitive Hodge vectors $\alpha_i$, including the invariant component if nonzero. Each satisfies a graph identity
$$
F+gU+\tfrac12c_i U^2
$$
preserving $\alpha_i$, where $c_i=0$ for the invariant component. The latter follows from fixed support; for the others use M99 §4.

There are only finitely many possible decompositions at this fiber. Indeed every monodromy translate of the original marking is a rational Hodge vector with fixed denominator and fixed norm, hence belongs to a finite set in the definite primitive Hodge lattice. Every nonzero sign component is half a difference of two such vectors, and the components are orthogonal. The invariant remainder also has only finitely many possibilities.

Consequently one fixed decomposition occurs for a Zariski-dense subset of $H$. For each of its components choose $R_i\in S_s$ with $\lambda_i(R_i)\ne0$, and put
$$
\theta_i(g)=\frac{\Phi_i(g^2R_i)}{\lambda_i(R_i)}.
$$
This is a homogeneous quadratic form on $H$, agreeing with $c_i$ on that dense subset by differentiation of the corresponding graph identity.

Every Taylor coefficient of the graph Hodge equations for
$$
F+gU+\tfrac12\theta_i(g)U^2
$$
is polynomial in $g$. Therefore the identity holds for **all** $g\in H$, with the same rational decomposition. In fact polarization gives the full multigraph: for a basis $g_j$ of $H$, independently vary $U_j\in S_e$ in
$$
F+\sum_j g_jU_j+
 \frac12\sum_{j,k}\theta_i(g_j,g_k)U_jU_k .
$$
To justify polarization, the order-$l$ single-graph moment is a functional on $S_{K+le}$ tested against $U^lR$; such products span the full test space. Extract its coefficients in $g=\sum z_jg_j$, then substitute the independent $U_j$.

If $\dim H\ge2$, each $\theta_i$ has a nonzero complex isotropic vector $g_i$. The individual components therefore persist on $F+g_iS_e$, so M89 gives support modulo ambient on $X\cap V(g_i)$. For fourfolds this gives algebraicity by Lefschetz $(1,1)$, in **every even degree**. The isotropic directions need not coincide. For higher dimensions the same reasoning works whenever each component admits a totally isotropic subspace cutting the required codimension.

### 4. Strict-degree variant

For $0<a<d/2$, the analogous condition $gS_{s-a}\subset(W)_s$ gives a full Hodge system $F+g^2S_{d-2a}$ by the same induction, replacing $g^{2j}$ with $g^{2j}h^j$ for arbitrary fixed $h\in S_{d-2a}$.

No spectral argument is necessary now. Set $m=d-2a\ge1$. Off $g=0$, the system $g^2S_m$ separates first jets. The incidence of a singular point and a parameter is smooth irreducible of dimension $\dim S_m-1$, proper over parameter space since there are no singularities on $g=0$. Either the discriminant has codimension at least two, or the incidence projection is generically finite and generically étale onto a hypersurface. In the latter case its differential implies the Hessian at a general singular point is nonsingular. The discriminant tangent hyperplane equals the kernel of evaluation there; distinct singular points would give distinct hyperplanes since degree-$m$ Veronese separates points. Hence the general discriminant member has precisely one ordinary node. M89’s meridian argument and affine-bundle support argument now apply even for $m=1,2$. This proves fixed support and full linear propagation in the strict range without multiplier tangency, including odd-degree fourfolds.

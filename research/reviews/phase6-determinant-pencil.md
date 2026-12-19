# M100–101 · Independent comparison and determinant discriminants

FiveFano. The multivariable discriminant refinement is a separate proof; [the basic multigraph theorem](../reports/VI_SATURATED_SUPPORT.md) needs only the single-pencil comparison and local uniformity. The last, nonsquare example concerns a different assertion.

**M100 passes the audit.** The comparison, singular-pencil reduction, rational monodromy argument and geometric lifting are valid. There is a stronger multivariable conclusion: **if the moving test (A) has dimension at least two, the fourfold assertion holds in every even degree**, including the cone case.

## 1. Audit of the existing proof

- **Differentiation.** The induction is correctly indexed: the identity differentiated at step $j$ is $D_{j-1}(g^2R)=0$. Its numerator derivative is $2jD_{j-1}(g\dot gR)$, which vanishes by the previous step. The constant-rank moving hypothesis is essential here.
- **Comparison.** The Koszul argument is sound. For the list of $N+1$ elements of grade $N$, Koszul cohomology in degree $N$ identifies naturally with $\operatorname{Ext}^N(A,S)$: the positive Koszul homology modules have finite length, hence their lower Ext groups vanish. Projection of a homological degree-one cycle to its final coefficient is the dual comparison with the complete intersection of partials. The shear is graded and determinant one, so fixes the orientation and canonical-module element. The Hessian normalization is correct; [Villaflor Loyola, Proposition 5](https://arxiv.org/html/1812.03964v4#Thmprop5) gives precisely a constant depending only on dimension and degree times the normalized CI trace.
- **ODE.** The numerator calculation gives $p'_t/2-g\,\mathrm{div}(V)$ exactly. A correction in $F^{n+1}$ contributes only its Higgs derivative, annihilated by the fixed $g$-quotient. Thus there is no differentiation of a nonholomorphic splitting.
- **Singular pencil.** The recursion for the polynomial kernel vector gives $B_0r_i=-B_1r_{i-1}$ and the final $B_1r_k=0$. The backward recursion indeed gives $B_tR=\operatorname{Ann}(U)$ over $\mathbf C(t)$. The quotient pencil is regular. The argument using definiteness requires only injectivity on the **real** span of the continued Hodge vectors, not on its complexification. This suffices to transfer the involution and commutativity identities to the rational monodromy representation.
- **Geometry.** The affine-bundle complement and lowest weights justify support for the invariant component. In the sign case the compactification is birational to the stated double cover; its graph fibers avoid the singularities. The difference between the compactification restriction and graph restriction is supported on the fixed $V(F,g)$, hence is constant under the two graph continuations. Subtracting at opposite signs is valid.

No substantive correction is needed.

## 2. Simultaneous quadratic propagation

Let $G=(g_1,\ldots,g_r)^t$ be a local moving basis of the kernel in (A), evaluated at the chosen point. Consider the entire affine family
$$
F_Q=F+G^tQG,\qquad Q\in\operatorname{Sym}_r.
$$

The original marking remains Hodge throughout its smooth locus, and **all the original $g_i$ remain annihilators**.

Indeed repeat §1 with $q=G^tQG$ in place of $g^2$. The differentiated numerator is a sum of terms each containing an original $g_i$. Thus every successive functional kills $(W)_s$ and then all $g_iS_{s-e}$. This works for every fixed $Q$, proving the assertion by convergent Taylor expansion and continuation.

This argument does not require the resulting family to lie in the chosen marked branch.

## 3. Global monodromy is detected on one rank-one line

Let $\mathscr D$ be the reduced discriminant in the affine $Q$-space. Choose a generic rank-one direction $R=zz^t$. No divisorial component is vertical for projection parallel to $R$: otherwise its defining polynomial would have zero directional derivative for every rank-one direction, which span the whole space.

A general parallel line surjects on the fundamental group of the discriminant complement. Here is the detail needed because these directions need not be general at infinity.

Project to a complementary affine hyperplane. Over a dense open, the complement is a locally trivial family of punctured affine lines. Its inclusion into the full complement surjects on fundamental groups. Modulo the image of the fiber group, it remains to kill meridians of the omitted base divisors. Near a general point of each such divisor, some point of the affine fiber avoids $\mathscr D$, by absence of vertical components. A local section through this point contracts the lifted meridian in the full complement. This proves surjectivity.

The generic line is a square pencil with persistent annihilator $z^tG$, so M100 applies. Hence the entire monodromy image on the orbit span is an elementary abelian $2$-group. Its rational character decomposition has an additional property:

**Each nontrivial occurring character is the parity character of exactly one irreducible discriminant factor $\Delta$, and that factor has degree one along generic rank-one lines.**

Indeed meridians of the same irreducible component are conjugate, whereas on the generic line an occurring square-root character changes sign around precisely one finite puncture. Repeating with generic rank-one directions proves
$$
D^2_{zz^t}\Delta=0\qquad\text{for every }z.
$$

## 4. The active discriminants are determinants

Normalize an active factor by $\Delta(0)=1$. At its general smooth point choose a singular point $p$ of $F_Q$ on a dominating incidence component. Generic smoothness of that incidence gives
$$
d\Delta_Q\ \sim\ G(p)G(p)^t.
$$
Indeed differentiating $F_Q(p)=0$ eliminates the point derivative, and $G(p)\ne0$ since on $V(G)$ the first derivatives of $F$ do not change. Thus the gradient has rank at most one on the whole zero locus.

Restrict, after arbitrary translation and normalization at a nonzero value, to a two-vector symmetric slice
$$
Q+xuu^t+y(uv^t+vu^t)+zvv^t.
$$
Rank-one affinity forces the restriction to be
$$
1+ax+2by+cz+d(xz-y^2).
$$
Its gradient determinant is
$$
ac-b^2+d(\Delta-1).
$$
On a root it vanishes, hence $d=ac-b^2$; the constant-slice case is automatic.

Consequently, writing $M=\nabla\log\Delta$ with trace pairing,
$$
dM=-M(dQ)M.
$$
Integrating with $A=M(0)$ yields
$$
\boxed{\Delta(Q)=\det(1+AQ)}
$$
for a constant symmetric matrix $A$. Different occurring characters give different matrices. The invariant character corresponds to $A=0$.

## 5. Support and unrestricted graph propagation

Write $\alpha_A$ for the rational Hodge component belonging to this determinant. For any $A$-totally-isotropic subspace $L\subset\mathbf C^r$, the character is trivial on the subfamily $Q\in\operatorname{Sym}^2L$: its determinant is identically one. The affine-bundle complement argument therefore gives support modulo ambient on
$$
\boxed{X\cap V(z^tG:z\in L).}
$$

In particular, if $r\ge2$, every complex symmetric form has a nonzero isotropic vector. Each component is supported modulo ambient on an actual hypersurface section. For fourfolds this is sufficient for algebraicity in **all even degrees**, by strictness and Lefschetz $(1,1)$. No low-degree double-cover theorem is needed.

More generally, a maximal isotropic subspace has dimension
$$
r-\left\lceil\frac{\operatorname{rank}A}{2}\right\rceil.
$$
Whenever the resulting support has codimension at least $n-1$ in $X$, the same divisor argument proves algebraicity in dimension $2n$.

Each individual component also persists on the full family
$$
\boxed{F+G^tU+\tfrac14 U^tAU,\qquad U\in S_e^r.}
$$
For rank-one $U=zV$, this is M99's graph construction with $c=z^tAz/2$, or the fixed-support linear family if $z$ is isotropic. For arbitrary $U$, polarize the Taylor coefficients of the actual lower periods. The degree-$k$ coefficient factors through
$$
\operatorname{Sym}^k\mathbf C^r\otimes S_{ke},
$$
because the variable numerators enter only by multiplication. Rank-one inputs $z^k\otimes V^k$ span this space, so every coefficient vanishes.

The resulting middle functional satisfies the stronger actual-period formula
$$
\lambda_A(Q)=\det(1+AQ)^{-1/2}\lambda_A(0).
$$
To see this, differentiate the graph annihilator $g_z+cV$ at zero, obtaining $\Phi_A(g_z^2\cdot)=c\lambda_A$. Repeat at each nearby $Q$, where $2c=D_{zz^t}\log\Delta(Q)$, and use that rank-one directions span. This also excludes any hidden polynomial or nilpotent corrections on the actual Hodge summands.

## 6. A basepoint-free rigidity consequence

If the moving kernel $G$ is basepoint-free in the ambient projective space and the primitive marking is nonzero, then necessarily $r=N$. Indeed choose $N$ members forming a regular sequence. Their CI quotient has socle degree $N(e-1)=s$; the nonzero top functional forces its quotient onto the apolar ring to be an isomorphism.

The map $\pi=[G]:\mathbf P^{N-1}\to\mathbf P^{N-1}$ is finite. For a nonzero component and a maximal $A$-isotropic $L$, support requires
$$
\dim(X\cap\pi^{-1}\mathbf P(L^\perp))\ge n.
$$
Hence $\operatorname{rank}A\ge N-1$. Rank $N-1$ is impossible: the annihilators of maximal isotropic spaces sweep the hyperplane perpendicular to the radical. The dimension condition forces the irreducible hypersurface $\pi(X)$ to contain that hyperplane, implying $X$ is contained in a degree-$e$ hypersurface.

Thus $A$ is nonsingular. The corresponding annihilator planes sweep the smooth dual quadric, so $\pi(X)$ is that quadric and
$$
F\ \sim\ G^t A^{-1}G.
$$
The primitive marking is proportional to the pullback of the primitive ruling difference: this pullback is nonzero by the finite degree formula and has all $G_i$ as annihilators, while the CI top functional is one-dimensional. This proves algebraicity in every dimension in this basepoint-free case.

## 7. Strict degrees and the nonsquare limitation

For any moving test (A) in degree $k<d/2$, the same induction gives persistence on
$$
F+g^2S_{d-2k}.
$$
This alone gives support on $X\cap V(g)$, even when $d-2k=1$. Off $g=0$ the singular-point incidence is an affine bundle by first-jet separation. If its image is divisorial, generic separability forces a nondegenerate Hessian. There is uniquely one singular point generically because its evaluation determines the discriminant normal, and positive-degree forms separate points. M89's vanishing-period argument kills these nodal meridians. If the image has higher codimension there is no monodromy. The usual affine-bundle argument finishes.

For a **bare nonsquare pencil** $F+tgh$ with both annihilators retained but no moving hypothesis, the corresponding Koszul comparison uses $N+2$ generators and a homological degree-two cycle. The representative $p_t$ and cup pencil are quadratic in $t$. Writing $gp_t=V\cdot\nabla F_t$, $hp_t=W\cdot\nabla F_t$ in the compatible shear gives
$$
p'_t=V\cdot\nabla h+W\cdot\nabla g.
$$
Averaging the two reductions still yields $B_t x'=-B'_t x/2$, but the affine-pencil sign conclusion does **not** carry over.

Explicitly take
$$
F_t=G(x)+y^{2e}+z^{2e}+t y^ez^e
$$
with smooth Fermat $G$, and a nonzero primitive rational surface marking. The two factors are $y^e-\rho_\pm z^e$, with $\rho_\pm^2+t\rho_\pm+1=0$. Either cylinder kills both $y^e,z^e$ persistently. Around either $t=2$ or $t=-2$ the factors interchange, hence the same nonzero primitive marking changes sign. This disproves the one-finite-branch-per-character statement for nonsquare pencils. It agrees exactly with the multivariable determinant $1-t^2/4$.

Thus the multivariable extension of (A) is stronger than attempting to diagonalize an arbitrary quadratic cup pencil; the latter requires genuinely different hypotheses.

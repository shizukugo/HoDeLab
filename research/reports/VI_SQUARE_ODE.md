# M100 · A flat-period square-root equation without multiplier tangency

## Proposed theorem

Let $n\ge2$, $d=2e\ge6$, $X_F\subset\mathbf P^{2n+1}_{\mathbf C}$ smooth, $S=\mathbf C[x_1,\dots,x_N]$, $N=2n+2$, $s=N(e-1)$, $K=s-d$. A primitive rational marking $a$ is of type $(n,n)$. At a smooth general point on an actual irreducible reduced marked branch $B$, let $W=T_FB$, with affine coordinates and all rescalings, $\lambda=\mathcal L_{n+1}$ the middle functional, $I=\operatorname{Ann}\lambda$, $\Gamma=S/(W)$. The $\mathcal L_k$ pair actual residues $\operatorname{Res}(U\Omega/F^k)$ against the flat class. Suppose
$$
0\ne g\in S_e,\qquad g S_{s-e}\subset (W)_s.\tag{A}
$$
Assume on a nonempty constant-rank open of $B$, not just a jumping point. This is a linear test: take a local holomorphic nonzero section of the indicated kernel bundle. It implies $g\in I_e$ but does not ask for $g S_e\subset W$, a scalar root, any higher-degree truncation vanishing, or a depth bound.

Then $a$ decomposes as a rational sum of (i) a class supported modulo ambient on $X\cap V(g)$ and (ii) restrictions of Hodge classes on resolutions of double covers of $\mathbf P^{2n+1}$ with equations $w^2=-F+g^2/(2c)$, for finitely many nonzero scalars $c$. In particular $a$ is algebraic for **fourfolds of degree six or eight**, or for decic fourfolds if the relevant branch hypersurfaces are noncones. More generally the decomposition holds for any fixed smooth $F$, $g\ne0$, if along $F_t=F+t g^2$ the original flat marking is Hodge and $g$ stays in its middle annihilator; this conclusion on the pencil is deduced from (A) below. No nondegeneracy of the cup pairing on a complex algebraic test space is needed.

## 1. Differentiate a lower identity over the moving branch

For $j\ge0$ put $D_j(R)=\mathcal L_{n+1+j}(g^{2j}R)$ on $S_s$. Claim: every $D_j$ kills $(W)_s$, hence $gS_{s-e}$. This holds at order zero because $W\subset I_d$. If true at $j-1$, take fixed $R\in S_K$ and differentiate the identity $\mathcal L_{n+j}(g^{2j}R)=0$ along a branch tangent $v$:
$$
(n+j)D_j(vR)=2jD_{j-1}(g\dot g R)=0.
$$
The degrees of $g\dot gR$ sum to $s$. No derivative of a pointwise choice and no higher prolongation is used. Thus all pole-$n$ periods vanish on the square pencil: the order-$k$ term for $k>0$ is a multiple of $D_{k-1}(g^2 R)$. Likewise every middle Taylor coefficient kills $gS_{s-e}$. Convergent tubes give the actual statements and analytic continuation to the universal cover of the smooth pencil.

## 2. Linear pencil of cup forms

This step needs only persistent Hodge type and the fixed $g$-annihilation on the pencil. Let
$$
 A=S/(\nabla F,g)=S/(\nabla F_t,g),\quad E=A_s^*,\quad R_t=S/(\nabla F_t).
$$
For $C\in E$, let $p_t(C)\in(R_t)_s$ correspond under the residue cup pairing to $C$ (absorbing the fixed nonzero dimensional constant). Its class $h_t(C)$ is in the middle graded Hodge piece. Thus $B_t(C,D)=D(p_t(C))$ is the symmetric cup form on this subspace. In coordinates $h_t(C)$ need not be real or flat.

**Comparison.** For each fixed $C$, choose a polynomial $p_0$ and polynomials $V_i$ such that $gp_0=\sum V_i F_i$, with $F_i=\partial_i F$. Set
$$ p_t=p_0+2t\sum V_i g_i,\qquad g_i=\partial_i g.$$
Then $gp_t=\sum V_i\partial_i F_t$ and $p_t$ represents the same functional $C$ on $A_s$. To verify this, use the Koszul complex of the **fixed** list $(F_1,\ldots,F_N,g)$. In *homological* degree one the relation $(V_1,\ldots,V_N,-p_0)$ maps modulo the $F_i$ to $-p_0\in(0:_{R_0}g)$, and after the shear $F_i\mapsto F_i+2tg_i g$ to $-p_t$. This relation represents the **same** canonical module element of $A$. Indeed top Koszul cohomology in cohomological degree $N$ is $\operatorname{Ext}^N_S(A,S)$ by the first nonvanishing grade (the only other Koszul homology modules have finite length); the comparison by inclusion of the first $N$ factors is the natural injection $\operatorname{Ext}^N(A,S)\to\operatorname{Ext}^N(R_t,S)$. Exterior duality identifies this map with the last entry of a degree-one relation with the fixed orientation. The shear has determinant one. The natural graded duality $\operatorname{Ext}^N(R_t,S(-N))=R_t^*$ identifies this with the complete intersection trace normalized to take $\operatorname{Hess}(F_t)$ to $(d-1)^N$, by Koszul residue duality. The cup pairing differs by a constant depending only on $n,d$ (Villaflor Loyola v4, Prop. 5). In particular $B_t=B_0+tB_1$ is an affine symmetric pencil.

## 3. ODE in the middle graded piece

Pair the derivative of the actual pole-$(n+1)$ residue with numerator $p_t(C)$ against the middle vector $h_t(D)$. Differentiation, followed by reduction of $g^2p_t$ using $gp_t=V\cdot\nabla F_t$, gives the middle numerator
$$
 p'_t-\sum\partial_i(gV_i)=\tfrac12p'_t-g\sum\partial_i V_i.
$$
The last term vanishes against $D$; hence the pairing is $B_1(C,D)/2$. The derivative of an arbitrary correction in $F^{n+1}$ is also orthogonal to $h_t(D)$: the middle graded derivative is the Higgs map, multiplication by $g^2$, which kills $D$. Equivalently lift that correction by pole-$n$ numerators locally; only the denominator derivative reaches the middle grade. Thus for the holomorphic functional $x(t)\in E$ of any flat Hodge continuation under consideration, flatness implies
$$
 B_t(x'(t),D)=-\tfrac12 B_1(x(t),D)\qquad (D\in E).\tag{1}
$$
The choice of $p_0,V$ can be made linearly in $C$ by splitting finite vector spaces, and $x(t)$ is holomorphic since defined by actual flat periods. We never differentiate the nonholomorphic pure-type splitting as if it were flat.

## 4. Even a singular pencil gives only quadratic characters

Let $R\subset E$ be the span of all coefficients of polynomial kernel vectors of $B_t$. For $r(t)=\sum_{i=0}^k r_i t^i$ the relations are $B_0r_i=-B_1r_{i-1}$ with end terms zero. The space $R$ is totally isotropic for both forms: move $B_1$ from one vector to the next index using symmetry and the relations, stopping at an end. Let $U=R^{\perp_{B_1}}$, then $B_t(R,U)=0$. For a holomorphic solution at zero put $b_i=B_1(x,r_i)$. Equation (1) gives
$$ t b_i'+b_i/2=b_{i-1}',\qquad b_{-1}=0.$$
Induction on $i$ and analyticity at zero imply $b_i=0$. In particular all continuations lie in $U$. On $U/R$ the pencil is regular: over $\mathbf C(t)$, $B_t R$ spans the annihilator of $U$, since every $B_1r_i$ is a combination of the $B_t r_j$ by the backward recursion. A vector in the radical of the restriction to $U$ therefore differs by a vector of $R$ from an actual rational kernel vector, necessarily itself in $R\otimes\mathbf C(t)$ after clearing denominators.

Choose a smooth base value $t_0$ where the quotient form is nonsingular. On the quotient the solutions of (1) are
$$
 (1+(t-t_0)B_{t_0}^{-1}B_1)^{-1/2}x(t_0).
$$
Each generalized eigenblock has scalar square-root monodromy, with the zero block single-valued. These are **actual** signs on the rational span of the continuations: the quotient map kills no nonzero real Hodge vector in that span at the base, since a vector mapping to zero has zero self-pairing while the primitive real Hodge pairing is definite up to sign. A finite branch point over a smooth member therefore cannot contribute. Transport back to $t=0$, which is smooth. The monodromy operators around the finitely many distinct finite branch values give commuting involutions on that rational span. For a contributing value $t_c=-1/(2c)$, $(a-\mathscr T_c a)/2$ is a rational Hodge class with just its corresponding sign character. Subtract these from $a$ to obtain the invariant part. The formulas need no choice of rational eigenvalues and work also with nilpotent Jordan parts.

## 5. Geometry

The fixed part is supported modulo ambient on $X\cap V(g)$ by the affine-bundle complement of the pencil and lowest weights, as in M89. The one-sign parts become invariant after $u^2=1+2ct$; the resulting total space is birational to the double cover $w^2=-F+g^2/(2c)$ via $w=ug/\sqrt{2c}$. Apply the same compactification, strict Hodge lifting, and two opposite graph restrictions as in [M99 §§3–4](VI_SPECTRAL_PENCIL.md). For low-degree fourfolds it suffices directly to restrict the algebraic lift on a smooth projective compactification by [M94](VI_UNPAIRED.md). A singularity of the branch lies off $g=0$, hence is isolated. Extension on the original irreducible marked branch uses the countable proper-cycle argument of [M95](VI_BALANCED_GRAPH.md).

**Limit.** The linear test (A) might fail. It already fails whenever $I_e=0$. No knowledge of another algebraic marking or of a pre-existing support is used. The cup comparison and the argument for singular pencils are the essential steps to audit.

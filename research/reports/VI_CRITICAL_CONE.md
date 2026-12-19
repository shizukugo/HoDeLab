# M93-C · From a persistent critical scheme to the entire reduced germ

Independent proof and extension by LinearUpper. Throughout, $d\ge8$ and all factor degrees are at least four; hence the vertical Artinian vertex quotient loses no degree-three terms. The marked base is the smooth surface branch with a compressed nonzero primitive rational marking. Use the notation of [M78](VI_CYLINDER_MARKS.md), [M79](VI_CUBIC_CYLINDER.md), [M84](VI_CYLINDER_POLES.md) and the [M90 recurrence](VI_LOG_CONTINUATION.md). All assertions that a condition holds on a relative scheme require it throughout the indicated neighborhood, not just on one fiber. The simpler [M93 proof](VI_AXIAL_INTEGRATION.md) of the simultaneous polynomial and of its moving cycles does not need the degree-four lower bound on factors.

**Verdict: M93 works with a reduced projective cubic scheme, without smoothness or disjointness. There is a substantially weaker sufficient criterion: it suffices that the projective singular scheme of the *one-axis surface quartic* be reduced and persistent. The tuple scheme itself can be nonreduced.** This stronger assertion uses M84’s all-order formula. Mere generic reducedness, without control of embedded structure, is insufficient for the proposed blowup argument.

## 1. Canonical simultaneous integration

Choose the M78 parameter slice so its surface coordinate varies freely in $B_b$. This is possible because the surface differential is independent modulo the factor ideal. Write $Z$ for its smooth image, $Y$ for the independent-period-equation envelope, and
$$
N=N_{Z/Y}\simeq W^{\oplus m},\qquad m=2r.
$$
Use analytic frames and a linear splitting $W\to (I_b)_{d-1}$ throughout.

An important refinement of M90 is that its recursively constructed coefficients extend as polynomial maps even to arguments where the moment equations fail. In fact choose holomorphic left inverses of the injective maps
$$
A_{d-k}\longrightarrow A_{d-4+k}^{*},
 \quad P\longmapsto\lambda(P\,\cdot),\qquad 2\le k\le d.
$$
Apply these to the successive errors, whether or not those errors lie in the required images. This gives
$$
\mathcal P_z(x,P)=G_z(x)+\sum_{k=1}^d C_{k,z}(x,P),
$$
where $C_k$ is homogeneous of degree $k$ in $P$ and degree $d-k$ in $x$. On genuine solutions these are exactly the unique M90 coefficients.

For a tuple $E=(P_1,\ldots,P_m)$, substitute $P=\sum w_iP_i$. If every scalar combination belongs to the closure of the persistent one-axis directions, the one-axis moments vanish for each scalar argument. Polarization gives **every multivariable coefficient** of every moment. Substituting arbitrary graph forms $w_i=\ell_i(x)$ therefore preserves the flat marking.

Thus it is not necessary to choose a holomorphic family of bases of the spaces $U$ across their rank jumps, nor even to assume that the whole $U$ persists as one Grassmannian section. Persistence of a dense set of its scalar directions suffices.

## 2. The algebraic cycle on the simultaneous deformation

For a given nonzero tuple, choose a basis of its span of rank $s$, and work with the corresponding $s$-axis polynomial. This avoids irrelevant dependent axes. Its hypersurface in $\mathbf P^{3+s}$ is integral by specialization to $G$.

The M55 block argument applies, **without its numerical line-coverage hypotheses**. Those hypotheses are irrelevant to §§4–5 of that proof as used here. Fix general other graph forms and vary one graph form. The resulting threefold has a smooth hyperplane section and hence isolated singularities. Its first coefficient is still nonpolar: the condition holds when the other forms are zero and is open. This replaces M55’s inequality $a<d-1$.

The ordinary-tangency argument and [Di Gennaro–Franco, Theorem 3.1](https://arxiv.org/html/0803.1627v2#S3) show that every transported marking is invariant under this block’s monodromy. The meridian argument in affine graph space gives simultaneous invariance. This step does not apply the isolated-singularity theorem directly to the potentially much more singular full auxiliary hypersurface.

The resolved incidence is a Grassmann bundle over its resolution. The extra degree-two class comes from the Grassmannian parameter and restricts trivially on a fixed surface fiber. Global invariant cycles and Hodge splitting therefore give a rational divisor class on the resolution restricting to $b$.

Now put
$$
\Phi(z,E)=\mathcal P_z\left(x,\sum_i y_iP_i\right)+\sum_j M_jN_j,
$$
with the understood presentation coordinates. On the family obtained by replacing $E$ by $\epsilon E$, impose the selected $M_j$. On the open mapping into the regular locus of the auxiliary hypersurface, pull back the divisor line bundle and cap with the fundamental cycle. Extend by Chow localization, then push to the smooth total hypersurface family.

This retains scheme multiplicities even for nonreduced selected complete intersections. The selected family is a flat complete intersection near zero by expected dimension. Off the central vertex the specialized correspondence is exactly M75’s transfer; the omitted central locus has dimension $r-1<n$, so there is no additional $n$-cycle contribution. Thus $\Phi(z,E)$ carries the algebraic continuation of the original marking. For small $E$ the entire radial path to it stays in the smooth equation chart.

## 3. Straighten the lifted family before blowing up

This removes the need for arguments about transverse filling by individual arcs.

The map $\Phi$ above is defined analytically on the **entire** normal bundle neighborhood, including nonsolutions, by the chosen left inverses. Let $p$ be an analytic retraction of the ambient equation chart onto $Y$ and set
$$
\Theta=p\circ\Phi.
$$
It is the identity on the zero section and induces the prescribed normal-space isomorphism by its first derivative. Hence it is a local analytic isomorphism from $N$ onto $Y$. On the integrated cone it agrees with $\Phi$, because there the latter already satisfies the period equations.

Write $I$ for the residual period ideal pulled back by $\Theta$, and $J$ for the homogeneous cubic ideal
$$
\operatorname{coeff}_{y^3}dQ_{\sum y_iP_i}=0.
$$
M79 gives $I\subset (E)^3$, with degree-three initial equations generating $J$. This is scheme-theoretic: the tests $RV$ in M79 give all cubic coefficients by the complementary vertex socle pairing, since $B_3=\mathbf C[y]_3$ when every factor has degree at least four.

Blow up the zero section and write $E=tu$ in a chart. Let $I'$ be the pullback ideal with its common $t^3$ divided out, and $J'$ the projective cubic ideal in the $(z,u)$-variables, extended independently of $t$. Then
$$
(I'+(t))/(t)=J'/(t).
$$
If the projective cubic scheme is reduced and all its directions integrate, straightening gives $I'\subset J'$. Moreover $t$ is a nonzerodivisor modulo $J'$, simply because that scheme is a product with the radial disc. Consequently
$$
J'=I'+((t)\cap J')=I'+tJ'.
$$
Nakayama gives $I'=J'$. Properness of the exceptional projectivization permits a uniform shrinking over the original point.

Thus the reduced marked germ is exactly the analytically straightened reduced cubic cone. All its markings are algebraic by §2.

**No smoothness, equidimensionality, or disjointness of the reduced projective cubic scheme is needed.** Nor is flatness over $Z$ needed for this Nakayama step. The flatness used is in the radial parameter.

## 4. Stronger criterion: reduce only the one-axis scheme

Let $D_1\subset\mathbf P(W)$ be the relative singular scheme defined by $dQ_P=0$, and $D_m\subset\mathbf P(W^{\oplus m})$ the tuple scheme. Suppose:

* $D_1$ is reduced in the relevant neighborhood as a **total relative scheme**;
* its irreducible components dominate the marked base, or more generally their dense directions are persistent in the M90 sense.

M90 and continuity then imply that every one-axis moment vanishes **scheme-theoretically** on $D_1$. I claim that this already gives the required inclusion $I'\subset J'$ for the possibly nonreduced tuple scheme.

First, for each scalar vector $a$ the evaluation
$$
(P_i)\longmapsto \sum a_iP_i
$$
maps $D_m$ scheme-theoretically to the one-axis critical scheme wherever the evaluated vector is nonzero. This follows immediately from the cubic coefficient equations. Near any given projective tuple choose scalar evaluations avoiding zero and spanning the necessary polynomial interpolation space. Hence the coefficients of the multivariable moments vanish in $\mathcal O_{D_m}$, **including its nilpotents**.

To pass from surface moments to all cylinder equations one must not just invoke geometric pullback on reduced points. M84 supplies the missing scheme-theoretic argument.

Write
$$
\Delta(w)=\sum_{\nu\ne0}P_\nu(x)w^\nu
$$
for the multiaxis correction, $L_0$ for the surface pole-one functional (identically zero), and define
$$
N_{H,\nu}(R)=
\sum_{j\ge H}(-1)^j\frac{(j-H)!}{j!}
L_{j-H}\!\left(R[w^\nu]\Delta(w)^j\right),
\quad
R\in A_{(1-H)d-4+|\nu|}.
$$
The expressions $N_{0,\nu}$ are precisely the multivariable surface moments. For $H\ge1$, the Euler derivative of the series gives
$$
|\nu|N_{H,\nu}(R)
=-\sum_{0<\mu\le\nu}|\mu|\,
N_{H-1,\nu-\mu}(P_\mu R).
$$
The term with $j=H$ uses $L_0=0$. The degrees match exactly. Consequently vanishing of the one-axis moments implies vanishing of **every** $N_{H,\nu}$ in the tuple scheme ring.

Now substitute the correction $\Delta(ty)$ into M84 (4.3)–(4.4). By $A$-linearity of the relative socle projections, the order-$k$ cylinder equation on $U\in S_{s-d}$ is
$$
\sum_{|\nu|=k}\sum_{\mathbf h\ge0}
\mathbf h!\,
N_{|\mathbf h|,\nu}
\left(\rho_{\widehat{\mathbf h}}(Uy^\nu)\right).
$$
The input to $N$ has degree exactly $(1-|\mathbf h|)d-4+k$. All terms vanish. Thus **all cylinder periods vanish scheme-theoretically on $D_m\times\Delta_t$**. Coefficientwise vanishing implies analytic ideal membership by the Krull intersection theorem. Retraction onto $Y$ does not change the map modulo the same ideal, and $t$-regularity permits dividing by $t^3$.

Now §3 applies unchanged, proving even equality of the divided period ideal with the projective cubic ideal.

This is useful because a reduced one-axis critical scheme need not imply reducedness of its spaces of linear maps. The tuple scheme can have obstructed infinitesimal rank-increasing directions.

## 5. An even weaker finite criterion

The actual sufficient hypothesis in §4 is simply that the recursively constructed one-axis moments vanish scheme-theoretically on $D_1$. This is a **finite** test, even for nonreduced $D_1$:

$$
\boxed{
M_k|_{D_1}=0\qquad(4\le k\le 3d-4).
}
$$

The first three moments hold by construction and the gradient ideal. For $k>d$ no new coefficient is inserted. If the lower moments vanish, M90’s logarithmic Euler identity gives $C_k=0$. Coefficientwise integration by parts in $x_i$ gives, for $U\in A_{k-3}$,
$$
\sum_{\ell\ge0} M_{k-\ell}((\partial_iP_\ell)U)
=-C_k(\partial_iU),\qquad P_0=G.
$$
Indeed apply the exact-form identity to the homogeneous degree-$(-3)$ rational function $U[w^k]\log(\mathcal P/G)$, after coefficient extraction. Thus $M_k$ kills the Jacobian ideal. When $k>3d-4$, its test degree $d-4+k$ exceeds the Jacobian socle $4(d-2)$, so it vanishes automatically. This argument works over the quotient ring with nilpotents.

An alternative sufficient condition avoiding the finite tests is that base tangent vector fields admit lifts preserving the one-axis scheme ideal on a schematically dense open meeting every associated point. The M90 logarithmic derivative then works in the nonreduced scheme ring itself. Local analytic triviality of the singular scheme over the marked base is one example.

A particularly convenient single-fiber condition is **flatness of $D_1$ over the smooth marked base and reducedness of its special fiber**. Flatness makes successive base parameters regular; reducedness lifts across each such parameter by divisibility of nilpotents and Krull intersection. Flatness also excludes vertical components. This supplies the hypotheses of §4.

## 6. Why generic reducedness alone does not justify the blowup argument

Even a square-free quartic can demonstrate the formal failure. Take
$$
Q(X,Y,Z,W)=X^2Z^2+Y^2W^2.
$$
For tuples interpret each letter as a linear form in $y$. The projective cubic scheme is defined by coefficients of
$$
XZ^2,\quad X^2Z,\quad YW^2,\quad Y^2W.
$$
Its support is the union of the four linear spaces given by one choice of $X=0$ or $Z=0$, and one of $Y=0$ or $W=0$. It is generically reduced on each: at a general point multiplication by the square of the other nonzero linear form is injective. But there is embedded structure at the intersections.

Replace the first pair of residual equations by the coefficients of
$$
XZ(Z-W_1W),\qquad XZ(X-W_1W),
$$
where $W_1$ is the first coefficient of $W(y)$. The other two equations are unchanged. The cubic initial equations are identical, and the **entire reduced cubic cone still lifts identically**. Nevertheless there is an extra branch
$$
Y=0,\qquad X=Z=W_1W.
$$
It approaches the origin along the embedded intersection direction. This is a counterexample to the abstract geometric inference, not a claim that these perturbed equations arise from a Hodge variation.

Generic reducedness is sufficient with an additional $S_1$ condition, since reducedness is precisely $R_0+S_1$ ([Stacks, Lemma 10.157.3](https://stacks.math.columbia.edu/tag/031R)). Alternatively one can assume reducedness of the actual projectivized normal cone, once its support is filled by the integrated family. But the one-axis scheme-theoretic moment argument above is stronger and does not require either assumption on the tuple scheme.

**Recommended M93 statement:** for $d\ge8$ and all factor degrees at least four, the entire reduced marked germ is algebraic whenever the persistent one-axis critical scheme is reduced with no vertical components, or, more generally, whenever its finite moment tests through $3d-4$ vanish scheme-theoretically. The germ is analytically identified with the reduced cone of cubic-null tuples. Generic reducedness alone should not be substituted for this condition.

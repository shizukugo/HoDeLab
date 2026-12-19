# M87 · A finite obstruction on non-ACM sources and partial-transfer sharpness

[Initial interpolation argument, §5](../hypotheses/vi-sign-limits.md) by SignChow. Extension and audit by ContactTransfer. The full-pullback result in §2 is distinct from the generic partial-transfer discussion in §3 and does not use it. The converse construction in §4 starts from **algebraic** classes, never from arbitrary Hodge classes.

**Verdict: §5 is correct as a geometric no-go, with the residue degrees specified below. The ACM assumption can be removed entirely.** There is also a useful sharp distinction for partial transfers: they fail generically on any fixed smooth polarized source, but allowing the ACM source to vary makes even hyperplane partial transfers equivalent to algebraicity.

## 1. Correct residue degrees and persistence

Write $H=\phi^*\mathcal O_{\mathbf P^5}(1)=L^k$, $f=\phi|_Y$, $j:Y\hookrightarrow Z$. For $v\in H^{p,4-p}_{\rm prim}(X)$, $p=2,3$, the vanishing test uses **pole $p$** and the differentiated functional uses **pole $p+1$**.

For a sextic the degrees are:

| Input | Downstairs test | Downstairs differential | Upstairs test on $\mathbf P^5$ | Upstairs differential |
|---|---:|---:|---:|---:|
| $(2,2)$ | 6 | 12 | $12k-6$ | $18k-6$ |
| $(3,1)$ | 12 | 18 | $18k-6$ | $24k-6$ |

In particular the $(3,1)$ input is represented downstairs by $R_6$, but its **test numerator** is in $S_{12}$, not $S_6$. On general $Z$, replace the two upstairs columns by
$$
H^0(Z,\omega_Z\otimes H^{6p}),\qquad
H^0(Z,\omega_Z\otimes H^{6(p+1)}).
$$
The pole-$p$ residue belongs to $F^{5-p}$, so its pairing with $v$ vanishes. This filtration inclusion for a smooth divisor does not require a surjectivity theorem for residues on $Z$.

Support indeed preserves the individual Hodge types, not merely the rational subspace: lift each pure vector by Hodge strictness to the corresponding types on resolutions of the fixed support. Their Gysin images are flat and preserve type throughout the deformation $F(\phi)+tgu$.

For the sign summand, the joint annihilator in degree five is exactly $J_5$. The proof in §4.1 gives $R_6^-R_{12}=R_{18}$, hence
$$
R_6^-R_{13}=R_{19}.
$$
Perfect pairing with $R_5$ proves the required assertion for the pole-four functionals. For the single marking $I_5=J_5$ is sufficient; the lower equalities follow by multiplication and Gorenstein duality.

The comparison of composition arcs is valid. It compares actual type-preserving families with equal lower jets; it does not identify a period tangent space with an actual Hodge germ.

One qualification: this is stronger than V5.12 **in geometric scope**, not a proof that its two-test conclusion holds without Hessian independence for every $a<6k$.

## 2. Stronger no-go: arbitrary smooth source, no ACM hypothesis

Let $Z$ be any smooth projective fivefold, $L$ ample and globally generated, and $\phi:Z\to\mathbf P^5$ finite with $H=L^k$. Suppose $Y=\phi^{-1}X$ is smooth. The same no-go holds, without any assumptions on $H^i(Z,L^n)$ or $H^{4,0}(Z)$.

More generally it holds for smooth hypersurfaces of degree $d\ge6$, using a collection of pure primitive vectors of types $(2,2)$ and/or $(3,1)$ whose common differentiated annihilator in degree $d-1$ is $J_{d-1}$.

Here is the replacement for the free-module step of V5.13.

Put $b=dk-a>0$. A section of $L^a|_Y$ lifts uniquely to $Z$ because $H^1(Z,L^{-b})=0$ by Kodaira and duality. At the $r$-th composition comparison, the discrepancy is
$$
t^r g_r u^r,\qquad g_r\in H^0(Z,H^dL^{-rb}).
$$
Polarization gives vanishing against the entire complementary canonical numerator space. Indeed $\omega_Z$ is 6-regular for $L$, so multiplication by sections of $L$ is surjective at the required degrees $pdk$. For globally generated ample $L$ one can apply this argument to the finite map given by six general generating sections of $L$.

Define the vector bundle
$$
E_r=\phi_*(H L^{-rb}).
$$
Finite flatness follows from smoothness of the source and target. Finite duality gives
$$
E_r^\vee=\phi_*(\omega_Z L^{rb})\otimes\mathcal O(5).
$$
Consequently
$$
H^i(\mathbf P^5,E_r^\vee(-i))
=H^i(Z,\omega_Z L^{(5-i)k+rb})=0
\quad(1\le i\le5).
$$
Thus $E_r^\vee$ is 0-regular. In particular it is generated, and the kernel $K_r$ of its evaluation map is 1-regular.

The discrepancy is a section of $E_r(d-1)$. The free canonical test space is precisely
$$
H^0(\mathbf P^5,E_r^\vee(pd-5)).
$$
The trace on canonical forms, compatible with residue as in V5.13, identifies its contraction against $g_r$ with the downstairs differentiated functional. Testing by a global section of $E_r^\vee$ times every polynomial of degree $pd-5$ therefore forces every constant contraction of $g_r$ into $J_{d-1}$.

Writing $V=H^0(E_r^\vee)$, the inclusion $E_r\hookrightarrow V^\vee\otimes\mathcal O$ now gives
$$
g_r=\sum_i F_i C_i,\qquad C_i\in V^\vee.
$$
For each $s\in H^0(K_r(1))$ we have
$$
\sum_i F_i\,s(C_i)=0.
$$
The partial derivatives of a smooth hypersurface form a regular sequence and have no linear syzygies. Hence every $s(C_i)=0$. Since $K_r(1)$ is generated, each $C_i$ belongs to $H^0(E_r)$. This gives exactly the correction needed:
$$
g_r=\sum_i F_i(\phi)P_{r,i},
\qquad P_{r,i}\in H^0(Z,L^{k-rb}).
$$

The interpolation terminates and yields
$$
F\left(\phi+\sum_{r\ge1}P_rw^r\right)=F(\phi)+wg.
$$
In fact it suffices to test through order
$$
\max\{1,d\lfloor k/b\rfloor\}.
$$

### The final contradiction does not need $H^{4,0}(Z)=0$

Substitute $w=-F(\phi)/g$, obtaining a rational map $h:Z\dashrightarrow X$ agreeing with $f$ on a dense open of $Y$. It dominates $X$.

Choose a nonzero holomorphic four-form $\omega$ on $X$. Its pullback under $h$ extends to a holomorphic four-form $\eta$ on smooth $Z$, since the indeterminacy has codimension at least two. We have $j^*\eta=f^*\omega\ne0$. But transverse Gysin base change gives
$$
c_1(Y)\eta
=j_*j^*\eta
=j_*f^*\omega
=\phi^*i_*\omega=0,
$$
where $i:X\hookrightarrow\mathbf P^5$. The last equality follows by Hodge type. Hard Lefschetz for the ample divisor $Y$ implies $\eta=0$, a contradiction.

This proves the stronger assertion even for sources carrying abundant holomorphic four-forms.

### A genuine two-test improvement

For $a<11k/2$ in sextic degree the **first two tests alone** suffice without Hessian independence, even on these arbitrary sources.

The only nontrivial range is $5k\le a<11k/2$. The first correction has degree $r=a-5k<k/2$; the second discrepancy has degree below $5k$, so must vanish:
$$
\sum F_{ij}(\phi)P_iP_j=0.
$$
Since $2r<k$, the dual of $\phi_*L^{2r}$ is 0-regular by the same calculation. Contract with its global sections. Every contraction gives a constant-coefficient relation among $F_{ij}$. At any chosen $y$, global generation allows the contraction to be evaluation at $y$ on the finite fiber. Thus
$$
\partial_{P(y)}^2 F\equiv0.
$$
For a nonzero direction this makes $F$ linear in a coordinate, contradicting smoothness. Hence $P=0$.

## 3. Partial transfers: a generic no-go on every fixed smooth source

Fix $Z,L$ with $L$ very ample and fix $k$. For a dense Zariski open of the smooth substitution tuples, no divisor of twist $a<6k$ can supply by pushforward, even modulo ambient cohomology, a subspace satisfying the common-annihilator hypothesis above.

In particular this excludes any detecting divisor for a primitive rank-one marking under the stated $I_5$ hypothesis.

The key point is that the fixed part in V5.15 becomes
$$
f^*H^4(X)+j^*H^4(Z).
$$
The same vector-bundle incidence proves this by global invariant cycles and Künneth. The extra ambient summand is harmless: it remains flat of the same type along **every** fixed-support deformation.

For completeness, the meridian argument extends to this setting. Value and first-jet evaluation are surjective. A generic resultant point has a unique base point and transverse first derivatives; generic smoothness of the incidence with that base point imposed excludes other singularities. Its meridian is unipotent by the same cone blowup. Off the resultant the general singularity is an ordinary node. For $k\ge2$ use second jets. For $k=1$, unless the embedding is linear, choose a nonzero second fundamental form at a general point of $Z$, prescribe the first derivative into the four-dimensional tangent of $X$ with kernel where that form is nonzero, and use the generically nondegenerate second fundamental form of $X$. Scaling the prescribed first derivative gives a nondegenerate five-variable Hessian. The linear-embedding case is an isomorphism. The nodal vanishing vector has a nonzero top period using a generated section of $\omega_Z(6kL)$.

Now stratify the bounded relative divisors by the local system of their supported images $E$. On a dominant stratum the primitive pushforward $E\to H^4(X)_{\rm prim}$ has constant image. Take a generically finite parameter multisection and split this map by polarization. The resulting supported lifts have finite monodromy orbit and remain in $F^1$, since a divisor supplies no $(0,4)$ part. The resultant meridian fixes them by unipotence; a nodal meridian can change them only by a multiple of a vanishing cycle not in $F^1$. Thus they lie in the fixed part displayed above.

Subtracting the ambient lift leaves a multiple of the desired pullback, still persistent in type along the fixed-support deformations. The jet proof gives the contradiction. Finite stratification removes all nondominating strata simultaneously.

## 4. Constructive converse: varying ACM sources always allow hyperplane partial transfer of algebraic classes

There is an exact positive counterpart, using the existing simultaneous nodal construction [U5](../proofs/residue-rank.md).

For any fixed $k\ge1$ and any finite collection of algebraic primitive rational classes on $X$, there exists a smooth hypersurface fivefold $Z_n\subset\mathbf P^6$, a finite map $\phi:Z_n\to\mathbf P^5$ of polarization degree $k$, and a smooth $Y=\phi^{-1}X$ with **one hyperplane section supporting classes whose pushforwards are the given classes**.

Indeed:

1. Choose a degree-$k$ endomorphism $\rho:\mathbf P^5\to\mathbf P^5$ with smooth $X'=\rho^{-1}X$.
2. By U5, for every sufficiently large $n$ choose one nodal $D_n\in|\mathcal O_{X'}(n)|$ supporting the pullbacks of all the prescribed classes.
3. Lift its equation to $G_n(x)$ in $\mathbf P^5$. Choose a general lift, varying by the equation of $X'$ times a degree-$(n-6k)$ form. Bertini gives smoothness away from $X'$; at the finitely many nodes the normal derivative can be made nonzero.
4. Introduce a seventh coordinate $w$, and take
   $$
Z_n:\quad G_n(x)+wB_{n-1}(x,w)=0
$$
   with general $B_{n-1}$ nonzero at the projection vertex and at the nodes of $D_n$. Projection $\pi:Z_n\to\mathbf P^5$ is finite of degree $n$. Both $Z_n$ and $Y=\pi^{-1}X'$ are smooth by Bertini and the derivative checks along $w=0$.
5. Put $\phi=\rho\pi$. The hyperplane $Y\cap(w=0)$ maps isomorphically to $D_n$. Push the chosen surface combinations into $Y$ and divide by $k^5$. Their pushforwards are exactly the original classes.

These lifts are primitive by the projection formula and weak Lefschetz for the complete intersection $Y$. Under the obstruction hypotheses they necessarily have a nonpullback component.

Conversely, a rational Hodge class supplied by such a partial supported pushforward is algebraic by resolution, Hodge splitting and Lefschetz $(1,1)$. Thus with the ACM source allowed to vary, this hyperplane partial-transfer criterion is **equivalent to algebraicity**, already for each fixed $k$. The construction is unconditional for the algebraic markings of M65/M69; it does not supply representatives for unknown Hodge classes.

The distinction is essential: fixed-source generic failure, universal whole-pullback failure, and exceptional partial-transfer success are mutually compatible.

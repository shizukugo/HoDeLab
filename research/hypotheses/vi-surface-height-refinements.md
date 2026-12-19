# Costs of smooth normalization and off-diagonal pairs

**Internal mathematical submission — not a verified dependency.** LinearUpper. Read with vi-height-surface.md. Review of separate-branch construction and stronger proposed results on genus. Not used as an input to the reconstruction.

**Verdict.** The separated-double-point construction, rigidity assertion, and quadratic node count hold. The normalization cost can be improved from $O(Q)$ to $O(\sqrt Q)$, where $Q=a^2$. On suitably very general choices of the same bounded supports, this improved order is sharp. Rigidity concerns deformations of the particular surface, not all representatives of its class.

### 1. Separation and rigidity

Write $R$ for the bounded source surface, $C\subset R$ for a smooth integral curve, and $J\subset R\times X$ for the determinantal threefold. A fixed sufficiently large twist of the bundle separates the required jets and evaluations at five distinct points, independently of $C$.

- Five distinct points of a fiber of $J\to X$ impose $15>4+5\cdot2$ conditions. Thus the projection is finite. Two distinct points impose six conditions on an eight-dimensional configuration space, so its double-image locus has dimension at most two and $J\to E=q(J)$ is birational.
- On $C\times X$, a rank drop and a vertical tangent impose six conditions on a fivefold. Three distinct preimages impose $9>4+3$. Ordered pairs impose $6=4+2$; independent evaluations and generic smoothness make the off-diagonal pair scheme reduced and zero-dimensional. Its zero tangent space says precisely that the two image tangent planes span $T_xX$.
- The kernel-incidence realization of $T=J\cap(C\times X)$ is the regular zero scheme of an ample rank-$f$ bundle on $C\times X\times\mathbf P^{f-3}$. Weak Lefschetz gives connectedness and $q(T)=g(C)$; see [Sommese’s theorem as stated by Spandaw](https://arxiv.org/html/alg-geom/9507006v1#S1). Hence $T$ is the smooth normalization of an integral surface $S$. Its only singularities are disjoint transverse pairs.

Each pair has analytic ideal $(x_1,x_2)(y_1,y_2)$. Its $T^1$ vanishes: the syzygies force a deformation of $x_i y_j$ to restrict on the two planes as $x_i b_j(x)$ and $y_j c_i(y)$, respectively, and these are induced by ambient derivations. Thus these singularities cannot be smoothed by a flat deformation of $S$. [Greuel, §2.1](https://arxiv.org/html/1903.03661v1#S2.SS1).

One can also make $S\cup\tau S$ have only transverse pairs. Away from the fixed locus the same independent-evaluation counts apply to $(c,x),(c',\tau x)$; adding a third point has negative expected dimension. On the fixed surface $X\cap\mathbf P^3$, first jets make the image tangent plane transverse to both two-dimensional eigenspaces. The isolated fixed points are avoided. In particular
$$
[S]\cdot[\tau S]=m^2/6-r^2Q\ \ge m,
$$
since the fixed surface contributes $m$ simple intersections. This is a stronger degree lower bound for these representatives.

### 2. Linear normalization cost, preserving the marking

There is a direct rank-one improvement which does **not** require assuming newly chosen source classes stay Hodge. Choose a detecting correspondence and let $D$ be its denominator-cleared intersection adjoint applied to $a$, projecting away from $H$. Write $d=H^2,\ u=\sqrt{-D^2}$. The joint adjoint detects $a$; flat polarization bounds give $u=O(\sqrt Q)$. For every integral curve $B$, the rank-one lattice gives
$$
D\cdot B=0\quad\text{or}\quad |D\cdot B|\ge cQ.
$$
Indeed this intersection is a fixed rational multiple of the pairing of $a$ with a target algebraic class. Applied to the integral divisor class $D$ itself, the same discreteness gives $u\asymp\sqrt Q$.

Put $e=H\cdot B$. Adjunction gives $B^2\ge-ce-2$, uniformly. Hodge index therefore gives
$$
|D\cdot B|\le u\sqrt{e^2/d+ce+2}\le u(e/\sqrt d+C).
$$
For a nonzero pairing discreteness forces $e\ge c'u$; for a zero pairing there is nothing to bound. Consequently $|D\cdot B|\le (u/\sqrt d+C_1)e$ for **all** curves. For a uniform sufficiently large $t$,
$$
L=D+(\lceil u/\sqrt d\rceil+t)H
$$
is very ample with $H^1(L)=0$, by the nef bound, Kodaira vanishing, and regularity. It has $H\cdot L\asymp\sqrt Q,\ L^2\asymp\sqrt Q$, and a smooth member $C$ of genus $\asymp\sqrt Q$. Increasing the fixed $t$ controls the $K_RL$ term on both sides. $L$ still detects $a$, and its class is flat Hodge along the marking by construction. Local extension of the member follows from $H^1(L)=0$.

For $P=p^*C$ on $J$, put $\kappa=K_J\cdot p^*[\mathrm{pt}]$. Adjunction gives exactly
$$
K_T^2=K_J^2P+2\kappa C^2,\qquad e(T)=c_2(J)P+\kappa C^2.
$$
The linear terms are bounded flat functionals. Thus $K_T^2,e(T),\chi(\mathcal O_T),p_g(T)=O(\sqrt Q)$. The immersion formula now gives
$$
2\delta=m^2/6+r^2Q+O(\sqrt Q).
$$
In particular $m\asymp\sqrt Q,\ \delta\asymp Q$. The normalization genus is linear rather than quadratic, while the quadratic singularity cost remains compulsory.

There is also a rank-independent statement: on **any bounded family of smooth polarized surfaces**, every line bundle $L$ is linearly equivalent to a signed sum of smooth integral curves of total degree **and total genus** $O(1+\|c_1L\|)$. Use M66 to make $L+sH$ effective at that degree, then factor up to linear equivalence into a maximal number of nonzero effective summands. Each summand $B$ is integral and satisfies $|B^2|=O(HB)$: the lower bound is adjunction; if the upper bound fails, RR gives $B-H$ effective since $H^2(B-H)=0$ in large degree, contradicting indecomposability. For uniform $k$, $B+kH$ is very ample: test nefness of $B+(k-3)H-K_R$ on $B$ using adjunction and on other curves using positivity of intersection, then use Kodaira and regularity. Replace each $B$ by a smooth member and subtract the hyperplanes individually. This general assertion is pointwise; unlike the rank-one adjoint construction, factorization alone does not imply persistence along a prescribed Hodge germ.

### 3. What is optimal

For every smooth birational model $T\to S$, with signed double-point number $\deg\mathbf D=[S]^2-15m-K_T^2+e(T)$, one has
$$
r^2Q\le 6p_g(T)+342+\deg\mathbf D.
$$
Indeed $K_T^2-e(T)=2K_T^2-12\chi\le6(1+p_g)$ by BMY on the minimal model; ruled surfaces and $\mathbf P^2$ satisfy the same bound directly. The maximum of $15m-m^2/6$ for $m\in6\mathbf Z$ is $336$. For separated pairs, $\deg\mathbf D=2\delta$. This does **not** yield an unconditional lower bound on genus alone.

There is a matching genus lower bound on **suitably very general supports $E=q(J)$**, even for surfaces other than the constructed slices. Here are the details of the determinant argument, adapted from [Ein’s method](https://doi.org/10.1007/BF01394349). On $M=(R\times X)\times\mathbf P^{f-3}$ put $G=F_t\boxtimes\mathcal O(1)$, $b=H+h$, $\zeta=\mathcal O_{\mathbf P}(1)$, and $A=l b+\zeta$, choosing $l$ fixed large, then $t\gg l$. For the universal zero family $\mathcal J$ over $H^0(G)$, $T_{\mathcal J}(A)|_J$ is globally generated:

- The evaluation kernel of $G$, twisted by $A$, is generated. Factor the product evaluation; its kernels are generated using regularity of the evaluation kernel of $F_t$ after twisting by $lb$, and $\Omega_{\mathbf P}(2)$.
- $T_M(A)$ is generated. Its global sections lift to twisted first-order operators on $G$ because $H^1(\operatorname{End}G(A))=0$. Applied to the defining section, cancel their derivatives by parameter directions using the surjection $H^0(G)\otimes H^0(A)\to H^0(G(A))$.

On a very general $J$, every integral surface spreads in a Hilbert stratum. Stratify with resolved fibers and take a local étale slice over the section space. Wedging the total differential gives a generically nonzero map from the generated twisted universal tangent to $K_T-(K_J-A)|_T$, which is therefore effective. Adjunction gives $K_J-A-h$ nef for $t$ large. Consequently $\operatorname{vol}K_T\ge m$, and BMY yields $p_g(T)\ge m/9-1$. Every sufficiently high-degree surface on $E$ lifts birationally to $J$: the exceptional double-image surfaces have uniformly bounded degree. Thus $\Theta(\sqrt Q)$ is indeed sharp on these supports. This argument does not assert the same for every bounded support on $X$.

### 4. Isolated singularities beyond transverse pairs

The bounded-support inequality extends to ramified normalizations. For $S\subset E\in|kh|$, regular on $E$ at the generic point of $S$, write $A=\mathcal O_S,\ B=\nu_*\mathcal O_{S^\nu}$, and assume isolated singularities. Then
$$
r^2Q\le (k+4)^2m+
\ell\ker\!\left(\omega_B\otimes_{\mathcal O_X}B\longrightarrow\omega_B\right).
$$

The key is to wedge with $N'=\mathcal Ext^1_X(B,B)$ **without** replacing it by its reflexive hull. A length-two free resolution of the CM module $B$ shows that $N'$ is torsion-free: in the dual complex the image of the first differential is free over $B$, since its kernel $\operatorname{Hom}(B,B)=B$ splits by evaluation at $1$, and the next kernel has depth two. Also $\mathcal Ext^2_X(B,B)=\omega_B\otimes B$. Ambient vector fields lift to $N'$ by differentiating the ambient module action. For a local equation $g$ of $E$, contraction with $dg$ takes $\omega_B$ into $N'$: identify $N'=\operatorname{Tor}_1^X(\omega_B,B)$, lift a canonical-module element $\eta$ to a free resolution, and take a preimage of $g\tilde\eta$ under its first differential. Modulo $B$ this defines the required Tor class, independent of lifts, and agrees with contraction on the smooth locus. Thus the original wedge-length argument applies, with precisely the displayed kernel as the HRR correction. General hyperplanes avoid the exceptional points, so the sectional-genus estimate is unchanged.

For smooth normalization the correction is $2\Delta$, twice the number of double points in a local stabilization, and
$$
2\Delta\le 2\ell(B/A).
$$
The first assertion is the [Artin–Nagata formula](https://arxiv.org/html/2308.05284v1#S1.E3); the second is upper semicontinuity of the cokernel of the ambient-to-normalization algebra map in the stabilization. The same bounded-support conclusion holds for locally complete-intersection normalizations by the complete-intersection version discussed in [Stevens, §1.3](https://arxiv.org/html/1512.03642v1#S1.SS3). Equality with $2\ell(B/A)$ holds for separated pairs, not for all isolated singularities. For arbitrary singular normalizations the weighted kernel is the justified statement.

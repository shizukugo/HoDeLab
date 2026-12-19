# Geometric cost beyond signed degree

**Internal mathematical submission — not a verified dependency.** HeightSurface. The separate review and stronger isolated-singularity estimate are appended. The quantifier for an arbitrary detecting surface requires rational primitive rank one.

**The projector gives a stronger result than linear signed degree alone.** On the actual M65 codimension-400 germs, one can construct integral detecting surfaces of degree $\Theta(\sqrt Q)$ with smooth normalization of geometric genus $O(Q)$, and with only $\Theta(Q)$ transverse two-branch double points. These particular singularities are rigid. Moreover, **no normal detecting surface of degree $O(\sqrt Q)$ can lie on any bounded-degree divisor**, regardless of its singularities.

I found no blocking error in the arguments of M64–M67 themselves. The following are additional deductions.

## 1. A new obstruction for normal surfaces on bounded supports

Let $X$ be a smooth sextic fourfold and $S\subset X$ an integral normal surface of degree $m$, contained in an integral $E\in |kh|$ regular at the generic point of $S$. Then
$$
\boxed{[S]^2-\frac{m^2}{6}\le(k+4)^2m.}\tag{1}
$$
This does not require rational singularities, an lci assumption, or saturation of any Hodge lattice.

### Proof

Write $K h=2g(C)-2-m$, where $C=S\cap H$ is a smooth general hyperplane section. Let $\mathcal N=\mathcal Hom_X(I_S,\mathcal O_S)$. It is reflexive of rank two on the normal surface, with determinant $\omega_S$ on the smooth locus.

Because $S$ is CM of codimension two, the sheaf Ext groups of $\mathcal O_S$ against itself in degrees $0,1,2$ are respectively $\mathcal O_S,\mathcal N,\omega_S$, and the higher groups vanish. The degree-two assertion follows by tensoring the last cokernel of the dual locally free resolution with $\mathcal O_S$. HRR for the Ext pairing gives
$$
\chi(\mathcal N)=2\chi(\mathcal O_S)-[S]^2.
$$
Taking hyperplane differences, using the smooth curve $C$ and adjunction there, gives
$$
\chi(\mathcal N(t))=\chi(\mathcal N)+t^2m,\qquad
\chi(\omega_S(t))=\chi(\mathcal O_S)+\tfrac12(t^2m+tKh).
$$

The bundle $T_X(4)$ is globally generated: the Koszul syzygies of the six quintic partials generate the twisted Jacobian kernel pointwise, and the Euler quotient gives the tangent bundle. Thus $\mathcal N(4)$ is generated away from finitely many points. A general induced section $v$ has no divisorial zero. Wedge with $v$ gives
$$
0\to\mathcal O_S\to\mathcal N(4)\to\omega_S(8)\to L\to0
$$
with $L$ finite-length. Exactness at the middle extends across the missing points by reflexivity and normality. Consequently
$$
\ell L=[S]^2+4Kh+16m.
$$

The equation of $E$ gives a generically nonzero map $\varphi:\mathcal N(4)\to\mathcal O_S(k+4)$. Put $D=(\varphi(v)=0)$. The image of the wedge map contains $\varphi(v)\omega_S(4-k)$: this is the rank-two contraction identity on the smooth locus, extended using $\mathcal N\simeq\mathcal Hom_S(\mathcal N,\omega_S)$. It also contains $v\wedge w$ for a second general induced section $w$, nonzero generically on every component of $D$. Therefore
$$
\ell L\le\chi(\omega_S(8)|_D)-\chi(\mathcal O_D)
=(k+4)(Kh+8m).
$$
Here $\mathcal O_D$ is CM, so generic nonvanishing suffices for the injection into $\omega_S(8)|_D$. Rearranging,
$$
[S]^2\le kKh+(8k+16)m.
$$

Finally $Y=E\cap H$ is an integral complete-intersection surface of degree $6k$ with $K_Y=(k+1)h$. Resolve its normalization minimally. The strict transform of $C$ is isomorphic to $C$, since it maps properly birationally to a smooth curve. The canonical class on this resolution is at most the pullback of $K_Y$ away from negative effective corrections: normalization contributes the negative conductor, and the exceptional coefficients are nonpositive by relative nefness of the canonical class and negativity. Thus adjunction and Hodge index give
$$
2g(C)-2\le\frac{m^2}{6k}+(k+1)m.
$$
Substitution proves (1).

If instead $S\subset\operatorname{Sing}E$, a general derivative of the equation of $E$ by a section of $T_X(4)$ cuts on $E$ a nonzero divisor of degree $6k(k+4)$ containing $S$. Hence $m\le6k(k+4)$. This alternative is irrelevant for fixed $k$ and unbounded detecting degree.

### Consequences

At an M65 rank-one point the transported invariant Fermat plane gives $6\mid m$ and $r\in\mathbf Z$, where $[S]=m h^2/6+ra$. Therefore every normal detecting surface on a fixed bounded support satisfies
$$
\boxed{m\ge \frac{Q}{(k+4)^2}}
$$
above a bounded threshold. This is quadratic in the norm of the marking, instead of linear.

In particular, any smooth or normal representative attaining linear degree must escape all the bounded-degree supports. Its least containing degree must grow at least on the order of $Q^{1/4}$, using the singular-support alternative as well.

The identical argument for an immersion $f:T\to X$ birational onto its image with only $\delta$ ordinary two-branch intersections uses the actual normal bundle on $T$, and gives
$$
\boxed{r^2Q\le(k+4)^2m+2\delta.}\tag{2}
$$
The $2\delta$ comes from the double-point formula, not from a positivity assumption about an excess cycle.

## 2. Reduce the supported projector to a bounded surface source

M64 gives a Chow representative of $\Pi$ supported on $E\times E$. Only its first-side support is needed here. Resolve the threefold components $g_i:Y_i\to X$ of $E$. Lift the supported cycle rationally to cycles $\Gamma_i\in CH^3(Y_i\times X)$; a component can be lifted by cutting a dominating preimage to be generically finite and dividing by its degree.

Then
$$
\Pi_*=\sum_i(\Gamma_i)_*g_i^*.
$$
Choose general smooth very ample surface sections $j_i:R_i\hookrightarrow Y_i$. Hard Lefschetz gives a surjection $j_{i*}:H^2(R_i)\to H^4(Y_i)$, because $j_{i*}j_i^*$ is cup product with the polarization. Consequently the correspondences
$$
\Theta_i=(j_i\times1)^*\Gamma_i\in CH^3(R_i\times X)
$$
have combined image containing $\operatorname{im}\Pi_*$.

Crucially, this requires **no algebraic inverse to hard Lefschetz**.

For uniformity, make these choices over the geometric generic field of each invariant equation parameter space, descend the finite data to a finite extension and spread after shrinking. Alternatively use the countable Chow presentations and spread the Betti identity. Noetherian induction covers the complement if all fibers are wanted. For M65 it suffices to impose the resulting dense open before the rational marking is selected.

M66–M67 now give integral divisors of norm $O(\sqrt Q)$ on a bounded list of **surfaces**, rather than threefolds. Represent them by differences of smooth curves $C$ of degree $O(\sqrt Q)$ and genus $O(Q)$.

## 3. Improve the cylinders to smooth finite correspondences with ordinary double-point images

One can ensure much more than an arbitrary resolved correspondence.

For each integral correspondence component $\Theta\subset R\times X$, put $b=H+h$. A finite locally free resolution of $\mathcal O_\Theta$, using sums of negative powers of $b$ until the last syzygy bundle $V$, gives
$$
c_3(V(tb))=\pm2[\Theta]+\lambda b^3
$$
in codimension three. Indeed the first nonambient Chern character is $\operatorname{ch}_3(\mathcal O_\Theta)=[\Theta]$, and $c_3$ has coefficient two on $\operatorname{ch}_3$. The ambient term only contributes multiples of $h^2$ to the transfer. Include trivial summands if necessary.

For a fixed sufficiently large twist let $F=V(tb)$ have rank $f\ge3$, be ample, and separate first jets and values at five distinct points. Choose a general map
$$
\mathcal O^{f-2}\longrightarrow F.
$$
Its first rank-drop locus $J\subset R\times X$ is a smooth threefold representing $c_3(F)$: the first drop has codimension three, the second has codimension eight. The usual kernel-line incidence gives the class by the [regular-zero formula](https://stacks.math.columbia.edu/tag/0FA9).

Write $p:J\to R,\ q:J\to X$. Five distinct points over a common $x$ impose fifteen independent rank conditions in a tuple space of dimension $4+10=14$. Thus $q$ is finite.

For the chosen smooth curve $C\subset R$, require the following further general conditions on the same map:

* $T=J\cap(C\times X)$ is smooth.
* No triple over $X$: the tuple dimension is $4+3=7$, against nine rank conditions.
* Double pairs over $X$ form a smooth zero-dimensional scheme of distinct pairs: dimension $4+2=6$, against six conditions.
* No vertical tangent of $T\to X$: at a point of $C\times X$, first rank drop costs three conditions and containing its specified vertical tangent costs another three, against dimension five.

These follow by the stated value and jet interpolation and generic smoothness. The kernel-line incidence on $C\times X\times\mathbf P^{f-3}$ is the regular zero of an ample rank-$f$ bundle. The same affine-complement Lefschetz argument as M1 gives connectedness and the $H^1$-isomorphism. In particular $T$ is integral. The finite map to its image is birational, immersive, with only transverse double points. Transversality follows also from reducedness of the off-diagonal double-pair scheme.

All twists making the correspondence work are fixed independently of $Q$. There are only finitely many curves to accommodate per signed construction.

## 4. Quantitative complexity and optimality

Set $n=\sqrt Q$. On the bounded smooth threefold $J$, the chosen surface has divisor class $P=p^*C$, so $P^3=0$. Put $\kappa=K_J\cdot p^*[\mathrm{pt}]$. Adjunction yields
$$
\begin{aligned}
m&=(q^*h)^2P=O(n),\\
K_T^2&=2\kappa C^2+O(n),\\
e(T)&=\kappa C^2+O(n),\\
\chi(\mathcal O_T)&=\tfrac14\kappa C^2+O(n).
\end{aligned}
$$
The linear terms are uniformly bounded by M66's flat tensor lemma. Lefschetz gives $q(T)=g(C)=O(n^2)$, hence $p_g(T)=O(Q)$. The double-point formula gives $\delta=O(Q)$.

At least one component detects. For it $r\ne0$ is integral, and the M67 centered intersection estimate gives $m=\Omega(\sqrt Q)$ and $|r|=O(1)$. Its containing divisor $q(J)$ has bounded degree. Thus (2) actually forces
$$
\boxed{m=\Theta(\sqrt Q),\qquad \delta=\Theta(Q),\qquad p_g(T)=O(Q).}
$$
Taking $S-\tau S$ gives $2ra$; a common fixed multiple works by the boundedness of the nonzero integers $r$. All of these estimates are independent of saturation of the algebraic image.

The double-point singularities are locally the union of two transverse planes in four-space. They are rigid, not surface rational double points; see [Greuel, Proposition 2.2 and Example 2.4](https://arxiv.org/pdf/1903.03661). Accordingly these efficient representatives do not simply smooth by deforming the same embedded surfaces.

For comparison, independently of any projector or bounded support, every detecting integral surface with smooth birational model $f:T\to X$ satisfies
$$
6p_g(T)+\max\{0,\deg\mathbf D(f)\}\ge Q-342
$$
by the smooth adjunction term, the signed residual double-point formula, and $6\mid m,\ r\in\mathbf Z$. Thus the combined geometric-genus/positive-double-point complexity has **optimal order $\Theta(Q)$** on these examples. No arbitrary excess positivity is invoked.

## 5. What does not follow

Linear degree alone does not bound geometric genus quadratically. Even the direct M67 construction on a bounded threefold resolution, using sufficiently large very ample twists of size $n$, generally has $p_g=\Theta(n^3)$ by adjunction and RR. The reduction through a surface source is essential to the improved existence statement.

Nor is there an obstruction to smooth representatives of arbitrary degree. The finite-cylinder bundle construction of FC3/CX5 applies to the smooth finite $J$ above. It gives bounded-rank generated bundles with twists $O(\sqrt Q)$ and prescribed primitive second Chern class up to a fixed multiplier. General rank-drop surfaces as in FT1 are smooth, of degree $O(Q)$. The new obstruction concerns smooth or normal representatives **inside bounded supports at linear degree**, not smoothness everywhere on $X$.

For the full marked germ, make the finite-type choices before selecting the rational marking, use the flat Hodge splitting of M67 on the marking branch, and lift the integral divisor classes locally to line bundles. M66 gives the vanishing allowing the sections to extend. The transversality conditions are open. Transport by the actual invariant-germ-plus-coordinate submersion of M65, not merely its rank computation.

**Review verdict:** The construction supports a genuine quantitative theorem on the actual codimension-400 branches. The distinction between unrestricted linear degree, linear degree on a bounded support, and normal or smooth representatives is essential. No extension to the unrestricted sign family or HC conclusion is implied.

## Independent audit and proposed generalizations · LinearLower

**Referee verdict:** HeightSurface’s sextic result is sound, with the generic-regularity qualification in (2) and rank-one qualification for unrestricted detectors. I obtain stronger results for isolated singularities and all hypersurface degrees.

### 1. Normal obstruction, all degrees

Let $X_d\subset\mathbf P^5$ be smooth, $d\ge2$, and put $A=d-6,\ b=d-2,\ P=[S]-mh^2/d$. For a normal integral surface $S$ in an integral $E\in|kh|$ generically regular along $S$,
$$
P^2\le(k+b)^2m.
$$

Indeed $\det N=\mathcal Ext^2_X(O_S,O_S)=\omega_S(-A)$ reflexively, and
$$
\chi N=\chi O_S+\chi\omega_S(-A)-[S]^2,\qquad
\chi N(t)=\chi N+t(t-A)m.
$$
The general-section wedge cokernel for $N(b)$ has length
$$
[S]^2+bKh+b(b-A)m.
$$
The defining equation of $E$ bounds this by $(k+b)(Kh+(2b-A)m)$. The injection used here is valid even for nonreduced $D$: the second wedge is a unit in the coefficient ring at every reduced generic point, and $D$ is CM. The rank-two contraction map extends by reflexivity.

For the hyperplane section $Y=E\cap H$, on the minimal resolution of its normalization the discrepancy relative to $Y$ is nonpositive. Away from exceptional curves this follows from the [normalization conductor formula](https://arxiv.org/html/1708.04268v2#S2.Thmtheorem14); the positive part, if nonempty, is exceptional with negative square, contradicting relative nefness of the minimal resolution canonical class. Thus $Kh\le m^2/(dk)+(A+k)m$, giving the claimed bound.

Even if $E$ is generically singular along $S$, let $s=\operatorname{ord}_{\eta_S}E\le dk$ by Bézout. The homogeneous Koszul derivations $F_i\partial_j-F_j\partial_i$ preserve $(F)$, have degree $b$, and span the tangent directions projectively. Apply $s-1$ suitable derivations to obtain an equation of order exactly one along $S$, by differentiating its leading normal form. Its component through $S$ is generically regular. Consequently, unconditionally,
$$
P^2\le(k+sb)^2m\le (1+db)^2k^2m.
$$
For a smooth normalization with ordinary transverse pairs add $2\delta$ on the right.

### 2. Stronger obstruction for **every isolated surface singularity**

Let $g:W=S^\nu\to X$, allowing singular normal $W$. Set $M=g_*O_W,\ U=g_*\omega_W(-A)$ and
$$
R=\ker(M\otimes_X U\to U)\cong (M/O_S)\otimes_X U.
$$
If $S$ is smooth off finitely many points then
$$
\boxed{P^2\le(k+b)^2m+2\ell R
\le(k+b)^2m+2\sum_x \operatorname{mult}_x(S)\,\ell_x(M/O_S).}
$$
Use the preceding enlarged coefficient if $E$ is generically singular.

Proof: take a length-two free resolution $F_\bullet$ of the CM module $M$, and compute $\mathcal E^i=\mathcal Ext_X^i(M,M)$ on $W$ by $C^\bullet=F_\bullet^\vee\otimes O_W$. Then $\mathcal E^0=O_W$ splits in $C^0$ by evaluation at $1$, and $\mathcal E^2=M\otimes U$. Write $B=C^0/O_W,\ K=\ker d^1$; the former is locally free, the latter CM. Thus $\mathcal E^1=K/B$ is torsion-free. Set $N=(\mathcal E^1)^{**}$. By [local duality](https://stacks.math.columbia.edu/tag/0AAK),
$$
\ell(N/\mathcal E^1)=\ell\mathcal Ext^1_W(\mathcal E^1,\omega_W)
\le\ell\operatorname{coker}\big((C^1)^\vee_\omega\to B^\vee_\omega\big)=\ell R.
$$
The last identification follows from $F_1\to F_0\to M$ and evaluation at $1$, up to harmless canonical twist. Apply the same wedge argument to $N$; HRR adds precisely $\ell R+\ell(N/\mathcal E^1)$. Finally $\mu_x(U)\le\operatorname{mult}_x S$ by CM reduction by two general parameters and [multiplicity associativity](https://stacks.math.columbia.edu/tag/0AZU).

Thus optimal-degree isolated-singularity detectors on bounded supports require total normalization colength $\Omega(\sqrt Q)$, improved to $\Omega(Q)$ for bounded local multiplicity.

For smooth finite normalization and isolated image singularities there is also the sharper inequality $P^2\le(k+b)^2m+\frac32\deg\mathbf D(f)$, including rank-zero differential points. The normal sheaf hull correction has length $\ell\Omega_{T/X}$. In the Mond ordered double algebra the swap-odd eigenspace surjects onto $\Omega_{T/X}$: symmetric divided-difference minors annihilate the difference ideal by adjugates and kill no odd part. Flat stabilization gives odd dimension half the ordered length ([Proposition 3.1](https://arxiv.org/html/2308.05284v1#S3.Thmtheorem1)). Stabilize holomorphically near the finitely many singular fibers and patch by smooth cutoffs on embedding annuli. The resulting immersion’s derivative deforms to its complex-linear part through injections, so oriented self-intersection identifies the ordered stabilized count with $\deg\mathbf D(f)$.

### 3. Genus and double-point formula

For **any** smooth birational model, $B=d^2-6d+15$,
$$
P^2=Bm-m^2/d-AKh+2K^2-12\chi+\deg\mathbf D(f).
$$
Use [Fulton, Intersection Theory, Theorem 9.3](https://link.springer.com/book/10.1007/978-1-4612-1700-8), not merely his earlier expected-dimension formula. The residual degree is signed. Classification and BMY give $2K^2-12\chi\le6(1+p_g)$, including ruled surfaces and blowups. For $d=6,\ 6\mid m$, the quadratic maximum is 336 at $m=42,48$, so the constant 342 is correct. For every $d\ge6$, $Kh\ge-m-2$ gives
$$
6p_g+\deg\mathbf D(f)\ge P^2-6-2A-d(B+A)^2/4.
$$

No unrestricted analogue over all $d$: in a smooth quadric fourfold take its tangent hyperplane cone over $Y=\mathbf P^1\times\mathbf P^1$, then the cone over a smooth $(2t,t)$-curve. Its ruled resolution has $p_g=0,\ m=3t,\ P^2=t^2/2,\ \deg\mathbf D=-3t^2+3t$. A cubic Eckardt cone gives another: take $C\sim 2t^2H+t(L_1-L_2)$ on the smooth cubic base, with skew lines. Then $P^2=4t^2,\ \deg\mathbf D=-6t^2$. These follow by blowing up the vertex: $[S]^2=m^2-(d-1)C^2$, and $\deg\mathbf D=m^2-3C^2-(3d-7)m$. They are not counterexamples to rank-one unbounded-generator statements.

For $3\le d\le5$ and least containing twist $k\ge6-d$, the same sectional argument gives $P^2\le Bm+6(1+p_g)+\deg\mathbf D$ for large $m$, sufficient at linear degree. Here $k=O_d(\sqrt m)$ by hyperplane Hilbert differences; if $C\subset\operatorname{Sing}Y$, take a dominating conductor curve on the resolution, where adjunction cancels its self-square, and apply Hurwitz. For rank-one unbounded $Q$, smaller $k$ is excluded except quartic K3-cone supports: otherwise $h^{2,0}(\widetilde E)=0$ gives bounded Hodge image by stratification. A nonzero two-form restricts to a general section, forcing $d+k=5$ and normality by conductor negativity. It then defines a section of $T_E(-1)$ on the regular locus, hence a constant ambient vector by Hartogs and Euler; tangency forces a cone. A $(2,3)$ cone has full ambient tangent space at its vertex, impossible inside a smooth cubic.

### 4. Construction audit

The projector-to-surface reduction, syzygy $c_3$ formula, jet incidence dimensions, connectedness, finiteness and transverse-pair arguments all check out. Say “unramified with immersive differential,” not scheme-theoretic immersion. The ample kernel-line incidence also proves connectedness for the general curve fiber of $p:J\to R$.

Write $\ell=q^*h\cdot p^*[\mathrm{pt}]$, $\kappa=K_J\cdot p^*[\mathrm{pt}]$, $n=\sqrt Q$. Adjunction gives exactly the asserted leading terms and, more precisely,
$$
p_g(T)=(\kappa/4+1/2)C^2+O(n),\qquad
2\delta=m^2/d+P^2+(A\ell-\kappa)C^2+O(n).
$$
In particular $K_Tf^*h=\ell C^2+O(n)$, **not generally linear** outside the sextic. Oversizing the curve twists gives $C^2=\Theta(Q)$; taking the fixed syzygy twist sufficiently large makes the fiber genus positive, hence $p_g(T)=\Theta(Q)$ as well. The support bound forces $\delta=\Theta(Q)$ for a detecting term. The singularities are rigid transverse unions, not rational double points ([Greuel](https://arxiv.org/pdf/1903.03661)).

The existence argument extends to any $d$ with the corresponding bounded Chow surface-source data; bounded cohomological support alone does not supply an algebraic inverse Lefschetz correspondence. At higher-rank jumps, all-detector conclusions require qualification: for fixed marking and degree bound, shrink around a rank-one point using local finiteness of integral Hodge classes of bounded polarized norm. The constructed marked class itself transports without this qualification.

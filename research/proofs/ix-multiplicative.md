# IX.32a · A multiplicative inverse for a rational function with moving ramification

All varieties are over $\mathbf C$; all cohomology and cycle coefficients are rational. Write $U\subset\mathbf G_m$ for a nonempty open and $X\to U$ for a smooth projective family of polarized K3 surfaces. Write $V=R^2f_*\mathbf Q$, $H=h^\perp\subset V$. Assume **no finite-monodromy constituent of $H$**. This includes the absolutely irreducible rank-seven systems of IX.26 taken together over the real cubic field, with either scalar sign twist. It implies no constant constituent even after pullback by any finite cover.

Let $F:\mathbf P^1\to\mathbf P^1$ be a rational function of degree $e$, and put
$$ r=\sum_{a:\,F(a)\in\mathbf G_m}(e_a(F)-1)=\#\{\text{distinct zeros and poles of }F\}-2>0. $$
The second formula is Riemann–Hurwitz. For varying $s\ne0$ let $Y_s$ compactify the K3 family $x=sF(w)$ in a smooth projective threefold. Write $B_s=\{w:sF(w)\in U\}$ and $Y_s^o\to B_s$ for the smooth open family; retain ramification points over $U$. Over a suitably small open of the $s$-line these families and all their boundary strata can be taken topologically locally trivial.

**Theorem.** Suppose $a:H\to H$ is a flat Hodge morphism. If $Y_s$ is uniruled for very general $s$, there is a relative algebraic correspondence inducing $a$ on $H$ after shrinking $U$. More generally it suffices to realize the endomorphism induced by $a$ on
$$ C_s=\operatorname{im}\big[ H^1_c(B_s,H_{sF(w)})\to H^1(B_s,H_{sF(w)})\big] $$
as a map on its canonical copy in $H^3(Y_s)$, with **image in that copy**, for very general $s$. The inverse is a compact diagonal sandwich divided by $-r$. No invertibility theorem about convolution of perverse sheaves, or algebraicity of a projector on a fourfold, is required.

## 1. The first compactification and the precise map

Choose a smooth projective model $\bar X\to\mathbf P^1_x$ unchanged over $U$. Normalize $\bar X\times\mathbf P^1_s$ in the cover $F(w)=x/s$, then resolve the total space, functorially for smooth maps and unchanged over the smooth locus. Denote the result by $\mathcal Y$. Here and below one can take the strong resolutions of [Bierstone–Milman–Temkin, Theorem 1.1 and §6](https://arxiv.org/abs/0905.3580). On a nonempty open $W\subset\mathbf G_m$ the map $\mathcal Y\to\mathbf P^1_s$ is smooth projective, and the indicated open consists of the original smooth pullbacks. The rational map to the $w$-line is regular on the open; if a global map is desired take the closure of its graph before resolving. Near $x\in U$ the graph description and normalization coincide, including over $s=0,\infty$.

The maps
$$ H^3_c(Y_s^o)\xrightarrow{\mu}H^3(Y_s)\xrightarrow{\rho}H^3(Y_s^o) $$
identify $\operatorname{im}\mu$ isomorphically with $C_s$ by $\rho$. Indeed compact and ordinary Leray in degree three give only $H^1_c(B_s,V)$ and $H^1(B_s,V)$ respectively since the odd cohomology of K3 vanishes. The constant summand contributes nothing to the image on a punctured sphere. On the compact curve the decomposition theorem for the proper map from the smooth model gives only $H^1(\mathbf P^1,j_*V)$ from full supports in total degree three, with the rest supported at points. Compact supports on the open surject onto this group, which injects into ordinary open cohomology by the curve exact sequences. Point supports receive and give nothing by these maps (or use the weight-three image and duality). See [de Cataldo–Migliorini §§1.6, 1.8–9](https://arxiv.org/abs/0712.0349), [Saito §§1.3–4](https://arxiv.org/abs/1605.00435), and [IX.25 §1](ix-convolution-geometry.md). Hence
$$ H^3(Y_s)=\operatorname{im}\mu\oplus\ker\rho. $$
These are Hodge substructures varying as local systems. The identification and the induced action of $a$ are Hodge by functoriality of parabolic cohomology of polarizable variations, or by the Hodge-module intermediate extension. Extend $a$ by zero on $h$.

Under uniruledness **every** rational Hodge endomorphism of $H^3(Y_s)$ is algebraic. Resolve a generically finite dominant map from $D\times\mathbf P^1$ for a smooth projective surface $D$ by smooth blowups. Pullback and pushforward split $H^3(Y_s)$ up to the degree. On the source in degree three there are only $H^1$'s of curves or surfaces twisted by $-1$, and $H^3(D)$, by the projective bundle and blowup formulas. These decompositions and the required splittings in degree three are algebraic: use the blowup correspondences, the weak Lefschetz injection on $H^1$ of a surface into that of a smooth ample curve, a splitting up to isogeny on Picard varieties, and the dual surjection and splitting for $H^3(D)$ (equivalently the Lefschetz isomorphism for the surface and its inverse via the Picard variety). Between curve $H^1$'s use divisor classes. Thus the indicated split lift of $C_s(a)$ extended by zero on $\ker\rho$ is algebraic, not just an endomorphism modulo unspecified boundary maps.

For the general hypothesis let $A_s$ be any actual correspondence on $Y_s$ inducing the required map on $\operatorname{im}\mu$. Spread it, after shrinking $W$, as a relative codimension-three correspondence $A$ over $W$. In detail, use the countable union of relative Hilbert schemes for finite rational combinations of cycles, stratified into connected smooth strata. Equality of the indicated maps is flat on each stratum. Some stratum dominates, and a closed point of its generic fibre provides a finite étale multisection on an open. Trace and divide by its degree; the prescribed action is common to every branch. This argument uses only an equality in cohomology.

## 2. The compact inverse and the signed intersection

For variable $t\in U$ make the second base change
$$ s=t/F(z),\qquad x=t F(w)/F(z). $$
Normalize the pullback of **the same** $\mathcal Y$ and resolve as above to obtain a smooth projective fourfold $Z_t$ fibred over $\mathbf P^1_z$. One can perform this with $t$ variable and shrink its nonempty open. Over $T_t=\{z:t/F(z)\in W\}$ the model is exactly the smooth pullback. There is a divisor
$$ D_t=\overline{\{x=t,\ w=z\}}\simeq X_t\times\mathbf P^1_z $$
giving a codimension-three correspondence $\Gamma_t:X_t\dashrightarrow Z_t$ by pullback and Gysin. We have in rational Chow correspondences
$$ {}^t\Gamma_t\circ\Gamma_t=-r\Delta_{X_t}.\tag{1} $$

To see this, near common zeros or poles along $w=z$ use local coordinates in which $F$ or $1/F$ is the $m$th power. The equation is a ratio of equal powers with $x/t$ a unit. Normalization separates the $m$ branches near $x=t$ and each is smooth. In particular there is no intersection with the residual divisor there. At nonzero finite values the whole space near the diagonal has transverse coordinates $w,z$ since the K3 family is smooth. The pullback of $x=t$ is $D_t$ with multiplicity one plus the residual divisor of $F(w)-F(z)$ after dividing by $w-z$. On $D_t$ this residual equation vanishes to order $e_a(F)-1$ over each interior critical point $a$ and nowhere else. The full line bundle of $x=t$ restricts trivially to $D_t$. Hence the normal class pushes to $-r$ on $X_t$, proving (1) by self-intersection. Resolving does not modify these smooth neighborhoods. This uses a single diagonal, not a difference of deck graphs. For $F(w)=w^4(w-1)$ the only interior critical point is $4/5$, so $r=1$.

## 3. The relative support argument

Let $Z_t^W\to T_t$ denote the smooth pullback over the $z$-open, with the **full compact** fibres $Y_s$. Let $p:P_t\to T_t$ be the affine-curve family of pairs $(z,w)$ with $z\in T_t,\ sF(w)\in U$, and let $q^o:Z_t^o\to T_t$ be the corresponding open family of the $Y_s^o$. Write $g:P_t\to U$ for $x=tF(w)/F(z)$, and $i:T_t\to P_t$ for $w=z$. Note $gi=t$; the section $i$ is proper over $T_t$ even though $p$ is not.

Use compact supports **only in the fibre direction**:
$$ \mathbf H^4(T_t,Rq^o_!\mathbf Q)\longrightarrow H^4(Z_t^W). \tag{2} $$
The diagonal Gysin of $u\in H_t$ has a lift to the left since its support there is $X_t\times T_t$. It is the image of the ordinary section Gysin with local coefficients
$$ H_t(-1)\xrightarrow{i_*}\mathbf H^2(T_t,Rp_!g^*H)
      =H^1(T_t,R^1p_!g^*H). \tag{3} $$
Here $R^0p_!=0$ on that coefficient and $R^2p_!=0$ by duality: the image of the fundamental group of each $B_s$ has finite index on the $x$-line, and $H$ has no finite constituent. The restrictions are locally trivial families of pairs after the initial shrinking. The equality in (3) is the unique Leray degree, not a choice of lift.

For precision about (3), the K3 derived direct image over $U$ splits into its three even cohomology sheaves in their own degrees. Use the unit and the relative class $h^2/(h,h)$ with integration as retractions, or a fixed decomposition-theorem splitting inducing the identity on cohomology. Pull this splitting back to $P_t$ and then to the section. The cohomology of a single K3 fibre in degree two is unchanged by the choice. The map with support on the section is the Thom morphism for the base divisor with these coefficients, by smooth base change and the projection formula; as a morphism on locally constant complexes it commutes with their splitting. Thus the primitive class in the K3 fibre maps through precisely the indicated coefficient Gysin. In particular this map is natural for **every** flat $a$, with no geometric assumption about $a$.

The Leray filtration for (2) over the affine curve $T_t$ sends (3) to the canonical subspace $H^1(T_t,R^3q_*\mathbf Q)$ of $H^4(Z_t^W)$, where $q:Z_t^W\to T_t$. On coefficients this is exactly the first compactification map $\mu$ on the primitive part. This follows functorially from Leray: the only base degrees on $T_t$ are 0 and 1, and on the open K3 fibration in degree three the only compact base degree in $w$ is 1. In particular no injectivity on $H^1$ of a quotient by boundary residues is being assumed.

Pull $A$ back over $T_t$ and close it in $Z_t\times_{\mathbf P^1_z} Z_t$, as a codimension-four correspondence $\widetilde A_t$ on $Z_t\times Z_t$. Restriction of its action is the relative correspondence action on the compact fibres over $T_t$ by proper base change. The functorial Leray action on $H^1(T_t,R^3q_*\mathbf Q)$ is induced by that coefficient map. By §1 on $R^1p_!g^*H$ it satisfies $A\mu=\mu a$ (where $a$ acts on these coefficients). Naturality in (3) now gives
$$ \big(\widetilde A_t\Gamma_t u-\Gamma_t au\big)|_{Z_t^W}=0. \tag{4} $$
It is important that $A$ was chosen to have no leakage out of the compact image. No such condition is imposed on the closure at the missing $z$-values.

## 4. Why the last boundary cannot contribute

Do all constructions with $t$ variable, closing relative correspondences before taking fibres and shrinking again. The kernel of restriction $H^4(Z_t)\to H^4(Z_t^W)$ as a local system in $t$ has only finite monodromy. In fact it is a quotient of cohomology with supports over the omitted $z$-points. For an omitted $s=b\ne0,\infty$ the roots of $F(z)=t/b$ are distinct for general $t$. The germs are those of the fixed morphism $\mathcal Y\to\mathbf P^1_s$ over $b$, permuted as these roots. At $s=0$ or $\infty$ the germ at each pole or zero of $F$ is a fixed power base change of that same fixed morphism: locally the new base coordinate is a power times $t$ or $1/t$. Extracting one root of $t$ removes that unit. Normalization and the chosen resolution preserve these identifications, by functoriality for smooth local maps (the coordinates can also be taken étale locally). Excision gives the claim. In particular the new branch values over smooth $s$ were **not** removed as a family of extra boundary components.

Both maps in (4) are maps of local systems, the first by algebraic cycles and the second by flatness. By the hypothesis on $H$ their difference in that kernel is zero. This proves on the complete fourfold
$$ \widetilde A_t\Gamma_t|_{H_t}=\Gamma_t a. $$
Combining with (1), the desired relative correspondence is
$$ \boxed{\displaystyle -\frac1r\,{}^t\Gamma_t\,\widetilde A_t\,\Gamma_t}. $$
If desired cut by the usual primitive projector on the original K3. A monomial $F$ with no interior ramification gives $r=0$ and is not covered. A constant part of a K3 variation cannot be treated by ignoring the last boundary. This proof neither assumes that every weight-three Hodge structure of level one is supported on curves nor uses a conjectural algebraic quadruple-product Leray splitting.


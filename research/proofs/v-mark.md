# VM · One marked sextic germ: Grassmannian realizations and a specialization obstruction

All varieties are over $\mathbf C$. A jet of order $r$ of a smooth pointed base is its **whole** local ring modulo $\mathfrak m^{r+1}$. A lift of a subvariety means an embedded flat lift of that particular subvariety. We work with rational cohomology, integral $K_0$ of perfect complexes, and rational Chow groups unless indicated otherwise.

**Results.** On a *fixed* good Fermat-anchored marked germ there is a geometric normal form at every finite order: a closed embedding into the **same** $\operatorname{Gr}(4,8)$, with both induced rank-four bundles slope-stable on the center and with prescribed integral virtual classes on the jet. Two smooth connected inverse Schubert surfaces have opposite prescribed primitive parts. For each order the construction works for **every** sufficiently large Plücker exponent $n$. Only the threshold is not controlled in the order.

In this construction liftability is **not closed**, even on a single algebraic curve of embeddings at one fixed $n$, with the same integral $K_0$ classes, slope stability, and smooth connected surfaces throughout. It can go from lifting over the whole marked $r$-jet to not lifting on **any** nonzero marked tangent. At the exceptional point the surfaces still lift on the whole $(2r+1)$-jet after a fixed finite flat multiquadratic change of base. The invisible obstruction space can jump by arbitrarily much. This is not the degree obstruction of [IR12](iv-transport-cost.md). There is also a numerical exclusion of a low-rank semiregularity method **without** any assumption of an algebraic central value (VM5).

## VM1 · Setup and the exact virtual input

For the construction only, take $X_0=(\sum_{i=1}^6 x_i^6=0)\subset\mathbf P^5$, $h=c_1(\mathcal O(1))$, and the involution negating the first three coordinates. Here are the precise earlier inputs:

* In the Jacobian ring $R=\mathbf C[x_1,\ldots,x_6]/(x_i^5)$ put $V=R_6$, $W=R_{12}$, with superscripts denoting polynomial parity in the first three coordinates. By [IR1–3](iv-involution.md), [IR8–9](iv-fixed-center.md) choose and **fix** an indivisible integral primitive invariant Hodge marking $a$, modulo torsion, with period covector $c\in(W^-)^*$ extended by zero on $W^+$. Write $m=\int a^2>0$. The map $V^+\to(V^-)^*$ given by $c(vu)$ has rank 208 and kernel $K$ of dimension ten, and $KV=\ker c$. The marked Hodge germ, transverse to changes of coordinates, is smooth with tangent $K$. In the full 426-dimensional deformation space the Hodge derivative has rank 416. Very general points of the germ have primitive rational Hodge rank one. These choices exist with $m$ arbitrarily large, but below $a$ never changes with the order. The optional extra condition in VM6 can be imposed before fixing $a$.
* Use the algebraic marked base of IR12 and a smooth algebraic slice through the center eliminating the 18 even Jacobian directions. Such a slice is obtained by linear equations complementary on tangent spaces and shrinking; its formal coordinates are $x=(x_1',\ldots,x_{10}')$. Denote the resulting family by $\mathcal X$, its $r$-jet by $X_r$. The family consists of embedded sextics. One can equally work with a transverse slice of the full marked germ by IR3. The ambient hyperplane extends. The usual hypersurface sequence and weak Lefschetz give $H^i(\mathcal O_{X_0})=0$ for $1\le i\le3$, $\operatorname{Pic}X_0=\mathbf Z h$, $\omega_{X_0}=\mathcal O$, $\int h^4=6$. A line bundle on a jet is determined by its restriction, by the square-zero units sequence.
* **Algebraic input for VM2.** IR8 gives $Z\in CH^2(X_0)_{\mathbf Q}$ with $[Z]=a$. Apply [P1–2](finite-flexibility.md) and [P4](compatible-virtual.md) on the smooth marked base (global flat section and $H^3(\mathcal O)=0$). There is a compatible integral system $z_r$ with central Chow character concentrated in degree two, $\operatorname{ch}_2(z_0)=-MZ$, $M>0$ an integer. We do not assume a compatible bundle or an algebraic extension of $Z$. VM4 separately uses IR8 for a spanning set of central algebraic characters.

We may arrange, after one fixed multiplication and replacement of this system, that
$$ z_r^\vee=z_r,\qquad z_r(1)=z_r. \tag{1} $$
Indeed let $j:X_r\hookrightarrow\mathbf P^5_{B_r}$ be the relative Cartier inclusion over the jet ring $B_r$. Then $j_*z_r=0$ in integral $K_0$. To see this, resolve the relative diagonal by the Koszul complex of the tautological map from the first tautological line to the second universal quotient. Its terms are $\mathcal O(-i)\boxtimes\wedge^i Q^*$, $0\le i\le5$. Applied to $j_*z_r$ this expresses its class using coefficients $[R\Gamma(X_r,z_r(-i))]\in K_0(B_r)=\mathbf Z$. These complexes are perfect with derived base change (proper flat finite presentation here, with perfect coefficients; alternatively use the bounded flat Čech complexes with finite cohomology). Their ranks are the central Euler characteristics, zero by Riemann–Roch since $h a=0$ and the Todd class is ambient. Pushforward is perfect by the Cartier resolution locally. Derived pullback of $j_*z_r$ is $z_r-z_r(-6)$ by that resolution. Thus one can take the sum of the six twists $0,\ldots,5$ and add its dual. Centrally $hZ=0$ in rational Chow, because $\operatorname{ch}(z_0)(1-e^{-6h})=0$ before this operation. The new central character is still pure, with $M$ multiplied by twelve. Use this new notation throughout. The diagonal argument is the projective bundle formula in this case; compare [Thomason–Trobaugh, §4](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/tt.pdf).

## VM2 · An actual geometric ray on each full jet

For each $r\ge1$ and **every integer** $n\gg_r 0$ there is a closed embedding
$$ f:X_r\longrightarrow \operatorname{Gr}(4,8)_{B_r},\qquad 0\to G_-^*\to\mathcal O^8\to G_+\to0 \tag{2} $$
where the sequence is the pullback of the universal sequence. Both $G_\pm$ have determinant $\mathcal O(n)$, are generated on the jet, and are slope-stable on $X_0$. In $K_0(X_r)$, writing line bundles for their classes,
$$ [G_+]=(n+4)\mathcal O-n\mathcal O(-1)+z_r,\qquad [G_-]=(4-n)\mathcal O+n\mathcal O(1)-z_r. \tag{3} $$
The central $G_+$ is even 5-regular on $\mathbf P^5$ independently of $n,r$. General triples of the eight sections on each side drop rank on smooth relative surfaces $W_\pm$, connected with $H^1(\mathcal O)=0$ on the center. They are inverse images of Schubert loci, using the two dual Grassmannians. Their exact classes are
$$
\begin{aligned}
[\mathcal O_{W_+}]&=\mathcal O-(n+1)\mathcal O(-n)+n\mathcal O(-n-1)-z_r,\\
[\mathcal O_{W_-}]&=\mathcal O+(n-1)\mathcal O(-n)-n\mathcal O(1-n)+z_r.
\end{aligned} \tag{4}
$$
In particular in central Chow
$$ [W_+]=\binom{n+1}2 h^2+MZ,\qquad [W_-]=\binom n2 h^2-MZ. $$
Unlike an arbitrary application of the section trick, (4) realizes the **specified compatible system** up to explicit line-bundle corrections. It does not say the schemes themselves restrict compatibly as $r$ changes.

**Core bundle.** Resolve the integral virtual input as $[E]-[F]$ with bundles of equal rank on $X_r$ (resolution property as in P3). Choose $l$ large. Use a basis of $H^0(F_0(l))$ lifted to the jet, where subscript zero denotes restriction, and set
$$ A=\ker(\mathcal O^b\twoheadrightarrow F(l)),\qquad T=E(l)\oplus A. $$
Then $[T]=b\mathcal O+z_r$ by (1). The central $T(1)$ is generated, and $H^i(T_0(j))=0$ for $1\le i\le3$, $j\ge0$, also for $i=4$, $j\ge1$. Here and below $l$ is chosen for the stated vanishings. Indeed $F_0(l)$ pushed to $\mathbf P^5$ is 0-regular. The kernel of evaluation there is 1-regular by its sequence, including surjectivity on global sections, and restricts onto $A_0$. For all nonnegative twists surjectivity on sections follows by multiplication. Use the hypersurface sequence for $\mathcal O_{X_0}$, [regularity, multiplication and generation](https://stacks.math.columbia.edu/tag/08A6) ([multiplication](https://stacks.math.columbia.edu/tag/08A7), [generation](https://stacks.math.columbia.edu/tag/08A8)), and [Serre vanishing](https://stacks.math.columbia.edu/tag/01XO). Lifting sections across a small extension with kernel $J$ uses just $H^1$ of the central bundle tensored with $J$; generation persists by Nakayama.

**Compression and embedding.** Put $U=T\oplus\mathcal O^{n+4-b}=U'\oplus\mathcal O^8$, with $U'$ of rank $n-4$. Take
$$ (\alpha,\beta):\mathcal O(-1)^n\longrightarrow U'\oplus\mathcal O^8. $$
A general central $\alpha$ is surjective everywhere: matrix values are free and rank failure has codimension five on a fourfold. Lift it to the jet. On its rank-four kernel $L$, a general $\beta$ is injective everywhere with bundle cokernel by the same count. Then $G_-=L^*$, $G_+=\operatorname{coker}(\alpha,\beta)$, giving (2)–(3). For two distinct central points the evaluations of $\beta$ on $L$ are independently arbitrary, since its entries are linear forms. The same is true on a length-two tangent vector: over the length-two scheme $L$ is a direct summand, and linear forms supply all first values there. On full-rank evaluations the map to the space of four-planes is smooth. Equality at distinct points costs 16 conditions with eight parameters, and vanishing derivative on a tangent line costs 16 with seven parameters. Hence a general choice separates points and tangent directions. This gives a closed immersion: it is [proper quasi-finite, hence finite](https://stacks.math.columbia.edu/tag/02LS), and its nonempty central fibers are single reduced points by tangent separation, so the map on structure sheaves is surjective by Nakayama. The same surjectivity persists over the Artin base. This argument varies only the eight rows $\beta$ after fixing $\alpha$.

**Stability and sections.** Centrally the two presentations are
$$ 0\to\mathcal O(-1)^n\to U\to G_+\to0,\qquad 0\to (U')^*\to\mathcal O(1)^n\to G_-\to0. \tag{5} $$
In either presentation $0\to D\to P\to G\to0$, the resolution of $\wedge^j G$ has terms $\operatorname{Sym}^iD\otimes\wedge^{j-i}P$, $0\le i\le j$ (locally split the sequence and use the Koszul complex). For $1\le j\le3$, these are direct sums from a **fixed finite list** depending on $T$, not $n$. After twisting by $-\lceil jn/4\rceil$ their cohomology through degree three vanishes for large $n$ by Serre duality. Thus the twisted exterior power has no sections. A destabilizing subsheaf of rank $j$ would give such a section by taking its determinant off codimension two and extending, since $\operatorname{Pic}X_0=\mathbf Z h$. This proves stability. The argument also works with any number of summands from a fixed finite list in $U$ provided the presentations exist. From (5), $H^1(G_+)=H^2(G_+)=0$ centrally, and the same holds for $G_-$ by (2) dualized and Serre duality. The first presentation and the stated vanishings of $T_0$ give $H^i(G_+(5-i))=0$ for $1\le i\le4$.

For either $G$, the general triple has no second drop (codimension six), and a smooth first drop of codimension two by fiberwise matrix evaluation and generic smoothness. Locally the last column after elimination consists of two transverse entries, so the same equations over the jet are relatively smooth. The maximal-minor sequence is
$$ 0\to\mathcal O^3\to G\to I_W(n)\to0. \tag{6} $$
This proves (4); the Chow formulas follow from $c_2(G)$ or the leading character. The degrees $3n(n\pm1)$ are positive for large $n$, so both surfaces are nonempty. From (5) the groups $H^1,H^2$ of $G(-n)$ vanish for large $n$ by negative twisting of the same fixed lists. Hence $H^1,H^2$ of $I_W$ vanish by (6), proving connectedness and the assertion on $H^1(\mathcal O_W)$. For comparison with other constructions, [Mistretta, §3](https://arxiv.org/html/math/0310185v2#S3) treats generation by stable bundles, and [Fantechi–Miró-Roig](https://arxiv.org/html/2306.04317v1#S1) treat moduli of generalized syzygy bundles. Neither a simple input bundle nor a smooth moduli space is used here.

## VM3 · A reversible operation on deformations

For any of the central data above, on **any** Artin deformation of the polarized sextic, the existence of a lift of any one of
$$ U,\quad G_+,\quad G_-,\quad f,\quad W_+,\quad W_- \tag{7} $$
is equivalent to that of all the others. Here maps have fixed target and surfaces lift as embedded schemes, without any requirement that a proposed surface lift come with a determinantal presentation.

For the first sequence (5) twisted by one, lift the original sections using $H^1(U(1))=0$. Conversely lift the extension with quotient $G_+(1)$ since $\operatorname{Ext}^2(G_+(1),\mathcal O)=0$ by (5), duality and $H^2(U(1))=0$. Likewise (6) lifts in both directions by $H^1(G)=0$ and $\operatorname{Ext}^2(I_W(n),\mathcal O)=0$; the latter follows from (6), $H^1(\mathcal O)=0$ and $H^2(G^*)=0$. More explicitly for a lifted flat quotient $P'$ and a small extension with ideal $J$, apply $\operatorname{Hom}(P',-)$ to reduction of the free subobject. Derived adjunction and flatness identify the obstruction to lifting the previous extension class with a class in $\operatorname{Ext}^2(P_0,\mathcal O)\otimes J$ per copy. The new middle term is flat, hence locally free since its reduction is. Iterate. For (2) lift the eight generating sections on either side using $H^1=0$; conversely a map supplies both bundles. This proves (7), with no claim of uniqueness.

There is also an equality of dimensions, with $N_W=N_{W/X_0}$:
$$ h^1(N_{W_+})=h^1(N_{W_-})=\operatorname{ext}^2(G_+,G_+)=\operatorname{ext}^2(G_-,G_-)=\operatorname{ext}^2(U,U). \tag{8} $$
In fact for a two-term complex $[\mathcal O^k\to P]$ in degrees $-1,0$, $H^1(P)=H^2(P)=0$ suffices to identify its second self-Ext with $H^2(\operatorname{End}P)$. In the endomorphism hypercohomology spectral sequence the off-diagonal terms of total degree two are copies of $H^3(P^*)$ and $H^1(P)$, and the adjacent first differentials use $H^2(P^*)$, $H^2(P)$, all zero. There is no higher differential into or out of the middle column. Apply this to (5) twisted by one on the plus side, (6), and the **dual** of (2) shifted or dualized as necessary: the complex $[\mathcal O^8\to G_-]$ represents $G_+^*[1]$. For an lci surface use [Bae–Kool–Park (BKP), Prop. 4.24](https://arxiv.org/html/2208.09474v2#S4.Thmtheorem24); trace in degree two is zero. In particular the right side is independent of $n$ for fixed $T$, because $H^2(T)=H^2(T^*)=0$. Positivity and rank reduction have not killed a single one of these obstruction-space dimensions.

## VM4 · Same component, same virtual class, maximal first-order failure

Fix the germ of VM1 and any $r\ge1$. For all sufficiently large $n$ the data (2), (4) on the center can be placed in an algebraic family over an open neighborhood of $0\in\mathbf A^1_s$ with these properties:

1. All members are embeddings, with stable bundles and smooth connected surfaces as above, the **same integral central classes** (3)–(4) and hence the same Hilbert polynomials. Every $s\ne0$ member lifts over the whole $r$-jet.
2. At $s=0$ none of the map, either bundle, or either surface lifts even along **one** nonzero tangent of the ten-dimensional slice. Thus the image of the first-order deformation map in the full sextic deformation space drops from $K$ to zero, not just to a hyperplane. Nevertheless this very member lifts on the entire order $2r+1$ neighborhood of the fixed finite flat base change $x_i'=u_i^2$ for $1\le i\le10$.
3. The jump of (8) at $s=0$ can tend to infinity with $n$ at this fixed $r,a$. This is a jump of obstruction **spaces**, not an assertion of infinitely many independent equations.

**Choice of an obstructed bundle.** There is a fixed bundle $B$ on $X_0$ which does not lift on any nonzero tangent in $V$. Indeed by IR8 take finitely many bundles whose degree-two characters after primitive projection span the primitive Hodge space over $\mathbf Q$ (resolve structure sheaves and use additivity), and take their direct sum. A first-order lift of a split sum forces a lift of each block by the diagonal transition cocycle equations modulo the square of the parameter. For each block first-order necessity is $\lambda_b(vV)=0$ for its primitive character $b$, by [PS1](iv-period-square.md) and the Atiyah obstruction identity [Buchweitz–Flenner, Cor. 4.3](https://utoronto.scholaris.ca/server/api/core/bitstreams/889de97e-dd5d-41c8-9ee7-faab841f2326/content); see also [BKP, §4.3](https://arxiv.org/html/2208.09474v2#S4.SS3). The central Hodge space complexifies onto all of $W^*$ by IR8, so $vV=0$. Then $vR_{18}=0$ since degree eighteen is generated by products of degree six, and socle duality gives $v=0$. In particular $e_B=\operatorname{ext}^2(B,B)>0$. For the refined choice of marking in VM6 even a single prescribed bundle with nonzero primitive character suffices on $K$.

**Simultaneous ramification.** This step does not use $Z$ or a lift of $a$. Over $\mathbf C[[u_1,\ldots,u_i]]$ pull back the family by squaring these coordinates and setting later ones to zero; call it $Y_i$. Starting at $D_0=B$ on $Y_0=X_0$, construct actual bundles $D_i$ on $Y_i$. On the divisor $Y_{i-1}=(u_i=0)$ choose $C=D_{i-1}(l_i)$ with $l_i$ sufficiently large, and an evaluation $\mathcal O^{b_i}\twoheadrightarrow C$ lifting a full basis of central sections. This exists by relative Serre vanishing (also twist the kernel of restriction to the central fiber) and properness over the local base. With $A$ its kernel and $j$ the divisor inclusion set
$$ D_i=\ker(\mathcal O_{Y_i}^{b_i}\to j_*C). $$
It is locally free by the local normal form with the quotient coordinates multiplied by the nonzerodivisor $u_i$. More importantly,
$$ D_i|_{Y_{i-1}}\simeq A\oplus C. $$
Indeed modulo $u_i^2$ the ambient family is the product in the last parameter, exactly because of the square. A section of the kernel has constant term in $A$ and arbitrary linear coefficient, and modulo $u_iD_i$ the latter coefficient is taken modulo $A$. This gives the global splitting using the fixed free frame. Thus the center of $D_{10}$ contains a twist of $B$ as a summand, whereas its **whole** central class is $b_{10}\mathcal O$. This is a bundle on the actual base change over a complete local ring, not just a class on its separate jets. The base change is finite free of rank $2^{10}$ by the square-free monomial basis.

**Specializing inside the fixed virtual class.** Write $b'=b_{10}$, and let $A_*,C_*$ be the central terms at the last step. On $X_0$ take the family $D(s)$ of extensions of $C_*$ by $A_*$ obtained by multiplying the evaluation extension class by $s$. Equivalently scale the off-diagonal block in adapted transition matrices. At $s\ne0$ its middle bundle is $\mathcal O^{b'}$, and at zero it is $D_{10}|_{X_0}$. The same generation and vanishing properties used for $T$ in VM2 hold for the split bundle by the choice of the last twist.

Replace $p$ disjoint groups of $b'$ padding summands in $U'$ by $D(s)^{\oplus p}$, retaining the eight separate trivial rows. One can take $p=\lfloor(n-4-b)/b'\rfloor$. All arguments with negative twists in VM2 use only a fixed finite list of bundles, independently of $p$. Choose the successful matrices at zero and extend their entries over a neighborhood using $H^1(U'(1))=0$ and cohomology and base change; shrink for the open rank, immersion and transversality conditions. The triples can be fixed in the eight-dimensional spaces. Relations (3)–(4) on the center persist by additivity in the extension. For $s\ne0$ the core plus padding lifts over $X_r$, hence (7) applies. At zero (7) and the split summand $B$ prohibit every nonzero tangent in $K$. Outside $K$ the derivative of the class itself already prohibits lifting, since both primitive parts are nonzero multiples of $a$. Conversely over the squared base through order $2r+1$, the core pulls back from $X_r$ since $\mathfrak m_x^{r+1}$ maps to $(u)^{2r+2}$ or deeper, and each special padding block lifts by $D_{10}$. Again apply (7). Finally the special right side of (8) is at least $p^2 e_B$ from the identical twisted summands, whereas the nonspecial value is fixed. This proves all three assertions.

In particular, replacing a changing presentation by a limit of stable presentations in the same component need not preserve even first-order solvability. The ramified assertion does not contradict [D-4a](../lemmas/transport.md): the window grows, and no comparison of $r$ with the escape order **of that window** has been established. With the marked core omitted the same padding argument gives the all-orders ramified versus first-order unramified distinction for an ambient class; it would be incorrect to assert that all-orders conclusion here for the nonambient class.

## VM5 · Numerical barriers, including one not requiring an anchor

**Cost of this ray.** For (3) the central total Chern classes in cohomology are
$$ c(G_+)=(1-h)^{-n}\exp(Ma),\qquad c(G_-)=(1+h)^n\exp(-Ma). $$
Both fourth numbers are positive for large $n$; fewer than eight generators on either side are impossible because the dual evaluation kernel would have nonzero fourth class and rank below four. More precisely, for any generated rank-four bundle $G$ on a smooth projective fourfold, $\int(c_1c_3-c_4)(G)\ge0$. Two general sections drop rank on a smooth curve or the empty scheme, with no rank-zero point. The kernel-line curve on $X\times\mathbf P^1$ is the zero of the universal combination in $G\boxtimes\mathcal O(1)$, so its projection has class $c_3(G)$ and the degree of the dual kernel line is $\int c_4(G)$. The image line of the two sections there has this same degree, and its quotient in $G$ is generated. Apply this to $G_-$ to obtain the explicit necessary inequality
$$ M^2m\ \le\ 12\left(n\binom n3-\binom n4\right)=\tfrac32 n(n-1)(n-2)(n+1). \tag{9} $$
This is a lower bound, not an upper estimate for the threshold.

**Low-rank exclusion.** Now let $X$ be *any* smooth sextic fourfold with an indivisible primitive integral Hodge class $a$ of square $m$ whose full Hodge derivative has rank 416. No algebraic value on any fiber is required. If $m\ge12000$, **no simple or slope-semistable vector bundle of rank two or three**, of any determinant and any other Chern data, with $0\ne c_2(E)_{\rm prim}\in\mathbf Q a$ can have injective degree-two semiregularity. This also excludes the semiregularity of smooth surfaces obtained by the high-twist maximal-minor construction from such bundles, regardless of the twist once the vanishings in VM3 hold.

Indeed write $q=\operatorname{rk}E$, $\beta=c_2(E)_{\rm prim}$, $\Delta=2q c_2-(q-1)c_1^2=d h^2+2q\beta$. Since $6\beta$ is integral, $\int\beta^2\ge m/36$. Center the Chern roots by subtracting their average. For $q=2,3$ the fourth power sum equals half the square of the second power sum by Newton's identities, and the latter power sum is $-\Delta/q$. Expanding the differences of roots gives $\operatorname{ch}_2(\operatorname{End}E)=-\Delta$, $\operatorname{ch}_4(\operatorname{End}E)=(q+6)\Delta^2/(24q^2)$. Here $c_2(X)=15h^2$ by the hypersurface sequence, $\chi(\mathcal O_X)=2$. Riemann–Roch and completing the square in $d$ give
$$
\chi(E,E)=2q^2-\tfrac{15}2 d+\frac{q+6}{24q^2}\left(6d^2+4q^2\int\beta^2\right)
\ \ge\ 2q^2+\frac{q+6}6\int\beta^2-\frac{225q^2}{4(q+6)}.
$$
In either stated case $\operatorname{hom}(E,E)\le q^2$: for slope semistability filter by stable factors of equal slope; Hom between two such torsion-free factors has dimension at most one, by extending to their stable reflexive hulls (stability persists by intersection off codimension two, and a nonzero equal-slope map of stable hulls is an isomorphism). Apply the two Hom filtrations. Thus by Serre duality $\operatorname{ext}^2(E,E)\ge\chi(E,E)-2q^2$, at least $m/27-225/8$ or $m/24-225/4$, respectively, both strictly greater than 416.

To check the cutoff **416**, the first-order obstruction $o:H^1(T_X)\to\operatorname{Ext}^2(E,E)$ is contraction with the Atiyah class; its transpose for the Serre pairing is semiregularity $\sigma$, and $\sigma o$ is the Hodge derivative of $\operatorname{ch}_2(E)$ up to the volume identification. See [BKP, Prop. 4.9 and its proof](https://arxiv.org/html/2208.09474v2#S4.Thmtheorem9). Although stated there for $\operatorname{ch}_1=0$, the same proof works here: the trace of $o$ lands in $H^2(\mathcal O_X)=0$, and the ambient degree-four part has zero derivative. If $\sigma$ is injective, its transpose is surjective, forcing $\operatorname{ext}^2(E,E)=416$. Conversely that dimension would force injectivity, giving an actual sufficient test via [FT1](../lemmas/flex-transfer.md). The high-twist surface assertion follows by the calculation for (6) in VM3 and BKP Prop. 4.24 applied to the ideal. This does **not** exclude non-semiregular lifts or unstable nonsimple bundles. In rank four the centered fourth elementary symmetric polynomial enters the fourth character, so the rank-three argument cannot simply be continued.

## VM6 · Optional stronger tangent choice, with exact source

Given **any finite list** of nonzero primitive central Hodge characters $b$, the good integral marking in VM1 can be chosen so that for **each** one separately
$$ K\longrightarrow V^*,\qquad v\longmapsto\lambda_b(v\cdot -) \quad\text{is injective}. \tag{10} $$
Thus not even one nonzero tangent preserves any listed character to first order. This assertion is stronger than choosing a tangent avoiding finitely many proper kernels. It is not a claim for a countably infinite list. In particular if $0\to P\to E\to Q\to0$ is an extension of central bundles with primitive $\operatorname{ch}_2(P)$ on this list, lifting $E$ on the full first jet requires $\operatorname{ext}^1(P,Q)\ge10$. Indeed naturality of the Atiyah class gives $i_*o_P(v)=i^*o_E(v)=0$ for $v\in K$ and inclusion $i:P\to E$. Hence the ten-dimensional $o_P(K)$, of that dimension by (10) and first-order necessity, must come from the boundary of $\operatorname{Ext}^1(P,Q)$ in the Hom sequence. The inequality is not sufficient.

**Proof of (10).** First fix an arbitrary nonzero covector $b$ on $W$. We need a stacked matrix of rank 218 on $V^+$: the 208 rows $c(-u)$ for $u\in V^-$, followed by the rows $b(-v)$ for $v\in V$ (here the dash is the argument slot). Require also that the first block have rank 208. The set of $b$ for which some $c$ works is open, as a union over $c$, stable under diagonal scaling of the six coordinates. Every nonzero $b$ degenerates projectively under that torus to a single monomial coordinate functional, by choosing weights separating its support. It therefore suffices that every such functional be in the open. For a monomial $x^a$ its rows span exactly the coordinate rows indexed by even degree-six divisors. Permutations within each block and exchange of the two blocks reduce to 62 boxes. The following exact JavaScript calculation gives rank 208 and stacked rank 218 on all 62 using seed 2. The bits choose integral coefficients; the elimination modulo two witnesses nonzero integer minors, **not** a Hodge assertion in characteristic two. Seed 1 alone did not certify two boxes. For a finite list intersect the resulting nonempty opens of $c$ with the IR1 and IR9 opens. Rational central Hodge directions are Zariski dense by IR8, so take integral generators there. The argument with the kernel bundle in IR9 still works on this smaller dense open.

Source of the finite calculations (plain modern JavaScript; use `console.log` for `print`). The initial divisor count is included for reproducibility, not as a substitute for the stacked ranks.

```js
function divCounts() {
  const mono=(n,d,b=[],L=[])=>{if(b.length===n){if(d===0)L.push(b);return L;}for(let i=0;i<=Math.min(4,d);i++)mono(n,d-i,[...b,i],L);return L;};
  const E=mono(6,6).filter(x=>(x[0]+x[1]+x[2])%2===0);
  const boxes=mono(3,0);
  for(let d=1;d<=12;d++)boxes.push(...mono(3,d));
  const B=boxes.filter(x=>x[0]<=x[1]&&x[1]<=x[2]);
  const rows=[];
  for(const a of B)for(const b of B){let t=[...a,...b];if(a.join('')>b.join('')||t.reduce((x,y)=>x+y)!==12)continue;const r=E.filter(x=>x.every((v,i)=>v<=t[i])).length;rows.push([t.join(''),r]);}return rows.sort((a,b)=>a[1]-b[1]);
}
function boxCheck(seed) {
  const mon = (d,a = [],out = []) => {
    if (a.length === 6) { if (d === 0) out.push(a); return out; }
    for (let i=0; i<=Math.min(4,d); ++i) mon(d-i,[...a,i],out);
    return out;
  };
  const odd = a => (a[0]+a[1]+a[2])&1;
  const code = a => a.reduce((u,i)=>9*u+i,0);
  const E = mon(6).filter(a=>!odd(a)), O = mon(6).filter(odd);
  const W = mon(12), c = new Set(); let x = seed;
  for (const a of W.filter(odd)) {
    x ^= x<<13; x ^= x>>>17; x ^= x<<5;
    if (x>>>31) c.add(code(a));
  }
  const bit = E.map((_,i)=>1n<<BigInt(i));
  const add = (B,r) => {
    while (r) {
      const p = r&-r;
      if (!B.has(p)) { B.set(p,r); return; }
      r ^= B.get(p);
    }
  };
  const B = new Map();
  for (const o of O) {
    let r = 0n;
    E.forEach((e,i)=>{if(c.has(code(e)+code(o))) r |= bit[i];});
    add(B,r);
  }
  const sorted = a => a[0]<=a[1] && a[1]<=a[2];
  const reps = W.filter(a=>sorted(a)&&sorted(a.slice(3))&&code(a.slice(0,3))<=code(a.slice(3)));
  const failures=[];
  for (const a of reps) {
    const C = new Map(B);
    E.forEach((e,i)=>{if(e.every((v,j)=>v<=a[j])) add(C,bit[i]);});
    if(C.size!==218) failures.push(a.join(''));
  }
  return [seed,E.length,O.length,B.size,reps.length,failures];
}
console.log(divCounts()); // minimum: ['004044',11]
console.log(boxCheck(1),boxCheck(2));
// [1,218,208,208,62,['004044','013044']] [2,218,208,208,62,[]]
```

## What remains

For this one germ the mapping target, ranks, generator counts and positive-side regularity have been fixed, and the actual geometry realizes (4) even for a prescribed normalized compatible lift. The **Plücker exponent** is not fixed: the ranks and twists in the presentation of the virtual input can still grow with $r$. A single bound for $n$ on unbounded orders would give bounded surface degrees $3n(n\pm1)$ and hence transport by D-4a. We have neither obtained such a bound nor shown that the minimum diverges. Formula (8) and VM4 explain why stability, numerical data and specialization in a common component cannot by themselves preserve liftability of a chosen representative. Outside the anchored branch the construction supplies no first algebraic value. No assertion of the rational or variational Hodge conjecture in general follows.

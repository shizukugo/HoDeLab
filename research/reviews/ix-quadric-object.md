# IX.107c · The double quadric: an actual rank-three kernel with the right 21-space, and an obstruction to finite-point gluing

Use the first-index-raised Mukai convention of `research/proofs/ix-semireg-seed.md` (IX.68), with $Q((a,x,b),(a',x',b'))=xx'-ab'-ba'$. The proposed inequality is a **target**, not used as a theorem.

**Results.** I get an actual simple gluable perfect sheaf $K$, not just a numerical class, with
\[
 e=21,\qquad \chi(K,K)=28,\qquad
 (\operatorname{ext}^i(K,K))_{i=0}^4=(1,14,54,14,1).
\]
The eigenspace has exactly the requested rational form. Explicit integral product equivalences and a half-divisor adjustment put the whole 21-space in ordinary $H^2$ on both sides, with ample perpendiculars. **The object fails**: it would need $\operatorname{ext}^1=0$, and nine of the missing first-order period directions are genuinely obstructed. The answer is not a transport in rank 21 or 16.

There are three exclusions below. Point corrections to rank-one frames cannot even have the required numerical invariants. More importantly, **all finite-point modifications of the two graph summands**, with a single exterior framing as in §4, fail the test regardless of rank, number of summands, maps and local extension data. The proof handles the four crossings without assuming that the gluing splits or that reverse Ext vanishes. Finally §5 excludes ordinary transport of this particular character by any torsion-free sheaf semistable on general first-factor fibres, even without a displayed resolution by graphs.

## 1. A simple sheaf and its self-Ext groups

Let $S$ be the very general double quadric of the question. Denote the pullback rulings by $F,G$, so $F^2=G^2=0$, $FG=2$, and $\operatorname{NS}(S)=\mathbf ZF+\mathbf ZG$. See IX.51 §2 (`research/proofs/ix-fm-seed.md`) for the model and the Picard assertion. In particular $g$ preserves these classes and $g_*^2=-1$ on $T=\langle F,G\rangle^\perp$. In the convention of graph pushforward, $g_*z=iz$ on the period: pullback on $dx\wedge dy/w$ is $-i$. The two graphs meet transversely at the four corners (local eigenvalues $-1,i$). Put
\[
 L_1=\mathcal O(2F-2G),\quad L_2=\mathcal O(-G),\quad c=2F-3G,\quad c^2=-24.
\]
Let $J=I_Z$ for three reduced points away from the corners, with distinct images under the $G$-pencil. Choose an extension
\[
 0\longrightarrow J\longrightarrow E\xrightarrow{(f_1,f_2)}L_1\oplus L_2\longrightarrow0                       \tag{1}
\]
with both components nonzero. Indeed $h^1(J\otimes L_1^{-1})=9$, since neither $L_1$ nor its dual has sections and $\chi(L_1)=-6$; $h^1(J(G))=1$ since the three points impose two conditions on the pencil and $h^1(G)=0$. The mixed-sign classes used here have no sections by nefness of the rulings.

We have $\operatorname{Hom}(J,L_i)=\operatorname{Hom}(L_i,J)=0$, using $J^\vee=\mathcal O$ and the choice of $Z$, and $\operatorname{Hom}(L_i,L_j)=0$ for $i\ne j$. By (1), $\operatorname{Hom}(E,L_i)=\mathbf C f_i$, $\operatorname{Hom}(L_i,E)=0$, $\operatorname{Hom}(J,E)=\mathbf C$. Each endomorphism of $E$ therefore acts on $J$ and diagonally on the quotient, and the three scalars coincide by the nonzero extension entries; there is no map from the quotient to $J$. Thus $E$ is simple, torsion-free, locally free at the four corners, and
\[
 v(E)=(3,c,-8),\qquad v(E)^2=24,\quad \operatorname{ext}^1(E,E)=26.
\]

On $X\times Y=S\times S$ write $p,q$ for the two projections, $j_1,j_2$ for the two graphs $\Delta,\Gamma_g$, and use the **target** coordinate to put each line bundle on its graph. Define
\[
 N=q^*E,\qquad C_i=j_{i*}L_i,\quad C=C_1\oplus C_2,\qquad
 K=\ker\bigl(N\xrightarrow{f}C\bigr),                         \tag{2}
\]
where $f$ is the pullback of the quotient in (1) followed by restriction of its two entries. In particular it is onto even at the crossings. This is a rank-three torsion-free sheaf, perfect on the smooth product and gluable.

Here are the self-Ext details. Each graph sheaf is simple with no first self-Ext ($H^1(\mathcal O_S)=H^0(T_S)=0$); between graphs Ext is concentrated in degree two of dimension four by the transverse Koszul complexes. Thus $\operatorname{End}(C)=\mathbf C^2$, $\operatorname{Ext}^1(C,C)=0$. Graph adjunction gives
\[
 \operatorname{Ext}^i(N,C_j)=\operatorname{Ext}^i(E,L_j),\qquad
 \operatorname{Ext}^i(C_j,N)=\operatorname{Ext}^{i-2}(L_j,E).
\]
The determinant of the graph normal bundle is trivial, and $Lj_j^*q^*E=E$ in target coordinates, also at singularities of $E$. The latter groups vanish for $i\le2$. The former have first dimensions $10,2$, since $\chi(E,L_1)=-9$, $\chi(E,L_2)=-1$ and the Hom dimensions in the two directions were computed above.

In the long exact sequences of (2), $\operatorname{Hom}(C,C)\to\operatorname{Hom}(N,C)$ is an isomorphism, so $\operatorname{Hom}(K,C)=0$ and $\operatorname{Ext}^1(N,C)\hookrightarrow\operatorname{Ext}^1(K,C)$. Also $\operatorname{Hom}(K,N)=\mathbf C$ and $\operatorname{Ext}^1(K,N)=\operatorname{Ext}^1(N,N)$. This proves simplicity of $K$ and identifies its first self-Ext with the kernel of
\[
 \operatorname{Ext}^1(E,E)\longrightarrow\operatorname{Ext}^1(E,L_1\oplus L_2).
\]
The map is onto: $\operatorname{Ext}^2(E,J)\to\operatorname{Ext}^2(E,E)$ is dual to the isomorphism $\operatorname{Hom}(E,E)\to\operatorname{Hom}(J,E)$. Consequently the dimension is **$26-12=14$**. Finally $\chi(N,N)=-48$, $\chi(C,C)=2\cdot24+2\cdot4=56$, $\chi(N,C)=-10$. Hence $\chi(K,K)=28$, and Serre duality gives the other dimensions stated above.

## 2. The negative extra direction and actual point vectors

Let $p_X,p_Y$ denote the point classes and write $B=1+g_*$ for the mixed tensor with first index raised. Graph GRR gives $v(j_{i*}L_i)=j_{i*}\exp(c_1(L_i))$. The sum of the two top coefficients is $-8$, cancelling the top coefficient of $v(N)$. The $p_X\otimes c$ terms cancel too. Thus
\[
 v(K)=3+c_Y+p_X-10p_Y-B-c_Xp_Y,\qquad
 M(a,x,b)=(-a-3b,\,-Bx-bc,\,10b-cx).                         \tag{3}
\]
On $T$ this is $-B$ and $B^\dagger B=2I$. On $U\oplus\operatorname{NS}_{\mathbf Q}$, $B=2I$ in the middle, and
\[
 (M^\dagger M-2I)(a,x,b)=(-12a-36b+cx,\,2x-(a+b)c,\,-12b+cx).
\]
Consequently
\[
 W=\ker(M^\dagger M-2I)=T\perp\mathbf Q v,\quad
 v=(4,c,-2),\quad v^2=-8,\quad Mv=(2,0,4).
\]
The rational K3 form is $3U\oplus\langle-1\rangle^{16}$, and $U(2)_{\mathbf Q}$ is hyperbolic, so $W\simeq2U\oplus\langle-1\rangle^{16}\oplus\langle-2\rangle$. Its target is its double. The orthogonal complementary block condition follows at once by taking the adjoint.

Let $s(a,x,b)=(-b,x,-a)$ be the spherical twist in $\mathcal O_S$. Apply on the factors of the **object** the equivalences with operators
\[
 P_X=e^{2F}s e^{-F+G},\qquad P_Y=s e^{F-G}.
\]
Use $P_Y^0=e^{G/2}P_Y$ for the subsequent rational divisor adjustment only. Directly,
\[
 P_Xv=(0,-2F+G,0),\qquad P_Y^0Mv=(0,2F-2G,0).
\]
Both operators leave $T$ unchanged. The two inverse images of the point vector are $(-1,-F+G,2)$ and $(-1,F-G,2)$, respectively; they are perpendicular to $W$ and $MW$. The transformed rank is their pairing via $M$, namely 32. The ordinary spaces are exactly the perpendiculars to $2F+G$ and $F+G$, respectively, both ample by finite pullback. Thus the placement, including the period deformations one would want, is genuine. The problem is the object, not the quadratic space or the point vectors.

For this fixed tensor a simple gluable replacement would have to be rigid to meet the proposed test: $28+2\operatorname{ext}^1\le49-21=28$. This is an exact remaining condition **for that test**. The present sheaf has $\operatorname{ext}^2=54$ versus cap rank $25$. In fact it cannot lift over the full ordinary rank-twenty graph even infinitesimally, by §4. The transformations do not turn its two graph labels into a transporting correspondence.

## 3. Why rank-one frames and corner corrections miss the numerical target

Suppose a rank-one exterior frame is the product of ideals of point schemes, after twisting away line bundles. Subtract any pair of line-twisted graph classes and allow **arbitrary** corrections of top degree (e.g. insert or delete identifications at the four points). On the algebraic Mukai space the resulting map is
\[
 (a,x,b)\longmapsto(Aa-b,\,aD-2x,\,-ta-Dx+Cb),
\]
where $A,C$ are one plus the two lengths, $D$ is the sum of the two graph twists, $t$ is unrestricted. Its Euler square including $T$ is $48+2s_0$, $s_0=AC+t$. If there is an extra **negative** direction in the two-eigenspace, this Euler square is at least 46.

Indeed if $D^2>0$, its negative orthogonal line in $\operatorname{NS}$ contributes 4 and is disjoint from the two-eigenspace. On $U+\mathbf QD$ of signature $(2,1)$ a negative two-eigenline contributes 2; the remaining map between positive definite complements has nonnegative squared-adjoint trace. Add 40 on $T$. For $q_0=D^2/2\le0$, complete the square in $Q(Mz)-2Q(z)$, eliminating $x=((2-A)a+b)D/2$. The negative of the determinant of the residual binary matrix is
\[
 2q_0^2+4(s_0-2AC+A+C-2)q_0+(s_0-2)^2-4ACt.
\]
If $s_0\le0$, the middle coefficient is negative as $A,C\ge1$, and the constant is at least $4-4s_0>0$ by $(AC-t)^2\ge0$. There is then no algebraic two-eigenvector at all. This covers the bare union as well as independent rank-one point framings. The asymmetric rank-three frame in §1 escapes this particular argument.

## 4. Finite gluing does not remove the two graph obstructions

Here is a first-order obstruction independent of the self-Ext calculation in §1. Write $o_D(\beta):D\to D[2]$ for evaluation of an ordinary surface-pair direction, i.e. the contracted Atiyah class. We use its naturality and the first-order obstruction identity [Huybrechts–Thomas, Corollary 3.4](https://arxiv.org/html/0805.3527v2#S3.Thmthm4). All Picard-preserving directions can be taken in algebraic polarized charts, so the first-order spaces embed in smooth ambient spaces as there.

Let $G_0=G_1\oplus G_2$ be the two line-twisted graph sheaves. Suppose that
\[
 K_0\longrightarrow N_0\xrightarrow{f}C_0\longrightarrow K_0[1],\qquad
 C_0\xrightarrow{j}G_0\longrightarrow Q_0\longrightarrow C_0[1]        \tag{4}
\]
are triangles, where $Q_0$ has finite cohomological support. For example $C_0$ can be the kernel of the differences of the graph values at any subset of the crossings. More generally any pure sheaf generically of rank one on each of the two reduced graphs and with no other support admits such a $j$: restrict to the components, discard torsion and take the double duals. The map is an isomorphism away from finitely many points since the graphs meet only at points and each component is smooth; purity kills any kernel there. Assume $N_0$ is a direct sum of shifts of exterior products of torsion-free sheaves. One can also take any $N_0$ with zero transcendental mixed block that admits lifts locally trivial at the support of $Q_0$ for each Picard-preserving first-order pair deformation.

**Claim.** If $o_{K_0}(\alpha)=0$ then
\[
 o_{G_i}(\beta)[2]o_{G_i}(\alpha)=0\qquad (i=1,2)                     \tag{5}
\]
for every Picard-preserving pair direction $\beta$. In particular the corner sheaves cannot supply the missing reverse pairings. No stability hypothesis is used.

First note why the required lifts of $N_0$ exist. For a torsion-free sheaf $A$ on a K3, the bundle $V=A^{**}$ lifts along every Picard-preserving first-order direction. Test the obstruction by Serre duality against each endomorphism of $V$. Split into generalized eigensheaves; the scalar trace is contraction of the first class and is zero. For a nilpotent endomorphism, factor through its image and use cyclicity of trace and naturality of $o$ to replace the trace by that for the restricted endomorphism of the image. Iteration gives zero. This works for the intermediate coherent images since they are perfect on a smooth surface. The lift of $V$ is locally free. Trivialize it and the ambient first-order deformation locally at the finite support of $V/A$ and the finitely many chosen points. Use the constant local quotient to $V/A$ and take the kernel. This lifts $A$ and is locally trivial there. These local choices at distinct points are compatible since the quotient is supported at the individual points. Use products of the same chosen ambient trivializations for the two factors. Direct sums and shifts preserve the property.

By naturality in the first triangle of (4), $o_{C_0}(\alpha)=f[2]h$ for some $h:C_0\to N_0[2]$ (compose with $C_0[2]\to K_0[3]$ and use exactness). Form the homotopy pushout
\[
 D=\operatorname{Cone}\bigl(C_0\xrightarrow{(h,-j)}N_0[2]\oplus G_0\bigr).
\]
It sits in a triangle $N_0[2]\to D\to Q_0\xrightarrow{d}N_0[3]$. For each $\beta$ as above, $D$ lifts: lift $N_0$ as just explained, and lift $Q_0$ and $d$ by the constant local extensions. To spell out the latter argument, a perfect complex with cohomology supported on finitely many points is the direct sum of the extensions by zero of its restrictions to neighbourhoods of those points with the other points removed. This follows by derived restriction and pushforward: the adjunction map is an isomorphism on each such neighbourhood and off the closed support. The same restriction computes all maps from the complex by the local-to-global Ext sequence (the sheaf Exts have finite support). On each trivialized first-order neighbourhood pull back the given complex and map; extension by zero still has coherent cohomology and is perfect, as is checked locally there and off the support. Taking the shifted cone of the lifted $d$ gives the lift of $D$. In particular $o_D(\beta)=0$, even if $h$ did **not** extend from $C_0$ to $G_0$.

The map $(j[2]f[2],o_{G_0}(\alpha))$ from $N_0[2]\oplus G_0$ to $G_0[2]$ kills $(h,-j)$ by naturality. Hence $o_{G_0}(\alpha)$ factors through $D$. Applying $o_{G_0}(\beta)[2]$ kills this factorization by naturality again. Project to each summand to obtain (5).

Here is the size of the obstruction. Set $V=T_{\mathbf C}\cap H^{1,1}$ and $J_g=g_*|_T$. Use the same period $z$ on both sides. The eighteen-dimensional space
\[
 \alpha=\left(x,\frac{1+J_g}{1+i}x\right),\qquad x\in V,                \tag{6}
\]
is in the radical of the Hochschild evaluation Gram form of $K_0$: it satisfies both the period and adjoint equations since $(1+J_g)^\dagger(1+J_g)=2I$. Here the numerical assertion uses that the exterior terms contribute only algebraic Mukai blocks, as does the point correction. For the trace/Gram identity and its rank $46-e$ see IX.15 §2 and IX.68 §1 (`research/proofs/ix-seed-trial.md`, `research/proofs/ix-semireg-seed.md`).

If $o_{K_0}(\alpha)=0$, take traces in (5) just for the diagonal label, pairing against $\beta=(x',0)$ for all $x'\in V$. The double contraction of its mixed character is, up to common nonzero normalization, $(x',x-y)$ for $\alpha=(x,y)$: the diagonal tensor on $T$ is the identity and the graph line twist does not change it. Equivalently apply $z\mapsto x$, $u\mapsto-(u,x)\bar z$ on $(1,1)$ to the two period terms and the $(1,1)$ tensor. Thus $x=y$ since $V$ is nondegenerate. In (6) this requires $J_gx=ix$, a space of dimension nine. The evaluation image of the Gram radical therefore contains a totally isotropic space of dimension at least nine, orthogonal to a nondegenerate $(46-e)$-space. The CY4 Serre form on the entire second self-Ext is nondegenerate. Consequently for simple gluable $K_0$,
\[
 \operatorname{ext}^2(K_0,K_0)\ge 46-e+18,\qquad
 \chi(K_0,K_0)+2\operatorname{ext}^1(K_0,K_0)\ge66-e>49-e.              \tag{7}
\]
This also excludes passing the test after product equivalences or divisor adjustments. If the centre is varied with $g_*^2=-1$ on its actual $T$ of rank $t$, the same proof replaces 18 in (7) by $t-2$: the two eigenspaces on $T^{1,1}$ each have dimension $(t-2)/2$. It still excludes the test for $t\ge4$. The argument does not treat a curve of interaction between the labels or general multistep complexes not of (4).

## 5. A restriction on any semistable-fibre replacement for (3)

This is a separate geometric obstruction. Suppose (3) is kept Hodge on the ordinary period graph preserving both ordered ruling pairs (no adjustment is needed on this smaller graph). On very general nearby pairs $X,Y$ the marked planes $\langle F,G\rangle$ are the full rational Picard spaces, and the mixed block of $-\operatorname{ch}_2$ is the multiplier-two map on $T$ and twice the identity on the rulings. **No torsion-free sheaf of this character on such a pair can be slope-semistable on the general $X\times\{y\}$**, for any polarization there.

We explain the genericity used here. Near the seed the two pencils persist on the ruling-preserving charts by $H^1(F)=H^1(G)=0$ and generation; their product is finite of degree two since the sum remains ample, and gives smooth $(4,4)$ double covers. The full smooth branch family has period dimension 18 (24 projective parameters minus six base automorphisms, the two complete ordered pencils determining the cover up to these changes, and local Torelli). The period graph is open over either factor. Thus we may take both branch equations with invertible $5\times5$ coefficient matrices, an open dense condition in the full, **not** the odd, branch family. The very general $T$ has Hodge endomorphism ring $\mathbf Q$ by the spanning period quadric and countably many rational endomorphisms. There is no Hodge isometry between the two $T$'s: composing its inverse with the given similarity would give a rational scalar of square two.

Suppose $H$ is such a sheaf. Its general first-factor fibre $H_y$ has $(r,c_1,c_2)=(3,0,2)$ and $\chi(H_y)=4$. A nonzero section of a semistable torsion-free sheaf with $c_1=0$ gives a saturated trivial line: the double dual of the saturation is effective of nonpositive degree, hence trivial. In rank one a section likewise forces triviality. The quotient is again slope-semistable of first class zero. In particular the number of independent sections is at most the rank, also for the dual (which is semistable by the quotient slope criterion). Thus $H_y$ has a section by duality. Iterating and using $H^1(\mathcal O_X)=0$ shows that the evaluation of **all** sections is a trivial subbundle in the sense of a saturated trivial subsheaf, with torsion-free quotient $R_y$ of rank one or two, $c_1=0,c_2=2$, $h^0=0$. In rank one $R_y^{**}=\mathcal O_X$. In rank two $\chi(R_y)=2$ implies $h^0(R_y^\vee)\ge2$ and the same argument trivializes its dual. Hence $R_y$ embeds in a trivial bundle with quotient of length two.

Globally saturate the image of $q^*q_*H\to H$ and call it $A$, with quotient $R$. The preceding descriptions hold generically by base change and saturation at the generic fibre. For each $D=A,R$ the dual evaluation map
\[
 D\hookrightarrow q^*((q_*D^\vee)^\vee)
\]
is injective by torsion-freeness and the generic-fibre description; the target is a pullback of a bundle since $Y$ is a smooth surface. Denote the cokernels by $Q_D$. Their total horizontal two-cycle $Z$ (components dominating $Y$, with generic lengths) is effective of degree two over $Y$. On a dense open of $Y$ the cokernels have finite support over the base and $\operatorname{ch}_2$ there equals this cycle. Thus the $T$-block of $Z$ is that of $-\operatorname{ch}_2(H)$: the mixed difference restricts to zero on this open, and the kernel of restriction on $H^2(Y)$ is spanned by divisors. In particular the block is nonzero.

Vertical corrections cannot lower the two equal-ruling intersection numbers. For clarity, restrict each $Q_D$ to the product of general smooth fibres $U\times V$ of the two $F$-pencils, or of the two $G$-pencils. These successive general base-point-free cuts compute the restriction without higher Tor. The horizontal contributions are isolated points of total length equal to the intersection of the horizontal cycle with the cuts (work on the finite-flat open; the bad part of the horizontal surfaces has dimension at most one and is avoided by the two general cuts). All further support is on finitely many fibres $U\times\{v\}$. Filter there by powers of a parameter at $v$. Each graded quotient is a quotient of a trivial bundle on $U$, by multiplying the pulled-back bundle generators by the corresponding power of the parameter. Its degree including torsion is nonnegative. This degree is its integrated second character on $U\times V$ by GRR, since the normal line is trivial. Consequently
\[
 0\le Z\cdot(F_X\times F_Y)\le (2F_Y,F_Y)=0,
 \qquad 0\le Z\cdot(G_X\times G_Y)\le (2G_Y,G_Y)=0.                 \tag{8}
\]

Here is why such a two-cycle would force an isomorphism. Take a component $Z_1$ acting nontrivially on $T$; it must dominate both surfaces. Its degree over $Y$ is one or two. By (8) its images in the two products of like ruling bases are curves, with normalizations $C_F,C_G$, each mapping onto both corresponding lines. Write $a_i:C_i\to\mathbf P^1_{i,X}$ and $b_i:C_i\to\mathbf P^1_{i,Y}$ for these maps. The component dominates $C_F\times C_G$ since it dominates the base quadric of $Y$. The degrees of $b_i$ are at most two: the generic ruling fibre of $Y$ is geometrically integral, so adjoining $\mathbf C(C_i)$ to $\mathbf C(Y)$ has degree $\deg b_i$.

Both $b_i$ cannot have degree two. Over the rational field of the base quadric of $Y$, the two ruling extensions would adjoin square roots of nonsquares $u(t),v(s)$ in the separate variables. They remain distinct quadratic extensions after adjoining the square root of the branch equation of $Y$: the square class of $u/v$ is neither trivial (use a vertical valuation of odd order) nor that of the branch equation (use the irreducible branch divisor). This contradicts degree at most two over $Y$.

If just one $b_i$ has degree two, say $b_F$, put $P=C_F\times C_G$. Then $\mathbf C(Z_1)$ is quadratic over $\mathbf C(P)$, generated by the square root of the pulled-back $Y$ branch equation. The pulled-back $X$ branch equation is also a nonsquare: the branch curve dominates both bases and the product map $a_F\times a_G$ is unramified at the generic points over that curve. So the two equations represent the same square class on $P$. Their pulled-back branch divisors are equal, since each is generically reduced and all other valuations of the equations are even, using rational trivializations of the square-root lines. Comparing bidegrees gives $\deg a_i=\deg b_i$ for each $i$. In particular $a_G,b_G$ are isomorphisms. The two points in a general $b_F$-fibre must give the same branch divisor on the $G_X$-line via $a_F$. But the map from the $F_X$-line to binary quartics up to scale is injective by the invertible coefficient matrix (a linear transform of the fourth Veronese). Hence these two points also have the same $a_F$ value, contrary to $C_F$ normalizing its image in the product of the two lines. Interchange the rulings for the other case.

Finally if both $b_i$ have degree one, the base map from the quadric of $Y$ to that of $X$ is single-valued. If the two square roots over this base generate a biquadratic extension, the component is invariant under the deck involution on $X$ alone: over general $Y$ it contains both lifts to $X$. Its $T$ action would vanish. Otherwise the two pulled-back branch divisors coincide as above, so both base maps have degree one and the correspondence is the graph of an isomorphism up to the deck choice. This contradicts the absence of a Hodge isometry and proves the exclusion.

In (2) the general first-factor fibre is a subsheaf of $\mathcal O_X^3$ of the same slope with length-two quotient, so it is semistable. In an ordinary flat deformation this condition on general fibres is open: apply the relative Quot argument of [Huybrechts–Lehn, Proposition 2.3.1](https://ncatlab.org/nlab/files/HuybrechtsLehn.pdf#page=57) on the open of flatness over the second surfaces, using only the slope coefficient in the destabilizing-quotient test (compare [Pavel–Toma, §4.2](https://arxiv.org/html/2407.13485v1#S4.SS2)). Torsion-freeness on the products is open by purity as well. A perfect family through a sheaf is locally a flat family of sheaves after shrinking, by the fibrewise flatness criterion. Thus on this smaller ordinary graph one cannot remove the failure by smoothing within the semistable-fibre locus. This last argument is about ordinary families with (3), not a prohibition of all twisted families or all complexes.

**Remaining requirement.** The explicit tensor (3) needs a different simple gluable realization with $\operatorname{Ext}^1=0$ to use the proposed criterion. In particular a single exterior frame with even arbitrary finite-point gluing of the two graph labels is not such a realization. A different tensor, or a genuinely different construction mixing the labels away from finite sets, is not excluded. No algebraic cycle at a new period has been inferred from the class at the centre.

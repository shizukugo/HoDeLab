# Joined Kummer bundles: the stable chamber and the exact local wall

I checked §§4–5 of `ix-joined-geo-ref.md` and §§4–5 of `ix-joined-tangent-ref.md` against `ix-kummer-joined.md`. I use the smooth Kummer input of [IX.50, §§1–3](../proofs/ix-kummer-seed.md) and the sign and one-sided convention of [IX.52, §§1–3](../proofs/ix-seed-transport.md). All bundle constructions on the initial surfaces are algebraic over the complex numbers. The **deformation** statement is for holomorphic principal $\mathrm{PGL}_r$-bundles over the unpolarized marked K3 pair, not just vector bundles or extensions with a distinguished filtration. The nearby analytic K3s need not be projective.

**Results.** The chamber construction works, including at the least possible positive scale $2$ for completions of this $M$. Its stability is genuine slope stability at nonmatching product classes, not stability at the wall. The closed-set argument works, including zero weights and repeated vertices in the obstruction (not in the sufficient stability test). The original joined bundle really has the all-orders no-exit property. **The stable-chamber bundles have precisely the same restriction, for every multiplicity in the construction.** For these latter bundles one must test the *other* surface at the moving block, and check all possible degree-one links, not just the two chosen moving arrows.

More precisely, let $E$ be either the original joined extension or one of the chamber extensions below, $\Phi$ the aligned completion, and set
$$
 \mathcal W=\{[z_X]\perp K_X,\quad [z_Y]=[\Phi z_X]\}.
$$
The following hold as germs at the specified pair and projective bundle.

* The image on surface tangent spaces is exactly $T\mathcal W$, of complex dimension $12$ in dimension $40$; on the similarity graph the lost dimension is $8$.
* Every deformation over a local complex Artin algebra with residue field $\mathbf C$ factors on the surface base through $\mathcal W$. So does every analytic deformation, even over a nonreduced analytic germ. There is no ramified exit of any order.
* In fact the surface projection admits a **local holomorphic lift of the entire smooth germ $\mathcal W$** through the specified projective bundle. Hence every germ into the wall lifts by pullback, including Artin germs. This last assertion uses a finite-dimensional analytic approximation argument in §9, not an identification of a smooth family of fibrewise solutions with a holomorphic family.

These are assertions about the surface projection. They do not identify the two total bundle deformation spaces, assert smoothness of either one, or preserve polarizations or a prescribed vector-bundle lift. I give a fixed holomorphic system of equations in §§7–9; the normal coordinates belong to its **ideal**, not merely its radical. This supplies an alternative to doing the moving-metric slice construction directly over nilpotents.

## 1. Normalizations, integrality and the transform

Write $X=\mathrm{Km}(A)$, $Y=\mathrm{Km}(B)$, with $f:B\to\widehat A$ the degree-two isogeny of IX.50, $V$ its simultaneous-invariant rank-two Poincaré lift, $Z=X\times Y$, and $h,k=Mh$ the small rational ample perturbations there. Put
$$
 B(D)=[-\operatorname{ch}_2(D)+c_1(D)^2/(2\operatorname{rk}D)]_{22},\quad M=B(V),\qquad \kappa(D)=e^{-c_1(D)/\operatorname{rk}D}\operatorname{ch}(D).
$$
The subscript $22$ means the $H^2\otimes H^2$ part. The map $M$ kills $K_X$ and carries $K_X^\perp$ onto $K_Y^\perp$ with multiplier two. The $K$'s are the primitive negative rank-eight anti-invariant lattices for translation by the nonzero points of $\ker\widehat f,\ker f$, respectively. Write $\tau_X,\tau_Y$ for the involutions. We have $k^2=2h^2$. The exceptional quarter sums with minus sign are $\beta_X,\beta_Y$, and $c_1(V)=2\beta$ for $\beta=\beta_X+\beta_Y$. Use the normalized Mukai vector $v'=e^{-\beta}\operatorname{ch}\sqrt{\mathrm{td}}$ with the appropriate factors. A surface triple $(r,\delta,-u)$ has *whole* deviation $\delta=c_1-r\beta_{\rm factor}$ and reduced deviation $\delta/r$.

As in the joined construction the orthogonal frames satisfy $x_i^2=-2$, $y_i^2=-4$, $2x_i,y_i,y_*/2$ integral, $y_*=\sum_i y_i$, $v'(D_i^\pm)=(1,\pm x_i,0)$. In particular $D_i^\pm$ are actual lines, not lines with first class $\pm x_i$. The aligned map is
$$
 \Phi=M-\tfrac12\sum_i x_i\otimes y_i,\qquad \Phi x_i=y_i.
$$
Indeed the $x_i$ are the odd character columns divided by four, the $y_i$ are one signed curve difference per radical pair, and the full exceptional half gives $y_*/2$ after subtracting integral curves. Orthogonality proves the multiplier assertion.

**Why scale two really is minimal.** Here is the lattice check used in this assertion. Intersection with the individual exceptional curves bounds denominators in their primitive closure by two; evenness forces weights of the half-subsets divisible by four. Affine hyperplane halves and the full half occur by the two character lines of IX.50. Weight four is impossible: K3 Riemann–Roch makes one sign effective, and orthogonality to the contraction's nef class forces support on the exceptional curves, incompatible with the half-coefficients. A new weight-eight word would therefore have distance eight from every affine hyperplane, by taking sums and complements. Its sign vector would be orthogonal to all characters including the constant, impossible. Restriction to the anti-space gives the pair differences of square $-4$ enlarged by half differences for the dimension-four affine code on eight pairs. Dividing the form by $-2$ gives an integral unimodular form (the code is self-orthogonal and the determinant becomes $2^8/2^8$). In particular $K_X^\vee=\tfrac12 K_X$, and likewise for $Y$.

If $B(D)=c\Psi$ for a nonzero rational $c$ and a multiplier-two completion of this $M$, then $B(D)$ is integral on the integral perpendicular of the first determinant class: the mixed raw character is integral by Künneth and the formula for $\operatorname{ch}_2$. Pairings on that perpendicular have gcd one. Indeed use the primitive part of the determinant when nonzero; unimodularity makes its functional surjective, so modulo each prime the perpendicular contains a hyperplane, not totally isotropic in a nondegenerate 22-space. Thus $2c^2$ and hence $c$ are integral. Modulo the integral target, $B(D)-cB(V)$ has image in a sum of two finite cyclic groups from the two determinant products. But projection of the integral source onto $K_{X,\mathbf Q}$ is $K_X^\vee$ by primitivity and unimodularity, and reduction in $K_{Y,\mathbf Q}$ is modulo $K_Y$. In the two rescaled unimodular lattices $A_0=\Psi|_{K_X}/2$ satisfies $A_0^\dagger=A_0^{-1}/2$. Its dyadic Smith exponents in increasing order satisfy $a_i+a_{9-i}=-1$ since adjunction preserves them. Exactly four are negative, so an odd $c$ would require four generators in the dyadic image of $cA_0$ modulo the target. This contradicts the two-generator bound. The bound concerns this partial map and actual positive-rank bundles; it is not an integrality claim for arbitrary rational cycles.

### The direct image: both the stable and the exceptional cases

I record independent checks of the geometric ingredients needed for the new extension and for the full space of possible links. Write $p_X,p_Y$ for point classes and $\pi_X,\pi_Y$ for projections. The restrictions of $V$ to either factor have triple $(2,0,0)$: at a free parameter use the double-cover pushforward of the pullback of a flat line from the abelian surface, of Euler characteristic zero, then constancy and $\beta_{\rm factor}^2=-2$. The restrictions are polystable at **all** parameters. Indeed the stable product connection of IX.50 has rotation-invariant trace-free curvature for the matched Ricci-flat product metric, hence anti-self-dual trace-free restriction on a factor; its determinant curvature is harmonic and splits. This is the Hermite–Einstein criterion on the factor. For the normalized tensor,
$$
 v'(V)=2-M+p_Xp_Y.
$$
The normalized second character is $-2p_X-2p_Y-M$; opposite roots of rank two kill odd terms and give top integral $(8+\operatorname{tr}M^\dagger M)/12=3$, hence the top Mukai coefficient $3-2-2+2=1$.

For a stable $F$ of the same $X$-slope as $V_y$ set $T(F)=R\pi_{Y*}(V^\vee\otimes\pi_X^*F)$. If $F$ is not a summand of any $V_y$, polystability, the two Hom vanishings, K3 duality and base change give $T(F)=A_F[-1]$ with $A_F$ locally free. For $v'(F)=(r,\delta,-u)$, GRR gives
$$
 e^{\beta_Y}v(T(F))=-2u-M\delta+r p_Y,\qquad v'(A_F^\vee)=(2u,-M\delta,-r),
 \qquad \operatorname{Ext}^1(V,F\boxtimes G)=\operatorname{Hom}(A_F^\vee,G).             \tag{1}
$$
In particular the identity supplies a class, not just a positive Euler bound. The normalization *before* duality has the opposite sign on $\beta_Y$.

The projected connection argument for polystability of $A_F$ also works when $\delta\ne0$ and $\delta\perp h$. In the coupled connection the residual $X$ scalar is harmonic $\delta/r$, hence anti-self-dual. Locally on $Y$ subtract a scalar primitive of the harmonic $-\beta_Y$ curvature. The remaining curvature is invariant for simultaneous rotations. The Kähler spin formula $D=\sqrt2(\bar\partial+\bar\partial^*)$ with the parallel square-root trivialization on a Ricci-flat K3 identifies the negative vertical kernel with harmonic degree one, the positive kernel being zero (see [Jardim–Leão, §2](https://arxiv.org/html/0706.0878v2#S2)). The coupled vertical spin operator is unchanged by rotation, and the spinor identifications on $X$ do not depend on the parameter in $Y$. Orthogonal projection of parameter differentiation onto this kernel gives the cohomology $(0,1)$ operator for each rotation: its unprojected antiholomorphic derivative takes closed representatives to closed representatives and exact ones to exact ones by anticommutation with the vertical differential. Thus the corrected projected unitary connection is of type $(1,1)$ for every rotation, so anti-self-dual. Restoring the harmonic parameter scalar gives Hermite–Einstein at the original structure. No global determinant root is involved. This same proof applies to the *same holomorphic direct image* at nearby matched Kähler classes where $F,V$ still have their Hermite–Einstein solutions and the slope and Hom hypotheses continue to hold.

For the strengthening to stability one needs the actual adjunction. In the notation of IX.50 let $p_A,q_A$ be the blow-down and quotient from the blowup, and similarly on $B$. With $G=\langle-1\rangle$, put $P_A=Rp_{A*}Lq_A^*$ into the equivariant category and $Q_B=(Rq_{B*}Lp_B^*)^G$ out of it. Both are equivalences by [Krug–Ploog–Sosna, Thm. B = 3.1](https://arxiv.org/html/1701.01331v2#S3): group order and fixed codimension are both two and the normal character is scalar. With $\ell_X=\mathcal O(-2\beta_X)$ and likewise on $Y$ one has
$$
 T(F)=\ell_Y\otimes Q_B f^*\mathcal F_{\mathcal P} P_A(F\otimes\ell_X),
 \qquad T^R T=1\oplus\tau_X^*,\qquad TT^R=1\oplus\tau_Y^*.                  \tag{2}
$$
Indeed projection formula and base change combine the two blowup functors with the Poincaré transform into the pushforward of the pulled-back Poincaré kernel with **one simultaneous** invariant projection. Without the two twists this is $V$; $V^\vee=V\otimes(\det V)^{-1}$ explains them. The normalized Poincaré equivalence ([Mukai, Thm. 2.2, recalled by Schnell, §§1–3](https://arxiv.org/html/1905.13287v1#SS1)) remains an equivalence equivariantly: the kernel and adjoint are linearized for simultaneous inversion, and forgetting detects the adjunction isomorphisms. For $f^*f_*$ use the two sheets of $B\times_{\widehat A}B$; for $f_*f^*$ the second summand is tensor by the order-two flat line labelled by the nonzero $a\in\ker\widehat f$. Its inversion sign at zero is positive since inversion fixes both sheets over zero. The Poincaré translation formula takes this tensor operation to $t_a^*$, equivariantly since the rigidifications agree over zero. The blowup diagrams commute with these translations and the external twists are invariant. This proves (2), not merely a numerical composition formula.

If $0\ne\delta\in K_{X,\mathbf Q}$ in (1), then $F$ and $\tau_X^*F$ are stable of the same slope with different determinants. By (2), $\operatorname{End}A_F=\mathbf C$, so $A_F$ is stable and $A_F^\vee$ has zero deviation. In particular an arrow to stable $G$ of the required slope forces $G\simeq A_F^\vee$. The same test in reverse follows by taking $\overline D=D^\vee\otimes\mathcal O(2\beta_{\rm factor})$, and analogously on the product: this reverses the deviation, preserves the surface last entry and fixes $V$.

There is no missing exceptional arrow here. Since $T^R\mathcal O_y=V_y[2]$, (2) gives $\dim\operatorname{End}V_y=1+\mathbf1_{\tau_Y y=y}$. The fixed set is finite (solve $2z=\ker(f)\setminus\{0\}$, i.e. $2z$ equal to its unique nonzero point, on the torus; nodes are permuted in pairs). A summand with nonzero deviation can only be a line in a split fibre. The complementary line has opposite deviation and the same normalized last entry $1+\delta^2/2$; both entries must be zero. For such a line, and also for every $D_i^\pm$, the Euler pairing with $V_y$ is zero, and both Hom groups vanish off the finite set. Thus $T$ of the line has finite-support cohomology. Locally it has a finite free representative in degrees $0,1,2$ by relative perfectness and fibre amplitude. The first kernel is zero, and the first cokernel has depth at least one over the regular surface local ring, so it contains no finite-length submodule. Hence only degree two can remain. Tensoring by any bundle and taking hypercohomology gives **no first Ext**. Barred duality gives the reverse statement, including for arbitrary $G$ when using $D_i^\pm$.

Consequently, for exterior vertices with stable factors and reduced deviations in $K_{X,\mathbf Q},K_{Y,\mathbf Q}$, **every** degree-one link with a line twist of $V$ of such deviations preserves at least one reduced first class: remove the moving twist from both objects and apply the preceding proof if the remaining $X$ deviation is nonzero. Between exterior vertices this follows from Künneth and equal-slope stable Hom. The statement between two moving twists is not needed below and is not inferred from this argument.

## 2. An actual stable-chamber extension

First take one copy. Write $d=-2x_1$, $L=\mathcal O_X(d)$. For $j=1,2$ use stable rank-two bundles $F_j$ with $v'=(2,-4d,-u_j)$, for distinct sufficiently large integers $u_j$. Put
$$
 F_j^-=F_j\otimes L,\quad F_j^+=\overline{F_j^-},\quad C_1=A_{F_1}^\vee,\quad C_2=\overline{A_{F_2}^\vee}.
$$
Then $v'(F_j^\pm)=(2,\pm2d,-U_j)$ with $U_j=u_j+3d^2$ (take $u_j$ large *after* $d$ is fixed). The $C_j$ are stable by §1, with triple $(2u_j,0,-2)$. On $Y$ use
$$
 z_i=-y_8\ (i\le7),\quad z_8=-y_*/2+7y_8,\qquad
 g_i^-=z_i,\quad g_i^+=z_i+y_i,\qquad v'(G_i^\pm)=(2,g_i^\pm,-v_i)
$$
with $G_i^\pm$ stable and $v_i$ sufficiently large, equal within the sign pair. All prescribed rank-two determinants are integral. In the last Mukai entry the normalization shifts the ordinary entry by $2$ since the deviations are perpendicular to $\beta_{\rm factor}$.

For the existence assertion at the fixed rational rays, choose an integral very ample $A_1$ on the ray and twist the desired determinant by $2nA_1$ to an ample $P$, $n\gg0$. Take $0\to\mathcal O\to D\to I_T(P)\to0$ for sufficiently many general distinct points $T$. By local duality the possible residues are the kernel of the transpose evaluation on $H^0(P)$. Deleting any one point leaves injective evaluation, so the kernel avoids being contained in any coordinate hyperplane. Choose all residues nonzero; the two-generator point resolution gives a locally free middle term. A saturated destabilizing line would have positive degree and map to $I_T(P)$, giving a divisor through $T$ of degree at most $P\cdot A_1/2$. The systems are bounded: irreducible components have square at least $-2$, bounded positive integral degree and thus finitely many classes by the negative definite perpendicular, with bounded multiplicities. General $T$ avoids these finitely many systems for all sufficiently large cardinalities. Untwist by $-nA_1$; varying the cardinality gives every sufficiently large charge. This applies independently to all the finitely many choices.

The plus vertices form the quotient $U$ and the minus vertices the subbundle $W$:
$$
 V_\pm=V\otimes\pi_X^*L^{\pm1},\quad P_j^\pm=F_j^\pm\boxtimes C_j,\quad
 N_{ij}^\pm=D_i^{\mp}\boxtimes C_j,\quad S_i^\pm=D_i^\pm\boxtimes G_i^\pm.
$$
All vertices are stable of equal slope at $H_0=h+k$. Exterior stability follows from the irreducible tensor representation of the two independent Hermite–Einstein holonomies. No two vertices are isomorphic: use the $X$ factors, the $C_j$ ranks versus the $G_i^\pm$ ranks, and the nonzero period block for the two nonexterior vertices, distinguished from each other by determinant.

The following table gives the nonzero entries of **one** class in $\operatorname{Ext}^1(U,W)$ and, in the last column, an auxiliary positive flow for §3. Set $m_i=4$ for $i\le7$, $m_8=1$, $\epsilon_1=1,\epsilon_2=-1$.

| Entry | Geometric source | Flow |
|---|---|---:|
| $V_+\to P_1^-$ | (1), identity, twisted by $L$ | $4$ |
| $P_2^+\to V_-$ | barred dual of the twisted identity for $F_2$ | $4$ |
| $P_j^+\to P_j^-$ | $X$ Ext of dimension $4U_j-4d^2$ | $8u_j-10$ |
| $P_j^+\to N_{ij}^-$ | $X$ Ext of dimension $U_j+2(d,x_i)$ | $1+\epsilon_j/4$ |
| $N_{ij}^+\to P_j^-$ | $X$ Ext of dimension $U_j+2(d,x_i)$ | $1-\epsilon_j/4$ |
| $N_{ij}^+\to N_{ij}^-$ | $X$ Ext of dimension $2$ | $2u_j-m_i/2-1$ |
| $S_i^+\to N_{ij}^-$ | $Y$ Ext of dimension $4+2u_jv_i$ | $m_i/2-\epsilon_j/4$ |
| $N_{ij}^+\to S_i^-$ | $Y$ Ext of dimension $4+2u_jv_i$ | $m_i/2+\epsilon_j/4$ |

The surface entries use $\operatorname{ext}^1((r,x,-u),(s,y,-v))=(x,y)+rv+su$ for nonisomorphic stable bundles of identical slope, by Riemann–Roch and Serre duality. Tensor with the identity on the common factor; the reversed sign in $N$ is necessary for the last two entries. Distinct matrix entries are independent direct summands of the Ext group; the flow is not the choice of Ext coefficient. The resulting Yoneda extension $0\to W\to E\to U\to0$ is locally split as a sequence of modules, giving an algebraic bundle of rank $36+40(u_1+u_2)$. It restricts exactly to every fibre. All restricted graded pieces are semistable of the same slope at the specified factor class, by §1, exterior stability on the factors, and perpendicularity of the deviations. Hence every wall fibre is semistable. So is the product at every positive combination of $h,k$, by the two generic-fibre slope inequalities for a test subsheaf.

For the Chern check, the moving pair has normalized tensor $(e^d+e^{-d})(2-M+p_Xp_Y)$, with middle $-2M$ and no odd terms. In each $P$ or $N$ pair the $Y$ deviation vanishes and the $X$ deviations cancel. The $S$ pairs have cancelling $X$ entries, $\sum_i(g_i^++g_i^-)=0$, and middle $\sum_i x_i\otimes y_i$. Their two higher odd entries cancel because the $v_i$ agree in each pair and the lines have last entry zero. Since the total first deviation vanishes, the Todd correction to the third character vanishes as well. Thus
$$
 c_1(E)/\operatorname{rk}E=\beta,\qquad B(E)=2\Phi,\qquad \kappa_3(E)=0.           \tag{3}
$$

## 3. Stability is a subsheaf calculation

Here is the sufficient test for this graph. Suppose all equal-wall-slope vertices of a two-level extension are stable and pairwise nonisomorphic. Any saturated subsheaf $A\subset E$ of equal wall slope determines a vertex selection with no outgoing edge and the same rank and determinant as $A$. Indeed $A\cap W$ is saturated in $W$, and $A/(A\cap W)$ maps into $U$. Both nonzero terms must achieve equality by the two semistability bounds. Saturating the image in $U$ can change it only in codimension at least two, since a divisor would increase slope. An equal-slope saturated subsheaf of either split bundle is a sum of vertices: choose a minimal-rank saturated equal-slope stable subobject, which is reflexive by saturation. Some projection to a stable vertex is an isomorphism by equal slope, the determinant and reflexivity. Other projections are zero; remove the summand and continue. For the chosen quotient sum, the extension pushed out to the excluded subbundle sum splits on the complement of codimension at least two by $A$. Its splitting extends as a map of bundles by normality, so all these entries vanish. This proves the selection assertion, without assuming that $A$ itself splits.

For $H(t)=h+ta+k+tb$, set
$$
 a=\tfrac12\sum_i x_i,\qquad b=-6\sum_{i\le7}y_i-3y_8.
$$
The classes stay ample for small $|t|$. Divide the derivative of the rank-weighted slope difference from $E$ by $3k^2$; a vertex with whole deviations $\Delta_X,\Delta_Y$ has weight
$$
 w=(\Delta_X,a)+\tfrac12(\Delta_Y,b).
$$
This follows by expanding the product cube; derivatives of the opposite squares multiply zero initial pairings. We have $(x_i,a)=-1$, $(d,a)=2$, and $q(y)=(y,b)/2$ takes values $12,\ldots,12,6$ on the frame. In particular $q(g_i^\pm)=\pm q(y_i)/2$, including $q(z_8)=-45+42=-3$. The plus weights are $4,8u_j,2u_j,m_i$ in the order $V,P,N,S$, with negatives for the minus vertices. The last column of the table has outgoing minus incoming sum equal to these weights. At $N$ the corrections cancel in pairs, at $S$ they cancel over $j$, and at $P$ the eight corrections contribute $\pm2$ with a moving edge of weight four on the needed side. All entries are positive. The underlying undirected graph is connected. Every proper nonempty selection with no outgoing edge therefore has strictly negative total weight from its incoming cut.

There are finitely many determinants and ranks for these equality tests. For the originally strict inequalities one needs uniformity, not just a derivative argument. For each rank $s$, the determinant embeds in a fixed sum of positive lines by global generation of a twist of $(\Lambda^s E)^\vee$. Thus its difference from a fixed upper line is the negative of an effective class. At the rational wall the strict gaps have a positive uniform lower bound. For a nearby ample $H'$ write $H'=(1-\eta)H_0+R$ with small fixed $\eta>0$ and $R$ nef near $\eta H_0$. The mixed terms in the cube expansion have uniform upper bounds from the upper line, and are uniformly small for small $\eta$ and $H'$ sufficiently near $H_0$. This preserves the gap. We get actual slope stability for small $t>0$ and on an open set accumulating at the wall, including classes with both factors separating by density. The original joined bundle instead has the actual equal-reduced-determinant subbundle $F_0\boxtimes C$ at every product class.

For $m$ copies take $d_l=-2x_1+2(l-1)(x_2-x_3)$, $1\le l\le m$. These are integral and pair to $2$ with $a$. Choose all $u_{jl}$ distinct and sufficiently large, all $v_{il}$ distinct across copies and equal within each sign pair. The moving determinants distinguish the copies, $C$ ranks distinguish $P,N$, and the $G$ charges distinguish repeated $S$ types. Keep the within-copy table except for the last two rows; for those use all source-copy/target-copy pairs at the same $i,j$, dividing the row flow by $m$ on each edge. The common $D_i^\pm$ and positive $Y$ Ext dimensions verify these independent entries. The graph is connected with unchanged balances at each vertex. This is one stable extension, not a direct sum. Equation (3) changes only by $B=2m\Phi$. Already for $m=1$ the ranks are unbounded.

## 4. Closed level sets, zero weights, and the matching exclusion

For necessity, **every** arrow-closed selection gives a saturated subbundle, even with repetitions or further unused Ext spaces. Pull back to its quotient summands and push out by the projection onto the excluded subbundle summands. All corresponding matrix entries are zero, so the pushout splits. Take the inverse image of a splitting. This has the selected factors and its quotient in $E$ is an extension of the two excluded sums, locally free. No uniqueness of the splitting is required.

Take a two-level extension of the exterior vertices and moving twists in the link rule of §1, assuming additionally that moving-to-moving entries do not change both reduced classes. Let $B(E)=c\Psi$, $c>0$, with $\Psi$ a completion of $M$. For arbitrary ample $h',k'$ let $p_i,q_i$ be the respective pairings of vertex reduced first classes **minus the total reduced first classes**, and $r_i$ their ranks. The exterior centered blocks vanish and each moving centered block is $M$; the period therefore counts $c$ moving vertices. Expanding the determinant product gives
$$
 \sum_i r_i p_i q_i=c((M-\Psi)h',k').                                     \tag{4}
$$
For product semistability put $P_i=k'^2p_i$, $Q_i=h'^2q_i$, $s_i=P_i+Q_i$. Quotient vertices have $s_i\ge0$ and subbundle vertices $s_i\le0$. For any labels $\theta_i$ nondecreasing along arrows,
$$
 \sum_i r_i s_i\theta_i\le0.
$$
Indeed subtract the smallest label (the total slope difference is zero), then write the remainder as the positive successive label increments times the indicators of the **upper** level sets. These sets are arrow-closed. For nonzero $s_i$ put $\theta_i=P_iQ_i/s_i$. On an edge preserving $Q$ this is $Q-Q^2/s_i$, at most $Q$ at the source and at least $Q$ at the target; use $P-P^2/s_i$ if $P$ is preserved. Give zero-weight sources labels below all finite nonzero-weight labels and zero-weight targets labels above them, ordered also when every weight is zero. The omitted terms satisfy $P_iQ_i=-P_i^2\le0$. This proves that (4) is nonpositive. At $k'=t\Psi h'$ it is $-2ct(h'_{K_X})^2$, strictly positive unless $h'\perp K_X$. In that perpendicular case both projections to the negative spaces vanish and all vertex slopes agree. In the displayed extensions $W$ is proper nonzero, so no matching polarization is stable.

For the one-sided $X$ inequality use $s_i=p_i$. A $p$-preserving edge then has both endpoints zero by the two sign bounds. With two nonzero endpoints the edge preserves $q$. Apply the same level-set proof with labels $q_i$ and separately $-q_i$ on nonzero weights, extending at zeros by the same extreme-label rule. Thus (4) vanishes for **every** ample $k'$, forcing $h'\perp K_X$ since $(M-\Psi)h'$ belongs to the divisor space and $\Psi$ is injective on $K_X$. Interchange the factors for $Y$. Concretely in §2, $N^-_{ij},S_i^-$ already give the two opposite $X$ deviations. For $Y$ a set consisting of a single $S_i^+$ and all its $N^-$ targets has only one possibly nonzero $Y$ deviation. Closure and the quotient inequality force that deviation to have zero degree. The remaining $S_i^-$ then all have zero degree by their subbundle signs and zero total, giving all eight $y_i$ equations. This also checks the orientation of the level-set proof directly.

## 5. Which moving-block test survives all possible links?

Write $S=U\oplus W$ for the split bundle in each example, splitting any polystable exterior factors into stable ones. Write $R$ for the sum of its moving vertices. The following distinction is essential.

* **Original.** For a stable exterior summand $Q$ admitting a nonzero degree-one link in either direction with any moving summand, the $X$ factor has reduced determinant $\beta_X$. The only other $X$ factors are $D_i^\pm$, excluded in §1 even against arbitrary $G$.
* **Chamber, all copies.** For such a $Q$ the **$Y$** factor has reduced determinant $\beta_Y$. This holds for $P,N$ by construction. A vertex $S_i^\pm$ has nonzero $Y$ deviation and its reduced $X$ deviation $\pm x_i$ differs from every $\pm d_l$ (compare the coefficient of $x_1$). The link rule excludes it in either direction. This argument includes arrows absent from the table and cross-copy arrows.

Let $o_D(\gamma)$ denote contraction of the Atiyah curvature minus the **common** scalar $\beta I$ with the surface Kodaira–Spencer class $\gamma$; on a factor subtract the corresponding scalar. For a stable surface factor of reduced determinant $\beta_{\rm factor}$ this contraction vanishes in cohomology, because it is trace-free and $H^2(\operatorname{End}_0)=0$ by simplicity and K3 duality. Thus for every exterior neighbor just described, $o_Q(x',0)=0$ in the original case, $o_Q(0,y')=0$ in the chamber case. This is not a claim that every vertex has zero contraction.

Normalize $(z_X,\bar z_X)=(z_Y,\bar z_Y)=1$, $M z_X=\sqrt2 z_Y$, and identify tangent vectors by contraction with these periods. For reduced determinant $\beta$ and $B_D z_X=b_D z_Y$ with real $b_D$, the top trace pairing is, up to one common nonzero factor,
$$
 \operatorname{tr}\big(o_D(x,y)o_D(x',y')\big)\ \sim\
 (B_Dx,y')+(B_Dx',y)-b_D\big((x,x')+(y,y')\big).                       \tag{5}
$$
Indeed contract $\operatorname{tr}(\operatorname{At}_D-\beta I)^2/2$ twice, using cyclicity. Only the mixed term survives; a direction $x$ sends $z_X$ to $x$ and a $(1,1)$ class $u$ to $-(x,u)\bar z_X$ by $z_Xu=0$, and similarly on $Y$. The overall sign from $B=-\kappa_{2,22}$ is immaterial. For a single $V\otimes L^{\pm1}$ paired against a pure $Y$ test the same expression as for $V$ holds: the extra $X$ contraction is scalar and the test traceless.

**Direct first-order check.** A projective lift forces $o_E(\alpha)=0$ by differentiating traceless integrability. Equation (5) for $E$ gives $y=\Phi x/\sqrt2$. In the triangle $W\to E\to U\xrightarrow{d}W[1]$, naturality and exactness of Hom imply that $o_U(\alpha)$ factors through $d$. On a moving source take the diagonal entry. In the original case its column lands in $P_j$ with zero pure $X$ test contraction; in the chamber case choose $V_{l,+}$, whose column lands in $P_{1l}^-$ with zero pure $Y$ test contraction. Naturality for the degree-one arrow kills the trace pairing of that diagonal with the indicated test. Thus in the original case $(Mx',y)-\sqrt2(x,x')=0$ for $x'\in K_{X,\mathbf C}$; in the chamber case $(Mx,y')-\sqrt2(y,y')=0$ for $y'\in K_{Y,\mathbf C}$. Together with the graph these give $x\perp K_X$ in both cases. Naturality can also be checked by the curvature commutator below. No arrow need be preserved by a deformation. This linear obstruction alone would say nothing about higher-order contact.

## 6. Smooth split reference connections on the whole wall

By K3 deformation theory and local Torelli ([Huybrechts, Ch. 6](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf)), the marked pair base has local holomorphic coordinates $(w,n)$ of dimensions $(12,28)$ with wall $n=0$: the period in $K_X^\perp$ varies in a smooth open quadric of dimension $14-2$, and the second line is then prescribed. Use a Kuranishi differentiable marking. I check the metric variation because a quadratic model on just the initial product is insufficient.

First, each stable summand of the original $A_{F_j}^\vee$ has reduced deviation in $K_{Y,\mathbf Q}$. Vary $h'$ in an open set in $K_X^\perp\cap H^{1,1}(X,\mathbf R)$, $k'=Mh'$. Stable factors used to construct the image, and $V$, remain irreducible Hermite–Einstein by the metric argument below. The rotation criterion for $V$ still applies, the fibre Hom exclusions still hold by rank and charge, and §1 proves polystability of the same direct image. Its original summand and complement must separately have the total slope for each $k'$. These $k'$ fill a real open set in $K_Y^\perp\cap H^{1,1}(Y,\mathbf R)$, proving the assertion. The other deviations in both constructions are already in the indicated $K$'s. The use of the full real Hodge space, not just the Néron–Severi space, matters here and for the next step.

Choose twelve real linearly independent $h_j$ arbitrarily near $h$ in that real 12-space. Starting at the given pair, perform twelve successive short simultaneous twistor rotations, one complex parameter each. Before step $j$ project $h_j$ off the current real period plane and take its $M$-image on the other factor. These are still Kähler for small parameters and match, with phases chosen by $M$. The positive triples stay in the complementary spaces; the endpoint stays on $\mathcal W$. At the zero parameters the derivative columns are nonzero complex multiples of $(h_j,Mh_j/\sqrt2)$: a zero rotation is the identity at every input and the periods are unit-normalized. The real inverse function theorem therefore selects smooth such paths to every nearby $w$. The rotated families may be brought back to the marked Kuranishi chart smoothly, by completeness for differentiable marked families ([Meersseman, §I, pp. 4–5](https://arxiv.org/pdf/0907.2511#page=4)) and local Torelli. At the end one may change the Kähler vector to the corresponding projection of $h$, so at zero the terminal metric is the initial one.

Here are the analytic details at the joints.

1. Closed real representatives of nearby $(1,1)$ classes can be chosen smoothly and close to the original Kähler form: correct their exact $(0,2)$ component by the differential of $\bar\partial^*G$ applied to that component and the conjugate correction. The relevant scalar Hodge dimensions are constant. Positivity is open. Ricci-flat representatives vary smoothly by the normalized scalar Monge–Ampère equation and elliptic implicit function theorem (mean-zero Laplacian linearization), starting from the Calabi–Yau solution. Period phases and harmonic representatives vary smoothly as well.
2. Keep the connections on each rotation. At a metric change on a fixed complex pair adjust the harmonic scalar representative $b$ of $\beta$ by adding the same scalar one-form to every block, separately on the two factors; the difference of representatives is exact, with smooth primitive from Hodge theory. It cancels on all Hom bundles. The deviations in $K_X,K_Y$ remain primitive $(1,1)$ classes; their harmonic changes are exact $(1,1)$ forms, hence obtainable by determinant metric changes by the $\partial\bar\partial$ lemma, dividing by rank for the scalar connection. Do **not** require $b$ itself to be $(1,1)$ after rotation.
3. Keeping the resulting $(0,1)$ parts, solve the determinant-fixed trace-free Hermite–Einstein equation on each irreducible building block, including $V$, for the new metric. A $(0,1)$ square equal to a scalar is sufficient: the induced endomorphism operator is integrable. In a traceless Hermitian metric variation the linearization at the solution is a nonzero multiple of $\bar\partial^*\bar\partial$ by the Kähler identity, after identifying Hermitian targets by the metric. The kernel is zero by the degree-zero endomorphism Bochner formula and irreducibility. Self-adjoint elliptic inversion gives smooth solutions, still irreducible by openness. On rotations irreducibility of the fixed connection is unchanged. Use the same solution for repeated factors, the exterior product connections for exterior vertices, and the same $V$ with the harmonic line twists in the chamber case. The finitely many changes are possible by choosing the directions sufficiently close and then shrinking the parameter disks. The Hom holomorphic structures at a joint change only by isomorphism.
4. The corrected curvature on a surface after common scalar subtraction is anti-self-dual. For $V$, $M$ still intertwines the positive triples and their perpendiculars. Its centered second character is invariant, including the point terms. To see the curvature consequence, the trace-free curvature is primitive $(1,1)$ in the current structure. In complex dimension four the operator $*\,(\omega^2/2\wedge -)$ has eigenvalues $-1,1,3$ on primitive $(1,1)$, real $(2,0)+(0,2)$, and the Kähler line. Summing over an orthonormal skew-Hermitian coefficient basis gives the least possible integrated wedge pairing at fixed norm. Chern–Weil invariance gives the same value for every rotated Kähler square. Equality forces primitive $(1,1)$ for every rotation. This argument uses the projective curvature and does not need a holomorphic determinant root or invertibility of $M$.

We now have smooth split connections $\nabla_w$ on the fixed smooth bundle, with $R_w=F_{\nabla_w}-b_w I$ traceless, of type $(1,1)$ and rotation-invariant (Chern–Weil factors understood). At zero identify the split holomorphic algebra with the original. All corners are honest hyperholomorphic bundles. During each rotation, for each corner the fixed coupled spin operator on the product computes the direct sum of Dolbeault harmonic spaces of each parity. Their sums of dimensions are constant; upper semicontinuity of each term makes all dimensions constant. At joints use the holomorphic identifications. Thus harmonic projections and Green operators are smooth over the wall by elliptic inversion on the harmonic complements. In particular **all** the degree-one vanishings in §5 persist. The vanishing test contraction on the relevant exterior factor persists too: it is trace-free on that factor and $H^2(\operatorname{End}_0)=0$ by K3 duality and irreducibility of its induced connection. This proves the required reference assertions, not a claim about metrics on the nonsplit extension.

## 7. The moving necessary equations

Use $D=\bar\partial_{\nabla_w}$ on $\mathfrak a=\operatorname{End}_0 S$, harmonic projection $H$, Green operator $G_D$ and $P=D^*G_D$. For small harmonic degree-one $t$, the equation $a=t-P(a\wedge a)$ has a unique small solution and
$$
 H(a\wedge a)=H(t\wedge t).                                          \tag{6}
$$
Here is a direct check for this product. With a perpendicular parallel complex structure $J$, let $D'=J^{-1}\nabla^{1,0}J$ on the full endomorphism algebra of $(0,*)$ forms. It is a derivation. Identifying rotated antiholomorphic tangent spaces with the graphs $v+\zeta Jv$ and using parallelness and torsion-freeness gives $(D+\zeta D')^2=0$ by rotation-invariance. In a unitary symplectic frame parallel at the point write $D=\sum e_i\nabla_{\bar i}$, $D'=\sum S_{ij} e_i\nabla_j$ for a real orthogonal skew matrix and exterior multiplications $e_i$. The creation-annihilation relations give, for $\Lambda=\tfrac12\sum S_{ij} e_j^* e_i^*$, $[\Lambda,D]=(D')^*$, $[\Lambda,D']=-D^*$. Anticommutation gives $\Delta_D=\Delta_{D'}$ and $\{D',D^*\}=0$. Thus $P$ anticommutes with $D'$. Iteration from $t$ converges in a sufficiently high Sobolev norm and stays $D'$-closed. Then $a-t$ is $D'$-closed and harmonic-orthogonal, hence $D'$-exact. The derivation rule gives (6). Degree-one squares are traceless; the calculation in the full algebra restricts to the projective slice.

For any surface direction $\gamma$ at this wall point, not necessarily tangent to the wall, contract $R_w$ to get $o(\gamma)$. It is $D$-closed by Bianchi and closedness of $b_w$. On a closed degree-one corner class $u:i\to j$ one has
$$
 o_j(\gamma)u=u\,o_i(\gamma)\quad\text{in cohomology}.                    \tag{7}
$$
Indeed the curvature on the Hom is the commutator, the common scalar cancels, and contracting the $(1,1)$ commutator on $u$ gives a coboundary by applying $D$ to the contraction of $\nabla^{1,0}u$ (up to the differential sign convention). This also explains naturality at degree one without assuming globally holomorphic vector lifts away from the initial pair.

Define $L_w$ on harmonic degree-two traceless forms using trace and the top pairing with the two periods. Take twenty tests on the full form against $o(0,y')$ for a smooth basis of second-surface directions. Take eight more on its **whole moving diagonal block** against $o_R(x',0)$ for a basis of $K_{X,\mathbf C}$ in the original case, or against $o_R(0,y')$ for a basis of $K_{Y,\mathbf C}$ in the chamber case. Then
$$
 L_w H(t\wedge t)=0\quad\text{for every harmonic degree-one }t.             \tag{8}
$$
For the full tests use (7) and graded cyclicity, which introduces a minus sign upon passing one odd factor past the other. Internal products of the moving block cancel the same way, even between different twists. For an excursion through an exterior block either the degree-one link vanishes or (7) moves the test to a zero contraction by §§5–6. This proves (8) for arbitrary $t$, not just the extension corner.

For clarity choose the holomorphic Beltrami graph description of the marked Kuranishi family ([Rao–Zhao, §2.3](https://arxiv.org/html/1604.05396v3#S2.SS3)). Write $b=(w,n)$ here for the **base parameter**, not the scalar curvature. The vertical antiholomorphic vectors are $v+\mu(b)v$ over the initial antiholomorphic bundle, with $\mu$ holomorphic in $b$; the sign is absorbed into $\mu$. Use these graphs to identify the vertical form spaces. Computing differentials by restriction to the graph and projecting its bracket back by the fixed first projection uses $\mu$, not $\bar\mu$. For fixed reference $\nabla_w$ the traceless vertical integrability equation is
$$
 \mathcal F_{w,n}(a)=r_{w,n}+D_{w,n}a+a\wedge a=0,                         \tag{9}
$$
where $r$ is the projective curvature on the graph, $r_{w,0}=0$, $D_{w,0}=D$. Coefficients are smooth in $w$ and holomorphic in $n,a$. Use Sobolev $H^s$ for $a$, $H^{s-1}$ for curvature, $H^{s+1}$ for gauges, integer $s\ge7$ on the real eight-manifold. These give the needed multiplication and elliptic estimates. Complex gauge near the identity puts a small perturbation in $D^*a=0$ by restricting degree-zero parameters to $(\ker D)^\perp$; the linearization there at the reference is $D^*D$ onto that complement. No simplicity of $S$ is needed.

In this gauge write $a=t+\xi$, $t=Ha$, $\xi$ coexact. Solve $P\mathcal F_{w,n}=0$ for $\xi$; the derivative on the coexact space is $PD=1$ at the reference. Call the result $a_M(w,n,t)$. It is smooth in $w$, holomorphic in $n,t$ in smooth local harmonic frames, and at $n=0$ obeys (6). Therefore
$$
 f(w,n,t):=L_w H\mathcal F_{w,n}(a_M(w,n,t)),\qquad f(w,0,t)=0
$$
**identically**, by (6), (8) and $HD=0$. At zero the normal derivative is $L_0H\,\partial_n r$: the term through $a_M$ is killed by $HD$. Differentiating the graph curvature is precisely the contracted traceless curvature of the split object. Formula (5) on the full object gives $\Phi x-\sqrt2 y$ up to nonzero factors. In the original case the eight moving tests give $(Mx',y)-\sqrt2(x,x')$; in the chamber case they give $(Mx,y')-\sqrt2(y,y')$. For the chamber sum the pure $Y$ tests on moving twists are traceless and all $X$ scalar twists disappear. The joint kernel on surface directions is exactly $T\mathcal W$. Thus $\partial_n f$ is invertible there. Integrating this derivative on the straight normal segment gives
$$
 f(w,n,t)=A(w,n,t)n,\qquad A\text{ invertible nearby}.                     \tag{10}
$$
This already excludes transverse points of the actual small integrable slice. To transfer to the joined bundle, a harmonic representative $d$ of its class lies in $\mathcal Hom(U,W)$ and has square zero. For every $c\ne0$ the operator $\bar\partial_S+c d$ gives the same bundle up to a constant rescaling of the $W$ block. Choose one fixed sufficiently small $c$. The center is then inside the neighborhood, not a limiting argument about a possible degeneration of deformations.

## 8. The normal equations belong to a holomorphic ideal

The following comparison avoids any inference about nilpotents from the *set* of integrable points. Freeze the reference connection at $0$ and use the same graph family. Write $\mathcal F_b^0(a)$ for the corresponding curvature, $D_b^0$ for the graph differential with frozen connection, $D_0,H_0,P_0$ for the initial operators (here $H_0$ is harmonic projection). The equations $D_0^*a=0$, $H_0a=t$, $P_0\mathcal F_b^0(a)=0$ now give $a=a(b,t)$ **holomorphic in all finite-dimensional variables**, by the complex implicit function theorem. The remaining finite holomorphic equations are
$$
 K(b,t)=H_0\mathcal F_b^0(a(b,t))=0.                                      \tag{11}
$$
In fact $F=\mathcal F_b^0(a(b,t))$ is a bounded-operator multiple of $K$ even off its zero locus. By Bianchi for the integrable tangent graph and Hodge decomposition,
$$
 F=K+P_0\big((D_0-D_b^0)F-[a,F]\big).
$$
The last operator on $F$ has small norm on $H^{s-1}$: $P_0$ gains one derivative, the first-order difference is small and the bracket is a small multiplication. Neumann inversion gives $F=J(b,t)K$, in particular (11) is sufficient as well as necessary in this slice.

Here is an explicit ideal comparison. Change $a(b,t)$ to the moving reference by adding the trace-free difference of the two reference connections restricted to the graph, and gauge it into $D^*\alpha=0$ using the moving wall operator. This works also **off** the integrability locus. The resulting form $\alpha$ is smooth in the parameters and
$$
 F'=\mathcal F_{w,n}(\alpha)=\operatorname{Ad}(g^{-1})J(b,t)K(b,t).
$$
Set $t'=H\alpha$, $a'=a_M(w,n,t')$, $\delta=\alpha-a'$. Then $\delta$ is coexact and
$$
 F'-\mathcal F_{w,n}(a')=B_1\delta,\qquad
 B_1=D_{w,n}+[\tfrac12(\alpha+a'),-]_{\rm gr}.
$$
This is an exact difference of squares identity. The operator $P B_1$ on coexact degree one is invertible by closeness to $PD=1$. Since $P\mathcal F_{w,n}(a')=0$,
$$
 A(w,n,t')n=L_w H\big(1-B_1(P B_1)^{-1}P\big)\operatorname{Ad}(g^{-1})J(b,t)K(b,t).
$$
Consequently $n=C(b,t)K(b,t)$ with a **smooth matrix of complex-linear maps** on the finite-dimensional outputs. No conjugated curvature or conjugated $K$ terms occur. All inversions concern fixed-complement elliptic operators or small bounded perturbations; the constant dimensions in §6 give smooth local identifications of the complements.

At the origin, or at $(0,t_0)$ for $t_0=c d$ as above, take pure holomorphic Taylor jets in $(b,t-t_0)$ of this identity. The product rule and holomorphicity of $K$ imply $n\in(K)$ in the completed analytic local ring. Equivalently, truncating the smooth coefficient jets gives $n\in(K)+\mathfrak m^N$ in the convergent local ring for every $N$. The Krull intersection theorem on its quotient by $(K)$ gives
$$
                          n\in (K)\quad\text{in the analytic local ring}.       \tag{12}
$$
This is stronger than the ordinary implicit-function exclusion and does not require the metric choices to be real analytic.

**Why (12) applies to all Artin deformations.** For a local Artin algebra $A$ and base value $b_A$, the fixed graph calculation is the relative Dolbeault calculation on the pullback. In local holomorphic submersion coordinates take smooth vertical forms with the finite Taylor substitution $b\mapsto b_A,\ \bar b\mapsto0$ at the central point. Taylor's formula modulo the nilpotent order gives ordinary vertical smooth forms tensored with $A$ in these coordinates; the vertical Dolbeault lemma resolves the pulled-back structure sheaf. Holomorphic transition functions pull back by the ordinary holomorphic substitution. A change to the differentiable graph marking acts by the same finite Taylor coordinate change on smooth forms and their vertical differential; in graph frames the coefficients of the frozen operator are already holomorphic in $b$. This is not a claim that complex conjugation is an operation on $A$.

A projective deformation admits a trivialization in this smooth category relative to its central smooth principal bundle. Along successive square-zero steps the discrepancy of local trivializations is a cocycle of smooth adjoint sections tensored with the small ideal, killed by fineness. Thus it gives an integrable perturbation with reduction $a_0=c d$ after the fixed central identification. Gauge fixing by $D_0^*$ and solving the coexact equation lift through the nilpotent steps: the complex-linear derivatives on the chosen complements at $a_0$ are small perturbations of $D_0^*D_0$ and $P_0D_0$ and are invertible. The adjoints here are the **fixed** ones, not adjoints of the unknown perturbation. Uniqueness of each complement solution gives the Taylor evaluation of the holomorphic implicit functions. Hence (11) vanishes in $A$ and (12) forces $n_A=0$. No global holomorphic lift to $\mathrm{GL}$ has been assumed. This proves the Artin assertion, and gives the formal assertion by passage to all truncations. For an arbitrary analytic base germ restrict to the Artin quotients of its local ring and apply Krull intersection there. In particular the result includes nonreduced analytic bases, not only maps from reduced disks.

The same **exclusion** holds for any bundle filtered by these same split factors with bundle quotients and the same multiplicities. In a smooth splitting the strictly triangular off-diagonal terms can be made simultaneously small by diagonal weights $c^i$ in filtration order (the $i,j$ term for $i<j$ scales by $c^{j-i}$). Gauge into the fixed slice. The ideal comparison is local throughout its small neighborhood. This observation does not assert the converse lifting result for arbitrary higher towers.

## 9. Full wall attainment and the boundary of the result

For the actual two-level extensions, the smooth family in §6 carries smooth harmonic representatives $d(w)$ in the same corner with $d(0)=d$, by constant dimension. Each has square zero. The projective structures given by $\nabla_w^{0,1}+c d(w)$ are fibrewise integrable and depend smoothly on $w$. Put them into the **frozen** gauge of §8, keeping the central point $t_0=c d$. This yields a smooth function $t_{\rm sm}(w,\bar w)$ satisfying
$$
 K((w,0),t_{\rm sm}(w,\bar w))=0.
$$
This equality does not make the smooth function holomorphic. Its pure holomorphic Taylor series at zero does, however, give a *formal* solution in $\mathbf C[[w]]$ of this finite convergent system, by the product and chain rules. Apply the complex analytic [Artin approximation theorem, e.g. Rond, Thm. 1.2](https://arxiv.org/html/1506.04717v4#S1.Thmlemma2) to the unknown $t-t_0$ with independent variables $w$. There are finitely many equations and unknowns and no nested-variable conditions. We obtain a convergent solution $t_{\rm an}(w)$ with the same constant term. Neither convergence of the original jets nor analytic dependence of the moving Ricci-flat metrics is required.

By §8 the holomorphic Banach-valued function $a((w,0),t_{\rm an}(w))$ solves full vertical integrability. It is smooth spatially and jointly: the fixed gauge and the vertical equation form the elliptic system with first-order part $(D_0^*,D^0_{(w,0)})$, a small perturbation of the injective-symbol Dolbeault gauge system. Its right side is smooth curvature plus the quadratic zero-order term. Elliptic estimates bootstrap one derivative at a time, also after differentiating in the parameters, locally uniformly. In the graph marking use ordinary $\partial_{\bar w}$ horizontally on the pullback smooth principal bundle. The mixed curvature vanishes because the graph coefficients and the perturbation are holomorphic in $w$; the vertical curvature vanishes projectively and horizontal directions commute. The integrable principal $(0,1)$ operator therefore defines a holomorphic projective bundle on the total family. At zero $a=t_0$ by the square-zero corner equation and uniqueness, giving exactly the required central projectivization. This proves the claimed holomorphic wall lift.

It follows in particular that the tangent upper bounds in §5 are attained, and that every Artin base map into the wall has a lift. This is not formal smoothness of the entire forgetful morphism for arbitrary *prescribed* intermediate bundle lifts. The chamber objects gain genuine product-polarization stability directions on the **fixed special pair**; they gain no marked surface directions, even infinitesimally thickened ones. The class $B(E)/(2m)=\Phi$ is algebraic there. Neither matching stability nor the separating one-sided hypothesis of IX.52 follows. The wall retains two rational negative eight-spaces of type $(1,1)$, so this construction and its local deformations do not supply the missing Picard-one degree-two correspondence or an unconditional transport seed.

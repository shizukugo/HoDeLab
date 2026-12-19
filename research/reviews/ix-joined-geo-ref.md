# Independent geometric audit of the joined Kummer kernel

**Verdict on §§1–5.** The minimum scale, the Chern and Ext computations, both fibre semistabilities, and simplicity of the *single* extension check out. I find no substantive repair necessary. In §2 take the negative line explicitly on the ample ray, and in §3 distinguish the two opposite determinant normalizations before dualizing. I give the checks below.

**Additional construction.** For the same completion $\Phi$ and every positive integer $m$ there are algebraic vector bundles of unbounded rank with
$$
  c_1/r=\beta,\qquad B=2m\Phi,\qquad \kappa_3=0
$$
which are slope-semistable on **every fibre in both directions** at the given smooth wall, and are **slope-stable on the product** for an open chamber of *nonmatching* polarizations accumulating at that wall. This works already for the optimal $m=1$. In contrast, the extension in the submitted §§1–5 is never stable at any product polarization. The new construction uses opposite twists of the moving bundle, stable transforms of noninvariant determinants, and links in both orientations. It does not give stability at a matching polarization. I prove a further obstruction for a class of two-level link constructions, not just for the particular choice of arrows.

Throughout, $X,Y$ are the smooth complex projective Kummer surfaces of IX.50, $V$ its rank-two Poincaré lift, $h,k=Mh$ its small rational ample perturbations, $k^2=2h^2$. Use $p_X,p_Y$ for point classes when writing cohomology and $\pi_X,\pi_Y$ for projections. Write $v'=e^{-\beta}v$, $v=\operatorname{ch}\sqrt{\operatorname{td}}$, with the appropriate factor(s) understood, and $\kappa_i(E)=[e^{-c_1(E)/r}\operatorname{ch}(E)]_{2i}$. The symbols $x_i,y_i,K_X,K_Y,\beta_X,\beta_Y$ are those of the joined note. In particular $x_i^2=-2$, $y_i^2=-4$, $2x_i$ and $y_i$ are integral, as is $y_*/2=\frac12\sum_i y_i$. Both frames are orthogonal, and $\Phi x_i=y_i$.

## 1. The multiplier and lattice check

Translation by the nonzero radical element commutes with inversion, preserves the holomorphic two-form, acts trivially on the torus summand and permutes the exceptional curves in eight pairs. The anti-invariant part is precisely the rational kernel by the two character Gram identities of IX.50. Its lattice is primitive. The affine code argument is valid: denominators in the primitive closure divide two by intersection with each individual exceptional curve, evenness forces weights divisible by four, and complements are allowed. A word of weight four would give an integral class of square $-2$ supported rationally on the sixteen curves. By K3 Riemann–Roch one sign would be effective, and orthogonality to the pullback of an ample class on the contracted Kummer surface forces actual support there, impossible with the half coefficients. A new weight-eight word must have distance eight from each hyperplane (distance zero or sixteen would give an old word). Its sign vector is then orthogonal to the entire character basis, including constants. Thus the anti-lattice is the orthogonal sum of eight pair differences of square $-4$, enlarged by the halves prescribed by the dimension-four doubly even affine code on the eight pairs. Its form divided by $-2$ is integral, even and unimodular: determinant $2^8/(2^4)^2=1$. No identification by classification is needed.

For $x_i$ the coefficient column $\chi_u/4$, $J^{\mathsf t}x_i/4$ has coefficients $\chi_{v_0}(b)$ at the two solutions of $H_{\bullet b}=\chi_{u+u_0}$ and zero elsewhere. They have opposite signs. Thus the formula $\Phi=M-\frac12\sum_i x_i\otimes y_i$ gives exactly the indicated map on these eight vectors, and agrees with $M$ on their perpendicular. The invariant exceptional weights in IX.50 make both frames perpendicular to $h,k$ respectively.

For any positive-rank bundle or coherent sheaf with $B=c\Psi$, write $c_1=c_X+c_Y$. Its raw mixed second character is integral, since the cross term of $c_1^2/2$ is $c_X\otimes c_Y$. On the integral $c_X^\perp$ the map $B$ is integral. If $c_X\ne0$, use its primitive part; its pairing is surjective on the unimodular ambient lattice, so the reduction of this perpendicular modulo every prime is a hyperplane. A 21-space in a nondegenerate 22-space is not totally isotropic, including at two. Thus the integral pairings on the perpendicular have gcd one, also clear if $c_X=0$. Pairing $B^\dagger B=2c^2 I$ there gives $2c^2\in\mathbf Z$, hence $c\in\mathbf Z$ for rational $c$.

Modulo the integral target the image of $B-cM$ on the integral source lies in the sum of two finite cyclic groups, from the two determinant products; the integrality of $c$ is important here. The orthogonal projection of the source onto $K_{X,\mathbf Q}$ is $K_X^\vee=\frac12K_X$: restriction of integral functionals is onto by primitivity. The image of $\Psi-M$ is in $K_{Y,\mathbf Q}$, where reduction modulo the ambient target is reduction modulo $K_Y$. In integral bases with the unimodular rescaled forms, $A=\Psi|_{K_X}/2$ satisfies $A^\dagger=\frac12 A^{-1}$. Its dyadic Smith exponents satisfy $a_i+a_{9-i}=-1$ because adjunction preserves the exponents. Exactly four are negative. If $c$ is odd, the image of $cA$ modulo $K_Y$ therefore has dyadic generator number four, incompatible with the preceding bound of two. This proves the claimed optimality for **all completions of this partial map**. It does not assert optimality for arbitrary partial maps or twisted roots.

## 2. Audit of the factors and of the original extension

### Stability, fibre triples and the direct image

For the rank-two existence argument take $L=\mathcal O(-nA)$ for $A$ integral very ample on the specified ray, $n\gg0$. With $P=c_1(\det)-2c_1(L)$ fixed ample, the kernel of the transpose point evaluation on $H^0(P)$ permits residues nonzero at every point: deleting any single point leaves an injective evaluation for a sufficiently large general reduced set $Z$. Local duality and the two-generator resolution of a smooth point give the locally free extension in the note. A saturated destabilizing line after twisting would have positive degree at least $A\cdot P/2$, hence map nontrivially to $I_Z(P)$ and produce a divisor through $Z$ of degree at most $A\cdot P/2$. There are finitely many such divisor classes: irreducibles have square at least $-2$ by adjunction and bounded positive integral degree, so the negative definite perpendicular gives finite possibilities; multiplicities are bounded as well. Each of the finitely many systems is avoided by sufficiently many general points. Untwisting shifts $c_2$ by a fixed integer. For a rank-two determinant $2\beta_X+\delta$, $\delta\in K_X$, the correction to the ordinary last Mukai coordinate is $-\beta_X(2\beta_X+\delta)+\beta_X^2=2$, and likewise on $Y$.

At a free parameter with flat line not of order dividing two, an invariant pulled-back candidate line cannot be either flat summand. A nonzero projection therefore has a nonempty zero divisor, giving strict negativity against the limiting ample class upstairs. The inclusion and the line extend over the omitted codimension-two set there. Downstairs the gap at the rational nef ray is uniform; an upper degree bound at one fixed ample perturbation follows by global generation of a sufficiently positive dual twist. Interpolation gives strict stability of that restriction. Its Euler characteristic is zero by pushforward from the blown-up abelian surface, and $c_1=2\beta_X$, so $v'=(2,0,0)$. All restrictions have this triple by flatness. On the other axis one uses the dual isogeny and obtains the same result.

The product stability input for $V$ uses the analogous strict gap on external candidate lines, since the two Poincaré summands upstairs have nonzero mixed first character. For the assertion on **every** restriction it matters that the metric used is the product of the two Ricci-flat metrics, with positive triples matched by $M$. The trace-free curvature of the Hermite–Einstein connection is rotation-invariant: the class $-\kappa_2(V)$ is invariant and the primitive $(1,1)$ curvature realizes equality in the Kähler wedge-star bound. Explicitly for each real two-form in an orthonormal skew-Hermitian coefficient basis the eigenvalues of wedging with $\omega^2/2$ followed by star in complex dimension four are $-1,1,3$ on primitive $(1,1)$, real $(2,0)+(0,2)$, and the Kähler line. The integrated sum of the wedge pairings is rotation-independent, and the norm is unchanged, so equality persists. Equivalently compare [Buskin, Thm. 5.2 and Rem. 5.5](https://arxiv.org/html/1510.02852v3#S5). Restriction of the trace-free curvature to a factor is anti-self-dual; the harmonic determinant form splits. Hence all restrictions are polystable, including the non-free parameters. The correspondence used here is the bundle case of [Bando–Siu, Thm. 3](https://people.math.harvard.edu/~siu/bando_joint_paper/bando2.jpg).

For nonisomorphic stable bundles of the same slope the two Hom spaces vanish: a nonzero equal-rank map giving a codimension-two discrepancy would already be invertible for bundles, by its determinant. K3 duality kills $\operatorname{Ext}^2$ and the normalized Mukai pairing gives $\operatorname{ext}^1=x\cdot y+rv+su$ with the note's signs. For the stable rank-two $F$ of large charge, no stable summand of $V_y$ is $F$. This gives the two vanishings for every $y$, not just generically.

Here is the direct-image computation, also in the slightly greater generality used below. The normalized tensor of $V$ is
$$
 v'(V)=2-M+p_Xp_Y.
$$
Indeed its normalized second character is $-2p_X-2p_Y-M$; the rank-two opposite roots give odd terms zero and top character $(8+\operatorname{tr}M^\dagger M)/12=(8+28)/12=3$. The Todd adjustment gives $3-2-2+2=1$. Define
$$
 T(F)=R\pi_{Y*}(V^\vee\otimes\pi_X^*F).
$$
For $v'(F)=(r,\delta,-u)$, GRR, with cup product on the first factor, gives
$$
 e^{\beta_Y}v(T(F))=-2u-M\delta+r p_Y.
$$
If only $R^1=A_F$ is present this yields $v'(A_F^\vee)=(2u,-M\delta,-r)$. In particular it is $(2u,0,-2)$ in the submitted argument. The plus sign on $\beta_Y$ **before** dualizing is essential. Leray and projection give $\operatorname{Ext}^1(V,F\boxtimes G)=H^0(A_F\otimes G)$, and the identity for $G=A_F^\vee$ detects every endomorphism acting on the dual factor.

The projected connection argument is valid also for a stable $F$ with $\delta\in K_X$, whenever the two fibre Hom spaces vanish. The residual scalar on $X$ is then the harmonic representative of $\delta/r$, anti-self-dual since $\delta\perp h$. Only the harmonic scalar $-\beta_Y$ on the parameter surface needs local subtraction. After subtraction the joint curvature is invariant. Use the coupled Kähler Dirac formula [Jardim–Leão, §2, (10)](https://arxiv.org/html/0706.0878v2#S2), with the parallel trivialization of the canonical square root on the Ricci-flat K3: the negative kernel is the harmonic $(0,1)$ space, the positive kernel zero. The spin structure and coupled operator along $X$ are unchanged under rotation. In parameter directions the orthogonal projection of the unitary connection has $(0,1)$ operator the direct-image operator: differentiate vertical closed representatives, use anticommutation of the two Dolbeault parts, then take the harmonic representative. The spinor identifications are independent of the parameter. Thus the corrected connection on the direct image is of type $(1,1)$ at every rotation, hence anti-self-dual. Adding back the harmonic scalar gives Hermite–Einstein at the initial structure. This needs no global rational determinant twist and no stability theorem for general direct images.

### The original graph

All products of stable factors in (4) are stable at the product wall by irreducibility of the tensor representation of the two independent Hermite–Einstein holonomy groups. For $P_j$ use its polystable decomposition. The $X$ factors and $Y$ factors distinguish every necessary Hom block by Künneth, with $C$ avoiding all stable constituents of the two direct images. No stable exterior factor can be $V$ because its own centered mixed block is zero. The choice of a common sufficiently large charge for the $G_i,G_0$ and a separate final $w$ is legitimate. For instance $\operatorname{ext}^1(C,A_{F_j}^\vee)=4+2u_jw$ by the same RR calculation, and $\operatorname{ext}^1(F_j,I)=2u_j$. There is no requirement to compose degree-one entries in this single extension.

The two Hom vanishings across the sums imply that an endomorphism preserves the subbundle and is determined by the two diagonal endomorphisms. Intertwining the two independent identity arrows kills the off-diagonal entries of the double $V$ and fixes the entire endomorphism on each $P_j$, not merely its trace. All remaining arrows are nonzero and connect the scalar vertices. The rank check is $\operatorname{rk}U=56$, $\operatorname{rk}W=40+4(u_1+u_2)$. A vector-bundle extension is locally split as modules, hence locally free and exact on every fibre. Each graded restriction is semistable of the common slope there; this also proves semistability for all positive product combinations by testing generic fibres of subsheaves.

For triples $(a,x,-u),(b,y,-v)$ the two deviations are $bx,ay$, the middle entry $x\otimes y$, and the higher odd entries $-vx,-uy$. In (4), $\sum_{G\in\mathcal G}y_G=0$. The last sixteen terms contribute $y_*$ and $\sum_i x_i\otimes y_i$, and no higher odd terms since the charges match and the lines have normalized last coordinate zero. The remaining $I\boxtimes G_{1/2}$ contributes $-y_*$ and no higher odd terms. Thus $c_1/r=\beta$, so that vanishing of the two odd Mukai entries indeed gives $\kappa_3=0$; the raw middle entry is $-2M+\sum_i x_i\otimes y_i=-2\Phi$. The subbundle $F_0\boxtimes C$ has the same reduced determinant at all polarizations. The line-product subbundles of opposite $X$ deviations require all eight perpendicularities for one-sided semistability. Conversely near $h$ these suffice, since the general stable $V_y$ and fixed stable factors remain stable there. Uniformity for the general fibres follows by one global generation bound on the product and the rational slope gap on the stable open. No assertion about all boundary fibres away from $h$ is needed.

## 3. A stability refinement for the linking transform

Write $f:B\to\widehat A$ for the degree-two isogeny, $a,b$ for the nonzero points in $\ker\widehat f,\ker f$, and $\tau_X,\tau_Y$ for the induced translations on the Kummer surfaces. These points are the two radicals by duality of the two-torsion pairing. The transform above has right adjoint $T^R$ with
$$
 T^R T\simeq 1\oplus\tau_X^*,\qquad TT^R\simeq 1\oplus\tau_Y^*.                         \tag{1}
$$
In particular, for a stable rank-two $F$ of large charge and nonzero $\delta\in K_X$, **$A_F$ is stable**, not merely polystable. Indeed $T(F)=A_F[-1]$, and
$$
 \operatorname{End}A_F=\operatorname{End}F\oplus\operatorname{Hom}(F,\tau_X^*F)=\mathbf C
$$
as vector spaces. The two stable bundles have the same slope and different determinants since $\tau_X^*\delta=-\delta$. Apply §2.

Here are the functor and linearization details in (1). With $G=\langle-1\rangle$ and $p_A,q_A$ the blow-down and double quotient of IX.50, set
$$
 P_A=Rp_{A*}q_A^*:D^b(X)\to D^b_G(A),\qquad Q_B=(q_{B*}Lp_B^*(-))^G:D^b_G(B)\to D^b(Y).
$$
$P_A$ is the [Bridgeland–King–Reid equivalence, Thm. 1.2](https://arxiv.org/pdf/math/9908027#page=4): the dimension is two, inversion preserves a trivializing canonical form, and the universal cluster is the blown-up surface (a doubled point specified by its tangent line over each node; see also [Krug–Meachan, §§1–2](https://arxiv.org/html/1402.1651v2#S2)). Likewise $P_B$ is an equivalence. Its right adjoint is $Q_B$ with the extra relative dualizing line $\mathcal O(R_B)$ inserted before $q_{B*}$, by duality for $p_B$. Equivariantly this line is $q_B^*\ell_Y\otimes\mathrm{sgn}$, $\ell_Y=\mathcal O_Y(-2\beta_Y)$: the ramification generator has odd sign in the normal coordinate. Thus $Q_B$ too is an equivalence. Put $\ell_X=\mathcal O_X(-2\beta_X)$.

Let $\mathcal F$ be the usual Poincaré transform $A\to\widehat A$ with the normalized simultaneous inversion linearization. It is an equivalence on equivariant categories: the linearized kernel and its adjoint induce the ordinary adjunction on invariant Hom spaces, and forgetting equivariance detects the unit and counit isomorphisms by [Mukai, Thm. 2.2, as stated in Schnell, §§1–3](https://arxiv.org/html/1905.13287v1#S1). Projection formula and flat base change for the product projections, using the *diagonal* invariants of IX.50, give
$$
 T(F)=\ell_Y\otimes Q_B f^*\mathcal F P_A(F\otimes\ell_X).
$$
Indeed the same formula without the two line twists has kernel $V$; the twists give $V^\vee$ since $\operatorname{rk}V=2$. The only nonequivalence in this expression is $f^*$. On the source of $f$, $f^*f_*=1\oplus t_b^*$ by the two disjoint sheets of the fibre product. On the target, $f_* f^*=1\oplus(-\otimes\mathcal P_a)$, with $\mathcal P_a$ the order-two flat line for $a$. Its sign at zero is positive: inversion fixes both points of $\ker f$. The Poincaré translation identity conjugates tensoring by this line to $t_a^*$; the identity is equivariant since its two linearizations coincide over zero by the rigidification. Both McKay functors commute with the indicated translations by their diagrams, and the two line twists are invariant. This proves (1), including the choice of sign.

## 4. Stable bundles on a nonmatching side of the same wall

I give the construction for $m=1$ first, with new names for the vertices. For a factor bundle put $\overline D=D^\vee\otimes\mathcal O(2\beta_{\rm factor})$, and similarly on the product. This operation reverses the deviation, preserves the normalized last coordinate on a surface, and $\overline V\simeq V$.

Let $d=-2x_1$, $L=\mathcal O_X(d)$ and choose two stable rank-two $F_j$ with
$$
 v'(F_j)=(2,-4d,-u_j),\qquad j=1,2,
$$
with distinct sufficiently large positive integers $u_j$. Define
$$
 F_j^-=F_j\otimes L,\quad F_j^+=\overline{F_j^-},\quad C_1=A_{F_1}^\vee,\quad C_2=\overline{A_{F_2}^\vee}.
$$
The $F_j^\pm$ have deviations $\pm2d$ and equal large charges within each pair. By §§2–3, $C_j$ is stable with $v'(C_j)=(2u_j,0,-2)$. Next set
$$
 z_i=-y_8\ (1\le i\le7),\qquad z_8=-y_*/2+7y_8,\qquad
 g_i^-=z_i,\qquad g_i^+=z_i+y_i.
$$
All are integral, $\sum_i(g_i^++g_i^-)=0$, and $g_i^+-g_i^-=y_i$. Choose stable rank-two $G_i^\pm$ with $v'=(2,g_i^\pm,-v_i)$, using sufficiently large $v_i$ equal within each pair. All existence statements here are the elementary fixed-ray constructions in §2. In particular one does not need lines of deviation $y_i/2$.

Form one extension with **all plus vertices as quotient** and **all minus vertices as subbundle**, using the following pairs:
$$
\begin{array}{c|l}
  V_\pm & V\otimes\pi_X^*L^{\pm1}\\
  P_j^\pm & F_j^\pm\boxtimes C_j\\
  N_{ij}^\pm & D_i^{\mp}\boxtimes C_j\\
  S_i^\pm & D_i^\pm\boxtimes G_i^\pm .
\end{array}
$$
The sign reversal in $N$ is intentional. Use nonzero extension entries on precisely these arrows:
$$
\begin{gathered}
 V_+\to P_1^-,\qquad P_2^+\to V_-,\qquad P_j^+\to P_j^-,\\
 P_j^+\to N_{ij}^-,\qquad N_{ij}^+\to P_j^-,\qquad N_{ij}^+\to N_{ij}^-,\\
 S_i^+\to N_{ij}^-,\qquad N_{ij}^+\to S_i^- .                         \tag{2}
\end{gathered}
$$
The first arrow is the identity of §2 twisted by $L$. The second is the barred dual of that construction for $F_2$. The $X$-only links use the surface Ext formula (in particular $\operatorname{ext}^1(D_i^-,D_i^+)=2$); the last two links use $\operatorname{ext}^1(G_i^+,C_j)=\operatorname{ext}^1(C_j,G_i^-)=4+2u_jv_i$. Thus (2) gives an algebraic vector bundle $E$ of rank $36+40(u_1+u_2)$. The individual vertices are stable at $H=h+k$, all of the same slope, and pairwise nonisomorphic: compare the factor types and ranks, and use the nonzero period block for the two nonexterior vertices.

**Chern classes and fibres.** The pair $V_+,V_-$ contributes $-2M$ to the normalized middle entry and cancels in odd degrees. Each $P$ or $N$ pair has zero $Y$ deviation and opposite $X$ deviations, so no net odd or middle term. The $S$ pairs cancel their $X$ deviations and odd higher components by equal charges and $v'(D_i^\pm)=(1,\pm x_i,0)$. Their $Y$ deviations sum to zero, and their middle entry is $\sum_i x_i\otimes(g_i^+-g_i^-)=\sum_i x_i\otimes y_i$. Consequently $c_1/r=\beta$, $\kappa_3=0$, $B(E)=2\Phi$. The fibre statements of §2 apply without change: all first deviations are perpendicular to the relevant ample vector, and twisting $V$ by a line does not spoil fibre polystability. Thus the bundle is semistable on every wall fibre and for every positive combination of $h,k$.

**A stability test for a single extension.** Let the stable equal-wall-slope vertices of a two-level bundle extension be pairwise nonisomorphic. For a product polarization $H(t)$ through the rational wall, give vertex $D$ weight
$$
 w_D=\operatorname{rk}(D)\left.\frac{d}{dt}\right|_0(\mu_{H(t)}(D)-\mu_{H(t)}(E)),
$$
up to a common positive factor. Suppose the underlying graph is connected and positive numbers can be put on the arrows with outgoing minus incoming sum $w_D$ at every vertex. Then $E$ is stable for all sufficiently small $t>0$.

Indeed a saturated equal-wall-slope subsheaf intersects the subbundle and maps into the quotient with equality in the two semistability bounds. Its intersection and the saturation of its image are sums of vertices: an equal-slope saturated subsheaf of a polystable bundle is a parallel summand (or successively project stable reflexive subobjects to the stable factors). The image differs from its saturation only in codimension at least two, since a divisorial discrepancy would increase the slope. Every selected quotient vertex must have all its targets selected. Otherwise the induced extension from the selected quotient sum to the excluded subbundle sum would split off codimension two, hence everywhere by extending the splitting as a bundle map. Thus a proper nonempty selection has no outgoing edge and has an incoming edge. Its weight sum is strictly negative. Only finitely many resulting determinant/rank tests occur. All originally strict inequalities stay strict uniformly: in each possible rank, the determinant embeds in a fixed sum of positive lines by twisting the dual exterior power. The difference from this upper line is effective, hence pairs nonnegatively against products of nef classes. Interpolate from the rational wall to one nearby ample polarization on the line; the uniform strict wall gap and the uniform upper bounds on mixed terms give the claim. This also gives openness by using finitely many nearby ample generators.

**Actual chamber and weights.** Take
$$
 a=\tfrac12\sum_i x_i,\qquad b=-6\sum_{i=1}^7 y_i-3y_8,\qquad
 H(t)=(h+ta)+(k+tb).
$$
These factor classes are ample for small $|t|$. For a vertex with total first deviations $\Delta_X,\Delta_Y$, divide the slope weight by $3k^2$ to get
$$
 w=(\Delta_X,a)+\tfrac12(\Delta_Y,b).
$$
This uses $k^2=2h^2$ and the zero initial degrees of the deviations. Now $(x_i,a)=-1$, $(d,a)=2$, and $q(y)=(y,b)/2$ has $q(y_i)=12$ for $i\le7$, $q(y_8)=6$. The chosen shifts satisfy $q(g_i^\pm)=\pm q(y_i)/2$. Hence the plus weights are
$$
 w_{V_+}=4,\quad w_{P_j^+}=8u_j,\quad w_{N_{ij}^+}=2u_j,\quad
 w_{S_i^+}=m_i=\begin{cases}4&i\le7,\\1&i=8,\end{cases}
$$
and each minus weight is its negative. Put $\epsilon_1=1$, $\epsilon_2=-1$. Here is a strictly positive flow, with every row referring to actual Ext entries of (2):
$$
\begin{array}{c|c}
 \text{arrow}&\text{amount}\\\hline
 V_+\to P_1^-,\ P_2^+\to V_- &4\ \text{each}\\
 P_j^+\to P_j^- &8u_j-10\\
 P_j^+\to N_{ij}^- &1+\epsilon_j/4\\
 N_{ij}^+\to P_j^- &1-\epsilon_j/4\\
 N_{ij}^+\to N_{ij}^- &2u_j-m_i/2-1\\
 S_i^+\to N_{ij}^- &m_i/2-\epsilon_j/4\\
 N_{ij}^+\to S_i^- &m_i/2+\epsilon_j/4 .
\end{array}                                                           \tag{3}
$$
At each $N$ the two quarter corrections cancel. At the $P$'s the eight quarter corrections give $\pm2$, and the moving arrows provide the remaining four on the indicated side. The $S$ balances follow by summing over $j$. The connected graph and (3) prove actual slope stability and therefore simplicity. In particular the same bundle is stable at polarizations with **both** ample vectors separating by openness and density, but those vectors do not match.

For arbitrary $m$ take $m$ copies of the pattern, replacing $d$ in copy $l$ by $d_l=-2x_1+2(l-1)(x_2-x_3)$; all satisfy $(d_l,a)=2$. Choose all charges $u_{jl}$ distinct and sufficiently large, and $v_{il}$ distinct across copies, still equal within the sign pair. Thus all vertices remain nonisomorphic. For the last two types of arrows in (2), join every copy to every copy at the same $i,j$ and divide the corresponding flow by $m$ on each such arrow. These links exist by exactly the same Künneth calculation. The graph is connected, each balance unchanged, and the sum of the Chern calculations gives $B=2m\Phi$, $\kappa_3=0$, reduced determinant $\beta$. This is one stable extension, not a direct sum of $m$ examples.

## 5. What still cannot be crossed by these links

For the displayed bundles $N_{ij}^-$ and $S_i^-$ are actual saturated subbundles with opposite $X$ deviations, so one-sided $X$ semistability forces $h'\perp K_X$. There is a more general test which also deals with the other side and with changing the arrows.

**Link rule.** For stable exterior vertices whose factor reduced deviations belong to $K_{X,\mathbf Q},K_{Y,\mathbf Q}$, a nonzero first Ext to or from a line twist of $V$ with deviations there must preserve at least one of the two reduced first classes. The same is true between two exterior vertices by Künneth.

To prove the moving case remove the line twist from both entries and, if necessary, use barred duality. Consider $\operatorname{Ext}^1(V,F\boxtimes G)$ with the $X$ deviation $\delta$ of $F$ nonzero. If no $V_y$ has $F$ as summand, the transform is concentrated in degree one; §2 and (1) show that $A_F^\vee$ is stable with zero deviation if nonzero. Hence $\operatorname{Hom}(A_F^\vee,G)\ne0$ forces $G\simeq A_F^\vee$ and zero $Y$ deviation.

The exceptional case does not add arrows. Since $T^R(\mathcal O_y)=V_y[2]$, (1) gives $\dim\operatorname{End}V_y=1+\mathbf1_{\tau_Yy=y}$. The fixed set is finite: off the nodes solve $2z=b$ on the torus and the nodes are permuted in pairs. Thus by polystability the only possible $F$ with nonzero deviation occurring in some $V_y$ is a line in a split fibre. Its complementary line has opposite deviation and equal normalized last coordinate, so both last coordinates are zero. Now $\chi(V_y,F)=0$ for every $y$, and the transform vanishes off that finite set. A perfect complex of amplitude $[0,2]$ supported on finitely many points of a smooth surface has no cohomology in degrees zero or one: locally the first differential is injective and its cokernel has depth at least one, so contains no finite-length submodule. The amplitude here follows from the bundle kernel, flatness and surface fibre dimension. Thus there is no first Ext in this case either.

**Two-level obstruction.** Allow any two-level extension with these exterior vertices and twists of $V$, with no moving-to-moving arrow changing both reduced classes. Include repetitions if desired. Assume $B(E)=c\Psi$ with $\Psi$ a full multiplier-two completion of $M$; $c>0$ is necessarily the number of moving vertices by the period. For arbitrary real ample $h',k'$ write $p_i,q_i$ for the pairings of the vertex's reduced first classes **minus the total reduced first classes** with $h',k'$, respectively, and $r_i$ for its rank. Then
$$
 \sum_i r_i p_i q_i=c\big((M-\Psi)h',k'\big).                       \tag{4}
$$
Indeed the centered block of each exterior vertex is zero and that of each moving vertex is $M$; the correction to additivity is minus the covariance of the two reduced classes.

If $E$ is semistable for $h'+k'$, the left side of (4) is **nonpositive**. To see this, put $P_i=k'^2 p_i$, $Q_i=h'^2 q_i$, $s_i=P_i+Q_i$. Sources have $s_i\ge0$ as quotients, targets $s_i\le0$ as subbundles. Every arrow-closed vertex set gives a subbundle: pull back to the selected quotient sum, then split the pushout to the excluded target sum, whose extension entries are zero. Thus $\sum r_i s_i\theta_i\le0$ for any real labels nondecreasing along arrows, by taking upper level sets and using $\sum r_i s_i=0$. For $s_i\ne0$ choose $\theta_i=P_iQ_i/s_i$. On an edge with fixed $Q$, the formula $\theta=Q-Q^2/s$ gives the required ordering, and similarly for fixed $P$. Give zero-weight sources very low labels and zero-weight targets very high labels. Since $P_iQ_i=-P_i^2\le0$ at zero weight, the claim follows. At matching $k'=t\Psi h'$, $t>0$, the right side of (4) equals $-2ct(h'_{K_X})^2$, strictly positive unless $h'\perp K_X$. Hence this whole class of links cannot give semistability at a separating matching ray.

For one-sided $X$ semistability use $s_i=p_i$ alone. An edge preserving $p$ now has both endpoint weights zero; all edges with two nonzero weights preserve $q$. Apply the same level-set argument with labels $q_i$ and then $-q_i$ on nonzero weights, again extending by extreme labels at zero. This forces (4) to vanish for **every** $k'$, hence $h'\perp K_X$. Exchanging the factors gives the one-sided $Y$ conclusion $k'\perp K_Y$. The hypotheses include both the submitted graph and §4 above.

The sign test is conditional on the two-level geometry and the link rule; it does not assert an obstruction to arbitrary bundles, higher towers or ramified deformations. The stable chamber constructed here proves that product stability *elsewhere* is compatible with the optimal mixed block, all wall fibre semistabilities and vanishing normalized third character. It does not provide the matching stable seed of IX.52 or a transported class on the Picard-one double plane.

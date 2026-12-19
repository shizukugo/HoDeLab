# Directed squares: arrow and chamber audit, a scalar defect formula, and two simultaneous exact directions

I use the actual Kummer bundle and wall of IX.50, IX.58 and the Dirac fusion note. The letter $K$ on either surface means the negative eight-lattice. Write $\langle\ ,\ \rangle=-(\ ,\ )$ there; transposes of maps to these spaces below use this **positive** form unless explicitly using the half-scaled $E_8$ coordinates. Thus $-x\otimes y$ as a cup-product operator on $K$ means $z\mapsto\langle x,z\rangle y$. All slope tests are for bundles over $\mathbf C$.

**Conclusions.** The arrows, obstruction cancellation, chamber, centering and strict estimate in §§1–3 of the directed square are correct. There is a useful strict *directional* estimate for every scalar common-top array, proved below without matrix balancing. It does not bound all singular values. In fact a **single** $V$, with scalar middle multiplicities, gives a stable-on-both-general-fibres example with two additional singular values **exactly** $\sqrt2$ and a third tending to $\sqrt2$ from below. I also checked the multiple-top grid with seven exact directions; the construction works, and its period scale can be taken to be four by a small incidence change.

## 1. The two actual arrows and the lift

Use the wall normalization $v'(F)=(a,x,-u)$, $v'(G)=(b,y,-v)$ with $u,v>0$ and $x,y\ne0$. The positive transforms $L=\mathcal D_XF$, $H=\mathcal D_YG$ are stable of triples $(2u,0,-a),(2v,0,-b)$ by fusion: the nonzero-deviation vertices are leaves. This is the only stability input about the transforms needed here. In particular neither $L\simeq G$ nor $H\simeq F$ is possible. The positive-charge Hom vanishings against all the restrictions of $V$ give base change in degree one and no other direct images. Projection formula gives natural identifications
$$
 \operatorname{Ext}^{i+1}(V,F\boxtimes A)=\operatorname{Ext}^i_Y(L,A),\qquad
 \operatorname{Ext}^{i+1}(V,B\boxtimes G)=\operatorname{Ext}^i_X(H,B).
$$
In the first formula $Rp_{Y*}(V^\vee\otimes p_X^*F)=L^\vee[-1]$, not $L[-1]$. In particular the links to $P=F\boxtimes L$, $Q=H\boxtimes G$ are scalar identities in these descriptions. Künneth gives $\operatorname{Ext}^1(P,R)=\operatorname{Ext}^1_Y(L,G)$, $\operatorname{Ext}^1(Q,R)=\operatorname{Ext}^1_X(H,F)$ for $R=F\boxtimes G$; the other Künneth terms vanish by Hom. Naturality in a degree-one morphism, or composition in the derived projection formula, identifies composition with the chosen link with an isomorphism onto $W=\operatorname{Ext}^2(V,R)$. Any shift sign is absorbed by using these actual composition maps to identify the spaces. Both surface pairings are $D=ab+2uv$; also $\operatorname{Ext}^1(V,R)=0$.

Choose the first entries independent and the second entries by the negative of their images in $W$. If $A$ is the middle extension of $P\oplus Q$ by $R^r$, the connecting map to $\operatorname{Ext}^2(V,R^r)$ sends the pair of top links to the **sum** of these images in each coordinate. It vanishes; exactness lifts the pair uniquely in $\operatorname{Ext}^1(V,A)$. These two ordinary extensions of locally free sheaves are locally free. There is no extra cubic relation required by this construction. With several pairs the same calculation takes place in the direct sum over bottom coordinates. If the bottom entries in one pair are dependent, the common annihilating coordinate can be changed to a split-off bottom summand: the lift has no component there by the first-Ext vanishing. Such a summand precludes strict fibre stability.

## 2. Chamber test for scalar arrays

Take one $V$, one $P_i$ per $F_i$, one $Q_j$ per $G_j$, bottom multiplicities $R=(r_{ij})$ with $0\le r_{ij}\le a_i b_j+2u_i v_j$, and the independent entries just described. Write $a,u,b,v$ for the four column vectors of ranks and charges and $X,Y$ for the matrices whose columns are $x_i,y_j$ (not the names of the surfaces in matrix formulas). Set
$$
 A=2u+Rb,\qquad B=2v+R^Ta,\qquad
 n=2+2a^Tu+2b^Tv+a^TRb,\qquad C=R-AB^T/n.
$$
Thus $XA,YB$ are the first deviations; the additional operator in $B(E)-M$ on the negative spaces is $YC^TX^T$. This follows by first removing the common exponential: only the bottom gives the raw mixed correction $\sum r_{ij}x_i\otimes y_j$, and the actual centering adds $(XA)\otimes(YB)/n$ to its negative.

For an $X$ perturbation $h=h_0+\epsilon z$ with $z\in K_{X,\mathbf R}$, $\epsilon>0$, put
$$
 d=\langle XA,z\rangle/n,\quad c=X^Tz-ad,\quad t=R^Tc-2vd=C^TX^Tz.                     \tag{1}
$$
A component of the perturbation perpendicular to $K_X$ does not affect the weight calculation. For distinct types $F_i$ and distinct types $H_j$, the exact strict chamber test sufficiently near the wall is
$$ d>0,\qquad c_i>0\ \text{for every }i,\qquad t_j>0\ \text{for every }j.                 \tag{2} $$
On $Y$ interchange the sides and transpose $R$.

Indeed, over a general $s\in Y$, $V_s$ is stable. One can also deduce this here from wall polystability: on the open abelian cover the two flat lines are distinct opposites, and a line summand pulled back from the Kummer surface would extend to an inversion-invariant summand, impossible. The types $V_s,H_j$ differ by charge and the $F_i$ have nonzero deviations. In the top links, the map on the dual of the $P_i$ multiplicity is the base-change isomorphism $(L_i)_s^*\to\operatorname{Ext}^1_X(V_s,F_i)$. The map on $(G_j)_s^*$ is the dual on fibres of a nonzero projection $\mathcal D_X H_j\to G_j$, a split epimorphism by polystability; hence it is injective. This latter assertion uses the **other** projection formula for the same class, not just its nonvanishing. In the lower extension the $P_i$ entries restrict to zero, and the $Q_j$ entries are the independent surface classes in $\operatorname{Ext}^1_X(H_j,F_i)$ tensored with the identity on $(G_j)_s$.

A subsheaf at equal wall slope has graded images of equal slope: saturating each image in its layer can only increase degree and none can exceed the common slope. Consequently there is no divisorial discrepancy, and the saturated images are parallel summands by the equality case in a polystable bundle. On the surface the images agree with these summands away from finitely many points. On either adjacent pair the extension restricted to the selected upper summand and projected to the unselected lower quotient splits there by the subobject. The splitting extends by Hartogs for bundle maps. This argument uses the induced filtration on the subsheaf; repeated copies of $F_i$ in *different* layers need not have been split compatibly beforehand.

Thus selecting $V_s$ forces the full middle by both injections and then the entire bottom. Without $V_s$, a selection $H_j\otimes U_j$ forces in each $F_i$ multiplicity the summand $U_j\otimes\mathbf C^{r_{ij}}$ by applying the dual coordinate functionals of the independent entries. For different $j$ these required spaces are in separate direct summands even if the actual selected space mixes them. In units of $\epsilon$ the respective weights of $V_s,F_i,H_j$ are $2d,-c_i,2v_jd$. The forced bottom makes the latter net weight at most $-t_j$ per selected copy. This proves strictness of every nonempty proper wall-equality test under (2). Conversely $V_s$ is a quotient, the $P_i$ split in the lower extension on this fibre, and a $Q_j$ with all its incident bottom summands is a subextension with bundle quotient. These give the three necessary signs. For simultaneous strictness repeated $F_i$ types are impossible: the identical $P_i$ projections of the top links are proportional, so a nonzero combination gives a quotient of the entire fibre onto a copy of $F_i$ (project from the quotient by the bottom, then split the annihilated link). This contradicts $c_i>0$. Likewise for repeated $G_j$. Opposite deviations are excluded by the signs, so fusion also excludes repeated $L_i$ or $H_j$.

For strictly smaller wall slopes the uniform determinant argument works for real rays: for each rank embed the exterior power of the fibre bundle in a sum of fixed positive lines by relative generation of its twisted dual. The determinant of any candidate then differs from this upper class by an effective class. Competition in a small neighborhood bounds its wall degree by comparison of ample classes. Pairing with a basis of nearby ample classes gives finitely many integral numerical possibilities. This excludes all strictly smaller competitors uniformly after shrinking. The same finite-class argument gives openness at each strict perturbed choice. All fibres are semistable at the wall by the original filtration and polystability of the restrictions of $V$. On the product, restrict each saturated test over the two flat opens; the two degree differences enter with strictly positive coefficients.

For a single pair, $c=(2+2bv)d/(2u+rb)$ and $rc-2vd=2(r-2uv)d/(2u+rb)$. Thus precisely $r>2uv$ in the indicated half-chamber works. For $s=r-2uv$,
$$ C=2s/n,\qquad n=2(1+au)(1+bv)+abs. $$
With $P_0=(1+au)(1+bv)$ the extra singular value is at most $4s\sqrt{P_0}/(2P_0+abs)$, increasing up to $s=ab$. The endpoint is at most $\sqrt2$ by AM–GM. Equality requires both factors spherical and $a^2b^2=2P_0$. Spherical even rank is excluded by $x\in K_X$ then having square divisible by four, and likewise on $Y$. Two odd ranks contradict the arithmetic equality. This checks the strict bound independently of any calibration theorem.

## 3. A scalar sum of defects and its equality case

Put
$$ S_X=2I+au^T+ua^T-X^TX,\quad S_Y=2I+bv^T+vb^T-Y^TY,\quad T=ab^T+2uv^T-R. $$
These are entrywise nonnegative: $S_X,S_Y$ are the surface first-Ext dimensions (diagonal included), and $T$ records unused dimensions of the composition spaces. For any $z$ and (1), write $q=Yt$. Then
$$
 |z|^2-\tfrac12|q|^2
 =|z-Xc|^2+c^TS_Xc+\tfrac12t^TS_Yt+c^TTt.                       \tag{3}
$$
Indeed $A^Tc=2(1+b^Tv)d$, so $m_0=b^Tt=2(d-u^Tc)$ and $t=b(a^Tc)-m_0v-T^Tc$. Expansion gives
$$
 |z-Xc|^2=|z|^2-m_0 a^Tc-c^TS_Xc,\qquad
 |Yt|^2/2=m_0 a^Tc-c^TTt-t^TS_Yt/2.
$$
The right side of (3) is nonnegative in the closed sign cone; in the strict cone it is **strictly positive**. Here is a proof of strictness that does not rely on individual odd-rank parity after summation.

Use the quarter-character frame $z_1,\ldots,z_8$ of IX.58, orthonormal for $\langle\ ,\ \rangle/2$. In these coordinates $K$ is $D_8\cup((1/2,\ldots,1/2)+D_8)$ after a possible sign change, with $D_8$ the integral vectors of even sum. Indeed $z_i\pm z_j,2z_i$ are integral, giving $D_8$ of index two in the even unimodular lattice; the extra coset is a spinor coset, as the odd integral coset is not even. Its covering radius is at most one in this scaled metric: let $t_i\in[0,1/2]$ be the distances to the nearest integers. Correcting parity on a largest error gives squared distance at most $\sum t_i^2+1-2\max t_i$. If this exceeds one then $\sum t_i>2$. Half-integer rounding and parity correction now cost at most $\sum(1/2-t_i)^2+2\min t_i\le1$.

Consequently **all wall-stable spherical bundles here are lines**. In fact for a spherical $(a,x,-u)$ of rank $a>1$, compare with every wall line of class $\beta+w$, $w\in z_1+K$. Its charge is $|w|^2/2-1$. The two Hom vanishings and $|x|^2=2+2au$ give $|x/a-w|^2\ge 2+2/a^2$, contradicting the covering bound in the unscaled metric.

If (3) vanished under (2), every $S_X,S_Y,T$ entry would be zero and $z=Xc$. In particular all ranks would be one. More explicitly put $g=1+a^Tu$, $h'=1+b^Tv$, $L=a^Ta$, $J=b^Tb$. From $X^TXc=ad+c$ one gets $c=(m_0/2)a-(a^Tc)u$, whence $g(a^Tc)=m_0 L/2$. From $t=b(a^Tc)-m_0v$ one gets $h'm_0=J(a^Tc)$. Thus $LJ=2gh'$, impossible since for lines of positive charge $g>L$ and $h'>J$. Even before the line argument, maximal entries $T=0$ alone give the rank-at-most-one formula
$$ C=\frac2n(ga-Lu)(h'b-Jv)^T. $$
In particular an exactly calibrated extra direction cannot itself lie in the strict chamber. The next construction shows why this is not a statement about the spectrum on the entire negative space.

## 4. One moving copy, two exact new directions, a third asymptotically exact

This construction has period scale **one**. Work in the two orthonormal quarter-character coordinate systems just used; write $e_1$ for the first coordinate vector on either surface. Use different letters $J_X,J_Y$ for the following eight-by-two matrices, whose columns are displayed:
$$
\begin{aligned}
 J_X&=\left[\tfrac12(1,1,1,1,-1,-1,-1,-1),\ (1,1,-1,0,-1,0,0,0)\right],\\
 J_Y&=\left[\tfrac12(1,1,-1,-1,1,1,1,1),\ \tfrac12(1,1,-1,-1,3,-1,-1,-1)\right].
\end{aligned}
$$
They have integral lattice columns and common Gram $H=\left(\begin{smallmatrix}2&1\\1&4\end{smallmatrix}\right)$ for the half-scaled form. Set
$$ p=\tfrac14(1,1,1,1,1,1,1,1),\qquad q=\tfrac12(1,1,1,1,0,0,0,0). $$
Then $p\perp J_X$, $q\perp J_Y$, $2p,2q$ are integral lattice vectors, and $|p|^2=1$, $|q|^2=2$ in the original form. Also $|e_1-p|^2=|e_1-q|^2=2$ on the respective sides. The projections of $e_1$ to the two column planes have coordinates
$$ \delta_X=(2,3)^T/14,\qquad \delta_Y=(3,1)^T/14 $$
since $H\delta_X=(1/2,1)^T$, $H\delta_Y=(1/2,1/2)^T$.

Take $m=14$ rows and columns. Let the row labels $\alpha_i$ be the first and second coordinate vectors of $\mathbf Z^2$ and zero, with multiplicities $2,3,9$, and the column labels $\eta_j$ the same three vectors with multiplicities $3,1,10$. For large **odd** $a,b$ use pairwise nonisomorphic stable wall bundles of deviations
$$ x_i=e_1+(a-1)p-J_X\alpha_i,\qquad y_j=e_1+(b-1)q-J_Y\eta_j, $$
and common charges $u=C_X+(a-1)/2$, $v=C_Y+b-1$ with fixed large integers $C_X,C_Y$.

**Existence, including odd ranks.** In normalization $\beta_X+p$ the desired deviations are $e_1-p-J_X\alpha_i$ and the last coordinate is $-C_X$; on $Y$ use $\beta_Y+q$ analogously. The rank-three determinants are integral, for instance $3\beta_X+e_1+2p-J_X\alpha_i$. Returning to $\beta$ gives exactly the displayed charges, so the last-coordinate choices are integral.

For a fixed determinant $D$ at a real ample wall there are stable rank-three bundles with all sufficiently high second Chern classes. Choose a sufficiently negative line $L$ with $A=D-3L$ ample, in additive notation. Take two disjoint large general point sets $Z_1,Z_2$ and form
$$ 0\longrightarrow\mathcal O^2\longrightarrow F(-L)\longrightarrow I_{Z_1\cup Z_2}(A)\longrightarrow0. $$
Choose the local residues at $Z_i$ nonzero along the $i$-th basis vector. This is possible separately on each set by the annihilator of the evaluation of $H^0(A)$, as in IX.58: deletion of any one point still gives injective evaluation. The local two-generator resolution of a point gives a free middle module, with the $i$-th section vanishing in the fibre at each point of $Z_i$. A destabilizing rank-one subsheaf would give a divisor through the whole set of degree at most $2\deg A/3$. A destabilizing saturated rank-two subsheaf gives a map to a line of degree at most $\deg A/3$ by double-dualizing the quotient. It cannot factor through $I_Z(A)$, and each nonzero component on $\mathcal O^2$ would give a divisor through its own $Z_i$ of that bounded degree. All these systems are excluded by general points, using boundedness of effective integral classes of bounded real ample degree. Vary the total number of points.

Relative to $\beta+p$, the two wall lines $\beta+e_1$, $\beta+2p-e_1$ have opposite deviations of square $-2$ and zero last coordinate; similarly for $q$. Their first Ext has dimension two. Smoothing the pair by the star lemma of the directed square gives stable rank-two isotropic types with zero deviation in this normalization. Use $(a-3)/2$ distinct such types with the rank-three center: the pairing at every edge is $2C_X$. The same smoothing gives the desired rank $a$, and likewise $b$. There are enough nonisomorphic choices even for repeated numerical labels: these stable bundles have positive-dimensional deformation spaces since the Mukai square is $2aC_X-|e_1-p-J_X\alpha_i|^2$ on $X$ and analogously on $Y$; the trace-free obstruction vanishes on a K3, and stability is open. A nonzero Kodaira–Spencer family of stable types cannot be isotrivial by relative Hom and evaluation. All resulting bundles are algebraic by GAGA.

**Incidences and chamber.** Choose a nonnegative integral $14\times14$ matrix $S$ of row and column sums nine, with group totals in the three indicated row and column groups
$$ \begin{pmatrix}4&1&13\\6&2&19\\17&6&58\end{pmatrix}. $$
Existence follows by giving each row and column nine units, distributing the units in each group according to these totals, and pairing them within each block. In particular every entry is at most nine. Take
$$ r_{ij}=2uv+ab-9+S_{ij},\quad L_0=m(ab-9)+9,\quad K_0=2muv+L_0. $$
All entries are allowed by the actual Ext dimensions, and the common row and column sum is $K_0$. The means $\bar x=e_1+(a-1)p-J_X\delta_X$ and $\bar y=e_1+(b-1)q-J_Y\delta_Y$ are perpendicular to the respective contrast planes. In particular opposite deviations are impossible; the partners are distinct by fusion. All $x_i$ have equal positive pairing $|\bar x|^2$ with $\bar x$, and similarly for $\bar y$. At $z=\bar x$, (1) gives
$$ d=|\bar x|^2m(2u+bK_0)/n,\qquad c_i=|\bar x|^2(2+2mbv)/n,\qquad t_j=2|\bar x|^2 L_0/n>0. $$
The same calculation holds on $Y$. Thus the single-top extension is strictly stable on both general fibres in open chambers, which individually admit separating rays. It is stable for positive product combinations.

**Exact block.** Write $J_{X,i},J_{Y,j}$ for the two columns of the plane matrices. The rank is $n=2(1+mau)(1+mbv)+mab L_0$. Equal row and column sums separate the centered tensor into its mean and its contrast. More precisely
$$
 B(E)=M-\sum_{i,j=1}^2 P_{ij}J_{X,i}\otimes J_{Y,j}-\frac{2m L_0}{n}\bar x\otimes\bar y,
 \qquad P=\begin{pmatrix}4&1\\6&2\end{pmatrix}-9m\delta_X\delta_Y^T
 =\frac1{14}\begin{pmatrix}2&-4\\3&1\end{pmatrix}.
$$
The contrast map in the two plane bases is $2P^TH=\left(\begin{smallmatrix}1&2\\-1&0\end{smallmatrix}\right)$, whose transpose times $H$ times itself is $2H$. This is an exact multiplier-two similarity, not merely one vector with the right length. The mean term has nonzero singular value $2m L_0|\bar x||\bar y|/n$. Since
$$ |\bar x|^2=a^2-a+10/7,\qquad |\bar y|^2=2b^2-2b+12/7, $$
this is strictly below $\sqrt2$ for $a,b\ge3$ and tends to $\sqrt2$ as both grow (take $C_X,C_Y$ large and fixed). The total mixed map has rank 17, is exact on a rational 16-space including the original fourteen-space, and vanishes on the remaining orthogonal five-space. Its exact new two-plane is not a strict opening chamber: the strict test uses the mean. In particular this is not an equality example at a separating ray.

## 5. Independent check of the seven-direction grid

For the grid with $N=16$, the choices (3) there have integral rank-two starting determinants in the shifted normalizations: $2(\beta+p)+2e p_i$ and $2(\beta+q)+2f q_j$. The shifts back give $u=a/2+C_X$, $v=b+C_Y$ by perpendicularity. The common constants can be made large for the finite list by the rank-two point construction, and the shifted isotropic types do exist by the two-line smoothing. For the exceptional-difference frame, prescribe the one or two needed signs of the quarter-character on the relevant pair labels; affine characters and their negatives allow these signs. The two opposite deviations relative to the shift then have square $-2$. The star with a high-charge center has edge dimensions $2C_X$ or $2C_Y$, as asserted. No two distinct indices can have the same partner, since their common nonzero mean component excludes opposite deviations.

For clarity, the analytic star input used here and in §4 is valid at the wall itself. In the Dolbeault slice the only obstruction coordinates are the diagonal traces with total zero by Serre duality and graded cyclicity. Choosing a nonzero orthogonal pair of classes on every edge kills the quadratic term; varying one reverse class per edge gives the independent differences of diagonal traces. The holomorphic implicit function theorem after division by the square of the arc parameter therefore gives an actual arc with all directed first-order edges nonzero. To see stability rather than simplicity, finitely many potentially destabilizing determinants suffice by the same uniform generation bound. The projectivized incidence of decomposable exterior sections is proper over the disc (use a finite complex computing fibre cohomology in nonnegative degrees and the closed Plücker equations). An accumulating failure would give an analytic arc of such sections over a ramified parameter. At the central equal-slope fibre saturation is a sum of selected stable summands, with no divisorial correction; the section is its determinant inclusion up to a constant, hence nowhere zero. The arc gives actual subbundles nearby. In graph coordinates the terms below the ramification order vanish by Hom-orthogonality; at that order an outgoing Kodaira–Spencer edge must be a coboundary. The bidirected connected star precludes this. These arguments also give infinitely many nearby stable isotropic types from the two-dimensional unobstructed deformation germ.

For the actual grid tensors $T:U\otimes W^*\twoheadrightarrow Z$, the kernel has dimension $15,16$ or $17$. The rank-deficient tensors have codimension $D-N+1$, so when this is at least 17 a general projectivized kernel avoids their projectivization, including at equality of the dimension bound. Both surface composition identifications in §1 are isomorphisms on the entire $W$ slot. Hence using $T$ and $-T$ gives actual cancellation after the identity top arrows; the tensor is not just a choice of dimensions.

For a subspace $S\subset B_0\otimes U$, filter $B_0$ by a complete flag and intersect $S$ with the induced filtration. Each associated graded piece embeds in $U$. The corresponding graded image of $(1\otimes T)(S\otimes W^*)$ contains the image of that piece tensored with $W^*$. On a proper piece this last map is injective by the support condition, and on $U$ it is surjective. This proves the claimed lower bound $\dim Z\,\dim S/N$, strictly for $S=B_0\otimes U'$ with $B_0\ne0$ and $0<\dim U'<N$ since the kernels are nonzero.

On an $X$-fibre the top $U'$ of dimension $z$ forces all the indicated coefficient subspaces in the middle by the two injections of §2, so $f_I\ge2uz$, $s_J\ge bz$. For each $I$ the forced bottom spaces from distinct $J$ contribute additively in the direct sum of $(G_J)_s\otimes Z_{IJ}$. They need not exhaust the selected subspace. Thus the selection weight is bounded by
$$ 2dz-c\sum_I f_I+(2vd-cmr)\sum_J s_J. $$
The column sums give exactly this coefficient, and $cmr-2vd=2t'a m(r-2uv)/n>0$ in the grid notation. Substituting the lower multiplicities gives zero by total weight. For $0<z<N$ either a middle bound is strict or all $s_J=bz$ and the strict tensor bound applies. For $z=0,N$ equality requires respectively the zero or the entire rank. On $Y$ the row sums give the same proof, with $2bt''$ replacing $at'$ as the common absolute deviation degree, and the sides exchanged. The uniform determinant and all-fibre arguments in §2 apply unchanged. This proves actual strict stability near the two indicated rays. The mixed coefficient $16/N$ for each contrast follows from the two signed differences, each four times its frame vector. The mean coefficient in (6) follows from the same scalar row-sum centering as §4. Rational invertibility on the two divisor spaces makes the separating-eigenray property invariant under the two proposed image maps by conjugation. There is no need to assume the central perturbed rays themselves separating.

**Smaller scale variant.** One can instead use $N=4$, adding a zero-contrast index $0$ on each side with deviations $ap,bq$, so $m=15$. These stable types come from the same star construction. Keep $D=ab+2uv$, put $r=D-2$, and use
$$ l_{IJ}=4r+S_{IJ},\qquad S=\sum_{i=2}^8 (e_{i,+}-e_0)(e_{i,+}-e_0)^T $$
where the two coordinate systems label the two sides. The row and column sums of $S$ vanish. Its largest entry is seven, its smallest $-1$; the kernels now have dimensions $8-S_{IJ}$ between one and nine. The same support avoidance and strict tests work for large ranks. The contrast tensor before division by four is $\sum_{i=2}^8 (2p_i)\otimes(2q_i)$, so it is exactly the desired tensor after division. The mean formula uses $m=15$ and $ab-2$ instead of $ab-1$, again strictly subcalibrated with limit one. This is a sufficient scale, not an assertion of minimality.

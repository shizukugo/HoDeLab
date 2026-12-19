# Referee report: the diagonal abelian lift, and a rank-four non-graph near-seed

**Verdict.** The tensor and two-step extension obstructions in `ix-abelian-kernel.md` survive the checks below, with their stated hypotheses. Matching is essential. There is a **rank-four, slope-stable, inversion-linearized, non-semihomogeneous bundle on an abelian fourfold satisfying both full numerical equations**, but its stability polarization is not a product. Its rank-eight Kummer lift has a full multiplier-two correspondence after division by two and admits matching ample rays. The lift is nevertheless unstable at **every** polarization, and even its Azumaya algebra has a local obstruction to moving to Picard-zero pairs. This is an actual bundle and a full class on the special pair, **not** a stable transport seed or a cycle on the degree-two Picard-one target.

Two additional results are useful for the obstruction side: a fourth-moment proof bypasses the fractional pivot calculation entirely for two or more mixed nonflat factors, and a partial Yang–Mills argument removes the split-relative-twist assumption in the complementary quaternionic extension case.

## 1. Conventions and the diagonal calculation

Use simultaneous inversion $\iota$ on $X=A\times B$, $\sigma=(-1,1)$, and the product blow-down $p$ and product of ramified double covers $q$ from `ix-kummer-seed.md`, §1. Write $V(W)=(q_*p^*W)^{\iota=1}$; a common exceptional line twist upstairs is allowed. Write $c_1(W)=\alpha+u+\beta$, $r=\operatorname{rk}W$, $\gamma=\operatorname{ch}_2(W)_{22}$, and $t_{ab}=\operatorname{Tr}(\iota|W_{a,b})$. The first index is a **row**, and correspondences contract against the **first** factor. With $\kappa_2=\operatorname{ch}_2-c_1^2/(2r)$, the two maps of $-\kappa_2(V(W))_{22}$ in the coordinates $j_A,j_B$ and the exceptional bases are
$$
 M=-\gamma+\alpha\otimes\beta/r=-\kappa_2(W)_{22}-u^2/(2r),\qquad t^{\mathsf t}/4.
$$
Indeed $q_i^*j_i=2p_i^*$ on degree two. On the free locus the pullback is $W\oplus\sigma^*W$, giving the first tensor with coefficient $1/2$ before contraction with the doubled form. On an exceptional rectangle the plus character gives the graded lines $(0,0),(1,1)$ and the minus character $(1,0),(0,1)$, where the entries denote bidegrees. Thus the integrated second character is $(r+t_{ab})/2$, the centering is $r/2$, and the tensor coefficient for $+\kappa_2$ is $t_{ab}/8$. Contraction against $e_a^2=-2$ accounts for both sign and transpose. Along a single exceptional curve the two graded pieces have equal rank and equal torus first class on the other side: on its free cover each pulls back to the same bundle restricted at the node. This kills the centered cross blocks. The common exceptional twist changes the rectangular signs by row and column parities; the ordinary first-class shifts **per rank** are common to all inputs with that twist. In particular the untwisted first class is $j_A\alpha+j_B\beta-(r/2)(\sum e_a+\sum f_b)$, and the lift has rank $2r$.

The numerical equations are $M^\dagger M=\mu I_6$, $tt^{\mathsf t}=16\mu I_{16}$. The distinction between $-\kappa_2(W)_{22}$ and $M$ is indispensable. The example below is one way to see the distinction concretely.

## 2. A positive full numerical example away from the matching chamber

Let $E'\xrightarrow{\phi} E$ be an elliptic degree-two isogeny. Let $D$ be an elliptic curve with an automorphism $\zeta$ of order three fixing zero; $1+\zeta$ has degree one and $1-\zeta$ has degree three. Put $A=E\times D$, $B=E'\times D$, identifying elliptic curves with their duals by their principal polarizations. Write $x,z$ for the respective point-divisor classes on $A$ and $y,w$ for those on $B$, pulled to products as needed. Let $P_1,P_2$ be the normalized Poincaré lines for
$$
 h_1=\phi\times 1,\qquad h_2=\phi\times\zeta:B\longrightarrow\widehat A.
$$
Use their simultaneous inversion lifts normalized at zero. Their signs are the binary pairing matrices $H_i(a,b)=\langle a,h_i(b)\rangle_2$. The left and right radicals $K_A,K_B$ are common to both, of order two, in the $E,E'$ coordinates. Choose flat two-torsion lines $C,C'$ on $E,E'$ with normalized inversion characters $\chi,\chi'$ nontrivial on these radicals. Such characters exist by the perfect pairing. For even $a,b$ write $N(a,b)=\mathcal O_E(a[0])\boxtimes\mathcal O_{E'}(b[0])$ pulled to $X$, with signs everywhere $+1$ by taking even powers. Set
$$
 L_1=P_1 N(2,10),\qquad L_2=P_1 N(8,2),\qquad L_3=P_2(C\boxtimes C'),
 \qquad U=L_1\oplus L_2,\quad Q=L_3^{\oplus2}.
$$
Take the same character on both copies of $L_3$. We construct an equivariant extension
$$
 0\longrightarrow U\longrightarrow W\longrightarrow Q\longrightarrow0. \tag{A}
$$

### The two blocks

Write $M_i=-c_1(P_i)^2/2$ as operators. Additivity, $\alpha=10x$, $\beta=12y$, and $2\cdot10+8\cdot2=36$ give
$$
 M=2(M_1+M_2)-6x\otimes y,\qquad
 t=2(H_1+J),\qquad J_{ab}=\chi(a)H_2(a,b)\chi'(b).
$$
Here $x\otimes y$ maps $z$ to $y$ and kills $x$. Both $M_i$ send $x\mapsto w$, $z\mapsto 2y$ by the elliptic Poincaré half-square formula. Hence $M/2$ sends $x\mapsto 2w$, $z\mapsto y$. On $H^1(E)\otimes H^1(D)$ only the cross term between the two elliptic Poincaré classes contributes; it is linear in the map on the second elliptic coordinate. There $M/2$ agrees with the Poincaré operator for $\phi\times(1+\zeta)$, a degree-two isogeny. The two orthogonal blocks therefore both have multiplier two for $M/2$. Also
$$
 H_1H_1^{\mathsf t}=32\Pi_A,\qquad JJ^{\mathsf t}=32(I-\Pi_A),\qquad H_1J^{\mathsf t}=0,
$$
where $\Pi_A$ averages over $K_A$. The last equality is cancellation in pairs under $K_B$, not an assumption that the two Poincaré lines coincide. Thus $tt^{\mathsf t}=128I_{16}$ and $M^\dagger M=8I_6$. The trace-free class upstairs is not flat: for example
$$
 \kappa_2(W)_{22}=6x\otimes y-3z\otimes w,
$$
using $(c_1(P_1)-c_1(P_2))^2/2=-3z\otimes w$. In particular $W$ cannot be semihomogeneous (the semihomogeneous Chern formula is [Küronya–Mustopa, Lemma 2.6](https://archive.mpim-bonn.mpg.de/id/eprint/2599/1/preprint_2018_58.pdf#page=8)). This is not a graph contribution. The nonzero mixed first class $2(c_1(P_1)+c_1(P_2))$ also implies $W\not\simeq\sigma^*W$.

### Existence and stability of (A)

For $i=1,2$ the line $L_i/L_3$ separates in the ordering $E,E',D\times D$ as two positive lines of degrees $(2,10)$ or $(8,2)$ with flat twists, times the Poincaré line for $1-\zeta$. That last line has square $-6$, so neither it nor its inverse is effective (effective divisors on an abelian surface are nef by translation); Riemann–Roch and duality give $h^1=3$. The elliptic $H^0$ representations have trace zero under inversion: their signs at the four fixed points are the respective nontrivial characters and their higher cohomology vanishes. By Künneth and [holomorphic Lefschetz, Theorem 3.1.2](https://arxiv.org/pdf/1607.06345#page=17), the invariant parts of $\operatorname{Ext}^1(L_3,L_i)$ have dimensions $30,24$, respectively. Choose the two maps
$$
 \mathbf C^2\longrightarrow\operatorname{Ext}^1(L_3,L_i)^{\iota},\quad i=1,2,
$$
to be injective. They give (A) equivariantly: equivariant extensions are the invariants here since taking invariants for a finite group in characteristic zero is exact (equivalently average a Dolbeault extension representative). The middle term is locally free.

For stability reorder $X=(E\times E')\times(D\times D)$ and put $P=c_1(P_{1-\zeta})$ on the last pair. Use the rational polarizations
$$
 H_\tau=3x+4y+\tau(2z+2w+P),\qquad \tau>0.
$$
The last parenthesis is ample: its square is $2$, it pairs positively with $z+w$, and on an abelian surface the positive cone component is ample (or use the positive Hermitian matrix with diagonal $2,2$ and off-diagonal of squared norm $3$). In slope units $\int b H^3/3!$ divided by $\int H^4/4!$, both differences $L_i-L_3$ have value
$$
 \frac{4a_i+3b_i}{12}-\frac6\tau=\frac{19}6-\frac6\tau,
 \qquad (a_1,b_1)=(2,10),\ (a_2,b_2)=(8,2).
$$
Thus all four lines tie at $\tau_0=36/19$, and both sublines have the same strictly lower slope than $L_3$ immediately below the wall.

Here is a subsheaf check, needed because (A) has repeated factors. At the wall the extension is semistable. If a proper positive-rank saturated subsheaf ties, its intersection with $U$ and its image in $Q$, when nonzero, must separately tie. Off codimension at least two these are sums of a subset of the two nonisomorphic lines in $U$, and $L_3$ times a constant subspace of $\mathbf C^2$ in $Q$. For rank one, take the double dual and project to a line: a nonzero component of equal slope is an isomorphism since its zero divisor has degree zero. For full rank in either side use the determinant in the same way. If the latter subspace is nonzero, omitting either $L_i$ from the intersection would split the corresponding projected extension on that subspace off codimension two, hence everywhere by extension of a splitting morphism between bundles. This contradicts the chosen injectivity. Therefore a tying proper subsheaf either lies in $U$ in generic rank or contains both sublines and at most one quotient copy. In either case it has strictly smaller slope below the wall.

The remaining subsheaves have a uniform strict gap at the rational wall (bounded rank). For each rank $k$ take $m$ with $(\bigwedge^k W)^*(mH_{\tau_1})$ globally generated at a fixed rational $0<\tau_1<\tau_0$, clearing denominators. For any such subsheaf $S$, $mH_{\tau_1}-c_1(S)$ is effective by the exterior inclusion and reflexive extension. This bounds all mixed intersections with three factors $H_{\tau_0},H_{\tau_1}$ above. Positive interpolation of the cube preserves the strict gap just below the wall. **Thus $W$ is slope-stable** for a rational $H_\tau$ there. This is emphatically not a product polarization for the original $A,B$.

### What the lift does and does not do

The rank-eight $V(W)$ has $-\kappa_2(V(W))_{22}/2$ a full multiplier-two similarity. Its torus part sends $x+z$ to $y+2w$. For a generic strictly positive rational vector $v$ of node weights, $(H_1+J)^{\mathsf t}v/4$ has no zero entry; column sign changes upstairs make it strictly positive. Subtract the resulting exceptional combinations with a common small rational coefficient from $j_A(x+z)$ and $j_B(y+2w)$, respectively. The classes are ample by blow-up and finite pullback and are matched by the normalized map. This gives an algebraic class on this special product (mixed projection uses the two point projectors), not merely a formal trace table.

But $U$ destabilizes $W$ at **every** original product polarization: the normalized external first-class differences $b(U)-b(W)$ are $(5/2)x$ and $3y$. The exact lift functor with any common exceptional twist gives a subbundle $U'=V(U)$ of $V(W)$, quotient $Q'=V(Q)$, and
$$
 b(U')-b(V(W))=\tfrac54 j_A x+\tfrac32 j_B y.
$$
These nonzero nef factor classes have positive degree against every ample polarization. All polarizations on a product of K3s are external. Thus no direct lift here is even semistable. This example distinguishes matching from arbitrary stability, and nonisomorphism to $\sigma^*W$ alone from the full hypotheses of §9 of the assigned text.

There is also a **local deformation obstruction**, not just a failure of this metric. In fact
$$
 \operatorname{Ext}^1(U',Q')=0. \tag{B}
$$
Write $\mathscr L_i=p^*L_i\otimes T_0$ with the common exceptional twist $T_0$, $V_i=V(L_i)$ with that twist, and $R+R'$ for the two total ramification divisors upstairs. The evaluation $q^*V_i\to\mathscr L_i$ has regular zero locus $Z_i$ the disjoint union of the negative-sign exceptional rectangles: locally the two entries are $1,st$ or $s,t$ in the two ramification parameters. The two sheet evaluations have determinant vanishing once on each ramification divisor, so $\det(q^*V_i)=\mathscr L_i\otimes\sigma^*\mathscr L_i(-R-R')$. Taking the rank-two section sequence and tensoring by $\mathscr L_3/\mathscr L_i$ gives
$$
 0\to p^*(L_3/L_i)\to q^*V_i^*\otimes\mathscr L_3
 \to I_{Z_i}\,p^*(L_3/\sigma^*L_i)(R+R')\to0.
$$
The twist cancels since $\sigma^*T_0\simeq T_0$. Both downstairs ratios have zero $H^1$ by Künneth for $(E\times E')\times(D\times D)$: the first factor has no sections by restriction to an $E$-slice of negative degree, and the second has no sections because it is Poincaré for $\zeta-1$ or $\zeta+1$, both nonzero. Pullback and adding the indicated ramification divisors do not change cohomology, using the blow-up formula and $\mathcal O_{\mathbf P^1}(-1)$ on each exceptional curve. Cutting out $Z_i$ does not change it either since the uncut line restricts to $\mathcal O(-1,-1)$ there. Adjunction and the invariant summand prove (B).

For clarity, consider a smooth analytic family of K3 pairs over a small polydisc, with a deformation of the Azumaya algebra $\mathcal End(V(W))$. In the relative Grassmann bundle of right ideals (locally, endomorphisms with image in a four-plane), the central section defined by $U'$ has normal bundle in the central fiber $\mathcal Hom(U',Q')$. In the total space its normal bundle is an extension of a trivial base tangent bundle by this bundle. By (B) and $H^1(\mathcal O_{S\times T})=0$ the total normal bundle has zero $H^1$ and its global sections surject onto the base tangent. [Kodaira's compact submanifold theorem as stated in Kim, Theorem 1.0.12](https://arxiv.org/pdf/1508.03703#page=5) applies to this compact section in the smooth total space. Nearby submanifolds lie over single base points by compactness, the parameter map is a submersion at the center by the tangent surjection, and their projections to the corresponding K3 products remain isomorphisms (local diffeomorphisms of degree one by compactness and deformation). Thus locally the section deforms. Its vertical normal bundle carries along the nonzero first class of $\mathcal Hom(U',Q')$, with nonzero components on both sides. This precludes nearby Picard-zero pairs for that algebra deformation. It is not a classification of unrelated kernels.

## 3. Audit of the tensor argument, with a shorter independent proof

### Signs, orientation and the radical

For a stable tensor $R\otimes\bigotimes p_i^*F_i$ each bundle factor on $X$ is stable by tensoring a destabilizer; for a surjection $p_i$ the projection formula gives stability on the image for $p_{i*}H^3$ in the surface case. Constant forms show this class is proportional to the quotient metric's Kähler form. Restrict first to the image for a nonsurjection. On a curve a stable factor is projectively flat; on a surface the same follows in the zero-discriminant case. Use [Küronya–Mustopa, Theorems 2.14–2.15](https://archive.mpim-bonn.mpg.de/id/eprint/2599/1/preprint_2018_58.pdf#page=10) and the [pointwise Kobayashi–Lübke equality calculation, pp. 2–3](https://www-fourier.univ-grenoble-alpes.fr/~demailly/source_files/chern_inequalities.pdf#page=2); only the trace-free identity is needed, independent of the scalar slope sign. Absorb these cases into $R$. Center the **whole** first class before multiplying characters. For $r_i=\operatorname{rk}F_i$ and $D_i=-r_i\int\kappa_2(F_i)>0$ this gives
$$
 M/r=\sum_i (D_i/r_i^2)(p_i^*[\mathrm{pt}])_{22}-(u/r)^2/2.
$$
For $p_i(a,b)=f_i a+h_i b$ with both maps isogenies the map is $\deg(f_i)(f_i^{-1}h_i)^*$, not its transpose or inverse: over $b$ the graph is $a=-f_i^{-1}h_i b$ with $\deg(f_i)$ sheets and the minus disappears on degree two. The six-dimensional determinant is positive. For the pure mixed alternating form, write it in dual bases as $\sum x_i\wedge y_i$. The minus half-square gives $+\sum_{i<j}x_ix_j\otimes y_iy_j$ with wedge products understood, hence the complementary-pair operator with wedge signs, determinant $-1$ (three exchanged pairs) before the pullback on the second surface. It preserves the future cone, as is seen by diagonalizing a positive Hermitian form and taking its adjugate. Both types have the same length multiplier on a unit positive $(1,1)$ vector as on a unit period vector. Nontrivial rank-one degeneracies have nonzero future null image of a Kähler vector and zero period image; for a surface quotient this follows directly by restricting to and pushing along its kernel. A purely external surface term is zero in this slot.

The Lorentz reverse triangle inequality and the period triangle inequality squeeze the common length for a similarity to equality. At least one term is nonsingular by the period image, so nonzero null terms are impossible. Equality for every positive vector forces proportionality on the real $(1,1)$ space by linearity, and equality on periods fixes the same positive ratio. Thus the determinant distinction applies on the **entire six-space**. In the mixed-surface case $u=0$, the rational graph maps differ by rational scalars (a scalar exterior square fixes every two-plane and hence every line), and each $a_i b_i=\deg(f_i)\deg(h_i)$ has the multiplier square class. In particular for $2c^2$ at least one of $a_i,b_i$ is even.

For the radical argument, after removing the central connection on the vector cover, the corrected deck maps have multiplier $\exp(\pm\pi i\Omega(v,\lambda))$ with $\Omega=c_1/r$; their commutator has twice the angle. At $\lambda/2$ the correction of $T_\lambda J$ evaluates to one. In an annihilated direction $v$ parallel translation $S_v$ commutes with the corrected deck maps (they preserve the corrected connection). If $\Omega(v,\Lambda)$ is integral, $T_vS_{-v}$ descends as a parallel endomorphism, scalar by stability and a sign by inversion. Conjugation by $S_{v/2}$ gives precisely (2) of the assigned text. When $u=0$, vanishing of one projection modulo twice its dressed lattice makes the signed action on the opposite side scalar by invertibility; both the shift and its character vanish, whence the opposite vector is divisible by two **in its dressed lattice**. Primitivity is needed to divide inside the annihilating lattice as well. In rank four both projection maps are isomorphisms over $\mathbf Z_2$ by reduction modulo two. Thus $v_2\det g=v_2[\Lambda_A:D_A]-v_2[\Lambda_B:D_B]$ is even by perfect alternating duality. This excludes one mixed factor even with arbitrary separately lifted external nonflat factors: remove the latter first, since they only scale rows and columns, the remaining tensor is stable, and the total mixed first class is unchanged. With no such other factors the proof needs only the lift of the whole bundle, as stated.

### A fourth-moment bound replacing §§4–5 for actual tensors

Let $F$ be any inversion-linearized slope-stable non-projectively-flat bundle of rank $n$ on an abelian surface, and $s_x$ its sixteen traces. Write $D=-n\int\kappa_2(F)=\int c_1(F)^2/2-n\chi(F)\in\mathbf Z_{>0}$. Then
$$
 \boxed{\frac1{16}\sum_x s_x^4<8D^2.} \tag{C}
$$
Indeed Riemann–Roch, simplicity and duality give $h^1(\mathcal End F)=2+2D$, with inversion trace $1$ on both $H^0,H^2$. Lefschetz for inversion (denominator four on a surface, all fixed points simple) yields $\sum s_x^2\le16+8D$. For odd rank, $s_x^2\ge1$ and expanding about one gives a fourth moment at most $1+D+4D^2<8D^2$. For even rank and $D\ge5$, the crude bound $(16+8D)^2/16$ already suffices.

For the remaining even ranks, $s_x/2\bmod 2$ is a quadratic function of the four bits up to constant: the determinant sign is $(-1)^{(n-s_x)/2}$ and its polar form is $c_1(F)\bmod 2$ by the line case of (2). A nonzero such function has weight at least four: if quadratic, on each coset of a two-plane with nonzero polar pairing it has odd weight; the affine case is immediate. If identically zero, $c_1$ is even, so $D$ is even. For $D=1$ a trace of size four would require four other entries of size at least two, exceeding the squared budget $24$; thus the fourth moment is at most $6$. For $2\le D\le4$ an entry of size six requires three more of size at least two, so is possible only for $D=4$ with squares $36,4,4,4$ and moment $84$. Larger entries are impossible. Otherwise the fourth moment is at most $8D+16$, strict enough except for equality at $D=2$. Equality would require just two nonzero traces, both of size four. Then $c_1$ is even and $\chi(F)$ is even too, since $\chi(F)\equiv\sum s_x/4\pmod2$ by Lefschetz for $F$ itself. This makes $4\mid D$, a contradiction. This proves (C).

Now keep any two mixed nonflat factors, indexed $1,2$, and let $R_0=r/(r_1r_2)$ be the product of **all** remaining ranks. The index $I_i$ of $p_i(X[2])$ in $C_i[2]$ is at most $\min(a_i,b_i)$, since each single isogeny has two-torsion cokernel of size at most its degree. Thus $I_i\le a_i b_i/2$. Pulling back (C) increases the average by at most $I_i$. Use $|t_{\rm rest}|\le R_0$, factorwise lifts, and Cauchy–Schwarz on the uniform measure of $X[2]$; no independence of the two projections is needed:
$$
 \frac{\|t\|_F^2}{256}
 <8R_0^2 D_1D_2\sqrt{I_1I_2}
 \le4R_0^2D_1D_2\sqrt{a_1b_1a_2b_2}
 \le\mu.
$$
The last inequality is AM–GM on the two aligned lengths $rD_i\sqrt{a_i b_i}/r_i^2$. This contradicts the required mean square $\mu$. In fact it rules out even the **total trace mass**, without orthogonality, once the ordinary similarity is given. This proof still requires the specified trace factorization. It does not assume semihomogeneity of either surface input and does not extend by fiat to a sum over a nontrivial isogeny fiber.

### Remaining trace checks

For a simple projectively flat $R$, put $G=\Lambda/D(\Omega_R)$. In a corrected parallel frame the projective deck algebra has one endomorphism eigenline per element of $G$: conjugations commute, the commutator pairing is perfect, and division by a representative matrix reduces each eigenspace to the scalar commutant. For $T_\lambda J$, conjugation exchanges the lines $g,-g$. Only $G[2]$ contributes to its trace on End, which is the squared absolute fiber trace. On these fixed eigenlines the coefficients for $J$ form a character by multiplication of representative matrices, and $T_\lambda$ supplies the pairing character. The resulting sum is $|G[2]|$ on one affine coset of $D\bmod 2$, zero elsewhere. In particular the global mean is one and $k=\dim G/2G$ is even. If the support projects onto both sides it has equal row and column counts, so each squared row and column norm is $16$. Positive row/column scalings preserving double stochasticity of the normalized squares have product one on support, by summing $p_{ij}(x_i y_j-1)\log(x_i y_j)$. Thus arbitrary rational external weights in the Poincaré-only tensor case can give only square squared length, not $32c^2$.

I also checked the local calculation independently of (C). In Smith coordinates $g=D_g$, the pairing is $a^{\mathsf t}P b$ with $P=S D_g$ skew **before** the column scaling. Reduction of $a+sD_g b$ must be in its image lattice, giving $(a_{>j},a_j+b_j,b_{<j})$ in this order. The convolution proof is valid: the propagated Gram form at the next cut is block diagonal both in the already produced bits (from the tail) and in the as yet untouched bits (by inverting the processed layer); together these force diagonality. A convolution has constant row and column squared norms, so the scaling argument makes its norm square the square of its constant eigenvalue. In the residual $k=2$ case both projections to $G_2$ are onto by mod-two surjectivity. The free increments for the Schur complement can be taken in the two dressed *pure* lattices by cancelling pivot pairings with even corrections; integrality against the opposite side suffices by surjectivity. Approximation in those lattices preserves parity. The pivot valuation is $-2e$ and $v_2(\det P)$ is odd when finite, giving residual rank at most one. Common pivots preserve skewness before column scaling. For one shared pivot the deleted-row/deleted-column cofactors give the denominators $S_{zl}$ for $(k,h)$ and $S_{hz}$ for $(l,k)$, with valuation difference $\lambda_h+\lambda_l-\lambda_k-\lambda_z$ as printed; the $(l,h)$ minor is principal odd skew. For interlacing disjoint pivots the unused Pfaffian product has strictly larger valuation by $N_{ml}=N_{hn}=0$ and $\lambda_n\le\lambda_m$. Thus the free entries are units times $2^{\lambda_j}S_{ij}$ up to sign. The two integrality inequalities force the extreme $(l,h)$ entry even. The remaining rank-one sign cannot couple both extreme bits. These checks do not require inverting a singular skew matrix.

## 4. Matching, extensions and a strengthening for arbitrary relative twists

For matching product metrics the sum $W\oplus\sigma^*W$ is polystable of the same slope and has centered middle tensor $-2M$, no odd slots, and invariant point slots. Intertwining the matched triples, including the phase and the positive-cone sign, is exactly what is needed. The trace-free curvature is primitive at every rotation as a real two-form since it is initially perpendicular to all three Kähler forms. The Weil star identity compares the primitive $(1,1)$ norm **minus** the real $(2,0)+(0,2)$ norm with its value at the initial complex structure, where it gives the total norm. Invariance of the integral forces the latter type component to vanish. Taking the trace-free part on the $W$ block then gives invariance of $F_W^0$ and of $\kappa_2(W)$ itself. Centering $W$ alone at the outset would not justify that conclusion. The same pointwise argument works for the smooth K3 product; [Buskin, Theorem 5.2 and Remark 5.5](https://arxiv.org/pdf/1510.02852#page=24) concern polystability with preservation of both Chern types along the sphere, not an arbitrary unstable representative of a mixed class.

For the two-step projectively flat wall, (12) follows by tracing the subbundle/quotient curvature formula and averaging constant directions; strictness means nonzero as a form, not definite. With $D=b(U_i)-b(V_j)$ on an extension edge, a second negative eigenvalue would kill every harmonic degree-one coefficient by commuting constant-coordinate derivatives. A nonnegative spectral three-plane $P$ meets $JP$ in a quaternionic line on which $D$ vanishes as a two-form: equality of the two nonnegative evaluations there forces zero in the nonnegative **spectral** subspace. Both nonzero semidefinite summands of $Q_D$ then have that same kernel. Connectivity is necessary and follows from additivity of Ext and indecomposability, regardless of equivariance. The quotient argument for nonzero $\kappa_2$ is sound: the common kernel is rational as the contraction kernel of the resulting nonzero four-form, and vertical rescaling compares $z^2,z,1$ with only the $z^2$ term of the Chern integral. In the purely external case of §7, it is the *vertical* radical $D'_B$, not the global one, which labels central eigencharacters. The orbit group $F$ must have odd order: all rows require $[a]+d\in2F$, and the rows cover $F/2F$. Then one isotypic piece contributes per row. On that piece the vertical matrix algebra is full on its irreducible factor, so the implementer splits off a multiplicity operator. The character sum just used for $R$ gives $2^{4-k_B}$ equal-magnitude nonzero entries in a nonzero row, with $k_B$ even. The actual traces are integers, so the row norm squared is a square. No connected-holonomy assumption is needed.

The reverse-extension calculation in §8 is also valid. In an orthogonal splitting the lower-left $(1,0)$ entry is $-b^*$; the $(1,1)$ curvature there is $-\bar\partial b^*$ with the induced connections. Invariance makes $F(\bar v,J\bar w)=F(\bar w,J\bar v)$, so $c(\bar v)=b^*(J\bar v)$ is closed. The contraction of $\operatorname{tr}(b\wedge c)$ on a unit quaternionic pair has the claimed negative sum of squares. This concerns a proper **bundle** extension, not an arbitrary torsion-free quotient.

### Complementary quaternionic pullbacks: no split-twist restriction is necessary

Suppose $W$ is stable at a matching product class as above and fits into $0\to U\to W\to V\to0$, where
$$
 U=p_1^*F\otimes R_1,\qquad V=p_2^*G\otimes R_2.
$$
Assume $(p_1,p_2)$ is an isogeny to a product of abelian surfaces, the two kernels are quaternionic lines, and $F,G$ are slope-stable of nonzero discriminant for the **quotient metrics**. On either complementary quaternionic factor the induced metric agrees up to scale with the corresponding quotient metric, since the restriction is a quaternionic-linear isomorphism of quaternionic lines. The $R_i$ may be arbitrary unitary projectively flat bundles, in particular arbitrary line twists with mixed relative class. Such a $W$ is impossible.

To prove this, set $D=b(U)-b(V)$ as a constant form. The identity
$$
 \kappa_2(W)=\kappa_2(U)+\kappa_2(V)+\frac{\operatorname{rk}U\operatorname{rk}V}{2r}D^2
$$
shows $D^2$ is invariant: the first two terms on the right are multiples of quaternionic surface volume pullbacks. But $Q_D\le0$ is nonzero by (12). Thus $D$ has complex rank at most two. Indeed for real rank at least six, wedging with $D$ is injective on two-forms: split off its kernel and use symplectic linear Lefschetz injectivity in degrees $0,1,2$ on its nondegenerate part. Differentiating invariance of $D^2$ would then make $D$ invariant, giving $Q_D=0$. In complex rank two the kernel of $D^2$ is the quaternionic line $K=\ker D$; in rank one take $K=\ker D\cap J\ker D$, again a quaternionic line. Rank zero is excluded. In particular $D(k,-)=0$ for $k\in K$. No rationality of $K$ is needed.

Use the orthogonal splitting for the Hermite–Einstein metric on $W$, with Dolbeault extension entry $b$. Equality of $Q_D$ along $K$ makes the nonnegative averaged second fundamental norms vanish there, so $b|_{K^{0,1}}=0$ pointwise. For any constant $(0,1)$ vector $v$, $s=b(v)$ is a smooth section of $\mathcal H=\mathcal Hom(V,U)$ holomorphic along $K$ by $\bar\partial b=0$. Now use on $\mathcal H$ the **separate** Chern connections from the surface Hermite–Einstein metrics and constant-scalar-curvature representatives on $R_i$, not the orthogonal splitting metrics. Their curvature is
$$
 \mathcal F=p_1^*F_F^0\otimes1-1\otimes(p_2^*F_G^0)^{\mathsf t}+\text{scalar multiple of }D,
$$
with identity factors suppressed. Each $p_i|_K$ is zero or a homothety onto its quotient line. The trace-free surface curvatures are primitive, so $\Lambda_K\mathcal F=0$. Integration by parts over the **whole torus** in constant $K$ directions gives $\nabla_k s=0$ for all $k\in K$: commute holomorphic and antiholomorphic derivatives in the sum of their squared norms, whose difference is the zero contraction. This remains valid for dense leaves.

For an orthonormal real basis $k$ of $K$ and any constant real $w$ one also has $\sum_k\nabla_k\mathcal F(k,w)=0$. Indeed each nonzero projected basis is a scaled orthonormal basis and the surface connections are Yang–Mills (primitive trace-free $(1,1)$ on a surface is anti-self-dual; use Bianchi); the scalar term is constant. Consequently
$$
 \sum_k\|\mathcal F(k,w)s\|_{L^2}^2
 =\sum_k\langle\nabla_k\nabla_w s,\mathcal F(k,w)s\rangle_{L^2}=0
$$
by integration by parts. Suppose $p_1|_K\ne0$, interchanging the roles, and dualizing if necessary, otherwise. Let $w$ range over $\ker p_2$. Since $p_1$ maps that kernel onto the first surface tangent space and $D(k,w)=0$, every curvature value of $F_F^0$ annihilates the first-factor span of $s$ (contract all other tensor slots). If $s$ were nonzero at some point, parallel transport along $K$ would carry this nonzero span along **every** path on the first surface: lift the path by the inverse linear map on $K$ on universal covers. Taking the span of all such transports gives a nonzero parallel subbundle annihilated by $F_F^0$. Stability makes it the whole bundle, contrary to nonzero discriminant. Thus all $s$ vanish, so $b=0$ and the extension splits, impossible. This argument uses complementary kernels and does not classify general iterated filtrations.

## 5. Descent and scope

The small-weight stability test in §9 is correct under **rational matching product stability**. On the free locus the pullback to $X^\circ$ is $W\oplus\sigma^*W$, exchanged by a single deck inversion. Extend a proper saturated subsheaf there by saturation inside this sum across the codimension-two complement. The slope comparison at $H_0$ has a positive common factor by the degree-four covering and the factor two in the individual pullbacks; the exceptional divisors pair trivially against $H_0^3$. Equality upstairs would give a parallel summand of the polystable sum, which for two nonisomorphic stable summands cannot be invariant under exchange. Lower slopes have a uniform rational gap. The global-generation argument with exterior powers, as in §2 above, controls the perturbation even though $H_0$ is only nef. Conversely an isomorphism to $\sigma^*W$ can be normalized to square to one by simplicity. Anticommutation with the simultaneous lift would kill all fixed traces; therefore the lifts commute. The exceptional line twists admit commuting lifts too, and the resulting rank-$r$ eigensummands on the direct lift obstruct stability for any polarization.

No claim here extends the positive example past its explicit destabilizer. It realizes the ordinary and fixed-point blocks simultaneously with a stable non-graph abelian input **off** the matching locus. The three distinct steps—full cohomology on a Kummer pair, a stable smooth matching lift, and transport producing a nonscalar algebraic correspondence on the specified rank-21 transcendental structure—must not be conflated. Only the first of these is obtained by (A).

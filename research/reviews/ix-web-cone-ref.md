# IX.142b · The colored cone, the Iwahori coordinate and reversal of a contact

**Verdict.** The general ruling and its asserted incidence work. There is one transverse type-one contact, five transverse type-zero contacts, and one genuine residual point of order two. Both branches at the attaching point work simultaneously. One must distinguish *reversing the two mirrors* from *changing all three signs*; they induce different fractional linear transformations. The cone is an open model, not a global identification with the compact sheet. Below are explicit checks, including a determination of the reversal, an independent squarefreeness test, and control of the full sheet stabilizer. No numerical period or transport of a cycle is used.

I retain $k=c+c^{-1}$, write $x=k^2$, $M=M_0$, $D_*=D_0$, $\ell=l$ and $p=\ell h=(x-1)/(x-4)$. Matrix and surface variables are local to their respective calculations. The arithmetic inputs used here are the field and maximal-order signature in IX.41 §1, strong approximation for $B^1$, the reduced norm theorem, and the marked sheet model (1) of IX.142. At two write $\mathfrak o=O_\pi$, $\delta=2/\pi$, $m=\delta-1$, $T=\operatorname{diag}(1,m)$, so $T\equiv I\pmod{\pi^2}$.

## 1. Congruence groups and the whole sheet stabilizer

The ring modulo $\pi^2$ is $\mathbf F_2[\epsilon]/\epsilon^2$. Thus $G=K\rtimes S_3$ of order 48, with $K=1+\epsilon\mathfrak{sl}_2(\mathbf F_2)$. The nilpotents $E_{12},E_{21},I+E_{12}+E_{21}$ are a permuted basis of the additive three-space. The order-three elliptic has trace $\pm1$ in a norm-one lift, hence image of order three modulo $\pi$. Exactly two of the three order-two elliptics map to transpositions: their product is a three-cycle. The remaining order-two elliptic produces six order-two points on $X_1$ forming a free $S_3$-orbit; the orbifold Euler characteristic gives genus zero. If $Y$ is a trace-zero lift of this last elliptic, $\det(Y-I)=2$, $\operatorname{tr}(Y-I)=-2$ imply $(Y-I)/\pi$ reduces to a nonzero nilpotent (valuation three is less than four). So no elliptic survives to $X_2$, and $2g(X_2)-2=48/6=8$. Each nilpotent occurs twice. The three dual characters give exactly (2), since a double cover of a projective line is determined by its reduced branch divisor.

For an isometry $Z\mapsto gZh^{-1}$ fixing the distinguished $e$, with $g,h\in R^1$ congruent mod $\pi^2$, put $T'=gTh^{-1}$. In (1) the new integral matrix is $gCh^{-1}+a(T-T')$. The first summand changes the $[T,-]$ test by an element of $\pi^2\mathfrak o$, the second by $a\det(T-T')\in\pi^2\mathfrak o$, since $v(a)\ge-2$ and $[T,T-T']=\det(T-T')$. This suffices after multiplication by $\pi/2$. The same verification works for $-\bar Z$. In the effective bidisk action the swaps fixing a curve are the graph exchanges: lift a graph label to $Z\in R^1$ and use the actual reflection $X\mapsto-Z\bar X Z$. Its two factors $Z,Z^{-1}$ are congruent precisely when $\operatorname{tr}Z\equiv0\pmod{\pi^2}$, equivalently its reduction squares to 1. This is exactly the orthogonal-vector integrality condition in (1).

In fact for the full projective group specified in §2 the displayed subgroup exhausts the effective stabilizer of the sheet. Here is a useful way to remove any uncertainty about extra monodromy. Multiply a representative by the central sign to fix $e$, and compose with the integral swap if needed. A proper norm isometry on $B$ is $Z\mapsto gZh^{-1}$ with $g,h\in B^\times$ of equal norm (divide out the image of 1, then use $\operatorname{SO}(B^0)=\operatorname{PGL}_1(B)$). The common norm is positive at the active place by the domain component. The isometry preserves the orthogonal lattice $R'$ given by $\operatorname{tr}Z\equiv0\bmod\pi^2$ at two and $R$ elsewhere. Its left and right multiplier orders at two are both
\[
                 \mathfrak o I+\pi^2 M_2(\mathfrak o).
\]
Indeed $I\in R'$, and testing $\operatorname{tr}(uZ)$ on the two off-diagonal units and $\operatorname{diag}(1,-1)$ forces integral $u$ to be scalar mod $\pi^2$. The normalizer of this order is just scalars times $\mathrm{GL}_2(\mathfrak o)$: in Cartan decomposition $\operatorname{diag}(\pi^n,1)$ for $n>0$ fails on $\pi^2E_{21}$. At the odd places use the maximal order. Thus $g,h$ are units up to local scalars of the same valuation. Class number one and the positive-unit square property remove a common global scalar and give $g,h\in R^1$. Finally (1) has vectors with $v(a)=-2$ (take $C=E_{11}$ and $a=[\pi T,C]/2$). Integrality of $gCh^{-1}+a(T-T')$ forces $T'\equiv T\bmod\pi^2$, hence $g\equiv h$. The kernel in the effective action on the bidisk is the distinguished reflection in the ambient projective group. Consequently the compact effective sheet is precisely the indicated quotient $D$ for this stabilizer, whether or not one needs this stronger assertion.

For the crossing types one can take $Z=I+\pi J'$ and $J=J'\bmod\pi$. The determinant identity gives
\[
 Z_{22}-Z_{11}=-\pi^2\det J'-2\pi J'_{11},\qquad
 b=Z_{11}+\pi(Z_{22}-Z_{11})/2\equiv1+\det J\pmod\pi.
\]
Here $b$ is the scalar in the original lattice, where the matrix is $Z-bT$. One negative sign gives a nonzero nilpotent $J$, and divisibility is exactly one since $J$ is nonscalar. Two signs give invertible $J$, as do all three ($J=I$), so divisibility is zero. Zero signs give divisibility at least two by applying the determinant identity to $Z=I+\pi^2J''$; it cannot be three because orthogonality to $(\pi T,1-\pi)$ would equate a term of valuation at least four to $2(1-\pi)b$ of valuation three. A transposition modulo $\pi$ is nonscalar and likewise gives type zero. This classifies the signs in either marked chart, not just one direction.

## 2. An independent arithmetic coordinate constraint

Choose color zero corresponding to $E_{12}$, with its stabilizing transposition acting by $z\mapsto1/z$. Write $I_\pi$ for the determinant-one Iwahori (lower left divisible by $\pi$) and $\Gamma_I$ for its global group at maximal level elsewhere. Then
\[
 X_I=X_1/\langle z\mapsto1/z\rangle=\mathbf P^1_w,\qquad w=z+z^{-1}.
\]
Its five order-two values are $2,-2,k,r_1,r_2$ where $r_i=\omega^i c+\omega^{-i}/c$ for $i=1,2$. In particular $r_1+r_2=-k$, $r_1r_2=x-3$. These five points are distinct by freeness of the six-point orbit ($x\ne1,4$).

There is a rational quaternion $g$ of norm $\pi$, a unit at every odd finite place, and at two in $W I_\pi$ for
\[
                         W=\begin{pmatrix}0&1\\-\pi&0\end{pmatrix}.
\]
Start with a quaternion of this norm and approximate the norm-one corrections at finite places by strong approximation. It normalizes $\Gamma_I$, with $g^2/\pi$ a norm-one element of that order. Its induced involution fixes the elliptic value $k$ and exchanges the pair $\{2,-2\}$ with $\{r_1,r_2\}$. Indeed conjugation by $W$ exchanges the off-diagonal entries up to factors $-1/\pi,-\pi$. For the color-zero elliptic congruent to $I+\pi E_{12}$ the new reduction is still identity mod $\pi$, still with nilpotent $E_{12}$ mod the next level. For either other nilpotent the lower left has valuation one, hence the new reduction is a nontrivial upper transposition. Conjugation by the Iwahori preserves this partition. This also proves the involution is nonidentity.

Set $y=1/(w-k)$. In this coordinate the involution fixes infinity and is
\[
           y\longmapsto C_*-y,\qquad C_*=-\frac{k}{x-4}-\frac{k}{2(x-1)}.                 \tag{A}
\]
Twice the constant is the sum of the four finite transformed values. Their two pairwise squared differences must agree:
\[
 \frac{16}{(x-4)^2}=\frac{-3(x-4)}{9(x-1)^2},\qquad
                  x^3+36x^2-48x-16=0.                                                   \tag{B}
\]
In particular $k\ne0$, independently of the normalizer argument of §3 (which also works). The cubic is irreducible: $u=(x-4)/(2(x-1))$ satisfies the Eisenstein cubic $u^3-4u+2=0$ and conversely $x=(4-2u)/(1-2u)$. The relation agrees with the abstract field in IX.41, since $1-1/t$ satisfies that cubic. No choice of a numerical root of (B) is necessary.

## 3. Surface and cone, with the boundary included where it is used

On $X_2^2$ simultaneous changes of signs and swap preserve the three products. For rotation $(z,z')\mapsto(\omega z,\omega z')$ one has $y_{j+1}(\omega z)=\pm\omega y_j(z)$; the homogeneous triples $(X'_{j+1},Z_{j+1})$ become $\omega(X'_j,Z_j)$. For inversion $y_{-j}(1/z)=\pm\omega^{-j}y_j(z)/z$; using $[P:S:T]\mapsto[T:S:P]$ gives $(X'_{-j},Z_{-j})=(X'_j,Z_j)$ in this homogeneous normalization. The simultaneous signs cancel. Thus the residual projective action really is the simultaneous permutation, without a character on just one triple.

Expanding the two factors of each product gives (3). Its cover of the plane is finite flat of degree eight by the monic equations on the usual affine charts (there is no point with $P=S=T=0$). The square classes are independent by the six distinct tangent lines. No three meet, as is clear from the dual conic. At one line or a crossing of different colors the cover is smooth, and at each crossing of the same color there are four $A_1$ points. Hence this integral complete intersection is normal. The map from the simultaneous-$K$ and swap quotient is finite and birational: the ordered product has degree $2\cdot8^2$ over the plane, and the quotient divides by 16. This proves equality globally, including infinity.

Write $u_i=X_i'+Z_i$, $v_i=X_i'-Z_i$. Then $u_iv_i=M$. The linear inversion $S=-(A+D_*)/(3k)$ and the identity
\[
 6PT=\tfrac14(A^2+D_*^2-2B_0-2E_0+6M)-\tfrac1{12}(A+D_*)^2
\]
give $B_0+E_0=h(A^2+D_*^2)-jAD_*+\ell M$. The formulas of §4 for $M\ne0$ follow, and $1+\ell j=2\ell h$ gives
\[
           (\ell a-A)(\ell b-D_*)=-p(A-D_*)^2.                                      \tag{C}
\]
Here $p\ne0$, so the rank is exactly three. The open isomorphism can actually be enlarged to the union of $M\ne0$ and $AD_*\ne0$. On the second open set put $a=B_0/D_*$ and $b=E_0/A$. They agree on the overlap, and all the identities $M=ab$, $C=aM$, $F=bM$, $B_0=aD_*$, $E_0=bA$ hold by density. To check the scheme inverse, simultaneous permutation invariants are generated by the polarized power sums $\sum u_i^r v_i^s$ (multiply sums and induct on the number of distinct indices in an orbit sum). These reduce by $u_iv_i=M$ to separate power sums times powers of $M$, hence to the two sets of elementary functions and $M$. In characteristic zero one takes invariants before or after imposing the relations by averaging. On the specified opens these generators are all recovered, and there is no further equation by the dense nonzero-product chart and irreducibility of the cone. This check is equally valid on the homogeneous rings localized at the indicated invariant elements, then in projective degree zero.

This enlargement avoids an ambiguity at double zero roots. In particular along $a=0$ generically $u=(A,0,0)$ and $v=(0,v_2,v_3)$, $v_2v_3=bA$, with $v_2,v_3$ distinct. Their discriminant $D_*^2-4[h(A^2+D_*^2)-jAD_*]$ is not identically zero. The reverse statement holds at $b=0$. The assignment of the zeros is forced up to simultaneous permutation. There is no residual transposition at these apparent double roots. The all-positive and all-negative diagonal curves have respectively $D_*=0$ and $A=0$ and are outside this boundary chart; neither is met by a general extended ruling. One should **not** identify the compact $D$ with the cone: the descended numerical hyperplane class on $D$ has square $128/96=4/3$, not 2.

Put $r=A/D_*$ where finite. On a ruling (6),
\[
   a=0:\ r=\mu/(1+\mu),\qquad b=0:\ r=1+\mu/p.
\]
These are distinct simple zeros for general $\mu$ (the determinant is proportional to $1+\mu+p/\mu$), avoid $AD_*=0$, and move nontrivially on their respective components. In the diagonal normalization $Z_i=\pm X'_i$, so $a=0$ has two negatives, $b=0$ has one. Near a general such point $M=(k^2-4)(z-z')^2/4$ in the affine chart is a smooth quotient parameter for the graph reflection, not a double contact. Thus the ruling crosses both transversely.

## 4. Vertex, remaining contacts, and a finite monodromy check

At $[1:k:1]$ put $d_0=(4-x)/2$. Then
\[
 M=d_0^2,\quad X'_0=d_0,\quad X'_1=X'_2=-(x+2)/2,\quad
 Z_0=0,\quad Z_1^2=Z_2^2=3(x-1)
\]
(where $Z_0$ in this display is the color-zero section). Exactly the **opposite** choices $Z_1=-Z_2$ yield $A=D_*=-3x/2$ and $a=b=d_0=A/\ell$, the vertex. Inversion interchanges those two choices; the six ordered nodes obtained by permutation form a free $S_3$-orbit. The equal-sign choices are other points, not new lifts of the vertex. Equivalently the scaled cubic at the vertex is $(q-1)(q^2+(1-\ell)q+1)$, separable since $\ell\ne3,-1$. In the ordered product the two distinct base points have the same color inertia, and the only stabilizer is its simultaneous order-two action with derivative $(-1,-1)$; a swap would have to project to the inversion fixing the ordered surface point, which it does not. No orthogonal unit mirror passes there.

For a direct lift put $D_*=1$, $X=\ell a-A$, $Y=\ell b-D_*$, $t_0=A-D_*$. Locally (C) is the quotient of $(\xi,\eta)$ by simultaneous negation via $(X,Y,t_0)=(\xi^2,-p\eta^2,\xi\eta)$. The ruling lifts by $(\xi,\eta)=(\mu s,s)$, $t_0=\mu s^2$. This proves immersion on the uniformizer and the single order-two marking, not two markings or a tangency on an ordinary source. Variation of $\mu$ is $s(1,0)$ modulo the tangent $(\mu,1)$, hence has one simple zero in the uniformizer. Off the vertex variation is everywhere transverse by the cone chart, including the above two boundary points.

The monic root polynomial is $U^3-AU^2+aD_*U-a^2b$. Its discriminant is $a^2$ times the quartic (7). The extra factor is exactly the spurious double zero in the $u$ presentation at $a=0$. At $b=0$ use the reversed presentation. On $M\ne0$ the only divisorial stabilizers remaining are equality of two roots, with their partners equal as well: a nontrivial diagonal element of $G$ fixes only finitely many pairs of points of $X_2^2$, and a swap with nonidentity square likewise. Two distinct fixing swaps have nonidentity diagonal product. Thus apart from finitely many points the coincidence inertia is a single swap reflection projecting to a transposition, of type zero. On this open $A,D_*$ cannot both vanish by (4), so there is no extra projective scale. The general ruling avoids all finite exceptions off the vertex.

Here is an independent exact squarefreeness calculation for the arithmetic curve. By (B) reduce the coefficients at $x\mapsto2\bmod5$ (a root of the irreducible defining polynomial; denominators are units). Specialize $\mu=1$, $D_*=1$. Modulo 5, $\ell=2$, $p=3/4$, $a=r-1/2$, $b=(7-3r)/8$. Then 256 times (7) reduces to
\[
            2r^4+4r^3+r^2+r+4 .
\]
The Euclidean remainders against its derivative are $4r^2+3r+2$, $r+3$, $4$. The leading coefficient and the values at $1,1/2,7/3$ are nonzero. Hence for general $\mu$ there are precisely four further simple contacts, disjoint from the vertex and the two diagonal contacts. Generic smoothness of the reduced coincidence divisor against the ruling also suffices. The six tangent-line branch loci in the plane do **not** give six more inertias: a single-factor color ramification is not a simultaneous stabilizer of the ordered pair.

For a separate monodromy count, normalize the inverse image of the general ruling in $X_2^2$. Over the unbranched open the full deck group is $H=G_\Delta\times\langle\mathrm{swap}\rangle$ of order 96; in fact the pullback is connected. The projection of its monodromy to $S_3$ orders the roots of the cubic. The cubic is irreducible over $\mathbf C(r)$ for general $\mu$: a rational root must be a polynomial, degree at most one by leading degrees, nonconstant since $a^2b$ is cubic, hence $\lambda a$ or $\lambda b$. At $r=1$ the finitely many possibilities for $\lambda$ are the roots of the scaled vertex cubic. For $\lambda a$ the required identity $\lambda^3a-\lambda^2r+\lambda-b=0$ fails generically by the coefficient of $\mu$. For $\lambda b$ at $a=0$ one would need $\lambda=r^2/[h(r^2+1)-jr]$, nonconstant as that point varies. The four transpositions therefore generate $S_3$. Vertex inertia is a single nilpotent in diagonal $K$; its conjugates give the whole basis of $K$. A diagonal-conic swap now supplies pure swap, proving full monodromy. Riemann–Hurwitz gives
\[
                   2g-2=96(-2+7/2)=144,
\]
so the normalization has genus 73. The intermediate ordered-root $S_3$ cover has genus one. This count uses seven local order-two inertias in the finite sheet presentation; only the vertex remains stack inertia after dividing by reflections.

## 5. Reversing a node, explicitly on both sheets

For color zero choose $Y\in R^1$ reducing to $I+\pi E_{12}\bmod\pi^2$; one can take a trace-zero elliptic lift. The two unit vectors are $e$ and $v=(Y,0)$ in (1). Their common disk is $(Y\lambda,\lambda)$ in Möbius notation. The effective group on the disk preserving the ordered pair is $\Gamma_I$: stabilizing the graph requires $g_1=\pm Y h_1Y^{-1}$, with $g_1\equiv h_1\bmod\pi^2$ exactly when $h_1\bmod\pi$ centralizes $E_{12}$. A graph exchange acts trivially on the graph and introduces no further quotient. Thus its normalization in the marked sheet has coordinate $w=z+1/z$, not a further unknown cover.

**Integral reversal.** In matrix coordinates $Z=Y(qI+U)$, $\operatorname{tr}U=0$, with scalar coordinate $a_0$ of (1), the map
\[
         (qI+U,a_0)\longmapsto(a_0 I+gUg^{-1},q)                                    \tag{D}
\]
interchanges $e$ and $v$ and induces precisely (A) on the common disk. Here $g$ is the norm-$\pi$ quaternion above. It is an isometry by $\det(qI+U)=q^2+\det U$ and preserves the half-plane component there. At odd places integrality is immediate. The following computation verifies integrality at two, which a bare interchange of scalar coordinates would not ensure.

Locally replace $Y$ by $Y_0=\left(\begin{smallmatrix}1&\pi\\-\delta&-1\end{smallmatrix}\right)$: left multiplication by $Y_0Y^{-1}\equiv I\bmod\pi^2$ preserves (1) and leaves the new coordinates unchanged. Set $H_0=Y_0^{-1}T=\left(\begin{smallmatrix}-1&-\pi m\\\delta&m\end{smallmatrix}\right)$ and $U=\left(\begin{smallmatrix}u&v_1\\w_1&-u\end{smallmatrix}\right)$. The lattice conditions become exactly
\[
 \begin{gathered}
 q,a_0\in\pi^{-2}\mathfrak o,\qquad u\equiv a_0-q\pmod{\mathfrak o},\\
 v_1\equiv\pi a_0\pmod{\mathfrak o},\qquad w_1\equiv\pi^2 q\pmod{\pi\mathfrak o}.
 \end{gathered}                                                                     \tag{E}
\]
Indeed the first bounds follow by pairing with the two type-one units. Write $C'=qI+U+a_0H_0$. The first row gives the congruences for $u,v_1$, and
\[
 a_0-\pi[H_0,C']/2=\pi q-C'_{11}+C'_{12}-(\pi m/\delta)w_1.
\]
Thus $w_1\equiv(\delta/m)q\bmod\pi$, as asserted since $\delta/m\equiv\pi^2\bmod\pi^3$. The second row is then integral automatically. With $g=W$ the transformation of $(u,v_1,w_1)$ is $(-u,-w_1/\pi,-\pi v_1)$, preserving (E) upon exchanging $q,a_0$. The Iwahori factor of $g$ acts by conjugation preserving the marked pair, by the congruence-pair test above. This proves (D) globally. Its square acts trivially on the quotient disk; one need not require the chosen quaternion itself to square to a scalar.

**Two coordinate reversals to distinguish.** At the one-negative point with color zero negative,
\[
 r=\frac AD_*=-\frac{w+2k}{w-k},\qquad
             \mu=p(r-1)=-p\left(2+\frac{3k}{w-k}\right).                           \tag{F}
\]
This follows by adding $2X'_1+2X'_2$ and dividing by $2X'_0$ on the diagonal. Both changes of parameter are Möbius isomorphisms because $kp\ne0$. Changing **all signs** exchanges $u,v$ and gives the two-negative point with $r\mapsto1/r$ and $\mu\mapsto p/\mu$. That is not the reverse sheet of a type-one/type-one node. Instead (D) gives a one-negative point again, with $y'=C_*-y$ and
\[
 \boxed{\quad \mu'=Q-\mu,\qquad Q=-p(4+3kC_*)=\frac{x^2+22x-32}{2(x-4)^2}.\quad}       \tag{G}
\]
In particular the reverse ruling parameter varies with derivative $-1$. Both sides avoid their finite exceptional sets at once. The general unordered meeting has precisely these two marked lifts: any element identifying two general points of the common disk preserves the two mirror lines as a set, and after composing with (D) if necessary belongs to the ordered stabilizer. No extra interchange stabilizes a general meeting, since (A) is a nonidentity involution. Together with §1 this excludes extra ambient stabilizers on a general ruling: away from graph contacts any stabilizer must preserve $e$, and at a type-zero contact it cannot exchange the distinct types. At the vertex there is only $e$ among unit mirrors, so the same stabilizer calculation applies.

In a smooth reflection quotient chart at the node take coordinates $(n_e^2,n_v^2,w_{\rm loc})$, squaring the normal signs of the two perpendicular units independently. In the first sheet $M$ is a unit times $n_v^2$, in the second a unit times $n_e^2$. At $b=0$ the derivative of $b$ with respect to $r$ in $D_*=1$ is $-h/\mu$, and $a\ne0$; the reverse derivative is $-h/\mu'$ with $a'\ne0$. Each ruling therefore meets the **opposite sheet** transversely. Their tangent lines are independent; adjoining the common-disk tangent spans the three-space. Two curve tangents alone cannot span dimension three. These are exactly the transversality and moving-node assertions needed in §5.

## 6. Degree and the remaining sign

Pullback of $L^2$ to $X_2^2$ is the external product of the canonical lines, of bidegree $(8,8)$, numerically the pullback of the symmetric-plane hyperplane. Numerical equality descends rationally by finite pullback. The linear invariant sections $A,D_*$ of this latter class have no common zero on the extended general ruling and give its degree-one coordinate; one can use a descended common power. The vertex acts trivially on $L^2$ by the product of the two tangent signs. Hence $\deg L^2=1$ on the coarse ruling. As a consistency check the two projections of the genus-73 normalization above have equal degree by swap, and the degree identity gives $8(d_1+d_2)=96$, hence $d_1=d_2=6$.

The local reflection groups on the bidisk are exactly the orthogonal unit exchanges, and their ambient images are killed together with the distinguished reflection on the canonical stack chart. At the vertex the simultaneous elliptic involution survives with derivative $(-1,-1)$ on the sheet, $+1$ on the squared normal. The explicit uniformizer above injects its order-two group. These local descriptions glue via the arithmetic charts; in particular an extra root stack at a generic tangent line or at an ordinary graph contact would be incorrect. On the unsquared normal the two choices of lift fixing $e$ differ by the sign of the norm block. Exactly the lift fixing the period vector has normal sign $+1$, so over a nonzero smoothed squared normal it is the one preserving a chosen local square root.

There is a genuine **single-component** sign issue, not extra punctures. Normalize each of the six graph lifts and the vertex lift to fix $e$ and the central period vector. Their ordered product is trivial projectively on the bidisk, thus $\pm I$ on the norm block and $+1$ on $e$. It must be $-I$ on the norm block: otherwise a linear period system with trivial local characters would descend its extended line to an honest line of degree $1/2$ on the coarse sphere. Projectively in the three-domain this mismatch is exactly the old distinguished reflection, killed on the canonical chart. Therefore one should not assert a period-character-free linear lift of the individual half-degree ruling. This is consistent with combining two components and the integer-degree sign test in §6 of the draft.

These computations justify the sheet incidence and the local input to smoothing. They produce no positive-dimensional pencil of smoothed members through a general period and no nonscalar correspondence by themselves.

# IX.118a · The five distinct slopes are impossible

I find the finiteness argument in `research/proofs/ix-five-slopes.md` valid under its stated hypotheses. In fact **no such pencil detects on the original base**. The extra test is to normalize **all three** selected holomorphic differentials by their graph periods, not just the differential coming from the K3. On the limiting genus-two piece their first odd coefficients must be exact modulo holomorphic forms. The resulting third and fourth moments contradict positivity. This does not address a nonordinary quintuple point, a lower actual multiplicity, or any other profile.

## 1. Geometry and the logarithmic projection

Assume detection, Picard group $\mathbf ZH$, the smooth triple-line near case II with divisor $5P+R$ ($P\ne R$), and a special finite generator of actual multiplicity five at $P$ with five different tangent lines. Use the conclusions of IX.102a: a polarized rational selected summand of rank six, with self-adjoint action by a totally real cubic $E$, three real rank-two planes, the K3 differential in the active plane, and good reduction with no selected inertia invariants at the triple line after the indicated cubic base change (the no-invariants assertion is for the **original** loop).

The chart in IX.118 is valid. At the étale point $P$ the opposite factor is a unit, so the plane norm has order five and its initial quintic is nonzero on the line direction. In $u=y/x,r=z/x$ this gives $w^2=T^2+br+d$; scaling and depressing the cubic gives $T=r^3+Br+C$, $b$ monic squarefree quintic, $\deg(B,C,d)\le(2,3,6)$ componentwise. The scale of $r$ with the corresponding cubic scale of $w$ can restore monicity after an affine change of $u$. At every root $u_i$ of $b$, $d(u_i)\ne0$, since otherwise the line in that direction splits on the double plane. Write
\[
 t=w-T,\qquad H=b-2tB,\quad K=d-2tC-t^2,\qquad
 2t r^3-Hr-K=0,\qquad \eta=\frac{du}{H-6tr^2}.
\]
Indeed implicit differentiation in $t$ gives $r_t=2w/(H-6tr^2)$, so we may normalize the surface form by $\Omega=dt\wedge\eta$.

The assertion $\operatorname{pr}_{\rm sel}(u\eta)=c\eta$ with **constant** $c$ follows as stated. On resolving the pencil, $u\Omega$ has no poles off the strict lift of the line: blowing up a point of that single smooth polar divisor cancels the exceptional pole by the Jacobian. This strict lift is vertical over $\infty$. Over the finite base the projected top form is locally square-integrable by Fubini and orthogonal projection for the Hodge metric. At infinity set $1/t=s^3$. On compact cycles of the smooth reduction avoiding the marks and branch points the transverse coordinate is $s$ times a unit; these cycles span by IX.102a. Consequently the pulled-back periods of the top form have at worst a $ds/s$ term. Its residue is invariant under the original inertia, since $ds/s$ is invariant. The selected projection kills it. Good reduction gives local square integrability of the projection, also downstairs by finite change of variables. The projected relative holomorphic form times the base differential yields a holomorphic top form on the smooth-fibre open; finite norm extends it across the complement by the Laurent criterion and removability in codimension two. The resolved surface has just one independent holomorphic two-form. This gives the asserted constant, without assuming the pencil is real.

## 2. Graph, handles and orthogonality

At $t=0$ use $t=s^2$ (a different local $s$). The small sheet tends to $r=-d/b$; the two large sheets have $sr\to\pm v/\sqrt2$ on $X:v^2=b$. Near a finite root put $q=1/r$, $v_1=s/q$. The normalization chart is
\[
 b+qd=v_1^2(2+2Bq^2+2Cq^3+s^2q^3),\qquad s=qv_1.
\]
The right-hand parenthesis is a unit, $b'(u_i)\ne0$ solves for $u$, and $d(u_i)\ne0$ makes $q$ a parameter on the small piece. These are five distinct thickness-one necks.

Here is an explicit check at the remaining end, also useful for the canonical differentials below. Put $z=1/u$, $\widehat H=z^5H$, $\widehat K=z^6K$ in this chart, so $\widehat H(0)=1$. The small end has $r=z^{-1}y$ with
\[
 2s^2z^3y^3-\widehat H y-\widehat K=0;
\]
there is one analytic disk by the implicit function theorem. On the large end put $z=h^2$, $r=h^{-5}Y/s$. The equation becomes
\[
 2Y^3-\widehat H(h^2)Y-sh^3\widehat K(h^2)=0.
\]
The choices near $\pm1/\sqrt2$ give the same disk by $(h,Y)\mapsto(-h,-Y)$. These account for all three sheets for $s\ne0$. Away from these ends and the necks the implicit sheet descriptions give smooth transport. Thus there is no additional homological twist at infinity.

Let $V$ be rational first homology and $M$ the original $t$-monodromy. Write $\gamma_i$ for the neck cores oriented as small-sheet loops around $u_i$. Their span $L_{\rm gr}$ has the single relation $\sum\gamma_i=0$: dual paths between any two necks realize all sum-zero crossing vectors. The genus-two handles together with these four graph pairs exhaust genus six. The original loop fixes each $\gamma_i$; the $s$-loop gives the five Dehn twists. Thus $N=M^2-1$ has image $L_{\rm gr}$ and, up to a common sign,
\[
 N\delta=\sum m_i\gamma_i,\qquad m_i=\langle\delta,\gamma_i\rangle,\qquad \sum m_i=0.
\]
In particular the form on $V/\ker N$ given up to sign by $\langle\delta,N\epsilon\rangle$ is the ordinary dot product of crossing vectors. Under the intersection identification with $L_{\rm gr}^*$ these vectors are exactly the **value** coordinates on the five loops. The selected projector $e$ and the field extended by zero are self-adjoint for this pairing since they are self-adjoint for intersection and commute with $N$. This proves the required orthogonality on the sum-zero space, not a choice of Euclidean metric unrelated to the polarization.

The limiting values of $\eta$ on the loops divided by $2\pi i$ are $a_i=1/b'(u_i)$. Thus $eL_{\rm gr}\ne0$ and it is an $E$-space of rational dimension three, as $\dim L_{\rm gr}=4$. It is Lagrangian in $eV$. Moreover $M$ is unipotent on $eV$: it fixes $eL_{\rm gr}$ and $N$ identifies $eV/eL_{\rm gr}$ equivariantly with $eL_{\rm gr}$. The difference of the two large-sheet lifts of **any closed path on $X$ away from the branch points**, taken over its projected path, is negated by $M$. Indeed the large roots have convergent Laurent expansions in $s$ along the path and $s\mapsto-s$ exchanges them. Such differences therefore have zero period against **every** selected differential, not just $\eta$.

The active graph eigenline has a generator over the active real embedding of $E$ (diagonalize a primitive field element on the rational graph block). The complementary graph line is rational. The periods of $\eta$ and $(u-c)\eta$ stay in these respective lines, and the limits are $a=(a_i)$ and $((u_i-c)a_i)$, both nonzero. Taking the entrywise ratios of rational and real generators, using $a_i\ne0$, proves that a single scaled translate of the $u_i$ is real. We henceforth change coordinates, restoring monicity, so that **$c=0$ and all $u_i$ are real**. Then $a_i^2>0$, the complementary graph line is generated by $(u_i a_i)$, and $\sum u_i a_i^2=0$.

## 3. Normalizing the entire selected Hodge space

Write $[f]=\sum_i a_i^2 f(u_i)$ and $\mu_j=[u^j]$. The limit map
\[
 P\longmapsto (a_iP(u_i))_{i=1}^5,\qquad \deg P\le3,
\]
is an isomorphism onto the sum-zero space: the sum vanishes by partial fractions and the map is injective by interpolation. In particular the **selected graph values** correspond to
\[
 \mathcal P=\{P:\deg P\le3,\ [uP]=0\}.
\]
At every nearby smooth parameter the restriction of selected holomorphic forms to the graph loops is an isomorphism onto that same three-dimensional value space. Indeed those forms vanish on $(1-e)L_{\rm gr}$, and a selected holomorphic form vanishing on the real Lagrangian $eL_{\rm gr}$ is zero by the Riemann bilinear relations (its class and conjugate would lie in the same isotropic annihilator). Domain and image space have dimension three. Consequently for each $P\in\mathcal P$ there is a selected holomorphic form $\omega_P(s)$ with periods $2\pi i\,a_iP(u_i)$ on the five loops. In particular $1\in\mathcal P$.

For $s\ne0$ a basis of holomorphic forms on the smooth compact fibre is
\[
 \eta,\quad u\eta,\quad u^2\eta,\quad u^3\eta,\quad r\eta,\quad ur\eta.
\]
On the smooth affine chart the residue differential is regular, also where the implicit derivative in $r$ vanishes, by switching to the other derivative. At the two ends in §2 the vanishing orders of $\eta$ are three in $z$ and seven in $h$, respectively; $r$ has pole orders at most one and five. This proves regularity. Independence follows from the cubic degree over $\mathbf C(u)$ (the connected smooth fibre is integral and the chart exhibits the three sheets). There are six forms, as required.

All these computations are on the compact normalization: the affine equation on $x=1$ is the graph $w=T+t$ on the double plane, and the two disks in §2 complete its degree-three map to the $u$-sphere. The normalization and the resolved smooth fibre agree because they are smooth complete curves with the same function field. In particular none of the six basis elements relies on regularity on the singular plane closure.
The following expansion involves no assumption on a limiting Hodge frame:
\[
 \omega_P(s)=\big(P_s(u)+s^2 r Q_s(u)\big)\eta,
 \qquad P_s=P+O(s^2),\quad Q_s=Q+O(s^2),\quad
 \deg P_s\le3,\quad\deg Q_s\le1.                         \tag{A}
\]
To see this, take four independent small-sheet periods and two large-sheet difference periods. For the latter choose two punctured closed paths on $X$ for which $du/v,u\,du/v$ have invertible period matrix. They exist since a nonzero holomorphic form cannot have all periods zero. Use the basis just displayed with its last two elements multiplied by $s$. Its six-by-six period matrix is analytic at $s=0$, by the uniform expansions on the fixed compact paths. The diagonal blocks there are the interpolation map on four independent values and a nonzero common scalar times the chosen genus-two period matrix. Both off-diagonal blocks vanish there. Solve this system with the fixed four prescribed values and two zeros; its solution is necessarily the selected form by the preceding paragraph. The diagonal blocks are even and the off-diagonal ones odd in $s$ (the difference operation exchanges the two lifts when $s$ changes sign). Hence the first four coefficients are even and the last two odd, proving (A).

## 4. Odd periods and the impossible moments

On the large sheets labeled by $v$ and $-v$, expansion gives
\[
 r_\pm=\pm\frac{v}{\sqrt2s}+\frac{d}{2b}+O(s),\qquad
 \eta_+-\eta_- =\frac{3\sqrt2}{2}s\frac{d\,du}{v^5}+O(s^3),\qquad
 (r\eta)_+-(r\eta)_-=-\frac1{\sqrt2s}\frac{du}{v}+O(s).
\]
The errors are uniform along each compact path used above. For $\eta$ itself all difference periods vanish, so $d\,du/v^5$ is exact. Indeed all periods on the punctured curve vanish, including the small loops, and integration gives a meromorphic primitive. Taking its odd part gives a polynomial divided by $v^3$: the finite poles have order at most three over the roots and there is no pole at infinity. Clearing the denominator leaves an invariant function regular on the affine $u$-line. The leading multiplier in $2L'b-3Lb'$ for $\deg L=m$ is $2m-15$ in degree $m+4$. Absorbing a scalar in the primitive gives
\[
 d=2L'b-3Lb',\qquad \deg L\le2,\qquad L(u_i)\ne0.          \tag{B}
\]
In particular there is no degenerate $L=0$ branch: then $d=0$ identically, so on **each** line $y=u_i x$ the sextic restricts to $T^2$. Even a single zero $L(u_i)=0$ gives $d(u_i)=-3L(u_i)b'(u_i)=0$ and the same splitting on that line. The two effective lifts $w=\pm T$ are distinct since $T$ has nonzero cubic coefficient in $r$; their sum has class $H$, impossible as every effective nonzero class is a positive integral multiple of $H$.

Now use (A) for **every** $P\in\mathcal P$. In matching the coefficient of $s$, $P_s-P=O(s^2)$ multiplies a difference of order $s$, whereas $s^2Q_s$ multiplies one with leading order $s^{-1}$. The resulting coefficient is $(3\sqrt2/2)P d\,du/v^5-Q\,du/(\sqrt2 v)$. It has all its punctured periods zero, since the period system used for (A) recovers the actual selected form and therefore annihilates every such difference, not only the two chosen in the system. Thus
\[
 \left(\frac{P d}{v^5}-\frac{Q}{3v}\right)du
 \quad\text{is exact on }X.
\]
By (B), $P d\,du/v^5=2\,d_{\rm ext}(PL/v^3)-2P'L\,du/v^3$, where $d_{\rm ext}$ denotes exterior differentiation. Hence
\[
 \left(\frac{P'L}{v^3}+\frac{Q}{6v}\right)du
 \quad\text{is exact}.
\]
This form has at most double poles over the finite roots and is regular at infinity since $\deg(P'L)\le4$ and $\deg Q\le1$. Its odd primitive is $R/v$ with $\deg R\le2$ (at infinity $v$ has pole order five and $u$ pole order two). Comparing at $u_i$ in the numerator of $d_{\rm ext}(R/v)$ gives
\[
 R(u_i)=-2a_i P'(u_i)L(u_i).
\]
The two identities $\sum a_i R(u_i)=\sum a_i u_i R(u_i)=0$ for a quadratic now give
\[
             [P'L]=[uP'L]=0\qquad(P\in\mathcal P).        \tag{C}
\]

On all polynomials of degree at most three, both linear functionals in (C) therefore are multiples of $P\mapsto[uP]$, say with constants $\lambda,\nu$ respectively. Here $\lambda\ne0$: otherwise $[fL]=0$ for every quadratic $f$, and taking the coefficientwise conjugate of $L$ contradicts (B) and the strictly positive real weights. Evaluating on $u,u^2,u^3$ gives
\[
 [L]=\lambda\mu_2,\qquad [uL]=\lambda\mu_3/2=\nu\mu_2,
 \qquad [u^2L]=\lambda\mu_4/3=\nu\mu_3/2.
\]
Thus $4\mu_2\mu_4=3\mu_3^2$. But $\mu_2\mu_4>0$ and $\mu_3^2\le\mu_2\mu_4$ by Cauchy–Schwarz. This is the contradiction. The unknown holomorphic correction $Q$ in (A) was allowed, not dropped; it disappears upon evaluation at the roots. No second or higher parameter derivative or arithmetic search is necessary.

## 5. Separate audit of the reconstruction in IX.118

Although now unnecessary for exclusion, the original reconstruction checks out:

* The small-sheet $t$ coefficient is $p=2B/b^2+6d^2/b^4$. The two fixed graph lines imply zero residues for $(p-g/b)du$ and $(u-c)(p-k/b)du$. With $A'=p-g/b$ and $A(\infty)=0$, integrating the latter by parts gives $A=(R/b^2)'+(g-k)(u-c)/b$. The pole orders of $A$ are at most three and $A=O(u^{-4})$ at infinity, so the second primitive vanishes to order at least three there, giving $\deg R\le7$. The order-four comparison gives $R=9L^2+bD_2$, $\deg D_2\le2$. Explicitly
\[
 \frac{6d^2}{b^4}-\left(\frac{9L^2}{b^2}\right)''
 =\frac{18L^2b''}{b^3}+\frac{6(L')^2-18LL''}{b^2}.
\]
The order-three comparison is exactly $D_2(u_i)=9L(u_i)^2 b''(u_i)/b'(u_i)^2$. Interpolation gives the two conics of IX.118 with the stated weights.
* At least the extreme two weights are nonzero; if only two, the equations force prohibited zeros of $L$. Otherwise independence follows by quartic interpolation and polarization. A common line would be real by independence. For a base-point-free pencil of binary quadratics, its three pair products times the two variables have no linear syzygy by reduction modulo each coprime generator, hence span the quintics. For a pencil with a common linear factor $m$, the weights multiplied by $m(u_i)^2$ annihilate the cubics and so are a nonzero scalar multiple of $a_i$. This is impossible by the opposite signs of $b''$ at the extreme roots, including when the base point is at infinity. Thus Bézout gives at most four directions over $\mathbf C$.
* For the difference of two possible $B$'s, the primitive of $2\Delta B/b^2-g_1/b$ is $R_1/b$, $\deg R_1\le1$, by decay. After centering the real roots, comparison of degrees five, four and three forces $g_1=4R_1'$, the constant term of $R_1$ zero, and $2R_1'b_3=0$, with $b_3=-\sum u_i^2/2\ne0$. This proves uniqueness and quadratic scaling. In the large-sheet expansion $Y^3-Y=X_1$ one has $Y_+''(0)=-3/4$. Thus the $s^3$ difference for fixed earlier data is a nonzero scalar times $\Delta C\,du/v^5$, nonexact for any nonzero cubic or lower polynomial by the degree multiplier of (B). The weight-three scaling follows. At $s^5$ all terms scale with weight five except the fixed contribution of $-s^4$ in $K$, a nonzero multiple of the nonexact $du/v^5$. This fixes the fifth power of the scale, hence the stated upper bound of twenty before identifications.
* The odd primitive tests are linear over the coefficient field after earlier choices; the conic intersection and scale test preserve algebraicity. The graph eigenline argument gives algebraic normalized slopes without a normality assumption on $E$. On a finite smooth monodromy stratification **of the normalized coefficient space**, a detecting Picard-one point gives a comeagre Picard-one locus by continuation of divisor conditions, with detection constant there by IX.102a. A positive-dimensional piece would then give uncountably many successful normalized coefficients, contradicting the countable arithmetic choices. Thus the weaker finiteness conclusion also follows independently.

# IX.118 · Arithmetic finiteness at a quintuple contact of the near cubic

## 1. Scope and statement

Consider the smooth-line near case II of [IX.102a](../reviews/ix-six-nonplane-ref.md): the divisor on the line is $5P+R$, and the second double centre is above $P$. Assume a special non-plane generator has actual multiplicity five at $P$, with **five distinct tangent lines**. Keep $\operatorname{Pic}S=\mathbf ZH$ and the original-base detection hypothesis. We prove that only **finitely many such detecting pencils up to projective equivalence** are possible; they admit algebraic-number models. This does not prove any exist. In particular it is stronger than finiteness of the central genus-two marks. The argument uses the other special fibre and requires the indicated quintuple contact.

Let $x=0$ be the line, $P$ above $(0:0:1)$, and use $u=y/x$, $r=z/x$. Scale $w$ and $r$ and translate $r$ by an affine function of $u$. The equation and pencil on $x=1$ take the form
\[
       w^2=T^2+b(u) r+d(u),\quad T=r^3+B(u)r+C(u),\qquad t=w-T,
\]
where $b$ is a monic quintic with distinct roots $u_i$, $\deg d\le6$, $\deg B\le2$, $\deg C\le3$. Indeed the conjugate at $P$ is a unit, so the plane norm of the special generator has order five. Its initial binary quintic does not vanish on the line direction since the line contact is exactly five. The cubic is monic after scaling and is depressed by the translation. After any further affine change of $u$ we can restore monicity of $b$ by rescaling $r$ and $w$ (the quintic coefficient scales with the inverse fifth power of the scale of $r$). We have $d(u_i)\ne0$, since otherwise the norm contains a line, making the double-plane sextic a square on that line, impossible by Picard number one. The finite members in the chart have equation and K3 differential, up to a fixed nonzero factor,
\[
  2t r^3-(b-2tB)r-(d-2t C-t^2)=0,\qquad
  \eta=\frac{du}{b-2tB-6t r^2}.                                      \tag{1}
\]
This follows by differentiating the equation at fixed $u$ and using the surface form $du\wedge dr/w$.

## 2. The periods on the two pieces

Under detection there is a selected rank-six rational variation with self-adjoint cubic action, three real rank-two planes, and the K3 form divided by the base differential lying in the active one, by IX.102a. The other triple-line fibre, $t=\infty$, has good reduction after cubic base change and no inertia-fixed vector on the selected part. We shall also use
\[
            \operatorname{pr}_{\rm sel}(u\eta)=c\eta                \tag{2}
\]
for a constant $c$. Here is a proof of the logarithmic projection argument. The surface form $u\Omega$ has at worst a simple logarithmic pole on the smooth line lift, which is vertical; its pullback to the resolved pencil has no other poles, since blowing up a point on a single smooth polar curve cancels the exceptional pole by the Jacobian. Thus its projection is square-integrable away from infinity in the base. At infinity use $v=1/t$ and then $v=s^3$. On the smooth reduction the periods of $u\Omega/ds$ have at worst a simple pole in $s$. Indeed transport a spanning system of cycles on the cover of the line avoiding the finitely many marks and branch points as in IX.102a; locally the transverse coordinate is $s$ times a unit, so the logarithmic form has just this bound. The residue vector is invariant by deck transformation since $ds/s$ is invariant. Its selected projection is zero. Thus the projected top differential is locally square-integrable there too, by the smooth limiting Hodge metric and finite base change. The space of square-integrable Hodge sections times a base differential is the space of holomorphic two-forms on the resolved surface by Fubini and extension, of dimension one. This proves (2) including constancy.

At $t=0$ put $t=s^2$. On compact subsets of the $u$-sphere off the five roots and infinity there is one small sheet $r\to-d/b$ and a double sheet on which $s r\to\pm\sqrt{b/2}$. The latter tends to the hyperelliptic genus-two curve $v^2=b$. There are five necks from the small piece to the double piece. To check the necks use $q=1/r$ near each root and multiply (1) by $q^3$; after base change one obtains
\[
             q^2(b+qd)=s^2(2+2Bq^2+2Cq^3+s^2 q^3).
\]
Adjoin $v_1=s/q$ in the normalization. The equation solves for $u$ at $q=v_1=0$ since $b'(u_i)\ne0$, and $s=qv_1$. The handle cycles on the double piece and the graph cycles of the five necks already account for genus $2+4=6$; no missing positive genus or extra graph cycle can occur at infinity. More explicitly the five small-sheet loops give a four-space $L$ with just their sum zero, by the two connected pieces and paths between any two necks. Four dual paths back across the other piece and the four handle classes give the full homology. Going around in $s$ induces five positive Dehn twists, with nilpotent image $L$ and the usual positive edge pairing on the graph (no extra twist is needed at the remaining ends, which cap genus-zero one-boundary pieces). On the handle quotient the original inertia acts by the hyperelliptic involution. Handle cycles can be taken entirely in the large sheets off the cuts at the necks, where the covering is a deformation of the double cover away from its six branch values. A loop around $t=0$ carries each such lifted path to its deck conjugate.

The limiting periods of the five oriented small-sheet loops, divided by $2\pi i$, are
\[
                            a_i=1/b'(u_i).
\]
They are nonzero. Thus the rational selected projection of $L$ is nonzero and is a cubic submodule of dimension three (the projector and field commute with monodromy). On each selected plane the nilpotent has rank one; inertia is unipotent there since the eigenvalue on $L$ is one. In particular all differences of corresponding large-sheet periods exchanged by one turn vanish: they are negated by that turn since the square fixes the handle paths, and cannot project to the selected part. This last assertion is on cycles supported over closed paths with trivial sheet permutation in the limiting double cover. They suffice for all periods of anti-invariant differentials there.

Use the five loop coordinates for period **values**, with sum zero. The graph pairing identifies this dual space with the ordinary sum-zero subspace of $\mathbf Q^5$ with the dot product, up to common scale: the monodromy form is the sum of the five squares of crossings on the sum-zero space, and restriction to that space identifies its dual. Equivalently the logarithm sends a dual path with crossing counts $m_i$ to $\sum m_i\gamma_i$ for the five loops $\gamma_i$, with $\sum m_i=0$. The self-adjoint splitting is orthogonal for this form. Hence the vector $a$ belongs to an active eigenline defined over the cubic field, and the complementary line is rational. **At every nearby parameter**, all five periods of $\eta$ remain proportional to $a$, and those of $(u-c)\eta$ stay in the fixed complementary line. The latter have nonzero limiting vector $((u_i-c)a_i)$ since the $u_i$ are distinct. Consequently, after an affine change of $u$, the five $u_i$ lie in a common real embedding of $E$: take a generator of the rational complementary line, divide its entries by the entries of a generator over $E$ of the active line, and absorb one scale and translation. In particular the quintic may be taken real with five distinct real roots, even though the pencil need not have been defined over the reals.

## 3. First anti-invariant term and first graph derivative

In (1) write $H=b-2s^2 B$, $K=d-2s^2 C-s^4$. On the large sheets set $r=\sqrt H\,Y/(\sqrt2 s)$, $Y^3-Y=X_1=\sqrt2 s K/H^{3/2}$. The differential is $-Y'(X_1)du/H$. The two roots near $\pm1$ are related by $Y_- (x)=-Y_+(-x)$. The odd part of $Y_+'$ begins with $-3x/4$ by implicit differentiation. Thus the first anti-invariant coefficient requires
\[
                        d\,du/b^{5/2}\quad\text{exact on }v^2=b.
\]
Indeed the series on any fixed closed path away from the branch set converges uniformly and the differences of the periods vanish by §2. All punctured periods vanish, so a meromorphic primitive exists. The odd primitive has poles of order at most three over the finite roots and none elsewhere, hence is a polynomial divided by $v^3$. For a polynomial $L$ of degree $m$ the numerator of twice its derivative in this presentation is
\[
                       \mathcal D L=2L'b-3Lb',
\]
with leading coefficient multiplier $2m-15$ in degree $m+4$. Consequently
\[
                   d=\mathcal D L,\qquad \deg L\le2,\qquad L(u_i)\ne0.   \tag{3}
\]
In particular **no nonzero polynomial of degree at most three** gives an exact differential with this denominator.

On the small sheet the coefficient of $t$ in (1) is $p\,du$ with
\[
                        p=2B/b^2+6d^2/b^4.
\]
By §2 there are constants $g,k$ for which the two rational differentials
\[
             (p-g/b)du,\qquad (u-c)(p-k/b)du
\]
have zero residues, and hence are exact on the sphere. The first primitive vanishing at infinity is $P/b^3$. Integrating the second by parts now shows that
\[
              P/b^3=(R/b^2)' + h_1(u-c)/b                             \tag{4}
\]
for some constant $h_1$ and polynomial $R$ of degree at most seven: the terms before this second integration have poles of order at most three, and decay at least as $u^{-4}$ at infinity. Thus $p=(R/b^2)''+h_1((u-c)/b)'+g/b$. Comparing the order-four poles and using (3) gives $R\equiv9L^2\pmod b$, so $R=9L^2+bD_2$ with $\deg D_2\le2$. Comparing order-three poles gives
\[
                      D_2(u_i)=9L(u_i)^2 b''(u_i)/b'(u_i)^2.           \tag{5}
\]
Indeed $6d^2/b^4-(9L^2/b^2)''$ has order-three term $18L^2 b''/b^3$ after cancellation of the $LL'b'$ terms, and $(D_2/b)''$ has order-three term $2D_2(b')^2/b^3$.

## 4. At most four projective choices of the quadratic

Interpolation in (5) gives two quadratic equations on the projective plane of $L$:
\[
            \sum_i w_i L(u_i)^2=\sum_i w_i u_i L(u_i)^2=0,
                     \qquad w_i=b''(u_i)/b'(u_i)^3.                  \tag{6}
\]
Indeed the two highest coefficients in the remainder of the interpolated polynomial vanish exactly under these conditions. At least the two extreme roots have nonzero weight, since $b''(u_i)/b'(u_i)=2\sum_{j\ne i}1/(u_i-u_j)$. With only two nonzero weights the equations contradict (3). Otherwise the conics are independent since evaluations of binary quartics at up to five distinct points are independent, and products of quadratics span the quartics.

Suppose the conics share a line. There can be only one by independence, so it is real. Let $V$ be its real vector two-plane of binary quadratics. Polarization gives vanishing of the functional $\sum w_i f(u_i)$ on $V^2+uV^2$ in affine notation. If the pencil $V$ has no base point, its three pair products multiplied by the two binary variables form a basis of binary quintics: a linear syzygy $a f^2+b_1 f g+c_1 g^2=0$ for coprime quadratic generators forces $f\mid c_1$, $g\mid a$, hence all linear coefficients vanish. This is impossible by interpolation. Otherwise $V$ has a real common linear factor $m$ and is that factor times all linears. Thus the five weights $w_i m(u_i)^2$ annihilate every cubic. They must be proportional to $1/b'(u_i)$ by Vandermonde, with nonzero proportionality since at most one factor value vanishes. This requires
\[
                   m(u_i)^2 b''(u_i)/b'(u_i)^2
\]
to be the same nonzero real number at all roots. At the left and right extremes $b'$ is positive and $b''$ has opposite signs, impossible. This argument includes a common base point at infinity. Hence the two conics have no common component and give at most four projective directions by Bézout.

## 5. Three more coefficients suffice

For fixed $b,L$, the first graph derivative determines $B$ uniquely. A difference would give $2\Delta B/b^2-g_1/b=(R_1/b)'$ with $\deg R_1\le1$ by the decay at infinity. Translate $u$ to centre the five roots, so $b=u^5+b_3u^3+\cdots$ with $b_3=-\tfrac12\sum u_i^2\ne0$. In $2\Delta B=(g_1+R_1')b-R_1 b'$ comparison in degrees five, four and three successively gives $g_1=4R_1'$, zero constant term of $R_1$, and $2R_1'b_3=0$. Hence $\Delta B=0$. In particular scaling $L$ by $a$ scales the only possible $B$ by $a^2$.

The coefficient of $s^3$ on the large sheets determines $C$ uniquely: its difference is a nonzero multiple of $\Delta C\,du/b^{5/2}$, by the nonzero linear term of the odd derivative in §3. Use the last assertion of (3). The remaining terms there have weight three for $d,B$ of weights one and two, so $C$ scales by $a^3$. Finally the coefficient of $s^5$ fixes the fifth power of the scale $a$. Indeed in the odd series for $-Y_+'(\sqrt2 s K/H^{3/2})du/H$ all terms at this order have weight five except the contribution of $-s^4$ in $K$. That contribution is a nonzero constant times $du/b^{5/2}$, not exact. Two successful scales on one direction must therefore have equal fifth powers. The meromorphic forms compared here are taken modulo exact forms on the same punctured hyperelliptic curve; vanishing of every punctured period is exactly what allows that comparison.

Thus for any one normalized quintic there are at most **twenty** possibilities for $(d,B,C)$ in this gauge. This upper bound counts choices before any residual finite identifications. It does not assert that all the necessary equations are sufficient.

## 6. Finiteness rather than just countability

One can make the preceding proof effective for a supplied tuple of slopes by Hermite reduction: an odd differential $P\,du/b^{j+1/2}$ with no other finite poles is exact precisely when $P\,du/b^{j+1/2}=d(R/v^{2j-1})$ with $R$ polynomial, where the derivative on the right denotes exterior differentiation. This follows by taking the odd primitive, bounding its poles and clearing the denominator. The degree comparison has multiplier $2\deg R-5(2j-1)$, never zero. Thus all the comparisons in §5 are linear coefficient tests for fixed earlier data, including over $\overline{\mathbf Q}$. In particular the permitted coefficients are algebraic whenever the normalized slopes are algebraic.

Section 2 already gives at most countably many normalized slope tuples, so the successful pencils have at most countably many projective classes. Now take the finite algebraic monodromy stratification of IX.102 with the contact and smoothness conditions imposed, also ordering the five slopes. Normalize the first two of them to zero and one; all normalized slopes are still algebraic by §2. The remaining coordinate normalizations above are algebraic up to finitely many choices. Equivalently work directly in the normalized coefficient space and stratify it. On a connected smooth piece containing a detecting Picard-one point the original-base test is constant and Picard-one points are comeagre by the period argument of IX.111. If the piece had positive dimension it would have uncountably many such normalized coefficients, contradicting §§2–5. Thus only finitely many points can occur. Alternatively the piece is defined over $\overline{\mathbf Q}$ and zero dimensional, which also gives algebraicity.

The argument is not a search bound for the cubic field or the corresponding integral marking. It uses neither a claim that the necessary rational residue equations have no solutions nor that every polarized limiting splitting extends.

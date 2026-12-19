# M120 · Double loci and failure of higher-codimension analogues

ContactTransfer on the [big normal argument](phase6-big-normal.md).

**Divisor lemma passes.** The orthogonal complement is primitive since $LH^{q-2}(Y)\subset N^1$. For every prime divisor $D$, the adjoint of restriction to $IH^q(D)$ in degree $q-2$ has supported image, giving precisely the primitive test with exponent $m-q$. Thus the signed functional on divisor classes is nonnegative on effective classes and strictly positive on big classes. The ambient primitive Gysin class has the opposite Hodge–Riemann sign. This proves the asserted equality for all $q\le m-1$.

**Finite normalization:** For ordinary double conductor $C$, the sufficient condition is $N_f-C$ big, not merely $N_f$ big. The off-diagonal double-point correspondence contributes the pairing of the two branch restrictions; primitive Hodge–Riemann and Cauchy bound it below by minus the signed pairing on $C$.

Sharp counterexample: take the free involution $(e,a)\mapsto(e+\eta,-a)$ on $E\times A$, $\eta$ nonzero two-torsion. A general sufficiently ample divisor $Y$ meets its translate transversely. Its map to the quotient is a finite birational immersion with ordinary double conductor, $N_f$ ample and $C\equiv N_f$ for invariant polarization. Yet $H^1(Y)$ contains the anti-invariant $H^1(A)$, absent downstairs.

Even **normal image with no conductor** fails for nonfinite resolutions: resolve the cubic surface cone over an elliptic curve in $\mathbf P^3$. The virtual normal is $3H-E=2H+p^*\mathcal O_C(1)$, ample, but $H^1(Y)\ne0$.

**Complete-intersection counterexample even with every normal summand ample.** Use the same free quotient in dimension five. Upstairs take a general smooth surface cut by divisors of degrees $4,6,7$ in a very ample polarization $H$. It misses its translate by dimension count, hence embeds downstairs with split normal weights $(4,6,7)$ and extra $H^1$. Blow up this surface and then successively its coordinate sections in the exceptional bundles, selecting coordinates $1,2,3$, respectively. The normal weights transform as
$$
(4,6,7)\to(4,2,3)\to(2,2,1)\to(1,1,1).
$$
Indeed choosing weight $b$ retains that weight and subtracts it from every other weight. The upstairs complete-intersection coordinates justify each section and splitting étale-locally along the surface. Finally the surface is the transverse **global intersection of the three exceptional divisors** (taking strict transforms), with normal $H^{\oplus3}$. Blowups preserve ambient $H^1$, so the anti-invariant obstruction remains.

Thus the divisor theorem cannot be iterated from positivity solely on the final complete intersection.

# Internal adversarial audit · deformation and arithmetic

This is an assessment of arguments, not a certification of publication or formalization. Branch headings marked provisional at drafting are superseded by this log and the central register.

## ReviewJ, and ReviewD independently on J5

No defect identified in J1–J4, G1–G3 or J5. ReviewJ checked the small-extension Taylor signs and the maximal cohomology degree $n-1$ in the negative Koszul resolution, including $n=2$. Full symmetric monodromy uses *both* ordered pairs and a simple collision; on the finite ordered-tuple cover a proper closed dependence locus cannot dominate. The intervening range $r_0\le k<r_1$ was not declared sharp. In G1 the two exceptional coefficients coincide and cancel; in G2 the local inverse Jacobian gives $m^{-n}\prod x_i$ at a node, matching the relation up to a scalar. G3 is a counterexample to deleting generality, not to J4. Both referees of J5 checked the order of quantifiers: a total-space representative produces the same finite smooth components before any choice of window-dependent jet. Connected components lift over nilpotent thickenings without needing a splitting over the base. Sufficiency uses the nonzero initial term of the escape equation, or simply its nonzero value if the order is zero.

## ReviewD

D-1–D-7 passed internal review. Specific checks: the dominant-component orbit and countable-spread arguments, the simultaneous incidence with $\dim S+1$ distinct points used in D-3 and the Cohen–Macaulay height calculation, keeping the nilpotents in D-4, and the ramification bound using affine Bézout and normalization. The bounded-window test may change the Hilbert point within its class orbit. No claim lifts an arbitrarily specified subscheme from Hodge type.

**Source precision error.** The D-BEK summary said “a smooth projective $Y/\mathbf Q$ of even dimension with $p_g>0$” in reporting the constant-family nonalgebraization example. Dimension zero would include $\operatorname{Spec}\mathbf Q$, where the map on rational $K_0$ is an isomorphism. Restrict this use of [Appendix B](https://api.algebraicgeometry.nl/Article/18566/2014-3-015.pdf) to **positive** even dimension. This is a warning about an inverse limit, not used in D-1–D-7 or J5. The cited abelian surface is unchanged.

## ReviewAR

AR-2–AR-6 pass with one corrected corollary below. Specific checks: the characteristic-zero comparison, normal-base fundamental group, leading Chern character on singular parameter spaces via perfect resolution, uniformity in $\ell$, determinant saturation, rational Weil projector, and both upper-bound branches of AR-6 including $q=3$ and $\ell=2$.

**AR-5 error.** Rejected: “If the generic divisor space is $\mathbf Q h$, products of divisors of individually bounded degree on a dense set cannot help either: outside the AR-3 exceptional set for **divisors** they are multiples of $h_s^p$ and project to zero.” The assertion of proportionality fails if degree means signed degree. On a geometric abelian fiber over a finite field of dimension $g\ge2$, Frobenius on degree one is semisimple and has $g$ reciprocal pairs relative to the polarization. Their paired wedge products give at least $g$ independent invariant twisted degree-two classes. [Tate's theorem for divisors](https://www.jmilne.org/math/xnotes/TateAim.pdf#page=5) realizes them in the divisor span. Choose $L$ not proportional to $h_s$, let $b=\int h_s^g$ and $m=\int L h_s^{g-1}$. The signed divisor $bL+(1-m)h_s$ has degree $b$ but multiplying by $h_s^{p-1}$ does not make it proportional to $h_s^p$ for $1\le p\le g-1$, by Lefschetz injectivity. This invalidates the signed-degree argument; it does not assert that this product has nonzero Weil projection. The corrected corollary bounds each prime component, so AR-3 applies directly to each term, irrespective of coefficients. Effective divisors of bounded degree suffice. No step in the AR-5 equivalence needs this corollary.

**No reviewer certified unverified recent claims.** No occurrence of AR-P or K-R is an unconditional proof input.

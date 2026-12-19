# IX · Even pencils, the differential identity and a one-direction extension

**Verdict: correct.** I found no blocking error in `research/proofs/ix-even-pencil.md`. There is a stronger result: for every fixed pair of smooth end forms and every \(u\) satisfying §1, **a general one-dimensional \(L\) suffices**, without \(f\in L^2\). This is Zariski generality of the direction, followed by very generality of the scalar parameter.

## 1. Period transfer and very generality

For a fixed pole-\(r\) numerator \(H=b(z)C(x)\), let \(c=\deg C\), \(r=1,2\), \(\deg H=rd-6\). Contract the \(2k\)-th mixed derivative against the \(k\)-th power of any lift of \(f\) in \(\operatorname{Sym}^2 L\). With rising factorials and ordinary derivatives, the resulting period is exactly
\[
(-1)^k\left(\frac{c+3}{d}\right)_k
\left.\partial_t^k\right|_0
\left\langle\alpha_t,\operatorname{Res}
\frac{H\Omega}{(p+f+t u^2)^r}\right\rangle .
\]
Indeed the initial coefficient is \((r)_{2k}\); after the Euler reductions the multiplier is \(((c+3)/d)_k/(r+k)_k\). All intermediate numerators have degree \(qd-6\) at pole \(q\); no graded Jacobian reduction at high pole is being assumed. The identity holds also at \(k=0\). Pole two alone would suffice, since multiplication by the current equation realizes the pole-one tests among pole-two tests. Fixed tubes give convergent germs, and orthogonality to \(F^3\) is equivalent to type \((2,2)\) for a real vector.

For algebraic rather than analytic very generality, explicitly invoke [CDK, Theorem 1.1 and Corollary 1.3](https://arxiv.org/pdf/alg-geom/9402009#page=2) on the integral primitive variation twisted by \(2\). For each nonzero integral marking the locus where some continuation is Hodge is algebraic. If it were the entire base, the countably many analytic marked branches on a ball would cover that ball, so one would have interior by Baire, contradicting nonpersistence. Clear rational denominators and take the countable union. Countability alone gives the analytic assertion.

## 2. Geometric hypotheses and minimum under the product condition

The first-jet and second-jet dimension counts in §1 are correct, including \(m=3\). In fact there are exactly \(7m^2-9m+3\) finite bad values for good \(u\). The total plane-curve incidence over \(\mathbf A^1\) has Euler characteristic \(3-\chi(U)+dm\), where \(U=(u=0)\): off \(U\) the parameter is determined, and each of the \(dm\) base points contributes an affine line. Subtract \(3d-d^2\) for the smooth generic fibre; each node contributes one. The mixed smooth open contains zero by the separated gradients.

Under the stated product hypothesis the minimum possible \(\dim L\) is three: a binary quadratic in two positive-degree forms factors, contradicting smoothness. Three is attained by Fermat and \(L=\langle x_1^m,x_2^m,x_3^m\rangle\). For general \(f\) the minimum is four. Three squares have image dimension at most \(3\dim S_m-3\) by orthogonal change of basis, short by \((m-1)(m-2)/2\). Four squares dominate: at \(x_1^m,x_2^m,x_3^m,(x_1+x_2+x_3)^m\) the differential is surjective by hard Lefschetz on \((\mathbf P^{m-1})^3\), i.e. multiplication by \((x_1+x_2+x_3)^m\) from degree \(m\) to \(2m\) in the quotient by the three pure powers.

## 3. Stronger one-direction theorem

Fix any good \(u\) from §1. Take a general \(v\in \mathbf C[x]_m\) and consider
\[
X_t:p(z)+f(x)+t u(z)v(x)=0.
\]
Put \(P=p/u^2,\ Q=f/v^2\) on the plane complements. The nonzero critical points of \(P\) are Morse with distinct values by hypothesis. The same holds for \(Q\) by §1. We can require that all products \(P_iQ_j\) of their nonzero critical values be distinct. On the étale critical-point charts the logarithmic derivative of \(Q_j\) under variation \(\dot v\) is \(-2\dot v(x_j)/v(x_j)\), since the point is stationary. At two distinct critical points these evaluations are independent. Consequently every unwanted product equality is a proper condition; there are only finitely many sheets. The same argument works for \(v=\ell^m\) with a general linear form \(\ell\): for \(f/\ell^d\) the critical incidence is smooth of the dimension of the linear-form space since first jets are free; generic smoothness gives Morse points, and the value-separation argument uses \(-d\dot\ell/\ell\).

No finite singularity lies at an endpoint block or where \(uv=0\), by the opposite gradient and smoothness. Locally normalize \(u(Z)=v(X)=1\) and write \([z:x]=[sZ:X]\). The equation becomes
\[
s^{2m}P+Q+t s^m=0.
\]
Singularity requires critical points in both planes, \(s^{2m}P=Q\), \(t=-2s^mP\), hence \(t^2=4P_iQ_j\). For each bad \(t\) there are exactly \(m\) nodes on a single joining line. The Hessian is block diagonal with the two nonsingular plane Hessians up to units and radial entry \(2m^2 s^{2m-2}P\); the smoothing derivative \(s^m\) is nonzero.

A persistent marking is fixed by each finite meridian. Indeed its change is a combination of these vanishing spheres, still annihilating all pole-two tests. The leading periods are nonzero constants times \((t-t_0)^{1/2}H(q_j)\), as proved in `research/proofs/vi-branch.md`, M21. Degree \(2d-6\ge m-1\) suffices to interpolate the \(m\) distinct points on the line, so every coefficient vanishes. This even works for complex markings annihilating \(F^3\).

By [Deligne 4.1.1(ii)](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.1-the-fixed-set-theorem.html), the invariant marking lifts to degree four on a smooth compactification of the pencil graph. Resolve unchanged over the finite smooth family and outside the base \(B=X_0\cap(uv=0)\). The graph projection \(\pi\) is birational to \(\mathbf P^5\) and an isomorphism off \(B\). For any lift \(\beta\), subtracting \(\pi^*\pi_*\beta\) leaves a class supported over \(B\). Thus modulo the ambient square the marking comes from \(H_4(B)\).

**The key base calculation:** by `research/foundations/scope.md`, F6, one may compute the image from smooth projective covers of the two components (for generically finite covers use common resolution and trace). For \(B_u\), take the smooth irreducible curve \(D=(u=0)\subset Y_p\), irreducible by a simple branch zero. The split block map gives a surjective generically degree-\(d\) cover
\[
\operatorname{Bl}_{(D\cap C_p)\times C_f}(D\times Y_f)\longrightarrow B_u.
\]
The source is smooth by transversality. Its \(H_4\) is dual to \(H^2\), which consists of \(H^2(D)\), \(H^2(Y_f)\) and exceptional divisor classes since \(H^1(Y_f)=0\). The map is invariant under simultaneous deck action, so only the hyperplane in \(H^2(Y_f)\) contributes. A point of \(D\) times \(Y_f\) maps to a linear section; \(D\) times a hyperplane maps with generic degree \(d\) to the hyperplane section of \(B_u\), of class \(m h^2\) before multiplying by that degree; each exceptional divisor maps to a cone linear section. All images are ambient. Interchange the blocks for \(B_v\); if \(v=\ell^m\), its reduced component is simply a smooth hyperplane section. Thus the invariant primitive part is zero.

This proves the asserted one-direction extension. It does not replace the original theorem for every special \(L\) satisfying the product hypothesis. Conversely arbitrary lines cannot work: take \(p=z_1^d+z_2^{d-1}z_3+z_3^d\), \(f=-x_1^d+x_2^{d-1}x_3+x_3^d\), both smooth, and \(v=x_3^m\). The plane \(z_3=x_3=0,\ z_1=x_1\) persists for every \(u,t\), and its class cannot be ambient since its degree is one and its self-intersection is integral.

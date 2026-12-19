# VII.25 · Escaping detectors arbitrarily close to any degree-two K3 period

Fix the rational Hodge structure with cubic endomorphisms and two hyperbolic planes of [VII.24](vii-quadratic-cost.md). In every nonempty open patch of the smooth double-plane period domain one can find a sequence of polarized K3s all rationally Hodge isometric to this one on which:

* for the corresponding equal-block sextics, any integral surface detecting a nonzero trace-free field direction has degree at least a positive patch-dependent constant times $n^2$;
* any fixed finite-type test list of [VII.22](vii-order-sieve.md) eventually misses every trace-free direction;
* for the transported $\eta=3\theta-1$ the rational cup square is constant, and algebraicity of that rational class on one member is equivalent to its algebraicity on every member by Buskin and the two transfers. No answer to this last question is assumed.

**Proof.** Identify markings with $M$ and let $z$ be the fixed period. Choose a rational isometry $C$ in the real identity component such that $Cz$ is in the patch. Indeed the orthogonal Cayley parametrization by skew operators gives rational points dense near the identity since the form is rational. The closure of rational points thus contains an identity neighborhood, hence the entire identity component, which acts transitively on the oriented positive-plane domain. Picard number one is invariant under rational changes of marking.

Put $B=C^{-1}M$ and fix $c\in\mathbf Z_{>0}$ with $c e_1,c e_2\in B$, where the special vectors are **exactly** the two of VII.24. Let $D_n$ multiply both $e_i$ by $(n+1)/n$, scale the two partners inversely, and fix the orthogonal complement. Keep the Hodge structure fixed with integral lattice $D_n B$. Its marking by $C D_n^{-1}$ has period tending to $Cz$; gluing the square-two polarization realizes every lattice by a smooth double plane. Via local marked charts one may use branch equations converging in an equation-space neighborhood. This is a sequence of isogenous models, not a flat Hodge class deforming on an open set.

For any multiplier $b=a+m\theta+l\theta^2$ of $D_nB$, the three quantities $49a,49m,49l$ are integers: $b$ is integral and the power basis has trace discriminant 49, so solve the three trace equations by adjugates. Testing the pairing on $c(n+1)e_i/n$ gives $-lc^2(n+1)^2/n^2$ and $(m-l)c^2(n+1)^2/n^2$ integral. Coprimality gives

$$n^2\mid49c^2m,\qquad n^2\mid49c^2l.$$

Thus the projected lattice of multiplier coefficients lies in $(n^2/(49c^2))\mathbf Z^2$, so the order discriminants grow at least as a positive constant times $n^8$ by the same covolume argument as in VII.21. If $b$ is nonscalar then $m^2+ml+l^2\ge n^4/(49c^2)^2$. The variance and componentwise projection estimate of VII.24 force the strict surface-degree bound $\sqrt{14}\, n^2/(147 c^2)$. Apply VII.22 for the statement about finite-type lists. The constant is for a fixed choice of $C$, not uniform over all pairs of directions approaching the same patch.

**Stronger reciprocal test.** Enlarge the fixed $c$ to put both partners $c f_i$ in $B$ as well. Since the two partners are $v,u$ in the reverse order, testing $cn f_i/(n+1)$ gives the very same divisibilities by $(n+1)^2$. The integer $n^2$ in the coefficient lower bound therefore improves to $[n(n+1)]^2$ by coprimality. The [independent sieve and density proof](../reviews/vii-rm-sieve.md) gives the corresponding discriminant asymptotics and explains why fixed rational directions matter. These are costs for the specified sequences, not an intrinsic complexity exponent attached to a neighborhood.

**Distinction.** K3 moduli here means local polarized period charts. The resulting sextics lie on the equal-block family, not in every open set of sextic fourfolds. The conclusion concerns the complexity required *if* a detecting cycle exists. It does not exhibit a single class orthogonal to all algebraic cycles.

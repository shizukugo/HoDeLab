# Positive surface transfer — referee check

**Passes, with effective integral surface cycles (multiplicities retained) and $c>0$ a clearing integer.** The proposed coefficient $6c$, degree bound $2D$ and common divisor twist $2D$ are valid. In fact one can divide the output cycles by three **integrally**, improving these to $2c$, $2D/3$ and $2D/3$. Only the primitive projection of the input class needs to equal $cA$.

1. **Weights and base ideal.** On $S_f:w^2=f(x)$ the $x_i$ never vanish simultaneously; $h_f$ is pulled back from the plane. The cubics and $w$ embed by $3h_f$: on $x_i^3\ne0$ their ratios recover $x_j/x_i$ and $w/x_i^3$. On this chart $q_f$ adjoins a root of the monic cubic $u^3=w$, so is finite flat of degree three even over the branch. Also $q_f^*h_f=\mathcal O_{Y_f}(1)$. The product has degree nine. On $Y_f\times Y_g$, the six entries $vx_i,\epsilon uy_j$ have bidegree $(1,1)$ and generate the base ideal $(u,v)$ locally (some $x_i,y_j$ are units). Thus blowing up the reduced smooth center $B=C_f\times C_g$ resolves the system with exceptional multiplicity one, and $H=m^*h_X=L-E$ is base-point-free, as is $L=p^*q^*(h_f+h_g)$.

2. **Excess and signs.** Take flat inverse-image cycles with their generic scheme lengths, not reduced inverse images. Drop components supported on $B$ and take strict transforms with coefficients unchanged. For each sign $p^*q^*[Z^\pm]-[U^\pm]$ restricts to zero off $E$, so is in the Gysin image of $H^2(E)$ by localization and purity. The lift of $\tau$ negating $u$ need not fix $E$ pointwise: it fixes $B$ and preserves $\mathcal O_E(1)$, so is trivial on $H^2(E)$ by the projective bundle formula. The correction therefore pushes to a $\tau$-invariant class. The same argument works for all excess, including dropped center components. Push surfaces by their generic degrees, sending contracted components to zero. With $V^\pm=m_*U^\pm$, $J=m_*p^*q^*=3K$,

   $$(1-\tau_*)[V^+-V^-]=(1-\tau_*)J[Z^+-Z^-]=2cJ(A)=6cK(A).$$

   In fact if $j_f,j_g$ denote the two double-plane involutions, either lifts to a sign change inducing $\tau$ on $X$. Hence $(1-\tau_*)J=2J\pi_{--}$ for $\pi_{--}=(1-j_f)(1-j_g)/4$. On degree four this projects precisely onto the tensor of the two primitive $H^2$ spaces. Thus projected action suffices even without pure input; ambient or mixed Künneth corrections need not be constructed.

3. **Degrees.** No component of $U^\pm$ lies in $E$, so $E\cdot U^\pm$ is effective. Use $L^2-H^2=E(L+H)$ with $L+H$ nef, not an assumed sign of $E^2$. Projection formula and $p_*U^\pm\le q^*Z^\pm$ give

   $$\deg_X V^\pm=H^2U^\pm\le L^2U^\pm\le9(h_f+h_g)^2Z^\pm=\deg_{3(h_f+h_g)}Z^\pm.$$

   Each of $W^+=V^++\tau_*V^-$ and $W^-=V^-+\tau_*V^+$ has degree at most $D$; together at most $2D$. No extra degree-six factor occurs in pushforward.

4. **Optional integral improvement.** Simultaneous multiplication of $u,v$ by a cube root fixes both $q p$ and $m$, preserves the strict-transform cycles with multiplicities, and acts freely off $E$. Over a surface image, a three-element orbit of components contributes thrice a single pushforward. A stable component has a faithful order-three action on its function field over the image field, so its generic degree is divisible by three. Thus each $V^\pm$ is divisible by three as an actual integral effective cycle. Use $(W^+/3-W^-/3)/(2c)$ for $K(A)$; each numerator degree is at most $D/3$. This argument deliberately omits exceptional components.

5. **Common divisor.** Write $S$ for the union of the reduced surface supports. For any $x\in X\setminus S$, choose a plane through $x$ disjoint from $S$: planes through $x$ have dimension six, the incidence with $S$ at most $2+3=5$. Choose a line inside this plane missing $x$ and project from it to $\mathbf P^3$. This is regular on $S\cup\{x\}$, and the image of $x$ misses the image of $S$. On each projective surface the map is finite since its pullback of $\mathcal O(1)$ is ample. Each image is a hypersurface of degree at most its source degree. Substitute the four projection linear forms into the product of their defining equations. It vanishes on $S$, not at $x$, giving a nonzero restriction to $X$ of twist at most $\deg S\le2D$ (in fact $\le2D/3$ by step 4). This is a polynomial substitution, **not** a globally regular projection on $X$. If desired pad to a common integer twist by linear factors nonvanishing at $x$, proving no base points away from $S$.

For fractional effective input coefficients, clear denominators before computing $D$; weighted fractional degrees alone need not bound the degree of the reduced supports.


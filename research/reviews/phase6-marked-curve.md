# M121 · The marked-curve normal bound and equality constraints

RationalStein, independent application of [M120](phase6-big-normal.md). The origin of the equality constraints is the full family of weighted section counts, not just the volume at the normal class.

**The general big-normal theorem passes.** I obtain a new test on marked curves, including a sharp equality obstruction.

### Marked-curve criterion

Let $C\to\mathbf P(S_d)$ be a nonconstant projective curve of degree $e$ carrying the marking globally over its smooth-fiber open (take the finite marking cover first). Suppose the total incidence $Z\subset C\times\mathbf P^5$ has only ordinary multiple points of multiplicities $m_p$. Then
$$
\boxed{\sum_p m_p^6<6ed^5\quad\Longrightarrow\quad
\text{every invariant rational degree-four Hodge class on the fibers is algebraic}.}
$$
In particular, for sextics with nodal total space the threshold is **strictly fewer than $729e$ nodes**. This concerns total-space singularities, not singular fibers.

Indeed blow up the singular points of the ambient sixfold. On the smooth strict transform $Y$, the normal line is
$$
N=dh+ef-\sum m_pE_p.
$$
The initial section count has leading term $6ed^5k^5/5!$; imposing order $km_p$ at an ordinary multiplicity-$m_p$ point costs $m_p^6k^5/5!+O(k^4)$. Thus $N$ is big. The ambient blowup has algebraic $H^4$; the theorem gives degree-four HC on $Y$, and invariant cycles plus polarizable splitting supplies the Hodge lift. No prior detecting cycle is used.

### Stronger obstruction, including equality

Suppose instead an invariant marking is nonalgebraic. Take its Hodge lift orthogonally away from the algebraic classes of $Y$ using an ample polarization $L=h+cf-\epsilon\sum E_p$, as in KT3–4. Call this lift $x$, put $A=\int_X(\rho x)^2>0$, $H=\int_Y h x^2$, and $z_p=\int_{E_p}x^2$. Then $x$ is primitive, $j_*x=0$ by the ambient blowup basis, and $x^2$ pairs nonnegatively with **every effective divisor** by the intersection-cohomology argument of M120. In particular
$$
dH+eA=\sum m_pz_p.
$$
More generally the same section count proves
$$
aH+bA-\sum u_p z_p>0
\quad\text{if}\quad
a^4(ae+5db)>\sum m_pu_p^5,\qquad a,b,u_p>0.
$$
Hence the lower bound $6ed^5$ is necessary even counting **only the points with $z_p\ne0$**.

At equality the displayed linear form supports the smooth boundary of the displayed volume cone at $(a,b,u)=(d,e,m)$. Differentiating the boundary equation gives the necessary identities
$$
\boxed{z_p=A(m_p/d)^5,\qquad H=5eA/d.}
$$
For nodes $z_p=2l_p^2$ with rational ruling coefficient $l_p$. Thus at precisely $729e$ sextic nodes, a rank-one primitive invariant Hodge line can remain nonalgebraic only if its intersection norm belongs to $6(\mathbf Q^\times)^2$. Also the nonalgebraic defect has dimension at most one at equality: any nonzero vector in its orthogonal-lift space must have every ruling coordinate nonzero. More generally the nodal-coordinate minimum-distance bound gives defect dimension at most $k-\lceil 3ed^5/32\rceil+1$ when positive.

The threshold exactly matches KT6's balanced moving complete intersections, including their trace norms. Unbalanced moving tuples enter the strict range: for even $e$, factors of equal base degree $e/2$ with spatial degree pairs $(2,4),(3,3),(3,3)$ give $675e$ ordinary total nodes by the same transverse count as KT6. The criterion applies to every invariant marking there, not just the presentation class.

### No-go and degree distinction

For the general theorem take the Lefschetz orthogonal complement of $j^*H^q(M)+N^1H^q(Y)$. It is primitive since it annihilates $L H^{q-2}(Y)$; restriction to each prime divisor is intersection-cohomologically primitive since the dual pushforward has coniveau one. The class $j_*x$ is primitive in degree $q+2$ by ambient orthogonality. Hodge–Riemann has opposite signs in degrees $q,q+2$, contradicting strict positivity against the big normal line. This works on individual Hodge components with their Hermitian pairing.

Consequently if $h^{4,0}(M)=0$, **no such $Y$ of dimension at least five can dominate a fourfold with nonzero volume forms**, even rationally. In particular projective-coordinate orbit constructions, generically finite alterations of isotrivial fourfold families, and models dominating external powers of a CY fourfold cannot establish this bigness. For $X^r,\ r\ge2$, degree **four** already obstructs a birational model of dimension $4r$; it is unnecessary and incorrect to apply the theorem in degree $4r$ on that model. On a fourfold itself degree four is outside the theorem.

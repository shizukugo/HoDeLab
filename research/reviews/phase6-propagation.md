# M96-R · Reduced centers: propagation and correction to the pointed incidence

CrossProof, audit of [selective resolution](../proofs/vi-selective-nodes.md). Use the unrestricted-incidence repair in §3 instead of the dominance assertion for slices through a fixed anchor. In §4 apply the cited perfect pushforward to the smooth projective-space projection **after** factoring the lci morphism; the original morphism is not asserted flat.

**Verdict: the theorem extends to arbitrary reduced $P$.** The propagation is not a Hartogs argument for the Hessian determinant. It follows from the unique Cayley–Bacharach relation on the threefold slice, using a Cartier transform that retains exceptional components at higher-multiplicity points.

I also found a gap in §5 for linear selected components. It is repairable by using unrestricted slices and a primitive intersection pairing to prevent cancellation under norm.

## 1. The canonical representative and the first ordinary component

The norm and comparison arguments in §2 are correct. The top shifts are $N(d-1)$ and $2d+ue=Ne$, with difference $s$; the fourth comparison coefficients have degree $4(d-1)-2d=2d-4$. The top comparison gives the generator of the annihilator, not just an arbitrary element of it.

The nonzero real primitive marking has nonzero self-pairing by Hodge–Riemann. Under the residue pairing this gives $\lambda(p)\ne0$, so not all $c_J$ belong to $P$.

For **reduced** $P$, some component therefore has generically nonzero fourth comparison modulo its prime. On its smooth locus $\Delta\in\mathcal I^2$, and the comparison minors detect precisely the rank of the normal Hessian. Thus at least one component is generically ordinary. A general four-plane meets every component transversely in the good smooth locus, so the selected finite reduced scheme $\Sigma$ contains at least one ordinary node.

The following argument forces all the remaining selected points to be ordinary as well.

## 2. Propagation lemma for a reduced AG slice

Let $B\subset A=\mathbf P^4$ have degree $d$, singular at every point of a finite reduced set $\Sigma$. Assume its degree-$a=2d-5$ evaluation has precisely one relation, nonzero at every point. Suppose one selected point is an ordinary node.

**Then every selected point is an ordinary node.** No assumption is needed on unselected singularities.

Blow up all selected points:
$$
\pi:\bar A\longrightarrow A,\qquad E=\sum E_j.
$$
The essential change is to take the effective Cartier divisor
$$
D=\pi^*B-2E,
$$
**not necessarily the strict transform**. At a point of multiplicity $k>2$ it contains $E_j$ with multiplicity $k-2$.

### A. The global obstruction is one-dimensional and detected at the good node

The exceptional-divisor sequences give
$$
R\pi_*\mathcal O_D=\mathcal O_B,\qquad H^2(D,\mathcal O_D)=0.
$$
Adjunction gives $K_D+D=aH-E$. The sequence
$$
0\to\mathcal O_{\bar A}((a-d)H+E)
\to\mathcal O_{\bar A}(aH-E)
\to\mathcal O_D(aH-E)\to0
$$
identifies $H^1(\mathcal O_D(aH-E))$ with $H^1(\mathcal I_\Sigma(a))$. The same calculation after adding $E_j$ identifies it with the corresponding group for $\Sigma\setminus\{p_j\}$, which is zero by the full-support relation. Consequently
$$
h^2(\mathcal O_D(-D))=1,\qquad
H^2(\mathcal O_D(-D-E_j))=0
\quad\text{for every }j. \tag{A}
$$
These calculations remain valid for nonreduced $D$, which is projective Gorenstein.

Use the two-term complex
$$
K=[\mathcal O_D(-D)\longrightarrow\Omega^1_{\bar A}|_D]
$$
in degrees $-1,0$, avoiding any claim of left-exactness of the ordinary conormal sequence at multiple components. We have $H^2(\Omega^1_{\bar A}|_D)=0$: use the ambient restriction sequence, $H^2(\Omega^1_{\bar A})=0$, and
$$
R\pi_*\Omega^1_{\bar A}(-D)=\Omega^1_A(-d).
$$
The latter follows from the blowup differential sequence since $\Omega^1_{\mathbf P^3}(-2)$ is acyclic. The Euler sequence gives $H^3(\Omega^1_A(-d))=0$.

Thus $\mathbb H^1(K)\twoheadrightarrow H^2(\mathcal O_D(-D))$. At the good node $g$, $Q_g=D\cap E_g$ is a smooth quadric and Cartier in $D$. By (A) restriction from the one-dimensional obstruction space to $H^2(Q_g,\mathcal O_{Q_g}(-2,-2))$ is injective. The map of conormal complexes to the quadric conormal sequence therefore gives a class with nonzero ruling difference.

The map $K\to\Omega_D^1$, followed by restriction to the reduction and the proper Du Bois comparison, gives that same nonzero ruling difference in ordinary cohomology. This uses functoriality and degeneration, not Du Bois singularities; see [Kovács, Theorem 2.1](https://arxiv.org/pdf/1109.5569#page=5). Rationality of restriction and $H^2(\mathcal O_D)=0$, followed by the exponential sequence and GAGA, give an algebraic line bundle $L$ on $D$ with nonzero ruling difference at $g$.

In particular its obstruction
$$
o(L)\in H^2(\mathcal O_D(-D))
$$
to lifting to $2D\subset\bar A$ is nonzero. Otherwise restriction would lift $L|_{Q_g}$ to the double quadric in $E_g$. Its first Chern class would then come from $H^1(\Omega^1_{\mathbf P^3}|_{Q_g})$, whose image is the ambient line, a contradiction.

### B. Any selected nonnode would kill that obstruction

Suppose $p$ is a selected nonnode. The exceptional fiber of $D\to B$ over $p$ is either a singular quadric in $\mathbf P^3$ or the whole $\mathbf P^3$. In every case its Picard group is generated by the ambient hyperplane:

* rank three: the quadric cone, by contraction of the negative section on its Hirzebruch resolution;
* rank two: two planes with equal degrees on the common line;
* rank one: the double plane, since its square-zero ideal is $\mathcal O_{\mathbf P^2}(-1)$;
* multiplicity at least three: $\mathbf P^3$.

Twist $L$ by an ambient multiple of $E_p$ to make its restriction trivial. This does not change $o(L)$ or the good ruling difference.

In fact the twisted bundle is trivial on a neighborhood of this fiber. Write $k=\operatorname{mult}_pB$ and $f_k$ for its initial form. Locally the equation of $D$ is
$$
z^{k-2}(f_k+z f_{k+1}+\cdots)
$$
with $z$ an exceptional parameter. For the filtration by the pullback of the point ideal the successive graded pieces are
$$
\mathcal O_{\mathbf P^3}(j)\quad(j<k-2),\qquad
\mathcal O_{V(f_k)}(j)\quad(j\ge k-2).
$$
Indeed the initial relation is $z^{k-2}f_k$. All these sheaves have vanishing $H^1$, by the hypersurface sequence in $\mathbf P^3$. The trivializing section therefore lifts compatibly through every infinitesimal fiber. [Formal functions](https://stacks.math.columbia.edu/tag/02OC) gives a section germ generating on the fiber; properness gives generation over a neighborhood.

Now compute $o(L)$ by Čech lifts of transition units to $2D$. Choose identical trivializations and identity lifts on the opens meeting the exceptional fiber. The resulting obstruction cocycle is zero on intersections of those opens. Elsewhere the exceptional equation is invertible, so divide the cocycle by it, taking zero on the former intersections. This is a cocycle in $\mathcal O_D(-D-E_p)$ mapping to $o(L)$. The argument does **not** require the exceptional equation to remain a nonzerodivisor on $D$.

By (A) this group vanishes, contradicting $o(L)\ne0$.

This proves propagation. Applied to §3, every component of reduced $P$ is generically ordinary, without any lci-in-codimension-one hypothesis.

## 3. Repair of §5

The assertion that general four-planes through the fixed anchor $p$ give an incidence dominating every top singular component fails if the component containing $p$ is linear. Its general proper four-plane intersection through $p$ consists only of $p$. This affects the reducible extension and potentially the nonreduced one.

A clean repair uses unrestricted four-planes:

1. Choose a very general slice $B$, its line bundle $L_0$ from §4, and a Weil class $E_0$ on $Y$ lifting its class on $B_{\rm reg}$. This is exactly successive applications of [Ravindra–Srinivas, Theorem 1](https://arxiv.org/pdf/math/0511134#page=1), including the last cut from dimension four to three.
2. On a smooth further section $B'$, (10) gives
   $$
d(E_0|_{B'})^2-(\deg E_0)^2<0.
$$
   This calculation only needs the agreement on the regular locus, so it can precede the spread argument.
3. Twist $L_0$ by a sufficiently positive relative ambient bundle $kH-E$ to realize a Cartier divisor. Its restriction to $B'$ changes only by an ambient class. The initial very general slice avoids the nondominating images of all the countably many relative Cartier-Hilbert strata. Thus this particular bundle belongs to a dominating family.
4. On the connected dominating family the pairing of the varying restriction against
   $$
E_0|_{B'}-\frac{\deg E_0}{d}H
$$
   is constant and strictly negative. Take a generically finite multisection and norm over a finite étale open. The pairing is multiplied by its positive degree, so **the norm cannot cancel**. This avoids every ruling-orientation issue.
5. Descend from the unrestricted Grassmann incidence over $Y_{\rm reg}$ as in §5. Its projection to $Y$ is now a smooth Grassmann bundle everywhere. The good open meets the generic fiber over every top singular component, including the linear ones. Rational sections over their function fields give the required extensions of the corrected line bundle near each generic point. Shrink away the lower-dimensional intersections as proposed.

The descended divisor has nonzero primitive restriction by the maintained pairing and Hodge index. In the reduced nodal case the extension across selected generic components is even simpler, since their partial blowup is smooth.

## 4. §§6–9

The remaining calculations pass.

* The cross-intersection is concentrated on the smooth $S_q$, where the regular-sequence comparison gives (8). Both degree scalings in (9) are correct. The signs in (10)–(11) agree with Cartier self-intersection and $E_j^4=-1$. For the nonreduced calculation the perfect class $i_*(L_B-1)$ and leading Riemann–Roch terms give precisely the length factors; ordinary Poincaré duality for the singular ambient blowup is unnecessary.
* The first-order motion of the selected center is intrinsic modulo its ideal, and the invertible quadratic form gives the required displacement. The complement has codimension at least four in $Y$, giving the stated $H^2$-vanishing. General $M$-cuts leave an omitted locus of dimension at most $n-3$, hence codimension at least $n+3$ in $X_q$.
* The projective pushforward is perfect: factor through a closed immersion into projective space over the smooth dual-number target, using the source's relative lci property, then apply projective perfect pushforward and base change ([Stacks 0A1H](https://stacks.math.columbia.edu/tag/0A1H)). To avoid any implicit Hodge degeneration assertion on nonproper $U$, extend the central $K$-class to $X_q$ by localization. Chow localization is an isomorphism in codimension $n$ because of the omitted codimension. Thus its Chern class in algebraic Hodge cohomology restricts to exactly the class used in the Atiyah/Kodaira–Spencer argument.
* Swapping complementary factors changes the primitive sign, and the $P_d$ infinitesimal calculation supplies the remaining generators. The socle-line identification is valid; there is no assumption that the comparison residue itself is the desired actual Hodge class away from the supplied point.
* Closure over the connected smooth tuple open and refined restriction preserve the flat nonzero primitive class. The annihilation equations extend by continuity and rational proportionality follows at the original fiber. No flatness of the naive special-fiber intersections is needed.
* In §9 the horizontal generators themselves have degree $d-1$; their correction coefficients have degree $e-1$. The multiplier caveat remains necessary.

**Conclusion:** with the unrestricted-incidence repair, the selective proof gives the desired algebraicity theorem for arbitrary reduced horizontal $P$. The propagation argument requires reduced selected points; it does not establish the unrestricted nonreduced case.

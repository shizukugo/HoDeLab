# M36 · All limiting directions at the square, including sextics

**Internal argument.** Retain [M35 §§1,3](../reports/VI_SQUARE_RECOVERY.md) with the following changes. Take **$e\ge5$**, discard binary injectivity altogether, and replace the weighted cubic test by the weighted quartic test below. Thus the center has $e^2$ ordinary nodes, all on the plane, no other singularities, and plane gradients $(A,B,0)$, with $C=F_{ww}|_\Pi$ nonzero at every node. Require no three collinear nodes. No condition on the rank of the binary restriction for a limiting line is imposed. For very general plane intersections these hypotheses hold, with only a Zariski-open restriction for any prescribed finite list of rational vectors.

**Conclusion.** For every fixed $0\ne\gamma\in\mathbf Q^{e^2}$, on all sufficiently nearby smooth members for which $\sum\gamma_i\delta_i$ kills the double-pole periods, **all** squared coefficients coincide and are nonzero, and the class is a rational multiple of the difference of two actual planes meeting along a line. This includes a fixed rational Hodge class in the vanishing span. The neighborhood is allowed to depend on the vector. In particular it is uniform at bounded denominator and square. The conclusion applies to the meridian calculation of [M33](vi-detection.md) with this specified kind of center, not to arbitrary singular fibers with the same number of nodes.

The argument uses a quadratic comparison at a **moving algebraic family**, not a second derivative along a chosen arc through the central equation. It does not assume that the central linearized period equations cut out a smooth germ.

## 1. Geometric lower family, without tangent upper bounds

The notation $p_i(F),\rho_i,H_i,J_i,\mu_i,b_i,B_i,a_i,\eta$ and the affine normalizations are those of M35 §3. In particular $J_i$ is the **determinant** of the two-by-two matrix $M_i$ with rows $dA,dB$ in the affine plane at the node, $\mu_i=1/J_i$. Write $C_i=C(p_i)$. The relation $[a]$ at the center is $[\mu_i L_i]$, $L_i=L(p_i)$. Scale $L$ so that the chosen nonzero chart entry is one. There are at most two indices $E$ with $L_i=0$. For any sequence of smooth solutions tending to the center we pass to a convergent projective relation in this way. The entries of $a$ at a smooth solution are proportional to $\gamma_i b_i\sqrt{\rho_i}$, hence they are zero exactly at the zero weights. These weights occur only in $E$. Use the parameter $\eta$ of M35 (2), so $\rho_i=\eta a_i^2/(\gamma_i^2 b_i^2)$ whenever $\gamma_i\ne0$.

Let $Y$ in $(F,a)$ be the **geometric** central family of M35 §4, consisting of a moving center plane, a constant projective normal direction, equations with both corresponding jets zero, and a projective line on the plane supplying the normalized coefficients. This is an embedded smooth germ: injectivity of its differential uses only the independence of $A,B$, the absence of a linear syzygy of a degree-$e$ complete intersection, and $C_i\ne0$. For fixed $m\ne0$ let $W_m$ in $(F,a,\eta)$ be the **geometric** lifted paired family of M35 §6:
$$
 F|_{u=v=0}=(w^2-\tau L^2)D,\quad
 \rho_i=\tau l_i^2 U_i,\quad \tilde a_i=\epsilon_i b_i l_i\sqrt{U_i},\quad
 a_i=\tilde a_i/\tilde a_j,\quad \eta=m\tau\tilde a_j^2. \tag{1}
$$
Here $l_i=L(z_i)$ at the nearby root of the two plane gradients in the chosen decomposition. Use $j$ with $a_j=1$. The construction, immersion, choice of signs and actual plane difference on this family use **none** of M35's binary injectivity or upper dimension bounds: its moving planes are given by (1), integrality and the square $2e^2$ give unit coefficients as in M35 §6, and the central form of $[a]$ follows by squaring. In particular $\eta$ is a submersion on $W_m$ and its zero slice is $Y$. We prove that solutions must actually lie on $W_m$.

**Weighted quartic test.** A quartic $P$ with $P(p_i)=c_i L_i^4$ for prescribed nonzero rational $c_i$ must equal $c L^4$ identically. We impose this only for very general $Z$ (or a finite list as above). The proof of M35 §2 applies with eighteen independent ordered points. With $L$ normalized there are $2+15=17$ parameters, hence dimension at most $35<36$ for the bad tuples if $P$ is not proportional. With $D_e=\binom{e+2}2$, degree-$e$ evaluation on $Z$ has rank $D_e-2\ge19$, so there exists an independent eighteen-tuple. Pencils containing a bad independent tuple have dimension at most $35+2(D_e-20)<2(D_e-2)$. Taking closures, and then the countably many rational assignments if necessary, proves the assertion.

## 2. A velocity criterion that does not divide by the limiting line at the nodes

Suppose a tangent vector $(V,\dot a)$ at the center satisfies the linearized relation $\sum a_i B_i=0$ and $\dot\rho_i=0$ off $E$. Then $\dot\rho_i=0$ everywhere: degree-$d$ evaluations cannot be supported on at most two nodes, by duality with degree $e-4\ge1$. Write $n_i$ for the $w$ coordinate of the critical-point velocity in the central frame. Testing with $wR$ for all degree-$(K-1)$ forms gives
$$ L_i n_i=Q(p_i) \tag{2} $$
for a quadric $Q$ on the plane by complete-intersection duality. If $L\mid Q$, the vector belongs to $TY$. Indeed, write $Q=Lh$. Subtract a motion in the $u,v$ directions so that $V|_\Pi=0$; this is possible since $V|_\Pi$ belongs to $(A,B)_{e+1}$, and does not change $n_i$. The differentiated critical equations along the plane now force both first normal velocities to vanish, and the $w$ equation reads $g_i+C_i n_i=0$ with $g=\partial_w V|_\Pi$. Thus $g+Ch$ is supported on $E$ in degree $e$. Duality with degree $e-3$ kills these entries too, so $g+Ch$ is a constant combination of $A,B$. This is exactly the remaining plane and direction motion of M35 §4. The remaining coefficient velocity for a fixed equation is a projective line velocity. This proves the criterion without any conclusion from a binary restriction map.

## 3. Balancing the weights away from the limiting line

Project $(F,a)$ to $Y$ in local smooth coordinates, subtracting a point $(F^*,a^*)$. Write $r$ for the norm of the difference and set $t=\max(r,\sqrt{|\eta|})$. Pass to limits after dividing the difference by $t$ and $\eta$ by $t^2$, denoting the latter limit by $k$. The velocity is transverse to $TY$ in the chosen chart, possibly zero. It satisfies §2 since $\rho_i=O(t^2)$ off $E$ and both points satisfy the relation. Let $n_i$ be as there. At nonzero weights,
$$ \rho_i/t^2\longrightarrow k C_i L_i^2/(\kappa\gamma_i^2) $$
by M35 (1). At zero weights $a_i=0$ exactly.

Evaluate the relation at the solution on the square of the **projected center's** normal coordinate $w^*$ times $R$ of degree $K-2$. The critical displacement relative to this center in that coordinate, divided by $t$, tends to $n_i$. The identity $B_i(P)=P(p_i(F))+\rho_i\Psi_i(F)(P)$ and the Morse moment in M35 §3 give $\Psi_i(F_0)(w^2R)=2R(p_i)/(3C_i)$. Dividing by $t^2$ and using the dual degree three gives a cubic $T$ with
$$ L_i n_i^2+\frac{2k}{3\kappa}\frac{L_i^3}{\gamma_i^2}=T(p_i). $$
At zero weights the left side means zero; use any nonzero rational value for that squared weight since $L_i=0$. Multiply by $L_i$ and use (2):
$$ (LT-Q^2)(p_i)=\frac{2k}{3\kappa}\frac{L_i^4}{\gamma_i^2}. \tag{3} $$
If $k=0$, the quartic on the left is identically zero because $e\ge5$. Thus $L\mid Q$, forcing a geometric tangent by §2. This contradicts transversality since $r/t=1$ eventually when $k=0$. If $k\ne0$, apply the weighted quartic test after dividing by the common factor. It gives $\gamma_i^2=m\ne0$ off $E$. No comparison of the orders of the original smoothing parameters was assumed.

## 4. A second-order test based at nearby pairs

Define residuals on the full affine chart by
$$ h_i=\rho_i-\eta a_i^2/(m b_i^2),\qquad f_P=\sum_i a_i B_i(P). $$
At a solution $f_P=0$ and $h_i=0$ off $E$. Project to $W_m$ by local coordinates **preserving $\eta$**, possible by §1. From now on a star denotes this paired point, not the previous central projection. Suppose there is a sequence not on $W_m$ and let $\delta>0$ be the distance to this projection in those coordinates. Use ordinary ambient differences divided by $\delta$ and take a limiting velocity. It is nonzero and transverse to $TW_m$, with $\dot\eta=0$; hence it satisfies the hypotheses of §2. We must rule it out even if $\delta$ is much smaller than $|\eta|$.

In affine frames adapted to the paired point take any of the following degree-$K$ tests, kept **fixed** while differentiating in ambient variables:
$$ P=uR,\quad vR,\quad (w^2-\tau L^2)R, \tag{4} $$
where $R$ has the complementary degree. Each vanishes on both paired planes. For a smooth paired point put
$$ \theta_i=\frac{a_i^* B_i^*(P)}{2\rho_i^*},\qquad \mathcal F_P=f_P+\sum_i\theta_i h_i. \tag{5} $$
**Both the value and the entire first differential of $\mathcal F_P$ vanish at the paired point.** For an equation variation $V$, differentiating the period of the flat plane difference at this member gives the triple-pole numerator $-2PV$. Its integral over each plane vanishes: in [Villaflor Loyola, Theorem 1.2](https://arxiv.org/html/1812.03964v5#S1.Thmthm2) write $F=\sum f_jg_j$ with the three linear plane equations $f_j$. The adjugate applied to the gradient equation for $F$ gives $f_j\det\operatorname{Jac}(f_1,g_1,\ldots,f_3,g_3)\in J^F$, so the formula kills any numerator in the plane ideal. No deformation of these planes along $V$ is assumed. With the local sphere coefficients held fixed, this says
$$ \sum_i a_i^*\left(dB_i(P)+ B_i^*(P)(db_i/b_i+d\rho_i/(2\rho_i))\right)=0 $$
at the paired point. Differentiating $h_i$ in (5) cancels exactly these additional terms and the arbitrary $da_i$ terms; the $d\eta$ term vanishes by $f_P=0$. This proves the assertion for smooth pairs.

There is also a direct check of the pole derivative, independently supplied by two referees. For each plane separately, express $PV$ as a sum of products $P'V'$ of the same two degrees with $V'$ in that plane ideal: move the defining linear factor into the degree-$d$ part, term by term. Differentiating the identically zero double-pole integral of the plane on $F+sV'$ kills the triple-pole integral of $P'V'$. Only the comparison member needs to contain the planes.

**No blowup of the Taylor coefficients.** The $\theta_i$ extend holomorphically over the paired family. Work in moving affine graph frames for $\Pi$ and the direction. At $z_i$ on the center plane of (1), the gradient of the equation is divisible by $\tau l_i$ by the decomposition in M35 §6. The critical displacement from $z_i$ is therefore divisible by $\tau l_i$ by the invertible averaged Hessian. Hence for each linear test in (4), $B_i^*(P)$ is divisible by $\tau l_i$, and for the quadratic test by $\tau l_i^2$ (use also $B_i(P)-P(p_i)=\rho_i\Psi_i(P)$). Together with (1) this proves extension. The differential identity extends by density as well. Consequently Taylor remainders for (5), with the starred coefficients and tests held fixed, are uniform as the pairs approach the center.

For $i\in E$ the central values for the two linear tests, as an ordered column, are
$$ \mu_i R_i (M_i^t)^{-1}dL. \tag{6} $$
Indeed at $z_i$ the tangential gradient is $-\tau(2l_iD_i\,dL+l_i^2 dD_i)$. Dividing the displacement by $\tau l_i$ and taking the limit at a zero of $L$ yields first two normal coordinates $(M_i^t)^{-1}C_i dL$ by the two tangential Hessian equations. The $\rho_i\Psi_i$ contribution then vanishes after division, and $a_i^*/l_i\to\mu_i$, $\rho_i^*/(\tau l_i^2)\to C_i/2$ in compatible frames. This gives (6). In particular the columns on $E$ can be separated since $dL\ne0$ at a finite zero and the $R$ evaluations separate up to two points. Applying the uniform quadratic Taylor bound for (5) to these tests, at the unstarred solution, now gives
$$ h_i=O(\delta^2)\qquad (i\in E). \tag{7} $$
The estimate must not be deduced from equality of the weights at those nodes, which is still to be proved.

For the quadratic test the limiting coefficient at **every** node is
$$ \theta_i^0=-\frac{2a_i^0 R_i}{3C_i}. \tag{8} $$
In fact the critical evaluation divided by $\rho_i^*$ tends to $-2R_i/C_i$ from $-\tau L^2$ (the displaced $w^2$ gives zero), and the moment supplies $2R_i/(3C_i)$. Use the holomorphic divisions above when $l_i=0$. Thus $\theta_i^0=0$ on $E$. By (7) we have $\mathcal F_P/\delta^2\to0$ at the unstarred solutions.

Compute the same limit from Taylor expansion at the paired points. It is the quadratic Taylor coefficient at the center along the limiting velocity, since both constant and linear terms are identically zero, not merely small. Let $r_i'$ denote the quadratic coefficient of $\rho_i$ along the straight limiting velocity. Since $\dot\rho_i=0$, the quadratic coefficient of the limiting row on $w^2R$ is $n_i^2 R_i+2r_i'R_i/(3C_i)$; its value and first derivative are zero. In $h_i$ the quadratic coefficient is exactly $r_i'$ because $\eta=\dot\eta=0$ at this limit. Formula (8) cancels the entire $r_i'$ contribution. What remains is
$$ \sum_i\mu_i L_i n_i^2 R_i=0 \quad\text{for every }R\text{ of degree }K-2. $$
Duality gives $L_i n_i^2=T'(p_i)$ for a cubic $T'$. Thus $Q^2=LT'$ on $Z$ by (2), hence as polynomials. It follows that $L\mid Q$. The criterion of §2 places the transverse velocity in $TY\subset TW_m$, a contradiction.

For comparison with the closest smooth result, [Kloosterman, Theorem 1.1](https://onlinelibrary.wiley.com/doi/10.1002/mana.202400066) constructs smooth degree-$d$ hypersurfaces with a prescribed codimension-one-intersecting pair and equality of the two relevant Hodge loci (for $d\ge6$, middle planes of dimension $\ge2$, all rational coefficients $\lambda\ne0,1$ in $[\Pi_1]+\lambda[\Pi_2]$). His discussion also distinguishes special members with excess tangent space. Here the input is a fixed vanishing vector near a singular equation, not an existing pair on a general smooth member. We do not extrapolate smoothness of the period scheme at special smoothings.

## 5. The recovered vector

All smooth solutions sufficiently near the limiting relation are therefore on the lifted pair family. This forces $h_i=0$ also on $E$ and excludes zero weights since $\rho_i\ne0$. Comparing the actual coefficient equations gives $\gamma_i^2=m$ everywhere. The projective lift fixes the sphere coefficients up to one scalar, not up to independent signs once the orientations have been chosen. The equality with the algebraic plane difference follows from M35 §6. Compactness of projective relation space gives the assertion for the fixed vector by the sequence argument.

Only the differential at an **explicitly constructed comparison pair** uses an algebraic cycle. The analytic estimates force the unknown solution into that family; they do not presume a cycle for the unknown class. The argument does not assert scheme-theoretic reducedness of the period equations. [Villaflor Loyola's Theorem 1.4](https://arxiv.org/html/1812.03964v5#S1.Thmthm4) assumes an existing pair on a general smooth member and the stated intersection-dimension inequality, which does not cover this common-line input. The theorem used here is his period formula, not that deformation conclusion.

# M54 · Finite nonlinear propagation without depth, and a smooth obstruction

**Problem.** The depth of the truncated period algebra in [M46](../reports/VI_NONLINEAR_FLOW.md) rules out first kernel degree \(d-2\) or \(d-1\) automatically. We replace it by explicit tests at the next two pole levels. Only the first new coefficient has to be tested when the weight is at least two. The proof also works on a moving incidence of successful directions rather than the entire kernel, at the price of its vertical codimension. The tests cannot simply be omitted, even for smooth marked period equations with actual tangent equal to the period tangent.

## 1. Statement

Use the notation and hypotheses of M46 except its depth condition. Thus \(X=V(F)\subset\mathbf P^{2n+1}\) is smooth of degree \(d\ge2n+2\), \(n\ge2\), with a nonzero primitive rational Hodge marking \(\alpha\). Work at smooth general points of a reduced irreducible local branch \(B\) of the marked period equations in affine equation space, with the marking continued flatly. Put
\[
S=\mathbf C[x_0,\ldots,x_{2n+1}],\quad K=nd-2n-2,\quad s=K+d,\quad
L_i(P)=\int_\alpha\operatorname{Res}\frac{P\Omega}{F^{n+i}},
\quad \deg P=K+id.
\]
Set \(\lambda=L_1,\ \mu=L_2,\ I=\operatorname{Ann}\lambda,\ J=(F_i)\). Use \(S_m=0\) for negative degrees. By [PS1](iv-period-square.md), \(S/I\) is Artinian Gorenstein of socle \(s\), \(J\subset I\), and the actual tangent \(W=T_FB\) satisfies \(J_d\subset W\subset I_d\) at the indicated general points.

Take
\[
a=\min\{m:I_m\ne0\},\quad b=d-a,\quad G=I_a,\quad
U_g=\{u\in S_b:gu\in W\},\qquad r_j=K+jb.
\]
In particular \(1\le a\le d-1\). Shrink the moving open so the finite ranks used in the construction are constant. First require
\[
\frac{n+1}{2}g^2\mu\in\lambda S_{d-2b}.
\tag{1}
\]
Here and below multiplication denotes contraction of functionals. Thus (1) is tested on \(S_{r_2}\). When it holds, define \(G_2\in S_{d-2b}\) by equality with \(G_2\lambda\). This is unique since \(d-2b<a\).

Only if \(b=1\), require in addition
\[
(n+1)gG_2\mu-\frac{(n+1)(n+2)}6g^3L_3
\in\lambda S_{d-3}.
\tag{2}
\]
Define \(G_3\) by the analogous equality. All tests have their full indicated numerator spaces, not just numerators divisible by a single chosen multiplier.

**Whole-kernel theorem.** Suppose \(\operatorname{codim}U_g\le q\le n\) and the applicable tests (1)–(2) hold for the entire moving kernel. Then the conclusion of M46 holds, with no condition on the depth of any ring. In particular there are homogeneous coefficient maps \(G_j(F,g)\), polynomial of degree \(j\) in \(g\), holomorphic in the base, taking values in \(S_{d-jb}\), with \(G_1=g\) and \(G_j=0\) if \(jb>d\). For any basis \(g_i\) of \(G_F\), the marking remains Hodge on the entire local graph family
\[
F(x)+\sum_{j=1}^{\lfloor d/b\rfloor}
G_j\left(F,\sum_i u_i(x)g_i\right)(x)=0,\qquad u_i\in S_b.
\tag{3}
\]
In (3) polynomiality means first use scalar coordinates \(z_i\) in the sum and then substitute \(z_i=u_i(x)\).

**One-direction theorem.** Form the relative projective zero locus of the applicable tests. Suppose it has a reduced irreducible component dominating the moving open in \(B\), of general fiber codimension \(e\) in \(\mathbf P(G_F)\). Suppose \(\operatorname{codim}U_g\le q\) at its general points and
\[
q+e\le n.
\tag{4}
\]
Then at a general point of this incidence there is an actual weighted equation \(F+\sum G_j z^j\), \(G_1=g\), preserving the marking on all graphs \(z=u(x)\), \(u\in S_b\) near zero. This does not assert simultaneous propagation of independent directions belonging to different roots.

For both theorems the hypotheses concern a moving open, not a single point with a possibly exceptional kernel. The numerical bound on \(U_g\) follows, for example, from a bound on the difference between actual codimension and \(\dim(S/I)_d\). No upper bound on that latter dimension is required.

## 2. The obstruction and the actual lift

Write \(G_0=F,\ G_1=g\), and use the coefficient notation
\[
M_j(P)=[t^j]\int_\alpha\operatorname{Res}
\frac{P\Omega}{(\sum_{\ell\ge0}G_\ell t^\ell)^n},
\qquad P\in S_{r_j}.
\]
Take coefficients before applying residue. A summand using \(m_\ell\) occurrences of \(G_\ell\), with \(v=\sum m_\ell\) and \(\sum\ell m_\ell=j\), has numerator degree \(K+vd\) and coefficient \((-1)^v(n)_v/\prod m_\ell!\) at pole \(n+v\). Thus every summand is a genuine homogeneous projective residue. Let \(O_j\) denote the coefficient computed with the denominator truncated immediately before \(G_j\). Inserting \(G_j\) subtracts \(nG_j\lambda\).

The identities \(M_0=M_1=0\) are Hodge type and first annihilation. Explicitly the next two are
\[
M_2=-nG_2\lambda+\tfrac{n(n+1)}2g^2\mu,
\qquad
M_3=-nG_3\lambda+n(n+1)gG_2\mu
-\tfrac{n(n+1)(n+2)}6g^3L_3.
\]
This proves that the stated finite tests give the required initial equations. They are closed homogeneous tests on the kernel bundle: use any local linear left inverse of multiplication against \(\lambda\) in the indicated degrees to obtain \(G_2\) on the whole ambient kernel before testing (2). The result on (1) is independent of this extension. The same convention will be used for later representers.

For the incidence theorem work on the nonzero affine cone over the chosen reduced component, denoted by \(Z\). Take its smooth open where projection onto \(B\) is submersive and the general relative dimension is attained. This open exists by dominance and generic rank in characteristic zero; equivalently apply the proper mapping theorem and generic smooth submersivity on the projective incidence before passing to its nonzero cone. The relative tangent \(T_gZ_F\) is a subspace of \(G_F\) of codimension \(e\). For the whole-kernel theorem simply take \(Z=G\) and \(e=0\).

At such a point and \(u\in U_g\), lift \(v=gu\) to any tangent vector of \(Z\). Differentiation of the identical equation \(M_1=0\) with numerator fixed gives
\[
2O_2(uP)=n\lambda(\dot gP),\qquad P\in S_{r_1}.
\]
Indeed the Gauss–Manin derivative at fixed numerator is
\(D_v L_i(P)=-(n+i)L_{i+1}(vP)\), using a locally fixed compact tube. By (1) the discrepancy \(\dot g-2uG_2\) lies in \(G_F\).

Its class in \(G_F/T_gZ_F\) is independent of the lift. It depends linearly on \(u\), since a linear splitting of the tangent projection can be used at the point. Let \(U'_g\) be its kernel inside \(U_g\); then
\[
\operatorname{codim}_{S_b}U'_g\le q+e.
\]
For \(u\in U'_g\) subtract a vertical tangent vector to obtain the exact lift
\[
\dot F=gu,\qquad \dot g=2uG_2.
\tag{5}
\]
The derivative has been taken on the actual reduced incidence. In particular (5) did not require an arbitrary solution of a system of homogeneous equations to admit a holomorphic choice through a singular point.

## 3. All later equations cost no further conditions

Suppose the \(G_\ell\) through \(\ell=j-1\) have been constructed identically on the moving open, with all the corresponding moment equations zero. First \(O_j\) kills \(J\). In fact write \(R_j\) for the order-\(j\) coefficient at pole \(n-1\) of the truncated denominator. Formal differentiation gives
\[
jR_j=-(n-1)\sum_{\ell=1}^{j-1}\ell G_\ell M_{j-\ell}=0.
\]
Coefficientwise pole reduction gives
\[
R_j(\partial_i V)=(n-1)\sum_{\ell=0}^{j-1}
M_{j-\ell}((\partial_iG_\ell)V),\qquad V\in S_{r_j-d+1}.
\]
The positive-\(\ell\) terms vanish by induction, proving \(O_j(F_iV)=0\). The lower pole is one when \(n=2\).

Put \(h=d-(j-1)b\). Suppose the lift (5) satisfies
\(\dot G_\ell=(\ell+1)uG_{\ell+1}\) through \(\ell=j-2\). Differentiate \(M_{j-1}(P)=0\) on the incidence with \(P\in S_{r_{j-1}}\) fixed. In the variation of the truncated denominator, the terms through order \(j-2\) coincide with \(u\partial_t\sum_{\ell<j}G_\ell t^\ell\). The remaining term is the variation of \(G_{j-1}\). Hence
\[
jO_j(uP)=n\lambda(\dot G_{j-1}P),\qquad u\in U'_g.
\tag{6}
\]
For \(j=3\) this uses exactly (5).

If \(b=1\), apply (6) first at \(j=3\) using the already prescribed representer (2). Then \(\dot G_2-3uG_3\in I_{d-2}=0\), so the required exact derivative identity is available for \(j=4\).

In every remaining stage,
\[
h+1<a.
\tag{7}
\]
Indeed for \(b\ge2,\ j\ge3\), one has \(h+1\le a-b+1<a\); for \(b=1,\ j\ge4\), one has \(h+1\le a-1\). This is the reason for the different finite tests. From this point forward the exchange relation in M46 takes place in the polynomial ring itself.

For completeness let \(T=O_j\), of degree \(r_j=s-h+b\). By (6), \(uT\in\lambda S_h\) on \(U'_g\). For \(P\in S_{b-1}\) put \(L_P=\{x\in S_1:xP\in U'_g\}\). Its codimension is at most \(q+e\le n\). When \(h\ge0\), write \(uT=\lambda\phi(u)\) uniquely in \(S_h\), by (7). For \(x,y\in L_P\) the exchange identity
\[
y\phi(xP)=x\phi(yP)
\]
holds as polynomials since \(I_{h+1}=0\). Choose two independent \(x,y\) there. Coprimality gives \(\phi(lP)=lH_P\) for every \(l\in L_P\), with \(H_P\in S_{h-1}\). For \(h<0\), take \(H_P=0\) directly.

The residual \(PT-H_P\lambda\) annihilates \(L_P\) and the polar ideal \(J\). The quotient by \(L_P\) has at most \(n\) variables. The restricted polar system of degree \(d-1\) has no projective base point by smoothness of \(F\). In the remaining variables it contains a regular sequence of length their number and hence the quotient has socle bound \(n(d-2)\). But the residual degree is
\[
s-h+1>n(d-2)
\]
since \(h\le d-2\). Thus \(PT=H_P\lambda\) on the full test space. Repeat with one less multiplier degree and \(h\) decreased by one, now with all multipliers allowed. This gives \(T\in\lambda S_{h-b}\).

Consequently there is a unique \(G_j\in S_{d-jb}\) with \(O_j=nG_j\lambda\). Multiplication against \(\lambda\) is injective in that degree by minimality of \(a\), so local linear inversion gives a holomorphic representer; it is homogeneous of order \(j\) by the displayed expansion. Equation (6) now implies
\[
\dot G_{j-1}-juG_j\in I_h=0.
\]
The lift (5) therefore supplies the next derivative identity on the very same submersion open. No additional loss of multiplier directions occurs. For \(jb>d\) the zero target means \(O_j=0\); this proves vanishing to all orders rather than just constructing finitely many coefficients.

## 4. Actual graph changes and the limits of the criterion

For one direction substitute \(t=u(x)\) formally in the weighted equation, then scale \(u\) by an ordinary scalar parameter. The order-\(j\) period of the resulting family at pole \(n\) on a fixed \(P_0\in S_K\) is \(M_j(P_0u^j)=0\). These Taylor expansions converge locally by compact fixed tubes away from the poles. Lower poles follow by multiplying the numerator by powers of the varying equation. Griffiths' residue description and rationality give Hodge type.

For the entire kernel, expand in scalar coordinates of \(g=\sum z_i g_i\). In each monomial of total degree \(j\) use the test \(P_0\prod_i u_i^{\beta_i}\), then sum. This proves precisely (3). For a single component of roots there is no such unrestricted polarization.

Conversely, any one-direction weighted equation preserving the marking for all graphs gives all the moment identities for that direction: the tests \(P_0u^j\) span \(S_{r_j}\) by polarization and surjectivity of multiplication of homogeneous polynomials. In particular its initial coefficients must satisfy the applicable tests. This necessity is pointwise; the sufficiency argument required the moving hypotheses.

At a general point of the branch off the other reduced branches, every successfully propagated direction satisfies \(gS_b\subset W\) by differentiating the actual family. This does not force \(W=I_d\). When \(a<d/2\) the first test demands zero rather than a nonzero representer, and the family is linear as in [M42](vi-saturation.md). Unlike M42, the present argument requires a *minimal* annihilator degree. At higher \(a\) it permits nonlinear coefficients and replaces the depth condition of M46. In particular \(a=d-2\) needs only (1), and \(a=d-1\) uses (1) and (2). In the latter case the existence of a polar direction alone yields only a coordinate translation; it supplies no noncone conclusion of [M48](../reports/VI_SEXTIC_EXTENSION.md).

Here is an optional finite way to bound the incidence codimension using the actual tangent. At order two, or at order three on a reduced dominating incidence of successful order-two directions, let
\[
p_j=\dim S_{r_j}/(WS_{r_j-d}),\qquad
e_j=p_j-\dim(S/I)_{d-jb}.
\]
The obstruction \(O_j\) kills \(WS_{r_j-d}\): differentiate the identical lower-pole equation \(R_j=0\) along a lift of any \(v\in W\) to the preceding incidence. The resulting terms are \(O_j(vP)\) and \(M_{j-\ell}(\dot G_\ell P)\) for \(1\le\ell<j\); the latter vanish. Thus each new representability condition costs at most \(e_j\) homogeneous equations, since the indicated quotient dual contains \(\lambda S_{d-jb}\). Use local linear splittings on constant-rank opens. By the projective dimension theorem a dominating component of relative codimension at most \(E=e_2\) for \(b\ge2\), or \(E=e_2+e_3\) for \(b=1\), exists if \(\dim G>E\). At the second stage retain a reduced dominating component from the first stage, using its smooth submersion open for the derivative and extending the identity by continuity. Properness of the projective fibers and upper semicontinuity of fiber dimension justify retention of a dominating component after shrinking, as in [V5.27](v-tangent.md). Therefore \(q+E\le n\) and \(\dim G>E\) suffice for a nonzero direction; for \(b=1\) one can guarantee a nonpolar direction by requiring \(\dim G-E>\dim J_{d-1}\).

## 5. A smooth sextic germ where the first test fails

Here \(n=2,d=6\). We construct a nonzero primitive rational algebraic marking with smooth period equations, \(W=I_6\), first annihilator degree four, and a quartic \(g\in I_4\) for which **no quadratic correction exists**. Thus the finite test is a real obstruction, not merely a possible failure of a sufficient depth estimate.

### 5.1. Four disjoint planes and a three-space

Write the vector space of the ambient \(\mathbf P^5\) as \(V\oplus V\), \(\dim V=3\). Choose four planes
\[
\Pi_0=\{[v:0]\},\quad \Pi_\infty=\{[0:v]\},\quad
\Pi_1=\{[v:v]\},\quad \Pi_A=\{[v:Av]\}
\]
with \(A=\operatorname{diag}(2,3,4)\). They are pairwise disjoint. These choices also describe an open set of configurations up to coordinates: use the first two complementary vector spaces, normalize the third graph to the identity, then diagonalize a fourth graph with distinct eigenvalues avoiding zero and one.

No nonzero quadratic vanishes on all four planes. The first two conditions leave a mixed bilinear form \(v^tMw\). The third makes \(M\) skew, and the fourth makes \(MA\) skew, which forces each off-diagonal entry of \(M\) to vanish because the eigenvalues are distinct.

There are three coordinate transversal lines \(\ell_j=\mathbf P(\mathbf C e_j\oplus\mathbf C e_j)\), each meeting the four planes in four distinct points. Choose a general three-space \(L=V(y,z)\) disjoint from those three lines and meeting each plane in one point \(p_i\), the four points being linearly independent on \(L\).

For the last open condition, choose a general point on each plane. Their four vector representatives span a four-dimensional space meeting each plane's vector space in just its prescribed line: for fixed \(i\) the projections of the other three representatives to the quotient by the \(i\)-th plane are general and independent, because each of the other vector spaces maps isomorphically to that quotient. The four independence conditions hold simultaneously on a nonempty open of the irreducible product. Their span gives a three-space witnessing the condition. Disjointness from the finite list of transversal lines and the expected intersection dimensions are also nonempty open conditions on the irreducible Grassmannian, so all choices can be made simultaneously.

### 5.2. Interpolation

The restriction map from ambient cubics to the four planes and \(L\), with equal values required at the four intersection points, is an isomorphism.

Indeed a cubic in its kernel has the form \(yU+zV\) with \(U,V\) quadrics. On each plane \(y,z\) restrict to independent linear forms. Thus
\[
U|_{\Pi_i}=zR_i,\qquad V|_{\Pi_i}=-yR_i
\]
for a linear form \(R_i\) on that plane, with restrictions of \(y,z\) understood. On each transversal line the cubic vanishes at four distinct points, hence identically. The forms \(y,z\) restrict there to independent binary forms because the line misses \(L\). The same divisibility argument gives a linear form \(R_{\ell_j}\) there. At the intersections with the planes the two prescriptions agree, because \(y,z\) are not both zero there.

The three lines are the projectivizations of a direct sum decomposition into three binary vector spaces. Their linear forms therefore extend simultaneously to one ambient linear form \(R\). On each plane the three transversal intersection points span it, so \(R|_{\Pi_i}=R_i\). Quadratic injectivity for the four planes now yields \(U=zR,V=-yR\), proving the cubic zero. The compatible target has dimension \(20+4(10-1)=56=\dim S_3\); the four value conditions are independent since a separate plane section can change each value. This proves the isomorphism.

The same compatible restriction is surjective in every degree at least three. First extend the prescribed form on \(L\) arbitrarily to the ambient space. The residual on each plane vanishes at its \(p_i\). In the plane coordinate ring the ideal of that point is generated by linear forms, hence its degree-\(m\) part for \(m\ge3\) is generated from degree three by multiplication. Lift each required cubic supported in the one plane component, zero on \(L\) and the other planes, by the isomorphism just proved. Multiplication by ambient forms lifting the complementary plane factors completes the interpolation.

Take a smooth quadric surface \(Q=V(y,z,C)\subset L\), with \(C(p_i)\ne0\) for every \(i\); these are simultaneous nonempty open conditions on quadrics of \(L\). Write \(\Sigma=Q\sqcup\coprod_i\Pi_i\). The ambient cubics restrict isomorphically to the direct sum of the cubic spaces on these five disjoint surfaces. In fact a cubic on \(Q\) lifts to \(L\) by the hypersurface sequence. Modify its lift by \(C\) times a linear form on \(L\) to agree with the four prescribed plane values. The required adjustment exists because the \(p_i\) are independent and \(C(p_i)\ne0\). Apply the preceding isomorphism; the direct sum has dimension \(16+4\cdot10=56\). Surjectivity in all degrees at least three follows by multiplication, since each plane and the quadric are projectively normal and their homogeneous coordinate rings are generated in degree one.

In particular \(H^1(\mathcal I_\Sigma(3))=0\). The other vanishings for 4-regularity follow from the ideal sequence: \(H^1(\mathcal O_\Sigma(2))=H^2(\mathcal O_\Sigma(1))=0\) by the projective plane and quadric hypersurface calculations, and the higher required groups vanish by dimension and the cohomology of \(\mathbf P^5\). Thus \(\mathcal I_\Sigma(4)\) is globally generated by [Castelnuovo–Mumford regularity](https://stacks.math.columbia.edu/tag/08A8), and so is \(\mathcal I_\Sigma(6)\). A general sextic through \(\Sigma\) is smooth off the union by Bertini. At a point on the union, singularity imposes three independent linear conditions by generation of the conormal fiber of the smooth codimension-three component. The point varies in dimension two, so a general sextic is smooth everywhere.

### 5.3. The actual period germ

Choose such an \(F\) and write
\[
F=yA+zB+CD,\qquad \deg A=\deg B=5,\quad\deg D=4.
\]
For each plane choose its three linear defining equations and the corresponding three quintic cofactors in \(F\). Mark the sum \(\alpha\) of the five primitive fundamental classes. By [PS3](iv-period-square.md) the individual apolar ideals \(K_i\) are those generated by the six factors of their respective CI presentations: for the quadric
\[
K_Q=(y,z,C,A,B,D),
\]
and for a plane the three linear forms and three quintic cofactors. Smoothness makes each six-tuple a regular sequence, since a simultaneous projective zero would be singular on \(F\). All individual apolar quotients have socle twelve.

For \(m\ge3\) the map
\[
S_m\longrightarrow\bigoplus_i(S/K_i)_m
\]
is surjective by the interpolation on \(\Sigma\), followed by the individual quotients. In degree twelve this proves the sum functional is nonzero. By testing a degree-\(j\) annihilator against the full direct sum in degree \(12-j\), individual perfect pairings give
\[
I_j=\bigcap_i(K_i)_j\qquad(j\le9).
\tag{8}
\]
No assertion of this intersection identity in all degrees is needed.

Each individual period germ is smooth: the factor presentation varies with derivative onto \((K_i)_6\) in equation space and carries the corresponding flat CI marking. A complementary slice to the derivative kernel immerses into the individual period equations with their full tangent dimension. Independent period differentials cut a smooth envelope of that same dimension, giving equality locally. The five germs meet transversely because the preceding direct-sum restriction is onto in degree six. Their smooth intersection lies in the sum period equations; by (8) its tangent is exactly \(I_6\). The same envelope argument proves smoothness of the sum period scheme and \(W=I_6\).

Moreover the individual local factor presentations fill those germs, so on the sum germ all five surfaces can be moved locally, remaining disjoint planes and a smooth quadric with the preceding open interpolation properties. Thus this is a construction on a moving open of a genuine marked branch, not just at an accidental common fiber.

In degrees through three the individual ideals have no cofactor contributions. Cubic injectivity on the disjoint surfaces therefore gives \(I_3=0\), and all smaller pieces vanish by multiplication. Quartics vanishing on the whole union form a space of dimension \(126-4\cdot15-25=41\), contained in \(I_4\). Hence the first annihilator degree is exactly \(a=4\), and \(b=2\).

### 5.4. A quartic whose second obstruction cannot be represented

Since \(F\) vanishes on each plane, its restriction \(CD\) on \(L\) gives \(D(p_i)=0\). Choose a nonzero quadratic \(M\) on \(L\) through those four points and lift it to the ambient space. Such quadratics exist since four points impose at most four conditions on a ten-dimensional space. None of these nonzero quadratics is a multiple of \(C\), which is nonzero at the points.

By compatible quartic interpolation choose \(g\in S_4\) with
\[
g|_{\Pi_i}=0,\qquad g|_L=D+CM .
\]
In particular \(g\in I_4\) by (8). Write \(g=D+CM+yA'+zB'\). The plane markings remain Hodge on \(F+tgu\) for every \(u\in S_2\), since the planes are fixed. Their order-two coefficients give \(3g^2\mu_i=0\) on all of \(S_{10}\): the original tests \(P_0u^2\), \(P_0\in S_6\), span that space by polarization.

For the quadric use the genuine CI deformation
\[
F+tgu+t^2Mu^2
=y(A+tA'u)+z(B+tB'u)+(C+tu)(D+tMu).
\]
It carries the moving quadric \(y=z=C+tu=0\) and hence its flat primitive class. Expanding the order-two period and using the same spanning argument gives
\[
3g^2\mu_Q=2M\lambda_Q
\quad\text{on }S_{10}.
\]
For the sum marking we therefore have \(O_2=2M\lambda_Q\).

If (1) held, a quadratic \(G_2\) would satisfy
\[
G_2\lambda=M\lambda_Q.
\]
Surjectivity onto the direct sum of the individual degree-ten quotients and perfect pairings would imply \(G_2\in(K_i)_2\) for each plane and \(G_2-M\in(K_Q)_2\). The first conditions force \(G_2=0\) by the quadratic injectivity proved in §5.1. The last is impossible since \(M|_L\) is not proportional to \(C\). Thus the obstruction is nonzero modulo \(\lambda S_2\), as asserted.

**Boundary.** The unsuccessful direction is not a counterexample to the one-direction theorem: the quartics vanishing on \(\Sigma\) already provide many successful fixed-support directions. Nor is this a counterexample to rational algebraicity; the marking was chosen algebraic. It proves that smoothness of the full marked period scheme, minimality of the first annihilator degree, and even exact equality of the actual and period tangents do not suffice to integrate **every** first annihilator.

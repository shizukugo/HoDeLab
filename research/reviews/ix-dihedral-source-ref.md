# Referee report — IX.21 §1: the conductor-seven source

**Verdict: correct. Confidence: 0.99.** I find no substantive defect in §1. Its geometric, incidence, and period arguments suffice independently of the online manuscript or its computational supplement. In fact the very general **integral** Picard lattice can be determined, and both the period-fibre and period-rank arguments admit simplifications.

## 1. Quasismoothness and resolution

The eight monomials of weighted degree seven in \(a,t,s\) are
\[
t^7,\ at^5,\ a^2t^3,\ a^3t,\ st^4,\ ast^2,\ a^2s,\ s^2t.
\]

For the indicated test polynomial the four derivatives are
\[
\begin{aligned}
F_X&=7X^6-35aX^4+42a^2X^2-7a^3,\\
F_a&=-7X^5+28aX^3-21a^2X-2as,\\
F_t&=-7t^6-s^2,\\
F_s&=-2st-a^2.
\end{aligned}
\]
When \(a=0\), their common zero is necessarily the origin. Otherwise normalize \(a=1\). The Dickson identity gives the critical values \(P=\pm2\): indeed the two exceptional substitution points give \(P_X(\pm2,1)=49\), not zero. Weighted Euler then gives \(P_a=\pm7\). Consequently \(s=\pm7/2\) and \(t=\mp1/7\), inconsistent with \(7t^6+s^2=0\). This proves the required nonempty quasismooth open.

The only ambient quotient points are the two stated vertices. At the \(a\)-vertex the nonzero \(X\)-derivative eliminates \(X\), leaving weights \((1,1)\) modulo two. At the \(s\)-vertex the coefficient of \(s^2t\) is necessarily nonzero on the quasismooth locus and eliminates \(t\), leaving weights \((1,2)\) modulo three. Thus the singularities are exactly \(A_1,A_2\).

Adjunction gives trivial dualizing sheaf, and the hypersurface sequence gives \(H^1(\mathcal O)=0\) by the intermediate-cohomology vanishing stated in the proof. Rationality and crepancy of these singularities give a K3 resolution. The local quotient models are constant in the family, and the blowup of the singular sections resolves these particular two types simultaneously. Local labelling of the exceptional curves is legitimate.

Writing \(H\) for the pullback of \(\mathcal O(6)\), one has
\[
H^2=36\frac{7}{1\cdot2\cdot1\cdot3}=42.
\]
It is orthogonal to all exceptional curves. The stated rational lattice \(N\) and the dimension \(18\) of its orthogonal complement follow.

## 2. The dihedral cover and the incidence relation

On \(t=1\) put \(K=\mathbf C(a,s)\). The defining polynomial remains irreducible over \(K\): the quasismooth cone is irreducible since two nonconstant hypersurface factors would meet away from its vertex and give singular points there. Localization at \(t\), dehomogenization, and Gauss’s lemma give the assertion.

For \(X=v+a/v\) we have
\[
v^{14}-Qv^7+a^7=0.
\]
The degree of \(Q(a,1,s)\) in \(a\) is at most three, so \(Q^2-4a^7\) has degree seven and is not a square in \(K\). Hence \(K(v)\) contains extensions of degrees seven and two over \(K\), and its degree is exactly fourteen. All roots \(\zeta^iv,\zeta^ia/v\) belong to this field. The transformations \(v\mapsto\zeta v\) and \(v\mapsto a/v\) generate the dihedral group, with the asserted permutation action on the seven \(X\)-roots.

An explicit relative equation for adjacency is useful. Let \(\theta=\zeta+\zeta^{-1}\). Over the common étale locus the adjacent pairs satisfy
\[
x'^2-\theta xx'+x^2+(\theta^2-4)a=0.
\]
Indeed, for \(x=v+w,\ vw=a\), the two roots in \(x'\) are \(\zeta v+\zeta^{-1}w\) and \(\zeta^{-1}v+\zeta w\). This exhibits the correspondence as symmetric and algebraic uniformly in the coefficients.

If \(R\) denotes cyclic shift, then \(A=R+R^{-1}\) is adjacency and
\[
A^3+A^2-2A-I=\sum_{j=-3}^{3}R^j=J,
\]
where \(J\) is the all-ones matrix. Thus the normalization in the manuscript is correct.

The passage from this matrix equality to the transcendental action is valid. For detail, resolve the weighted rational base and take the graph correspondence of the resulting rational map from \(Y\). Its transpose composed with itself agrees with \(J\) on the common étale open. Its action on \(T(Y)\) is zero because the resolved rational base has algebraic \(H^2\). The remaining terms on closing compositions are supported over the boundary in at least one projection. A correspondence whose first projection is contained in a curve kills \(T(Y)\) by restriction to the curve’s normalization; one whose second projection is contained in a curve has algebraic image and likewise kills \(T(Y)\), by transpose and orthogonality. Algebraic correspondences preserve \(T(Y)\) since their transposes preserve divisor classes.

It follows that \(m(Z_*)=0\) on \(T(Y)\). The cubic has no rational root and is irreducible, so this gives the desired faithful \(E\)-action. Symmetry makes it self-adjoint.

## 3. Weighted coordinate orbit calculation

The displayed velocity has precisely the fifteen infinitesimal parameters of graded coordinate changes. Its action on \(F\) is
\[
\delta F=\delta X\,F_X+\delta a\,F_a+\delta t\,F_t+\delta s\,F_s.
\]
Requiring this polynomial to contain no \(X\) gives the following independent conditions at the test member:

- \(Xs^2\) forces \(e_1=0\).
- The terms \(aX^2s,X^3ts,X^2t^2s,Xt^3s,aXts\) force \(c_2=f_2=f_3=f_4=0\) and \(f_6=-c_3\).
- The \(X^5t^2\) term forces \(c_4=0\).
- The \(X^6t,aX^4t\) terms give \(7b_2-7c_3=-35b_2+28c_3=0\), hence \(b_2=c_3=f_6=0\).
- The \(X^7,aX^5\) terms force \(b_1=c_1=0\).

Exactly \(e_2,f_1,f_5,f_7\) remain. Their images are independent, as can be seen successively from the coefficients of \(t^7,a^2s,st^4,ast^2\). In particular the relevant linear map modulo the eight parameter directions has rank eleven at the test member. Nonvanishing of a minor gives the claimed open bound on the dimension of the tangent intersection.

The full orbit includes equation scaling by weighted Euler. Since the dimension of an orbit intersection at a point is bounded by the dimension of its tangent intersection, every such intersection on the indicated parameter open has dimension at most four. No assumption about a computational supplement or generic stabilizer is needed.

## 4. Graded-ring recovery and period fibres

The ring argument works, including at the quotient points. Let \(S\) be the singular hypersurface, \(R\) its weighted coordinate ring, and \(\pi:Y\to S\) the resolution.

The cone is normal: it is a hypersurface, hence Cohen–Macaulay, and is smooth away from its origin. Remove the origin and the inverse images of the two quotient points. The removed locus has codimension at least two in the cone. On the remaining open the grading action is free. In particular, where both weight-one coordinates vanish but \(a,s\ne0\), the function \(s/a\) supplies a weight-one local unit. Consequently homogeneous functions of degree \(n\) on this open are precisely sections of the degree-\(n\) associated line bundle on the corresponding smooth quotient open.

Normality and reflexivity therefore give, compatibly with multiplication,
\[
R_n=H^0\!\left(S,\mathcal O_S(1)^{[n]}\right).
\]
An isomorphism preserving the degree-one reflexive class induces a graded ring isomorphism. Since the relation has degree seven, lifts of the generators in degrees one, two, and three have invertible diagonal blocks on indecomposables. The resulting triangular graded substitution is an automorphism of the polynomial ring. Its transformation of the degree-seven relation is a nonzero scalar multiple of the target relation.

The manuscript’s countability argument is valid. More precisely, orbit intersections are constructible, so their closures **within the parameter open** have dimension at most four. A smooth local period fibre of larger dimension cannot be covered by countably many such sets by Baire.

### Simplification: no countability argument is necessary

The exceptional lattice
\[
L=A_1(-1)\perp A_2(-1)
\]
has absolute determinant six, hence is primitive in \(\operatorname{Pic}(Y)\): a proper saturation would have index whose square divides six. Thus
\[
\operatorname{Cl}(S)=\operatorname{Pic}(Y)/L
\]
is torsion-free. The class of \(\mathcal O_S(1)\) is uniquely determined by its sixth multiple \(\mathcal O_S(6)\).

On a sufficiently small marked deformation neighborhood, equal periods give isomorphic marked K3 surfaces by local Torelli, preserving \(H\). The contraction is recovered as
\[
S=\operatorname{Proj}\bigoplus_{n\ge0}H^0(Y,nH).
\]
The degree-one reflexive class is then uniquely determined as above. Thus a sufficiently small local period fibre lies in **one** graded orbit. The four-dimensional orbit-intersection bound immediately gives period rank at least \(8-4=4\).

This alternative also makes clear that the fact that \(H\) is nef and big rather than ample on the resolution causes no problem.

## 5. Flat action, period rank and specialization

The relative incidence equation in §2 above provides an explicit family of cycles upon closure. Generic flatness, simultaneous resolution and a marked analytic neighborhood yield a flat rational cohomological action. The divisor subspace \(N\) is flat after local labelling, with nondegenerate pairing, so its orthogonal projector is flat and algebraic. Write
\[
U=N^\perp,\qquad A=\operatorname{pr}_U Z_*\big|_U.
\]

The manuscript’s very-general argument is correct: outside the countably many nonidentical rational period hyperplanes, the rational \((1,1)\)-space is fixed. Its orthogonal complement \(T_0\) is consequently fixed there. The flat action preserves \(T_0\) and satisfies the cubic on it. The period thus lies in one eigenspace of dimension \(r/3\), where \(r=\dim_{\mathbf Q}T_0\), giving the claimed upper bound \(r/3-2\). Combining it with rank at least four forces \(r=18\).

There is an even shorter argument which avoids identifying \(T_0\) before the rank calculation.

The holomorphic line is an eigenspace of \(A\), since it is contained in \(T(Y)_{\mathbf C}\). Its eigenvalue is a root \(\lambda\) of \(m\), constant on a connected marked neighborhood by continuity. If
\[
k=\dim_{\mathbf C}\ker(A-\lambda I),
\]
rationality of \(A\) gives equal eigenspace dimensions for the three conjugates, so \(3k\le18\). The period quadric in this eigenspace has dimension \(k-2\): the restricted pairing is nonzero and smooth at a period because the real eigenvalue puts both \(\omega\) and \(\bar\omega\) in the eigenspace and \((\omega,\bar\omega)>0\). Therefore
\[
4\le\operatorname{rank}(d\mathrm{Per})\le k-2\le4.
\]
It follows that \(k=6\), the three eigenspaces exhaust \(U_{\mathbf C}\), and \(m(A)=0\) on **all** of \(U\). This excludes possible extra eigenvalues or Jordan blocks without any prior generic Picard computation.

In either argument, the flat projected action continues to satisfy the cubic on jumping fibres in this neighborhood. The active real signature is \((2,4)\); the other two are \((0,6)\), since the eigenspaces are mutually orthogonal and the total positive index is two. The submersion theorem gives an actual analytic open in the four-dimensional period domain. This is precisely the openness needed for the transport argument, not a claim of Zariski openness of the period image.

The cyclic nature of \(E/\mathbf Q\) permits the required relabelling of the active embedding. No corresponding assertion about an arbitrary nonnormal cubic follows.

## 6. The actual very general Picard lattice

One can strengthen the description of \(N\) without affecting its rational use later in the manuscript.

Let \(D\) denote the \(A_1\) exceptional curve and \(B_1,B_2\) the \(A_2\) chain. Let \(C\) be the strict transform of a degree-one Weil hyperplane section. Since its sixth multiple is Cartier of class \(H\), one has
\[
C\in \frac H6+L_{\mathbf Q},\qquad 6C\in N.
\]
The \(H\)-coefficient shows that \(C\) has exact order six modulo the integral lattice
\[
N=\langle42\rangle\perp A_1(-1)\perp A_2(-1).
\]
Since \(|\det N|=252\), the resulting overlattice has absolute determinant \(252/36=7\), which is squarefree. It is therefore already saturated in the integral K3 lattice.

For an explicit description, the possible nonzero discriminant classes in the two exceptional summands have squares \(-1/2\) and \(-2/3\) modulo \(2\mathbf Z\), respectively. As \(H^2/36=7/6\), evenness requires both components to be nonzero. Adjusting \(C\) by integral exceptional classes and exchanging the \(A_2\) ends if necessary gives a lattice vector
\[
C_0=\frac H6-\frac D2-\frac{2B_1+B_2}{3}.
\]
It satisfies
\[
C_0^2=0,\quad C_0D=1,\quad C_0B_1=1,\quad C_0B_2=0.
\]
The pair \(C_0,C_0+D\) spans a hyperbolic plane, and the orthogonal complement has basis \(B_2,B_1-D-2C_0\). Thus
\[
\boxed{\operatorname{NS}(Y)_{\mathrm{very\ general}}
\simeq
\mathbb H\perp
\begin{pmatrix}
-2&1\\
1&-4
\end{pmatrix}.}
\]
Here \(\mathbb H\) is the integral hyperbolic plane. The original rational \(N\) is correct; its displayed integral generators have index six in the generic Picard lattice.

For completeness, the very-general Picard-rank assertion also follows directly from the full period open. A rational vector of \(U\) perpendicular to every line of the active quadric would have zero active embedding component, since the quadric spans its eigenspace. This is impossible for a nonzero rational vector of the \(E\)-space \(U\). Thus every extra rational divisor condition cuts out a proper hyperplane section, and there are only countably many.

The same open implies that the very general donor has Hodge endomorphism field exactly \(E\). A rational endomorphism preserving every period line in an open of the irreducible active quadric must be scalar on its span, since its finitely many eigenspaces otherwise cannot cover that open. The eigenspace is defined over \(E\), so the scalar lies in \(E\); Galois conjugacy determines the action on all three blocks. Excluding the countably many additional rational endomorphism conditions proves the assertion.

## Conclusion

The required rank-18 geometric source, its self-adjoint algebraic cubic action, the full four-dimensional analytic period open, and persistence of the projected action at specializations all follow from the stated construction. The discriminant-seven integral lattice calculation, single-orbit period-fibre argument, and direct eigenspace rank argument are optional strengthenings, not repairs of a failed proof.

Nothing in this audit constructs a positive cycle on the full rank-21 target or justifies passing from the constructed sections to such a cycle by limits.

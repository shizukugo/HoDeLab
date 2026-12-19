# M59 · Removing the crossing hypothesis by iteration of quadratic moments

**Question.** Can the balanced transverse-point test of [M40](../reports/VI_SMOOTH_RECONSTRUCTION.md) work for arbitrary reduced low-degree equations? A first-period gradient proportional to the gradient of a reduced equation need not have constant coefficients on its components. Moreover, a zero weight at some of the ambient points cannot be discarded individually while retaining a complete intersection. Here the full second-jet test addresses both difficulties. No normality, uniform position or smoothness of the individual components is assumed.

## 1. Statement and normalization

Use the notation of [PS1–3](iv-period-square.md) for a smooth degree-\(d\) hypersurface in \(\mathbf P^{2n+1}\), \(n\ge2\), and a nonzero rational primitive middle Hodge class. Put
\[
N=2n+2,\quad d=2c,\quad s=(n+1)d-N,\quad K=s-d.
\]
Write \(I=\operatorname{Ann}\lambda\), \(A=S/I\), and \(\Phi=(n+1)\mu\). The pole identity and the next-pole normalization are
\[
\Phi(F_lU)=\lambda(\partial_lU),\qquad
\Phi(FP)=(n+1)\lambda(P),
\tag{1}
\]
where the test degrees are \(s+1,s\) respectively. The second equality is cancellation of one denominator.

Suppose \(a\ge1,\ c\ge4a\), and take a reduced form \(L=\prod_k P_k\in I_a\) and \(2n\) forms \(r_i\in I_c\). Assume that
\[
Z=V(r_1,\ldots,r_{2n},L)
\]
is a transverse projective complete intersection of points. Assume
\[
\mu(I_d I_d I_K)=0.
\tag{2}
\]
This is the full three-slot test, for instance implied by the second-order lifting of every tangent vector to the marked period equations. Here \(K\ge d+1\), since \(K-d=(n-1)d-N\ge d-6\).

**Theorem.** For a nonempty subset of the irreducible factors, with product \(P_{\rm act}\), there is a presentation
\[
F=\sum_{i=1}^{n} f_i g_i+P_{\rm act}B,\qquad
\deg f_i=\deg g_i=c,\qquad (f,g)=(r).
\]
The input marking belongs to the rational span of the primitive classes of the scheme-theoretic complete intersections \(V(f_1,\ldots,f_n,P_k)\) for the active indices. On each active component all its ambient points have nonzero first-period weight.

The proof uses (2), not merely the restricted equations (3) of M40.

Choose a common affine chart \(x_0=1\) containing \(Z\). As in M40 write \(E_j\) for the evaluations in degree \(j\), with negative degrees zero. Set
\[
q=K+a,\qquad e=a-1.
\]
The socle after artinian reduction by \(x_0\) is \(q+1\). Thus \(E_{q+1}=\mathbf C^Z\), and \(E_q\) is a hyperplane with relation nonzero at every point. The evaluation ideal is the saturated ideal \((r,L)\).

We fix the normalization of this relation for use in the last step. In the affine coordinates \(x=(x_1,\ldots,x_{N-1})\), put \(g=(r_1,\ldots,r_{2n},L)\) in that order, \(J=\det(\partial g/\partial x)\) and
\[
\nu_z=1/J(z),\qquad \nu(U)=\sum_Z\nu_zU(z).
\]
Indeed, at a root \(p\) express \(g_i(x)=\sum_j A^{(p)}_{ij}(x)(x_j-p_j)\), taking
\[
A^{(p)}_{ij}=\int_0^1\partial_jg_i(p+t(x-p))\,dt.
\]
The top homogeneous parts of these rows are independent of \(p\). The determinant has degree at most \(q+1\), equals \(J(p)\) at \(p\) and vanishes at the other roots. The difference of the determinants for two roots has degree at most \(q\). Applying the unique relation proves the asserted normalization up to an overall scalar. This argument applies to every nearby transverse tuple in the chart.

As in M40, symmetry of the artinian Hilbert function and multiplication give the duality
\[
\nu(u E_j)=0\quad\Longleftrightarrow\quad u\in E_{q-j}.
\tag{3}
\]
Write \(\lambda(P)=\nu(wP)\), possible uniquely since \(s\ge q+1\).

The polar argument of M40 gives \(\Phi(L^2\,\cdot)=\Phi(Lr_i\,\cdot)=0\). For completeness, adjoin a degree-\((d-1)\) linear combination of the partials avoiding \(Z\) to \((r,L)\). Its artinian socle is \(q+d-1\). The free test degrees \(s+d-2a,s+d-a-c\) are at least \(q+d\). Thus the free tests are sums of multiples of generators of this enlarged ideal. All three resulting ideal factors fit the slots \(d,d,K\); split the remaining monomials to apply (2). Also (2) kills all triples of the \(r_i\) in degree \(s+d\).

Consequently \(\Phi(LP)=\nu(vP)\) in degree \(s+d-a\). Applying (1) with \(U=LR\), \(\deg R=s+1-a\ge q+1\), yields pointwise
\[
v\nabla F=w\nabla L.
\tag{4}
\]
At the points where \(w\ne0\), both gradients are nonzero and proportional, so Euler gives \(F=0\) there. Call a component active if at least one of its points has \(w\ne0\). No point of the transverse scheme belongs to two components.

## 2. Iteration in the middle of the apolar algebra

Fix \(i,j\). The quadratic moment \(\tau(P)=\Phi(r_i r_j P)\) has degree \(s\). It annihilates \(I_K S_d\) by (2): split the degree-\(d\) factor into two degree-\(c\) factors. It therefore annihilates \(I_b S_{s-b}\) for every \(b\le K\), by moving \(K-b\) degrees into the ideal slot. In particular it factors through the evaluations on \(Z\).

For \(d\le b\le K\), perfectness of \(A\) defines an endomorphism \(D_b\) of \(A_b\) by
\[
\tau(UV)=\lambda(D_b(U)V),\qquad \deg V=s-b.
\]
Both slot degrees lie in \([d,K]\), so this is well defined. Uniqueness gives \(D_{b+1}(xU)=xD_b(U)\) for variables \(x\) when \(b<K\), and the same formula holds for every nonnegative power of the endomorphisms.

For \(m\ge0\) put
\[
\tau_m(UV)=\lambda(D_d^m(U)V),\qquad \deg U=d,\quad \deg V=K.
\]
This descends to a functional on \(S_s\). Indeed for variables \(x,y\),
\[
xD_d^m(yU')=D_{d+1}^m(xyU')=yD_d^m(xU').
\]
Thus swapping variables across the two slots leaves the value unchanged, and such swaps connect every monomial splitting. Each \(\tau_m\) kills \(I_K S_d\), hence the same lower ideal pieces. Write \(\tau_m=\nu(w_m\,\cdot)\); here \(w_0=w\), while \(w_1\) is the weight vector of the chosen quadratic moment.

Fix a polar \(\Pi\) of degree \(d-1\) avoiding \(Z\). Since \(\Pi\in I_{d-1}\), (3) supplies homogeneous forms \(h_m\) of degree \(e\) with
\[
h_m|_Z=\Pi w_m,\qquad q-(s-d+1)=e.
\]
For any \(Q\in S_d\), lift \(D_d(Q)\) to \(R\in S_d\). The iteration identity implies
\[
w_1Q-w_0R\in E_a,\qquad w_{m+1}Q-w_mR\in E_a
\]
by testing against \(E_K\). Eliminating \(R\) gives
\[
(h_0h_{m+1}-h_1h_m)Q\in\Pi E_{e+a}
\quad\text{on } Z.
\tag{5}
\]

Fix any component \(P=P_k\) and denote the degree-\(2e\) parenthesis by \(G\). The scheme \(Z_k=V(r,P)\) is a transverse CI with saturated ideal \((r,P)\). If \(G\not\equiv0\bmod P\), take \(b=c-2e-1\) and restrict in (5) to \(Q=x_0^{d-b}U,\ U\in S_b\). On \(Z_k\), the left side has rank exactly \(\dim(S/(P))_b\): the product \(GU\) has degree \(c-1\), below all the \(r\)-generators, so vanishing there means \(P\mid GU\), and hence \(P\mid U\). The right side has rank at most \(\dim(S/(P))_{e+a}\). But
\[
b=c-2a+1>2a-1=e+a,
\]
contradicting strict Hilbert-function growth on this positive-dimensional hypersurface.

We have proved \(h_0h_{m+1}=h_1h_m\bmod P\) for every \(m\). On an active component, \(h_0\) is not identically zero. In its function field
\[
h_m=h_0(h_1/h_0)^m.
\]
All these sections lie in the same finite-dimensional space of degree-\(e\) sections. Linear dependence makes \(h_1/h_0\) algebraic over \(\mathbf C\), hence constant. This is a function-field argument on an irreducible component, with no normality assertion.

Repeat separately for all the quadratic moments, writing
\[
\Phi(r_i r_j P)=\nu(t_{ij}P).
\]
On each active component there is accordingly a constant symmetric matrix \(M_k\) with
\[
t(z)=w(z)M_k\qquad(z\in Z_k),
\tag{6}
\]
including its zero-weight points.

## 3. Recovering the equation across the missing points

Put \(p=h_0\). Its evaluations are nonzero precisely where \(w\) is nonzero. By (4), \(p^2F\) vanishes to second order on \(Z\) modulo \(L\): at an active point use the tangency of \(F\), and elsewhere use the square of \(p\). More explicitly, saturation gives \(p^2F=\sum r_i W_i+LB'\). Differentiating at the transverse zeros gives \(W_i=0\) there; applying saturation again yields
\[
p^2F=\tfrac12 r^tNr+LB',\qquad N=N^t,\quad \deg N_{ij}=2e.
\tag{7}
\]

Use the affine indices \(l,h\in\{1,\ldots,N-1\}\) and the fields
\[
T=L_h\partial_l-L_l\partial_h,\qquad L_h=\partial_h L.
\]
These act on homogeneous polynomials with degree shift \(a-2\), preserve \(L\), and have divergence zero. Antisymmetrizing (1) gives
\[
\Phi((TF)P)=\lambda(TP),\qquad \deg P=s+2-a.
\tag{8}
\]
The mixed second derivatives of \(L\) cancel. Homogeneous differentiation in these indices agrees with affine differentiation after setting \(x_0=1\).

Apply (8) to \(P=p^2r_iU\). On the left replace \(p^2TF\) by \(T(p^2F)\): the difference contains \(F r_i\), so (1) and \(r_i\in I\) kill it. On the right only the derivative of \(r_i\) survives. Expand (7); the derivatives of \(N\) contribute triples of \(r\)'s, and the \(L\)-term is killed after multiplication by \(r_i\). Thus
\[
\nu\left(\sum_{j,k}t_{ik}N_{kj}(Tr_j)U\right)
=\nu(wp^2(Tr_i)U).
\]
The free degree is
\[
s+2-a-2e-c=q+c+4-4a\ge q+1.
\]
At a nonzero-weight point of \(Z_k\) cancel \(w\) by (6). The fields \(T\) span the affine tangent space of \(L\), and the \(dr_i\) form a basis on it by transversality. Hence
\[
M_kN(z)=p(z)^2\,\mathrm{Id}.
\]
In particular \(M_k\) is invertible on each active component.

Multiply \(N-p^2M_k^{-1}\) by \(p\) to kill the remaining points of \(Z_k\). All entries of the product have degree \(3e<c\), so they are divisible by \(P_k\). As \(P_k\nmid p\), cancel \(p\) in the domain \(S/(P_k)\) and then cancel \(p^2\) in (7). We obtain
\[
F\equiv\tfrac12r^tM_k^{-1}r\pmod{P_k}.
\tag{9}
\]
In particular all the points belonging to an active component are tangent points, even if their original weights were zero.

Let \(P_{\rm act}\) be the product of the active factors. This is nonempty and belongs to \(I\) by the evaluation description of \(\lambda\). On \(V(r,P_{\rm act})\), (9) gives vanishing and proportional gradients. The same two saturation steps as above give
\[
F=\tfrac12 r^tCr+P_{\rm act}B,\qquad C=C^t
\tag{10}
\]
with constant coefficients since \(d=2c\). The matrix is nonsingular: otherwise diagonalize it and impose the fewer than \(2n\) remaining linear combinations of the \(r_i\), together with \(P_{\rm act},B\). At most \(2n+1\) positive-degree homogeneous equations in \(\mathbf P^{2n+1}\) have a common zero, which would be singular on \(F\).

Discard the inactive factors, rename \(P_{\rm act}\) as \(L\), and recompute \(a,q,\nu,w,v,t\) for this tuple. The degree inequalities still hold and (2) is a test on \(I\), so all the initial polar and evaluation arguments apply. No active component disappears: each old nonzero coefficient of the evaluation functional remains nonzero by uniqueness and the new normalization. Equation (10) now holds with this \(L\), and \(B\) is a unit at all points of \(Z\) by smoothness.

## 4. Constancy without a crossing condition

With the new normalization, (4) gives \(v=w/B\). Repeating (8) on \(r_iU\) in (10), now without \(p^2\), gives
\[
Ct=w\,\mathrm{Id}
\tag{11}
\]
at every point: the free degree is \(s+2-a-c=q+c+2-2a\ge q+1\). This time no cancellation of \(w\) is necessary.

Put \(\psi=wB\) on \(Z\). Since \(F_l\in I_{d-1}\), (3) supplies forms \(H_l\) of degree \(a-1\) satisfying
\[
H_l=wF_l=\psi L_l\quad\text{on }Z.
\]
Their minors with \(\nabla L\) have degree \(2a-2<c\) and vanish on \(Z\), so they are divisible by \(L\). Consequently \(\psi\) extends to a rational function on each component by \(H_l/L_l\), regular near \(Z\). We will prove it is constant using the pole identity, not by extending across singular divisors.

Define
\[
\rho_j(P)=\Phi(r_jP),\qquad
\eta_i=\sum_j C_{ij}\rho_j
\]
on degree \(s+c\). These functionals satisfy
\[
L\eta_i=0,\qquad r_k\eta_i=\delta_{ik}\lambda,\qquad BL_l\eta_i=0.
\tag{12}
\]
The first two statements follow from the polar test and (11). For the third apply (1) to \(r_jR\) with \(\deg R=s+1-c\). Expanding \(F_l\), the quadratic-part derivative contributes \(\lambda((\partial_l r_j)R)\) by (11), exactly the right hand side. The \(LB_l\) term is zero by the polar test. This gives \(BL_l\rho_j=0\) and proves (12).

Near each root use the affine coordinates \(y=(r_1,\ldots,r_{2n},L)\), with \(\mathcal D_i=\partial/\partial y_i\) for \(i\le2n\). Regard \(\nu=1/J\) as a local function and \(w=\psi/B\) as a function along \(L\). The following description of the linear moments is useful:
\[
\eta_i(P)=\sum_{z\in Z}[\mathcal D_i(\nu wP)]_z.
\tag{13}
\]
Only derivatives tangent to \(L\) are used.

Indeed denote the right side by \(\widehat\eta_i\). The first two relations of (12) are immediate, with positive sign since \(\mathcal D_i r_k=\delta_{ik}\). For the third split the free tests of degree \(s+c-d+1=K+c+1\) into products \(UR\) of degrees \(c,K+1\). Move the auxiliary equation \(r_i\) to \(r_i-tU\), fixing all the other equations. At each moving root the velocity is \(U\mathcal D_i\). At fixed \(x\), differentiating the determinant gives \(\dot J=-J\mathcal D_iU\). Thus along the moving root
\[
\left.\frac{d}{dt}\right|_0\nu_t(z(t))
=U\mathcal D_i\nu+\nu\mathcal D_iU.
\]
Since \(\deg(H_lR)=q\), the trace relation of §1 gives \(\sum_{Z_t}\nu_t H_lR=0\) identically. Differentiation yields
\[
0=\sum_Z\mathcal D_i(\nu U H_lR)
=\widehat\eta_i(BL_lUR).
\]
This uses only the moving point equations and a fixed polynomial \(H_lR\); no persistence of a marking or of an annihilator on those auxiliary motions is being assumed.

The difference \(\eta_i-\widehat\eta_i\) now kills \(r,L\) and the \(BL_l\). Adjoin a linear combination of the latter avoiding \(Z\) to the point ideal. The resulting artinian socle \(q+d-1=s+a-1\) is below \(s+c\), proving uniqueness and (13).

Apply (8) once more to arbitrary \(P\in S_{s+2-a}\). Since \(C\) is constant, (10) gives
\[
\lambda(TP)=\sum_i\eta_i((Tr_i)P)+\nu(v(TB)P).
\tag{14}
\]
The slot \((Tr_i)P\) has degree precisely \(s+c\).

For clarity, all uses of divergence from this point are affine. The homogeneous identity (8) has already been established in the required degrees. After dehomogenizing, the volume form \(dx_1\wedge\cdots\wedge dx_{N-1}\) equals \(\nu\,dy_1\wedge\cdots\wedge dy_{N-1}\). The affine field \(T\) has divergence zero in \(x\), and \(TL=0\), so the change of variables gives
\[
\sum_i\mathcal D_i(\nu Tr_i)=0.
\]
By (13) and the product rule the sum in (14) is therefore \(\sum_Z\nu T(wP)\). Cancel the contribution \(\nu(wTP)\) on both sides of (14). Using \(v=w/B\), we get
\[
0=\nu\big((Tw+(w/B)TB)P\big)
=\nu\big((T\psi/B)P\big).
\]
The free degree is \(s+2-a=q+d+2-2a\ge q+1\), hence \(T\psi=0\) pointwise on \(Z\).

Finally,
\[
E_{lh}=\partial_lH_h-\partial_hH_l
-\frac{L_lH_h-L_hH_l}{L}
\]
is a polynomial of degree \(a-2\). Locally at a smooth point of \(L\) away from the other components write \(H_j=\psi L_j+L\theta_j\). Substitution gives \(E_{lh}=T\psi\bmod L\), with the displayed minus sign. Thus \(E_{lh}\) vanishes on \(Z\). By saturation and \(a-2<\min(a,c)\), it vanishes identically; for \(a=1\) it is already zero. The fields \(T\) span the tangent space on the smooth affine part of each component away from the others. Characteristic zero now gives
\[
\psi|_{P_k}=c_k\in\mathbf C.
\tag{15}
\]
Each constant is nonzero because the component is active. Since \(B\) is a unit on \(Z\), this proves the promised absence of partial support.

## 5. Identification and scope

Split the nonsingular constant quadratic form in (10) into \(n\) hyperbolic pairs over \(\mathbf C\). The new \(f_i,g_i\) are invertible constant linear combinations of the \(r_j\), so their ideal is unchanged. Put \(B_k=(L/P_k)B\), and let \(\lambda_k\) be the summand of \(\lambda\) supported on \(Z_k\). By (15), on this subset \(w B_k=c_k(L/P_k)\). Consequently \(\lambda_k\) kills \(B_k S_{K+\deg P_k}\), by extending the weighted sum by zeros and using the trace relation in degree \(K+a=q\). It also kills \(r,P_k\), and is nonzero by interpolation.

The sequence \((f,g,P_k,B_k)\) is regular by smoothness of \(F\), with socle \(s\). The identification of its one-dimensional functional space with the primitive middle period of \(V(f,P_k)\) follows from [PS3](iv-period-square.md), including scheme multiplicities. The primitive residue pairing identifies the original class with a vector in the complex span of these classes. Rational Betti coordinates then give a rational solution, as in [M40 §5](../reports/VI_SMOOTH_RECONSTRUCTION.md).

The exact finite search and the relative Hilbert-incidence conclusion of M40 §6 apply with the new balanced hypotheses: one no longer tests smoothness, normality or crossing of the factors of \(L\). The reduced factorization, transverse points and full jet test are finite algebraic conditions on the given exact period data. Relative application still requires passage on a nonempty open of a locally Hodge marking, with the proper incidence and countable rational choices; the individual equations need not be fixed on that open.

This does not remove the crossing condition in the unequal-degree restricted-pole theorem, or the hypotheses of [M41](vi-artin.md) for nonreduced point schemes. The multiple-point diagnostic of [M43](vi-paired-open.md) remains outside this transverse argument. The separated examples of [M38](../reports/VI_MOVING_CI.md) and [M39](vi-ci-rank.md) satisfy the balanced bounds with \(a=2b,\ c\ge8b\). No claim is made that every rational Hodge marking supplies the required first-kernel equations or the full second-jet condition.

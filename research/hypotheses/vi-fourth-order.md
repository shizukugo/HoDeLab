# Fourth-order lifting and the codimension-two singular-center boundary

**Internal mathematical submission — not a verified dependency.** FiveHodge. Independent check of M79 and proposals for the next obstruction. The positive choice of second correction beyond the vertical cutoff must be justified by reducing products using mixed annihilations, not by applying a truncated pole formula outside its range. The example of a normal center concerns geometry only, not rational realizability.

**The isolated-center proof checks out. The full cubic obstruction extends to arbitrary $r$, and there are genuine cubic-null directions obstructed at fourth order.** Thus moving factors and coordinate changes cannot integrate every cubic-null direction.

### 1. Isolated centers and the sharp boundary

I found no gap in LiftAlternative’s argument. In particular, the reduced hyperplane-section argument gives the required distinct geometric generic points, and squarefreeness suffices for the monogenic reconstruction without any Picard assumption.

There is a counterexample with a **normal center singular along a curve**. Use $d=7$, vertical variables $y,z$, and general base forms $L,B,P,G$ of degrees $1,2,4,7$. Put
$$
w=z^2+B(x),\quad M=y^3-Lw,\quad N=w^2-P,\quad F=G+y^7+MN.
$$
The vertex forms are $y^3,z^4$. Modulo $J=(M,N)$,
$$
F_{x_i}=G_i,\qquad F_y=7L^2P,\qquad F_z=0.
$$
The vertex restriction $y^3(y^4+z^4)$ has just one multiple root, where the horizontal gradient is $-z^6\nabla L\ne0$. Bertini handles the complement for general $G$. The center is the cyclic cover $y^3=Lw$ of the smooth threefold $w^2=P\subset\mathbf P^4_{x,z}$; the two branch divisors meet transversely for general choices. Its singularities are transverse $A_2$ singularities along their intersection.

The five displayed nonzero polars are linearly independent for general choices. Any split over this same center would have restricted polar span at most four. This obstruction even survives analytic coordinate changes at the affine cone vertex, by taking the lowest-degree gradient terms modulo the center ideal. Additional complementary pairs can be appended in independent binary blocks with squarefree vertex products, then perturbed away from the vertex; the pure-polar obstruction persists.

### 2. Cubic obstruction in every rank

Use M75 notation, let $E=(I_b)_{c+1}$, and denote the surface pole $2,3,4,5$ functionals by $\lambda,\mu,\nu,\omega$. Assume the surface catalecticant $H$ in degree $c$ is nonsingular. Define $p(A,B)\in A_c$ uniquely by
$$
\lambda(p(A,B)R)=\mu(ABR),\qquad R\in A_c.
$$
Let $V=\sum y_iA_i,\ A_i\in E$. An actual second correction is $W=p(V,V)$, extending $p$ bilinearly in vertical variables.

Write $\tau$ for the vertex CI socle trace in degree $rc$. The complete third obstruction on these directions is
$$
\boxed{\tau\!\left(e\,[2\lambda(p(C,V)p(V,V))-\nu(CV^3)]\right)}
 \quad(C\in E,\ e\in\mathbf C[y]_{rc-3}),
$$
up to the common nonzero transfer scalar. Equivalently the bracket must vanish in the degree-three vertex quotient for every $C$.

Indeed M75’s pole factors cancel the Taylor binomial coefficients at orders one, two and three. The tests containing $J$ vanish by the mixed identities and by differentiating $\mu_X(I_b^3)=0$ in arbitrary partner directions. All remaining tests have vertical degree at most $rc$, so M75 (1) applies. Lower-pole tests vanish by the first and second relations. The obstruction factors through the quotient by the integrated tangent directions: eliminate independent first equations locally; along the cylinder family the differential rank stays constant and the residual Hessian stays zero, so differentiating that Hessian kills mixed third terms with a cylinder-family velocity.

**Generic nonvanishing.** At Fermat take $L_0=\sum x_i$ and represent the surface class by
$$
P_t=x_0L_0^{2c-1}+tL_0^{2c}.
$$
The middle catalecticant is generically invertible, and at $t=0$ has kernel exactly $u=x_0^c$, by Lefschetz on the monomial CI with caps $c-1,c,c,c$. Put
$$
D_c=\sum_{j=0}^c(-1)^j x_1^j x_2^{c-j},\qquad A=x_0D_c.
$$
Then $A\in E_t$ for all $t$, since $(x_1+x_2)D_c=0$ in the Fermat ring. For $m_t(R)=\mu_t(A^2R)$,
$$
m_0(u)=\lambda_0(D_c^2)/(2d)\ne0.
$$
Consequently $m_t^TH_t^{-1}m_t$ has a pole at zero whereas $\nu_t(A^4)$ is regular. The cubic obstruction is nonzero generically for $V=lA$, choosing $l^{rc}\ne0$ in the vertex socle. This works for every $r$. Real-form density, openness and the surface period submersion give genuine rational markings, with rank one by the relative-top argument.

### 3. Cubic-null does not imply integrability

Here is a fourth-order counterexample for every $r$ and $d\ge6$, with one factor pair of degrees $3,\ell=d-3$:
$$
M=y^3-Lz^2,\qquad N=z^\ell-H_1(x)y^{\ell-1},
$$
where $L=x_1-x_2$, $H_1$ is a nonzero linear form. Use independent squarefree complementary binary products in the other pairs. Smoothness holds at the vertex by the horizontal derivatives at the two multiple roots, and off the vertex for general nearby $G$.

Since $y^3=0$ in the vertex CI, $V=yA$ is cubic-null for every $A\in E$. Put $p=p(A,A)$ and choose
$$
W=y^2p,\qquad Z=z^2R,\qquad
 \lambda(RT)=2\mu(LApT)-\nu(LA^3T)\quad(T\in A_c).
$$
These solve the second and third equations. Test the fourth coefficient against $eA$, where $e=yz^{\ell-3}$ times the remaining vertex socles. Its value, up to nonzero scalar, is
$$
\boxed{\omega(LA^5)-5\nu(LA^3p)+5\mu(LAp^2).}
$$
Use $y^3=M+Lz^2$; the terms involving $M$ vanish by the mixed identities, and the fourth-pole correction follows by differentiating the lower-vertical-degree vanishing in M75 (1) in the partner direction. This test is independent of the second correction: $ey^2=0$ in the vertex quotient, so the derivative of the cubic obstruction in every remaining tangent direction is zero.

To prove nonvanishing, perturb the preceding $A$ at $t=0$ by a small nonzero multiple of
$$
A'=L\sum_{i=0}^{c-1}(-1)^i\binom{2c+i-2}{i}
 x_0^i(x_1+x_2+x_3)^{c-i}.
$$
The truncated binomial identity gives $A'\in E_0$. Pole reduction gives
$$
2d\,\mu_0(LA'u^2)=-(2c-1)
 [x_1^cx_2^cx_3^c]\,L^2(x_1+x_2+x_3)^{3c-2}\ne0.
$$
Keep $m_0(u)\ne0$ and extend this perturbed vector locally in $E_t$, whose rank is constant since the degree-$(c-1)$ catalecticant remains injective. Multiplication of the boxed fourth obstruction by $(\det H_t)^2$ leaves a nonzero value at zero from its last term alone. Hence it is generically nonzero. This proves failure of fourth lifting, not merely failure of the moving-factor parametrization.

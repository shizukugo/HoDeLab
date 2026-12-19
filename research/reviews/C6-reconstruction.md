# Independent referee report: C6, the transitive nodal-family criterion

**Verdict: correct.** I find no mathematical error in the stated equivalence under its precise hypotheses. Both implications admit complete proofs without assuming the Hodge conjecture. In particular, the integral torsion correction, the sign normalization, the intersection congruence and the connectedness requirement in the reverse construction are justified.

There is also a substantially shorter proof of the reverse direction’s Betti-number assertion, using the blowup of the prescribed surface rather than periods and double transitivity. I give both proofs below.

The distinction between the equivalence and the outstanding construction problem is essential: **C6 does not construct the required family starting from an unrepresented Hodge class.**

## 1. Statement and conventions

Let \(X\) be a smooth connected projective complex fourfold, \(A\) a very ample line bundle, and
\[
h=c_1(A),\qquad V=\int_Xh^4,\qquad
T=\exp\operatorname{tors}H_2(X,\mathbf Z),
\]
with \(T=1\) if the torsion subgroup is zero. Assume \(b_2(X)=1\).

Put
\[
P=\ker(h:H^4(X,\mathbf Q)\longrightarrow H^6(X,\mathbf Q)),
\]
\[
P_H=P\cap H^{2,2}(X),\qquad
P_A=P\cap\operatorname{im}\bigl(CH^2(X)_{\mathbf Q}
                       \longrightarrow H^4(X,\mathbf Q)\bigr).
\]

The claim is that \(P_A\ne0\) is equivalent to the existence of \(d\ge2\), a smooth connected complex quasi-projective variety \(B\), and a morphism \(B\to |A^d|\) such that:

1. Every member is nodal, with \(s>0\) nodes, and the node incidence is finite étale over \(B\) with connected total space.
2. A member \(D\) has \(b_4(D)=2\).
3. \(VT^2s\) is not a square modulo \(d\).

Here a nodal member has no singularities other than isolated ordinary double points. The Betti number is for ordinary singular cohomology, not intersection cohomology. A square modulo \(d\) includes zero and nonunit squares.

The base \(B\) is smooth; the divisor family over it is **not** a smooth morphism. These are important conventions.

Since \(b_2(X)=1\), we have
\[
H^2(X,\mathbf Q)=\mathbf Qh,\qquad
H^6(X,\mathbf Q)=\mathbf Qh^3.
\]
In particular, for any \(y\in H^4(X,\mathbf Q)\),
\[
y_0=y-\frac{\int_Xh^2y}{V}h^2
\]
is its primitive projection. This uses no assertion about the algebraicity of a general Lefschetz inverse.

## 2. Independent construction of the link-relation space

Fix any nodal member \(i:D\hookrightarrow X\) and write \(\Sigma\) for its nodes.

### 2.1. Local topology, including integral generators

At a node take analytic Morse coordinates in which the equation is
\[
q(z)=z_1^2+z_2^2+z_3^2+z_4^2=0.
\]
Writing \(z=x+iy\), the link on a small Euclidean sphere is given by
\[
|x|=|y|,\qquad x\cdot y=0.
\]
It is the unit tangent sphere bundle of \(S^3\). Since \(S^3\) is parallelizable, the link is diffeomorphic to \(S^3\times S^2\). In particular,
\[
H_3(L,\mathbf Z)=\mathbf Z,\qquad H_4(L,\mathbf Z)=0.
\]

A smoothing \(q=t\), \(t>0\) sufficiently small, intersected with the same ball, is a tangent disk bundle of \(S^3\). Indeed
\[
|x|^2=t+|y|^2,\qquad x\cdot y=0,
\]
and the projection to \(x/|x|\) identifies the remaining variable with a tangent vector of bounded length. The Milnor fiber \(F_x\) retracts onto its real vanishing sphere.

Under the identifications of the boundary links, the inclusion
\[
H_3(L_x,\mathbf Z)\longrightarrow H_3(F_x,\mathbf Z)
\]
is an isomorphism: both groups project isomorphically onto \(H_3(S^3,\mathbf Z)\).

Thus the local generator is an integral generator, with only a sign ambiguity. There is no factor of two.

### 2.2. Exterior and Mayer–Vietoris

Remove the interiors of disjoint small node balls and denote the resulting exterior by \(M\). Since the removed pieces of \(D\) are cones on their links, Mayer–Vietoris gives an exact sequence
\[
0\longrightarrow H_4(M,\mathbf Z)
 \longrightarrow H_4(D,\mathbf Z)
 \xrightarrow{\partial}\bigoplus_{x\in\Sigma}H_3(L_x,\mathbf Z)
 \longrightarrow H_3(M,\mathbf Z).
\]
The zero on the left follows from \(H_4(L_x,\mathbf Z)=0\).

Choose generators of the link groups and define
\[
R_{\mathbf Z}=\operatorname{im}\partial\subset\mathbf Z^s,
\qquad R=R_{\mathbf Z}\otimes\mathbf Q.
\]
Equivalently, \(R_{\mathbf Z}\) is the kernel of the exterior inclusion map displayed above.

Write \(f\) for an equation of \(D\). Choose \(g\in H^0(X,A^d)\) nonvanishing at every node. Such a section exists because \(A^d\) is globally generated and finitely many proper linear subspaces cannot exhaust its section space. Near every node \(f/g\) is a Morse function with critical value zero.

For sufficiently small nonzero \(t\), the divisor
\[
D_t=V(f-tg)
\]
is smooth. The local statement follows from the Morse model and the global statement from compactness away from the node balls. The exteriors are identified by the proper submersion theorem with boundary.

Writing \(D_t\) as the union of its exterior and Milnor fibers, Mayer–Vietoris identifies
\[
R_{\mathbf Z}
=
\ker\left(\mathbf Z^s\longrightarrow H_3(D_t,\mathbf Z),
       \quad (r_x)\longmapsto\sum_xr_x\delta_x\right),
\]
after consistent choices of the vanishing-sphere orientations. Indeed the relevant boundary map into
\[
H_3(M,\mathbf Z)\oplus\bigoplus_x H_3(F_x,\mathbf Z)
\]
has second component an isomorphism from the link groups, and its first component is the exterior inclusion, up to the Mayer–Vietoris sign.

This proves both directions of N2's identification, over the integers as well as the rationals.

### 2.3. The Betti-number formula

The relative groups for the smooth fiber and its exterior are
\[
H_j(D_t,M;\mathbf Z)
  \simeq\bigoplus_xH_j(F_x,\partial F_x;\mathbf Z).
\]
Poincaré–Lefschetz duality for the real six-dimensional Milnor fibers identifies the groups on the right for \(j=4,5\) with their cohomology in degrees \(2,1\), respectively. Both vanish since \(F_x\simeq S^3\).

Consequently
\[
H_4(M,\mathbf Z)\xrightarrow{\sim}H_4(D_t,\mathbf Z).
\]
Taking ranks in the exterior sequence, applying Poincaré duality on the **smooth** threefold \(D_t\) and weak Lefschetz gives
\[
\boxed{\dim_{\mathbf Q}R=b_4(D)-b_2(X).}
\]

This verifies C5 in the required dimension without using Poincaré duality on the singular divisor.

In particular \(b_4(D)=2\) implies \(\dim R=1\).

### 2.4. Zero link and the ambient primitive image

Suppose \(z,z'\in H_4(D,\mathbf Q)\) have the same boundary. By exactness, their difference comes from \(H_4(M,\mathbf Q)\).

The inclusion of the transported exterior into \(X\) is homotopic to its inclusion through \(D_t\), because all these exteriors lie in the fixed ambient \(X\) and are identified along a path of small smoothing parameters.

Every degree-four homology class on \(D_t\) is dual to a degree-two cohomology class, which is restricted from \(X\) by weak Lefschetz. The projection formula therefore gives
\[
\operatorname{PD}_X i_*(z-z')\in dhH^2(X,\mathbf Q).
\]
The same assertion holds integrally for integral classes with equal integral links.

It follows that
\[
I:R\longrightarrow P,\qquad
I(\partial z)=\bigl(\operatorname{PD}_X i_*z\bigr)_0
\]
is well-defined. This is the primitive link pushforward needed in C4.

No assumption about Hodge classes has entered so far.

## 3. Algebraicity of the primitive image and the integral intersection identity

These are the essential U1 and U4 inputs. I reconstruct them directly for fourfolds.

### 3.1. The point resolution and integral lifting

Blow up \(X\) at all nodes:
\[
\pi:\widehat X\longrightarrow X.
\]
Let \(j:\widetilde D\hookrightarrow\widehat X\) be the strict transform, and write \(g=\pi j\).

The strict transform is smooth, each exceptional divisor \(E_x\subset\widehat X\) is \(\mathbf P^3\), and
\[
Q_x=\widetilde D\cap E_x\simeq\mathbf P^1\times\mathbf P^1.
\]
Its normal bundle in \(\widetilde D\) is \(\mathcal O_{Q_x}(-1,-1)\).

The relative homology of \((\widetilde D,\coprod Q_x)\) identifies with that of \((D,\Sigma)\) by the contraction. Since \(H_3(Q_x,\mathbf Z)=0\), the relative sequence shows that every
\[
z\in H_4(D,\mathbf Z)
\]
lifts to \(\widetilde z\in H_4(\widetilde D,\mathbf Z)\).

Set
\[
b=\operatorname{PD}_{\widetilde D}\widetilde z\in H^2(\widetilde D,\mathbf Z),
\qquad y=g_*b=\operatorname{PD}_X i_*z.
\]

There is no denominator in this lifting step.

### 3.2. Why the degree-two class on the resolution is algebraic

The restriction map
\[
H^2(\widetilde D,\mathbf Q)\longrightarrow
    \bigoplus_x H^2(Q_x,\mathbf Q)
\]
has kernel equal to the image of \(H^2(D,\mathbf Q)\), by the relative cohomology sequence and the same contraction comparison.

Moreover,
\[
H^2(X,\mathbf Q)\xrightarrow{\sim}H^2(D,\mathbf Q).
\]
For completeness, \(X\setminus D\) is a smooth affine complex fourfold. It has the homotopy type of a CW complex of real dimension at most four. Duality gives
\[
H^k(X,D;\mathbf Q)=H_c^k(X\setminus D,\mathbf Q)=0
\qquad(k<4),
\]
which proves the stated isomorphism.

The kernel of the restriction to the exceptional quadrics is therefore generated by \(g^*h\), of type \((1,1)\). The target of that restriction is entirely of type \((1,1)\). By Hodge functoriality every \((2,0)\) or \((0,2)\) class on \(\widetilde D\) must lie in the kernel, which has no such classes.

Hence
\[
H^2(\widetilde D,\mathbf C)=H^{1,1}(\widetilde D).
\]

The Lefschetz \((1,1)\) theorem now makes \(b\) a divisor class, modulo the harmless torsion convention. Its proper pushforward to \(X\) is an algebraic codimension-two class. Since \(h^2\) is also algebraic, so is
\[
y_0=y-\frac{\int_Xh^2y}{V}h^2.
\]

In particular, in this setting the whole image of \(I\) lies in \(P_A\). There is no appeal to the unknown codimension-two Hodge conjecture, even on an auxiliary variety.

### 3.3. The local boundary coefficient

On \(Q_x\) write
\[
b|_{Q_x}=u_x a_x+v_x a'_x,
\]
where \(a_x,a'_x\) are the two ruling classes. These coordinates are integers for an integral lift.

The normal circle bundle of \(Q_x\) is the link. Its Euler class is \(-(a_x+a'_x)\). Its Gysin sequence gives
\[
H^2(L_x,\mathbf Z)
 \simeq
\frac{\mathbf Z a_x\oplus\mathbf Z a'_x}
     {\mathbf Z(a_x+a'_x)}.
\]
The restriction of \(b\) to the link, followed by link duality, is the boundary of the exterior relative homology class, up to the boundary orientation sign.

The quotient above is freely generated by the class of \(a_x\), with \(a'_x=-a_x\) there. Thus
\[
\boxed{r_x(z)=\pm(u_x-v_x).}
\]

In particular, the difference is integral and primitive as a coordinate map. One must not replace the quotient by the anti-diagonal sublattice, which would incorrectly introduce a factor of two.

### 3.4. The uncorrected intersection identity

Let \(\eta_x\) be the class of a hyperplane \(\mathbf P^2\subset E_x\) in \(H^4(\widehat X,\mathbf Z)\). The point-blowup decomposition gives mutually orthogonal exceptional generators with
\[
\int_{\widehat X}\eta_x^2=-1.
\]
Each is orthogonal to the positive-degree pullback summand from \(X\).

By restriction to \(Q_x\),
\[
\int_{\widehat X}(j_*b)\eta_x=u_x+v_x.
\]
Consequently
\[
\int_{\widehat X}(j_*b)^2
=\int_X y^2-\sum_x(u_x+v_x)^2.
\]

On the other hand,
\[
[\widetilde D]=d\pi^*h-2\sum_x[E_x].
\]
The coefficient two is the multiplicity of the ordinary double point. Applying the divisor self-intersection formula gives
\[
\begin{aligned}
\int_{\widehat X}(j_*b)^2
 &=d\int_{\widetilde D}g^*h\, b^2
           -2\sum_x\int_{Q_x}b^2\\
 &=d\int_S b^2-4\sum_xu_xv_x,
\end{aligned}
\]
where \(S\) is the smooth intersection with a general ambient hyperplane avoiding the nodes. The last equality uses
\[
a_x^2=(a'_x)^2=0,\qquad \int_{Q_x}a_xa'_x=1.
\]

Equating the two results proves
\[
\boxed{\sum_x r_x(z)^2=\int_X y^2-d\int_S b^2.}\tag{1}
\]

This is the uncorrected U4 identity with sign \(+1\) in dimension four. Both terms on the right are integral for integral \(z\) and integral lift \(b\).

The term containing \(d\) cannot be discarded as an integer. It disappears only after reduction modulo \(d\). The related Cartier-fiber argument in V1 does not by itself give (1) for an ample divisor in \(X\).

For comparison, setting
\[
v=\frac{\int_Xh^2y}{V}h,\qquad b_0=b-g^*v/d
\]
gives \(g_*b_0=y_0\), with \(b_0|_{Q_x}=b|_{Q_x}\). The same calculation over \(\mathbf Q\) gives
\[
\sum_x r_x^2=\int_X y_0^2-d\int_S b_0^2.
\]
Here \(b_0|_S\) is primitive because
\[
\int_S h b_0=\int_Xh^2y_0=0.
\]
The Hodge index theorem and Hodge–Riemann give the claimed nonnegativity of both signed terms in U1. This centered version is valid, but the **uncentered integral version** is the one needed for C6.

## 4. From the family to an algebraic primitive direction

### 4.1. Monodromy and the signed relation

Locally on \(B\), finite étaleness labels the nodes. The holomorphic Morse lemma with parameters gives disjoint, continuously varying local quadratic models. Taking their boundaries and removing their interiors leaves a proper submersion with boundary over a sufficiently small neighborhood in \(B\).

The resulting link and exterior homology groups are local systems. In particular, \(R\) is preserved by monodromy, and the action on the link groups is a signed permutation action. Its image \(G\) is finite.

The connected finite étale node cover has transitive permutation monodromy: the analytic covering corresponding to a connected finite étale cover is connected, and \(B\) is connected and locally path-connected.

By the Betti formula,
\[
\dim R=2-1=1.
\]
Choose \(0\ne r\in R\). Every \(g\in G\) acts on this rational line by a scalar of finite order, necessarily \(+1\) or \(-1\). Since the matrices are signed permutations, transitivity implies
\[
|r_1|=|r_2|=\cdots=|r_s|>0.
\]
Rescaling by this common rational absolute value gives
\[
r=(\epsilon_1,\ldots,\epsilon_s),\qquad \epsilon_x\in\{1,-1\}.
\]

This argument does not assume orientability. It proves the existence of a signed full relation, not initially its monodromy invariance.

The case \(s=1\) causes no exception.

### 4.2. The integral torsion multiplier

The rational relation means that
\[
\gamma=\sum_x\epsilon_x\delta_x\in H_3(D_t,\mathbf Z)
\]
is torsion. It need not be zero integrally.

Integral Poincaré duality on the compact oriented real six-manifold \(D_t\) and the universal coefficient theorem give
\[
\operatorname{tors}H_3(D_t,\mathbf Z)
\simeq\operatorname{tors}H^3(D_t,\mathbf Z)
\simeq\operatorname{Ext}^1(H_2(D_t,\mathbf Z),\mathbf Z).
\]
The exponent of this last finite group is the exponent of the torsion of \(H_2(D_t,\mathbf Z)\).

Integral homological weak Lefschetz gives
\[
H_2(D_t,\mathbf Z)\simeq H_2(X,\mathbf Z).
\]
This can also be seen by duality for the complement of the smooth ample divisor, which makes the relative homology groups of \((X,D_t)\) vanish in degrees below four.

It follows that \(T\gamma=0\). The integral Mayer–Vietoris identification therefore supplies
\[
z\in H_4(D,\mathbf Z),\qquad r_x(z)=T\epsilon_x.
\]

This is exactly the place where a torsion correction is required. No saturation of the integral relation lattice has been assumed.

### 4.3. The nonsquare contradiction

Let \(y=\operatorname{PD}_Xi_*z\) and \(e=\int_Xh^2y\), which is an integer. Equation (1) gives
\[
T^2s\equiv\int_Xy^2\pmod d.
\]

If the primitive image vanished, then \(y=(e/V)h^2\) rationally. Consequently
\[
V\int_Xy^2=e^2.
\]
Multiplying the congruence by \(V\) gives
\[
VT^2s\equiv e^2\pmod d,
\]
contradicting condition (3).

Therefore \(y_0\ne0\). Section 3 independently proved \(y_0\in P_A\). This completes the forward implication.

There is no division modulo \(d\), so no coprimality hypothesis on \(V,T\) or \(d\) is missing.

### 4.4. The orientation obstruction

For completeness, the primitive map \(I:R\to P\) constructed above is invariant under \(G\). Along a path of the family, the transported representative cycles have homotopic maps into the same ambient \(X\). Their ambient homology images agree. The independence of the filling then gives
\[
I(gr)=I(r).
\]
Averaging implies
\[
I(R)=I(R^G).
\]

For a transitive signed permutation action the invariant space of the full link representation has dimension at most one: an invariant vector is determined by one entry. A sign-reversing stabilizer of a marked node forces that entry to be zero.

Thus a sign-reversing stabilizer would force \(I=0\), contradicting the nonsquare conclusion. In fact under the C6 hypotheses the signed relation line necessarily has trivial monodromy character.

The local Hessian description in C4 gives the same obstruction. In a periodic trivialization along a marked loop let \(H\) denote the Hessian matrix. A continuous family of reducing linear frames \(C\) satisfies
\[
C^tHC=2I.
\]
The endpoint determinant sign of the resulting orthogonal transition is
\[
(-1)^{\operatorname{wind}(\det H)}.
\]
The identity component of \(O(4,\mathbf C)\) acts trivially on link homology. A real reflection acts by \(-1\) on \(H_3(L)\), as seen from the real-part projection to \(S^3\). Nonlinear Morse-chart transitions have the same action as their derivatives, by rescaling the germ. A change of tangent frame multiplies the determinant by a square, and rescaling the defining equation multiplies it by a fourth power. The parity is therefore intrinsic.

An odd-order marked Hessian zero along a punctured disk in the nodal family gives a sign-reversing loop. The obstruction is conditional on the punctured family actually carrying the relevant nodal local systems; the mere presence of a more singular boundary point is not sufficient.

## 5. From an algebraic direction to a smooth connected surface

Now assume \(0\ne v\in P_A\). This implication is permitted to use the algebraicity of \(v\), because it is precisely the hypothesis of this direction. It must not be confused with constructing such a \(v\) from a Hodge class.

The required input is the **static** part of P3. Its proof does not require the deformation-theoretic P1 or P2 arguments.

### 5.1. A fixed virtual class

Clear denominators so that \(mv\), \(m>0\), is represented by an integral signed combination of surfaces
\[
\sum_i n_i Z_i.
\]
In \(K_0(X)\) take
\[
z_0=-\sum_i n_i[\mathcal O_{Z_i}].
\]
Since \(X\) is smooth, the coherent sheaves have finite locally free resolutions. The leading Chern-character formula for a codimension-two support gives
\[
\operatorname{rk}z_0=0,\quad
\operatorname{ch}_1(z_0)=0,\quad
\operatorname{ch}_2(z_0)=-mv.
\]
Only these three components are needed. Alternatively the same components follow by applying Grothendieck–Riemann–Roch to resolutions of the surfaces and taking the alternating derived pushforward classes. The leading term is their ordinary cycle class.

Represent \(z_0=[E]-[F]\). The ranks of \(E,F\) are equal. For sufficiently large \(l\) choose a surjection
\[
(A^{-l})^{\oplus N}\twoheadrightarrow F
\]
with locally free kernel \(G\), padding to \(N\ge4\). Put
\[
U=(E\oplus G)\otimes A^l.
\]
This has rank \(N\) and K-class
\[
[U]=[\mathcal O_X^N]+z_0\otimes A^l.
\]
It follows that \(c_1(U)=0\) rationally and \(c_2(U)=mv\).

For every integer \(t\),
\[
c_2(U\otimes A^t)
=mv+\binom N2t^2h^2.\tag{2}
\]
The multiplier \(m\) is fixed independently of \(t\).

### 5.2. Smoothness, nonemptiness and connectedness

Take \(t\) sufficiently large that \(U(t)=U\otimes A^t\) is generated, and choose \(N-1\) general sections of it.

Their rank-drop locus \(Y\) has expected codimension two. The evaluation map from the tuple-of-sections parameter space to the matrix bundle is submersive because \(U(t)\) is generated. The rank-\((N-2)\) stratum is smooth of codimension two, and the next rank-drop stratum has codimension
\[
(N-(N-3))((N-1)-(N-3))=6>4.
\]
Generic smoothness and the dimension count give a smooth expected-dimensional rank-drop locus with no deeper rank drop, provided it is nonempty.

To prove nonemptiness and connectedness simultaneously, on
\[
X\times\mathbf P^{N-2}
\]
take the universal linear combination of the \(N-1\) sections. Its zero scheme \(W\) is the incidence of a nonzero kernel vector up to scale. Because the rank loss is exactly one, the projection \(W\to Y\) is an isomorphism, including scheme-theoretically in the usual invertible-minor charts.

The incidence is a regular zero scheme of the bundle \(U(t)\boxtimes\mathcal O(1)\), or is empty. Its negative Koszul terms are
\[
\bigwedge^iU^\vee\otimes A^{-it}\boxtimes\mathcal O(-i),
\qquad 1\le i\le N.
\]
For fixed \(U,N\) and sufficiently large \(t\), Serre duality and Serre vanishing make the first factor's cohomology vanish in degrees below four. The projective-space factor has cohomology only possibly in degree \(N-2\). Thus every nonzero cohomology group of a negative Koszul term lies in degree \(N+2\). Its total degree in the Koszul hypercohomology is at least
\[
N+2-i\ge2.
\]
It follows that
\[
H^0(W,\mathcal O_W)=H^0(X\times\mathbf P^{N-2},\mathcal O)=\mathbf C.
\]
This proves both nonemptiness and connectedness.

The degeneracy class is \(c_2(U(t))\), either by the degeneracy formula or by pushing the top Chern class of the universal-combination bundle along the projective-space projection. Hence
\[
\boxed{[Y]=mv+kh^2,\qquad k=\binom N2t^2.}
\]

The resulting smooth connected surface is irreducible. Its \(k\) can be taken arbitrarily large while keeping \(m\) fixed. The argument does not require every sufficiently large integer to occur as \(k\).

This verifies precisely the portion of P3 used in C3 and C6.

## 6. The arithmetic choice before the degree is varied

Primitivity gives \(\int_Xvh^2=0\), and Hodge–Riemann gives \(\int_Xv^2>0\), since \(v\ne0\) is a primitive real \((2,2)\) class on a fourfold.

Thus
\[
M:=V\int_X[Y]^2
=(kV)^2+Vm^2\int_Xv^2.
\]
The correction term is a fixed positive integer independent of \(t\). For sufficiently large \(k\),
\[
(kV)^2<M<(kV+1)^2.
\]
So \(M\) is a positive nonsquare integer.

Fix this particular \(Y\) from now on. Some prime \(p\) has odd valuation in \(M\). The integer
\[
j=\nu_p(T^2M)=2\nu_p(T)+\nu_p(M)
\]
is odd. Therefore \(T^2M\) is not a square modulo \(p^{j+1}\): every integer congruent to it modulo that power has valuation exactly \(j\), which is impossible for a square.

It follows that \(T^2M\) remains nonsquare modulo every multiple of
\[
q=p^{j+1}.
\]

This argument is valid also for \(p=2\). It uses neither a prime-distribution theorem nor a prime avoiding \(T\) or \(V\).

The order of choices is now explicit:
\[
v\ \longrightarrow\ m,U\ \longrightarrow\ Y
\ \longrightarrow\ M,p,q\ \longrightarrow\ d.
\]
In particular the surface is fixed before choosing arbitrarily large degrees divisible by \(q\).

## 7. Construction and verification of the family

Let \(N_Y=N_{Y/X}\) and put
\[
W_d=H^0(X,I_Y\otimes A^d),\qquad
\mathcal E_d=N_Y^\vee\otimes A^d|_Y.
\]
Choose a sufficiently large multiple \(d\) of \(q\).

### 7.1. Conormal evaluation and generic nodality

The exact sequence
\[
0\longrightarrow I_Y^2\otimes A^d
\longrightarrow I_Y\otimes A^d
\longrightarrow\mathcal E_d\longrightarrow0
\]
and Serre vanishing show that
\[
W_d\twoheadrightarrow H^0(Y,\mathcal E_d).
\]
Also \(\mathcal E_d\) and \(I_Y\otimes A^d\) are generated for large \(d\).

For \(f\in W_d\), let \(\sigma_f\) be its conormal section. The singular points of \(D_f=V(f)\) on \(Y\) are exactly the zeros of \(\sigma_f\).

Indeed, in local coordinates \(u_1,u_2\) on \(Y\) and normal coordinates \(v_1,v_2\) with \(Y=(v_1=v_2=0)\), write
\[
f=v_1a_1(u,v)+v_2a_2(u,v).
\]
Then \(\sigma_f=(a_1(u,0),a_2(u,0))\) in the induced frames. At a zero, the Hessian has block form
\[
\begin{pmatrix}
0&B\\ B^t&C
\end{pmatrix},
\]
where \(B\) is the derivative of the conormal section along \(Y\), up to transpose. If the zero is transverse, \(B\) is invertible and the Hessian is nondegenerate. Hence the singularity is an ordinary double point.

The generated rank-two bundle \(\mathcal E_d\) on the smooth surface \(Y\) has general section transverse to zero: the universal evaluation is submersive, and generic smoothness applies to the zero incidence.

Off \(Y\) the system is basepoint-free for large \(d\), so Bertini yields smoothness there. An explicit uniform openness argument is available as well: \(I_Y\otimes A^{d-1}\) is generated, and multiplying a section nonzero at a chosen point outside \(Y\) by sections of \(A\) prescribes a full first jet there. The bad incidence away from \(Y\) therefore has codimension five in section space for each of four parameters of the point, and its projected closure is proper.

We obtain a nonempty Zariski open
\[
B\subset\mathbf P(W_d)
\]
consisting of sections with transverse conormal zeros and no other singularities. It is smooth, irreducible, connected and quasi-projective. Inclusion in the ambient projective linear system is the required morphism.

### 7.2. The exact node count and nonsquare condition

The number of nodes is the top Chern number
\[
\begin{aligned}
s&=\int_Y c_2(\mathcal E_d)\\
 &=d^2\int_Yh^2-d\int_Yh\,c_1(N_Y)
                       +\int_Yc_2(N_Y).
\end{aligned}
\]
Here \(c_2(N_Y^\vee)=c_2(N_Y)\), with no minus sign in rank two.

The leading coefficient is the positive degree of \(Y\), so eventually \(s\ge2\). By the self-intersection formula for the regular embedding \(Y\hookrightarrow X\),
\[
\int_Yc_2(N_Y)=\int_X[Y]^2.
\]
In particular
\[
VT^2s\equiv VT^2\int_X[Y]^2=T^2M\pmod d.
\]
Since \(q\mid d\), condition (3) follows.

This supplies an independent verification of C3's congruence in the reverse direction, not requiring the intersection calculation for an arbitrary filling.

### 7.3. Properness, finiteness and étaleness of the node incidence

Consider the conormal zero incidence
\[
\mathcal N=\{(y,[f])\in Y\times B:\sigma_f(y)=0\}.
\]
It is closed in \(Y\times B\), since it is the zero scheme of the universal conormal section with its parameter-space line factor. As \(Y\) is projective, \(\mathcal N\to B\) is proper.

The incidence agrees scheme-theoretically with the relative singular locus of the divisor family. In the local equation above, the two tangential derivatives of \(f\) have the form
\[
\partial_u f=(\partial_u a)\,v,
\]
with invertible coefficient matrix near a transverse conormal zero. They therefore imply \(v=0\) in the local critical-scheme ideal. The normal derivatives then impose exactly \(a_1(u,0)=a_2(u,0)=0\); the equation \(f=0\) is redundant.

The invertible conormal derivative with respect to \(u\) is the relative Jacobian criterion for \(\mathcal N\to B\) to be étale. Its fibers are finite reduced sets of \(s\) points. Being proper and quasi-finite, it is finite.

This proves the claimed **finite étale morphism**, not just a set-theoretic family having a constant number of points. Properness is relative to \(B\); the total space need not be projective over \(\mathbf C\).

### 7.4. Connectedness and double transitivity

The evaluation map
\[
W_d\otimes\mathcal O_Y\longrightarrow\mathcal E_d
\]
is surjective. Its kernel is a vector bundle. Before restriction to \(B\), the incidence of a conormal zero is the projectivization of this kernel. Since \(Y\) is irreducible, this projective bundle is irreducible. Its nonempty open restriction to \(B\) is irreducible, proving connectedness of \(\mathcal N\).

For the stronger assertion, consider \(Y\times Y\setminus\Delta\). At each pair \(y\ne y'\), the simultaneous evaluation map
\[
W_d\longrightarrow\mathcal E_{d,y}\oplus\mathcal E_{d,y'}
\]
is onto.

To see this, take \(\mathcal E_{d-1}\) generated. A section with prescribed value in its fiber at \(y\), multiplied by a section of \(A\) nonvanishing at \(y\) and vanishing at \(y'\), gives the desired first coordinate and zero second coordinate. Interchanging the points gives the other coordinate. The conormal lifting surjectivity already proved lifts the resulting sections.

Thus the ordered-distinct-pair incidence before restriction is another projective bundle, this time over the irreducible variety \(Y\times Y\setminus\Delta\). Its restriction to \(B\) is nonempty since \(s\ge2\), hence irreducible.

It is precisely the off-diagonal part of \(\mathcal N\times_B\mathcal N\). Connectedness of this finite étale cover means transitivity on ordered distinct pairs. Therefore the permutation action is doubly transitive.

The distinction between single-point and pair incidence is useful: **single-point incidence alone proves the connectedness demanded by C6**. Pair incidence is needed only for the original proof of the Betti-number assertion.

## 8. Betti number of the constructed members: verification of the original proof

### 8.1. The surface supplies unit link coordinates

Near a node on \(Y\), its complex tangent plane is a maximal isotropic plane for the quadratic form in the Morse chart. The real-part projection of that plane to \(\mathbf R^4\) is a real linear isomorphism: a purely imaginary nonzero vector would have strictly negative real quadratic value and could not be isotropic.

Its normalized real-part projection on the tangent link consequently has degree \(+1\) or \(-1\). The smooth surface germ has the same link class as its tangent plane, since rescaling the graph of the germ gives \(C^1\) convergence to the tangent plane on a fixed small sphere, with transversality persisting.

Hence the local boundary of \([Y]\) is a generator at every node. Equivalently, on the point resolution its strict transform meets each \(Q_x\) in a line of one ruling, and the ruling-difference formula of Section 3 gives the same result.

Choose the local link generators using the oriented links of \(Y\) itself. These choices transport continuously in the family because \(Y\) remains a fixed complex submanifold and the nodes move on it. In these coordinates monodromy acts by unsigned permutations, and
\[
\mathbf1=(1,\ldots,1)\in R.
\]

This is not the invalid assertion that transitivity alone provides a global orientation. Here the surface explicitly supplies it.

### 8.2. The two-coordinate consequence of double transitivity

Let \(G\) be the permutation image. On \(\mathbf C^s\) the dimension of the commutant of \(G\) is the number of its orbits on ordered pairs of indices: a commuting matrix has entries constant on such orbits. Double transitivity gives exactly two orbits, the diagonal and its complement.

The constants form one irreducible summand, with multiplicity one by transitivity. Finite-group representations over \(\mathbf C\) are completely reducible. The commutant dimension two therefore implies that the zero-sum complement
\[
W=\{(c_i):\sum_i c_i=0\}
\]
is irreducible.

If \(R\) had dimension greater than one, subtracting the average from an independent vector would give a nonzero vector of \(R_{\mathbf C}\cap W\). This intersection is invariant, so it would equal \(W\). In particular \(R_{\mathbf C}\) would contain \(e_i-e_j\) for two distinct indices.

It remains to prove that this cannot occur in sufficiently large degree.

### 8.3. Independent verification of the N2 tube-period argument

Choose \(g\) and the smoothing \(D_t\) as in Section 2. For a relation \(r\), its linear combination of vanishing spheres bounds in the smooth fiber. Its normal-circle transfer therefore vanishes in \(H_4(X\setminus D_t,\mathbf C)\).

The normal-circle transfer is a homomorphism on homology: it is the Thom isomorphism
\[
H_3(D_t)\simeq H_5(X,X\setminus D_t)
\]
followed by the boundary homomorphism. This justifies passage from a bounding relation to a relation among tube integrals.

For
\[
\omega\in H^0(X,K_X\otimes A^{2d}),
\]
the form
\[
\Omega_t=\frac{\omega}{(f-tg)^2}
\]
is a closed holomorphic top form on \(X\setminus D_t\).

In the Morse chart at a node write
\[
f/g=q,\qquad
\omega/g^2=a(z)\,dz_1\wedge\cdots\wedge dz_4.
\]
The local vanishing sphere on \(q=w\) is parameterized by \(z=\sqrt w\,u\) with \(u\in S^3\), using the branch near \(w=t>0\).

Contracting the top form with the radial vector field divided by \(2w\) gives the fiber integral
\[
\Phi(w)=\frac{w}{2}\int_{S^3}a(\sqrt w\,u)\,d\mathrm{vol}(u).
\]
Odd Taylor terms integrate to zero by antipodal symmetry. Consequently \(\Phi\) extends holomorphically to zero and
\[
\Phi(w)=\frac{\operatorname{vol}(S^3)}2\,w\,a(0)+O(w^2).
\]

The normal-circle tube is represented by allowing \(w\) to run around a sufficiently small circle centered at \(t\). Its integral, with the appropriate orientation, is
\[
\pm\oint_{|w-t|=\rho}\frac{\Phi(w)}{(w-t)^2}\,dw
  =\pm2\pi i\,\Phi'(t).
\]
The limit as \(t\to0^+\) is a nonzero constant times \(a(0)\). This is a nonzero scalar multiple of evaluation of \(\omega\) at that node, in the indicated local trivialization.

The homology relation implies the vanishing of the corresponding sum of tube integrals. Passing to the limit produces a linear dependence among adjoint evaluations with nonzero coefficients exactly on the support of \(r\).

For large \(d\), \(K_X\otimes A^{2d-1}\) is generated. Multiplying its sections by sections of the very ample \(A\) shows that \(K_X\otimes A^{2d}\) separates any two points. In particular its evaluations at two distinct points are linearly independent.

Therefore there cannot be a nonzero relation supported on two points in these degrees. This contradicts the conclusion of Section 8.2 if \(\dim R>1\).

Since \(\mathbf1\in R\), it follows that
\[
\dim R=1,\qquad b_4(D)=b_2(X)+1=2.
\]

This completes the original reverse-direction proof. Only the short period implication of N2 was used, not the sparse-support or sparse-recovery theorems.

## 9. A shorter, independent proof of the reverse Betti assertion

I recommend this alternative for the core equivalence. It eliminates the need for double transitivity and tube periods altogether in the reverse implication.

Blow up the fixed smooth connected surface \(Y\):
\[
p:\overline X=\operatorname{Bl}_Y X\longrightarrow X,
\]
with exceptional divisor \(E\). The line bundle
\[
L_d=p^*A^d\otimes\mathcal O_{\overline X}(-E)
\]
is very ample for sufficiently large \(d\).

Indeed, take \(a\) with \(I_Y\otimes A^a\) generated. The Rees-algebra construction gives a closed immersion of the blowup into
\[
X\times\mathbf P(H^0(I_Y\otimes A^a)^\vee)
\]
whose pullback of the projective-space \(\mathcal O(1)\) is \(p^*A^a(-E)\). Tensoring with \(p^*A^{d-a}\) gives the restriction of a very ample product bundle for \(d>a\).

Let \(\overline D\) be the strict transform of any of the good sections constructed above. It belongs to \(|L_d|\).

Away from the nodes it is isomorphic to \(D\): along the smooth part of \(Y\subset D\), the surface is a Cartier divisor in the smooth threefold, and blowing up a principal ideal changes nothing.

At a conormal zero the local coordinates from Section 7 can be replaced by
\[
(a_1,a_2,v_1,v_2)
\]
because the conormal derivative is invertible. The local equation becomes
\[
v_1a_1+v_2a_2=0,\qquad Y=(v_1=v_2=0).
\]
In the blowup chart \(v_2=\lambda v_1\), the strict transform is
\[
a_1+\lambda a_2=0.
\]
This is smooth; the other chart is identical with indices interchanged. Over each node the fiber is \(\mathbf P^1\).

Thus \(\overline D\to D\) is a smooth projective small resolution with exceptional set a disjoint union of curves \(\mathbf P^1\). The contraction comparison and relative sequence give
\[
H_4(\overline D,\mathbf Q)\xrightarrow{\sim}H_4(D,\mathbf Q),
\]
because both the fourth and third homology of the exceptional set vanish.

Now apply ordinary Poincaré duality and weak Lefschetz to the smooth ample threefold \(\overline D\subset\overline X\):
\[
\begin{aligned}
b_4(D)
 &=b_4(\overline D)\\
 &=b_2(\overline D)\\
 &=b_2(\overline X)\\
 &=b_2(X)+b_0(Y)=2.
\end{aligned}
\]
The last equality is the codimension-two blowup formula.

This proof also explains structurally why connectedness of the chosen surface matters. A smooth support with several connected components would contribute one new degree-two class per component on the ambient blowup.

Together with the single-point incidence argument and the Chern-number congruence, this yields a shorter complete reverse proof using neither N2 periods nor the full double-transitivity assertion.

## 10. Independent safeguards against weakening C6

The following examples check that the three conditions are doing different work.

### 10.1. Connected incidence and \(b_4=2\) do not imply the nonsquare condition

Take \(X=\mathbf P^4\), \(A=\mathcal O(1)\), and \(Y=\mathbf P^2\) a linear plane.

For large \(d\), general sections through \(Y\) have connected node incidence by the projective-bundle argument, and \(b_4(D)=2\) by Section 9. Since \(N_Y=\mathcal O(1)^2\),
\[
s=(d-1)^2.
\]
Here \(V=T=1\), so \(VT^2s\) is a square. The primitive ambient space is zero.

This verifies the necessity of an additional arithmetic discriminator.

### 10.2. Connected incidence and the nonsquare count do not imply \(b_4=2\)

Again take \(X=\mathbf P^4\) and a sufficiently large \(d\) divisible by four.

Parameterize two distinct ordered points and sections singular at those points. For large \(d\) the two first-jet conditions are independent, so the incidence before shrinking is a projective bundle over \((\mathbf P^4)^2\setminus\Delta\). The independence follows by multiplying sections prescribing a first jet at one point by the square of a linear form vanishing at the other and nonzero at the chosen point.

The same method permits nondegenerate quadratic parts at each prescribed singularity. Away from the two points the system is generated, so the open locus with exactly those two ordinary double points is nonempty.

Quotient this smooth irreducible open by the free interchange of the two point labels. The result is a smooth connected quasi-projective base whose connected two-sheeted node cover is the ordered incidence.

Now \(s=2\), which is nonsquare modulo four and hence modulo \(d\). However, the adjoint system \(\mathcal O_{\mathbf P^4}(2d-5)\) separates these two points. Section 8.3 excludes every nonzero relation supported on at most these two points. Therefore
\[
b_4(D)=1,
\]
not two.

Positive defect cannot be inferred from transitive interpolation and arithmetic alone.

### 10.3. The Betti condition and nonsquare count do not imply connected incidence

In \(\mathbf P^4\), fix a plane \(Y\) and a point \(p\notin Y\). For sufficiently large \(d\) divisible by four, choose general sections containing \(Y\) and vanishing twice at \(p\).

The conditions at the two disjoint supports are independently achieved in high degree by Serre vanishing. The conormal zeros on \(Y\) remain transverse, the quadratic part at \(p\) is nondegenerate, and there are no other singularities by Bertini. Thus
\[
s=(d-1)^2+1\equiv2\pmod4.
\]
The incidence is disconnected because the fixed node \(p\) gives a separate section of its finite étale map.

Blow up the plane and the separate point in the ambient space. The resulting fourfold has \(b_2=3\). In high degree the strict transform is a smooth very ample divisor: the needed bundle is \(p^*A^d(-E_Y-2E_p)\), very ample by the same Rees construction applied to the product of the two disjoint-support ideals, with the point ideal squared.

Its fourth Betti number is therefore three. Contracting the exceptional curves over the plane nodes does not change fourth homology. Contracting the exceptional quadric over \(p\) removes exactly one fourth-homology generator, by the pair sequence: the quadric has zero third homology and its divisor class is nonzero, for example by its negative degree on an exceptional ruling line.

Hence \(b_4(D)=2\), while the node count is nonsquare. Nevertheless \(\mathbf P^4\) has no primitive middle cohomology.

This demonstrates why a relation supported on only part of a node set cannot be combined with the total node count. Connected incidence is essential to C6's way of obtaining a signed full relation.

## 11. Source comparison and a sign caution

I checked the relevant original author texts independently of the project's earlier review records.

- [R. P. Thomas, *Nodes and the Hodge conjecture*, author v2, §§3–5](https://arxiv.org/html/math/0212216v2). Lemma 3.1 contains the lift through the point resolution, and Theorem 4.2 gives the high-degree nodal hypersurface construction through a smooth middle-dimensional subvariety. The discussion at the end of §5 also identifies the extra class in the connected-support setting through a Koszul calculation. The transitive-family criterion with the stated nonsquare condition is not being taken as a theorem of Thomas here.
- [M. Saito, *Generalized Thomas hyperplane sections and relations between vanishing cycles*, author v5, Proposition 1, Theorems 1 and 3, §2.5](https://arxiv.org/html/0806.1461v5). These give the rational specialization/vanishing-cycle framework and primitive pushforward of the relation class. The elementary integral exterior proof above does not require the additional general-hyperplane vanishing-cycle hypothesis appearing in Saito's introduction.

**Source caution:** the second displayed equality in [Saito v5, Remark 2.10(ii)](https://arxiv.org/pdf/0806.1461v5) prints a plus sign before \((1-\delta_{n,1})m\) in the formula involving the Hodge-class dimensions of the resolution and the ambient variety. In the fourfold setting the exceptional contribution must instead be subtracted.

Indeed the point resolution has
\[
b_4(\widetilde D)=b_4(D)+s.
\]
The \(s\) exceptional quadric divisor classes are independent, as is seen by pairing them with ruling lines on the different exceptional quadrics; the pairing matrix is \(-I_s\). The contraction sequence proves the formula. Since all of \(H^2(\widetilde D)\) is \((1,1)\) here, the correct dimension relation is
\[
\dim R
=\dim\operatorname{Hdg}^1(\widetilde D)
 -\dim\operatorname{Hdg}^1(X)-s.
\]
This agrees with the independent exterior computation and the exact sequences following Saito's displayed formula. The printed sign is a source-level caution, **not an error in C6**, whose Betti calculation is independently justified.

## 12. Logical dependencies and remaining limitation

The following passages are justified without circular reasoning:

- The topological relation space comes from ordinary integral topology of a nodal section and its smoothing.
- Its dimension comes from ordinary Betti numbers, not from any presumption that the defect is algebraic.
- The unit absolute values follow from transitivity and one-dimensionality, not prior orientability.
- Integral lifting uses the ambient torsion exponent, not an assumption that rational relations lift without multiplication.
- Algebraicity of the primitive image uses only the divisor theorem on the smooth point resolution, together with \(b_2(X)=1\).
- The nonsquare contradiction uses the uncorrected integral intersection identity.
- The reverse proof uses a known algebraic direction, an actual algebraic vector bundle construction on \(X\), and then an actual open algebraic family of hypersurfaces.
- Neither implication requires N3, the sparse support estimates, the large-degree rank tests, the deformation arguments P1–P2, or a general Hodge conjecture assumption.

The potential circular step would be to begin the reverse proof with a nonzero member of \(P_H\), rather than \(P_A\), and silently choose the virtual **algebraic** K-class or smooth surface representing it. The algebraic K-class in Section 5 is obtained from an existing cycle. Its existence for an arbitrary primitive rational Hodge class is exactly what has not been shown.

If \(\dim P_H=1\), any nonzero class in \(P_A\) spans \(P_H\). The complementary rational Hodge summand \(\mathbf Qh^2\) is algebraic. All other codimensions on the fourfold follow from the divisor theorem, hard Lefschetz, components and points. Thus in this rank-one situation C6 is indeed equivalent to rational HC on the given \(X\).

For larger \(\dim P_H\), one such family proves only a nonzero algebraic primitive direction; it need not detect every prescribed primitive Hodge class.

**Final assessment:** C6 passes the independent mathematical reconstruction. No corrective change to the equivalence itself is necessary. The surface-blowup argument of Section 9 is a useful simplification, and the source sign caution should be observed if the printed resolution-dimension formula is quoted. The unresolved task is the simultaneous production of the three geometric and arithmetic conditions from the Hodge hypotheses alone.

**Confidence:** 0.99. No files edited.
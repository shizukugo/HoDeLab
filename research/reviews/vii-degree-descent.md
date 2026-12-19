# Effective adjoint descent from a surface on the split fourfold

**Verdict: passes, with the constant one.** Say **equal after projecting to** \(T\otimes T\), or modulo its *orthogonal complement*, not modulo \(T\otimes T\) itself. The full unprojected adjoint need not be an effective class. The construction works for unequal blocks as well, writing \(T_1\otimes T_2\) in place of \(T\otimes T\).

## 1. The two sheets over the open and their closures

Use \(Y_1:u^6=f(x)\), \(Y_2:v^6=g(y)\), \(q=q_1\times q_2\) where the double-cover coordinates are \(u^3,v^3\), \(p:W\to Y_1\times Y_2\) the blowup of \(C_1\times C_2=(u=v=0)\), and \(m:W\to X\) the resolved map \([vx:\epsilon uy]\), \(\epsilon^6=-1\). Denote the exceptional divisor by \(E_W\), the ramification curves on the double planes by \(R_i\), and the strict transforms of \(u=0,v=0\) by \(F_1,F_2\). The transpose of the reduced correspondence is

\[
{}^tK=\tfrac13(qp)_*m^*.
\]

Let \(D_0=(f(x)=g(y)=0)\) in \(X\). Over \(X^\circ=X\setminus D_0\), a lift of \([a:b]\) to \(W\) is precisely

\[
([a:z],[b:\epsilon z]),\qquad z^6=f(a)\ne0.
\]

This is the étale degree-six cover, with roots interpreted on projective trivializations. The image in the product of double planes is \(([a:z^3],[b:\epsilon^3z^3])\). Quotienting the simultaneous cube roots gives exactly the two-sheeted étale relation \(w^2=f(a)\), \(w=z^3\), with simultaneous deck change of the two double planes. In particular there is no additional factor of three or six in the claimed adjoint.

Let \(Z\) be an integral surface not contained in \(D_0\), and let \(U\) be the cycle closure in \(W\) of the inverse image of \(Z^\circ=Z\cap X^\circ\). Take every component with its generic multiplicity. There need not be a connected lift. Then

\[
m_*U=6[Z],\qquad B(Z):=\tfrac13(qp)_*U
\]

is the integral effective surface cycle obtained by closing the two-sheeted relation over \(Z^\circ\) and pushing to the K3 product. Indeed, the map from the six-sheeted pullback to that relation is finite étale of degree three there. Its proper pushforward on the closures is three times their fundamental cycle by generic degrees; no vertical components are added to a cycle closure. On the open \(qp\) is finite over the complement of both ramification curves, so these images are surfaces. As usual pushforward retains the degree onto each image, even when distinct components have the same image.

## 2. The entire boundary, including the endpoints

Set-theoretically \(m^{-1}D_0=E_W\cup F_1\cup F_2\). On the first exceptional chart \(v=u\lambda\) the map is \([\lambda x:\epsilon y]\) and the first equation becomes \(\lambda^6u^6=0\); the reciprocal chart gives the other strict transform. The strict transforms map to the endpoints of the join, and \(qp\) sends them to \(R_1\times S_2\) and \(S_1\times R_2\), respectively. The whole exceptional divisor goes to \(R_1\times R_2\) under \(qp\), including the two endpoint sections. The preimage of a vertex must **not** be assumed finite.

On \(m^{-1}X^\circ\) the cohomology pullback of \([Z]\) is the class of the étale inverse image. Hence \(m^*[Z]-[U]\) is supported on the above boundary by localization; this uses no effectivity of an excess pullback. Proper pushforward shows that \({}^tK[Z]-[B(Z)]\) is supported on

\[
(R_1\times S_2)\cup(S_1\times R_2).
\]

Its \(T_1\otimes T_2\) projection vanishes. In fact restriction to the product of the two open complements respects Künneth bidegrees and the kernel on \(H^2(S_i)\) is \(\mathbf Q [R_i]=\mathbf Q h_i\) by localization. Thus the kernel in the \((2,2)\) **Künneth bidegree** has an ambient slot, orthogonal to the transcendental tensor. The same proof with \(U=0\) applies to **every** surface contained in \(D_0\), without requiring it to dominate the two branch curves. This establishes the precise identity

\[
\operatorname{pr}_{T_1\otimes T_2}({}^tK[Z])=
\operatorname{pr}_{T_1\otimes T_2}[B(Z)]
\]

with \(B(Z)=0\) for boundary surfaces.

## 3. Degree comparison

For an effective surface cycle \(B\) on the product put \(d_i(B)\) equal to the coefficient of \([S_i]\) in its pushforward to factor \(i\). This is additive with multiplicities, using degree **zero** for a nondominant projection. Let \(H=m^*h_X\), \(L_i=(\operatorname{pr}_i qp)^*h_i\) on \(W\). Since \(q_i^*h_i=\mathcal O_{Y_i}(1)\) and the base ideal of the six sections of the block map is \((u,v)\),

\[
H=L_1+L_2-E_W,\qquad H-L_1=F_2,\quad H-L_2=F_1.
\]

Each \(F_j\) is effective and contains no component of \(U\). Both \(H,L_i\) are nef; consequently \((H-L_i)(H+L_i)U\ge0\). By the projection formula and \(h_i^2=2\),

\[
\boxed{6d_i(B(Z))=L_i^2U\le H^2U=6\deg_X Z.}
\]

This handles any base curves or points on \(Z\) at the opposite vertex. Equivalently \(d_i(B(Z))\) equals the generic degree of the rational block projection \(Z\dashrightarrow\mathbf P^2\), with zero for nondominance: compose the degree-six lift with that projection, or first go via \(qp\) and then the degree-two plane map, to count the same generic degree. For equal blocks, the plane \(y=\epsilon x\) of degree one lifts to the diagonal with multiplicity one, so simultaneous equality is possible in this unrestricted geometric estimate. That example acts by a scalar and is not a trace-zero detection.

## 4. Application to the escaping real-multiplication order

Let \(S=S_n\) have Picard number one, \(T=h^\perp\), and \(\operatorname{End}_{\mathrm{HS}}T=E\) as in VII.19. Put \(\eta=3\theta-1\); the field trace of \(\theta\) is one, so \(\operatorname{tr}_T\eta=7\operatorname{Tr}_{E/\mathbf Q}\eta=0\). For a surface with nonzero pairing with \(K(\eta)\), adjunction and §2 give

\[
0\ne([Z],K(\eta))_X=([B(Z)],\eta)_{S^2}.
\]

At least one irreducible component \(V\) of \(B(Z)\) has nonzero pairing. Its action on \(T\) is nonscalar by trace orthogonality, and both projections are dominant since a curve or point restriction kills the transcendental action. If every such nonscalar irreducible surface satisfies \(d_1(V)d_2(V)>c n^2\), then

\[
 c n^2<d_1(V)d_2(V)\le d_1(B(Z))d_2(B(Z))\le (\deg_X Z)^2.
\]

Thus \(\deg_X Z>\sqrt c\,n\). The same lower bound holds for at least one geometric component of any signed rational detecting cycle, irrespective of the number of terms or denominators. It is **not** a lower bound on signed total degree, auxiliary source genus, or the least containing divisor twist. No existence of a detecting cycle has been assumed except within the implication.


# IX.18 · Moving a CM kernel in two directions, and testing the other three on a sextic fourfold

**Scope after review.** In §1 record the cubic action and the extension of $J$ by zero on $L$, not the individual pair projectors. The five-dimensional base records only the cubic. Work on the chosen labelled period sheet. The deck used for induction is simultaneous. In §§3–6 use the **actual** Gram rank, with the tabulated numbers only at the chosen full-rank data and with the stated fixed-locus characters; use the inverse adjoints and correction in the quotient report. In §7 a common lattice means integral Hodge isomorphisms onto the same image lattice, not merely rational maps to one space. The existence statement on two-balls is unconditional. The five-dimensional lift is conditional. See the [ball and rank audit](../reviews/ix-eq-ball-ref.md), [quotient and lifting audit](../reviews/ix-eq-quotient-ref.md), [matrix and induction audit](../reviews/ix-eq-matrix-ref.md), and [exact minor certificate](../experiments/ix-equivariant.mjs).
Everything is over \(\mathbf C\). The goal is a nonscalar rational algebraic endomorphism of the transcendental Hodge structure of a specified degree-two, Picard-one K3 surface \(S\), with \(\operatorname{End}_{\rm HS}T(S)=E\) a totally real cubic. Write \(V=h^\perp\), including **all** new algebraic vectors at specializations, and \(q\) for cup product. At every centre below the action on \(V\) is the full self-adjoint cubic action, not just its restriction to the smaller transcendental lattice. Write \(\gamma_a\in V\otimes V\) for the tensor corresponding to \(a\in E\) via \(q\), extended by zero on \(h\).

**What is constructed.** There are actual equivariant perfect complexes of nonscalar class on a CM square which move algebraically on two-dimensional unitary balls inside the five-dimensional RM domain. One can arrange many such balls through the *same* centre. They need not use the same complex, and they do not give five-dimensional transport.

**New obstruction calculation.** There is an explicit change of geometry which sees many more tests than the invariant part of the ordinary K3-square deformation space. Write \(S_o:\ w^2=f(x)\) for a smooth double plane, \(C=(f=0)\), \(Y=S_o^2\), \(d_Y=(\tau,\tau)\) for simultaneous deck, and \(s\) for swap. Set
\[
 X=(F=f(x)-f(y)=0)\subset\mathbf P^5,\qquad H=c_1(\mathcal O_X(1)).
\]
The following ranks are attained simultaneously at suitably chosen CM centres for **every** input as above, allowing a rationally Hodge-isometric change of the target, reversible algebraically by Buskin. Here \(A_3\) scales one block of three variables by a cube root of unity, and \(\mathfrak S_3=A_3\rtimes\langle s\rangle\).

| group on \(X\) | corresponding group on \(Y\) | invariant sextic tangent dimension | Serre Gram rank \(\rho\) | sufficient invariant \(\operatorname{ext}^2\) upper bound |
|---|---|---:|---:|---:|
| trivial | use a correspondence, not an equivalence | 426 | 421 | 422 |
| \(A_3\) | \(\langle d_Y\rangle\) | 138 | 133 | 134 |
| \(\mathfrak S_3\) | \(\langle d_Y,s\rangle\) | 64 | 59 | 60 |

The precise character conditions are in §§3–4. The 100 additional tests in the second row and 45 in the third are genuine, not counts of putative independent cosections. In the last two rows the bounds are on **invariants of the actual K3 complex**, with no bound on its other Ext groups. There is also a version not asking for an Ext computation: a degree-six quotient of polynomial matrices modulo scalar matrices (§5), or ambient normal cohomology of a surface in \(\mathbf P^5\) (§6). These reductions preserve the obstruction dimension, including for complexes with negative self-Ext. I do not obtain a seed satisfying the five-dimensional test. In fact the readily available induced kernels miss it, and low-degree equations exclude several other natural candidates (§7).

## 1. A rank-six centre with actual two-parameter deformations

Use \(V=E^7\), \(q=\operatorname{Tr}_{E/\mathbf Q}\Phi\), with signatures \((2,5),(0,7),(0,7)\); call the first place active. We can arrange an orthogonal decomposition
\[
 V=U\perp L,\qquad U=W_1\perp W_2\perp W_3,\quad W_j=\langle b_j,D b_j\rangle_E,\quad \dim_E L=1,
 \tag{1}
\]
with \(D>0\) rational, \(W_1\) active-positive and the other planes negative at the active place. All three are negative at the compact places. We can insist that \(K=E(\sqrt{-D})\) have only the roots of unity \(\pm1\).

Here is the arithmetic. Let \(c_0=\det\Phi\) in some basis. At all but finitely many finite places of \(E\), \(\Phi\) is isometric to \(\mathbb H^3\perp\langle-c_0\rangle\), by local classification. Choose \(-D\) nonsquare in every exceptional completion. At a rational prime, the completions of a cubic can include at most one degree-two field, and an odd-degree completion kills no quadratic square class. Thus a nonsquare rational local class can be chosen avoiding the possible one quadratic extension, also at two. Use weak approximation, imposing odd valuation at an additional prime \(>7\). Over \(K\) the two seven-forms become isometric: at the exceptional places quadratic extension kills the local Hilbert-symbol discrepancies, and the infinite places are complex. Use Hasse–Minkowski. The number \(c=c_0/D^3\) is negative at all real places and is represented by \(\Phi\) (local isotropy in dimension seven at finite places). Split off \(L=\langle c\rangle\). Since \((-c_0)/c=-D^3\) becomes a square, \(U_K\) is hyperbolic. An isotropic vector \(x+\sqrt{-D}y\) then gives \(x\perp y\), \(\Phi(x)=D\Phi(y)\ne0\), since the compact places make the form anisotropic over \(E\). Split this plane and repeat. This proves (1). If a root of unity of order \(n>2\) belonged to \(K\), then \(\varphi(n)\mid6\); the cyclotomic fields of degrees two or six contain one of \(\mathbf Q(i),\mathbf Q(\sqrt{-3}),\mathbf Q(\sqrt{-7})\). The extra ramified prime precludes these being \(\mathbf Q(\sqrt{-D})\), and a sextic field cannot contain two distinct quadratic fields.

On \(U\) use the skew-adjoint \(J\) sending the first basis vector of each pair to the second and the second to \(-D\) times the first. The active oriented positive plane of \(W_1\) gives a period \(z_o\); choose the matching eigenvalue of \(J\). One can bring this oriented plane arbitrarily close to the given period by the rational points of \(\operatorname{Res}_{E/\mathbf Q}\operatorname{SO}(\Phi)\): the Cayley chart gives density near the identity, hence the closure contains the real identity component. Move the decomposition as well. The polarized local period theorem gives an ample degree-two centre. At the centre \(T(S_o)_{\mathbf Q}=W_1\): a rational vector of \(W_1\) with zero active projection is zero, and the complement is Tate. The endomorphism field of this simple Hodge structure is \(K\): it contains \(K\), already of degree six, and an endomorphism is detected on the period line (use the simplicity of the K3 transcendental structure). In particular this is a CM centre.

In the active part of \(U\) the positive lines in the chosen \(J\)-eigenspace form a complex two-ball. On it \(U\) and \(L\) remain Hodge, \(L\) is Tate, and \(J\) is Hodge on \(U\). For every \(t\in E\),
\[
 (1+tJ)(1-tJ)^{-1}\big|_U\ \oplus\ 1_{L\oplus\mathbf Q h}
\]
is a rational Hodge isometry. On \(U\) their rational span contains \(E\): differentiating twice in a rational scalar multiplying \(t\) gives multiples of \(-Dt^2\), and squares span \(E\). More explicitly, every rational linear functional annihilating all values annihilates the Taylor coefficients of this rational function. Apply [Buskin, Theorem 1.1](https://arxiv.org/pdf/1510.02852#page=2), and correct the action on the Tate summands by divisor products. This gives \(\gamma_a\) algebraically on every fibre of the ball, including Picard jumps.

This fibrewise statement gives a genuine family here. Take the smooth germ with the specified integral multiples of the projectors, the cubic action and \(J\) all recorded. It is algebraic by [Cattani–Deligne–Kaplan, Theorem 1.1](https://arxiv.org/pdf/alg-geom/9402009#page=2); one may work on a transverse algebraic slice of the smooth sextic parameter space and use its universal double plane. Locally the equations are the linear eigenline conditions just given. On the smooth irreducible base carrying these tensors, consider finite products of relative Hilbert schemes with specified signed integer coefficients and denominators. On a connected component the corresponding cohomology class is flat, hence equality with the given flat tensor propagates. The countably many proper closed images cannot cover an analytic open ball. Take a dominating component, a closed point of its generic fibre, trace and divide by the degree, and close the resulting cycle on the smooth total space. Its cohomology restricts to the specified flat section everywhere, including the centre. After clearing denominators, use the direct sum of structure sheaves of the codimension-two components, shifting the negative terms by one. This is perfect and its derived restrictions have \(\operatorname{ch}_0=\operatorname{ch}_1=0\), \(\operatorname{ch}_2=k\gamma_a\), \(k\ne0\). Inducing by the deck and swap group gives an actual equivariant perfect family, multiplying the middle class by the group order. No compatibility of independently chosen virtual lifts is used.

Changing the two negative pairs and the leftover line by \(\operatorname{SO}_E(W_1^\perp)(E)\) gives many such balls at the very same centre. In the active negative five-space their tangent two-planes are dense among complex totally isotropic two-planes: use the Cayley chart and the transitivity of real \(\operatorname{SO}(5)\) on those planes (take real and imaginary parts of a unitary basis). But all these ball germs lie in \(q(z,z_o)=0\), because they use isotropic eigenspaces containing \(z_o\). In quadric coordinates \(z=z_o+t-q(t,t)\bar z_o/2\), \(q(z_o,\bar z_o)=1\), this is just \(q(t,t)=0\). Spanning the tangent space is not transport, and the actual complexes and denominators may depend on the ball.

## 2. One resolution, two quotients

Let \(\pi_Y:\widetilde Y\to Y\) blow up \(C\times C\) (viewing \(C\) as the ramification curve), and \(\pi_X:\widetilde X\to X\) blow up the two disjoint coordinate sextic curves. There are quotient maps
\[
 \widetilde Y\xrightarrow{\sigma_Y} Z \xleftarrow{\sigma_X}\widetilde X,
 \qquad Z=\widetilde Y/\langle d_Y\rangle=\widetilde X/A_3. \tag{2}
\]
Indeed over the two plane directions \(([x],[y])\) write an ambient point as \([u x:v y]\). The blowup on the right has equation \(u^6 f(x)=v^6 f(y)\); the quotient has \([U:V]=[u^3:v^3]\), \(U^2 f(x)=V^2 f(y)\). The blowup on the left records \([U:V]=[w_y:w_x]\), with \(w_x^2=f(x), w_y^2=f(y)\). On either ratio chart simultaneous sign invariants give exactly the same equation. These homogeneous descriptions have matching transitions when the plane representatives change. They work also for independent branch polynomials. The construction commutes with swap. Scaling \(x\) by a primitive sixth root acts on \(Z\) as the remaining single deck involution; denote the scaling on \(X\) by \(r\).

For \(\gamma\in V\otimes V\) put
\[
 \gamma_Z=\tfrac12\sigma_{Y*}\pi_Y^*\gamma,\qquad
 \Gamma=\pi_{X*}\sigma_X^*\gamma_Z. \tag{3}
\]
The single deck acts by minus on all of \(V\), since its quotient has invariant \(H^2=\mathbf Qh\). Rational transfer gives \(\sigma_Y^*\gamma_Z=\pi_Y^*\gamma\). Moreover \(\pi_X^*\Gamma=\sigma_X^*\gamma_Z\): this is in the minus eigenspace for \(r\), whereas the extra blowup summands are invariant (the action on the centres is trivial and it preserves the relative hyperplane classes). Thus \(r^*\Gamma=-\Gamma\), \(\Gamma\) is primitive, and the correspondence scales the pairing by \(3/2\). In particular \(\Gamma_a^2=(21/2)\operatorname{Tr}_{E/\mathbf Q}(a^2)\). It is an algebraic map of variations and identifies the two holomorphic top lines, by injectivity. The primitive diagonal is allowed as part of \(a\), but it is important not to omit the action on the acquired divisors.

There is an object-level version. In this note \(D^b_G\) means the derived category of equivariant coherent sheaves. There are equivalences
\[
 D^b_{\langle d_Y\rangle}(Y)\xrightarrow{\Psi_Y}D^b(Z)
 \xrightarrow{\Phi_X}D^b_{A_3}(X),\qquad
 \Psi_Y P=(R\sigma_{Y*}L\pi_Y^*P)^{d_Y},\quad
 \Phi_X B=R\pi_{X*}L\sigma_X^*B. \tag{4}
\]
For the first use [Krug–Ploog–Sosna, Theorem 3.1, \(n=m=2\)](https://arxiv.org/pdf/1701.01331#page=3). For the second use [Bridgeland–King–Reid, Theorem 1.1](https://arxiv.org/pdf/math/9908027#page=4). At the two fixed curves the three normal weights are all the same primitive cube root on each curve, but are inverse between curves. The main cluster component is the quotient of the blowup and the universal family is the blowup: locally in scalar normal coordinates one chooses a generating weight-one coordinate \(t\) (using the generator appropriate to that chart), expresses the others as multiples of \(t\), and writes \(t^3=a\). These are exactly the ratio and quotient charts; invariant coordinates are scalars. Equivalently apply the local cluster description of [Krug–Ploog–Sosna, Proposition 2.2](https://arxiv.org/pdf/1701.01331). The action preserves the four-form, and the fibre product dimension is at most \(\max(4,1+2+2)=5\), as required by BKR. Swap normalizes both actions and the kernels have their natural swap structures. In particular an additional swap linearization on the left gives an \(\mathfrak S_3\)-linearization on the right, and self-Ext invariants agree by full faithfulness and exactness of averaging. The functors and their adjoints exist also over the smooth split families: use the displayed pull-pushes and relative duality, giving perfect kernels commuting with fibre restriction. To recover the given centre after deforming its transform one can apply the adjoints of the equivalences in reverse order; no assertion that two differently defined McKay functors are mutual inverses is needed.

## 3. The Hodge ranks, including a reproducible full-rank certificate

Let \(R=\mathbf C[x_0,x_1,x_2]/(f_{x_i})\). It is a complete intersection of three quintics with socle degree 12. The complete sextic deformation space modulo projective coordinates is
\[
 H^1(T_X)=\bigoplus_{p=0}^6 R_p\otimes R_{6-p},\quad
 (\dim R_j)_{j=0}^6=(1,3,6,10,15,18,19).
\]
Use the normal and Euler sequences, or [Carlson–Griffiths, §3, Theorems 2–3 and the residue formula](https://publications.ias.edu/sites/default/files/infinitesimalvariations_0.pdf#page=6). For a middle Hodge class \(b\), its symmetric form \(B_b\) on these tangents is the pairing of \(b\) with the second derivative of a local holomorphic volume form, up to fixed sign. It factors through multiplication in the Jacobian ring, by differentiating the simple-pole residue twice. Its radical is the tangent kernel of the Hodge condition: contraction of the volume form identifies tangents with \(H^{3,1}\). The class \(H^2\) contributes zero. For \(b=\Gamma_a\) both \(b\) and the volume transform by \(-1\) under \(r\), so only \(p+p'=0\bmod6\) pairings occur.

On the two pure blocks use variations \(g_1(x)-g_2(y)\), corresponding to \(u,v\in V^{1,1}\) by contraction on the double planes. Each \(R_6\to V^{1,1}\) is an isomorphism: the sextic deformations modulo coordinate changes are the polarized double-plane deformations (alternatively take invariant direct image of the tangent sheaf, \(T_{\mathbf P^2}(-\log C)\), and use its normal sequence). Put \(\lambda=a_0\) at the active place. Differentiating the two period lines in (3) gives, up to a common nonzero factor,
\[
 -\lambda q(u,u')-\lambda q(v,v')+q(au,v')+q(au',v). \tag{5}
\]
Here the period is normalized by \(q(z,\bar z)=1\); differentiate \(q(z,z)=0\) twice for the pure terms. In particular under \(R_6\simeq V^{1,1}\), \(q\) is proportional to the socle pairing: use the pure term with \(a=1\) and Jacobian multiplication. For \(a\notin\mathbf Q\) the three values of \(a^2\) are distinct, since \(a^2\) generates the cubic. Thus the kernel in (5) is the diagonal active \((1,1)\)-part, dimension five. The rank is 33 and the rank on swap-invariants is 14.

For \(p=1,2,3\) the block against \(6-p\) is, up to a nonzero constant,
\[
 B_p(i\otimes j,k\otimes l)=q\big(a(ik),jl\big),
 \quad i,l\in R_p,\quad j,k\in R_{6-p}. \tag{6}
\]
This follows without any choice of a residue splitting for \(b\): the same product in \(R_6\otimes R_6\) is obtained by multiplying the two pure deformations \(ik\) and \(jl\), whose pairing is already fixed by (5). Swap acts on deformation polynomials as \(G(x,y)\mapsto-G(y,x)\), since it negates \(F\). The middle block for swap-invariants is therefore \(\Lambda^2 R_3\), of dimension 45, **not** the 55-dimensional symmetric square. A nondegenerate middle block restricts nondegenerately to both eigenspaces.

### Simultaneous nondegeneracy

At the Fermat ternary sextic, the pairing on \(R_6\) in lexicographically increasing exponent order is the anti-identity \(J_0\), up to scale. The complex orthogonal orbit of a self-adjoint matrix of eigenvalue multiplicities \(5,7,7\), allowing the three eigenvalues to vary, contains matrices for which (6) has ranks \(54,90,100\). Here is an exact certificate. All matrix entries in this calculation are modulo 1009; the pseudo-random sequence is just a short way of specifying nineteen fixed rational reflections. Indices begin at zero.

```
R(n) = lexicographically sorted triples in {0,1,2,3,4}^3 of sum n
J0[i,j] = 1 if i+j=18, otherwise 0
M = diagonal matrix, entry i selected by w=min(i,18-i):
    1 for w in {0,1,9}, 2 for w in {2,3,4}, 3 for w in {5,6,7}
    replace the block on {8,10} by [[5,-1],[-1,5]] / 2
s = 1
repeat 19 times:
    for i = 0,...,18:
        s = (48271*s) mod 2147483647       # integer recurrence
        v[i] = s mod 1009
    P = I - 2*v*(v^t*J0)/(v^t*J0*v)
    M = P*M*P
for p in [1,2,3]:
    pairs = [(i,j) for i in R(p) for j in R(6-p)]
    for row (i,j), column (l,k) in pairs x pairs:
        if i+k or j+l is outside R(6): entry = 0
        else: entry = M[18-index(i+k), index(j+l)]   # indices in R(6)
    eliminate from left to right, taking the first available nonzero pivot,
    swapping it to the next row and clearing below without scaling the pivot row
```

The resulting (rank, product of pivots without row-swap signs) are \((54,68),(90,473),(100,534)\). These are finite-field computations, not a proposed finite-characteristic K3. The matrices preserve the required self-adjointness and multiplicities; the two-dimensional initial block has orthogonal eigenlines of eigenvalues 2 and 3. The nonzero minors lift to characteristic zero. In odd dimension the orthogonal and special-orthogonal conjugacy orbits are the same.

To justify use for the prescribed field and target, choose a small metric ball in the marked ample degree-two period domain at the Fermat double plane where the family of smooth sextics is a local chart modulo coordinates. The primitive degree-two polarizations can be identified in the K3 lattice (the primitive vector orbit criterion in a lattice containing two hyperbolic planes). First bring the CM plane of §1 sufficiently close to the given period. A real special orthogonal element in the identity component sends the oriented CM plane to the Fermat plane. At that image the possible decompositions of its negative 19-space are the real compact orthogonal orbit of the reference decomposition. This orbit is Zariski dense in the complex orbit: the real compact orthogonal group is Zariski dense in its complexification. The three eigenvalues of a rational \(a\in E\) are dense in \(\mathbf R^3\) by the real splitting of \(E\). Hence the open condition just certified holds for a real frame and an actual nonscalar \(a\in E\). Approximate the combined real motion by \(g\in\operatorname{SO}(V,q)(\mathbf Q)\) using the Cayley chart. Openness preserves all ranks. We transport the action by conjugation with \(g\), and extend \(g\) by the identity on \(h\). Both the moved centre and the moved target are still in the chart: real isometries preserve their original small period distance. The small joining geodesic in the active type-IV domain is in the chart, since this subdomain is totally geodesic. This constructs actual CM centres, not necessarily a statement about the ranks on the original integral marking. An algebraic correspondence at the moved target is pulled back to the given target by Buskin's theorem on the rational Hodge isometry and its inverse.

The ranks now follow: \(33+2(54+90)+100=421\), \(33+100=133\) in the \(A_3\)-invariants, and \(14+45=59\) in the \(\mathfrak S_3\)-invariants. In each case the five-dimensional kernel is already integrated by the diagonal RM chart. In particular the full local Hodge locus for \(\Gamma_a\) in sextic moduli is smooth of dimension five at these centres: its tangent dimension equals the dimension of a contained smooth germ. This says nothing by itself about the algebraicity of its members.

## 4. A conditional lift of an actual perfect complex

On \(X\) take a perfect complex \(Q\), equivariant under the group \(G\) in the chosen row. Assume that
\[
 \operatorname{ch}_2(Q)=k\Gamma_a+cH^2,\quad k\ne0, \tag{7}
\]
with rational coefficients. For the last two rows one can also add an \(r\)-invariant class which stays Hodge for independent split deformations in row two, or for diagonal split deformations in row three. Indeed \(r\)-invariance forces its Gram form to vanish on pairs of pure directions and on pairs of middle directions (the volume has character \(-1\)); its mixed form vanishes on the relevant pure directions by the Hodge hypothesis there. The ranks in the table are unchanged.

Here is a direct condition on a K3-square object for these two rows. Take \(P\) equivariant under the indicated group on \(Y\), with \(\operatorname{ch}_2(P)=k\gamma_a\) up to point axes and \(h\otimes h\). In the derived restriction to \(C\times C\) let \(P_-\) denote the negative \(d_Y\)-part. Require
\[
 c_1(P_-)\text{ in the span of the two curve axes, allowing also }[\Delta_C]
 \text{ in the swap row}. \tag{8}
\]
For \(Q=\Phi_X\Psi_Y P\), (7) with the allowed correction follows. To see this, write \(j:B\hookrightarrow\widetilde Y\) for the exceptional divisor and \(p:B\to C\times C\). For a bundle there is an exact sequence
\[
 0\to\sigma_Y^*\Psi_Y P\to\pi_Y^*P\to j_*p^*P_-\to0.
\]
Locally at the ramification divisor take invariant and anti-invariant frames by averaging lifts of a fibre eigenbasis. The anti-invariant columns in the first map acquire one local equation of \(B\). By equivariant resolutions the identity holds in K-theory for perfect complexes. The correction in degree four after pullback is therefore
\[
 -j_*\big(p^*c_1(P_-)-\tfrac12\operatorname{rk}(P_-)c_1(N_{B/\widetilde Y})\big).
\]
It is single-deck invariant and stays Hodge on the stated split family by (8). On the \(X\)-side of (4), degree four is obtained by pulling back and pushing forward as in (3): off the two coordinate curves this is literal, and a class in degree four cannot be supported on curves of codimension three. Thus no unexamined equivariant Hodge-lifting hypothesis is hidden in the test. Merely knowing \(\operatorname{ch}(P)\) without fixed-locus data would not justify it. Compare the separate equivariant-class hypothesis in [Perry, Theorem 6.3 and Remark 6.4](https://arxiv.org/pdf/2604.00511#page=25).

**Claim.** If \(n=\dim\operatorname{Ext}^2_X(Q,Q)^G\le\rho+1\) then \(Q\) lifts algebraically and equivariantly after an étale localization of the smooth five-dimensional RM base at the centre. In rows two and three \(n\) is the invariant self-Ext dimension of \(P\) by (4), and \(P\) itself lifts.

First reduce to a bundle without changing \(n\). Shift to Tor-amplitude \([-b,0]\). Take an equivariant map \(A\to Q\), \(A=\mathcal O_X(-m)\otimes W\) for a representation \(W\) and large \(m\), surjective on \(\mathcal H^0\). Indeed the hypercohomology spectral sequence after high twisting gives the required sections and \(\operatorname{Ext}^{>0}(A,Q)=0\). Use the linear action generated by \(\operatorname{diag}(\omega I_3,\omega^{-1}I_3)\) and swap, \(\omega^3=1\), for the line bundles. In the triangle \(K\to A\to Q\to K[1]\), the amplitude shortens by one when \(b\ge1\), as can be checked on residue fields. Since \(H^{1,2,3}(\mathcal O_X)=0\), Serre duality and the two exact sequences give
\[
 \operatorname{Ext}^2(K,K)\simeq\operatorname{Ext}^3(Q,K)\simeq\operatorname{Ext}^2(Q,Q),\qquad \operatorname{Ext}^1(K,A)=0. \tag{9}
\]
Indeed \(\operatorname{Ext}^{2,3}(A,K)=0\) and \(\operatorname{Ext}^{2,3}(Q,A)=0\). The identifications are equivariant and intertwine evaluation of ordinary deformation classes by naturality of Atiyah evaluation on the connecting arrow. The middle character has changed only by sign and a hyperplane correction. Iterate. A lift of the resulting bundle recovers the original complex in reverse: the maps \(K\to A\) lift by the last vanishing in (9), and take cones. Algebraically the extension of a central morphism follows after shrinking from a perfect relative Hom complex: over the local ring cancel units, and the degree-one term is zero by the vanishing. Average the lifts. This also handles negative self-Ext without invoking a gluable-object assertion for the original complex.

For a bundle \(M\) so obtained, the invariant Serre pairing is nondegenerate, since \(G\) preserves the four-form (swap negates both the ambient determinant and \(F\)). The Gram form of \(\kappa\mapsto\kappa\lrcorner\operatorname{At}(M)\) is, up to a nonzero universal factor, \(B_{\operatorname{ch}_2(M)}\), by \(\operatorname{ch}_2=\operatorname{tr}(\operatorname{At}^2)/2\) in the corresponding normalization. See also [Bae–Kool–Park, §4.3](https://arxiv.org/html/2208.09474v2#S4.SS3). Choose a nondegenerate \(\rho\)-plane of evaluations.

For clarity, the residual-line step uses a **relative** calculation. Work on a polydisc and use a smooth equivariant trivialization (average a horizontal distribution). Suppose a bundle operator has been lifted modulo \((t)^j\) in the five holomorphic parameters. Extend it to an arbitrary invariant smooth trial relative connection with central Chern connection, using Taylor coefficients modulo all \(\bar t_i\). Write \(\eta(t)\) for the degree-\(j\) term of \(F_\nabla^{0,2}\). Bianchi makes it closed, and correcting the order-\(j\) operator changes it by a Dolbeault coboundary. Vanishing of its class suffices for an equivariant lift by averaging. Integrability of these truncated operators gives local holomorphic frames by the Dolbeault lemma successively on the nilpotent filtration; thus these are bundle lifts on the actual analytic thickenings.

Pair \(\operatorname{tr}(F_\nabla^2)\) with smooth families of closed \((3,1)\)-forms extending arbitrary central harmonic ones. The integrals vanish by Chern–Weil and the Hodge condition, even for this trial connection. The degree-\(j\) term uses exactly \(2\operatorname{tr}(\eta F_{\nabla,0}^{1,1})\), so the obstruction is orthogonal to the chosen evaluations. Separately, with the holomorphic volume form \(\Omega_t\),
\[
 0=\int_{X_t}\Omega_t\operatorname{tr}(F_\nabla^2)=\int_{X_t}\Omega_t\operatorname{tr}\big((F_\nabla^{0,2})^2\big).
\]
Its degree-\(2j\) term gives isotropy of the homogeneous polynomial \([\eta(t)]\). It is legitimate to take this order of the trial connection. In a nondegenerate complement of dimension at most one this forces the polynomial to vanish, proving the induction.

By projective GAGA these lifts are algebraic on Artin bases. For a fixed sufficiently positive twist of the central bundle, a fixed generating space of sections lifts compatibly, by \(H^1\)-vanishing, Nakayama and averaging. This gives a point of a finite-type relative Quot scheme over the completed local ring, on its fixed locus for the group acting on the source and the family. On this fixed locus the universal quotient inherits the linearization. Use [Stacks, Lemma 37.39.1](https://stacks.math.columbia.edu/tag/0CAU) with the chart itself as source and \(N=1\) to obtain an étale-local algebraic lift with the specified centre. Apply (9) and the relative adjoints from (4) as needed.

Even in the first row there is an object on the square: apply
\[
 R\pi_{Y*}L\sigma_Y^* R\sigma_{X*}L\pi_X^* Q.
\]
The single-deck-odd part of its degree-four character is \(3k\gamma_a\). Indeed on the free locus this follows from (3) by the degree-three trace. The exceptional contributions on \(Z\) from the two coordinate curves are supported on projective-plane bundles over those curves and invariant under the residual involution, by the projective bundle formula and the supports sequence. The last ambiguity on \(Y\) is a multiple of \([C\times C]\), also invariant. Thus projection in cohomology recovers a nonscalar actual algebraic cycle. Spreading from an étale neighbourhood to the component uses trace at the generic point and closure on the smooth family, as in §1. The marked cubic chart is algebraic by the same bounded-tensor theorem; the short path used in §3 keeps the moved target and centre in its same smooth branch. This would prove the desired correspondence, not just a formal class, **if** the numerical test were met.

## 5. An exact degree-six matrix test

The problem can be put in the following finite linear algebra form for each candidate. No loss in the obstruction bound is incurred by requiring the sextic object to be an arithmetically Cohen–Macaulay (ACM) bundle.

Indeed start with the bundle \(M\) from (9). Over \(R_X=\mathbf C[x,y]/(F)\) take a graded equivariant free resolution of \(\bigoplus_{m\ge m_0}H^0(M(m))\), with \(m_0\) large enough for higher cohomology to vanish. All generator degrees in a minimal resolution are at least \(m_0\). Sheafify. At each successive kernel \(M'\) one still has \(H^{1,2,3}(M'(m))=0\) for \(m\ge m_0\): surjectivity of sections in those degrees follows from the graded resolution, and the other two vanishings from the preceding kernel. This also proves that its sections in these degrees are the next graded syzygy. The argument (9) works with sums of different twists since every line bundle \(\mathcal O_X(t)\) has vanishing intermediate cohomology. After at most five syzygies one has a maximal Cohen–Macaulay module by the depth lemma (the affine cone has dimension five); its sheaf \(B\) is ACM. These operations preserve \(n\), the rank of the evaluation map, and the primitive middle character up to sign.

Write \(i:X\hookrightarrow\mathbf P^5\) and take a minimal graded presentation
\[
 0\to A_1\xrightarrow{\phi}A_0\to i_*B\to0
\]
by split bundles, as in [Beauville, Theorem A](https://arxiv.org/pdf/math/9910030#page=3). Equivariant minimal generators may be chosen by semisimplicity. Let \(\chi\) denote the character of the defining equation (sign on swap), \(L_F=\mathcal O_X(-6)\otimes\chi\) the conormal. Since \(F\) annihilates the cokernel, multiplication by \(F\) factors through \(\phi\), giving a matrix factorization \(\phi\psi=\psi\phi=F\) with the indicated twists. On \(X\) this gives
\[
 0\to B\otimes L_F\xrightarrow{\bar\psi} A_1|_X\xrightarrow{\phi} A_0|_X\to B\to0.
\]
Define
\[
 \mathcal D_G(B)=
 \frac{\operatorname{Hom}_X(B\otimes L_F,B)^G}
 {\{u\bar\psi:u\in\operatorname{Hom}_X(A_1|_X,B)^G\}
   + H^0(X,L_F^\vee)^G\,1_B} . \tag{10}
\]
Everything here is computed from homogeneous polynomial matrices and a finite group action. For example degree-six endomorphisms are maps from the generators to the corresponding graded pieces of the section module annihilating the relations. The denominator first allows changes of the presentation, then arbitrary **scalar** sextic perturbations.

Put \(b=\dim\mathcal D_G(B)\). There is an exact count
\[
 n=\rho+e+b,\qquad 0\le e\le\min(5,b), \tag{11}
\]
where \(e\) is the dimension of the first-order obstruction image of the five RM tangents. In particular **\(b=0\) suffices; \(b=1\) suffices when \(n\) is even**, or when one separately checks the five first-order lifts. The parity of \(n\) is the parity of the equivariant Euler characteristic, by Serre duality.

For the proof, omitting the scalar term in (10) gives exactly invariant \(\operatorname{Ext}^2(B,B)\) by the ACM vanishings and the displayed two-extension. Scalar perturbations map to the Atiyah obstruction evaluations of embedded deformations. One description is that this two-extension is the connecting class of \(Li^*i_*B\); it is the Atiyah class followed by the conormal boundary. To see it universally for any smooth hypersurface \(D\subset M\), restrict the ideal of the graph \(D\subset D\times M\) to \(D\times D\). The exact two-extension has middle terms the restricted ideal and \(\mathcal O_{D\times D}\), ends \(\Delta_*N^*_{D/M}\) and \(\mathcal O_\Delta\), by Tor. Projecting the ideal to its graph conormal \(\Delta_*\Omega_M|_D\) and the other middle term to \(\mathcal O_{2\Delta}\) identifies the extension with the spliced conormal and Atiyah sequences (the left arrow is the differential of the defining equation). Apply this kernel to \(B\); compare [Huybrechts–Thomas, §2, (2.3)–(2.9)](https://arxiv.org/pdf/0805.3527#page=5). Embedded directions span all invariant deformations by the normal sequence and averaging. The evaluation image has dimension \(\rho+e\), and its radical has dimension \(e\), since the Gram kernel is precisely the RM tangent space. A subspace in a nondegenerate space has radical of dimension at most its codimension, proving (11). When \(b=1\) the two possibilities for \(n\) have different parity, since all three \(\rho\)'s are odd. Notice the difference between a small quotient (10) and an assertion merely about first-order evaluation.

## 6. A surface version with only ambient normal cohomology

There is also an exact way to replace the bundle by a surface without increasing the invariant obstruction dimension. For each of the three groups take a sufficiently negative split equivariant bundle \(A\) of rank \(\operatorname{rk}B-1\) and a general equivariant map \(A\to B\). The summand twists and characters must be chosen carefully. Rank one is excluded by the primitive character. The following choices ensure that the maximal-minor surface \(W\) is lci, not necessarily smooth.

* On the free locus use ordinary matrix strata. On a coordinate fixed curve for \(A_3\), prescribe the character multiplicities of \(A\) to be those of \(B\) with one occurrence deleted. The two curves can be handled independently: a line character and its twist modulo three prescribe any pair of characters there, since \(\mathcal O(1)\) has different primitive weights.
* For \(\mathfrak S_3\) the coordinate curves are exchanged, so prescribe at only one. A reflection has two fixed planes \(x=y\), \(x=-y\) for the generator \(s\); their translates give six disjoint planes, disjoint also from the coordinate curves. Prescribe the same one-occurrence deletion rule separately at the two representative planes. A line \(\mathcal O(k)\) with trivial or sign character realizes any required triple of weights: the character fixes the sign on the plus plane, the parity of \(k\) fixes the relative sign on the minus plane, and \(k\bmod3\) fixes the weight on the first curve. Match the three lists in any order and take each \(k\) sufficiently negative in its residue class.
* Evaluations onto all allowed fibre matrices are surjective: high twists generate on each finite orbit uniformly (use bounded-length subschemes and Serre vanishing), then average. On a fixed stratum the matrix consists of square blocks and one block with one surplus row. A loss of two columns has codimension at least three on a reflection plane (one square block and one rectangular), at least two on a fixed curve, and six on the free part. A loss of one column has codimension at least one on the fixed strata and two on the free part. Dimension of the incidence loci now rules out a loss of two anywhere and any divisorial degeneracy. A nonempty locus is forced by the nonambient middle character. Locally one splits off the full-rank minor, leaving two entries with common zero set of codimension two, a regular sequence.

Thus there is an exact sequence \(0\to A\to B\to I_W\otimes L\to0\), \(L=\det B\otimes(\det A)^{-1}\). Both cross Ext groups vanish in degrees 1 through 3 by high twists and duality. The long exact sequences identify \(\operatorname{Ext}^2(B,B)\) with \(\operatorname{Ext}^2(I_W,I_W)\) through \(\operatorname{Ext}^2(B,I_W\otimes L)\), respecting evaluations (the line bundle extends). For the lci the latter self-Ext is \(H^1(N_{W/X})\), with its Serre pairing and ordinary obstruction map, since \(H^2(\mathcal O_X)=0\); see [Bae–Kool–Park, Proposition 4.24](https://arxiv.org/html/2208.09474v2#S4.Thmtheorem24). By taking all twists large negative, the sequence twisted by \(6H-L\) gives \(H^{0,1,2}(I_{W/X}(6))=0\) by duality and line-bundle vanishing. In particular the containing sextic is unique and \(H^1(\mathcal O_W(6))=0\). In the normal sequence
\[
 0\to N_{W/X}\to N_{W/\mathbf P^5}\to L_F^\vee|_W\to0
\]
the connecting image is exactly the ambient sextic obstruction image, since all sections of the last term come from sextics. Consequently
\[
 \boxed{\quad b=\dim H^1(N_{W/\mathbf P^5})^G.\quad} \tag{12}
\]
The same criterion applies directly to an independently supplied invariant lci surface of the required class with these vanishings. For \(G=1\) or \(A_3\), even degree of \(W\) guarantees even \(n\): the nontrivial order-three characters pair with each other; ordinary \(\operatorname{ext}^2(I_W,I_W)\equiv[W]^2\pmod2\) by Riemann–Roch and Serre duality, and \([W]^2\equiv\deg W\pmod2\) by the Wu formula, since \(c_1(X)=0, c_2(X)=15H^2\). The reduction to ambient normal cohomology is not a vanishing theorem for it.

## 7. Actual candidates and obstructions to making them small

**Induction does not suffice.** At the full-rank centres, any nonequivariant perfect \(P_0\) on \(Y\) with \(\operatorname{ch}_2=k\gamma_a\) up to the permitted elementary corrections satisfies
\[
 \dim\operatorname{Ext}^2(P_0,d_Y^*P_0)\ge100. \tag{13}
\]
This is an off-diagonal lower bound, not an estimate by dividing the ordinary self-Ext by two. Here is a kernel proof. On one double plane let \(Z'=S_o\times_{\mathbf P^2}S_o\), the union of diagonal and deck graph. There is an extension
\[
 0\to\mathcal O_{\Gamma_\tau}(-3)\to\mathcal O_{Z'}\to\mathcal O_\Delta\to0
\]
and its version with the two components interchanged. Twists here are pulled back from the common plane. Splicing with the appropriately twisted reverse extension gives the two-extension with middle map \(\mathcal O_{Z'}(-3)\xrightarrow{w_2-w_1}\mathcal O_{Z'}\), endpoints \(\mathcal O_\Delta(-6),\mathcal O_\Delta\). It is the conormal–Atiyah class for \(S_o\subset\operatorname{Tot}\mathcal O_{\mathbf P^2}(3)\) on the second factor: resolve its graph as the Cartier equation \(w_2=w_1\) on \(S_o\times_{\mathbf P^2}\operatorname{Tot}\mathcal O(3)\), then restrict the second factor to \(S_o\). This is a derived restriction by that two-term resolution since the containing fibre product is Tor-independent of the hypersurface (its equation is monic in the extra fibre coordinate). Apply the universal description in §5. Multiplying the two degree-one arrows by cubics \(i,k\) therefore gives as their composite the Kodaira–Spencer evaluation for the branch perturbation \(ik\), up to common sign.

Take external products of the two forward arrows on the two K3 factors and evaluate on \(P_0\). These yield a map \(R_3\otimes R_3\to\operatorname{Ext}^2(P_0,d_Y^*P_0)\). Pair with the evaluated reverse arrows by Serre trace. The splicing calculation and the traced square of the Atiyah class give precisely (6) for \(p=3\), up to a nonzero factor: the two Kodaira–Spencer inputs are on different factors, so point axes and \(h\otimes h\) contribute zero. This proves (13).

Induction from the trivial group to either K3 group has invariant self-Ext containing both (13) and \(\operatorname{Ext}^2(P_0,P_0)\) as direct summands, by the induction adjunction. The latter has dimension at least 35: (5) on all ordinary K3 directions gains two more directions on \(h\), since its rational eigenvalue there cannot be \(\pm\lambda\). Thus the sum is at least 135, exceeding both tests. This applies to the actual two-ball induction of §1; the negative fixed-curve determinant condition there holds because \(d_Y\) permutes pairs of terms with zero first character. It is a failure of the test, **not** a proof that no deformation of the induced object exists. Similarly, induction on \(X\) from an object satisfying (7) already contributes at least 421 invariant dimensions from the identity coset. High syzygies and the determinantal replacement preserve these failures.

**Equivalence cones and Kummer models.** At the chosen CM centre every integral Hodge isometry of the transcendental lattice is \(\pm1\): it preserves a positive Hodge metric, hence has finite order on the lattice, and §1 arranged \(\mu(K)=\{\pm1\}\). An untwisted Fourier–Mukai equivalence acts by such an isometry on \(T\), by the integral Mukai isometry theorem. Exterior-product kernels act by zero there. Additivity therefore rules out constructing the required character just by finite sums, shifts and cones of these kernels, even with compositions of equivalences. More generally if the isometries are integral Hodge isomorphisms from a fixed lattice onto the same image lattice, their ratios are integral isometries of the domain, so their span is just a line; a rational multiple of an isometry cannot equal \(a\) on \(T\), since \(a^2\notin\mathbf Q\). This observation does **not** exclude rational Buskin cycles with different denominators. Nor can the centre be an ordinary Kummer surface, or its \(T\) factor through the degree-two transcendental structure of one abelian surface: a projective abelian surface has \(b_2=6\) and a nonzero polarization, hence transcendental rank at most five. Simplicity excludes such a factorization even through a direct sum of these smaller transcendental structures.

**No quintic equation for a pure full-rank representative.** In the first row let a cycle representing \(k\Gamma_a+cH^2\), \(k\ne0\), be supported on a closed set \(W\subset X\). There is no nonzero homogeneous equation of degree at most five on \(W\). It suffices to consider a quintic \(g\). Every \(F+t\ell g\), for a linear form \(\ell\), keeps the cycle; hence the class of \(\ell g\) in the Jacobian ring is in the five-dimensional kernel. This kernel consists of paired pure deformations, neither pure projection having a kernel. For \(\ell=x_i\) the pure \(y\)-component vanishes and conversely, so every variable annihilates \(g\) in the Jacobian ring. Its socle is only in degree 24; hence \(g=D_v F\) for a constant vector \(v\). Undo the projective change \(z\mapsto z+t\ell(z)v\) in \(F+t\ell D_vF\). The first variation is now zero and the coefficient of \(t^2\) is \(-\ell^2 D_v^2F/2\). This coefficient must again be in the tangent kernel, since the Hodge equations vanish and the first variation is zero. Polarization and the pure-projection argument show that every quadratic annihilates \(D_v^2F\) in the Jacobian ring. The socle condition twice gives zero, and degree four is below the Jacobian ideal. A nonzero \(v\) with \(D_v^2F=0\) would make the sextic linear in one variable and singular at its coordinate point. This proves the exclusion.

In particular no rank-two ACM bundle \(B\) can have (7) in the full-rank case. Choose a minimal homogeneous generator of its section module. Its section of a twist cannot have a divisorial zero: \(\operatorname{Pic}X=\mathbf Z H\), and division by that divisor would make the generator nonminimal. Its zero locus is nonempty since its second Chern class has nonzero primitive part, hence it is a regular codimension-two zero locus carrying that part up to sign. It vanishes wherever required by the corresponding column of \(\psi\) in §5: the column entries restrict to zero on the zero locus by the injection \(\bar\psi\). In the diagonal entry of \(\phi\psi=F I\) some nonzero term of that column has degree at most five, since every nonzero entry of the minimal \(\phi\) has positive degree. This contradicts the preceding exclusion. The argument uses the pure full-rank class, not an arbitrary added fixed-sector class.

## Conclusion

There is an actual algebraic CM-square deformation in two dimensions, and a five-dimensional test in which the new 45- or 100-dimensional block is completely accounted for. The remaining issue is to obtain a **non-induced** small-defect representative, for example one with (10) zero or with (12) of dimension one and the stated parity. No such example is proved here. Neither maximal Hodge rank nor the presence of many moving two-balls supplies it.

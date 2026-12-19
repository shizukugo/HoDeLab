# Referee report: §§1–3 and 7

**Verdict: the arguments in these sections are correct.** In particular, the proposed seven-term normal form is forced by the prescribed integral period family, independently of the coefficient recognition in §§4–5. The obstruction to a linear pencil also survives arbitrary nonconstant rational base change. In fact, the latter obstruction can be proved directly from §§1–3, without knowing the numerical constants subsequently determined by the period calculation.

I give the verification below, including independent arithmetic certificates, some details that would improve the exposition, and one minor correction in the adjoining conic calculation.

### 1. The integral endpoint arrangements

I used the unscaled trace lattice of `research/proofs/ix-quartic-return.md`, not the degree-two lattice or a rationally equivalent replacement. Put
\[
a^3=1+2a-a^2,\qquad \pi=2-a,\qquad
H(d)_{ij}=\operatorname{Tr}(da^{i+j}/\pi^2),\quad 0\leq i,j\leq2.
\]
Useful exact identities are
\[
\pi^{-2}=(3+5a+2a^2)/7,\qquad
\bigl(\operatorname{Tr}(a^k/\pi^2)\bigr)_{k=0}^6
=(2,2,3,3,5,4,9).
\]
In particular
\[
H(1)=
\begin{pmatrix}2&2&3\\2&3&3\\3&3&5\end{pmatrix},
\qquad
H(a^2)=
\begin{pmatrix}3&3&5\\3&5&4\\5&4&9\end{pmatrix}.
\]

The cyclic \(A\)- and \(B\)-bases do give the same integral \(O\)-module before the indicated enlargement: \(B=AC\), and the change is triangular with diagonal entries units. The determinant and the leading unimodular six-space give a one-dimensional radical modulo 2. Its eigenvalue is one, by the determinant on the full space and the symplectic quotient, so cyclicity gives exactly the polynomial radical lines used in §1. This argument works also for \(B\), whose characteristic polynomial has a multiple root modulo 2: a cyclic operator still has a one-dimensional eigenspace at that eigenvalue.

The classification of the degree-four arrangements agrees with [Laza–O’Grady, Propositions 1.3.3, 1.3.5, Corollary 1.3.6 and Proposition 2.2.1](https://arxiv.org/pdf/1607.01324). The reduction to norm-one lines in \(P\) is valid. In fact a primitive norm-four vector of divisibility at least two has its half in the unique nontrivial order-two coset of \(L^\vee/L\), hence in \(P\); conversely doubling a norm-one vector gives such a primitive norm-four vector. Divisibility four means that its half is characteristic in \(P\). Distinct norm-one lines in the definite algebraic part are orthogonal by integrality and strict Cauchy–Schwarz. A characteristic vector cannot be perpendicular to another norm-one vector. This proves the asserted exclusion of the unigonal arrangement whenever there are at least two norm-one lines.

#### Zero

The limiting primitive order-21 eigenline and its conjugates span the irreducible rational \(\Phi_{21}\) summand. The primitive algebraic space is consequently \(\ker(A^3-1)\). Write
\[
v_i=A^ip(A)e_0/\pi,\qquad w=(v_0+v_1+v_2)/2.
\]
Monic polynomial division and the radical enlargement give \(\sum Ov_i+Ow\), with basis \(v_0,v_1,w\).

I obtain the diagonal and off-diagonal pairing coefficients of the \(v_i\), before division by \(\pi^2\), as
\[
d_0=8-2a-2a^2,\qquad o_0=-4+a+3a^2.
\]
One independent check uses the spectral projector formula
\[
G(e_0,P_\lambda e_0)=\frac{g(\lambda)}{\lambda f'(\lambda)}
\]
for a simple root of \(f\), obtained by taking the residue of the determinant-lemma rational function. At \(1\) it gives \(d_0+2o_0=4a^2\); at a primitive cube root it gives
\[
d_0-o_0=(c-b)(a-1)(b-1)=12-3a-5a^2.
\]
These two identities determine the displayed coefficients and reproduce the nine-dimensional Gram matrix in the manuscript.

Here is a short non-enumerative verification of its entire small-vector calculation. Put
\[
D=H(d_0-o_0)=
\begin{pmatrix}3&0&2\\0&2&1\\2&1&3\end{pmatrix},
\qquad Q=H(a^2).
\]
For \(\xi=\sum a_i v_i+zw\),
\[
3[\xi,\xi]
=\sum_{i<j}D(a_i-a_j)+Q(2\sum a_i+3z).
\]
The form \(Q\) is Euclidean in the integral basis
\[
(4-a-2a^2,\ 3-a-a^2,\ 2-a^2).
\]
The minimum of \(D\) is two, attained only on the signs of \(a,1-a^2,1+a-a^2\), as follows from
\[
D(X,Y,Z)=3(X+2Z/3)^2+2(Y+Z/2)^2+7Z^2/6.
\]

If all three \(a_i\) agree, the right hand side is divisible by nine. If all are distinct, a norm at most two requires all three differences to be minimal and \(\sum a_i\in3O\). The difference of two consecutive differences then belongs to \(3O\) and has \(D\)-norm at most eight, so is zero. This contradicts minimality of the third difference. If exactly two agree, absorb their common value in \(z\), leaving \(dv_i+zw\). The equation becomes
\[
3[\xi,\xi]=2D(d)+Q(2d+3z).
\]
A norm-one vector is impossible, and the norm-two case forces \(D(d)=2\), \(Q(2d+3z)=2\). The alternative \(D(d)=3\) would require \(d\in3O\). In the Euclidean basis the prescribed residue modulo three of a norm-two vector determines it uniquely. For \(i=0\) the two generators are
\[
a v_0+(2-a-a^2)w,\qquad
(1-a^2)v_0+(a^2-1)w.
\]
Their sum is the third line. These are exactly the three representatives displayed in §1. Their pairings give an \(A_2\) and the two translates are orthogonal. Thus the full system is \(A_2^3\), and \(A\) cycles its three components.

#### One

Using \(H(1)\), the three columns belonging to
\[
1-a^2,\qquad 1-a,\qquad 2-a^2
\]
have Gram matrix \(I_3\). The form on \(\pi^{-1}Oe_0\) has the additional factor two, so these are three orthogonal roots. They span the negative eigenspace of \(C\); their product of reflections is precisely \(C\).

For the deduction of the equation only this lower bound is needed. Exactness at one can be concluded later by the Heegner-degree exhaustion, without assuming it in advance.

#### Infinity

If \(k_4=(B+1)R(a)(B)R(b)(B)\), the two indicated vectors equal
\[
\frac{(1+B)k_4e_0}{2\pi},\qquad
\frac{(1-B)k_4e_0}{2\pi}.
\]
Their integrality is the radical test, since the two numerators agree modulo two with \(g/(B+1)\). The restriction is the \(\Phi_4\) part. The projector formula with \(f,g\) interchanged gives
\[
G(k_4e_0,k_4e_0)=-k_4(-i)f(i)=2a^2.
\]
As \(B^2=-1\) there, the two displayed lines are orthogonal and each has form \(H(a^2)\) after trace. This establishes the integral \(I_6\) and the thirty \(D_6\) root lines in its even kernel.

There is also a direct check that \(D_6\) is the *entire* system, not requiring §5.1. The limiting period comes from \(R(b)\) over \(E\), so the primitive algebraic vectors are the multiples of \(R(b)\). The moving algebraic lattice of \(B^{-4}\) is
\[
K=\pi^{-1}(B+1)R(0)(B)R(b)(B)\,O[B]_{<2}e_0.
\]
No half-line is added, since the radical generator modulo two is not divisible by the displayed polynomial. Its diagonal and off-diagonal block coefficients are
\[
d=-16-24a+30a^2,\qquad o=-15-22a+27a^2.
\]
For example, evaluating at a root of \(R(a)\) gives
\(d=2a(a-b)(a^2-a-1)(1-a)\), \(o=-ad/2\).
The determinant is
\[
\det K=N(d-o)N(d+o)=7\cdot49=343.
\]
Here \(\det H(1)=1\), and the two norm computations follow from the multiplication matrix of \(u+va+wa^2\) in the power basis.

The \(I_6\) summand splits integrally because it is unimodular. In its algebraic orthogonal complement the \(B^{-4}\)-fixed part is generated over \(O\) by \(g(B)/(2\pi(B+1))\). Its trace coefficient is \(72-16a-31a^2\), whose power-basis Gram matrix is
\[
\begin{pmatrix}19&3&13\\3&13&12\\13&12&17\end{pmatrix}.
\]
The unimodular basis \((-1,-2,2),(-1,-1,1),(-2,-2,3)\) changes this to
\[
\begin{pmatrix}3&1&-1\\1&5&2\\-1&2&5\end{pmatrix}.
\]
There is no norm one or two, by the lower bound \(x^2+2y^2+2z^2\) and checking the axes.

A nonfixed short vector in the complement generates an order-seven orbit lattice \(J\) of rank six or seven. A norm-one orbit is orthonormal; a norm-two orbit generates an ADE root lattice. In either case \(v_7(\det J)\leq1\). Rank six contradicts containment in \(K\). In rank seven the orbit is an integral basis of \(J\); its sum has square divisible by seven, and its span together with the sum-zero lattice \(J_0\) has index seven. Consequently
\[
v_7(\det J_0)\leq2,
\]
again contradicting \(J_0\subset K\). This verifies independently that the claimed \(D_6\) is exact.

### 2. Heegner degrees and contact orders

The relation in [Laza–O’Grady, (4.1.7)](https://arxiv.org/pdf/1607.01324#page=44) is indeed
\[
108\lambda=H_n+14H_h+78H_u
\]
for the coarse divisors. The factor of two in the manuscript is required: their generic local quotient is a reflection quotient. Pullback to the smooth marked domain gives twice the sum of the distinct local hyperplanes. Equality in codimension one determines the divisor also at multiple intersections, so the argument does not require normal crossings on the coarse quotient.

The initial costs are exactly
\[
\frac{18}{21}+3+\frac{60+168}{28}=12,
\]
out of \(108/6=18\). In particular the six remaining units cannot pay for a further hyperelliptic or unigonal point at any ordinary point or at one.

The stated argument at infinity also works without the stronger lattice computation above. Any additional norm-one line would lie perpendicular to \(I_6\), where \(B^7=-1\). A seven-element projective orbit costs at least seven. An invariant line has eigenvalue \(-1\) and has marked contact order \(8\bmod28\). On the \(\Phi_4\) part the only possible orders are \(1,15\bmod28\). These follow from the marked-period equivariance with character 22 modulo 28. Each extra marked order on a hyperelliptic branch costs one unit, so all six contacts are simple and there are no others.

In particular §1 does **not** use the later exact locations of the ordinary nodal fibres. The inequality suffices to establish the complete hyperelliptic arrangement already here.

### 3. ADE charts, central projective actions and the section ring

I checked the precise stack statement in [Alexeev–Engel, Definition 5.3, Proposition 5.4 and Theorem 5.5](https://arxiv.org/html/2505.22557v4#S5). It gives the separated local chart
\[
[U_x/W_x:\Gamma_x/W_x]
\]
for polarized ADE K3s. Projecting the marked period into \(U_x/W_x\) removes the Weyl kernel of the local inertia, as required.

The moving-rank argument is valid: on the root span move each fixed vector into the closed chamber; its representative is fixed by the chamber-preserving lift. A finite union of translates of a smaller-dimensional fixed space cannot contain a larger linear space. Off the root span the two actions agree. The holomorphic Lefschetz number of a nonidentity symplectic automorphism is two, with each isolated fixed point contributing at least \(1/4\); topological Lefschetz then gives moving rank at least eight. Thus \(C\) and \(M^{14}\) are Weyl. The two-form characters force the residual orders \(21,1,14\).

At zero the three \(A_2\) points are cycled by the actual automorphism: Weyl corrections do not permute the three components of the root system. Its order-seven subgroup fixes them individually. The common eigenspace containing their orbit must have dimension two: dimension three would force a homogeneous quartic semi-invariant to have just one possible exponent in its remaining coordinate, making the surface a cone, reducible or nonreduced. Dimension four contradicts the faithful projective action of the embedded quartic.

With binary weights \(0,7\), the three points force the line into the surface and the unique nonzero first-order normal cubic to be \(a_1X^3+a_2Y^3\). If its normal coordinate \(Z\) has weight \(p\), the residue gives \(7+p+a_W-p=1\bmod21\), so \(a_W=15\).

The Hessian argument is sound. The nonzero cubic has simple roots, so its derivative pairs the line parameter with \(Z\). The coefficient of \(W^2\) must vanish at all three points for the Hessian to have rank two; being a binary quadratic, it vanishes identically. On the Hessian null direction the cubic therefore comes from \(W^3\ell(X,Y)\), which must be nonzero. Consequently \(p=3\) or \(10\). Direct weight enumeration gives exactly the two supports claimed, with the weight-ten alternative singular also at the \(Z\)-vertex. The weight-three alternative requires \(Z^3W\) by the same vertex test.

At infinity the degree-four classification and the ring description are supported by [Laza–O’Grady, Theorem 2.1.1, Remark 2.1.3 and Proposition 2.2.1](https://arxiv.org/pdf/1607.01324#page=26). The ruling-difference argument excludes a smooth quadric. If the branch misses the cone vertex, the two isolated \(A_1\) curves above the exceptional section give the forbidden norm-one half-sum perpendicular to the \(D_6\) subsystem. At a branch vertex vanishing of the entire linear part of \(G\) would give embedding dimension four for a surface ADE singularity, which is impossible.

For completeness, the cone causes no hidden issue concerning flatness of the double cover. If \(\rho:S\to Q\) is the finite double cover from the ample ADE model, trace splits
\(\rho_*\mathcal O_S=\mathcal O_Q\oplus N\). Finite duality identifies the invariant summand of \(\rho_*\omega_S\) with \(\omega_Q\). The involution is anti-invariant on the K3 form, since \(H^0(Q,\omega_Q)=0\); hence \(N=\omega_Q=\mathcal O_Q(-2)\). This yields exactly the degree-two extra generator and degree-four square relation even at the vertex.

The local presentation (4) follows by lifting the generators and relations over the disc. A precise way to finish the Nakayama argument is to take the surjection from the lifted complete-intersection algebra onto the section algebra degree by degree. It is an isomorphism modulo the parameter; the target is flat in every degree by base change, so the kernel is zero modulo the parameter and hence zero. This avoids assuming freeness of the proposed source presentation in advance. Averaging and completing the square preserve the characters.

The determinant of multiplication in degree two is the quadratically lifted coefficient \(d\), up to a unit. Its divisor on the smooth marked period domain is the *reduced* hyperelliptic arrangement off the unigonal locus. At a generic smooth double cover the deformation \(Q-\eta U,\ U^2-G\) has simple determinant zero, and local Torelli gives the multiplicity-one test. Pullback through simultaneous crepant resolution preserves the section algebra. Thus the determinant order is six on the order-28 chart and three on the effective order-14 chart.

Finally the character equations
\[
b'-j=11,\qquad 2b'=3+j\pmod{14}
\]
give \(b'=6,j=9\). The required nonzero linear term of \(G\) has weight \(2j=4\); the paired weights are therefore 4 and 8, with vertex weight zero. In particular the saturated quartic relation has weight 10 and is a square modulo \(v^6\), as claimed.

### 4. Global bundle and normal-form calculation

The lifting and gluing of the line bundle are legitimate. Brauer vanishing on the ordinary curve is [Stacks, Theorem 59.68.5](https://stacks.math.columbia.edu/tag/03RM). The difference between the two polarizing lifts on an annulus is pulled back from the base, by fibrewise triviality and base change. Such a line is analytically trivial. The cyclic linearization on a disc can be normalized by taking a root of its invariant scalar unit. The two endpoint root divisors allow independent character shifts.

The analytic-to-algebraic passage does not require meromorphic extension of arbitrary punctured-disc frames. GAGA applies to the coherent graded pieces and their generating multiplication maps on the compact cover. The polarized Isom argument is also correct, interpreting polarized isomorphisms as preserving the polarization **class**, not a specified scalar trivialization of the line. The Hilbert polynomial of the graph is fixed and the relative tangent space vanishes, so after shrinking this is a finite étale scheme; an analytic section selects a degree-one component.

The maximal-degree block of the Grothendieck splitting is intrinsic. Averaging its splitting retraction and diagonalizing its multiplicity representation proves the required equivariant splitting. If \(r^{42}=x\), the local parameters are \(u=r^2,\ v=r^{-3}\). Thus the character of the section frames at zero is \(2a_i\) and that at infinity, for the same deck generator, is \(-3b_i\). With transition \(r^{-l_i}\), this gives exactly
\[
l_i\equiv-2a_i-3b_i\pmod{42}.
\]

For the residue correction, eliminating \(U\) gives, up to sign and a unit,
\[
\operatorname{Res}_{Q-dU,U^2-G}
=d\operatorname{Res}_{Q^2-d^2G}.
\]
The saturated relation remains primitive at the central fibre since its reduction is \(Q^2\ne0\). Therefore the Hodge bundle is \(\det V\otimes R^{-1}\) with the correction *subtracted* at infinity. Upstairs its degree is seven and the correction is nine, giving \(\sum l_i-\deg R=16\). The order-42 cover need not kill the entire marked inertia: it kills the effective inertia, and the Hodge comparison can be pulled further to the marked chart. This distinction is correctly handled in the manuscript.

#### Independent enumeration of the scrolls

Write \(y=l_Y-l_X,\ z=l_Z-l_X,\ w=l_W-l_X\). The four central monomial degrees in the manuscript’s order are
\[
16-y+2z,\quad16+2y-w,\quad16-y-z+2w,\quad16-y-w.
\]
Their weighted sum with weights \(3,7,6,5\) is \(336\). Conversely
\[
y=(D_2-D_4)/3,\qquad
z=(D_1-16+y)/2,\qquad
w=16-(D_2+2D_4)/3.
\]
This gives the sharper bounds
\[
-112/5\le y\le16,\quad -96/5\le z\le48,\quad
-144/5\le w\le16.
\]
In particular the stated finite search bound is safe.

Here is a small hand enumeration eliminating reliance on a search implementation. Set \(b_i=2s_i\), so the \(s_i\) permute \(0,2,3,4\), and write
\[
y=-14+6Y,\qquad z=-6+6Z,\qquad w=-30+6W.
\]
The residues \(Y,Z,W\bmod7\) are the differences \(s_X-s_i\); the four central inequalities become
\[
W\le 3+2Y,\quad W\le10-Y,\quad
\left\lceil(Y-3)/2\right\rceil\le Z\le2W-4-Y.
\]
The ranges are \(-1\le Y\le5,\ -2\le Z\le9,\ 1\le W\le7\), and none of \(Y,Z,W\) is zero modulo seven. The possible triples of nonzero residues, as unordered sets, are
\[
\begin{array}{c|c}
s_X&\text{residues}\\\hline
0&3,4,5\\
2&2,5,6\\
3&1,3,6\\
4&1,2,4 .
\end{array}
\]
Substitution in the four inequalities leaves
\[
(s_X,Y,Z,W)=
(2,2,5,6),(3,1,-1,3),(3,3,1,6),
(4,1,2,4),(4,2,1,4).
\]
The fourth tuple has \(b=(8,6,4,0)\), and the required \(Y^4\) term of the cone square has degree \(-8\), so it is impossible. The remaining four are exactly the four rows in §3.

For the first remaining row all \(X^{4-j}Y^j\) degrees are \(-12-2j\), giving the forbidden fixed line. In the second row the degree of \(Z^3W\) is zero, incompatible with the central cone square at infinity. For the last row \(D_{XW^3}=6\), so a nonzero \(XW^3\) occurs at order two at infinity. The limiting cone is \(Z^2+\beta XY\), and parity eliminates the order-one term. The order-two coefficient of a square must therefore be divisible by that cone, impossible here.

The retained row gives
\[
l=(-18,-14,-18,-12),\qquad
\deg R=-78,\qquad
D_I=6+4I_Y+6I_W.
\]
Since \(D_I\le30<42\), no coefficient has a free polynomial factor. With
\[
u_I=[3-7I_Y-3I_Z+6I_W]_{21}
\]
one need only test \(2u_I\le D_I\) and then take \(v_I=(D_I-2u_I)/3\). This reproduces every entry and every order in the manuscript’s table.

The leading cone is \(q=X^2+ZW\). Its square root through order four has the allowed terms \(v^2XZ\) and \(v^4(YW,Z^2)\). The missing \(X^2Z^2\) fixes the \(Z^2\) coefficient to \(-a_0^2/2\). The resulting square expansion is
\[
q^2+2a_0v^2XZq+
v^4(2dYWq-a_0^2Z^3W)\pmod {v^6}.
\]
The coefficient \(a_0\) is nonzero by the zero-chart support. The stated inverse scaling of \(Z,W\), followed by the descent substitution, leaves just the claimed normal form
\[
F_t=q^2+2(XZ+dYW)q-Z^3W+gY^2W^2
+tY^3Z+t^{-1}(XW^3+eW^4).
\]
Both independent coefficients being normalized are nonzero by (3), so their normalizations by a constant base rescaling and a constant rescaling of \(Y\) are legitimate.

### 5. A useful strengthening: \(e\ne0\) already follows from §3

This is not needed to validate the existing proof, but it removes the only numerical dependence of the pencil obstruction on the subsequent coefficient recognition.

For the general normal form just obtained, its regular quartic on the infinity chart is
\[
\mathcal G_v=q^2+2v^2XZq+v^4(2dYWq-Z^3W)
+v^6(eW^4+Y^3Z)+v^8(gY^2W^2+XW^3).
\]
Put
\[
Q'=q+v^2XZ+v^4(dYW-Z^2/2).
\]
In the cone coordinate ring the central branch polynomial, up to a nonzero constant, is
\[
v^{-6}\bigl((Q')^2-\mathcal G_v\bigr)\bmod(v,q)
=2dXYZW-XZ^3-eW^4-Y^3Z.
\]
Indeed the actual lifted quadratic relation, after absorbing the unit multiplying the saturated quartic by its square root, agrees with \(Q'\) modulo \(v^6\). Its unknown order-six correction changes this calculation only by a multiple of \(q\).

On \(W=1,\ Z=-X^2\) this branch equation is
\[
X^2(X^5-2dXY+Y^3)-e.
\]
If \(e=0\), the branch has a double component on the smooth part of the cone. Its double cover is nonnormal along the generic point of that component, contradicting the ADE central model. Hence **\(e\ne0\)**.

Every use of the coefficients in §7 needs only this fact, the nonvanishing of the normalized \(Y^3Z\) and \(XW^3\) terms, and the structural support already forced in §3. The numerical values of \(d,g,e,t_*\) are unnecessary for the obstruction.

### 6. The pencil obstruction

#### Upper Hodge degree

For a genuine pencil with integral generic fibre, the incidence is integral: its two generators are independent and have no common component. It is a Gorenstein hypersurface, with relative dualizing line the pullback of \(\mathcal O(1)\). The trace from a projective resolution is injective on the dualizing sheaf by generic isomorphism and torsion-freeness. The argument using [Stacks, Example 48.20.11](https://stacks.math.columbia.edu/tag/0B6X) is valid without normality: both dualizing complexes are sheaves shifted by the same dimension. Pushing to the base gives an injection into \(\mathcal O(1)\), since the direct image of the incidence structure sheaf is \(\mathcal O\).

The applicable upper extension statement and residue interval are precisely [Fujino–Fujisawa, §2.14 and Theorem 2.15](https://arxiv.org/pdf/2304.00672). Thus
\[
d_{\rm upper}=N/6+\sum\{e_p\alpha_p\}\le1.
\]
First \(N\le6\); then the zero contribution is \(N/21\), giving \(N\le4\). For these degrees \(\{11e/14\}=1-3e/14\), so
\[
d_{\rm upper}
=N/6+N/21+\#\{\text{poles}\}-3N/14
=\#\{\text{poles}\}.
\]
It follows that there is one pole, the degree is exactly one, and the injection is an isomorphism of lines.

At every finite point the pulled-back residue of the normal form is an upper generator. At zero the chart formula is \(u^{-1}\omega_{\mathcal F_u}\), and the new character is \(e/21<1\). Elsewhere the ADE residue is regular and generating after marked crepant resolution. Equality with the incidence upper line therefore makes the relative scalar between the two residue frames a unit on the affine line, hence a constant. Pullback of the homogeneous numerator by \(M\) multiplies it by \(\det M\), proving the normalization \(F_t(M\mathbf X)/\det M\), with the sign and determinant in the stated positions.

For an entirely unrestricted interpretation of “birational K3 identification,” there is a useful extra sentence available. Even if a candidate quartic generic model were initially singular, resolve its birational map from the smooth Picard-one K3 by point blowups and let \(H\) be the transformed hyperplane class. A general member is smooth and birational to a plane quartic, so has genus at most three. Adjunction gives \(2g-2=4+K\cdot H\). The canonical divisor on the blowup is effective exceptional and \(H\) is nef, so equality forces every exceptional component to have zero intersection with \(H\). The map descends to the original K3, with its unique ample degree-four polarization. Its complete linear system is an embedding. Thus a singular birational quartic cannot evade the matrix argument.

#### Equivariant Smith reduction

The proposed reduction is valid, including the repeated character case. Let \(R=\mathbf C[[w]]\) and \(\Lambda=BR^4\). Filter \(\Lambda/w\Lambda\) by the images of \(\Lambda\cap w^kR^4\). Choose an adapted basis and average the lifts under the indicated cyclic action. The reduction action is trivial because the original columns are invariant. The averaged lifts hence still give the chosen basis and constitute a column transformation over \(\mathbf C[[w^m]]\).

If a relation between their normalized leading vectors existed, choose the largest order \(n\) occurring and multiply each lift of order \(n_i\) in the relation by \(w^{n-n_i}\). The resulting vector has ambient order greater than \(n\), but its reduction is a nonzero combination of the level-\(n\) basis vectors. This contradicts adaptedness. Thus \(U\) is invertible, and the row-character congruences imply the asserted multiset of \(n_i\) and the entrywise congruences for \(U\).

#### Above zero

The substitution gives exactly
\[
w^e\mathcal F_{w^e}(B\mathbf X)/\det B.
\]
When \(e=1,2,4\), the residue classes are distinct. Each of the four central monomials survives the diagonal leading matrix, so
\[
I\cdot n-\sum n_i+e=21k_I,\qquad k_I\ge0.
\]
Using the weighted relation on the four exponents gives
\[
e=3k_1+7k_2+6k_3+5k_4.
\]
None of \(1,2,4\) has this form. Hence every zero has index three, forcing \(N=3\), with a single zero and a single pole. A coordinate change gives \(t=z^3\).

For the regular balanced model
\[
F'_z=F_{z^3}(X,z^{-1}Y,Z,zW)
\]
the zero-chart orders are \((0,0,9,3)\). After the normalization in the manuscript the inequalities on the remaining orders are exactly
\[
2A-D+1\ge0,\qquad B'\le1-(1-p)D,\qquad
A\le2B'+1-(1-j)D.
\]
The binary cubic is squarefree and coprime to the binary linear form, so \(p+j\le1\). If \(D\ge7\), the inequalities give
\[
(D-1)/2\le A\le3-(3-2p-j)D\le3-D,
\]
a contradiction. For \(D=0\), the residue congruences give \(A=3,B'=1\). The spread nine is strictly smaller than 21, so conjugating \(U\) by the original diagonal gives an invertible coarse integral matrix, not merely a lattice with the same numerical elementary divisors. This proves uniqueness up to homothety.

At all other finite points the actual quartic has ADE singularities at worst and is GIT stable, as stated explicitly in [Laza–O’Grady, immediately before (2.1.4)](https://arxiv.org/pdf/1607.01324#page=27). A nonconstant vector of determinant-normalized Smith weights would have every surviving central monomial of nonnegative weight, contradicting Hilbert–Mumford stability. Therefore the global rational matrix, after denominators and common polynomial factors are removed, is polynomial with nonzero constant determinant.

#### Infinity

With \(z=\eta^{-14}\) and \(v=\eta^3\), the manuscript’s diagonal \((18,14,12,10)\), total determinant order 54, and required lower bound 58 are all correct. The residues modulo 14 are distinct. The central coefficients \(X^4,Z^2W^2\) give
\[
n_X\ge18,\qquad n_Z+n_W\ge29,\qquad n_Y\le0.
\]

The remaining possible cancellations can be ruled out explicitly:

* In the \(Y\)-column the initial lower bounds on \(X,Z,W\) are \(4,12,10\). If the \(X\)-order is four, \(q^2\) has order exactly 16 in the pure \(Y^4\) coefficient; every other term has order at least 30. Thus the \(X\)-order is at least 18.
* Now \(q\) on that column has order at least 22, and its mixed evaluation with the \(Z\)-column has order at least 10. Consequently \(q^2\) contributes in order at least 32 to \(Y^3Z\). The other terms of \(v\)-degree below six contribute in order at least 32 as well. The \(v^6Y^3Z\) term contributes in exact order 18, with nonzero leading coefficient. Hence \(n_Z+3n_Y\ge40\), and therefore \(n_W\le-4+2n_Y\le-4\).
* In the \(W\)-column the lower bounds on \(X,Y,Z\) are \(8,4,2\). If \(Z\) has order two, the pure \(W^4\) coefficient has exact order four from \(q^2\). Otherwise \(Z\) has order at least 16 and the coefficient has exact order 18 from \(ev^6W^4\), using \(e\ne0\). In both cases this is strictly below \(58-4n_W\).

This excludes the last remaining degree-three base change. No smoothness assumption on the proposed incidence total space occurred in the argument.

### 7. Dependency audit and an additional endpoint check

The logical order is sound:

1. The signed integral VHS, its Hodge degree and the marked period construction are inputs.
2. The endpoint lower bounds and the coarse Heegner relation determine the complete hyperelliptic arrangement.
3. The ADE models and local section algebras give the endpoint actions and order-three determinant.
4. The global equivariant splitting forces the normal form (6).
5. Only then are scalar periods needed to identify the numerical constants of (1).

In particular the ADE property of the ordinary fibres used by the pencil proof is known before the later enumeration of their singular points. With the \(e\ne0\) argument above the pencil proof does not depend on that enumeration or on numerical coefficient recognition at all.

As an independent check of the **later** exhaustion of the roots at one, conditional on the numerical equation (1), there is a convenient alternative to the large point-coordinate substitutions of §5.1. In the conic coordinates of §6 the exact identity is
\[
T^2F_t=H^2+\frac T8J^2-2D(T,V)
\]
in the chart \(Z=1\). The three pairwise intersections of the discriminant lines, with \(H=J=0\), give singular points of the total space. If \(\theta\) is the cubic root indexing the *omitted* line, solving for the other two gives
\[
V=\frac{7\theta}{4(2+3\theta)},\qquad
T=\frac{-357+88\theta+160\theta^2}{104},
\]
and the inverse conic substitution gives
\[
u=\frac{-6-16\theta+4\theta^2}{13},\qquad
r=\frac{160-544\theta-2048\theta^2}{169}.
\]
All denominators needed by the inverse chart are nonzero. The three values \(t=Tr^3\) are distinct and different from the rational \(t_*\): reducing coefficients modulo five in the integral power basis gives
\[
t\equiv \theta+3\theta^2\pmod5,
\]
so \(t\) is nonrational and generates the cubic field. The three ordinary singular fibres therefore account for all six remaining Heegner units. Equality forces exactly the three orthogonal roots at one, and all the contact orders used in the later nodal count.

**Minor correction outside the assigned sections:** the opening substitution in §6 says “the equation multiplied by \(T\).” Direct substitution in (1) requires multiplication by \(T^2\) to obtain the displayed polynomial. The displayed polynomial, the subsequent square completion and its use above are correct; this is a missing exponent in the prose.

No existing files were changed.

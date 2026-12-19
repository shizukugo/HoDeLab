# IX.146e · Seven widths and a cross-ratio obstruction for maximal-order isogenies

**Verdict on IX.146 and the lattice review.** I get the stronger seven unimodular monodromy forms, the simultaneous congruence closures, and the full-base uniqueness assertions of the review. There is a numerical correction in its odd independence proof: the transvection centralizer **before** projectivizing has order $2q^4(q^2-1)$, not $2q^3(q^2-1)$. This improves the inequality used there. None of this follows from Zariski density alone. I use the original signed realization and small full-span smoothing of IX.144 and the additive convolution of IX.146; this is not another proof of the existence of that smoothing. The arithmetic and geometric conclusions here do not transfer through an arbitrary rational change of the K3 lattice.

**Additional result.** Let $(A,\Theta)$ be the geometric generic ppav of IX.146 with its principal lattice $J$. The following uses *both* marked cusps. If a smooth genus-six curve over the geometric generic field has Jacobian $B$ isogenous to $A$, and $\operatorname{End}(B)$ is the maximal order $O$ of $E$, then
\[
                         (B,\Theta_B)\simeq(A,\Theta).
\]
The isogeny and the curve need not descend to the given base, and no compatibility with a preselected $O$-action on $B$ is assumed. The same conclusion holds for any isogeny $A\to B$ of degree less than $64$, without an order hypothesis. Thus, for instance, all fifteen principal $\pi$-quotients and infinitely many explicitly described higher quotients are **not** smooth Jacobians; all curves on each of those ppav's have theta-degree at least $12$. I give finite integer certificates for the reduction of the positive cone and the few small residue fields below. These conclusions do **not** assert that $A$ itself is a nonhyperelliptic Jacobian, or settle that possibility negatively. Nor do they rule out a Jacobian with a proper suborder via an unrestricted isogeny. An independent obstruction for $A$ itself would, in combination, exclude all maximal-order Jacobians in its geometric isogeny class.

## 1. Independent reductions and the seven widths

Write $t^3-t^2-3t+1=0$, $\pi=4+t-t^2$, $d=5+4t+t^2$, $\delta=2/\pi^3$. The arithmetic facts used are $O=\mathbf Z[t]$, the different $(d)$, the totally ramified prime $(\pi)$ above 2, inertness of 3, and splitting of the quaternion algebra at all finite places. As in IX.41 §1, the Minkowski bound is less than 3 and the norm-two prime is principal, so $O$ is principal; $-1,t,t-2$ have independent signatures, so every totally positive unit is a square. In particular $\delta\equiv1\pmod{\pi^2}$. The trace form $\operatorname{Tr}(xy/d)$ has orthonormal basis $1,1+t,2-t^2$.

### The first ordered curve

Use the two congruent-pair charts, their stated contacts and the based peripheral paths from the common neck. Here is what I find important in the argument of §§1–2 of the review.

* In the finite ordered quotient of the first sheet the finite part is embedded: $A=D=1$, $b=1/l$, $a=\lambda$ in the cone notation. At zero one keeps the isolated nonzero $u$-root and the two $v$-roots separately from their partners. The latter are distinct since $l\ne4$ (the Iwahori equation for $k^2$ excludes 16). Thus the three exchange contacts lift smoothly by simple transversality. The remaining finite branch is the simultaneous-color vertex. The inverse of a generator in a scalar $\{\pm1\}$ double chart of the quadric cone is **one** reduced line. At the end, $\sum Z_j=0$ has nonzero $S$ derivative $-3k/2$ already on the ordered bidisk, tangent anti-diagonal; rotation and exchange preserve that germ and act faithfully with order six on its tangent. The end has $A=0$, and the chart $A=1$ separates the finite parameters. These facts prevent an additional local branch in the reduced total inverse, not just in one component of its normalization. They use the chart of IX.144 §§2–3, not an assumption that a birational cone model is everywhere a quotient chart.
* Consequently in $S=X_2\times X_2$ the reduced inverse is smooth with coarse branching $2,2,2,2,6$. For any component of degree $m$, Riemann–Hurwitz gives $2g-2=5m/6$. The pullback of the two canonical factors has degree $2m/3$: each factor has degree eight on $X_2$, numerically the pullback of a degree-one class on $X_1$, and the hyperplane section $A$ has order four over the end of index six and no finite zero. Hence $D^2=m/6>0$ by adjunction. Disjoint positive-square components are impossible by Hodge index. Thus $m=96$, $g=41$, $D^2=16$. On every connected finite étale cover of $S$ each component of the preimage again has positive square (pull back the normal bundle), and the same argument applies. It follows that $\pi_1(D)$ surjects onto **each finite quotient** of $\pi_1(S)$, with no need for an assertion about the discrete image. Deleting finitely many points on $D$ does not weaken it. Over the free locus connectedness gives the entire deck group of order 96 as well.
* Transport is needed before applying this to the smoothed monodromy. Away from the ends, fixed finite chains of lifting disks continue in the atlas after the sheet sign; undoing the squared normal can add only that sign. At a contact the old normal is nonzero on the nearby disk, and at a mark its square is an even unit on the double disk, admitting an invariant analytic square root. Thus the preferred generators fix their limb's axis. At the joining chart the two squared normals have orders $u^2$ and $v$ up to units on $uv=\tau$. Undoing the signs adds only the axial ambiguity to the common rotation. In particular a **coarse** neck turn is nontrivial of order three on the projective traceless directions. Transport of a finite set of generators suffices, not a uniform choice of disks over infinitely many congruence covers. With these comparisons the ordered first subgroup acts on the four-space by $Z\mapsto\pm gZh^{-1}$ with independent projective level-$\pi^2$ reductions at all finite collections of levels, by strong approximation for the simply connected norm-one group, noncompact at its split real place. At odd primes the two projective factors are unrestricted. No choice of independent linear signs is implied.
* On the second ordered graph $(z,\gamma z)$ the punctured parameter surjects onto the first-level orbifold group; one can first remove its six elliptic points. In $Y=Z\gamma$ one gets all its projective conjugations. The first axis here is $\gamma$, not the scalar line. For $\operatorname{trd}\gamma=1$, $\operatorname{nrd}(2\gamma-1)=3$ and 3 is inert, so $\gamma$ is nonscalar at every odd prime (a scalar reduction makes $2\gamma-1$ zero). At such a prime any invariant line of the conjugation representation is scalar, by commuting with both elementary unipotents. The first four-space is absolutely irreducible by independent left and right elementary matrices, whose algebras are full. The first subgroup has only that four-space and the axis as possible proper nonzero submodules, and preservation of either by the whole group would preserve the axis by orthogonality. This proves absolute irreducibility of $H$ in every odd residue characteristic, including the ramified odd prime.

### Passing from reference rows to actual images

Use the full reversed K3 bilinear form $\operatorname{Tr}(b/d)$, the preferred involutions $A_i$, $B_i=1+N_i$ on $V$, $N_i^2=0$, and the inverse row maps $e_i:W_i=N_i V\to H$. Keep the sign of the row identity in the review, reversing the final alternating form uniformly if needed. With $h_i(x,N_i z)=-\psi(x,z)$ the form on the inverse sum has diagonal $2h_i$ and off-diagonal $\epsilon_{ij}\psi$. Pairing the $i$th row against an arbitrary input gives $-h_i(x,((A_i-1)u)_i)$ by the row formula. Its radical is the common fixed kernel. Thus it descends to the orthogonal form up to a single $E$-multiplier, absorbed in $\psi$ by the commutant. The multiplier has one real sign: at a rank-one cusp, exponentiating the translating diagonal period divided by the absolute width gives a bounded holomorphic function on a punctured disk, and its nonzero winding cannot be negative. This works at each embedding with the same loop convention. Hence the rational alternating form is $\pm\operatorname{Tr}(\psi/d)$ with a uniform sign.

At the two markings let $\beta=(g-1)/\pi$, $g^2=-1$, $\eta=2/\pi^2$, $\kappa=2/\pi$. In $P+Q\beta$ the norm is $(P-Q/\pi)^2+(Q/\pi)^2$. The polynomial of $\beta$ is Eisenstein at two with discriminant $-4/\pi^2$ a unit off two. Before the trace constraint the intersection is $O[\beta]$. In a cyclic basis the matrix is $\left(\begin{smallmatrix}0&-\eta\\1&-\kappa\end{smallmatrix}\right)$. At the first mark $\bar w_0=1+\bar\beta$, $v(\operatorname{tr} w_0)=1$; the product of diagonal units is $1+\pi\bmod\pi^2$, hence $(w_0)_{12}\equiv\pi\bmod\pi^2$ and $\operatorname{tr}(\beta w_0)\equiv0\bmod\pi^2$. At the second $\bar w_0$ is a 3-cycle and the traces of $w_0,\beta w_0$ are both units. This gives bases $(\pi,\beta),(\pi,1+\beta)$ and half Grams
\[
 h_1=\begin{pmatrix}\pi^2&-1\\-1&\eta\end{pmatrix},\qquad
 h_2=\begin{pmatrix}\pi^2&\pi-1\\\pi-1&1-\kappa+\eta\end{pmatrix}.
\]
Both have determinant one. The simple rows have Gram 1 by the primitive unit-label calculation. Testing all $O$-multiples identifies the trace dual with the $O$-dual. Explicit orthonormal bases for the marked traces are given in §3 below.

Let $R_i=L\cap e_iW_i$, $I_i=e_i^{-1}R_i$, $J=\sum I_i$. The row identities give integrality, invariance and $N_iJ^\vee\subset I_i$ by perfection of $h_i$ on $I_i$. Fullness and $2(J^\vee/J)=0$ follow from $\prod B_i=-1$. This alone does **not** prove odd primitivity. But a nonzero kernel vector of $I_i/\mathfrak l I_i\to J/\mathfrak l J$ for odd $\mathfrak l$ would give a nonzero vector in $R_i/\mathfrak l R_i\subset L/\mathfrak l L$ orthogonal to all other rows. The other involutions fix it and this one negates it. That contradicts the just-proved irreducibility.

At two use $A=\delta\pi^2a$, $B=\pi b_0$, $D=a+b_0+r$, and the off-diagonals $z,u$. Then
\[
 q=-D^2+\pi DA+\delta\pi^2 DB-AB-zu,\qquad
 q\equiv D^2+XY+zu\pmod2,\quad X=A+\delta\pi^2D,\quad Y=B+\pi D.
\]
The polar quotient mod 2 is free perfect in $X,Y,z,u$. In its first residue field denote the first two directions by $p,q_0$ and the last plane by $C$. The first marked basis vectors give $q_0,p$ respectively by the valuations of $\operatorname{tr}w_0$; the seconds give nonzero projections in $C$ since their matrices reduce to nonscalar trace-zero matrices. The simple labels inject by depth zero; at $\lambda=0$ the trace valuation two gives exactly $q_0$. The coarse neck acts on $C$ by the binary rotation with no fixed vector and fixes the first plane. Its difference is in the row span by telescoping. This proves spanning and individual injectivity. The two pullback forms on the direct sum agree mod 2 (diagonal blocks vanish and the signs disappear); over the residue field their rank is four. Thus $J$ is perfect also at two, the individual rows are primitive, and Nakayama and the equal kernels identify $J/2J$ with this polar quotient, equivariantly by the row identities.

In general, for $S_i=W_i\cap J$ the actual image is $N_iJ=S_i^{\vee,h_i}$: pair $J/(J\cap\ker N_i)$ perfectly with $S_i$ using the principal form. The determinant of the monodromy form is therefore $[S_i:I_i]^2$, not automatically 1. Here **all** indices are one. The positive monodromy forms are $I_3$ five times and $I_6$ twice. This strengthens the odd-square statement of IX.146, and gives zero cokernels without any principalizing base change.

## 2. Congruence audit, uniqueness and descent

### Odd factors

Over $k=O/\mathfrak l$, $p=\operatorname{char}k>2$, both sums of rows surject (on $H$ use $-2L$ contained in the row sum). A kernel of summation equals the common fixed kernel since differences are in single injective rows and the product is $-1$. This works over odd local quotients too. Double application of the row formula recovers the input; in particular irreducibility passes to $V_k$ (the difference images in the individual rows give an invariant sum in the input). A descent of the tuple to $\mathbf F_p$ would descend its inverse. But ordered traces on $H_k$ include $1\pm2a$ for every $a\in k$, impossible in a proper prime subfield.

For clarity I checked the transvection step. The orbit of a unit-parameter transvection vector spans. Its nonorthogonality graph is connected: disconnected summands would be orthogonal nondegenerate planes permuted by generators of odd order. If all squared pairings lie in $\mathbf F_p$, the Frobenius signs of the nonzero pairings have product 1 on triangles by expanding a transvection-modified square, and on all cycles by splitting chords or shortening a chordless cycle using the transvection at its first vertex. Thus they are vertex coboundaries. On an orbit basis Frobenius with these vertex signs has the same formula on every orbit vector by pairing. Ratios of signs under a group element are constant on the graph and give a character, trivial by odd-order generation. After scaling negative basis vectors by a trace-zero element in the quadratic case (there are no negative signs in degree three) this gives the forbidden descent. Thus away from the prime field some pair has squared pairing outside it.

The two transvections on that plane have product trace $2-\langle x,y\rangle^2$. In [Dickson's list, Giudici Theorem 2.2](https://arxiv.org/pdf/math/0703685#page=4) the Borel and torus normalizers cannot contain the two noncommuting $p$-elements, subfield cases give prime-field traces (the generators lie in the special subgroup), and the small exceptional cases give either the same trace test or, in characteristic 3, would require 5 dividing $27^2-1$ for $A_5$. Hence the plane group is the full $\mathrm{SL}_2$; a projective involution lifts with square $-1$. Over $\mathbf F_p$ itself all parameters already occur by powers. Conjugation therefore supplies every parameter on every orbit line. One gets a full symplectic plane $P$, a mixed direction $v+w$ with $v\in P^\perp$, $w\in P$ nonzero, and one with independent perpendicular part $v'$ by spanning and transvection. The plane action and scaling give $av+w,bv'-w$, $ab\ne0$, nonorthogonal; adding gives $av+bv'$. Two such lines generate the other plane, and the two plane groups give all mixed lines. Thus the residue is $\mathrm{Sp}_4(k)$.

Powers $p^n$ of a simple transvection and conjugacy span each unramified grade: squares of vectors span symmetric matrices even over the prime field by differences of squares and polarization. At the ramified prime over 37 the nonzero first grade is essential. If zero, over $k[\varepsilon]/\varepsilon^2$ the image is a section. Average over the split diagonal torus to make it constant; the logarithms of the four simple positive and negative root elements have their indicated weights, since torus conjugation is prime-field powering. The logarithm is finite (fourth power of the difference zero), and these four weight spaces are distinct and one-dimensional. Opposite scales are inverse by the torus-normalizing Weyl word in each root $\mathrm{SL}_2$. A diagonal conjugation removes the two positive scales via $t_1/t_2,t_2^2$. This contradicts inverse traces $1\pm2\varepsilon$. The first grade is then the whole Lie algebra by interpolating transvection conjugation to obtain an ideal, using simplicity in characteristic 37. Brackets give the higher grades.

The odd completions are topologically perfect by residue perfectness and the spanning of each Lie grade by differences of conjugates (scale a rank-one square by $a^2\ne1$; all residue sizes here exceed 3). Their only finite simple quotients are the corresponding projective symplectic groups. Equal orders at different primes of this cubic require prime residue fields. **Correction:** in $\mathrm{Sp}_4(q)$ the transvection centralizer stabilizes $\{v,-v\}$, hence has order
\[
  2|\mathrm{Sp}_4(q)|/(q^4-1)=2q^4(q^2-1).
\]
Type $(2,2)$ has order $2q^3(q\pm1)$ by the image-plane stabilizer and its binary orthogonal form, and a single block has general-linear centralizer of order $(q-1)q^3$; type $(3,1)$ is not symplectic. Projectivization cannot conjugate a unipotent to its negative. Thus transvections are recognized, their directions are the equivalence classes with identical commuting neighborhoods, and perpendicularity recovers lines by double perpendiculars. Projective geometry gives a similitude over the prime field; faithfulness on directions determines the automorphism. An identification would identify the linear unipotent generators, hence the inverse traces, contradicted by independent values $1\pm4$ and 1. Goursat on finite quotients gives the full product over odd places.

### Dyadic factor

In the above residue coordinates the two marked actions from the inverse half Grams are
\[
 p\mapsto p+c,\ v\mapsto v+\langle c,v\rangle q_0;\qquad
 q_0\mapsto q_0+p+c',\ v\mapsto v+\langle c',v\rangle p
 \quad(v\in C),
\]
fixing $q_0,p$ respectively. By rotation $c,c'$ range over the three nonzero vectors. From $T_{q_0}$ conjugate by the second and the first with $c=c'$ to get $T_{p+q_0+c'}$ and $T_{p+q_0}$, then $T_p$. The first plane group and the marks give all mixed transvections, and adding $p+c_1,p+c_2$ for distinct nonzero $c_i$ gives the remaining ones. This proves the full binary group.

In a lifted symplectic basis let $P$ denote the alternating matrix. Identify the binary Lie algebra with symmetric matrices by $M\mapsto MP^{-1}$, let $\mathcal A$ denote the alternating subspace, and $\mathcal A_0$ its contraction kernel. I obtain precisely the inverse image modulo $\pi^2$ of
\[
           (1+\pi\mathcal A_0)\rtimes\mathrm{Sp}_4(\mathbf F_2).
\]
Here and below these spaces are used as Lie spaces through the indicated identification. My checks of the delicate grades are as follows.

1. For a row matrix $U=U_0+\pi U_1$ and Gram $h=h_0+\pi h'_1$ modulo $\pi^2$, put $s=h_0^{-1}$ and $K=U_0^t P U_1$. Isotropy makes $K$ symmetric and $D^2+XY+zu$ makes its diagonal equal to that of $h'_1$. Factoring out the constant reduction of $1-Uh^{-1}U^tP$ on the right gives first coefficient, in symmetric coordinates, $U_1sU_0^t+U_0sU_1^t+U_0s(K+h'_1)sU_0^t$. It is alternating and its contraction is $\operatorname{tr}(sK)=\operatorname{tr}(s h'_1)=0$ by the constant determinants.
2. For ordered factors $(1+\pi^rG,1)$ up to signs, $r=3,4$, the leading change of $X,z,u,Y$ at grade $r-2$ is $(0,G_{12}X,G_{21}X,G_{12}u+G_{21}z)$ on reduction. Indeed $Z_{11}=D-a$, $Z_{22}=2b_0-D+a$ differ by an element of $\pi O_\pi$, $\operatorname{tr}G\in\pi^r O_\pi$, and $\Delta B=(\pi/2)\operatorname{tr}(\pi^rGZ)$. The right factor adds the same kind of term. A minus on the norm block is the first axial reflection mod 2, contributing only the grade-two square $q_0 q_0^t$. Grade one therefore contains a nonzero $q_0\wedge c$, whose conjugates span $\mathcal A_0$. At grade two the commutator of a simultaneous $1+\pi E_{12}$ deck lift and a left $1+\pi^2E_{21}$ level lift has factors $(-I,I)\bmod\pi^4$, since $[E_{12},E_{21}]$ reduces to the identity. The signs cancel in the commutator; the grade-two element is the square plus a mixed wedge. Sum its three rotations to remove the wedge. Conjugates of the square span the full Lie space.
3. Grade three comes from squaring the simple generators. Brackets of two full grades span $\mathcal A$ in the sum grade. In grade four subtract a product of simple conjugate squares matching the leading third grade of the first mark's square. Its linear inverse-Gram diagonal is $(1,0)$ whereas the simple ones have zero such coefficient; varying the columns contributes only alternating terms. This survives as a nonzero diagonal, generating the natural quotient. For grade five, squaring $1+\pi^2M+\pi^3R$ with $M$ an exact rank-one symplectic nilpotent gives $\bar M+[\bar M,\bar R]$; brackets already supply the alternating part. Grade six follows by squaring grade-three rank-one leading terms, and above grade three squaring shifts a leading term by three. These calculations give the full kernel modulo $\pi^2$ by completion.

The dyadic factor has no simple quotient in common with the odd ones (pro-two kernel, residue $S_6$). The conclusions are simultaneous. They are **not** a finite-index assertion on the discrete group.

### Full-base versus geometric uniqueness

The completed integral algebra generated by monodromy is the full product of matrix algebras over $O_{\mathfrak l}$, place by place over each rational prime. At odd places take differences of independent transvections and multiply to obtain matrix units with arbitrary coefficients. At two the same argument modulo $\pi$ gives $M_4(\mathbf F_2)$; left and right multiplication of a nonzero first-grade difference supplies all first-grade matrices, including a leading $\pi I$. Its powers and completion give all grades. Hence any full-base invariant $\mathbf Z$-lattice is $cJ$ by matrix units and principality of fractional ideals. On $A$ two principal polarizations differ by a totally positive unit, hence by a square, so they are isomorphic.

There is no invariant binary quadratic refinement: on $U=\pi^2 J/2J$ it would be linear and zero by irreducibility, and would descend on $U^\perp/U=\pi J/\pi^2J$, where all transvections cannot preserve one. Separately an order-five element of the residue group acting without fixed vector (multiplication by a primitive fifth root in $\mathbf F_{16}$ with pairing $\operatorname{Tr}_{16/2}(xy^4)$) has a lift with all mod-2 eigenvalues of order five, since the three residue layers agree. A hyperelliptic genus-six Jacobian has the even subsets of 14 letters modulo complement for its two-torsion, and a permutation with these eigenvalues is impossible: taking the prime-to-5 part as exponent leaves a 5-element fixing at least four letters, hence a nonzero pair class. Strong Torelli permits this test for a geometric generic isomorphism: comparison with conjugates acts by curve isomorphisms up to sign, invisible here. It is not a two-torsion test under arbitrary isogeny.

If a ppav family **itself descends** to the original open, shrinking if needed, but its isogeny with $A$ is given only on a finite cover, the space of flat rational intertwiners on a normal core is one-dimensional over $E$ by the connected commutant. The deck action is $E$-linear because $E$ acts downstairs on the source, hence by a finite subgroup of $E^\times$, i.e. signs. Thus the transported lattice is full-base invariant up to sign, the same condition as invariance. The family is geometrically ppav-isomorphic to $A$ by the two uniqueness statements. This argument alone does not handle ppav's defined only on a finite cover. The next sections do so under the maximal-order hypothesis.

## 3. The geometric test at a full cusp

We pass to integral homology using the principal identification and choose the uniform sign giving positive widths. A geometric isogeny from $A$ to a ppav $B$ gives, after rational identification, a lattice $L'$ and a polarization with multiplier $\alpha\in E_{>0}^{\times}$ on the $E$-alternating form. Here $>0$ means totally positive. This follows also from the Rosati description on $A$: the involution on $E$ is the identity. Scaling the identification replaces $(L',\alpha)$ by $(c^{-1}L',c^2\alpha)$. If $\operatorname{End}(B)$ is maximal then $L'$ is $O$-stable, since rational conjugation identifies the maximal orders. In that case it is self-dual for the scaled alternating form over $O$ as well as for its rational trace. Unless specified otherwise we now assume this maximal-order condition.

**All conjugates must pass.** Spread the curve, isogeny, and principal identification on a finite cover of a smaller smooth open and pass to a normal core. Analytic continuation along a loop downstairs gives the same Hodge family upstairs on a different branch with transported lattice $gL'$ and the same $\alpha$. Thus every lattice in the full monodromy orbit must yield Jacobian limits at every cusp, even if the original ppav did not descend. Each such orbit is finite (bound the lattice between two scalar multiples of $J$), so one can use the simultaneous congruence closure of §2 to realize prescribed local positions at finitely many places, keeping all others fixed. This does not identify a monodromy matrix with a Hodge endomorphism of a single fibre.

At a rank-six cusp split $J=W\oplus Y$, $W=NJ$, with $Y$ Lagrangian and $N:Y\overset\sim\to W$. Such a splitting exists over $O$: lift an $O$-basis of the quotient and correct its alternating matrix by a triangular matrix using the perfect pairing, without dividing by two. Identify both copies with the corresponding row lattice $D_i$ with form $h_i$, so the alternating form pairs the two by $h_i$ up to the common sign. Here $D_i$ denotes a **cusp lattice**, not the curve in §1. Put $x=P-Q/\pi$, $y=Q/\pi$. Then
\[
 D_i=\{(x,y): y\in\pi^{-1}O,\quad x+y-(i-1)\pi y\in\pi O\},\qquad h_i=xx'+yy'.
\]
For $a=1$, $b=1+t$, $c=2-t^2$, $s=(a-c)/2$, $w=(a+c)/2$, the trace orthonormal bases in the orders used below are
\[
\begin{array}{c|rrrrrr}
 D_1 &(0,b)&(b,0)&(s,-s)&(s,s)&(w,-w)&(w,w)\\
 D_2 &(0,b)&(b,0)&(s,-w)&(s,w)&(w,-s)&(w,s).
\end{array}                                                     \tag{1}
\]
Membership follows from $b\in\pi O$, $\pi s,\pi w\in O$ reducing to 1. Orthogonality in the two copies of $(a,b,c)$ and unimodularity check that these are bases. Write $T_i$ for multiplication by $t$ and $P_i=4I+T_i-T_i^2$ for multiplication by $\pi$. Equivalently start with $T=\left(\begin{smallmatrix}-1&1&0\\1&1&-1\\0&-1&1\end{smallmatrix}\right)$ in $(a,b,c)$ and restrict $T\oplus T$ in (1). In particular
\[
 T_1=\begin{pmatrix}1&0&-1&1&0&0\\0&1&1&1&0&0\\-1&1&0&0&-1&0\\1&1&0&0&0&-1\\0&0&-1&0&0&0\\0&0&0&-1&0&0\end{pmatrix},\qquad
 T_2=\begin{pmatrix}1&0&0&0&-1&1\\0&1&1&1&0&0\\0&1&0&0&-1&0\\0&1&0&0&0&-1\\-1&0&-1&0&0&0\\1&0&0&-1&0&0\end{pmatrix}.
\]
Let $U'=\operatorname{pr}_Y L'$. On a stable curve cover of ramification $r$ the *quotient* lattice for monodromy is $U'$ with positive form
\[
                r\operatorname{Tr}(\alpha h_i/d)|_{U'}.            \tag{2}
\]
Indeed $\ker N=W_E$ and $N$ identifies the rational quotient with $W_E$; the formula follows by pairing $rN$ against the scaled polarization. This uses the projected lattice, not $W\cap L'$ or the original reference lattice regardless of the isogeny.

### Flows and their parity minima

After stable reduction the quotient is the integral flow lattice $H_1(G,\mathbf Z)$ of the dual graph, with pairing $\sum_e m_e x_e y_e$, $m_e>0$ the nodal thicknesses. Every integral flow lifts by joining arcs in normalizations, and the annular Dehn twists give the displayed sum on crossing numbers. Its positive definiteness on flows identifies the kernel exactly. In rank six the arithmetic genus is exhausted by $b_1(G)$ and all normalizations are rational.

For any positive lattice form $Q$ define on the binary quotient
\[
 m_Q(v)=\min_{z\equiv v\ (2)}Q(z),\qquad F_Q(j)=\sum_v(-1)^{j\cdot v}m_Q(v).
\]
A necessary condition for a positively weighted graph flow form, up to any overall scale, is
\[
                        F_Q(j)\le0\quad(j\ne0).                  \tag{3}
\]
Indeed the mod-two support is Eulerian and can be oriented to give a lift with entries $0,\pm1$, minimizing every edge simultaneously. Thus $m_Q$ is a positive linear combination of binary coordinate indicators, with nonpositive nonconstant Fourier coefficients. Further, **every** minimizing lift has entries $0,\pm1$. This also rules out $D_m\perp I_{6-m}$ for $4\le m\le6$, with $D_m$ here the even-sum sublattice of $I_m$. The four roots $e_1\pm e_2,e_3\pm e_4$ and every pairwise sum and difference are minimizing in their own parity classes: for the same two coordinates the sums or differences are twice a unit vector, not in $2D_m$, and for disjoint supports there are four odd coordinates. The roots would have pairwise disjoint supports since both signs of the pair sums minimize. Their sum lies in twice the lattice, impossible for disjoint nonempty $0,\pm1$ supports.

### A four-circuit relation, including reducible limits

If the form is proportional to $I_6$ in an integral basis, the graph is a cactus apart from bridges. In fact the vectors not expressible as a sum of two nonzero vectors of nonnegative mutual product are exactly the signed basis vectors. In a flow lattice they are exactly the oriented simple circuits, by conformal decomposition; conversely splitting a circuit forces each coordinate product nonpositive, so nonnegative total would force disjoint proper subflows. Two distinct such circuits cannot share edges: their binary symmetric difference would decompose into other circuits, contradicting independence. In each connected part after removing bridges the incidence graph of original vertices and circuits is a tree: it is connected, with as many incidence edges as old edges and $|V|+b_1=|E|+1$ vertices. Thus two circuits meet in at most one vertex, and pairwise incident circuits share a single vertex.

Use a symplectic marking in which the quotient basis gives that diagonal form. Let $q_{ij}=\lim\exp(2\pi i\,\tau_{ij})$ for the off-diagonal entries of the normalized period matrix, $i\ne j$. They are nonzero and finite; pulling back further does not change them because the logarithmic term is diagonal. A change of integral adapted lifts adds integral entries and the remaining ambiguity is signed permutation. For nonincident circuits $q_{ij}=1$. At a common rational component let $(a_i,b_i),(a_j,b_j)$ denote the ordered pairs of flags. Then, with a consistent convention,
\[
 q_{ij}=\frac{(a_i-a_j)(b_i-b_j)}{(a_i-b_j)(b_i-a_j)}.
\]
Indeed the stable differential for $i$ on a vertex of its circuit is $(2\pi i)^{-1}d\log((z-a_i)/(z-b_i))$, zero elsewhere. Its integral along the $j$-circuit has no logarithmic term since no edge is shared, and exponentiating the integral from $b_j$ to $a_j$ gives the formula. This is the disjoint-edge case of [Hu–Norton, Theorem 4.1 and Corollary 4.6, with Remark 2.4](https://arxiv.org/pdf/1706.05366); no claim about arbitrary overlapping cycles is needed. One can also let the radii of the node disks tend to zero: on an intervening annulus the residue is zero and the two regular parts give integrals tending to zero with the radii. The self-period with these choices has the positive logarithmic width. Reversing an individual circuit inverts its incident cross-ratios.

For **every** four indices we consequently have
\[
 \mathscr P(q):=\prod_{i<j}(1-q_{ij})^2\det R=0,\qquad
 R_{ii}=1,\quad R_{ij}=\frac{1+q_{ij}}{1-q_{ij}}.                 \tag{4}
\]
Interpret the expression after clearing denominators. On a common component $R$ is the Gram matrix under half-trace of the traceless two-by-two involutions with $+,-$ eigenlines $a_i,b_i$ (check first pair $\infty,0$). This space has dimension three. Otherwise a surviving determinant term would require each missing pair ($q=1$) to be a transposition in the permutation, since its denominator must occur twice. Missing pairs must then be a matching. The remaining adjacency graph on four letters contains a four-cycle, forcing a common vertex by the incidence tree, a contradiction. Thus (4) survives all the reducible cactus possibilities. The polynomial has degree at most two in each variable and coefficient $-16$ on the product of all six squares, by taking all variables to infinity.

## 4. A finite cone lemma at the first marked cusp

**Lemma.** On the *whole* lattice $D_1$, $Q_\gamma=\operatorname{Tr}(\gamma h_1/d)$ for $\gamma$ totally positive can be a positively weighted graph flow form only if
\[
                       \gamma\in\mathbf Q_{>0}(O^\times)^2.        \tag{5}
\]
In particular this conclusion is about a rational scalar times a **unit** square, not just an arbitrary field square. The converse as a flow form follows from six loops of equal weight. It says nothing about realizing the analytic family as curves.

Here is one proof by a small finite certificate. In coordinates $\gamma=A+Bt+C\pi$, take $Q=AI+BT_1+CP_1$. Projectivize the positive real cone. The two triangles with ray indices $012,023$ below have vertices $1,t^2,t^2(t-2)^2,(t-2)^2$. Their translates under the two squared units cover the cone. To see this without a fundamental-unit assertion, subdivide the integer square grid by the indicated diagonal. Send its vertices to $t^{2m}(t-2)^{2n}$ and interpolate by positive linear combinations on each triangle before projectivizing. The map is equivariant under the translations and the two units. In logarithms modulo the constant direction these translations are independent (on the negative and small positive embeddings the two log columns have sign patterns $(+,-),(+,+)$ and each has coordinate sum zero over the three embeddings). The map differs by a bounded periodic function from the corresponding invertible real-linear map. It is proper of degree $\pm1$ by the straight-line homotopy, hence onto. Multiplication by a squared unit acts by integral isometry between the corresponding lattice forms.

Number the following triples starting at 0 in reading order, one triple per ray. The list following them is oriented triangles of ray indices.

~~~
1 0 0; 4 1 -1; 19 -6 -4; 8 -3 -1; 10 -3 -2; 6 -2 -1; 27 -9 -5
14 -5 -2; 46 -15 -9; 65 -21 -13; 29 -9 -6; 35 -11 -7; 17 -6 -2; 25 -9 -3
41 -15 -5; 73 -27 -9; 11 -3 -2; 12 -3 -2; 9 -3 -1; 7 -2 -1; 13 -3 -2
11 -3 -1; 8 -2 -1; 10 -3 -1; 5 1 -1; 23 -5 -5; 5 -1 -1; 42 -11 -9
14 -3 -3; 61 -17 -13; 19 -5 -4; 24 -7 -5; 99 -29 -21; 43 -13 -9; 175 -53 -37
53 -16 -11; 5 0 -1; 9 -1 -2; 27 -4 -6; 31 -3 -7; 14 -2 -3; 9 0 -2
13 1 -3; 9 1 -2; 14 0 -3; 9 2 -2; 13 3 -3; 6 0 -1; 11 -1 -2
~~~

~~~
6 3 7; 6 7 5; 8 6 5; 9 8 5; 2 9 5; 2 5 11; 10 2 11; 4 10 11
4 11 5; 7 3 15; 5 7 15; 5 15 14; 5 14 13; 5 13 12; 16 4 5; 5 12 18
5 18 19; 16 5 19; 17 16 19; 19 18 23; 19 23 21; 19 21 22; 20 17 19; 20 19 22
0 22 21; 0 20 22; 25 27 28; 27 29 30; 27 30 28; 30 26 28; 34 2 33; 32 34 33
29 32 33; 29 33 31; 29 31 30; 2 10 33; 10 35 33; 35 31 33; 10 4 35; 4 31 35
26 30 31; 4 26 31; 39 38 37; 1 39 37; 38 25 37; 25 28 37; 37 28 40; 28 26 40
1 37 42; 37 41 42; 37 40 41; 40 26 41; 1 42 43; 42 41 43; 41 26 44; 26 36 44
41 44 43; 44 36 43; 46 1 43; 45 46 43; 24 45 43; 24 43 36; 26 4 16; 26 16 17
26 17 20; 0 26 20; 36 26 48; 47 36 48; 0 48 26; 0 47 48; 24 36 47; 0 24 47
~~~

For precision these are the certificate checks. Binary letters are encoded by six bits, the first coordinate the most significant; $j\cdot v$ is the binary dot product. Put $F=F_Q(3)+F_Q(12)+F_Q(15)$. The ray values in order are

~~~
0 0 0 0 12 16 24 28 28 40 16 24 44 72
104 152 24 28 24 12 40 40 24 28 24 24 16 44
12 72 24 24 104 40 152 52 12 16 28 40 24 12
24 28 36 28 40 16 24
~~~

The determinants of the 72 triangles are negative, with absolute values $1,2,3,4,8,16$ occurring $62,3,2,3,1,1$ times. Their combined boundary is exactly that of $012+023$; to verify, split each edge $uv$ at all listed rays in the nonnegative span of $u,v$, in order, and cancel reverse directed edges, including the two reversed original triangles. Positivity of the vertices is checked by the pivots below. On the affine trace-one section of the cone this oriented boundary test and the common orientation prove coverage by winding number. No listed small triangle has two of the original four vertices.

For each triangle $uvw$, the 64 minima at $u+v+w$ equal the coordinatewise sum of the minima at its three rays. This ensures an actual common minimizing vector in each class, since a minimizer at the sum must minimize each summand. Thus the minima and $F$ interpolate linearly throughout it. The strictly positive $F$ away from the original vertices contradicts (3). This proves (5).

For reproducibility here are exact integer instructions for the only enumeration. Use the following bounds $M$ first for the 49 rays and then for the 72 triangle sums in the displayed order. They equal the largest minimum in each case.

~~~
6 6 6 6 7 6 12 10 18 24 14 20 24 32 44 60 14 18 16 10
24 24 16 20 12 16 8 24 13 32 14 14 44 20 60 26 11 10 20 24
18 14 20 16 24 18 24 18 26 28 28 34 46 34 30 38 40 32 76 76
110 78 62 26 46 32 30 42 46 54 50 52 50 46 46 52 70 50 34 86
124 92 60 58 38 60 60 46 46 34 28 54 38 46 38 40 38 34 42 40
38 42 50 46 42 54 50 46 58 46 38 28 40 50 38 44 54 38 48 40
34
~~~

For each input $(Q,M)$ the following recurrence tabulates the minima; indices of the matrix run from 1 to 6. The simultaneous updates are ordinary fraction-free elimination. Values $m$ start at infinity, and no infinity remains. The total number of leaves over all 121 inputs, **including** zeros and both signs, is 55781, maximum 1341 for one input.

~~~
A := Q; d[0] := 1
for j = 1,...,6:
    d[j] := A[j,j]                         (positive)
    for i,h > j:
        A[i,h] := (d[j]*A[i,h]-A[i,j]*A[j,h])/d[j-1]
visit(j,B):
    if j = 0:
        m[z mod 2] := min(m[z mod 2], M-B); return
    s := sum_{k>j} A[j,k]*z[k]
    for all integers z[j] with (d[j]*z[j]+s)^2 <= B*d[j-1]:
        visit(j-1,(B*d[j-1]-(d[j]*z[j]+s)^2)/d[j])
visit(6,M*d[6])
~~~

This is exhaustive by square completion: the $j$th term of $Q$ is $(d_j z_j+s)^2/(d_j d_{j-1})$, and $B$ is $d_j$ times the remaining bound. Thus the numerical part of the lemma needs no sampling of the positive cone, near-equality decision or classification of Voronoi domains.

## 5. Normalizing an arbitrary maximal-order target

Let $\mathfrak l$ be any finite place, $\varpi$ a uniformizer and $r_\alpha=v_{\mathfrak l}(\alpha)$. In a symplectic basis $(u_1,u_2,v_1,v_2)$ of $J_{\mathfrak l}$ the lattice $L'_{\mathfrak l}$ has exponents
\[
  (a_1,a_2,-r_\alpha-a_1,-r_\alpha-a_2),\qquad
                 a_1\le a_2\le-r_\alpha/2.                       \tag{6}
\]
Indeed choose the least exponent $a_1$ with $\varpi^{a_1}u_1\in L'$ for a primitive $u_1$, so $L'\subset\varpi^{a_1}J$. Duality gives $\varpi^{-r_\alpha-a_1}J\subset L'$. Pick a symplectic partner $v_1$; this plane splits off both lattices perfectly for their respective forms. Repeat on the complement.

### Dyadic movement of frames

Use the fixed characteristic-two coefficient section in the residue coordinates of §2 over $O_\pi/\pi^2$. The number
\[
           \sigma(x_0+\pi x_1)=\langle x_0,x_1\rangle
\]
is invariant under the congruence image. On a lifted Lagrangian it gives a linear functional on the underlying binary plane: changing a lift within it does not affect $\sigma$ and isotropy kills the polar term. On either marked $W$ this functional $\ell_W$ is **nonzero**: it is the linear coefficient of the diagonal norm by $D^2+XY+zu$ and the marked Grams, giving $(0,1)$ in both $O$-bases of §1. In particular it takes both values on nonzero vectors.

The following consequences of §2 avoid assuming a full dyadic symplectic group. In binary coordinates adapted to a Lagrangian the first-order kernel consists of the matrices
\[
             \begin{pmatrix}A&B\\C&A^t\end{pmatrix},\quad
        \operatorname{tr} A=0,\quad B,C\text{ alternating}.
\]
Thus on a fixed nonzero vector the possible corrections are its entire symplectic perpendicular (the trace-zero block takes it to any vector of the plane). On a given Lagrangian plane one can change the symmetric matrix describing its first-order graph by any alternating matrix. In particular any target plane with the matching diagonal functional is possible. More precisely, for a prescribed map of residue bases, the normal corrections of the two basis vectors are attainable exactly when the diagonal functionals match under that map; the first-order tangential corrections need not be prescribed. One may lift to higher precision at will **subject to retaining the first-order frame**. Indeed two isotropic primitive frames congruent modulo $\pi^2$ can be completed to symplectic bases congruent modulo $\pi^2$ (correct the pairings with the partners, then correct their alternating block triangularly). The entire principal kernel there is available. The same argument for a single primitive vector uses completion on its symplectic complement. These facts apply in any residue-adapted basis via the fixed constant binary group, not by arbitrary first-order changes of the coefficient section.

### Balanced projections

For either cusp we can position (6) to have projected lattice $\varpi^{a_2}Y_{\mathfrak l}$. Put $j=a_2-a_1$. For $j=0$ make the two leading vectors transverse to $W$ in reduction. For $j\ge1$ arrange $\bar u_1=x_1\in\bar W$ nonzero and $\operatorname{pr}u_1$ of valuation $j$ with leading coefficient $y_1$ dual to $x_1$; arrange $\operatorname{pr}u_2$ nonzero in the complementary perpendicular direction mod $\varpi$. This gives the two generators with valuation $a_2$, and the partners cannot enlarge the projection. At odd places these positions are immediate from symplectic bases. At two choose $x_1$ with $\ell_W(x_1)=\sigma(u_1)+\mathbf1_{j=1}$. This is exactly the condition to prescribe the one first-order vector as above, with any required higher leading term. The second residue vector can be chosen simultaneously by the binary symplectic group. More generally the same construction prescribes any positive projection valuation $s$ for $u_1$ using $\mathbf1_{s=1}$.

Choose $c\in E^\times$ with valuations $a_2$ everywhere. By simultaneous movement a conjugate has projection $cD_1$ at the first cusp. Applying (2) and (5) gives $\alpha c^2$ equal to a positive rational times a squared unit. Divide $c$ by that unit and change identification by $c^{-1}$. Now the second exponent is zero at every place and $\alpha$ is a positive rational with all finite valuations nonpositive. Write
\[
           \alpha=1/D,\quad D\in\mathbf Z_{>0};\qquad
               (-j,0,m+j,m),\quad m=v_{\mathfrak l}(D).           \tag{7}
\]
These are the new local exponents in (6), with $j\ge0$ place-dependent.

**No factor of two in $D$.** Otherwise $m\ge3$ at two. In the first marked cusp keep projection $Y$ elsewhere. Let $K$ denote the plane of the first two frame vectors at two. If its first-order functional is zero, put $b'=1$; otherwise put $b'=2$. We can realize projection $\pi^{b'}Y_\pi$ as follows. For an $O$-basis $x_1,x_2$ of $W$ and its symplectic dual $y_1,y_2$ in $Y$ prescribe lifted first vectors of the form
\[
         x_1+\pi^{j+b'}y_1,\qquad x_2+\pi^{b'}y_2 .                \tag{8}
\]
When $b'=1$ choose the binary basis with $\ell_W=(\mathbf1_{j=0},1)$, so the functional on (8) vanishes. When $b'=2$ choose $\ell_W$ to match the given nonzero functional in the source basis. These are exactly the required diagonals. After first-order movement choose lifts $x_i$ realizing the obtained tangential corrections; the dual residues are unchanged. Now (8) is an isotropic frame congruent to the obtained one mod $\pi^2$, hence attainable. The partners contribute no smaller valuation. The resulting multiplier on $D_1$ in (2) is $\pi^{2b'}/D$, contradicting (5) since its dyadic valuation is not divisible by 3.

### Independent cross-ratio shifts exclude the odd factors of $D$

At cusp two choose a conjugate with projection exactly $Y$ at all places. By self-duality for $1/D$, its intersection with the rational vanishing plane is $DW$. In the trace orthonormal basis (1) the original period matrix is $\tau$; an adapted basis of this conjugate gives
\[
                          (\tau+C)/D                              \tag{9}
\]
with rational symmetric $C$. Indeed take $D$ times the original vanishing basis and lifts of the quotient basis, correcting the latter for symplecticity by integral combinations of the new vanishing vectors. An integral $O$-linear self-adjoint shear $Y\to W$ of matrix $M$ replaces $C$ by $C+M$; the choice of the sign of the shear is immaterial. These statements also hold for prescribed local shears: only the residue modulo $D$ affects this lattice and a rational integral lift can be used by the Chinese remainder theorem. Equivalently use the adelic action and the perfect integral self-adjoint $O$-module of shears. The period matrix has diagonal logarithmic term, and (4) must hold for every such shifted limit.

If $p$ is odd and divides $D$, use at the places above $p$ shears $(D/p)M$ and keep the lattice fixed elsewhere. We can shift the six off-diagonals for indices $1,3,4,5$ independently by arbitrary multiples of $1/p$. Here is an explicit check. At odd primes $D_2=O^2$ in $x,y$. Use bilinear forms $\operatorname{Tr}((a xx'+b(xy'+x'y)+c yy')/d)$ for the shear entries. For the six choices of $(a,b,c)$
\[
     (1,0,0),(0,1,0),(t,0,0),(0,t,0),(0,0,t),(0,0,\pi)
\]
the matrix of **twice** the six entries, rows in lexicographic pair order, is
\[
 \begin{pmatrix}
 0&0&0&2&0&-2\\0&0&0&2&0&2\\0&0&0&0&-2&0\\
 1&0&0&0&0&-3\\0&-2&-1&0&-1&-1\\0&0&-1&0&1&1
 \end{pmatrix},\qquad \det=-32.
\]
This uses the full product at $p$, including ramified and inert cases. Thus (4) would vanish on an independent grid of $p$ nonzero values per variable. Interpolating one variable at a time, since the individual degrees are at most two and $p>2$, contradicts its nonzero leading coefficient. We have proved $D=1$.

## 6. Removing the last elementary divisor

The remaining local exponents are $(-j,0,j,0)$. There are two useful sorts of conjugates. At any other places keep projection $Y$ using the balanced construction. At a place with $j>0$ one can get a projected **index-$\mathfrak l$ submodule** by putting $u_1$ in the position of projection valuation $j+1$ considered above. Indeed $\varpi^{-j}u_1$ projects to $\varpi y_1$ to leading order, $u_2$ gives the perpendicular line, $v_2$ also projects into this line mod $\varpi$ by orthogonality to $u_1$, and $\varpi^j v_1$ projects into $\varpi Y$. At odd primes the excluded functional can be any specified nonzero one by the choice of $x_1$ on the vanishing plane.

At two do this at $D_2$. An index-$\pi$ projected submodule is an index-two hyperplane in $I_6$ whose binary equation is in $\ker(P_2\bmod2)$ by symmetry. Its nonzero words are
\[
                       001111,\quad 110011,\quad 111100 .
\]
Every such form is $D_4\perp I_2$, excluded by §3. Thus $j=0$ at two.

### Rank-one fractional shears at odd places

Suppose $j>0$ at an odd place $\mathfrak l$, residue field $k$. At the first cusp, fix all the other local positions with projection $Y$. At $\mathfrak l$ we can take $L'_{\mathfrak l}$ to be $J_{\mathfrak l}$ sheared by the symmetric form
\[
           \varpi^{-j}a\,\mu\otimes\mu,\qquad \mu(x,y)=x+y,
                        \quad a\in O_{\mathfrak l}^\times,
\]
where we use the $E$-pairing and then trace with $1/d$. A primitive functional is part of a dual basis; this shear has exponents $(-j,0,j,0)$ by the two-dimensional elementary divisors in its one plane. Thus it is in the required symplectic orbit by (6). Its projection is still $Y$. With $j=1$ vary $a$ over nonzero residues; with $j>1$ keep a leading unit fixed and vary its last digit by $\varpi^{j-1}a'$ with $a'$ arbitrary mod $\varpi$. Positions at every other prime are kept fixed. Consequently in (9) with $D=1$ the exponentiated off-diagonals vary by additive characters of $k$ evaluated on a single rank-one form. Indeed the shear difference mod integral entries is the trace against $1/(d\varpi)$ of the residue coefficient times $\mu\otimes\mu$, interpreting a representative locally and using $\mathbf Q_p/\mathbf Z_p\subset\mathbf Q/\mathbf Z$ via fractional parts. The codifferent makes this character pairing perfect even at a ramified prime. At $j=1$ the origin of the translate need not itself be a conjugate; take the lattice with zero shear there just to set the coordinate origin.

Use (1) at $D_1$ with entries $1,2,4,6$, reversing the fourth basis vector of (1). The four values of $\mu$ are
\[
             z=(1+t,1+t,1-t^2,3-t^2).
\]
The necessary identities are therefore, for fixed $c_{ab}\in\mathbf C^\times$ and a nontrivial additive character $\chi$ of $k$,
\[
        \mathscr P\big((c_{ab}\chi(u\bar z_a\bar z_b))_{a<b}\big)=0
                             \qquad(u\in k^\times).              \tag{10}
\]
For $j>1$ we actually get all $u$. These constants are the actual period limits for the chosen positions, not freely adjustable with $u$; the proof needs no evaluation of them. They exist by any one Jacobian limit and the fixed translations in (9). The use of all conjugates is essential.

Write $\mathscr P=\sum a_\nu q^\nu$. Its frequencies before reduction are
\[
                  b_\nu=\sum_{a<b}\nu_{ab}z_a z_b\in O.
\]
If the reduced support misses some element of $k$ and at least one frequency comes from just one nonzero monomial, (10) is impossible. A function supported only at $u=0$ has constant Fourier coefficients; a missing frequency makes that constant zero, but the isolated coefficient is $a_\nu c^\nu\ne0$.

Here are details of the small finite check and its exceptions. There are 393 nonzero monomials (absolute coefficients $16,32,96,192,640$ with counts $304,64,12,12,1$). There are 86 distinct frequencies before reduction; for $\nu_*=(2,2,2,2,2,2)$ the differences $b_{\nu_*}-b_\nu$, $\nu\ne\nu_*$, have nonzero absolute norms at most 1728. Nonvanishing is also immediate at the root in $(0,1)$ where every $z_a$ is positive. The prime divisors of these norms are
\[
               2,3,5,13,17,19,23,29,37,43,59,61,67,79,97,107,109,131,137,151,163,167,179,311 .
\]
Thus it suffices to check odd rational primes up to 311. To make the computation unambiguous, in the six lexicographic edge slots run over the 24 permutations $\rho$ of four letters and add the signed tensor product of the coefficient triples below, with each slot selected by its multiplicity $n$:
\[
 n=[\rho(a)=b]+[\rho(b)=a],\qquad
     0:(1,-2,1),\quad1:(1,0,-1),\quad2:(1,2,1).
\]
This is just expansion of (4). Discard zero coefficients **over the integers**, not mod $p$. Compute $b_\nu$ using $t^3=t^2+3t-1$, and norms by the determinant of multiplication on $1,t,t^2$. For each distinct irreducible factor $g$ of $f(X)=X^3-X^2-3X+1\bmod p$, count the multiplicities of the 393 remainders $b_\nu\bmod(p,g)$. Retain a place if the number of distinct remainders is $p^{\deg g}$ or none has multiplicity one. To factor one need only test the $p$ residues for roots and divide out linear factors with multiplicities. The retained places are the first three columns below: a dash means $f$ irreducible, “other” means the quadratic factor complementary to the listed linear one.

For each retained place use instead the index-$\mathfrak l$ projection above at the first cusp with equation $x+t y=0\bmod\mathfrak l$. The lattice has odd index, so reduction modulo 2 by inclusion identifies its parity classes with those in $I_6$. The last three columns are the largest parity minimum, a character number, and its **positive** Fourier coefficient (same bit conventions as §4):

~~~
p    deg   factor    max   j   F(j)
3   3   -   11   1   4
5   1   t=3   7   3   4
5   2   other   11   1   4
13   1   t=10   10   2   8
17   1   t=8   10   9   8
19   1   t=11   10   3   4
23   1   t=14   12   1   4
29   1   t=21   14   3   4
37   1   t=4   16   1   4
37   1   t=30   15   2   4
43   1   t=5   17   9   16
~~~

To verify these last columns enumerate integer $v$ with $\sum v_i^2\le17$ (coordinates from $-4$ to 4, discarding partial sums above 17). Put $(x,y)=\sum v_i (x_i,y_i)$ from the first row of (1), keep precisely $2x+2ty\equiv0\bmod(p,g)$ and take the least sum in each bit class $v\bmod2$. Every class occurs. This gives the displayed bounds and signs directly by the 64-term sum (3). It contradicts the flow condition. There are no remaining places with $j>0$.

We have reached $L'=J$ with multiplier one in the rescaled identification. The resulting rational isogeny identification is an integral polarized isomorphism, proving the additional maximal-order assertion. This argument tests actual conjugates at the two cusps, not the expectation that a generic Hecke translate misses the Torelli locus.

## 7. A nonmaximal-order check and explicit geometric consequences

### All isogenies from $A$ of degree less than 64

For an actual isogeny $f:A\to B$ to a ppav let $u$ represent $f^*\Theta_B$ relative to $\Theta$. Then $u\in O$ is totally positive and $(\deg f)^2=\deg u=N_{E/\mathbf Q}(u)^4$. Its kernel contains $\ker f$. Whenever $\mathbf Z\to O/uO$ is onto, every such subgroup of $A[u]$ is $O$-stable. Thus $O$ descends to $B$ and the maximal-order result applies. This includes prime norm. Below norm 8 the only additional case besides a unit is norm 4: 3 is inert, 7 has no residue-degree-one place, and 2 is totally ramified. In norm 4, after a unit change we have $u=\pi^2$. The kernel need **not** be $O$-stable.

Here is a separate argument for this case. We have $J\subset L'\subset\pi^{-2}J$. Put $S=\pi^2 L'$ and $K=S/\pi^2 J$, a four-dimensional binary Lagrangian for
\[
    (x,y)\longmapsto 2\operatorname{Tr}\big(\psi(x,y)/(\pi^2d)\big)\bmod2.
\]
Indeed the form is perfect by duality and the kernel has order 16. Write elements of $J/\pi^2J$ as $x+\pi y$ over the four-dimensional binary symplectic space $V_0$. If $A_0$ is the leading image of $K$, then $K\cap\pi V_0=\pi A_0^\perp$: the mixed pairing is the binary symplectic form since $\operatorname{Tr}(2/(\pi d))\equiv1\bmod2$. If $A_0=0$ the rescaled lattice is just $J$ (namely $L'=\pi^{-1}J$ with multiplier $\pi^2$). Otherwise define $s(x)=\langle x,y\rangle$ on $A_0$ using any lift $x+\pi y\in K$; it is well defined, and linear on isotropic subspaces of $A_0$ by the displayed Lagrangian condition.

We claim that a translate of the second cusp plane $W$ can be made to intersect $K$ in dimension exactly one modulo $\pi^2$. Moving $W$ instead of $K$ is equivalent by inversion. By §5 its binary plane $P$ is arbitrary, its first-order functional can be any nonzero linear form on $P$, and with this functional fixed the alternating part of the first-order graph is arbitrary. In particular a prescribed lift of a single nonzero $x\in P$ can be included when its $\sigma$ value agrees: this imposes just the two entries of one graph column with the diagonal entry already correct.

* If $\dim A_0=1$, choose $P$ disjoint from $A_0$. Its intersection with $A_0^\perp$ is a line; only that top-layer intersection occurs.
* In dimension two take $P$ meeting $A_0$ in one line $\langle x\rangle$ (extend $x$ with a vector of $x^\perp$ outside $A_0$). Then $P\cap A_0^\perp$ is also a line. Choose the functional different from $s$ at $x$ to prevent a lower lift.
* In dimension three choose $x\in A_0\setminus A_0^\perp$ and $P$ through $x$ not contained in $A_0$; this is possible since $x^\perp\ne A_0$. Then $P\cap A_0^\perp=0$. Include one prescribed lift of $x$ from $K$ by the preceding observation.
* In dimension four choose $P$ on which $s$ is nonzero if there is one, and any $P$ otherwise. If nonzero choose $x$ with $s(x)=1$ and a nonzero linear functional agreeing at $x$ but different from $s|_P$. If zero choose a nonzero functional with $x$ in its kernel. Include the lift of $x$ from $K$. There is no top intersection and no second independent leading intersection.

For the resulting conjugate, $\operatorname{pr}_Y S$ has index two in $D_2$ and contains $\pi^2D_2$. This follows by counting the projected binary dimensions, $4-1=3$ out of 4. In the basis (1) it is the hyperplane of a nonzero $w\in\ker(P_2^2\bmod2)$. **The multiplier here is not 1:** (2) on this projected $S$ uses $\pi^{-2}h_2$, since we multiplied the lattice by $\pi^2$. All fifteen hyperplanes violate (3) for this form. A short exact certificate follows. Take $k$ the first index with $w_k=1$ and rows $e_i+w_i e_k$ of $B_w$; they form a basis of the hyperplane lattice (the $k$th row is $2e_k$). The integral test matrix is $4B_wP_2^{-2}B_w^t$, a positive scalar multiple of the required form. The recurrence of §4 with bound 16 gives maximum 16 in every case and $F_Q(j)=32$ for these witnesses:

~~~
000011:12   001100:3   001111:3   010101:12   010110:12
011001:12   011010:12   100101:3   100110:3   101001:3
101010:3   110000:15   110011:15   111100:15   111111:15
~~~

This proves the degree assertion without conflating $O/\pi^2$ with integer scalars. The test does not analyze arbitrary deeper non-$O$-stable kernels.

### Actual principally polarized quotients with no genus-six model

There is a concrete infinite supply. In $A[\pi^n]$ take any free Lagrangian direct summand of rank two over $O/\pi^n$, $n\ge1$. These exist by a symplectic basis of $J$ and are maximal isotropic for the commutator pairing of the polarization with multiplier $\pi^n$ (trace duality). The quotient is principal: equivalently enlarge $J$ by the corresponding lifts divided by $\pi^n$ and use $\pi^n\psi$, for which the enlarged lattice is perfect. The quotient maps $f_K$ and polarizations are algebraic after finite cover, by torsion and polarization descent or the polarized weight-one equivalence. The order $O$ acts on each quotient, hence it is its full endomorphism ring. If two quotients for exponents $m\ge n$ were ppav-isomorphic, comparing the maps up to rational isogeny would give a scalar $e\in E^\times$ with $e^2=\pi^{m-n}$. Odd difference is impossible; for positive even difference the larger kernel would contain $A[\pi]$, contrary to being a rank-two direct summand. For equal exponent $e=\pm1$, so the kernels coincide. The same argument with $n=0$ excludes $A$ itself. For $n=1$ the number is 15: there are $15\cdot6$ ordered independent orthogonal pairs, six bases per Lagrangian. None of these quotients is a smooth Jacobian by §§3–6. The family statements also give the very general complex-fibre statements by countability of finite-type spaces parametrizing curve models, isogenies and identifications: a dominating component would give the geometric generic data after a finite extension.

Here is a curve-degree consequence, not just a dimension count. On any such quotient $B$ take an integral curve with normalization $C$ and induced homomorphism $F:J(C)\to B$. Simplicity gives surjectivity. Write $v=FF^\dagger\in O$ for the positive symmetric endomorphism using the two principal polarizations. Then
\[
       \deg_C\Theta_B=\tfrac12\operatorname{Tr}_{H_1}(F^\dagger F)
                     =2\operatorname{Tr}_{E/\mathbf Q}(v).
\]
The first equality is integration of the pulled-back alternating form on a symplectic homology basis of $C$: each handle contributes its value on the two basis vectors, twice that sum being the trace. For the second use cyclicity and rank four over $E$. The trace of a totally positive integer $v$ is at least three by AM–GM. If it is rational, $v$ is a positive integer. Otherwise it has degree three and discriminant at least 148, whereas three positive numbers of sum $s$ have squared Vandermonde at most $s^6/108$: subtract their minimum and maximize $[y z(y-z)]^2$ at $y+z\le s$, using $yz\le(y+z)^2/4$. Since $5^6/108<148$, traces four and five are impossible. Trace three gives $v=1$, so $F^\dagger$ embeds $B$ as a principal direct factor of $J(C)$ (the integral self-adjoint projector is $F^\dagger F$). A smooth Jacobian has irreducible theta divisor by the image of $\operatorname{Sym}^{g-1} C$, so it has no nontrivial principal product splitting. Thus $J(C)=B$, already excluded. Every such curve therefore has theta-degree at least 12. On $A$ itself the same argument shows that a smaller degree would force a degree-six Abel–Jacobi curve and a nonhyperelliptic Jacobian description.

**Scope.** The seven widths prove an actual integral statement and give a restrictive stable-curve test. They do not by themselves produce the off-diagonal limits of the particular unshifted family, and the argument above does not assume those constants are generic. It uses the impossibility of satisfying (4) for *all forced conjugate shifts* of an isogenous family. The maximal-order restriction matters because a rational isogeny identifies the endomorphism algebras but not necessarily their orders. Nothing here asserts that no higher-genus Jacobian contains this sixfold as a factor, or that a new Hodge cycle is supplied by a hypothetical curve.

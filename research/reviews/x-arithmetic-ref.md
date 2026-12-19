# X · Elliptic branch arithmetic and the absence of repeated sums in IX.150

## 1. Verdict and hypotheses

[IX.151 §§1–3](../proofs/ix-elliptic-pencils.md) are valid, with the separate no-three-pairs assumption in §3. In fact **all fifteen unordered pair sums are distinct in IX.150**. This stronger conclusion uses the integral monodromy at two, not just the branch permutation group. In particular no translate block occurs there. Under the abstract assumptions the sharp possibilities are fifteen or twelve distinct sums; in the latter case nine edges are single. Without the no-three-pairs assumption even connectivity can fail.

Here $k=\mathbf C(s)$, $B/k$ has a rational origin, $L=k(B[2])$ has group $G=S_3$, and $h_i$ are the nonzero two-torsion points. Put $K_i=L^{G_i}$ for the stabilizer of $h_i$. The six distinct points are two equivariant triples $a_i,b_i$, and the three $D_i=a_i+b_i$ are distinct. These are the **abstract assumptions**; write (N) for the additional assertion that no three disjoint pairs have equal sum. Sections 2 and 5 below concern the **actual example**, using the threefold lattice of [IX.150 §3](../proofs/ix-bitangent-return.md) and the normalized incidence and descent of [IX.150d §§2–5](ix-theta-adjacent-ref.md). The conclusion in §5 is not needed to prove IX.151.

## 2. Recovering the labels, the fields and (N) in IX.150

Use $A=JD$ of IX.150d, a sign twist of the principally polarized threefold $F$, and let $P\subset JC$ be the Prym of $\tau:C\to B$ with deck involution $\sigma$. Write $\Lambda$ for the integral lattice of $A$ (to avoid calling it $L$), $M=\Lambda/2\Lambda$, $U=\pi^2 M$. We take from the normalized construction the incidence $I:A\to P$ with kernel $U$, $I^\dagger I=2$, and the centered map $f_0:C\to A$ inducing $I^\dagger$. The ramification points occur in three blocks of two, the two points in each block mapping to the same $h\in U\setminus0$ under $f_0$. This is a statement about points on the normalization. The two cross-pair orbits for a $2,2$ fibre, or the length-four and length-two orbits for a $4$ fibre, are both fixed by complement, and residual descent preserves the block label.

**Origin and elliptic two-torsion.** Write $\tau_*\mathcal O_C=\mathcal O_B\oplus\eta^{-1}$, $\deg\eta=3$. Pull a line bundle representing $2\Theta_A$ (from the Poincaré bundle and the polarization) back by $t f_0$. Its degree is $4\operatorname{Tr}_{E/\mathbf Q}(t^2)=28$: for one theta class the degree is half the rational trace of $vv^\dagger$, by evaluating a symplectic basis sum on the source, and here $v=t I^\dagger$, $vv^\dagger=2t^2$. Norm to $B$ preserves degree; tensoring by $\eta^{-9}$ gives a rational degree-one bundle and Riemann–Roch gives a rational origin. We can identify $B$ with $JB$.

Pullback on $JB$ is injective: a nonzero kernel element would be two-torsion by norm and force the ramified double cover to factor through an étale double cover. Dually the norm kernel is connected. Orthogonality thus gives $\ker\lambda_P=P\cap\tau^*JB=\tau^*JB[2]$. Identifying $P$ with $A$ by factoring $I$ through multiplication by $\pi$ gives $I=\pi$ onto $P$, $\lambda_P=\lambda_A\mu$ with $\mu=2/\pi^2$ generating $(\pi)$. Hence $B[2]\simeq U$ equivariantly. The first two shears induce distinct transvections on $U$, the third acts trivially there. This is the full $S_3$ on $U\setminus0$.

**The action inside a block.** There is a symplectic identification
\[
 V=P[2]/\ker\lambda_P=M/U\simeq
 \{\text{even subsets of the six branch points}\}/\text{complement}.
\]
For a subset $Z$ take the corresponding sum of ramification points minus $\tau^*N$, $2N\sim\sum_{z\in Z}z$. This has zero norm and is killed by two. Choices differ by $\tau^*JB[2]$, addition is symmetric difference, and the full set is zero by the ramification bundle $\tau^*\eta$. If the ramification subdivisor is a pullback in line bundle class, its natural deck linearization has fixed-point signs constant up to one global sign: any two linearizations differ by a character, while pullback has trivial signs. Its actual signs are negative precisely at the chosen points, so the subset is empty or full. Dimensions now give bijectivity. The induced alternating pairing is intersection size modulo two: for a pair, lift an arc between its endpoints and subtract the other lift. Half this anti-cycle represents the indicated class, since one lift minus half the transfer subtracts a half-class downstairs (use a difference of endpoints, equivalent to the sum after changing $N$). Interior intersections of two arcs lift twice and a common endpoint contributes once for distinct tangent directions. This computes the form of the restricted principal polarization on a complex fibre, hence also on the finite generic system. Pair classes distinguish all two-element subsets, so the action is faithful.

On $M/U$ the third shear dies and the first two are involutions with product of order dividing three. Reduction further to $M/\pi M$ gives the full $S_3$, with the same action as on $U$ by multiplication by $\pi^2$. The branch group therefore maps isomorphically onto the block group. A transposition lifting a block transposition is either a product of two swaps or of three. Three swaps would give $(v,T_1v)=0$ for every subset class, by counting in swapped pairs. But choose $z$ with $\psi(w_1,z)=1$ locally at two. The form on $V$ gives
\[
 (\bar z,T_1\bar z)=\operatorname{Tr}(\mu/d_0)\bmod2=1.
\]
Indeed $\mu=2-7t+3t^2=15-7(1+t)-3(2-t^2)$ and the trace basis $1,1+t,2-t^2$ is orthonormal for $\operatorname{Tr}(xy/d_0)$. Thus the fixed block is fixed pointwise. Transporting either point of one block gives a whole orbit of three, and the other gives the second. Each point and its ramification lift have field **exactly** $K_i$, since their stabilizers are precisely $G_i$. The common splitting field is $L$. Deck twists do not alter the ramification scheme or the quotient, and signs on $A$ disappear on $M$.

**Rationality.** The permutations on the three labels around the three finite punctures and infinity are $2\,1,2\,1,1^3,3$. No additional inertia appears since the action factors through the indicated smooth threefold two-torsion system before any sign twist. Thus $2g(K_i)-2=-6+1+1+2=-2$. Total ramification over infinity and two distinct simple finite critical values give the cubic polynomial $u^3-3u$ after affine changes. Even $L$ is rational here: its regular cover has $2g(L)-2=-12+3+3+4=-2$. These are properties of this inertia tuple, not of an abstract $S_3$ extension.

**Three equal sums.** Such pairs would exhaust the branch divisor, with common class $S\in\operatorname{Pic}^2 B$ satisfying $3S=2\eta$. The involution $\alpha(p)=S-p$ preserves the branch and $\alpha^*\eta=3S-\eta=\eta$. It lifts geometrically to $C$ by taking a square root of the scalar relating the branch sections. Its lift commutes with $\sigma$ and preserves the polarized Prym; in the totally real endomorphism field Rosati is identity, so this action is $\pm1$. Composing with $\sigma$ if necessary gives a nonidentity automorphism fixing the three anti differentials. Its finite cyclic quotient has genus at least three, contrary to $6\ge 2(2\cdot3-2)$. This proves (N). Equality of two $D_i$ would by equivariance give equality of all three, so they are distinct.

## 3. Arithmetic over the abstract splitting field

**Two-primary torsion.** If a point of order four belonged to $B(L)$, its conjugates would double onto all three nonzero labels. Two independent reductions generate $B[4]$ over $\mathbf Z/4$, so all four-torsion would be defined over $L$. The Weil pairing puts the action in $\mathrm{SL}_2(\mathbf Z/4)$ since the roots of unity are constant. For the image $g$ of a transposition, Cayley–Hamilton gives $2I=\operatorname{tr}(g)g$. Reduction forces even trace; trace zero modulo four is impossible, and trace two forces $g\equiv I\pmod2$. This contradicts the binary action. Hence the two-primary part is exactly $B[2]$.

**Odd torsion, including every three-power layer.** For any odd $p$ and $e\ge1$ let $H=B(L)[p^e]$. If $H[p]=0$ then $H=0$. In dimension one the restriction to $H[p]$ is by a character (and $H$ is cyclic). In dimension two this is all of $B[p]$; an involution is semisimple with determinant one by the Weil pairing, hence scalar $+1$ or $-1$. In either nonzero case the transpositions act on $H[p]$ by the same sign $\epsilon$ by conjugacy. For each transposition $g$, the projector $(1-\epsilon g)/2$ on $H$ has zero image on $H[p]$. Its image must be zero: otherwise that summand has nonzero $p$-torsion. Thus $g=\epsilon$ on $H$, with no assumption that the two elementary divisors of $H$ agree. This works unchanged at $p=3$, where the filtration argument for an operator of order three would not suffice. In particular $A_3$ fixes all odd torsion.

**Actual torsion versus affine differences.** In a triple $x_i$ of distinct torsion points the odd parts coincide by $A_3$ transitivity and are rational. The two-parts must be $h_i$, since $G_i$ fixes only $0,h_i$ and a zero would make the triple constant. Two such triples would give constant $D_i$. Thus for each $i$ at least one of $a_i,b_i$ is nontorsion, necessarily of exact field $K_i$.

More precisely suppose only that the differences within one triple are torsion. Index cyclically and put $\rho=(123)$. Their two-parts have the form $\lambda(h_i-h_j)$ with one $\lambda\in\mathbf F_2$: the pair stabilizer fixes the two-part of a difference since it negates it, and its only nonzero fixed vector is the remaining label. The odd parts of $x_{\rho i}-x_i$ are all the same $t_x$, by $A_3$ invariance, and telescoping gives $3t_x=0$. A transposition reverses the cycle so acts on $t_x$ by negation. In particular
\[
 x_{\rho i}-x_i=\lambda(h_{\rho i}-h_i)+t_x.
\]
A nonzero $t_x$ is possible: invariance of a *difference* is not a fixed-point assertion for an affine action. If differences are torsion, their common order $d$ is $2,3$ or $6$; $nx_i$ then has exact field $k$ for $d\mid n$ and $K_i$ otherwise. For nontorsion differences all nonzero multiples have exact field $K_i$. These assertions follow from the stabilizer of the multiple, which either fixes just the label or all three. They concern sections, not minimal fields of moduli of the resulting curves.

**Rank.** Map the rational permutation representation to $B(L)\otimes\mathbf Q$ by the orbit of a nontorsion $x_i$. Its trivial line survives exactly when the trace $T=\sum x_i\in B(k)$ is nontorsion; the standard plane survives exactly when differences are nontorsion, by irreducibility. At least one survives. In the second case $3x_i-T\in B(K_i)$ spans the fixed line of $G_i$ in that plane, and the plane has no $G$-invariants. Consequently rank grows over $k$ by at least one in $K_i$ and two in $L$ in this case, whether or not the trace survives. Otherwise the trace gives positive rank already over $k$. These statements use rational rank; finite-extension invariants commute with tensoring with $\mathbf Q$ by averaging. If both triples have torsion differences then at least one $t_x$ is nonzero, since otherwise both have $\lambda=1$ and the diagonal sums coincide. No general absence of this sign three-torsion is needed.

## 4. Complete abstract collision classification under (N)

For $\{i,j,l\}=\{1,2,3\}$ write $A_i=a_j+a_l$, $B_i=b_j+b_l$, $D_i=a_i+b_i$, $X_{ij}=a_i+b_j$ for $i\ne j$, also using the notation for the corresponding edges. Equal sums of different edges force disjointness by cancellation. By (N) an edge has at most one competitor, and then their stabilizers coincide by uniqueness in both directions.

The $X$ edges have trivial stabilizer, the other three kinds stabilizer $G_i$. Thus a competitor of $X_{ij}$ is $X_{ji},X_{jl}$ or $X_{li}$. Either of the last two yields three equal edges by cyclic permutation. The first gives $b_i-a_i=b_j-a_j$ and hence $b_i=a_i+c$ with $0\ne c\in B(k)$ for all labels. Conversely this translation gives all three reversed-edge equalities. Without a translation the six $X$ edges are single and form a hexagon.

Among $A_i,B_i,D_i$ the first two cannot compete: equality for all labels gives $b_i-a_i=\sum b_j-\sum a_j=c$ constant, then $2c=0$, impossible since $B(k)[2]=0$ and the points are distinct. Equality $A_i=D_i$ is exactly $b_i=\sum a_j-2a_i$ for every $i$; $B_i=D_i$ is its reversal. Neither is possible in the translate case. Indeed one would get $\sum a_j-3a_i=\pm c$ for all $i$, so all differences are killed by three. The cyclic successive differences then coincide by §3, whence the two differences from a fixed point are opposite and $\sum a_j=3a_i$, a contradiction. In particular in the translate case the two triangles and the diagonal matching are single, again connected.

Therefore either all fifteen sums are different, or exactly three values occur twice and nine once. The three double values, if present, are one orbit with stabilizers $G_i$ (for the reversed $X$ edges use the omitted index). Each double pair of edges **completed by the remaining pair** partitions the six points with exactly one diagonal edge $D_i$. The field of each single sum is its edge field, $L$ for $X_{ij}$ and $K_i$ for $A_i,B_i,D_i$. A double sum has field $K_i$. In particular no rational sum occurs. For a finite set of these distinct targets, no translation by $mP$ for nontorsion $P$ and $m\ne0$ can permute it, even if some individual targets are translates of others: a cycle would kill a nonzero multiple of $P$.

## 5. The actual integral obstruction to a double value

Suppose a double value exists in IX.150. We work over its field $K_i$, or further over $L$; in the following lattice argument the latter already suffices. All geometry refers to generic curves. Identify $P=A$ as in §2.

**The forced hyperelliptic target and its kernel.** Take the lower pencil at that value, with exactly two paired fibres. In the bigonal construction of [IX.150b §9](ix-cubic-bitangent-ref.md) normalize the four choices of one lift on each side, obtaining $Y$, and quotient by simultaneous reversal $\delta$ to obtain $Z$. There are two remaining unpaired branch points. An ordinary unpaired point gives a one-side flip and conjugation by a side exchange gives the other flip; if both are common branches, a common branch gives a four-cycle. Either proves geometric connectedness. The ramification defects on choices and on complement classes are $(2,1)$ at an ordinary unpaired point, $(1,0)$ at a lower branch alone, $(3,1)$ at a common branch and $(2,0)$ at a paired fibre (both sides flip). Thus with $c$ common branches the totals are $2(2-c)+(4-c)+3c+4=12$ and $2$, giving $g(Y)=3,g(Z)=0$. In particular $Y$ is hyperelliptic.

Let $J:JC\to JY$ be membership. On ordinary fibres counting common choices gives $J^\dagger J=1-\sigma$ after removing an all-ones term through the parameter line. It kills $\tau^*JB$ by positivity, and $j=J|_P$ is an isogeny with $j^*\lambda_Y=2\lambda_P$. The kernel $H$ has size $2^3\cdot2=16$, is killed by two since $J^\dagger J|_P=2$, and contains $U=\tau^*JB[2]$. Each colliding pair represents an element of $W=H/U\subset V$. Indeed for the two ramification points over a paired fibre, membership sends each to the same sum of the two points of $Y$ over that value. Locally the choices normalize $y_1^2=y_2^2=t$ after absorbing units; on the two branches $y_1=\pm y_2$ the projection to either ramified side has degree one locally. The difference of the two ramification points is therefore killed, and changing to the norm-zero pair representative adds only a pullback from $JB$. The two pair classes are distinct nonzero vectors, hence span $W$; their sum represents the remaining pair by complementation. Thus $W$ is exactly the plane of that partition, isotropic by disjointness.

**Position of this plane.** The diagonal classes lie in $\pi M/U$: the centered map sends both ramification points in one block to the same $h$, and $I^\dagger$ kills the base pullback. On $P=A$ this adjoint is $2/\pi$, whose kernel on $M$ is $\pi M$. The three distinct diagonal classes exhaust the nonzero elements of $\pi M/U$. By §4, $W$ meets this plane in precisely one line.

Put $\mathcal O=O\otimes\mathbf Z_2$, a DVR with $2\mathcal O=\pi^3\mathcal O$, residue $\mathbf F_2$, and let $e_1=w_1$, $e_2=w_2/a$, $a=\psi(w_1,w_2)$ a unit, so $\psi(e_1,e_2)=1$. By conjugating the double value among its orbit we can take the diagonal line to be the one fixed by $T_1$, generated by $\pi e_1$ in $V=(\mathcal O/\pi^2)^2$. Write $\ell(z)=\operatorname{Tr}(z/d_0)\bmod2$; $\ell(\pi^2)=1$ by perfect trace duality, since multiplication by $\pi^2$ sees only the residue field. Orthogonality of $(x,y)\in W$ to $\pi e_1$ means $\ell(\mu\pi y)=0$, hence $y\equiv0\pmod\pi$. A vector outside $\pi V$ has first coordinate a unit, and adding $\pi e_1$ if needed yields
\[
 W=\langle f_1,\pi f_1\rangle_{\mathbf F_2},\qquad f_1=e_1+\epsilon\pi e_2,\qquad \epsilon\in\{0,1\}.
\]
Thus the inverse image of $H$ in $\Lambda_2=\Lambda\otimes\mathbf Z_2$ is $\widetilde H=\mathcal O f_1+\mathcal O\pi^2 e_2$. Under $j$ the lattice of $JY$ corresponds to $\frac12\widetilde H$; scaling by two identifies it with $\widetilde H$, with polarization form $\pm\operatorname{Tr}(\pi^{-2}\psi/d_0)$ since $2\mu/4=\pi^{-2}$. In the basis $f_1,\pi^2e_2$ its binary pairing is therefore $\ell(\det)$ on $(\mathcal O/2)^2$.

**Two forced shears on the new lattice.** Write $w_3=\pi(xe_1+ye_2)$. The three matrices in the original basis are
\[
 T_1=\begin{pmatrix}1&-1\\0&1\end{pmatrix},\quad
 T_2=\begin{pmatrix}1&0\\a^2&1\end{pmatrix},\quad
 T_3=\begin{pmatrix}1+\pi^2xy&-\pi^2x^2\\\pi^2 y^2&1-\pi^2xy\end{pmatrix}.
\]
Use the untwisted operators; signs of twists have no effect on any lattice modulo two. Since $T_3T_2T_1$ has trace $-1$ by the order-three polynomial and determinant one,
\[
 a^2+\pi^2(a^2x^2+y^2-a^2xy)=3.
\]
Write $a=1+\pi r$. Subtract one, divide by $\pi^2$ and reduce modulo $\pi^2$; the term $2r/\pi$ vanishes. In $\mathcal O/\pi^2=\mathbf F_2[\pi]/(\pi^2)$ this gives
\[
 r^2+x^2+y^2-xy=2/\pi^2=\pi.
\]
Here the right side is the unique valuation-one residue. Since squares have no linear term, $x=x_0+x_1\pi$, $y=y_0+y_1\pi$ satisfy $x_0y_1+x_1y_0=1$. Thus **$x,y$ form an ordered binary basis of $\mathcal O/\pi^2$**. Modulo $\pi^2$ the first two matrices generate the constant $\mathrm{GL}_2(\mathbf F_2)$. Conjugating $T_3$ by words in them therefore realizes both direction vectors with
\[
 (x,y)\equiv(\pi,1),\quad(\pi,1+\pi)\pmod{\pi^2}.
\]
All such conjugates belong to monodromy on the splitting cover: $T_3$ is trivial on the labels and their kernel is normal. One can delete all additional bad fibres before lifting the loops, since deleting finitely many points preserves surjectivity on the original fundamental group.

In the basis $f_1,e_2$ the direction coordinates become $x'=x$, $y'=y-\epsilon\pi x$, with the same indicated residues. In the basis $f_1,\pi^2 e_2$ the conjugate matrix is
\[
 \begin{pmatrix}1+\pi^2x'y'&-\pi^4(x')^2\\(y')^2&1-\pi^2x'y'\end{pmatrix}.
\]
Modulo two these give lower shears $(X,Y)\mapsto(X,Y+vX)$ for $v=1$ and $1+\pi^2$, hence also $v=\pi^2$ by composition. This uses $x'\in\pi\mathcal O$ and the fact that changing $y'$ by $\pi^2$ does not change its square modulo $\pi^3$.

**Contradiction.** A genus-three hyperelliptic Jacobian over this field has an invariant quadratic refinement of its binary pairing: the unique hyperelliptic pencil class $\kappa$ is a theta characteristic since $2\kappa=K_Y$, and $q(z)=h^0(\kappa+z)+h^0(\kappa)\bmod2$ refines the Weil pairing by the [Riemann–Mumford relation](https://www.numdam.org/articles/10.24033/asens.1209/). Invariance requires only the geometric class, not a rational divisor of degree one on $Z$. But invariance under a shear of parameter $v$ forces
\[
 q(0,vX)=\ell(vX^2)
\]
by applying it to $(X,0)$. Taking $(v,X)=(1,\pi^2)$ gives $q(0,\pi^2)=0$, while $(\pi^2,1)$ gives $q(0,\pi^2)=1$. This contradiction excludes every double value. The actual single graph is $K_6$; its nine within-triple or diagonal sums have their respective cubic fields and its six off-diagonal mixed sums have field $L$.

## 6. Explicit limits of the abstract argument

Here is an elliptic example demonstrating the affine exception and the different graph possibilities. It does not have the integral Prym hypotheses of §5. Over $k=\mathbf C(s)$ set
\[
 m=4-2s,\qquad d=4(s^2+1)/m^3,\qquad g(r)=r^2(1-2r).
\]
Let $r_i$ be the roots of $g(r)=d$. There is no rational root: since both rational maps $g,d$ have degree three, a root would express $d$ as $g$ after a Möbius change, impossible since $d$ has three simple zeros and $g$ has a double zero. The discriminant is proportional to $d(1-27d)$, nonsquare at a simple zero of $d$. Hence the group is $S_3$.

Take the plane cubic $X_1X_2X_3=d(X_1+X_2+X_3)^3$ with flex origin $[0:1:-1]$. It is smooth: the three points at infinity are smooth and an affine singularity in $\sum X_i=1$ would force all three coordinates equal, $d=1/27$. Swapping the last two coordinates is inversion (a nonidentity involution fixing the origin). Cyclic permutation is fixed-point-free: its projective eigenlines are the equal-coordinate point and two points at infinity with all coordinates nonzero, none on this cubic. Thus it is translation by a nonzero three-torsion point, since any elliptic automorphism with nonidentity linear part has a fixed point by surjectivity of the difference isogeny. The three nonzero two-torsion points are $(1-2r_i,r_i,r_i)$. Twist the cubic by inversion via the sign character of the splitting extension, calling the result $B$. This leaves the binary module and the origin unchanged.

In the untwisted coordinates over $L$ consider the point with entries $F(r_i)$, where $F(r)=sr+mr^2$. Indeed $\sum r_i=1/2$, $\sum_{i<j}r_i r_j=0$, $\prod r_i=-d/2$, so
\[
 \sum F(r_i)=s/2+m/4=1,\qquad
 \prod F(r_i)=(-d/2)(s^3+ms^2/2-m^3d/2)=d.
\]
The entries are distinct: equality of two would give $s+m(r_i+r_j)=0$, making the third root rational. On the twisted curve the transposition $(23)$ fixes the point, since the coordinate swap is canceled by inversion. The three-cycle acts by cyclic coordinate permutation. Call the resulting orbit $x_i$ with $x_1$ the displayed point. Its successive differences are a common nonzero point of order three. By §3 these are nontorsion $x_i$; put $R=3x_i\in B(k)$, independent of $i$ and nontorsion. In particular $x_j+x_l=2x_i$ for distinct labels.

The following choices use the same $h_i$ and all have six distinct points and distinct $D_i$:

* $a_i=2x_i$, $b_i=h_i$: all fifteen sums are distinct. The two triangle lists and the mixed list have different images modulo torsion; the mixed sums distinguish both indices by their odd and even differences. Only one triple is nontorsion, and the two orbits span just a rational line after tensoring with $\mathbf Q$. This does not compute the rank of the entire Mordell–Weil group.
* $a_i=x_i+h_i$, $b_i=a_i+2R$: the reversed mixed pairs coincide. The two triangles and the mixed list are separated modulo torsion. In the mixed list the odd part of the differences compares $x_i+x_j$, while the binary part compares $h_i+h_j$; the latter separates diagonal from off-diagonal and determines an off-diagonal unordered pair. Thus (N) holds and there are twelve distinct sums.
* $a_i=x_i+h_i$, $b_i=x_i$: here $A_i=D_i=2x_i+h_i$, $B_i=2x_i$, $X_{jl}=2x_i+h_j$ for the remaining $i$. For fixed $i$ the four binary shifts $0,h_i,h_j,h_l$ are distinct, and different $i$ are distinguished by odd differences. This realizes the other double-value pattern under (N).
* $a_i=x_i$, $b_i=x_i+2R$: now $D_i=X_{jl}=X_{lj}=2x_i+2R$ for the remaining $i$. Both triangles are single and separated from each other and the mixed sums modulo torsion. The single graph is disconnected. This shows exactly why (N) is substantive.

All four branch divisors admit double covers over $k$: their group sums are respectively $2R,8R,2R,8R$, so their degree-six classes have rational degree-three halves using the origin. Choosing a square-root bundle and the branch section gives smooth connected genus-four covers. Finally rationality of $K_i$ is not formal even under (N): pull the first example back by a rational degree-two map branched away from the finite branch locus of the splitting cover. Its quadratic field is disjoint from $L$ by ramification; the cubic cover stays connected and its total defect doubles from at least four to at least eight. Riemann–Hurwitz gives genus at least two, with all point equalities and inequalities preserved.

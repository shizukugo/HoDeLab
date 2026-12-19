# The degree-two Kummer adjoint: derived restriction, exceptional sections and first jets

**Verdict on [the adjoint note](../proofs/ix-kummer-adjoint.md), §§1–2.** The trace-free vanishing holds for the entire two anti-invariant lattices, not just for differences of integral exceptional divisors. There are no extra moving-to-moving first extensions. One can simplify the argument with negative exponents: when neither side has a section, *any nonzero boundary section already forces both negative schemes to be reduced*. A first-order calculation then suffices. With two sets of positive poles the decisive translation lift can be taken directly from the dual isogeny; no choice of a square root of a translation character is needed.

I also obtain a splitting in the derived category, not just the individual direct-image sheaves. In particular, the extra degree-zero endomorphisms of the eight exceptional **fibres of the family** are real, although the degree-zero direct image of the trace-free bundle is zero. These eight points are not on the exceptional curves.

## 1. Setup and statement

Use the normalized line and the positive simultaneous-inversion linearization at the origin of [IX.50, §§1–2](../proofs/ix-kummer-seed.md). Thus $A,B$ are the two abelian surfaces, $f:B\to\widehat A$ is the degree-two isogeny, $g=\widehat f:A\to\widehat B$, and
$$
 P(x,y)=\mathcal P_A(x,f(y))=\mathcal P_B(y,g(x))
$$
as rigidified families. Write $\ker g=\{0,\alpha\}$ and $\ker f=\{0,\gamma\}$. The signs at $(a,b)\in A[2]\times B[2]$ are $H_{ab}=\langle a,f(b)\rangle_2$: on $A\times b$ this is the character of the flat line evaluated on twice a lift of $a$. Equivalently use $g(a)$ on the other side. The two radicals are the indicated kernels, by perfectness of the order-two pairing. In particular the two radical rows and two radical columns are entirely positive.

Write $p_A:\widetilde A\to A$ for the blowup of $A[2]$, $q_A:\widetilde A\to X$ for the double quotient, $E_a$ for the upstairs exceptional curves, $e_a$ for their images, $E=\sum E_a$. Use $p_B,q_B,Y,F_b,f_b,F$ on the second side. Thus $q_A^*e_a=2E_a$, $E_a^2=-1$, $e_a^2=-2$. Write $p,q$ for the product maps, $\pi_X,\pi_Y$ for the two K3 projections, $\iota$ for simultaneous inversion and
$$
 V=(q_*p^*P)^{\iota},\qquad R=\ker(\operatorname{tr}:\mathcal End V\to\mathcal O).
$$
The rank of $V$ is two: the cover is finite flat, the projector splits, and there are two simultaneous-inversion orbits on a free fibre. On $X,Y$ the induced radical translations are $\tau_X,\tau_Y$, with fixed schemes $Z_X,Z_Y$. Their integral negative eigenspaces $K_X,K_Y$ are the anti-invariant lattices of the question: translations fix the torus summands and exchange the exceptional curves in pairs. The ample classes used below are invariant, for example the small matched perturbations in IX.50. Coherent cohomology is over $\mathbf C$.

For all lines $L,N$ with $c_1(L)\in K_X$, $c_1(N)\in K_Y$ I obtain
$$
\begin{split}
 R\pi_{X*}R&\simeq T_X[-1]\oplus\mathcal O_{Z_X}[-2],\qquad
 R\pi_{Y*}R\simeq T_Y[-1]\oplus\mathcal O_{Z_Y}[-2],\\
 H^i(X\times Y,R\otimes(L\boxtimes N))&=0\qquad (i=0,1,3,4).                 \tag{1}
\end{split}
$$
The splittings need not be taken as canonical. When **both** twists are nontrivial the vanishing in these four degrees holds for $\mathcal End V$ itself.

## 2. Kernel adjunction and the derived diagonal

Here are the sign and family checks for [the joined geometric review, §3](ix-joined-geo-ref.md). Let $G=\langle-1\rangle$ and denote the two McKay operations by
$$
 D_A=Rp_{A*}q_A^*,\qquad U_B=(q_{B*}Lp_B^*(-))^G .
$$
$D_A:D^b(X)\to D^b_G(A)$ is the [Bridgeland–King–Reid equivalence, Theorem 1.2](https://arxiv.org/pdf/math/9908027#page=4): inversion preserves the volume form, the resolution is a surface, and the universal orbit cluster is the blowup with the tangent-line doubled points at the nodes. The same holds for $D_B$. The right adjoint of $D_B$ inserts $\omega_{p_B}=\mathcal O(F)$ before taking $q_{B*}$ and invariants in $U_B$. For $\ell_Y=\mathcal O_Y(\tfrac12\sum f_b)$ one has $q_B^*\ell_Y=\mathcal O(F)$ as ordinary lines, by the branch line of the double cover. Equivariantly the natural divisor line is $q_B^*\ell_Y\otimes\mathrm{sgn}$, since a generator in the normal coordinate is odd. Thus $U_B$ too is an equivalence; dropping the relative canonical line without accounting for its character would not identify the right adjoint. Use $\ell_X$ similarly.

Let $\mathcal F$ be the normalized Poincaré equivalence on $A,\widehat A$ with simultaneous inversion. It gives an equivariant equivalence: the ordinary adjunction is equivariant, invariants on Hom are exact, and the underlying unit and counit are isomorphisms by [Mukai inversion](https://arxiv.org/html/1905.13287v1#S1). For the transform $S$ with kernel $V$ the factorization is
$$
 S=U_B f^*\mathcal F D_A .
$$
Indeed projection formula and flat base change in the two product projections pull the Poincaré line back along $p_A,p_B$ and $f$, with the equivariance on the first sheet carried along the transform to the second. Taking invariants at the end imposes **one simultaneous** invariance, not separate invariance on the two sheets. The transform with kernel $V^\vee$ has extra input and output twists $\ell_X,\ell_Y$, since $\det V=\ell_X^{-1}\boxtimes\ell_Y^{-1}$ (also checked below). These lines are translation invariant.

The only nonequivalence is the étale $f^*$ with right adjoint $f_*$. The two sheets of $B\times_{\widehat A}B$ give $f^*f_*=1\oplus t_\gamma^*$, and the two deck characters give $f_*f^*=1\oplus(-\otimes\mathcal P_\alpha)$ on $\widehat A$. The latter nontrivial flat line corresponds to the nonzero element of $\ker g$. Its inversion sign at zero is **positive**: inversion fixes both elements of the fibre $\{0,\gamma\}$. The Poincaré translation formula therefore identifies this tensor operation under $\mathcal F$ with $t_\alpha^*$, not translation followed by a sign twist. Indeed the rigidified translation identity is equivariant since the two linearizations agree at zero. The two blowup diagrams commute with the corresponding translations. This gives $S^RS=1\oplus\tau_X^*$ and $SS^R=1\oplus\tau_Y^*$; the extra determinant twists for the dual version cancel by invariance.

**Why this identifies the actual convolution.** The computation works with an auxiliary smooth projective base $T$ and the identity transform in that coordinate. For clarity, the equivalence steps remain equivalences there: their product adjunctions on exterior products are the original adjunctions tensored with an identity. Such products generate the bounded categories up to summands, also with $G$ on the other factor. In fact use negative powers of a linearized external ample line times finite-dimensional representations to surject onto successive coherent kernels by global generation. A sufficiently long finite truncation has the original sheaf as a summand since the intervening high Ext vanishes on the smooth projective product (take invariants in the equivariant case). The other product formulas are projection, base change and the same two sheets. Applying the relative identity with $T=X$ to $\mathcal O_{\Delta_X}$ now identifies the kernel itself:
$$
 Rp_{13*}\big(p_{12}^*V\otimes p_{32}^*V^\vee\big)[2]
 \simeq\mathcal O_{\Delta_X}\oplus\mathcal O_{\Gamma_{\tau_X}}            \tag{2}
$$
on $X\times X$, using $X\times Y\times X$ on the left. The shift is that of the right adjoint on a K3. Use $SS^R$ for the other surface.

For $\delta:X\hookrightarrow X\times X$ apply $L\delta^*[-2]$ to (2). Base change is Tor-independent since the product projection is smooth, and the input is locally free. The result is $R\pi_{X*}\mathcal End V$. For the diagonal term $D=L\delta^*\mathcal O_\Delta[-2]$, the conormal Koszul calculation gives $\mathcal H^{2-j}D=\Omega_X^j$, $0\le j\le2$. On the other graph the fixed points on the free cover satisfy $2x=\alpha$, sixteen solutions paired by inversion, none in $A[2]$. No exceptional curve is preserved. At each quotient fixed point the derivative is $-I$ (identify the translated sheet by inversion), so the graph meets the diagonal transversely. Thus the graph term is $\mathcal O_{Z_X}[-2]$ with $Z_X$ eight reduced points, without higher Tor in this graph intersection.

The scalar input $J=R\pi_{X*}\mathcal O=\mathcal O_X\oplus\mathcal O_X[-2]$ has inclusion $i$ and normalized-trace retraction $r$ in $D\oplus\mathcal O_{Z_X}[-2]$. The composite $r_D i_D$ through $D$ alone is an isomorphism on $\mathcal H^0,\mathcal H^2$, since a torsion sheaf cannot map nontrivially to the free degree-two sheaf of $J$. It is therefore invertible in the derived category. Split off $i_D J$ in $D$; its complement has only $\Omega_X^1$ in degree one. In the full sum $i$ is a graph over this copy of $J$, removable by a triangular automorphism. This proves the first splitting in (1), using the symplectic form $\Omega_X^1\simeq T_X$, and likewise on $Y$. It does not assume a splitting of a complex from its cohomology sheaves alone.

For example, at $x\in Z_X$ the derived fibre of the second summand is $(k_x\otimes^L_{\mathcal O_{X,x}}k_x)[-2]$. Hence the three dimensions of $H^*(Y,R|_{x\times Y})$ are $(1,4,1)$ there and $(0,2,0)$ elsewhere. For $\mathcal End V$ they are $(2,4,2)$ and $(1,2,1)$ respectively. Neither the zeroth direct image of $R$ nor the sheaf fibre of its first direct image alone computes these jumps.

If $N=\mathcal O$, the degree-one group in (1) is $H^0(T_X\otimes L)$ and degree zero is zero. The irreducible Ricci-flat holonomy of a K3 makes $T_X$ stable of slope zero; a parallel line splitting would give a product of flat curves on the simply connected cover. An invariant ample ray gives degree zero to the anti-invariant $L$, so the twisted tangent bundle remains stable of slope zero and has no section. This proves the one-axis assertions, including the untwisted case, and the same proof works for $L=\mathcal O$.

## 3. The whole integral anti-space and the quotient at the crossings

Assume henceforth that **both** lines are nontrivial. Write
$$
 q_A^*L=p_A^*C\big(\textstyle\sum m_a E_a\big),\qquad
 q_B^*N=p_B^*D\big(\textstyle\sum n_b F_b\big).
$$
Here $m_{a+\alpha}=-m_a$, $n_{b+\gamma}=-n_b$. In fact $c_1(L)=\tfrac12\sum m_a e_a$ rationally, with $m_a=-(c_1(L),e_a)\in\mathbf Z$, and similarly for $N$. The blowup Picard decomposition and vanishing torus class give $C\in\operatorname{Pic}^0(A)$; invariance under inversion gives $C^2=1$. Normalize its inversion lift at zero and write $\chi_C$ for its sign character on $A[2]$. The pullback from the smooth quotient has trivial stabilizers on every $E_a$, so for a single sign $\epsilon$ one has
$$
 (-1)^{m_a}=\epsilon\chi_C(a).                                      \tag{3}
$$
Indeed the normal generator of $\mathcal O(E_a)$ is odd and any two lifts on an invariant line differ by a character. Antisymmetry forces $\chi_C(\alpha)=1$. For $C\ne1$ the odd entries occupy an affine hyperplane; for $C=1$ the entries are either all even or all odd. In particular one must not impose evenness from $C=1$. All these statements have their identical $B$ versions.

Set
$$
 k_a=1+m_a,\quad l_b=1+n_b,\quad J_A=q_A^*L(E),\quad J_B=q_B^*N(F),\quad
 I=J_A\boxtimes J_B,\quad G_2=p^*P^2\otimes I .
$$
Call a side special when its $J$ has a section. On $A$, a nonzero section away from the centers extends to $C$ by depth two and so is a nonzero constant in a trivialization of $C$. It extends upstairs precisely if every $k_a\ge0$. By (3), antisymmetry and $L\ne\mathcal O$ this means **all** $m_a=\pm1$, with one of each sign per pair and $C=1$. Conversely such a line is $\ell_X(-\sum_{m_a=-1}e_a)$ and has exactly this property. Its square is $-8$, and $J_A=\mathcal O(2\sum_{a\in A_+}E_a)$ where $A_+$ consists of one representative per pair. The unique section up to scalar is nowhere zero on each $E_a$ for $a\in A_-$, the complementary representatives with $k_a=0$. Use $B_+,B_-$ similarly. An affine half-word with a **nontrivial flat part** is not special even if all its shifted exponents are nonnegative.

Evaluation on a sheet and on its first-variable inversion gives
$$
 q^*V\hookrightarrow p^*P\oplus p^*P^{-1}.
$$
It is generically invertible. At an exceptional crossing let $z,w$ be normal coordinates upstairs. A simultaneous eigentrivialization of $P$ exists by averaging a local frame with the appropriate sign. Over the quotient coordinates the invariants are generated by $1,zw$ at $H_{ab}=+1$, and $z,w$ at $H_{ab}=-1$. In suitable frames the columns are respectively
$$
 (1,1),\ (zw,-zw);\qquad (z,-z),\ (w,w).
$$
On a single branch the elementary divisors are $1,z$ or $1,w$. The determinant therefore gives $q^*\det V=\mathcal O(-E-F)$, proving the determinant formula used above since the K3 product has torsion-free Picard group and finite pullback is injective up to torsion. Using the rank-two wedge identification and multiplying the columns by $p^*P\otimes I$ gives
$$
 0\longrightarrow \mathcal H:=q^*V^\vee\otimes p^*P\otimes q^*(L\boxtimes N)
 \longrightarrow G_2\oplus I\longrightarrow Q\longrightarrow0.        \tag{4}
$$
By finite pushforward, projection formula and exactness of invariants, $H^i(\mathcal End V\otimes(L\boxtimes N))=H^i(\mathcal H)^{\iota}$. We will kill the entire upstairs degrees zero and one, so no favorable choice of a character in (4) is needed.

On $E_a\times\widetilde B$ there is a quotient test $Q_a=\mathcal O_{E_a}(-k_a)\boxtimes J_B$ and on $\widetilde A\times F_b$ a test $Q'_b=J_A\boxtimes\mathcal O_{F_b}(-l_b)$, suppressing constant lines and closed pushforwards. Both $G_2$ and $I$ restrict isomorphically onto the corresponding test line: the opposite flat line squared is trivial, and the two local coordinates enter the quotient relation with unit coefficients on the entire divisor. Normalize the tests by $I$. Then $Q$ injects into their direct sum with equality of the two restrictions at **positive** crossings and no condition at **negative** ones. Indeed the two local cokernels are $\mathcal O/(zw)$ and $\mathcal O/(z)\oplus\mathcal O/(w)$; in the latter the two linear forms are independent. This also rules out any untested subsheaf concentrated at crossings.

We have $H^0(G_2)=0$: on the punctured abelian product a section would extend to $P^2(C\boxtimes D)$, with no sections by the varying nontrivial flat restrictions. The map $H^0(I)\to H^0(Q)$ is an isomorphism:

* If neither side is special, every test has zero $H^0$.
* If just $A$ is special, only $Q'_b$ can have sections. The one member of $A_-$ in $\{0,\alpha\}$ has an all-positive row. Restriction there is injective on **all** of $H^0(J_A)\otimes H^0(\mathcal O_{F_b}(-l_b))$ and gluing to the zero $Q_a$ section kills it. The other case is symmetric.
* If both are special only the zero-exponent representatives can contribute, one scalar at each vertex. Their positive-sign bipartite graph is connected by a full radical row and column. The upper bound of one is attained by the product of the two unique sections in $I$.

It follows that $H^0(\mathcal H)=0$. For $H^1(\mathcal H)=0$ it suffices to prove injectivity of
$$
 H^1(G_2)\oplus H^1(I)\longrightarrow
 \bigoplus_a H^1(Q_a)\oplus\bigoplus_b H^1(Q'_b).                   \tag{5}
$$
This is a sufficient test by factoring through $H^1(Q)$, not a claim that taking $H^1$ preserves the inclusion of $Q$.

## 4. Two direct-image calculations

Let $\Sigma_A$ be the disjoint union of the fat centers with ideals $\mathfrak m_a^{d_a}$ for $d_a=-k_a>0$, and use $\Sigma_B$ with $d'_b=-l_b>0$. Then
$$
 p_{A*}J_A=C\mathcal I_{\Sigma_A},\qquad R^1p_{A*}J_A
 \text{ is supported at } k_a\ge2
$$
with length $\binom{k_a}{2}$ at such a center. Indeed the successive positive exceptional quotients are $\mathcal O_{E_a}(-j)$, $1\le j\le k_a$. For successive negative twists the local restriction $\mathfrak m^d\to H^0(E_a,\mathcal O(d))$ is the surjection onto the homogeneous leading form, so there is no higher image there. The ordinary direct image for nonnegative exponents follows by extension through points. The same holds on $B$. In degree one the direct image under the product blowdown of an exterior product is the direct sum of the two exterior products with one first and one zeroth image. This follows on products of affine opens by cohomological Künneth over the field. Tensoring by $p^*P^2$ adds $P^2$ by projection formula.

For $U=P^2\otimes(C\boxtimes D)$ on $A\times B$, projection to the abelian surface $A$ gives
$$
 R\operatorname{pr}_{A*}U\simeq C\otimes\mathcal O_{S_A}[-2],\qquad
 S_A=(2g)^{-1}(D^{-1}),                                             \tag{6}
$$
up to a constant line. Here points of the dual denote flat lines. This is the normalized Poincaré transform of a flat line by Mukai inversion, pulled back along the étale isogeny $2g$. Similarly $S_B=(2f)^{-1}(C^{-1})$. These are reduced length-32 schemes; all the $A[2]$ centers are in $S_A$ when $D=1$, none otherwise. In particular $H^0(U)=H^1(U)=0$. The three fibre cohomology groups at a support point come from the **derived** pullback of (6), not from three direct images.

We will also need the calculation with just $B$ blown up and no $A$ twist. Put $G_B=(1\times p_B)^*P^2\otimes(\mathcal O_A\boxtimes J_B)$. Projection to $\widetilde B$ gives
$$
 Lp_B^*\mathcal O_{\ker(2f)}[-2]\otimes J_B .                        \tag{7}
$$
Derived base change here uses the flat abelian product projection. At a center $b$, pull back the Koszul complex of two local parameters $s,t$ in degrees $0,1,2$, with arrows $(-t,s)^{\mathsf t}$ and $(s,t)$. The latter has image $\mathcal O(-F_b)$, its kernel is $\mathcal O(F_b)$, and the first map cuts this kernel by the equation of $F_b$. Thus before the $J_B$ twist the sheaves in degrees $0,1,2$ are $0,\mathcal O_{F_b}(-1),\mathcal O_{F_b}$ there. Points not blown up contribute only in degree two. In particular
$$
 H^1(G_B)=\bigoplus_{b\in B[2]} H^0(F_b,\mathcal O(-1-l_b))             \tag{8}
$$
up to constant factors. This uses the absence of degree zero, so no differential or additional edge term intervenes.

Restriction to $A\times F_b$ followed by the $H^1(A)\otimes H^0(F_b)$ component detects the corresponding summand of (8). In fact on the restricted complex the parameters vanish, while the map from the degree-one **sheaf** before restriction into the degree-one sheaf of the restricted complex is the tautological syzygy $\mathcal O_{F_b}(-1)\hookrightarrow\mathcal O_{F_b}^2$ before tensoring. In a chart $t=su$ it is generated by $(-u,1)$. Naturality of the degree-one edge map gives the claimed injection on sections, with the constant two-space identified with $H^1(A,\mathcal O_A)$. In particular a positive exponent two gives $\mathcal O(-3)$ here, **not** a first-cohomology contribution to the total space. The roles of the surfaces can be interchanged.

## 5. Neither side special: why only first jets are needed

Here $H^1(I)=0$ by Künneth. Also $R^1p_*G_2$ has no sections: filter the finite-length first image on either side by residue fields. At each center $P^2$ restricts trivially on the opposite surface and the ordinary opposite image has no sections. By Leray, (6), and the fact that ideals from the two factors multiply to their intersection, we have a natural boundary identification
$$
 H^1(G_2)\simeq H^1\big(U\otimes(\mathcal I_{\Sigma_A}\boxtimes\mathcal I_{\Sigma_B})\big)
 \simeq H^0\big(W,U|_W\big),\quad
 W=(\Sigma_A\times B)\cup(A\times\Sigma_B).                            \tag{9}
$$
The intersection assertion follows by tensoring the two quotient sequences over the field, so a section on $W$ is exactly a compatible pair of sections on the two pieces.

**Propagation across the other centers.** Suppose a nonzero section in (9) is nonzero over a fat $a$ on the first piece, exchanging factors if necessary. Its first nonzero term in the $\mathfrak m_a$ filtration is a nonzero section of a finite sum of copies of $D$ on $B$ since $P_a^2=1$. It follows that $D=1$ and the leading vector is constant and nonzero. The restriction to the fat $a$ over **every reduced** $b$ remains nonzero. As $J_B$ has no section, $D=1$ forces $\Sigma_B\ne\varnothing$. At every $b\in\operatorname{Supp}\Sigma_B$, compatibility now gives a nonzero section on $A\times\{b\}$. This forces $C=1$ and that section is nowhere zero.

No such nonzero section can lift over a $b$ of thickness $d'_b\ge2$. Restrict to a nonzero tangent direction inside the thickening. The line on the first-order family is an extension of $\mathcal O_A$ by itself with class the differential of $2f$ on that direction, nonzero since $2f$ is étale. The connecting map sends a nonzero constant to a nonzero multiple of this class. Thus all $d'_b=1$. The nowhere-zero reduced section on one such $A\times b$ forces a nonzero section on every reduced $a\times B$ for $a\in\operatorname{Supp}\Sigma_A$. Repeating the same first-order obstruction for $2g$ gives all $d_a=1$. In particular *both* negative schemes are nonempty and reduced, and (3) and antisymmetry imply $m_a,n_b\in\{-2,0,2\}$.

One can even describe the intermediate exception in (9). In this reduced, trivial-flat case the two sets of constants must satisfy $v_b=H_{ab}u_a$ on the negative-center rectangle, in compatible rigidifications. Indeed the two trivializations of $P^2$ there come from the rigidified isomorphisms under first and second inversion $\iota_A^*P\simeq P^\vee$, $\iota_B^*P\simeq P^\vee$. Their ratio at a common fixed point is the normalized simultaneous lift, hence $H_{ab}$. Thus the intermediate space is one-dimensional exactly when all sign products around rectangles in that submatrix are $+1$ (equivalently the signs factor into row and column signs); otherwise it is zero. To see sufficiency, fix a first row and column and solve for all constants using them; the rectangle identities supply all remaining equations. In particular a single negative center on each side really can give a nonzero intermediate class.

**Why even this class fails the divisor test.** Choose a nonzero $u_a$ and work over $B^\circ=B\setminus B[2]$. On this open the second blowup disappears. The map to $Q_a$ from $G_2$ is restriction up to a line isomorphism. In the blowdown calculation it takes the ideal to $\mathfrak m_a/\mathfrak m_a^2=H^0(E_a,\mathcal O(1))$. Concretely, map the sequence defining the boundary in (9) on this open to the sequence for lifting the value at $a$ to $\mathcal O_{A,a}/\mathfrak m_a^2$, by restriction in the middle and to $a$ on the right. The left arrow is exactly this leading-form map. The Leray edge from ordinary pushdown to upstairs cohomology is natural for the restriction to $E_a$; the exceptional line has no higher image there. Thus the tested boundary is precisely the obstruction to the one-order lift. With parameters $s,t$ it is
$$
 u_a(s\eta_s+t\eta_t)\ \in\ H^0(E_a,\mathcal O(1))\otimes H^1(B^\circ,\mathcal O),
$$
where $\eta_s,\eta_t$ are the images under $d(2g)$ of the dual tangent basis. They form a basis before restriction, and $H^1(B,\mathcal O)\to H^1(B^\circ,\mathcal O)$ is injective by depth two at the deleted points. This test is nonzero; it uses the **reduced** exceptional curve, not a thickening of it.

For comparison the higher-jet test in the submitted proof is valid separately. Over a single fat center of thickness $d$ with trivial opposite flat twist, the first nonzero homogeneous term $u_j$ must have degree $d-1$. Otherwise the obstruction at degree $j+1$ is $u_j(s\eta_s+t\eta_t)\ne0$: take the linear terms in the transition functions of the family trivialized at the reduced center. The same formula at $j=d-1$ gives the next obstruction in $\mathfrak m_a^d/\mathfrak m_a^{d+1}=H^0(E_a,\mathcal O(d))$. Multiplication is injective since the two cohomology vectors are independent and the homogeneous polynomial ring has no zero divisors. The propagation argument shows that the higher orders cannot actually survive the two-sided compatibility in (9). This proves (5) in the nonspecial case.

## 6. One special side and two simultaneous sets of poles

**Just $A$ special.** Blow down only $A$. The ordinary image is $G_B$; the first higher image is a sum over $A_+$ of copies of $J_B$ at those centers, since $P_a^2=1$. It has no sections. Therefore $H^1(G_B)\to H^1(G_2)$ is an isomorphism. In the tests $Q'_b$, project to
$$
 H^1(\widetilde A,J_A)\otimes H^0(F_b,\mathcal O(-l_b)).
$$
By (8) these tests detect all of $H^1(G_2)$: the additional map $H^1(A,\mathcal O_A)\to H^1(\widetilde A,J_A)$ is injective by the Leray edge since $p_{A*}J_A=\mathcal O_A$. On the other hand $H^1(I)=H^0(J_A)\otimes H^1(J_B)$ is zero in these **projected** tests by Künneth. It need not be declared zero in every component of every $Q'_b$. Any one $Q_a$ with $a\in A_-$ detects it fully by restriction of the nonvanishing section of $J_A$. This separates the two summands in (5). The other orientation is identical.

**Both special.** Now $p_*G_2=P^2$. Since the eight positive exponents on each side are two, the first higher image contributes one section per positive center, and Leray gives
$$
 0\longrightarrow H^1(G_2)\longrightarrow
 \bigoplus_{a\in A_+}\mathbf C\oplus\bigoplus_{b\in B_+}\mathbf C
 \xrightarrow{\ d_2\ } H^2(A\times B,P^2).                           \tag{10}
$$
There is no additional degree-one term from products of two higher images. We need independence across the two sets, not merely within either set.

First retain only one $2E_a$ twist and no other positive twists. The unused blowup with no twist does not affect cohomology. The one-side calculation (7)–(8), interchanging factors, gives $H^1=0$ since the exponent at $a$ is two and the others zero. The corresponding one-dimensional transgression is therefore nonzero. It restricts to zero on $(A\setminus\{a\})\times B$ by naturality, so (6) places it in the coordinate line at $a$ of $H^0(\mathcal O_{\ker(2g)})$, up to constant factors. Adding the other twists by their canonical sections changes neither the ordinary pushdown map nor this generator of the corresponding higher image: at the opposite end the pushed-down section is the constant one. This proves the same description in (10). The parallel statement for $b$ uses the **other** coordinate presentation from (6). Thus each set separately consists of eight independent lines.

For the intersection use the presentation $P(x,y)=\mathcal P_B(y,g(x))$. It supplies a genuine lift of $t_\alpha$ on the first abelian factor by pullback from $\widehat B$, and hence a lift to $P^2$. In the $A$ coordinate presentation it interchanges the lines at $a$ and $a+\alpha$. No nonzero invariant vector can be supported on $A_+$, which contains just one of each pair. But **each** of the $b$-transgressions is fixed pointwise. To see this, use its single-$2F_b$ calculation, which is translation equivariant without any $A$ exceptional twist. The section space in its first higher image is the polar factor at $b$ times
$$
 H^0\big(A,g^*((\mathcal P_B|_{b\times\widehat B})^2)\big).
$$
The line **on $\widehat B$ itself** is trivial since $2b=0$. Its pulled-back section is invariant for the chosen lift; translation does not move the normal parameters at $b$. Equivariance of the single-center boundary gives the claim for its image in $H^2(P^2)$, hence also for the same line in (10). This argument does not require the simultaneous positive divisor on $A$ to be invariant — it is not. Nor does order two of a lift alone establish trivial action on a squared flat trivialization. The descent before squaring resolves that sign.

The two spans in (10) consequently meet trivially, proving $H^1(G_2)=0$. Finally, testing $I$ at $a\in A_-$ detects $H^0(J_A)\otimes H^1(J_B)$ and kills the other component because $H^1(E_a,\mathcal O)=0$; testing at $b\in B_-$ does the reverse. This finishes (5), (4) and the two-twist vanishing. The trace pairing is nondegenerate on $R$ and the product has trivial canonical line, so Serre duality with the inverse twists supplies degrees three and four in (1).

## 7. What is nonzero, and what can be transported

For two moving twists take $L,N$ to be the target lines divided by the source lines. Their entire first Ext is scalar on $V$, of dimension
$$
 \begin{cases}
 -2-c_1(L)^2/2 & L\ne1,\ N=1,\\
 -2-c_1(N)^2/2 & N\ne1,\ L=1,\\
 0 & \text{otherwise}.
 \end{cases}
$$
Indeed every nontrivial anti-invariant line and its inverse have no sections by their zero degree against an ample class; use K3 Riemann–Roch and Künneth. A full signed exceptional half-sum on **one** axis therefore does give two scalar links. It gives no trace-free link. There are also genuine links for the different vertex $R$: $\operatorname{Ext}^1(R,\pi_X^*\Omega_X^1)=H^0(T_X\otimes\Omega_X^1)=\mathbf C$ by (1), self-duality and tangent simplicity, and likewise for $Y$. They have zero first deviations.

For a numerical check with all twists, put $u=c_1(L)^2/2$, $v=c_1(N)^2/2$ and write $x,y$ for the two point classes. With $M=-\kappa_2(V)_{22}$, the point coefficients of $\kappa_2(V)$ are $-2,-2$: a restriction at a free parameter is the double pushforward of a pulled-back flat line, of Euler characteristic zero and determinant square $-8$, so K3 Riemann–Roch gives this normalization. The two-root formula for $R$ has roots $0,\pm d$ with $d$ the root difference of $V$. Hence
$$
 \operatorname{ch}_2(R)=d^2=4\kappa_2(V)=-8x-8y-4M,\qquad
 \int\operatorname{ch}_4(R)=\int d^4/12=(128+16\cdot28)/12=48 .
$$
Here $\int M^2=\operatorname{tr} M^\dagger M=28$ by the six torus and eight invariant exceptional directions of IX.50. As $Mc_1(L)=0$, multiplying by the twists and $(1+2x)(1+2y)$ in Riemann–Roch gives
$$
 h^2(R\otimes(L\boxtimes N))=28-2(u+v)+3uv.
$$
In particular the untwisted 28 agrees with $20+8$ from the relative calculation.

The positive algebraic mixed maps here are $B(V)=M$ and $B(R)=4M$; line twists do not change the centered second character. These maps have rank fourteen, not twenty-two. Indeed $M^\dagger M=2\operatorname{pr}_{K_X^\perp}$, so at any separating ample $h$ the anti-projection is nonzero and $(Mh)^2=2h^2-2(h_{K_X})^2>2h^2$. The vector $Mh$ lies in the positive component since it pairs positively with $k_0=Mh_0$ at the invariant ample wall: $(Mh,k_0)=2(h,h_0)>0$. Reverse Cauchy–Schwarz therefore gives strict inequality against the period bound for every ample $k$, and likewise after scaling by four. Equality on the invariant wall uses a nonseparating ray. The full character completion of IX.50 is a different, polystable object. Neither the adjoint calculation nor the extra scalar links provide a stable full matching seed as required in [IX.52](../proofs/ix-seed-transport.md), or a mixed correspondence on the open Picard-one degree-two target.

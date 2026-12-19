# IX.101c · Referee proof: elliptic cubic pencils of pullback genus six and seven

## Conclusion and scope

Let $S$ be a smooth complex projective K3 with $\operatorname{Pic}(S)=\mathbf Zh$, $h$ ample, $h^2=2$. Put $T=h^\perp\subset H^2(S,\mathbf Q)$ and assume $E=\operatorname{End}_{\rm HS}(T)$ is a totally real cubic field. Write $S\to\mathbf P^2$ for the double plane and $B$ for the smooth branch sextic. Let a pencil of plane cubics have smooth general member $D$ and let $C$ be the **normalization** of its inverse image, over $K=\mathbf C(t)$. Assume $g(C)=6$ or $7$.

**Verdict.** The scalar-return conclusion of `ix-cubic-prym-pencil.md` holds. The image on $T$ of $\operatorname{End}^0_K(JC)$ by closing relative correspondences and returning to $S$ is $\mathbf Q\,1$. An original-base Jacobian arrow between two pencils on this same $S$, with one such endpoint, also returns a scalar. There is no Galois hypothesis on $E$ and no maximal-order or splitting hypothesis at 2. Below is an independent proof, including details about integral closure, relative trace, the two non-split extension ambiguities, divisibility in the actual order, and lifting the binary projector. In particular a shortcut using just a permutation module for $P[2]$, or integral splitting of the two rational Prym blocks, would not prove this result.

There are two positive refinements. On every smooth branch sextic one can produce the stated pencils with **exact** moving degrees 10 in genus six, and 10, 11 and 12 in genus seven. In the different-field controls both pencils realize the entire transcendental endomorphism field of the control surface. In genus seven the nonrational operation already factors through a specific **abelian surface**: the Prym of a bielliptic Picard quartic, with geometric quaternion multiplication and a computable cyclic endomorphism extension. These are not examples of cubic real multiplication on the target.

All algebraic correspondences here use first-to-second pushforward. A curve automorphism acting by its graph consequently acts on differentials by inverse pullback.

## 1. Plane geometry and the selected block

For completeness, $|h|$ has three sections by Riemann–Roch and vanishing. Every member is integral by primitivity and Picard rank one. After resolving base points the moving square is $2-\sum m_i^2$. Image a curve is impossible: the image in the plane is not a line, so a general line would pull back to several fibres, contrary to integrality. If there is a base point the only remaining possibility is a birational map to the plane, also impossible. Thus the map is finite of degree two by ampleness. Flat double-cover theory and $K_S=0$ give branch degree six; smoothness of the covering surface forces smooth branch.

### No deck symmetry of the moving sextic cover

In fact $\operatorname{Aut}(B)=1$. Here are details not requiring a plane-automorphism extension theorem. By adjunction $K_B=3H$, $H=\mathcal O_B(1)$, and cubics restrict isomorphically onto $H^0(K_B)$. A degree-six divisor with three sections imposes four conditions on cubics by Riemann–Roch. A reduced noncollinear six-set contains five noncollinear points which impose five conditions: to separate one, join a pair of the other four by a line avoiding it and use two more lines. Such a pair exists unless all five are collinear. The general divisor of an automorphic translate of $|H|$ is therefore collinear, hence a line section. So every automorphism extends to the plane and lifts to the double plane (scale the square root by a constant). The lift has finite order since $g(B)=10$ and the kernel over the plane has order two. Its action on $T$ is a root of unity of $E$, hence $\pm1$. The deck involution is $-1$ on $T$, as seen on the two-form and by injectivity of the field action there. Adjusting by it gives the identity on all of $H^2$.

One can use faithfulness in K3 Torelli here, or argue as follows. A nonidentity finite-order symplectic automorphism has only isolated fixed points: linearize at a fixed point and use determinant one. Their Lefschetz indices are $+1$, so cohomological triviality requires 24 of them. A nonidentity finite-order plane transformation fixes at most three isolated points or a line and a point. Over a fixed line the two sheets must generically be exchanged or a curve is fixed; the sign is constant off the branch points on the line. There are at most $6+2$ isolated fixed points upstairs. This is a contradiction.

In particular for any map $B\to\mathbf P^1$ the centralizer of the transitive permutation action on the moving sheets is trivial: a commuting permutation is a covering automorphism on the étale open and extends by normalization. There is no invariant partition into pairs, since the simultaneous swap would commute. We will also use that $B$ has no moving divisor of degree at most four: remove fixed points, take a general reduced member, and separate each point from the others by products of at most three lines, contradicting Riemann–Roch and adjunction.

### Contacts, a point, and the complete series

Let $Z=\sum k_p p$ be the fixed divisor on $B$ of the restricted cubics, $k=\deg Z$. There is no common component of the plane pencil. Its length-nine intersection scheme surjects on coordinate rings to the base scheme on $B$, so $k\le9$. The moving map $f:B\to\mathbf P^1$ has degree $d=18-k\ge9$. A general fibre of $f$ is reduced and disjoint from $Z$. On the smooth cubic, a contact of multiplicity $c$ contributes one branch point to the normalized double cover exactly for odd $c$. Thus the branch set $\Omega$ has $d$ transitive moving letters and one individually fixed letter for each odd $k_p$, with
\[
 n=|\Omega|=2g(C)-2=10\ \text{or}\ 12,\qquad 18-n=2\sum_p\lfloor k_p/2\rfloor.
\]
In particular the cover is geometrically connected. No reducedness of the plane base scheme is required.

There is a $K$-point of $C$. An odd fixed contact gives one. Otherwise $k$ is even and $9-k>0$. A proper base point outside $B$ gives two constant lifts. If there is none, at some even contact $c\ge2$ the intersection of two general generators has length $>c$. In coordinates $y=F_B$ (locally trivialize the sextic) and $x$ along $B$, their smooth graphs $y=a_i x^c+\cdots$ have $a_1=a_2\ne0$. The generic linear combination has the same graph coefficient: divide its $x^c$ coefficient by its nonzero $y$ coefficient. Dividing the square root by $x^{c/2}$ now gives two rational branches, since the common leading coefficient is a nonzero complex constant. This argument uses excess **local plane length**, not just contact with the sextic.

On a smooth member $D$ the length-$k$ scheme $Z$ lies on $D$ and $\deg\mathcal O_D(3)=9$. Restriction from plane cubics is onto, with one-dimensional kernel. For $k<9$, elliptic Riemann–Roch leaves $9-k$ sections there after subtracting $Z$; for $k=9$ the second generator cuts precisely $Z$, leaving one section. Consequently the **complete** series has
\[
 h^0(B,f^*\mathcal O(1))=h^0(K_B-Z)=
 \begin{cases}2&d=9,10,\\3&d=11,\\4&d=12.\end{cases} \tag{1}
\]
The last two values are not the dimension of the chosen vector pencil.

### Why a nonscalar would select exactly one $E$-block

Resolve pencils on $S$ by point blowups. For smooth generic curves $C_i$ in such pencils write the pulled-back K3 form as $dt\wedge\eta_i$. A rational Jacobian homomorphism over $K$ is induced by a rational divisor correspondence on $C_1\times_K C_2$: use Abel maps and the Poincaré bundle with the principal polarizations, passing to a finite extension to obtain points and averaging back if necessary. With points, integral homomorphisms have integral representatives. Close the divisor on the resolved fibre product and push to $S\times S$. The action on $T$ is a Hodge map; maps to or from the algebraic summands vanish on the transcendental part by Lefschetz $(1,1)$ and duality. In particular exceptional summands in the blowups do not alter this action.

Here is a way to see independence and composition without a rational splitting of any integral Leray filtration. On a component dominating both surfaces, resolve it and pull and trace the top form. At the generic fibre this is $dt$ wedged with the ordinary pull and trace of the relative differential: $dt$ comes from the common base. Components with nondominant projection on either side give zero on top forms, as do fibre-factor corrections. Thus if the returned scalar on $H^{2,0}$ is $z$, the fibre arrow sends $\eta_1$ to $z\eta_2$. The action of $\operatorname{End}_{\rm HS}(T)$ on the form is injective (a Hodge map killing it and its conjugate has algebraic image). This proves independence, unitality and composition for returns. Transpose is adjoint for the cup pairings and the Jacobian polarizations. On the cubic field adjunction is trivial: an involution of a field of odd prime degree over $\mathbf Q$ is trivial. These facts also show that the return of the deck-anti projector is one and that of the elliptic projector is zero.

Put $P=\ker(JC\xrightarrow{\rm Nm}JD)^0$. If there is a nonscalar, the image from the Prym corner is all $E$, since a cubic field has no intermediate field. Polarized complete reducibility over $K$ makes the endomorphism algebra a product of matrix algebras over division rings. A field quotient selects exactly one simple algebra, necessarily a field $E$, of multiplicity one. Thus up to $K$-isogeny $P=A\oplus P'$ with $A$ simple, $\operatorname{End}^0_K(A)=E$ identified by the return and no other copy of $A$. The blocks are orthogonal for the induced polarization since there is no cross homomorphism. The $E$-action is self-adjoint, so the rational symplectic space on $A$ has even $E$-rank (split by the embeddings in characteristic zero). Hence $\dim A=3$, $\dim P'=2$ or 3, or $\dim A=6$ and $P=A$. We derive a contradiction in every case.

## 2. The actual lattice, actual order, and a forced nilpotent

Shrink to a common smooth connected affine open $U\subset\mathbf P^1$ on which the maps, marks and a finite basis of the needed integral correspondences spread. Use integral $H^1$ lattices $L_C,L_D$ on fibres, identified by the principal polarizations with Jacobian homology, and let $M=\ker(\pi_*:L_C\to L_D)$, $\pi:C\to D$. A loop on $D$ can be represented away from the branch set and its lifting parity corrected by a small loop about one branch point without changing homology on $D$. Thus pushforward is onto. This proves connectedness of the norm kernel and identifies $M$ with its integral lattice. The primitive orthogonal summand $\pi^*L_D$ has twice its unimodular form. In the unimodular $L_C$ the discriminant groups of the two primitive orthogonal complements are opposite and the overlattice is the graph of their identification: projecting $L_C/(M\oplus\pi^*L_D)$ into either discriminant is injective by primitivity, and the determinant-index formula makes both projections onto. Thus
\[
 M^*/M\simeq(\mathbf Z/2)^2,\qquad
 \operatorname{rad}(M/2)=\pi^*(L_D/2)=:D_2\subset L_C/2.
\]
For the last equality use $\pi_*\pi^*=2$ and the dimensions. The type of the alternating form on $M$ is $(1,\ldots,1,2)$. Set $V=(M/2)/D_2$; **$V$ is not $P[2]$**.

In the rational block algebra take the order
\[
 \mathcal O=\operatorname{End}_K(P)\cap F,\qquad
 F=E\times\mathbf Q\ \ (P'\ne0),\qquad F=E\ \ (P'=0),
\]
where the additional scalar acts on all of $P'$. It is unital, self-adjoint elementwise and of rank $r=4$ or 3. It is exactly the intersection with the lattice-preserving operators on one smooth fibre. Indeed, write a rational homomorphism as $g/N$ with $g$ integral. Lattice preservation says $g$ kills the whole $N$-torsion there. Finite étale continuation on the connected open gives the same generically, hence $g$ factors through $[N]$ over $K$. One can use a common open by clearing denominators on a basis first. Tensoring the intersection with $\mathbf Z_2$ gives the corresponding intersection over $\mathbf Q_2$ by exactness, or by a basis for a saturated sublattice. In particular $R=\mathcal O/2\mathcal O$ acts **faithfully** on $M/2$; divisibility as a matrix inside $F\otimes\mathbf Q_2$ is divisibility in $\mathcal O_2=\mathcal O\otimes\mathbf Z_2$.

In a fibre basis with form $J_0\oplus2J_2$ for unimodular symplectic forms, a self-adjoint element is
\[
 \begin{pmatrix} A&2C^\dagger\\ C&bI_2\end{pmatrix}. \tag{2}
\]
Here $\dagger$ uses the unimodular forms. Self-adjointness on a characteristic-zero symplectic plane forces a scalar. On $M^*/M$ the action is $b\bmod2$: doubling discriminant representatives identifies the discriminant with the radical. Hence an integral element of $\mathcal O$ extends integrally to $JC$ by taking any elliptic integer scalar of this parity. Indeed it preserves the gluing graph, and the torsion factorization argument applies to $JC$. **No multiplicative section of this extension is needed.** The elliptic block returns zero. Using the point in §1, the extension gives an integral divisor, integral action on the resolved surface, and integral action on $T_{\mathbf Z}=h^\perp$; the latter has no exceptional or algebraic error even rationally, hence none integrally. These assertions extend linearly over $\mathbf Z_2$, with elliptic scalar zero available whenever $b\equiv0$. The induced form $(x,y)\mapsto (x,ay)$ on $V$ is alternating for every $a\in R$: integrally skew-symmetry and self-adjointness give $(x,ax)=0$ before reducing. The same applies to powers and integral divided products.

The even rank-21 lattice $T_{\mathbf Z}$ has absolute determinant 2 by primitivity in the unimodular K3 lattice. Its binary reduction has one radical line; set $\bar T=(T_{\mathbf Z}/2)/\operatorname{rad}$, of dimension 20. The trace of a self-adjoint endomorphism on a nonsingular alternating space in characteristic two is zero: the diagonal blocks in a symplectic basis are transposes. Since $T$ has $E$-dimension 7, the field trace of the $E$-coordinate modulo two equals the action on that radical line, a character $\lambda:R\to\mathbf F_2$. If present the complementary rational coordinate is integral and gives another character $\mu$. The regular trace form of $R$ is therefore
\[
 (a,b)\longmapsto \lambda(a)\lambda(b)\quad\text{plus, if present, }\mu(a)\mu(b).
\]
Indeed regular trace can be computed on $F$ and reduced. Its rank is at most $r-2$. A finite reduced commutative algebra over $\mathbf F_2$ is a product of separable fields, with perfect trace form. The nilradical $\mathfrak n$ of $R$ is nonzero.

## 3. Binary comparison with the **same** branch sextic

In this section coefficients are $\mathbf F_2$ except where indicated. Write $L=\mathbf F_2^\Omega$, $L^0=\ker\sum$, $Q=L/\langle1\rangle$, and $\mathcal R_t=H^1(D_t,\Omega_t)$. For a branched double cover $p:Y\to X$ with branch $Z$ there is an exact sequence
\[
 0\longrightarrow\mathbf F_{2,X}\longrightarrow p_*\mathbf F_{2,Y}
 \longrightarrow j_!\mathbf F_{2,X-Z}\longrightarrow0. \tag{3}
\]
The quotient map sums the sheets off $Z$ and has zero stalk on $Z$; $j$ denotes the open inclusion. Finite proper maps here have no higher direct images for these coefficients. Forgetting the relative condition after this trace is the ordinary Gysin trace: triangulate with the branch a subcomplex and use sums of lifts, or pair against pulled-back classes and evaluate on the fundamental cycle.

On the cubic fibres let $I$ be the image of relative trace. There are exact sequences of local systems
\[
 \begin{split}
 &0\to Q\to\mathcal R\to D_2\to0,\quad
 0\to D_2\to L_C/2\to I\to0,\\
 &0\to V\to I\to D_2\to0,\qquad
 V=L^0/\langle1\rangle,\qquad \mathcal R/I=\mathbf F_2.
 \end{split} \tag{4}
\]
Here is an explicit check of the identification and form, avoiding any assumption about splitting. A simple arc joining two marks lifts in both sheets to a mod-two cycle; its dual lies in $M/2$. Relative trace is evaluated on a relative arc by pairing with the sum of its lifts, a chain map since the two lifts cancel at branch endpoints. For the first cycle this intersection is the number of common endpoints modulo two: interior crossings double, and distinct tangent directions at a common endpoint lift to transverse lines in the square-root chart. Closed loops away from the marks give zero. Thus the image is the boundary of the word supported on the two marks. Such words span the even heart and the intersection computation gives the dot product there. The kernel of relative trace is $D_2$ by (3), ordinary trace is onto, and $\dim M/2=n$. The heart has dimension $n-2$, so there is no missing subquotient. In particular the quotient $\mathcal R/I$ is represented by any odd word, modulo constants.

For the surface, (3) gives $H^2(S)/\langle h\rangle\simeq H^2(\mathbf P^2,B)$ since $H^3(\mathbf P^2)=0$. Forgetting relativity is pairing with $h$. Its kernel is $H^1(B)$ by the pair sequence. Primitivity and unimodularity identify the kernel on $H^2(S)$ with $T_{\mathbf Z}/2$, whose radical is the line represented by $h$. Hence a natural isomorphism
\[
 \alpha:\bar T\xrightarrow{\sim}H^1(B). \tag{5}
\]

### Edges and their ambiguities

Let $X$ be a plane blowup resolving the cubic pencil and $Y$ a blowup of $S$ resolving the other pencil. Shrink $U$ so $Y_U\to X_U$ is the finite map of smooth normalized families, commuting with the double plane. This follows by spreading the map of smooth projective generic curves, removing bad fibres. For integral $x\in T_{\mathbf Z}$ the fibre degree is zero. Leray over an affine complex curve places its restriction in $H^1(U,L_C)$: for degree two, the other quotient is just the invariant fibre degree. The push to $H^2(X_U,\mathbf Z)$ vanishes by the graph on $Y\times X$, since $H^2(X,\mathbf Z)$ is torsion free and algebraic. Thus the edge lifts to $H^1(U,M)$ by the long exact sequence. Choose lifts on a basis and extend linearly. Reduction and projection give $v_x\in H^1(U,V)$.

The return of an integral closed divisor has, on this edge, exactly its fibre $H^1$ action: on the smooth open the operation is pullback, cup with a relative divisor and proper pushforward over $U$, compatible with Leray, and the edge of degree one on the base sees only the fibre operator. Vertical special-fibre terms are removed by shrinking. This statement is integral and also holds after $\mathbf Z_2$-linear extension.

Write $\beta=\alpha(\bar x)$. Its restriction to the moving open $f^{-1}U$ gives a class $m_\beta\in H^1(U,L)$, zero on fixed marks. The image of $v_x$ in $H^1(U,\mathcal R)$ equals the image of $m_\beta$ through $Q$. In detail, pull (3) for the plane to $X_U$ and map it to (3) for the normalized family. Off the preimage of $B$ this is the same sheet sum. At extra even contacts the source quotient stalk is zero and a constant maps diagonally on the two normalized sheets, still with zero sum. This is the relative map of pairs from $(X_U,\Omega_U)$ to $(\mathbf P^2,B)$; the boundary from cohomology of the marks is natural. The moving marks form $f^{-1}U$ and fixed ones map to individual points on $B$. Leray gives the asserted equality since $H^2$ of the affine base with local coefficients vanishes and the classes have zero fibre degree.

We spell out exactly what can be deduced from this equality.

1. The trace of $m_\beta$ in $H^1(U,\mathbf F_2)$ vanishes: the compact finite-map trace goes to $H^1(\mathbf P^1)=0$ and restricts to sheet sum (local degrees weight the branch stalks). Lift $m_\beta$ to $H^1(U,L^0)$ and project to $v'_x\in H^1(U,V)$. With a fixed letter one can use the module map adding the parity there. The moving class is **parabolic in the full permutation system**, i.e. zero on each punctured disk, because it extends on the compact moving curve. The same is true after an actual module map; it need not be assumed for an arbitrary lift.
2. In $H^1(U,I)$ the difference of the images of $v_x$ and $v'_x$ is at most the connecting class of the odd word in $\mathcal R/I$. It vanishes with a fixed letter. In $H^1(U,V)$ the further ambiguity comes from $H^0(U,D_2)$ in (4), of dimension at most two. More explicitly subtract the coboundary of an odd word modulo constants, if necessary, before using this second bound. An equivariant map from $V$ extending to $Q$ kills that odd-word coboundary in cohomology.
3. For $a\in\mathcal O_2$ the image of $\alpha(\overline{ax})$ in $H^1(U,\mathcal R)$ is the image of $a_Vv_x$, by the integral extension to $JC$. If $a_V$ comes from a full permutation-module operator preserving even words and constants, $v'_x$ can replace $v_x$ **in this assertion**. The $H^0(D_2)$ ambiguity disappears in $I$ also after applying $a$, because the extension on $L_C/2$ preserves $D_2$ and induces an operator on $I$. The image of the odd-word coboundary is a coboundary in $Q$, hence zero in $\mathcal R$ cohomology. In particular a sum-and-repeat operator for blocks of a map $s:B\to B_0$ on all moving letters, with no fixed marks, gives the restriction of $s^*s_*\beta$. This follows over the étale open and the compact pull and trace restrict to these same operations.
4. If the edge of $y\in T_{\mathbf Z}/2$ in $H^1(U,L_C/2)$ is pulled back from a **parabolic** class of $H^1(U,D_2)$, then $\bar y=0$. Indeed the corresponding zero-fibre-degree class on $X_U$ vanishes on each punctured-disk preimage by Leray. Glue it to zero over the full disk preimages by Mayer–Vietoris. It now extends to $H^2(X)$, which is algebraic modulo two. Pull back by graph to $Y$. The remaining class vanishes on $Y_U$ and is a sum of classes of components of the deleted curves by localization (equivalently their top homology). In the blowup basis the algebraic subspace meets $T_{\mathbf Z}/2$ only in the line of $h$. It would be false to justify this step just by calling all of $H^2(X_U)$ algebraic.

These comparisons will be used only in the indicated quotients. They do not assert an isomorphism between a direct summand of the binary local system and the surface cohomology.

## 4. The finite permutation calculation

Let $G$ be the transitive moving group; the other letters are fixed. All stable subspaces in this section are $G$-stable, not necessarily pointwise fixed. We need the following facts.

* A nonzero totally isotropic stable space of **even** dimension occurs only for $d=n=12$, and must be the unique plane $W$ of block constants modulo constants for a partition into three quadruples. In that case $W$ is irreducible and $V^G=0$.
* For $d=n=12$ no nondegenerate stable four- or six-space exists; a nondegenerate plane is the heart of four triples. For $d=n=10$ there is no plane. There is no fixed vector for $n=10$ or $d=11$. In all cases the pointwise fixed part contains no isotropic plane.

**Odd moving degrees.** A Sylow 3-subgroup acting on nine letters can be chosen transitive by containing a Sylow subgroup of a point stabilizer. It contains a regular abelian subgroup $H$ of order nine. Use a nine-cycle if present; otherwise a central element of order three acts freely, and an element cycling its three orbits has order three and commutes with it. On the moving augmentation the binary $H$-module is multiplicity-free and its irreducibles are self-dual: characters and their inverses are in the same Frobenius orbit since $2=-1\pmod 3$ and $2^3=-1\pmod9$. Thus these summands are mutually orthogonal and nondegenerate. The remaining part of $V$ is zero for $n=10$ and a trivial symplectic plane for $n=12$ (moving constants and fixed coordinates subject to parity and quotient by constants). The fixed plane is trivial for all $G$. This proves the claims there. For eleven letters an eleven-cycle acts irreducibly on the ten-dimensional augmentation, since 2 has order ten modulo 11. The one fixed letter identifies $V$ with that augmentation.

**Planes and fixed vectors in even degree.** Lift an $s$-space of $V$ to the row space $1,w_1,\ldots,w_s$ of even words. Label each letter by its $s$ entries in the $w_i$. All labels together affinely span $\mathbf F_2^s$ and the group acts affinely on them. Equal-label classes in the moving set have common size, never two by §1. With $d=n=10$, a fixed vector would give two equal sets of odd size five, contrary to parity; a plane needs three or four labels, impossible by divisibility. For $d=10,n=12$ identify $V$ with the ten moving coordinates $x$ by writing $(x,\sum x,0)$. The form is dot product plus product of parities. A stable plane now has linear labels, all nonzero by transitivity and spanning. There are at most three, hence exactly two of multiplicity five. The two indicators pair to one. The fixed part is just the constant moving line. For $d=n=12$ a plane has three labels of multiplicity four or four of multiplicity three. The first gives the isotropic plane of three block constants modulo constants; in the second case one gets the nondegenerate four-letter heart by repeating each coordinate three times. Two different partitions into three quadruples would have a common refinement with equal nonempty cell size dividing four. Size four makes the partitions equal, size two is forbidden, and twelve singleton cells cannot fit in nine positions.

**Four-spaces.** For an isotropic four-space the affine labels must include ten or twelve distinct moving labels. Otherwise in degree 12 there are at most four, and in degree 10 at most two moving plus at most two fixed, too few to affinely span. With ten distinct moving labels and two fixed letters neither fixed label can occur in the nontrivial moving orbit; the two can cancel each other. Thus the odd-multiplicity set has size ten or twelve. The outer products of the augmented columns $(1,w)$ sum to zero over all sixteen four-labels, and by self-orthogonality also over the seen odd set. On the missing six or four labels the row rank is therefore at most three or two respectively. Including the constant row, this permits at most four or two distinct labels, impossible. This suffices for even isotropic dimensions since $\dim V\le10$. For a nondegenerate four-space with twelve moving letters the missing four labels sum to zero by evenness, hence are an affine plane. Their summed outer products in dimension four have rank at most two: translate the plane to the origin, which does not affect that sum. The full sixteen sum to zero, contradicting rank four on the twelve. Orthogonal complementation excludes a nondegenerate six-space.

**The kernel on three blocks.** If $W$ occurs, write $K_0$ for the kernel of the action on the three quadruples. Then $3\mid |K_0|$: otherwise $K_0\subset S_4^3$ is a 2-group and $|G|=3\cdot2^a$. A point stabilizer is a proper subgroup of a Sylow 2-subgroup, hence has strictly larger normalizer there, giving a nonidentity commuting permutation on cosets. This contradicts §1. By block transitivity each projection of $K_0$ contains a three-cycle. Now $W^\perp/W$ is the sum of the three four-letter hearts (take even words in each block and quotient out its constants). Each is irreducible nontrivial for $K_0$ by that three-cycle. The two outer constituents $W,W^*$ are irreducible nontrivial for $G$ by transitivity on three blocks. Thus $V^G=0$ here, and the middle quotient has no $K_0$-trivial subquotient.

**Nilpotent consequence.** If $a\in\mathfrak n$ acts nontrivially on $V$, take the last nonzero power $a_V^j$. Its image is isotropic by square-zero and self-adjointness, of even rank by alternating insertion. It is $W$. If $j\ge2$, $a_V$ kills $W$ and has image in $W^\perp$; applying $a_V^{j-1}$ to this image would exhibit $W$ as a subquotient of $W^\perp/W$, impossible. Thus $j=1$. The alternating rank-two operator with image $W$ is unique: it factors from $W^*$ to $W$ by the unique nonzero alternating two-dimensional matrix over $\mathbf F_2$. It is precisely $N_W$, sum within each quadruple and repeat the sum on that quadruple. Its square vanishes. The image of $\mathfrak n$ on $V$ has dimension at most one.

## 5. Invisible nilpotents and the size of the nilradical

Call $a\in\mathfrak n$ invisible if $a_V=0$. Lift a nonzero such $a$ to $\mathcal O_2$, using the same symbol. In (2) the scalar on $D_2$ vanishes modulo two by nilpotence. Thus the sole nonzero binary block is a $G$-equivariant map $C:V\to D_2$ (equivariance here includes the full base monodromy on $D_2$). Saturation gives
\[
 b=a^2/2\in\mathcal O_2,\qquad b_V=C^\dagger C,\qquad b_{D_2}=CC^\dagger. \tag{6}
\]
These formulas use the factor 2 in (2); squaring only the binary matrix loses the information. We rule out rank two for $C$.

### Nondegenerate adjoint plane

If $\operatorname{im}C^\dagger$ is nondegenerate then $CC^\dagger=1$ (a nondegenerate alternating form on a binary plane is unique), and $b_V$ projects orthogonally onto that plane. Some positive power of $b\bmod2$ is idempotent in the finite ring; lift it to an idempotent $p\in\mathcal O_2$, for instance by iterating $3z^2-2z^3$ from a lift, which squares the idempotency error up to an integral factor. The rank of $pM$ over $\mathbf Z_2$ is four, two on the heart and two on the radical; $pa\ne0$ modulo two since $p$ is one on $D_2$.

The rational complementary scalar alone cannot be selected: if it alone formed $pF_2$ (here $F_2=F\otimes\mathbf Q_2$), its integral factor would be $\mathbf Z_2$ and $pa$ would vanish modulo two. Including it and any positive degree from $E$ exceeds rank four. For a sixfold the rank four would likewise select just a degree-one local field and allow no nilpotent. Thus $\dim A=3$ and $p$ selects degree two of $E\otimes\mathbf Q_2$. Its rank on $T_{\mathbf Z_2}$ is 14 and on $\bar T$ at least 13.

With a fixed mark the lift $v'_x$ of §3 is parabolic and $v_x-v'_x$ ranges in a subspace of dimension at most two. The edge of $ax$ modulo two is given by $C(v_x)$ in the copy of $D_2$. For the kernel of the difference map this is parabolic, so §3 gives $\operatorname{rank}(a|_{\bar T})\le2$. Use the identity on the integral surface lattice
\[
 \langle bx,y\rangle=\langle ax,ay\rangle/2. \tag{7}
\]
On the inverse image of $\ker(a|_{\bar T})$ in both arguments, the right side modulo two depends only on the reductions of $ax,ay$ in the one radical line. Changing one lift by $2z$ changes the divided pairing by an even integer there; evenness gives divisibility on the line. Thus the restricted form has rank at most one. Adding back the omitted rows and columns gives $\operatorname{rank}(b|_{\bar T})\le1+2\cdot2=5$, impossible for its idempotent power.

Without a fixed mark the only possible nondegenerate plane is for $d=n=12$, from four triples. Write $s:B\to B_4$ for the degree-three map to the intermediate four-sheeted curve, obtained by compactifying the block covering. Then $p_V$ is sum-and-repeat on triples. By §3 the image of $\alpha(p\bar T)$ in $H^1(U,\mathcal R)$ lies in the image of $s^*H^1(B_4)$. The kernel from $H^1(B)$ to $H^1(U,Q)$ is **itself contained** in $s^*H^1(B_4)$: the class on the moving open comes from the base by the constants sequence. Its pull to the intermediate open extends at every missing point, since among the local indices of the next degree-three map at least one is odd, and the upstairs residue is zero. Restriction from compact curves is injective. The next kernel, from $Q$ to $\mathcal R$ in degree one, costs at most two by (4). Hence $\dim\alpha(p\bar T)\le 2g(B_4)+2\le10$, by Riemann–Hurwitz for the degree-three map from genus ten. This contradicts 13.

### Isotropic adjoint plane

This forces the three quadruples of §4; $D_2\simeq W$ via $C^\dagger$, so $D_2^U=0$. Write $u:B\to B_3$ for the degree-four map to the intermediate three-sheeted curve. Up to an equivariant isomorphism, $C$ is the three block sums with total zero: its kernel is $W^\perp$. It extends to $Q$ by projecting the three sums onto their augmentation (three is odd, four is even). The odd-word ambiguity is killed by this extension, and there is no $D_2$-invariant ambiguity. So $C(v_x)$ comes from the full moving class and is parabolic. Now $a|_{\bar T}=0$ and (7) gives $\operatorname{rank}(b|_{\bar T})\le1$.

But $b_V=N_W$ induces $u^*u_*$ in the comparison. Pullback by $u$ on $H^1$ is injective over $\mathbf F_2$, both compactly and on the indicated punctured opens. Otherwise a nontrivial double-cover character killed upstairs would give a factorization through a connected double cover, leaving a degree-two map from $B$ after compactification. Its deck involution contradicts §1. Compact duality then makes $u_*$ onto. Moreover $u^*H^1(B_3)$ injects into $H^1(U,\mathcal R)$: at $Q$ a kernel class would come from $H^1(U)$, hence already on the intermediate open by punctured injectivity. Extension across the punctures on the degree-three intermediate cover forces every residue on the base to vanish by odd degree, so the base class is zero. The next kernel is zero since $D_2^U=0$. Thus $\operatorname{rank}(b|_{\bar T})\ge2g(B_3)\ge2$, using absence of a degree-four pencil on $B$. This is impossible.

### One-dimensionality

Every nonzero invisible element therefore has rank-one $C$. For two invisible lifts $a_i,a_j$, $a_i a_j/2\in\mathcal O_2$. Its induced block $C_i^\dagger C_j$ on $V$ has rank at most one and is alternating after pairing, hence zero. Its radical block $C_i C_j^\dagger$ is scalar of rank at most one, hence zero. Writing each rank-one map as a column in $D_2$ times a row represented by a vector of $V$, the first equality forces the image lines in $D_2$ to agree and the second makes the row vectors orthogonal. Each is fixed since a binary line has just one nonzero vector. Independent maps would now give a pointwise fixed isotropic plane in $V$, excluded in §4. Independence of maps is tested on the actual $M/2$ by faithfulness. If there is a visible nilpotent, $V^G=0$ excludes even one invisible rank-one map. Together with the trace obstruction and §4 this proves
\[
 \dim_{\mathbf F_2}\mathfrak n=1. \tag{8}
\]

## 6. Local factors and elimination of the threefold

In a finite commutative binary algebra with (8), exactly one local factor is nonreduced. Its radical squares to zero by nilpotence, its residue acts on the one-dimensional radical, so the residue field is $\mathbf F_2$ and the factor has dimension two. All other factors are fields. Lift the idempotents as above. If $r=4$ the rational complementary character must occur on a field factor of degree one. Otherwise it occurs in the nonreduced factor and the other rank-two part is reduced and wholly on $E$. On that part the trace pairing of the $E$-coordinate would have rank two, whereas §2 gives rank at most one for that coordinate. A degree-one field factor carrying the complement has no room for another coordinate.

We have therefore obtained orthogonal local idempotents $e_1,e_2$ for $E$ of rational local degrees one and two, and if applicable $e'$ for the complement. The unique nilpotent is on $e_2$. This says nothing yet about whether the quadratic **rational local algebra** is a field or a product. For $m=2\dim A/3=2$ or 4, the ranks on $M$ are $m,2m$ for $e_1,e_2$, and the remaining rank for $e'$. On $V$ subtract two at exactly the idempotent acting by one on $D_2$; on $T$ the first two ranks are 7 and 14. The images on $V$ are nondegenerate because the idempotents are self-adjoint.

An invisible nilpotent forces $D_2$ onto $e_2$ by its nonzero lower block, and its row gives a fixed vector in $e_2V$. Visibility requires $d=n=12$. This eliminates genus six and $d=11$. If $\dim A=3$ and $d=n=12$, the complement $e'V$ has dimension four or six, both forbidden. In the remaining threefold cases $n=12$, the nilpotent is invisible and $e_2V$ has dimension two.

* For $d=9$ average over the odd-order regular subgroup of §4. This is an orthogonal projector commuting with $e_2$, so the fixed part in $e_2V$ is nondegenerate and nonzero. Thus $e_2V$ is the whole fixed plane and the projector kills moving augmentation. The moving class has zero cohomological trace, hence zero constant-moving component in the odd-degree splitting. Adding parity at a fixed mark gives $e_2v'_x=0$ in cohomology. By §3 the image of $\alpha(e_2\bar T)$ in $H^1(U,\mathcal R)$ vanishes. Moving coordinates inject split into $Q$ by setting one fixed coordinate to zero; restriction from $B$ is injective. The remaining kernel costs at most two, not the required 13.
* For $d=10$ the plane is the two five-block indicators. Its perpendicular in the ten-coordinate description is the sum of the two five-letter augmentations. No stable plane $e_1V$ can lie there. The kernel on the two blocks is transitive on each block (a transporter within one block preserves both), hence in each projection contains a five-cycle. Its action on that augmentation is irreducible because 2 has order four modulo 5. Any nonzero projection of the putative plane would have to have dimension at least four.

## 7. The invisible sixfold and completeness

Here $P=A$, $m=4$. Invisibility gives $\dim e_1V=4$, excluding $d=12$. For $d=9$ the same averaging shows that the full fixed plane lies in $e_2V$. For $d=10$ the unique fixed line lies in $e_2V$. Thus $e_1V$ lies in moving augmentation. It yields a symmetric rank-four equivariant projector $q$ on the **full moving** permutation module, killing constants. For $d=9$ split off constants and use the augmentation; for $d=10$ use the ten-coordinate model, where the extra product of parities vanishes against the image. With a fixed letter chosen for parity, $e_1v'_x$ is exactly the projection $q m_\beta$ in its image system.

The rank of $q$ on compact $H^1(B,\mathbf F_2)$ is at most seven. Here one must not lose two dimensions to the kernel in (4). Take the extension of $e_1$ to the Jacobian with elliptic scalar **zero**; it is integral over $\mathbf Z_2$ because $e_1$ kills $D_2$. It takes $L_C/2$ into $M/2$ and kills $D_2$, so after projection it gives a map $I\to e_1V$. In $H^1(U,I)$ the images of $v_x,v'_x$ coincide since there is a fixed letter. Applying this map identifies $q m_\beta$ directly with the projected edge obtained using the extension. In particular if $e_1x=0\bmod2$ in the surface lattice the projected edge is zero: one can view it in $H^1(U,L_C/2)$ under the direct summand cut out by the extended idempotent, where $e_1(M/2)\simeq e_1V$. Thus the operation factors through $e_1T_{\mathbf Z_2}/2$ of dimension seven before restriction. Compact restriction is injective. The compact action used here can be defined by closing the orbits of ordered pairs as below.

For clarity the lower bound is a characteristic-zero argument that really does apply to this binary projector. The commuting matrices on a permutation module are precisely the matrices constant on orbits of ordered pairs. Lift entries orbit by orbit symmetrically to $\mathbf Z_2$ and iterate $3z^2-2z^3$. This gives a commuting symmetric idempotent $\hat q$ lifting $q$; it kills the constant line because the group is transitive and the scalar there is idempotent and even. Its rank remains four. Each ordered-pair orbit gives an integral correspondence by compactifying and normalizing the corresponding component of $B\times_{\mathbf P^1}B$. Both projections are finite. Their pull and trace restrict on the open to the permutation-matrix operation. Since restriction to the punctured curve is injective on $H^1$ over the coefficients in use, products, transpose and scalar extension give the asserted compact operations. In particular the lifted action is idempotent on the free $H^1(B,\mathbf Z_2)$ and its rank there equals its binary rank, by reduction of a direct summand.

Embed the finitely generated characteristic-zero field of the finitely many coefficients into $\mathbf C$. The ranks on cohomology are unchanged since the orbit operators are integral. The complex correspondence is symmetric, so its ranks on $H^{1,0}$ and $H^{0,1}$ agree by perfect cup duality, not by an assumption that the coefficients are real. On $f_*\mathcal O_B$ the orbit operators act by pulling functions to the normalized component and tracing to the other projection. They are regular through branch values by finite flat trace on smooth curves. The operator identities extend from the dense open on a vector bundle, and the induced $H^1(\mathcal O_B)$ action agrees with the correspondence by functoriality of pull and trace. The image bundle $\mathcal E$ has rank four and the operator kills the base functions. By (1) for $d=9,10$, all sections of $f_*\mathcal O_B(1)$ (meaning $(f_*\mathcal O_B)\otimes\mathcal O_{\mathbf P^1}(1)$) come from the base. Hence $H^0(\mathcal E(1))=0$ and
\[
 \chi(\mathcal E)=\chi(\mathcal E(1))-4\le -4,\qquad h^1(\mathcal E)\ge4.
\]
The complex rank on full $H^1(B)$ is at least eight, contradicting seven. The use of the same compact sextic in (1) and (5) is essential.

## 8. The visible sixfold: the grid and the remaining geometry

We now have $d=n=12$ and $N_W\ne0$. The radical $D_2$ must be on $e_1$, since otherwise $e_1V$ would be a forbidden four-space. Thus $e_1V$ is a nondegenerate plane and $e_2V$ has rank eight. The four triples and three quadruples form a $4\times3$ grid: the nonempty intersections have constant size dividing both 3 and 4. Denote the images on the two sets of labels by $H_4,H_3$. The first is $A_4$ or $S_4$ since transitive and containing a three-cycle from $K_0$. With $U_4$ the four-letter heart and $W$ the three-letter augmentation, splitting the odd three-letter module gives
\[
 e_1V=U_4,\qquad e_2V=\mathbf F_2^4\otimes W. \tag{9}
\]

### Local loops and the subdirect product

For a local loop write $M_0$ for monodromy on rational Prym cohomology. It commutes with $E$. Its eigenvalues are roots of unity by the local monodromy theorem applied to the smooth projective family over a punctured disk and its invariant summand (see [C. Robles, *Hodge Theory of Complex Projective Varieties*, Lemma 7.3 and Theorem 7.17](https://sites.math.duke.edu/~robles/hw_HT.pdf); degree one on curves is primitive). The generalized kernel of $M_0^{2^k}-1$ for large $k$ is the $E$-subspace for roots of 2-power order. Under reduction at 2 precisely these roots reduce to 1: odd-order roots retain their orders. By the characteristic polynomial, the number of non-1 eigenvalues counted with multiplicity on $e_2(M/2)$ must therefore be **twice** that on $e_1(M/2)$. This uses local loops, not quasi-unipotence of every group element.

If $H_3$ inertia has order three and $H_4$ inertia has 2-power order, the counts in (9) are eight against at most two, allowing $D_2$ on $e_1$. If both have order three, the four-letter permutation eigenvalues are $1,1,\zeta,\zeta^2$ and the three-letter augmentation eigenvalues $\zeta,\zeta^2$ in $\overline{\mathbf F}_2$. The counts are six against two or four, again impossible. Thus $H_3$ has only identity or transposition local inertia and is $S_3$ by transitivity and generation by local loops.

A proper subdirect product requires isomorphic nontrivial quotients of the two images, by taking the kernels over each identity. $A_4$ has neither a quotient $C_2$ nor $S_3$; the quotient $S_4\to S_3$ would leave kernel of order four over the three labels, excluded by $3\mid |K_0|$. Thus the group is the full product or the equal-sign subgroup of $S_4\times S_3$.

### Full product: why the lattice would have to split

Over $\overline{\mathbf F}_2$ the composition factors of $e_2V$ are two copies of $W$ and the factors of $U_4\otimes W$. For $S_4$ the latter is absolutely simple of dimension four: the two hearts factor through the natural $S_3=\mathrm{GL}_2(2)$ actions, each spanning its full matrix algebra (use the elementary transvections), independently. For $A_4$, $U_4$ splits into the two distinct inverse order-three characters, and their tensors with $W$ are distinct dual non-self-dual simples of dimension two.

Over a finite splitting extension at 2 the characteristic-zero $e_2$-space consists of two symplectic four-spaces, orthogonal by self-adjointness. Each residual semisimplification is self-dual: choose stable lattices by projection, use the dual lattice for the dual representation, and note that reduction has the same composition multiset for any stable lattice. For the last assertion rescale to nested lattices; the kernel and cokernel of the uniformizer on their finite quotient have identical composition multiset by additivity. This argument works for the base fundamental group, without assuming a semisimple binary representation. It also compares their sum with the original lattice after extension of scalars.

It follows that the four-dimensional constituent, or the pair of non-self-dual two-dimensional constituents, goes to one four-space; both $W$'s go to the other. The two multisets are disjoint. If the local quadratic algebra were a field the two spaces would be conjugate, and reduction and residue-field conjugation could not interchange nontrivial and trivial first-group action on the constituents. Thus the rational quadratic algebra splits over $\mathbf Q_2$. Project the original $e_2$ lattice to its two rational summands. If it were proper inside the sum of these projected lattices, the projections modulo the two intersections with the original lattice would yield isomorphic nonzero finite quotients (the lattice is a subdirect graph). A simple quotient would occur in both reductions, impossible. Therefore the lattice itself splits. The two field idempotents preserve the actual lattice and belong to $\mathcal O_2$ by saturation. This contradicts the local nonreduced factor of §6.

### Equal signs: forced elliptic intermediate curve

The possible nontrivial inertia pairs and their degree-12 defects, obtained by counting cycles in the grid, are

| four labels | three labels | defect |
|---|---|---:|
| transposition | transposition | 5 |
| four-cycle | transposition | 9 |
| double transposition | identity | 6 |
| three-cycle | identity | 6 |

With counts $a,b,c,d_0$ we have $5a+9b+6c+6d_0=42$ by Riemann–Hurwitz. On the intermediate trigonal curve $B_3$, $a+b=2g(B_3)+4$ is even and at least six, since $B$ has no degree-four pencil. Eight would leave only two above the initial cost 40, not a sum of increments four and six. Larger counts are impossible. Thus $g(B_3)=1$.

### The complete series for a four-to-one elliptic image of a plane sextic

We prove the geometric fact needed to exclude this case. Let $u:B\to Z$ have degree four with $Z$ elliptic, and $F_p=u^{-1}(p)$. We claim there is a degree-three line bundle $L_0$ on $Z$ with $2H=u^*L_0$ and
\[
 h^0(B,u^*L)=\begin{cases}6&L\simeq L_0,\\3&L\not\simeq L_0\end{cases}
 \qquad(\deg L=3). \tag{10}
\]
A general $F_p$ is not collinear. Otherwise residual effective pairs $R_p\sim H-F_p$ on the lines would have $R_p+R_q$ linearly constant for fixed $[p+q]\in\operatorname{Pic}^2 Z$. A moving degree-four divisor is impossible, so the sum would be a fixed divisor and the $R_p$ would take only finitely many values as $p$ varies with general fixed sum. But $u^*$ on $\operatorname{Pic}^0$ has finite kernel by the norm, a contradiction.

For general $p,q$, the eight reduced points $F_p+F_q$ move in a basepoint-free pencil by pullback from $Z$, so fail to impose independent conditions on cubics. If at least five lie on a line, any off-line point can be separated by the line times a conic through the other off-line points. Riemann–Roch would make that separated point a base point of the complete divisor. All eight on the line violate Bézout. With no five collinear, dependence forces a conic through all eight, as follows. A maximal line containing four leaves four independent on conics unless they are collinear, in which case use the union. A maximal line containing three leaves five independent on conics: to separate one, pair the other four avoiding lines through it (at most two lie in any direction). In each case restrict cubics to the line and use residual conics. If no three are collinear, a conic through five is smooth. Unless all eight are on it, at most seven lie there and are independent on its degree-six restriction; the at most three residual points impose independent conditions on lines. This proves the assertion.

For general $p$ even three collinear points in $F_p$ would force a line component in these conics and put general $F_q$ on the other line, impossible. The conics through $F_p$ form a pencil with base scheme exactly the four points (use two distinct pairings by lines and Bézout). After subtracting $F_p$ on $B$ this is a free degree-eight pencil constant on general $u$-fibres by the conic assertion. It descends to a degree-two map of $Z$ by function fields in characteristic zero. Thus $2H=u^*L_0$ for a degree-three bundle $L_0$.

The complete cubic embedding of $Z$ by $L_0$ pulls back to a net of conics since all sections of $2H$ are plane conics. Its plane rational map is dominant: a curve image would be the elliptic cubic, impossible by restriction to a general line in the rational plane. Substituting into that cubic gives a nonzero sextic vanishing on $B$, so it defines $B$ scheme-theoretically. Any plane base point would lie on $B$, where the net is free. We obtain a finite degree-four morphism $r:\mathbf P^2\to\mathbf P^2$ with $r^{-1}Z=B$. Finiteness follows from $r^*\mathcal O(1)=\mathcal O(2)$ ample.

In fact $r_*\mathcal O=\mathcal O\oplus\mathcal O(-1)^3$. The three quadratic forms constitute a regular sequence in the polynomial ring, with quotient Hilbert series $(1+t)^3$. Lifts of a homogeneous basis of that quotient freely generate over the polynomial ring in the three quadrics: generation by graded division, independence by the Hilbert series. Taking even degrees and regrading gives one generator in degree zero and three in degree one. Restrict by finite base change to $Z$; projection formula and elliptic Riemann–Roch give (10), since $\mathcal O_Z(1)=L_0$. For the trigonal bundle on $B_3$ the chosen pullback has four sections by (1), contradicting (10). This finishes the final case.

**Arrows and boundary of the result.** If a Jacobian arrow over the same base between pencils on $S$ returns $z\in E$, its adjoint composite at the endpoint just studied returns $z^2$. Rationality of $z^2$ implies rationality of $z$ by cubic degree. A construction through isogenies, Pryms, or other curves is covered if its composite is such an arrow. Even after a finite base extension, an arrow on the pulled-back original differential with a **constant** nonrational eigenvalue cannot occur: average its conjugates over a Galois closure, since the base fixes $\mathbf C$ and the original differential. This is not a prohibition on larger geometric endomorphism rings, nonconstant differential mixing, arbitrary compression from a cover, unrelated cycles on $S\times S$, or cubics of other normalized genera. It is not a proof of nonalgebraicity of any Hodge class.

## 9. Actual pencils on smooth sextics: exact moving degrees

The following strengthens the existence control. In the table the integers are the contact lengths at distinct general marks on **any** smooth sextic. Use the entire two-dimensional space when it is a pencil and otherwise choose a general vector two-plane.

| prescribed contacts | dimension of cubic space | $d$ | $g(C)$ |
|---|---:|---:|---:|
| $2,2,2,2$ | 2 | 10 | 6 |
| $2,2,2,1,1$ | 2 | 10 | 7 |
| $2,2,2,1$ | 3 | 11 | 7 |
| $2,2,2$ | 4 | 12 | 7 |

Here are details ensuring **exact** fixed divisor, not merely sufficient imposed contact. For each finite list of profiles of line, conic or cubic conditions supported at the general marks, including subprofiles and a single increased cubic condition, successive jets impose independent conditions up to exhaustion. Indeed restrict to the smooth sextic, choose the marks successively and use the nonvanishing Wronskian of a linearly independent system of functions in characteristic zero on the remaining system. Intersect the finitely many dense open conditions. This proves the dimension counts and prevents a forced extra jet at any given mark. A common line could account for at most two of the imposed lengths, leaving a space of residual conics of dimension at most $\max(0,6-(k-2))<10-k$ for $k=6,7,8$. A common irreducible conic accounts for at most five, leaving at most $\max(0,3-(k-5))<10-k$ lines. A common cubic is impossible. Thus no fixed plane component exists.

For $k=8$ the residual plane base cycle has degree one after subtracting the prescribed lengths. Over a dense open in the product of mark curves it gives a rational map to the plane: equivalently use the residual degree-one cycle in the length-nine complete intersection over its function field. If it generically lay on $B$, it would define a rational map $B^s\dashrightarrow B$. Any nonconstant such map depends on just one coordinate and there by an automorphism. Indeed restrict to general fibres in a variable on which it depends; the resulting rational maps of smooth curves extend and are automorphisms by Riemann–Hurwitz. There are only finitely many automorphisms, so one of these equalities with a coordinate projection composed with an automorphism holds on a dense set and hence rationally. If all general one-variable maps are constant, the map is constant (or use the vanishing differential in characteristic zero). But each mark belongs to a class of at least two equal multiplicities, and the residual point is invariant under permutations within such a class. Dependence on just one variable is impossible. A constant point on $B$ is excluded by first imposing that point on the nine-dimensional vector system of cubics through it and then the eight general jets: only one section remains. Thus the ninth plane base point is generically **off** $B$.

For $k=6,7$ the restricted complete series after subtracting the prescribed $Z$ is generated everywhere. At a marked point use the extra-jet test. At another point $p$, put $D_0=Z+p$ of length seven or eight. Every line meets this divisor scheme in length at most three and every conic in at most six, by the subprofile tests on $Z$. If a line meets it in length three, the residue of length at most five is independent on conics: choose a maximal line of length two or three and the residue is independent on lines (in the length-three residual case no three are collinear). This residual argument works for jets as well: intersection on $B$ takes the minimum of local lengths and the residual subtracts exactly that minimum. Restrict first to the line and then multiply by its equation. If the maximum line length is two, take a conic through a length-five subdivisor. It must be smooth since two lines, including a repeated line, can account for at most four. Its trace has length at most six, independent on the degree-six restriction of cubics, and the residue of length at most three is independent on lines. Thus $D_0$ imposes independent conditions in all cases. A general pencil in this generated series on a curve has no common zero, by the codimension-two condition at each point.

General plane members are smooth off the base by Bertini. At an off-mark base point singularity of all members would cost intersection at least four in addition to $k\ge6$, impossible. At a prescribed point for $k=8$, it would cost at least four instead of at most two, also impossible. For $k=6,7$ a simple contact ensures smoothness there. At a double contact take the tangent line there times a conic satisfying the other at most five conditions and avoiding the chosen mark, possible by the subprofile tests. This member is smooth there; so is a general one. The resulting genera follow from separability and §1. On the target these give genuine Pryms of dimensions five and six. The integral difference of diagonal and deck graph returns 2, the rational anti projector 1, and the elliptic projector 0. These examples do not assert existence at moving degree nine on every target.

## 10. The two cyclotomic controls and a smaller geometric factor

Drop the Picard-one and cubic-field assumptions. Use
\[
 S_0:\quad w^2=v^6+u^6-z^6\subset\mathbf P(1,1,1,3),\qquad a:(u,v,z,w)\mapsto(u,\zeta_3 v,z,w).
\]
The partial derivatives show the branch is smooth; the cover avoids the weighted vertex. In the chart $z=1$ the elliptic pencils are $v^3=G_t(u)$ with
\[
 G_6=1-u^3+t u^2(u-1),\qquad G_7=t(u^3-1).
\]
Homogenize in $(u,z)$. The binary cubics are generically squarefree (test $t=0$ for the first, $t=1$ for the second), giving smooth plane cubics. They are preserved fibrewise by $a$; this means preservation of the parameter, not pointwise fixing of the elliptic curve.

For $G_6$ the common base equations give $u=0$, $v^3=1$ of length two each, and $u=1,v=0$ of length three. The substituted sextic $G_6^2+u^6-1$ has coefficient $-2t$ at order two at zero and a simple root at one; there $G_6$ also has a simple root so $u-1$ has order three on the elliptic cubic. For $G_7$ the three points $u^3=1,v=0$ have length three each, and
\[
 G_7^2+u^6-1=(u^3-1)\big((t^2+1)u^3+1-t^2\big).
\]
Each first-factor root pulls back with order three. These lengths exhaust nine in each case, so there are nine residual moving simple contacts by generic separability on the smooth sextic. The branch counts are respectively ten and twelve, and the normalizations are connected of genera six and seven. The invariant field for $a$ is $K(u,w)$: adjoining $v$ has degree three by the nontrivial action. In the first row divide $w$ by $u$ to obtain a squarefree quartic double cover; in the second one obtains a squarefree sextic. Squarefreeness follows from the preceding contact check and separability away from the base (a further multiple root away from $v=0$ would be multiple on the cubic); the leading terms are generically nonzero. The quotients have genera one and two. The deck involution $\iota$ acts as $-1$ on their Jacobians since the further quotient is rational. Therefore
\[
 e=\frac{1-\iota}{2}\left(1-\frac{1+a+a^2}{3}\right)
\]
has image dimension $5-1=6-2=4$ and carries a unital $\mathbf Q(\zeta_3)$-action. This concerns the anti, non-$a$-invariant part, not the entire Prym.

Writing $G_t=A+tB_0$ and differentiating $v^3=G_t$ gives
\[
 \Omega=\frac{du\wedge dv}{w}=dt\wedge\eta,\qquad
 \eta=-\frac{B_0(u)}{3v^2w}\,du.
\]
The displayed relative form is regular on the smooth normalized generic fibre because it is obtained from the resolved regular two-form over the smooth base. We have $a^*\eta=\zeta_3\eta$, $\iota^*\eta=-\eta$. Thus $e$ returns 1 and $ae$ returns $\zeta_3^{-1}$. The symmetric sum on that block returns $-1$.

### The full transcendental field in both examples

In fact $\dim T(S_0)=2$. Consider the degree-72 map $S_0\to\mathbf P^2$, $[u:v:z:w]\mapsto[u^6:v^6:z^6]$, with group $\mu_6^2\times\mu_2$ scaling $u,v,w$. It is a free covering off the three coordinate lines and the line $U+V-Z=0$, four lines in general position. The character $\chi$ of $\Omega$ is the product of the two sixth-root characters and the deck sign. It is nontrivial on the pointwise inertia above each line: for $z=0$ take $(\xi^{-1},\xi^{-1},-1)$ with $\xi$ primitive of order six, equivalent to scaling $z$ by $\xi$. Each boundary stratum thus contributes zero to the $\chi$-part of compactly supported cohomology. On the free open the equivariant Euler characteristic is the regular representation times the Euler characteristic of the complement, by lifting cells, and $3-4\cdot2+6=1$. Since odd K3 cohomology vanishes and degrees zero and four are trivial representations, $H^2_\chi$ has dimension one. The conjugate has dimension one as well. Their sum is defined over $\mathbf Q$ by the character projector pair and is precisely the $(2,0)+(0,2)$ part; its rational orthogonal complement is algebraic by Lefschetz $(1,1)$. Thus $\rho(S_0)=20$. The field acting faithfully on this two-dimensional rational transcendental space contains $\mathbf Q(\zeta_3)$ and hence equals it (a nonzero vector gives an injection of the field into the space). Both pencil returns realize this entire field. Already $u=z$ splits on the double plane, visibly excluding Picard rank one.

### Genus seven: explicit descent to a Picard quartic

On the second pencil put $c:(u,v)\mapsto(\zeta_3u,\zeta_3^{-1}v)$ fixing $w$. It acts freely on the plane cubic since its three coordinate eigenpoints are not on the general cubic, hence freely on the normalized cover. The quotient has genus three. More explicitly put
\[
 x=u^3,\qquad y=uv,\qquad r=\frac{w}{x-1},\qquad h_0=r^2-t^2-1,\qquad Y=h_0 y.
\]
Then $y^3=t x(x-1)$ and $x=1+2/h_0$. These invariants recover the original field by adjoining $u$, so the quotient is exactly
\[
 Q_t:\qquad Y^3=2t\big((r^2-t^2)^2-1\big). \tag{11}
\]
It is a smooth plane quartic generically: the four finite roots are simple and the homogenized equation has nonzero derivative in the homogenizing coordinate at the sole infinity point. The deck involution becomes $r\mapsto-r$ and the quotient $Y^3=2t(s^2-1)$, $s=r^2-t^2$, is an elliptic curve, constant after a cube-root scaling. Denote the Prym of this last double cover by $\Pi$. It has dimension two and type $(1,2)$ by the integral computation of §2. In $JC$ the idempotent
\[
 e_* = \frac{1-\iota}{2}\,\frac{1+c+c^2}{3}
\]
projects up to isogeny onto the pullback of $\Pi$ by the quotient of degree three. It lies under $e$ because $a$ acts on (11) by $Y\mapsto\zeta_3Y$ with rational quotient. The selected differential itself descends:
\[
 \eta=-\frac{dx}{9y^2 r}=\frac{4\,dr}{9Y^2}.
\]
Thus $e_*$ and $ae_*$ already return 1 and $\zeta_3^{-1}$ respectively. This is a smaller, geometrically specified factor, not a dimension estimate.

### Geometric versus original-base multiplication on this surface

For this particular family one can go further:
\[
 \operatorname{End}^0_{\bar K}(\Pi)=(-3,2)_{\mathbf Q}\ \text{(division)},\qquad
 \operatorname{End}_K(\Pi)=\mathbf Z[\zeta_3],\qquad
 K_{\rm end}=K\big(\sqrt[6]{t^2(t^4-1)}\big). \tag{12}
\]
Here $K_{\rm end}$ is the smallest field of definition of all geometric endomorphisms of $\Pi$. We give the simplicity check and identify precisely the literature input for the last formula.

First an independent Hodge check of the quaternion inclusion on the smooth complex fibres. The holomorphic differentials on (11) have basis $dr/Y$, $dr/Y^2$, $r\,dr/Y^2$ by the local parameters at the four branch points and infinity. The first two are deck-anti and have opposite nontrivial cubic characters. Let $F_0=\mathbf Q(\zeta_3)$, $\theta=\sqrt{-3}$, and $\psi$ be the alternating polarization form on $H_1(\Pi,\mathbf Z)$. The lattice is free of rank two over the Eisenstein integers (a PID), and adjunction is conjugation since $a$ preserves the polarization. Define the Hermitian form $H_0$, linear in the first variable, by
\[
 \psi(\lambda x,y)=\operatorname{Tr}_{F_0/\mathbf Q}(\lambda H_0(x,y)/\theta)\qquad(\lambda\in F_0).
\]
Trace duality and adjunction give existence and Hermitian symmetry. In an Eisenstein basis $\det\psi=(\det H_0)^2$: the identity Hermitian matrix gives unimodular alternating form since $\operatorname{Tr}(\bar\zeta_3/\theta)=-1$ with $\theta=1+2\zeta_3$, and a Hermitian matrix contributes its norm determinant. The real complex structure $J$ is $F_0$-linear and unitary for $H_0$. Viewing $F_0\otimes\mathbf R=\mathbf C$, the two opposite characters give $J$-eigenlines $i,-i$; they are orthogonal and have opposite signs by definiteness of the Riemann form $\psi(x,Jx)$ up to convention. Thus $\det H_0=-2$ by type $(1,2)$. Choose an $F_0$-basis by determinant-one change diagonalizing $H_0$ to $(a_0,b_0)$ (start with a nonisotropic vector, complete with determinant one and orthogonalize). The rational map
\[
 j(x_1,x_2)=(b_0\bar x_2,-a_0\bar x_1)
\]
satisfies $j^2=2$, $j\lambda=\bar\lambda j$, and $H_0(x,jx)=0$. It interchanges the two orthogonal eigenlines antilinearly, so commutes with $J$. Clearing denominators gives a complex-torus homomorphism, algebraic for abelian varieties. This embeds the quaternion algebra $F_0+F_0j$; it is division since 2 is inert in $F_0$ and is not a norm, making $N(x)-2N(y)$ anisotropic.

If such a complex surface is not simple, it must be isogenous to the square of a CM elliptic curve. Indeed a product of nonisogenous elliptic curves has commutative endomorphism algebra, and $M_2(\mathbf Q)$ cannot contain a four-dimensional division algebra. There are only countably many such CM squares up to isogeny and only countably many surfaces in each isogeny class. But the curves (11) vary through uncountably many isomorphism classes: the order-three quotient has branch set $\{\infty,\pm\sqrt{t^2+1},\pm\sqrt{t^2-1}\}$, with nonconstant cross ratio already among the four finite points. Each fixed genus-three curve has finite automorphism group and thus permits only finitely many such branch configurations up to projectivity and ordering. The elliptic quotient is constant over $\mathbf C$ up to isomorphism. If the Pryms all belonged to countably many isogeny classes, so would the Jacobians, and only countably many principal polarizations are possible up to isomorphism on these countably many abelian varieties. This contradicts [classical Torelli for curves, J. S. Milne, *Jacobian Varieties*, Theorem 12.1(a)](https://www.jmilne.org/math/xnotes/JVs.pdf). A proper rational idempotent over $\bar K$ would descend to a finite cover and spread, after clearing denominators, over a nonempty open, with constant nontrivial rank on homology. It would make the complex Pryms nonsimple there, contradicting this argument. Thus $\Pi$ is geometrically simple.

For the generic geometric action and its precise field use [J. Laga and A. Shnidman, *The geometry and arithmetic of bielliptic Picard curves*, Proposition 6.1 and Lemma 6.2](https://arxiv.org/html/2308.15297v3#S6.Thmtheorem1) and [Corollary 6.6](https://arxiv.org/html/2308.15297v3#S6.Thmtheorem6). For their smooth model $y_0^3=x_0^4+A_0x_0^2+B_0$ in characteristic different from 2 and 3 the geometric order contains the indicated cubic generator and $j$ with the above relations, and in the simple case is that quaternion order; the endomorphism field is obtained by adjoining $\zeta_3$ and a sixth root of $16B_0(A_0^2-4B_0)$. The needed **monic** change in (11) is $x_0=(2t)r$, $y_0=(2t)Y$. Setting $c_0=2t$ gives
\[
 A_0=-2c_0^2t^2,\quad B_0=c_0^4(t^4-1),\quad
 16B_0(A_0^2-4B_0)=64c_0^8(t^4-1).
\]
This is nonzero and has sixth-power class $t^2(t^4-1)$ in $\mathbf C(t)$. A simple zero at any fourth root of unity gives degree six by Eisenstein, cyclic since the constants contain the roots of unity. Finally the corner of $e_*$ returns its unit to one. Its $K$-endomorphism algebra is a division algebra by simplicity, so that return is injective into $\mathbf Q(\zeta_3)$ and already contains this field via $a$. The integral ring is the full Eisenstein order since the latter is maximal and acts integrally. This proves (12).

The control thus distinguishes three things explicitly: an original-base nonrational action, further geometric operations requiring a genuine field extension, and an entirely different Hodge field from that of the target. None furnishes a nonscalar class on the Picard-one real-cubic square.

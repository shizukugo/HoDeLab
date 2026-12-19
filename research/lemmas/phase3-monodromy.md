# Phase III · Moving the nodes, moving only their Hessians

These are deductions for review, not claims about priority. The key constraint is that **monodromy differences of relations pair to zero modulo a known integer with every relation**. It works even when the cap of a filling is unknown. It gives both a Betti-number relaxation for doubly transitive families and a test with disconnected incidence and higher defect. A separate fixed-node Hessian test excludes an entire class of constructions. In particular, on every ambient fourfold in the question we construct dense, doubly transitive families with the nonsquare count and actual isolated cusp meridians, but prove that their defect is **zero**. A disconnected three-orbit example on a quadric passes the modified test even though the total-count test fails.

No algebraicity hypothesis is used. The general existence problem is not settled. The topological inputs are reconstructed below for fourfolds; compare [N2](../proofs/nodal-links.md), [U1](../proofs/unrestricted-defects.md), [U4](../proofs/residue-rank.md) and [C4–C5](oriented-nodes.md). We need neither the sparse support assertions nor a converse to the adjoint period test.

## 1. The lattice on which returning loops act

Fix a smooth connected projective complex fourfold $X$, a very ample $A$, $h=c_1(A)$, $V=\int_X h^4$, $T=\exp\operatorname{tors}H_2(X,\mathbf Z)$ (one for zero torsion), $d\ge2$, and a section $i:D\hookrightarrow X$ of $A^d$ with just $s>0$ ordinary double points $\Sigma$. Write $b_j$ for ordinary rational singular Betti numbers. Until using the arithmetic detection test we do not need $b_2(X)=1$.

Remove small disjoint open node balls and denote the exterior by $E$. Give each link an arbitrary choice of generator of its $H_3=\mathbf Z$. Let
$$
 R=\ker(\mathbf Q^\Sigma\longrightarrow H_3(E,\mathbf Q)),\qquad K=R\cap\mathbf Z^\Sigma,\qquad k=\dim R.
$$
In particular $K$ is saturated: $K/pK\to\mathbf F_p^\Sigma$ is injective at **every** prime. It is not defined by taking a kernel modulo $p$.

* The pair sequence and coning off the links identify $R$ with the boundaries $r(z)$ of $z\in H_4(D,\mathbf Q)$. There is a common nearby smooth section $D'$ obtained by adding a small multiple of a section nonvanishing at the nodes: use the local equation divided by that section, the Morse lemma, and compactness away from the balls. In the quadratic chart $\sum z_i^2=0$, the link projects by normalized real part to $S^3$ with fiber $S^2$ (the unit tangent sphere bundle), and the Milnor piece is the tangent disk bundle. Projection and boundary inclusion induce isomorphisms on $H_3$ integrally by the sphere-bundle sequence and zero Euler class. The exteriors are identified by proper submersion with boundary. Mayer–Vietoris thus identifies link relations with relations among the vanishing spheres in $D'$, integrally as well: the boundary-to-Milnor map on the sum of the $H_3$ is an isomorphism, so a tuple in that sum dies in $D'$ exactly when its exterior image is zero.
* The relative groups $H_5(D',E)$ and $H_4(D',E)$ vanish by excision and Poincaré–Lefschetz duality on the Milnor pieces ($H^1,H^2$ of $S^3$ vanish). Thus $H_4(E)\simeq H_4(D')$. Over $\mathbf Q$ the map from here to $H_4(X)$ is injective: in duality coordinates it is multiplication by $dh$ on $H^2(X)$ by weak Lefschetz, projection formula and hard Lefschetz. The exterior maps into $X$ through $D$ and $D'$ are homotopic. Thus $H_4(E,\mathbf Q)$ injects also into $H_4(D,\mathbf Q)$ and is precisely the kernel of the boundary. In particular
$$
 k=b_4(D)-b_2(X).
$$
For $y(z)=\operatorname{PD}_X i_*z$ the primitive projection to $P=\ker(h:H^4(X,\mathbf Q)\to H^6(X,\mathbf Q))$ therefore factors through a map $\rho:R\to P$.
* Each $r\in K$ admits an **integral** filling of $Tr$, not necessarily of $r$. Indeed its integral vanishing sum is torsion in $H_3(D',\mathbf Z)$, of exponent dividing $T$ by integral Poincaré duality, the universal coefficient sequence in degree three, and integral weak Lefschetz on $H_2$. Use the integral link comparison and pair sequence above after multiplication by $T$.

Here are the intersection and algebraicity facts we will use. For integral fillings $z,z'$ one has
$$
 r(z)\cdot r(z')\equiv\int_X y(z)y(z')\pmod d. \tag{1}
$$
Blow up $X$ at the nodes by $\pi$, write $j:\widetilde D\hookrightarrow\widehat X$ for the smooth strict transform, $g=\pi j$, $E_x$ for the exceptional three-planes and $Q_x=E_x\cap\widetilde D$ for the quadric surfaces. An integral lift of $z$ exists by the homology sequence of the collapsed quadrics and $H_3(Q_x)=0$. Let $b\in H^2(\widetilde D,\mathbf Z)$ be its dual. If $b|_{Q_x}=(u_x,v_x)$ in the two ruling classes, the link coordinate is $\pm(u_x-v_x)$: the circle boundary of the normal bundle has Euler class $-(1,1)$, and restriction on $H^2$ takes the quotient by this vector, dual to the homology boundary. In the blowup splitting, $j_*b$ has ambient part $y(z)$ and exceptional components of magnitude $|u_x+v_x|$ (pair with the class of a plane on $E_x$, of square $-1$). The self-intersection formula gives
$$
 \int_X y(z)^2-\sum_x(u_x+v_x)^2
 =d\int_{\widetilde D}g^*h\,b^2-4\sum_x u_x v_x,
$$
since $[\widetilde D]=d\pi^*h-2\sum E_x$. Polarize the resulting norm identity over the integers **before** reduction, proving (1).

If $b_2(X)=1$, $b$ is of type $(1,1)$. Indeed the kernel of restriction in degree two to the quadrics comes from $H^2(D,\mathbf Q)$ by the pair sequence and contraction; this group comes from $X$ since $X\setminus D$ is smooth affine of dimension four (compact-support duality and vanishing above degree four). The quadrics have only type $(1,1)$ in degree two, as does $H^2(X)=\mathbf Q h$. Apply Hodge decomposition to the restriction from the smooth resolution. Thus $b$ gives a divisor by the divisor theorem, $y(z)$ is algebraic, and its primitive part $y(z)-(\int h^2 y(z)/V)h^2$ is algebraic. In particular if $\rho=0$, for any list $r_a\in K$ and integral fillings $z_a$ of $Tr_a$, with $e_a=\int h^2 y(z_a)$,
$$
 VT^2\,r_a\cdot r_b\equiv e_a e_b\pmod d. \tag{2}
$$
This does not require division modulo $d$ by $T$ or $V$. Nonzero $\rho$ gives a nonzero primitive algebraic direction, enough for the primitive rational Hodge space when its dimension is one.

### Returning loops and their signs

A family means a morphism from a smooth connected complex quasi-projective base to $|A^d|$ in this **fixed** $X$, with exactly $s$ nodes, the singular incidence finite étale over the base. The Morse lemma with parameters near labeled nodes and proper submersion on the exterior give transport of link pairs. The permutation image on nodes is transitive exactly when the finite cover is connected, by ordinary covering theory; a connected base alone says nothing of the kind. A connected ordered-distinct-pair cover gives double transitivity. On link homology there is instead a signed permutation group $G$. It preserves $R$ and $K$. Even loops in *different* such families through the same $D$ can be used together: take the group generated at $D$. Each transported homology class has unchanged pushforward to the fixed $X$ by the homotopy of inclusions along the path. In particular $\rho$ is invariant with trivial target; averaging over this finite group gives $\rho(R)=\rho(R^G)$.

Along a path returning to a marked node, use periodic complex frames for the tangent space and equation line along the loop (complex bundles on a circle are trivial). Let $\Delta$ be the determinant of the four-variable Hessian. The sign on the link is the continuation sign of $\sqrt\Delta$. Indeed Morse frames reducing the form to the identity have determinants proportional to $1/\sqrt\Delta$. For transitions of the quadratic model the determinant character of $O(4,\mathbf C)$ is precisely its action on $H_3$ of the link: $SO(4,\mathbf C)$ is connected, and a real reflection has degree $-1$ on the real-part sphere. Connectedness also follows by factoring into an even number of reflections and deforming the reflecting nonisotropic vectors pairwise together. A germ transition preserving the quadratic form deforms to its derivative by rescaling on punctured neighborhoods. Coordinate changes multiply $\Delta$ by squares and rescaling the equation multiplies it by a fourth power. Thus the sign is intrinsic. A smooth surface contained in a fiber and smooth at a node supplies a unit link generator: rescale its germ to its tangent isotropic two-plane, on which real-part projection is a real linear isomorphism. The rescaled links are isotopic by $C^1$ convergence and transversality to the sphere. A continuously varying such surface fixes this choice along the node path.

Consequently one negative stabilizer in a transitive family kills $\rho$ (every invariant vector has constant absolute value and must then be zero). It need **not** kill $R$. A loop round an ordinary two-node collision with local equation $(u^2-t)^2+x^2+y^2+z^2=0$ exchanges the two nodes. At $u^2=t$ its marked determinant is a nonzero constant times $t$, of order **two** in $u$. The loop squared acts positively, so the two exchange signs are equal, not necessarily both positive in preassigned coordinates. In contrast $u^3+t u^2+x^2+y^2+z^2=0$ at $u=0$ has odd order one in $t$; its other critical value is $4t^3/27$, not zero for $t\ne0$. Neither chart by itself asserts a global family.

## 2. A modular constraint on the entire monodromy action

Set $M=d/\gcd(d,T^2)$. Then
$$
 \boxed{\quad M\mid ((g-1)r)\cdot r'\quad(g\in G,\ r,r'\in K).\quad} \tag{3}
$$
Transport an integral filling of $Tr$ around a loop and subtract the starting filling. Its pushforward is zero, its boundary $T(g-1)r$. Pair with an integral filling of $Tr'$ in (1). This proves (3) for each loop and hence for products as well. In particular this is not a consequence of assuming the primitive image zero.

### Positive defect instead of an exact Betti number

Suppose $s\ge2$ and the permutation action is doubly transitive. For a positive integer $a$ put $u(a)=\prod_{p}p^{\lfloor v_p(a)/2\rfloor}$, the largest integer whose square divides $a$. Then
$$
 M\nmid s\,u(s-1)\quad\Longrightarrow\quad k\le1. \tag{4}
$$
This bound does not use an a priori bound on $k$. If $b_2(X)=1$, under this divisibility exclusion **$b_4(D)>1$ suffices** in place of $b_4(D)=2$, provided $VT^2s$ is nonsquare modulo $d$. For example in prime degree $d=p$ the nonsquare condition already excludes $p\mid VTs$, and (4) holds unless $s\equiv1\pmod{p^2}$. No assertion about that exceptional congruence is needed.

**Proof.** Let $P_R$ be the rational orthogonal projector onto $R$. For any $L>0$ clearing its entries, $LP_R e_i\in K$ for every coordinate unit $e_i$. Use these as $r'$ in (3). Since $(g-1)r\in R$, every coordinate of $(g-1)r$ is divisible by $M/\gcd(M,L)$. If $M\nmid L$, reduction of $K$ at any prime dividing this quotient injects into the invariant part of the signed coordinate representation over that field. Under ordinary transitivity this has dimension at most one, including in characteristic two: one coordinate determines the rest.

The projector commutes with $G$, so double transitivity gives diagonal $k/s$ and a common **absolute** off-diagonal entry $a\in\mathbf Q$. Idempotence gives $(sa)^2=k(s-k)/(s-1)$. The reduced denominator of $sa$ has square dividing $s-1$, so one can take $L=s\,u(s-1)$. This proves (4). For $k=1$ the transitive signed action on this rational line is by signs; a generator has constant nonzero absolute entries. Normalize it to $r_i=\pm1$ in $K$. Equation (2) would force $VT^2s$ to be a square modulo $d$, so $\rho\ne0$ under the nonsquare test. This final one-dimensional step requires only transitivity, and works also for $s=1$. The line must then be pointwise invariant, by invariance of $\rho$.

### Disconnected incidence: use the block sizes, not their sum

There is a version requiring neither transitivity nor defect one. Fix an odd prime $p\mid d$ with $p\nmid VT$. On the node set draw any known **signed exchanges**, i.e. loops acting by $e_i\mapsto\epsilon e_j$, $e_j\mapsto\epsilon e_i$, $\epsilon=\pm1$, and the identity on all other link coordinates. Mark vertices admitting a loop flipping just their coordinate. One can use as few loops as desired; unexamined vertices count as singleton components. Delete each component with a marked vertex or a negative product of signs around a cycle. Let the remaining component sizes be $t_1,\ldots,t_c$. Disconnected incidence is allowed, and this graph need not give the full monodromy orbits.

For an exchange, (3) with $r'=r$ gives $M\mid(r_i-\epsilon r_j)^2$. For an isolated flip it gives $M\mid2r_i^2$. Since $p\mid M$, every vector in $K/pK$ is zero on the deleted components and constant up to the prescribed signs on each other component. Hence $k\le c$. A useful rational strengthening: if $M\nmid4$, the signed exchange equalities already hold on $R$. Otherwise a nonzero difference $(g-1)r$ would put $e_i-\epsilon e_j$ in $K$ by saturation, and using this vector twice in (3) forces $M\mid4$. Likewise $M\nmid2$ makes an isolated flip kill its coordinate on $R$.

Assume $b_2(X)=1$. If $\rho=0$, there must be a totally isotropic subspace of dimension $k$ over $\mathbf F_p$ for the diagonal form
$$
 \mathcal Q=\langle VT^2 t_1,\ldots,VT^2 t_c,-1\rangle. \tag{5}
$$
Indeed choose an integral basis $r_a$ of $K$ and append to its signed component coordinates modulo $p$ the scalar $e_a$ of (2). These rows remain independent by saturation, and pair to zero by (2). The signs used to trivialize each surviving component disappear in the dot product. No lift of a modular relation is being postulated.

In particular if no $t_j$ is divisible by $p$, **either** of the following proves $\rho\ne0$:

* $2k>c+1$;
* $2k=c+1$ and $(-1)^k\det\mathcal Q$ is a nonsquare in $\mathbf F_p$.

For a nondegenerate form an isotropic subspace lies in its orthogonal complement, and at half dimension the Gram matrix in a basis extending it has blocks $\left(\begin{smallmatrix}0&B\\B^t&C\end{smallmatrix}\right)$ with determinant $(-1)^k\det(B)^2$. In particular **three blocks and $k\ge2$** suffice if $-Vt_1t_2t_3$ is a nonsquare. Two blocks and $k=2$ need no nonsquare assumption if the block sizes are units. If a size vanishes modulo $p$, the injection into (5) still holds but these nondegenerate bounds cannot simply be applied. None of the tests permits using the total number in place of the block sizes.

## 3. A fixed-node obstruction computable from quadratic jets

For any single $D$ one can enlarge its supply of returning loops **without deforming the point set**. Put $W=H^0(X,I_\Sigma^2 A^d)$, or take any complex linear subspace containing a defining section of $D$. The open $U\subset W$ of nonzero equations having exactly these nodes and no other singularities is nonempty. Indeed impose the open Hessian conditions first. In the singular incidence the marked graphs there are open as well as closed: the four critical equations are étale over the base near each graph by the Hessian, and the value equation vanishes on the graph. The complement of the graphs in the singular incidence is then proper over this base, so its image is closed. The open $U$ is smooth and connected, mapping to $|A^d|$ by projectivization, and has constant node sections. The same argument applies to a linear coefficient space mapping to equations, with the zero equations omitted.

In fixed frames let $\Delta_x$ be the determinant of the Hessian at $x$ as a degree-four polynomial on $W$. For every irreducible factor $F$ of the product of these polynomials there is a loop acting diagonally by
$$
 e_x\longmapsto(-1)^{\operatorname{ord}_F\Delta_x} e_x. \tag{6}
$$
Take a small transverse disc at a smooth general point of $F=0$, avoiding other irreducible components of $W\setminus U$ and the other factors. The punctured disc is in $U$; connect to the reference point within $U$. This gives (6) by the square-root rule, even if the central fiber is worse than a cusp. A path to the disc does not permute the fixed nodes.

Thus $R$ splits into subrelations on the sets of nodes having the same square class of $\Delta_x$ in $\mathbf C(W)^*/\mathbf C(W)^{*2}$. Indeed the parity columns in (6) give the characters of the generated diagonal sign group, and averaging against each character is projection onto those coordinates. Unique factorization and the existence of complex square roots of constants identify equality of the columns with equality of square classes. Only the **square** determinants can contribute to $\rho$, by averaging. If all determinants are nonsquare then $\rho=0$ on this very $D$, even if one passes to a cover removing the negative loops in some originally proposed family. If the determinants are distinct up to scalar and irreducible, there is a separate flip at every node and $M\nmid2$ implies $k=0$.

### A jet rank bound and its equality case

Let $\Lambda_x\subset\operatorname{Sym}^2 T_x^*X$ be the linear image of $W$ at $x$ after trivialization. Where $\Delta_x$ is a square one necessarily has
$$
 \dim\Lambda_x\le7;\qquad
 \dim\Lambda_x=7\ \Longrightarrow\ \Lambda_x=\{Q:Q|_{P_x\times P_x}=0\}
 \quad\text{for a fixed two-plane }P_x\subset T_xX. \tag{7}
$$
In particular if the ranks are at least eight everywhere, detection is impossible. Under transitivity of *any* other family through $D$, one such node suffices: the extra fixed-node loops can be used alongside its loops. The rank-seven space shown actually has square determinant, since its matrices are $\left(\begin{smallmatrix}0&B\\B^t&C\end{smallmatrix}\right)$ of determinant $\det(B)^2$.

**Linear algebra proof.** A square in the rational function field is a polynomial square here by unique factorization. Pass to $\Lambda=\Lambda_x$ by a linear splitting of the image map. For every invertible $Q\in\Lambda$ and $\ell^2\in\Lambda$, the determinant along $Q+t\ell^2$ is
$$
 \det Q\,(1+t\,\ell^t Q^{-1}\ell).
$$
It must be constant, being a square of degree at most one. If also $m^2\in\Lambda$, substitute $Q+t m^2$ for $Q$ and differentiate the vanishing inverse pairing at zero. This gives $(\ell^tQ^{-1}m)^2=0$. Thus **all** the rank-one directions span a totally isotropic space in the dual, of dimension at most two. When the span has dimension two, its annihilator is a common two-plane of vanishing of all $Q$: for every invertible $Q$ the inverse sends the span onto its annihilator, and invertibles are dense.

Suppose $\dim\Lambda\ge7$. Its projectivization meets the Veronese threefold of rank-one squares in $\mathbf P^9$ by projective dimension. Take such an $\ell^2$. The restrictions to $\ker\ell$ are singular ternary symmetric matrices by the vanishing cofactor $\ell^t\operatorname{adj}(Q)\ell=0$. Their linear space has dimension at least $\dim\Lambda-4\ge3$. For clarity, every linear space of singular ternary symmetric matrices of dimension at least three has dimension three and either a common kernel vector or a common plane on which all forms vanish. It contains a rank-two matrix (two independent squares already sum to rank two). Put this matrix in the form $\operatorname{diag}(1,1,0)$. Expanding the determinant after adding $t$ times any other matrix forces bottom-right entry zero and the remaining last column $v$ to satisfy $v^tv=0$. If always zero we have the common kernel case, of dimension at most three. Otherwise $v$ ranges in a fixed isotropic line $\mathbf Cw$ by linearity. Writing $C$ for the top $2\times2$ block, the cubic coefficient then gives $w^t\operatorname{adj}(C)w=0$ whenever $v\ne0$, hence identically. Equivalently $w^t C w=0$, proving vanishing on the plane spanned by $(w,0)$ and the last basis vector. This again leaves dimension at most three.

Consequently $\dim\Lambda=7$ and the restriction kernel contains all forms divisible by $\ell$. In the common kernel case the restriction image is the full binary symmetric space, so two independent squares there lift to squares in $\Lambda$ by adjustment in this kernel. Together with $\ell$ this contradicts the dual isotropic bound. In the other case all forms in $\Lambda$ vanish on the indicated plane, and dimension gives (7).

There is also a smaller input test for the full $W$. The differentials at $x$ of **all** equations of $\Sigma$ of degrees $a\le d/2$ span at most two directions if $\Delta_x$ is square. Indeed their squares occur in $\Lambda_x$ by squaring the equations and padding to degree $d$ with a section nonzero at $x$. At rank two their common kernel is a plane of vanishing for every Hessian. This is a tangent-space constraint, not existence of a surface integral to such planes.

## 4. A dense family on every $X$: right count, connected incidence, wrong Betti number

Fix any odd prime $p\nmid VT$. Take arbitrarily large $d=2m+1$ divisible by $p$. Here $m\equiv-1/2\pmod p$. Choose $1\le u\le p-1$ so $m^3(m-u)$ is a nonzero nonsquare modulo $p$: the omitted value at $u=0$ is a square, and the affine function is bijective modulo $p$. Set
$$
 (a_1,a_2,a_3,a_4)=(m,m,m,m-u).
$$
Use ordered tuples $g_i\in H^0(X,A^{a_i})$ cutting out a transverse zero-dimensional complete intersection $S$, and independent coefficients $c_{ij}\in H^0(X,A^{d-a_i-a_j})$, $i\le j$. Map to $|A^d|$ by
$$
 f=\sum_{i\le j}c_{ij}g_i g_j. \tag{8}
$$
The parameter base is the open in this product of vector spaces where the stated intersection condition holds and $f$ has exactly the nodes $S$. It is smooth, connected and nonempty. Indeed successive Bertini gives transverse tuples and
$$
 s=|S|=V m^3(m-u)=\frac{V}{16}d^4+O_{X,p}(d^3).
$$
For fixed such a tuple the system is base-point-free off $S$ by the diagonal terms, hence smooth there for a general choice. At each point of $S$ the $g_i$ in local frames give coordinates and the coefficient values give all quadratic forms. General Hessians are simultaneously nonsingular at the finite set. Openness follows as in §3, étale locally labeling the common zeros. The node incidence is exactly the pullback of the common-zero incidence, proper with finite fibers and étale by transversality (at the nodes the singular scheme is reduced). It is connected, even with connected ordered-pair cover: over $X$ or $X^2\setminus\Delta$ the equations that all $g_i$ vanish at the one or two points cut out a vector bundle in the full tuple-and-coefficient space by very ampleness. Restrict to the nonempty good open; the resulting incidence is irreducible. In particular the permutation action is doubly transitive. The count passes the required test since $VT^2s=(VT)^2 m^3(m-u)$ is nonsquare modulo $p\mid d$.

**But every fiber has $k=0$.** For fixed tuple, all residual degrees $d-a_i-a_j$ are positive. Thus at two distinct points one can prescribe the pair of Hessians independently. Each determinant in the coefficient space is irreducible: singular symmetric matrices form the closure of the rank-three congruence orbit, the determinant has multiplicity one at rank three, and a surjective linear pullback just adds free variables. Pairwise independence makes these determinants nonproportional. By (6) each isolated flip occurs. Since $p\mid M$, (3) and saturation force $k=0$. Thus $b_4(D)=1$ when $b_2(X)=1$. This is not merely the unconstrained interpolation range: $h^0(X,A^d)=Vd^4/24+O_X(d^3)$ by Serre vanishing and Riemann–Roch, strictly smaller than $s$ eventually.

**Actual cusp boundary.** At any chosen $x\in S$ prescribe the coefficient values giving quadratic term $g_1^2+g_2^2+g_3^2$ in local coordinates, and require the derivative of $c_{44}$ in the $g_4$ direction nonzero in these frames. This is a nonempty open condition under the values, by first-jet generation of the positive powers. The cubic restricted to the kernel is nonzero; eliminating the nondegenerate three variables by the analytic Morse lemma with parameter leaves a one-variable germ of exact order three. Thus the central singularity is $A_2$. Other marked Hessians can all be made nonsingular by two-point separation. The coefficient variations vanishing at $x$ are base-point-free for (8) away from $S$ (use a diagonal term nonzero at the given point), so Bertini also excludes extra singularities there. Vary the missing quadratic coefficient transversely on a general line: the determinant at $x$ has simple zero, and the punctured small disc lies in the good open, since a general such line meets that open. The other marked determinants are units. This realizes the isolated negative meridian geometrically, not just as a putative boundary equation.

**Control at the degree boundary.** Take instead $d=2a$, all four $a_i=a$ and constant coefficients giving a nonsingular quadratic form $C$. For arbitrarily large $a$ divisible by an odd prime not dividing $T$, the same good-open argument works with $s=Va^4$. In the full coefficient family the determinants at every point of a fixed tuple are nonzero constants times $\det C$, so a rank-three meridian flips **all** coordinates together. Here $k=1$, not zero. To see this, fix a nonsingular form, say $g_1g_2+g_3g_4$ after linear change. General tuples give a smooth surface $g_1=g_3=0$ in the section, giving a full unit relation and orienting the links on the open where the surface is smooth. This open is nonempty: for general tuples Bertini gives the surface, and goodness for a fixed nonsingular form follows from goodness for general forms and change of basis of the four sections. The ordered-pair incidence for these tuples is irreducible as above. For this unsigned doubly transitive subgroup the complement of constants is irreducible over $\mathbf C$: the permutation commutant has dimension two by the diagonal and off-diagonal orbits, so complete reducibility gives the assertion. A second relation would therefore give all coordinates, hence $K=\mathbf Z^s$. Applying (3) with the common flip and a coordinate unit would force $M\mid2$, impossible. The entire connected good open has $k=1$ by local triviality. The common flip kills $\rho$ and $VT^2s=(VT a^2)^2$ is a square. The change from a common sign character to individual characters is essential.

## 5. A disconnected diagnostic with $b_4(D)=3$ and square total residue

This example tests (5) on a single actual family; it is **not** a construction on an unknown fourfold. Let $X=Q^4\subset\mathbf P^5$ be a smooth quadric, $A=\mathcal O_X(1)$. Then $V=2$, $T=1$, $b_2=1$ by integral weak Lefschetz, and $b_4(X)=2$: $c(T_X)=(1+h)^6/(1+2h)$ gives $\int c_4=6$, and weak Lefschetz and duality give all other Betti numbers. A plane $Y$ exists by the split equation $\sum_{i=0}^2 x_i y_i=0$, taking $y_i=0$. Its normal bundle has Chern class $(1+h)^3/(1+2h)$ on $Y$, so $Y^2=1$ and $[Y]$ is not a rational multiple of $h^2$ by degree and square. Thus the primitive rational Hodge dimension is one, already accounted for independently.

Let $Z$ be cut out on $X$ by a varying linear form $l$ and quadric $q$, smooth and meeting $Y$ transversely at two distinct points $C$. This is a nonempty open by Bertini on $X$ and on $Y$ (the restrictions cut a line and a reduced degree-two divisor there); the smooth complete intersection is connected by weak Lefschetz. For large $d$ use the equations
$$
 f=\sum_{i=0}^2 y_i(l b_i+q c_i),\qquad b_i\in H^0(X,A^{d-2}),\quad c_i\in H^0(X,A^{d-3}).
$$
Use the open in the vector space of tuples $(l,q,b_i,c_i)$ with the stated conditions on $Z,C$ and the following goodness conditions. Off $Y\cup Z$ the system is base-point-free, so the general section is smooth there. At each private point of either surface the displayed products generate its ideal locally, so their conormal values span, and arbitrary conormal jets of order two are possible by the free coefficients. At $C$ their quadratic terms span all mixed products in the two transverse pairs of local ideal coordinates. Thus general mixed matrices are invertible at both points. On each surface the conormal section of $N^*\otimes A^d$ has simple zeros there and has only simple zeros elsewhere by the value and first-jet incidence count (two equations and a singular $2\times2$ derivative impose three conditions at a point varying in dimension two). A simple conormal zero gives a node by the invertible mixed Hessian block. These conditions give a nonempty smooth connected open, mapping by $[f]$ to the required linear system. For openness one can first impose transversality of the zero schemes on the two proper surfaces and invertibility at $C$. Their finite étale incidences then give locally disjoint marked graphs after identifying the two copies of $C$, and the proper remaining singular incidence is excluded as in §3.

The node incidence has precisely three disjoint open-and-closed pieces, private to $Y$, private to $Z$, and common. Each is finite étale (the common part is itself a finite étale subcover of both conormal zero covers). Their sizes are
$$
 t_1=d^2-d+1-2,\qquad t_2=4(d-1)(d-2)-2,\qquad t_3=2.
$$
Indeed these are the twisted second conormal Chern numbers less the shared zeros for the private counts, with $N_{Z/X}=\mathcal O_Z(1)\oplus\mathcal O_Z(2)$ and $\deg Z=4$. Orient the private nodes by their surface and the common nodes by $Y$. All loops are unsigned in these coordinates.

**The exchanges really occur.** Fix a good $Z$. On either private surface the ordered pair of conormal zeros imposes four independent linear equations on the coefficients at any distinct pair: multiply the given generators by sections separating the two points. The incidence before goodness is a vector bundle over the distinct pairs in that private surface, so the restricted pair cover is irreducible. There is an exchange supported only on that private piece. At one private point prescribe conormal 2-jet $(u^2,v)$ in local parameters and a frame. Under this prescription the first jet at any other private point of either surface is still arbitrary: use coefficients vanishing to order three at the prescribed point and free through first order at the other. Such padding is available in degree at least four, by three separating linear factors followed by linear jet generators. Thus by the same incidence count all other private zeros are simple for a general choice, and the mixed matrices at $C$ are still invertible. Off the surfaces the residual coefficient variations are base-point-free. At the prescribed point the conormal zero has length two by eliminating $v$. A general line varying the first conormal value transversely gives a simple branch there (the parameter as a function of $u$ has order two), while the other zeros are unramified. Choose that line meeting the good open; a sufficiently small punctured disc is good. Properness of the surfaces excludes further zero branches. The loop thus exchanges exactly these two nodes and fixes every other link, since the surface orientations persist. Conjugation by the doubly transitive private action gives all private transpositions, separately for each piece.

The common cover is connected: imposing $l=q=0$ at a varying point of $Y$ cuts out a vector bundle in the full tuple space over $Y$, then one restricts to a nonempty open. Some loop therefore exchanges the two common points. Cancel its private permutations by the private exchanges already obtained. This gives the third exchange block, with no sign reversal. These arguments also show that each of the three pieces is connected, not that their union is.

**Betti number and arithmetic on the same family.** Take $d=49j^2-14$ for sufficiently large positive $j$. At $p=7\mid d$ the sizes are $(-1,-1,2)$ modulo seven. The two actual surface classes give independent link vectors by private coordinates, so $k\ge2$. The graph test gives $k\le3$. Equality would make the reduced lattice the entire three-block space, whose dot product has rank three over $\mathbf F_7$. But (1) would identify its Gram matrix with the reduction of an integral Gram matrix on $H^4(X,\mathbf Z)/\mathrm{torsion}$ of rank at most two, since $T=1$. This is impossible. Thus $k=2$, $b_4(D)=3$. The three-block test detects because $-Vt_1t_2t_3\equiv3\pmod7$ is a nonsquare. Meanwhile
$$
 s=5d^2-13d+7,\qquad VT^2s\equiv14\equiv(7j)^2\pmod d.
$$
The incidence is disconnected, the Betti number is not two, and even the total nonsquare condition fails. The modified test uses actual geometric exchanges and a dimension, not a guessed full sign vector. The surfaces in this diagnostic supplied that dimension; the test itself needs no prior cycle or filling.

## What is still missing

The divisibility and block arguments can replace exact defect or connected incidence in appropriate constructions. They do not force a positive defect. In the dense interpolation family, arbitrary variation of individual quadratic jets destroys the entire relation space, not merely one orientation choice. At the constant-coefficient boundary a genuine relation survives but its common orientation character prevents detection. Equations for a successful unknown example must evade these obstructions; a square Hessian polynomial by itself neither produces a relation nor guarantees a nonzero primitive image. No nonalgebraicity conclusion follows from failure on these families.

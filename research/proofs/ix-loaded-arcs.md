# IX.126 · Moving quadratic twists of rank-two systems: full product of orthogonal groups

## 1. Statement

Let $B$ be a smooth connected complex projective curve, $U=B-S$ the complement of finitely many points. Let $V_j$ be a finite list of complex rank-two local systems on $U$ with invariant nondegenerate alternating forms, irreducible and pairwise nonisomorphic on this same $U$. Fix an even number $N\ge8$ of distinct moving points $D\subset U$ and a double cover branched there and nowhere else. Denote its sign system by $\chi$ on $U-D$. On the parameter space of these data consider
\[
   W_j=H^1(B,\iota_*(V_j\otimes\chi)),\qquad \iota:U-D\hookrightarrow B.
\]
The ordinary middle-extension convention here is unshifted. The cup and coefficient pairings make $W_j$ orthogonal. The connected complex Zariski closure of monodromy of **the moving double cover** on these spaces is
\[
                           \prod_j\mathrm{SO}(W_j).                   \tag{1}
\]
This holds on every parameter component dominating the configuration space, including after finite marking. One can use ordered branch points and choose a square root of $\mathcal O(D)$; the latter is a finite étale choice. One can also add a trivialization at an auxiliary base point away from the moving points to remove the deck ambiguity. Finite central signs do not affect (1). The theorem concerns arbitrary moving reduced divisors, not just one fixed linear equivalence class.

The proof needs only the twists from simple arcs. In particular no independence of the conjugate rank-two systems after pullback to an unspecified cover of $U$ is assumed. All transports in the proof are on the specified base.

## 2. Loaded arcs and a large disk

We work dually on parabolic homology, identifying coefficient systems and duals by their forms. Equivalently take the anti-invariant homology of the double cover with the pulled-back coefficients and fill the old punctures by taking the image in locally finite homology. This description follows by finite pushforward: the anti stalk at a new branch point is zero, and at old punctures one uses the invariant stalk. The pairing is nondegenerate by parabolic duality, or by quotienting the radical of the intersection form on the cut surface. Common nonzero factors between the two pairing conventions will not matter.

An embedded path $a$ between two branch points with interior disjoint from $D\cup S$ lifts to a closed curve made of two opposite traversals. A vector transported along it gives a cycle $e_a(v)$, odd for the deck action. The loading is consistent since the projected return retraces the path. For arcs meeting at just one endpoint with distinct tangent rays the lifted circles meet transversely once in the square-root coordinate; the resulting pairing of loaded cycles is the alternating pairing of the two vectors transported to that endpoint, up to a common orientation sign. Disjoint arcs have zero pairing. The half twist in a thin disk about $a$ induces a Dehn twist about the lifted circle. One sees this from the local degeneration $w^2=z^2-t$ or by cutting the double annulus. The coefficients are constant on that disk. Consequently a nonzero power of the parameter loop, allowed on any finite cover of the configuration space, has logarithm acting up to common nonzero scalar as the elementary skew operator with bivector
\[
                     e_a(v_1)\wedge e_a(v_2)                          \tag{2}
\]
for a symplectic basis. This follows by resolving a test curve at each crossing: the added loop is loaded by the test vector at the crossing; expressing it in the symplectic basis gives the skew operator. The square of the operator is zero. The scalar depends on orientations and powers but not on $j$. Hence the simultaneous tuples of (2) belong to the Lie algebra of the connected closure. Arcs need not be straight or contained in a common disk for this assertion.

Put **all but one** of the branch points in a closed disk $D_0\subset U$, disjoint from the last point. Its branched cover has one boundary circle. The odd homology inside the disk, with constant coefficients factored out, is a symplectic space $P$ of dimension $N-2$, with a chain basis of lifts of successive arcs $p_i$ joining the $N-1$ points in order. Indeed the intersection matrix has nonzero entries only between neighbors, equal up to sign to one, and is nonsingular in this even dimension; Euler characteristic gives the dimension. The odd boundary homology including degree zero is zero since the boundary cover is connected. Thus Mayer–Vietoris gives an orthogonal decomposition
\[
                  W_j=(F_j\otimes P)\perp Z_j,
\]
where $F_j$ is the fibre of $V_j$ in the disk and $Z_j$ is the outside parabolic space. Old puncture relations occur entirely outside. Operators (2) on the chain give the **diagonal** $1\otimes\mathfrak{sp}(P)$ on all the disk blocks, zero elsewhere. For instance squares of neighboring vectors bracket to mixed products and induction along the chain gives the full symmetric square. We may therefore conjugate simultaneous operators by arbitrary common symplectic changes of $P$.

## 3. Recovering the coefficient algebra by two brackets

Choose two separated inner chain arcs $I,J$ with classes $a,b$ linearly independent and perpendicular in $P$. Join one endpoint of each by an embedded arc $C$ otherwise missing both. It can stay inside the disk, or go outside the disk along any chosen simple generator of $\pi_1(U)$ and return. For the latter assertion take simple handle and puncture generators based on the disk boundary, separate their two boundary ends slightly, and extend the ends in the disk to the chosen points without crossing $I,J$. One may use the first and last chain intervals and choose either orientation. No simultaneous disjointness of the different $C$'s is needed. The remaining branch point can be avoided. The transport $g_j:F_j\to F_j$ along this arc in disk trivializations is the corresponding generator, or the identity in the first case.

Take the double bracket of (2) for $C$ with the two operators for $I,J$. On bivectors the action is derivation. The two inner operators annihilate each other's images, so exactly the two terms applying one to each leg survive. The two endpoint intersections give, up to one nonzero common sign or scalar, the tuple
\[
        K_g(a,b)_j=(v_1\otimes a)\wedge(g_jv_2\otimes b)
                  -(v_2\otimes a)\wedge(g_jv_1\otimes b).             \tag{3}
\]
It is supported **only** on the disk blocks. Using other bases changes no tensor, since $v_1\wedge v_2$ is canonical for the symplectic form. The choice of the sheet or signs in lifting arcs is common to all the coefficient systems. Common symplectic conjugation now gives (3) for all ordered independent orthogonal pairs in $P$.

These tuples are available also for products of transports. Choose $a,b,c,d$ in $P$ with $\langle b,c\rangle=1$, $a,d$ independent orthogonal and perpendicular to $b,c$. This needs just the stated dimension bound. Bracket $K_g(a,b)$ and $K_f(c,d)$. Only the middle contraction occurs, and contracting the two alternating inverse forms by the middle pairing gives $\pm K_{fg}(a,d)$, since $g$ preserves the pairing. This proves the product assertion, including inverses by reversed paths. It is important here that the same group words occur in every factor.

By semisimplicity of the direct sum of the pairwise distinct simple modules, the complex span of the group image on $\bigoplus F_j$ is $\prod\operatorname{End} F_j$. Indeed its finite-dimensional image algebra is faithful on a semisimple module, so has zero radical, and the list of distinct simples contains every simple of that image. By linearity in (3) we get in **one factor at a time** every bivector
\[
                     (x\otimes a)\wedge(y\otimes b)
                         \quad(a\perp b,\ a,b\text{ independent}).
\]
This step separates even Galois conjugates; a claim based on the dimensions of the orthogonal spaces alone would not do so.

These bivectors generate all of $\mathfrak{so}(F_j\otimes P)$. Dependent perpendicular pairs follow by linearity. For $a,c$ with $\langle a,c\rangle\ne0$ take a symplectic pair $b,d$ perpendicular to them. Bracket $(x\otimes a)\wedge(y\otimes b)$ with $(x\otimes c)\wedge(z\otimes d)$, choosing $\langle y,z\rangle=1$. The $x,x$ contraction vanishes, leaving $(x\otimes a)\wedge(x\otimes c)$ up to sign. Polarizing gives the part symmetric in the coefficient factors. The alternating coefficient part uses the same-$a$ wedges and their polarization in the disk factors. Together these span the exterior square.

## 4. Recovering the outside

Let $B'$ be the exterior of the open disk, with the old punctures and the one exterior branch point deleted. Use the twisted coefficients $V_j\otimes\chi$ on it. Its disk boundary has monodromy $-1$, hence acyclic. Therefore its ordinary first homology maps isomorphically to its first homology relative to this boundary. Filling the exterior branch with its invariant stalk does not change the space, and passing to parabolic homology just quotients the peripheral radical at the old punctures. In particular the resulting $Z_j$ is spanned by images of loaded embedded paths from the disk boundary back to that boundary. To see generation, truncate the punctures, and take the standard handle cuts and one simple based loop around each puncture, all based on the disk boundary. Equivalently use the boundary together with $2g(B)$ handle generators and the puncture loops as a one-skeleton, adding the surface relation by a two-cell. Relative to the boundary there are no vertices, so the loaded one-cells span the first homology after relations. Separating the endpoints on the boundary gives embedded paths in those same relative classes with the corresponding parallel identifications. This works also when $S$ is empty.

Extend each such path inside the disk to a branch-to-branch arc $C$ meeting one chosen inner chain interval just at an endpoint. This can be done separately for each path by attaching disjoint tails to two of the many disk points. Cutting its lifted cycle at the boundary gives the loaded exterior relative path up to the universal nonzero transfer scalar. Its projection $F_j\to F_j\otimes P$ is injective by intersection with the chosen inner interval. Denote the two projected disk vectors of a basis by $d_1,d_2$ and the exterior projections by $z_1,z_2$. The mixed component of (2) is
\[
                         d_1\wedge z_2-d_2\wedge z_1.
\]
Bracket with the already isolated full disk algebra of the single factor $j$, then subtract the pure disk terms which are known. This gives the action of that algebra on the displayed mixed tensor. Repeated brackets give its positive-degree associative span on the disk leg, which is the full matrix algebra by irreducibility of the standard orthogonal representation (or by multiplying elementary skew matrices, including the identity in their span of products). As $d_1,d_2$ are independent, this produces all mixed bivectors with either exterior vector. The spanning assertion for $Z_j$ gives every mixed bivector. Bracketing two with the same nonisotropic disk vector gives every pure outside bivector. This proves (1).

The dimension formula, useful for application, is
\[
     \dim W_j=4g(B)-4+2N+\sum_{x\in S}\operatorname{rank}(M_{j,x}-1).
\]
Indeed no global invariants occur because of the new sign inertia. The formula follows by the Euler characteristic of the middle extension and duality. The proof of (1) was topological, not a count of expected dimensions. In particular no generic endomorphism hypothesis on the total surface of a fibration was used.

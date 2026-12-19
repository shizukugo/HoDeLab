# Referee report: an effective multiplier-order obstruction for equal split blocks

**Verdict.** The cubic sieve works, with the orthogonal complement taken **inside the self-adjoint space**, and the multiplier order computed on the **integral primitive K3 lattice**. The field need not be recognized as a Hodge endomorphism field at the sample. In fact the discriminant grows like $n^6$, not just $\gg n^4$, for a fixed hyperbolic pair. Scaling by $(m+1)/m$ instead yields escaping examples in every period neighborhood, even in one rational K3 isogeny class. There is no uniform denominator-only growth over arbitrarily varying hyperbolic pairs. A Lie-algebra version below also covers septic RM.

## 1. Which image to compute

Use ordered **equal** blocks along the entire parameter space, including all paths to samples. Write $M=h^\perp\subset H^2(S,\mathbf Z)$, $V=M_{\mathbf Q}$, $q$ its cup form. At Picard one $V=T$. At a general sample do **not** replace $V$ by the transcendental space. Identify $V\otimes V$ with endomorphisms by contraction with $q$, suppressing the Tate shift. The product pairing is $\operatorname{Tr}_V(B^\dagger C)$, and the flip is adjunction. Given a rational Hodge image $I$ missing types $(4,0),(0,4)$, form

$$W=\operatorname{sym}\bigl(({}^tK/6)e_3 I\bigr)\ \subset\ \mathcal S=\{B:B^\dagger=B\},\qquad \operatorname{sym}(B)=(B+B^\dagger)/2,$$

where the transpose is restricted/projected to the primitive cross tensor and $e_3$ is the rotation **character-three** projector. These are flat Hodge maps; on the equal pair both factors have the same transport. The symmetric tensor is exchange-negative, not exchange-fixed. Nonzero pairing with $K(\eta)$ is exactly nonzero trace pairing of $\eta$ with $W$; membership also implies nonzero pairing by the positive square. One cannot infer membership from nonzero pairing at RM. This use of the Hodge group requires that the image at a qualifying point be a rational Hodge **substructure**, not just a rational subspace orthogonal to two lines.

## 2. The cubic classification and field recovery

Suppose $\operatorname{End}_{\rm HS}V=E$ is totally real cubic. By [Zarhin](https://doi.org/10.1515/crll.1983.341.193), also [Huybrechts, Lectures on K3 surfaces, Ch. 3 Thm. 3.9](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf), the complex Hodge group is $\prod_{i=1}^3 SO(V_i)$ on the seven-dimensional orthogonal embedding spaces. Its decomposition on $\mathcal S_{\mathbf C}$ is

$$\bigoplus_i \mathbf C I_i\ \oplus\ \bigoplus_i \operatorname{Sym}^2_0 V_i\ \oplus\ \bigoplus_{i<j} V_i\otimes V_j.$$

The first summand is $E_{\mathbf C}$; the remaining irreducibles have dimensions 27 and 49, pairwise inequivalent by support. The active traceless summand contains $z\otimes z$ by isotropy, so missing the extreme type excludes this summand. Rationality excludes all its conjugates. The Galois action is transitive on the three unordered pairs (complementary singletons), even without assuming a cyclic cubic. Consequently

$$W=U\quad\text{or}\quad U\oplus C,\quad U\subset E,\quad C_{\mathbf C}=\bigoplus_{i<j} V_i\otimes V_j,\quad\dim C=147.$$

For $\operatorname{Tr}_{E/\mathbf Q}\eta=0$ detection forces $U$ to contain a nonscalar since the pairing on $E$ is seven times its field trace form and $C\perp E$. The converse is not needed and need not hold for a particular $\eta$.

* In ranks $1,2,3$, if $W$ is not a scalar subspace, compute the unital rational matrix algebra $\mathbf Q[W]$ by closing a basis under multiplication. At the qualifying point it is $E$ since every nonscalar generates a cubic field.
* In ranks $147,148,149,150$, take $W^\perp$ **in $\mathcal S$** for $\operatorname{Tr}_V(BC)$, and compute its commutant in $\operatorname{End}_{\mathbf Q}V$ by linear equations. Over $\mathbf C$ the complement consists of block diagonals and contains all three traceless symmetric blocks. On each block choose an invertible diagonal trace-zero matrix with distinct entries in an orthonormal basis, extended by zero on the other blocks. Commuting with it kills all cross entries touching that block and forces a diagonal restriction. Commuting with symmetric elementary pairs forces a scalar there. Conversely all block scalars commute with the complement. Rational descent gives precisely $E$. Including skew matrices in the orthogonal complement would spoil this argument.

The second branch recovers $E$ even with $U=0$. Thus it is enough to sieve all $W\not\subset\mathbf Q I$, not merely those pairing with the specified vector. Above the resulting bound **every symmetric projection is scalar**, simultaneously annihilating all trace-zero Hodge directions in this packet. The scalar line and the skew projection are not excluded.

## 3. Hardt cells and discriminants

The effective inputs are finite families for which the projected rational spaces are transported along finitely many effectively obtainable connected cells and computable at algebraic samples. For twist-$b$ divisors use the relative pair $(X,D)$ over all equal forms and nonzero restricted divisor equations; $I=\mathrm{PD}\operatorname{im}(H_4(D,\mathbf Q)\to H_4(X,\mathbf Q))$. Its level is at most two by the component-resolution/pure-weight argument of VII.9. Universal coefficients give the restriction interpretation even for singular $D$. Compatible Hardt triviality and sample triangulation work exactly as in `research/reviews/vii-inverse.md` §§1–2 and `vii-strata.md` §3. The pair trivialization is a continuous family and yields ordinary ambient parallel transport; the smooth proper double planes, covers, blowup and their maps give the same transport for $M,q,K$. No Hodge compatibility of an arbitrary Hardt homeomorphism is asserted. The same reasoning works for the bounded horizontal curve schemes with the effective finite formats of `vii-inverse.md` §6. For an abstract finite list of flat variations without algorithms or defining data one gets finiteness, not automatic computability.

At the sample compute the indicated rational algebra $A$ from $W$ and its saturation

$$\mathcal O=A\cap\operatorname{End}_{\mathbf Z}(M),\qquad D=\left|\det\bigl(\operatorname{Tr}_{A/\mathbf Q}(b_i b_j)\bigr)\right|$$

in a full integral basis of $\mathcal O$. Use Smith/Hermite arithmetic on matrix coordinates, not merely the generators initially obtained. The trace is the trace of **left multiplication on $A$**. At a cubic field sample one can instead use the 21-dimensional trace and divide the resulting determinant by $7^3$. This order is unital and full; at a field point it is contained in the integers by integrality of its matrix characteristic polynomials. Discard wrong dimensions or keep extraneous candidates as harmless false positives. All constructions commute with simultaneous integral transport, so if the cell has even one qualifying nonscalar projection, the recovered sample algebra is the same embedded field up to that conjugation, and its order has the same discriminant. This does **not** say that the sample's full Hodge endomorphism algebra is that field. No Picard-rank, period, or field-recognition oracle is needed. Do not use cells allowing arbitrary unequal intermediates without transporting a common identification of the two primitive factors.

For each fixed budget the union of these candidate values is finite and computable. For discriminant above its maximum all the corresponding tests annihilate $K(\eta)$. This rules out support as well as nonzero restriction, and extends to finite unions of bounded individual components by additivity of the pure support images. The trace-zero condition is indispensable: $K(\theta)$ already pairs with $K(1)$.

## 4. Growth: a stronger bound and its quantifiers

Fix a rational RM action $E$ of degree $r$ on $V$, a hyperbolic summand with $(e,f)=1$, and $M=\mathbf Ze+\mathbf Zf+M_0$. Set $M_n=\mathbf Z(e/n)+\mathbf Z(nf)+M_0$, $O_n=\{a\in E:aM_n\subset M_n\}$ and $D_n=|\operatorname{disc} O_n|$. Let

$$\Lambda_e=\{b\in E:be\in M\},\qquad \ell_e(b)=(be,e),\qquad \ell_e(\Lambda_e)=d_e\mathbf Z.$$

The map $b\mapsto be$ is injective, so $\Lambda_e$ is a full lattice with primitive $1$; it need **not** be an order. The functional is nonzero: after real scalar extension, apply the idempotent of an inactive negative definite embedding, where the nonzero rational $e$ has nonzero projection. Hence $d_e>0$, while $\ell_e(1)=0$.

For $a\in O_n$ one has $ae\in nM_n=\mathbf Ze+n^2\mathbf Z f+nM_0$. Thus $a=c+nb$ with $c\in\mathbf Z$, $b\in\Lambda_e$, and also $n\mid\ell_e(b)$. The first condition alone gives index $n^{r-1}$ in $\Lambda_e$ as claimed. The second gives another factor $n/\gcd(n,d_e)$, since $1$ lies in the kernel. Therefore

$$D_n\ \ge\ |\operatorname{disc}\Lambda_e|\, n^{2r}/\gcd(n,d_e)^2.$$

Conversely $\mathbf Z+n(O_1\cap\ker\ell_e)+n^2 O_1\subset O_n$: for the middle term $be$ has zero $f$-coordinate, and $n^2O_1 M_n\subset nM$. This sublattice has index $n^r$ in $O_1$ by extending $1$ to a basis of the primitive kernel and then of $O_1$. Hence $D_n\le D_1 n^{2r}$. In particular **$D_n\asymp n^6$** for the fixed cubic embedding and fixed pair, with effective constants. Even the lower estimate $\gg n^4$ should specify a fixed pair or a controlled family of pairs.

For explicit VII.19 coordinates take $e=1$, $f=1+\theta-\theta^2$, $u=\theta$ on the first indefinite triple (Gram $U+\langle-1\rangle$), with $u$ a standard Euclidean unit in the rational $E_8(-1)$ model. The lattice on this coordinate line is $2\mathbf Z u$. Thus $\Lambda_e=\mathbf Z+\mathbf Z f+2\mathbf Z\theta$, $d_e=1$ and $\operatorname{disc}\Lambda_e=4\cdot49=196$. This gives **$D_n\ge196n^6$**.

Let $a_n(e)=ne$, $a_n(f)=f/n$, identity elsewhere. The periods $a_n z$ still have Picard number one and endomorphism field $a_n E a_n^{-1}$, and hence are smooth double-plane periods. Their multiplier orders on $M$ are conjugate to $O_n$ since $M_n=a_n^{-1}M$. Transport the marking as $a_n\eta a_n^{-1}$. Its transferred rational square remains $1764$; these are rationally conjugate RM actions, **not one fixed integral RM embedding**, for which the discriminant would be constant. The scaling parameter $n$ is not the least denominator of the identity isometry of the equal pair. Buskin transport makes the algebraicity status the same along the rational isogeny class, not known from this argument.

**Local strengthening.** For $q=a/b>0$ reduced, use the same scaling with $q$ in place of $n$. At primes of $a$ its inverse-image lattice locally equals $M_a$; at primes of $b$ use $M_b$ with $e,f$ swapped; elsewhere it equals $M$. Multiplier orders localize since they are intersections in a rational endomorphism space. Thus

$$D(a/b)=D(a;e,f)D(b;f,e)/D(1)\ \gg\ (ab)^{2r}.$$

Taking $q=(m+1)/m$ tends to the identity while the discriminants tend to infinity. Consequently examples escaping any given bounded tests occur arbitrarily near the starting RM period. First move that period by one fixed rational isometry into any prescribed nonempty marked period patch, using transitivity and rational density as in VII.8; then repeat the near-identity argument with that fixed conjugated action. This gives dense escape in a single rational K3 isogeny class, not a density statement at fixed discriminant.

## 5. Optional uniform field extension

There is a case-free recovery valid for all Picard-one degree-two K3s. The totally real endomorphism field has degree $r=1,3,7$ (degree divides 21; relative rank one cannot contain the period plane). Compute

$$\mathfrak s=\{X\in\mathfrak{so}(V,q):[X,W]\subset W\},\qquad A=\operatorname{Cent}_{\operatorname{End}(V)}(\mathfrak s).$$

Both are rational linear systems. At a qualifying point $\mathfrak s$ contains the Hodge Lie algebra $\mathfrak g$. Over $\mathbf C$, $\mathfrak{so}(V)/\mathfrak g$ is the sum of inequivalent irreducible cross blocks $V_i\otimes V_j$. A larger stabilizer adds a Galois-stable set of edges. Brackets of adjacent edges span the third edge, so connected components are cliques. Transitivity on embeddings makes their sizes equal and prime $r$ forces the graph empty or complete, as in `research/reviews/vii-orthogonal.md` §2. Full $\mathfrak{so}(V)$ would force any nonscalar $W$ to contain the entire traceless symmetric module, impossible by the extreme line. Thus for nonscalar $W$, $\mathfrak s=\mathfrak g$ and $A=E$ by the standard modules' inequivalence and absolute irreducibility. The scalar-endomorphism case has only scalar $W$. This gives one sieve for *all* cubic and septic fields, not just the chosen cyclotomic cubic. For septic fields the elementary two-case splitting of §2 need not hold because unordered pairs need not be a single orbit.

The shorter present/missing edge proof in VII.22 also works at a detecting point: a nonscalar element of the prime-degree field separates embeddings, and on any present edge $L_{ij}v=u\ne0$ and $B=uv^t$ do yield $2uu^t$ in the diagonal block, nonzero of rank one even for isotropic $u$. The clique argument above gives the stronger recovery for any nonscalar symmetric projection without requiring detection. In the statement use “detects a trace-zero direction” consistently: a nonscalar element with nonzero trace can still pair with the diagonal.

## 6. Two-slot local density and surface degrees (VII.24–25)

**The proposed argument passes with the printed constants.** A stronger estimate follows at no extra geometric cost by testing the two partners too. In the two independent indefinite triples take $u=1$, $v=1+\theta-\theta^2$, and use $(e_1,f_1)=(u,v)$ and $(e_2,f_2)=(v,u)$. The pairing is minus the coefficient of $\theta^2$ in the reduced product. The field identities $v^2=2-\theta$, $\theta v=1-\theta$ give hyperbolic Gram matrices, with the perpendicular $\theta$ of norm $-1$. For $b=a+m\theta+l\theta^2$ this gives
$$ (bu,u)=-l,\qquad (bv,v)=m-l.$$
Thus it matters that the second slot uses $v$, not a second $u$.

Choose a rational isometry $C$ sending the fixed Picard-one period $z$ into the prescribed open patch. The rational Cayley parametrization is dense near 1, so the closure of the rational group contains the real identity component, transitive on the **chosen component** of the period domain. If both components are allowed and the other is desired, first use an integral reflection in a positive norm-two vector. Put $B=C^{-1}M$; this rational lattice is fixed as $n$ varies. For $D_n$ scaling both $e_i$ by $(n+1)/n$ and the partners inversely, the lattice $D_n B$ is integrally isometric to $M$ by **$C D_n^{-1}$**. The Hodge structure is held fixed before this marking. Its new period tends to $Cz$, hence is in the patch for every sufficiently large $n$; it still has no rational primitive $(1,1)$ class. Gluing and local period charts give smooth double planes and, locally, converging equation representatives. This does not give a flat Hodge tensor on an open family.

Let $c>0$ be an integer with $c e_i\in B$. A multiplier $b$ is an algebraic integer, and the three traces $\operatorname{Tr}(b\theta^j)$, $0\le j\le2$, are integral. The trace Gram determinant of $1,\theta,\theta^2$ is $49$, so the adjugate gives $49a,49m,49l\in\mathbf Z$. The vectors $c(n+1)e_i/n$ belong to the integral lattice. Pairing each with its $b$-multiple gives $-lc^2(n+1)^2/n^2$ and $(m-l)c^2(n+1)^2/n^2$ integral. Multiplying by 49 and using coprimality proves $n^2\mid49c^2m,49c^2l$. Put $\alpha=n^2/(49c^2)$; the projection of the order to the $(m,l)$ plane is contained in $\alpha\mathbf Z^2$. Its kernel is exactly $\mathbf Z$ by integrality, so the order discriminant is at least $49\alpha^4\gg_C n^8$.

For a nonscalar multiplier, $m^2+ml+l^2\ge\alpha^2$. The power traces $1,5,4,13$ in degrees 1 to 4 give
$$\max_\sigma |\sigma(b)|^2\ \ge\ \tfrac13\left(\operatorname{Tr}(b^2)-\operatorname{Tr}(b)^2/3\right)=\tfrac{14}{9}(m^2+ml+l^2).$$
For an integral irreducible correspondence the induced map on the Picard-one primitive lattice is integral and belongs to this order. A nonscalar action gives disjoint transcendental pullbacks as in VII.19, since coincident pullbacks would make it a rational multiple of a similitude. The flat intersection adjoint on those Hodge maps agrees with the positive Hodge metric adjoint. Strict Cauchy–Schwarz on a real embedding vector gives $d_1d_2>\max_\sigma|\sigma(b)|^2$ (disjoint rational subspaces stay disjoint over $\mathbf R$). For an integral detecting surface of degree $D$ on $X$, at least one nonscalar component occurs on the K3 product: boundary terms project to zero and scalar actions pair trivially with every trace-zero marking. In the degree tower of VII.21 §3, $2r d_i\le l' D$ with $l'\le2,r\ge1$, hence $D>\sqrt{14}\alpha/3=\sqrt{14}\,n^2/(147c^2)$. This is a component degree bound, not a bound on an alternating sum of degrees. The order sieve independently excludes fixed finite-type tests eventually. All claims are conditional on a detector existing, not on HC.

**Strengthening by both partners.** Enlarge the **fixed** $c$ to clear $f_1,f_2$ in $B$ as well. Now $cn f_i/(n+1)$ belongs to $D_nB$; the two same tests in reversed order give $(n+1)^2\mid49c^2m,49c^2l$. Thus in the preceding proof one may replace $n^2$ by $[n(n+1)]^2$ everywhere in $\alpha$. This yields order discriminant $\gg_C n^{16}$ and surface degree $>\sqrt{14}\,[n(n+1)]^2/(147c^2)$.

One may even remove 49 from the coefficient denominators: $P(X-2)=X^3-7X^2+14X-7$ is Eisenstein at seven. In the basis $1,\theta+2,(\theta+2)^2$ the three nonzero terms of any linear combination over $\mathbf Q_7$ have distinct valuations modulo three for the normalized extension valuation. Thus integrality forces each coefficient to be 7-integral, and the change back is integral. The trace argument already excludes all other denominators. Consequently with $Q=n(n+1)$ one has $m,l\in(Q/\gcd(Q,c))^2\mathbf Z$, and may take $\alpha=(Q/\gcd(Q,c))^2\ge Q^2/c^2$. This is quadratic in the natural common denominator $Q$ of the two-slot scaling and inverse. The denominator of $CD_n^{-1}$ is comparable to $Q$ for fixed $C$, by bounding both it and $C^{-1}(CD_n^{-1})$.

The strengthened order exponent is sharp up to constants: choose $c$ also with $cM\subset B\subset c^{-1}M$, and $k$ with $k\mathbf Z[\theta]M\subset M$. Both $Q D_n$ and $Q D_n^{-1}$ preserve $M$, so $\mathbf Z+c^2 k Q^2\mathbf Z[\theta]$ lies in the multiplier order. Its discriminant is $49(c^2 k Q^2)^4$. Hence the order discriminant is comparable to $Q^8$ for this construction. This proves no matching **upper** bound for the least detecting surface degree.

## 7. Why not all hyperbolic pairs uniformly

Return to the one-slot construction, now labelling **both** triples $(e_i,f_i,u_i)=(1,1+\theta-\theta^2,\theta)$, not swapping the second pair as in §6. Choose $p=29$, $n=p^m$. At $p$ the dyadic basis changes are invertible and $\mathbf Z_p[\theta]$ is maximal (discriminant $49$). The cubic splits and $-1$ is a square since $p\equiv1\bmod28$. Modulo $n^2$ take a root $\lambda$ of $P$ and $\iota^2=-1$. In the two identical indefinite triples set

$$v_i=e_i+\frac{\lambda}{1-\lambda} f_i-\frac{\lambda^2}{1-\lambda}u_i.$$

These are $\theta$-eigenvectors with eigenvalue $\lambda$ by multiplication in the basis above. Thus $v_1+\iota v_2$ is isotropic modulo $n^2$ with first coordinate one. Lift its component off the first hyperbolic plane to $w\in M_0$, and put $e'=e_1+w-(w,w)f_1/2$. This integral isotropic vector pairs to one with $f_1$ and reduces to the specified eigenvector. For the scaling pair $(e',f_1)$, $\theta e'\equiv\lambda e'\bmod n^2 M_p$ implies $\theta$ preserves the scaled $p$-lattice: check $e'/n,nf_1$ directly and use self-adjointness to control the $f_1$-coefficient on the new perpendicular. The order is still maximal at $p$ and unchanged elsewhere. Hence $D_n=D_1$ along these **varying** pairs. This does not affect the fixed-pair escape or the field-uniform sieve.

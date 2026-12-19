# K3 products: when a change of polarization needs a new correspondence

**Scope and status.** Throughout, the surfaces are smooth projective complex K3 surfaces. HC means surjectivity of the cycle class map from rational Chow groups onto rational classes of type $(p,p)$. This note concerns a product of **two** surfaces. Its deductions have received informal internal review with the scope qualifications below. No novelty or general solution is claimed. Published inputs are separated from recent announcements. None of the latter is used as a theorem.

**Main point.** Even granting algebraicity of *every* rational Hodge similarity, composing such maps through auxiliary polarized K3-type structures can give zero of the required space of correspondences. K-3 gives a different construction: lift several algebraic-number-valued isometries to weight one, descend their coefficients there, and take traces. It needs the specified Kuga–Satake tensors on both sides. K-4–K-6 investigate how much less can suffice: for **isomorphic transcendental Hodge structures**, in odd relative rank with real multiplication, a single nonzero **algebraic** weak map into the appropriate weight-one tensor square on each side already gives a nonzero bridge. A subfield measures exactly what the distinctly labelled tensor construction can recover. K-7 gives infinitely many pairwise non-similar examples with a bridge; K-8 gives a nearby test where this method lacks its geometric input. See `../hypotheses/K3-alternative.md` for a separate conditional route.

## K-P. Source register

**Published inputs.** Numbering below follows the linked texts.

- **K-P1.** [Zarhin, *Hodge groups of K3 surfaces*](https://doi.org/10.1515/crll.1983.341.193), also [Huybrechts, *Lectures on K3 surfaces*, Ch. 3, Thms. 3.7, 3.9](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf). For an irreducible polarized rational Hodge structure of K3 type the Hodge endomorphisms form a totally real or CM field. The polarization adjoint is respectively the identity or complex conjugation. In the totally real case, for the trace form described in K-4 the Hodge group is the restriction of scalars of the special orthogonal group. The same book, Ch. 7, Thm. 4.1 and Ch. 8, Remark 1.3, supplies surjectivity of the **marked** K3 period map and the positive-square projectivity criterion used in K-7.
- **K-P2.** [Buskin, *Every rational Hodge isometry between two K3 surfaces is algebraic*](https://doi.org/10.1515/crelle-2017-0027), [Thm. 1.1](https://arxiv.org/html/1510.02852v3#S1). A rational Hodge **isometry of full second cohomology** between projective K3 surfaces is induced by a cycle. For an isometry of the transcendental parts, the two rational $H^2$ spaces are both the K3 quadratic space, so Witt cancellation supplies an isometry on the Néron–Severi complements, necessarily Hodge. Apply the theorem and project. No assertion about an arbitrary linear Hodge isomorphism follows from this extension.
- **K-P3.** [van Geemen, *Real multiplication on K3 surfaces and Kuga Satake varieties*](https://doi.org/10.1307/mmj/1224783519), [§§4, 6.3, 7.8–7.9](https://arxiv.org/html/math/0609839v1). Totally positive real twists, the determinant change by $N(a)^m$, the corestriction inside the even Clifford algebra, and the question whether the identity to a twist is algebraic already occur there. We take the cup form positive on the period plane, adjusting the overall sign convention as needed.
- **K-P4.** [Varesco, *Hodge similarities, algebraic classes, and Kuga–Satake varieties*](https://link.springer.com/article/10.1007/s00209-023-03390-8), Prop. 3.1 and Thm. 5.3: a rational Hodge similarity gives compatible Kuga–Satake isogenies, and for two K3 surfaces with algebraic Kuga–Satake correspondences every such **similarity** is algebraic. Thm. 2.1: if the surface is rationally Hodge isometric to one with a symplectic automorphism of prime order $p$, and $\sqrt p$ belongs to the endomorphism field, then this endomorphism is algebraic. Prop. 2.5 gives the involution criterion used in K-8. [Varesco, *The Hodge conjecture for powers of K3 surfaces of Picard number 16*](https://doi.org/10.1307/mmj/20236349), [Cor. 2.3 and Thm. 2.16](https://arxiv.org/html/2203.09778v3#S2), distinguishes a CM endomorphism field (all self-powers) from totally real multiplication (degree-two tensors and relative determinants). A self-power statement by itself is not a mixed-pair statement.
- **K-P5.** [Floccari, *K3 surfaces associated with varieties of generalized Kummer type*, Geom. Topol. 30 (2026)](https://msp.org/gt/2026/30-3/gt-v30-n3-p08-s.pdf), [§3, Remark 3.4](https://arxiv.org/html/2501.02315v2#S3) and [Thm. 5.11](https://arxiv.org/html/2501.02315v2#S5.Thmtheorem11). For a projective K3 surface $S$ admitting a **rational isometric embedding** $T_S\hookrightarrow U_{\mathbb Q}^{\oplus3}\oplus\langle-b\rangle$, $b$ a positive integer, the Kuga–Satake correspondence is algebraic and HC holds for all self-powers. Here $U$ is the hyperbolic plane. The specified transcendental version and the primitive version of the Kuga–Satake condition are equivalent. The numerical hypothesis is not just a bound on rank.

**K-R. Recent literature, not proof dependencies.**

- [Floccari–Fu, *The hyper-Kummer construction*, §13, Thm. 13.2 and Cor. 13.4](https://arxiv.org/html/2607.07528v1#S13) (July 2026 preprint) states a mixed-powers result for pairwise **Hodge-similar** varieties on its list, which for K3 surfaces includes the embedding condition of K-P5. The extra similarity assumption matters.
- The unrefereed [rStation 23 v4, Prop. 4.2(a), Cor. 4.3](https://rstation.ai/problems/hodge_conjecture/papers/23/v4) explicitly claims isogeny of Kuga–Satake varieties for isomorphic rational transcendental Hodge structures and all mixed powers for such pairs on Floccari's locus. Thus that overlap is not presented as new. K-3 below proves the needed pair assertion directly without importing a mixed-powers or abelian HC claim. [rStation 87](https://rstation.ai/problems/hodge_conjecture/papers/87) studies specific rational multiplier classes, [119, Table 1 and Thm. B](https://rstation.ai/problems/hodge_conjecture/papers/119) claims all morphisms for ten ternary real-multiplication types, [143, §§4–5](https://rstation.ai/problems/hodge_conjecture/papers/143) studies mixed spin traces for rational endomorphism field and relative criteria with the field action assumed algebraic, and [242, Thm. C](https://rstation.ai/problems/hodge_conjecture/papers/242) reports CM examples without any rational similarity. These are comparators, not certified inputs here.
- The [October 4 product claim](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-products-of-K3-surfaces-October-4-2026/README.md) and [October 3 universal Kuga–Satake claim](https://github.com/openai/math/blob/main/preprints/Algebraicity-of-Kuga-Satake-Correspondences-for-K3-Surfaces-October-3-2026/README.md) were **withdrawn October 6, 2026**: a sign error precludes the required signed-double-point cancellation. This invalidates the claimed proofs, not the conjectures. A separate [September 30 preprint, Thm. 1.1](https://raw.githubusercontent.com/openai/math/main/preprints/Algebraic-Kuga-Satake-correspondences-and-Hodge-conjectures-on-a-K3-quadratic-locus-September-30-2026/paper.pdf) starts its self-power criterion with the exact Clifford tensor. We neither assume its results nor equate existence of an arbitrary Hodge embedding with algebraicity of that tensor.

## K-0. The cycle that must be built

Put $T_X=\mathrm{NS}(X)_{\mathbb Q}^{\perp}\subset H^2(X,\mathbb Q)$, with cup form $q_X$, and $V_X=T_X(1)$, of weight zero. We retain $q_X$ for the rational pairing after twisting. With $D_i$ a rational divisor basis and $G=(D_i\cdot D_j)$, the class

$$
\pi_{T_X}=\Delta_X-[o\times X]-[X\times o]-\sum_{ij}(G^{-1})_{ij}D_i\boxtimes D_j
$$

acts as the transcendental projector, by the Hodge index theorem and Künneth. Here $o$ is a point. This also realizes the inverse pairing. Projectors and equalities of correspondences throughout concern **cohomological action**, not idempotence or identities in the Chow ring.

There are no nonzero rational $(1,1)$ vectors in $T_X$ by Lefschetz $(1,1)$. A nonzero Hodge substructure must contain $H^{2,0}$ and its conjugate; its orthogonal complement in $T_X$ is therefore of type $(1,1)$ and zero. Thus $T_X$ is simple. The only possibly nonalgebraic Hodge classes on $X\times Y$ are the $(2,2)$ classes in $T_X\otimes T_Y$: all odd cohomology vanishes, the Tate and divisor factors are algebraic, and mixed divisor/transcendental Hodge terms vanish. Using $q_X$ identifies the residual space with

$$
H(X,Y)=\operatorname{Hom}_{\rm Hdg}(V_X,V_Y).
$$

Each nonzero element is an isomorphism. Algebraicity means representation by a class in $\mathrm{CH}^2(X\times Y)_{\mathbb Q}$, after projecting both sides. Transpose gives adjoint $\dagger$; pullback, intersection and pushforward realize composition. In particular if $H(X,Y)=0$ there is nothing left to prove.

## K-1. The exact obstruction for paths of similarities

**Dependencies:** K-0, K-P1–K-P3. Fix a nonzero $f\in H(X,Y)$. Write $E=\operatorname{End}_{\rm Hdg}(V_X)$, $F=E^{\dagger=1}$ and $N(e)=e^\dagger e$ (a **square** for totally real $E$). Then

$$
 H(X,Y)=fE,\qquad a=f^\dagger f\in F_{>0}^{\times},\qquad (fe)^\dagger(fe)=aN(e).
$$

Here $>0$ means totally positive. Indeed the adjoint agrees with that for the positive definite Hodge metrics since $f$ commutes with the Weil operators; all real embeddings of $F$ occur on $V_X\otimes\mathbb R$. Thus an isometry exists iff $a\in N(E^\times)$; a similarity of some rational multiplier exists iff

$$
 [a]=1\quad\text{in}\quad F_{>0}^{\times}/\bigl(\mathbb Q_{>0}N(E^\times)\bigr). \tag{1}
$$

Replacing $f$ by $fe$ does not change (1). A square rational multiplier reduces to an isometry by rational rescaling. Taking a real square root of any other multiplier does **not** justify applying K-P2.

**Failed construction.** Insert arbitrarily many polarized K3-type structures and use similarities, their transposes, sums, compositions, Tate classes and the polarization pairings. Each nonzero path on the simple parts is still a similarity: the multipliers multiply, and the adjoint of a similarity is its inverse times its multiplier. A non-simple polarized K3-type intermediary with $h^{2,0}=1$ splits into the unique simple summand carrying $H^{2,0}$ and a Tate part; a similarity embedding restricts to an isomorphism on those simple parts. Expanding sums gives only a span of paths. Even pairwise tensor contractions of these generators add only paths and closed loops, the latter scalars. If (1) fails this entire recipe gives **zero** on $H(X,Y)$. Allowing arbitrary self-endomorphisms at individual vertices still cannot connect disjoint similarity components.

If a similarity $s$ exists, the span of *all formal similarities* is exactly $sL$, where $L$ is the rational span of the $u\in E^\times$ with $N(u)\in\mathbb Q^\times$. This span is a field: it is multiplicatively closed and finite dimensional in a field. For totally real $E$ it is the subfield generated by square roots of rationals lying in $E$; e.g. it is just $\mathbb Q$ for a totally real cubic field. Even on a square the similarity span need not exhaust $E$. For CM $E$ the norm-one elements alone span $E$: for $z^\dagger=-z$, the norm-one elements $(1+tz)/(1-tz)$, $t\in\mathbb Q$, have derivative $2z$ at zero. Any rational linear functional vanishing on their span annihilates that derivative by a rational-function identity. The span thus contains the anti-invariant part, and products of anti-invariants span $F$. This proves, using K-P2, algebraicity of the full Hom space for **isometric** pairs with $E$ CM or $\mathbb Q$; it does not give an isometry between arbitrary CM partners.

**One-bridge test.** Let $A_X\subset E$ be the subalgebra induced by cycles on $X^2$. It is a field by the same finite-dimensional argument. If $g=fe\ne0$ is algebraic, then $g^{-1}=(g^\dagger g)^{-1}g^\dagger$ is algebraic, since the inverse on the right is a rational polynomial in $g^\dagger g$ by Cayley–Hamilton. Hence the algebraic part of $H(X,Y)$ is exactly $gA_X$, and $A_Y=g A_Xg^{-1}$. In particular, for totally real $E$,

$$
 a\notin B^\times E^{\times2}\ \text{for every proper subfield }B\subset E
 \quad\Longrightarrow\quad\text{one nonzero algebraic bridge suffices for all of }fE. \tag{2}
$$

Otherwise $a e^2=g^\dagger g\in A_X$ would exhibit such a subfield if $A_X\ne E$. For real multiplication of prime degree, absence of any similarity implies (2). This test still needs a bridge.

## K-2. What can be done at weight one

**Dependencies:** K-0, K-P3, K-P5 §3. For $V=V_X$ let $C(V)$ be the Clifford algebra with $v^2=q_X(v,v)$ and $W_X=C^+(V)=H^1(P_X,\mathbb Q)$ the full even Kuga–Satake realization, where $P_X$ is an abelian variety up to isogeny. The complex structure on $W_{X,\mathbb R}$ is left multiplication by $J=e_1 e_2$ for an oriented orthonormal basis of the positive period plane, with the same orientation convention throughout. The specified map for a rational $w$ of nonzero norm is

$$
 j_{X,w}: V_X\longrightarrow\operatorname{End}(W_X),\qquad x\longmapsto (z\longmapsto xzw).
$$

Call its algebraicity **exact KS**. Via a polarization $W_X^*\simeq W_X(1)$ this is the class on $X\times P_X^2$ in codimension two. Right multiplication by even elements commutes with the complex structure; changing $w$ to another nonisotropic vector is therefore algebraic on the output. **Weak KS** here means *some nonzero algebraic* Hodge map $V_X\to\operatorname{End}(W_X)$, not a map to the cohomology of an uncontrolled abelian variety.

We use only the following operations on weight one. Rational Hodge maps between the $H^1$ spaces of abelian varieties are algebraic, either by the correspondence with homomorphisms up to isogeny or by polarization and Lefschetz $(1,1)$. The projections to $H^1$ are polynomials in $[2]^*$ (distinct eigenvalues $2^k$). The alternating polarization pairing on $H^1(P)$ comes from integrating a product with an ample class to the power $\dim P-1$; its inverse tensor is of divisor type on $P^2$. Thus evaluation, trace, products of endomorphisms and contractions below are algebraic, using the usual signs for interchanging odd cohomological slots. In particular contracting two algebraic maps into $\operatorname{End}(W)$ by matrix trace gives a rational bilinear tensor on $V_X\otimes V_Y$, hence a projected codimension-two correspondence on $X\times Y$.

## K-3. Signed Clifford transfer for arbitrary Hodge morphisms

**Proposed lemma; dependencies:** K-0–K-2. Suppose $0\ne f\in H(X,Y)$. Then $W_X\simeq W_Y$ as rational weight-one Hodge structures. If exact KS holds for $X$, the map $j_{Y,w_Y}\circ f$ is algebraic even without assuming exact KS for $Y$. If exact KS holds for both, **every** member of $H(X,Y)$ is algebraic. No multiplier hypothesis is needed.

**Proof.** Choose a finite Galois extension $K/\mathbb Q$ containing the conjugates of $F$ and square roots $r_\tau=\sqrt{\tau(a)}$ for every real embedding $\tau$ of $F$. Write $p_\tau$ for the idempotents in $F\otimes K$. For every sign vector $\epsilon\in\{\pm1\}^{[F:\mathbb Q]}$ set

$$
 b_\epsilon=\sum_\tau\epsilon_\tau r_\tau p_\tau,\qquad g_\epsilon=f b_\epsilon^{-1}.
$$

Then $b_\epsilon^2=a$, $b_\epsilon^\dagger=b_\epsilon$, and $g_\epsilon$ is an isometry over $K$. In the chosen embedding in $\mathbb C$ this is a **real** Hodge isometry: the idempotents are real linear combinations of rational Hodge endomorphisms. Each Galois conjugate has the same property because it only permutes the square-root choices. On the period plane it preserves orientation, since it sends the $(2,0)$ line to the $(2,0)$ line. Hence $\Phi_\epsilon=C^+(g_\epsilon)$ intertwines the two complex structures, and **every coefficient conjugate** does too. This argument never conjugates the periods.

If a matrix over $K$ and all its coefficient conjugates are Hodge maps, expansion in a rational basis of $K$ gives rational Hodge matrices as coefficients: apply the trace-dual basis, i.e. sums of conjugates with scalar weights. This applies to $\Phi_\epsilon$ and its inverse. In particular the rational Hodge Hom space between the $W$'s contains an invertible map: its determinant polynomial is nonzero after extension to $K$, so is nonzero somewhere over the infinite field $\mathbb Q$. This proves the isogeny assertion. A lone real intertwiner without the conjugate check would not justify descent.

On $W_Y$ we have

$$
 \Phi_\epsilon j_{X,w_X}(x)\Phi_\epsilon^{-1}
 =L_{g_\epsilon x} R_{g_\epsilon w_X}.
$$

Postcompose with right multiplication by the **even** element $(g_\epsilon w_X)^{-1}w_Y$. The resulting map is $j_{Y,w_Y}(g_\epsilon x)$. The right multiplication is a $K$-linear combination of rational Hodge maps. All weight-one operations are consequently algebraic with coefficients in $K$; no algebraicity of $g_\epsilon$ on K3 surfaces was used. The identity

$$
 f=2^{-[F:\mathbb Q]}\sum_\epsilon\left(\sum_\tau\epsilon_\tau r_\tau\right)g_\epsilon \tag{3}
$$

follows by summing the sign characters on each idempotent. It gives algebraicity of $j_{Y,w_Y}f$ over $K$, hence over $\mathbb Q$: apply any rational functional $K\to\mathbb Q$ taking $1$ to $1$ to the cycle coefficients, since the desired tensor is rational.

Finally $j(y)j(z)+j(z)j(y)=2q_Y(y,z)q_Y(w_Y,w_Y)\,1$. Therefore

$$
 q_Y(fx,y)=\frac{\operatorname{Tr}_{W_Y}(j_{Y,w_Y}(fx)j_{Y,w_Y}(y))}
 {\dim_{\mathbb Q}W_Y\,q_Y(w_Y,w_Y)}. \tag{4}
$$

With exact KS on $Y$, (4) and the inverse cup pairing give the requested rational cycle. This works separately for each $f$, not just for a chosen generator. $\square$

**Consequence.** By K-P5 this gives HC for $X\times Y$ whenever both satisfy Floccari's embedding hypothesis, including non-similar pairs (the zero Hom case is vacuous). If $H(X,Y)\ne0$ and $X$ has exact KS, the existence of *one* nonzero algebraic bridge is equivalent to exact KS for $Y$: apply (3) with that bridge and compose with its algebraic inverse from K-1. The isogeny of the two abelian varieties by itself supplies neither K3-to-abelian cycle.

## K-4. Odd relative rank: extracting a scalar coefficient from a weak map

**Proposed construction; dependencies:** K-P1, K-P3, K-2 and the weight-one isomorphism of K-3. Assume $E$ totally real, $m=\dim_E V_X$ odd, $m\ge3$. Use $f$ only as a Hodge identification to write both sources as $V=V_X$, with forms $q_X=\operatorname{Tr}_{E/\mathbb Q}\phi$ and $f^*q_Y=\operatorname{Tr}_{E/\mathbb Q}(a\phi)$. The unique symmetric $E$-form $\phi$ is determined by $\operatorname{Tr}(t\phi(x,y))=q_X(tx,y)$ for all $t\in E$, by trace duality and self-adjointness. Identify both weight-one spaces with $W=W_X$ by a rational Hodge isomorphism, an algebraic operation. In contrast, we never apply $f$ to a cycle as if it were algebraic.

Take an orthogonal $E$-basis of $V$, and put $\delta=(-1)^{m(m-1)/2}\det_E\phi$ in that basis. Over $k=\overline{\mathbb Q}$ write $V_k=\bigoplus_\sigma V_\sigma$ by embeddings of $E$; write $\omega_\sigma$ for the product of the chosen basis vectors in the $\sigma$ factor. It is central in $C(V_\sigma)$ since $m$ is odd, and $\omega_\sigma^2=\sigma(\delta)$. Define

$$
 B_k=\bigotimes_\sigma C^+(V_\sigma)\subset C^+(V)_k,\qquad D=\operatorname{End}_B(W),\qquad
 \gamma_c(x)=\sum_\sigma \sigma(c)L_{x_\sigma\omega_\sigma}\quad(c\in E). \tag{5}
$$

Here $B$ acts by left multiplication. Orthogonality makes the even factors commute and the ordered Clifford monomials give injectivity; the subalgebra and the maps $\gamma_c$ descend by permutation of embeddings. Each even algebra in (5) is a matrix algebra over $k$: in dimension $2r+1$ multiply the first $2r$ orthogonal generators by the last, rescale over $k$, and obtain the Clifford algebra in dimension $2r$. In a hyperbolic basis the latter acts by exterior multiplication and contraction on $\bigwedge^\bullet k^r$; these generate the matrix units (project onto the vacuum and create and remove basis vectors), and dimensions coincide. Consequently $B$ is central simple and multiplication $B\otimes D\to\operatorname{End}(W)$ is an isomorphism: over $k$ this is just matrices on a simple module and matrices on its multiplicity space. In particular $D$ is central simple too.

The period plane is in the distinguished real eigenspace, so $J\in B_{\mathbb R}$ and $D$ consists of Hodge endomorphisms. On $B$ the Hodge circle acts by conjugation, the action induced on Clifford words from $V$ (conjugation by $\cos t+J\sin t$ rotates the plane by twice the angle); on $D$ it acts trivially. Thus the preceding decomposition of $\operatorname{End}(W)$ is Hodge. By K-P1 the acting Hodge group on $V_k$ is $\prod_\sigma\mathrm{SO}(V_\sigma)$. As representations, $C^+(V_\sigma)$ is the sum of its even exterior powers by antisymmetrization.

In odd dimension the only invariant even exterior power is the scalar line, and the standard representation occurs once, in degree $m-1$. Indeed determinant-one diagonal sign changes in an orthonormal basis force the subset labeling an invariant monomial to be empty or full. For the character of the $i$th coordinate the subset must be $\{i\}$ or its complement. Even parity picks the complement, and signed permutations give multiplicity at most one. The map $x_\sigma\mapsto x_\sigma\omega_\sigma$ realizes this copy. Taking the product over all embeddings now shows

$$
 \operatorname{End}_{\rm Hdg}(W)=D,\qquad
 \operatorname{Hom}_{\rm Hdg}(V,\operatorname{End}W)\simeq E\otimes_{\mathbb Q}D,
 \quad c\otimes d\longmapsto\bigl[x\mapsto\gamma_c(x)d\bigr]. \tag{6}
$$

The second map is rational and is an isomorphism after extension by the multiplicity computation, hence before extension. This use of the Hodge group, not merely the real Hodge circle's commutant, is important.

Suppose nonzero weak maps $u_X,u_Y$ are given. Form the nonzero rational subspaces $L_X,L_Y\subset E$ obtained by applying all $1\otimes\ell$, $\ell\in D^*$, in (6) to $u_X$ and to $u_Y f$, respectively. These are coefficient spaces, **not** assumed to consist of algebraic endomorphisms on a K3. For every $c\in L_X$ and $d\in L_Y$ the maps

$$
 x\mapsto\gamma_c(x),\qquad y\mapsto\gamma_d(f^{-1}y) \tag{7}
$$

are algebraic on their respective sources. In fact $D\otimes D^{\rm op}\simeq\operatorname{End}_{\mathbb Q}(D)$ by left and right multiplication, as is checked on matrix units after splitting. Write $z\mapsto\ell(z)1$ as a rational sum of such multiplications. Applying those pre- and post-multiplications to the **output operators** of the given map extracts (7), since $D$ commutes with $B$. The $Y$ calculation uses $f$ only to name the resulting coefficients.

## K-5. A nonzero bridge and the exact field of this construction

**Proposed theorem; dependencies:** K-1, K-2, K-4. Under the hypotheses of K-4 with weak KS on both sides, fix nonzero $c\in L_X$, $d\in L_Y$. Define

$$
 A_0=\mathbb Q\bigl(\delta L_X L_X,\ (\delta/a)L_Y L_Y\bigr)\subset E,
 \qquad h=\delta cd/a,\qquad g=fh, \tag{8}
$$

where field generation uses all indicated pairwise products. Then $g$ is a nonzero algebraic bridge and every map in $gA_0$ is algebraic. If (2) holds, or more generally if no single proper subfield contains representatives of **both** $\delta$ and $\delta/a$ modulo $E^{\times2}$, this proves HC for the pair. In fact $gA_0$ is exactly the space produced by the tensor operations specified below.

**Lower bound and proof.** For $x,z\in V$,

$$
 \frac{\operatorname{Tr}_W(\gamma_c(x)\gamma_d(z))}{\dim W}
 =\operatorname{Tr}_{E/\mathbb Q}\!\bigl(\delta cd\,\phi(x,z)\bigr). \tag{9}
$$

In a single factor use the Clifford anticommutator, centrality of the odd volume, and cyclicity of trace. Terms from distinct factors have zero trace: each vector-times-volume lies in a nontrivial standard representation, hence has zero invariant matrix trace, and the trace factors on the simple tensor module with a common multiplicity. Substituting $z=f^{-1}y$ gives $q_Y(gx,y)$. This constructs $g$ by (7), without an algebraic projection to any one embedding. Using two $X$ inputs or two $Y$ inputs gives the generators of $A_0$ as self-maps on the respective sides. Transport by $g$ and its algebraic inverse identifies them by commutativity of $E$. Thus all $gA_0$ are obtained. The two elements $b_X=\delta c^2$, $b_Y=\delta d^2/a$ belong to $A_0$, and $a=(b_X/b_Y)(d/c)^2$, proving the criteria.

**K-6. Upper bound; which operations are excluded?** Use **distinct formal source labels** for $X$ and $Y$ even when the underlying surfaces coincide: no cross-identity is supplied. Allow rational sums, tensor products, permutations, composition, duality and contractions starting with the two weak maps, the two cup forms and inverses, identities within each label, and all rational Hodge endomorphisms and bilinear pairings of the common $W$ (with Tate twists and inverses when defined). This includes all intertwiners between the original weight-one spaces after their identification. It does **not** include extra K3 endomorphisms, arbitrary Hodge projectors, or new higher tensors on the abelian variety. The next argument gives an upper bound only for this specified calculus, not for all cycles.

Identify the $Y$ source with $V$ by $g$. Then its form is $q_X(b_X b_Y\,\cdot,\cdot)$ since $a h^2=b_X b_Y$. Every $c'\in L_X$ satisfies $c'/c\in A_0$ by dividing products in (8); likewise $d'/d\in A_0$ for $d'\in L_Y$. After the identification, $d'h=c b_Y(d'/d)$, so the two weak maps use only $\gamma_{c t}$ with $t\in A_0$ and coefficients in $D$.

Over $k$, permute arbitrarily the embeddings of $E$ over each fixed embedding of $A_0$. For a move $\sigma\mapsto\tau$ choose an isometry of the two $m$-spaces taking $\sigma(c)\omega_\sigma$ to $\tau(c)\omega_\tau$ in the induced Clifford map. Such a choice exists: the squared volumes are equal by $b_X\in A_0$, and a reflection changes the sign. The assembled isometry preserves both forms and induces an automorphism of $B_k$ fixing the prescribed tensors $\gamma_{ct}$ equivariantly. Being a matrix-algebra automorphism, it is implemented by conjugation with a unit $P\in B_k$; this follows by transporting matrix units. On $W_k$, $P$ commutes with $D_k$.

For completeness it can preserve all allowed pairings as well. Let $\widetilde{\phantom x}$ denote Clifford word reversal. The automorphism commutes with reversal, so $\widetilde P P$ is central in $B_k$ and we can normalize it to $1$ by rescaling $P$. On $W=C^+(V)$ the rational form $\beta(u,v)=\operatorname{Tr}_W(L_{\widetilde u v})$ is nondegenerate (orthogonal Clifford monomials give a diagonal matrix with nonzero diagonal). It is Hodge with Tate target because $\widetilde J=-J$ and the circle acts on the left. It is preserved by $P$. Every rational Hodge bilinear pairing on $W$ is obtained from $\beta$ and an element of $D$ by (6). Hence all generators respect the permutations just constructed.

Any produced rational endomorphism of $V$ belongs to $E$ and must be constant on the embedding fibers over $A_0$. That means it lies in $A_0$: otherwise its separable minimal polynomial over $A_0$ would have distinct conjugates among extensions of some embedding. Undoing the identification by $g$ gives the upper bound $gA_0$. Together with K-5 this is equality. $\square$

**Repair and limitation.** If all of $E$ is independently algebraic on one side, one weak map there gives every Hodge map in (6): extract a nonzero $\gamma_c$, precompose by all elements of $E$, and use $D$ on the output. This includes exact KS. Without that extra input, the field in (8) can genuinely be too small, even when the weak maps themselves are algebraic; see K-7. Even relative rank has two half-spin blocks and the multiplicity argument in K-4 cannot simply be repeated.

## K-7. Explicit positive test: infinitely many mutually non-similar twists

**Proposed example; dependencies:** K-P1, K-P5, K-1–K-3, and the classical [Hasse–Minkowski theorem, isotropy statement 3.3(2)](https://kconrad.math.uconn.edu/blurbs/gradnumthy/localglobal.pdf#page=4). The following specifies rational periods, not equations or an integral marking unique up to isomorphism.

Take $s=\sqrt2$, $E=\mathbb Q(s)$, $V=E^3$, $\phi=\langle s,s,-7\rangle$ and $q_a=\operatorname{Tr}_{E/\mathbb Q}(a\phi)$ for totally positive $a$. The two real signatures of $\phi$ are $(2,1)$ and $(0,3)$. In the first summand take the period line generated by

$$
 z=\bigl(1-\pi^2,\ i(1+\pi^2),\ 2i\sqrt{s/7}\,\pi\bigr),
$$

zero in the second. Here $\pi$ is the transcendental real number. We have $\phi(z,z)=0$ and $\phi(z,\bar z)=2s(1-\pi^2)^2>0$. The line, its conjugate and their orthogonal complement define the same Hodge structure for every $q_a$. The three coordinates are linearly independent over $\overline{\mathbb Q}$ because $1,\pi,\pi^2$ are. Thus no nonzero rational vector is of type $(1,1)$. A rational Hodge endomorphism acts on $z$ by an algebraic eigenvalue. Coordinate independence forces its entire first embedding block to be that scalar and the block from the first to the second to vanish; conjugating the algebraic matrices by an extension of $s\mapsto-s$ gives the other blocks. The map therefore commutes with $E$ and its $E$-matrix is scalar. Conversely $E$ preserves the decomposition. The endomorphism field is exactly $E$.

Use the base twist $a=1$ and $a_n=2n^2+s$ for odd positive integers $n$. With $D_n=N_{E/\mathbb Q}(a_n)=4n^4-2$ one obtains

$$
 q_1\simeq U^2\oplus\langle-14,-28\rangle,\qquad
 q_{a_n}\simeq\langle1,1,-D_n,-D_n,-7,-14D_n\rangle. \tag{10}
$$

Indeed $\operatorname{Tr}((A+Bs)(x+sy)^2)$ has matrix $\left(\begin{smallmatrix}2A&4B\\4B&4A\end{smallmatrix}\right)$. For $a_ns$ diagonalization gives $\langle4,-4D_n\rangle$; for $-7a_n$ it gives $\langle-28n^2,-14D_n/n^2\rangle$. At $n=1$ this is especially simple: $\langle1,1,-2\rangle\simeq U\oplus\langle2\rangle$ and $q_{2+s}\simeq U^2\oplus\langle-7,-7\rangle$.

**Witt index.** In (10) write $D=D_n$. The second form splits two hyperbolic planes at every place:

- Over $\mathbb R$ this is its signature. Over $\mathbb Q_2$, $-7$ and $2n^4-1$ are squares since both are $1\bmod 8$. The form becomes $\langle1,1,1\rangle\oplus D\langle-1,-1,2\rangle\simeq U\oplus\langle1,1,1,-2D\rangle$; $2D$ is a square.
- At an odd prime other than $7$, even valuation of $D$ gives a six-dimensional unit form up to squares; odd valuation gives two ternary unit forms, one scaled by the prime. A unit form of rank at least three splits a plane: reduce modulo the prime, where a nonsingular ternary form is isotropic (two translated square-value sets of size $(p+1)/2$ meet), and lift a smooth zero by Hensel. A primitive isotropic vector splits off a unimodular plane, so one can repeat in rank six.
- At $7$, odd valuation of $D$ again gives two ternary blocks up to scalings. For even valuation the unit block $\langle1,1,-D,-D\rangle$ has square determinant. It splits one plane and the remaining binary form has negative-square determinant, hence splits too.

Apply Hasse–Minkowski first to the form and then to the complement of a rational hyperbolic plane, using Witt cancellation locally. The rational index is two. A space $U^2\oplus\langle-r,-t\rangle$ with $r,t>0$ rational embeds in $U^3\oplus\langle-b\rangle$ by putting $-r$ in the third plane and clearing a square denominator in $t$ to get the positive integer $b$. It also embeds in the rational K3 lattice $U^3\oplus E_8(-1)^2$: $E_{8,\mathbb Q}$ is the ordinary eight-square space, so use the four-square theorem for $b$. Transport the period to that lattice. The marked period theorem gives a K3 surface, and the rational orthogonal complement has a positive rational vector, giving projectivity after clearing denominators. The absence of rational $(1,1)$ vectors in $V$ gives exactly $T=V$, hence Picard number $16$.

**Selecting infinitely many.** Choose odd indices with distinct square classes of $D_n$, starting with $1$. Given the previous finite list, take an odd integer $N>1$ divisible by all their odd prime divisors of $D_n$. Any prime $p\mid 2N^4-1$ is odd, fresh, and does not divide $8N^3$. Among $n=N+2pj$ choose a positive one avoiding the unique residue of $j\bmod p$ that gives $p^2\mid 2n^4-1$. The new $D_n$ has odd valuation at $p$. Also $v_2(D_n)=1$ separates all these classes from $N_{E/\mathbb Q}(1)=1$.

For distinct selected twists $a,b$, $N_{E/\mathbb Q}(b/a)$ is not a square, whereas every element of $\mathbb Q^\times E^{\times2}$ has square norm. Thus not a single similarity exists. All pairs have the full two-dimensional Hom space, with identity and multiplication by $s$ in the displayed coordinates. K-P5 supplies the two specified KS tensors; (3)–(4) construct rational correspondences for **both** maps. In particular $a=1,b=2+s$ already refutes the similarity-factorization claim. We give an operation on existing cycles, not explicit defining equations for their supports.

**Sharpness of K-6.** On the base surface $\delta=14$. By K-3 its field acts algebraically, and by the repair in K-6 $\gamma_1$ is algebraic. Give two copies of the base only $u_X=u_Y=\gamma_1$ as weak inputs, with identity identifications. Then $L_X=L_Y=\mathbb Q$, $a=1$, $A_0=\mathbb Q$. This formal construction misses multiplication by $s$ even though that map is algebraic. This distinguishes a failure of generation from a counterexample to HC.

## K-8. Boundary test: two algebraic endomorphism fields do not supply a bridge

**Dependencies:** K-1–K-5, K-7 period, K-P4. Keep the same period and $\phi$ but take $a_*=4+s$, of norm $14$. The trace matrix now gives

$$
 q_{a_*}\simeq\langle1,1,-14,-14,-56,-98\rangle
 \simeq U\oplus 2\langle1,-7,-7,-7\rangle.
$$

The last quaternary form is anisotropic: clearing denominators in a rational zero and taking primitive integers would give a sum of four squares $0\bmod 8$ with at least one odd entry. Reduction mod $4$ would force all four odd, impossible mod $8$. Thus the Witt index is one. This space embeds in the K3 lattice rationally (use $U$, a vector of square $2$ in a second plane, one of square $-14$ in the third, and a vector of length squared $14=9+4+1$ in each positive $E_8$ before negation). The K-7 period therefore gives a projective surface $Y_*$ with precisely this $T$. It cannot satisfy K-P5's embedding: a six-space in that seven-space would meet a totally isotropic three-plane in dimension at least two.

Yet it embeds in $U^3\oplus E_8(-2)$ rationally: use the same three planes and disjoint copies of $(2,1,1,1)$ in the eight-square space, each of square $7$ before scaling. K-P4, Prop. 2.5 and Thm. 2.1, imply that $s$ acts algebraically. So both the base $X$ and $Y_*$ have HC on their squares. Their mixed Hom space is again $E$, with **no** similarity by (1). Even granting every self-map on each side, the path construction fails. For comparison the even Clifford algebra of $\phi$ over $E$ is $(-s^2,7s)\simeq(-1,7s)$ (take products of basis vectors); it is unchanged under ternary scaling. At either prime above $7$ the completion is $\mathbb Q_7$ since $2$ is a square mod $7$. Here $-1$ is nonsquare and a sum of two squares has even valuation when nonzero, so $7s$ is not a norm from $\mathbb Q_7(i)$. The quaternion algebra is division there, unlike the $\mathbb Q(\sqrt2)$ entry $(-1,s)$ of K-R's Table 1 in paper 119 (a unit is a norm in the unramified quadratic extension). That table cannot simply be invoked even as a proposed coverage list.

**What remains in this test.** Relative to the published base input, the following are equivalent by the preceding arguments:

1. HC for $X\times Y_*$;
2. one nonzero algebraic map on the two transcendental parts;
3. one algebraic cycle in $\mathrm{CH}^2(Y_*\times P_X^2)_{\mathbb Q}$ inducing a nonzero $V_{Y_*}\to\operatorname{End}(H^1(P_X))$;
4. exact KS for $Y_*$.

Indeed (1) implies (2); (2) gives (3) by composing with the base KS map, inverting the bridge if necessary. The target in (3) may be identified with the correct weight-one square by K-3. K-5 yields a nonzero bridge, hence (1) by (2) of K-1, and K-3 then gives (4); (4) implies (1) directly. The full even model here has $\dim H^1(P_X)=32$. No cycle as in item 3 is constructed for $Y_*$ in this note. The step from the weight-one isogeny or the two self-square results to such a cycle remains unjustified. This is a limitation of the argument, not a claim that no other method treats the example.

## 中文摘要

对两张复射影 K3 曲面，剩余问题是超越上同调之间的有理霍奇态射能否由余维二代数循环实现。K-1 给出相似映射链的精确障碍；K-7 构造无穷多个霍奇结构同构但两两不存在有理相似映射的例子。借助 Floccari 已发表的定理及 K-3 的带符号 Clifford 转移，可在这些例子中构造所需对应。K-4 至 K-6 在超越霍奇结构同构、实乘、相对维数为奇数的条件下，区分两个来源的标签，计算了仅用给定弱代数对应与权一张量运算能得到的子域。K-8 中两个自乘的结论仍不足以提供混合对应；K-9 是有条件的另一条路径。本文经过内部独立审查，不宣称解决一般霍奇猜想。

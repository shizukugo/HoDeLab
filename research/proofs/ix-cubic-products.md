# IX.128 · Every real cubic on the entire transcendental part of simply connected surfaces, with all powers

## Theorem

For each totally real cubic field $E$ and each integer $h\ge1$ there are smooth simply connected projective complex surfaces $X$ with
\[
      q=0,\qquad p_g=3h,\qquad \rho=16h+18,\qquad
      \dim_E T(X)=4h,\qquad \operatorname{End}_{\rm HS}T(X)=E.
\]
Here $T$ is the orthogonal complement of the rational divisor space. It is simple. The field acts by **algebraic correspondences on the surface**, and the rational Hodge conjecture holds for **every power**, in every codimension. One can take a minimal surface of general type when $h\ge2$, and a minimal surface of Kodaira dimension one when $h=1$. No cyclicity is required. In particular these surfaces realize the field on their full transcendental part rather than on an unspecified isotypic summand. They do not have K3 type.

The genus-three curves used on one side can be taken in any prescribed nonempty complex analytic open in the smooth hyperelliptic moduli space. The order acting integrally is not prescribed. This flexibility is essential in the proof. These are isotrivial quotient constructions, separate from the moving parabolic systems of IX.127.

## 1. Hyperelliptic threefold Jacobians with exactly the given field

Use a rational symplectic space $V$ of dimension six, identified symplectically with $E^2$ with alternating form the trace of the two-by-two determinant. Multiplication by $E$ is self-adjoint. In Siegel space $\mathfrak H_3$ the locus $D$ where this action is Hodge is a product of three upper half-planes: split over the real embeddings and choose a positive compatible complex structure in each symplectic plane. On the tangent space in unitary coordinates the tangent of $D$ consists of the three independent diagonal symmetric entries. The symplectic lattice here is fixed separately; a rational action gives endomorphisms up to isogeny, not a specified integral order.

Take a marked smooth hyperelliptic curve $C$ of genus three. Its marked periods along the hyperelliptic locus form locally a smooth hypersurface $Z$ in $\mathfrak H_3$. Indeed by infinitesimal Torelli in its multiplication-map form, the dual differential on the hyperelliptic deformations is
\[
          \operatorname{Sym}^2 H^0(K_C)\longrightarrow H^0(2K_C)^+.
\]
The tangent to deformations of the double cover is the invariant tangent space, of dimension five by moving eight points modulo projectivities. In the equation $y^2=f_8(x)$ the products of $x^i dx/y$ for $0\le i\le2$ span the five independent invariant quadratic differentials. The rank is five and the marked period map on the corresponding local deformation space is an immersion. It suffices to use a small embedded branch; no global classification of theta nulls is used.

Some real symplectic translate of $D$ passes transversally through this marked point. The group acts transitively on Siegel space and its unitary stabilizer moves a diagonal rank-one tensor through all unit rank-one symmetric tensors. These span the full symmetric square, so not every translated tangent can be contained in the fixed hyperplane $T Z$. By transversality the nearby translates continue to meet $Z$ in smooth complex surfaces arbitrarily close to the chosen point, by the implicit function theorem with real parameters. Rational symplectic matrices are dense in the real group: for example use the rational Cayley map on its dense chart, with rational Lie algebra points dense there. Take such a rational translate. Conjugating the action by it retains rational self-adjoint multiplication by $E$. This proves existence of a two-dimensional embedded period germ of smooth hyperelliptic Jacobians with this field action in any given neighborhood.

## 2. The generic Hodge group on the germ

We include the argument because an intersection of loci with a field action need not in general have that field as its full endomorphism algebra. At a very general point on this connected germ the Hodge group $G$ of $V$ is a connected rational reductive subgroup of $\operatorname{Res}_{E/\mathbf Q}\mathrm{SL}_2$. All Hodge circles on the germ lie in $G_{\mathbf R}$: take a point avoiding the proper analytic conditions for every rational tensor to be a Hodge tensor, and use the tensor characterization of the group. Equivalently the proper real-analytic conditions that the Hodge circle lie in a fixed rational algebraic subgroup may be removed using countability and Baire. This latter argument suffices for an analytic germ.

Each real projection contains its Hodge circle and is reductive, so is either a compact torus or all of $\mathrm{SL}_2$ at the level of connected Lie groups. Indeed a proper connected reductive subgroup containing a nontrivial rotation in a two-plane must be that rotation torus. By rationality and transitivity of the Galois action on the three complex projections their Lie dimensions agree. If they are tori the positive complex structure is fixed in each plane, impossible for the immersed surface. Thus all projections are full. The derived complex Lie algebra is semisimple and subdirect in the three copies of $\mathfrak{sl}_2$. Its simple ideals give a partition into diagonal blocks (commuting ideals cannot both fill a simple factor). This partition is Galois stable. Transitivity on three letters leaves only singleton blocks or a single block. In the single-block case the real Lie algebra is a graph of isomorphisms over any one projection, since the real projections are surjective and dimensions agree. The infinitesimal generator of each Hodge circle is then determined by its first projection, allowing at most a real two-dimensional family, not a complex surface. There is no extra central Lie algebra because each projection is full. Consequently
\[
                      G=\operatorname{Res}_{E/\mathbf Q}\mathrm{SL}_2.
\]
The commutant is exactly $E$, by splitting into the three standard representations and descent. Weight-one Hodge homomorphisms are algebraic up to isogeny by the complex torus description and projectivity. In particular $J(C)$ is simple and has precisely this endomorphism algebra. The argument allows both a three-cycle group and the full symmetric group on embeddings.

## 3. The second curve and the invariant tensors

Fix such a $C$. Take a very general smooth hyperelliptic curve $F$ of genus $h$ (for $h=1$ use a double cover with four branch points). Its Hodge group on $U=H^1(F,\mathbf Q)$ is the full symplectic group. For instance the moving simple branch points give Picard–Lefschetz transvections along a chain of $2h$ successive arcs between $2h+1$ of them, with nonsingular alternating intersection matrix. The successive squares bracket to mixed products and then to the whole symplectic Lie algebra. Connected monodromy lies in the generic Hodge group by the fixed-part theorem or monodromy normality. One may take a finite level cover without changing this group.

The joint Hodge group is the direct product of these groups. Its projections are full by the definition of the Hodge group. For $h>1$ none of the three simple Lie factors of the first group is isomorphic to the simple symplectic Lie factor of the second. For $h=1$ a diagonal identification with exactly one of the three is impossible by Galois transitivity, and a diagonal relation with two would already contradict fullness of the first projection. This proves the assertion by the same simple-ideal argument. In particular $V\otimes U$ is simple rationally with endomorphism algebra $E$: over $\mathbf C$ it is a sum of three inequivalent irreducible tensor products and the commutant has dimension three, already attained by the field. Semisimplicity gives simplicity. It contains no rational Tate summand.

Every rational Hodge class on any product of copies of $C$ and $F$ is algebraic. After Künneth decomposition and removal of points and units, the only legs are $V$ and $U$. For the product group above the invariant tensors over $\mathbf C$ are spanned in every degree by products of pairings, by the symplectic first fundamental theorem in the three standard two-spaces and the standard $2h$-space. For the latter use the degree-one projected diagonal of $F$. For the former use the degree-one projected diagonal of $C$ acted on by a rational basis of $E$. These are actual rational divisor correspondences via the Abel map and Poincaré bundle; their linear combinations over $\mathbf C$ span the separate pairings by the three distinct embeddings. Rational spanning follows by base change. This is an all-degree argument: the possible alternating top forms in these symplectic representations are already generated by pairings.

## 4. Quotient and the whole transcendental structure

Let $\iota_C,\iota_F$ be the hyperelliptic involutions. Blow up $C\times F$ at all $8(2h+2)$ fixed pairs of the simultaneous involution, obtaining $P$, and let
\[
                     p:P\longrightarrow X=P/\langle(\iota_C,\iota_F)\rangle.
\]
The action at a fixed pair is $(-1,-1)$ on tangent coordinates, so on the blowup it fixes the exceptional curve pointwise and negates its normal parameter. Thus $X$ is smooth and projective, resolving the double cover of $\mathbf P^1\times\mathbf P^1$ with eight vertical and $2h+2$ horizontal branch lines. The exceptional images have square $-2$. By quotient transfer $p^*$ identifies rational cohomology with the invariants. Since the involutions negate both first cohomologies,
\[
       H^1(X)=0,\qquad H^2(X,\mathbf Q)\simeq
       \mathbf Q(-1)^{2+8(2h+2)}\oplus(V\otimes U).
\]
The first part is algebraic (the two rulings and exceptional classes), and the second has no rational divisors by §3. They are orthogonal either on the blowup or by simplicity. This proves the numerical statements and the field assertion, including $h^{2,0}=3h$.

More explicitly, let $b:P\to C\times F$ be the blowdown and $D_e$ the rational divisor on $C^2$ inducing $e\in E$ on $V$, projected off degrees zero and two. Then the surface correspondence with action
\[
             \tfrac12 p_* b^*(D_e\boxtimes\Delta_F)_* b_* p^*          \tag{1}
\]
uses only graphs and rational cycles, with the factors placed in source-target order. On $T(X)$ it is exactly $e\otimes1$, since the blowup terms are Tate and $p_*p^*=2$. In particular no unidentified Hodge projector is needed. The Hodge conjecture for every power of $P$ follows from §3 by the blowup decomposition: in each position the added summands are generated by individual exceptional divisors with algebraic duals. Pullback to $P^k$ and normalized pushforward by $p^k$ now prove it for $X^k$.

## 5. Topology and minimality

For simple connectedness project $X$ to the first quotient line. Away from the eight branch values this is a fibre bundle with connected fibre $F$, trivialized by the unbranched part of $C$. For any branch point of $F$ the image of $C$ times that point, properly transformed, gives a section. The bundle over the punctured sphere surjects on $\pi_1(X)$ by moving loops off the omitted divisors. Its fundamental group is generated by the section loops, which die in $X$ since the section extends over $\mathbf P^1$, and by the fibre group. The latter also dies: take generators of the fibre represented by loops avoiding the branch points, allowing change of base point to such a point of the smooth locus. Move the chosen point of $C$ along a path to a branch point of $C$, leaving the loops in $F$ fixed. This homotopy avoids every blown-up pair and projects to a free homotopy into the image of $\{c_{\rm br}\}\times F$, whose proper transform in the quotient is a rational curve. Hence all generators are null-homotopic.

The dualizing bundle of the normal double cover is the pullback of $\mathcal O(2,h-1)$ by the double-cover formula (half branch class $(4,h+1)$). The node resolutions are crepant, also seen by adjunction on the disjoint $(-2)$-curves. Thus the canonical class is nef, big when $h\ge2$, and semiample of Iitaka dimension one when $h=1$. This proves the remaining assertions.

## Limits

This construction supplies a positive surface result even for nonnormal $E$, and does not use any field action assumed algebraic on a K3. Its signatures and Hodge numbers are not those of a degree-two Picard-one K3: each of the three embeddings contributes $h$ holomorphic two-forms. Simplicity prevents extracting a smaller rational K3-type substructure from this tensor product. Nor is a decomposition into three embedding spaces a rational decomposition. The moving-cover and the product constructions therefore have different uses and different missing inputs for the original K3 problem.

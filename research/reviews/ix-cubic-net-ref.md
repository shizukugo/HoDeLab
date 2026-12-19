# IX · Cubic directions on a split sextic: audit and one-direction theorem

Work over C in rational Betti cohomology. Let `p(z), f(x)` be **any fixed smooth ternary sextics**, `F₀=p+f`. Put `R=Jac(p)`, `S=Jac(f)`, and `J₆=⟨z_i p_{z_j}⟩` in the space of ternary sextics. The two-cubic argument is correct. There is a sharper distinction:

* For a **Zariski-general** cubic `u(z)` and a very general cubic `A(x)`, `Hdg⁴(F₀+uA)=Q h²`. In fact for a Zariski-general pair `(u,A)` the **pencil** `F₀+t uA` has this property for very general `t`. The open of `u` can be chosen using `p` alone, independently of `f` (§4).
* For an **arbitrarily prescribed** smooth `u`, the statement is false, even when `u:R₃→R₆` is injective and adding a general second cubic would solve the problem. A fixed complete-intersection surface then witnesses failure on every smooth member of an explicit ten-parameter family (§5).

## 1. The proposed elliptic-curve argument

The partials form a regular sequence of quintics, so have no linear syzygies and `dim J₆=9`. A general cubic `u` is smooth and does not divide a nonzero element of `J₆`: the projective incidence of pairs `([u],[b])` with `[ub]∈P(J₆)` maps finitely to `P(J₆)` (proper with finite fibres by unique factorization), hence has dimension at most 8, less than the cubic parameter dimension 9. Fix **any** smooth `C=(u=0)` with this nondivisibility. The restriction `W=J₆|_C⊂H⁰(C,O_C(6))` has dimension 9. Its morphism is the Segre of the inclusion and the gradient map, so embeds `C` nondegenerately in `P(W^*)=P⁸` with degree 18. Smoothness of `p` ensures the gradient has no basepoint.

Restrictions of cubics give all `H⁰(C,O_C(3))` by the hypersurface sequence. Write `L=O_C(3)`, of degree 9, so `|L|=P⁸`. Consider the closed incidence

`I={(D,[w])∈|L|×P(W): D≤div_C(w)}`.

It is finite over `P(W)`: each nonzero section has only finitely many degree-nine subdivisors, even allowing multiplicities. If `I` dominated `|L|`, it would have a component of dimension 8, necessarily surjective to `P(W)` by finiteness and properness. Over the open of transverse hyperplanes the cover of **all** nine-element subsets of the 18 zeros is irreducible by full symmetric sectional monodromy ([Kadets, Prop. 1.1](https://arxiv.org/pdf/1809.07293#page=1); [Pirola–Schlesinger, introduction, (1)](https://arxiv.org/pdf/math/0312375#page=2)). In that cover the condition `O_C(D)=L` is closed by the Abel map. A closed subset dominating the base must be the whole cover. Exchanging just one of nine points would then make two distinct points linearly equivalent on a smooth elliptic curve, impossible. Thus a general `D=div_C(v)` for another cubic `v` imposes nine independent conditions on `W`.

For these transverse cubics `D` is the complete intersection of `u,v`, and `C[z]₆/(u,v)₆` has dimension `28−20+1=9`. The restriction of `J₆` to `D` is an isomorphism. Equivalently,

`(R/(u,v))₆=0`.

For a fixed smooth `u`, nondivisibility by `u` in `J₆` is also **necessary** for this conclusion with a general `v`, because otherwise the evaluation rank of `J₆` on `D` drops. This is a statement about the two-cubic generation test, not a necessary condition for HC.

## 2. Consequence for any good fixed pair

Suppose `(R/(u,v))₆=0` and vary the two cubics `A,B` freely in `F₀+uA+vB`. Standard grading gives `R_i=(u,v)R_{i−3}` for `i≥6`, hence `R_i=(u²,uv,v²)R_{i−6}` for `i≥9`, where the right sides denote sums of the indicated products. A rational primitive class persistent on an open of the smooth parameter locus continues as a Hodge class to a neighbourhood of the split point: use holomorphic vanishing against the Hodge filtration `F³` on the connected universal cover and the identity theorem.

At that point write `λ` for pairing against pole-three residues, on `⊕_i R_i⊗S_{12−i}`. First derivatives of all pole-two tests `H Ω/F²` give `λ(H L C₃)=0` for `L=u,v`, arbitrary cubics `C₃(x)`. Taking `H` of bidegree `(i−3,9−i)` eliminates all indices `6≤i≤9`. For `10≤i≤12` take `H=b_{i−6}(z)c_{12−i}(x)`. Second derivatives in two mixed directions, allowing repetition, combine to give pole-four numerator `H L₁ L₂ f` because products of cubics span all sextics as polynomials. Euler in the `x` variables reduces this to pole three with numerator `H L₁ L₂` and coefficient `(3+deg c)/18≠0` before the derivative factor 6. This eliminates all indices `≥6`. The perfect Jacobian pairing pairs only complementary indices, so the representative of the class has only indices `>6` and has square zero (socle degree 12 in `z`). Hodge–Riemann forbids a nonzero real primitive `(2,2)` class of square zero. See [Carlson–Griffiths, §3 Thm 2](https://publications.ias.edu/sites/default/files/infinitesimalvariations.pdf#page=6) for the residue product criterion.

Hence `Hdg⁴=Q h²` very generally. Here and below “very generally” can mean outside a countable union of proper closed algebraic subsets of the smooth parameter locus: after clearing denominators, [Cattani–Deligne–Kaplan, Thm 1.1 and Cor. 1.3](https://arxiv.org/pdf/alg-geom/9402009#page=2) apply to the twisted primitive variation. A dominating nonzero bounded-square component would yield a persistent local branch. No rational Hodge class on a general split pair was assumed algebraic.

## 3. A single general rank-one pencil suffices

The direct degree-six quotient argument cannot work for one `u`: `dim R₃=10<19=dim R₆`. Here is a different proof, with a **Zariski-open**, not just very-general, choice of pencil direction.

**Common-centre lemma.** Take an irreducible smooth parameter space `D` of polynomial directions `G_d` and the pencils `F₀+tG_d`. Let `U_d⊂A¹` be the smooth locus of this pencil, based at `0`. On a nonempty connected Zariski open `D°` the image in `GL(H⁴_prim(X₀,Q))` of `π₁(U_d,0)` is independent of `d` as an actual subgroup, not just up to conjugacy. Indeed, the discriminant polynomial in `t` has nonzero constant term. Over the function field take its squarefree part and shrink so the leading coefficient, denominators and squarefree discriminant are nonzero and the support specializes correctly (equivalently spread out the factorization with multiplicities). Thus the punctures in the affine `t`-line move locally without collision or escape to infinity. The pointed complements are locally topologically trivial by moving the roots inside disjoint small discs away from 0. Along a path in `D°` deform based loops accordingly in the total smooth locus. Parallel transport on the section `t=0` is the identity because the family there is literally constant. This proves equality of images, using also the reverse path. Singular pencil members need not be nodal; repeated discriminant factors cause no problem.

A rational primitive Hodge vector `α` at the common centre persists along a pencil if and only if its orbit under that pencil's monodromy is finite. For the forward direction, continue from the germ to the universal cover. All orbit elements at `0` are Hodge and have the same square; clear denominators and use positivity of the Hodge lattice in primitive `(2,2)`. For the converse, the stabilizer gives a connected finite étale cover of `U_d` by Riemann existence; there `α` is a global flat section. By [Deligne, *Théorie de Hodge II*, (4.1.2)–(4.1.3)](https://www.numdam.org/article/PMIHES_1971__40__5_0.pdf#page=37) ([text](https://translations.thosgood.net/hodge-theory/hodge-theory-ii/4.1-the-fixed-set-theorem.html#ii-4.1.2)), the Hodge structure on the fixed part is constant. Equivalently [Voisin, Thms 5.10–5.11](https://webusers.imj-prg.fr/~claire.voisin/Articlesweb/hodgeloci.pdf#page=28) lift the invariant Hodge class to a Hodge class on a smooth compactification of the pulled-back family; its restrictions are its flat translates. Thus the class is everywhere Hodge on the cover. In particular a persistent class on **one** pencil in `D°` gives the same persistent `α` at the common centre on **every** pencil in `D°`.

**Application.** Take `D=C[z]₃×C[x]₃`, `G_{u,A}=u(z)A(x)`. Suppose some nonzero class persists on an open of one of the pencils in `D°`; continuing to `0` supplies `α` as above. For every sextic numerator `H` differentiate its pole-two test twice at `0`. With `Ω` implicit,

`0 = 6 ⟨α, Res(H u² A² / F₀⁴)⟩`.

The same `α` works throughout `D°`, so the polynomial identity holds for all `u,A`. The squares of ternary cubics span the ternary sextics by polarization and ordinary multiplication. Since `u,A` vary independently we may replace `u² A²` by **any** product `P₆(z)Q₆(x)`. For `H=b_j(z)c_{6−j}(x)`, `0≤j≤6`, choose `P₆=p`. Euler in `z` gives

`Res(H p Q₆ / F₀⁴) = (3+j)/18 · Res(H Q₆ / F₀³)`

in cohomology, since `6p=Σ z_i ∂_{z_i}F₀`. This kills the whole bidegree index `j` of `λ`. Choosing `Q₆=f` and reducing in `x` instead kills index `j+6`. All 13 indices are exhausted, a contradiction by the perfect middle pairing. No statement about the span of iterates with one fixed `u` is being made: the fixed-part lemma is what licenses changing the direction with the **same** `α`.

It follows that for **every** direction in this open, `Hdg⁴=Q h²` for very general `t`. Hence for a Zariski-general fixed `u` the whole `A`-family has no persistent rational primitive Hodge class: a persistent class would continue to `A=0` and restrict to such a pencil. The same proof even works with directions `u=ℓ(z)³`, `A=m(x)³` for general linear forms `ℓ,m`, using the irreducible space of pairs of linear forms afresh; their sixth powers span the sextics. It is not necessary that this smaller direction space meet the preceding general open.

**Optional extension.** For each `1≤a≤5` take `G=ℓ(z)^a m(x)^{6−a}`. Let `n=6/gcd(a,6)`, `k=na/6`, `l=n(6−a)/6`, so `k,l≥1` and `k+l=n`. The same common-centre lemma and the `n`th derivative of pole two give numerators spanning `H·C[z]_{6k}·C[x]_{6l}` at pole `n+2`. Choose the last two factors as `p^k f^{l−1}Q₆` or `p^{k−1}P₆ f^l`. The `n−1` Euler reductions on opposite blocks each have nonzero factor `(3+degree of remaining numerator in that block)/(6·(current pole−1))`. This again kills every index. Thus the one-parameter conclusion holds in each bihomogeneous pure-power shape, with the general open taken separately for each shape.

## 4. An explicit sufficient open of fixed cubics depending only on p

This refinement removes even the dependence on the opposite sextic `f` in the choice of the first cubic. For any smooth ternary sextic `p` take the open of smooth `u` transverse to `p=0` for which `P=p/u²` has nondegenerate critical points with distinct critical values on `{pu≠0}⊂P²`.

* The critical equation is the vanishing of `u dp−2p du`, a section of `Ω¹_{P²}(9)` by the Euler relation. At the 18 transverse base points this has a simple zero (use local coordinates `p,u`); there are no other zeros on `{pu=0}`. At a fixed point off `p=0` with `u≠0`, criticality gives two independent first-jet conditions, and degeneracy a further condition since cubic second jets are arbitrary. The bad incidence has dimension at most `10−3+2=9`. At two distinct points cubic first jets are independently arbitrary: in coordinates at the first two vertices one uses the six monomials with at least two copies of the corresponding vertex variable. Two critical points and a prescribed ratio of their nonzero critical values impose five independent conditions, giving dimension at most `10−5+4=9`. This works for **any finite list** of prohibited nonzero ratios, in particular ratio one. Bertini supplies smoothness and transversality. These are open conditions: after excluding nonsimple zeros by properness on the plane, the zero scheme is finite étale, the transverse base locus is a union of sheets, and the distinct critical-point pairs are again finite étale over the base, so equalities of values have closed image.
* The top Chern number of `Ω¹(9)` is `9²−3·9+3=57` by the Euler sequence, leaving exactly **39** critical points off the base. Denote their values by `P_i`. For any fixed smooth `f` choose a cubic `A` with the analogous properties and critical values `Q_j` of `f/A²` avoiding ratios `Q_j/Q_{j'}=P_{i'}/P_i` for distinct `j,j'`. This is a nonempty open by the preceding jet argument. All `39²` products `P_i Q_j` are distinct.
* Exactly the parameters `t²=4P_i Q_j` puncture the affine line of `F₀+t uA`. Indeed a singular point has both blocks nonzero and `uA≠0` (if one factor vanishes the gradient in the opposite block cannot vanish). Euler in each block gives `2p=2f=−t uA`. Substitution in the gradients forces criticality in both planes and the displayed equation. Conversely at two critical representatives scale `z` by `λ` with `λ³=−t uA/(2p)`; the two gradients then vanish. These are assertions about the reduced set of punctures; each parameter can have multiple singular points.

The pairs with the above properties form a nonempty connected Zariski open with locally moving distinct punctures. So it can be used directly as `D°` in §3. In particular **every** `u` satisfying the stated condition for `p` works for every smooth `f`, with very general `A`. This is sufficient, not claimed necessary.

## 5. Sharpness for a prescribed cubic, even of maximal multiplication rank

For a triple `y` write `Y_i=y_i³` and take

`u=Y₁+Y₂+Y₃`, `q=Y₁−Y₂`, `r=Y₁+Y₂+2Y₃`,

`p=q²+ur=2ΣY_i²+3(Y₁+Y₂)Y₃`, `f=p` in the opposite variables.

The cubic `u` is smooth. The symmetric matrix of this quadratic expression in the cubes has diagonal 2, off-diagonals `0,3/2,3/2`, principal minors of size two `4,7/4,7/4`, and determinant `−1`. A critical point would force the principal submatrix indexed by its nonzero coordinates to annihilate the corresponding nonzero cubes, impossible. So `p` and the split fourfold are smooth. For **every** `A(x)` the fourfold `p(z)+p(x)+u(z)A(x)=0` contains the fixed surface

`u(z)=u(x)=q(z)+i q(x)=0`.

It is a complete intersection of type `(3,3,3)`: the product of the two irreducible affine cubic cones is integral, and the third polynomial does not vanish identically on it. The fundamental cycle has degree 27. On any smooth member its integral class cannot equal a rational multiple of `h²`: this would force self-square `27²/6`, not an integer. Hence a nonzero primitive rational algebraic class persists. The cause is the contact expression `p=q² mod u`, not loss of independence in the mixed tangent directions.

Indeed `J₆∩u C[y]₃=0` in this example. Under independent cube-root phases, the six off-diagonal terms `y_j ∂ᵢp` have distinct nontrivial weights, and none is divisible by `u` since each is a scalar times `y_j y_i²` times a linear form in the cubes not proportional to `u`. In the trivial weight, divisibility would require

`Σ a_i Y_i (∂p/∂Y_i)=(ΣY_i)(Σ b_i Y_i)`.

Square terms force `b_i=4a_i`, and the three mixed terms force `a₁+a₂=a₁+a₃=a₂+a₃=0`. Thus all coefficients vanish. The quotient by this single cubic has the smallest possible degree-six dimension 9, but its ten-parameter mixed family still carries the surface. For this **same** fixed `u,p,f`, §1 supplies a general second `v` for which very general `(A,B)` has no primitive rational Hodge class. This separates a prescribed cubic from a general one and gives a literal two-versus-one example, not a counterexample to HC.

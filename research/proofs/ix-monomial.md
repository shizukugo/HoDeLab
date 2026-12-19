# IX.23 · Rational HC for every monomial support through the Fermat sextic fourfold

Work over $\mathbf C$ with rational coefficients. Write $x=(x_1,\ldots,x_6)$. Choose **any subset** $\mathcal A$ of the 456 nonpure degree-six monomials, including possibly the empty subset. Consider
$$ X_c:\quad \sum_{i=1}^6 x_i^6+\sum_{a\in\mathcal A} c_a x^a=0\ \subset\mathbf P^5. $$

**Theorem.** A very general member satisfies the rational Hodge conjecture. For a Zariski-general direction $c$, the same holds for very general $t$ on $X_{tc}$. At **every smooth member**, all rational Hodge classes persistent in this family are algebraic. The latter also holds for the full smooth invariant system specified in §1. There is an exact character formula for the persistent rank. These conclusions also hold in the fixed-block families of [IX.22](ix-block-periods.md) for $d=6,n=2$, with the coverage and direction hypotheses there. In particular one may prescribe arbitrary smooth binary end forms, not deform them, and couple the blocks by products of powers of one linear form per block.

Here “persistent” means staying Hodge on an analytic open by flat transport; single-valuedness over the entire parameter space is not required. The quantifiers do not give HC for every individual sextic. A single prescribed direction may define a smaller Hodge problem even if its monomial support is the same. This does not give the missing cubic action at a prescribed split K3 pair.

**Comparison.** [Silaev, Theorems 1.1–1.2](https://zenodo.org/records/25101923) treats the Dwork pencil and a particular two-term extension, with explicit surfaces. We do not use the preprint as a theorem. Here **all** supports are allowed. Instead of producing equations for the cycles we use low-age automorphisms, uniruled quotients, and a split construction for the last group. No claim about priority is needed. All finite arithmetic in §3 can be reproduced with [the standalone certificate](../experiments/ix-monomial.mjs).

For the broader preceding work see also Silaev's [atlas draft](https://github.com/chromealex/hodge/blob/bcd04d370859ed051d177f5aacc3adeb575b84e6/paper3/monomial-atlas.tex) on selected monomial components and the [scope comparison](../reviews/ix-mono-periods-ref.md). The proof below requires neither that the support cut out a component of a Hodge locus nor that all its tangent directions integrate.

## 1. Pure sectors

Set $L=\{w\in(\mathbf Z/6)^6:\sum w_i=0\}$, $B=\langle a\bmod 6:a\in\mathcal A\rangle\subset L$, $H=B^\perp/\langle(1,\ldots,1)\rangle$ for the ordinary modular dot product. The diagonal phases of $H$ fix the equation. The full invariant system here means all degree-six equations whose monomials have exponent vectors in $B$ modulo six, with smooth hypersurface. This includes the Fermat equation. The primitive Fermat weights are
$$ w\in\{1,2,3,4,5\}^6,\qquad \sum w_i\in\{6,12,18,24,30\}. $$
Their $H$-characters are their cosets modulo $B$. Call a coset pure if every weight it contains has sum 18. The units modulo six are just $\pm1$, so the pure cosets automatically form Galois orbits. By [IX.22, §§1–3](ix-block-periods.md), the exact persistent primitive rank is the number of the 1,751 middle weights whose cosets are pure. Every rational class in these pure sectors stays Hodge at every smooth member. Conversely, on the full family or on the general pencils, these exhaust all persistent primitive rational classes. The empty support is interpreted as the constant Fermat family; the same formula is immediate there. By [IX.22, §4](ix-block-periods.md) this description applies unchanged to any of its block families using the expanded relation subgroup. In particular no unproved assertion about the algebraicity of arbitrary Fermat characters is an input here.

## 2. Two geometric tests on every fibre

Let $g$ be a finite automorphism of a smooth sextic fourfold $X$ having a fixed point where its nonidentity tangent action has age less than one. Age is the sum of the fractional arguments of the eigenvalues, in turns in $[0,1)$. By [Kollár–Larsen, Theorem 2](https://arxiv.org/html/math/0701466v1), $Y=X/\langle g\rangle$ is uniruled: $X$ is smooth projective with trivial canonical class and the global Reid–Tai condition fails. Every smooth projective resolution $Y'$ is uniruled and satisfies rational HC. Indeed resolve a generically finite dominant map from $\mathbf P^1\times D$ for a smooth projective threefold $D$. HC on $D$ follows from Lefschetz $(1,1)$ and hard Lefschetz; projective bundles and the smooth blowup formula preserve it here since the new centres have dimension at most two. Trace divided by the degree gives HC on $Y'$.

Thus every **invariant rational Hodge class** on $X$ is algebraic. Finite quotient pullback gives $H^4(Y,\mathbf Q)\simeq H^4(X,\mathbf Q)^{\langle g\rangle}$ by the finite geometric fibres and averaging, an isomorphism of mixed Hodge structures by functoriality and strictness. Pull the corresponding class to $Y'$ and then along a resolution of $X\dashrightarrow Y'$. This equals pullback of the original class to the same resolution by the commutative diagram over $Y$. Push down by degree one. No claim of smoothness of the quotient or of a Chow projector on its singular cohomology is needed.

Two collections suffice here. Let $\zeta$ be a primitive sixth root.

* **Small diagonal.** Take $b\in\{0,\ldots,5\}^6$ with $1\le\sum b_i\le5$, at least two coordinates zero and $b\cdot B=0\bmod6$. The diagonal $g_b=(\zeta^{b_i})$ has a fixed projective subspace of positive dimension on which $X$ has a point. At such a point the nonzero-weight directions contribute precisely their ambient weights on $T X$: the defining equation is invariant and the normal line there has weight zero. Smoothness gives the surjection to that normal line. Thus the age is $(\sum b_i)/6<1$. The projector to $g_b$-invariants covers any character $w$ with $b\cdot w=0$.
* **Equal columns.** If $a_i=a_j\bmod6$ for all $a\in B$, every nonpure monomial in the full invariant system has equal **integer** exponents in $i,j$. Both pure coefficients must be nonzero on a smooth member: otherwise the corresponding vertex is singular, as no $x_i^5x_k$ or $x_j^5x_k$ is allowed. After rescaling, all swaps $(x_i,x_j)\mapsto(\zeta^l x_j,\zeta^{-l}x_i)$ preserve the equation. Their fixed hyperplanes meet $X$ and the tangent actions there are reflections of age $1/2$. A vector killed by the invariant averages of all these reflections is negated by each, hence fixed by their products, in particular the reciprocal coordinate phases. Thus it can have weight $w$ only if $w_i=w_j$ modulo six.

To combine the tests, work in the rational primitive Hodge space with its positive definite intersection pairing. Each finite average is a self-adjoint orthogonal projection, with image algebraic by the preceding argument. The orthogonal complement of the sum of the images is the common kernel. Equivalently the simultaneous algebraic part can be split off using a rational polynomial in the sum of the projections, by inverting its nonzero spectrum. The equal-column swaps normalize $H$, so they preserve the sum of pure sectors: they permute the weight rows, preserving the sums and $B$. More directly the pure sum itself is an orthogonal direct summand stable under every test. The joint kernel there is contained in the sum of characters passing both remaining conditions
$$ b\cdot w\ne0\pmod6\quad\text{for every small diagonal above},\qquad
w_i=w_j\quad\text{for every equal-column pair}. $$
The conditions are constant on the whole coset. In particular counting weights in this necessary test can only overestimate the geometric remainder.

## 3. Finite lemma, including the realizability check

**Lemma.** For a subgroup $B$ generated by degree-six rows, the joint test of §2 on pure weights has no remainder, except up to coordinate permutations for
$$ B_* = B_{123}\oplus B_{456},\qquad
B_{ijk}=\{(u_i,u_j,u_k): u_i+u_j+u_k=0\bmod 6,\ u_i=u_j=u_k\bmod 3\}. $$
Here each summand is supported on its indicated triple. The 144 remaining labelled weights have each triple a permutation of $135$ or $234$.

**Proof by finite exhaustion.** The complete algorithm is given in [ix-monomial.mjs](../experiments/ix-monomial.mjs); all loops use exact bounded integers. For clarity, these are the proof and reproduction details, independent of any assumed list of supports.

1. Apply CRT and omit the last coordinate, determined by the sum. A subgroup is exactly a pair of subspaces of $\mathbf F_2^5,\mathbf F_3^5$; multiplication by $3,4$ separates the two factors. For each prime and each subset of pivot positions, insert unit pivot columns, zeros left of each pivot in its row, and every assignment in the free positions. This lists each subspace once. Reduce all $p^5$ vectors by these rows. The reduced vectors label cosets, and the zero fibre lists the members of the subspace. Restore coordinate six as minus the sum before any permutation or dot product.
2. On each list use the five adjacent transpositions; the sorted list of member indices determines the new subspace exactly. Traverse each orbit of **pairs** under these simultaneous permutations, not independent permutations. Each operation below is permutation-invariant.
3. List all vectors in $\{0,\ldots,5\}^6$. The 456 of sum six give all possible nonzero support generators. For the subgroup in question retain those reducing to zero at both primes. Their ranks at both primes must equal the two subspace dimensions. This test is necessary and sufficient for generation by some sextic support; pure powers only add the zero vector.
4. Mark the pairs of reduced cosets containing one of the 854 admissible nonmiddle weights. Of the 1,751 middle weights, ignore exactly those with a marked coset. For each of the rest test the 455 possible small vectors $b$ (first retaining only those annihilating both bases at their respective primes), and the equal columns of both bases. The resulting counts are below; “generated” refers to Step 3, not to the number of distinct support subsets.

| Count | Value |
|---|---:|
| Subspaces at 2, at 3 | 374, 2,664 |
| Labelled pairs | 996,336 |
| Simultaneous permutation orbits | 3,512 |
| Generated orbits | 2,269 |
| Generated labelled pairs | 639,827 |
| Generated orbits with any pure weight | 602 |
| Orbits with remainder before generation test | 8 |
| Generated orbits with remainder | 1 |
| Labelled generated pairs with remainder | 10 |

5. For the surviving representative the code takes the equal columns of the **modulo-three** basis containing the first coordinate as a triple, the rest as the other triple. The mod-two basis has even sum on each triple, the mod-three basis is constant on each triple. The ranks four and two give equality with the indicated spaces. The code checks the two allowed patterns on both triples of **every** residual weight, and the count $144=(6+6)^2$. It also checks that there are 14 possible nonpure rows in $B_*$. This proves the lemma. The finite calculation is used only for this lemma, not as evidence for the geometric lifting in §2 or §4.

### Independent smaller certificate

The [dual census](../reviews/ix-mono-census-ref.md) builds the subspaces of the **annihilators** by adjoining vectors instead of reducing exponent bases. It obtains the same exceptional orbit and shows that for generated subgroups the diagonal list can be shortened to $2e_i,3e_i,2(e_i+e_j)$. In particular the exceptional 144 weights form four characters of dimension 36. For the two single-coordinate operations and the phase transpositions the quotient is smooth Fano by the reflection and ramification calculation in [the simultaneous quotient analysis](ix-four.md). For the order-three pair, pencil by the ratio of the two coordinates. A general section is a smooth sextic threefold: the common base is smooth by invariance and the gradient criterion, and Bertini applies elsewhere. The pair rotation becomes a single-coordinate order-three reflection there; its isolated eigenpoint is off the section by smoothness. The quotient of the section is smooth with anticanonical pullback $\mathcal O(1)$ since the canonical bundle upstairs is $\mathcal O(1)$ and ramification has class $2h$. It is Fano, so the quotient fourfold is covered by rational curves. This gives a second route to the uniruledness needed in the reduced test.

The [geometry audit](../reviews/ix-mono-geometry-ref.md) gives an alternative using only commuting projections. Modulo algebraic classes each swap acts as $-1$ on Hodge classes, hence the reciprocal diagonal phases act trivially. One can project onto their invariants first and then apply the other diagonal tests.

## 4. Algebraicity of the entire exception

Every degree-six row in $B_*$ has sum zero modulo six on each triple; hence all its mass lies on one triple. Every smooth member is split:
$$ X:\ p(z_1,z_2,z_3)+f(y_1,y_2,y_3)=0. $$
The two plane curves are smooth by separated gradients. Each form is invariant under $R:(z_1,z_2,z_3)\mapsto(\zeta^2 z_1,\zeta^{-2}z_2,z_3)$ on its own triple and under common sixth-root scaling of that triple. The remaining characters have block sum 9, hence eigenvalue $-1$ on each block rotation. They are nontrivial on $R$ in each triple, since the three entries have pairwise distinct residues modulo three. The product of the rational sign projectors and the complements of the order-three averages therefore contains the whole remainder.

Use the cyclic surfaces $Y_p:w^6=p(z)$ and $Y_f:v^6=-f(y)$ in $\mathbf P^3$. Blow up $Y_p\times Y_f$ along the product of the two branch curves. The map
$$ ([z:w],[y:v])\longmapsto[vz:wy] $$
extends to a generically finite morphism of degree six to $X$: the base ideal is locally $(v,w)$, and over the open with both end forms nonzero there are six common root choices. The block rotations lift to inverse deck rotations on the corresponding surfaces and the triple rotations lift as written, leaving $w,v$ fixed. The exceptional $H^2$ of the centre, shifted by one, is trivial under the deck rotations, since both act trivially on the centre and preserve the exceptional hyperplane class. Thus the indicated sector of the pulled-back fourth cohomology lies in the tensor product of the two corresponding $H^2$ sectors: hypersurface surfaces have $H^1=H^3=0$, and the outer factors have trivial deck action.

On $Y_p$ the holomorphic two-forms are degree-two numerators by adjunction. The sixth-root deck phase contributes one extra power from the volume, so its $-1$ part has only the numerator $w^2$. This is invariant under $R$ since the determinant of $R$ is one. The same holds for conjugate forms and for $Y_f$. Thus the rational sign-and-nontrivial sectors in $H^2$ are entirely of type $(1,1)$, so are spanned by divisors by Lefschetz. Their exterior products pull back to algebraic classes on the blowup, and degree-six trace gives algebraicity on $X$. This uses no HC for an unknown pair of K3 surfaces. In particular it is not the invariant part of a pair of transcendental K3 lattices that is being discarded.

This proves algebraicity of the pure sectors for every smooth member. By §1 it proves the theorem, since the remaining degrees are ambient. For example the block sizes $(2,1,1,1,1)$ with one term of exponents $(2,1,1,1,1)$ or $(1,2,1,1,1)$ have persistent primitive ranks 312 and 108 respectively by the same formula; neither requires the binary sextic to vary.

**Inputs.** The only global geometric inputs beyond IX.22 are the quotient age criterion, resolution of indeterminacies with smooth centres, functorial mixed Hodge theory, the blowup formula, the Lefschetz theorems and the explicit split map. The subgroup certificate is separate from the analytic continuation argument. Additional, nonpersistent Hodge classes on special members are not asserted to be algebraic by this proof.

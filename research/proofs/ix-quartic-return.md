# IX.32b · Two downstairs quartic curves, and the degree-five return

## Statement and scope

Over $\mathbf C$ there exist nonconstant algebraic families of polarized K3 surfaces over open subsets of the **original parameter line**, of primitive square four, whose very general members have Picard number one and transcendental Hodge endomorphism field $E=\mathbf Q(\zeta_7+\zeta_7^{-1})$. For the first family the full cubic field acts by actual relative algebraic correspondences in cohomology. In particular the rational Hodge conjecture holds for the square of a very general member, a smooth quartic. The point of this statement is **transcendental rank 21**. No algebraicity of a Hodge similarity between degree four and degree two is assumed. These are not the degree-two realizations of the same rational variations.

Use the rank-seven $E$-variations of [IX.26a](ix-hyper-params.md), with generator notation, matrices and form $\Phi$ from [IX.26b, §5](ix-rigid-period.md). Put $q=\operatorname{Tr}\Phi$, not $2\operatorname{Tr}\Phi$. Both variations have the given nonconstant real polarized Hodge structures, one real factor of signature $(2,5)$ supporting the period, the other two negative definite, and full connected product of special orthogonal monodromies. The three complex rank-seven factors remain irreducible and distinct on any finite cover. These facts, not the finite exhaustion of rigid systems, are the inputs from those proofs.

## 1. Primitive square four and the correct signs

Let $O=\mathbf Z[t]$, $t=2\cos(2\pi/7)$, $\pi=2-t$, and let $N=O^7$ in the root basis of IX.26b. At each odd prime take $M=\pi^{-1}N$ locally. This trace lattice is self-dual there: the different is $(\pi)^2$, and the Gram determinant of $\Phi$ is minus four times a unit square. At 2 put
$$ M=N+\tfrac12\{v\in N:\Phi(v,N)\subset2O\}. $$
Here 2 is inert, the leading six-space of $N$ is unimodular over $O_2$, and the last line after orthogonalization has norm four times a unit. Thus $M$ is unimodular over $O_2$ and so for the trace. It is odd: on the halved last line trace of the reduced norm is a nonzero linear functional on $\mathbf F_8$ over $\mathbf F_2$. These lattices patch to a monodromy-invariant integral odd unimodular lattice $M$ of signature $(2,19)$.

Take its even sublattice $L$, of index two. For a characteristic vector $c$ of $M$ the element $c/2$ generates $L^*/L$, cyclic of order four, with square $-1/4\bmod 2\mathbf Z$. Indeed the characteristic congruence is $q(c)\equiv 2-19\equiv-1\bmod 8$ (or use the diagonal odd indefinite unimodular model). Gluing to $\langle4\rangle$ by this anti-isometry gives the even unimodular K3 lattice, with primitive generator $h$ and complement $L$. Its monodromy must act trivially on the discriminant to fix $h$.

The root reflection $C$ acts trivially there in both rows. To see this locally at 2, $C$ is reflection in $e_0$ of $\Phi$-norm $-2$. The reduction of the six-space spanned by $e_0,\ldots,e_5$ has alternating bilinear form. A characteristic vector for the trace can be chosen on the orthogonal last line alone, hence fixed by $C$. The discriminant automorphisms are just the signs. In II the order of $A$ is odd, so $A,C,B=AC$ all act trivially. In I one has
$$ |\det_{\mathbf Q}(1-B)|=|N_{E/\mathbf Q}(2(2+1-t-t^2))|=8, $$
using the displayed $g_a$ of IX.26b. If $B$ acted trivially on the discriminant, $|\det(1-B)|/4$ would be a square. Indeed $L/(1-B)L^*$ then has the perfect alternating pairing $((1-B)^{-1}x,y)\bmod\mathbf Z$ since $(1-B)^{-1}+((1-B)^{-1})^*=1$ and $L$ is even; its order is that ratio. Thus both $A$ and $B$ have negative discriminant sign in I. Twist this variation by the quadratic character branched at zero and infinity. The integral triples on the original line are therefore
$$ \mathrm{I}: (-A,C,-B^{-1}),\qquad \mathrm{II}:(A,C,B^{-1}). $$
This sign twist is on the local system **before** producing a K3 family. It does not require an automorphism acting by $-1$ on the primitive cohomology of a quartic.

## 2. Actual K3 families and their Hodge degrees

The construction of [IX.26b, §§1,3](ix-rigid-period.md) now works with $L$ and $h^2=4$ and **without a lattice orbit cover**. More explicitly, fix a marking of the glued lattice. The integral monodromy extends fixing $h$ and preserves the component of the period domain. Pass temporarily to a torsion-free normal level subgroup. Lift the periods over the resulting cover; after killing finite endpoint inertia the periods extend across punctures into the type-IV domain by boundedness and the maximum principle. The map to the arithmetic quotient is algebraic by compactification and GAGA. The period is not contained in a root wall, since no rational flat vector is identically orthogonal to it, by irreducibility at the active embedding and its conjugates. The ample locus is obtained by deleting the discriminant arrangement. Pull back the K3 family at sufficiently deep level there, then descend over the free parameter cover by change of marking. The cocycle is effective by the fine polarized level moduli (or faithful Torelli and ample descent). This gives the indicated **integral** variation, with no residual arbitrary sign. At isolated omitted wall points with trivial local monodromy one may use the polarized ADE model in the local calculation below. References and the level argument are in IX.26b; the period and level statements there for a fixed primitive polarization hold for any positive even square. For square four and Picard number one the polarization is very ample by the K3 linear-system criterion.

Very general Picard number one follows by countable hyperplane avoidance, and the endomorphism field is exactly $E$ by connected monodromy, using the finite conjugation action on the lattice of everywhere-Hodge maps as in IX.26a. In particular $H$ satisfies the finite-constituent exclusion in [IX.32a](ix-multiplicative.md).

Use the upper-extension convention of [IX.27](ix-k3-twist.md) and [the independent exponent check, §4](../reviews/ix-twist-age-ref.md). The orbifold Hodge-line degrees $\delta$ and the local characters $\alpha_p$ for the **integral** triples are

| row | $\delta$ | $\alpha_0$ | $\alpha_1$ | $\alpha_\infty$ |
|---|---:|---:|---:|---:|
| I | $3/20$ | $1/4$ | 0 | $3/5$ |
| II | $1/6$ | $1/21$ | 0 | $11/14$ |

In I the original characters $3/4,1/10$ both shift by $1/2$ modulo one. A base change of local degree $j$ replaces $\alpha$ by $\{j\alpha\}$ and multiplies the orbifold degree globally by the degree of the map. The upper degree is the orbifold degree plus the sum of these fractions. Fractions refer to the pullback action on the two-form with positive generator on the uniformizing parameter. Interchanging period-solution conventions without changing signs here would change the conclusion.

## 3. The good moving cover in row I

Set
$$ x=sF(w),\qquad F(w)=w^4(w-1). $$
The zero partition is $(4,1)$, the pole partition $(5)$, and the additional simple branch maps to $-256s/3125$. Take general $s$ so that this is a good smooth value. Let $Y_s$ be any smooth projective model over the $w$-line. Its upper Hodge degree is
$$ d=5\cdot\tfrac{3}{20}+\{4\cdot\tfrac14\}+\tfrac14+\{5\cdot\tfrac35\}=1. $$

Here is the local verification that at most **one** point has nonzero correction in the plurigenus formula. As in IX.27 §2, for a finite local monodromy $M$ fixing $h$ at the limiting period, contract the ADE roots perpendicular to $h$. In the stabilizer the Weyl group of these roots is the kernel of the map to automorphisms of the polarized ADE model. The chamber-preserving representative $\tau$ of the image of $M$ has moving rank no larger than that of $M$ (move each fixed vector in the root span to the chosen chamber and use a finite union of translates). A symplectic finite automorphism of a smooth K3 moving fewer than eight dimensions is trivial: if nonidentity, its fixed points are isolated, each contributes at least $1/4$ to the holomorphic Lefschetz number 2, so the trace on degree two is at most 6. Thus an element of trivial two-form character and moving rank at most seven is Weyl. A pure Weyl place has correction zero: after contraction the period chart descends without further base ramification, and the upper generator is nonvanishing at a general smooth point of the reduced central fibre. This argument needs neither a global simultaneous resolution nor a smooth original central fibre.

* At $w=0$, $(-A)^4$ has order 21. Its subgroups of orders 3 and 7 are symplectic in the preceding sense and each moves exactly six dimensions, by the eigenvalue lists of I. Both are Weyl, hence so is their product group. It would be incorrect to apply the rank-seven bound directly to the order-21 generator.
* At $w=\infty$, $(-B^{-1})^5$ has order seven, trivial character and moving rank six, so is Weyl.
* Over $x=1$ the reflection $C$ moves three rational dimensions and has trivial period character, hence is Weyl. Any other artificially omitted ordinary values have trivial inertia. The additional simple branch is over a smooth K3.
* At $w=1$ no fixed-locus calculation is needed. The correction of **any** fibre is strictly less than one by the definition of the upper line. Indeed the upper generator cannot be divided by a local parameter and remain regular.

For clarity, let $D$ be the vertical evaluation divisor of the relative canonical line pulled back from the base. If $b_p$ is the minimum of its order on each component of a fibre divided by the fibre multiplicity there, $0\le b_p<1$. Dividing a pluriform by the power of the generic generator reduces extension to the orders on the base, giving by [IX.27 §1](ix-k3-twist.md)
$$ P_n(Y_s)=\max\big(0,1+n(d-2)+\sum_p\lfloor n b_p\rfloor\big)=0\quad(n\ge1), $$
since $d=1$ and there is at most one nonzero correction. By the threefold uniruledness theorem (see [Miyaoka, p. 203](https://www.numdam.org/article/CM_1988__68_2_203_0.pdf)) $Y_s$ is uniruled. The effective local argument and the plurigenus computation depend only on the K3 polarization being primitive and ample generically, not its square being two.

## 4. The correspondence

For instance let $a=t=2\cos(2\pi/7)$ act by the specified $E$-structure (use another letter for the parameter in IX.32a). For general $s$ apply this **flat coefficient map** to parabolic $H^1$ of the pulled-back K3 system. This is a rational Hodge map on a canonical substructure of $H^3(Y_s)$, algebraic there by uniruledness, without assuming its original action on the K3 is algebraic. Spread and normalize by trace to get $A$ on the relative square of the threefolds. For a fixed general K3 parameter $x_0$ use $s=x_0/F(z)$ and the compact diagonal $w=z$ of [IX.32a](ix-multiplicative.md). The cycle
$$ -{}^t\Gamma_{x_0}\circ\widetilde A_{x_0}\circ\Gamma_{x_0}\in\mathrm{CH}^2(X_{x_0}\times X_{x_0})_{\mathbf Q} $$
acts as $a$ on the whole primitive degree-two cohomology, since the one interior ramification multiplicity is one. It generates $E$ on the very general transcendental space. The Künneth decomposition, points, the ample class, divisor products and this algebra prove the rational Hodge conjecture for the square there. Nothing is deduced by passing to the closure of a union of special period loci.

## 5. The degree-two comparison is a separate problem

The very general quartic has $\rho=1$, not a second polarization. On the common finite parameter cover its primitive variation and that of IX.26b are Hodge similar with multiplier two (clear the sign character). The absolute rational determinants are in different square classes, hence they are **not** isometric. Buskin cannot transfer this action by that comparison. Any actual algebraic correspondence inducing a nonzero transcendental map between such a pair would be enough: the map is invertible by simplicity, and the inverse on its image is algebraic by composing the transpose with a polynomial in the invertible adjoint product. It would carry the whole cubic action to the double plane. No such mixed correspondence is supplied in this proof. The result concerns a normal cubic, not a nonnormal one.


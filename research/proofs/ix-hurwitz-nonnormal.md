# IX.41 · Nonnormal quaternionic disks: a rank-twelve return, and limits on leaving its period surface

The positive result is §1. See the independent [geometry audit and extension table](../reviews/ix-nonnormal-geo-ref.md) and [lattice audit](../reviews/ix-nonnormal-lattice-ref.md), including the nonsplit conic case. The list in §3 concerns Eichler orders. The obstructions in §§2–6 concern specified monodromies and deformations, not arbitrary period curves.
All periods, families and cycles are over C; correspondences have rational coefficients. I use the positive-loop/upper-line convention of `research/proofs/ix-quartic-return.md`. An orbifold degree is divided by the degree of a finite cover trivializing the inertia. In particular the sign of an integral lift matters for the upper degree, not for the orbifold degree.

## 1. Positive theorem

Let $f(t)=t^3-t^2-3t+1=0$, $E=\mathbf Q(t)$, and choose the **negative** root as active embedding. Put $d=5+4t+t^2$. Consider the four-dimensional $E$-space
$$
 \Phi=-\frac{2}{d}\langle1,1,t,t\rangle,\qquad M_{\mathbf Q}=(E^4,\operatorname{Tr}_{E/\mathbf Q}\Phi).
$$
Use a component of the type-IV surface of oriented positive planes in the active summand. **There are nonconstant families over open rational curves with very general K3 transcendental lattice $M\simeq II_{2,10}$, Picard lattice $U\oplus E_8(-1)$, and endomorphism field precisely this nonnormal cubic. Multiplication by $t$ on the transcendental space is induced by an actual relative algebraic correspondence.** The curves cover the period surface off a proper exceptional set. In fact the action is algebraic at every period of the surface having transcendental rank twelve, also on any K3 rationally Hodge-isometric on $T$ to such a period. This includes examples of **every primitive ample degree $2n$, in particular two**, by changing the integral realization. Consequently the rational Hodge conjecture holds on the self-square of the very general such K3. This is not a rank-21 result: Picard number stays ten.

### Arithmetic and the integral model

The discriminant is $148$. The polynomial is irreducible by the rational-root test; at 2 the translate $f(X+1)$ is Eisenstein, and no odd prime square divides the discriminant. Hence $O=\mathbf Z[t]$ is maximal, 2 is totally ramified, and the field is nonnormal. We have $d=f'(t)(t^2-2)$, a totally positive generator of the different. Indeed $t^2-2$ is a unit, and the roots are in $(-3/2,-\sqrt2),(0,1),(2,5/2)$. The trace pairing $\operatorname{Tr}(xy/d)$ is $I_3$ on $O$ in the basis $1,1+t,2-t^2$ (direct multiplication). Write $\pi=4+t-t^2$, a totally positive generator of the prime of norm two. The Minkowski bound $6\sqrt{148}/27<3$ gives class number one; $-1,t,t-2$ have independent signs, so every totally positive unit is a square by Dirichlet's theorem.

Take the quaternion algebra $B=(-1,-t)_E$. Its norm is $\langle1,1,t,t\rangle$. It is split at the active real place and Hamiltonian at both others. Both entries are units at odd primes, so these places split, and the sole dyadic place splits by reciprocity. For a maximal order $R$ let
$$
 M=R,\qquad (x,y)=-\operatorname{Tr}_{E/\mathbf Q}\big(\operatorname{trd}(x\bar y)/d\big),
 \qquad \Gamma=R^1/\{\pm1\}.
$$
Here the bar is quaternion conjugation. This lattice is even by the norm formula, and unimodular since at every finite place the matrix order has perfect reduced trace pairing and $d^{-1}O$ is trace dual to $O$. Its signature is $(2,10)$, so it is $II_{2,10}$. Thus $M\perp N$, $N=U\oplus E_8(-1)$, is the K3 lattice by even unimodular lattice classification. The maximal-order norm-one quotient $X=\Gamma\backslash\mathfrak H$ is compact with signature $(0;2,2,2,3)$ by [Voight, Table 4.3](https://jvoight.github.io/shim-tables/shimbound-tables.pdf#page=3), [machine-readable table, row 3,148,1,1](https://jvoight.github.io/shim-tables/shimbound-tables.txt). Thus its coarse curve is a projective line and $\deg K_{X,\mathrm{orb}}=-2+3/2+2/3=1/6$.

### Period surface, reflection and conics

At the split place identify $B$ with $M_2(\mathbf R)$. The periods may be written
$$
 P(z,w)=\binom z1(1,-w),\qquad z,w\in\mathfrak H.
$$
This is the rank-one quadric parametrization; $\det(P+\overline P)=-4\Im z\Im w$ for complex conjugation. The action $x\mapsto a x b^{-1}$ of $R^1\times R^1$ induces the two Möbius actions, while $S:x\mapsto-\bar x$ interchanges the factors. These are integral isometries, extended by the identity on $N$. On $M$ the kernel of the projective action of this group is $\{\pm I_M\}$. We have a period map from the coarse quotient
$$
 \operatorname{Sym}^2 X\simeq\mathbf P^2.
$$
This source need not be the full arithmetic quotient. The diagonal is the adjoint disk $B^0$ (trace zero). The reflection $S$ is negative on the scalar $E$-line and positive on $B^0$; the integral scalar lattice is $-2I_3$. Hence it is exactly the product of three orthogonal root reflections. At any translate of the diagonal the conjugated statement holds. The line on the bidisk is the tensor of the two tautological lines, whose squares on each disk are the orbifold canonical line: the tangent is the homomorphism from the tautological line to its symplectic dual. This also directly gives $\delta=1/6$ on the diagonal.

Let $q:D\to X$ be the double cover branched at the four cone values. It is elliptic; take a ramification point for origin, so the involution is $v\mapsto-v$. For $a\in D$ with $2a\ne0$ use
$$
 v\longmapsto\big(q(v),q(v+a)\big),\qquad
 C_a=D/(v\sim-v-a)\longrightarrow\operatorname{Sym}^2 X.
$$
The ordered map is injective: equality at $v,-v$ with distinct points would force $2a=0$. Its derivatives cannot vanish together, so it embeds the smooth $(2,2)$ curve. The second map is injective and pulls back $\mathcal O(1)$ to degree two, since a divisor of pairs containing a given point pulls back to degree four upstairs. Hence it is a smooth rational conic. At $a=0$ it gives the diagonal conic. The maps are an actual deformation, for instance after writing $v=v'-a/2$ locally in $a$. The family sweeps the plane generically: lift any ordered pair to $v,v'$ and take $a=v'-v$.

The conic meets the diagonal transversely at the four images of $2v=-a$, all away from the cones. Indeed there the involution has simple branching, and the difference of the ordered coordinates has nonzero derivative since $q$ is unramified there. Their squares give local parameters downstairs. Each cone line (pairs containing a fixed cone value) is tangent to $C_a$ in a single point, since on $D$ the corresponding two points each have multiplicity two and are exchanged. These four tangencies are distinct and disjoint from the four crossings. Thus both the branch splitting and the cone contacts are realized geometrically, not just by a normal-sheaf count.

### Integral lifts and Hodge degree

On the conic with the eight points omitted take the projective monodromy just described. Lift each peripheral generator to the integral group on $M$, as follows. At the four diagonal crossings take the conjugate of $S$ with trivial period character. Locally the ordered lifts at equality can be taken equal at the centre, so the factor exchange is indeed the projective inertia. At the three order-two tangencies take the identity: the **projective** one-factor monodromy was squared. At the order-three tangency the one-factor generator is likewise squared projectively; choose its lift's sign so the product relation holds. This is possible since the product already lies in $\{\pm I_M\}$. The punctured sphere has just this relation. The lifts fix $N$ pointwise. In particular this sign is an integral choice of VHS, not a presumed automorphism of a generic K3. The period map is equivariant for these lifts and defines the polarized variation.

On $D$ the orbifold line degree is $\frac12(2+2)\deg K_{X,\mathrm{orb}}=1/3$; pullback through ramification multiplies orbifold degree, as can also be seen on a common finite level cover. Thus $\delta(C_a)=1/6$. The only possibly nonzero upper-line character is at the order-three tangency. It equals **$5/6$**, since the upper extension has integral degree $\delta+\sum\alpha$ and $0\le\alpha<1$; the two possible lift exponents cannot be interchanged at will. Here and below the characters are pullback characters of the two-form for the positive local generator, cf. [Fujino–Fujisawa, §2.14 and Theorem 2.15](https://arxiv.org/pdf/2304.00672), `research/proofs/ix-k3-twist.md`, §§1–2.

### Monodromy, Hodge field, and actual K3s

On the punctured ordered cover each of the two projective projections has finite-index image in $\Gamma$, by the finite coverings of the punctured $X$ (extra deletions do not hurt). These groups are Zariski dense in $\mathrm{PSL}_2$ by non-elementarity, or [Borel's density theorem](https://www.jstor.org/stable/1970150). The identity component of the joint Zariski closure is the full product. Otherwise its Lie algebra is a graph, by simplicity and surjectivity. The normalizer of such a graph in the adjoint product is the graph itself, whereas inertia over the order-three cone in the first factor is nonidentity with identity second factor. Over the algebraic closure the same argument applies, or take the complexification. Consequently the active four-dimensional tensor is irreducible on every finite-index subgroup. The two other constituent representations are irreducible by conjugation, and are inequivalent to the active one since they admit invariant positive hermitian forms and the active one is unbounded. Galois conjugation then gives pairwise inequivalence. Hence the rational commutant on every finite cover is exactly $E$, and $M_{\mathbf Q}$ has no finite constituent. The period spans the active factor by irreducibility. Every nonzero rational vector has nonzero active projection, so very generally no nonzero rational class of $M$ is of type $(1,1)$.

For precision about the Hodge field, remove the countably many proper analytic Hodge loci for rational endomorphisms, using the universal cover. On a nonexceptional fibre all Hodge endomorphisms are everywhere Hodge there. Conjugation by monodromy preserves their integral lattice and the positive definite pairing $\operatorname{tr}(a^* b)$ on it, since they preserve the Hodge decomposition and the adjoint is for the flat polarization on $M$. Thus they commute with a finite-index subgroup. The commutant computation proves the assertion; scalar multiplication by $E$ is manifestly Hodge.

Choose a primitive positive $H\in N$ not perpendicular to any root of $N$ (an explicit choice is given below). The integral representation fixes $H$. For the ample $H$ period problem the finitely many wall points on the base may be deleted: after a finite level cover the periods extend across the finite inertias in the domain, the root arrangement is locally finite by negative definiteness perpendicular to $H$ and a positive plane, and no such root is identically perpendicular by the preceding argument. Passing temporarily to a torsion-free normal level, the period is algebraic by the compact-curve graph theorem, and the equivariant level data descend to the **stack**, retaining the chosen linear monodromy. The ample period theorem therefore produces the family on the original open rational curve. See [Madapusi Pera, Prop. 4.2, Thm. 4.8, Cor. 4.15](https://arxiv.org/pdf/1301.6326), [Di Lorenzo–Fringuelli–Vistoli, §§1.2–1.12](https://arxiv.org/pdf/2305.07574), and `research/proofs/ix-rigid-period.md`, §3. The relative ample class lifts to a bundle by [curve Brauer vanishing](https://stacks.math.columbia.edu/tag/03RH). This construction does not require ampleness of the original square-two class on the unimodular model.

### Moving cover and return

Put the order-three tangency at $x=\infty$ and take the moving double cover
$$
 x=sF(w),\qquad F(w)=w(w-1).
$$
For general $s$ its other branch value $-s/4$ is smooth. The upper degree on the cover is
$$
 2\cdot\tfrac16+\{2\cdot\tfrac56\}=1.
$$
The diagonal crossings are pure Weyl also for the polarization $H$: the three roots lie in $M$, are perpendicular to $H$ and to the period at the crossing. Their products remain Weyl even if there are further roots there. Trivial inertia likewise gives zero correction. For the local Weyl quotient and the canonical formula see [Alexeev–Engel, §5](https://arxiv.org/html/2505.22557v4#S5) and `research/proofs/ix-k3-twist.md`, §§1–2. Thus at most the sole point over infinity contributes, with correction $0\le b<1$. On a smooth projective threefold model the plurigenera are $\max(0,1-n+\lfloor nb\rfloor)=0$ for every $n\ge1$. It is uniruled by [Miyaoka, p. 203](https://www.numdam.org/article/CM_1988__68_2_203_0.pdf).

Apply the compact diagonal inverse of `research/proofs/ix-multiplicative.md` (IX.32a) to $M_{\mathbf Q}$, not blindly to the full primitive space with its extra constants. Here is why the argument applies unchanged on that summand. Write $R^2=M_{\mathbf Q}\oplus N_{\mathbf Q}$ with $N$ constant and extend the coefficient action by zero on $N$. On the punctured $w$-sphere the image of compact in ordinary $H^1$ for a constant coefficient is zero. Hence the compact image in $H^3$ in IX.32a §1 is just the parabolic $H^1$ for $M$. The Gysin input in §3 is restricted to $u\in M$; the vanishing of the fibrewise $R^0_!,R^2_!$ used there is on $M$ alone and holds on every finite pullback. The possible boundary error in §4 is a map **from $M$** to finite monodromy, hence zero. All maps are flat on the indicated summands, so no algebraic projector onto $M$ is being assumed. With $r=1$, the actual cycle is $-{}^t\Gamma_{x_0}\,\widetilde A_{x_0}\,\Gamma_{x_0}$ in the notation there, $A$ realizing multiplication by $t$ on the compact image using uniruledness. This gives the relative correspondence after shrinking. The usual points, divisor products, diagonal and compositions then supply all Hodge classes on the very general self-square.

### Scope beyond the individual curves

One can also obtain the assertion at every rank-twelve period, not by taking the closure of an arbitrary countable set of special periods. Work on a connected small marked analytic ball in the bidisk where $H$ is ample, with the local K3 family; the very general periods of the construction lie on such balls. The desired flat pure $H^2\otimes H^2$ Künneth class is $t$ on $M$, zero on $N$ (identify by cup product). At rank twelve one cuts out $M$ with the usual algebraic projector from points and the inverse intersection matrix on $N$. In a projective analytic family the locus where this fixed flat class is represented by a rational cycle is a countable union of closed analytic sets: take finite rational combinations on relative Hilbert spaces, proper over the ball for fixed polynomials, and connected components; the class is flat on each by flatness of the universal cycles. Equivalently pull back the algebraic relative Hilbert schemes from a finite polarized level chart. Proper analytic image gives closedness. A countable cover by proper such sets cannot contain an open set. More explicitly, take a small product chart in $(a,v)$ where the conic construction is locally an isomorphism onto a period ball (the ordered map is étale away from the branch points and the diagonal). For every admissible $a$ the good rank-twelve parameters cover its slice except countably many points. If all analytic sets were proper, each could contain a whole slice only for a discrete set of $a$; take an $a$ outside their countable union and use the same argument on the slice. Thus the class is algebraic on a whole open ball. Continuing by overlapping balls gives it throughout the $H$-ample period surface: the complement of the locally finite proper complex wall arrangement in the bidisk is connected, and the same countable closed-image argument propagates across each overlap. Rank twelve implies $H$ is off all walls. No spreading of a single isolated algebraic class is used.

### Polarizations

For the unimodular realization write $N=U(e,f)\oplus E_8(-1)$ and $H=ae+bf+v$, using the positive $E_8$ inner product on $v$. The possible primitive ample squares are exactly
$$
 2ab-|v|^2,\qquad a>b>\langle v,\theta\rangle,\quad v\text{ strictly dominant},\quad H\text{ primitive},
$$
where $\theta$ is the highest root. The least is **1240**, attained at $31e+30f+\rho$, $\rho$ the sum of fundamental weights. In contrast $e+f$ is a primitive square-two quasi-polarization in the adjacent closed chamber, never ample here.

Here are details of the chamber calculation. Number the simple roots by a chain $1,\ldots,7$ with node 8 at node 3. The marks of $\theta$ are $(2,4,6,5,4,3,2,3)$; the diagonal of the inverse Cartan matrix is $(4,14,30,20,12,6,2,8)$ and its total sum is 620 (multiply by the stated Cartan matrix). Thus every dominant $v$ satisfies $|v|\le\langle v,\theta\rangle$ by the triangle inequality on fundamental weights. Reflect a positive integral vector off all walls into the stated region: take $a,b>0$, use the finite Weyl group for $v$, interchange $a,b$ if needed, and if $b<\langle v,\theta\rangle$ reflect in $e+\theta$, lowering $a$ and $a+b$. Redoing these operations terminates; equality would be a root wall. Conversely for a root $r=ue+wf+x$, $|x|^2=2uw+2$, take $w\ge0$ up to sign. For $w\ge2$ the pairing is at least $w(a-|v|^2/(2b))-b/w>0$ by completing the square. For $w=1$ the cases $u=-1,0$ use $a>b$ and the highest-root bound, and for $u\ge1$ use $\sqrt{2u+2}\le u+1$. For $w=0$ use the finite root inequalities. Thus there is no orthogonal root, and one may choose the ample marking by the K3 cone theorem. For minimality write $v=\rho+v'$, $k=\langle v',\theta\rangle$, so $|v'|\le k$, $|\rho|^2=620$, $\langle\rho,\theta\rangle=29$. The lower bound $2(31+k)(30+k)-(\sqrt{620}+k)^2$ is strictly increasing for $k\ge0$.

**Primitive ample square $2n$ for every $n\ge1$ by rational isometry.** In $U^3\oplus E_8(-1)^2$ take the primitive sublattice $N'$ generated by
$$
 h=e_1+n f_1,\quad e_2-25n f_2,\quad (3x,4x)\ (x\in E_8(-1)).
$$
Primitivity follows summand by summand from the coprime coefficients. Inside $N'$, $h^\perp$ has no roots, and $N'_{\mathbf Q}\simeq U_{\mathbf Q}\oplus E_8(-1)_{\mathbf Q}$. Its complement is rationally isometric to $M_{\mathbf Q}$, explicitly $U_3\perp\langle-2n,50n\rangle\perp E_8(-25)$ over the integers. Transport a rank-twelve period by that isometry. The Picard lattice is exactly $N'$ and $h$ may be marked ample by [marked period surjectivity](https://doi.org/10.1007/BF01390067), Riemann–Roch and the chamber theorem. The rational isometry extends over the Picard spaces, so [Buskin's Theorem 1.1](https://arxiv.org/pdf/1510.02852) and the inverse isometry transfer the action. More generally the same extension works for any rationally Hodge-isometric $T$ by Witt cancellation. This is an **isometry**, not a nonsquare similarity. For a family on this changed integral model a finite lattice-orbit cover may be necessary, but one transfers the correspondence already obtained, not the uniruledness calculation.

## 2. Why splitting this seed on a level does not increase the rank

Put $h=e+f$ in the original $N$ and $L=h^\perp=M\perp K$, $K=E_8(-1)\oplus\langle-2\rangle$. To view this inside a rank-seven cubic domain, take the additional rational $E$-form $-\langle1,1,2\rangle/d$ on $K_{\mathbf Q}$. Its trace is $-I_3^2\perp(-2 I_3)\simeq -I_8\perp\langle-2\rangle$ since $2I_2\simeq I_2$ rationally. Here $E_8$ is rationally Euclidean by its standard coordinate realization. No $O$-action on $L$ is required.

At **every** period of the whole bidisk, the perpendicular roots in $L$ are the disjoint union of those in $K$ and those in $M$: both integral summands are even and the perpendicular part is negative definite. The latter roots span at most six rational dimensions. Indeed the annihilator of the period in $M_{\mathbf Q}$ is $E$-linear and its active part has dimension at most two over the reals. Therefore the displayed $E_8$ is the unique root-system component of that type. Its rational $E$-span is all of $K_{\mathbf Q}$, since the span has dimension a multiple of three between eight and nine. **Every integral $E$-linear stabilizer of such a period preserves $K_{\mathbf Q}$ and $M_{\mathbf Q}$.** Even any integral $E$-linear identification of two such periods does. This covers arbitrary ADE and non-Weyl enhancements, not just individual reflections.

In particular a small deformation of a compact curve in this period surface in the fixed arithmetic quotient, including one first pulled to a level or branched cover, cannot leave the surface. Here is the local-to-global justification. In the domain use finite-quotient neighborhoods at the limiting periods, whose only identifications come from the point stabilizer. Along a finite cover of the source by small patches choose lifts of the limiting periods in the bidisk. Changes of chart on overlaps along the old curve preserve $K$ by the preceding paragraph. For sufficiently nearby maps the same property holds for all chart changes by proper discontinuity, shrinking the patches and using compactness (a sequence of violating changes would have a constant subsequence identifying two limiting lifts). Thus the monodromy preserves $K$, also around newly split branch values. Its action there is finite by negative definiteness and integrality. Kill that action and the finite endpoint inertia on a finite cover. Projection of the holomorphic period line to this constant vector space is zero since its degree is positive. Hence the entire new curve is still in the bidisk. The same argument works on a smoothing of a nodal compact curve **all of whose components lift to this bidisk**: at a node align the two lifts; every remaining neck transition in a small quotient chart is a stabilizer element. The argument concerns the original degree-two lattice, not an arbitrary lattice after a rational isometry.

## 3. The degree budget and a second geodesic disk

Throughout §§3–5 a norm-one disk means the adjoint of the order's norm-one group on $U_B=B^0$, acting trivially on the four negative $E$-lines $W$ (or with a common overall sign). It preserves a degree-two primitive lattice $L$; **the latter need not be an $O$-module**, nor need it split as the two rational summands. The ambient form on $U_B$ is $-2a\,\mathrm{nrd}$ over $E$ for a totally positive $a$, by invariance. We consider deformations of coarse period maps in the integral $E$-linear quotient, equipped off finitely many points with the corresponding linear period system. Monodromies are finite locally: after quasi-unipotence a unipotent power is identity at a compact embedding and hence everywhere. A positive power of the period line descends through each finite stabilizer, so its rational degree is constant under deformation and adds over components of a stable limit (use a common multiple in the finitely many local charts).

**Character budget.** Use $\beta=\{2\alpha\}/2$, the least nonnegative exponent modulo sign. If a rational pullback of degree $n\ge2$ with at least one ramification unit over a fresh good value has upper degree one, then
$$
 \delta+\sum\beta\ \le\ 1-\frac1{2n}<1. \tag{1}
$$
Indeed a point of local degree $j$ gives at least $j\beta-(j-1)/2$ in the new upper formula. At most $2n-3$ ramification units lie over the old bad points, by Riemann–Hurwitz. This is necessary for the moving-uniruled method, not for the existence of a correspondence by other means.

At a cone of order $m$ the adjoint disk has $\alpha=1/m$ for the unsigned action. In fact in a positive uniformizer the marked period transforms by inverse transport and the tangent to the disk is the homomorphism from its Hodge line to the fixed negative axis. On the surface conic of §1 the only nonzero $\beta$ is likewise $1/3$. Under small deformations the sum of the $\beta$'s in a cluster is congruent to its old value modulo $1/2$. To see this, choose a finite quotient chart at the centre and trivialize the period line there by a frame equivariant under the stabilizer's central-fibre character (average a local frame). New local monodromies are elements of this stabilizer, and their product around the boundary agrees on the old period branch with the old projective inertia. More precisely, cover the boundary by overlapping small lift charts; at a regular starting point two choices of the limiting branch differ by an element fixing the whole old branch projectively. Its action on the span of the branch is scalar, necessarily a sign by orthogonality on that nondegenerate span (the active ternary or four-space). Proper discontinuity and compactness ensure the same finite list of changes for nearby lifts, as in §2. The character on a new fixed fibre is the chart character by the equivariant frame. This proves the congruence, also if a stable degeneration has a contracted tree at the centre: take one boundary per incident nonconstant limb, oriented positively around its omitted point. Their characters add, by the relation of the boundary loops on the punctured connecting region. Thus newly appearing clusters cost a nonnegative multiple of $1/2$ when no old character was present.

Here is the entire nonnormal cubic list of **Eichler-order** norm-one Shimura signatures of rational coarse curve and $\delta\le1/2$, from [Voight's corrected Table 4.3 and data](https://jvoight.github.io/shim-tables/). To reproduce it retain the lines beginning `<3,` of the [text table](https://jvoight.github.io/shim-tables/shimbound-tables.txt), nonsquare field discriminant, genus 0, and $0<-2+\sum(1-1/m)\le1/2$. All have finite quaternion discriminant one.

|field discriminant|level norm|orders|$\delta$|sum of old $\beta$|
|---:|---:|---|---:|---:|
|148|1|2,2,2,3|1/6|1/3|
|148|2|2,2,2,2,2|1/2|0|
|229 or 257|1|2,2,3,3|1/3|2/3|
|321|1|2,3,3,3|1/2|1|

There is no nonnormal triangle in this range. The last two rows already fail (1), including nearby deformations. In the first row all new inertia away from the order-three cluster must have trivial character modulo sign. At that cluster the stabilizer's characters modulo sign are generated by the old one: the real positive plane is defined over $E$ there (complement of the elliptic axis in $U_B$), so its finite eigenvalues have degree at most two over $E$. Nonnormality gives trivial intersection with every cyclotomic field, hence orders only $1,2,3,4,6$. The image contains order three and is cyclic, excluding order four. Multiplying by old inertia and an overall sign therefore reduces any element there to one fixing the two-form. In the level-two row all new characters must be trivial modulo sign.

**Attaching one further norm-one disk in the original $L$.** Start with either the adjoint disk of §1 or one of its smoothed conics. If a second positive-degree disk in the same $E$-quotient is attached at a single point, the degree bound leaves it at most $1/3$. For $E$ of discriminant 148 the only norm-one possibility is the maximal-order group, and a multiple cover can have degree at most two. The following obstruction also allows a multiple cover of the first component, provided the sum of multiplicities is at most three. With multiplicities $1+1$, unless both $1/3$ characters meet at the node, one pays at least $2/3$ in total, contradicting (1). If both meet, their reduced sum at the node is $1/6$; it would be incorrect to assert cancellation. With multiplicities $1+2$ the degree is $1/2$, so $n=2$ in (1), allowing total $\beta\le1/4$. Unless the double component is ramified over its character point and attaches there to the other character point, this is impossible: two separated $1/3$ points on the double component still cost at least $1/3+1/6$ after a single attachment. In every surviving case the new disk passes through the bidisk at its order-three point. These arguments allow contracted connectors carrying additional branch values; they do not require a balanced stacky node.

**Projection lemma at that point.** Any such disk must be contained in the same bidisk. Choose lifts meeting at the period $p$, so that the fixed $E_8(-1)$ of §2 is orthogonal to $p$. Use $a$ for the attached disk's form. At every odd rational prime the action of the norm-one group on the trace lattice forces
$$
 v_{\mathfrak p}(a d)\equiv0\pmod2\qquad(\mathfrak p\nmid2). \tag{2}
$$
Here are details of the local argument, also used below. We may test arbitrary norm-one elements of the local matrix orders independently by [strong approximation, Kneser–Platonov, statement in Rapinchuk Thm. 2.3](https://arxiv.org/pdf/1207.4425#page=12), applied to the simply connected absolutely almost simple $\mathrm{SL}_1(B)$, noncompact at the split real place; intersect the dense image with the open compact order-unit conditions at all finite places. In $\mathfrak{sl}_2$ use the matrix units $e,f$ and $H=\operatorname{diag}(1,-1)$. From the difference of the adjoint actions of $1+se$ and $1-se$, dividing by 2, we have $s\,\mathrm{ad}(e)$ supported only on this ternary summand in the local integral operator algebra for all local integral $s$. The same holds for $f$. Their bracket yields $\mathrm{ad}(H)$ with eigenvalues $2,-2,0$; the projectors to the first two lie in the algebra by interpolation with zero constant term. The two adjoint operators connect all three basis vectors with unit coefficients, so all supported matrix units with arbitrary integral coefficients occur. This splits off a local homothety of $\mathfrak{sl}_2(O_{\mathfrak p})$ as an orthogonal summand. It is self-dual since $L$ has determinant of absolute value two. The trace duality formula proves (2). Thus by the class number and unit signatures, scaling coordinates makes $ad=c$, $c=1$ or $\pi$. This normalization does not assume a maximal integral endomorphism ring.

A lift of the elliptic generator can be taken of trace one and norm one; write $u=2\eta-1$, $\mathrm{nrd}(u)=3$. For $r\in E_8(-1)$ its projection to the attached ternary space is $z u$, $z\in E$, since it annihilates $p$. At odd places $z$ is integral by the split lattices just obtained and primitivity of $u$: its norm has valuation at most one since 3 is inert. At the dyadic place use the matrix $\eta=\left(\begin{smallmatrix}0&-1\\1&1\end{smallmatrix}\right)$ in an integral basis (irreducible reduction). Pair $r$ with $(\mathrm{Ad}(1+se)-1)r$, using that the four negative lines are fixed. Matrix multiplication gives, up to sign, the requirement
$$
 \operatorname{Tr}_{E_2/\mathbf Q_2}(4 c z^2 s^2/d)\in\mathbf Z_2\qquad(s\in O_2).
$$
The $\mathbf Z_2$-span of the squares contains $2O_2$ by polarization and also $\pi^2 O_2$, since $\pi^2 O_2/2O_2$ is generated by the class of $\pi^2$. Consequently $v_\pi(4cz^2)\ge-2$, whence $z\in(2\pi)^{-1}O$ for either $c$.

Write $y=2\pi z$. In positive signs the axis metric on these projected vectors is $(3/2)\operatorname{Tr}(c y^2/(\pi^2 d))$. The integral coordinate functional $y\mapsto\operatorname{Tr}(b y/d)$ has squared dual norm $(2/3)\operatorname{Tr}(\pi^2 b^2/(cd))$. Take the three independent $b$'s
$$
 c=1:\quad t,\ 1-t,\ t-t^2;\qquad
 c=\pi:\quad 1,\ t,\ 1-t^2 .
$$
The traces before multiplication by $2/3$ are $(1,2,2)$ and $(1,1,2)$ respectively by reduction modulo $f$. Orthogonal projection on the negative definite perpendicular of the period cannot increase lengths. Hence the induced integral functionals on $E_8$ all have squared dual norm strictly less than two, and vanish by unimodularity and the minimum of $E_8$. Thus the entire attached ternary space is orthogonal to $E_8$, hence to its $E$-span $K_{\mathbf Q}$. Apply §2 to the nodal union. This also handles the case where the first component's distinguished period is not itself a ternary CM period: the attached disk supplies the rational axis at the common point.

This attachment obstruction is for the given integral cubic embedding and the specified norm-one disks; it is not a classification of arbitrary arithmetic normalizer quotients or of other rational changes of lattice.

## 4. Intrinsic mirror bound for the maximal-order disk, without the split integral model

Now allow **any** lattice $L$ as in §3 with the full norm-one disk of discriminant 148, not necessarily the lattice of §1. The bound below is also the first step for the norm-two Eichler level. Rescale the ambient $E$-metric to $b=-\Phi/a$, thus $b(x,x)=2\,\mathrm{nrd}(x)$ on $U_B$ and $b$ is positive on $W$. At a disk point, call an integral $E$-linear stabilizer $g$ symplectic if it fixes the two-form, and mixed if $g$ does not preserve $U_B$. This includes all the proposed mixed $E$-reflections. We do not assume generation by reflections.

If such a mixed symplectic element exists, the positive real two-plane has an algebraic axis $E Y\subset U_B$ perpendicular to it: the nonzero $E$-linear block $U_B\to W$ vanishes on the plane and has rank one. Thus the point is already special, even before integrality. Put $D=\mathrm{nrd}(Y)$, normalize $Y$ primitive in the maximal trace-zero order (class number one), and write
$$
 gY=cY+w,\qquad w\in W,\qquad \gamma=2(1-c).
$$
At every embedding $D>0$ and $0<\gamma<4$ by strict Cauchy–Schwarz on the negative part of the period metric, equivalently the positive part of $b$. For a reflection in $Y+Z$ the projected ratio is $b(Y,Y)/b(Y+Z,Y+Z)=\gamma/4$.

Let $h$ act by order-unit conjugation on $U_B$ and trivially on $W$. The $E$-trace of an integral $E$-linear operator is an algebraic integer: its eigenvalues are among those of the underlying integral rational operator. This uses no $O$-stability. Applying it to $(g-1)(h-1)$ gives
$$
 \frac{\gamma}{4D}\,\Delta(h)\in O,\qquad
 \Delta(h)=b(Y,(h-1)Y). \tag{3}
$$
Indeed the upper-left block of $g-1$ is $-(\gamma/2)Y b(Y,-)/(2D)$. Strong approximation permits all local tests of (3). At odd places the differences $h-1$ span the matrix algebra locally by the proof of (2) (the nonunital span is already an algebra), so $D$ divides $\gamma$ away from two.

Use the fixed dyadic matrix order and write $Y=\left(\begin{smallmatrix}A&B\\ C&-A\end{smallmatrix}\right)$, $D=-A^2-BC$, $v=v_\pi$, $v(2)=3$. Denote upper and lower unipotents by $e(s),f(t)$, suppressing $\mathrm{Ad}$. In the full group use $j=0$; in the Iwahori group use $j=1$, with $s\in O_2$, $t\in\pi^j O_2$. The two unipotent differences are $C^2s^2,B^2t^2$; the mixed difference
$$
 \Delta(e(s)f(t))-\Delta(e(s))-\Delta(f(t))
 =-2stBC-(2As-s^2 C)(2At-t^2 B)
$$
follows by pairing $(e(-s)-1)Y$ with $(f(t)-1)Y$. Thus the minimum valuation is at most $6+j$: if the first two tests exceed that bound, $A$ is a unit and the mixed difference at $1,\pi^j$ has exactly that valuation. Consequently $\gamma\in\pi^{-j}O$.

For $j=0$, $\gamma$ is 1, 2 or 3: $\gamma-2$ is an algebraic integer with all conjugates of absolute value $<2$, hence a root of unity plus its inverse (apply Kronecker to the roots of the corresponding reciprocal quadratic). A nonnormal cubic has no nontrivial abelian subfield. For these three values (3) implies respectively $v(B),v(C)\ge3,2,3$; in particular $D$ is a dyadic unit. By the odd divisibility, inertness of 3, class number and unit signatures, $Y$ can be multiplied by a unit to make $D=1$ or $3$, and $D=3$ is possible only for $\gamma=3$. But $D=1$ would make $-1$ a square modulo $\pi^4$: impossible, since $v(A^2+1)=\min(2v(A-1),3)$ for a unit $A$ (expand at 1). Therefore
$$
 \gamma=D=3,\qquad \eta=(1+Y)/2\in R^1,\qquad \eta^2-\eta+1=0 .
$$
This occurs only at the **single order-three cone**. At a common lift of that cone all distinct vectors in the orbit of $Y$ under its symplectic stabilizer have pairwise normalized product $-1/2$. Indeed the only other possibility for distinct vectors is $-1$, and an antipodal pair together with a third vector would give the excluded value $+1/2$. Thus the orbit has at most three vectors, spanning at most two dimensions; there is at most **one** mixed normal $E$-line. In §1 it occurs: $S_\eta(x)=x-\operatorname{trd}(x\bar\eta)\eta=-\eta\bar x\eta$ is integral and is the product of three commuting root reflections on the trace lattice; $1,\eta$ give the $A_2$ plane in positive signs with Gram $\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$ before the trace. The ordinary crossings of §1 are the translated diagonal reflections, not four independent normal directions.

The span of $U_B$ and that single line (or just $U_B$ if no mixing occurs) is preserved by the old disk group and by all symplectic stabilizers along the disk. Indeed all order-three lifts are carried into one another by elements acting trivially on $W$, and the stabilizer at one lift preserves the span of its orbit. Any disk-preserving element takes the set of all these mixed directions to itself by conjugation. By (1), all inertia needed for a nearby curve with a good moving cover reduces to these elements up to sign and old inertia. To justify this last use globally, choose a finite chart cover of the compact limiting curve, separating the finitely many points with stabilizer larger than the generic pointwise stabilizer (in each finite chart, fixed loci on the disk are the whole branch or isolated). On the complement the transition maps differ from old disk transitions by pointwise stabilizers. On each remaining small source disk, monodromy is generated by the new peripheral loops in the one limiting stabilizer chart. The reduction at the order-three cluster was given in §3. This proves invariance of a proper rational subspace for the new monodromy. Its definite orthogonal complement is again finite-monodromy, so the positive-line argument of §2 rules out Picard number one. In fact at least nine rational algebraic dimensions besides the polarization remain.

## 5. The borderline norm-two Iwahori disk

This five-cone row has $\delta=1/2$ and no old order-three cone. It is relevant because an elliptic point for the overgroup can become an ordinary mirror point here. The following calculation treats it even for an arbitrary invariant degree-two lattice. All inertia of a candidate smoothing reduces to symplectic inertia by (1). Use (3) with $j=1$.

### The short-height list

Put $z=(t^2-1)/2$ (here $t$ is the field generator again). Then $1,t,z$ is a basis of $\pi^{-1}O$, and its unweighted trace Gram matrix is
$$
 G=\begin{pmatrix}3&1&2\\1&7&3\\2&3&4\end{pmatrix},\qquad
 \operatorname{diag} G^{-1}=(19,8,20)/37 .
$$
Thus $\gamma=A+Bt+Cz$ has $|A-2|\le2, |B|\le1, |C|\le2$ by $\operatorname{Tr}((\gamma-2)^2)<12$. Besides $1,2,3$ the list is as follows. For exact enumeration on the given box retain the triples for which the three elementary symmetric functions of the conjugates are positive both for $\gamma$ and $4-\gamma$ (equivalent to positivity since all roots are real). Use $s_1=\operatorname{Tr}x$, $s_2=((\operatorname{Tr}x)^2-\operatorname{Tr}x^2)/2$, $s_3=\det(\text{multiplication by }x)$.

|$(A,B,C)$|$\pi\gamma$ in $1,t,t^2$|$N(\pi\gamma)$|
|---|---|---:|
|$(1,-1,1)$|$(1,0,0)$|1|
|$(1,0,1)$|$(2,1,0)$|5|
|$(2,0,1)$|$(6,2,-1)$|31|
|$(2,0,-1)$|$(10,2,-3)$|1|
|$(3,0,-1)$|$(14,3,-4)$|19|
|$(3,1,-1)$|$(15,4,-4)$|23|

Use $A,B,C$ anew for the entries of the primitive matrix $Y$. If $\gamma$ is nonintegral, $v(\gamma)=-1$, so (3) forces $v(C)\ge4,v(B)\ge3$ and $D$ is a unit at two. By odd divisibility and unit signatures we may take $D=1$ or $\pi\gamma$. But $-D$ must be a square modulo $\pi^7$. Taking absolute field norms modulo four requires $N(D)\equiv3\bmod4$ (the prime is totally ramified); the norm-19 case fails the stronger congruence. One exact check for the latter is $A=x+yt+zt^2$ with $x,y,z\in\{0,1\}$: none has $A^2+14+3t-4t^2$ divisible by $4$ in all three coordinates. Squares modulo four depend only on $A\bmod2$. Thus only the norm-31 and norm-23 rows need be kept, with $D=\pi\gamma$ and $4\pi-D$ a totally positive unit by the complementary rows. The calculation need not assert existence for either one.

For $\gamma=1,3$ the bounds are $v(B)\ge2,v(C)\ge3$, so $D=1$ is impossible as before; for $\gamma=3$ we must have $D=3$. Now $v(A^2+3)\ge5$ forces $v(A-1)\ge3$, and so $v(BC)\ge6$. Hence $(1+Y)/2$ lies in at least one of the two adjacent maximal orders (the second has upper and lower entry ideals $\pi^{-1},\pi$). Its reduction there is irreducible, forcing both off-diagonals units in that vertex's matrix basis. This gives exactly the two possible valuation patterns $(3,3)$ and $(2,4)$ for $(B,C)$. For $\gamma=2$ one has $v(B)\ge1,v(C)\ge2$, hence again $D$ a unit and we may take $D=1$; $v(A^2+1)=3$ forces $(1,2)$.

In the last case the point is a **unique** orbit on the Iwahori disk. Indeed the index-three map to the maximal curve corresponds to the action on the three residue lines by $\mathrm{SL}_2(\mathbf F_2)=S_3$, surjectively by approximation. The order-three generator acts as a three-cycle and the three order-two generators have product a three-cycle, so exactly two are transpositions and one is identity. A matrix $Y$ of the last type reduces to identity, hence occurs above the latter cone. At this cone $(Y-I)/\pi$ reduces to a nonzero nilpotent: it cannot vanish since $Y^2=-1$ and $v(2)=3$, and its determinant is $2/\pi^2$. The extra lower-entry divisibility $v(C)\ge2$ means that this nilpotent preserves the chosen residue line; there is exactly one such line. Similarly each of the two order-three patterns is a single orbit over its corresponding maximal-order cone, since the three-cycle acts transitively.

### Pairing distinct mixed directions, including non-reflection stabilizers

For every mixed symplectic $g_i$ normalize its axis to $u_i$ as in the following table. Here $r_i=\gamma_i/2$, $b(u_i,u_i)=\ell_i r_i$, $\epsilon=1-3t+t^2$ has $\epsilon^2=2/\pi^3$, and in the right columns $A_i,B_i,C_i$ denote the entries of **$u_i$**.

|type|$\gamma_i$|$u_i$|$\ell_i$|$v(2A_i)$|$v(B_i)$|$v(C_i)$|
|---|---|---|---|---:|---:|---:|
|$P$|3|$Y_i/2$|1|0|0|0|
|$P'$|3|$Y_i/2$|1|0|$-1$|1|
|$Q$|2|$Y_i/(\pi\epsilon)$|$\pi$|2|0|1|
|$R$|nonintegral|$Y_i/2$|$\pi$|0|$\ge0$|$\ge1$|

Define $w_i$ by $g_i u_i=(1-r_i)u_i-r_i w_i$ and $w_i^-$ in the same way for $g_i^{-1}$. Thus $b(w_i,w_i)=\ell_i(2-r_i)$. In block form the upper-left block is $1-u_i b(u_i,-)/\ell_i$; the lower-left and upper-right blocks are $-w_i b(u_i,-)/\ell_i$ and $-u_i b(w_i^-,-)/\ell_i$. Let $d_{ij}=b(u_i,u_j)$ and $e_{ij}=b(w_i,w_j^-)$. Taking the trace of $(g_i-1)(h-1)(g_j-1)$ gives
$$
 \frac{\big(b(u_i,h u_j)-d_{ij}\big)(d_{ij}+e_{ij})}{\ell_i\ell_j}\in O . \tag{4}
$$
This works irrespective of the unobserved $W$-block. Replacing the second element by its inverse permits every pair of $w$'s. At odd places the difference in parentheses generates the unit ideal as $h$ varies, by the matrix-unit argument and primitivity. Thus $e_{ij}$ is integral there.

Here are the dyadic details to make the denominators in (4) reproducible. For upper unipotents the first factor is
$$
 (2A_j C_i-2A_i C_j)s+C_i C_j s^2,
$$
and for lower unipotents the same formula with $C$ replaced by $B$ and the linear term negated, at parameter $\pi$. Independently moving the two lifts by old disk elements leaves their normal vectors unchanged up to the choices of axis signs. Within one of $P,P',Q$ take the common axis proved above. Upper and lower unipotents then give respective available minimum valuations $0,0,2$ (use the lower for $P'$). Between $P,P'$ or $P,R$ the upper test gives 0; between $P',R$ the lower gives 0. Between $Q$ and $P$ the lower gives 1, and between $Q$ and either $P'$ or $R$ the upper gives 1. For two $R$'s the mixed difference, pairing $(e(-1)-1)u_i$ with $(f(\pi)-1)u_j$, has valuation one from the product of $2A_i-C_i$ and $2\pi A_j-\pi^2 B_j$; thus some test has valuation at most one. Interchanging indices and inverting $h$ preserves these bounds.

If neither type is $Q$ then $v(d_{ij})=-3$; if exactly one is $Q$ it is $-1$, from the diagonal product in each case. Hence (4) gives $v(e_{ij})=v(d_{ij})$ in these cases. For two $Q$'s, $v(d_{ij})\ge1$ and (4) gives $v(e_{ij})\ge0$. All four types have
$$
 b(w_i,w_i)=\pi s_i^2,\qquad
 s_i=\begin{cases}1/(\pi^2\epsilon)&P,P',\\1&Q,\\
 \sqrt{4\pi-D_i}/(\pi^2\epsilon)&R.
 \end{cases}
$$
These $s_i$ are units away from two. Therefore for a pair not both of type $Q$, $e_{ij}/(\pi s_i s_j)$ is a nonzero algebraic integer with all conjugates of absolute value at most one, hence $\pm1$ by the norm inequality and reality. Equality means the normal lines coincide. For a pair of $Q$'s this quotient lies in $\pi^{-1}O$; the only elements of that lattice with all conjugates strictly smaller than one in absolute value are zero. Indeed the preceding $G^{-1}$ bound with trace square $<3$ allows only $|A|\le1,B=0,|C|\le1$, and $\operatorname{Tr}(A+Cz)^2=3A^2+4AC+4C^2$ excludes every nonzero pair. Thus these lines coincide or are orthogonal.

### Why four independent directions still cannot occur

If a type other than $Q$ occurs, all normal lines coincide. Otherwise they arise at one orbit and, at a common lift, are the lines besides $E u$ in the symplectic stabilizer's orbit of $E u$. If there were four distinct ones, that finite stabilizer would permute five orthogonal axes transitively. It would have an element inducing a five-cycle, acting on their span by a signed permutation in bases with squared norm $\pi$ and on the orthogonal two-plane by the identity. Squaring if necessary gives an order-five element $J$ with the same cycle type and signs removable by basis changes.

The rational determinant of the whole trace form gives a contradiction. Indeed $\det_E b$ has class $2\pi^4$ since $2\,\mathrm{nrd}$ on the trace-zero matrices has determinant 2. As $|\det L|=2$, the formula for the transferred determinant gives
$$
 v_2(148\,N(a))\equiv0\bmod 2
$$
(use $v_2 N(2\pi^4)=7$). On the moving part of $J$ use the reference sum-zero lattice in $O^5$ with coefficient $-a\pi$, not assumed to be the actual lattice. Its trace determinant has valuation
$$
 v_2\left(5^3 (148\,N(a\pi))^4\right)\equiv4\bmod8.
$$
All $J$-stable dyadic lattices there have the same valuation modulo eight: compare by intersection, since every index exponent is divisible by four on a module over $\mathbf Z_2[\zeta_5]$, unramified of residue degree four ($2$ has order four modulo five). The averaging projector of $J$ splits off the moving lattice orthogonally over $\mathbf Z_2$ in $L$; its determinant valuation could therefore only be zero or one. This contradiction excludes all four directions. The argument also explains why merely taking four formally interchangeable normal lines misses an integral obstruction.

Finally the proper span of $U_B$ and the available mixed normal lines is invariant under the required local stabilizers: if there is one normal line the inverse block formula proves it, and in the multi-line case all mixing comes from the single $Q$ orbit and its orbit span. Elements preserving the disk preserve the collection by conjugacy. As in §4, the remaining definite summand precludes Picard number one in a nearby curve satisfying (1). This does not prohibit all deformations; §1 is an explicit example of a successful deformation in fewer directions.

## 6. Changing the integral realization of the conic before taking a level

There is a useful strengthening of §2. Keep the conic's monodromy on $M_{\mathbf Q}$ and extend it by the identity on a negative rank-nine $E$-stable rational summand $K_{\mathbf Q}$; allow overall signs. On the original conic, or after **any degree-two pullback**, any preserved even primitive degree-two lattice in this space splits integrally into the moving and fixed spaces. The argument also works on any pullback of degree at most three for which a pure one-factor order-three element survives.

Indeed on the ordered cover, inertia at one of the order-three points, raised to the fourth power, is left multiplication by a norm-one element $\xi$ of exact order three, trivial on $K_{\mathbf Q}$. A subgroup of index at most two contains it. Away from 3 the averaging idempotent splits off $K$ and $M$. At 3 use all conjugates by the full ordered monodromy. On the left these range over the conjugates by $R^1$, since the projection to $\Gamma$ is surjective: the kernel of the covering parity on the punctured sphere still surjects onto $\Gamma$ because a cube of a cone-three loop has odd parity and is trivial in $\Gamma$. Modulo the inert prime above three, $\xi$ is a nonidentity unipotent in $\mathrm{SL}_2(\mathbf F_{27})$ (otherwise $\mathrm{nrd}(\xi-1)=3$ would be divisible by nine). By strong approximation the conjugates generate the full residue group: in a basis putting the unipotent in upper triangular form, diagonal conjugation scales its parameter by all squares, whose additive span is the field; the opposite unipotents follow as well. The subgroup of these pure left operators retained on a cover of degree at most three still has full residue image, since $\mathrm{SL}_2(\mathbf F_{27})$ is perfect (commute unipotents with a diagonal of square not one) and no nontrivial subgroup of $S_3$ is perfect. Take an operator reducing to $-I$ on the matrix order, so its characteristic polynomial on $M$ evaluated at one is a 3-adic unit. Applying that polynomial and dividing by this unit is the integral projector onto $K$ at 3. These polynomial arguments apply to an arbitrary preserved lattice, not just the order lattice used to compute the characteristic polynomial.

The rank-twelve even summand is unimodular: its determinant divides two and cannot be even of valuation one, by the even rank of an alternating matrix modulo two. Thus the negative definite rank-nine summand has discriminant form $\langle-1/2\rangle$. It must be $E_8(-1)\perp\langle-2\rangle$: reverse sign and glue to positive $E_7$ of discriminant form $\langle3/2\rangle$ to get an even unimodular rank-sixteen lattice. By [Witt's classification](https://doi.org/10.1007/BF02940750) it is $E_8^2$ or $D_{16}^+$. Roots of the latter are $\pm e_i\pm e_j$, admitting no $E_7$ component in a root subsystem: on each connected coordinate graph change signs along a spanning tree, obtaining all differences by reflection, and any further sum then generates the full $D$ system. In $E_8^2$ the irreducible $E_7$ is in one factor, primitive by determinant two, with perpendicular $\langle2\rangle$. This proves the claim. Now the $E_8$-span argument of §2 applies. If the pullback has degree three and loses every such order-three element, the dyadic projector argument here does not apply; the fixed original lattice in §2 still has the obstruction at every level. This distinction is essential when both the arithmetic subgroup and the lattice are changed simultaneously.

# IX.49 · Geometry of the two determinant examples; real bidisks and mixed cycles

**Citation correction.** For the ADE chart in §2.4 use [the revised period-stack and ADE-stack proof in IX.55 §2](../proofs/ix-det-bidisk-check.md). The separated-quotient assertion of the older Theorem 2.11 is not a dependency. The original calculation and its citation are retained below for traceability.

I take the two seven-dimensional quadratic spaces and patched integral lattices of §§2–3 of the determinant draft as input. Write

$$
P_1(X)=X^3-2X^2-3X+2,\quad P_2(X)=X^3-2X^2-5X+4,\qquad
E_1=\mathbf Q(t),\quad E_2=\mathbf Q(y),
$$

where $P_1(t)=P_2(y)=0$. Both fields are totally real and **nonnormal**, of discriminants $316,1016$. Write $(V_i,\Phi_i),L_i,R_i$ for the space, lattice and prescribed multiplier order, respectively. The trace of $\Phi_i$ is the **negative** of the K3 cup form on the primitive rational space; signatures of $\Phi_i$ are $(5,2),(7,0),(7,0)$ with the distinguished embedding first. I use ordinary cup signs on an actual $H^2$ or an auxiliary K3 lattice. The multiplier order on a transcendental lattice here means the stabilizer **inside the specified cubic field**, not in a possibly larger Hodge field. Picard numbers and transcendental ranks are geometric over $\mathbf C$. Correspondences have rational coefficients unless otherwise specified.

**Conclusions.**

* The geometric assertions of §4 hold. One can strengthen “very general” for the Hodge field at Picard number one to **every** such period in the indicated domain. On each ball the prescribed action is algebraic even across further Picard jumps, with a small clarification about extensions. The exact order assertion concerns the rank-preserving points.
* For **316**, one can replace the CM-field balls by a dense collection of pieces of **real-multiplication bidisks**, very generally $\rho=10$, $\dim_{\mathbf Q}T=12$, $\operatorname{End}_{\rm HS}T=E_1$, with exact order $R_1$. They carry the entire algebraic $E_1$-action. There are also real-multiplication curves of rank nine with the exact order. The reason is a sweeping pencil on an auxiliary quaternionic period surface. Its relative K3 self-products have rationally connected models. This is not a claim of rational connectedness after arbitrary level changes or after the final rational Hodge transport.
* For **both** examples there are moving mixed pairs with an **algebraic similarity of ratio two but no rational Hodge isometry** on the very general transcendental spaces. For 316 these can have genuinely real Hodge field; for 1016 the construction here uses a CM field. In addition, there are densely placed **cross-example** mixed pairs at $\rho=4$ on both sides, with the two different exact orders on a common rational Hodge structure of rank 18. The latter pairs are individual CM points, not a moving RM family. In these mixed results one gets the full rational Hodge conjecture for the indicated products (at the stated generic ranks and fields). A geometric form of the cycles with two finite projections is given at the end.
* None of these conclusions gives the missing nonscalar cycle at rank 21. In particular there is no change from a nonnormal to a normal cubic, no degeneration from a special locus to a less special point, and no boundedness assertion across the dense collection.

## 1. Audit of the period and cycle argument

### 1.1. Integral marking, period domain, polarization

Suppress $i$. The graph of the isomorphism between the two order-two discriminant groups of $-L$ and $\langle 2\rangle$ is isotropic since their quadratic values are opposite. Its orthogonal quotient is zero. The even unimodular overlattice has signature $(3,19)$ and hence is the K3 lattice $\Lambda$. Both summands are primitive: a class of the graph supported on one summand is zero. In particular $h^\perp=-L$ **integrally**. There is no further saturation when calculating the primitive multiplier order.

Let $\tau$ be the active real place. The periods are

$$
\mathcal D=\{[\omega]\in\mathbf P(V_{\tau,\mathbf C}):
\Phi(\omega,\omega)=0,\quad \Phi(\omega,\bar\omega)<0\}.
$$

The two components are the two orientation choices for negative real two-planes; each has complex dimension five. Multiplication by $E$ is self-adjoint and of Hodge type $(0,0)$ on the primitive space. Every nonzero rational vector of $V$ has nonzero projection to $V_\tau$ (take coordinates over $E$). Thus every extra rational divisor cuts out a proper analytic condition: the open part of a nonsingular complex quadric spans its ambient space. A countable union of these conditions has empty interior. The root walls for classes of cup square $-2$ orthogonal to $h$ are **locally finite**: on a compact set of planes the positive norms obtained by reversing sign on the plane are uniformly equivalent to a fixed Euclidean norm; a perpendicular root has bounded norm. Off those walls one can realize the marked period with $h$ ample by surjectivity and the chamber theorem, even when there are other divisors. See [Alexeev–Engel, §§3–5, in particular Theorems 3.4, 3.12 and 5.5](https://arxiv.org/html/2505.22557v4#S3), here only for a single positive primitive polarization. Weyl reflections or a change of positive-cone component are choices of marking in realizing the prescribed period, not operations that must preserve an already chosen geometric $E$-action.

For clarity, ample square two suffices for the double-plane assertion. In the fixed-component exception of [Huybrechts, *Lectures on K3 surfaces*, Ch. 2, Cor. 3.15(ii)](https://ncatlab.org/nlab/files/HuybrechtsLecturesOnK3.pdf#page=34) one has $h=mF+C$, $F^2=0$, $F C=1$, $C^2=-2$. Then $m=2$ and $h C=0$, impossible. The base-point-free system has three sections by Riemann–Roch and vanishing, and gives a finite map, since $h$ is ample, of degree two onto $\mathbf P^2$. It is flat by smoothness and equal dimensions. The trace splitting and double-cover canonical bundle formula give branch degree six; a singular branch point would make the cover singular. A merely nef degree-two class should not be used here without the wall qualification.

### 1.2. The field, including at individual points

For the actual rational transcendental structure $T$ of a projective K3, evaluation on the period injects $D=\operatorname{End}_{\rm HS}(T)$ into $\mathbf C$: a map killing the period kills its conjugate, hence has rational image of type $(1,1)$, necessarily zero. Thus $D$ is a number field, $[D:\mathbf Q]\mid\dim_{\mathbf Q}T$, and adjunction induces complex conjugation at the period embedding by pairing the line with its conjugate. At $\rho=1$ the subfield $E$ gives $[D:\mathbf Q]=3$ or $21$. In degree 21 the involution is trivial by oddness; the period and its conjugate would be two independent vectors at the same embedding in a one-dimensional eigenspace. Hence $D=E$ at **every** Picard-one period here. The prescribed order follows from $h^\perp=-L$.

A useful second test works in smaller domains. Suppose a field $A$ acts by Hodge maps on a fixed rational subspace $M$ containing the period, with $A$-dimension $s$, and the period lifts span the full $s$-space of one embedding on a connected analytic parameter space (or on its universal cover). A nonzero rational linear functional cannot vanish on that space: by Galois conjugation it would vanish on every embedding space. Thus $T=M$ very generally if the complement is algebraic. For a rational endomorphism to be Hodge on an open it must have every such line as an eigenline. Finitely many eigenspaces and analytic continuation force one scalar on the whole embedding space, then on each conjugate space, with conjugate scalars. These block scalars are exactly $A\otimes\overline{\mathbf Q}$, so rationality gives $A$. Countability gives $D=A$ very generally. This uses the normal closure of **the acting field**, not automorphisms of the cubic itself. In the argument about rational functionals or matrices one first extends the embedding spaces from $\overline{\mathbf Q}$ to $\mathbf C$; the points of the period domain need not be algebraic.

### 1.3. Retaining the order under perpendicular cuts

Here are two ways to implement the finite-place requirement. They will also handle the later embeddings. Let $U\subset V$ be a nonzero $E$-subspace. The integral lattice on it is $L\cap U$ and completion commutes with this intersection (clear denominators in equations and use flatness). Its $E$-multiplier contains $R$; it lies in $\mathcal O_E$ since multiplication preserving a full lattice is integral by its characteristic polynomial, and the representation on $U$ is faithful. In these two examples the index $[\mathcal O_E:R]$ is prime, respectively 2 and 3. It suffices to exclude a single multiplier $\beta\in\mathcal O_E\setminus R$ at the conductor prime. Use the local witness $x\in L_p$ with $\beta x\notin L_p$ from the draft: at 2 the element $1$ of the defective $\mathbf Z_2[2i]$ line in $\mathbf Q_2(i)$, at 3 a lift of the gluing line on the quadratic component, whose non-prime-field residue multiples do not preserve the line. One may use a local $\beta$ equivalently, by approximation. Both conditions on $x$ are open.

* For $U=w^\perp$, in a spare hyperbolic plane disjoint from the witness take $w_0=e+c f$ with $\Phi(e,f)=1$. Then $w_0^2=2c$, $\Phi(f,w_0)=1$. If $w$ is close enough, $x'=x-\Phi(x,w)f/\Phi(f,w)$ is still a witness and belongs to $w^\perp$. Do this componentwise above the conductor; zero components cause no problem. Closeness, not an unproved direct-summand assertion for the new perpendicular, handles all denominators and gluing.
* More generally arrange that a local isometric copy of the desired subspace contains a witness. Perturb the witness slightly in $L_p$ if necessary to have nonzero norm in each component. Local representation of these norms and Witt extension suffice. The condition persists for all sufficiently close embeddings: move the witness with the embedded space. Determinants of extending isometries can be corrected by reflecting in a nonisotropic vector of the complement when it is nonzero.

I use weak approximation for $\mathrm{SO}(V,\Phi)$ here and below in the following elementary form. The Cayley transformation gives a rational chart from the affine space of skew-adjoint operators to the open $\det(1+g)\ne0$. This open is locally dense at the completions in question: the smooth geometrically connected special orthogonal group has no proper algebraic subset containing a local open, by local analytic coordinates. First perturb the target elements into the chart and then approximate their skew coordinates by number-field elements. This also permits restrictions to prescribed open real components. An orthogonal transformation between oriented planes can be chosen of determinant one by adjusting on the complement. We use rational, **not integral**, isometries to position subdomains; the local witness is imposed anew, not assumed invariant under rational transport.

### 1.4. The rank-18 balls and cycles

Choose $w$ totally positive in norm, with active vector close to a positive vector perpendicular to the target period plane. Put $U=w^\perp$, $d=\det_E(\Phi|_U)$. It is totally positive and $-d\sim-\det_E\Phi/\Phi(w,w)$ modulo squares. At the modified finite place make $-d$ nonsquare by choosing $c$ as above; impose the order tests simultaneously, then approximate $w$ globally. At an unmodified finite place where $-d$ is square the reference $H^3\perp\langle-\det\Phi\rangle$ and cancellation show $U$ is hyperbolic. At every field place of the quadratic extension $K=E(\sqrt{-d})$, base Hilbert symbols become trivial (local invariant multiplied by two), and $\det U$ becomes $-1$ modulo squares. Comparison with $H^3$ gives local hyperbolicity, including at the complex places. Hasse–Minkowski gives hyperbolicity over $K$. This argument needs the nonsplitting condition at **every** exceptional finite place, not a condition at the rational prime without specifying the factor.

A nonzero $K$-isotropic vector $x+\sqrt{-d}\,y$ has $\Phi(x,y)=0$, $x^2=dy^2$, and both norms nonzero by definiteness at a compact real embedding. The resulting binary plane is hyperbolic over $K$; repeat by cancellation. On each pair put $Jy=x$, $Jx=-dy$. Thus $J$ is skew-adjoint, $J^2=-d$. In the active eigenspace of dimension three over $\mathbf C$ the Hermitian signature is $(2,1)$, so negative lines give a **complex two-ball**, not the full type-IV domain of $U$. Conjugate the eigenspace if needed for the orientation. An invariant negative plane exists by this signature. Project the target plane to $U_\tau$, which changes it arbitrarily little, then use real transitivity and the same rational approximation in $\mathrm{SO}(U)$ to conjugate $J$ and place an invariant plane near it. Openness off the locally finite root walls gives ample ball pieces near any specified ample period. The criterion of §1.2 applied to $K$ gives $T=U$, $\rho=4$, $D=K$ very generally; the order is exactly $R$ **wherever** $T=U$. Picard jumps inside the ball are not excluded. A field of CM type acting on $T$ of $K$-dimension three does not make every point a CM point in the Mumford–Tate sense.

Take $c\in E^\times$ with $c^2d\notin\mathbf Q$, possible since squares span $E$. The Hodge isometry $g=(1+cJ)(1-cJ)^{-1}$ generates $K$: recover $cJ$, square, and use that any nonrational element of a cubic generates it. Extend it by identity on $\mathbf Q h\oplus Ew$. This is the **persistent** divisor complement; at a Picard jump one should not also insist on identity on all newly algebraic classes if the specified operator on the whole fixed $U$ is intended. [Buskin, Thm. 1.1](https://arxiv.org/pdf/1510.02852#page=2) concerns a rational Hodge isometry of the full $H^2$ of projective K3s. Its hypotheses are now met. Rational sums and compositions give all $K$ on $U$. To correct any action on a nondegenerate divisor block use $D_j\times D_k$ with the inverse Gram matrix: its elementary action is $v\mapsto(v,D_j)D_k$. This realizes the prescribed $E$ on **all** primitive cohomology, with the desired separate action on $h$. Projectors in degrees zero and four are products with points.

In fact every ample point on these balls satisfies the rational Hodge conjecture for its square. The actual $T$ is stable under $K$ since adjoints preserve the rational $(1,1)$ part, and $K$ acts faithfully there. The involution on $D$ is nontrivial. The norm-one elements span $D$ over $\mathbf Q$: the span is a finite-dimensional subalgebra, hence a field, containing each skew element by the inverse Cayley transform, and then the fixed field by taking ratios with a nonzero skew element. Their Hodge isometries extend by identity on $\operatorname{NS}_{\mathbf Q}$. Use Buskin and the divisor products. This is exactly the only nontrivial Künneth block in codimension two; the other degrees on a K3 product follow from Lefschetz $(1,1)$, hard Lefschetz and points.

For algebraic parameter spaces, the balls come from unitary groups for the just constructed $K/E$-Hermitian spaces, compact at the other real places. Rational isometric inclusions give maps to the orthogonal arithmetic quotient after taking a sufficiently small level preserving the actual lattice and glue. Equivalently use the usual algebraic maps of arithmetic quotients, or compactness (anisotropy follows from a definite place), Baily–Borel and GAGA on the compact source. Remove the polarization walls. The smooth ample part of the polarized period map at deep level is an open immersion; see [Madapusi Pera, Prop. 4.2, proof of Prop. 4.3 and Cor. 4.15](https://arxiv.org/pdf/1301.6326#page=16) for the determinant cover and level conventions, and [Di Lorenzo–Fringuelli–Vistoli, §§1.8–1.12](https://arxiv.org/pdf/2305.07574#page=4). One can impose preservation of each fixed block and its field on the source level. No universal family on an unrigidified coarse space is being assumed.

## 2. A real bidisk for the field of discriminant 316

Here is an auxiliary K3 construction. The idea is to use the **two** ramified finite primes of norm two and a simultaneous normalizer involution. The quotient by exchange alone would give a different numerical calculation. Compare the quaternionic set-up of [IX.41](../proofs/ix-hurwitz-nonnormal.md) and the moving-product method of [IX.46](../proofs/ix-moving-products.md). I give the inertia, linear lift and canonical-degree argument because a rational curve in a *coarse* period space would not suffice.

### 2.1. The orbifold and its free action on the cone set

Use $E=E_1$. Set

$$
c=t^2-3t+1,\qquad b=c/P_1'(t),\qquad
\pi=(t-1)(t^2+t-1)=2t^2+t-1,\qquad \pi_0=t(2t-1).
$$

Here $b$ is totally positive and generates the codifferent, $\pi$ and $\pi_0$ are totally positive of norm two. In increasing order of the active root choose $a$ from

$$
1-2t,\qquad -c,\qquad t^2+t-1.
$$

These are norm-one units, positive at the chosen place and negative at the other two. These calculations follow by reducing multiplication in $1,t,t^2$ ($N(c)=-1$) and locating the roots in $(-3/2,-1),(1/2,3/5),(8/3,3)$; the zeros of $c$ lie outside those intervals. The dyadic algebra is $\mathbf Q_2\times F$, $F=\mathbf Q_2(i)$ as in the draft. At the simple $\mathbf Q_2$ root $t\equiv6\pmod {32}$, one has $\pi\equiv5\pmod 8$, $\pi_0/2\equiv1\pmod 8$, $a\equiv1\pmod 4$. Thus $\pi$ generates the prime of $F$, and $\pi_0$ the other prime.

Take

$$
B=(-\pi,\pi_0 a)_E,\qquad j^2=-\pi.
$$

It splits at the active place, is division at both compact real places, and splits at all odd finite places (unit symbols). At $\mathbf Q_2$ the symbol is $-1$ by the dyadic Hilbert formula: $-\pi\equiv3\pmod8$ and the unit part of the second entry is $1\pmod4$. Reciprocity forces ramification also at $F$. Enlarge the order generated by the two standard integral quaternion generators to a maximal order $\mathcal R$. Conjugation by $j$ preserves it: $j$ is a unit away from $(\pi)$, and the division maximal order is unique there. For the local division order and norm facts and the global classification and embedding tests see [Voight, *Quaternion algebras*, §§13.3–13.4](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_13) and [§§14.6–14.7](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_14).

Let $\Gamma=\mathcal R^1/\{\pm1\}$ in $\mathrm{PSL}_2(\mathbf R)$ and $X=\Gamma\backslash\mathfrak H$. This is compact since $B$ is division. The action of $j$ on $X$ is an involution $W\ne1$: a transformation inducing the identity is a deck transformation, whereas the odd valuation of $\operatorname{nrd}(j)=\pi$ rules out a projective norm-one representative. Equality projectively at the split place for two $E$-rational quaternion elements already makes their quotient central over $E$.

For this norm-one group the area in units $2\pi$ is

$$
A=\frac{4\cdot316^{3/2}}{(2\pi)^6}\,\zeta_E(2),
$$

since each finite ramification factor is $2-1$. See [Voight, corrected *Shimura curves of genus at most two*, §1, (1)–(2)](https://jvoight.github.io/articles/shimbound-mcom-fixed-errata.pdf#page=3); the [companion tables](https://jvoight.github.io/shim-tables/shimbound-tables.txt) are not needed. We have $1/2<A<5/6$. Indeed for a lower bound use the dyadic Euler factor $16/9$ alone. For the upper bound multiply it by

$$
\frac{\zeta(2)^3\big((1-2^{-2})(1-3^{-2})(1-5^{-2})\big)^3}
{(1-3^{-6})(1-5^{-6})},
$$

since 3 and 5 are inert by reduction of $P_1$. The bounds after multiplication by the area prefactor are respectively greater than $.64$ and less than $.77$.

For an elliptic order $m$ the norm-one trace gives the maximal real cyclotomic subfield for order $2m$ (choose the sign of the lift). Its degree divides three; a nontrivial degree-three such subfield is impossible since $E$ is nonnormal. Thus $m=2$ or $3$. Order two is impossible since $E(i)$ splits at the division place $F$. Also $W$ cannot fix an order-three cone: the oriented stabilizer in the index-two extension is cyclic and would have an element in $\Gamma j$ of projective order six. Its reduced trace squared divided by its norm is $3$ by the rotation angle. At $(\pi)$ the norm has odd valuation and $3$ is a unit, a contradiction. The number $e_3$ of order-three cones is therefore even. Gauss–Bonnet $A=2g-2+2e_3/3$ gives precisely

$$
X:\quad (0;3,3,3,3),\qquad A=2/3.
$$

On the coarse projective line $W$ has two regular fixed points and pairs the four cones. These conclusions do not require choosing a favorable maximal-order type.

### 2.2. An integral K3 lift

Give $M=\mathcal R$ the ordinary-sign pairing

$$
(x,y)_M=-\operatorname{Tr}_{E/\mathbf Q}\big(b\,\operatorname{trd}(x\bar y)\big).
$$

It is integral and even by the codifferent and $\operatorname{trd}(x\bar x)=2\operatorname{nrd}(x)$. Its signature is $(2,10)$. At a matrix order the reduced-trace duality is perfect. At either division prime write $\mathcal R_v=S+S\Pi$ with $S$ the integers of the unramified quadratic extension, $\Pi z=z^\sigma\Pi$, $\Pi^2=\varpi$ a uniformizer. The dual is $S+\varpi^{-1}S\Pi$. Each discriminant component is an additive $\mathbf F_4$, and each of its three nonzero elements has quadratic value $1\bmod 2\mathbf Z_2$. Indeed the norm of $z\Pi/\varpi$ is $-N(z)/\varpi$, $N(z)$ reduces to $1$ for $z$ a unit, and $u\mapsto\operatorname{Tr}_{E_v/\mathbf Q_2}(bu/\varpi)\bmod\mathbf Z_2$ is a nonzero functional on $\mathbf F_2$ by the codifferent. This checks the ramified dyadic trace as well as the degree-one case.

Take $N=H\perp D_4(-1)\perp D_4(-1)$, with $H$ the integral hyperbolic plane. Each $D_4(-1)$ has three nonzero discriminant values $-1$ (the vector and two spinor classes); the three outer nodes of its diagram give all permutations on these classes. Glue $M,N$ component by component by the graph of an anti-isometry. The result is the even unimodular K3 lattice, $M,N$ primitive. All below isometries of $M$ preserve the two discriminant components separately. Match their discriminant actions by the diagram permutations on $N$, identity on $H$. This is a **homomorphic** lift, not a collection of unrelated extensions, and does not increase orders. In particular $-1$ on $M$ extends by $+1$ on $N$.

Choose one primitive positive polarization $h_0\in N$ fixed by these diagram groups and not perpendicular to any root in $N$. Indeed the fixed subspace contains $H$ and the Weyl vector in each $D_4$ factor. A root perpendicular to the entire fixed subspace would have zero $H$-component and be a root in just one $D_4$, impossible against its Weyl vector. Local finiteness in the positive cone then permits a rational choice, scaled to a primitive integral one. Its degree need not be two.

At the active real place identify $B_\tau$ with $M_2(\mathbf R)$. A component of the period domain on $M$ has period matrix

$$
P(z,w)=\binom z1(1,-w),\qquad z,w\in\mathfrak H.
$$

Indeed it has determinant zero and $\det(P+\bar P)=-4\operatorname{Im}z\operatorname{Im}w$ (here the bar on the period means complex conjugation). Left and right multiplication $x\mapsto g x h^{-1}$ for $g,h\in\mathcal R^1$ act in the two variables. With quaternion conjugation denoted by the bar on $x$, the maps

$$
S(x)=-\bar x=x-\operatorname{trd}(x),\qquad C(x)=jxj^{-1}
$$

exchange the two variables and act by simultaneous $W$, respectively. All are integral isometries. The kernel of their group on the bidisk consists of $\pm1_M$: a linear transformation fixing every period line is scalar since the open Segre surface spans, and $-1_M$ occurs by left multiplication. The extensions to $\Lambda$ have the same kernel description with identity on $N$.

### 2.3. A sweeping pencil and its monodromy

On the **coarse** $X=\mathbf P^1$ choose a coordinate $x$ with $W(x)=-x$, cones $\{\pm u,\pm v\}$, and fixed points $0,\infty$. In $\operatorname{Sym}^2 X$ consider the lines of unordered pairs $\{x,\lambda/x\}$ for fixed general $\lambda\in\mathbf C^\times$. Their coordinate is $s=x+\lambda/x$; quotient further by simultaneous $W$ to the line

$$
r=s^2.
$$

As $\lambda$ varies, the resulting lines before quotient sweep a Zariski open of the ordered product on taking inverse images, since the product of the two coordinates determines $\lambda$. We use the $r$-line for the moving-product argument, **not** the degree-four ordered cover. Exclude the finitely many $\lambda$ producing collisions: the two numbers $(u+\lambda/u)^2,(v+\lambda/v)^2$ should be distinct and outside $\{0,4\lambda,\infty\}$, and no pair should have both entries cones. The last exclusion involves only finitely many cone products. The ordered cover has deck transformations $x\mapsto\lambda/x,-x$, with critical values $4\lambda,0,\infty$.

Follow local disk lifts in the two coordinates. This gives projective monodromy in the group just described. On the ordered sphere, near a point with only one cone contact, the monodromy is a nonidentity order-three transformation of **one** disk, the other unchanged. In particular the lifted period lines of each such pencil member span the active four-space. Otherwise they lie in a hyperplane section of the Segre quadric, either rulings (both variables are nonconstant) or a Möbius graph relating the two variables; continuation around the one-coordinate loop contradicts the latter. By §1.2 the generic rank is 12 and the generic field exactly $E$. In particular the curve is not contained in any $h_0$-wall: a root defining such a wall would have to be in $N_\mathbf Q\cap\Lambda=N$. The period lifts extend locally after finite ramification at the indicated five values since the underlying disk covers have only elliptic points there. Wall contacts are finite by compactness and local finiteness. Additional such contacts have trivial projective local monodromy.

We need integral linear lifts on the punctured $r$-line, with control at its missing points. In each of the following calculations we may change the two local disk lifts by $\Gamma$ independently, i.e. conjugate the inertia.

1. At $4\lambda$ the pair is diagonal. Use $S$, which fixes the period vector, moves just the scalar $E$-line on $M$ (rational moving rank three), and acts trivially on the discriminant: the reduced trace of a local dual element is integral.
2. At $0$ the pair is $\{x,-x\}$. Take the second disk lift to be $j$ applied to the first. The projective inertia is $CS$. On the scalar line, the $j$-line and their orthogonal complement its signs are $-,+,-$. Use $-CS$, which moves only $Ej$ on $M$ and fixes the period vector (the $j$-line cannot contain an isotropic period).
3. At $\infty$ the two entries are the distinct fixed points $0,\infty$ of $W$. Inertia acts separately by lifts of $W$ fixing the two respective disk lifts. Thus it has the form $x\mapsto (g j)x(h j)^{-1}$, $g,h\in\mathcal R^1$. The two quaternion elements have norm $\pi$ and trace zero: the stabilizing projective transformations square to deck transformations fixing *regular* lifts, hence are nontrivial involutions. Their squares are $-\pi$, so the linear lift is an involution, with both eigenspaces of $E$-dimension two (diagonalize the trace-zero factors over a splitting field). Choose the sign fixing the period vector. The moving rank on $M$ is six.
4. At the two remaining values just one coordinate has a cone contact on a local ordered branch, giving projective order three. Choose a linear lift of order three at the first, possible by sign. At the second allow order three or six.

In items 2 and 3 the moving rank added on $N$ is at most **one**, not two. At the $\mathbf Q_2$ factor both left and right multipliers are local units, inducing multiplication by elements of $\mathbf F_4^\times$ on the discriminant by the displayed division-order model. The exchange and the central sign act trivially there. The order dividing two forces trivial action on this factor. On the other component a diagram involution moves at most one dimension. The same estimates are unchanged by conjugating the lifts.

Choose identity inertia for additional punctures. The sole punctured-sphere relation is the ordered product of peripheral loops. Its chosen lifts multiply to $\pm1_M$ with identity on $N$, so the sign at the last cone can and does enforce the relation. We have an honest monodromy representation on $\Lambda$ fixing $h_0$, not only a projective orbit. All lifts commute with the rational $E$-action on $M$.

### 2.4. Which inertia survives contraction?

A finite period stabilizer fixing $h_0$ acts on the ADE model through its quotient by the Weyl group of the roots perpendicular to the period and $h_0$. See [Alexeev–Engel, *Compact moduli of K3 surfaces*, Theorem 2.11 and **Remark 2.12**](https://arxiv.org/pdf/2101.12186#page=6) for the local chart $[U/W_x:\Gamma_x/W_x]$, and [their revised lattice-polarization treatment, Def. 5.3 and Thm. 5.5](https://arxiv.org/html/2505.22557v4#S5). Here the polarization lattice is just the primitive rank-one $\mathbf Z h_0$. The regular polarized stack is not being identified at the walls with the unmodified period quotient stack.

For precision, a stabilizing involution $g$ fixing the period vector and moving **fewer than eight** dimensions of $H^2$ has trivial image after contraction. Let $R$ be the negative definite real root span and $W_R$ its Weyl group. Replace $g$ by the representative $g'=v g$, $v\in W_R$, preserving a chosen chamber at $h_0$. It is still of order dividing two by uniqueness, and still symplectic. Its moving rank cannot increase: on $R$ move each $g$-fixed vector into the closed chamber. Its representative is fixed by $g'$ since $g'$ preserves the chamber and the original orbit. The original fixed space is thus contained in finitely many Weyl translates of the new fixed space, proving the dimension inequality; on $R^\perp$ nothing changed. By Torelli the chamber representative comes from an automorphism of the smooth resolution. A nonidentity symplectic K3 involution has moving rank eight: its fixed points are isolated with derivative $-1$, holomorphic Lefschetz gives eight points and topological Lefschetz gives trace six on $H^2$. See also [van Geemen–Sarti, §§1.2–1.8](https://arxiv.org/pdf/math/0602015#page=3). Thus $g'=1$. This applies to all three lifts in items 1–3. It is essential here to count the moving part of the **whole integral lift**, including $N$.

Consequently the only possible nontrivial residual inertia on the contracted K3s is at the two cone values, of orders at most $3,6$. Extra root crossings introduce no further residual inertia.

### 2.5. A projective model and the canonical-degree computation

Here is a way to do the vertical calculation directly on a finite quotient. It also explains why ramification for making a level is **not** to be charged again at the three involutions.

Take a deep normal congruence level in the linear monodromy, torsion-free (e.g. intersect with a principal level at an odd prime $\ge3$). Complete the resulting connected finite Galois cover to $\nu:C_0\to\mathbf P^1_r$ with group $G$. The local ramification index $e$ is precisely the linear local order, since the peripheral images are finite. The equivariant period map extends in local disk coordinates over $C_0$. More explicitly, a lift of a period into a small neighborhood of a point of the period domain extends over the ramified disk, with the indicated inertia acting by its period stabilizer. The natural map of this chart to the contracted chart of §2.4 gives an ADE family there; off the walls this is the ordinary marked polarized family up to the level. These charts glue equivariantly: on overlaps they are related by the marking changes in the linear representation, and the maps to the contracted charts quotient out precisely the Weyl ambiguity. Equivalently pull the family back via the map from the period quotient **stack** to the contracted stack. This produces a $G$-equivariant analytic polarized ADE family $\mathcal S\to C_0$, smooth away from finitely many fibres, with the prescribed local action on each special fibre. The period lifts also give local simultaneous resolutions before contraction by the marked quasipolarized charts.

For algebraicity here one can use only compact-curve GAGA. The polarization class has local relatively ample representatives; on overlaps their differences are from the base (trivial on every fibre, by base change and evaluation, since the fibres are connected K3s with $H^1(\mathcal O)=0$). The obstruction to gluing lies in $H^2(C_0,\mathcal O^*)=0$ by the analytic exponential sequence. A sufficiently high power gives a relative projective embedding into the projectivization of a vector bundle on $C_0$, by compactness and base change. The bundle and embedded family are algebraic by GAGA and Chow; the finite action is algebraic by its graphs. Alternatively tensor the translates of the ample bundle when a linearization is needed. No assertion of a universal line bundle on a coarse variety, or of the existence of a smooth family at a Weyl quotient point, is needed.

Write $\mathscr L$ for the Hodge line on $C_0$. Its fibres are generated by the holomorphic two-forms; $\omega_{\mathcal S/C_0}=p^*\mathscr L$ by evaluation. Indeed these ADE fibres are Gorenstein with trivial dualizing sheaf and constant cohomology dimensions, and the family is flat. Equivalently on the local simultaneous resolutions use crepancy and extension in codimension two. Thus $\mathscr L$ is the tautological period line, including over the wall points. Put $n=\deg\nu$ and $\delta=\deg\mathscr L/n$.

Compute $\delta$ by a common further finite cover that orders the two coordinates, kills the elliptic inertia of the maps to $X$, and removes any central sign. On the split quadric the period line is the tensor of the two tautological disk lines; the square of each is the disk canonical bundle by $T\mathbf P^1=\operatorname{Hom}(\ell,\mathbf C^2/\ell)$ and determinant one. Equivalently use this equality on the squares to ignore signs. At the cones one uses the **orbifold** canonical degree $-2+4(1-1/3)=A$, since the disk lift is a local uniformizer. The ordered $x$-sphere has degree four over the $r$-line, and each of $x,\lambda/x$ has degree one on coarse $X$. Pullback degrees on the common cover therefore give

$$
\delta=\tfrac14(A/2+A/2)=1/6.
$$

The tautological identification extends over the filled disks by the actual period lifts; there is no extra twist at a collision of the two points.

Form the fivefold $Z=\mathcal S\times_{C_0}\mathcal S$ with diagonal $G$-action, and $Y=Z/G$. The first is normal: flat with Gorenstein fibres, regular in codimension one since singular points occur only in the special fibres and away from their generic points. The quotient is projective and normal (use the invariant section ring of a tensor of all translates of an ample bundle). Over the open $r$-line with contacts removed this is a relative self-product of a smooth projective family, by finite étale descent. Write $p:Z\to C_0$, $q:Z\to Y$. On $Z$ the canonical divisor is $p^*(K_{C_0}+2\mathscr L)$ in additive notation. At a point of $C_0$ of inertia $e$, let $k$ be the order of the kernel on the contracted central fibre, so $m=e/k$ is the residual order. The inertia **at the generic point of the vertical divisor** of $Z$ has order $k$: an automorphism fixing a general point of the self-product identically is the identity on the surface. All ramification divisors arise this way. In codimension one the two Hurwitz formulas give

$$
q^*K_Y\ \sim\ p^*\left(\nu^*K_{\mathbf P^1}+2\mathscr L+
\sum_{c\in C_0}(e_c-k_c)c\right).
$$

One may read this solely on the smooth open in codimension one and on general complete-intersection curves there. The degree on $C_0$ divided by $n$ is at most

$$
-2+2\delta+\sum_r(1-1/m_r)
\ \le\ -2+1/3+2/3+5/6=-1/6.
$$

In particular a general complete-intersection curve of four very ample divisors on $Y$, avoiding the codimension-two bad locus, has negative canonical degree, as is seen by taking its inverse image. On a projective resolution $\widetilde Y$ isomorphic over the smooth locus, $K_{\widetilde Y}$ has negative intersection with the fourth power of a nef pullback and cannot be pseudoeffective. By [Boucksom–Demailly–Păun–Peternell, Cor. 0.3](https://arxiv.org/pdf/math/0405285#page=2), $\widetilde Y$ is uniruled. The calculation requires neither canonical singularities of the quotient nor a comparison of unspecified compactification discrepancies.

### 2.6. The rational quotient and the Hodge classes

For this particular self-product one can prove the moving-product implication of [IX.46, §1](../proofs/ix-moving-products.md) as follows. Suppose the MRC quotient $f:\widetilde Y\dashrightarrow B_0$ has positive dimension $d_0$ and take a smooth projective model of its base. By [Graber–Harris–Starr, Cor. 1.4](https://arxiv.org/pdf/math/0109220#page=3) it is not uniruled, hence $K_{B_0}$ is pseudoeffective by BDPP. The general MRC fibres have positive dimension and cannot be vertical over $\mathbf P^1$: otherwise rational curves would cover a very general fibre $F_0=S_0\times S_0$, impossible since its canonical class is trivial. In particular the differential of $f$ on a very general $F_0$ has generic rank $d_0$. Indeed the kernel of $df$ at a general point has a nonvertical tangent vector.

On the regular locus of the rational map pull back $K_{B_0}$; it extends as a line bundle $L'$ across codimension two on $\widetilde Y$, and the differential gives $L'\to\Omega^{d_0}_{\widetilde Y}$ there and by extension everywhere. Its class is pseudoeffective: pull back on a resolution of the graph and push down. Restrict to a very general $F_0$, so the class remains pseudoeffective (approximate with effective real divisors), and the map composed with projection to $\Omega^{d_0}_{F_0}$ is nonzero. Since $H^1(S_0,\mathcal O)=0$, the line bundle on $F_0$ is $L_1\boxtimes L_2$, with both factors of nonnegative degree against a polarization by restriction to very general slices. In the Künneth splitting of differential forms any nonzero component must involve only degrees zero and two on the factors: $\Omega^1_{S_0}\simeq T_{S_0}$ is slope-stable of degree zero by [Huybrechts, Ch. 9, Prop. 4.5](https://ncatlab.org/nlab/files/HuybrechtsLecturesOnK3.pdf#page=180). The other two bundles are trivial, so both $L_i$ are trivial as well. Thus $d_0=2$ or 4 and we have a nonzero holomorphic $d_0$-form on $F_0$ lifting to $\Omega^{d_0}_{\widetilde Y}|_{F_0}$.

The boundary of the exterior conormal sequence for this fibre is contraction by the Kodaira–Spencer class (take local splittings; their differences are the Kodaira–Spencer cocycle), so it must kill that form. But the K3 varies nontrivially on the pencil, hence has nonzero Kodaira–Spencer class generically by the nonconstant lifted period. In degree two the two generators are the two K3 forms and their contractions are nonzero in distinct Künneth summands, since a holomorphic symplectic form identifies tangent and cotangent. In degree four contraction of their product is likewise nonzero. Contradiction. Thus $\widetilde Y$ is rationally connected.

On the open self-product the class of any $\alpha\in E$ acting on $M_\mathbf Q$ and by zero on $N_\mathbf Q$ is a monodromy-invariant rational Hodge class in degree four, via the cup identification. [Deligne, *Théorie de Hodge II*, Thm. 4.1.1(ii), p. 40](https://www.numdam.org/item/PMIHES_1971__40__5_0.pdf#page=37) ([also the smooth projective formulation, Thm. 0.19](https://www.math.stonybrook.edu/~cschnell/pdf/papers/trieste.pdf#page=25)) applies to the smooth projective morphism on this open smooth curve and its smooth projective total compactification. Its invariants are restrictions from $H^4(\widetilde Y,\mathbf Q)$; a Hodge lift exists by semisimplicity of polarizable pure Hodge structures. The rational Hodge conjecture in degree four on a smooth projective rationally connected variety follows by decomposition of the diagonal, cf. [Arapura, Lemma 2](https://arxiv.org/pdf/math/0502257): $CH_0$ is supported on a point, so use the transpose with the nonconstant term supported on the **output** divisor. Lifting its cycles to resolutions of the divisor components with rational coefficients (take generically finite multisections over smaller supports as needed), the action factors through degree two on those resolutions, where Lefschetz $(1,1)$ applies. The point term contributes nothing in degree four here. Restrict the resulting algebraic class back to a smooth fibre. This gives actual algebraic multiplication on the full $M$ along the punctured pencils.

### 2.7. From the sweep to every period of the auxiliary type

There are two useful continuations, neither a specialization out of the bidisk.

1. The swept open is **open in the two-parameter space**, not just a countable dense union of curves. For each general $\lambda$ the omitted set on its curve is finite. More explicitly, in ordered coordinates remove $0,\infty$, cones, the exceptional products $\lambda$, the inverse images of the five specified branch values, and the $h_0$-walls; on the remaining open all the fibre conclusions apply. For any prescribed period in this bidisk, move it into that open by a rational $E$-isometry of the four-space, using the real approximation of §1.3. For a prescribed projective K3 realizing the original rational period subspace, extend the rational isometry between the subspaces to the full K3 spaces by Witt extension, since both ambient rational forms are the K3 form. This is a Hodge isometry: it matches the period line and the complements are of type $(1,1)$. Use Buskin both ways and composition. Since the transport on the subspace is $E$-linear, the resulting multiplication is exactly the prescribed one. The initial auxiliary period can even be on an $h_0$-wall; one only uses the ample auxiliary surface at the *moved* period. Conjugate components can also be treated by complex conjugation of the family and cycles.
2. Relative cycles exist over each fixed algebraic level family after shrinking, with fibrewise classes everywhere on the smooth base by closure. For example start with two compact torsion-free quaternionic curve levels in $\Gamma$, small enough that the product action on $\Lambda$ is at the required level, and remove $h_0$-walls. One can first use congruence subgroups of $\mathcal R^1$ not containing $-1$. The period map before removal is algebraic to the arithmetic quotient by compactness and GAGA; over the ample open use the polarized level moduli of §1.4. Rationally repositioned embeddings work the same way, since commensurable lattices impose only a finite-index restriction and we can extend the subspace action by identity on its rational perpendicular. On any connected smooth such base the prescribed class is flat. Tuples of relative Hilbert schemes for two effective cycles and integer denominators have countably many components, proper over the base. On a connected component the cohomological equality to a given flat class, if true at one point, persists by flatness of the universal cycles. Their images cover an analytic open, hence one component dominates by Baire. Take a generically finite multisection, trace the cycle and divide by its degree over a dense open. Close it in the smooth total product. Its class restricts to the flat section everywhere by continuity, with refined fibre pullbacks giving algebraic cycles. This argument does **not** say that one component works for the infinitely many different repositionings in the fivefold.

### 2.8. Embedding in the actual determinant family and preserving $R_1$

For embedding use the **flipped** $E$-form

$$
M_E=(B,\ b\operatorname{trd}(x\bar y)),
$$

with signatures $(2,2),(4,0),(4,0)$. It embeds isometrically in $(V_1,\Phi_1)$: the virtual difference has dimension three and real signatures positive definite of dimension three, hence is represented by a ternary form by [Bayer-Fluckiger–van Geemen–Schütt, Lemma 10.3](https://arxiv.org/pdf/2401.04072#page=18) and Witt cancellation. Equivalently at finite places the anisotropic dimension is at most four, hence at most three for an odd difference, and one uses the local-global isotropy theorem repeatedly. This is a rational embedding, not a primitive embedding of the auxiliary order lattice into $L_1$.

At the conductor the four-space represents every nonzero local number by surjectivity of the reduced norm over nonarchimedean local fields ([Voight, Lemma 13.4.9](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_13)). Impose the witness condition of §1.3 on a local copy and place the active real plane near any prescribed negative plane by the same simultaneous approximation in $\mathrm{SO}(V_1)(E_1)$. This yields a dense union of ample bidisk pieces in the fivefold. Every such piece has $T=M_E$ as a rational trace space very generally, and the integral lattice there is $L_1\cap M_E$ up to the fixed sign. Its multiplier is exactly $R_1$. The generic field is $E_1$, since the active period quadric spans the full four-space. By §2.7 the entire $E_1$-action on this subspace is algebraic. The perpendicular and $h$ are algebraic, so divisor products give the prescribed action on the full primitive part.

One can cut further by a positive $E_1$-line inside $M_E$. At the conductor choose a nonisotropic normal in the perpendicular of the witness (taken with nonzero norm) and approximate it, retaining a witness in the hyperplane by orthogonal projection and openness. At the active real place take the normal nearly perpendicular to the desired plane; at the compact places it is automatically positive. The resulting ternary signatures $(1,2),(3,0),(3,0)$ give curves, very generally $\dim_{\mathbf Q}T=9$, $\rho=13$, with field $E_1$ by the same span test on the period conic. The action restricts algebraically by splitting off the extra divisors. These curves can be placed densely as well.

Even at additional Picard jumps on the bidisks the full square satisfies rational HC. Indeed $E_1$ still acts on $T$ by stability under adjoints, and $2\le\dim_{E_1}T\le4$. If adjunction on $D$ is nontrivial use the norm-one argument of §1.4. Otherwise $D$ is totally real: all its elements act self-adjointly for the positive Hodge metric because they commute with the Weil operator. If $D\supsetneq E_1$, then $\dim_D T\le2$. Dimension one is impossible as before. In dimension two the cup form is the trace of a nondegenerate symmetric $D$-form by trace duality and self-adjointness. A nonzero skew-adjoint $D$-linear infinitesimal orthogonal operator on this binary space preserves the two isotropic lines over $\mathbf C$ at the active embedding (in a hyperbolic basis it is diagonal). It therefore preserves the period and its conjugate and, by skew-adjointness, their perpendicular. This is a nonzero skew Hodge endomorphism, a contradiction. Thus in the trivial-involution case $D=E_1$ and the constructed cycles suffice. We make no automatic order assertion at arbitrary jumps.

## 3. Moving mixed pairs not explained by a rational Hodge isometry

This part is within each example separately. For 316 use $M_E$ of §2.8. For 1016 use the quaternion algebra $B/E_2$ ramified at the two compact real places and **nowhere finite**, and take $M_E=(B,\operatorname{trd}(x\bar y))$. This is a different quaternion algebra over a different field; no area or MRC conclusion of §2 is being transferred. The signatures again permit the codimension-three embedding, and the order witness is representable locally (the 1016 algebra is split there). With ordinary cup signs, both rational trace spaces have the same *quadratic-space type*

$$
M_{\mathbf Q}\simeq H^2\perp\langle-1\rangle^{8}.
\tag{1}
$$

For 316 this follows by cancelling $N_{\mathbf Q}\simeq H\perp\langle-1\rangle^8$ from $\Lambda_{\mathbf Q}$; $D_4$ and $E_8$ have the ordinary rational sum-of-squares models. For 1016 the trace is hyperbolic at all finite rational places: a trace of a split space has a half-dimensional totally isotropic subspace. The right side has this property too by local determinant and Hasse comparison of $\langle-1\rangle^8$ with $H^4$. At infinity the signature is $(2,10)$; apply Hasse–Minkowski. Equation (1) is **not** a common Hodge structure with two commuting cubic actions.

Choose $q\in B^\times$ with $\operatorname{nrd}(q)=2$, possible by [Hasse–Schilling, Voight, Thm. 14.7.4](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_14), since 2 is positive at the ramified real places. Left multiplication $Q$ is an $E$-linear similarity of ratio two. Form the pairs of periods $(P,QP)$.

* For 316 take the full bidisk. The very general field is $E_1$ and its algebraicity was proved in §2.
* For 1016 embed $K=E_2(\sqrt{-3})$ on the **right** of $B$, possible by the quadratic embedding criterion since it is complex at the ramified places ([Voight, §14.6](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_14)). Its generator is skew-adjoint with square $-3$ and commutes with $Q$. The negative lines in one active eigenspace have Hermitian signature $(1,1)$ and give a disk. It spans the two-dimensional embedding space; very generally the rank is 12 and field exactly $K$ by §1.2, with the whole field algebraic by §1.4. This is a curve with CM **field**, not a claim of a real Hodge field for 1016.

Use independent embeddings of the two copies of $M_E$ in the fixed $V_i$, with the local conditions of §1.3 and independent prescribed real positions, retaining ample pieces on both sides. This places these graphs densely in $\mathcal D_i\times\mathcal D_i$ in the sense of a union over rational placements. Within a graph both K3s vary, very generally both have $\rho=10$ and the indicated exact multiplier order. The graphs are also algebraic after levels and restriction to the ample loci: in the first case take the product levels of §2.7 and intersect with those required after conjugation by $Q$ and both embeddings. In the second, the left norm-one group acts transitively on the disk at the active place (the right eigenspace is the standard two-dimensional left matrix representation), with compact other factors; take the corresponding compact arithmetic curve and sufficiently deep common level. The same argument as in §1.4 applies. The rational similarity acts on the graph as a flat map on the designated blocks.

There is **no rational Hodge isometry** on the very general pair of transcendental spaces. In their displayed identifications every Hodge morphism is $Qf$ with $f$ in the source Hodge field. An isometry would give $f^*f=1/2$. For 316 this is impossible in a cubic with trivial involution. For 1016 at the simple dyadic $\mathbf Q_2$ factor the extension by $\sqrt{-3}$ is the unramified quadratic (use $X^2+X+1$), hence norm valuations are even. This is a genuine obstruction to using Buskin on the pair directly.

### An algebraic source of the factor two

Use (1) in a separate integral K3 lattice $H^3\perp E_8(-1)^2$. The primitive sublattice consisting of two hyperbolic planes and the diagonal $E_8(-2)$ has precisely the rational form (1): $2I_2\simeq I_2$ over $\mathbf Q$. Its complement is the remaining $H$ and the anti-diagonal $E_8(-2)$. Mark an auxiliary K3 $A$ with the given rank-12 source period in this sublattice. When $T$ has rank 12 the complement is exactly its Néron–Severi lattice. In the remaining hyperbolic plane $2e+f$ is positive and its perpendicular in the complement has no roots ($\langle-4\rangle\perp E_8(-2)$). Choose it ample. Exchange of the two $E_8$ factors fixes the period and polarization, so Torelli realizes it by a symplectic involution. The resolution $A'$ of the quotient is a projective K3, with a degree-two rational quotient map; see [van Geemen–Sarti, §§1.2–1.8](https://arxiv.org/pdf/math/0602015#page=3).

The graph pushforward $\gamma:T_A\to T_{A'}$ is an algebraic Hodge similarity of ratio two. On the blowup resolving the rational map the extra classes are divisors, and pullback after pushforward on $T_A$ is $1+\iota^*=2$. Thus $\gamma$ is injective, and onto because the transcendental Hodge structure of a projective K3 is simple (a proper polarized summand missing the period consists of rational $(1,1)$ classes). Its inverse there is half the transpose. Identify the first given surface with $A$ on rational $T$ by an isometry, and identify $T_{A'}$ with the target by $Q\gamma^{-1}$ in these identifications. Both are rational Hodge isometries and extend over the full spaces by Witt extension. Apply Buskin to these two isometries and compose with the quotient graph. This proves algebraicity of **the specified** $Q$, not merely of some nonzero map. Composing with the already algebraic field supplies the entire mixed Hodge block at the very general points; divisor products and the outer Künneth terms finish the rational Hodge conjecture for the product. The same Hilbert argument as in §2.7 works for the flat maps on each fixed level graph, since a countable union of additional proper Hodge conditions does not affect the Baire argument.

## 4. A common rank-18 space across the two different determinant examples

This is a separate mixed construction. It uses the particular determinants in the draft and allows **independent positioning in the two different fivefolds**. The simple obstruction at rank 21 is worth noting first: a nonzero mixed Hodge map on two Picard-one transcendental structures would identify their endomorphism fields by simplicity, impossible for these two discriminants. At rank 18 there is room for the compositum of the two cubic fields in a CM field of degree 18. One has to match the local quadratic spaces as well; merely choosing such a CM field is not enough.

### 4.1. Determinant representatives and positive scalars

Use the following representatives of $\det_{E_i}\Phi_i$ and auxiliary elements (the derivatives are evaluated at the chosen generator):

$$
\begin{array}{c|cc}
 &\delta_i&\chi_i\\ \hline
1&(t^2-2t-2)/P_1'(t)&(t^2-3t+1)/P_1'(t)\\
2&(2y^2-3y-4)/P_2'(y)&(3y^2-11y+6)/P_2'(y).
\end{array}
$$

To check the determinant representatives against the draft's self-adjoint three-dimensional reference blocks, take the first coordinate vector as cyclic vector. The cyclic basis determinants have absolute values $1,4$, respectively; the moments of orders $0,1,2$ are $(1,0,1)$ and $(2,1,8)$. These are precisely the traces of $\delta_i$ times $1,X,X^2$, since $\operatorname{Tr}(f(X)/P'_i(X))$ is the $X^2$ coefficient of the remainder modulo $P_i$ by interpolation. The remaining moments satisfy the cubic recurrence. Thus these are the coefficient of the reference trace line, not just classes with the right absolute norm. Explicitly the respective trace Gram matrices of $\delta_i$ are

$$
\begin{pmatrix}1&0&1\\0&1&0\\1&0&3\end{pmatrix},\qquad
\begin{pmatrix}2&1&8\\1&8&13\\8&13&62\end{pmatrix},
$$

of determinant $2,288$. For $\chi_i$ the matrices are

$$
\begin{pmatrix}1&-1&2\\-1&2&-1\\2&-1&6\end{pmatrix},\qquad
\begin{pmatrix}3&-5&11\\-5&11&-15\\11&-15&45\end{pmatrix},
$$

with leading minors $(1,1,1)$ and $(3,8,4)$. All four forms are positive definite, hence all the coefficients are totally positive. The last two rational forms are both $I_3$: at odd primes they are unimodular with square determinant and trivial Hasse sign, at infinity positive, and at two use reciprocity. In particular

$$
a_i=\delta_i/\chi_i\gg0,\qquad N a_1=2,\qquad N a_2=72.
$$

Let $F=E_1 E_2$ inside $\mathbf R$. Its degree is nine: a cubic becoming reducible over the other cubic would have a root there and the fields would be isomorphic. Thus the tensor product is the field $F$, and the nine real embeddings are the pairs. For a positive rational $q$ put

$$
a=q a_1a_2,\qquad D_i=N_{F/E_i}(a)\sim q a_i N a_j\quad(j\ne i),\qquad K=F(\sqrt{-a}).
$$

For $b\in F^\times$ consider the seven-dimensional $E_i$-forms

$$
\Psi_i(b)=\operatorname{Tr}_{F/E_i}\langle b,ab\rangle\ \perp\ \langle\delta_i/D_i\rangle .
\tag{2}
$$

Their determinants are $\delta_i$ modulo squares: the trace discriminant occurs twice. The final line has rational transfer isometric to $2q I_3$ on **both** sides, by $\delta_i/D_i\sim\chi_i/(q N a_j)$ and the calculation above. By transitivity of trace the rational transfers of the first summands are identical. We will choose $q,b$ with $\Psi_i(b)\simeq\Phi_i$ simultaneously and just one negative real value of $b$, at the pair of active places.

### 4.2. Hasse signs and transfer

Use the convention $h(\langle d_1,\ldots,d_m\rangle)=\prod_{r<s}(d_r,d_s)$ with Hilbert symbols. Let $\epsilon_{i,v}=h(\Phi_{i,v})/h(\Psi_i(1)_v)$. At infinity this is $-1$ just at the active place for each $i$. At every rational finite prime $p$,

$$
\prod_{v\mid p}\epsilon_{1,v}=\prod_{v\mid p}\epsilon_{2,v}.
\tag{3}
$$

Indeed the target rational forms are isometric (both the negative primitive K3 form) and the two rational transfers of $\Psi_i(1)$ are isometric by §4.1. For a change of $b$, the Hasse ratio at a vertex $v$ over either cubic field is

$$
h(\Psi_i(b)_v)/h(\Psi_i(1)_v)=\prod_{w\mid v}(-a,b)_w.
\tag{4}
$$

Here $(b,ab)=(b,-a)$ on the binary plane. I include a justification of the local sign-transfer rule used in both formulas, to avoid any implicit residue-degree exponents.

For fixed dimension and determinant square class, changing a single finite local Hasse sign in a summand does not change its transferred determinant (the trace determinant formula), so all orthogonal-sum cross terms cancel. For the seven-form comparison, realize a flip from the global baseline $\Psi_i(1)$ at any one prescribed finite place and one real place, changing the latter from $(7,0)$ to $(5,2)$, with no other changes. For example a form $\operatorname{nrd}(B')\perp\langle1,1,\delta_i\rangle$ has Hasse sign $(-1,-1)_v$ times the split/division sign of $B'_v$, by diagonalizing its norm. Choose $B'$ by the global even-parity theorem to give the required signs (their product is one). Its signatures are as required since $\delta_i\gg0$. The global rational transfer changes sign at infinity, so by reciprocity it must change sign at the sole affected finite rational prime. Local classification by dimension, determinant and Hasse sign makes this a calculation of the individual local transfer, irrespective of the other components. This proves the rule for (3).

For the binary baseline $\langle1,a\rangle$, at a place $w$ of $F$ with $-a$ nonsquare choose a quaternion algebra ramified exactly there and at one real place (here $w$ is finite). It contains $K$ by the local embedding criterion; write it as $(-a,b')$. Thus $\langle b',ab'\rangle$ differs in Hasse sign only at those two places, changing the signature at that one real place from positive to negative definite. Transfer to $E_i$ and use exactly the same reciprocity argument, now over $E_i$. At split places the binary sign cannot change. This proves (4), including at dyadic or ramified places; at infinity it is immediate from orthogonal sum. The global quaternion facts used here are [Voight, §§14.6.1–14.6.9](https://link.springer.com/chapter/10.1007/978-3-030-56694-4_14).

### 4.3. Solving the simultaneous local conditions

For each rational finite $p$ make a bipartite graph with vertices the places of $E_1$ and $E_2$ over $p$. Each place $w$ of $F$ over a pair is an available edge if $-a$ is nonsquare there. Since $F=E_1\otimes E_2$, the local factors are precisely those of the corresponding tensor products. We choose $q>0$ by rational weak approximation so the graph is connected wherever signs may need to be assigned.

* At 2 each side has a degree-one factor and a quadratic field. Require the $1\times1,1\times2,2\times1$ edges. Of the eight rational dyadic square classes at most $1+2+2$ are forbidden: the kernel on restriction to a quadratic field has two elements. This suffices regardless of the $2\times2$ tensor product.
* At 3 the first field is unramified inert, the second has unramified degrees $1,2$. The element $a_1$ is a unit, and $a_2$ has valuations $0,1$ respectively. Indeed the denominator numerator $3y^2-11y+6$ in the ratio is a unit by its norm of absolute value four, the numerator $2y^2-3y-4$ is a unit at the simple root $y=-1$ modulo three, and the norm of the ratio is 72. Choose $q$ a unit making $-a$ nonsquare on the degree-three factor, possible since the residue degree is odd. The other edge has odd valuation already.
* At 79 and 127 just one of the cubics is ramified, with a degree-one and a ramified quadratic factor (discriminant exponent one); the other is unramified. The $a_i$ are units. Take $v_p(q)=1$, connecting the degree-one vertex to every opposite vertex. There is an opposite unramified factor of odd degree. On its tensor product with the ramified quadratic choose the unit part of $q$ so that $-a$, after removing a uniformizer square, has nonsquare residue; the residue degree is odd. This connects the remaining vertex.
* At any other odd prime of odd $q$-valuation all edges are available by unramifiedness and the unit property of $a_i$. At all remaining odd primes no signs are needed. Indeed outside $2,3,79,127$ the four coefficient elements of §4.1 are units by their trace determinants and the field discriminants. The reference forms for $\Phi_i$ are unmodified there, with unit determinant representatives, and (2) for $b=1$ is unimodular up to squares by unramified trace duality and even $q$-valuation. Both have trivial Hasse signs there.

Assign signs to the available edges with products $\epsilon_{i,v}$ at the vertices. Condition (3) is exactly the compatibility on a connected graph; put $+$ on non-tree edges and remove leaves of a spanning tree successively. Set all other finite signs to $+$. At the real places of $F$ put a minus only at the active-active pair. The total product is one by reciprocity for $\epsilon_1$ after multiplying over its vertices. The quaternion algebra over $F$ with precisely these minus places as ramification contains $K$, since all minus edges are nonsplit and $K$ is complex everywhere at infinity. Write it as $(-a,b)$. This realizes all the required signs; in particular $b$ is negative just at the prescribed real embedding. Equations (3)–(4), the determinants and the signatures now give $\Psi_i(b)\simeq\Phi_i$ by Hasse–Minkowski.

### 4.4. The periods, exact orders and mixed cycle

Use $K$ as a one-dimensional $K$-space with underlying $F$-form $b$ times the quadratic norm, i.e. the binary form $\langle b,ab\rangle$. Its rational trace with negative sign is of K3 transcendental signature $(2,16)$. Choose one complex eigenline above the single negative pair for the period. It is isotropic, and together with its conjugate gives exactly the positive plane in cup signs. There is no rational divisor in this subspace: a nonzero field element projects nontrivially to each complex embedding and the pairing joins conjugate lines nondegenerately. The Hodge field contains $K$ and is exactly $K$ by rank. The two orthogonal last lines of (2) are cubic lines of divisors, one on each side, not a common cubic action on a rank-21 space.

Use the isometries of (2) to embed that period in the respective $V_i$. At the conductor of each, move the complementary line locally to a vector of its given norm in a spare hyperbolic plane, perpendicular to the witness. By §1.3 approximate independently by rational special orthogonal elements simultaneously positioning the active plane near any specified ample plane of the respective domain. Both new primitive lattices therefore have actual transcendental rank 18, $\rho=4$, and **their own** exact $R_i$ inside the respective $E_i$. This proves analytic density of the resulting pairs in the product of the two ample domains. These are individual CM periods; there is no positive-dimensional variation with the specified rank-one-over-$K$ data.

Identity on the common rational norm-trace space matches the periods and cup forms and extends over the complements and $h$ by Witt extension (or the explicit equality of the two rational line transfers). Buskin realizes the resulting mixed Hodge isometry. The norm-one argument realizes all of $K$ on the source, so composition gives every mixed Hodge morphism. Divisor products complete the cohomological action, and the rational Hodge conjecture holds on the product. This common realization at rank 18 uses the two actual determinant representatives; it is not a general principle identifying cubic families with the same K3 trace lattice.

## 5. Actual irreducible correspondences with two finite projections

Here is an optional geometric strengthening of the mixed conclusions (also applicable to the squares). It concerns the **shape of a witness once algebraicity is known**, not a way of inferring algebraicity from Hodge type. It is the codimension-two version of the bundle method in [VII.3, §§1–2](../proofs/vii-integral-cylinder.md), with a zero-dimensional fibre argument in *both* directions.

Let $S,S'$ be the two smooth projective K3s, $W=S\times S'$, $L$ an exterior product of very ample multiples of the given polarizations, $H=c_1(L)$. For any of the algebraic classes $\Gamma\in CH^2(W)_{\mathbf Q}$ above there is a **smooth irreducible closed surface** $Z\subset W$ with

$$
[Z]=m\Gamma+d H^2\quad\text{in }CH^2(W)_{\mathbf Q},\qquad m>0\text{ integral},
$$

both projections finite flat surjective and both having full symmetric monodromy over their respective branch complements. Thus a *single* support suffices for the prescribed action up to a positive integer multiple on primitive inputs; the $H^2$ term acts trivially there. This says neither that the action itself is an integral Hodge correspondence nor that degrees are bounded in terms of the determinant data.

Indeed by the rational Chern-character isomorphism for smooth quasi-projective varieties ([Fulton, §15.2.16, also stated by Friedlander–Walker, introduction](https://dornsife.usc.edu/ericmfriedlander/wp-content/uploads/sites/233/2023/06/25.pdf#page=1)), choose bundles $A,B$ with $\operatorname{ch}(A)-\operatorname{ch}(B)=-m\Gamma$ concentrated in degree two by clearing denominators. Embed $B$ in $(L^a)^r$ with locally free quotient by dualizing a generating system of $B^\vee(a)$, and pad to $r\ge2$. Put $E=A\oplus\operatorname{coker}(B\to (L^a)^r)$. It has rank $r$, and Newton's formula yields

$$
c_2(E\otimes L^k)=m\Gamma+\binom r2(a+k)^2H^2.
$$

Use a general $r\times(r-1)$ matrix of sections, i.e. a morphism $\mathcal O_W^{r-1}\to E\otimes L^k$, for $k$ sufficiently large after fixing $E$. Arbitrary third-order jets at up to three distinct points can be prescribed simultaneously by relative Serre vanishing for the universal ideals over the finitely many projective Hilbert schemes of the relevant bounded lengths. A second rank drop has codimension six, so is absent on $W$. At a first drop, of codimension two, eliminate an invertible $(r-2)$-minor. The two remaining equations have free jets by varying the two entries of the last column outside the pivot. Failure of their full differential to have rank two costs three more conditions, hence is absent. The kernel-line incidence in $W\times\mathbf P^{r-2}$ is isomorphic to the drop locus $Z$ by the pivot, and is a regular zero locus of $(E\otimes L^k)\boxtimes\mathcal O(1)$. Projecting its top Chern class gives exactly the displayed $c_2$. On each surface fibre of either projection this class has positive degree for $k$ large, so there must be a drop (otherwise the cokernel would be a line bundle there).

For either projection the vertical $2\times2$ differential cannot have rank zero: that costs $2+4>4$. Rank one costs $2+1$. On the vertical surface eliminate the first independent equation; the remaining equation in one variable has independent quadratic and cubic coefficients by the free jets. Their simultaneous vanishing costs $2+1+2>4$. Thus every fibre is zero-dimensional, curvilinear at its nonreduced points with length at most three there. Properness and [miracle flatness, Stacks 00R4](https://stacks.math.columbia.edu/tag/00R4) give finite flat maps. A triple point has incidence dimension at most $4-(2+1+1)=0$ for a general matrix. Two distinct ramification points above one base point likewise have dimension at most $2+2\cdot2-2\cdot3=0$, by independent jets. So above the general point of every branch component there is a unique simple ramification, giving a transposition (locally eliminate a variable and use the nonzero quadratic term). All estimates hold simultaneously for both projections.

For connectedness, the $j$th negative Koszul term on $W\times\mathbf P^{r-2}$ is $\bigwedge^j E^\vee\otimes L^{-jk}\boxtimes\mathcal O(-j)$. For $1\le j\le r$ its cohomology can occur only in degree $4+(r-2)=r+2$ by duality, Serre vanishing and Künneth. Thus $H^0(\mathcal O_Z)=\mathbf C$, so smoothness gives irreducibility. Each branch-complement cover is connected. A smooth K3 is simply connected; filling a loop by a disk and making it transverse to the smooth branch curves away from their finitely many singular or exceptional points shows that meridians normally generate the complement group. Their images and conjugates are transpositions, and a transitive subgroup generated by transpositions is the full symmetric group. This finishes the claim. Over any one fixed smooth algebraic parameter space where a relative rational cycle and relatively ample bundles have been obtained, the same construction can be made over a dense open by working at the generic point and spreading the bundles, sections and good incidence conditions. No such single relative cycle has been supplied on the Picard-one fivefold.

## Boundary of the argument

The rank-12 real-multiplication result relies on the special orbifold and integral lifts for 316. The 1016 moving similarity uses a different quaternion algebra and a right quadratic action; the simultaneous rank-18 result uses the degree-nine compositum and a rank-one CM norm form. None of the latter is a substitute for a real-field moving-product calculation in 1016. Even for 316 the bidisks and ternary curves are loci with extra persistent divisors. Analytic density and a separate relative cycle on each member of a countable collection do not give algebraicity at a Picard-one point. The two-field common-space construction actually exhibits why one must specify both the rational Hodge structure and the integral order at the chosen rank.

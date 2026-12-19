# VII.11 · The tail of the integral spectrum, with local control

In the rank-one, Picard-one negative sector of [VII.8](vii-hecke.md), the square of a saturated primitive integral generator is **always** $126n^2$ for some positive integer $n$. Conversely, in every nonempty open rectangle of a certain product neighborhood of the two split moduli slices, for **every sufficiently large integer $n$** there is an example of exactly that square with full-slice differential rank and actual codimension $407$. The cutoff can depend on the rectangle. One can even fix the first point very generally in the neighborhood and then impose any fixed nonempty open condition in the second factor (cutoff allowed to depend on both). This does not give density for a single $n$.

## 1. The lattice input

Use the [saturated lattice computation §§1–2](../reviews/vii-discriminant.md). The full identity used here is $K(L')=P_{\mathbf Z,3}$, not just a rational isometry. Here $K=J/3$ is the reduced image correspondence, $M,N$ are the square-two polarization complements on the two K3 surfaces, $L'=M^\vee\otimes N+M\otimes N^\vee$. The smallest multiple of the isometry $A$ in $L'$ is $nA$, where $n$ is the least common denominator of the pairings $(Ax,y)$ for $x\in M,y\in N$. In fact every rational multiple in $L^\vee$ already has multiplier in $n\mathbf Z$ by determinant two, and $nAM\subset N^\vee$ with integral norms implies $nAM\subset N$ by the discriminant form of order two. Thus $a=\pm K(nA)$, of square $6\cdot21n^2$. The K3 isometry in the rank-one case is supplied by VII.8 §1; a Hodge **similarity** without the normalization would not give this conclusion.

## 2. Real open sets and prescribed denominators

Use marked K3 charts at the same Fermat pair to identify $M=N$. Let $G=\mathrm{SO}(M_{\mathbf R})^0$ and $\Gamma=\mathrm{O}(M)\cap G$. This is the real identity component for a noncompact absolutely simple rational orthogonal group of type $B_{10}$, and $\Gamma$ is arithmetic. No equality between $\Gamma$ and the actual plane-sextic monodromy is required: we use its elements only as rational isometries of the marked lattices.

The lattice $M$ contains a hyperbolic plane $\mathbf Z e+\mathbf Z f$ as an orthogonal direct summand. Indeed in the three hyperbolic planes of the full K3 lattice change the isotropic basis and its contragredient integrally to put the covector part of the polarization into the first coordinate, then the remaining two vector coordinates into one of the remaining slots. The unused plane lies in $M$. Let $a_n$ multiply $e,f$ by $n,1/n$ and act trivially on the complement. This belongs to $G(\mathbf Q)$ and commensurates $\Gamma$. The pairing denominator is precisely $n$, unchanged under integral isometries on either side.

For any primitive vector $w$ of the complement define

$$u_t(x)=x+t(x,f)w-t(x,w)f-\tfrac12t^2(w,w)(x,f)f.$$

Direct expansion gives $u_tu_s=u_{t+s}$ and preservation of the form. It is a real path from the identity, integral for integral $t$ by evenness, and $a_nu_t a_n^{-1}=u_{t/n}$. The latter is integral only if $n\mid t$ for integral $t$, by evaluation on $e$ and projection to the complement. Hence $[\Gamma:\Gamma\cap a_n^{-1}\Gamma a_n]\ge n$.

By [Eskin–Oh, Theorem 1.2](https://arxiv.org/pdf/math/0409507#page=2), the finite Hecke sets $\Gamma\backslash\Gamma a_n\Gamma$ equidistribute in $\Gamma\backslash G$. Given any nonempty open $O\subset G$, its quotient image is open and contains a nonnegative continuous compactly supported test function of positive integral in the sense that the support can be chosen inside it. Thus $\Gamma a_n\Gamma$ meets $O$ for every sufficiently large $n$. This step prescribes the exact denominator; mere density of rational isometries would not do so.

## 3. Simultaneous realization

Here $O_0$ is real-open in the full group around **one** good stabilizer element; it is not an open set only in its stabilizer. “Very general” in a first chart means outside the indicated countable union of proper closed analytic loci. Rational refers to coefficients or the marked lattice, not a field of definition of the cycles. See the [independent review](../reviews/vii-spectrum.md).

Use the small open neighborhood $O_0$ of the real stabilizer chosen in VII.8 §3 and a first chart $U_0$ small enough that $(A,z)\mapsto(z,Az)$ is defined into the two marked period charts throughout $O_0\times U_0$ and both rank tests hold. The image contains an open rectangle $U\times V$ by submersivity. Fix $z\in U$ outside the countably many exceptional sets in VII.8 §2 on the first chart and on the graphs for **every** rational $A\in O_0$. This is allowed: each graph is defined over the same connected open $U_0$, and the linear conditions excluding an extra horizontal vector hold there. In particular such $z$ are dense in every smaller first open. For nonempty open $V'\subset V$, the set of $A\in O_0$ with $Az\in V'$ is nonempty open. Apply §2 in this open. For every sufficiently large $n$ choose its rational isometry of denominator $n$. The two corresponding ternary forms have only the required primitive Hodge line, the return of §1 is algebraic over $\mathbf Q$ in cycle coefficients by Buskin and transfer, and both rank assertions follow from VII.8.

Combining with [VII.9](vii-unbounded-support.md), for any fixed degree budget the obstructions hold for all sufficiently large $n$ in this construction. Neither $n$ nor the graph calculation is a claimed effective upper bound for the degree of a cycle supplied by Buskin.

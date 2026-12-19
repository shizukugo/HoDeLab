# M66 · Uniform linear generation for all divisor lattices in a bounded family

A quantitative input to [M67](VI_LINEAR_TRANSFER.md). This extends the **upper** direction of [DU3](../proofs/iv-duality.md) beyond source dimensions two and three. The former proof produced one effective sign using cancellation in Riemann–Roch; it did not give a nef bound in the next dimension. The new steps are (i) bounding every Riemann–Roch tensor including the odd powers, (ii) converting the two effective signs into globally generated twists by residual projection. No inverse Lefschetz correspondence or algebraicity conjecture is required.

## 1. Statement

Work over $\mathbf C$. Let $(Y,H)$ range over fibers of finitely many smooth projective families of connected positive-dimensional varieties over finite-type bases, with relatively very ample $H$. Constants are uniform after finite stratification; there is **no restriction on Picard rank jumps**, on the primitive direction or on the topologically trivial component of the line bundle. Use additive notation for line bundles. For $n=\dim Y\ge2$, $d=\int_Y H^n$ and $D=c_1(L)$ on the free integral lattice, put
$$ t=\frac{DH^{n-1}}d,\qquad D_0=D-tH,\qquad
   M(D)^2=d t^2-D_0^2 H^{n-2}=2(DH^{n-1})^2/d-D^2 H^{n-2}. \tag{1}$$
This is a positive definite Hodge norm on real divisor classes by Hodge–Riemann, including the ample ray. On a curve use $M(D)=|\deg D|/\sqrt d$. Write $N=1+M(D)$.

**Theorem.** A constant $A$ depending only on the indicated families suffices so that, simultaneously for both signs and all integers $s\ge A N$, the line bundles
$$ sH\pm L $$
are very ample and have no higher cohomology. In particular every integral $(1,1)$ class has a representative which is the difference of two very ample divisors of total degree $O(N)$. This applies to every choice of lift to a line bundle. The implied degrees are measured in $H$. The estimate is in the varying Hodge norm, not in a norm on coordinates in an arbitrary unpolarized marking.

## 2. Two lemmas

**Residual lemma.** If $E\ge0$ is a Cartier divisor of degree $e=EH^{n-1}$ on a smooth embedded $Y^n\subset\mathbf P^b$, then $eH-E$ is globally generated. For a given point $x\in Y$ choose a linear projection $f:Y\to\mathbf P^n$ with center disjoint from $Y$, from the embedded tangent $\mathbf P^n$ at $x$, and from the closed join of $x$ with $|E|$. Each set has dimension at most $n$, so a general center of dimension $b-n-1$ works; use the identity if $b=n$. The projection is finite since $f^*\mathcal O(1)=H$ is ample. It is étale at $x$, and no point of $|E|$ other than possibly $x$ lies over $f(x)$. The divisor $f_*E$ has degree $e$. In $f^*f_*E$ every component of $E$ occurs with at least its multiplicity by the ramification and residue degrees of prime divisors. Near $x$ equality holds: on a small analytic inverse sheet at $x$ the map is an isomorphism, and by properness every other sheet misses $|E|$ after shrinking about $f(x)$. This proves equality **with multiplicities** there even if the divisor itself is singular. The effective residual misses $x$ and is in $|eH-E|$. Vary $x$. Compare the local projection arguments in [Stacks 0H8A](https://stacks.math.columbia.edu/tag/0H8A) and [0B0E](https://stacks.math.columbia.edu/tag/0B0E). The empty divisor causes no exception.

**Uniform tensor lemma.** For any flat morphism of polarized variations of pure Hodge structures of the same weight, its operator norm for their Hodge metrics is constant on a connected base. Indeed its adjoint for the flat polarizations is flat. It is the Hermitian adjoint for the Hodge metrics because a Hodge morphism commutes with the Weil operators, and the largest eigenvalue of the adjoint times the morphism is constant. Tensor products, direct sums and duals carry the corresponding metrics. Tate twists are normalized consistently. The same argument applies after stratification to a finite list of such maps. This does *not* compare arbitrary Euclidean norms in a noncompact period domain.

Apply this to $H^2(Y)$ with the primitive polarization and the ample line polarized separately, normalized to (1) on divisors. Relative cup products, $H$, the trace and the components $\operatorname{td}_j(T_Y)$ of the Todd class are flat Hodge tensors: the latter are universal rational polynomials in Chern classes of the relative tangent bundle. For $0\le i+j\le n$ the functionals
$$ (D_1,\ldots,D_i)\longmapsto\int_Y D_1\cdots D_i H^{n-i-j}\operatorname{td}_j(T_Y) $$
on the tensor powers are Hodge morphisms to $\mathbf Q(-i)$. Their values on $D^{\otimes i}$ are bounded in absolute value by $C_{ij} M(D)^i$, with uniform constants, using the convention $M^0=1$. In particular one must **not** bound $D^3$ or higher products just by Cauchy–Schwarz for an indefinite intersection form; here the entire tensor is Hodge and flat.

## 3. Proof of the theorem

For $n=1$ a line bundle of degree at least $2g+1$ is very ample and nonspecial, and genus and degree take only finitely many values. Induct on $n$. The family of smooth connected hyperplane sections $S\subset Y$ is bounded with the restricted very ample class. Such sections exist by Bertini. We have $M(D|_S)=M(D)$ for $n\ge3$ and $M(D|_S)\le M(D)$ for $n=2$. The canonical classes of $S$ have uniformly bounded norms, either by (1) and adjunction or by their flatness. Thus the induction hypothesis makes
$$ sH|_S\pm L|_S-K_S $$
very ample for every $s\ge A_1 N$, with a uniform $A_1$. Kodaira vanishing gives $H^j(S,(sH\pm L)|_S)=0$ for every $j>0$. The hyperplane sequence therefore gives injections
$$ H^i(Y,(s-1)H\pm L)\hookrightarrow H^i(Y,sH\pm L),\qquad i\ge2. $$
Serre vanishing at the far end for each individual line bundle proves uniform vanishing in degrees $i\ge2$ throughout the indicated range. There is **not** an injection for $i=1$ in this argument.

[Riemann–Roch at a point](https://stacks.math.columbia.edu/tag/02UO) gives
$$ \chi(Y,sH\pm L)=\frac d{n!}s^n+
 \sum_{i+j>0,\ i+j\le n}\frac{(\pm1)^i s^{n-i-j}}{i!(n-i-j)!}
  \int_Y D^i H^{n-i-j}\operatorname{td}_j(T_Y). $$
For $s\ge A_2 N$ with $A_2$ large enough, the ratio of the absolute error to $s^n$ is smaller than $d/(2n!)$ by the finite list of tensor bounds, for **each** sign separately. Choose $s=\lceil\max(A_1,A_2)N\rceil$. Since only $h^0-h^1$ remains, both line bundles have a section. Choose their effective divisors $E_\pm$ of degrees $e_\pm=sd\pm DH^{n-1}=O(N)$.

Now $(e_\pm-s)H\mp L$ is globally generated by the residual lemma. Taking either sign of $L$, then tensoring with a positive multiple of $H$, proves very ampleness for every sufficiently large **linear** twist, uniformly. Finally $kH-K_Y$ is very ample for some uniform $k$: use relative ampleness after finite stratification and quasi-compactness. Applying Kodaira once more to $sH\pm L-K_Y$ proves all higher vanishings, including $H^1$, after raising the constant. This completes the induction. No claim about basepoint-freeness is obtained from positive Euler characteristic alone.

## 4. Consequences, and what the theorem does not give

* The same bound plus a dimension-dependent additive constant makes the twists $0$-regular, by applying vanishing after subtracting up to $n$ hyperplanes. For $n\ge2$ a general member is smooth and integral by Bertini. Taking a difference with a general member of $|sH|$ gives signed representatives with no prescribed component.
* For any integral curve $C\subset Y$ and rational divisor class $D$ one has
  $$ |D\cdot C|\le A M(D)\deg_H C. \tag{2}$$
  Apply nefness to multiples clearing denominators, divide by that multiple and let it tend to infinity. This extends to the real Néron–Severi space, **not asserted** to be the full real $(1,1)$ space. In particular if $n\ge2$ and $[C]=H^{n-2}D_C$ by hard Lefschetz, $D_C$ is a rational $(1,1)$ class by the Hodge isomorphism. Use (2) with $D=t_C H-(D_C)_0$ in (1). Then $D\cdot C=M(D_C)^2$ and $M(D)=M(D_C)$, so $M(D_C)\le A\deg C$. This uses no algebraic inverse for hard Lefschetz.
* For smooth projective $n$-folds and integral Hodge classes in degree $2n-2$, the inverse of hard Lefschetz on the free lattices has uniformly bounded denominators on a finite-type stratification (it is a rational flat map). The theorem therefore produces a fixed multiple by a difference of complete-intersection curves of linear degree in the polarized norm. Equation (2) gives the reverse cost. This is quantitative, not a new assertion of curve-class algebraicity.
* The theorem itself supplies **no** morphism from an unsolved higher Hodge group into divisor classes, no Hilbert-family dominance for an arbitrary Hodge marking and no uniform bound when the polarized source varieties leave all bounded families. The next step is to establish the exact cost when a geometric transfer or support is available, without the rank-one hypothesis.

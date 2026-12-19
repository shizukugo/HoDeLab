# IX.32c · Integral quartics: endpoint actions, canonical corrections and moving covers

Use §§1 and 4 for the second good cover. In §1 at the cubed zero endpoint one only needs that the full algebraic part is fixed by the cube (first two sentences of §3). The remaining computations concern other coverings, not premises of the good-cover argument.
Use the root basis and the **unmultiplied** trace form of `research/proofs/ix-rigid-period.md` §§5–6. Use positive-loop parallel transport, so at a point with chart parameter $u$, $T=u^r$, the geometric generator covers $u\mapsto\zeta_r u$ and acts on the limiting two-form by $\zeta_r^a$, $\alpha=a/r$. We use $\zeta_m=\exp(2\pi i/m)$. The integral triples at $0,1,\infty$ are

* I: $-A,C,(-B)^{-1}$, with $\alpha=(1/4,0,3/5)$ and $\delta=3/20$;
* II: $A,C,B^{-1}$, with $\alpha=(1/21,0,11/14)$ and $\delta=1/6$.

The fractions before a change of sign are those of `research/reviews/ix-twist-age-ref.md` §4, using [Fedorov, Prop. 2.1 and Thm. 3](https://arxiv.org/pdf/1505.01704). The sign is a finite flat twist of the VHS, not a supposed double-plane involution of a quartic.

**Results.** Row II at zero is Bell et al. **Example 4.6**, not 4.5. The actual generator has *four isolated points*, and the exact canonical correction is $b_0=2/3$. No other full-monodromy invariant primitive K3 lattice changes this answer, even allowing the polarization scalar to vary. The double pullback $x=s+w^2$ therefore has Kodaira dimension one. But the following two moving pullbacks both give **uniruled** threefolds for general $s$:

| row | map | ramification over zero | over infinity | upper degree | sum of corrections |
|---|---|---|---|---:|---:|
| I | $x=s z^4(z-1)$ | $4,1$ | $5$ | 1 | $1/2$ |
| II | $x=s z^3(z-1)$ | $3,1$ | $4$ | 1 | $2/3$ |

In particular all of $H^3$ on either smooth projective model has geometric coniveau one. These are **not** the quadratic Kummer covers of `ix-convolution-geometry.md`; identification/inversion of the new coefficient transform is a separate step.

## 1. Local rules and the short proof for the two good covers

Write $R$ for the roots perpendicular to both $h$ and the limiting period. For finite period monodromy $M$, the effective action is its image modulo $W(R)$; the automorphism $\tau$ of the smooth minimal resolution is the chamber-preserving lift. This is the rank-one case of [Alexeev–Engel, Thms. 3.4, 3.9, 4.7, 5.5](https://arxiv.org/html/2505.22557v4#S5). The separated ADE chart is obtained by projecting the extended period to the Weyl quotient, then removing the kernel in $W(R)$. In particular:

1. If $M$ itself preserves a chamber, choose that marked central resolution. There is a **smooth equivariant chart** of order $\operatorname{ord}M$: pull the marked Kuranishi family back by the lifted period. The central automorphism acts on its universal deformation by functoriality, the base action is the equivariant period action by local Torelli, and the group law follows by uniqueness. Its contraction by $h$ is the separated ADE family. The smooth family need not be relatively ample. The contraction and the resulting proper bimeromorphic map of quotients justify computing pluricanonical extension on the smooth chart, **including along exceptional curves**. For comparison with a projective model one may take the graph on the punctured disc in the relative Hilbert scheme for the two polarized projective models; the graph has zero relative tangent space ($H^0(T_{K3})=0$), so the proper horizontal curve through it gives a meromorphic closure. Resolve the graph. See `ix-twist-age-ref.md` §3. No assertion that an arbitrary resolution of an ADE fibre gives an equivariant smooth chart is needed.
2. An invariant chamber exists if no root is perpendicular to the invariant subspace of $M$ in the negative definite algebraic part: take a generic invariant vector, outside the finitely many root hyperplanes. Equivalently one can work in the root span by projection. Also, a symplectic power moving rank at most six is Weyl. Indeed passing to the chamber lift cannot increase moving rank: each fixed vector on the root span can be moved by $W$ into the closed chamber, where its representative is unique and hence fixed by the chamber lift. Use the finite union of translates of that fixed space. Off the root span the actions agree. A nonidentity symplectic automorphism has only isolated fixed points and at most eight by holomorphic Lefschetz (each term at least $1/4$, total 2); topological Lefschetz then forces moving rank at least eight.
3. For a smooth projective model $f:X\to\mathbf P^1$ put $L=f_*\omega_{X/\mathbf P^1}$ and let $D$ be the zero divisor of the evaluation $f^*L\to\omega_{X/\mathbf P^1}$. Put $b_p=\min_{E\mid p}\operatorname{ord}_E D/\operatorname{ord}_E f^*p$. Then $0\le b_p<1$ (otherwise divide the generator by a parameter), and
   \[
   d=\deg L=\deg(\text{base change})\,\delta+\sum\alpha_p,\qquad
   P_n=\max(0,1+n(d-2)+\sum\lfloor nb_p\rfloor).
   \]
   Here the upper frame is $u^{-a}\Omega$, for an eigenframe $\Omega$ upstairs; see [Fujino–Fujisawa, §2.14, Thm. 2.15](https://arxiv.org/pdf/2304.00672) and `ix-k3-twist.md` §§1–3. A rational pluriform is a rational base function times $(dT\wedge u^{-a}\Omega)^n$, since its generic fibre space has rank one. The vertical orders give the displayed formula and show that $b$ is smooth-model independent. At a smooth point of the central chart fixed by the $k$-th power with tangent fractions $x,y$, the bounds are
   \[
   b\le1-\alpha-1/r,\qquad b\le1-\alpha-(1-x-y)/k.\tag{1}
   \]
   The first uses the generic point. The second tests the quotient ray $(k/r,x,y)$ against the logarithmic exponents $(n(r-a)-rn b,n,n)$; the pairing must be at least $n$. On a smooth chart these bounds for all stabilizers give the exact minimum by toric resolution (the axes and half-open cube suffice). In particular a generator-fixed curve forces $b=0$, and pure Weyl fibres have $b=0$ by the generic bound with $r=1$. On a contracted singular chart use smooth-point tests only as upper bounds.

For **I**, $(-A)^4$ has order 21 and is generated by its order-three and order-seven powers, each symplectic moving rank six. Also $(-B)^{-5}$ is symplectic moving rank six. Thus all three are Weyl. The sole surviving endpoint has $\alpha=1/4$ and effective order four, giving $b\le1/2$. No calculation of its singularities is needed for uniruledness.

For **II**, at zero $A$ permutes three $A_2$ components cyclically and preserves a chamber (§3). Its cube has invariant rank ten with primitive order-seven multiplier, so fixes a curve on the smooth chart. At infinity $B^{-4}$ has order seven and preserves a chamber: the short determinant proof is at the start of §4. Its invariant rank is also ten. In either case [Artebani–Sarti–Taki (AST), Thm. 6.3, Table 3](https://arxiv.org/pdf/0903.3481) guarantees a fixed curve, so both corrections are zero. Only the unramified point over zero remains.

For both covers $C$ is symplectic moving rank three, hence Weyl, and additional walls with trivial monodromy make no contribution. The only fresh critical value of $s z^m(z-1)$ is $-s m^m/(m+1)^{m+1}$, smooth for general $s$. The upper degrees are $5(3/20)+1/4=1$ and $4(1/6)+4/21+1/7=1$. As the sole possible correction is strictly below one, all plurigenera vanish. The implication to uniruledness is [Miyaoka, theorem on p. 203](https://www.numdam.org/article/CM_1988__68_2_203_0.pdf). Resolve a generically finite dominant map from a surface times $\mathbf P^1$; hard Lefschetz, the blow-up formula, and push-pull by the degree give coniveau one. More explicitly a direct sum of curve $H^1(-1)$'s surjects by algebraic correspondences, using a smooth ample curve on the surface and the centres of blowups. Its transpose is injective by Poincaré duality. Split both maps in polarizable Hodge structures; any rational Hodge endomorphism of $H^3$ factors between them through an $H^1$ map of curves, realized by divisors by Lefschetz $(1,1)$. Thus the *whole-threefold* algebraicity input is available on these covers.

## 2. The full invariant lattice is forced

Put $O=\mathbf Z[t]$, $t^3+t^2-2t-1=0$, $b=t^2-2$, $c=1-t-t^2$, $\pi=2-t$, $R(d)=X^2+dX+1$. Use the positive-on-the-algebraic-part pairing $[x,y]=\operatorname{Tr}G(x,y)=-q_1(x,y)$ for Gram calculations only. Write $N=O[A]e_0=O[B]e_0$; equality follows by triangularity from the reflection formula. For $D=A$ or $B$, compute $G(D^i e_0,D^j e_0)=u_{|i-j|}$ with $u_0=2$ and $u_j$ the coefficients at infinity of $g/f$ or $f/g$, respectively, for $j>0$ (use $BC=A$ for the second). All polynomial vectors below mean evaluation on $e_0$. For an $O$-basis with common factor $\pi^{-1}$ a coefficient $a$ before that factor contributes the trace matrix
\[
 H(a)_{ij}=\operatorname{Tr}(a t^{i+j}/\pi^2),\quad 0\le i,j\le2,\qquad \pi^{-1}=(4+3t+t^2)/7.
\]
The odd trace lattice $P$ has localizations $\pi^{-1}N$ at odd primes and $M$ of `ix-rigid-period.md` §6 at 2; write $L=P_{\rm even}$. The different is $(\pi)^2$ and $\det G=4$ times a unit square, so $P$ is unimodular. In either cyclic basis the mod-two radical is the line generated by the characteristic polynomial divided by $X+1$ modulo two: it is a one-dimensional fixed space (over $\mathbf F_8$) by the determinant and symplectic quotient, with the vector as stated by cyclicity. Thus globally $P$ is obtained from $\pi^{-1}N$ by adjoining half this lifted $O$-line.

Here is a uniqueness argument which does not assume an $O$-stable candidate. Let $T$ be any full-monodromy stable even lattice with cyclic discriminant for a K3-compatible invariant form. The latter is $\operatorname{Tr}(a\Phi)$ with $a$ totally positive by the flat commutant and signatures (`ix-rigid-period.md` §1). Scalar signs do not affect lattice stability. The module $I=\{z\in E:ze_0\in T\}$ is a fractional $O$-ideal: applying $(1-C)A$ multiplies by $\pm(1+t)$. Applying the conjugate reflections to any vector in $T$ gives
\[
 IN\subset T\subset I N^{\#},
\]
where $\#$ uses the $O$-valued form $G$. The field has class number one by the Minkowski bound $6\cdot7/27<2$. By an $E$-scalar change, transforming the form as well, arrange $I=\pi^{-1}O$. At every odd prime the two bounds agree. The local trace discriminant group then has seven copies of $O_p/aO_p$ (integrality requires $aO_p\subset O_p$); cyclicity forces $a$ a unit there.

At 2 use the odd-order operator $J=-B$ in I and $J=A$ in II. Its averaging projector splits off the fixed line over $O_2$. Write $F$ for the fixed part of $P$; locally the fixed part of $\pi^{-1}N$ is $2F$. The following ternary matrices of $[\ ,\ ]$ give the required dyadic facts. A tuple denotes coefficients in $1,t,t^2$; the three tuples multiply the indicated generator.

* I: $F$ is generated over $O$ by $\Phi_{10}(B)R(c)(B)/(2\pi)$, where $\Phi_m$ denotes the cyclotomic polynomial. Its form is $H(5t+15t^2)$. In the basis $(-3,1,1),(-4,1,2),(9,-2,-4)$ this is $5\left(\begin{smallmatrix}2&-1&-1\\-1&2&0\\-1&0&3\end{smallmatrix}\right)$.
* II: put $p=X^4+bX^3+(1+c)X^2+bX+1$. The generator is $(1+A+A^2)p(A)/(2\pi)$, of form $3H(t^2)$. The basis $\mathcal E=((-4,1,2),(-3,1,1),(-2,0,1))$ makes this $3I_3$.

In each case the other summand of $\pi^{-1}N_2$ is $G$-unimodular: the fixed line already accounts for valuation two of the $O_2$-determinant. Thus the sandwich forces that same complementary summand in $T_2$. Its trace determinant valuation is $18v_2(a)$ and it is a unimodular trace lattice scaled by $a$; as 2 is inert, integrality and cyclicity force $v_2(a)=0$. Now $a$ is a totally positive unit, hence a square of a unit: $-1,t,b$ have independent signs and Dirichlet's theorem gives eight unit square classes. Absorb the square without changing $I$.

The fixed part of $T_2$ lies between $2F_2$ and $\tfrac12 F_2$. In either displayed ternary form, no primitive vector has norm $0\bmod4$. For I, the last coordinate must first be even, then $x^2-xy+y^2$ even forces $x,y$ even; for II count odd squares. Hence integrality places the fixed part inside $F_2$. Its reduction must lie in the even plane of $F_2/2F_2$. If the reduction has dimension at most one then all pairings on that rank-three lattice are even, contradicting cyclic discriminant. Thus it is the entire even kernel. The complementary summand is even already. This proves $T=L$ after isometry, in particular $|\det T|=4$ even if a different primitive degree was allowed.

For clarity, in the displayed fixed bases a characteristic vector for $q_1$ at 2 can be taken as $(0,1,1)$ or $(1,1,1)$, respectively, zero on the complement. Its square is $-1\bmod8$. Half the vector generates the discriminant of $L$ with value $-1/4\bmod2$, so gluing to $\langle4\rangle$ gives the K3 lattice. To see $C$ fixes the glue, the characteristic vector modulo 2 is trace-orthogonal to $O_2 e_0$, which is even. By trace perfection $G(\kappa,e_0)\in2O_2$; adjust $\kappa$ by twice a vector of $M$ to make this pairing zero, using unimodularity and primitivity of $e_0$. Then $C\kappa=\kappa$. The odd-order $J$ acts trivially on the cyclic group of order four. This proves exactly the signs specified above: in I the unsigned $B$ would act by minus one, not trivially. A double cover branched at one endpoint and a fresh smooth point still sees the whole original monodromy, since the loop around the fresh point changes the sheet and has trivial image. Thus the unsigned I data with two copies of $1/10$ do not yield an alternative integral quartic of that kind.

## 3. Row II at zero: the actual polarized automorphism

The limiting period belongs to the primitive order-21 block of dimension twelve over $\mathbf Q$, and that block is irreducible under $A$. Thus the primitive algebraic space is exactly $\ker(A^3-1)$, of rank nine. Put $v_i=A^ip(A)/\pi$ for $i=0,1,2$ and $w=(v_0+v_1+v_2)/2$. The intersection with $P$ is $\sum O v_i+Ow$: in the cyclic basis use divisibility by the monic $p$, then the radical lift at 2. The $G$-diagonal and off-diagonal coefficients of the $v_i$ before division by $\pi^2$ are
\[
 d_0=8-2t-2t^2,\qquad o_0=-4+t+3t^2.
\]
Put $D=H(d_0-o_0)=\left(\begin{smallmatrix}3&0&2\\0&2&1\\2&1&3\end{smallmatrix}\right)$ and $Q=H((d_0+2o_0)/4)=H(t^2)$, the latter Euclidean in $\mathcal E$. For $x=\sum a_i v_i+z w$,
\[
 3[x,x]=\sum_{i<j}D(a_i-a_j)+Q(2\sum a_i+3z),\tag{2}
\]
using quadratic evaluations. The minimum of $D$ is two, attained only by the signs of $a=t$, $a'=1-t^2$, and $a+a'$: complete squares as $3(X+2Z/3)^2+2(Y+Z/2)^2+7Z^2/6$.

There is no vector of norm one. For norm two, three equal $a_i$ are impossible since then the $Q$ term is divisible by nine. Three distinct $a_i$ would require all differences of norm two and $\sum a_i\equiv0\bmod3$. The difference of two consecutive differences then lies in $3O$ and has norm at most eight, hence vanishes; the third difference cannot have norm two. So two are equal, and by absorbing their common value in $z$ leave one nonzero coefficient $a_i=d$. The option $D(d)=3$ would require $d\in3O$, impossible. For $D(d)=2$, the last vector in (2) is uniquely determined by norm two and residue $2d\bmod3$. In $\mathcal E$ coordinates the vectors for $a,a',a+a'$ are $(-1,0,-1),(1,-1,0),(0,-1,-1)$, respectively. Their pairings equal the corresponding $D$ pairings. Polarizing (2) now gives one $A_2$ for each choice of $i$, mutually orthogonal, cyclically permuted by $A$ with identical simple systems. These are all the roots; they lie in $L$ since they have even norm.

Consequently **no Weyl correction** to $A$ is needed in this marking. The actual $H^2$ polynomial is $(X-1)^4\Phi_3^3\Phi_{21}$, not the polynomial with fixed rank six in [Bell et al., Example 4.5](https://arxiv.org/pdf/2204.05100#page=16). The invariant lattice also equals that for $\tau^7$, of rank four and discriminant $3^3$: at 3 take $h$ and the ternary $3I_3$ from §2, and no other prime occurs by prime-order elementarity. For $\tau^3$ the rank is ten, discriminant $7^2$ (the odd rank-nine Gram determinant in (2) is $\det(D)^2\det Q=49$). By [AST, Thms. 0.1, 1.1, 2.1 and Table 3](https://arxiv.org/pdf/0903.3481), the two lattices are $U(3)\oplus A_2$ and $U(7)\oplus E_8(-1)$ with negative root signs. In particular $\tau^7$ fixes a genus-three curve and one point; $\tau^3$ fixes a rational curve and eight points. Compare [Brandhorst, Lemma 6.21(3)](https://arxiv.org/pdf/1604.08875#page=30) and [Bell et al., Tables 6–7](https://arxiv.org/pdf/2204.05100#page=14), case C(3,0,1).

Here is even the polarized equation, without presuming the classification of *unpolarized* pairs determines $h$. There is no isotropic class $E$ with $m=h\cdot E=1,2$: otherwise $2E/m-h/2$ belongs to $L^\vee$, has twice itself in $L$ and square $-1$, hence lies in $P$ by the unique order-two subgroup, contradicting (2). Thus $|h|$ is base point free and has four sections by [Huybrechts, Ch. 2, Prop. 3.1 and Cor. 3.15](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf#page=34). It cannot map two-to-one to a quadric: the moving pullbacks of ruling lines, taking closures off the vertex for a cone, would have degree two against $h$, and square zero by mobility, Hodge index and evenness. Hence the map is birational to a quartic. A general plane section has normalization of genus three, hence is smooth, so this hypersurface is normal and is the ADE contraction.

The genus-three fixed curve of $\tau^7$ avoids all three exceptional chains, which it permutes. Its image spans a pointwise fixed plane, so is a smooth plane quartic. Diagonalize the action with this plane $x_3=0$. The equation is $f_4(x_0,x_1,x_2)+x_0 x_3^3=0$ after choosing the nonzero linear coefficient as an eigen-coordinate (it cannot be a cone). Normalize the generator's weights to $(\zeta_7^{a_0},\zeta_7^{a_1},\zeta_7^{a_2},\zeta_3)$; the last cube-root sign follows from the two-form character of $\tau^7$. The plane action is nontrivial since a scalar there would give order at most three. Smoothness of $f_4$ requires an $x_i^3 x_j$ for every $i$, allowing $j=i$. Thus the set of plane weights is stable by $a\mapsto a_0-3a$ modulo seven. This has one fixed point and otherwise three-cycles, forcing the three distinct weights $(a_0,-2a_0,0)$ after permutation. The residue multiplier $\zeta_7^{-2a_0}\zeta_3=\zeta_{21}$ forces $a_0=1$. Enumerating degree-four monomials of weight one and scaling coordinates gives exactly
\[
 x_0^3x_1+x_1^3x_2+x_2^3x_0+x_0x_3^3=0,\qquad
 \tau=\operatorname{diag}(\zeta_7,\zeta_7^5,1,\zeta_3).
\]
This is [Bell et al., Example 4.6](https://arxiv.org/pdf/2204.05100#page=16) **with its three $A_2$ points resolved** on the smooth K3. Indeed the singular points have $x_0=x_1=0$, $x_2^3+x_3^3=0$, and are cycled. The four coordinate fixed points have tangent weight pairs $(4,18),(9,13),(7,15),(8,14)$ modulo 21. None is low, and the square has the same fixed points with no low pair either (that would require $(11,11)$ before squaring). For $k\ge3$ (1) gives bounds at least $1-1/k\ge2/3$, with equality for $k=3$ on its fixed curve on the smooth chart. The generic bound is $19/21$. Thus **$b_0=2/3$ exactly**, including divisors over the contracted points; for ramification three $b_0(3)=0$ by the same chart.

## 4. Row II at infinity: a short chamber test and the full support check

In the $B$-cyclic basis the period comes from $R(b)$, the active pair $\pm3/14$. Its rational Hodge span has rank six: the pair over $E$ is irreducible, and a rational vector pairing to zero with that simple active eigenline vanishes on its entire conjugate orbit. Although $\Phi_{14}$ occurs twice rationally, the other $E$-factor $R(t)$ is distinct. Thus primitive algebraic vectors are multiples of $R(b)$ in the cyclic model. The row of $G$ from $f/g$ is
\[
 (2,-1-t,0,-1+t+t^2,2+t,-1-2t-t^2,-t-t^2).
\]
The moving algebraic lattice of $B^{-4}$ is
\[
 K=\pi^{-1} k(B) O[B]_{<2}e_0,\qquad k=(X+1)R(0)R(b).
\]
Indeed no dyadic half is added: $g/(X+1)$ modulo two is not divisible by $k$, since $R(t)(1)\not\equiv0$. This lattice is even. Its two diagonal blocks are $H(-16-24t+30t^2)$ and the off-diagonal block is $H(-15-22t+27t^2)$, giving determinant $343$. **A root in $K$ would generate by its orbit a rank-six root lattice** (irreducible $\Phi_7$). Its determinant would be divisible by $7^3$, impossible for ADE of rank six. This proves the chamber criterion of §1 immediately, without classifying any other roots. The invariant rank on $H^2$ is ten.

For the exact double-cover calculation, the full system of contracted roots is $D_6$. In $P$ the two orthogonal $O$-lines
\[
 (1\pm B)(1+B)R(t)(B)R(b)(B)e_0/(2\pi)
\]
are permitted by the radical test. Each has trace form $H(t^2)$, so together they split off $I_6$ with basis from $\mathcal E$. They span the $\Phi_4$ part. Let $H'$ be the remaining rank-nine algebraic part in $P$, and $F'$ its $B^{-4}$-fixed lattice. With $Q_0=R(0)R(b)$, the $O$-basis of $H'$ is $\pi^{-1}Q_0(1,X,R(t)/2)$ evaluated at $B$; the last member generates $F'$. Its trace form $H(72-16t-31t^2)$ becomes
\[
 \begin{pmatrix}3&1&-1\\1&5&2\\-1&2&5\end{pmatrix}
\]
in the basis $(-1,-2,2),(-1,-1,1),(-2,-2,3)$. This excludes norms one and two by diagonal dominance (lower bound $x^2+2y^2+2z^2$, then check the axes).

A nonfixed vector of norm one or two in $H'$ would generate an orbit lattice $J'$ of rank six or seven. For norm one the distinct orbit vectors are orthonormal; for norm two this is a root lattice. In either case $v_7\det J'\le1$ by ADE. Rank six contradicts containment in $K$. In rank seven the orbit is a permuted basis. Its sum spans the fixed lattice, has square divisible by seven, and together with the sum-zero lattice has index seven. Hence the determinant valuation of the sum-zero lattice is at most two, again impossible inside $K$. Thus only $I_6$ contributes roots, precisely $D_6$ after imposing evenness.

For $B^{-2}$ the action on $D_6$ is $-1$, a Weyl element, so the residual order is seven, rank ten, multiplier $4/7$. The generator of the same group with multiplier $1/7$ has four isolated points of type $(2,6)$ by AST Table 3. The central trivalent component of $D_6$ is pointwise fixed (no nontrivial order-seven graph action, and three invariant nodes). Along its arms of lengths $1,1,3$ the isolated types, starting at the first free fixed point, are respectively $(1),(1),(1,2,3)$ in the AST type numbering: at each step the tangent exponent along the invariant rational curve changes sign between its endpoints and the two exponents sum to one modulo seven. Thus only three of the four type-one points are exceptional. An uncontracted one gives tangent weights $(1,3)$ for the actual fourth power, so (1) gives **$b_\infty(2)=0$**. For $x=s+w^2$ we obtain $d=1$ and $P_n=\max(0,1-n+2\lfloor2n/3\rfloor)$, hence $\kappa=1$.

## 5. Row I at zero and a valuation rule for contracted chains

Here the primitive algebraic space is the complement of $\Phi_4$ over $E$ (the active two-form and its conjugates fill that factor), of rational rank 15. Write $p_0=R(0)$ and $q_0=R(1)R(-b)$. In $P$ an $O$-basis is
\[
 \pi^{-1} p_0(A)(1,A,A^2,A^3,q_0(A)/2)e_0.
\]
The root system is $A_{15}$. Here is a small Gram certificate using the $A$-row from `ix-rigid-period.md` §5 (or `ix-hyper-params.md`). In this basis take three vectors with the following triples per coefficient:

```
r1   (1,0,-1)   (2,-1,-1)   (1,0,-1)   (0,0,0)   (-1,0,1)
r2   (-1,1,0)   (-3,1,2)    (0,1,0)    (1,0,0)   (0,-1,0)
r3   (-2,1,1)   (0,1,0)     (3,0,-1)   (2,0,-1)  (-1,-1,1)
```

For $s_1=r_1,s_2=Ar_2,s_3=-A^3r_3$ the identity is
\[
 [s_i,A^j s_l]=[7\mid j]+[i=l][3\mid j].
\]
For reproduction, reduce polynomial vectors modulo $f$, use $u=(2,-1-t,0,(1+t)^2,-2t-t^2,-2t-t^2,3t+2t^2)$ in $\sum_{i,j}x_i y_j u_{|i-j|}$ and trace after division by $\pi^2$. It suffices to check $j=0,\ldots,8$ since both sides obey the rational recurrence $(X^3-1)\Phi_7$ on the algebraic part. Equivalently the unshifted off-diagonal correlations $(12),(13),(23)$ are $[j=1],-[j=3],-[j=2]$ modulo seven and the diagonals are the displayed sums.

These are exactly the differences between a letter on a seven-cycle and one on each of three disjoint three-cycles, with all simultaneous translates. They generate $A_{15}$ by connectedness of the resulting graph on 16 letters. Since the containing integral lattice is odd (the last basis member has norm nine), it must be the index-four overlattice: the unique index-two extension in $A_{15}^\vee/A_{15}=\mathbf Z/16$ is even, its new coset having minimum $8(16-8)/16=4$ by the coordinate model. Its even kernel therefore has determinant four and no new roots.

Modulo Weyl, $-A$ acts by reversal of the chain (the unsigned permutation is Weyl), with order four on the whole cohomology. Its square fixes precisely NS of rank sixteen. The latter has discriminant four: $\langle h\rangle$ plus the even primitive algebraic kernel has determinant sixteen, and its primitive closure is 2-elementary by involution gluing. Index one fails elementarity, and index four would give an even unimodular lattice of signature $(1,15)$, impossible. Hence by [AST, Thm. 3.1](https://arxiv.org/pdf/0903.3481#page=10) the square fixes a genus-two curve and seven rational curves. On the 15-chain the fixed and nonfixed components for the square alternate (at a node the determinant is $-1$); thus exactly the seven even positions are fixed. The generator interchanges all but the middle of these, and exchanges the two neighboring nodes of the middle component, giving two fixed points on it. The generator cannot fix the genus-two curve pointwise: topological Lefschetz gives $2+1+1+0=4$ from $h$, chain reversal and the six-space of fourth roots, not $2-2=0$. There are no generator-fixed curves.

**Valuations at a contracted $A_n$ point, $n\ge2$.** On the residual chart one can write
\[
 xy=P(z,u),\qquad P(z,0)=z^{n+1},\qquad \eta=du\wedge dz\wedge dx/x
\]
with the actual volume frame a unit times $\eta$. The group scales $z,u$ and either scales $x,y$ or interchanges them up to constants; the interchange is precisely reversal of the chain. Here are details of the normal form. Lift central cotangent coordinates equivariantly by finite averaging and include $u$, giving a relative hypersurface (flatness lifts the single central relation, by Nakayama); take a semi-invariant equation by averaging. The rank-two quadratic factor on the central fibre has two linear factors preserved or exchanged, with the action on their lines detected by the two end components in the first blow-up. Choose a stable complementary $z$-line. Split off the nondegenerate $xy$ part equivariantly with parameters $z,u$: translate to the unique critical point in $x,y$, then write the quadratic remainder by the integrated Hessian. Relative to its constant nondegenerate matrix, the matrix square root near the identity gives an equivariant analytic change (the two semi-invariant matrices have the same character, so their ratio transforms by conjugation). Weierstrass preparation in $z$ and absorption of the unit, using its invariant square root on both factors, give the asserted form. On the central fibre the residue character is the $z$ character times $-1$ in the interchanging case, times $+1$ otherwise. The frame is a unit times the residue because the central ADE surface has trivial dualizing bundle with its nowhere zero crepant form, and base change lifts this generator. Compare [Katz–Morrison, type A deformation model](https://arxiv.org/pdf/alg-geom/9202002).

For a divisor over the quotient choose an extension upstairs, with ramification index $e$; divide upstairs orders by $e$ and call the resulting values $U,Z,X,Y$. For a proposed base pole $b$ per tensor power, it suffices that
\[
 (r-a-rb)U+Z\ge1.\tag{3}
\]
Indeed the coefficient upstairs is $u^{n(r-1-a-rb)}$, and $\eta=uz\,d\log u\wedge d\log z\wedge d\log x$ has order at least $e(U+Z)-1$, since the three logarithmic factors together have at most a simple pole. Descending subtracts $n(e-1)$ before dividing by $e$, proving (3). The fractional parts for eigenfunctions of weight $j$ are $jU\bmod1$ because their ratio to $u^j$ is invariant, and $rU$ is integral. This argument tests arbitrary divisorial valuations, not only rays on the unresolved central surface.

At zero $r=4,a=1$. Reversal gives $z$ weight $-1$, so $U+Z\ge1$ at the contracted point. This verifies (3) at $b=1/2$. At every smooth central point (1) allows $1/2$: no generator-fixed curve or low isolated point, and for $k\ge2$ the bound is at least $1-1/k$. The generic bound gives equality, **$b_0=1/2$**. For the square the generic bound is zero; the fourth power is Weyl.

## 6. Row I at infinity, including the doubled branch

The primitive algebraic part has rank nine, the complement of the $\Phi_{10}$ block (irreducible over $E$ by disjointness of conductors). Put $p_1=\Phi_{10}$. In $P$ its $O$-basis is $\pi^{-1}p_1(B)(1,B,R(c)(B)/2)e_0$. For a reproducible calculation, the $B$-row is
\[
 (2,1+t,(1+t)^2,1+3t+t^2,3t+2t^2,-1+2t+t^2,-1-t).
\]
The $O$-matrix before division by $\pi^2$ has diagonal $(d,d,5t+15t^2)$ with $d=4-2t+6t^2$, and upper off-diagonal $(-3+4t-5t^2,10t^2,-10t^2)$. The trace determinant is $125$. The vector $r=(3-2t^2)(1+B^5)e_0/\pi$ and its successive $B^2$-translates have Gram $2$ on the diagonal, $-1$ for cyclic neighbors modulo seven, zero otherwise. This gives $A_6$ on the moving six-space, primitive since its determinant seven is squarefree. Its orthogonal complement is $F$ of §2, with form $5H_0$ for an integral matrix $H_0$. There are no further roots: the extension of $A_6\oplus F$ has index seven. The squared projection to $F$ of an integral vector is in $(5/7)\mathbf Z$ (use membership in both $F^\vee$ and $\tfrac17F$, or $H_0 v\in\mathbf Z^3$ since the denominator divides seven). A nonzero $A_6^\vee$ projection has square at least $6/7$ and even numerator over seven. Thus both projections cannot be nonzero for norm two, and pure $F$ has norm divisible by five.

The order-seven part acts by a Weyl seven-cycle. The effective $\tau$ has order five and fixes the whole NS, rank ten and discriminant $5^3$: this is the odd part just calculated, with no other prime by elementarity. By [AST, Thm. 5.3, Table 2](https://arxiv.org/pdf/0903.3481#page=13), $\sigma=\tau^2$ with multiplier $1/5$ fixes exactly one rational curve and seven isolated points, five of type $(2,4)$ and two of type $(3,3)$.

In the doubled residual chart $u^5=T$ the central equation is $xy=z^7$ and the weights of $(u,z,x,y)$ are $(1,1,i,2-i)$. Label $E_j$ by $\operatorname{ord}_{E_j}x=j$, $1\le j\le6$. Its rational parameter $x/z^j$ has weight $i-j$, so it is pointwise fixed exactly when $j\equiv i\pmod5$. For $i=1$ this gives **two** fixed curves. For $i=0,2$ it gives one plus a fixed axis outside the singular point. Hence **$\{i,2-i\}=\{3,4\}$**. This proves the fixed curve is contracted, and rules out the candidate equal-weight valuation. On the two arms of lengths two and three the five exceptional isolated types are $1,2$ and $1,2,1$; two type-one points remain in the smooth locus. In the original, undoubled chart $\tau=\sigma^3$ they have weights $(1,2)$ modulo five, forcing $b_\infty(1)=0$ for multiplier $3/5$.

### The missing smoothing coefficient is nonzero

In the doubled chart $P(z,u)$ is semi-invariant of weight two. Besides $z^7$, it could have total-degree-two terms. By taking the monic polynomial depressed (translate $z$ by the weight-one coefficient of $z^6$ divided by seven), the only potential such terms are $u^2$ and $uz$; **the latter must also be addressed**. The following period argument determines the initial Newton orders without assuming the smoothing.

On the **original signed** orbicurve of orders $(84,2,35)$ let $P_{\rm per}$ be a local period frame of the seven-dimensional active constituent. Its Wronskian $\det(P_{\rm per},P_{\rm per}',\ldots,P_{\rm per}^{(6)})$ is a nonzero holomorphic orbifold section of $\det V\otimes(F^2)^{-7}\otimes K_{\rm orb}^{21}$. Indeed a frame change and a coordinate change act triangularly with the stated determinants; holomorphy is on the smooth uniformizing discs, and identically zero would imply linear dependence of the analytic component functions, contradicting irreducibility of their span. Its degree is
\[
 21(1/2-1/84-1/35)-7(3/20)=43/5.
\]
For monodromy fraction $\lambda$ a frame normalized equivariantly has that component's leading degree congruent to $r(\alpha-\lambda)\bmod r$, since the marked period transforms by inverse parallel transport. At the two simple-spectrum endpoints the sums of $\{\alpha-\lambda\}$ are $9/4,11/5$, respectively (common sign shifts cancel). Subtracting $21/r$ for the derivatives gives forced Wronskian orders $2,8/5$ downstairs. At 1, six even and one odd components have distinct adapted leading degrees at least $0,2,4,6,8,10$ and $1$, giving $(31-21)/2=5$. These three bounds sum to $43/5$, so there is no excess anywhere. In particular the active order-seven component at infinity of exponent $1/10-1/14=1/35$ is nonzero in that very degree. After doubling, write $u=v^7$; on the $v$-disc **every root period has exact order two**: the first component is nonzero, the $A_6$ moving space is rationally irreducible under the seven-cycle, and every nonzero rational vector pairs nontrivially with that simple eigenline. All other component degrees on this root space are larger.

To translate to the depressed monic polynomial, take the seven distinct local roots $z_j$ on a punctured sector (nearby surfaces smooth). Between any two choose an embedded arc avoiding the others, with the vanishing circle $|x|=|y|$ over it. This gives a matching sphere: at simple roots the circle caps smoothly, and it is Lagrangian for the Euclidean Kähler form since the two circle angles have opposite variations and equal radii. Its square is $-2$ by the normal bundle $JTS^2$ with reversed orientation. It pairs to zero with $h$ by local triviality of the polarizing bundle, and its limiting period is zero. More explicitly, for the unit multiple $H(x,y,z,u)\,dz\wedge dx/x$ integration around the circle retains the equal $x,y$ powers, giving a unit $\widetilde H(z,u)=\sum H_{kk}(z,u)P(z,u)^k$. Hence the integral is $2\pi i$ times the difference of a primitive in $z$ of that unit at the two roots. This is the root difference times a nonvanishing analytic factor. The spheres can be continued on a small sector; their classes are thus roots of the limiting lattice and the estimate applies to every pair. It follows that all differences have order two in $v$. As the roots sum to zero, each is $O(v^2)$. The coefficient of $z$ is therefore $O(v^{12})$, ruling out $uz$. At most one root could have order greater than two; in fact none does: $P$ now has only $u^2$ as a possible term of total degree less than seven. If its coefficient vanished, all roots would be $O(u)$ by substituting $z=uZ$ in the monic polynomial and bounding the roots of the resulting monic polynomial with bounded coefficients, a contradiction. Consequently
\[
 P(z,u)=c_* u^2+\text{terms of total degree at least seven},\qquad c_*\ne0.
\]

### Exact correction

Take weights $(1,1,3,4)$ on $(u,z,x,y)$. For $b=1/2$ we need $\tfrac32 U+Z\ge1$ in (3). Since $Z\equiv U\bmod1$, this holds for $U\ge2/5$. If $U=1/5$, then $X+Y\ge7/5$, whereas $P(z,u)$ has value $2/5$ by the nonzero coefficient, impossible. At smooth points the absence of fixed curves there and (1) give the same lower bound. For the matching upper bound use the chart with coordinates $x,\ U'=u/x^2,\ Z'=z/x^2$ on the modification, solving $y=P(x^2 Z',x^2 U')/x$ holomorphically. It is birational off $x=0$ and has invariant coordinates $S=x^5,U',Z'$ on the quotient. Now $T=S^2(U')^5$, and the upper generator is a unit times $u^3\eta$, of order one along $S=0$ since $u^3\eta$ is a unit there generically times $x^{10}d\log x\wedge dU'\wedge dZ'$. Thus **$b_\infty(2)=1/2$**.

In particular the alternative pullback $x=t^2$ followed by $w^2=1/t-s$ has a pure Weyl point over zero, two doubled endpoints over infinity and $d=1$, but $\sum b=1$: divisible even plurigenera are one, so it is not uniruled. The ordinary moving double pullback of signed I ramified at infinity has $d=1$ and $\sum b=3/2$. Neither negative result affects the quintic construction of §1.

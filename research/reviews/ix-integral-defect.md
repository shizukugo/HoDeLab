# IX.80d · Integral return: reductions at 2 and 13

The symbol criteria and scope of the kernel obstruction are separate from the unconditional rational result. Neither unresolved integral class is shown nonalgebraic.
Work with the explicit marking, the rank-two fibre with the integral fourth class, and the Picard-one degree-two surface of IX.79a §§3–5, IX.80a §§1–5 and IX.80b. No statement here is for the central elliptic K3. Write $A=\mathcal O_E=\mathbf Z[b]$, $b'=1+3b-b^2$, $D=b^2-9b$, and write $H$ for the integral Hodge order on $T(S)$, $H_{\rm alg}$ for the image of ordinary integral cycles on $S^2$ there. Products of actions are compositions of correspondences. The explicit calculations give
\[
 H=\mathbf Z+\mathbf Z(2D)+\mathbf Z(26b),\qquad
 H_*:=\mathbf Z+\mathbf Z(52b)+\mathbf Z(26b')\subseteq H_{\rm alg}.
\]
In coordinates $(2D,26b)$ modulo scalars the last two generators have columns $(0,2),(-13,-6)$, so in fact $H_*=\mathbf Z+\mathbf Z(26D)+\mathbf Z(52b)$. Thus the two separate questions are exactly whether $2D$ and $26b$ are algebraic; the quotient is a direct sum of a possible order-13 defect on the former and a possible order-two defect on the latter. No extra restriction comes from multiplication: this follows locally from $H_*\otimes\mathbf Z_{13}=\mathbf Z_{13}+13A_{13}$ and $H_*\otimes\mathbf Z_2=\mathbf Z_2+2\mathbf Z_2(b^2+b)+4A_2$, both rings. Either primary summand of the quotient can be added without changing the other. This does not prove either defect nonzero.

**Audit of the input calculation.** The notation refers to `reviews/ix-section-placement-ref.md`, `reviews/ix-isotropic-return-audit.md` and `research/proofs/ix-integral-return.md`. I find no discrepancy in the explicit order or the conjugate formula. Indeed $Ce=l+4e$, so $(Ce,e)=26$ and $(C^2e,e)=(Ce,Ce)=26\cdot9$. The parity identity $Cs\equiv(e,s)\delta/2\bmod L$ gives integral first and second *paired* terms for the $e^\perp$ tests: use $(Cs,Cs')$ for the second. Projecting off the marked plane therefore contributes exactly $-d_sd_{s'}/26$ and $-9d_sd_{s'}/26$, respectively. At 13 the gluing test reduces to $u+9w=0$ on $ub+wb^2$ since the two roots on the plane are $10,12$; at two $\mathbf F_8$ has no proper intermediate field. This accounts for the two conditions in the order, not just a necessary denominator. For the actual kernels, the rank term comes from $-u_1u_1J_M$ and the mixed term from $+u_2u_2J_M$ in IX.80a §4: the cohomological dual has opposite signs in these two codimensions. Consequently the descending $-c_2$ for the opposite pair acts by $-26g^2+26qg$ for $g=b+2$. After adding $(7-q)52b/2+26(5-2q)$ this is exactly $26(1+3b-b^2)$. Below we recover the required oddness of $q$ and the stronger half-glue of the next kernel. The only assumptions on the family are those in the cited notes, in particular the full rank-21 transcendental space and the actual integral $J_M$. No algebraicity statement is inferred from the lattice test alone.

**Main new conclusions.** The known order is sharp for the kernel operations specified below. For the actual defect there is a two-symbol finite lifting test, with a common-slot quaternion description at two; the two finite lifts are not decided here. The degree-four integral Hodge conjecture holds on the indicated minimal-index splitting bundles, and the defect of $S^{[2]}$ identifies with precisely the possible 13-part on $S^2$. The period-index calculation also gives all prime-order indices for these classes on the Hilbert square and an index-sixteen jump at every order-four lift.

## Sharp obstruction for universal integral Chern polynomials

Here common-line invariance for Chern polynomials means total scalar weight zero **over the integers**, not merely modulo the period. The separate kernel-operations argument below treats finite-character cancellation as well.

Not just the two examples: **all common-line-invariant integral Chern polynomials of codimension two on any tuple of kernels of weights $(-1,1)$ give exactly $H_*$ on $T$**, allowing also ordinary divisors, scalar diagonals and compositions. Here the precise operation is evaluating on the topological untwistings, with invariance a formal polynomial identity under tensoring every kernel by the same line. This includes arbitrary integral weight-zero tensor/dual/Schur constructions with those inputs followed by ordinary second Chern classes. It is a bound on that method, not a lower bound for the full defect.

Indeed, write $g=b+2$. A kernel $K_i$ of these weights has integral Mukai endomorphism $F_i$ in the twisted lattice (IX.80b §4, whose argument works unchanged with $K_i$ in place of $R$). Its action on the orthogonal of $N$ is $f_i=a_i+u_i g+w_i g^2$ with integral coefficients: it preserves the integral transcendental lattice, so is integral over $\mathbf Z$, and $\mathcal O_E=\mathbf Z[g]$. Here $f_i$ is also the mixed character action after removing the twisting exponential, not in general that of the raw topological $\operatorname{ch}_2$. Write $r_i=26s_i$ for its rank. Then
\[
                        s_i\equiv-u_i-13w_i\bmod26 .
\]
To see both divisibility and congruence, $F_i-a_iI-u_iF_R-w_iF_P$ kills the transcendental space. Applied to $e$ its value therefore belongs to $26N$, by applying it to the integral witness $s$ with $s-e/26$ transcendental. Pairing with $-e$ gives zero modulo $26^2$ since $(N,e)\subset26\mathbf Z$; use the ranks $0,-26,26q$ of the three transforms and $q\equiv-13\bmod26$ proved below.

Use $x_i=c_1(K_i)$ as formal variables. Disregarding terms involving fixed ordinary divisors, write a polynomial as
\[
          \sum_i(A_i c_2(K_i)+B_i x_i^2)+\sum_{i<j}D_{ij} x_i x_j .
\]
Set $D_{ij}=D_{ji}$ for $i>j$, $D_{ii}=0$. Invariance under the line shift of first class $z$ gives, by extracting $zx_i$,
\[
     A_i(r_i-1)+2B_i r_i+\sum_jD_{ij}r_j=0.
\]
Thus $26\mid A_i$ and, writing $A_i=26a'_i$, one has $a'_i\equiv\sum_jD_{ij}s_j\bmod2$. Multiplication by $s_i$ and summation give $\sum_i a'_i s_i\equiv0\bmod2$. Invariance permits computing after the common rational shift removing the twisting exponential; then all first classes are divisor classes and $c_2(K_i)$ acts by $-f_i$. The mixed action is consequently in $26\mathcal O_E$ with the two nonscalar coefficients, after division by 26, equal modulo two. This gives exactly the asserted containment, including for negative virtual ranks by the same universal identities. Restricting to actual bundles would give the same bound, since joint resolutions use the same weights. Conversely the formulas for $c_2(R^\vee\otimes R)$ and $c_2(R^\vee\otimes P)$ are invariant of this form and, with the diagonal, attain $H_*$. Closure under composition was checked above.

### Changing the twist does not remove this obstruction at its bad primes

In fact allow an arbitrary **fixed pair** of twists $\chi_1,\chi_2\in\operatorname{Br}(S)$ as source and target, not necessarily equal, for the whole tuple. If at least one has order divisible by $p\in\{2,13\}$, the same common-line-invariant construction cannot fill the missing $p$-direction. No maximal-order assumption on either twisted lattice is needed.

Identify all rational transcendental spaces by the appropriate exponential in the Mukai lattice. Their integral lattices inside $T_0=T(S)$ are $T_i=\ker(\chi_i:T_0\to\mathbf Q/\mathbf Z)$, since the extra coordinate of $x$ is its pairing with a rational lift of $\chi_i$. Thus $T_0/T_i$ is cyclic. Write $T$ for the old common kernel in IX.79a, so $T$ is $A$-stable of $A$-rank seven, and $T_0/T$ is cyclic of order 26. Each mixed transform acts by an $f_i\in E$ by the field assertion, taking $T_1$ into $T_2$; its adjoint acts by the same scalar in the reverse direction. These $f_i$ are still in $A$. Indeed fix a rational prime $\ell$ and one local factor of $A_\ell$ with uniformizer $\varpi$. In that factor $T_\ell$ is free of rank seven over the valuation ring. If the scalar had negative valuation there, on that summand $M$ of $T_\ell$ consider $M\cap(T_1)_\ell$. Its quotient in $M$ is cyclic over $\mathbf Z_\ell$. Its image modulo $\varpi M$ therefore has $\mathbf F_\ell$-dimension at least six. Negative valuation would send this intersection into $(T_0)_\ell$ with image modulo $T_\ell$ of dimension at least six in the following precise sense: the kernel modulo $T_\ell$ is contained in $\varpi M$, so its quotient surjects onto the image just computed. This contradicts cyclicity of $(T_0)_\ell/T_\ell$. Hence all valuations are nonnegative.

Every $r_i$ is divisible by the order of either twist, by restriction to slices and the determinant. If 13 occurs, the line-invariance equations force $13\mid A_i$, excluding the missing 13-direction. Similarly at two, if a twist has order divisible by four then $4\mid A_i$; if the largest two-part is two then $2\mid A_i$. In the latter case if all $f_i$ reduce to $\mathbf F_2\subset A/2$ we are done. Otherwise choose a nonscalar residue $f$. The set of $x\in(T_0)_2$ with $fx\in(T_0)_2$ is exactly $T_2^{\rm old}:=T\otimes\mathbf Z_2$. Indeed it contains $T_2^{\rm old}$ of index two and cannot be all: $f$ generates $A_2$ by reduction to $\mathbf F_8$ and Nakayama, whereas $b$ does not preserve $(T_0)_2$. Applying this to the transform and its adjoint forces both $(T_i)_2=T_2^{\rm old}$, hence both two-primary characters equal the original character. At two the two twisted lattices with their rational marked transcendental spaces can therefore be carried to the original one by integral $2$-adic exponential shifts fixing $e$. In detail, the difference of the $B$-fields has integral pairings on $(T_0)_2$; extend the functional to the whole primitive K3 embedding and represent by an integral class using unimodularity. The remaining rational multiple of $h$ does not change the marked transcendental inclusion. Exponentiating the integral class is integral by evenness. After these changes of basis the old witness computation applies over $\mathbf Z_2$ (the rational marked algebraic complements go to one another as well), so $r_i/2\equiv u_i+w_i\bmod2$. The same symmetric-matrix argument excludes $26b$ modulo the known order. This proves the assertion for an arbitrary pair of twists at the primes indicated.

A useful uniqueness consequence: if $T_\chi=\ker\chi$ is $A$-stable, the two-primary part of $\chi$ is **necessarily exactly the original character of order two**. In fact $T_{\chi,2}\subset T_2^{\rm old}$ as above. If $2^a=[(T_0)_2:T_{\chi,2}]$, its discriminant module has order $2^{1+2a}$ and contains the cyclic subgroup $(T_0)_2/T_{\chi,2}$ of order $2^a$. It is a module over the unramified cubic integer ring, by self-adjointness. A module containing an element of order $2^a$ has order at least $2^{3a}$, by taking its cyclic module over that ring. Hence $a\le1$ and equality is forced. At 13 the order must at least be divisible by 13, and the order-13 quotient character is unique up to a unit: the same test with $b$ gives $T_{\chi,13}\subset T_{13}^{\rm old}$ of index 13 in $(T_0)_{13}$ for the latter lattice. Its quotient of order 13 must be the unique such quotient of the given cyclic group.

### Closure under exterior powers and arbitrary intervening convolutions

There is a stronger obstruction for actual kernel formulas, which does **not** assume formal invariance under line shifts. Use arbitrary fixed Kummer gerbes on each copy of $S$, with source and target weights viewed by their Brauer characters (combine gerbes on products as necessary). Allow finite sums and differences of the same weight, transposes, duals, tensor products, exterior powers of virtual classes, and convolution with cancelling middle weights. Weight-zero descent is allowed throughout. The mixed action $f$ is computed by the unshifted rational character on the finite gerbes, as in IX.80a; it is unchanged if a trivial Brauer weight is removed by a line. Call a character zero at $p$ if its $p$-primary component vanishes.

* At two, **even starting with every kernel having at least one character nonzero at two**, and arbitrary other kernels whose two characters are zero at two and whose actions belong to $H_{*,2}=H_*\otimes\mathbf Z_2$, every output with both characters zero at two still acts in $H_{*,2}$.
* At 13, start with every kernel with **both** characters nonzero at 13, arbitrary kernels with both zero at 13 and scalar action modulo $13A_{13}$, and kernels with exactly one zero character at 13 whose action vanishes modulo $13A_{13}$. The latter two properties persist under all the operations.

In particular, starting with $R$, twisted and ordinary identities, external products of twisted classes on the factors, and ordinary scalar correspondences, no such word improves the known subgroup. This includes symmetric or exterior descent through a nonzero multiple of the period, where a formal line-invariance requirement alone would not suffice. Conversely the two cycles of IX.80b and IX.80a show sharpness. The obstruction concerns the indicated operations, not the extraction of arbitrary direct summands or arbitrary cycles.

Here is a proof. In the rational character convention all first classes are rational divisors. Thus the mixed action of a tensor product is $r_1 f_2+r_2 f_1$, and for $\lambda^m$, $m\ge1$, it is
\[
                         \binom{r-2}{m-1}f .
\]
Indeed the splitting-principle character series is $\prod_i(1+z e^{x_i})$, with inverses for negatively occurring roots. Modulo first-class products the coefficient on $\operatorname{ch}_2$ is $z(1+z)^{r-2}$ by logarithmic expansion. Convolution multiplies $f$'s, by the same middle-leg argument as in IX.80a §4, and neither transposition nor dual changes the scalar. All mixed actions are integral in $A$ by the cyclic-lattice argument above.

At two, a kernel with exactly one character zero at two has $f\in2A_2$: a nonscalar residue is excluded by the two-lattice test, and a nonzero scalar residue would give a unit mapping $(T_0)_2$ into a proper sublattice in one direction, impossible by the determinant (use the adjoint if necessary). Thus a convolution between two zero end characters through a nonzero middle character gives $4A_2$; otherwise use the ring property. For tensor product giving two zero end characters, either both inputs have zero end characters or the pairs of two-primary characters are opposite. In the latter case the ranks are even. If some character has order divisible by four, both ranks are multiples of four. Otherwise the two pairs coincide at two. If all actions reduce to scalars the claim follows, and if one is nonscalar the two pairs are the original two-primary characters, so $r_i/2\equiv u_i+w_i\bmod2$. For the tensor action this gives the required equality of the nonscalar coefficients after division by two.

For exterior powers which turn a nonzero pair into a zero pair, $m,r$ are even. Then
\[
 \binom{r-2}{m-1}=\frac{r-2}{m-1}\binom{r-3}{m-2}
\]
is even, and divisible by four if $r\equiv2\bmod4$. If $4\mid r,m$ it is also divisible by four: $r-3\equiv1\bmod4$, $m-2\equiv2\bmod4$, so the last binomial is even by expanding $(1+z)^{r-3}$ over $\mathbf F_2$, also for negative exponents. In the only remaining case $4\mid r$ and the largest two-primary order is two. Either $f$ is scalar modulo two or the rank congruence gives $u+w\equiv0\bmod2$. Multiplication by the even binomial suffices in both cases. This proves the first assertion.

At 13 the three types of pairs are preserved by convolution in the claimed sense: a path between unlike end types uses at least one mixed arrow, and a path between two zero end types either uses a mixed arrow or stays among zero types. For tensoring, if both inputs have a nonzero character their ranks are multiples of 13, so the resulting action vanishes modulo 13; if just one does, use the tensor formula and the type of that input. A newly zero component from an exterior power of a nonzero component requires $13\mid m,r$; then the binomial is divisible by 13 because the residue of $r-2$ modulo 13 is 11 whereas that of $m-1$ is 12. This proves the second assertion.

Conversely a single algebraic kernel with exactly one zero character at 13 and $f\notin13A_{13}$ would settle the order-13 question. In the direction from the zero character, $f(T_0)_{13}$ lies in a proper sublattice of $(T_0)_{13}$. Thus $f$ preserves $(T_0)_{13}$, its residues at 10 and 12 coincide, and it is not a local unit. Since $A/13=\mathbf F_{13}^3$, $f^2$ has at least one zero and at least one nonzero component. Compose with the adjoint (transposed dual) to get $f^2$ at the zero-character end. To remove any remaining prime-to-13 twist there, tensor on each external leg by a bundle of opposite weight and rank prime to 13. Such bundles on a K3 are supplied by IX.80a §1 for a lift of the appropriate prime-to-13 order, changing equivalent gerbes by lines if necessary. The resulting ordinary mixed action is a unit multiple of $f^2$ modulo 13 and hence nonscalar, which generates the missing 13-quotient.

### Moving through a rationally isometric K3 partner

There is also a dyadic restriction requiring no kernel formalism. Give the transcendental lattice $T'$ of another projective K3 a rational marking by a Hodge isometry with $T_{0,\mathbf Q}$. If $T'_2\ne(T_0)_2$ as marked lattices, **every composite of two integral Hodge correspondences $S\to S'\to S$ acts in $4A_2$**. Thus even arbitrary integral algebraic legs through such a partner cannot remove the two-primary defect.

Indeed the first leg restricts to $f\in E$ with $fT_0\subset T'$ and $fT'\subset T_0$ by the integral transpose and self-adjointness. Thus $f^2$ belongs to the integral Hodge order of $T_0$. It follows that $f\in A_2$, and its residue has square in $\mathbf F_2$, hence lies in $\mathbf F_2$ as well. If that residue is nonzero, $f$ preserves $(T_0)_2$ by the exact dyadic order $\mathbf Z_2+2A_2$, and is invertible on it by its unit determinant. The two inclusions then force $T'_2=(T_0)_2$. Otherwise $f\in2A_2$. The identical argument applies to the second leg, proving the claim. In particular a via-partner proof using a rational Hodge isometry and integral legs must preserve the marked lattice at two. The other null $2l-e$ in IX.79a has the *same* dyadic lattice, since $(2l-e)/2\equiv e/2\bmod M$; it is not excluded by this last argument.

## A rank-zero reduction with no first Chern ambiguity

Write $R,P=R\star R$ as in IX.80a §4 and $q=\operatorname{rk}(P)/26$. Put $W=P+qR$ as an integral virtual twisted kernel of weights $(-1,1)$. Its rank is zero and its action in the normalized character convention is
\[
 (b+2)^2+q(b+2)=D+(13+q)b+4+2q.
\]
Here $q\equiv-13\bmod26$: writing $e$ for the point vector, the two images of $e$ by $F_R$ and its adjoint are $l+6e\bmod26N$, with $N=\langle e,l\rangle\perp\mathbf Zv$, and $(l+6e,N)\subset26\mathbf Z$. Thus $26q\equiv-(l+6e)^2=-338\bmod676$. This uses *the adjoint*, not an unstated symmetry of the chosen perfect complex.

There is an **exact half-glue** in the determinant. Put $G=C+2I$, and choose $s\in L$ with $((s,e),(s,l))=(0,1)$ as in IX.80b. Then $Gs\in L$ and $(Gs,e)=(s,l+6e)=1$. Hence $G^2s\equiv\delta/2\bmod L$. Since $s-e/26$ is transcendental and $(\delta+v)/2\in\widetilde L$,
\[
 (F_Pe-G^2e)/26=F_Ps-G^2s\equiv v/2\pmod{\widetilde L}.
\]
The left hand side is rational algebraic. Thus $F_Pe-G^2e\in13v+26N$, likewise for the adjoint. The corresponding difference for $R$ lies in $26N$. Since $G$ preserves the rational plane $\langle e,l\rangle$, both $F_We$ and $F_W^\dagger e$ have $v$ coefficient $13\bmod26$. The determinant descends since the rank is zero, and $\operatorname{Pic}(S^2)=\mathbf Zh_1\oplus\mathbf Zh_2$. The restrictions to $\{p\}\times S$ and $S\times\{p\}$ give those coefficients as first Chern components, the latter up to a harmless dual sign: the first is evaluation at the point and the adjoint is the transposed dual transform by the Mukai pairing. Here $v=(0,h,0)$ and the remaining rank-zero algebraic direction is $e$; topological untwisting does not affect first classes in rank zero. Therefore
\[
                 c_1(W)\equiv13(h_1+h_2)\pmod{26\operatorname{Pic}(S^2)}.
\]
If $c_1(2W)=26D_1$, set
\[
 W_0=2W+R\otimes(\mathcal O(D_1)-\mathcal O).
\]
The added class has rank zero, first class $-26D_1$ and no mixed transcendental term. Consequently the usual topological untwisting has $\operatorname{ch}_2(W_{0,\mathrm{top}})=-c_2(W_{0,\mathrm{top}})$ integral, independent of the topological trivialization and rational Hodge (the exponential correction vanishes in codimension two). Its action is $2D+2(13+q)b+8+4q$, hence exactly the missing order-13 generator modulo $H_*$. This is **not** yet descent of the twisted class in algebraic Chow.

For the other prime use the rank-26 weight-one bundle $A_s$ with trivial determinant of IX.80a §1, and put $E=A_{s,1}^{\vee}\boxtimes A_{s,2}$ (external product). Then $26R+E$ has rank zero and $c_1$ divisible by 26: the determinant of $R$ already descends by its weights and rank. Correct as above by $R\otimes(\mathcal O(D_2)-\mathcal O)$ with $26D_2=c_1(26R+E)$. This gives a second rank-zero determinant-trivial integral twisted class $W_2$ whose ordinary topologically untwisted $-c_2$ acts by $26b+52$. The external product has no mixed transcendental character even in the normalized convention.

## Exact index and integral Hodge theorem on the splitting bundle

Put $X=S\times S$, $\eta=\alpha_2-\alpha_1\in\operatorname{Br}(X)$ for the twist of $R$ in the chosen weight convention. The order is 26 by restriction to a slice and IX.79a §4. The generic index is exactly 26: it is a multiple of the period by injectivity into the function field, and divides the virtual rank $-26$. In fact a twisted vector bundle of rank 26 exists on **all** of $X$. Write $-R=[E_1]-[E_0]$ in twisted vector bundles of the specified weights. Such resolutions exist: the bundle $E$ generates after tensoring by pullbacks from $X$, using surjections from twists of trivial bundles onto the weight-zero coherent $\mathcal Hom(E,-)$ and evaluation; the resolution terminates with a locally free syzygy by smoothness, checked étale locally. For $n$ large the ordinary bundle $\mathcal Hom(E_0,E_1)(n)$ is globally generated. A general homomorphism $E_0(-n)\to E_1$ has full rank everywhere by incidence, since the bad matrices in each fibre have codimension 27 greater than 4. Its cokernel has rank 26 (we need not keep the same $K$-class). Call this bundle $B_0$.

**Theorem.** For $\pi:V\to X$ the Severi–Brauer bundle of lines in $B_0$, the integral Hodge conjecture in degree four holds on $V$. In particular the two unresolved integral classes on $X$ both become algebraic on the same smooth projective splitting space of relative dimension 25. The same argument works for the bundle of lines in any locally free sheaf of these weights.

First, on the gerbe over $V$ the dual tautological line $L_1=\mathcal O(1)$ has inverse weights. Hence $L_1\otimes\pi^*W_i$ for $i=0,2$ descend to honest ordinary perfect classes. After topological untwisting they differ from the topological pullbacks only by tensoring with an ordinary line. Rank and first class zero imply that $-c_2$ is unchanged. Thus $\pi^*$ of every integral degree-four Hodge class on $X$ is algebraic: IX.80b and the two classes cover the restriction to $T$, with the kernel generated by products of divisors and point classes as in IX.80b §5.

Write $H=c_1(L_1^{26})/26$ (the power descends) and let $\xi$ be the integral topological hyperplane class after untwisting $B_0$. Thus $H=\xi+\pi^*B$ with $B=\pm(B_{{\rm tw},2}-B_{{\rm tw},1})$, up to an integral class if one changes the trivialization; choose the indicated untwisting. In particular $B$ has order 26 modulo rational divisor classes and integral classes. Integral Leray–Hirsch holds with $\xi$, and rational Hodge Leray–Hirsch with $H$. Suppressing pullbacks, write any integral Hodge class of degree four uniquely as
\[
                        a+dH+cH^2
\]
with $a,d$ rational Hodge classes on $X$ and $c\in\mathbf Z$. Integrality of $d+2cB$ gives $26\mid2c$. Conversely, to remove the $c$ term it suffices to realize the leading coefficient 13. The descending class $L_1\otimes\pi^*R$ has $c_2$ with leading coefficient $\binom{-26}{2}=351$, and $(26H)^2$ is algebraic with coefficient 676. Their gcd is 13 ($2\cdot351-676=26$, $351-13\cdot26=13$). Subtract algebraic classes to arrange $c=0$.

Now $d=m h_1+n h_2$ is integral, and $a+dB$ is integral. Pair the latter with $h_1 t_2$ and $t_1 h_2$ for $t\in T(S)$ with $(y,t)\equiv1\bmod26$ as in IX.80a §5. The $a$ contributions vanish by Hodge orthogonality. This gives $13\mid m,n$. The middle component of $a$ is symmetric under swapping factors, since the rational Hodge endomorphisms of $T(S)$ are self-adjoint and the algebraic line is orthogonal. Subtracting the swapped integral class therefore shows that the mixed term of $dB-(dB)^{\rm swap}$ is integral. Pair with $u_1t_2$, where $(h,u)=1$ in the unimodular K3 lattice: this gives $26\mid m+n$. Thus modulo 26 the pair is either $(0,0)$ or $(13,13)$. The second possibility is removed by $-c_2((L_1\otimes\pi^*W)_{\rm desc})$: its rank is zero and the coefficient of $H$ is $c_1(W)$ by the product formula for $\operatorname{ch}_2$ (the first Chern square has no $H$ term), exactly the half-glue computed above. Remaining multiples of $26Hh_i$ are algebraic. What remains is a pullback with integral base class by Leray–Hirsch, already treated. This proves the theorem.

## A period-index jump: all order-four lifts have index sixteen on the product

On this particular $X=S^2$ take any two nonzero $p$-primary Brauer classes $\chi_1,\chi_2$ on $S$ of orders $p^a,p^b$ respectively, and consider the exterior difference $\theta=\chi_{2,2}-\chi_{1,1}$ on $X$. Then:

* If $p\notin\{2,13\}$, the index of $\theta$ is $p^{a+b}$.
* At two it is $2^{a+b}$ **except** for the single pair $\chi_1=\chi_2=13\alpha$, when it is two. In particular every pair of order-four lifts of the exceptional characters gives index sixteen, not four or eight.
* At 13 it is either $13^{a+b}$ or $13^{a+b-1}$; the smaller value requires the order-13 character of each cyclic group to lie on the original line spanned by $2\alpha$. When $a=b=1$ this condition is sufficient, by the pencil construction below.

Here index means the index over the function field; if one factor is zero the order and index agree simply by restriction and the surface bound. For the upper bounds use external products of bundles of the indicated ranks as in IX.80a §1 on the respective Kummer lifts ([Yoshioka, Theorem 3.14](https://arxiv.org/html/math/0411538v2#S3.Thmthm14), taking the gerbe of special-linear lifts). To bound the generic index below it suffices to bound the rank of all virtual twisted classes on $X$: a generic simple module extends to a coherent twisted sheaf, by extending the module under an Azumaya presentation (take a coherent lattice and its span under the finite locally free algebra), and has a twisted locally free resolution as above.

Use the integral transform to the second twisted Mukai lattice from the first, with restrictions $f:T_1\to T_2$ and $f:T_2\to T_1$ for it and its adjoint. By the cyclic-lattice argument $f\in A$. Let $B_1,B_2$ be the corresponding rational lifts and $r$ the kernel rank. The mixed part of its topological $\operatorname{ch}_2$ paired with $t,t'\in T_0$ gives
\[
                 (ft,t')-r(B_1,t)(B_2,t')\in\mathbf Z .
\]
Indeed the character has correction $\exp(-B_1+B_2)$ on the respective factors, the rational divisor terms vanish in this pairing and the integral K3 lattices are even. We may choose $t,t'$ so that the two pairings have exact denominators $p^a,p^b$ locally. The first term is integral away from $2,13$, and at worst has denominator $p$ at either of those primes, by IX.79a (3) or the projection calculation in IX.80b. Hence $p^{a+b}$ divides $r$ in the first case, and $p^{a+b-1}$ in the second. If the maximum bound fails, $f$ must be nonintegral on $(T_0)_p$. In that case the set of vectors of $(T_0)_p$ mapped into $(T_0)_p$ is exactly the original sublattice $T\otimes\mathbf Z_p$, since it contains this index-$p$ lattice and is proper. Both $(T_i)_p$ lie in that lattice by the adjoint condition. This proves the order-$p$ line requirement.

At two, such an $f$ necessarily has nonscalar residue in $\mathbf F_8$, and so does $f^2$. But $f^2$ preserves each $(T_i)_2$, again by the adjoint condition. Nakayama gives full $A_2$ stability of both lattices. The discriminant-module argument above forces $a=b=1$, and uniqueness of the order-two character leaves exactly the exceptional pair. Its index is two by the primary decomposition of the already constructed degree-26 algebra. This proves all the bounds. In particular, trying to lift the exceptional common-slot quaternions below by unramified degree-four common-slot algebras cannot give an unramified lift of the symbol: a common cyclic slot at order four would make their difference split over a degree-four extension, contradicting index sixteen. This rules out that strategy, not all unramified lifts in degree three.

### The higher 13-primary exception is sparse

There is a sharper restriction at 13. Put $p=13$, $U=(T_0)_p$, $L=T\otimes\mathbf Z_p$. Then
\[
 L=L_9\perp L_{10}\perp L_{12},\qquad
 U=L+\mathbf Z_p v,\quad pv=r_{10}+r_{12},\quad r_j\in L_j\setminus pL_j .
\]
Indeed the summands are the three integral idempotents of $A_p$ on $L$ labelled by the roots modulo $p$. The discriminant module of $L$ has order $p^2$ since $U$ is unimodular and $[U:L]=p$. The stabilizer in $A_p$ of the line $U/L$ inside this module is the order of IX.80b, namely equality of coordinates 10 and 12 modulo $p$. In particular neither of these two idempotents preserves the line; the projection to each discriminant summand must be nonzero, and the order bound exhausts the module. Choose $v$ as indicated by subtracting a vector of $L$.

Normalize a primitive $\mathbf Z_p$-linear lift $\theta_i:U\to\mathbf Z_p$ of each character of order $p^{a_i}$ whose order-$p$ line is the required one, so that $\theta_i(v)=1$ (changing the character by a unit does not change its kernel). Then $\lambda_i=\theta_i|_L/p$ is integral, and
\[
 T_i\otimes\mathbf Z_p=\{z\in L:\lambda_i(z)\equiv0\bmod p^{a_i-1}\},\qquad
 \lambda_i(r_{10})+\lambda_i(r_{12})=1 .
\]
For $a_i>1$ put $u_i=\lambda_i(r_{10})\bmod p$. This parameter is independent of the normalized lift, since changing it changes $\lambda_i$ by a multiple of $p^{a_i-1}$.

* If $a_1=a_2=a>1$ and the two characters have the **same kernel**, the index is $p^{2a}$ unless $\lambda_1$ vanishes on **one entire summand** $L_{10}$ or $L_{12}$ modulo $p^{a-1}$. This applies equally to the Hilbert-square corestriction, by restriction and the square upper bound.
* If $a_1>1$ and $u_1\notin\{0,1\}$, the index is $p^{a_1+a_2}$ unless $a_1=a_2$ and
\[
                 2u_1u_2=u_1+u_2\quad\text{in }\mathbf F_{13}.
\]
In particular $u_1=1/2$ rules out an index drop against **any** nonzero 13-primary partner. Such lifts exist at every exponent $a_1>1$: replace a fixed lift by $\theta_1+p\phi$ with $\phi(v)=0$ and $\phi(r_{10})$ prescribed arbitrarily. The two vectors are independent modulo $pU$: the first lies outside $L$, the second is primitive even in $U$ because the gluing line meets neither summand alone.

Indeed an index drop requires a kernel with $f_{10}\ne f_{12}\bmod p$ by nonintegrality on $U$, where $f_j\in\mathbf Z_p$ denotes the coordinate of $f$ at the corresponding root. For equal kernels $f$ preserves that sublattice of $L$, and consequently on its cyclic quotient acts by a scalar $c\bmod p^{a-1}$. Thus $(f_j-c)\lambda_1|_{L_j}=0\bmod p^{a-1}$ for each $j$; one of the two differences must be a unit.

For the second assertion use $f^2$ in place of $f$ on the first quotient. Since both restrictions of $\lambda_1$ are primitive, $f_{10}^2=f_{12}^2\bmod p^{a_1-1}$; hence the two coordinates are units and opposite modulo $p$. On $L_{10}\perp L_{12}$ the map $f$ is now invertible. The two inclusions $fT_1\subset T_2$, $fT_2\subset T_1$ restricted to this sum force equality of the indices there, which are $p^{a_i-1}$ by the displayed normalization. The resulting isomorphism of cyclic quotients gives $\lambda_2 f=c\lambda_1$ on this sum modulo $p$ for a unit $c$. Evaluating on $r_{10},r_{12}$ and using the opposite signs gives the claimed equation. These are necessary tests, not an assumption that each exceptional lattice has a corresponding algebraic kernel.

## A reduced-norm criterion for the actual defect

Write $K=\mathbf C(X)$, $D_\eta$ for the degree-26 division algebra of class $\eta_K$, and $U=H^3_{\rm nr}(X,\mathbf Q/\mathbf Z(2))$. Define
\[
 \mathcal N=\{f\in K^\times:\operatorname{ord}_Z(f)\eta|_{\mathbf C(Z)}=0
                  \text{ for every prime divisor }Z\subset X\}/
                  \operatorname{Nrd}(D_\eta^\times).
\]
Under $f\mapsto\eta_K\cup f$ this is a subgroup of $U$. **Precisely**
\[
         Z^4(X)=\operatorname{Hdg}^4(X,\mathbf Z)/H^4_{\rm alg}(X,\mathbf Z)
              \simeq \mathcal N/(\mathcal N\cap U_{\rm div}),
\]
where $U_{\rm div}$ denotes the maximal divisible subgroup. In particular if the order-$p$ defect survives, there is an unramified cup of this specific shape not divisible in $U$, not merely a nonzero unramified class. For the $p$-component one may replace $\eta$ by its $p$-primary part and the algebra by the division algebra of degree $p$: the latter has index $p$ by the primary decomposition of an algebra of squarefree index, and the cups are the corresponding primary projections.

Indeed [Colliot-Thélène–Voisin, Theorems 2.7 and 3.7](https://arxiv.org/html/1005.2778v2#S3.Thmtheo7) identify the quotient by the maximal divisible subgroup with the torsion in the defect, which is the whole defect here, and identify that divisible subgroup with $H^3_{\rm nr}(X,\mathbf Z(2))\otimes\mathbf Q/\mathbf Z$. The same statements apply to $V$, whose defect is zero. The pullback $U_{\rm div}\to H^3_{\rm nr}(V,\mathbf Q/\mathbf Z(2))_{\rm div}$ is onto: $H^3$ in ordinary integral cohomology vanishes on both by Leray–Hirsch, so for integral unramified cohomology it suffices by Theorem 2.7 to prove surjectivity on rational Griffiths groups. Every rational codimension-two Chow class upstairs is a sum $a+dH+cH^2$ of Chow classes of the indicated codimensions. Indeed over the generic point of any integral subvariety of $X$ the Chow groups of the fibre with rational coefficients are generated by powers of the hyperplane class, by restriction to a finite splitting field and transfer. Subtract the corresponding powers times pullbacks of the closures of the base loci, and use localization, inducting on the dimensions of the images of the remaining cycles. For a homologically trivial class, Leray–Hirsch forces the scalar and divisor terms zero ($\operatorname{Pic}^0 X=0$), giving the desired assertion. A torsion cokernel disappears on tensoring with $\mathbf Q/\mathbf Z$. All maps used here are induced by pullback, as in the Bloch–Ogus sequence in the cited proof.

Thus, after subtraction of a divisible element, every class of $U$ restricts to zero over $K(V)$. Any such element is killed by 26: pass to a maximal subfield of the division algebra, over which the Severi–Brauer variety becomes rational, then use injectivity under purely transcendental extension and restriction–corestriction. Here the generic fibre really is the Severi–Brauer variety of the division algebra, not a guessed minimal presentation. The field kernel in degree three is exactly the cup products of $\eta_K$ with $K^\times$, with kernel of the cup map the reduced norms: see [Kahn–Levine, Corollary 2, $n=1$](https://arxiv.org/html/0710.1614v2#ThmIntroCor2) for squarefree index and coefficients $\mathbf Z/26(2)$. These groups identify with the 26-torsion for $\mathbf Q/\mathbf Z(2)$ by Merkurjev–Suslin as in the cited proof of Theorem 3.7. The residues of the cup are $\operatorname{ord}_Z(f)\eta|_{\mathbf C(Z)}$ since $\eta$ is unramified; the Gersten criterion gives precisely $\mathcal N$. This proves the formula. No vanishing of the divisible subgroup or of the reduced-norm obstruction is assumed.

### Two specified symbols, and a single finite lifting test

One can avoid quantifying over all rational functions in the criterion. For each corrected class $W_i$ above ($i=0,2$), take twisted vector bundles of equal rank with $W_i=[E_i]-[F_i]$, a trivialization of $\det(E_i)\det(F_i)^{-1}$, and a generic isomorphism $\varphi_i:F_i\dashrightarrow E_i$. Such an isomorphism exists by the classification of modules over a central simple algebra and equality of ranks. Let $f_i\in K^\times$ be its determinant in the chosen trivialization. Changes of the generic isomorphism multiply $f_i$ by a reduced norm (ordinary determinant after splitting), and constants are norms over $\mathbf C$. With the sign of the Kummer lift fixed consistently, put $z_i=\eta_K\cup f_i$.

**Claim.** These cups are unramified, and their images by the Colliot-Thélène–Voisin map are, up to a common sign, the classes of $\operatorname{ch}_2(W_{i,\rm top})$. Thus the defect has order
\[
  13^{\epsilon_{13}}\,2^{\epsilon_2},\qquad
  \epsilon_p=
   \begin{cases}
   0 & \text{if }z_{i,p}\in p\,H^3_{\rm nr}(X,\mu_{p^2}^{\otimes2}),\\
   1 & \text{otherwise},
   \end{cases}
    \quad i=0\ (p=13),\quad i=2\ (p=2),
\]
where $z_{i,p}$ denotes the primary component and the coefficient maps are taken in $\mathbf Q/\mathbf Z(2)$. In particular **one** unramified lift, of order at most $p^2$, suffices. This is a test, not an evaluation of the two exponents. A reduced norm for the corresponding primary algebra is sufficient for vanishing but not asserted necessary.

Here is a direct proof of the claim, including the possible factor of two. Write $n=26$ and $\sigma$ for $n$ times the first class of the topological line used to remove the weights, an integral class whose generic reduction modulo $n$ represents $\pm\eta_K$. Work with one $W=[E]-[F]$, $\varphi$ and $f$. After a projective embedded resolution of the complement of the isomorphism locus we may work with a simple normal crossings boundary. Indeed the symbol is birationally unchanged, the connecting maps commute with pullback by the construction in [Colliot-Thélène–Voisin, §§2.1 and 3.3](https://arxiv.org/html/1005.2778v2#S3.SS3), and pullback on degree four modulo integral algebraic classes is injective by push-pull. Alternatively the generic residue computation below applies first on the original smooth model. Use the same letters for pullbacks.

Take the coherent closure of the graph of the generic isomorphism in $F\oplus E$ (the intersection with the generic graph), with injective projections to $F,E$. The difference of their two torsion cokernels, in the order $E$ minus $F$, represents $W$. Filtering these sheaves by the ideals of the smooth boundary components $j_D:D\hookrightarrow X$ expresses
\[
                       W=\sum_D (j_D)_*V_D,\qquad
               \operatorname{rk}(V_D)=m_D:=\operatorname{ord}_D f
\]
with twisted coherent $K$-classes on the smooth $D$. Indeed a sufficiently high power of the product of the ideals annihilates each cokernel; the generic lengths are the determinant valuations by the elementary divisor theorem over an étale-split discrete valuation ring. This computation of generic lengths does not depend on resolving the boundary. In particular $m_D\eta|_{\mathbf C(D)}=0$ by the weight of the determinant, proving unramifiedness. Moreover $c_D=c_1(V_{D,\rm top})\in H^2(D,\mathbf Z)$ satisfies
\[
                  n c_D=m_D\sigma|_D+c_1((\det V_D)^n_{\rm desc}).
\]
The last term restricts to zero at the generic point. All topological untwistings here are by the same line or its restriction.

For clarity, compute the connecting map by the Gersten resolution of [loc. cit., Theorem 2.3](https://arxiv.org/html/1005.2778v2#S2.Thmtheo3). The symbol has integral generic lift $\sigma\cup[f]$ up to sign, with $[f]\in H^1_B(K,\mathbf Z(1))$ pulled back from $\mathbf C^\times$ on a suitable open. Its residues are $m_D\sigma|_{\mathbf C(D)}$. Dividing these residues by $n$ in the integral Gersten complex gives exactly the restrictions of the $c_D$ by the preceding identity. This is the Bockstein cocycle in $H^1(X,\mathcal H^3(\mathbf Z(2)))$: multiplication by $n$ is injective on the integral terms and has the finite-coefficient quotient, as in Theorems 3.1 and 3.7 there. Its image in $H^4/H^4_{\rm alg}$ is $\sum_D(j_D)_*c_D$ modulo algebraic classes. Indeed the coniveau exact couple takes the degree-four class with support in each smooth divisor, identified with $H^2(D,\mathbf Z(1))$ by purity, to its generic restriction in the codimension-one term, and forgetting supports is the Gysin map. Codimension-two ambiguity is precisely the cycles. This also verifies the identification directly without selecting an inverse to a noncanonical splitting.

Ordinary GRR gives
\[
 \operatorname{ch}_2(W_{\rm top})
    =\sum_D(j_D)_* c_D-\tfrac12\sum_D m_D[D]^2 .
\]
To apply ordinary GRR, tensor first by a common opposite-weight bundle, descend, and divide off its topologically untwisted character by the projection formula (its rank is nonzero). The last sum with its factor $1/2$ is itself an integral algebraic class: subtract $\frac12(\sum m_D[D])^2=0$ and use $m_D-m_D^2$ even and the paired cross terms. Push this rational equality down to the original $X$, where $H^4(X,\mathbf Z)$ is torsion-free and all three terms are integral; one need not assume torsion-freeness on the resolution. This proves the claimed identification also at two. Finally by Theorem 3.7 the kernel is divisible, and the quotient has squarefree exponent dividing 26. A $p$-torsion element is in the kernel exactly when it is a $p$-multiple of a class of order dividing $p^2$: one implication is divisibility, the other uses that the $p$-part of the quotient has exponent $p$. The finite-coefficient inclusions of Theorem 3.7 identify these torsion subgroups. Applying the two rank-zero calculations proves the test.

### At two the symbol can be read off from two quaternions alone

Let $Q_1,Q_2$ be the quaternion division algebras over $K$ of classes $13\alpha_1,13\alpha_2$. They exist by the rank-two bundles on the K3 factors for the $\mu_2$ lifts as in IX.80a §1, and are nonsplit by restriction to slices before passing to the function field. Their tensor product has index two by the computed index of $\eta$. Choose any common slot
\[
                  Q_1=(x,y),\qquad Q_2=(x,z).
\]
Existence is Albert's theorem; see [Becher–Grenier-Boley–Tignol, introduction](https://arxiv.org/html/1610.06096v1). Here and below the symbols $x,y,z$ denote elements of $K^\times$, not the marking vectors. Then **the cup $(x,y,z)$ is unramified, and $26b$ has an integral algebraic representative if and only if $(x,y,z)$ admits an unramified lift to order dividing four**. We identify mod-two tensor twists via $-1\in\mu_2$. In particular an isotropic three-fold Pfister form here suffices, but the converse to that sufficient condition is not claimed.

To prove this, use on each factor the $\mu_2$ gerbe induced from the original one by the character of exponent 13 and a rank-two weight-one bundle $A'$ with determinant one. Put $E'=A'^\vee\boxtimes A'$. The class
\[
                           R'=\psi^{13}R+6E'
\]
on the two new gerbes has rank $-2$, mixed action $169g$ and even first class. Indeed the Adams term has weights $(-13,13)$ and hence descends to these gerbes; its first class is $13c_1(R)$. Both components of $c_1(R)$ were divisible by 26 because $F_Re,F_R^\dagger e\equiv l+6e\bmod26N$: their $v$ coefficients are the first classes on the two slices up to sign, as the correcting $B$-fields are perpendicular to $h$. Twist $R'$ by an ordinary line to arrange determinant one (the determinant already descends and $\operatorname{Pic}^0 X=0$). Now $W'=E'+2R'$ has rank and first class zero. Its mixed action $338g$ represents the same order-two generator, since $338-26=6\cdot52$. The symbol calculation above works verbatim with $n=2$.

Here is the determinant at the generic point. In the category of twisted vector spaces of the indicated weight, $-R'$ is represented by the simple rank-two object $D$ since the combined Brauer class has index two. Thus compute the determinant of an isomorphism $D\oplus D\simeq E'$ using the orientations of the two factors and any orientation of $D$. This is legitimate also for a virtual presentation: write $-R'=B-C$ and choose $B_K\simeq D\oplus C_K$; taking two copies changes the determinant from the chosen orientation by a square. The generic identity on the extra $C_K$ summands cancels. Other isomorphisms change the result by reduced norms.

Over $L=K(\sqrt{x})$ the gerbes split. Choose bases on the two simple factors in which projective descent under the nontrivial involution is given, up to scalars, by
\[
                 J_y=\begin{pmatrix}0&y\\1&0\end{pmatrix},
                 \qquad J_z=\begin{pmatrix}0&z\\1&0\end{pmatrix}.
\]
Indeed the fixed algebra for conjugation by $J_y$ combined with field conjugation contains $\operatorname{diag}(\sqrt{x},-\sqrt{x})$ and $J_y$, giving $(x,y)$; conversely equality of the quaternion algebras gives equivalent projective descent by Skolem–Noether. The determinant-one alternating pairing identifies the first dual with the first ordinary factor. With $e_{ij}$ the tensor basis, the pairs
\[
                     (e_{11},e_{22}),\qquad(e_{12},z e_{21})
\]
have the identical semilinear matrix $J_{yz}$ up to the **same** scalar. They give two isomorphic twisted summands, each $D$, and the change of basis has determinant $\pm z$. The oriented determinant differs over $L$ by a square since the determinant of the tensor product uses the two factor determinants squared and the determinant on the source uses the orientation of $D$ squared. Hence over $K$ its class modulo squares is $z$ or $xz$ (the sign is a square). Cupping with $(x,yz)$ gives $(x,y,z)$ in either case, since repeated entries vanish over a field containing $\sqrt{-1}$. This proves the assertion, and explains why all three order-two directions give the very same representative here, not merely the same image in the quotient by divisible elements.


### Symmetric descent: an explicit representative with just one residue

There is a more geometric way of locating the residual obstruction at two. Put $Y_2=S^{[2]}$, $F=\mathbf C(Y_2)$, $K=F(\sqrt d)$ for the ordered-pair cover, with involution $\tau$. Write $E_0\subset Y_2$ for the nonreduced divisor, $E_0\simeq\mathbf P(TS)$, and $\beta=\operatorname{cor}_{K/F}(13\alpha_1)$. Over the ordered-pair open the corestriction of the gerbe is described by the product of the two characters with exchange of factors: this is tensor descent of the two conjugate Azumaya algebras. Its class extends to $Y_2$ since corestriction takes unramified classes to unramified classes (residues commute with corestriction); alternatively transfer the mod-two Kummer lift on the ordered blowup.

**The corestriction has index two.** In IX.80a (3) take both universal legs ordinary instead of one dual, and remove the resulting moduli scalar weight two with the determinant line of weight $-2$ constructed in the pencil argument below. The resulting virtual kernel of weights $(1,1)$ has rank $+26$ by the lowest codimension term and is exchange-equivariant by the tensor symmetry, including its cocycle. Its thirteenth Adams class has the same rank and weights $(13,13)$, hence over the free quotient gives a twisted class for $\beta$. To see the descent directly, compare with the exchange-equivariant external product $A'\boxtimes A'$ of rank four: tensor by its dual to get an ordinary equivariant class with the corresponding Azumaya module structure, then descend on the free locus. Thus the index divides $\gcd(26,4)=2$; restriction to $K$ is the nonzero combined class.

More generally, write $\beta(\chi)=\operatorname{cor}_{K/F}(\chi_1)$ for a class from $S$. For **every prime-order** $\chi$ the index on $Y_2$ equals the square of its order, except for the nonzero elements in $\langle13\alpha\rangle$ and $\langle2\alpha\rangle$, where it is exactly the order. At order $2^a$ with $a>1$ it is always $2^{2a}$. Indeed the lower bounds follow by restriction to $K$ and the exterior-difference theorem with opposite first sign. The upper bound by the square follows by corestricting a surface algebra of degree the period. The rank-26 exchange-equivariant construction just given, before the Adams operation, gives index 26 for $\beta(\alpha)$ since its restriction has period 26; primary decomposition then gives the two exceptional lines, with all nonzero multiples on either line sharing the same splitting fields.


By the [Albert–Draxl corestriction theorem, Becher–Grenier-Boley–Tignol, Theorem 0.1](https://arxiv.org/html/1610.06096v1#S0.E1), choose $x\in F^\times$ and $y\in K^\times$ with $Q_1=(x,y)$, $Q_2=(x,\tau y)$. Thus $\beta=(x,N_{K/F}y)$. Write $y=a+b_0\sqrt d$. Both coefficients are nonzero since otherwise $Q_1=Q_2$. Consider
\[
               \Xi=(x,a,d\,N_{K/F}y)\in H^3(F,\mathbf Z/2).
\]
Its restriction to $K$ is exactly the preceding symbol $(x,y,\tau y)$: $d$ becomes square and $(y,\tau y)=(y+\tau y,y\,\tau y)$ by the Steinberg relation, with $2$ a square. Then
\[
      \partial_Z\Xi=0\quad(Z\ne E_0),\qquad
      \partial_{E_0}\Xi=13\alpha\big|_{\mathbf C(E_0)}\ne0.
\]

Here is a valuation check. Work henselian locally, always ignoring square factors. Off $E_0$ the double cover is étale, so a split valuation is immediate from the restriction. At an inert valuation let $\pi$ be a uniformizer, take $d$ a unit of nonsquare residue, and reduce the valuations of $x,y$ to $r,s\in\{0,1\}$ by removing even powers of $\pi$ (the latter removal changes $a$ by a square). Write $x=\pi^r X$, $y=\pi^s Y$ with $X,Y$ units in the base and extension respectively. Bars below are residues. Unramifiedness of $(x,y)$ in the extension says $\bar Y^r/\bar X^s$ is a square there.
* For $r=s=0$ the only possible nonunit slot is $a$. If it has positive valuation, $\bar Y$ is a pure multiple of $\sqrt{\bar d}$, so $d N y$ has square residue and is a square locally.
* For $r=0,s=1$, $X$ is a square in the extension, hence is a square or $d$ times a square in the base. The quaternion splits locally, so $\beta$ vanishes and $\Xi=(x,a,d)=0$.
* For $r=1$, $Y/X^s$ is a square in the extension by Hensel. Hence $(x,y)$ splits there and $\beta$ vanishes. Writing $y=x^s(u+v\sqrt d)^2$ gives $a=x^s(u^2+d v^2)$. The second factor is a norm from the quadratic extension as $\sqrt{-1}$ is present. Hence $\Xi=(x,a,d)=0$.

Finally at $E_0$ take $d$ a uniformizer. The specialization of $Q_1$ on the exceptional divisor of the ordered blowup is the original nonsplit quaternion pulled back from $S$, since $\mathbf C(E_0)$ is purely transcendental over $\mathbf C(S)$. Thus $x$ can be written $d^r X$ with $X$ a unit of nonsquare residue (otherwise $Q_1$ splits locally upstairs). The valuation of $y$ upstairs is even by unramifiedness of $Q_1$, so write $y=d^j Y$ with $Y$ a unit there. Then $a=d^j A$ with $\bar A=\bar Y\ne0$, while $N y$ is a square locally in the base since its unit part reduces to $\bar Y^2$. The residue of $\Xi=(X,A,d)$ is $(\bar X,\bar Y)$ as asserted.

**Why this is not yet the desired lift.** If the mod-two symbol on $K$ admits *any* unramified descent to $Y_2$, then $26b$ is algebraic. But the displayed $\Xi$ is ramified. By the quadratic restriction sequence, an unramified descent exists precisely if some $C\in\operatorname{Br}(F)[2]$ makes $(d)\cup C$ have this same list of residues. Indeed the kernel of restriction in degree three is $(d)\cup H^2(F,\mathbf Z/2)$ by the coefficient sequence $0\to\mathbf F_2\to\operatorname{Ind}_{K}^{F}\mathbf F_2\to\mathbf F_2\to0$, whose extension class is $(d)$. Such a $C$ cannot itself be unramified: $\operatorname{Br}(Y_2)[2]$ restricts trivially to $E_0$ since $H^3(Y_2,\mathbf Z)=0$ and the integral second cohomology is generated by the ordinary K3 classes and the exceptional half. The former restrict to twice a K3 class, the latter to a divisor. This does not exclude ramified $C$.

For the sufficiency assertion let $q:\widetilde X=\operatorname{Bl}_\Delta X\to X$ be the blowup and $p:\widetilde X\to Y_2$ the double cover with ramification divisor $E$. For any integral Hodge class $\Gamma$ in degree four on $Y_2$, the middle action of $q_*p^*\Gamma$ has **even diagonal** on $T_0$. Indeed for each $t\in H^2(S,\mathbf Z)$ the class $p_*(t_1t_2-Et_1)$ is divisible by two. One proof takes a topological line of first class $t$ and its first-factor pullback $L$. In topological $K$-theory $p^*p_!L=L+\tau^*L(-E)$, giving $t_1t_2-Et_1=p^*c_2(p_!L)$. For the identity it suffices even to work rationally: the convolution of the graph kernels has class the structure sheaf of the fibre product (finite flat double cover), the union of the diagonal and transpose graph, with intersection $E$. The restriction sequence to the diagonal gives the other component twisted by $-E$; these algebraic kernel identities act on topological $K$-theory by GRR and the projection formula. Rational equalities in degree four on the ordered blowup hold integrally by torsion-freeness. Since $p^*\Gamma$ has exceptional component $E$ times a divisor class of $S$ by the integral blowup decomposition, its pairing with $Et_1$ vanishes for $t\in T_0$. This proves the parity. In contrast $26b$ has odd pairing at the witness of IX.80a (7), while $1,52b,2D$ have even diagonal on $T_0$ by IX.80b §3 (the fractions for $D$ cancel). Therefore every pulled-back Hodge class as above has zero image in the possible order-two quotient. Apply naturality of the Colliot-Thélène–Voisin map to a putative unramified descent and push the result down along $q$; the class of $26b$ must vanish. Thus the one-residue computation isolates a sufficient symmetric-descent problem without presuming that descent through a branched double cover is automatic.

### The Hilbert square has precisely the possible 13-defect, not the two-defect

There is an unconditional consequence of the symmetric calculations. For the degree-two surface under consideration,
\[
      \boxed{\quad Z^4(S^{[2]})\ \xrightarrow[\sim]{\,q_*p^*\,}\ Z^4(S^2)[13].\quad}
\]
Here $Z^4$ is the integral Hodge defect as defined above, not a group of cycles. In particular every degree-four integral Hodge class on the Hilbert square is algebraic locally at two. This does **not** supply $26b$ on the ordered square: the diagonal parity test excludes it from integral Hodge descent to begin with.

Write $\rho$ for $q_*p^*$ followed by restriction of the middle action to $T(S)$. Then
\[
 \rho(\operatorname{Hdg}^4(S^{[2]},\mathbf Z))
                 =\mathbf Z+\mathbf Z(52b)+\mathbf Z(2D).
\]
The upper bound follows from the previous diagonal parity. For the reverse inclusion, $p_*q^*$ followed by $q_*p^*$ sends any middle Hodge action to twice itself (pull-push for the double cover gives the sum with its swap). Thus $52b$ and $4D$ lift cohomologically. Write $\delta_2$ for the class of the half-exceptional line of the branched double cover. The scalar $1$ lifts algebraically via $-\delta_2^2$, since $p^*\delta_2=E$ and $q_*E^2=-[\Delta]$. We now show that **both $52b$ and $26D$ lift algebraically**. Together with $4D$ this proves the displayed equality.

We use exchange-equivariant perfect classes on the ordered open with both twists cancelled. Such classes descend along the étale quotient there. Take the ordinary negative second Chern class on the quotient and the closures with integer coefficients of a representing cycle in $S^{[2]}$. Its $\rho$ action can be computed on the full ordered square with the original ordinary perfect class, up to a scalar integer: the two cycle classes agree over the open, and the localization kernel on the ordered square consists of multiples of the diagonal. These scalar errors can be removed by $-\delta_2^2$.

Denote by $R^+$ the exchange-equivariant two-positive-leg construction before the Adams operation in the preceding argument. Its rank is $26$ and its mixed action is $g$; both checks are the lowest-character calculation in IX.80a §4, with the sign change only in the rank. Thus the descended $-c_2((R^+)^\vee\otimes R^+)$ has action $52g$ up to the scalar error, giving $52b$. Next put
\[
    L=\psi^{13}R^+,\qquad B=\psi^{13}R,\qquad
    J=(p_{12})_!\big((B_{31}\otimes B_{32})_{\downarrow S_3}\big).
\]
The two equal middle weights add to zero modulo 26, and the two remaining weights of $J$ are $(13,13)$, the same as for $L$. Everything is exchange-equivariant in $1,2$ for $J$ by interchange of the two factors. For a virtual input this can also be seen by expanding the external square of a difference: both pure squares have the interchange and the two cross terms are exchanged. Adams operations on an equivariant input are computed by exterior powers equivariantly. The pairing in the middle is ordinary after weight cancellation. The IX.80a convolution formula, using transposition on one copy, gives
\[
  \operatorname{rk}L=26,\qquad f_L=169g,\qquad f_J=169^2g^2 .
\]
For $J$ both two-primary twists are the original two-primary character, so the earlier rank congruence gives $r_J=\operatorname{rk}J\equiv2\bmod4$. It applies even though the odd parts of the twists have been changed. Consequently the descending negative second Chern class of $L^\vee\otimes J$ has mixed action, modulo scalars,
\[
      26\cdot169^2 D+
                   \big(26\cdot169^2\cdot13+r_J\cdot169\big)b .
\]
The coefficient of $b$ is divisible by 52, by reduction modulo four and modulo thirteen. Transfer of the known ordinary cycle for $26D$ gives $52D$ on the Hilbert square. Since $169^2$ is odd, integer combinations give $26D$ there as claimed. In all these calculations the ordinary first-class corrections contribute only divisor products.

For completeness the kernel of $\rho$ is algebraic **integrally**. On the ordered square the classes with zero transcendental restriction consist of the two point classes and integral multiples of $h\otimes h$ by IX.80b; the two point coefficients here are equal by symmetry. Lift their sum by the incidence surface of pairs containing a fixed point, and $h\otimes h$ by the square of a smooth curve in $|h|$ (its Hilbert square as a subvariety). These identities hold after $q_*p^*$: neither pullback contains a component dominating the diagonal, since the corresponding surfaces do not contain the full exceptional divisor over a dense open of the diagonal. After subtraction, $p^*\Gamma=kE h_1$ by integral blowup decomposition and the Hodge condition. The divisibility of $p_*(t_1t_2-Et_1)$ used above holds for arbitrary integral $t$, not just primitive $t$. Pairing it with this $\Gamma$ forces $k(h,t)$ even, hence $k$ even by primitivity. The class $2E h_1$ is the pullback of the algebraic Gysin push of $h$ from $E_0=\mathbf P(TS)$ by the ramification formula. Finally $p^*$ is injective since $p_*p^*=2$ and integral degree-four cohomology of the Hilbert square is torsion-free (e.g. the Qin–Wang basis recalled in [Novario](https://arxiv.org/html/2112.11306v2)). This proves the kernel assertion.

It follows that the Hilbert-square defect is a quotient of the cyclic group of order 13 generated by the $2D$ direction. Its image on the ordered square contains the full 13-part by the computed Hodge image and contains no two-part. For injectivity, if $\rho(\Gamma)$ is realized on the ordered square, transfer that integral cycle to the Hilbert square: the difference from $2\Gamma$ is in the algebraic kernel. Multiplication by two is invertible on the possible Hilbert-square defect, proving the isomorphism.

## An entire pencil of minimal-index twists

For **every** positive $k$ prime to 26 replace $\eta$ by $\eta_k=k\alpha_2-\alpha_1$. The index 26, the degree-four integral Hodge theorem on the splitting bundle, and the preceding reduced-norm criterion all hold unchanged. In particular at 13 a surviving defect must be representable modulo $U_{\rm div}$ by an unramified cup for **each** of the twelve nonzero slopes in $\mathbf F_{13}$, not just the two signs. These are separate representatives; equality in $U$ is not asserted.

Here are the details. In IX.80a (3) replace the second universal by the Adams class $\psi^k\mathcal U_{2M}$ and insert on the moduli stack a line of scalar weight $1-k$. Such a line exists since $k$ is odd: for a fixed stable twisted sheaf $T$ of vector $v$, the determinant of the derived push from $S$ of $T^\vee\otimes^{\mathbf L}\mathcal U$ has scalar weight $\chi(T,T)=-(v,v)=-2$ by Riemann–Roch. Its $(k-1)/2$ power works. The Adams operation is integral by Newton polynomials in exterior powers, homogeneous of weight $k$; it multiplies the character in codimension $j$ by $k^j$. One can compute on the stacks by rational characters: if desired first use the line of weight $-2$ to reduce the moduli band to $\mu_2$ by taking its nonvanishing frames. The resulting finite gerbes do not alter rational cohomology, and push in the construction is over the ordinary $M$ after scalar cancellation. By the identical lowest-codimension calculation of IX.80a (4)–(5), the new kernel $R_k$ has weights $(-1,k)$, rank $-26k$ and mixed character action $k^2g$. Indeed the rank uses the second leg's first character; the mixed term uses its second, and first-character changes from stack lines or bundles on single factors have zero pairing there. The external product $E_k=A_s^\vee\boxtimes\psi^kA_s$ has these weights, rank $26^2$, trivial determinant and zero mixed character action. Bézout now gives a virtual rank 26, hence the same generic index and a rank-26 bundle everywhere by the earlier incidence argument.

Put $P_k=R\star R_k$ with the right kernel applied last. It has action $k^2g^2$. For the following rank and determinant checks use the integral transform from period $\exp(B_{\rm tw})z_0$ to period $\exp(kB_{\rm tw})z_0$; this just uses the $k$-th power of the original topological untwisting line on the output. Identify the two **rational** transcendental spaces by $J=\exp((k-1)B_{\rm tw})$. For the original witness $s=t+e/26$, $s_k=Jt+ke/26$ is integral: in the splitting $s=(0,x,j)$ its expression is $(0,x,kj)$ because $t=(0,x,(B_{\rm tw},x))$. If $F$ is the transform of $R_k$ or $P_k$ and $i=1$ or $2$ respectively, its adjoint applied to $s_k$ gives
\[
              F^\dagger s_k-k^2G^i s
                 =\frac{kF^\dagger e-k^2G^i e}{26}.
\]
As before the right side is rational algebraic. For $i=1$ it is integral; for $i=2$ it is congruent to $v/2$ modulo the integral lattice since $k$ is odd. Since $k$ is a unit modulo 26 this gives
\[
 F_{R_k}^\dagger e\equiv kGe,\qquad
 F_{P_k}^\dagger e\equiv kG^2e+13v\pmod{26N}.
\]
Pairing the first with $-F_Re$ yields $\operatorname{rk}(P_k)=26q_k$ with $q_k\equiv-13k\bmod26$.

Now $W_k=kP_k+q_kR_k$ has rank zero, and one component of its $c_1$ is $13\bmod26$ by the adjoint congruences. Both components are $13\bmod26$: indeed $\operatorname{ch}_2$ of the topological untwisting is integral by the even intersection lattice of $S$ and Künneth, and has the form $a+c_1(W_k)(kB_{{\rm tw},2}-B_{{\rm tw},1})$ with $a$ rational Hodge. The same two pairings and swap test as on $V$ give $13\mid m,n$ and $26\mid km+n$ for $c_1(W_k)=mh_1+nh_2$. For $2W_k$ and for $26R_k+kE_k$, rank and first class can therefore be made zero exactly as before (use the virtual rank $-26$ from Bézout to correct the first class). Their actions modulo scalars are
\[
  2k^3D+2k^2(13k+q_k)b,\qquad 26k^2 b .
\]
These generate both primary quotients modulo $H_*$, as $26\mid13k+q_k$ and $k$ is prime to 26. This proves algebraicity of all pullbacks. For the rest of the splitting-bundle theorem, use the virtual rank $-26$ in place of $R$ to obtain the same leading coefficient 351, use $W_k$ for the same half-glue, and replace $B$ in the test by $\pm(kB_{{\rm tw},2}-B_{{\rm tw},1})$. The proof of the criterion was independent of the choice of twist once this theorem and the index were established. Varying odd $k$ prime to 13 gives all twelve claimed slopes.

**A separate strengthening at two.** The order-two generator also becomes algebraic when just the twist of the *first* factor is split, and likewise for the second. Indeed $R\otimes A_{s,2}^\vee$ has weights $(-1,0)$, rank $-676$, mixed character action $26g$, and determinant divisible by 26. Add $26A_{s,1}^\vee$ to make rank zero and correct the determinant by a twist difference of this weight-$-1$ rank-26 bundle. The rank-zero argument applies on the product of a splitting bundle with $S$. Consequently a surviving order-two class in $U/U_{\rm div}$ is separately represented by unramified cups for **all three nonzero directions** of the $\mathbf F_2$-pencil. For this last implication one needs only that the specified defect class pulls back to zero: the surjectivity on divisible subgroups proved above works for any Severi–Brauer bundle over $X$, whether or not all classes on its total space are algebraic. Naturality of the exact sequences of Colliot-Thélène–Voisin then gives the same subtraction argument. The factor twists have index 26 since $A_s$ has rank 26 and the period is exact.

# Pure rotor and prime-degree tests: referee report

**Verdict.** The cubic test works, including simultaneous testing without mixed terms. The odd prime argument works **after changing the matching rule for even block rank**. I get a cubic extraction bound of **$2n+2$ seed occurrences**, a quadratic scalar decision test, a lower example requiring at least four seed occurrences for extraction, an extension to primitive sextics, and an exact answer for collections of alternating volumes in arbitrary degree. Neither a decision test nor a formal counterexample is a cycle construction without algebraic inputs.

## 1. Setting and two different meanings of degree

Let $S$ be a complex projective K3, $V=T(S)(1)$, $E=\operatorname{End}_{\rm HS}(V)$ totally real of degree $d>1$, $m=\dim_E V\ge3$. Use the polarizing sign $q$ of cup and write $q=\operatorname{Tr}_{E/\mathbf Q}\phi$. Work over $k=\overline{\mathbf Q}$ with orthogonal blocks $V_i$, $i\in I=\operatorname{Hom}(E,k)$, and $L=\prod_i SO(V_i)$. These hypotheses give the full connected Hodge group $L$ by [Zarhin](https://doi.org/10.1515/crll.1983.341.193). Merely embedding a totally real field in a larger endomorphism algebra does not justify this input. Denote by $e_i$ the block projections, $b_i$ their inverse forms in tensor notation. The orthogonal FFT, compact real form and K3 cycle operations are as in [the finite-stabilizer review, §§1–2](x-finite-galois-ref.md). In particular the rational output endomorphisms lie in $E$; a nonscalar generates $E$ if it has no proper intermediate field.

A seed is a **rational Hodge tensor** $t\in V^{\otimes n}$. Inputs allowed in addition are the unit and metric, with rational sums, permutations, contractions and products. The degree bounds below count the largest number of copies of $t$ in a summand, not slot count, maximum intermediate arity or number of summands. Specializing rational coefficients after inspecting $t$ is allowed. Equivalently if a rational combination detects a nonscalar then at least one of its constituent contraction diagrams does. The $e_i$, volume coordinates, frames and testing isometries are **not** algebraic inputs. Projecting actual algebraic cycles to $V$-slots, pairing, and taking all the indicated tensor operations on outputs are algebraic at the level of Betti classes, via the K3 Tate projectors, diagonal and external product. None of this gives arbitrary splitting maps in Chow, or a result for a mixed auxiliary category.

## 2. Signs, matching rule and one test

Partition positions into named nonempty blocks and label by an injection $\ell$ into $I$. In each named block allow **either** all pairs **or** one ordered $m$-tuple and pairs on the rest, whenever the sizes allow. Pair with the corresponding $b_i$ and the ordered alternating orthonormal tensor $w_i=\sum_{\pi}\operatorname{sgn}(\pi)u_{\pi1}\otimes\cdots\otimes u_{\pi m}$, using $q$ in every slot. Call the answer $c_\ell$, and let $J$ be the labels carrying a volume. Two volumes on one label reduce to pairings. By FFT these words span, and the form on the fixed space is nondegenerate (compact form, or complete reducibility). For odd $m$ the volume labels are exactly the odd-size blocks; for even $m$ **all** blocks must have even size and the volume is optional when it fits. Pair-only tests would miss every alternating $m$-seed for even $m$.

Let $\Gamma$ be the permutation Galois image and $\rho\in\Gamma$ of **odd** order $h$. Choose one absolute Galois lift $\sigma$, and write $\sigma w_i=a_i w_{\rho i}$ with $a_i=\pm1$ indexed by **source**. Put
\[
 s_i=\prod_{j=0}^{h-1}a_{\rho^j i},\qquad r_i=s_i a_i.
\]
For a full $p$-cycle, $s_i=s=\prod_i a_i$. If every $f(\ell)=c_\ell^2$ is invariant under $\rho$, then
\[
 \sigma c_\ell=\Big(\prod_{i\in J}a_i\Big)c_{\rho\ell}=\pm c_\ell,
 \qquad \sigma c_\ell=\sigma^h c_\ell=\Big(\prod_{i\in J}s_i\Big)c_\ell.
\]
The sign is rational, so oddness suffices; no order-$h$ lift in the absolute Galois group is required. Consequently $c_{\rho\ell}=(\prod_{i\in J}r_i)c_\ell$. This says exactly that **one fixed** block isometry $R$ over $k$ permuting by $\rho$ with determinants $r_i$ fixes $t$: apply it to the testing words and use nondegeneracy. The converse follows by squaring. The product of $r_i$ around each cycle is $+1$ (cycle lengths and repetition counts are odd); one can take frame identifications with one coordinate reflected as needed, so $R^h=1$. The determinant on the whole space is $+1$. Any other choice of isometries with the prescribed determinants acts identically on $L$-invariants. All seeds passing individually have this **same** symmetry, as well as its Galois conjugates. Thus if the $\Gamma$-normal closure of $\rho$ acts transitively no joint nonscalar is possible.

**Single scalar.** On the invariant space the compact real form $U=\{v:C\bar v=v\}$, $C$ the Weil operator, makes this test positive. Each block has its real form $U_i$: $C$ respects the blocks and real conjugation fixes their labels. Choose compact orthonormal bases matching the chosen orientations, then realize the same signed permutation by real isometries of those $U_i$. Hence $R$ acts on invariant tensors just as a real orthogonal operator for this positive form. The one number
\[
 D(t)=q^{\otimes n}\big((1-R)t,(1-R)t\big)
\]
is nonnegative, zero precisely on passing. Its normalized number-field trace to $\mathbf Q$ is a **rational quadratic** test with the same zero set, since every Galois conjugate has the same positivity argument. This test uses the Hodge decomposition into blocks, not a contraction-only nonscalar output. For a finite collection sum the traced tests. No assertion that $R$ is a rational Hodge isometry is needed.

**Nonnormal cubic shortcut.** Let $M$ be the splitting field, $F=M^{A_3}=\mathbf Q(\sqrt{\operatorname{disc} E})$. For each named matching only **one injection** need be evaluated: $f(\ell)\in F$ iff the whole test passes, since $S_3$ acts transitively on the injections and $A_3$ is normal. For one label this just means $f\in\mathbf Q$. One must not demand rationality for two or three labels. For example off-diagonal $b_i\otimes b_j$ coefficients $a\pm b\sqrt{\operatorname{disc} E}$ according to cyclic orientation, with $ab\ne0$ rational, give a rational cyclic-invariant seed and nonrational squared two-label evaluations. More generally $f$ belongs to $M$ because the frame signs square out. With an $E$-basis, $\delta=\det\phi$, $j=|J|$, it is $f=(\prod_{i\in J}i(\delta))u^2$ for $u\in M$ (divide by the same product to convert inverse square roots). For $f\in F$ taking $N_{M/F}$ gives $f^3=(N_{E/\mathbf Q}\delta)^j(N_{M/F}u)^2$. Thus equivalently $c_\ell/(\sqrt{N\delta})^j\in F$, including zero. If $j=1,2$ and $f\ne0$, passing forces $\delta\in\mathbf Q^\times E^{\times2}$: isolate the singleton or complementary singleton and use $M=E(\sqrt{\operatorname{disc} E})$, in which an element of $E$ can become a square only up to that rational squareclass. Otherwise any nonzero proper-volume-support coefficient already detects failure. This agrees with [the signed descent calculation, §3](x-finite-galois-ref.md).

## 3. Failure: Lie projector, normalization and costs

Assume $\Gamma$ primitive. Write $A(X)=X\cdot t$ on $\mathfrak{so}(V)$, $B=A^\dagger A$. Use $\operatorname{tr}(X^{*q}Y)=-\operatorname{tr}(XY)$ on skew matrices and $q^{\otimes n}$ on the target. Using $+\operatorname{tr}(XY)$ instead merely negates $B$ but is not the positive convention. On the compact form $A$ is real and the forms positive, so $\ker B=\ker A$. Extend $B$ by zero on symmetric tensors. The block Lie algebra is killed, and the complementary $V_i\otimes V_j$ ($i<j$) are inequivalent irreducible $L$-modules even for $m=3,4$; $B$ acts there by scalars $b_{ij}'$. No simplicity assertion about $\mathfrak{so}_4$ is needed. If a whole off-pair is in $\ker A$, the Galois orbit of its edges is connected by primitivity, and brackets along paths generate every off-pair. This would give $SO(V)$ invariance, contrary to failing an even-determinant rotor. Thus all $b_{ij}'$ are nonzero.

Partial trace over the second factor of $B^a$ ($a\ge1$) has block value $\tfrac m2\sum_{j\ne i}(b_{ij}')^a$: in an off-block rectangle only half the identity survives tracing the skew projector. This costs $2a$ copies of $t$. In degree three, the first trace is scalar iff the three weights coincide. In general try $a=1,\ldots,d-1$; if all scalar, Newton identities give identical incident multisets at all vertices. Each edge colour therefore has positive regular valency, necessarily even for odd $d$. The number $b$ of distinct weights is then at most $(d-1)/2$ for odd $d$ and $d-1$ for even $d$ (without the trace tests $\binom d2$ suffices).

Let $P_-$ denote the global skew projector. Then
\[
 K=2 P_-\prod_{\lambda\ \mathrm{distinct}}(1-B/\lambda)
\]
costs at most $2b$ seeds, is rational by Galois symmetry, and is $1-\mathrm{flip}$ on each same-block rectangle and zero off those rectangles. In the cubic equal case it is $2(P_--B/\lambda)$. Rewiring $\Omega_{ab,cd}=K_{ac,bd}$ gives $Q-\mathrm{flip}$ on a common block, with $Q$ evaluation followed by coevaluation and $Q^2=mQ$. Hence $\Omega^2=1+(m-2)Q$ there, $\Omega-K=Q-1$, and the proposed projector $S=(\Omega^2-(m-2)(\Omega-K))/(m-1)$ is correct. For the original spanning-tree budget, each imposed equality or inequality costs at most four seeds in the cubic equal case. The stated $8n+10$ bound is valid but unnecessarily large.

## 4. A smaller cubic contraction bound

For a matching $M$ on $2r$ ports define $D_i(M)$ to be its diagram of $r$ inverse forms in block $i$. Use $q$ to bend as necessary. We need two elementary diagram facts for $K$ above.

1. $\sum_i D_i(M)$ costs at most **$r$ copies of $K$** (zero for $r=1$). For the induction, attaching a $K$ by one leg of a previously built diagram replaces one leg by three, giving the difference of the two possible pairings obtained by a switch on four ports, with all labels still equal. Such switches connect the matchings. Thus it suffices to obtain one combination with nonzero sum of coefficients. A ring of $r$ vertices $K$, with two free ports at each vertex and the other two joined cyclically, does this: use the wiring whose local matrix on inserting $x,x$ is $q_i(x_i,x_i)1-x_i x_i^{*q}$. Its ring trace is $(m-1)q_i(x_i,x_i)^r$. Expanding on the common block gives a sum of matchings (closed loops contribute $m$), so the coefficient sum is $m-1$. This argument does not require diagram independence.
2. With two additional open ports for the output, one can get a same-label network with **$r$ copies of $K$** whose trace in those two ports is $D_i(M)$ on each block, summed over $i$. This is a statement about a *preimage under trace*, not about producing $D_i(M)\otimes b_i$ for that cost. For $r=1$ open the trace of the one-vertex ring and divide by $m-1$. Inductively attach the switch above on input ports only; for the remaining combination cut one ring edge before taking the trace. All diagrams remain blockwise supported, with both output ports in that block. Upon contracting the inputs with an $L$-invariant tensor, each block output is a scalar multiple of $e_i$; its trace, divided by $m$, determines the scalar. This still holds when other groups of ports have already been contracted by fixed-label invariant diagrams. Thus the trace-preimage version suffices to mark one output label. With no input at the marked label the free sum of $e_i$ is the identity.

For a failing matching form the row statistic $\sum_\ell c_\ell^2 e_{\ell(1)}$, or mark the second label instead. For one label this is immediate as a statistic. For two or three labels put $c_\ell^2$ into the zero-diagonal $3\times3$ matrix indexed by the first two labels, the third forced if present. The row and column sums are both constant iff cyclic invariance: the common constants agree by totals and solving the six equations gives constant values on each directed triangle. Thus some statistic is nonscalar. If desired the two trace-free outputs $x,y\in E$ can be combined into the **single** witness $x\operatorname{Tr}(x^2)+2y\operatorname{Tr}(y^2)$; independence rules out cancellation and in the dependent nonzero case cancellation would require a rational cube $-1/2$. This optional compression triples the copy bound, and is unnecessary if one chooses the nonzero output.

To realize a statistic, expand the two copies of each volume as a determinant of cross pairings. With the unscaled alternating tensors of §2 the entries are exactly the determinant, not $m!$ times the determinant. Each summand is now a matching with **$n$ edges total** on two copies of $t$; a named block of size $a$ contributes $a$ edges. Remove the distinctness restriction by inclusion-exclusion over coincidences of names, merging the corresponding groups of edges. Every resulting sum factors as independent equal-label sums, one group marked. Apply facts 1 and 2 and rescale the output by $m$ where needed. The total number of $K$ is at most $n$. Thus in the cubic case one obtains a nonscalar with
\[
 \boxed{2+2n\text{ copies of one failing seed}}
\]
or just two in the unequal-weight branch. All networks can be expanded into rational metric contractions; neither idempotents for individual labels nor testing volumes enter the cycle construction.

## 5. Odd primes, and primitive degree six without a full cycle

For a failing squared table put $P=\{p\in S_I:f(p\ell)=f(\ell)\ \forall\ell\}$. The Galois equivariance of $f$ makes $P$ normal in $P\Gamma$. Its orbits form a $\Gamma$-block system. In prime degree $d=p$ a fixed $p$-cycle exists in $\Gamma$ by transitivity and Cauchy. A transitive $P$ would have order divisible by $p$, and the Sylow $p$-groups of $P\Gamma$ have order $p$; normality would put **all** of them in $P$, including the selected cycle. Thus $P$ is intransitive and in fact **trivial** by primitivity.

The same proof works in **primitive degree six** with a single chosen **5-cycle**. Here are the group details. A primitive group of degree six has no nontrivial solvable normal subgroup: its last nonzero derived subgroup would be abelian and transitive, hence regular; a characteristic primary component would also have to be transitive, impossible in degree six. Thus $5$ divides $|\Gamma|$ by Burnside's $p^a q^b$ theorem (otherwise only $2,3$ occur). Likewise for every nontrivial $P\triangleleft P\Gamma$, since $P\Gamma$ is primitive. The Sylow $5$-groups have order $5$, so failure implies $P=1$. The $\Gamma$-normal closure of the selected 5-cycle is transitive by primitivity; the positive direction of §2 applies even though one label is fixed. Equivalently one may specialize to groups containing $A_d$ for $d\ge5$ and a 3-cycle: a nontrivial normalized $P$ must contain $A_d$, since $[P,A_d]\subseteq P\cap A_d$ and $C_{S_d}(A_d)=1$. Primitivity of $\Gamma$ is equivalent to no proper intermediate field in $E/\mathbf Q$. For projective K3s $dm\le21$, so with $m\ge3$ all **odd** degrees $>1$ are already prime; the sextic case is a genuine extra degree at the group-theoretic level.

**Explicit rational bound without interpolation over $k$.** For each bijection $u:[d]\to I$ let $H(u)$ be a rational linear combination with fixed weights of the values $f(u\circ v)$ over all injections $v:[k]\to[d]$ of the named blocks (here $k$ denotes their number). The vectors of values separate the bijections because $P=1$. Choose rational weights off the finitely many equality hyperplanes, so $H$ separates them too. For each $i$ the $(d-1)!$ values with $u(1)=i$ form disjoint nonempty sets for different $i$. Newton identities imply some $1\le a\le(d-1)!$ gives nonconstant
\[
 \sum_{u(1)=i}H(u)^a.
\]
Expand this statistic with output $e_i$. A term involves $2a$ copies of $t$ and $an$ matching edges after the determinants. Inclusion-exclusion over equalities of the $d$ labels followed by the marked-diagram argument costs at most $an$ copies of $K$; unused unmarked labels give numerical factors. Thus a bound, including the preliminary trace branch, is
\[
 \max\{2(d-1),\ 2(d-1)!(1+n b_{\max})\},\qquad
 b_{\max}=\begin{cases}(d-1)/2&d\text{ odd},\\d-1&d\text{ even}.\end{cases}
\]
This is an existence bound, not a fast algorithm. The cubic row/column argument avoids factorial growth. No common nonscalar from a collection can require different seeds in the odd prime or primitive sextic cases: failure on one suffices, and passing forces common signed symmetries. The same argument applies to the entire collection of pure projected cycle classes, without deciding which classes are algebraic.

## 6. Alternating volumes: exact field, not just a sufficient test

For **arbitrary** $d$ let $v_i$ be the unnormalized alternating tensor of an embedded $E$-basis, $\delta=\det\phi$ in that basis. Each rational Hodge class in $\bigwedge^m V$ is uniquely $\xi(x)=\sum_i i(x)v_i$ for $x\in E$: alternation kills any paired slots, including when $m$ is even. Contracting $m-1$ slots of $\xi(x),\xi(y)$ gives
\[
 (m-1)!\sum_i i(\delta xy)e_i.
\]
With divided antisymmetrizers the common constant changes. For any collection $\xi(x_a)$ the **exact** degree-two algebra generated is
\[
 F_0=\mathbf Q(\delta x_a x_b:a,b).
\]
Indeed products and linear combinations supply this field (a finite-dimensional unital subalgebra of a field is a field). Conversely labels restricting identically to $F_0$ have equal outer products of their coefficient vectors in orthonormal-volume coordinates. Those vectors agree up to one common sign, also for arbitrary collections by choosing a nonzero coordinate; if all vanish this is trivial. Every permutation within the fibres therefore has signed isometries fixing all the volumes. Its invariants in $E$ are exactly $F_0$ by separability. In particular one nonzero $\xi(x)$ generates the entire Hodge tensor algebra iff $\mathbf Q(\delta x^2)=E$. Once the field is available the blocks split after scalar extension, one volume gives all $w_i$ since all conjugates of $x$ are nonzero, and FFT plus rational descent finishes. This argument needs no primitivity.

For primitive $E$ the only bad nonzero inputs satisfy $\delta x^2\in\mathbf Q^\times$. They exist iff $\delta\in\mathbf Q^\times E^{\times2}$; their union with zero is a single rational line when $d$ is odd, or more generally when $E$ has no quadratic subfield (the ratio of two solutions has rational square). For quadratic $E$ there are two such lines when one exists. In any degree $d>1$, a generic rational $x$ generates: for each pair of distinct embeddings the equality of $i(\delta x^2)$ and $j(\delta x^2)$ is a proper polynomial condition, by splitting $E$; avoid their finite union. More sharply, for linearly independent $x,y$ in a primitive field the mixed field contains $y/x$, so the two volumes together suffice.

**HC quantifier.** A nonexceptional algebraic alternating seed in the prime case implies rational HC on all powers of this $S$ by the K3 decomposition. Conversely HC supplies such a seed, indeed the whole space. A *specified* exceptional algebraic seed cannot generate the field by itself; that is **not** an implication that HC fails for $S$. Other cycles may supply the field. Likewise a nonscalar from arbitrary even tensors alone need not give the orientations. See [the distinction between field and power HC](x-finite-galois-ref.md).

## 7. Two sharp obstructions to overextension

**Even-order rotation and mixing.** In quadratic degree write $E=\mathbf Q(\sqrt D)$, $A=v_1\otimes v_2$, $B=v_2\otimes v_1$. The rational Hodge seeds $A+B$ and $\sqrt D(A-B)$ are each stabilized by a signed swap (respective products of signs $+1,-1$). Their mixed contraction along the second volume and all but one slot of the first is a nonzero rational multiple of $\sqrt D(e_1-e_2)$, using $\delta_1\delta_2=N\delta$. Even **one** seed can pass all separate matching squares yet generate a nonscalar: use
\[
 T=A\otimes b_1+B\otimes b_2+\sqrt D(A\otimes b_2-B\otimes b_1).
\]
The two summands have disjoint equality patterns of the labelled positions, each separately signed-swap invariant, so every matching square passes. Contract one last-pair port against a slot of the first volume, moving the remaining port back to that slot: precisely $A+B$ survives. Tracing the last pair also gives $m(A+B+\sqrt D(A-B))$, recovering both. This works for any determinant squareclass.

Even **primitive quartic** permutation action alone does not rescue independent testing. Suppose $\delta$ is rational modulo squares and rescale the $v_i$ by embedded scalars so their common squared volume factor is rational. For trace-zero $0\ne x\in E$ set $x_i=i(x)$ and
\[
 T_0=\sum_{i\ne j}v_i\otimes v_j,\qquad T_1=\sum_{i\ne j}(x_i+x_j)v_i\otimes v_j.
\]
Both are rational. The first has full permutation symmetry. The second has signed transitive Klein-four symmetry: for $(12)(34)$ use signs $+,+,-,-$ on source blocks; within the two paired sets sums are fixed, and cross sums become the complementary pair sums, hence negate. Relabel for the other double transpositions. Mixed contraction as above gives block coefficients proportional to $\sum_{j\ne i}(x_i+x_j)=2x_i$. Thus independent failure is not necessary in this setting. These are formal Hodge examples under the indicated hypotheses, not assertions of geometric realization of any seed.

**Two copies need not extract even in the rank-21 nonnormal cubic.** Here is a lower example making the distinction from the quadratic *decision* test precise. Use polynomial notation for symmetric tensors in the compact coordinates, $y_i=q_i(z_i,z_i)$, $u=\sum y_i$, and let $H_i$ be the harmonic projection of $y_i^3$ in total degree six. Put
\[
 U_0=\sum H_i,\qquad W=\sqrt{\operatorname{disc} E}\,(y_1-y_2)(y_2-y_3)(y_3-y_1),\qquad X=\sum_i i(x)H_i
\]
for nonzero trace-zero $x\in E$. These are rational Hodge tensors; $W$ is harmonic since the Laplacian would give an alternating quadratic in three $y$'s. The three $y_i^3$ are independent modulo $u$ by substituting $y_3=-y_1-y_2$. Thus $X$ is nonzero in the standard permutation summand and $U_0,W$ are cyclic-invariant.

For the positive Fischer product (equivalently the tensor product form up to degree scalar), write $M_i(P,Q)=\langle P,N_i Q\rangle$, $N_i=y_i\partial_{y_i}$, and $M^0$ for the trace-free vector of the three entries. This is, up to a common nonzero factor, the trace-free output of pairing five slots: the Euler operator on block coordinates counts the slots on that block and is $2N_i$. The two vectors $M^0(U_0,X)$ and $M^0(W,X)$ span the rational trace-free plane. Here is a check. Write
\[
 H_j=y_j^3+A u y_j^2+u^2( B y_j+C u),\qquad A=-3(m+4)/(3m+8).
\]
The coefficient follows from the Laplacian modulo $u$; the form follows from harmonic projection by iterated Laplacians. Multiples of $u$ are orthogonal to harmonics. Hence for harmonic $P$,
\[
 M_i(P,H_j)=3[ i=j ]\langle P,y_j^3\rangle+A\langle P,y_i y_j^2\rangle.
\]
For $P=U_0$ the diagonal cubic pairing is $\|U_0\|^2/3$ and the off-diagonal monomial pairing is $-1/2$ that number by orthogonality to $u y_j^2$. The diagonal-minus-off coefficient is therefore nonzero since $3+3A/2\ne0$. For $P=W$ the diagonal vanishes and the off-diagonal entries alternate with a fixed nonzero magnitude (distinct radial monomials are orthogonal, $A\ne0$). Thus the two resulting vectors are respectively proportional to $(i(x))$ and its nonzero skew rotation in the real trace-free plane; both descend rationally.

Choose $a,b\in\mathbf Q$ cancelling $M^0(X,X)$ by twice this basis combination. Then $t=X+aU_0+bW$ has $M^0(t,t)=0$ since all pairings among the cyclic-invariant terms are scalar. It fails the rotor test, but harmonicity kills every internal trace, and symmetry leaves only the scalar five-slot pairing as a potentially nonscalar two-copy diagram. Finally tensor $t$ with any nonzero rational top volume of $V$ to give a **27-slot** Hodge seed. The rotor has determinant $+1$ so still fails; an odd number of copies cannot give an endomorphism by parity, and with two copies the two top volumes reduce to a determinant of metrics, returning exactly the previous two-copy obstruction. Thus even in rank 21 a uniform extraction bound cannot be less than **four**. No optimality of the linear upper bound is claimed, and the lower example makes no assumption of algebraicity of a top volume.

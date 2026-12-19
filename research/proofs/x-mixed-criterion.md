# X.11 · A mixed four-slot test for K3 correspondences

**Status.** Conditional on the indicated algebraic class; proof submitted for independent review. The test works without exception in the rank-seven-over-a-cubic target. It is **not** an unrestricted contraction theorem. The negative examples below concern generation from specified tensors, not nonalgebraicity of Hodge classes.

## 1. Statement and scope

Let $S_1,S_2$ be smooth projective complex K3 surfaces. Put $V=T(S_1)_{\mathbf Q}(1)$, $W=T(S_2)_{\mathbf Q}(1)$, with $T=\operatorname{NS}^{\perp}\subset H^2$, and use the polarizing sign of cup on both, denoted by $q,q'$. Suppose $V\simeq W$ as rational Hodge structures, but **no** rational Hodge isomorphism carries $q'$ to a rational multiple of $q$. This is stronger than asking that one chosen isomorphism not be a similarity. Write $E=\operatorname{End}_{\rm HS}V$, $d=[E:\mathbf Q]$, $m=\dim_E V$.

The input is the nonzero projection
\[
 t\in V^{\otimes3}\otimes W
 \quad\text{of a class in }\mathrm{CH}^4(S_1^3\times S_2)_{\mathbf Q}.
\]
No field action or Hodge identification is assumed algebraic. A **generated** class uses just $t$, the two metrics and inverse metrics, rational sums, permutations, exterior products and contractions, keeping the two surfaces distinct. We mean algebraicity of rational Betti classes, not identities modulo rational equivalence.

**Theorem.**

1. Suppose $E$ is totally real with no intermediate field strictly between $\mathbf Q$ and $E$. If $t_{\rm pair}=t-\operatorname{Alt}_{123}t\ne0$, then **all** Hodge maps $V\to W$ and both self fields are generated. Here $\operatorname{Alt}$ is divided alternation. The condition is automatic unless $m=4$. This includes all prime degrees, in particular **either** kind of totally real cubic at $m=7$. For that target, existence of the stated input, existence of one nonzero algebraic mixed map, and rational HC on $S_1\times S_2$ are equivalent. They imply rational HC on every product of these two surfaces with at most six factors in total. They do not formally supply the seventh determinant.
2. In totally real rank $m=4$ a nonzero pure alternating input alone generates **no** mixed map. The precise self field on each side is $\mathbf Q(a\delta x^2)$ in the coordinates of §4. It can be scalar even for nonsimilar polarizations. Given this input, existence of a nonzero algebraic mixed map is equivalent to existence of a nonzero algebraic pure four-volume on **either** surface. If both the pairing and alternating parts are nonzero in part 1, rational HC follows on all mixed powers.
3. For arbitrary totally real $E$, §§5–6 give an exact finite test for the generated self fields and mixed Hom. A nonzero pairing part forces a nonscalar on both sides except possibly for an imprimitive sextic, necessarily $m=3$. Even a pairing tensor can fail to generate a mixed map in degree four and can give only scalars in degree six (§7). Independently, if $E$ is already algebraic on $S_1$, a nonzero pairing part suffices for all mixed Hom in any degree.
4. For a CM endomorphism field, the stated input gives all mixed Hom and rational HC on all mixed powers, using the known pure-power theorem. This part does not require nonsimilarity.

The cubic rank-seven implication is already contained in the [twist audit, §§7–8](../reviews/viii-twist-ref.md), which treats more arities by a stabilizer argument. The proof here gives actual contraction formulas, including a short cubic calculation (§3), and treats other fields and four-volumes separately. [The twist construction](viii-twist.md) gives nonsimilar partners at the specified Picard-one period, not the mixed input.

## 2. Algebraic operations and the block test

The degree-zero and degree-four projectors use a point; for the divisor part of degree two use the inverse intersection matrix on a rational Néron–Severi basis. Subtract these from the diagonal to project to $T$ and obtain the inverse cup tensor, up to the chosen sign. Contraction is diagonal pullback and integration, and transposing a correspondence gives its cup adjoint. Thus the generated operations are algebraic. Calculations after extending scalars describe the span of rational outputs: a rational vector in this extended span belongs to the rational span by linear algebra. In particular a nonzero output after extension certifies a nonzero rational one. No individual embedding projector is granted as a cycle.

Each transcendental structure is simple: in a polarized decomposition the summand missing the period is entirely of type $(1,1)$ before twisting, hence zero by Lefschetz $(1,1)$. Fix a Hodge identification $J:V\to W$ for calculation only. By [Zarhin, Thms. 1.5.1, 1.6, 2.2.1 and 2.3.1](https://doi.org/10.1515/crll.1983.341.193), $E$ is totally real or CM and the adjoint on it is respectively identity or conjugation. Write $a=J^\dagger J$. It is totally positive in the adjoint-fixed field by the positive Hodge metrics. On identifying the two self fields via $J$, every nonzero mixed Hodge map is $f=Jb$, $b\in E^\times$, and
\[
 f^\dagger f=ff^\dagger=a b^* b\notin\mathbf Q.                 \tag{1}
\]
Here and below equalities on the two sides use this identification. In particular a nonzero algebraic mixed map gives a nonscalar on both sides, not necessarily the full field in composite degree. Its inverse is algebraic too: $(f^\dagger f)^{-1}f^\dagger$ uses a rational polynomial in the invertible endomorphism. A mixed map gives a four-slot input by adjoining $q^{-1}$.

For later use, view $t$ as $A:V^{\otimes3}\to W$ by lowering the three $V$ slots. If the Hodge tensor $U=J^{-1}A$ on $V^4$ is independently algebraic, then $AU^\dagger=JUU^\dagger$ is a nonzero algebraic mixed map: $U$ is onto by simplicity, and Hodge adjoints are adjoints for the positive metrics. For CM fields use [Varesco, Cor. 2.3](https://arxiv.org/html/2203.09778v3#S2.Thmthm3) on $S_1$, then compose with the algebraic field and transport the pure-power result by the algebraic inverse. In the real case the same argument applies to $t_{\rm pair}$ if the self field on $S_1$ is algebraic, since after transport the pairing part is a sum of products of degree-two tensors from that field. This description follows from the orthogonal invariants below. The argument does **not** use $J$ as an algebraic operation.

### 2.1. Obtaining the right block size without assuming the field action

Henceforth $E$ is totally real. Now $a\notin\mathbf Q^\times E^{\times2}$ by (1). In particular $d>1$. We have $m\ge3$ and $md\le21$ (see [Bayer-Fluckiger–van Geemen–Schütt, Lemma 11.1](https://arxiv.org/html/2401.04072v3#S11.Thmtheo1)). Over $\overline{\mathbf Q}$ the $E$-blocks $V_i$ are mutually orthogonal, and the Hodge group on the two copies is the diagonal product of $\mathrm{SO}(V_i)$ via $J$, by Zarhin and the Hodge identification. The special orthogonal first fundamental theorem gives just pairings in four slots and, **only for $m=4$**, one volume on any single block. Indeed a three-volume leaves one unpaired vector, also when another label is available. Pairing terms pair two of the first three slots symmetrically and vanish under their alternation. See [Schrijver, §5](https://arxiv.org/pdf/math/0604240#page=7) and [Varesco, Thm. 2.16](https://arxiv.org/html/2203.09778v3#S2.Thmthm16).

Form the rational map on skew endomorphisms
\[
 L(X,Y)=(X_{(1)}+X_{(2)}+X_{(3)}+Y_{(4)})t,
 \qquad \mathfrak g=\ker L\subset\mathfrak{so}(V)\oplus\mathfrak{so}(W).
\]
This is a Lie algebra containing the diagonal block Lie algebra $\mathfrak h$. Both projections of $\mathfrak g$ are injective. Indeed $(0,Y)$ in it gives $YA=0$, so $Y=0$ by surjectivity of $A$. A kernel on the other side cannot meet the block Lie algebra on $V$ nontrivially, by subtraction of a diagonal element. As an $\mathfrak h$-module the remaining skew space on $V$ is the sum of the pairwise inequivalent irreducibles $V_i\otimes V_j$ for $i<j$, absent in the block Lie algebra by their two-factor support. This uses irreducibility of the standard representations, not simplicity of $\mathfrak{so}_4$. Thus any remaining kernel contains a whole off-block summand; brackets within that summand give nonzero block rotations, a contradiction.

Each projection contains the block Lie algebra and a selection of these off-block summands, the **same** selection by equivariance and injectivity. Edges $ij,jl$ with distinct ends give $il$ by bracket (contract the common vector of nonzero norm). Thus the components are complete graphs. Their Galois-stable partition is restriction of embeddings to a subfield $F\subseteq E$: in a normal closure take the fixed field of the setwise stabilizer of the component containing the chosen embedding. Put $k=[F:\mathbf Q]$, $M=m[E:F]$. The first projected algebra is $\bigoplus_{i\in I}\mathfrak{so}(U_i)$ on the $F$-blocks, now indexed by $I=\operatorname{Hom}(F,\overline{\mathbf Q})$.

The graph identifies these projected Lie algebras by a rational Hodge isomorphism $B=Jb$. Here are details to avoid assuming that an abstract Lie isomorphism respects the vector representation. In the original fine blocks and $J$ coordinates, on each selected edge the component $X_{ij}:V_j\to V_i$ becomes $Y_{ij}=\lambda_{ij} X_{ij}$ by the scalar commutant. Skewness gives $a_i\lambda_{ij}=a_j\lambda_{ji}$, with $a_i=i(a)$ in the fine indexing. Brackets within an edge and along two edges give respectively $\lambda_{ij}\lambda_{ji}=1$ and $\lambda_{ij}\lambda_{jl}=\lambda_{il}$, since the graph is identity on block rotations. Hence $\lambda_{ij}=b_i/b_j$ inside each component. Equivalently the linear equations $YB=BX$ on $B\in JE$ have a nonzero solution after scalar extension. They are rational, so have a nonzero rational solution, automatically invertible. Thus
\[
 \beta=B^\dagger B=ab^2\in F^\times,\qquad
 \beta\notin\mathbf Q^\times E^{\times2},\qquad k>1.             \tag{2}
\]
Indeed the entries $a_i b_i^2$ agree on every component. In the absence of proper intermediate fields $F=E$ and one may use $B=J$. Lie invariance now gives invariance under the connected product $\prod_i\mathrm{SO}(U_i)$ acting diagonally through $B$. Neither $B$ nor any block splitting is an algebraic input.

### 2.2. Constructing equality of labels

Give each skew space the form $-\operatorname{tr}(XY)/2$. The orthogonal projector $\Pi$ onto $\mathfrak g$ is a rational polynomial in $L^\dagger L$ selecting zero. Indeed on the positive real forms fixed by $v\mapsto C\bar v$, with $C$ the weight-zero Weil operator on each space, the forms are positive and $t$ is real: multiply the real $(-1)$-space of $C$ by $\sqrt{-1}$, and use $C^{\otimes}t=t$. Thus the kernel is unchanged and the Gram is diagonalizable. Use the minimal polynomial to separate zero from its other roots. If $p$ is first projection, the nonzero spectral projector of $p\Pi p^\dagger$ is the projector onto $p\mathfrak g$, by the same positivity argument. All these operations use metric diagrams with rational coefficients (direct-sum matrices just add their components).

Extend this last projector by zero on the symmetric square and double it, obtaining $K$ on $V^{\otimes2}$. It vanishes on distinct labels and is $1-\tau$ on a common label, with $\tau$ the flip. Rewire by $q$ so $\Omega_{ab,cd}=K_{ac,bd}$ in orthonormal coordinates. On a common label $\Omega=R-\tau$ with $R$ contraction followed by inverse pairing, $R^2=MR$, $R\tau=R$. Consequently, as in [X.6, §3](x-single-seed.md),
\[
 P_{=}=\frac{\Omega^2-(M-2)(\Omega-K)}{M-1}
       =\sum_{i\in I}e_i\otimes e_i,                              \tag{3}
\]
where $e_i$ projects onto $U_i$. The **sum** is generated. The same construction is available on $W$.

## 3. Extracting the pairing terms; the short cubic proof

Write $b_i=q_i^{-1}$ on the coarse block $U_i$, $D_i=(1\otimes B)b_i$, and $\beta_i=i(\beta)$. By the same four-slot invariant calculation, with $\{r,s,l\}=\{1,2,3\}$,
\[
 t_{\rm pair}=\sum_{r=1}^3 T_r,\qquad
 T_r=\sum_{i,j\in I} c^r_{ij}(D_i)_{r4}(b_j)_{sl}.               \tag{4}
\]
These coefficients are unique and Galois equivariant, hence in the totally real normal closure of $F$. For $i\ne j$ impose equality of $s,l$ and inequality of $r,s$ by (3); this generates the off-diagonal sum for that $r$. On the all-equal part, tracing $s,l$ gives
\[
 \sum_i\big((M-1)c^r_{ii}+\sum_h c^h_{ii}\big)D_i.
\]
Invert the three-by-three matrix $(M-1)1+\mathbf 1\mathbf 1^t$; it has eigenvalues $M-1,M-1,M+2$. This proves independence on common labels and produces $\sum_i c^r_{ii}D_i$. Adjoin $q^{-1}$ and require equality with the retained $V$ label to recover the diagonal part of $T_r$. In particular **each $T_r$ is generated**. Ordinary traces of $t$ alone need not work.

Suppose $d=3$ and $t_{\rm pair}\ne0$. Then $F=E$. Any nonzero diagonal output finishes by (1) and primality. Otherwise choose a nonzero $T_r$ and abbreviate $c=c^r$. Tracing the paired slots gives $M\sum_i(\sum_{j\ne i}c_{ij})D_i$. If this is zero, the two off-diagonal entries in every row are opposites and nonzero, by Galois transitivity. Contract two copies of $T_r$ along slot 4 and the two paired slots, leaving the two $r$ slots on $V$. The resulting endomorphism has entries
\[
 M\beta_i\sum_{j\ne i}c_{ij}^2=2M\beta_i c_{ij}^2\quad(j\ne i).
\]
They cannot be scalar. Indeed if $\beta_i c_{ij}^2=v\in\mathbf Q^\times$, then the column products $z_j=\prod_{i\ne j}c_{ij}$ are the embeddings of $z\in E$ and satisfy $z_j^2=v^2\beta_j/N_{E/\mathbf Q}\beta$, contradicting (2). This gives $E$ on $V$. Apply any nonscalar of this field to one paired slot and trace the pair again. In row $i$ the coefficient is now $M c_{ij}(h_j-h_l)$ for the other two labels $j,l$, where $h_j,h_l$ are distinct conjugates of the chosen element. This is the required nonzero algebraic mixed map.

Now (1), composition and rational linear combinations give both self fields and the entire mixed Hom. The converse from HC uses the nonzero Hodge identification; the other Künneth pieces on a pair are accounted for by points and divisors. On products with fewer than $m$ factors only metric pairings occur in the pure slots, so all Hodge classes are algebraic by transport and the orthogonal invariant theorem. At $m=7$ the four-slot seed consists only of pairings. Independent simultaneous orthogonal reflections on matching blocks preserve all such tensors and change the corresponding volume. Thus even all the pairings do not generate the seventh determinant.

## 4. The four-volume is different

Let $t_{\rm vol}=\operatorname{Alt}_{123}t\ne0$. Necessarily $m=M=4$, so $F=E$; use $B=J$ and $\beta=a$. Write $q=\operatorname{Tr}_{E/\mathbf Q}\phi$ by trace duality and self-adjointness, $\delta=\det_E\phi$ in an $E$-basis, and $\omega_i$ for that embedded basis's **undivided** alternating four-tensor. For a unique $x\in E^\times$,
\[
 t_{\rm vol}=\sum_i i(x)(1^{\otimes3}\otimes J)\omega_i,
 \qquad u=a\delta x^2.                                            \tag{5}
\]
This follows by Galois descent of the individual volume lines in this basis. The combination $u$ is unchanged by basis change or rescaling the identification with the corresponding change of $x$. Contract two copies over the first three slots to leave a $W$ endomorphism, or over slot 4 and two $V$ slots to leave a $V$ endomorphism. Both are $3!u$: two orthonormal alternating symbols contracted in three indices give $3!$ times the identity, the basis volume contributes $i(\delta)$, and the $W$ metric contributes $i(a)$, including when lowering the output. This gives $\mathbf Q(u)$ on each side.

For the pure volume alone this is exact. In each block take a reflection $g$ on $V$ and $-JgJ^{-1}$ on $W$, with identity elsewhere. The two signs cancel on (5), but change the sign of the corresponding mixed map, killing every possible generated mixed output. Also any permutation $p$ preserving the entries of $u$ lifts to isometries fixing (5): take $g_i:U_i\to U_{pi}$ isometric and $h_i J=\lambda_i Jg_i$ with $\lambda_i^2=a_i/a_{pi}$. Under $g_i$ the basis volume acquires a factor with square $\delta_i/\delta_{pi}$, and its sign can be chosen freely. Equality of the $u$ entries is exactly equality of the required squares. Thus generated self maps are constant on the fibres of $u$, which gives precisely $\mathbf Q(u)$ by separability. The scalar exception is $a\delta x^2\in\mathbf Q^\times$, possible iff $a\delta\in\mathbf Q^\times E^{\times2}$. In odd degree the exceptional nonzero $x$ then form one rational line minus zero: the ratio of two solutions has rational square.

**What would remove the obstruction?** Given (5) algebraic, contract it over its three $V$ slots with an algebraic $\sum_i i(y)\omega_i\ne0$. This gives $3!J(\delta xy)$. A pure $W$ volume suffices too. First make the reverse mixed volume from three copies of (5): keep one $V$ slot on copy 1, connect that copy to copies 2 and 3 by one $V$ pair each, and connect copies 2 and 3 by two $V$ pairs. Locally the calculation is
\[
 \sum_{p,q,r,s}\epsilon_{a p q A}\epsilon_{p r s B}\epsilon_{q r s C}
       =2\epsilon_{a A B C}.
\]
The result is $2\sum_i i(\delta x^3)(1\otimes J^{\otimes3})\omega_i$, so contracting with a nonzero pure $W$ volume again gives a nonzero mixed map. Conversely any algebraic mixed isomorphism and its algebraic inverse transport (5) to nonzero pure volumes on both sides. This proves the stated equivalence, without granting that any pure volume exists algebraically. With the whole field, one such volume generates the individual volumes after extension of scalars, hence all Hodge tensors by the special orthogonal invariant theorem. This proves the all-powers assertion when both parts occur and the pairing part gives the whole mixed Hom.

## 5. An exact finite test for any nonzero pairing part

Retain the **coarse** blocks in §§2–3. Define the tables
\[
 H^{rs}_{ijl}=\beta_i c^r_{ij}c^s_{il},\qquad u_i=i(u)
 \quad\text{(put $u_i=0$ if there is no volume)}.                 \tag{6}
\]
Let $P\subseteq S_I$ preserve all these tables, with the three labels permuted simultaneously and the slot names $r,s$ unchanged. It is normalized by the Galois permutation group $\Gamma$ of $F$, by equivariance. Put
\[
 F_0=\{h\in F:i(h)\text{ is constant on each }P\text{-orbit}\}.
\]
For each $p\in P$ and $i$, there is a unique $\lambda_i(p)$ such that
\[
 c^r_{pi,pj}=\lambda_i(p)c^r_{ij}\quad\text{for every }r,j,
 \qquad \lambda_i(p)^2=\beta_i/\beta_{pi}.                         \tag{7}
\]
Indeed no combined row is zero, and (6) compares its whole outer product. When $pi=i$ the sign in (7) is a character of the point stabilizer $P_i$.

**Test.** The generated self fields are both $F_0$. The generated mixed space is zero if the stabilizer sign is nontrivial, and otherwise is $fF_0$ for any nonzero generated mixed map $f$. It suffices to check one $i$, by Galois transitivity. In particular $P=1$ gives the full mixed space exactly when also $F=E$.

**Upper bounds.** Generated maps intertwine $\mathfrak g$, so are block scalars or block multiples of $B$. Each $p\in P$ acts by some isometries $g_i:U_i\to U_{pi}$ and $h_i B=\lambda_i(p)Bg_i$ on the corresponding $W$ blocks. These fix (4) by (7); choose the determinant signs of $g_i$ to fix (5) too, as in §4. Thus self maps are orbit-constant and the mixed coefficients transform by the indicated row factors. A nontrivial stabilizer sign forbids any rational mixed isomorphism. Otherwise there is at most one dimension per orbit after scalar extension.

**Realizing the bounds.** Contract just the $W$ slots of $T_r,T_s$ in (4), reordering the three remaining pairs. This gives exactly $\sum_{ijl}H^{rs}_{ijl} b_i\otimes b_j\otimes b_l$, hence the diagonal table operator on three $V$ wires by lowering one slot per pair. The unary $u$ is available by §4. These operators and (3) give the indicator of any $P$-orbit of one or two labels after scalar extension, as follows:

* Use $k$ identity wires and impose distinct labels on all pairs using $1-P_{=}$. On a reference ordering of all labels prescribe the values of every table on every ordered selection of positions. Repeated indices can use extra identity wires required equal by (3), then traced and divided by $M$.
* Impose each value by the Lagrange polynomial that is one there and zero at the other distinct entries of that table. Exactly the $P$-translates of the reference ordering survive. Trace out all but the desired position or pair and divide by the common multiplicity and the trace factors $M$. Equal-position pairs are obtained using (3).

In particular the self algebra on $V$ is exactly $F_0$ by descent, of dimension the number of orbits. To transfer it, choose $T_r\ne0$ and insert the self map $h$ on its distinguished $V$ slot. Contract all three $V$ slots against a second $T_r$. On $W$ this gives the diagonal entries
\[
 M h_i\beta_i\sum_j(c^r_{ij})^2.
\]
The result for $h=1$ is invertible: the coefficients are totally real and every row of this $T_r$ is nonzero by Galois transitivity. Invert by a rational polynomial and compose. Finally choose $c^r_{ij}\ne0$ and impose the orbit of $(i,j)$ on the distinguished $V$ slot and one paired slot of $T_r$. Trace the paired slots. If the stabilizer sign at $i$ is trivial, the surviving coefficients in row $i$ are all equal and nonzero, so this gives a nonzero mixed output. The descent observation of §2 applies to the interpolation: no algebraic-number coefficients must be allowed in the resulting rational cycles. Multiplying a nonzero rational output by $F_0$ attains the upper dimension bound.

## 6. Why primitive fields pass

A primitive Galois action on $I$ means that $F$ has no proper intermediate field. Then the $P$-orbits are a $\Gamma$-invariant partition, so $P$ is trivial or transitive. We exclude transitivity. If $P$ were transitive, a nonzero mixed output would contradict (1) because $F_0=\mathbf Q$. Thus a point stabilizer must act by a negative sign in (7), at every point. Fix a nonzero $T_r$ and put $R=\{(i,j):c^r_{ij}\ne0\}$. Each row has even positive size $s$ and omits its diagonal, since the negative sign pairs opposite nonzero entries. Every column has the same size $s$, by transitivity and counting. The relation is both $P$- and $\Gamma$-invariant. Recall $2\le k\le7$.

**Odd $k$.** Let $N$ be the zero-one matrix $N_{ji}=[(i,j)\in R]$. The products $\prod_{i:(i,j)\in R}\beta_i(c^r_{ij})^2$ are constant by $P$ and hence rational by Galois. Therefore the multiplicative operator $D_N(z)_j=\prod_i z_i^{N_{ji}}$ sends $\beta$ into $\mathbf Q^\times F^{\times2}$: the column products of $c^r$ descend to $F$. If $\ker(N\bmod 2)$ consists of the constants this is impossible. Indeed over $\mathbf F_2$ the sum-zero subspace complements the constants and is preserved by $N$ because the column sums are even. On it $N$ is invertible, so some power is identity there and zero on constants. Over the integers that power is $1+\mathbf 1\mathbf 1^t+2L$ for a Galois-equivariant integral matrix $L$. Iterating $D_N$ preserves $\mathbf Q^\times F^{\times2}$, but that iterate on $\beta$ equals $\beta\,N_{F/\mathbf Q}(\beta)D_L(\beta)^2$, contradicting (2).

For $s=k-1$ the kernel assertion is immediate. For $s=2$ each column joins its two row labels, and the kernel consists of functions constant on connected components. The graph is connected by primitivity since it has an edge. This leaves only $k=7,s=4$. The missing off-diagonal relation has outdegree two. A seven-cycle in $\Gamma$ exists by transitivity and Cauchy's theorem, so in cyclic coordinates its two steps, after rescaling, are $1,b$. If $b=-1$, the kernel equation on sum-zero vectors is $x_{i-1}+x_i+x_{i+1}=0$, forcing period three, hence zero. Otherwise interchanging the steps and rescaling reduces to $b=2$ or $3$. The two arcs out of each vertex are distinguished by existence of a walk of length $b$ to their endpoints: $b$ steps of size one reach $b$, while no such walk reaches $1$ modulo seven (the possible sums are $2,3,4$ or $3,5,7,9$ respectively). Every automorphism therefore preserves the successor, so a point stabilizer is trivial, also impossible.

**Even $k$.** For $k=2$ no $s$ is possible. For $k=4,6$ and $s=k-2$ the unique missing off-diagonal neighbour defines a fixed-point-free permutation commuting with $\Gamma$. Its cycles contradict primitivity unless it is a single cycle; in that case its square gives a nontrivial invariant partition. For $k=6,s=2$ the number of reciprocal neighbours at each vertex is $0,1$ or $2$. In the first case the unused undirected pairs form a matching, in the second the reciprocal pairs do, and in the third there is a union of cycles. Even a connected six-cycle has its invariant bipartition. This finishes the primitive proof. Applying it to $E$ itself gives part 1, since then $F=E$.

**Quartic qualification without primitivity.** Even when $k=4$ is imprimitive, $P$ cannot be transitive. Otherwise $s=2$, and the negative stabilizer sign exchanges the two supported columns of each row. Their entries are opposites, with $\beta_i(c^r_{ij})^2=v\in\mathbf Q^\times$ by transitivity. The Galois stabilizer of $i$ fixes the other omitted column, so its action on $c^r_{ij}$ is its permutation sign. Dividing by a square root of the field discriminant (the determinant of the embedding matrix of an integral basis) gives an element of $i(F)$. Thus $\beta\in\mathbf Q^\times F^{\times2}$, again impossible. Since the remaining possible proper degrees $k>1$ below seven are prime, a nonzero pairing part can leave only scalars **only** for $k=d=6$ imprimitive, where $m=3$.

## 7. Formal limits on actual K3 Hodge structures

The following examples specify **rational Hodge tensors**, not algebraic input cycles. In particular they refute unrestricted generation, not the geometric implication by other methods.

For the examples use an $E$-form $\phi$ of signature $(m-2,2)$ at one place and positive definite elsewhere (the minus-cup convention), and its twist $a\phi$ with $a\gg0$. For $md\le18$ the two negative trace forms embed separately into the rational K3 lattice by [Bayer-Fluckiger–van Geemen–Schütt, Lemma 2.3](https://arxiv.org/html/2401.04072v3#S2.Thmtheo3): signatures fit and codimension is at least four. Use the **same** very general period line on the active quadric; its orthogonal Hodge decomposition is unchanged by the twist. The marked period theorem realizes both on projective K3s with full end field $E$ and transcendental rank $md$; see [ibid., proof of Thm. 12.2](https://arxiv.org/html/2401.04072v3#S12.Thmtheo2). Explicitly, rational vectors perpendicular to the period in the chosen trace space are excluded by countably many proper hyperplanes. A rational endomorphism preserving every line of the active quadric must be scalar on its span, by irreducibility and the finite union of eigenspaces; Galois propagation makes it a block scalar in $E$. Exclude the proper loci for the remaining rational endomorphisms. The complement in the K3 lattice has a positive rational class. There is no assertion about a common integral marking.

* **Pure four-volume, even for a cubic.** Take a totally real cubic $E$ and $a\gg0$ not rational modulo squares, for instance with valuation parities $(1,0,0)$ at a completely split prime by weak approximation. Choose $s$ negative only at the active place and set $\phi=\langle s,s,1,a^{-1}\rangle$. With $J$ the common identification, $\delta=s^2/a$ and $x=1/s$ in (5) give $u=1$. Nonsimilarity alone does not preclude the scalar exception.
* **Pairing with a nonscalar but no mixed output.** Take $L=\mathbf Q(\sqrt2)$, $E=L(\sqrt3)$, $a=3+\sqrt2$, $m=3$. An element of $L$ square in $E$ is a square or three times a square in $L$ by expansion. The norm $7$ therefore rules out $a\in\mathbf Q^\times E^{\times2}$. Use $\phi=\langle s,s,1\rangle$ with signs as above. In the original fine blocks take just one pairing pattern (4) with $B=J$, $c_{ij}=j(\sqrt3)$ if $i,j$ restrict differently to $L$, zero otherwise. This is Galois equivariant. Swapping the two labels over one place of $L$ preserves the tensor if one uses row factor $-1$ on the other fibre and $+1$ on the swapped fibre, as in (7). These are actual testing isometries since $a$ is constant in each fibre. Thus signs kill every mixed output. Contracting the two paired slots and the $W$ slot across two copies gives entries $6ma_i$, so exactly $L$ is generated on $V$ (similarly on $W$).
* **Pairing with only scalars.** Let $L$ be a cyclic totally real cubic, $\rho$ a generator, and choose $u\gg0$ in $L$ with valuation parities $(1,0,0)$ at a completely split prime. Set $E=L(\sqrt u)$, $a=1/\rho(u)$, $m=3$ and use the same signature prescription. If $a$ were rational times a square in $E$, it would be in $\mathbf Q^\times L^{\times2}$ or $\mathbf Q^\times uL^{\times2}$ by expansion. Its singleton parity at a **different** place excludes both. In one pairing pattern take $c_{ij}=j(\sqrt u)$ when $j|_L=(i|_L)\circ\rho$, zero otherwise. Again this descends. Each row has two opposite entries with $a_i c_{ij}^2=1$ on the support. Every permutation of the three two-element fibres preserving cyclic order, with arbitrary bijections inside them, preserves the row outer products (6), so lifts by (7) to isometries fixing the tensor. They are transitive, allowing only scalar self outputs; swapping the successor fibre flips the row sign at a fixed label. No mixed map is generated.

In particular the unrestricted geometric question in the obstructed cases is not decided by these symmetries: new cycles need not be fixed by them. For the nonnormal cubic Picard-one problem there is no such obstruction in four slots, but **the nonzero algebraic mixed input itself remains to be constructed**.

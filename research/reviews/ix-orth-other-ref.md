# Referee report: the five orthogonally rigid shapes

**Verdict.** I find the two-row classification, the integral realizations and the obstruction at 3 correct under the stated hypotheses. I independently enumerated the spectra with full seven-entry Horn tests, and recomputed the Gram determinants and their real signs by exact arithmetic. Neither example has a scaled rational trace isometric to the primitive degree-two form, even after restriction to a finite-index subgroup. This is a representation-level result, not a computation of the Hodge numbers.

Two clarifications are worth making. The equivalence is for **SO-normalized** triples, up to the stated puncture and embedding choices and isometry after field rescaling, not a count of sign twists, lattices or fixed-scale forms. Write the last monodromy assertion as “the full group $\mathrm{SO}(\Phi)$ over $E$ (geometric type $B_3$)”: the notation $\mathrm{SO}_7$ might suggest a split group over $E$, which the local calculation rules out. Also, in §6 one should not literally interchange $b,c$ in the already cancelled (7). The uncancelled two-pole formula below removes this ambiguity.

## 1. Field and rank tests

Each finite-order operator is semisimple. The moving space $W$ is the orthogonal complement of the fixed space, hence nondegenerate and defined over $E$. The projector onto the $B$-fixed line can be formed by averaging powers of $B$. At a definite place the compression of this projector is positive semidefinite of rank one: otherwise that line is orthogonal to $W$ and is fixed by both operators. Its trace $l$ belongs to $E$ and is positive at **each** compact place. Choosing a unit vector in its image for a Euclidean calculation need not give an $E$-vector.

The reduced factor for $X-AB$ is
\[
 I-(R-I)(M-I)/2=(R-I)(J-M)/2.
\]
This proves both the determinant formula and the kernel assertion off the spectrum of $B$ (the two rectangular factors identify the kernels of $I-UV$ and $I-VU$). The pair numerator before compression is $yI+B-B^{-1}$. In II–IV at $X=-1$ one may lower an index using **the same** Gram matrix $D$ for the skew maps $M-J$ and $J$. The quotient of their determinants is the square of the quotient of the Pfaffians of $D(M-J),DJ$. In rank four $\det J=k^2$ and $\det(I-J)=(1+k)^2$; in rank two their quotient is $(2+a)/4$. This gives the stated first square tests, including the vacuous zero in IV. The two simple traces of 011 in II need not individually lie in $E$; only $(2+c)(2+e)$ is used. Elsewhere the nonreal pairs at one point are distinguished by multiplicity, so their traces do lie in $E$.

For III–IV, at $s=c$ the determinant of the bottom three-block is $y(y^2+r^2)$, so $r^2=G$ and this block has rank two. The left and right null directions on the plane transverse to $r$ are the opposite circular lines. Both must annihilate the corresponding off-diagonal vector, giving $p=\rho r$. The remaining two-block has determinant zero precisely for $\rho^2=1+h/(c-2)$. There is no descent by arbitrary choice of a square root: in the oriented basis $\operatorname{Pf}(DL_c)/\operatorname{Pf}(DJ)=\rho G/k$. A change of basis multiplies both Pfaffians by the same determinant, so $\rho\in E$, including when it vanishes.

In the four-block determinant the two factors become $(s-c)(F+h-2\rho q)$ and $(s-c)(F-2q)$; the subtracted cross term is $(s-c)^2(\rho-1)^2(kG-q^2)$. At $s=-2$ the dot product is
\[
 (2+c)\{\rho(2-c)+(1+\rho)q+(2+c)k\}.
\]
The signed root $\zeta$ can again be taken from this Pfaffian ratio. Substitution of the linear coefficient gives (3) without dividing by $1+\rho$. As $h>0$, $\rho\ne1$; hence also $1-\zeta/(2+b)\ne0$. Using $1+k=4/(2-a)$ proves the second square test, even at $e=-2$. In the indicated III example the norm is $3^3\cdot7$, not a square.

For V the cyclic reorder and two negations give $-21,03,-021$, retaining product one. The rank-one matrix at $c$ has symmetric part of rank at most two, forcing $d_c=0$. Its first row and column then vanish by rank one and skew off-diagonal entries. The axial part has squared length $4-c^2$. Separating the parallel and transverse parts of $j$, the determinant bracket is
\[
 s+c-2p+(s-c)p^2/(4-c^2)+(s-2)(k-p^2/(4-c^2)),
\]
exactly that in §3. Thus (4) follows, with $p=-\operatorname{tr}(L_cJ)/2\in E$. At a compact embedding with $a<c$, $k<(2+c)/(2-c)$ implies $|p|<2+c$. The sign constraint is therefore strict.

## 2. Compact places and independent certificate

I checked [Agnihotri–Woodward, §§2–3, Thm. 3.1](https://arxiv.org/pdf/alg-geom/9712013#page=5) and in particular [Thm. 5.3](https://arxiv.org/pdf/alg-geom/9712013#page=10). Their alcove is decreasing, sum zero, spread at most one, and the right side for a constant map meeting the indicated general Schubert cells is zero. In the order of IX.26a the first partitions are single rows of lengths $6,4,5,5,4,3,4$. The second partitions and complements of the third are respectively

| second | complement |
|---|---|
|0|6|
|31|53|
|30|53|
|40|54|
|41|54|
|421|442|
|320|432|

Each difference is the required horizontal strip. This verifies the nonzero classical coefficients; only necessity is used. A definite realization gives an $\mathrm{SU}(7)$ triple after choosing a positive metric. Right-translating the derivative on conjugacy classes gives as its annihilator the intersection of the Lie centralizers conjugated by the preceding partial products, equivalently the joint centralizer. Absolute irreducibility and trace zero kill it. This argument works on alcove walls: fix diagonalizing bases and let the seven phases vary in the trace-zero hyperplanes, using the conjugating matrices as the implicit-function variables. Every sufficiently nearby alcove tuple is feasible. For a first index set containing 1 the vertex cut at 1 makes its sum positive; for 27 and 267 the cut at 2 does so. The other two vertices can be zero. Interpolation rules out equality. For a permutation move this vertex to the corresponding factor. Central translates of product one and Hurwitz interchanges preserve irreducibility.

I used a separate enumeration, not the compact coefficient-map or its pruning. A nonreal inverse pair of order $n$ has rational orbit size $\varphi(n)/2$. Over a cubic this is unchanged or divided by three, the latter only if the cubic is contained in the real cyclotomic field (use Galois restriction and intersection). The only singletons are the rational orders $3,4,6$, plus $d,2d$ for $d=7,9$ when that cubic is available. Only 011 permits a genuine orbit of size two. In addition to any two distinct singletons it permits the whole orbits of $5,8,10,12$, and the cubic two-pair blocks of $21,28,42$ for $d=7$, $36$ for $d=9$, $13,26$ for $d=13$. This follows from $\varphi(n)\in\{2,4,6,12\}$; no three-distinct-pair orbit fits. Thus the $19$ column here is just the unsplit case and also checks arbitrary noncyclotomic cubics. No rational-spectrum case was discarded.

For reproducibility I used denominator $32760$ and multipliers $23,29,41$ for $d=7,9,13$ respectively (identity for the unsplit column), identifying a numerator with its negative. On each listed split two-pair order the six successive powers on $1/n$ give all six inverse pairs, grouped by indices $j,j+3$ for $j=0,1,2$. The two compact lists are the first and second multiplier images of the active one. The numbers of spectra for a single-trace shape, 021 and 011 are $(9,72,49),(9,72,43),(3,6,13),(3,6,7)$ respectively. For each central shift $i/7$ I sorted the seven residues in $[0,1)$, subtracted one from the largest entries in number equal to the integral sum, and sorted again. I tested the seven strict sums with six permutations and all 49 shift triples of sum zero modulo 7, at both places. Equivalently the original certificate rotates the decreasing entries by $i$, adds $i/7$ and subtracts one on the wrapped entries; its pruning is valid since each positive variable is at most $1/2$ and the reduced coefficients lie in $\{-1,0,1\}$.

For an allowed orbit of size $m$ of order $n>2$ I computed the actual norm of the product of $2\pm\tau$ as $\Phi_n(\mp1)^{3m/(\varphi(n)/2)}$, by pairing inverse primitive roots. The order-two zero was handled directly. The following entries are **compact / first norm / all norms**, with I unordered in its two 021 points and with the sole test counted twice where applicable.

| conductor | I | II | III | IV | V |
|---|---:|---:|---:|---:|---:|
|7|6/4/4|3/0/0|64/5/0|1/1/0|9/1/1|
|9|0/0/0|4/0/0|29/3/0|3/3/0|13/4/4|
|13|0/0/0|1/0/0|4/0/0|1/1/0|2/0/0|
|19|0/0/0|1/0/0|4/0/0|1/1/0|2/0/0|

There was no $b=c$ after compact filtering in III, IV or twisted V. The surviving orders before the norm step are among $2,3,4,5,6,d,2d$ for $d=7,9$ and just the first five for the other columns; order five occurs as the complete pair in II. This justifies the shorter norm table in the note. A square norm is only a necessary condition, as used here.

I get precisely I.1–I.4 after the permissible interchange. In V all survivors have $b=0$. In the twisted order $(a,c,e)$ they are $(-w,1,-1)$ for both conductors, and $(-1,1,-w),(-1,w,-1),(-w,w,-w)$ for 9 only. Since $2+w=u^2$, (4) gives $\pm6/u$ for the first and $\pm2u$ for the other three as values of $p-(2+c)$. At both compact embeddings $a<c$ (for conductor 9 both $t,u$ are positive). The conjugates of $u$ there have opposite signs. No *single field element* on either branch can have the required signs.

## 3. I: signs, uniqueness and realization

At $d\notin\{b,c\}$ the double kernel gives $M=J$, not just vanishing determinant. Choose a nonzero $E$-vector in the compressed fixed image and multiply the form by the inverse of its norm, nonzero by definiteness at a conjugate place. Then $W$ has Gram $\operatorname{diag}(1,k)$ in $v,Jv$, positive even at the active place. The two linear relations on the three symmetric projections make them diagonal since $b\ne c$. The vanishing at $d$ and the leading coefficients give (5); comparison at $s=-2$ and of the linear coefficient gives (6). Thus $x,z,m$ belong to $E$ and the same branch is used at all places.

A useful replacement for the residue sentence in §6 is: for $s(\lambda)=q\in\{b,c\}$ and $q'$ the other trace,
\[
 \det E_\lambda=\frac{(q-d)^2\{(q+2)(q-x)+k(q-z)^2\}}{4(q-q')^2(q^2-4)}
 =\frac{(q-d)^2(1+k)(q-c)(q-e)}{4(q-q')^2(q^2-4)}.
\]
Indeed $ds/dX=y/X$ and the second diagonal entry is $(q-d)/(2(q-q'))$. This gives (7) at $b$ but determinant **zero** at $c$, with rank one. At a real place these are Hermitian compressions on the positive plane $W$; the Hermitian Gram matrix is obtained by multiplying by the plane metric, which does not change the determinant sign. Spectral images of $W$ span each eigenspace, since the $B$-span of $W$ is also $A$-stable. The nonzero inertia is thus the inertia of that eigenspace.

* I.1 needs $m>-t>0$ at both compact places; $m=\pm tu$ fails.
* I.2 has $m=\pm(t-w)$ and $2+t>|t-w|$ at the active place since $w>-2$. Hence $l<0$. In (7) both $b-e=w$ and $b-c=u$ are negative, giving a mixed Hermitian two-space at $b$. At $c$ the second diagonal entry is positive. The real inertia is $4$ positive, $3$ negative, not the target in either order.
* I.3 requires $m> -u>0$ at $t\mapsto w$, selecting $wt=-1-t$. I.4 has $m=\pm t$ but $m=t$ gives $l=0$, leaving $-t$.

All pairings of translates are now determined over $E$. The relation space on formal generators equals the Gram radical by spanning and nondegeneracy. Matching the generators induces an $E$-isometry intertwining $B$ and $P$, hence also $A=I+P(R-I)P^*$. This proves the claimed uniqueness; the two cases have different orders at 01.

For existence, the five nonzero shift poles are simple and the residue of $M/(2X)$ at zero is $-I/2$, as is the residue at infinity. Thus the five shift residues sum to $I$; reciprocal adjointness follows from $M(X^{-1})=-M(X)^*$. Partial fractions give all moments, including the transpose rule for negative differences. On the free shift module the Gram pairing between reciprocal eigenspaces has the rank of the corresponding residue, with all other pairings zero. The ranks are $1,2,2,1,1$, so the radical quotient has dimension seven. Its copy of the initial plane is nondegenerate, $P^*B^iP=M_i$, and the proposed $A$ is the stated isometry. At the two repeated roots of $AB$ one has the full two-dimensional kernel; the other roots are simple. Thus all local orders are finite. The projector onto $W$ is polynomial in $A$; any nonzero invariant subspace has nonzero projection there by spanning and nondegeneracy. Its intersection with $W$ is stable under $R$ and the compressed fixed projector, whose two eigenaxes are both moved by $R$. This works after complexification. Also $\operatorname{tr} C=u-1$ generates the indicated field.

In the new plane basis the old first-coordinate projector multiplied on the left by $R-I$ becomes $-\gamma\operatorname{diag}(1,0)/2$. This verifies the $r$-term in $T_n$; $S(R-I)=G$ and $(R-I)J=R+I$ verify the rest. The congruence $H_2\equiv1-j\pmod2$ follows from $y\equiv s$ and even $z$ in both cases, and $F$ has integral Laurent coefficients. Thus $T_n$ is integral, not merely the Gram pairing. The companion relation is monic with unit constant term, and the image of the ten generators spans a full invariant $\mathcal O_E$-lattice. Inverses preserve it as well, by the finite local orders.

## 4. Exact Gram and local checks

I recomputed the blocks directly from the diagonal plane model. With $Y=X^{-1}$, $P_q=1-qY+Y^2$, take coefficients $h_n,j_n,f_n$ of
\[
 H_2=(1-Y^2)P_d/(P_bP_c),\qquad j=1-P_dP_z/(P_bP_c),\qquad F=YH_2/(1-Y)^2.
\]
Conjugating the pairings by the basis change and rescaling gives block $G$ at zero and, at positive lag $n$,
\[
 \begin{pmatrix}h_n-rf_n&A_+(h_n-j_n)/2\\ A_+(h_n+j_n)/2&A_+h_n\end{pmatrix}.
\]
I computed determinants in $\mathbf Z[t]/(t^3+t^2-2t-1)$ by signed subset expansion, norms by the determinant of multiplication, and signs by bounding the quadratics on the three indicated rational root intervals. All fourteen displayed coefficient triples agree. The cubic endpoint signs on those intervals are $(-,+),(+,-),(-,+)$. The minors have signs $++-+-+- $ at the active root and are all positive at both others. As additional checks, the successive determinant norms are
\[
 (8,27,-104,2624,-3688,12487,-216),\qquad
 (8,7,-64,10816,-14848,65863,-1728).
\]
Hence the successive pivots give $(2,5)$ and twice $(7,0)$; multiplication by $t$ reverses exactly the definite places.

The cubic has no root modulo 3, so the completion $T/\mathbf Q_3$ is unramified cubic. The first six-space $U$ is unimodular and its determinant reduces to a square: both sixth norms are $1\bmod3$ and the residue norm detects squares. Since $-1$ is nonsquare in $\mathbf F_{27}$, this is not $3H$. Reduction and lifting give $2H$ and a unimodular anisotropic binary plane. The last orthogonal entry has valuation one, because $v_3(N\delta_7)=3$ and $v_3(N\delta_6)=0$. The binary plane represents only even valuations by reduction of primitive vectors. Thus the seven-space has Witt index **two**, invariant under arbitrary scaling.

Here is a direct trace check independent of the general criterion in IX.26b. Write the local form as $U\perp\langle3v\rangle$ with $v$ a unit, and the scalar as $3^m u$ with $u$ a unit. The trace of $uU$ is unimodular of rank 18 and has square determinant
\[
 \operatorname{disc}(T/\mathbf Q_3)^6 N(u)^6 N(\det U)
\]
modulo squares. The other summand is $3V$ with $V=\operatorname{Tr}\langle uv\rangle$ unimodular of rank three. These unimodularity claims use the perfect trace pairing of an unramified extension. The first summand has Hilbert product $+1$ and the cross symbol is trivial. Diagonalizing $V$ by units gives Hilbert product $(3,3)_3^3(3,\det V)_3^2=-1$ for $3V$. Rational rescaling by $3^m$ changes nothing in rank 21 because $20$ and $\binom{21}{2}$ are even. The primitive degree-two lattice is unimodular at 3 and has Hilbert product $+1$. This proves the obstruction for **every** trace scalar.

## 5. Covers and algebraic monodromy

Infinitude at the active embedding follows from the incompatible invariant Hermitian signatures for a finite irreducible image, and is unchanged by field conjugation. On a normal finite-index subgroup a simple submodule and its translates span, so the restriction is semisimple with transitively permuted isotypic components. In prime dimension a reducible restriction is scalar or seven distinct characters. In the latter case inversion has a fixed point by oddness and then fixes every character by transitivity. Either case gives finite image by orthogonality, impossible. Taking the normal core treats arbitrary finite index. The active and definite representations remain inequivalent by Schur. An intertwiner between the two definite constituents would solve linear equations over $E$, hence a nonzero one could be taken over $E$ and conjugated cyclically to contradict the active/definite distinction. Thus the rational commutant remains $E$ and comparison with one invariant trace form gives only field scalings.

Finally the preimage of the identity component has finite index, so its complex Lie algebra acts irreducibly. The three $\operatorname{Ad} A$ eigenspaces used in the note are distinct even for the order-three case. The fixed Lie part preserves $U_\pm$, and the two moving lines together with $U_++U_-$ form a stable space. Consequently $U_++U_-=U$; conjugacy forces both dimensions at least three. A nonisotropic $u\in U_+$ exists, and the mixed bracket acts on $U$ by a nonzero scalar multiple of $u\wedge v$, since the two moving lines pair nontrivially. Applying it to $u$ puts every $v\in U_-$ in $U_+$. Hence both equal $U$ and mixed brackets recover the whole fixed Lie part. The asserted full special orthogonal closure follows, with the nonsplit $E$-form understood.

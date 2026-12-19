# IX.94b · IX.94 — mixed degrees, prescribed letters, and zero-cycle relations

Independent review and extensions of [IX.94](../proofs/ix-saturated-tree.md).
Read with [IX.94](../proofs/ix-saturated-tree.md), [IX.89](../proofs/ix-free-trees.md), [IX.89a](ix-free-smooth-ref.md), [IX.89b](ix-free-paths-ref.md), [IX.80a](ix-isotropic-return-audit.md) and [IX.80b](../proofs/ix-integral-return.md). The signed input cycles in the cubic example are those of IX.80a (6) and IX.80b (5), not arbitrary lifts of the same cohomology classes.

**Results of the check.** The argument of IX.94 §5 works. There is one rooting qualification in §1, explained below. There are four strengthenings:

* The full mixed tree, including every sign, works for **every sufficiently large prescribed tuple of bidegrees**, with no condition on ratios, coincidences or common factors. Replace the height estimate by a four-point test. This is a geometric assertion, separate from the arithmetic of nonscalarity.
* For a prescribed finite list of actions there is a necessary and sufficient obstruction to having **all** nonempty words nonscalar for some degrees. When unobstructed, independent arithmetic progressions suffice, even with any prior congruences imposed. One can read the number of adjacent reversals of each ordered type from the action modulo rational factors.
* On the marked Picard-one K3 take exactly $x=26b'$, $x+1$, $y=52b$; no large shear of $y$ is needed. All six degrees can equal the **same** $k$, for every sufficiently large $k\equiv1\pmod{90161}$. Every nonempty product of nonempty word actions generates the cubic field. The two input cycles satisfy an integral quadratic correspondence identity modulo exterior products. After point normalization the three smooth surfaces commute in integral Chow, and for equal degrees their classes are symmetric, though their supports are not.
* At a very general complex root, the root and **all individual endpoints of any one nonempty word** in these examples are linearly independent in $\mathrm{CH}_0(S)_{\mathbf Q}$, even modulo constants from a countable field of definition. But in the whole tree of the normalized equal-degree cubic example the minimum support of a nonzero rational relation between point classes is **exactly $2k$**. The shortest relations are the equality of the two opposite star sums of one color.

## 1. Audit of the original proof

Use $Z_a$ for a letter's surface in traversal order, $r_a,t_a$ for source and target, $k_a=\deg r_a$, $\bar a$ for reversal, and the pushforward convention $Z_{a*}=t_{a*}r_a^*$. A sign-and-color word need not be freely reduced as a string: even $a\bar a$ is allowed. It is the *actual* edge just used that may not be retraced.

* The height recurrence of IX.94 §2 counts one word, not all words of a fixed length. Pullback of a generic endpoint curve along $r_a$ has multiplicity at most two along each unsafe divisor: along $R_{r_a}$ use the general fold, and off it the map is étale. The reverse path degree bounds the prior multiplicities over the image curve. The immediate reversal is bounded by $D_*P_{j-2}$, not a term of order $P_{j-1}D_*^2$. Thus (1) is ample for the displayed induction. The irreducible ramification curves have the same canonical class on a given surface, so their two pushed heights are bounded as stated. The asymptotic comparison is $MN/(M^2/N)=N^2/M\to\infty$. The replacements with the common determinant are legitimate: the residual and section surfaces may meet, but at a geometric generic vertex no incidence in their common curve occurs.
* In the spine induction one first projects to the old product with the chosen extra edge fixed. The reversed shorter spine gives the projection at the new end. These projections alone would not prove independence. The escaping branch gives a meridian on a local sheet of the *reduced path* surface, not merely on a base of an unrelated cover. The used arrow is unramified both ways, so the meridian transposes unused sheets. This also explains why the group in IX.89 §3 called transitive is global monodromy over the branch complement, not inertia.
* In §4, parametrizing by $\epsilon=\lambda^2$ and dividing by $\lambda^2$ is valid on the determinant chart. The two limiting roots are separated on the compact circle; off the chosen point the limiting quotient is a unit on the disk. Continuations with moving source are controlled on the circle, not assumed to extend across all its interior branch values. A limiting walk of length at most $j$ ending at the selected vertex at distance $j$ must be its geodesic, which was chosen to use only simple lifts. Thus backtracking at double sheets cannot duplicate the designated transposition. The far end of the tested edge has distance $j+1$. Finiteness of the bounded path computation, not a claim that the whole special surface is normal or smooth, suffices. A local analytic loop gives an element of geometric monodromy; transporting the *existence* of this permutation by field conjugacy, not transporting the topological loop, justifies the simultaneous very general choice. Restriction to depth $j+1$ has independent symmetric factors generated by these isolated transpositions.
* **Rooting qualification.** Inside the group over a fixed root, the full unused-star statement is for a finite subtree containing that root. For any other subtree first re-root in it, i.e. use the absolute Galois group over the field of one of its vertices, or the pointwise stabilizer in the unrooted action. With the old root retained one must take the convex hull with that root: at the closest vertex of a disjoint subtree the unused edge toward the root is fixed. This is the distinction implicit in the last lines of §4.
* For the reduced endpoint image $Y_w$ take reduced closure from the generic point. All unrestricted path schemes are finite flat over both end slots. The relevant reduced components and their endpoint images are finite over either factor. Transitivity gives one irreducible component and freeness gives generic degree one to its image, so the degrees are the stated products. In composing with another letter every component of the expected dimension two dominates the source, since the composition incidence is finite over it. Étaleness on the generic choices computes the actual cycle multiplicities. With $m_j=k_{a_j}-\mathbf1_{j>1,\ a_j=\bar a_{j-1}}$ the forbidden extensions over a shorter prefix number exactly $m_j$. Hence
\[
 Z_c\circ Y_{a_1\cdots a_j}=Y_{a_1\cdots a_jc}+\mathbf1_{c=\bar a_j}m_jY_{a_1\cdots a_{j-1}},\qquad Y_\varnothing=\Delta.
\]
In particular the two length-two corrections are $d$ and $e$ in that order for $+-,-+$. This is an identity of cycles with proper intersection multiplicities, hence integral in Chow. An endpoint surface is not asserted smooth or flat merely from this argument.
* The conjugate in IX.80b is $b'=1+3b-b^2$, with $b=(b'-2)^2$ and all three conjugates positive. The kernel rank $-26$ and $r_P=26q$ give $-26(b+2)^2+26q(b+2)$ for $-c_2(V)$. The congruence from $D=l+6e$, $(D,N)\subset26\mathbf Z$, $D^2=338$ is $r_P\equiv-338\pmod{676}$; in particular $(7-q)/2$ is integral. Adding the other terms of IX.80b (5) yields exactly $26b'$. The columns $x,x+1,N_0x+y$ are unimodular relative to $1,x,y$. This is an algebraically realized suborder, not a proof of saturation in the full Hodge order.
* A break between maximal inverse-alternating blocks resets the first weight to a full degree. The continuant of a block is the characteristic polynomial of the stated path matrix when the action is self-adjoint. In odd/even order the matrix has the rectangular bidiagonal form of IX.89b. For the even light-first case the heavy shift bounds the norm below on $v_r=0$ after subtracting at most $\sqrt d$; at most one singular value escapes. For $r=2$ the determinant squared is $d(d-1)$ and the largest squared norm is at most $4e$; for $r\ge3$ the trial vector annihilating rows $2,\ldots,r$ gives the bound $d(d/(e-1))^{r-1}$. Thus with the original twists the exceptional squared root is either uniformly large or uniformly small. At the ordered embeddings the common strict inequality for $\log|u^2-\alpha|$ follows at $\alpha=0$ from $2\log u$ and at infinity from $\alpha(\log|u^2-\alpha|-\log\alpha)\to-u^2$. The strict tests for $N_0x+y$ follow after rescaling by $N_0$. Adding the inequalities proves the original claim, including blocks of length one.

## 2. Dropping all geometric degree restrictions

### A local escape lemma

Use general full-column matrices as in IX.89, or the auxiliary collection in which one surface is replaced by the residual matrix and $U$ of IX.94 §3. Impose simultaneous first jets at any four distinct points of $S^2$ in addition to the two third jets already used. Simultaneous evaluation on subschemes of length at most $70$ suffices: a first jet on the fourfold has length five. Use it on every bundle or line entering the independent rows, including the residual row and the auxiliary section. The same first square matrix may be used for $Z_0$ and $U$.

In this family membership in a specified surface at an ordered pair costs two conditions, and membership with ramification for a specified projection costs three. For the rectangular matrix use the rank-exact Schur chart and the vertical $2\times2$ determinant; for $U$ use the determinant cofactor at corank one and the independent section. Bad deeper ranks on the respective surfaces are absent for general parameters, as in IX.94. At **distinct ordered pairs** these tests are independent, even for the two surfaces sharing the first matrix, since jet values there are independent.

The diagonal meets any of the surfaces only in finitely many points (two conditions in dimension two). Branch curves of different letters are distinct without comparing heights. Indeed, two ramification witnesses over one source at distinct ordered pairs cost six conditions in dimension six. If the ordered pairs coincide, opposite orientations require the diagonal. In the same orientation two independent colors cost at least four conditions in dimension four. For $U,Z_0$ at a common point, the determinant, section and residual evaluation cost three, and ramification of $U$ costs one more by the free vertical derivatives. These incidences are at most finite for a general choice. In particular there is no common branch curve, and the surfaces are distinct up to reversal.

**Claim.** At the geometric generic point $v$ of *any* curve on $S$, for each given $a$ at most one distinct $a$-neighbor lies on the union of all branch curves.

Otherwise write $v\xrightarrow{a}y_i$ with $y_1\ne y_2$, and choose ramified witnesses $y_i\xrightarrow{b_i}z_i$ for membership in the branch of $b_i$. Here an ordered pair in $S^2$ is written in the surface's original order, switching coordinates for a negative letter. We have $y_i\ne v$ by the diagonal test. The two initial pairs are distinct. If the two witness pairs are distinct, each can coincide with an initial pair only with its **own**, and then $z_i=v$. Let $q$ be the number of such coincidences. The configuration dimension is at most $10-2q$. At the two witness points impose just ramified membership, and at the remaining initial points just membership. Even **discarding** the initial test at coincidences costs $6+2(2-q)=10-2q$ independent conditions. If the two witness pairs coincide, they have opposite orientations and $z_1=y_2,z_2=y_1$. This common point is neither initial pair. The configuration has dimension six and even one witness plus the two initial memberships costs seven. Thus there are only finitely many bad configurations for the fixed letters, by dimension of fibres over the parameter space, and none over a curve generic point. There are only finitely many letter choices in the collection. This proves the claim.

At any such $v$ discard at most two sheets for ramification over $v$ (one fold at a general branch point), one neighbor for the claim, and one for immediate reversal. Ramification of the *other* projection already places the neighbor on a forbidden branch. With $k_a\ge5$ one admissible choice remains. Its endpoint is again generic on a curve, by finiteness of both projections. Iteration gives the entire escape lemma for every finite word, without heights or interpolation along a long path. It works equally for the auxiliary collection. Consequently the spine proof and the double-row argument of IX.94 apply without any growth requirements.

### Exact degrees with a double row still available

Here are the parameters, to make clear that the last degenerating row remains free. Use the linear last line of IX.89a B with $s=H^2$, $H_j$ the pullbacks, $B=H_1+H_2$, $o$ the Beauville–Voisin point. For a signed input $C$ correct the degrees modulo $s$ by point terms to get $C'$. The finitely many initial bundles have $c_1(E_0)=\alpha B$, $c_2(E_0)=C'+\beta B^2$ by the virtual rank-zero, first-class-zero twist calculation there. Add eight lines with exponents $M\pm x_{jf}$ on factor $j$, $1\le f\le4$, and finally a line with variable exponents $l_1,l_2$. Put $A=\alpha+8M$, $P=\beta+8\alpha M+28M^2$. For $D=e$ on the first and $D=d$ on the second factor the equation is
\[
 (D-D_{C'})/s=P-\sum_f x_{jf}^2+A l_j.
\]
Represent the residue $P-(D-D_{C'})/s\pmod A$ in $[0,A)$ by four squares. Then $M-|x_{jf}|\ge M-\sqrt A$ is uniformly large with $M$ fixed sufficiently large, and $l_j$ tends to infinity with its own degree. In particular all choices are independent between factors and colors. The exact class is
\[
 [Z]=C+(e-e_C)\operatorname{pr}_1^*o+(d-d_C)\operatorname{pr}_2^*o+QH_1H_2,
\quad Q=2P-2\sum_f x_{1f}x_{2f}+A(l_1+l_2).
\]
Use [Beauville–Voisin, theorem (a),(b)](https://arxiv.org/html/math/0111146v1) for $H^2=s o$ in integral Chow. The $d$ correction belongs on factor **two**.

The square first matrix now has determinant line of class $AB$. Use a **fixed** sufficiently positive $\mathcal O(a,a)$ for the auxiliary section. Both degrees of $U$ are $sAa$ and the residual degrees are $d-2sAa,e-2sAa$. All jets, ampleness, vanishing and lower valency bounds hold once the two degrees are sufficiently large, even after subtracting $(2a,2a)$ on the last line. At corank one the last-row degeneration is exactly $s_0^2 f_0+\epsilon\psi$ of IX.94 §4. None of that local continuation uses disparate degrees. This proves the arbitrary-bidegree **full** mixed assertion. In particular one need not adapt the coprime-degree argument of IX.89 or infer full signs from the alternating bound of IX.89b.

The lower bounds here can be fixed per input, not per number of colors. Thus one can even take countably many colors with these bounds: choose all the parameter coordinates algebraically independent over a countable algebraically closed field of definition. Every finite subcollection works. The finite-depth truncations on finite sets of colors exhaust the graph; an orientation- and color-preserving rooted automorphism preserves each truncation, so the inverse-limit assertion follows by compactness. Very general roots require only countably many exclusions. The congruences below are for finite lists, or for repetitions of a fixed list where the same tests work.

## 3. An exact criterion for prescribed operators

Let $u_i$ be the actions of any prescribed actual integral cycles on a projective complex K3, and put $T_i=u_i^\dagger u_i$. The algebra of Hodge endomorphisms on $T(S)_{\mathbf Q}$ is a number field: evaluation on $H^{2,0}$ is injective, since a rational Hodge endomorphism killing this line also kills its conjugate and would have rational $(1,1)$ image in $T$. A finite-dimensional rational subalgebra of $\mathbf C$ is a field. The cup adjoint equals the adjoint for the positive metric obtained by changing the sign on the orthogonal complement of the period plane. Thus for $u_i\ne0$ all conjugates of $T_i$ are strictly positive: they occur as eigenvalues since $T(S)_{\mathbf Q}$ is a vector space over the field. The $u_i$ and their adjoints are algebraic integers by the lattice actions. Write $u_a$ for $u_i$ or $u_i^\dagger$ according to orientation.

**Criterion.** There are choices with all nonempty words nonscalar if and only if
\[
 \prod_i T_i^{n_i}\notin\mathbf Q\qquad (n_i\in\mathbf Z_{\ge0},\ \sum n_i>0).                 \tag{A}
\]
Here zero is a scalar. If (A) holds, one can require the same for *any nonempty product* of nonempty reduced endpoint actions, allowing transposes, and can impose independent degree progressions refining any given finite system of compatible degree congruences. The actual geometric degrees can be any sufficiently large lifts in those progressions.

Necessity: a single-color obstruction implies $T_i\in\mathbf Q$ by positivity (or $u_i=0$). Then $a\bar a$ acts by $T_i-k_a$. If at least two colors occur in a rational product, place their positive runs in order, then place the negative runs in the **same** color order with the same exponents. Across the middle the colors differ. No adjacent letters are inverse, so no correction occurs and the product itself is the action. For sufficiency, a word product with no internal inverse adjacencies is a product of letters; its adjoint times itself is the product in (A). It remains to prevent cancellations among blocks having inverse adjacencies.

### Alternating polynomials and a prime test

An alternating block of one color starting with $a$ has consecutive letters $a,\bar a,a,\bar a,\ldots$. Put $D=k_a$, $F=k_{\bar a}$, $T=T_i$. Its length $2r$ action is $P_r(D,F)$; its length $2r+1$ action is $u_a Q_r$. With $A=T-D-F+2$, $B=(D-1)(F-1)$ the recursion gives
\[
\begin{array}{ll}
P_0=1,\quad P_1=T-D, & P_2=(T-D)(T-D+1)-(F-1)T,\\
Q_0=1,\quad Q_1=T-D-F+1,&
\end{array}
\qquad R_r=A R_{r-1}-B R_{r-2}
\]
for $P$ from $r=3$ and $Q$ from $r=2$. One obtains this by taking two consecutive steps of the letter recursion after its initial full weight; it is also the biregular-tree recurrence of [Lato, §4, (4.1)–(4.4), Lemma 4.1](https://arxiv.org/pdf/2106.10367#page=7). Reversing the starting letter interchanges $D,F$ in $P$ and changes the prefactor in odd lengths. The factors for distinct maximal blocks multiply, since a noninverse boundary resets the weights. For products do this **separately in each word**, without merging across multiplication signs.

Suppose for now that every $T_i\notin\mathbf Q$. Let $L/\mathbf Q$ be a finite Galois closure for the letter values. For every directed $a$ and every $\sigma\in\operatorname{Gal}(L/\mathbf Q)$ with $\sigma T_i\ne T_i$, choose a fresh rational prime $p$ with an embedding $L\hookrightarrow\mathbf Q_p$. Require all letters and all $T_j-1$, and all relevant conjugates, to be units. Also avoid prime divisors of the norms of $\sigma T_i-T_i$ and $\sigma T_i-T_i\pm1$. The latter numbers are nonzero: conjugates cannot differ by a nonzero rational translation, by iteration of $\sigma$. Exclude also primes in any preassigned moduli. Such primes need no density theorem: take an integral primitive element for $L$ with minimal polynomial $f$ and discard its discriminant primes. Infinitely many primes divide values of $f$: if only those dividing $M$ did, take $f(c)\ne0$ and consider $f(c+Mf(c)n)/f(c)$, an unbounded integer polynomial congruent to $1\bmod M$. A simple root modulo $p$ lifts by Hensel, giving the embedding.

Impose at this prime
\[
 D\equiv T_i,\quad F\equiv 1,\quad d_j\equiv e_j\equiv1\ (j\ne i)\pmod p,                       \tag{B}
\]
using the chosen reduction for $T_i$. At $F=1$ the block factors are
\[
 P_r(D,1)=(T-D)(T-D+1)^{r-1},\qquad
 Q_r=(T-D)(T-D+1)^{r-1}\quad(r\ge1),
\]
\[
 P_1(1,D)=T-1,\qquad P_r(1,D)=T(T-D)(T-D+1)^{r-2}\quad(r\ge2).
\]
Thus any block of length at least two starting with $a$ makes the entire product zero modulo $p$, whereas its $\sigma$-conjugate is a unit: this holds for *every* possible additional block, including other colors, whose degrees are $1,1$ modulo $p$. It proves nonvanishing in characteristic zero as well as failure of $\sigma$-invariance. CRT gives all the simultaneous progressions. This proves the criterion.

In fact, for any product $U$ of word actions let $I$ consist of the colors of its blocks of length at least two, and let $v$ be the product of the initial $u_a$ of every **odd** block, including singletons. Without assuming (A), if each $T_i$ is irrational, these progressions give the **exact field**
\[
                        \mathbf Q(U)=\mathbf Q(v,T_i:i\in I).                              \tag{C}
\]
Indeed $U$ is $v$ times a nonzero polynomial product in those $T_i$. A Galois automorphism fixing $U$ fixes each indicated $T_i$ by the test, and hence fixes $v$. The converse is immediate. This distinguishes an obstruction in degree one from an actual cancellation in a corrected block.

### Counting ordered reversals from one action

A refinement of (B) gives a multiplicative invariant. For each $(a,\sigma)$ as above use two distinct fresh primes $p_0,p_1$ with the same exclusions. At $p_j$ impose
\[
 D\equiv T_i+j+p_j\pmod{p_j^2},\qquad F\equiv1\pmod{p_j^3},
\]
and keep the other colors $1,1$ modulo $p_j$. Write $\nu_j$ for the corresponding normalized valuation on $L$. All $\sigma$-conjugate factors are still units. For a block of the selected color the valuation pair is

| block | $\nu_0$ | $\nu_1$ |
|---|---:|---:|
| singleton | 0 | 0 |
| $2r$ starting with $a$, $r\ge1$ | 1 | $r-1$ |
| $2$ starting with $\bar a$ | 0 | 0 |
| $2r$ starting with $\bar a$, $r\ge2$ | 1 | $r-2$ |
| $2r+1$, either start, $r\ge1$ | 1 | $r-1$ |

Indeed $\nu_j(A)=j$ and $\nu_j(B)\ge3$. The initial $P_1,P_2,Q_1$ have the indicated valuations by the $F=1$ formulas modulo $p_j^3$. In every later recurrence the first term has strictly smaller valuation than the second, including $Q_2$. The sum of the columns counts the internal adjacent pairs $a\bar a$ exactly. Thus
\[
 (\nu_0+\nu_1)(U/\sigma U)=\#\{\text{occurrences of }a\bar a\text{ internal to the words}\}.
\]
The right side is additive on products of word actions; the left is insensitive to rational rescaling. In particular the $2m$ two-letter actions $T_i-d_i,T_i-e_i$ for $m$ colors are multiplicatively independent modulo the group generated by rational factors and the individual letters. This refinement uses different progressions from the equal-degree example below.

## 4. The unsheared cubic basis, even with equal bidegrees

Use $x=26b'$, $z=x+1$, $y=52b$. They form an additive basis of $\mathbf Z+\mathbf Z x+\mathbf Z y$. Require each of the six degrees to be $1\pmod{29\cdot3109}$, independently. Both primes split; the following reductions can also be verified just by substituting the displayed distinct roots of $X^3-5X^2+6X-1$ and $b'=1+3b-b^2$:

| $p$ | $b$ | $x$ | $z$ | $y$ |
|---:|---:|---:|---:|---:|
|29|5|27|28|28|
|29|9|14|15|4|
|29|20|2|3|25|
|3109|809|3108|0|1651|
|3109|837|860|861|3107|
|3109|1468|2380|2381|1720|

The self-adjoint length $L\ge2$ block at a letter $u$ reduces to $(u^2-1)u^{L-2}$, since all weights after the first are zero. At $29$ the first row detects any nonsingleton block of $z$ or $y$, the second row always a unit. At $3109$ the first row detects any nonsingleton block of $x$ or singleton $z$, the second row always a unit. The remaining products are $x^n y^m$ with $n+m>0$. Dividing off the rational factors leaves $(b')^n b^m$. Its norm is one and its real conjugates are positive. A rational value would be $1$. The nonzero vector of the three logarithms of $b$ has sum zero, and its cyclic shift, the logarithms of $b'$, is linearly independent of it: a real eigenvector of a three-cycle must be constant. Hence such a relation is impossible. This proves nonscalarity and cubic generation for all nonempty products, simultaneously. Nothing requires coprime degrees. In particular **$d_i=e_i=k$ for all three colors** is allowed throughout this progression.

## 5. Integral Chow orientation of the actual input

Write $\mathcal I\subset\mathrm{CH}^2(S^2)$ for the subgroup generated by integral exterior products of total codimension two. This is a two-sided ideal under composition: composing with $A\boxtimes B$ acts on just one exterior factor by the other correspondence or its transpose. It kills $\mathrm{CH}_0(S)^0$ after any extension of the complex ground field. The recursion of §1 therefore applies on that group integrally with $Z_a$ replaced by its prescribed input or transpose, **without** presuming that the Chow actions commute. Compare the rational transcendental quotient in [Kahn–Murre–Pedrini, (14.1), Theorems 14.4.3, 14.4.8](https://webusers.imj-prg.fr/~bruno.kahn/preprints/kmp.pdf).

For the marked Picard-one surface $\mathcal I$ is saturated. Indeed $\mathrm{CH}^2(S^2)$ is torsion-free by the codimension-two Bloch–Merkurjev–Suslin injection, e.g. [Alexandrou–Schreieder, Theorem 1.1](https://www.iag.uni-hannover.de/fileadmin/iag/homepages/schreieder/publications/Bloch-map.pdf#page=2): $H^3(S^2,\mathbf Q_\ell/\mathbf Z_\ell(2))=0$ by comparison and torsion-free even K3 cohomology. If a multiple of a class belongs to $\mathcal I$, restrict the class to the two fibres at $o$ and subtract the corresponding **integral** point terms. Its multiple is now an integral multiple of $h\boxtimes h$. This tensor is primitive in integral cohomology since $h$ is primitive. Divide the coefficient there; the residual torsion class in Chow is zero. In particular the integral quotient embeds in the rational one.

Set $X=Z_{26}$, $Y=Z_{52}$ as **cycles** here, and use $1=\Delta$. Then in the integral quotient
\[
 X^t=X,\qquad Y^t=Y,\qquad X\circ Y=Y\circ X,\qquad
                    Y^2-156Y+104X-2704=0.                              \tag{D}
\]
For the proof work first in the rational quotient. In the notation of IX.80a §4 let $R$ be the rank $-26$ twisted kernel, $P=R\star R$, $r=[C_2(R)]$. The normalized character formulas there are ordinary GRR and projection formula identities and hold also in **rational Chow**: the extra descended factors $D\otimes D^\vee$, $A\otimes A^\vee$ are removed by inverse units with constant term one after rank normalization. No twisted Chern class is asserted integral. Choose $K$ from the structure sheaves of a representative of $J_M$, so that $\operatorname{ch}_2(K)=J_M$ in rational Chow. For codimension two of $C(R)$ the total upstairs codimension is six. Any leg of degree zero or one in the normalized universal character gives only exterior products, since $u_1=h+e_M$. With $K$ starting in codimension two the sole remaining term is
\[
                 r=\left[(p_{12})_*(u_{2,1M}u_{2,2M}J_M)\right].
\]
It is symmetric. Likewise $[C_2(P)]=r\circ r$: terms with a degree-zero or degree-one outer leg are exterior, and two degree-two legs leave only the constant middle correction. Here divisors on $S^2$ split since $\operatorname{Pic}^0 S=0$. Applying the two descended tensor-product identities, squares of first classes and the one-factor corrections disappear in the quotient. Consequently
\[
 Y=52r-104,\qquad [-c_2(V)]=-26r^2+26q r,\qquad X=26(-r^2+7r-9).
\]
The last equality uses the **odd** $q$ in IX.80b (5). Eliminating $r$ gives (D) rationally, hence integrally by saturation. This does **not** impose the cubic minimal polynomial of $b$ on $r-2$ in Chow, nor produce an integral cycle for $26b$.

There is a useful normalization before smoothing. For each of the three signed inputs $C=X,X+1,Y$ use
\[
 \widehat C=C-\operatorname{pr}_1^*((C^t)_*o)-\operatorname{pr}_2^*(C_*o).
\]
Both restrictions at $o$ are zero in integral Chow, both degrees zero, and its class modulo $\mathcal I$ is unchanged. Apply §2 to $\widehat C$ with $H=h$. The resulting class is
\[
 [Z_i]=\widehat C_i+e_i\operatorname{pr}_1^*o+d_i\operatorname{pr}_2^*o+Q_i h\boxtimes h.
\]
In the quotient all these classes and transposes commute and a class equals its transpose. In full integral Chow the classes still **commute**, including with the transposes: the commutator lies in $\mathcal I$, acts trivially in both directions on $o$ because each action there is a scalar, and acts trivially on the divisor line. These three tests detect an element of $\mathcal I$ (the last detects the coefficient of $h\boxtimes h$ by $h^2=2$). The same tests give
\[
 [Z_i]^t-[Z_i]=(d_i-e_i)(\operatorname{pr}_1^*o-\operatorname{pr}_2^*o).
\]
In particular for equal degrees the classes are **exactly symmetric** without identifying the two distinct supporting surfaces. By recursion all endpoint classes belong to this commutative integral subring, symmetric too in the equal-degree case. Thus the distinction between geometric words and their Chow classes is real.

## 6. Individual endpoints in the zero-cycle group

Fix a countable algebraically closed subfield $K\subset\mathbf C$ defining the chosen surfaces, point, input cycles and any correspondences under consideration below. Use a root generic over $K$, hence very general on the complex surface. Every vertex is generic over $K$ by the two finite projections. Over each such vertex the full rooted action on any finite portion is realized by automorphisms of $\mathbf C$ fixing $K$ and that vertex: the splitting action over $K(S)$ contains the geometric one over $\mathbf C(S)$, and field embeddings on the algebraic closure of the vertex field extend by a transcendence basis. We work modulo the image of $\mathrm{CH}_0(S_K)_{\mathbf Q}$, called constants. Our assertions hold simultaneously at all such vertices. Increase all degree thresholds so that for $Z_a^*\omega=\lambda_a\omega$ on a nonzero holomorphic two-form,
\[
                          |\lambda_a|^2<k_a k_{\bar a}                    \tag{E}
\]
for every letter. This is automatic for sufficiently large degrees since the prescribed transcendental actions are fixed.

**Generic point test.** If a correspondence $G$ from a smooth projective surface $V$ to $S$ over $K$ sends a $K$-generic complex point to a constant modulo rational equivalence over $\mathbf Q$, then $G^*\omega=0$. Subtract $V\times c$ for the constant. The rational equivalence descends to a finitely generated extension of $K(V)$ since it uses finite data. Spread out over a smooth model of this extension over $K(V)$, shrink so the equivalence holds there by localization, and restrict to a closed point. Transfer from the resulting finite extension gives the vanishing over $K(V)$ with rational coefficients. By localization on the first factor the correspondence is represented over a proper closed subset of $V$ times $S$. Its pullback on two-forms is zero: the image in $H^2(V)$ supported on a divisor is spanned by divisor classes. This is the generic-point form of the mechanism of [Mumford, §2, theorem and Lemmas 2–3](https://www.dam.brown.edu/people/mumford/alg_geom/papers/1969e--0-cycles-Euclid.pdf#page=6).

**Sibling test.** For two distinct neighbors $y,y'$ in one star $a$ at $v$, and any fixed $K$-correspondence $G$ on $S$ with nonzero transcendental action,
\[
                            G_*([y]-[y'])\ne0
\]
even modulo constants. If constant, swapping the neighbors negates the difference while fixing the constant, so it is zero over $\mathbf Q$. Full symmetry would make all neighbors have identical $G$-image. Hence for the generic point of the surface $Z_a$, writing $r=r_a,t=t_a$, one has $k_a G_*[t]=(G\circ Z_a)_*[r]$. The generic point test gives $k_a t^*G^*\omega=r^*Z_a^*G^*\omega$. Since $G^*\omega$ is a nonzero multiple of $\omega$, taking squared norms by integrating against the conjugate yields $k_a^2 k_{\bar a}=k_a|\lambda_a|^2$, contrary to (E).

### One entire word at a time

For the progression of §4, or in §3 after imposing at one further fresh prime $p$ that **all degrees are $1$ modulo $p$** and choosing a reduction at which all $u_a,T_i-1$ are units, the following holds. In §4 use the second row at $29$; no further prime is needed. Let $w$ be nonempty and suppose its action is nonscalar. Then the root and **all endpoints of $w$** are independent modulo constants over $\mathbf Q$.

To prove this, for a fixed prefix ending $v\xrightarrow{a}y$ let $F(v,y;b)$ be the sum of classes of endpoints of the prescribed remaining string $b$, disallowing the first step back to $v$. It equals $(Y_b)_*[y]$ unless $b$ starts with $\bar a$; in the latter case subtract $F(y,v;b_{>1})$, where $b_{>j}$ deletes the first $j$ letters. For $b$ empty the value is $[y]$. If $m$ is the length of the initial run $\bar a,a,\bar a,\ldots$ in $b$ (possibly zero), successive subtractions give
\[
 F(v,y;b)-F(v,y';b)=G_*([y]-[y']),\qquad
                   G=\sum_{0\le2j\le m}Y_{b_{>2j}}.
\]
The $v$ terms cancel. At the chosen reduction the action of the alternating run of length $l\ge2$ is the product of its first $l-2$ letter values times $T_i-1$. Summing over lengths $m,m-2,\ldots$ telescopes, including the last singleton or empty run, to $T_i^{\lfloor m/2\rfloor}$ times $u_{\bar a}$ if $m$ is odd, with no extra factor if even. The rest of $b$ contributes its unchanged nonzero reduction, because there is a block break. Thus $G$ acts nontrivially. The sibling test applies.

In a putative relation, isolated last-level transpositions force equal coefficients on each set of siblings. Going up, once all terminal descendants of each child have a common coefficient, swap two children and their descendant subtrees while fixing the other subtrees. Subtraction gives the difference just computed times the coefficient difference, so the coefficients agree at this step too. Induction makes all terminal coefficients equal. The only remaining possibility is a constant value of $(cY_w+c_0\Delta)_*[\mathrm{root}]$; the generic point test excludes it unless $c=c_0=0$, by nonscalarity. The same argument without the root needs only nonzero action. In particular this is a simultaneous statement for countably many words, not a claim of independence of their union. Also, for a correspondence product $G$ of field degree $r$ on $T$, the $r$ classes $(G^j)_*([v]-o)$, $0\le j<r$, are independent modulo constants by the generic point test applied to every rational polynomial of smaller degree.

### Shortest relations in the whole tree

For any of the full trees satisfying (E), suppose all individual $u_a$ are nonscalar and all valencies are at least $k\ge5$. Any relation modulo constants with support at most $2k$ must be supported on **two complete stars of size $k$ with the same center**, with constant coefficient on each star, and their two actions must be rationally proportional.

Indeed take the convex hull of the finite support in the unrooted tree. A single point is ruled out by the generic point test; a single edge by the sibling test, re-rooting at an endpoint and swapping its neighbor with another. Every leaf is in the support. At its parent the full star of the leaf must belong to the hull: otherwise swap the leaf with a missing neighbor and use the sibling test for the identity. Leaves in the same star at one parent have equal coefficients by the same test. If the hull has diameter two, a single full star, even plus the center, is excluded by nonscalarity and the generic point test. Two or more full stars already cost $2k$, giving the assertion in this case.

Otherwise remove all leaves once, obtaining a tree $H$ with at least two vertices. Each leaf of $H$ has at least $k-1$ attached leaves of the original hull. Three such groups exceed $2k$, so $H$ is a path. An interior vertex of $H$ with attached leaves would have at least $k-2$ of them, again exceeding $2k$ in total. Each end of $H$ has just one attached star, or the bound is exceeded there as well. Write $H=p_1\ldots p_s$. Replace the sum of each group of attached leaves by its full star operator applied to its parent, subtracting the adjacent path vertex if included in that star. The relation now involves only the path vertices, with operator $c Z_a+c'\Delta$ at $p_1$, where $c\ne0$ and $c'$ includes any correction from the other end. This operator is nonzero on $T$ by nonscalarity. Re-root at $p_2$ and swap $p_1$ with a spare neighbor in its star, fixing $p_2,\ldots,p_s$. This contradicts the sibling test, including when $s=2$.

For the three normalized classes of §§4–5 with all valencies $k$, the actions of distinct colors are linearly independent. The two opposite stars of one color have identical sums in **integral** $\mathrm{CH}_0(S)$ by exact symmetry of the Chow class. They have disjoint supports by the tree property. Thus the lower bound $2k$ is attained, and the classification shows these are the only shortest relations up to scale. This last minimum-support assertion needs no progression beyond the equal degrees and sufficient largeness; the progression is used for all-word nonscalarity and the unrestricted word-shell conclusion.

## 7. Literature boundaries

* [Kleiman, §5, pp. 296–297, especially Theorems (5.2), (5.8)](https://www.numdam.org/article/PMIHES_1969__36__281_0.pdf#page=17) already treats integral cycles modulo rational equivalence, Chern-class reduction and smoothing after addition of a linear-section term; in codimension two on a fourfold the factorial is one and the smoothness inequality holds. The additional issues here are both finite projections, exact degrees and the simultaneous full mixed tree.
* [Krishnamoorthy, §§5–6, in particular Question 5.17](https://arxiv.org/html/1704.00335v2#S5.Thmthm17) treats generic graphs for correspondences of **curves**. Its two vertex colors and the étale tree questions should not be identified with several oriented branched surface relations on one vertex space. [Bordenave–Collins, Definition 6 and (12)](https://annals.math.princeton.edu/wp-content/uploads/annals-v190-n3-p03-s.pdf#page=12) give a colored permutation model with an inverse-letter constraint. Here the inverse *color and direction* can follow, provided the actual edge is different. Lato's cited biregular recurrences are the direct earlier combinatorial analogue within a block.
* [Van Geemen–Schütt, §§4.8–4.9](https://arxiv.org/pdf/2310.05196#page=13) explicitly induce RM from a sum of automorphism graphs on an auxiliary surface. This is an antecedent for algebraic RM, not a source of the specific Picard-one integral kernel or its mixed-word monodromy. [Torelli](https://arxiv.org/abs/2306.02723) studies correspondences on constant-cycle curves; the point-class statements above concern varying vertices over a very general root.
* For valence terminology compare [Pedrini, Definition 2.6 and Theorem 2.9](https://arxiv.org/pdf/1510.05832#page=5). No converse Bloch assertion is used here. In particular one cannot apply the rational Hodge argument of Lemma 2.5 to $\Gamma-\alpha\Delta$ for a nonrational complex eigenvalue $\alpha$: that complex operator can kill $H^{2,0}$ without killing the other transcendental eigenspaces. A nonscalar rational action on $T$ rules out an exterior-product valence even after scalar extension. The generic point and sibling tests above use only the implication from Chow relations to vanishing of two-form actions.

These comparisons delineate the arguments used, not a claim of priority.

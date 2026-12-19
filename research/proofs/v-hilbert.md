# VH · Small middle ranks of a sextic period algebra

## VH1 · Statement

Take the nonzero primitive middle functional of [PS1](iv-period-square.md) on a smooth sextic fourfold. The proof only needs a nonzero functional $\lambda$ in degree 12 on six variables whose apolar ideal contains a base-point-free system of quintics. In PS these include the partials. Thus the algebraic conclusions do not assume a cycle, rationality of coefficients, lifting of tangents, or even a second pole functional. Write $A=S/I$, $h_j=\dim A_j$, $r=h_1$, $b=h_6$. Unless otherwise stated, **remove the linear equations**: $S=\operatorname{Sym} A_1$, $I_1=0$. Restore $6-r$ linear generators in the original ring.

Here is the classification through **45**. Lists of Hilbert values stop at the middle and are reflected about degree 6. A CI denotes a regular sequence, not just forms of the indicated degrees.

* $r=3$ gives the CI $(5,5,5)$, $b=19$; $r<3$ is impossible.
* For $r=4$ the exact normal forms and residual-rank formulas are in VH2. In particular, **33–36 force a unique quadric and a non-CI**. At **37** there are precisely two alternatives: the quadric case with vector $(1,4,9,16,25,33,37)$, still not a CI, or the CI $(3,3,5,5)$. There is no $r=4$ case at 38 or 39. At 40 there is a unique cubic, with vector $(1,4,10,19,29,37,40)$. The first possible rank without any cubic is at least 41. The formulas for 41–45 give an ideal description and a necessary and sufficient residual test, not an assertion that every numerical possibility is attained by a rational period.
* For $r\ge5$, **the only possibilities are 38 and 45**. At 38 there are subspaces $K,M\subset A_1$ of dimension $r-3$ with $KM=0$, either disjoint or equal. In the disjoint case the functional splits as the sum of two ternary quintic-CI functionals. In the equal case it is of order at most one in the directions normal to a plane: $K^2=0$, with the explicit derivative description in VH4. The vectors are
  $$ (1,5,11,19,29,36,38),\qquad (1,6,12,20,30,36,38). $$
  In particular 38 cannot be dismissed by trying to prove $r\le4$ throughout this range; see also the genuine two-plane example in [PS4](iv-conormal.md).
* At 45 with $r\ge5$ one has **$r=5$** and
  $$ (1,5,12,22,33,42,45). $$
  The three independent quadrics of $I$ generate the ideal of a degree-three surface residual to a plane in two quadrics. More precisely they can be written
  $$ xa+yb',\quad xc+yd,\quad ad-b'c $$
  for linear forms, with $x,y$ independent and the first two quadrics regular. The complete colon presentation and equality condition are in VH8. The surface need not be assumed integral. This is a statement about the apolar ideal, **not** containment of that surface in the sextic.

Thus the middle ranks 33–40 in particular have no unlisted higher-embedding-dimension exceptions. The distinction between an ideal in the period kernel and an actual cycle is essential.

### Conventions and inputs

For a nonzero homogeneous $u\in A_i$ write $A_u=S/(I:u)$. It has socle $12-i$ by the defining perfect pairing. For a subspace $T\subset A_i$ use $A_T=S/(I:T)$; its value in degree $j$ is $\dim T A_{12-i-j}$ by duality. This last algebra need not be Gorenstein. A functional is *supported on* a linear space if it kills its linear ideal (and all relevant multiples). All nonzero derivatives of degree $e$ as functionals require at least $\lceil e/4\rceil$ variables: in the remaining variables general quintics from the system are a parameter sequence, with quotient socle four times the number of variables. Every nonzero ideal in a graded Artin Gorenstein ring meets the socle. These facts prove the statement at $r\le3$ and justify the socle comparisons below. We use $[d]=1+z+\cdots+z^{d-1}$ and $H(d_1,\ldots,d_k)=\prod [d_i]$ for a CI Hilbert polynomial.

We use [EQ3](iv-prime-comparison.md) at six variables and fifth powers, then [Clements–Lindström inside that box](https://arxiv.org/html/1212.2653v1#S1). This applies to every indicated quotient with a base-point-free degree-five part, padding with linear equations as needed. It also applies after a linear reduction of a CI of degrees at most five: its ideal has base-point-free degree-five part by taking multiples. No comparison for mixed powers is used. In degree $j$ take the lexicographically first $h_j$ vectors with coordinates in $[0,4]$, ordered from smallest to largest. All divisors must survive. Write $L(j,k,t)$ for the least required count in degree $k<j$ for $t$ such vectors. Equivalently take the largest lex position of any degree-$k$ divisor of these $t$ vectors. Small counts used below and the entire finite enumeration have reproducible integer source in VH9.

## VH2 · Four variables: two successive links

A useful identity also works for socle 11. In four variables choose a form $f$ of minimum degree $d$ in the ideal ($2\le d\le5$) and complete it by three general quintics $p_1,p_2,p_3$ of the system. Put $B=S/(f,p_1,p_2,p_3)$. The quotient functional is represented in the perfect pairing of $B$ by $G$ of degree $n=\operatorname{socdeg}B-\operatorname{socdeg}A$; thus $I=(f,p_1,p_2,p_3):G$. For socle 12, $n=d-1$, and for socle 11, $n=d$. The forms $G,f$ are regular: a common factor $a$ would give $f/a\in I$ of smaller degree (a unit here is also impossible). Rechoose the basis of the same three quintics so $C=S/(f,G,p_1,p_2)$ is a CI. This is possible since the three have no base point on $V(f,G)$. Put $V=C/(0:p_3)$, interpreted as zero when $p_3=0$ in $C$. Then

$$ h_j=B_{j+n}^{\rm dim}-C_{j+n}^{\rm dim}+\dim V_{j+n-5}. \tag{1} $$

Indeed the rank of multiplication by $G$ is the dimension in its target less the value of $B/(G)=C/(p_3)$. Negative degrees are zero. For socle 12 this gives the following **normal forms**; in the last column the displayed condition is exactly $b\le45$ together with the indicated minimal degree. Write $v_i=\dim V_i$.

|$d$|Hilbert series of $A$|socle of nonzero $V$|conditions|
|---|---|---|---|
|2|$H(2,4,5,5)+z^4 H_V$|4|$V=0$ or $v_1\le3,\ 1\le v_2\le5$|
|3|$H(3,3,5,5)+z^3 H_V$|6|$V=0$ or $3\le v_3\le8$|
|4|$H(2,4,5,5)+z^2 H_V$|8|$v_1=4,\ 9\le v_4\le13$|
|5|$H(1,5,5,5)+z H_V$|10|$v_1=4,\ v_2=10,\ v_3=20,\ 22\le v_5\le26$|

These are bidirectional algebraic descriptions: choose the two indicated regular sequences, take the displayed colon by $G$, and use the smaller quotient $V$ in the table. Conversely every algebra here has that presentation. In constructing a presentation one must require $G\ne0$ in $B$; the regular sequences and the table give the stated dimensions via (1). For $d=4,5$ the equalities in the last column force the absence of all lower equations by (1), not just the middle bound. For $d=2$ the possible nonzero pairs $(v_1,v_2)$ are restricted to
$$ (1,1),(2,2),(2,3),(3,3),(3,4),(3,5). $$
Indeed $V$ is a quotient of a ternary ring with a nonzero quadric, and symmetry and the lex bound give $v_2\ge v_1$ here. If $V=0$ for $d=2,3$, the equality of $p_3$ modulo $f,p_1,p_2$ to $G$ times a degree-$5-n$ form gives that form in $I$. Together with $f,p_1,p_2$ it is regular by the base-point condition for $B$ and gives all of $I$ by the socle. Conversely those CI Hilbert series force $V=0$.

For $d=3$, $L(6,3,1)=3$. At $v_3=3$, $v_1=v_5\le L(5,3,\cdot)^{-1}(3)=2$ (meaning the largest admissible count), so $V$ is binary; $v_2=3$ by $L(5,4,2)=3$ and symmetry. For $d=4$, $v_7=4$ forces $v_4\ge L(7,4,4)=9$. For $d=5$, $v_7=20$ forces $v_5\ge L(7,5,20)=22$. This proves the assertions at the successive thresholds, subject to excluding $r\ge5$ below. A vector equal to a CI vector is not used as a general CI criterion. For reference the only four-variable CI degree multisets with the given socle and quintic condition are $(2,4,5,5),(3,3,5,5),(3,4,4,5),(4,4,4,4)$, of middle ranks $32,37,40,44$: all degrees are at most five and sum to 16.

## VH3 · Preliminary bounds for many variables

We will use two elementary dimension observations about a space $E$ of quadrics containing **no product** of nonzero linear forms, including squares.

1. In five variables if its height is at most two then $\dim E\le3$. In six variables the corresponding bound is four, with equality requiring a linear $\mathbf P^3$ component of the base locus. In six variables at height at most three the bound is seven.
2. To see this take a reduced irreducible component of largest dimension. A nondegenerate integral variety of dimension $a$ in $\mathbf P^{s-1}$ has at least $s+(s-1)+\cdots+(s-a)$ independent quadratic restrictions. Intersect successively with general hyperplanes; each contributes the independent linear multiples of its equation, and the final nondegenerate points have at least as many quadratic as linear restrictions. Here we use the classical [Bertini theorem](https://stacks.math.columbia.edu/tag/0G4C) in characteristic zero; a general section spans its hyperplane, since another linear equation vanishing on the section differs by a constant multiple on the integral projective variety. If the component lies in a hyperplane, restriction of $E$ to it is injective. For a codimension-two component in a hyperplane this leaves at most one quadric unless the component is linear. For a surface in $\mathbf P^5$ spanning $\mathbf P^4$ it leaves at most three. For one spanning $\mathbf P^3$ but not a plane, restriction to that $\mathbf P^3$ has image of dimension at most one and kernel of dimension at most five: first restrict injectively to $\mathbf P^4$, where the kernel is divisible by one linear form. Finally, for a linear component of codimension $c$ in $s$ variables the space of quadrics vanishing on it has dimension $D=\binom{s+1}2-\binom{s-c+1}2$. Its projectivization contains the products with one factor from the linear ideal, a closed set of dimension $c+s-2$ (finite factorization). Avoidance forces $\dim E\le D-(c+s-1)$. This gives $3,4,7$ for $(s,c)=(5,2),(6,2),(6,3)$ respectively. Height one also follows directly by factoring.

**Socle 11 lemma.** A quotient of the kind in VH1 with socle 11 and embedding dimension at least four has middle values at least 25. In four variables, without a quadric, they are at least 29.

In four variables apply (1) with $n=d$. For $d=2$ this gives $25+v_2$ at degree five, and for $d=3$ it gives $25+v_3$ with $V$ of socle 7. In the latter case $V\ne0$ (the base series is $H(2,3,5,5)$ and there is no quadric), so $v_3\ge4$. For $d=4$ the series is $H(1,4,5,5)+z H_V$, $V$ of socle 9, $v_2=10$ by absence of cubics, hence $v_4=v_5\ge L(7,5,10)=14$ and the middle value is at least $16+14$. For $d=5$ the fourth value 35 already excludes a middle value at most 29 by symmetry and lex growth from degree five to seven.

In five or six variables a middle value at most 24 forces the second value (also the ninth) at most 11 by lex growth. A product $uv=0$ would cost at least $12+13=25$: the orthogonal subspaces $uA_4$ and $vA_5$ in complementary degrees have those dimensions at least, by the socle-10 bounds $L(10,6,1),L(10,5,1)$. Without a product the dimension observations give height at least three in five variables, or four in six. In five variables three regular quadrics and two quintics already have socle 11 and middle value 34. In six, four regular quadrics and two quintics have socle 12; the quotient is their colon by a linear form. Modulo that linear form the quadrics have height at least three, so the degree-six value of this further quotient is at most $[z^6]H(2,2,2,5,5)=34$. Subtracting from $[z^6]H(2,2,2,2,5,5)=68$ gives at least 34. These contradictions prove the lemma.

## VH4 · A zero product: plane pairs or a mixed pencil

Suppose $r\ge5$, $b\le45$ and there is a product of linear forms in $I$. For $u\ne0$ linear put $k_u=\dim (A_u)_1$, $b_u=\dim uA_5$. Any zero product gives two orthogonal subspaces in $A_6$, so one factor, say $l$, has $k_l=3$ by VH3. Set
$$ K=(0:l)_1,\qquad B=A_K,\qquad D=\dim B_6=\dim K A_5. $$
Then $\dim K=r-3$, $D+b_l\le b$, $b_l\ge16$ by $L(11,6,1)$, and $D\le29$. For all $u\in K\setminus0$, $A_u$ is a quotient of $B$. Two useful costs are as follows:

* If $mu=0$ for a linear $m$ and $mw\ne0$ for some $w\in K$, the kernel of $B_6\to(A_u)_6$ contains $mB_5$, of dimension at least $\dim(A_{mw})_5\ge13$ by mapping to $A_w$. With two independent products $m_iw$ this last bound is 16, by the two-dimensional socle-10 space and $L(10,5,2)$.
* If a quadric kills $u$ but not $K$, the same argument costs at least $L(9,6,1)=7$ (its multiples in degree six map to degree four of a socle-nine derivative algebra).

First assume all $k_u=3$ on $K\setminus0$. If $K^2=0$ their common linear kernel is $K$. Otherwise a general pair $u,w$ in $K$ has $uw\ne0$. Its linear kernel contains the sum of theirs but has codimension at least three by socle 10. Thus the two kernels coincide; fixing a general $u$ and extending by linearity gives a common kernel $M$ for all $w$. It has dimension $r-3$. A nonzero element of $K\cap M$ would have kernel containing $K+M$, forcing $K=M$.

If $K\cap M=0$, the identity $KM=0$ splits the functional as two ternary functionals on the planes $V(K),V(M)$, initially allowing a common one-variable summand when $r=5$. Indeed all mixed monomials vanish. Each quintic $p$ of the system applied to either functional is supported on the intersection. If that is a point with evaluation $e$, write the resulting degree-seven functional on the first side as $c_p e_7$. Commuting any two quintics gives $c_p e_5(q)=c_q e_5(p)$; by base-point-freeness subtract a multiple of $e_{12}$ on one side and add it on the other so all the individual quintic actions vanish. In the disjoint-plane case they already vanish. Both resulting summands are nonzero by $r>3$, hence ternary quintic CIs. In degrees $j\le6$ the derivative images have no overlap in complementary degree $12-j\ge6$ (a one-variable functional killed by the system has degree at most four). The polynomial restrictions in degree $j>0$ are independent except for matching the common point value if $r=5$; this costs one dimension through degree four and none subsequently, since a quintic nonzero there adjusts the value. This gives the two vectors stated in VH1.

If $K=M$, take coordinates complementary to $K$ on its plane. For $u\in K$, $u\lambda$ is ternary and is killed by the restricted quintics. Take three such quintics forming a CI, with top functional $\Phi$. Then $u\lambda=L_u\Phi$ for an injective linear map $u\mapsto L_u$ into the ternary linear forms. Every restricted quintic kills $\Phi$: otherwise a degree-seven functional would be killed by the at least two independent $L_u$, impossible. In particular $A/(K)$ is a quotient of this ternary CI. In degrees $j\le6$ it agrees with it: any relation modulo $K$ must annihilate all $L_u\Phi$, and a nonzero action on $\Phi$ in those degrees cannot be supported on at most one variable. The dimension of $K A_{j-1}$ is the dimension of the ideal of the $L_u$ in degree $j$ in the ternary CI, since the resulting functionals are supported on the plane. The quotient by that ideal has one variable truncated at five if $r=5$, and only constants if $r=6$. This gives the same two vectors and $b=38$. In both cases the displayed plane-pair condition also suffices for that conclusion: the kernels then have the indicated dimension by the three-variable minimum.

Now suppose some $v\in K$ has $k_v\ge4$. Since $b_v\ge25$, the first cost above shows its linear kernel is exactly $(0:K)_1$; put $U=B_1$. Thus $\dim U=k_v\le r-1$. The second cost shows every quadric of $A_v$ is common to $B$.

**Exclusion of dimension five for $U$.** This would require $r=6$. No $u\in K\setminus0$ could have $k_u=3$, since two independent elements of its linear kernel modulo that of $v$ cost $16+16>29$. Thus $K$ injects in $U$ (the common kernel is spanned by $l$, which cannot belong to $K$), and every nonzero member has rank five. The products $K U$ in $\operatorname{Sym}^2 U$ have dimension $15-3=12$, whereas $\dim K A_1=\dim B_{10}\le7$ by $D\le29$. The kernel gives at least five quadrics of $A_v$ without a product: a product in $K U$ has a factor in $K$, and multiplication by any such nonzero factor on $U$ is injective into $A_2$. This product map on $K U$ is well defined by the common linear kernel. By VH3 these quadrics have height at least three, impossible since a socle-11 CI $(2,2,2,5,5)$ has middle value 34. Hence $\dim U=4$.

**The rank-four pencil.** There is a common quadric $Q$ on $U$. Otherwise every rank-four member has $b_v\ge29$, hence $b_v=D=29$. A rank-three member $u$ would give a linear $m$ killing $u$ nonzero on $U$; the first cost is then at least 16 instead of 13, since $A_{mv}$ has four variables (no quadric for $A_v$) and $L(9,5,4)=16$. Thus all members have rank four and value 29. Equality $B_6=(A_v)_6$ implies equality also in degree five: multiply a putative relation by all linear forms, then use the definition of $B$. Hence on a pencil of independent members the pairings $B_5\times B_6\to\mathbf C$ defined by $v\lambda$ would be square and nonsingular at every projective parameter, contradicting the positive degree of the determinant. The common quadric is unique: in four variables two independent quadrics in the ideal of $A_v$ either give a regular pair (socle at most 10), or share a linear factor whose colon has socle 10 and is killed by two independent linear forms, impossible.

All $w\lambda$, $w\in K$, on $U$ are now represented by independent-in-parameter quadrics $G_w$ in the CI $P=(Q,p_1,p_2,p_3)$ of socle 13, the $p_i$ chosen from the restricted system. For a rank-four member $v$, $G_v,Q$ are regular as in VH2. Rebase the $p_i$ so $C=S_U/(Q,G_v,p_1,p_2)$ is a CI, where $S_U=\operatorname{Sym} U$. By perfect pairing in $S_U/P$,
$$ D=37-\dim(S_U/(P,G_K))_7. $$
Indeed the dual of $B_6$ is the span of the $G_w$ times degree five in the degree-seven piece. Now $\dim C_7=12$. Any independent $G_w$ modulo $Q,G_v$ removes at least four dimensions there, by $L(8,5,1)$ on $C/(0:G_w)$ of socle eight; two independent ones remove at least eight by $L(8,5,2)$. Therefore $D=29$, $b_l=16$, $b=45$, $\dim K=2$, $r=5$.

We show $h_2=12$ also in this mixed case. In $A/(K)$ the second value is six: it maps onto the ternary $A_l$, whose second value is six by $L(10,9,3)$ and symmetry. Here $U=A_1/\langle l\rangle$.

* If $l\notin K$, the image of $K$ in $U$ is two-dimensional. The kernel of its seven-dimensional space of formal quadratic products into $A_2$ is contained in the span of $Q$. If $Q$ vanishes on the common line $V(K,l)$, lift it using factors in $K$; the result kills $K$ and $l$, so kills $\lambda$ (otherwise degree 10 in at most two variables). Thus $\dim K A_1=6$. To rule out the contrary, take a ternary quintic CI on $V(K)$ with top functional $\Phi$ as above, and write $l\lambda=g\Phi$, $Q\lambda=q\Phi$ using a linear and a quadratic form, respectively; the latter is supported there because $Q$ kills $K$. On that plane $lq=gQ$ as polynomials, by commutation and absence of cubic relations. If $Q$ is nonzero on the common line then $g$ is proportional to $l$, and $q$ to $Q$ with the same nonzero constant. Absorb this constant into $\Phi$. All system quintics kill $\Phi$: a degree-seven derivative would otherwise be killed by $l,Q$ and the system, whereas $(1,2,5)$ on the plane has socle five. Now $\lambda-\Phi$ is supported on $V(l)$, has rank four in degree one by the derivative $v\lambda$, and is killed by $Q$. The two degree-six derivative spaces have zero intersection: a common functional is supported on the line and killed by the nonzero restricted $Q$ and the system, hence has degree at most five. Their ranks therefore add (the degree-six pairings are symmetric, so disjoint images give additive ranks), giving at least $19+32>45$ by VH2.
* If $l\in K$, write $K=\langle l,v\rangle$. Then $v^2\ne0$ and the first cost applied to $l$ gives $\dim(A_{v^2})_5=13$, hence $k_{v^2}=3$ by $L(9,5,4)$. Its second value is six by $L(9,8,3)$. The unique quadric of $A_v$ is $vx$ on $U$, where $x$ spans the remaining linear kernel of $v^2$. Write $l\lambda=g\Phi$, $vx\lambda=q\Phi$ on the plane $V(K)$ as before. Here $q\ne0$ since $v$ has rank four. In $v A_2$ the subspace supported on that plane is exactly $vx A_1$: modulo $l$ the quadrics killing $v^2$ are just $xU$ by the second value six. If $g\nmid q$, the intersection with $l A_2$ has dimension one, because $q S_1\cap g S_2$ on the plane is spanned by $gq$ and there are no ternary CI relations in degree three. This gives $\dim K A_2=9+6-1=14$, contradicting $\dim B_9\le13$ from $D=29$. Thus $g\mid q$. The same support calculation in degree one gives $vA_1\cap lA_1$ of dimension one, spanned by $vx$, so $\dim K A_1=4+3-1=6$.

This finishes the zero-product analysis except for identifying the quadrics at 45, which will also follow from the section argument below.

## VH5 · A finite-section bound, retaining the residual side

We now give a different argument for **no product**, and for the remaining $r=5,h_2=12,b=45$ case. It is important not to apply ordinary lex growth to an assumed mixed-power CI. We instead use two actual Artin quotients with the same cap five.

Choose $r-3$ regular low equations $f_i$ of degrees $d_i$ in $I$, and put $n=\sum(d_i-1)$, $M=\prod d_i$. Complete them by three general quintics $p_1,p_2,p_3$ from the system. Let $R=S/(f_i)$ and $B=R/(p_1,p_2,p_3)$. The functional is represented by a nonzero $G\in B_n$, so $I=(f_i,p_1,p_2,p_3):G$. Fix a lift of $G$ and consider the pure surface
$$ Y:\ R/(0:G),\qquad m=\deg Y,\qquad 1\le m\le M. $$
Its ring embeds up to shift in $R$, so it has no embedded components. Its ideal lies in $I$. The opposite residual is defined by $0:(0:G)$ in $R$. At the generic points the rings of the CI are Artin Gorenstein, so the two generic lengths add to those of the CI.

After fixing $G$ we may and do choose a general new basis in the **same span** of the $p_i$. On the CI surface the span is base-point-free and defines a finite map to a plane (its line bundle is ample). Thus the first two members meet each reduced component transversally in its smooth open part, avoiding any prescribed proper closed subset of the surface of dimension $\le1$. This also works with nonreduced structures: on dense open sets of the target of the finite map the coordinate modules and the kernels, images and cokernels of multiplication by $G$ are locally free by generic freeness. Formation of these images and kernels there commutes with taking the fiber. This explains why $G$ having originally depended on the three quintics does not create a general-position assumption. We may also require $S/(p_1,p_2)$ integral: before rebasing, general members of the original base-point-free system cut a smooth complete intersection by characteristic-zero Bertini (or generic smoothness of the incidence); it is connected by the Koszul resolution, and smoothness persists on an open set of bases.

Put $D=R/(p_1,p_2)$, $N=0:_D G$, $U=0:_D N$. The quotients $D/N,D/U$ are the saturated rings of residual finite schemes, of lengths $25m$ and $25(M-m)$. Indeed annihilator quotients embed in sums of copies of $D$, hence have no irrelevant torsion; on the finite scheme they are the generic fibers just described. Denote the Hilbert function of $D/N$ by $H(j)$. It dominates $h_j$ because $N$ maps into the annihilator of $G$ modulo $p_3$.

We record the duality calculation. For a linear form $t$ avoiding the finite CI, $D$ is graded free over $\mathbf C[t]$, and $D/tD$ is Gorenstein of socle $e=n+8$. The pairing over $\mathbf C[t]$ given by extracting the coefficient of a lifted top basis vector in products is perfect with shift $e$: reduce modulo $t$ and use the CI pairing and graded Nakayama. Both annihilator quotients are free over $\mathbf C[t]$ (finite torsion-free graded modules), so dualizing the quotient sequences commutes with reduction. Orthogonal ideals for the pairing are exactly annihilators by associativity and perfectness. In particular if $a_j=H(j)-H(j-1)$ with $H(-1)=0$, $c_j=[z^j]([5]^2\prod_i[d_i])$, the Artin reductions of $D/N,D/U$ have respective vectors
$$ a_j,\qquad c_j-a_{e-j}. \tag{2} $$
In particular $\dim U_k=25m-H(e-k-1)$, using zero or full values outside the range. This proof applies to any saturated subscheme of a finite CI and its residual, using the double-annihilator property locally and saturation.

Modulo $p_3$, the image of $G D_j$ can lose at most $\dim U_{j+n-5}$ dimensions. Indeed if $p_3 z\in G D_j$, then $Nz=0$ since $p_3$ is regular on $D$. Consequently
$$ h_j\ \ge\ H(j)+H(12-j)-25m,\qquad b\ \ge\ 2H(6)-25m. \tag{3} $$
Equality in the second inequality is exactly $p_3 U_{n+1}\subset G D_6$. This estimate retains information from the *opposite* residual even when the surface itself need not be Cohen–Macaulay.

## VH6 · Which sections survive?

We specify the regular equations for VH5. Lex gives $h_2=h_{10}\le17$, $h_3=h_9\le28$. In the no-product case:

* For $r=5$ the quadrics have height at most two (three would give socle at most 11). Thus $h_2\ge12$ by VH3. At $h_2=12,13$ use two quadrics; at 14 use the irreducible quadric and one cubic not its multiple, which exists since $35-5>28$. At 15 use two cubics: there are at least seven, and a common quadratic factor would leave at most five. A common linear factor would give a socle-11 colon in five variables with second value at most eight, whereas symmetry requires at least $L(10,9,5)=9$. A linear system with no fixed factor contains a regular pair by avoiding the factors of a fixed member.
* For $r=6$ four regular quadrics completed by two quintics would give the socle-12 CI with middle value 68. Thus the height is at most three, $h_2\ge14$ by VH3. At height three use three quadrics. Otherwise there must be exactly four independent quadrics ($h_2=17$), of height two. Every codimension-two component of their base locus is a linear $\mathbf P^3$ by VH3. Not all cubics in $I$ can vanish on such a space: that would leave at most $28-20=8$ dimensions in $A_3$ from its linear ideal, but any of its nonzero linear forms has socle-11 colon with six variables and second value at least $L(10,9,6)=10$. Choose a regular pair of quadrics, then a cubic avoiding all their components. Components not common to the system of quadrics are avoided using linear multiples of quadrics. This gives degrees $(2,2,3)$.
* In the mixed case of VH4 we have $r=5,h_2=12$. Three quadrics cannot all have a common linear factor, since its colon would have only two variables. Thus we again have a regular pair.

Here are the finite integer bounds. For each row take $a$ as in (2), impose the lex growth inequalities on **both** vectors of (2), $\sum a_i=25m$, and the displayed prefix lower bounds on $H(0),\ldots,H(5)$. These follow from the indicated $r$, the least $h_2$ in the row, and $h_j=h_{12-j}\ge L(10,12-j,h_2)$ for $3\le j\le5$. Entries in the final column are the successive minima of $2H(6)-25m$ for $m=1,\ldots,M$; a dash means infeasible. VH9 gives the recurrence and full source.

|low degrees|prefix bounds|lower bounds in order of $m$|
|---|---|---|
|$2,2$|$1,5,12,20,29,34$|–, 38, 45, 50|
|$2,3$|$1,5,14,23,32,37$|–, 42, 45, 52, 55, 50|
|$3,3$|$1,5,15,24,33,37$|–, 42, 45, 42, 47, 52, 55, 50, 37|
|$2,2,2$|$1,6,14,23,32,37$|–, 42, 45, 44, 57, 68, 73, 68|
|$2,2,3$|$1,6,17,27,36,41$|–, 44, 51, 46, 47, 54, 55, 54, 63, 68, 63, 50|

We remove the exceptions other than $m=2,3$.

**Full support for $(3,3)$.** Then $G$ of degree four is regular in $R$ by unmixedness and the generic-length equality. Rebase so $C=R/(G,p_1,p_2)$ is a CI. As in (1), $b=126-89+\dim(C/(0:p_3))_5$. The last quotient if nonzero has socle ten and contributes at least 13. If zero the same formula at degree one gives $h_1=4$ (equivalently $p_3$ is a linear multiple of $G$ modulo the other equations, giving a linear relation). Both are impossible.

**$m=4$ for $(3,3)$ or $(2,2,2)$.** In the former row the only $a$ passing (2), the prefix bounds and (3) with $b\le45$ are
$$ (1,4,10,10,14,16,16,13,9,5,2,0,0),\qquad (1,4,10,11,14,16,16,13,9,5,1,0,0). $$
The opposite finite scheme, of length 125, has a quadric by (2). It lies in the smaller CI consisting of this quadric, one general member of the two original cubics, and $p_1,p_2$. Indeed modulo $p_1,p_2$ the quadric is regular by integrality, and the original cubics have height two there. Residual duality (2) in this smaller CI now gives, respectively,
$$ (1,4,1,2,3,4,4,3,2,1,0,0),\qquad (1,4,2,2,3,4,4,3,2,0,0). $$
Neither is an Artin Hilbert vector: growth $1\to2$ from degree two, or $2\to3$ from degree three, violates lex growth. For $(2,2,2)$ each surviving $a$ has $a_{10}=1,a_{11}=0,a_9=5$. Thus the opposite length-100 scheme has Artin reduction starting $(1,4,7)$, in particular a linear equation in projective five-space. As above it lies in the CI of this linear equation, two general quadrics of the three, and $p_1,p_2$. That CI already has length 100 but its reduction starts $(1,4,8)$, a contradiction. No smoothness of the residual schemes is needed.

## VH7 · The low-degree surface in the absence of products

If $m=2$, the pure surface lies in a union of two hyperplanes: a reduced integral quadric spans at most $\mathbf P^3$, two planes can be covered individually, and on a double plane the square of its linear ideal vanishes generically and hence everywhere by purity. Here and below the degree bound for the span follows by cutting to nondegenerate points as in VH3. Thus $m=2$ is impossible without a product. In the mixed case of VH4 it is also impossible: nondegeneracy excludes the integral case, two planes spanning the ambient space give the disjoint-kernel condition of VH4, and a double plane gives the square-zero condition. Both would give 38.

It remains to treat $m=3$, which forces $b=45$ and $H(6)=60$ by the table and (3). In the no-product case we show the surface must be integral. Products vanishing on the **finite section** are forbidden too, since its ideal is contained in $I$. A plane and an integral quadric are covered by two hyperplanes. For a union of three planes counted with multiplicities, two different planes meeting along a line can be covered by one hyperplane; covering the remaining plane individually gives a product even for a double component, by the generic square-zero property. Here purity justifies passing from generic vanishing to the scheme.

For clarity we give the interpolation details in the other plane cases. On a reduced plane the two general quintics cut 25 distinct points, avoiding all other components. The restriction dimensions in degrees $4,5,6$ are $15,19,22$, by the CI series. Two other planes meeting this plane in at most points can be suppressed by multiplying by one linear equation from each of their ideals. On the chosen plane their restrictions contain the products of two point ideals, allowing the same point twice if suppressing a double plane. These products in degree six still surject onto the 22-dimensional restriction space. Indeed the quotient by the product in that degree is evaluation at the two points or the first jet at a repeated point (immediate in coordinates); a combination of the two quintics nonzero at the point or points, times linear forms, surjects onto those data. An empty intersection only enlarges the space of linear restrictions. Thus three distinct planes give at least $3\cdot22$ dimensions. A double plane alone gives at least $22+19$ dimensions: after restricting to its reduced points, a general normal linear equation generates the one-dimensional nilpotent direction at each of the 25 local length-two sections, and can be multiplied by degree-five forms. The other plane adds 22 by the same suppression argument. Both contradict 60.

**Triple plane.** At the 25 points we may assume the section algebras all have generic type, by shrinking the open locus of the finite projection. If their radicals square to zero there is a forbidden product. Otherwise each is $\mathbf C[\epsilon]/(\epsilon^3)$. The normal linear forms generate its radical locally since the restrictions of the quintics to the plane cut transversally. Choose a normal form $x$ generating at all points, and an independent normal $y$. Write $t_i$ for the first-order ratio $y/x$ at the $i$th point. There must be at least three distinct values: otherwise $(y-a x)(y-b x)$ vanishes on the section for suitable constants. Trivialize the homogeneous coordinates by a linear form avoiding the points, let $P_j\subset\mathbf C^{25}$ be the reduced degree-$j$ evaluation space, and $T=\operatorname{diag}(t_i)$. By the three radical layers,
$$ H(6)\ \ge\ 22+\dim(P_5+TP_5)+\dim(P_4+TP_4+T^2P_4). \tag{4} $$
We show the two latter terms are at least 22 and 17.

There is a further constraint on the ratio: its distinct values on a general fiber occur with **equal multiplicities**. Indeed, choose $x,y$ generically *before* the final general choice of basis of the three quintics. The first-order ratio on the reduced plane is a rational function: take the images of $y,x$ in the one-dimensional radical modulo its square at the generic point. This ratio specializes to the indicated ratios at a general fiber by generic freeness, or by eliminating the two transverse tangential parameters locally. Under the finite map of the plane defined by the three quintics, take the intermediate function field generated over the target field by this ratio. On a dense open the two successive covers have distinct geometric fibers of their respective degrees, and distinct conjugate ratio values on the intermediate cover: normalize in the intermediate field and discard branch, pole and discriminant loci, using characteristic zero. The ratios thus come in blocks each of size at most $25/3$.

For the reduced plane CI there is a nondegenerate diagonal pairing with $P_j^\perp=P_{7-j}$ for $0\le j\le7$. In fact $P_7$ has codimension one, and a functional killing it has all nonzero coordinate weights: a vector isolating a point cannot occur before degree eight, since its first occurrence would give a socle vector in the Artin linear reduction (multiplication by each linear form agrees on it with scalar multiplication by the reducing form). Products and the CI dimensions now give the assertion. Thus $T$ is self-adjoint. No nonzero quadratic eigenvector exists: it would have to vanish off a single value block, while a nonzero quadric contains at most ten of the points by Bézout with a general quintic of the pencil.

If $\dim(P_5+TP_5)\le21$, orthogonality gives at least four independent quadrics $q$ with $Tq$ also a quadric. For any two, $(Tq)q'=q(Tq')$ even as polynomials since no quartic vanishes on all the points. All images are therefore multiplication by one rational function, and in lowest terms its denominator divides all those quadrics. A nonconstant denominator allows at most three dimensions, and a constant denominator would give quadratic eigenvectors. If instead $\dim(P_4+TP_4+T^2P_4)\le16$, then $P_4+TP_4$ is already invariant (if its dimension is 15, $P_4$ itself is invariant). Hence $P_5+TP_5$, obtained by multiplying by plane linear forms, is invariant and has dimension at most $19+3=22$. Its orthogonal is then a nonzero invariant subspace of $P_2$, again giving a quadratic eigenvector. Formula (4) now gives at least 61.

Thus without a product the cubic surface is integral and nondegenerate. Cutting twice shows $r\le5$, so $r=5$. Its general hyperplane curve is an integral nondegenerate cubic in $\mathbf P^3$. On its normalization a degree-$j$ hyperplane multiple has at most $3j+1$ sections (subtract points successively). The exact hyperplane restriction sequences on the integral surface therefore give $h^0(\mathcal O_Y(2))\le1+4+7=12$. Since the ideal of $Y$ lies in $I$, we get $h_2\le12$, hence 12. This also excludes the higher-$h_2$ rows without any classification of singular cubic scrolls.

## VH8 · The equality presentation at 45

We have proved $r=5,h_2=12$, including the mixed case. Apply VH5 with two regular quadrics again. The case $m=2$ was excluded above, so $m=3$ and the residual surface has degree one, hence is a plane $V(x,y)$ by purity. Write the quadrics as $xa+yb',xc+yd$. In $R$ the annihilator of $(x,y)$ is generated by $\Delta=ad-b'c$. One direct verification uses the comparison of the two Koszul resolutions: the map on top Ext from the plane ring to that of the two quadrics multiplies by $\Delta$, and identifies the former with $\operatorname{Hom}_R(R/(x,y),R)$ up to shift. Indeed for any $R$-module the change of rings in degree two reduces to Hom since the Koszul resolution of $R$ has dual cohomology only in degree two. Equivalently one may resolve the module over $R$, apply the two-step Koszul duality to free terms and take degree zero. By the double annihilator at the generic points and purity this is the ideal of $Y$ in $R$. Thus the three displayed quadrics form exactly $I_2$.

In $D$ the opposite finite section is the plane cut by $p_1,p_2$, hence $U=(x,y)D$. To be explicit, choose the two cuts generally as above; the plane section is saturated and agrees locally with the opposite residual at every point. Formula (2) gives
$$ (a_j)=(1,4,7,10,13,14,11,8,5,2,0). $$
The normal form is the colon of $(xa+yb',xc+yd,p_1,p_2,p_3)$ by $G$ of degree two supported as in VH5 (i.e. $0:_R G=(\Delta)$). The exact equality test is
$$ p_3(x,y)D_2\ \subset\ G D_6. $$
This is both necessary and sufficient for $b=45$ in this presentation by (3). Since $U$ is generated in degree one, the equality propagates to every $j\ge6$ in (3) by multiplication. Reflecting gives $(1,5,12,22,33,42,45)$ as asserted. In particular no assumption that an arbitrary determinantal cubic is sufficient was made.

## VH9 · Integer details and reproducibility

For clarity the finite computation is a dynamic program, not a search over equations or over floating-point periods. In degree $j$ keep the last value $a_j$ and the sum so far. For equal states keep the minimum accumulated sum through degree six; all future restrictions depend only on this state. For consecutive values $u=a_{j-1},v=a_j$ the tests are ordinary forward lex growth $u\to v$ at $j-1$, and $c_j-v\to c_{j-1}-u$ at $e-j$ for the reversed complement. Prefix bounds use the sum so far. This proves the recurrence by induction; for the two short exceptional lists retain paths instead of minimizing. The following standalone JavaScript gives the exact counting code (also including the box, CI and symmetric-vector routines for the auxiliary bounds). All indices and counts are small integers. The $[5]^2$ in the section computation corresponds to adding two caps 4.

```js
const box = (n,d) => n===0 ? (d===0?[[]]:[]) :
  [0,1,2,3,4].flatMap(a=>box(n-1,d-a).map(u=>[a,...u]));
const B = Array.from({length:15},(_,d)=>box(6,d));
const cuts = (j,k) => B[j].map(u=>
  1+B[k].findLastIndex(v=>v.every((a,i)=>a<=u[i])));
const cg = (k,j,h) => cuts(j,k).filter(x=>x<=h).length;
const cmap = new Map;
const Co = (k,j,h) => {
  let key=k+' '+j+' '+h;
  if(!cmap.has(key)) cmap.set(key,cg(k,j,h));
  return cmap.get(key);
};
const cache = (k,h) => Co(k,k+1,h);
const L = (j,k,t) => Math.max(0,...cuts(j,k).slice(0,t));
const poly = c => c.reduce((a,n)=>Array.from({length:a.length+n},(_,k)=>
  a.slice(Math.max(0,k-n),k+1).reduce((s,x)=>s+x,0)),[1]);
const allvec=(e,r,hmax)=>{
  let w=[];
  const rec=a=>{
    if(a.length===Math.floor(e/2)+1){
      const v=[...a,...a.slice(0,(e+1)>>1).reverse()];
      if(v.every((n,i)=>i<1||n<=cache(i-1,v[i-1]))) w.push(v);
      return;
    }
    let j=a.length;
    for(let m=1;m<=Math.min(cache(j-1,a.at(-1)),hmax);m++)
      if(a.every((n,i)=>n<=Co(j,e-i,m))) rec([...a,m]);
  };
  rec([1,r]);return w;
};
const sigmas=(c,lim,minprefix,mull)=>{
  const e=c.length-1,wmax=c.reduce((a,b)=>a+b,0);
  let states=new Map([['0 0',0]]);
  for(let j=0;j<=e;j++){
    let nxt=new Map;
    for(const [key,z] of states){
      let [h,len]=key.split(' ').map(Number);
      for(let a=0;a<=c[j];a++){
        if((minprefix[j]||0)>len+a || j &&
           (a>cache(j-1,h)||c[j-1]-h>cache(e-j,c[j]-a))) continue;
        const idx=a+' '+(len+a), val=z+(j<=lim?a:0);
        if(!nxt.has(idx)||val<nxt.get(idx)) nxt.set(idx,val);
      }
    }
    states=nxt;
  }
  return Array.from({length:wmax/mull-1},(_,i)=>{
    let l=(i+1)*mull;
    let h=Math.min(...[...states].filter(([k,z])=>
      +k.split(' ')[1]===l).map(([k,z])=>z));
    return [l,h,2*h-l];
  });
};
const secpaths=(c,p,degree,cap=45)=>{
  const e=c.length-1,max=(degree+cap)>>1; let out=[];
  const tail=(j,h)=>{
    let total=0;
    for(let k=j+1;k<=e;k++){h=Math.min(c[k],cache(k-1,h));total+=h;}
    return total;
  };
  function rec(x,s){
    let j=x.length,u=x.at(-1);
    if(j>e){if(s===degree)out.push(x);return;}
    for(let a=0;a<=c[j]&&s+a<=(j<=6?max:degree);a++){
      if((p[j]||0)>s+a || j &&
         (a>cache(j-1,u)||c[j-1]-u>cache(e-j,c[j]-a)) ||
         s+a+tail(j,a)<degree) continue;
      rec([...x,a],s+a);
    }
  }
  rec([],0);return out;
};
const rows=[
  [[1,1,4,4],[1,5,12,20,29,34]],
  [[1,2,4,4],[1,5,14,23,32,37]],
  [[2,2,4,4],[1,5,15,24,33,37]],
  [[1,1,1,4,4],[1,6,14,23,32,37]],
  [[1,1,2,4,4],[1,6,17,27,36,41]]
];
for(const [c,p] of rows){
  const h=poly(c);
  console.log(c,sigmas(h,6,p,25),
    2*h.slice(0,7).reduce((a,b)=>a+b)-h.reduce((a,b)=>a+b));
}
for(const i of [2,3]){
  const [c,p]=rows[i], h=poly(c);
  for(const v of secpaths(h,p,100)){
    const w=h.map((m,j)=>m-v[h.length-1-j]);
    console.log(v,w);
    if(i===2) console.log(poly([1,2,4,4]).map((m,j)=>m-w[j]).reverse());
  }
}
```

The code uses that the degree-$j$ monomials all of whose degree-$k$ divisors are among the first $h$ form a lex initial segment: the largest degree-$k$ divisor is obtained by filling its exponents from the left up to those of the monomial and stopping at total $k$, an order-preserving operation. The bound `tail` only uses iterated upper growth, so cannot discard an eligible vector. These computations are auxiliary to the arguments; passing the inequalities is not an existence proof for a Gorenstein algebra.

**Limits.** No converse from a bare value of $h_6$ to smoothness of period equations, containment in the sextic, or algebraicity of the primitive class is intended. Even at the small ranks one must distinguish true Hodge germs from their tangent spaces. In particular the quadric case at 33–37 is not the CI of the earlier [SG2 bound](iv-sextic-gap.md), and the residual surface at 45 was obtained from finite Hilbert data rather than from an assumed representative. No claim is made that every normal form occurs for a smooth equation with a rational Hodge line.

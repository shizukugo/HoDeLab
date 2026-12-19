# IX.85b · Contact sextics: full period ranks, smooth joint germs and invisible markings

Write $S=\mathbf C[x_0,\ldots,x_4,z]$, $S'=\mathbf C[x_0,\ldots,x_4]$. Use the contact theorem for the *exhaustion* assertion at a very general cyclic member. The apolar calculations, smoothness assertions and explicit cycles below do not require a variational Hodge conjecture. Let $r$ be the primitive rational Hodge dimension (the whole dimension is $1+r$), $d_\alpha$ the rank of the infinitesimal Hodge equations, and $c$ the actual codimension. All period ranks and codimensions are in the **full sextic space**, with dimension 462 before or 426 after removing linear-coordinate directions. A joint rank is the codimension of the common tangent, not a single-class rank.

* For every smooth arithmetically Cohen–Macaulay (ACM) contact surface satisfying the generation hypothesis, the one-surface bounds below are sharp: single ranks at most $95,170,205$ in the three binary types, simultaneous codimension at most 285. The $6\times6$ linear determinant attains all four. Its general six-sheet member has $r=5$, including a two-dimensional rational space invisible to **both** quotients of VIII.6; every nonzero vector there has rank 170.
* A cubic scroll and a degree-six Bordiga surface give $r=10$, a smooth simultaneous germ of codimension **304**, and a single marking with **$d_\alpha=c=243$** whose smooth germ carries two independent classes. The joint blind space has dimension four and maximum single rank **190** here. There is also a mixed example with $d_\alpha=247$; only bounds on its actual codimension are claimed.
* Even on a very general five-dimensional primitive contact space one can have $d_\alpha=62$ but **every** branch has $c\ge89$. For a different contact surface there are *blind* rank-62 markings with every branch of codimension at least 75. The classes are algebraic, not merely detected.

## 1. A graded determinant common to all the sheets

Take a smooth connected ACM surface $C\subset\mathbf P^4$ with $\mathcal I_C(5)$ generated, and a general $A\in S'_e$, $em=6$, $m=2,3,6$. Work with
\[
 F=z^6-A^m+H,\qquad H\in H^0(\mathcal I_C(6)),\qquad w_i=z^e-\xi_i A,\quad \xi_i\in\mu_m.
\]
The divisor of $A$ on $C$ is reduced, so the splitting number is exactly $m$. Use general data in the indicated families. The contact theorem gives $r=m-1$; for $m=1$ it gives $r=0$. Denote the components by $Y_i=V(I_C,w_i)$ and their primitive projections by $\alpha_i$.

In the minimal Hilbert–Burch presentation let the generator degrees be $a_1,\ldots,a_N$ and the column shifts $b_1,\ldots,b_{N-1}$. In fact $a_i\le5$. A nonzero term of the maximal minor omitting a minimum-degree row gives $N-1\le\min a_i\le5$, since all nonzero entries have positive degree. If $a_i>5$, projecting the presentation to that row must give an everywhere surjective sheaf map: the degree-five sections come from the low rows. Thus at least five positive-degree entries in this row are required on $\mathbf P^4$. In the equality case $N-1=5$ every column shift is at least 7, and every selected entry in the minimum-row-omitted minor has degree one. All rows except that omitted one then have degree at least 6, impossible since one generator cannot generate the codimension-two ideal sheaf. This also shows $A$ can be taken ambient (ACM restriction is surjective).

Adjoin a last column, $b_N=6$, to express $H=\det M$ with $\deg M_{ij}=b_j-a_i$, zero entries allowed. Let $P$ be the submaximal-minor ideal in $S'$. General $H$ is smooth outside $C$ and has finitely many singularities, by Bertini and generation of $N^*_{C/\mathbf P^4}(6)$; in particular it is irreducible. The proper ideal $P$ has height four by the determinantal height bound and $V(P)\subset\operatorname{Sing}H$. Choose $A$ nonvanishing at these points. Put $B=S'/P$. The height-four [Gulliksen–Negård resolution, Goryunov–Mond §3.1 (11)](https://wrap.warwick.ac.uk/id/eprint/739/1/WRAP_mond_tjurina_milnor.pdf#page=11) gives a one-dimensional graded Gorenstein ring of Hilbert series $D(t)/(1-t)$. Explicitly, writing $\delta_{ij}=b_j-a_i$,
\[
 (1-t)^4 D(t)=1-\sum_{ij}(t^{6-\delta_{ij}}+t^{6+\delta_{ij}})+\sum_{ij}(t^{6+a_i-a_j}+t^{6+b_i-b_j})-2t^6+t^{12}.
\]
Indeed the first generators are cofactors, the middle relations are left/right traceless matrix actions, and the remaining two modules are the reversed duals shifted by 12; these shifts homogenize the ordinary resolution. Equivalently use the generic resolution and specialize at expected height. Thus $D$ is the Hilbert polynomial in $t$ of an Artin reduction by a regular linear form, symmetric with socle degree eight. It is coefficientwise bounded by
\[
 D_*=(1,4,10,20,35,20,10,4,1),
\]
attained by a general linear $6\times6$ matrix. Its first five columns give a smooth degree-15 surface: the deeper rectangular rank stratum has codimension six, the first stratum is transverse for a general matrix, and connectedness follows from Hilbert–Burch. This extends the balanced determinant calculation of `research/reports/VI_REVERSE_DETERMINANT.md`, not a claim that the balanced case itself is new.

For a nonempty proper subset $E$ of labels put $W_E=\prod_{i\in E}w_i$, $t_E=e|E|$, and $\alpha_E=\sum_{i\in E}\alpha_i$. Its self-pairing is
\[
 \alpha_E^2=\tfrac{t_E(6-t_E)}6\,\Delta,\qquad
 \Delta=\int_C c_2(N_C^*(6))=(\deg C)^2-6\int_C c_1(N_C)h+36\deg C>0.
\]
Indeed the union is cut on the cone over $C$, away from its vertex, by a degree-$t_E$ equation and is finite flat of degree $t_E$ over $C$. Its normal Chern class in $X$ is the pullback of $c(N_C)(1+t_E h)/(1+6h)$, by the regular embeddings, even for a reducible union. Subtract $(t_E\deg C)^2/6$ from the self-intersection. Positivity also follows since the general conormal section has a finite zero scheme containing the nonempty rank-drop locus. For the determinantal examples $\Delta$ counts those points: along $C$ the original columns have rank $N-2$, and the normal derivative vanishes exactly when the last column is in their span. In particular $\alpha_i\alpha_j=\Delta(\delta_{ij}e-e^2/6)$.

### The period ideal

Use the pole-three functional $\lambda_\alpha$ and its annihilator $I_\alpha$ as in `research/proofs/iv-period-square.md`, PS1–3. In particular the rank is $\dim(S/I_\alpha)_6$ by residue differentiation. Then
\[
 I_{\alpha_E}=(P,W_E,W_{E^c}). \tag{1}
\]
Here are two justifications of the required inclusions. Vary all entries by arbitrary forms of their indicated degrees, and the two factors arbitrarily in all six variables. The family $V(\text{maximal minors of the first }N-1\text{ columns},W_E)$ is flat locally by Hilbert–Burch and regularity of the last equation. It supplies the transported class. The differential spans the degree-six part of the displayed ideal, hence gives apolar containment for all generators of degree $\le6$ by multiplying by sextics. For possible cofactors of larger degree, the following also gives a direct geometric proof.

On $Z_i=V(H,w_i)$ delete the finite locus where $M$ has corank at least two. This threefold is integral for general $A$ (valuation one on a general branch section over $H$); on the remaining open the right kernel is a line $L\subset\bigoplus_j\mathcal O(-b_j)$. Omitting column $j$ cuts the zero divisor of its kernel coordinate, of class $c_1(L^*)-b_jh$: locally the adjugate is the product of the kernel and cokernel vectors up to a unit. If the coordinate is identically zero, every such cofactor already vanishes on $Y_i$. Otherwise the divisor differs from the last-column divisor $Y_i$ by an ambient multiple of $h$ on $Z_i$, and deleting finitely many points does not affect dimension-two Chow groups. Its primitive image in $X$ is the same. Every corresponding cofactor vanishes on that divisor, so kills its middle residue by the restriction argument of PS3 (or [Movasati–Sertöz, Proposition 2.2](https://arxiv.org/html/1908.03221#S2.Thmtheorem2)). This supplies all of $P$ for each $\alpha_i$. The two complementary factors work by the sum of all sheets being ambient. Finally the right side of (1) has Gorenstein quotient of socle degree 12: $W_E,W_{E^c}$ are parameters on $B[z]$ since $A$ misses the finite support. The nonzero functional on its top forces equality.

## 2. Every single rank and every partition germ

Regard $R=B[z]$ as finite graded free over the binary polynomial ring $T=\mathbf C[u,v]$ via $u=z^e,v=A$ (both degree $e$). The fibre $R/(u,v)$ is Gorenstein of socle $6+2e$. Lift a homogeneous basis and project to the top basis coefficient, obtaining $\tau:R\to T$ of degree $-(6+2e)$. The $T$-pairing $\tau(rr')$ is perfect: modulo $(u,v)$ it is perfect, and its determinant is homogeneous of degree zero by socle symmetry. By (1), up to a **single** nonzero scalar,
\[
 \lambda_{\sum c_i\alpha_i}=\beta\circ\tau,\qquad \beta=\sum_i c_i\xi_i\operatorname{ev}_{(\xi_i,1)}\ \text{on binary degree }m-2. \tag{2}
\]
Indeed each individual evaluation follows from its linear factor and the top degree; the one relation among these evaluations is Vandermonde with coefficients $\xi_i$, and $\sum\alpha_i=0$. By the perfect relative pairing the quotient is $R\otimes_T T/\operatorname{ann}\beta$. For a nonzero marking the binary ideal is a complete intersection of degrees $j,m-j$, $1\le j\le m/2$ (codimension-two Gorenstein, or Hilbert–Burch and the socle shift). In particular with $[k]=1+t+\cdots+t^{k-1}$ the exact rank is
\[
 R_{ej}(D)=[t^6]D(t)[ej][6-ej]. \tag{3}
\]
One finds $j$ by the first noninjective binary catalecticant of (2). For $m=2$ only $R_3$ occurs, for $m=3$ only $R_2$, and for $m=6$ all three occur. A sum of a subset gives $R_{\min(t_E,6-t_E)}$. The remaining two-dimensional rational order-six packet for $m=6$ is invisible to both quotients of VIII.6: (2) is supported at $u^4,v^4$, both coefficients nonzero for every nonzero rational vector. Its ideal is $(uv,u^4+c v^4)$ with $c\ne0$, hence rank $R_2$. The common ideal of that packet is $(uv,u^5,v^5)$ modulo $P$, so its joint **infinitesimal** rank is $[t^6]D(1+2t+2t^2+2t^3+2t^4)$, not claimed smooth. For $m=2,3$ the whole packet is in the quotient images.

For a partition into $k\ge2$ blocks of geometric degrees $n_i=e|E_i|$ write $L_i=W_{E_i}$, $Q_i=\prod_{j\ne i}L_j$. The common ideal modulo $P$ is $(Q_1,\ldots,Q_k)$: in the binary ring subtract from an element of $\bigcap_i(L_i,Q_i)$ a multiple of each $Q_i$ matching it modulo $L_i$. The remainder is divisible by their product of all $L_i$, by coprimality. Extend by freeness. The only syzygies are generated by $L_i Q_i-L_k Q_k$ (reduce a relation modulo each $L_i$). The actual joint period **scheme** is smooth of codimension
\[
 J_{(n_i)}(D)=[t^6]D(t)\,\frac{1-\sum_i t^{6-n_i}+(k-1)t^6}{(1-t)^2}. \tag{4}
\]
Indeed the full family $\det M+\prod_i L_i$ with arbitrary homogeneous entries and arbitrary factors of prescribed degrees carries all block cycles and its differential spans exactly the common ideal in degree six. Restrict to an immersion slice. This image lies in the smooth envelope from independent period derivatives and has the same dimension, so gives equality of analytic ideals. This applies in particular to every single subset sum via two blocks. It does **not** assert smoothness for arbitrary linear combinations.

At very general points of this joint germ the primitive Hodge dimension is exactly $k-1$, and all classes are algebraic. In fact every rational class persistent on the germ is Hodge at the centre, hence belongs to the span of the original sheets by the contact theorem. Alternatively, if the ideal is generated in degrees $\le6$ one doesn't need that theorem here: the tangent times $S_6$ fills degree 12 of the common ideal; the quotient in that degree has dimension $k-1$ by (4) (the binary polynomial has top coefficient $k-1$ in degree four). Every persistent period functional kills these products. The $k-1$ independent classes already account for them. For the first argument in case of higher generators, (2) and the products of $Q_i$ by binary forms of complementary degree in binary degree $m-2$, times the lifted relative socle, impose exactly the same $k-1$ bound; these products are in the degree-six tangent times $S_6$ since $\deg Q_i\le5$. Exclude countably many proper analytic loci. When the central contact lattice is integrally saturated, the coarsened lattice generated by $h^2$ and block sums is saturated as well: in the presentation with sole relation $\sum[Y_i]=\deg(C)h^2$ blockwise equality of integer coefficients is a saturated condition, and the integral marking transports.

Here are reproducible values. A column $ab$ means a complete intersection of degrees $a,b$ in $\mathbf P^4$, so $D=[a][6-a][b][6-b]$; $*$ means $D_*$ and $2+3$ is the two-surface formula of §3. The partition lists degrees, not numbers of sheets. In particular $51,42,33$ are $R_1,R_2,R_3$ for a single surface.

|degrees|11|12|13|22|23|33|*|2+3|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|51|19|32|37|54|62|71|95|108|
|42|32|54|62|92|106|122|170|189|
|33|37|62|71|106|122|141|205|224|
|411|35|59|68|100|115|132|180|199|
|321|44|74|85|126|145|167|235|254|
|3111|47|79|91|134|154|177|245|264|
|222|48|81|93|138|159|183|255|274|
|2211|51|86|99|146|168|193|265|284|
|21111|54|91|105|154|177|203|275|294|
|111111|57|96|111|162|186|213|285|304|

For example the $4\times4$ matrix of row degrees $(2,2,1,1)$, all column shifts six, gives $D=(1,4,10,20,27,20,10,4,1)$ and joint six-label codimension **261** with $r=5$, not the rank-one phenomenon of VIII.6. The $13$ column, row $411$, is a smooth joint codimension **68**, not a claim that the single-class bound 67 is optimal.

## 3. Two different smooth contact surfaces and a transverse single marking

Use $m=6$, $A$ linear. For $n=2,3$ let $B_n$ be independent general $(n+1)\times n$ linear matrices in $x$, and $r_n$ their vectors of signed maximal minors. These give smooth connected ACM surfaces $C_n$ of degrees 3,6, meeting transversely at 18 points, with $A$ nonzero there. The union ideal sheaf is generated in degree five by the products: locally at intersections the two pairs are transverse parameters. The tensor of the two Hilbert–Burch ideal resolutions resolves the product sheaf (Tor independence), and intermediate line-bundle cohomology on $\mathbf P^4$ vanishes. Thus **all** allowed equations have the form
\[
 F=z^6-A^6+r_2^t M r_3,\qquad M\text{ a }3\times4\text{ linear matrix}.
\]
The residual threefold has only finitely many singularities: the same generic conormal argument on each surface away from intersections, and at crossings a general bilinear form on the two normal pairs is nonsingular. The contact theorem gives primitive rank 10, whole rank 11. Independently, the primitive Gram matrix is the tensor of $I_6-\mathbf 1\mathbf 1^t/6$ with $\left(\begin{smallmatrix}57&18\\18&84\end{smallmatrix}\right)$ by §1 and transverse intersections of matching sheets only. This exhibits the ten independent classes explicitly.

Apply §1 separately to $[B_2\mid M r_3]$ and $[B_3\mid M^t r_2]$ (adjust signs for determinants), obtaining ideals $P_2,P_3$ with
\[
 D_2=(1,4,7,10,13,10,7,4,1),\qquad D_3=(1,4,10,16,22,16,10,4,1).
\]
For the **same partition on both surfaces**, write $W=(Q_i)_i$. Then
\[
 (P_2,W)+(P_3,W)=(r_2,r_3,W).
\]
All cofactors other than $r_n$ lie in the opposite maximal-minor ideal. Modulo $W$, the two maximal-minor ideals intersect in their product. Indeed $S/W$ is Cohen–Macaulay of dimension four; the two ideals have height two separately and combined height four by avoidance of $A=0$ at intersections. The Hilbert–Burch resolution remains exact after quotient by the other ideal, proving Tor independence. Hence the intersection of $(P_2,W),(P_3,W)$ is generated by $W$, the products $r_{2,i}r_{3,j}$, and the remaining cofactors from each side: subtract those cofactors first. This is exactly the degree-six differential of varying all $B_n,M$ and all factors in the full variables. Thus the simultaneous scheme is smooth as before. The correction in the quotient exact sequence is computed by the tensor of the two Hilbert–Burch resolutions, giving (4) with
\[
 D_{2+3}=D_2+D_3-(1+2t)(1+2t+3t^2)=(1,4,10,20,35,26,17,8,2).
\]
At very general points of the joint germ the primitive rank is $2(k-1)$ by the degree-twelve argument (all generators here have degree at most five). This also computes the common blind tangent rank 199 by substituting $(zA,z^5,A^5)$ for $W$, without asserting integrability of that blind tangent.

**An elementary smooth single germ beyond the one-surface maximum.** Number sheets by successive powers of $\zeta=e^{\pi i/3}$. On $C_2$ take the sum over $012$, on $C_3$ over $123$. The two cubic pairs (block and complement) span all binary cubics: $P_0=\prod_{j=0}^2(z-\zeta^j A)=z^3-2\zeta z^2A+2\zeta^2 zA^2+A^3$ and its three rotations by $1,3,4$ give two independent even and two independent odd combinations. Thus the sum of the two period ideals contains $(r_2,r_3,(z,A)^3)$, whose quotient has last nonzero degree $3+2=5$. The two full single Hodge tangents are transverse in degree six. Their individual ranks are $93,150$. The map from $S_6$ to the direct sum of the two degree-six quotients is onto, and the individual pairings there are perfect. Consequently **every** rational combination with both coefficients nonzero has rank $93+150=243$. Its Hodge scheme equals the smooth transverse intersection: the latter has the same codimension and carries both classes. This gives arbitrarily large saturated generator squares of such rational directions at a fixed centre by positivity and finiteness of bounded lattice vectors, without claiming rank one there.

The very general primitive rank on that transverse germ is **exactly two**. A persistent vector at the centre is a sum of the original two packets. Multiply either cubic for the first surface by a degree-three generator $s$ of $r_3$; this is a common tangent. Choose $s$ nonzero in $B^{(2)}/A$, where $B^{(2)}=S'/P_2$; otherwise this socle-eight quotient would equal the common socle-at-most-three quotient. Pair $s$ to its socle by a degree-five form, and use the remaining linear binary factor in $S_6$. The second packet is killed, so (2) forces the first packet functional to kill both cubics times every binary linear form. That is the asserted one-dimensional line. Interchange the roles, using a quadratic of $r_2$ and a degree-six socle partner (split a spare linear factor into the tangent). This proves the assertion. Both transported generators are genuine moving surface cycles.

**These full germs are not confined to cyclic sextics.** For the six-label germs and any containing germ above, the tangent contains $z^3A^2L(x)$ for arbitrary linear $L$. A smooth sextic with a pure coordinate has a direction $u$ with $\partial_u F=\ell^5$ up to scale. Necessarily $\ell(u)\ne0$ by smoothness at $[u]$; integrating gives the split form. The projective incidence of direction and fifth power is unramified over the smooth equation space: at fixed equation an infinitesimal change of direction perpendicular to $\ell$ gives a quintic independent of $\ell$ in split coordinates, which cannot belong to $\ell^4 S_1$ unless zero, forbidden by smoothness. Properness then gives finitely many local embedded branches. At our centre every pure direction is either the $z$ axis or an $x$ direction (a mixed fifth power has mixed terms). Tangency requires $\partial_u\dot F\in J(F)_5+\ell^4S_1$. The displayed tangent violates this at the $z$ axis by its $z^2$ term and at every $x$ axis by its $z^3$ term for general $L$. Thus nearby very general full-germ examples genuinely lose the pure coordinate.

## 4. Sharp invisible rank for the pair; reproducible exact minor

For a blind marking on the pair the only nonzero $z$-exponent sums in the bilinear form are 0 and 4. The latter pairings kill $A$ in the remaining variables, by (2). Blocks $1,3$ contribute at most $2\cdot20$, block 2 at most 35. In blocks $0,4$ the first input quotient has dimension at most 108, since it kills $(P_2,A^5)\cap(P_3,A^5)$, and the second has dimension at most 10 modulo $A$. There are at least three further radical dimensions: for each of the three independent quadrics $s$ of $r_2$ modulo $A$, take $s(z^4-c A^4)$ with $c$ cancelling the second packet's evaluation on the binary quartic. The first packet vanishes on $s$, and the second either vanishes identically or has both extreme coefficients nonzero by rationality. The quotient dimensions here may be taken in the **fixed** spaces of dimensions 108 and 10, even if a packet vanishes. Hence the bound is $40+35+108+10-3=190$.

Here is an exact small finite-field certificate for attainment on a general member, also giving some additional scalar ranks. It uses the fact that in each packet, for a monomial $H$ in $x$,
\[
 \lambda(z^j H)=m_j\,\nu(A^j H),\qquad 0\le j\le4,
\]
where $\nu$ is any socle functional of $S'/(P_n,A^5)$ in degree 12, and $m_j=\beta(u^j v^{4-j})$ up to a common nonzero scale. This is (2) using a lifted basis of $B/A$ over $\mathbf C[A]$. It tests existence of a nonzero minor over the complexified rational packets, **not** that arbitrary normalized modular coefficients are rational Betti coordinates.

Use $p=1009$, $A=x_4$, $\zeta=375$ in the field. Initialize $s=329$; each next coefficient is $(s\leftarrow48271s\bmod2147483647)\bmod1009$. Generate $B_2,B_3,M$ in that order, row-major, five coefficients per entry in variable order. Take maximal minors omitting row $i$ with sign $(-1)^i$ starting at zero. The following pseudocode specifies all eliminations (monomials are ordered lexicographically by **ascending exponent tuple**).

```
For each cofactor ideal P separately:
  nu vanishes on multiples of A^5.
  For j = 0,...,4:
    unknowns = nu(A^(4-j) * x^b), b in four variables, |b|=8+j
    rows: nu(A^(4-j) * x^c * g)=0
          for every cofactor g and every four-variable |c|=8+j-deg(g)
    substitute previously computed higher A powers.
    Solve over F_1009 in the indicated column order;
    at j=0 set the sole nonpivot unknown to 1.
  (columns,rank) = (165,164),(220,220),(286,286),(364,364),(455,455).
Let T be all sextic monomials z^j x^b, j<=4, x now in five variables.
For each pair of rows (j,b),(k,c) in T set l=j+k.
  Entry = 0 if l>4, otherwise
      m[l]*nu_1(A^l*x^(b+c)) + 2*n[l]*nu_2(A^l*x^(b+c)).
Take matrix rank over F_1009.
```

For $m=(1,0,0,0,1),n=(1,0,0,0,2)$ the rank is **190**. For $m=n$ the moments of the first $t$ consecutive sheets, namely $m_j=\sum_{i=0}^{t-1}\zeta^{i(j+1)}$, the ranks at $t=1,2,3$ are **108,189,224**. Thus also for the *same* two-block partition a general rational scalar combination attains the simultaneous codimension and its germ is the smooth one of §3. Full row ranks at $j=1$ imply the cofactor ideals modulo $A$ have height four; the socle solutions and the indicated nonzero minors therefore lift on a nonempty characteristic-zero open by the same pivot minors and the Gorenstein formula. The smooth, transverse, contact-general opens intersect it by irreducibility. Arbitrary nonzero normalization constants are absorbed into coefficients for the complex witness; rational vectors are Zariski dense in the corresponding rational subspaces. The upper bound proves exactness for blind rank 190. Its actual codimension is not being inferred from the minor.

**Optional mixed example.** Continue the same random stream after the first 150 coefficients. Instead of $r_2$ use two arbitrary quadrics (generate coefficients in the same ascending tuple order in five variables), then a fresh $B_3$, then a $2\times4$ linear $M$. The first $P$ is generated by the quadrics and the two quartics $Mr_3$, the other as before. The same five elimination sizes occur and moments of $012$ versus $123$ give rank **247**. The corresponding individual ranks are $106,150$; their joint tangent codimension is $106+150-9=247$ since the overlap polynomial is $[2]^2(1+2t+3t^2)(1+2t+3t^2)$ (one of the final factors is the binary cubic truncation). For general rational relative coefficient this gives $247\le c_{\min}\le256$ by the intersection dimension theorem on the two smooth individual germs. No transversality is asserted in this mixed case.

## 5. Low rank does not make the codimension-67 theorem applicable

Here are explicit second-order bounds on **all** branches at very general cyclic contact points. Use $m=6$ and a complete intersection of degrees $(2,3)$. For any norm-one $q\in\mathbf Q(\zeta)$ with $q^6\ne1$ (for instance $(2+\zeta)/(2+\zeta^{-1})$) prescribe Fourier coefficients
\[
 c_i=\tfrac16\sum_{k=1}^5 q^{k-3}\xi_i^{-k}.
\]
They are rational by conjugation, and (2) is proportional to evaluation at $(q,1)$. Write $p=z-qA$. Thus $d_\alpha=R_1=62$, with $p S_5$ in the formal tangent. I obtain **$89\le c_{\min}\le186$**, not an equality claim. The same argument for $(3,3)$ gives $d_\alpha=71$, $c_{\min}\ge106$.

Let $\mu$ denote the actual pole-four functional, normalized so $3\mu(F_i U)=\lambda(\partial_iU)$. On the tangent cone of the reduced period locus,
\[
 \mu(T V^2)=0\qquad(T\in I_{\alpha,6}), \tag{5}
\]
by the Taylor expansion in PS1: the linear term of the equation with numerator $T$ vanishes identically. To prove an extra codimension $b$ it suffices to find a $b$-plane in the first-order kernel on which these quadrics have only the origin in common, by the projective dimension theorem. This property is open: project the closed incidence of a common projective zero. The normalized quadratic restrictions on tangent slots are algebraic in the CI parameters up to common scalar. For clarity, each individual CI cycle has pole-three functional the residue trace of its generator ideal up to scale; the ratios are fixed by (2). For a product $T V^2$ here, each term has a binary part of degree at least three. If needed to justify openness away from a separated point, one can instead use the following algebraic de Rham argument: the relative cycle classes of the flat complete intersections are algebraic de Rham sections (Gysin, or their Koszul Chern characters in the smooth family), and the Griffiths forms are algebraic relative de Rham classes. Pairing gives regular functions locally, up to a fixed comparison scalar. Thus no analytic-density claim is substituted for a very general algebraic open. Alternatively for these CI products differentiate the normalized socle identities as in PS3.

It suffices to take a smooth separated witness $F=z^6-A^6+H(x_0,\ldots,x_3)$, $A=x_4$, $H=uU+vV$ with the four paired degrees. Use $D=\mathbf C[x_0,\ldots,x_3]/(u,U,v,V)$ also for the Artin ring, $\theta$ its degree-eight trace. Normalize $\lambda(z^k A^{4-k}G_8)=q^k\theta(G_8)$. Reduction in $z,A$ gives, for binary degree 10,
\[
 18\mu(z^k A^{10-k}G_8)=\theta(G_8)\begin{cases}(k-5)q^k&k\le4,\\0&k=5,\\(k-5)q^{k-6}&k\ge6.\end{cases}
\]
Larger binary degree gives zero. Taking the third finite difference shows $18\mu(p^3 g_7G_8)=(1-q^6)\theta(G_8)[z^4A^4](p g_7)$, where $g_7$ is binary of degree seven: only exponents 3 and 4 survive with coefficients $1,-q$.

Use input layers of binary degrees $b=2,3,4$ of the form $p U_{b-1} X_{6-b}$ and test by $T=p H_{9-2b}Y_{2b-4}$. Here $U,H$ are binary, $X,Y$ in the four other variables. Eliminate layers successively from $b=2$ upward, since higher mixed terms then have binary degree greater than ten. For each selected $X$ whose square can be isolated by some $Y$, the equations require the coefficients of $pU^2$ accessible by multiplication with every $H_{9-2b}$ at $z^4A^4$ to vanish.

* $b=2$: all coefficients vanish; take all two parameters in $U_1$ and one $X_4$ with $\theta(X_4^2)\ne0$, which exists by perfection.
* $b=3$: coefficients 1 through 4 vanish. Thus $pU_2^2$ is a sum of pure fifth powers, impossible for nonzero $U_2$ since $q\ne0$ and a two-term such sum is squarefree. This gives three parameters per selected $X_3$.
* $b=4$: take $U_3=x z^2A+y zA^2$. The two coefficients are $2xy-qx^2,y^2-2qxy$, forcing $x=y=0$. This gives two parameters per selected $X_2$.

The following tiny certificates supply the isolated squares. Specialize $D$ first to the monomial quotient with exponent caps $1322$ for $(2,3)$ or $2222$ for $(3,3)$. Each word denotes an exponent tuple; a pair stands for the sum of the monomials. In each list, in order, the product of the displayed two monomials (the square when a singleton) is nonzero and its exponent occurs in no other pair among all monomials in that row and the **later** rows of that list. Take $Y$ to be its complementary monomial to the caps. This triangular test also makes the selected inputs independent.

```
caps 1322, X3: 0201+1101, 0111+1110, 0102+1020, 0021+0300, 0012+0210
           X2: 0200+1010, 0110, 0101, 0011+1001, 0002+0020
caps 2222, X3: 1101, 0102+2010, 1110, 0120+2001, 1011, 0021+1200, 0012+0210
           X2: 1100, 1010, 0200+1001, 0110, 0011+0101, 0002+0020
```

The monomial quotient is used **only** for the Artin trace and binary-degree-ten systems, not for a period calculation on a singular variety. Their no-common-projective-zero conditions remain true for nearby regular tuples, including tuples with smooth separated $H$ (general, or factor two smooth binary sextics into complementary factors). The higher-degree vanishing remains exact for separated smooth data. This gives the actual smooth period witness, then openness in the full presentation as above, intersecting the smooth-contact open. The extra codimensions are $2+3\cdot5+2\cdot5=27$ and $2+3\cdot7+2\cdot6=35$. For countably many choices of rational $q$ one can take the very general data simultaneously.

**Blind variants.** Use $\lambda(A^4G_8)=a\theta(G_8)$ and $\lambda(z^4G_8)=b'\theta(G_8)$ with $ab'\ne0$ and no other binary moments. Replace the three input layers by $zA X_4$, $(x z^2 A+y zA^2)X_3$, $(z^3A+z^2A^2)X_2$, with scalar parameters in the first and last layers. Use as binary tests respectively $z^4A^2$; then $z^3A,z^2A^2,z^4-(b'/a)A^4$; then $zA$. Pole reduction at binary degree ten now has only the two relevant terms $z^6A^4,z^4A^6$ with coefficients $a,-b'$ after multiplying by 18. The middle tests first force $xy=0$, then exclude either remaining square. The other layers each give a nonzero square coefficient. All inputs lie even in the common blind tangent. For $(3,3)$ this adds $1+2\cdot7+6=21$, hence every branch of a nonzero rational blind marking has codimension at least $122+21=143$; the simultaneous blind locus has codimension at least $132+21=153$ by applying the same quadrics on its smaller tangent. For $(1,3)$, caps $0422$, use

```
X3: 0210, 0201, 0111, 0012+0300
X2: 0200, 0110, 0011+0101, 0002+0020
```

This gives the announced blind $62+1+8+4=75$. In all cases the joint full-sheet germ supplies an upper bound for the minimum codimension. None of these inequalities assumes an equality between period rank and actual codimension.

## 6. Scope relative to earlier results

VIII.6 §§3–5 concern (a) the two quotient correspondences detecting each marking of rank at least 341, sharp at 340 at Fermat, and (b) a different rank-one/triple-map mechanism with actual codimension 261. The order-six packets here lie in the **common kernel** of those two averages, because the labels transform by the regular permutation representation modulo the trivial character. Thus even the whole blind packets, including the 170 and 190 ranks, are supplied by actual cycles without changing that threshold. The rank-243 transverse class is not asserted blind; it has a stronger conclusion than a nonzero pairing, with its full two-class germ. These are not isolated/rigid markings and 304 is a **joint**, not a single, codimension.

V5.39 (`research/proofs/v-compression.md`) needs **some actual reduced branch** of codimension at most 67 and produces quartic support and a normal-function conclusion, not a universal rank test. The subsequent `research/reviews/phase6-cost-85.md` records the EQ3-dependent 85 extension and the extra zero-excess qualification for 88. Examples above can lie strictly beyond these hypotheses; the fake rank-62 example lies beyond 85 on every branch. Compare `research/proofs/ix-four.md` §5's $38\to\ge98$ at Fermat: the present examples concern very general contact families with known small **entire** Hodge spaces, not an improvement of that numerical separation. The new input is exhaustion, exact full-germ geometry and explicit algebraicity on these families, not an assertion of a larger general low-codimension threshold or an absence of other supports.

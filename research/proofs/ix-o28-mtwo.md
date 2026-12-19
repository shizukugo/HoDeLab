# IX.37 · The order-28 route, elliptic row $M=2$

For the exact scope of the finite certificate and the strengthened exclusion independent of marking, see the [review](../reviews/ix-o28-mtwo-ref.md).
**Result.** The cyclic auxiliary geometry exists. There is a three-parameter Weierstrass family, generically with fibres $5I_7+2I_2+9I_1$, and a separate four-torsion construction with $I_{28}+I_3^*+2I_2+7I_1$. The norm obstruction is nonzero, with opposite residues at the two special fibres. It is not permissible to discard the row by the generic-fibre reflection. Below I give the necessary fibre/section list for a return, derive the normal forms, construct smooth minimal $X$, and give a finite arithmetic certificate with two further consequences for the first family:

* At an explicit characteristic-zero member, and at a very general member, **all 42 non-invariant classes lie in the transcendental part**.
* Those same members **cannot** be the desired $\mathrm{PSL}_2(8)$ return. The group supplies an algebraic intertwiner from a seventh-root character to its inverse; the certificate forbids it, even over finite extensions. This is not a proof of nonexistence on the exceptional loci, nor a K3 correspondence.

All geometric assertions are over $\mathbf C$ except in the specialization argument. The starting hypothesis for the necessary conditions is the $M=2$ row of `viii-maps.md` §§5–6, including the rank-42 *transcendental* requirement. I do not use the preceding elimination of other rows to prove the constructions.

## 1. Quotient, branch and norm

Write $Y=X/\langle\sigma\rangle$, $p:A\to Y$ for its minimal resolution. In this row $e(X)=12\cdot6-16=56$, $e(Y)=(56+6\cdot7)/7=14$. The five $A_6$ strings and two $[4,2]$ strings (entries denote negatives of self-intersections) add 34. This gives precisely $48=e(A_{\min})$, so the resolution is already minimal. The canonical formula gives $K_A\ge_{\rm num}2F$ up to nonnegative fibre terms, with $F$ an elliptic fibre over $\mathbf P^1$. By adjunction every exceptional $(-2)$ is vertical and each exceptional $(-4)$ has canonical degree two. Consequently both $(-4)$'s are sections, there are no multiple fibres, and $K_A\sim 2F$. Call the disjoint sections $O,P$ and their attached $(-2)$'s $E_O,E_P$. Use $O$ as origin.

Write the extension as $w^7=f_0$. Its divisor residues on $A$ are supported on the exceptional strings. They are nontrivial on each string: the punctured local cover upstairs is the connected universal cover of the punctured cyclic quotient. If all residues on a string vanished the normalized cover would be étale on a neighbourhood of the string by purity, and trivial on a sufficiently small plumbing neighbourhood retracting to that tree. Intersection of a principal divisor with the exceptional curves, modulo 7, now gives on a $[4,2]$ string residues $(a,4a)$, and on an $A_6$ string $(j,2j,\ldots,6j)$ with $j\ne0$. Thus **every** exceptional component is ramified. The horizontal residues sum to zero by fibre degree. Taking a suitable power fixes them as $-1,+1$ at $O,P$; then the residues at $E_O,E_P$ are $3,4$. On the generic elliptic fibre one can arrange
\[
 \operatorname{div}(f_0)=P+6O-7Q,\qquad [7]Q=P. \tag{1}
\]
Indeed the residual divisor divided by seven determines a degree-one class, hence a rational point; multiply by a seventh power. Divisibility is in the Mordell–Weil group, **not** divisibility of $P-O$ in $\operatorname{Pic}(A)$ (its square is $-8$).

The involution $\iota:z\mapsto P-z$ extends to the minimal surface and takes the component through $O$ to that through $P$. Write $f_0\iota(f_0)=c_0(t) h^7$ on the generic rational quotient (the divisor there is divisible by seven; the image of $O$ is rational). The valuation of $c_0$ modulo seven is the sum of the two component residues just specified, because the components through sections have multiplicity one. If $E_O,E_P$ are on the same fibre, all valuations vanish modulo seven. Over $\mathbf C(t)$ this gives a seventh power and the inversion lift. For a return this is impossible: its quotient by the reflection has $p_g=1$ (the invariant forms from $A$ are negated and the opposite eigenlines exchanged) and transcendental rank at least 21. The bound $b_2=22-8q-K^2$ on the minimal model forces $q=K^2=0$, Picard rank one, hence K3, not elliptic. On it the integral dihedral adjacency satisfies $x^3+x^2-2x-1=0$ on the transcendental lattice, impossible on its cyclic even-order discriminant group by reduction modulo 2. This is the reflection argument of `viii-maps.md` with the rank hypothesis retained. Thus the two special fibres are distinct and
\[
 \operatorname{div}(c_0)\equiv 3[t_O]-3[t_P]\pmod7. \tag{2}
\]
This is forced, not a freely chosen twist.

One other return-only test is important. The non-invariant part of $H^2(X)$ is entirely transcendental. A vertical rational $(-2)$ disjoint from the branch strings is impossible: it survives unaltered on $Y_{\rm reg}$ and splits into seven disjoint $(-2)$'s on $X$, whose classes cannot all agree. In particular a fibre with no vertical residues cannot be reducible: intersection modulo seven forces $O,P$ onto the same component and any other component would split.

## 2. Local fibre calculation

Use the Kodaira graphs and Shioda heights as in [Schütt–Shioda, §§4, 6, 11.8 and Table 4](https://arxiv.org/pdf/0907.0298#page=51). Write $v_D$ for a vertical residue. The equations at a vertex are
\[
 2v_D=\sum_{D'\ne D}(D.D')v_{D'}+P.D-O.D \quad(\bmod 7). \tag{3}
\]
Call an $A_6$ of starting residue $\pm r$ a string of colour $r=1,2,3$. Call a fibre special if it contains $E_O$ or $E_P$, ordinary otherwise.

**Multiplicative fibres.** Number the $I_n$ polygon by $0,\ldots,n-1$ starting at $O$. Let $Q$ meet $j$, $P$ meet $d$, and $7j=wn+d$, $0\le d<n$. The vertical coefficients relative to the coefficient at 0, using (1), are
\[
 G(i,d)-7G(i,j),\qquad G(i,j)=\min(i,j)-ij/n.
\]
This follows by the second-difference equation, and reduces to $\min(i,d)+wi$. Thus the two arcs from $O$ to $P$ and back, lengths $d,n-d$, have slopes $w+1,w$ in cyclic order. On an ordinary fibre the ends are zero; each nonzero-slope arc has length divisible by seven and contributes a string of the slope's colour per seven edges. A zero-slope arc contributes none. This includes $d=0$ by ignoring the empty arc.

On a special fibre the marked component has only zero neighbours. Equation (3) or the slopes give $w=3$ and
\[
 d=7u+1,\quad n-d=7v+1,\quad n=7(u+v)+2,\quad j=4u+3v+1. \tag{4}
\]
All $u+v$ strings have colour 3. The graph with two vertices joined with intersection number two also covers type III, using the $I_2$ calculation.

**Other additive fibres.** For clarity here are the graph exclusions. When $O,P$ meet the same component on an ordinary additive fibre, (3) is homogeneous, so all residues vanish: delete the zero component met by $O$ and the finite Cartan determinant is prime to seven. Type IV has no room for an $A_6$, and a single marked vertex on it fails (3) at the third vertex. In the affine $E$ graphs, type $II^*$ has only one simple component. For $IV^*,III^*$ the two distinct unmarked section vertices and an $A_6$ require at least eight vertices; only $III^*$ has eight and deleting its two multiplicity-one ends leaves a fork, not a path. With one special end its zero neighbour is distinct from the opposite section end, requiring at least nine vertices if there is a string; without a string (3) fails at the opposite end.

For $I_n^*$ the affine $D_{n+4}$ graph is a path of $n+1$ double vertices with pairs of simple leaves at its ends (four at one vertex for $n=0$). Distinct ordinary section leaves cannot be at the same end because their neighbour would need both signs. At a special leaf the adjacent double vertex is zero, so its twin leaf cannot be $P$ (or $O$ in the reversed case), has residue zero, and is disjoint from the branch. This is excluded by the splitting test. For opposite ordinary ends, read the path from the other leaf at the $O$ end to the other leaf at the $P$ end. The residues start $4,1$ and progress by $4$ to the opposite leaf, with a virtual zero before and after the path. Thus $n+4=7k$, with $k$ strings of colour 3. The far component of $P$ is a spin component, as is that of $Q$ since $7\equiv-1\pmod4$ in this component group. Its local height is $7k/4$; the double of it has contribution $1$ for odd $k$, $0$ for even $k$.

## 3. Heights and the complete necessary list

Put $c_v(R)=\operatorname{contr}_v(R)$, $B_m(v)=m^2c_v(Q)-c_v([m]Q)$. The height identity gives
\[
 \sum_v B_m(v)=8(m^2-1)+2m^2 O.Q-2O.[m]Q. \tag{5}
\]
For $I_n$ (also III using $n=2$), $B_m=n b_m(j/n)$, where
\[
 b_m(x)=m^2x(1-x)-\{mx\}(1-\{mx\}).
\]
This piecewise linear function is concave with strict slope drops at $a/m$, $0<a<m$. On an ordinary polygon $j/n$ is the length-weighted mean of the slopes divided by seven. On a special polygon use (4): lengths $7u,7v,2$ at $4/7,3/7,1/2$. Concavity bounds $B_m$ from below by adding the following costs per string and per special fibre:

| $m$ | colour 1 | colour 2 | colour 3 | special |
|---|---:|---:|---:|---:|
| 2 | 2 | 4 | 6 | 2 |
| 3 | 6 | 12 | 14 | 4 |
| 4 | 12 | 22 | 26 | 8 |
| 7 | 42 | 70 | 84 | 24 |

The last row is exact, since consecutive sevenths bound an interval of linearity. For $D_{7k}$ the four actual costs are $7k-(k\bmod2),14k,28k,84k$, with the same bounds and exact last row.

Let $x,y,z$ be the colour counts. From $m=7$, $O.P=0$ and $x+y+z=5$ we obtain $6x+10y+12z=48+14O.Q$. Its maximum is 60, so $O.Q=0$ and $(x,y,z)$ is $(1,3,1)$ or $(2,0,3)$. Order two or three for $Q$ is impossible: $j/n$ with denominator two or three never gives colour 1, nor does an additive fibre. Hence $m=2$ in (5) gives upper bound 24, eliminating the second triple and forcing equality. The $m=3$ bound 64 is likewise exact. Thus $O.[2]Q=O.[3]Q=0$.

If $[4]Q\ne O$, the $m=4$ bound 120 is exact too, and $O.[4]Q=0$. This excludes $D_{7k}$ by its strict excess. Equality forbids mixing the slopes $3,4$ by $m=2$, $2,3$ or $4,5$ by $m=3$, and $1,2$ or $5,6$ by $m=4$. The only ordinary two-slope possibility is colour 1 with an adjacent zero-slope arc, length at most one since otherwise an interior zero vertex is disjoint from the branch. Formula (4) has at most one string. We get this list, with component indices up to reversing the numbering:

| role | fibre | $j$ for $Q$ | $d$ for $P$ |
|---|---|---:|---:|
| one colour 1 | $I_7$ or $I_8$ | 1 | 0 or 7 respectively |
| three colour 2 | $I_{7k}$ for the parts $k$ of a partition of 3 | $2k$ | 0 |
| one colour 3 | $I_7$, or merged with one special to give $I_9$ | 3 or 4 | 0 or 1 respectively |
| each unmerged special | $I_2$ or III | 1 | 1 |
| remainder up to Euler 48 | $I_1$ or II | 0 | 0 |

In particular $\widehat h(P)=8-\sum c_v(P)>0$ (total contributions at most $7/8+8/9+1/2$), so this is the non-torsion case.

**The order-four exception is real.** If $[4]Q=O$, the colour 1 requires $j/n=1/4$ up to reversal. Slopes $2,1$ then require $n=28k$, supplying $k,3k$ strings of colours 1 and 2. Hence a single $I_{28}$, $j=7,d=21$. The remaining colour 3 cannot occur on an ordinary polygon ($j/n=1/2$ would give an even number) or a special one (the same fraction with equality at $m=2$ gives just $I_2$). It must be $I_3^*$, with $Q,P$ at the two far leaves relative to $O$. Both specials are $I_2$: a section of order four injects into the component group at additive reduction in characteristic zero, excluding III. The remaining Euler budget is seven. The model below shows it consists of $I_1$'s under the splitting test. This case would be lost by applying the $m=4$ upper bound to $O.[4]Q=O^2=-4$.

## 4. Normal forms and actual elliptic surfaces

On the minimal Weierstrass model move $Q$ to $(0,0)$ and its tangent to $y=0$. These changes are global with the usual weights: $Q$ avoids $O$, and the tangent slope is regular because $x(2Q)$ is regular and the slope satisfies a monic quadratic by the addition formula. Thus $a_4=a_6=0$, put $b=-a_2$, $f=a_3/a_2$, $c=f-a_1$. The slope from $Q$ to $2Q$ is $c$, regular by the same argument for $3Q$. This gives
\[
 y^2+(f-c)xy-bf y=x^3-bx^2,\qquad Q=(0,0). \tag{6}
\]
Here $b$ is a binary octic, $f,c$ quartics. In the non-torsion case $d_*=b/c$ is also a quartic: the slope for $Q,3Q$ is $d_*-f$, regular by $4Q$. In this section write $d=d_*$ only, not a component label. The coordinates are
\[
 2Q=(b,bc),\quad 3Q=(fc,fc(d-f)),\quad 4Q=(d(d-f),d^2(c+f-d)).
\]
The discriminant, with $b=cd$, is
\[
 \Delta=c^4d^3f^2J,\qquad J=-(f-c)^3+d(f^2-20cf-8c^2)+16cd^2. \tag{7}
\]

Here is the support calculation. At a nodal Weierstrass point write the local equation $uv=s^n$ over a base parameter $s$. A section at component $j$ has orders $j,n-j$ up to orientation. The smaller order for $Q$ equals $\operatorname{ord}(bf)$, since the relative gradient ideal evaluated along $Q$ is $(bf)$ and in node coordinates it is $(u,v)$. For sections through this node of different smaller orders, the order of their $x$-difference is the smaller of those orders: both tangent lines have finite slope, so both linear coefficients of $x$ in the two node coordinates are units, and the smaller depth is strictly below $n/2$. Apply this to $Q,2Q$ and $Q,3Q$, using $x(2Q)=b,x(3Q)=fc$. The orders $(v(c),v(d),v(f))$ are
\[
 (1,0,0)\text{ at colour 1},\quad(k,k,0)\text{ at colour 2},\quad
 (0,1,2)\text{ at separate colour 3},\quad(0,1,3)\text{ at merged colour 3}.
\]
At any remaining special $Q$ goes through the singular Weierstrass point and $2Q$ is smooth and avoids $O$, so $b$ is a unit, $f$ vanishes. The degrees now force simple zeros there and exhaust all supports, including the possibility III.

Consequently with independent linear forms $L,M$, a cubic $C$ and a quadratic $N$ we have
\[
 c=LC,\quad d=MC,\quad f=M^2N,\qquad C=(L+M)N+aL^3,\quad a\ne0. \tag{8}
\]
Indeed the first three factorizations follow from the supports ($N$ has the two distinct special roots). At $L=0$, $J$ vanishes to order at least three by (7). Expanding in $c$ there with $f$ a unit gives $d=f+c-c^2/f\bmod c^3$, so $d^2-df-fc=M^2C(C-(L+M)N)$ vanishes to order at least three. This gives (8); $a=0$ would force a common root of $C,N$. Set $t=L/M$ and rescale the Weierstrass coordinates to take $a=1$. There are three coefficient parameters in $N$; the marked ratio $c/d=t$ is intrinsic. In homogeneous notation
\[
 \Delta=L^7M^7 C^7 N^2 R_9,\qquad R_9=J/L^3. \tag{9}
\]
Thus the open set with the five factors reduced and pairwise coprime (meaning $L,M,C,N,R_9$ before powers) gives exactly $5I_7+2I_2+9I_1$: $b_2=(f-c)^2-4b$ is a unit at the nodes through $Q$, and simple discriminant roots give $I_1$. At $N=0$ the unit condition fails only at $t=4$, already excluded by coprimality. The model is minimal with fundamental bundle $\mathcal O(4)$, $\chi=4$, $q=0$. For example take $a=1$, $N=t^2-1$. Then $C=2t^3+t^2-t-1$, and $R_9$ has coefficients in ascending order
\[
 (2,19,26,-50,-109,26,125,14,-52,8).
\]
The product $t C N R_9$ has degree 15 and gcd one with its derivative modulo 7; none of the last three factors vanishes at infinity. The gradient test gives $Q$ the indicated component distances $1,2,2,2,3;1,1$. Since $Q$ avoids $O$, its height is $8-48/7-1=1/7$, and $P=7Q$ has height 7 and meets the nonidentity components of the two $I_2$'s only. Thus $O.P=0$. This verifies the section conditions without assuming them in the construction.

**Four-torsion normal form.** Here $c=0$ since $2Q=(b,bc)$ is self-inverse, and
\[
 \Delta=b^4 f^2(f^2+16b),\qquad b=L^7 M,\qquad f=M^2 N. \tag{10}
\]
Indeed $b$ has order seven at $I_{28}$ by the $x$-difference rule and vanishes at $I_3^*$ since $2Q$ specializes to a nonzero component there. This exhausts degree eight; the formula for $\Delta$ forces order two of $f$ at $I_3^*$, and $f$ vanishes at the two $I_2$'s. A residual zero of $f^2+16b$ off $bf=0$ is nodal ($c_4\ne0$), hence simple by the splitting test. For an actual example take $L=t,M=1,N=t^2-1$ in affine notation. The residual $(t^2-1)^2+16t^7$ is squarefree: a common root with its derivative would have $t^2=7/3$ and $t^7=-1/9$, incompatible. At infinity $v(\Delta)=9$, $v(c_4)=2$, $v(c_6)=3$, giving $I_3^*$. At zero one gets $I_{28}$ and at $\pm1$ two $I_2$'s. The cubic addition formulas give exact order four for $Q$, $P=-Q$; the gradient test and additive specialization give exactly the indicated components. In particular $O.P=0$.

**No hidden base reflection in these lists.** There is no rational seven-torsion section $R$: summing the height formula for $R,2R,3R$ would require local contributions totalling at least 24, whereas an $I_{7k}$ can supply at most $k(6+10+12)/7=4k$, and $\sum k\le5$. Other listed fibres contribute zero for seven-torsion. Thus $Q$ is unique. An involution of $X$ inverting $\sigma$ would descend to $A$, exchange $O,P$ by their residues, and exchange their two special base points. Compose downstairs with $\iota$ to fix $O,P$, hence $Q$. The normal coordinates in (6) with given origin, point and tangent are unique up to scaling. Thus the base action preserves $c/d=t$ in (8), or in (10) preserves $f^2/b=M^3N^2/L^7$, a map of odd degree seven. Neither admits that involution of the base (in the latter case the degree would be even). This also applies when the ordinary fibres in the lists coalesce as allowed.

## 5. Constructing $X$ and checking the invariants

Take either explicit elliptic configuration just constructed, or a member of their open sets with the same fibre and section data. Start with any function satisfying (1). Its vertical residues up to a fibre constant are given by §2. At ordinary $I_7$ the zero-component-normalized residues are $ij\bmod7$; at $I_{28}$ the arcs have slopes $2,1$; at $I_3^*$ use the path in §2 (uniqueness with the component at $O$ fixed follows from the finite Cartan determinant). The resulting five strings have counts $(1,3,1)$ in both constructions. At an $I_2$ the component coefficients differ by $-3$ relative to the one at $O$, so require $(3,0)$ at $t_O$ and $(0,-3)$ at $t_P$. Choose zero residue through $O$ everywhere else. These shifts by whole fibres are attainable: intersection with $O$ gives total vertical coefficient through $O$ equal to 24 since $O^2=-4$ and $O.P=O.Q=0$, congruent to the desired 3. On $\mathbf P^1$ a prescribed finite set of order changes modulo seven summing to zero comes from a rational function. This produces the actual $f_0$; (2) holds.

Contract just the seven strings. Here are details ensuring projectivity even if additional canonical-null curves are present. Set
\[
 B=\tfrac47(O+P)+\tfrac27(E_O+E_P),\qquad H=K_A+B.
\]
Then $H$ is orthogonal to the strings, nef and big, $H^2=16/7$. For ample $D_0$ add a positive rational combination $W$ of precisely the strings so $D=D_0+W$ is orthogonal to them (invert their negative definite chain matrices). It is big and nef, positive on every other curve. For large $m$, $mD-H$ is nef and big: it vanishes on the strings and is ample plus an effective combination supported there. Apply the [surface base point free theorem, Fujino, Theorem 9.1](https://www.math.kyoto-u.ac.jp/~fujino/logsurface24.pdf#page=30) to a Cartier multiple of $D$ and the klt pair $(A,B)$, and take Stein factorization. The resulting normal $Y$ has exactly the cyclic quotient singularities $5\cdot\tfrac17(1,6)+2\cdot\tfrac17(1,2)$ by Hirzebruch–Jung ($[4,2]=7/2$; for the converse see [Brieskorn's criterion as recalled in §2.12 here](https://arxiv.org/pdf/math/0109221#page=16)). Also $p^*K_Y=H$ by the intersection equations.

Normalize $Y$ in $w^7=f_0$. The cover is étale on $Y_{\rm reg}$ and connected on each punctured singular neighbourhood by the residues. Since that local fundamental group is cyclic of order seven, the cover there is the universal one and its normal filling is smooth $\mathbf C^2$ locally. This gives a smooth projective $X$ with precisely the prescribed action and fixed points. Its canonical class is the pullback of $K_Y$, nef with square 16; $e(X)=7(48-34-7)+7=56$, hence $\chi=6$.

For the irregularity one can avoid a vanishing conjecture. For $1\le a\le6$ use least nonnegative residues $r_D(a)=a\operatorname{ord}_D(f_0)\bmod7$ and
\[
 7L_a=\sum_D r_D(a)D-a\operatorname{div}(f_0).
\]
The nontrivial canonical summands are bounded by $h^0(K_A+L_a)$: on the normalized cover of $A$ the function eigensheaves are $\mathcal O_A(-L_a)$ by divisorial valuations, and duality gives the assertion (equivalently check at the generic point of each divisor and extend reflexively). A smooth-model canonical form is regular in codimension one on the normal cover. The restriction of $L_a$ to the generic elliptic curve has degree one and corresponds to $[a]Q$. For $a=1,2,3$ this point is not $O$, so restriction of canonical sections to $O$ is injective: any effective representative containing $O$ would have horizontal part $O$. The degrees on $O$ are respectively $-1,0,0$ by the residues. For $a=2$, $(K_A+L_2).E_O=-1$, forcing $E_O$ into every representative, impossible with intersection zero on $O$. For $a=6,5,4$ use $P$ in reverse order, with the identical argument and $E_P$; $[a]Q\ne P$ in all three cases, including order four. Thus only the opposite characters $3,4$ can contribute, at most one each. The invariant forms have dimension three; $\chi=6$ now forces $p_g=5$, $q=0$, both eigenlines present. Since $b_2(X)=54$ and $b_2(Y)=46-34=12$, the non-invariant rank is 42.

Finally let $D_X$ be a general pulled-back image of a fibre. The numerical pullback of $p_*F$ to $A$ is $F+\tfrac27(O+P)+\tfrac17(E_O+E_P)$; hence $D_X^2=4$, $K_X\sim2D_X$. The pencil has exactly the two base points under the $[4,2]$ strings. A general member is smooth away from them by Bertini, connected generically by the ramified cyclic cover. Multiplicity at least two at either base point would already use intersection at least four there and at least one at the other, impossible. Transverse intersection of two general members at either point would give scalar tangent action since the pencil is fixed pointwise on its parameter, impossible for type $(1,2)$. Thus the intersection lengths are $2+2$, giving precisely two simple chains of length two and genus seven by adjunction.

## 6. An explicit member with transcendental non-invariant rank 42

This section is a reproducible finite-field certificate, not a generic Picard-rank guess. It applies to the non-torsion family. In (8) use $a=1$, take $\alpha^3+\alpha+1=0$ over $\mathbf Q$ and
\[
 N=(1+\alpha)t^2+t+(1+\alpha^2).
\]
At the prime over two this reduces to $k=\mathbf F_8$, with primitive element $\alpha$ (same notation). In the arithmetic below field elements $0,\ldots,7$ encode bits in the basis $1,\alpha,\alpha^2$. In ascending coefficient order
\[
 N=(5,1,3),\quad C=(5,4,2,2),\quad R_9=(1,0,0,6,1,5,5,2,3,3).
\]
The gcd of $tCNR_9$ with its derivative is 1 in $k[t]$, degree 15, and the two roots of $N$ are $t_O=2,t_P=4$. Choose these lifts after finite extension, and adjoining the seventh roots of unity if needed, with the given residue field (simple roots lift). In particular the characteristic-zero member is in the open set in §4.

### Good reduction of the character calculation

It suffices to use a smooth proper resolution $Z'$ of the cyclic cover of $A$, not a mixed-characteristic contraction of $A$. Here are details on the comparison. The multiplicative nodes in this example are ordinary also in characteristic two: the $xy$ coefficient is nonzero at all the marked nodes; simple discriminant roots give $I_1$. The disjoint labelled $I_7,I_2$ loci lift étale locally over the DVR and retain the same discriminant orders. At such a relative node the completed local equation after splitting is $uv=s^n$ up to a unit, $s$ a base parameter at the discriminant section: the nodal deformation has one smoothing parameter, the discriminant a local parameter for it (equivalently translate the critical point using the invertible Hessian and split the two tangents). Successive blowups of the relative node sections resolve simultaneously; in the middle chart the exponent drops by two. This gives a smooth proper elliptic surface family. The marked sections meet the prescribed components by the gradient computation, valid in this characteristic. Their disjointness from one another where required also follows from the same height calculation; $O,Q$ are already disjoint in the displayed coordinates.

Use the function $g$ with divisor $7Q-P-6O$ on the generic fibre and leading term $\xi^{-6}$ at $O$, $\xi=-x/y$. Set
\[
 f_0=(t-t_O)^3/g. \tag{11}
\]
The finite vertical coefficient of $g$ along the component through $O$ is zero by its leading term and disjointness. At infinity the weight of $g$ is six, giving pole order 24 there, so (11) has vertical coefficient 21 there. This is exactly the choice of residues in §5. The normalized function extends at the generic point in residue characteristic two, with the same divisor prescription: the monic interpolation below works over the DVR wherever the marked points are distinct and smooth and $bf$ is a unit, a dense open on both fibres. Thus there is no extra divisor over characteristic two. Modulo seventh powers the branch is the relative simple normal crossing union of the seven strings. Locally after extracting a unit root étale locally, the cover has equation $z^7=u^i v^j$ at a crossing. Normalization and the regular subdivision of this two-dimensional monomial cone give a simultaneous smooth resolution, with exceptional components invariant under the deck torus. These local resolutions glue: the minimal regular subdivision is intrinsic to the ordered boundary rays and unchanged by unit rescaling (or use the unique minimal toric resolution at each disjoint crossing). Only roots of unity of order seven are involved, invertible here. Labels may be split after unramified extension; the open cover (11) and its Frobenius are over $k$.

All the boundary curves on $Z'$ are invariant rational curves, and their intersection points are fixed. In characteristic zero $Z'\to X$ is a resolution over the fixed points by normalization, adding only invariant classes. In both characteristics the nontrivial character cohomology of $Z'$ equals compactly supported cohomology of the étale cover of the branch complement, by the boundary exact sequence. By smooth proper base change it is concentrated in degree two, dimension seven per character, and identifies with the representation to be studied in characteristic zero. Equivalently one may make the comparison after unramified splitting; then any power-of-Frobenius exclusion below still applies. Here and below take $\ell$-adic coefficients away from 2 and 7 containing $\zeta=\zeta_7$; use [proper](https://stacks.math.columbia.edu/tag/095S) and [smooth base change](https://stacks.math.columbia.edu/tag/0EYU), the [Grothendieck trace formula](https://stacks.math.columbia.edu/tag/03V0) and ordinary Poincaré duality.

### Point-sum specification

For $K=\mathbf F_{8^r}$ let $\chi(x)=\zeta^i$ when $x^{(8^r-1)/7}=\alpha^i$. Count the nonzero Kummer values on the complement, $n_i(r)$ with this exponent. Then $p_r=\sum_i n_i(r)\zeta^i$ is the trace of Frobenius to power $r$ on a fixed nontrivial character (interchanging it with the inverse changes nothing). The following gives the entire finite calculation including singular fibres and removable values, to avoid inferring the trace from only the good elliptic fibres.

Use (6)–(8) in characteristic two, $L=t,M=1$ or $(L,M)=(1,0)$ at infinity. Put $A_1=f+c$, $B_1=bf$, and $Z=(t-t_O)^3$ at finite $t$, $Z=1$ at infinity (the order 21 is removed). The slope of $3Q,4Q$ is
\[
 \mu=d+(N+L^2)^2
\]
in this characteristic, by cancelling $d^2-df-fc=M^2CL^3$ in the slope formula. Write $(x_3,y_3),x_4$ as in §4. Then
\[
 x_P=\mu^2+A_1\mu+b+x_3+x_4,\qquad
 y_P=(\mu+A_1)x_P+B_1+y_3+\mu x_3.
\]

1. **$B_1\ne0$.** This includes the residual $I_1$ fibres, whose node must be counted. With $Y=\sum_{i=2}^8 Y_i x^i$ the expansion of $y$ at $Q$, solve
\[
 B_1Y_i=[i=2]b+[i=3]+[2\mid i]Y_{i/2}^2+A_1Y_{i-1},\quad Y_0=Y_1=0.
\]
Form $H=x^4+u x^3+v x^2+(h x^2+jx+k_0)y$ by making $[x^i]H(x,Y)=0$ for $2\le i\le6$, a five-by-five linear solve. Indeed $H$ has divisor $7Q+(-P)-8O$, so $g=H/(x-x_P)$. Existence and uniqueness of the monic solution follow from the degree-one residual class and $P\ne O$ (on a nodal cubic use its smooth generalized Jacobian; a degree-one line bundle has one section). Count every affine solution of (6) except $P$, using the value $Z/g$. At $Q$ use the leading coefficient of $g$ after removing $x^7$: $[x^7]H(x,Y)/x_P$ if $x_P\ne0$, otherwise $[x^8]H(x,Y)$ when $Q\ne P$. For any other point with $x=x_P$ and $y\ne y_P$ use
\[
 g=u x^2+j y+(h x^2+jx+k_0)(x^2+A_1y)/(A_1x+B_1).
\]
This is differentiation along the curve; the denominator is nonzero because the two $y$'s differ.

2. **$B_1=0$, $N\ne0$ (the five $I_7$'s).** The surviving component is the smooth locus of the nodal cubic minus $O,P$. Write $r_0=y/x$, $x=r_0(r_0+A_1)$, and let $j_0=1,2,3$ according as $L,C,M$ vanishes. For all $r_0\in K$ except $0,A_1,\mu+A_1$ count
\[
 Z\,(r_0+\mu+A_1)/(r_0^{7-j_0}(r_0+A_1)^{j_0}).
\]
In fact $r_P=\mu+A_1$. The divisor of $g$ on the surviving component has node orders $7-j_0,j_0$, by the vertical formula in §2 with sign reversed. For the orientation, in $uv=s^7$ take $Q$ of orders $j_0,7-j_0$. Its leading gradient is proportional to $dv$, and in (6) to $dy$; hence the $v=0$ tangent is $y=0$, the branch adjacent to index 1. Normalization at $O$ fixes the leading coefficient as one.

3. **$N=0$ (the two $I_2$'s).** For every $r_0\in K$ with $x=r_0^2+A_1r_0+b\ne0$ count $Z/x^3$ at $t_P$, and $x^3$ at $t_O$. At $t_P$ the surviving component through $O$ has $g=x^3$ by the two node orders three and the normalized leading coefficient. At $t_O$ identify the other component with this one by $\iota$. To see the constant, write $g(z)g(P-z)=C_0(t) k(z)^7$, with $\operatorname{div}(k)=Q+[6]Q-O-P$ and $k\sim\xi^{-1}$ at $O$. At finite places the component valuations give $C_0=c_* N^3$ modulo seventh powers, $c_*\in k^*$. At $t=1$, $N=7$ in bit notation, $(x_P,y_P)=(4,3)$, and $(u,v,h,j,k_0)=(5,2,3,4,5)$. The leading term of $g(P-z)$ at $z=O$ gives $C_0=h x_P^2+jx_P+k_0=2=N^3$: indeed $H(-P)=0$ and $dx/(A_1x+B_1)$ is the invariant differential. Hence $c_*=1$ modulo seventh powers. Since $N'(t_O)=1$, the unit of $(t-t_O)^3/C_0$ there is a seventh power after removing valuation multiples of seven. This proves the stated $x^3$ rule, including the twist.

For reproducibility, the enumeration loop is:

```
for r = 1,2,3,4:
    K = F2[z]/(m_r), with m_r encoded by bits 11,67,529,4179 respectively
    alpha = z^e, e = 1,54,73,585 respectively
    n[0..6] = 0
    tabulate S[y*y+y] = y, T[y*y] = y for y in K (S missing by default)
    for t in K union {infinity}:
        evaluate the displayed homogeneous forms and constants
        if N=0 or B1=0: loop over r0 by rules 3 or 2
        else:
            solve for H once by rule 1
            for x in K:
                a = A1*x+B1; R = x*x*(x+b)
                if a=0: visit (x,T[R])
                else if S[R/(a*a)] exists:
                    y = a*S[R/(a*a)]; visit (x,y), (x,y+a)
            visit skips P and otherwise uses rule 1
        each count(V) increments n[i] for V^((|K|-1)/7) = alpha^i
```

Here $z$ is primitive for the four indicated binary polynomials and $\alpha^3+\alpha+1=0$ in each. The counts (columns $i=0,\ldots,6$) are

```
       7        7       11        7       15        7       11
     611      579      611      611      627      563      611
   37609    37801    37801    37225    37481    37545    37865
 2395523  2391683  2399107  2391683  2395523  2396547  2396547
```

### Polynomial and consequences

Newton's identities for $p_1,\ldots,p_4$ give elementary symmetric functions, written in the ascending basis $1,\zeta,\ldots,\zeta^5$:
\[
 e_1=4(-1,-1,0,-1,1,-1),\quad e_2=32(-1,1,-1,0,-1,0),
\]
\[
 e_3=256(1,0,1,0,0,1),\qquad e_4=-8e_3.
\]
Duality with the inverse character gives $e_{7-i}=e_7\overline e_i/8^{2i}$. Since $e_3=\overline e_3\ne0$, $e_7=-8^7$. Thus the entire characteristic polynomial is specified. Modulo $(29,\zeta-7)$ it is, in ascending order,
\[
 (17,17,16,1,11,5,13,1).
\]
Successive 29th powers of $X$ modulo this polynomial give first $(20,25,28,1,7,4,27)$ and seventh $X$. Hence it is irreducible (degree seven is prime), so the Frobenius polynomial is irreducible over $\mathbf Q(\zeta)$. The normalized trace $e_1/8$ is not an algebraic integer since $\mathbf Z[\zeta]$ has the displayed integral basis. By transitivity **no** eigenvalue divided by 8 is a root of unity. All six character polynomials are conjugate by the point-sum description. Divisor classes over the algebraic closure of a finite field are defined over finite extensions. Consequently there is no non-invariant algebraic class after reduction, and by comparison none on the indicated complex member.

There is more. On the seven roots $\lambda_i$ the relation $\lambda_i/\lambda_j\in\mu_\infty$ is Galois invariant. Its classes have equal size and there are seven roots, so it is either equality or universal. Universal would force every $\lambda_i/8$ torsion by the determinant, already excluded. If $\lambda_i\lambda_j/8^2$ were torsion for any pair, transitivity and uniqueness would pair every index with exactly one other by an involution; odd cardinality gives a fixed point, again impossible. Hence the Frobenius spectra on a character and its inverse are disjoint **after every positive power**, by duality.

An algebraic correspondence on the complex surface giving a nonzero map between these two character spaces is therefore impossible. Indeed transport it to $Z'$ by the birational graph and apply the character projectors. A cycle on this number-field model after extension to $\mathbf C$ has the same cohomology action as one over $\overline{\mathbf Q}$ by spreading in a connected Hilbert-scheme family. Its action commutes with a finite-index Galois subgroup, hence with some power of the good-reduction Frobenius under smooth proper base change. This contradicts disjointness. This argument needs no Tate conjecture or absolute-Hodge conjecture.

For a return, there really is such an **algebraic** map, not merely an abstract Hodge-theoretic requirement. In $G=\mathrm{SL}_2(8)$ let $w$ be the Weyl matrix interchanging the two coordinate lines, $U$ upper unipotent, $T_7$ diagonal. On $U$-invariants use $J=\sum_{u\in U}u w$. It intertwines $T_7$ with inversion and is realized by graph correspondences and the quotient transfer on $W/U$. It is invertible on every nontrivial $T_7$ character: expanding $J^2$, the identity middle unipotent contributes 8, and for each nonzero $b$ the lower unipotent factors as
\[
 \begin{pmatrix}1&0\\ b&1\end{pmatrix}
 =u(1/b)\operatorname{diag}(1/b,b)w u(1/b).
\]
After summation over the left unipotent the remaining terms on a $U$-fixed vector sum to the torus sum times $J$, zero on nontrivial characters. Thus $J^2=8$ there. Quotient transfer is valid on transcendental cohomology; boundary correspondences with a nondominant projection act trivially. This contradicts the arithmetic certificate for the explicit member.

Both conclusions hold very generally on the open non-torsion family. One may order the two roots of $N$ to mark $t_O,t_P$ (this cover is irreducible, parametrized by two distinct ordered roots and a leading coefficient). Use the smooth proper simultaneous resolution above in characteristic zero, étale locally labelling other roots if necessary. Relative Hilbert schemes and their finite products parameterize divisors and rational linear combinations of correspondences in countably many projective families. Their actions on the character local systems are locally constant under parallel transport. Any component dominating the base would give the same nonvanishing at the certified member by properness; hence the offending loci are contained in countably many proper closed subsets. Finite étale labellings do not affect this conclusion.

**Scope.** The cyclic row is geometrically populated, including the full rank-42 transcendental condition. The explicit full-rank example is not a return, and neither is a very general member of its marked family. Remaining return candidates lie in exceptional loci of the non-torsion normal form (including allowed fibre collisions) or in the order-four case. No conclusion here supplies $T(S)^{\oplus2}$ or an algebraic nonscalar on a Picard-one K3.

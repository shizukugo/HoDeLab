# IX.112 · Arbitrary divisor-product quotients within a fixed general-type birational class

## 1. A local modification

Use integral coefficients. For a smooth connected complex projective fourfold $X$ let $D^j$ be the subgroup spanned by products of $j$ divisor classes. Use either Chow groups or integral Hodge classes, and write $Q^j$ for the corresponding quotient by $D^j$. Let
\[
              G=\mathbf Z^b\oplus\bigoplus_{i=1}^a\mathbf Z/d_i,
              \qquad d_i>1,\qquad e=b+\#\{i:2\mid d_i\}.
\]
There is a smooth projective birational morphism $Y\to X$ which is an isomorphism off a single point of $X$, for which **simultaneously** in Chow and integral Hodge classes
\[
      Q^2(Y)=Q^2(X)\oplus G,\qquad
      Q^3(Y)=Q^3(X)\oplus (\mathbf Z/2)^e.                           \tag{1}
\]
The inclusions are pullback and the cycle map on the added summands is the identity. The fundamental group and every plurigenus are unchanged. The additive integral Chow motive differs only by Tate summands. This extends the rational example of [IX.100b §6](../reviews/ix-flag-groups-ref.md). In particular the construction does not create a defect of the integral Hodge conjecture on $Y$.

Blow up a point, then make $a+b$ further point blowups at distinct points of its exceptional three-space. In each of the $a+b$ disjoint new exceptional three-spaces $P$ put just one centre: a smooth rational space curve of degree $d_i$, or a smooth quadric surface for each free generator. Rational curves exist by projecting the rational normal curve from a general centre disjoint from the secant variety including tangent lines, or by linear inclusion in the low degrees. Blow up these disjoint centres. Every operation after the first lies over the first point; it is not necessary that the centres avoid the strict transform of the first exceptional divisor.

The point blowups add only pure exceptional powers in codimensions one through three, so do not affect either quotient. Use total pullbacks when computing. On any last $P$ the old divisors restrict to exactly the multiples of the hyperplane class $H$, since $P|_P=-H$ and all classes pulled back from before that point blowup restrict trivially. The old pushforwards of $1,H,H^2$ from $P$ are signed powers of $P$. All statements hold in Chow, hence also on cohomology with the integral Hodge decomposition of a blowup.

For a last blowup along $i:Z\hookrightarrow W$ write $j:E\hookrightarrow Y$ for the exceptional divisor, $p:E\to Z$ the projection, $\xi=c_1(\mathcal O_E(1))$ for lines in the normal bundle $N$, and omit pullbacks. Thus $E^k=(-1)^{k-1}j_*\xi^{k-1}$, and the relation from excess intersection is
\[
           [Z]=j_*\sum_{l=0}^{r-1}\xi^{r-1-l}p^*c_l(N),\qquad r=\operatorname{codim}Z.
\]
For a curve of degree $d$, the two new codimension-two directions are $E^2$ and $j_*p^*[\mathrm{pt}]$. Mixed products give exactly $d$ times the second. In codimension three the single new direction is $j_*(\xi p^*[\mathrm{pt}])$. Products with $E^2$ give $d$ times it, and $E^3$ gives $-\deg c_1(N)$ times it modulo the old $[Z]$, itself a divisor product sum. Adjunction gives $\deg c_1(N)=3d-2$ since $c_1(T_W)|_P=3H$. Products with one $E$ and two old divisors vanish. Thus the indices are $d$ and $\gcd(d,2)$.

For the quadric put $h=(1,1)$. The two normal factors are $2h,-h$, hence $c_1(N)=h$ and $c_2(N)=-2h^2$. The new degree-four cohomology directions correspond to $\operatorname{Pic}(Z)$; products give precisely $\mathbf Zh$, since $E^2=-[Z]+j_*p^*h$ and $[Z]=-2P^2$. The new codimension-three direction is $j_*p^*[\mathrm{pt}]$. Products with one $E$ give exactly twice this class, products with two give only even coefficients by the square relation, and
\[
          E^3=-i_*c_1(N)+j_*p^*(c_1(N)^2-c_2(N))
\]
with the first term pulled back. Its old part is a product sum and the new coefficient is six. Thus this centre adds a free summand and a two-torsion summand respectively. There are no cross terms between distinct last exceptional divisors, proving (1). The fundamental group statement follows from the blowup in smooth centres of codimension at least two, the plurigenus assertion from birational invariance, and the motive statement from the integral blowup formula since all centres have integral Tate decompositions.

## 2. General type, every power, and simultaneous control

Take $X=B\times B$ for a generic determinantal Barlow surface $B$. We use [Sosna, Corollary 4.12](https://arxiv.org/pdf/1511.07711) for the **integral** Lefschetz motive, not merely a rational Bloch conjecture; see also [Voisin](https://arxiv.org/abs/1210.3935) for the surfaces. Such $B$ is simply connected of general type. Integral cycle class on every power is an isomorphism onto even cohomology, with odd cohomology zero, by taking tensor powers of the integral Tate decomposition. On $B$ the point class is a sum of intersections of divisors by unimodularity and $H^2=\operatorname{Pic}$, and $B$ has positive second Betti number. Thus the full integral Chow ring of $X$ is generated by divisors by Künneth. Both old quotients vanish. Apply §1.

The resulting **simply connected fourfolds of general type**, all birational to this same $X$, realize (1) with old terms zero and satisfy integral HC with injective cycle class on *all powers*. They need not have nef canonical class. At fixed $a,b$ they even have the same additive integral motives independently of all the $d_i$. The power calculation is explicit. If $r=\rho(Y)$ and $s=\operatorname{rank} H^4(Y,\mathbf Z)$, the ranks in codimensions zero through four are $1,r,s,r,1$. Here $r=2\rho(B)+1+2(a+b)$ and $s=2+\rho(B)^2+1+3(a+b)$. The Smith lists for the inclusions of product groups are all ones except:

* in codimension two, pad the invariant factors of the finite part of $G$ by leading ones and append $b$ zeros to length $s$;
* in codimension three, take $r-e$ ones and $e$ twos.

The top degree has index one already by pullback. In particular on $Y^m$ the codimension-two quotient is $G^m$ and the codimension-three quotient is
\[
             (\mathbf Z/2)^{me}\oplus G^{m(m-1)r}.
\]
For arbitrary codimension $j$ take all ordered $m$-tuples of codimensions adding to $j$, choose one entry from each corresponding list with multiplicity and take a cyclic summand of order the product of entries ($0$ means free). Indeed all divisors come from the factors, and the integral Künneth decompositions are also Chow decompositions. Tensoring diagonal inclusions gives that presentation; the resulting list need not itself be in Smith order.

More generally for any initial $X$ the integral Hodge defect in each degree on any power of $Y$ is the direct sum of the corresponding shifted defects of powers of $X$, with shifts and multiplicities read from the Tate summands. The assertion follows by expanding the integral motive decomposition and using the same projectors on Betti cohomology. Thus the family of all-powers integral HC statements is equivalent before and after the modification. The arbitrary divisor-product quotient, even with unbounded exponent at fixed additive motive, supplies no counterexample to HC.

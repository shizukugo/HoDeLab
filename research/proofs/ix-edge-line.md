# IX.119 · The rational complementary edge line: exclusions and a finite test

Assume the five-slope setup of [IX.118](ix-five-slopes.md). Number the five edges. Write $r=(r_i)$ for a rational nonzero generator of the complementary period line, with $\sum r_i=0$. Write $a_i=1/b'(u_i)$ for a monic quintic with the five normalized distinct real roots. Then
\[
     \sum a_i u_i^j=0\quad(0\le j\le3),\qquad
     r_i=\lambda(u_i-c)a_i,\qquad \sum r_i a_i=0,\qquad \lambda\ne0.     \tag{1}
\]
The first identities are Vandermonde interpolation. The other two are the log-period and orthogonal graph conclusions of IX.118. The tuple $u$ can be taken in a real cubic field $E$; the three projective conjugates of $a$ are mutually orthogonal, since they are distinct eigenlines of a self-adjoint operator on the sum-zero space. In particular they are distinct and no two affine classes of conjugate ordered tuples $u$ agree.

**Result.** Every weight is nonzero. At most one pair of weights is equal. For a prescribed rational line that remains, there are at most twelve normalized ordered slope tuples, at most ten if a pair is equal. There is an explicit conic and determinant test over $\mathbf Q$ for the candidate tuples. With [IX.118 §§3–5](ix-five-slopes.md) this gives at most 240 normalized candidate extensions per numbered rational line, before further tests. A bound for the height of the line is not obtained.

## 1. No zero

At most one weight is zero by (1). If $r_5=0$, then $c=u_5$. The other four slopes satisfy $\sum r_i u_i=\sum r_i u_i^2=0$. On the four coordinates the diagonal bilinear form of the four nonzero weights is nondegenerate, and after taking the perpendicular of the isotropic all-ones vector and quotienting by it the form is binary nondegenerate. The affine shape of these four slopes is thus defined over an extension of degree at most two. Since it is also defined over $E$, after normalizing two of them to zero and one they are all rational. Now $c$ cannot be rational, as otherwise the whole tuple would be rational. Rescale the vector of residues so $a_i=r_i/(u_i-c)$ for $i\le4$. For any other conjugate $c'$ we have
\[
         \sum_{i=1}^4\frac{r_i^2}{u_i-c}=\sum_{i=1}^4\frac{r_i^2}{u_i-c'}=0
\]
by orthogonality to $r$. Subtract and divide by $c-c'$. The first four coordinates of the conjugate residue vectors already pair to zero. Their fifth entries are nonzero, contradicting full orthogonality.

## 2. No three equal weights

Scale and permute to $r=(1,1,1,p,q)$ with $p+q=-3$ and $pq\ne0$. Normalize $u_4=0,u_5=1$. The first three slopes have monic polynomial
\[
          P(X)=X^3+qX^2+\tfrac12 q(q+1)X-e,
\]
since $\sum r_i u_i=\sum r_i u_i^2=0$. Put $K=(q+1)(q+2)/2$. The two last barycentric coordinates are $1/e,1/(K-e)$, so orthogonality to $r$ requires
\[
                   (p-1)K=(p-q)e.
\]
If $p=q=-3/2$ the left side is nonzero. If $p=1$ or $q=1$ the original equation $(p-1)a_4+(q-1)a_5=0$ is impossible. Thus $e$ is rational, and the first three slopes are the three roots of a rational cubic. They cannot all be rational. Since all belong to $E$ they form a cyclic cubic orbit; if $E$ is nonnormal this alone is a contradiction.

Now rescale $a$ to $a_i=r_i/(u_i-c)$. Put $X=p(p-1)$, $Y=q(q-1)$, $S=X+Y>0$. Then $c=X/S$ by the same last-two-entry relation. Pair $a$ with a cyclic conjugate. The first three coordinates contribute the sum of pair products; writing them over their common denominator gives
\[
               \frac{q+3c}{P(c)}+\frac{p^2}{c^2}+\frac{q^2}{(1-c)^2}=0.
\]
All denominators are nonzero. An explicit cleared identity, putting $m=p(p+3)$, is
\[
\begin{split}
 &2(p-q) S^5\big[(q+3c)c^2(1-c)^2+P(c)(p^2(1-c)^2+q^2c^2)\big]\\
 &\qquad=4p^2q^2(p-1)(q-1)S (m^3+25m^2+187m+288).
\end{split}
\]
Here substitute $q=-3-p$ and $e=(p-1)K/(p-q)$ before expanding. The monic cubic in $m$ has no root modulo 13, hence no rational root. This eliminates the triple equality.

## 3. The conic and the degree bound

On $r^\perp/\mathbf Q\mathbf 1$ (perpendicular for the ordinary dot product) take the conic
\[
                    \sum_i r_i u_i^2=0.                              \tag{2}
\]
The form is nondegenerate by the isotropic reduction argument in §1, this time on five coordinates. This projective conic parametrizes affine shapes satisfying the first two weighted moments. On it impose the homogeneous sextic
\[
                    D(u)=\det[\mathbf1,u,u^2,u^3,r]=0,                 \tag{3}
\]
with entrywise powers. Translation does not change it. For distinct slopes it is exactly $a\perp r$, since $a$ spans the orthogonal complement of the first four columns. Conversely the first three weighted moments (including $\sum r_i=0$) imply $r$ is in the span of $a,ua$. The $ua$ coefficient cannot vanish by (3) and positive definiteness for real roots. Thus (2)–(3) recover the real conditions of (1), apart from the field and conjugate tests.

We show $D$ is not identically zero. Find two unequal weights of nonzero sum such that among the other three no two are opposite. If there is no opposite pair choose any unequal pair. Otherwise no two disjoint opposite pairs can occur by the zero exclusion and the sum. All opposite pairs therefore share one index (a triangle would require zero). Choose that index and an index of a value different from it and its negative. Such an index exists since a sum of five equal absolute values cannot be zero. Now set these two slopes equal, merging the weights. The four new weights are nonzero and sum to zero; among them no two are opposite since the complementary pair would be opposite too. Over the algebraic closure their binary isotropic reduction has a nonzero null direction. Its four values are distinct: a further equality would give at most three distinct values whose grouped weights all vanish by the three Vandermonde moment equations, impossible without an opposite pair or a zero. At this point $D$ is nonzero by subtracting the two merged rows and expanding on the nonzero weight difference. Thus Bézout gives at most twelve projective points. Each equality $r_i=r_j$ supplies the factor $u_i-u_j$ of $D$, lowering the bound by two on distinct configurations.

## 4. Two pairs cannot occur

Suppose there are two pairs. Their swaps generate a group of order four acting freely on the real distinct solutions of (1). A single swap cannot be realized by an affine transformation fixing the three remaining distinct values. For the double swap, a nontrivial real affine involution would be reflection about the remaining value. It must fix $c$ as well: the representation $r_i=\lambda(u_i-c)a_i$ determines $c$ uniquely and is equivariant for affine coordinate changes with rescaling. This would give a zero weight. Thus the orbit is free. The three Galois conjugate affine shapes must have disjoint swap orbits. Indeed Galois commutes with the swap group, so coincidence defines a Galois-invariant equivalence relation on a transitive three-set. If all coincide, the stabilizer of the orbit acts by permutations commuting with the regular group of order four, hence by a group of order dividing four, impossible for a transitive triple. This yields at least twelve shapes whereas two factors in (3) leave at most eight. The contradiction proves the result.

One can discard a rational line also if its conic has no rational point: the odd-degree point over $E$ would imply a rational point (intersect the conic with a rational line to get a degree-two divisor, subtract this from the degree-three divisor and use genus-zero Riemann–Roch). Given a rational point, ordinary line parametrization gives a binary form of degree at most twelve to factor. Retain only the cubic orbits with real distinct slopes and mutually orthogonal residue vectors. This does not enumerate all rational lines.

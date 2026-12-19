# IX.44b · Five orthogonally rigid shapes: classification over a real cubic and integral models

Equivalence is for SO-normalized systems up to the stated permutations, field labeling and orthogonal similarity. The uncancelled residue argument is incorporated from the [independent review](../reviews/ix-orth-other-ref.md).
## Result

Use the SO-normalization and shape notation of [IX.26a](ix-hyper-params.md). Assume a triple of finite-order matrices of product one in an orthogonal seven-space over a totally real cubic field, absolutely irreducible, with one signature $(2,5)$ and two definite signatures (choice of overall field scalar allowed). No VHS or integral hypothesis is needed for the exclusion.

Up to permutation of punctures and labeling the active embedding, among

```
I     01   021  021
II    02   011  03
III   02   03   021
IV    02   03   12
V     03   021  21
```

there are **exactly two** examples up to equivalence. Both are I, with the following positive-side exponents at the active embedding (repeat as printed):

| |A|B|C|
|---|---|---|---|
|I.3|$1/3,0,0$|$1/14,1/14,1/7$|$1/3,1/3,2/7$|
|I.4|$1/7,0,0$|$1/14,1/14,1/7$|$1/3,1/3,2/7$|

The full spectrum adjoins the negatives and a zero. Both are defined over $E=\mathbf Q(\zeta_7)^+$ and preserve full $\mathcal O_E$-lattices, explicitly constructed below. **Neither even has the rational degree-two primitive K3 form under any scaled trace:** the seven-space is nonsplit at the inert prime 3. Thus none of these five shapes solves the degree-two problem, even allowing finite cover. The existence assertion concerns the representations, not the K3 Hodge numbers. In particular, signature alone is not a Hodge calculation.

Two exclusions of special interest are very short once the coordinates are established: I with $1/3\mid(1/4,1/4,2/7)\mid(1/14,1/14,3/7)$ fails a simultaneous sign test in §5; III with $1/3,1/3\mid1/3,1/3,1/3\mid1/7,1/7,2/7$ would require a square of norm square class $21$ in §2.

## 1. Cayley compression

Write the **trace of a pair** of angle $x$ as $2\cos(2\pi x)$. The letters $a,b,c,d,e$ used for these traces below are not angles. We may permute the conjugacy classes by the braid action; inversion of an orthogonal semisimple spectrum does not change it. We work with $A,B$ prescribing the spectrum of $AB=C^{-1}$. For V cyclically reorder and negate two matrices as specified below.

Let $W=\mathrm{im}(A-1)$, $P:W\hookrightarrow V$, $P^*$ orthogonal projection, $R=A|_W$, $J=(R+1)(R-1)^{-1}$. Here $W$ is nondegenerate, and $J$ is skew-adjoint. Put
\[
 s=X+X^{-1},\quad y=X-X^{-1},\qquad M=P^*(X+B)(X-B)^{-1}P.
\]
Then
\[
 \frac{\det(X-AB)}{\det(X-B)}=\frac{\det(M-J)}{\det(I-J)}.\tag{1}
\]
Indeed $A-I=P(R-I)P^*$ and $P^*B(X-B)^{-1}P=(M-I)/2$. The matrix determinant lemma gives (1), and off the spectrum of $B$ the kernel dimension for $X-AB$ equals that of $M-J$ by the same rectangular factorization. The symmetric part of $M$ is the sum of $y/(s-b)$ times the compressed spectral projections for the various pair traces $b$, including $b=2$ for the fixed part. The skew term for each pair is the compression of $B-B^{-1}$ on that block divided by $s-b$.

All coordinate arguments needing positivity are made at **one definite embedding**, with the sign chosen positive. Algebraic trace and determinant identities obtained there hold in the field. When the $B$-fixed space is a line, write $P^*\Pi_{B=1}P=l vv^t$ in a Euclidean basis, with $v$ a unit vector and $l>0$. Indeed vanishing would give a common fixed vector. Here $l\in E$ by trace. In every shape below the $B$-fixed space is a line after the specified reordering.

For II–IV use $A$ of shape 02, $B$ of shape 03 (so interchange the last two in II). Write $a,b$ for their repeated traces. Then $\dim W=4$, $J^2=-k I$ with $k=(2+a)/(2-a)$, and
\[
 (s-b)(M-J)=yD_s+L_s,\qquad D_s=I+\frac{h}{s-2}vv^t,\quad h=(2-b)l,\quad L_s=K-(s-b)J,\quad K=P^*(B-B^{-1})P.\tag{2}
\]
A useful first square test at $X=-1$ is valid for all II–IV. The ratio (1) is a square in $E$, possibly zero. Indeed $M-J$ there is skew-adjoint, so its determinant divided by $\det J=k^2$ is a square (quotient of Pfaffians squared after lowering an index in an $E$-basis); $\det(I-J)=(1+k)^2$. Thus in II, writing $c,e$ for the two simple traces of 011, we require $(2+b)(2+c)(2+e)$ square. In III–IV, writing $c$ for the double trace of the last matrix and $e$ for the remaining simple trace ($e=-2$ in IV), we require $(2+b)(2+e)$ square.

## 2. The second square test for III–IV

The compact sieve of §4 has $b\ne c$ throughout these rows. Take $v$ as the first basis vector, and orient the remaining three-space so that the skew $4\times4$ matrix $J$ has the form
\[
 [j,j],\qquad [p,r]:=\begin{pmatrix}0&-p^t\\p&[r]_\times\end{pmatrix},\qquad [r]_\times z=r\times z,\qquad j^2=k.
\]
This follows directly from $J^2=-kI$. The square of a vector denotes its dot product with itself. Write $L_c=[p,r]$. At $s=c$, $y^2=c^2-4=-G$, the matrix $yD_c+L_c$ has rank two. Its bottom three-square block must be singular, forcing $r^2=G$; it then has rank two. The first column and row must be dependent on that block, giving $p=\rho r$: equivalently put $r$ along one axis and annihilate both circular eigenlines transversely, using the left and right kernels. The remaining two-square determinant gives
\[
 \rho^2=1+\frac h{c-2},\qquad h=(2-c)(1-\rho^2).
\]
This argument includes $\rho=0$. Importantly, $\rho\in E$: $\rho G/k$ is the Pfaffian ratio of the skew forms for $L_c,J$ (both lowered with the same metric). The choice of orthonormal basis in this calculation is immaterial.

Set $q=j\cdot r$. At $s$ we have $p_s=\rho r+(c-s)j$, $r_s=r+(c-s)j$. For $D_s=\operatorname{diag}(d_s,1,1,1)$ the determinant is
\[
 (y^2d_s+p_s^2)(y^2+r_s^2)-|p_s\times r_s|^2.
\]
Cancel $(s-c)^2$ in (1)–(2). The identity becomes
\[
 (F+h-2\rho q)(F-2q)-(\rho-1)^2(kG-q^2)=(1+k)^2(s-b)(s-e),\qquad F=(1+k)s+(1-k)c.
\]
The coefficient of $s$ gives $2(1-k)c+h-2(1+\rho)q=-(1+k)(b+e)$. Evaluation at $s=-2$ before cancellation squares the Pfaffian $p_{-2}\cdot r_{-2}$, giving
\[
 \rho(2-c)+(1+\rho)q+(2+c)k=(1+k)\zeta,\qquad \zeta^2=(2+b)(2+e).
\]
Here $\zeta\in E$ by the first square test, or by the Pfaffian ratio. Elimination gives the additional condition
\[
 (2-c)(\rho-1)^2=(1+k)(4+b+e-2\zeta).\tag{3}
\]
Since $h>0$, the left hand side is nonzero. The last factor on the right equals $(2+b)(1-\zeta/(2+b))^2$. Consequently **$(2-a)(2-c)(2+b)$ must be a square in $E$**, also when $e=-2$.

In particular for $a=b=-1$, $c=t=2\cos(2\pi/7)$ and $e=t^2-2$, this product is $3(2-t)$ of norm $27\cdot7$, impossible. Equivalently (3) asks for $3(2-t)(\rho-1)^2=4(1\mp t)^2$.

## 3. Rank three for V

Take $A$ to be the negative of 21 and $B$ to be 03, so $C$ is the negative of 021. Let $a$ denote the trace of the rotated pair in $A$ (after negation), $b$ the triple trace of $B$, $c,e$ the double and simple traces of $C$ (after negation). The other eigenvalue of $A$ on $W$ is $-1$, so $\dim W=3$, $J=[j]_\times$ with $j^2=k=(2+a)/(2-a)$. Formula (2) still holds. The compact sieve gives $c\ne b$.

At $s=c$ the rank of $yD_c+L_c$ is one. Its symmetric part therefore has rank at most two, forcing $h=2-c$. In coordinates starting with $v$, the bottom two-square block must have rank one, and the top diagonal entry is zero. A rank-one matrix with zero first diagonal has first column or first row zero, and here both vanish by skewness off the diagonal. Hence $L_c=[r]_\times$ with $r$ along $v$, $r^2=4-c^2$. Set $p=r\cdot j=-\operatorname{tr}(L_cJ)/2\in E$. Now $L_s=[r+(c-s)j]_\times$, $d_s=(s-c)/(s-2)$. Expanding the determinant of $yD_s+L_s$ gives
\[
 \frac{y(s-c)^2}{s-2}\left[(1+k)s+c-2p-2k+\frac{p^2}{2+c}\right].
\]
In (1) use $(X-1)y/(s-2)=X+1$, $\det(I-J)=1+k$. The bracket must equal $(1+k)(s-e)$, whence
\[
 (p-(2+c))^2=(2+c)(2-e)(1+k).\tag{4}
\]
In particular $(2+c)(2-e)(2-a)$ must be square. In addition at any definite embedding $p^2\le k(4-c^2)$; if $a<c$ then necessarily $p-(2+c)<0$.

## 4. Compact sieve and exact arithmetic count

Use the cyclotomic enumeration and the seven degree-zero strict inequalities with all central translates in IX.26a, **without rejecting all-rational spectra**. For clarity, the underlying necessary inequality is [Agnihotri–Woodward, Theorems 3.1 and 5.3](https://arxiv.org/pdf/alg-geom/9712013#page=5) for a unitary product one, with the exponents sorted decreasing, sum zero and spread at most one. At a definite place absolute irreducibility gives strictness: the derivative of multiplication restricted to the conjugacy classes surjects onto $\mathfrak{su}_7$ (orthogonal annihilator the joint centralizer, by successive prefixes). Thus all nearby alcove triples are feasible by the implicit function theorem. Each degree-zero sum has a strictly positive value somewhere on the product of the three alcoves: put the last two factors at zero and take the first alcove vertex with a jump at $j=1$ or 2. Its selected-index sum for the first index set $I$ is $|I\cap[1,j]|-j|I|/7$, positive for one of these cuts for each of $1,27,17,17,27,267,167$. Interpolating therefore contradicts equality. Central multiplication with product one preserves irreducibility; permuting the factors uses the braid action.

For each shape there are at most two distinct pair traces at a point. The orbit list of IX.26a for conductors $7,9,13,19$ covers all possibilities: if a local characteristic polynomial is nonrational the cubic is a subfield of a real cyclotomic field, and the orbit-size bounds there apply. If the field is not such a subfield, all local characteristic polynomials are rational and are included by the unsplit enumeration (the $19$ column suffices here). Equal spectra of Galois conjugates are not assumed to imply conjugate-isomorphic triples.

Use the square tests of §§1–3, and in I the necessary test $(2+a)(2+c)(2+e)$ square proved in §5, with $c,e$ there the two **simple** traces. It suffices to test the square class of the rational norm. The following counts, before and after this additional sieve, count I up to interchange of the 021 entries:

|conductor|I|II|III|IV|V|
|---|---:|---:|---:|---:|---:|
|7|6 / 4|3 / 0|64 / 0|1 / 0|9 / 1|
|9|0 / 0|4 / 0|29 / 0|3 / 0|13 / 4|
|13 or 19|0 / 0|1 / 0|4 / 0|1 / 0|2 / 0|

Here is the complete replacement for the final loop in the integer certificate in IX.26a; it needs only `D,gcd,spectra,passes` and their dependencies, not `chain` or `hodge`. `N` represents $N(2+2\cos(2\pi x))$ modulo squares for the actual orders surviving the compact tests. For orders 7,9, use $2+2\cos(2\theta)=(2\cos\theta)^2$ and the trace cubics $T^3+T^2-2T-1$, $T^3-3T+1$; the norms for orders 14 and 18 are 7 and 3. The two simple order-five pairs in II have product of their $2+$ traces equal to 1. No other unlisted orders occur after the compact tests.

```js
const Q=['01 021 021','02 011 03','02 03 021','02 03 12','03 021 21'];
const n=x=>D/gcd(x,D),sq=x=>Number.isInteger(Math.sqrt(x));
function N(x){const y={1:1,2:0,3:1,4:2,6:3,7:1,9:1,14:7,18:3}[n(x)];
 if(y===undefined)throw Error('order');return y;}
const flip=x=>D/2-x,one=X=>X[0]===X[1]?X[2]:X[0];
function keep(i,A,B,C){
 if(i===0)return sq(N(A[0])*N(one(B))*N(one(C)));
 if(i===1){const v=n(B[0])===5&&n(B[1])===5?1:N(B[0])*N(B[1]);
  return sq(v*N(C[0]));}
 if(i===4){if(flip(B[1])===A[0])throw Error('overlap');
  return sq(N(flip(B[1]))*N(one(B))*N(C[2]));}
 const a=A[0],b=B[0],c=C[1],e=one(C);
 if(b===c)throw Error('overlap');
 return sq(N(b)*N(e))&&sq(N(flip(a))*N(flip(c))*N(b));
}
for(const d of [7,9,13,19])for(const [i,S] of Q.entries()){
 const [P,R,U]=S.split(' ').map(s=>spectra(d,Array.from(s,Number)));
 let count=0;const out=[];
 for(const A of P)for(const B of R)for(const C of U){
  if(i===0&&B[0].join()>C[0].join())continue;
  if(!passes(A[1],B[1],C[1])||!passes(A[2],B[2],C[2]))continue;
  count++;
  if(keep(i,A[0],B[0],C[0]))out.push([A,B,C].map(X=>X[0].slice(0,3).map(x=>x/gcd(x,D)+'/'+n(x))));
 }
 console.log(d,i,count,JSON.stringify(out));
}
```

To dispose of V, set $t=2\cos(2\pi/D_0)$, $u=2\cos(4\pi/D_0)$ and $w=2\cos(8\pi/D_0)$, for $D_0=7$ or 9 as appropriate. The conjugation cycles $t,u,w$. The surviving V rows have $b=0$ and the following traces in the **twisted** convention of §3:

|$D_0$|$a$|$c$|$e$|$p-(2+c)$ by (4)|
|---|---|---|---|---|
|7 or 9|$-w$|1|$-1$|$\pm6/u$|
|9|$-1$|1|$-w$|$\pm2u$|
|9|$-1$|$w$|$-1$|$\pm2u$|
|9|$-w$|$w$|$-w$|$\pm2u$|

In each row $a<c$ at **both** compact embeddings. But the two conjugates of $u$ there are $w<0<t$, so neither sign gives the two strictly negative values required by (4).

## 5. Rank two for I: normal form, arithmetic branches and signs

Write $a$ for the pair trace on $W$, $b,c$ for the double and simple traces of $B$, and $d,e$ for those of $C$. At $X=-1$ the argument of §1 applies with $\det J=k=(2+a)/(2-a)$ and $\det(I-J)=1+k$: the square class of the right side of (1) is $k/(1+k)=(2+a)/4$. The left side has class $(2+e)/(2+c)$, proving the sieve test. For $D_0=7$ the four surviving rows are

|row|$a$|$b$|$c$|$d$|$e$|
|---|---|---|---|---|---|
|I.1|$-1$|0|$u$|$-w$|$w$|
|I.2|$-1$|0|$-u$|$w$|$-w$|
|I.3|$-1$|$-w$|$t$|$-1$|$u$|
|I.4|$t$|$-w$|$t$|$-1$|$u$|

In each $d\notin\{b,c\}$. At $s=d$ the kernel dimension two forces **$M=J$**. Choose over $E$ a nonzero vector $v$ along the image of $P^*\Pi_{B=1}P$, scale the form so $v$ has norm one, and use $v,Jv$ as basis. The Gram matrix is $\operatorname{diag}(1,k)$, and $J=\left(\begin{smallmatrix}0&-k\\1&0\end{smallmatrix}\right)$. The symmetric compressed projections sum to the identity and their weighted sum with weights $1/(d-2),1/(d-b),1/(d-c)$ vanishes. The first projection is diagonal of rank one; hence both others are diagonal. The skew terms are multiples of $J$. Comparing the leading term at infinity and imposing $M=J$ at $s=d$ gives, for some $x,z\in E$,
\[
 M=\operatorname{diag}(H_1,H_2)+jJ,\quad
 H_2=\frac{y(s-d)}{(s-b)(s-c)},\quad H_1=H_2\frac{s-x}{s-2},\quad
 j=1-\frac{(s-d)(s-z)}{(s-b)(s-c)}.\tag{5}
\]
Equation (1) is now equivalent to
\[
 (s+2)(s-x)+k(s-z)^2=(1+k)(s-c)(s-e).
\]
Equivalently, with $m=(z+2)/2$,
\[
 m^2=\frac{(2+c)(2+e)}{2+a},\qquad x=2-2kz+(1+k)(c+e).\tag{6}
\]
The compressed $+1$ weight is $l=(2-d)(2-x)/((2-b)(2-c))$; in particular at either compact embedding $x<2$ is mandatory.

* I.1 has $m=\pm tu$ and $x-2=4(-t-m)/3$. Both compact conjugates of $t$ are negative, so both compact conjugates of $m$ must be positive. But $tu$ has opposite signs there. This rules out the $1/3\mid(1/4,1/4,2/7)\mid(1/14,1/14,3/7)$ survivor without any Hodge condition.
* I.2 has $m=\pm(t-w)$ and $x-2=4(2+t-m)/3>0$ at the active place. Thus the fixed line is negative. On the $b$ pair the two-dimensional Hermitian compression at either eigenvalue has determinant
\[
 -\frac{(1+k)(b-d)^2(b-e)}{4(4-b^2)(b-c)},\tag{7}
\]
negative here; the $c$ pair has positive weight in the second coordinate $(c-d)/(2(c-b))$. The signature consequently has three negative and four positive dimensions, not the required unordered type. Formula (7) follows by taking the residue of $M/(2X)$ at the eigenvalue and using (6); the rank of each compression equals the multiplicity since the $B$-translates of $W$ span (their span is also $A$-invariant).
* I.3 has $m=\pm wt$, $x-2=4(-w-m)/3$. The compact embedding sending $t\mapsto w$ sends $w\mapsto u<0$, requiring $m$ positive there. Thus $m=wt$.
* I.4 has $m=\pm t$ and $x-2=4(2+t)(t-m)/(2-t)$. The choice $m=t$ has $l=0$, impossible. Thus $m=-t$.

The data in (5) determine the coefficients $M_n=P^*B^nP$ from $M=I+2\sum_{n\ge1}M_nX^{-n}$. All pairings of all $B$-translates of $W$ are therefore fixed. By spanning and nondegeneracy this gives uniqueness over $E$ up to isometry after the chosen scalar normalization. The converse construction follows.

## 6. Integral monodromy for I.3 and I.4

Use the indicated branches and $a=-1,t$, respectively. Write $\gamma=2-a$, $A_+=2+a$, $r=c+e-(2+a)z/2$, so $x-2=4r/\gamma$. Here $z=-4-2t,-2-2t$ respectively and $r=t(2+t),2t(2+t)$. On $W$ change basis from $v,Jv$ to $(I+J)v,2Jv$, multiplying the form by $\gamma/2$. In this basis
\[
 R=\begin{pmatrix}1+a&A_+\\-1&-1\end{pmatrix},\quad
 G=\begin{pmatrix}2&A_+\\A_+&2A_+\end{pmatrix},\quad
 S=G(R-I)^{-1}=\begin{pmatrix}-1&-A_+\\0&-A_+\end{pmatrix}.
\]
Use $H_2,j$ from (5) and $F=H_2/(s-2)$. For $n>0$ use $[n]$ for coefficient of $X^{-n}$ at infinity and set
\[
 T_0=R-I,\qquad T_n=\tfrac12\big((R-I)[n]H_2+(R+I)[n]j\big)+r([n]F)\operatorname{diag}(1,0).
\]
These are $(R-I)M_n$ in the new basis: use $(R-I)J=R+I$ and $(R-I)=-\gamma(I+J)/2$. They are integral over $\mathbf Z[t]$. In fact $H_2,j,F$ have integral Laurent coefficients, and $H_2\equiv1-j\pmod2$ since $y\equiv s$ and $z\equiv0$. Thus the half-sum is integral in each positive degree.

An explicit seven-dimensional model is the following quotient. Take five copies of the two-space labeled $P,BP,\ldots,B^4P$. Let $B$ act by the shift with monic relation
\[
 (X-1)(X^2-bX+1)(X^2-cX+1)=0.
\]
Put the block $ST_{j-i}$ in position $(i,j)$ for $j\ge i$, using transpose below. Quotient by the radical, and set
\[
 A B^i P u=B^i P u+P T_i u,\qquad C=(AB)^{-1}.
\]
Thus the image of the ten integral generators is an invariant lattice; both operators have unit determinant. Here are details justifying the quotient and the local orders.

In either plane basis, over a splitting field let $E_\lambda$ be the residue of $M/(2X)$ at one of the five eigenvalues of the shift. These are simple poles, with $E_{\lambda^{-1}}=E_\lambda^*$ by (5) and $\sum E_\lambda=I$ by the values $M(\infty)=I,M(0)=-I$. Partial fractions give $M_n=\sum\lambda^n E_\lambda$ for $n\ge0$. Thus the Gram prescription pairs only reciprocal shift eigenspaces, with ranks those of $E_\lambda$, and is shift invariant. The rank at 1 is one; the two ranks at $b$ are two by (7); the two at $c$ are one. Explicitly, for $s(\lambda)=q\in\{b,c\}$ and $q'$ the other trace,
\[
 \det E_\lambda=\frac{(q-d)^2\{(q+2)(q-x)+k(q-z)^2\}}{4(q-q')^2(q^2-4)}
 =\frac{(q-d)^2(1+k)(q-c)(q-e)}{4(q-q')^2(q^2-4)}.
\]
Indeed $ds/dX=y/X$ and the second diagonal entry is $(q-d)/(2(q-q'))$. This gives (7) at $b$ but determinant **zero** at $c$, with rank one. Hence the quotient is nondegenerate of dimension seven with precisely the claimed $B$. The formula for $A$ is $I+P(R-I)P^*$, so is well-defined, isometric and of the claimed spectrum. Equations (1) and (5)–(6) give the characteristic polynomial of $AB$; $M=J$ at $s=d$ gives the full two-dimensional kernel at each repeated eigenvalue. The other eigenvalues are simple. In particular all three local monodromies really have finite order.

For absolute irreducibility, on a nonzero invariant subspace the projector onto $W$ (a polynomial in $A$) cannot vanish since the $B$-translates of $W$ span. Its intersection with $W$ is therefore nonzero and stable under $R$ and all $M_n$, hence under the compressed fixed projection $E_1$ by interpolation. In the original basis $E_1=\operatorname{diag}(l,0)$ and neither axis is $R$-stable, also over $\mathbf C$. Thus the intersection is all of $W$ and the invariant subspace is the entire seven-space. The trace field is exactly $E$ by $\operatorname{tr}(C)=1+2d+e=u-1$.

## 7. Signature and the obstruction at 3

For reproducibility, use the first seven generators in the specified order (both plane vectors at each of $i=0,1,2$, then the first at $3$). The leading Gram determinants, recorded by coefficients on $1,t,t^2$, are

|size|I.3|I.4|
|---|---|---|
|1|$(2,0,0)$|$(2,0,0)$|
|2|$(3,0,0)$|$(4,0,-1)$|
|3|$(-2,-8,-2)$|$(0,-8,-4)$|
|4|$(56,156,72)$|$(932,2600,1156)$|
|5|$(-254,-710,-312)$|$(-3688,-10336,-4600)$|
|6|$(2740,7680,3423)$|$(143864,403097,179395)$|
|7|$(-1830,-5124,-2274)$|$(-125112,-350556,-156012)$|

They can be obtained by expanding just through $X^{-3}$ in §6 and reducing $t^3=-t^2+2t+1$. Their signs are $++-+-+- $ at $t$, and all positive at $u,w$. For example isolate the roots on the intervals of width $10^{-12}$ with left endpoints $1.246979603717,-0.445041867913,-1.801937735805$, using the cubic and rational substitution. The successive ratios give signature $(2,5)$ and twice $(7,0)$; multiplying by $t$ makes both compact forms negative. Both examples therefore meet the signature and lattice hypotheses at the representation level.

The last two determinant norms are respectively $(12487,-216)$ and $(65863,-1728)$. The prime 3 is inert (the cubic has no root modulo 3). Hence the leading six-space is unimodular there, with **square** residual determinant since both norms are $1\bmod3$ and finite-field norm detects square class. This six-space is nonsplit: a split six-space has determinant $-1$ modulo squares, nonsquare over $\mathbf F_{27}$. It splits off two hyperbolic planes over the local field, with an anisotropic binary unimodular remainder by reduction and Hensel lifting. The seventh orthogonal entry has valuation exactly one, since both seventh norms have 3-adic valuation three. It cannot make the anisotropic binary remainder isotropic: the latter represents only even valuations. Thus the seven-space has Witt index **two**, not three, unchanged by any scalar in $E^\times$.

By the odd cubic field-place criterion in [IX.26b, §2](ix-rigid-period.md), no scaled trace is the rational primitive degree-two form. This conclusion applies also after finite cover: an infinite irreducible orthogonal representation in prime odd dimension remains absolutely irreducible on finite-index subgroups (the Clifford argument of IX.26b, §1), and the compact and noncompact constituents cannot become equivalent. Infinitude follows from signature and uniqueness of an invariant Hermitian form; cyclic conjugation distinguishes the other two constituents. In particular passing to such a subgroup does not supply new invariant forms beyond field scaling. No assertion about algebraic cycles is deduced from these representations.

In fact both examples have **full algebraic monodromy $\mathrm{SO}(\Phi)$ (geometric type $B_3$)** over $E$. At a definite embedding take the complex Lie algebra $\mathfrak h$ of the Zariski closure. It acts irreducibly by the same finite-index argument applied to the preimage of the identity component. Write $V_{\mathbf C}=\mathbf C e_+\oplus U\oplus\mathbf C e_-$ for the two moving eigenlines of $A$ and its five-space of invariants, with $e_+,e_-$ complex conjugate. The three distinct eigenvalues of $\operatorname{Ad} A$ on $\bigwedge^2 V$ split $\mathfrak h$ into the fixed part and $e_\pm\wedge U_\pm$ for conjugate subspaces $U_\pm\subset U$. The fixed part preserves each $U_\pm$ by bracketing, so irreducibility forces $U_++U_-=U$. Neither can be totally isotropic, by conjugacy and the dimension bound two. For $u\in U_+,v\in U_-$ the bracket of $e_+\wedge u,e_-\wedge v$ acts on $U$ by a nonzero scalar times $u\wedge v$. Taking $u$ of nonzero norm and applying this to $u$ gives $v\in U_+$. Thus both subspaces are all of $U$. Brackets of the two moving parts now give the entire fixed part $\bigwedge^2 U\oplus \mathbf C(e_+\wedge e_-)$, proving the assertion.
